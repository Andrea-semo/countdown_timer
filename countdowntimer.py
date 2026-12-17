import time
import winsound
t = int (input ("entrez un temps en secondes :"))
if t < 0 :
    print ("le temps doit être positif")
    exit ()
def countdown (t) :
 total = t
 longueur = 20
 while t > 0 :
   mins, secs = divmod (t, 60)
   progression = (total - t ) / total*100
   rempli = int (progression / 100*longueur)
   vide = longueur - rempli
   barre = "█" * rempli + "░" * vide
   print (f"{mins:02d}:{secs:02d} {barre} {progression : .2f}%" , end ="\r" )
   time.sleep (1)
   t -= 1
 print ("-------------------------------------------------------")
 print ("                                                       ")
 print ("00:00", "█" * longueur , "100.00%")
 print ("fire in the hole!!")
 winsound.Beep (800,60000)
 print ("                                                       ")
 print ("-------------------------------------------------------")
countdown (t) 