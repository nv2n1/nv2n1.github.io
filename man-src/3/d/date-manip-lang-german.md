---
title: "Date::Manip::Lang::german(3)"
name: "date-manip-lang-german"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-lang-german/"
description: "Date::Manip::Lang::german – German language support."
---

<p>Date::Manip::Lang::german – German language support.</p> <h2>SYNOPSIS</h2>
<p>This module contains a list of words and expressions supporting the language. It is not intended to be used directly (other Date::Manip modules will load it as needed).</p><h2>LANGUAGE EXPRESSIONS</h2>
<p>The following is a list of all language words and expressions used to write times and/or dates.</p>
<p>All strings are case insensitive.</p>
<dl> 
<dt><b>Month names and abbreviations</b></dt> 
<dd>When writing out the name of the month, several different variations may exist including full names and abbreviations. <p>The following month names may be used:</p>  <pre>   Januar
   Jänner
   Februar
   März
   Marz
   Maerz
   April
   Mai
   Juni
   Juli
   August
   September
   Oktober
   November
   Dezember
    </pre> <p>The following abbreviations may be used:</p>  <pre>   Jän
   Jan
   Feb
   Mär
   Mar
   Apr
   Mai
   Jun
   Jul
   Aug
   Sep
   Okt
   Nov
   Dez
    </pre> </dd> 
<dt><b>Day names and abbreviations</b></dt> 
<dd>When writing out the name of the day, several different variations may exist including full names and abbreviations. <p>The following day names may be used:</p>  <pre>   Montag
   Dienstag
   Mittwoch
   Donnerstag
   Freitag
   Samstag
   Sonnabend
   Sonntag
    </pre> <p>The following abbreviations may be used:</p>  <pre>   Mo
   Mo.
   Di
   Di.
   Mi
   Mi.
   Do
   Do.
   Fr
   Fr.
   Sa
   Sa.
   So
   So.
    </pre> <p>The following short (1-2 characters) abbreviations may be used:</p>  <pre>   M
   Di
   Mi
   Do
   F
   Sa
   So
    </pre> </dd> 
<dt><b>Delta field names</b></dt> 
<dd>These are the names (and abbreviations) for the fields in a delta. There are 7 fields: years, months, weeks, days, hours, minutes, seconds. <p>The names and abbreviations for these fields are:</p>  <pre>   Jahren
   j
   Jahr
   Jahre
   Monaten
   m
   Monat
   Monate
   Wochen
   w
   Woche
   Tagen
   t
   Tag
   Tage
   Stunden
   h
   std
   Stunde
   Minuten
   min
   Minute
   Sekunden
   s
   sek
   Sekunde
    </pre> </dd> 
<dt><b>Morning/afternoon times</b></dt> 
<dd>This is a list of expressions use to designate morning or afternoon time when a time is entered as a 12-hour time rather than a 24-hour time. For example, in English, the time &quot;17:00&quot; could be specified as &quot;5:00 PM&quot;. <p>Morning and afternoon time may be designated by the following sets of words:</p>  <pre>   FM
   vorm.
   EM
   nachm.
    </pre> </dd> 
<dt><b>Each or every</b></dt> 
<dd>There are a list of words that specify every occurrence of something. These are used in the following phrases:  <pre>   EACH Monday
   EVERY Monday
   EVERY month
    </pre> <p>The following words may be used:</p>  <pre>   jeden
    </pre> </dd> 
<dt><b>Next/Previous/Last occurrence</b></dt> 
<dd>There are a list of words that may be used to specify the next, previous, or last occurrence of something. These words could be used in the following phrases:  <pre>   NEXT week
   LAST Tuesday
   PREVIOUS Tuesday
   LAST day of the month
    </pre> <p>The following words may be used:</p> <p>Next occurrence:</p>  <pre>   nachsten
   nächsten
   nachste
   nächste
    </pre> <p>Previous occurrence:</p>  <pre>   vorherigen
   vorherige
   letzte
   letzten
    </pre> <p>Last occurrence:</p>  <pre>   letzten
   letzte
    </pre> </dd> 
