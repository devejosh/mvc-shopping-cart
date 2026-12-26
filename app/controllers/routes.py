#import the render template module  
from flask import render_template\

#import the config file
from config import Config
config_data = Config()


class route_controller:  
    def contact(self):
        try : 
            return render_template('contact.html')
        except FileNotFoundError:
            return render_template('404.html')

    def admin(self):
        try :
            return render_template('admin.html')
        except FileNotFoundError :
            return render_template('404.html')