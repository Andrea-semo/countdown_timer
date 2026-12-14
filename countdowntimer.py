import time
t =int (input ("entrez une duree en secondes : "))
def countdown (t) :
 while t > 0 :
   mins, secs = divmod (t, 60)
   print ('{:02d}:{:02d}'.format(mins, secs), end='\r')
   time.sleep (1)
   t -= 1
 print ("00:00")
 print ("fire in the hole!!")
countdown (t)