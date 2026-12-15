parse_time 
-vorgegebene zahlen testen
-grenzwerte, 23.59, 00
-ungültige
-ein str mit 2 numerischen
- vordere 0 ignore

parse measurement
-normi
-sonderzeichen 
- ohne leerzeichen
-negative
-ungültige
- korrekter output 3 elemente mit ;


filter_by_temperature
-normi
-genau grenzwerte
-leere werte
-doppelt gleich
-negative

average_temperature
-normi
-nur ein wert
-city typo
-city groß kleinschrift
-leere data
-valueerror
-testwerte unverändert?

hottest_measurement
-normi
-nur eine messung
-zwei gleiche -> frühere uhrzeit
-leer 
-testwerte unverändert?