<dt><b>Delta words for going forward/backward in time</b></dt> 
<dd>When parsing deltas, there are words that may be used to specify the the delta will refer to a time in the future or to a time in the past (relative to some date). In English, for example, you might say:  <pre>   IN 5 days
   5 days AGO
    </pre> <p>The following words may be used to specify deltas that refer to dates in the past or future respectively:</p>  <pre>   vor
   vorigen
   vorherigen
   vorherige
   in
   spater
   später
    </pre> </dd> 
<dt><b>Business mode</b></dt> 
<dd>This contains two lists of words which can be used to specify a standard (i.e. non-business) delta or a business delta. <p>Previously, it was used to tell whether the delta was approximate or exact, but now this list is not used except to force the delta to be standard.</p> <p>The following words may be used:</p>  <pre>   genau
   ungefahr
   ungefähr
    </pre> <p>The following words may be used to specify a business delta:</p>  <pre>   Arbeitstag
   Arbeits
    </pre> </dd> 
<dt><b>Numbers</b></dt> 
<dd>Numbers may be spelled out in a variety of ways. The following sets correspond to the numbers from 1 to 53:  <pre>   1.
   erste
   erster
   eins
   2.
   zweite
   zwei
   zweiter
   3.
   dritte
   drei
   dritter
   4.
   vierte
   vier
   5.
   funfte
   fünfte
   fünf
   fünfter
   funf
   funfter
   6.
   sechste
   sechs
   sechster
   7.
   siebente
   siebte
   sieben
   siebter
   8.
   achte
   achten
   9.
   neunte
   neun
   neunten
   10.
   zehnte
   zehn
   zehnten
   11.
   elfte
   elf
   12.
   zwolfte
   zwölfte
   zwölf
   zwölften
   zwolf
   zwolften
   13.
   dreizehnte
   dreizehn
   14.
   vierzehnte
   vierzehn
   15.
   funfzehnte
   fünfzehnte
   fünfzehn
   fünfzehnten
   funfzehn
   funfzehnten
   16.
   sechzehnte
   sechzehn
   17.
   siebzehnte
   siebzehn
   18.
   achtzehnte
   achtzehn
   19.
   neunzehnte
   neunzehn
   20.
   zwanzigste
   zwanzig
   zwanzigsten
   21.
   einundzwanzigste
   einundzwanzigsten
   22.
   zweiundzwanzigste
   zweiundzwanzigsten
   23.
   dreiundzwanzigste
   dreiundzwanzigsten
   24.
   vierundzwanzigste
   vierundzwanzigsten
   25.
   funfundzwanzigste
   fünfundzwanzigste
   fünfundzwanzigsten
   funfundzwanzigsten
   26.
   sechsundzwanzigste
   sechsundzwanzigsten
   27.
   siebenundzwanzigste
   siebenundzwanzigsten
   28.
   achtundzwanzigste
   achtundzwanzigsten
   29.
   neunundzwanzigste
   neunundzwanzigsten
   30.
   dreibigste
   dreißigste
   dreißig
   dreißigsten
   dreibig
   dreibigsten
   31.
   einunddreibigste
   einunddreißigste
   einunddreißig
   einunddreißigsten
   einunddreibig
   einunddreibigsten
   32.
   zweiunddreißig
   zweiunddreißigste
   zweiunddreibig
   zweiunddreibigste
   33.
   dreiunddreißig
   dreiunddreißigsten
   dreiunddreibig
   dreiunddreibigsten
   34.
   vierunddreißig
   vierunddreißigste
   vierunddreibig
   vierunddreibigste
   35.
   fünfunddreißig
   fünfunddreißigste
   funfunddreibig
   funfunddreibigste
   36.
   sechsunddreißig
   sechsunddreißigste
   sechsunddreibig
   sechsunddreibigste
   37.
   siebenunddreißig
   siebenunddreißigsten
   siebenunddreibig
   siebenunddreibigsten
   38.
   achtunddreißig
   achtunddreißigsten
   achtunddreibig
   achtunddreibigsten
   39.
   neununddreißig
   neununddreißigsten
   neununddreibig
   neununddreibigsten
   40.
   vierzig
   vierzigsten
   41.
   einundvierzig
   einundvierzigsten
   42.
   zweiundvierzig
   zweiundvierzigsten
   43.
   dreiundvierzig
   dreiundvierzigsten
   44.
   vierundvierzig
   vierundvierzigsten
   45.
   fünfundvierzig
   fünfundvierzigsten
   funfundvierzig
   funfundvierzigsten
   46.
   sechsundvierzig
   sechsundvierzigsten
   47.
   siebenundvierzig
   siebenundvierzigste
   47.
   siebenundvierzig
   siebenundvierzigste
   49.
   neunundvierzig
   neunundvierzigsten
   50.
   fünfzig
   fünfzigsten
   funfzig
   funfzigsten
   51.
   einundfünfzig
   einundfünfzigsten
   einundfunfzig
   einundfunfzigsten
   52.
   zweiundfünfzig
   zweiundfünfzigsten
   zweiundfunfzig
   zweiundfunfzigsten
   53.
   dreiundfünfzig
   dreiundfünfzigsten
   dreiundfunfzig
   dreiundfunfzigsten
    </pre> </dd> 
