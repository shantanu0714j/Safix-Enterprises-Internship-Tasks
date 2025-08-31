import qrcode

features = qrcode.QRCode(version=1,box_size=40,border=5)
features.add_data('https://www.linkedin.com/in/shantanu-kadam-458a49376?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app')
features.make(fit=True)

generate_image = features.make_image(fill_color="White",back_color="Blue")

generate_image.save('Shantanu_Linkedin_Page.png')
