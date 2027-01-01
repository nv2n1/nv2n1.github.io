---
title: "Date::Manip::Lang::french(3)"
name: "date-manip-lang-french"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-lang-french/"
description: "Date::Manip::Lang::french – French language support."
---

<p>Date::Manip::Lang::french – French language support.</p> <h2>SYNOPSIS</h2>
<p>This module contains a list of words and expressions supporting the language. It is not intended to be used directly (other Date::Manip modules will load it as needed).</p><h2>LANGUAGE EXPRESSIONS</h2>
<p>The following is a list of all language words and expressions used to write times and/or dates.</p>
<p>All strings are case insensitive.</p>
<dl> 
<dt><b>Month names and abbreviations</b></dt> 
<dd>When writing out the name of the month, several different variations may exist including full names and abbreviations. <p>The following month names may be used:</p>  <pre>   janvier
   février
   fevrier
   mars
   avril
   mai
   juin
   juillet
   août
   aout
   septembre
   octobre
   novembre
   décembre
   decembre
    </pre> <p>The following abbreviations may be used:</p>  <pre>   jan
   janv
   jan.
   janv.
   fév
   fev
   févr
   fev.
   fév.
   févr.
   mar
   mar.
   avr
   avr.
   mai
   mai.
   juin
   jui
   juin.
   jui.
   juil
   jul
   juil.
   jul.
   août
   aout
   aoû
   aou
   aout.
   août.
   sept
   sep
   sept.
   sep.
   oct
   oct.
   nov
   nov.
   déc
   dec
   dec.
   déc.
    </pre> </dd> 
<dt><b>Day names and abbreviations</b></dt> 
<dd>When writing out the name of the day, several different variations may exist including full names and abbreviations. <p>The following day names may be used:</p>  <pre>   lundi
   mardi
   mercredi
   jeudi
   vendredi
   samedi
   dimanche
    </pre> <p>The following abbreviations may be used:</p>  <pre>   lun
   lun.
   mar
   mar.
   mer
   mer.
   jeu
   jeu.
   ven
   ven.
   sam
   sam.
   dim
   dim.
    </pre> <p>The following short (1-2 characters) abbreviations may be used:</p>  <pre>   l
   ma
   me
   j
   v
   s
   d
    </pre> </dd> 
<dt><b>Delta field names</b></dt> 
<dd>These are the names (and abbreviations) for the fields in a delta. There are 7 fields: years, months, weeks, days, hours, minutes, seconds. <p>The names and abbreviations for these fields are:</p>  <pre>   annees
   années
   an
   annee
   ans
   année
   mois
   m
   semaine
   semaines
   sem
   jours
   j
   jour
   journee
   journée
   heures
   h
   heure
   minutes
   mn
   min
   minute
   secondes
   s
   sec
   seconde
    </pre> </dd> 
<dt><b>Morning/afternoon times</b></dt> 
<dd>This is a list of expressions use to designate morning or afternoon time when a time is entered as a 12-hour time rather than a 24-hour time. For example, in English, the time &quot;17:00&quot; could be specified as &quot;5:00 PM&quot;. <p>Morning and afternoon time may be designated by the following sets of words:</p>  <pre>   du matin
   du soir
    </pre> </dd> 
<dt><b>Each or every</b></dt> 
<dd>There are a list of words that specify every occurrence of something. These are used in the following phrases:  <pre>   EACH Monday
   EVERY Monday
   EVERY month
    </pre> <p>The following words may be used:</p>  <pre>   chaque
   tous les
   toutes les
    </pre> </dd> 
<dt><b>Next/Previous/Last occurrence</b></dt> 
<dd>There are a list of words that may be used to specify the next, previous, or last occurrence of something. These words could be used in the following phrases:  <pre>   NEXT week
   LAST Tuesday
   PREVIOUS Tuesday
   LAST day of the month
    </pre> <p>The following words may be used:</p> <p>Next occurrence:</p>  <pre>   suivant
   suivante
   prochain
   prochaine
    </pre> <p>Previous occurrence:</p>  <pre>   precedent
   précédent
   precedente
   précédente
   derniere
   dernière
    </pre> <p>Last occurrence:</p>  <pre>   dernier
    </pre> </dd> 
