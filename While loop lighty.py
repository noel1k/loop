#turning a light on
light = False
while (light == False):

    answer = input('Please turn the light on (type "ok"): ')

    if (answer == 'ok'):
        print('light has turned on')
        light = True
