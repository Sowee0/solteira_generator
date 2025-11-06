solteiras_list = ['eu',
                  'a patrícia', 
                  'a kellyane', 
                  'a ray, a mary e katy', 
                  'a taty, a ana, a lu, a bia, e a isa', 
                  'sua tia', 
                  'as inimiga' , 
                  'até a prima da cunhada da tua amiga']
verbos = ['tô',
          'tá',
          'tão' ]

if __name__ == '__main__':
    for solteira in solteiras_list:
        verbo = verbos[1]
        if solteira == 'eu':
            verbo = verbos[0]
        elif solteira.count(',') > 0 or solteira.count('as') >= 1:
            verbo = verbos[2]
        print(f'{solteira} {verbo} solteira')
        if 'kellyane' in solteira:
            print('ninguém tá na geladeira')