<dt><b>Delta words for going forward/backward in time</b></dt> 
<dd>When parsing deltas, there are words that may be used to specify the the delta will refer to a time in the future or to a time in the past (relative to some date). In English, for example, you might say:  <pre>   IN 5 days
   5 days AGO
    </pre> <p>The following words may be used to specify deltas that refer to dates in the past or future respectively:</p>  <pre>   il y a
   auparavant
   dans le passé
   plus tot
   plus tôt
   en
   plus tard
   dans l'avenir
   a venir
   à venir
   dans
    </pre> </dd> 
<dt><b>Business mode</b></dt> 
<dd>This contains two lists of words which can be used to specify a standard (i.e. non-business) delta or a business delta. <p>Previously, it was used to tell whether the delta was approximate or exact, but now this list is not used except to force the delta to be standard.</p> <p>The following words may be used:</p>  <pre>   exactement
   approximativement
   environ
    </pre> <p>The following words may be used to specify a business delta:</p>  <pre>   professionel
   ouvrable
   ouvrables
    </pre> </dd> 
<dt><b>Numbers</b></dt> 
<dd>Numbers may be spelled out in a variety of ways. The following sets correspond to the numbers from 1 to 53:  <pre>   1er
   1re
   premier
   un
   2e
   deux
   deuxieme
   deuxième
   3e
   trois
   troisieme
   troisième
   4e
   quatre
   quatrieme
   quatrième
   5e
   cinq
   cinquieme
   cinquième
   6e
   six
   sixieme
   sixième
   7e
   sept
   septieme
   septième
   8e
   huit
   huitieme
   huitième
   9e
   neuf
   neuvieme
   neuvième
   10e
   dix
   dixieme
   dixième
   11e
   onze
   onzieme
   onzième
   12e
   douze
   douzieme
   douzième
   13e
   treize
   treizieme
   treizième
   14e
   quatorze
   quatorzieme
   quatorzième
   15e
   quinze
   quinzieme
   quinzième
   16e
   seize
   seizieme
   seizième
   17e
   dix-sept
   dix-septieme
   dix-septième
   18e
   dix-huit
   dix-huitieme
   dix-huitième
   19e
   dix-neuf
   dix-neuvieme
   dix-neuvième
   20e
   vingt
   vingtieme
   vingtième
   21e
   vingt et un
   vingt et unieme
   vingt et unième
   22e
   vingt-deux
   vingt-deuxieme
   vingt-deuxième
   23e
   vingt-trois
   vingt-troisieme
   vingt-troisième
   24e
   vingt-quatre
   vingt-quatrieme
   vingt-quatrième
   25e
   vingt-cinq
   vingt-cinquieme
   vingt-cinquième
   26e
   vingt-six
   vingt-sixieme
   vingt-sixième
   27e
   vingt-sept
   vingt-septieme
   vingt-septième
   28e
   vingt-huit
   vingt-huitieme
   vingt-huitième
   29e
   vingt-neuf
   vingt-neuvieme
   vingt-neuvième
   30e
   trente
   trentieme
   trentième
   31e
   trente et un
   trente et unieme
   trente et unième
   32e
   trente-deux
   trente-deuxieme
   trente-deuxième
   33e
   trente-trois
   trente-troisieme
   trente-troisième
   34e
   trente-quatre
   trente-quatrieme
   trente-quatrième
   35e
   trente-cinq
   trente-cinquieme
   trente-cinquième
   36e
   trente-six
   trente-sixieme
   trente-sixième
   37e
   trente-sept
   trente-septieme
   trente-septième
   38e
   trente-huit
   trente-huitieme
   trente-huitième
   39e
   trente-neuf
   trente-neuvieme
   trente-neuvième
   40e
   quarante
   quarantieme
   quarantième
   41e
   quarante et un
   quarante et unieme
   quarante et unième
   42e
   quarante-deux
   quarante-deuxieme
   quarante-deuxième
   43e
   quarante-trois
   quarante-troisieme
   quarante-troisième
   44e
   quarante-quatre
   quarante-quatrieme
   quarante-quatrième
   45e
   quarante-cinq
   quarante-cinquieme
   quarante-cinquième
   46e
   quarante-six
   quarante-sixieme
   quarante-sixième
   47e
   quarante-sept
   quarante-septieme
   quarante-septième
   48e
   quarante-huit
   quarante-huitieme
   quarante-huitième
   49e
   quarante-neuf
   quarante-neuvieme
   quarante-neuvième
   50e
   cinquante
   cinquantieme
   cinquantième
   51e
   cinquante et un
   cinquante et unieme
   cinquante et unième
   52e
   cinquante-deux
   cinquante-deuxieme
   cinquante-deuxième
   53e
   cinquante-trois
   cinquante-troisieme
   cinquante-troisième
    </pre> </dd> 
