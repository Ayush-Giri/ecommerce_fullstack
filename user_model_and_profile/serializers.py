from rest_framework import serializers
from user_model_and_profile.models import CustomUser
from django.contrib.auth import get_user_model


User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    profile_image =  serializers.SerializerMethodField()
    class Meta:
        model = CustomUser
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "password",
            "profile_image",
            "phone_number",
            "address"
        ]


    def get_profile_image(self, obj):
        if obj.profile_image:
            request = self.context.get("request")
            if request:
                return self.request.build_absolute_uri(obj.profile_image.url)
            return None
        return None


    def to_internal_value(self, data):
        data = data.copy()
        if data.get('username'):
            data['username'] = data['username'].strip()

        if data.get('first_name'):
            data['first_name'] = data['first_name'].strip()
        
        if data.get('last_name'):
            data['last_name'] = data['last_name'].strip()
        
        if data.get('address'):
            data['address'] = data['address'].strip()
        return super().to_internal_value(data)
    

    
    def validate(self, data):
        """
        first field level validation runs and this object level validation runs
        """
        if CustomUser.objects.filter(username=data['username']).count() >= 1:
             raise serializers.ValidationError("user with this username already exists")
        return data
    
    
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    