<dt><b>Ignored words</b></dt> 
<dd>In writing out dates in common forms, there are a number of words that are typically not important. <p>There is frequently a word that appears in a phrase to designate that a time is going to be specified next. In English, you would use the word AT in the example:</p>  <pre>   December 3 at 12:00
    </pre> <p>The following words may be used:</p>  <pre>   um
    </pre> <p>Another word is used to designate one member of a set. In English, you would use the words IN or OF:</p>  <pre>   1st day OF December
   1st day IN December
    </pre> <p>The following words may be used:</p>  <pre>   der
   im
   des
    </pre> <p>Another word is use to specify that something is on a certain date. In English, you would use ON:</p>  <pre>   ON July 5th
    </pre> <p>The following words may be used:</p>  <pre>   am
    </pre> </dd> 
<dt><b>Words that set the date, time, or both</b></dt> 
<dd>There are some words that can be used to specify a date, a time, or both relative to now. <p>Words that set the date are similar to the English words 'yesterday' or 'tomorrow'. These are specified as a delta which is added to the current time to get a date. The time is NOT set however, so the delta is only partially used (it should only include year, month, week, and day fields).</p> <p>The following words may be used:</p>  <pre>   gestern              -0:0:0:1:0:0:0
   heute                0:0:0:0:0:0:0
   morgen               +0:0:0:1:0:0:0
   übermorgen           +0:0:0:2:0:0:0
    </pre> <p>Words that set only the time of day are similar to the English words 'noon' or 'midnight'.</p> <p>The following words may be used:</p>  <pre>   mittag               12:00:00
   mitternacht          00:00:00
    </pre> <p>Words that set the entire time and date (relative to the current time and date) are also available.</p> <p>In English, the word 'now' is one of these.</p> <p>The following words may be used:</p>  <pre>   jetzt                0:0:0:0:0:0:0
    </pre> </dd> 
<dt><b>Hour/Minute/Second separators</b></dt> 
<dd>When specifying the time of day, the most common separator is a colon (:) which can be used for both separators. <p>Some languages use different pairs. For example, French allows you to specify the time as 13h30:20, so it would use the following pairs:</p>  <pre>   : :
   h :
    </pre> <p>The first column is the hour-minute separator and the second column is the minute-second separator. Both are perl regular expressions. When creating a new translation, be aware that regular expressions with utf-8 characters may be tricky. For example, don't include the expression '[x]' where 'x' is a utf-8 character.</p> <p>A pair of colons is ALWAYS allowed for all languages. If a language allows additional pairs, they are listed here:</p>  <pre>   Not defined in this language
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