<dt><b>Ignored words</b></dt> 
<dd>In writing out dates in common forms, there are a number of words that are typically not important. <p>There is frequently a word that appears in a phrase to designate that a time is going to be specified next. In English, you would use the word AT in the example:</p>  <pre>   December 3 at 12:00
    </pre> <p>The following words may be used:</p>  <pre>   a
   à
    </pre> <p>Another word is used to designate one member of a set. In English, you would use the words IN or OF:</p>  <pre>   1st day OF December
   1st day IN December
    </pre> <p>The following words may be used:</p>  <pre>   de
   en
   du
    </pre> <p>Another word is use to specify that something is on a certain date. In English, you would use ON:</p>  <pre>   ON July 5th
    </pre> <p>The following words may be used:</p>  <pre>   sur
    </pre> </dd> 
<dt><b>Words that set the date, time, or both</b></dt> 
<dd>There are some words that can be used to specify a date, a time, or both relative to now. <p>Words that set the date are similar to the English words 'yesterday' or 'tomorrow'. These are specified as a delta which is added to the current time to get a date. The time is NOT set however, so the delta is only partially used (it should only include year, month, week, and day fields).</p> <p>The following words may be used:</p>  <pre>   aujourd'hui          0:0:0:0:0:0:0
   aujourd’hui          0:0:0:0:0:0:0
   demain               +0:0:0:1:0:0:0
   hier                 -0:0:0:1:0:0:0
    </pre> <p>Words that set only the time of day are similar to the English words 'noon' or 'midnight'.</p> <p>The following words may be used:</p>  <pre>   midi                 12:00:00
   minuit               00:00:00
    </pre> <p>Words that set the entire time and date (relative to the current time and date) are also available.</p> <p>In English, the word 'now' is one of these.</p> <p>The following words may be used:</p>  <pre>   maintenant           0:0:0:0:0:0:0
    </pre> </dd> 
<dt><b>Hour/Minute/Second separators</b></dt> 
<dd>When specifying the time of day, the most common separator is a colon (:) which can be used for both separators. <p>Some languages use different pairs. For example, French allows you to specify the time as 13h30:20, so it would use the following pairs:</p>  <pre>   : :
   h :
    </pre> <p>The first column is the hour-minute separator and the second column is the minute-second separator. Both are perl regular expressions. When creating a new translation, be aware that regular expressions with utf-8 characters may be tricky. For example, don't include the expression '[x]' where 'x' is a utf-8 character.</p> <p>A pair of colons is ALWAYS allowed for all languages. If a language allows additional pairs, they are listed here:</p>  <pre>   h  :
    </pre> </dd> 
<dt><b>Fractional second separator</b></dt> 
<dd>When specifying fractional seconds, the most common way is to use a decimal point (.). Some languages may specify a different separator that might be used. If this is done, it is a regular expression. <p>The decimal point is ALWAYS allowed for all languages. If a language allows another separator, it is listed here:</p>  <pre>   Not defined in this language
    </pre> </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>None known.</p> <h2>BUGS AND QUESTIONS</h2>
<p>Please refer to the Date::Manip::Problems documentation for information on submitting bug reports or questions to the author.</p> <h2>SEE ALSO</h2>
<p>Date::Manip - main module documentation</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
