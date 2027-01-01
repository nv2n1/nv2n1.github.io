---
title: "Date::Manip::Lang::norwegian(3)"
name: "date-manip-lang-norwegian"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-lang-norwegian/"
description: "Date::Manip::Lang::norwegian – Norwegian language support."
---

<p>Date::Manip::Lang::norwegian – Norwegian language support.</p> <h2>SYNOPSIS</h2>
<p>This module contains a list of words and expressions supporting the language. It is not intended to be used directly (other Date::Manip modules will load it as needed).</p><h2>LANGUAGE EXPRESSIONS</h2>
<p>The following is a list of all language words and expressions used to write times and/or dates.</p>
<p>All strings are case insensitive.</p>
<dl> 
<dt><b>Month names and abbreviations</b></dt> 
<dd>When writing out the name of the month, several different variations may exist including full names and abbreviations. <p>The following month names may be used:</p>  <pre>   januar
   februar
   mars
   april
   mai
   juni
   juli
   august
   september
   oktober
   november
   desember
    </pre> <p>The following abbreviations may be used:</p>  <pre>   jan
   feb
   mar
   mars
   apr
   april
   mai
   jun
   juni
   jul
   juli
   aug
   sep
   okt
   nov
   des
    </pre> </dd> 
<dt><b>Day names and abbreviations</b></dt> 
<dd>When writing out the name of the day, several different variations may exist including full names and abbreviations. <p>The following day names may be used:</p>  <pre>   mandag
   tirsdag
   onsdag
   torsdag
   fredag
   lørdag
   loerdag
   søndag
   soendag
    </pre> <p>The following abbreviations may be used:</p>  <pre>   man
   ma
   tir
   ti
   ons
   on
   tor
   to
   fre
   fr
   lør
   loer
   lø
   søn
   soen
   sø
    </pre> <p>The following short (1-2 characters) abbreviations may be used:</p>  <pre>   m
   ti
   o
   to
   f
   l
   s
    </pre> </dd> 
<dt><b>Delta field names</b></dt> 
<dd>These are the names (and abbreviations) for the fields in a delta. There are 7 fields: years, months, weeks, days, hours, minutes, seconds. <p>The names and abbreviations for these fields are:</p>  <pre>   aar
   år
   å
   aa
   maaneder
   måneder
   måned
   mnd
   maaned
   mnd
   uker
   uke
   uk
   ukr
   u
   dager
   dag
   d
   timer
   time
   t
   minutter
   minutt
   min
   m
   sekunder
   sekund
   sek
   s
    </pre> </dd> 
<dt><b>Morning/afternoon times</b></dt> 
<dd>This is a list of expressions use to designate morning or afternoon time when a time is entered as a 12-hour time rather than a 24-hour time. For example, in English, the time &quot;17:00&quot; could be specified as &quot;5:00 PM&quot;. <p>Morning and afternoon time may be designated by the following sets of words:</p>  <pre>   FM
   EM
    </pre> </dd> 
<dt><b>Each or every</b></dt> 
<dd>There are a list of words that specify every occurrence of something. These are used in the following phrases:  <pre>   EACH Monday
   EVERY Monday
   EVERY month
    </pre> <p>The following words may be used:</p>  <pre>   hver
    </pre> </dd> 
<dt><b>Next/Previous/Last occurrence</b></dt> 
<dd>There are a list of words that may be used to specify the next, previous, or last occurrence of something. These words could be used in the following phrases:  <pre>   NEXT week
   LAST Tuesday
   PREVIOUS Tuesday
   LAST day of the month
    </pre> <p>The following words may be used:</p> <p>Next occurrence:</p>  <pre>   neste
    </pre> <p>Previous occurrence:</p>  <pre>   forrige
    </pre> <p>Last occurrence:</p>  <pre>   siste
    </pre> </dd> 
<dt><b>Delta words for going forward/backward in time</b></dt> 
<dd>When parsing deltas, there are words that may be used to specify the the delta will refer to a time in the future or to a time in the past (relative to some date). In English, for example, you might say:  <pre>   IN 5 days
   5 days AGO
    </pre> <p>The following words may be used to specify deltas that refer to dates in the past or future respectively:</p>  <pre>   siden
   om
   senere
    </pre> </dd> 
<dt><b>Business mode</b></dt> 
<dd>This contains two lists of words which can be used to specify a standard (i.e. non-business) delta or a business delta. <p>Previously, it was used to tell whether the delta was approximate or exact, but now this list is not used except to force the delta to be standard.</p> <p>The following words may be used:</p>  <pre>   eksakt
   cirka
   omtrent
    </pre> <p>The following words may be used to specify a business delta:</p>  <pre>   arbeidsdag
   arbeidsdager
    </pre> </dd> 
