from ursina import *
app = Ursina()
mmmm = Audio('sound.flac',volume=1.0)
score = 0
def cookie():
    global score, text_entity
    cookies.animate_scale(3, duration=0.5, curve=curve.out_expo)

    score += 1
    text_entity.text = 'cookies!: '+ str(score)
    mmmm.play()
    invoke(cookies.animate_scale,5,duration=0.05,delay=.05)
text_entity = Text('cookies!: 0', scale=3,origin=(-.5,.5), position=(-.85,.45),parent=camera.ui)
cookies = Sprite('cookiee.jpg',collider='circle',on_click=cookie)

def input(key):
    if key == 'escape':
        application.quit()
app.run()