<dt><b>Numbers</b></dt> 
<dd>Numbers may be spelled out in a variety of ways. The following sets correspond to the numbers from 1 to 53:  <pre>   første
   foerste
   en
   andre
   to
   tredje
   tre
   fjerde
   fire
   femte
   fem
   sjette
   seks
   syvende
   syv
   åttende
   aattende
   åtte
   aatte
   niende
   ni
   tiende
   ti
   ellevte
   elleve
   tolvte
   tolv
   trettende
   tretten
   fjortende
   fjorten
   femtende
   femten
   sekstende
   seksten
   syttende
   sytten
   attende
   atten
   nittende
   nitten
   tjuende
   tjue
   tjueførste
   tjuefoerste
   tjueen
   tjueandre
   tjueto
   tjuetredje
   tjuetre
   tjuefjerde
   tjuefire
   tjuefemte
   tjuefem
   tjuesjette
   tjueseks
   tjuesyvende
   tjuesyv
   tjueåttende
   tjueaattende
   tjueåtte
   tjueaatte
   tjueniende
   tjueni
   trettiende
   tretti
   trettiførste
   trettifoerste
   trettien
   trettiandre
   trettito
   trettitredje
   trettitre
   trettifjerde
   trettifire
   trettifemte
   trettifem
   trettisjette
   trettiseks
   trettisyvende
   trettisyv
   trettiåttende
   trettiaattende
   trettiåtte
   trettiaatte
   trettiniende
   trettini
   førtiende
   foertiende
   førti
   foerti
   førtiførste
   foertifoerste
   førtien
   foertien
   førtiandre
   foertiandre
   førtito
   foertito
   førtitredje
   foertitredje
   førtitre
   foertitre
   førtifjerde
   foertifjerde
   førtifire
   foertifire
   førtifemte
   foertifemte
   førtifem
   foertifem
   førtisjette
   foertisjette
   førtiseks
   foertiseks
   førtisyvende
   foertisyvende
   førtisyv
   foertisyv
   førtiåttende
   foertiaattende
   førtiåtte
   foertiaatte
   førtiniende
   foertiniende
   førtini
   foertini
   femtiende
   femti
   femtiførste
   femtifoerste
   femtien
   femtiandre
   femtito
   femtitredje
   femtitre
    </pre> </dd> 
<dt><b>Ignored words</b></dt> 
<dd>In writing out dates in common forms, there are a number of words that are typically not important. <p>There is frequently a word that appears in a phrase to designate that a time is going to be specified next. In English, you would use the word AT in the example:</p>  <pre>   December 3 at 12:00
    </pre> <p>The following words may be used:</p>  <pre>   kl
   kl.
   klokken
    </pre> <p>Another word is used to designate one member of a set. In English, you would use the words IN or OF:</p>  <pre>   1st day OF December
   1st day IN December
    </pre> <p>The following words may be used:</p>  <pre>   første
   foerste
    </pre> <p>Another word is use to specify that something is on a certain date. In English, you would use ON:</p>  <pre>   ON July 5th
    </pre> <p>The following words may be used:</p>  <pre>   på
   paa
    </pre> </dd> 
<dt><b>Words that set the date, time, or both</b></dt> 
<dd>There are some words that can be used to specify a date, a time, or both relative to now. <p>Words that set the date are similar to the English words 'yesterday' or 'tomorrow'. These are specified as a delta which is added to the current time to get a date. The time is NOT set however, so the delta is only partially used (it should only include year, month, week, and day fields).</p> <p>The following words may be used:</p>  <pre>   i dag                0:0:0:0:0:0:0
   i gaar               -0:0:0:1:0:0:0
   i går                -0:0:0:1:0:0:0
   i morgen             +0:0:0:1:0:0:0
    </pre> <p>Words that set only the time of day are similar to the English words 'noon' or 'midnight'.</p> <p>The following words may be used:</p>  <pre>   midnatt              00:00:00
   midt paa dagen       12:00:00
   midt på dagen        12:00:00
    </pre> <p>Words that set the entire time and date (relative to the current time and date) are also available.</p> <p>In English, the word 'now' is one of these.</p> <p>The following words may be used:</p>  <pre>   naa                  0:0:0:0:0:0:0
   nå                   0:0:0:0:0:0:0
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
