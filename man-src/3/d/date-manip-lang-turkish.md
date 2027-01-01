---
title: "Date::Manip::Lang::turkish(3)"
name: "date-manip-lang-turkish"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-lang-turkish/"
description: "Date::Manip::Lang::turkish – Turkish language support."
---

<p>Date::Manip::Lang::turkish – Turkish language support.</p> <h2>SYNOPSIS</h2>
<p>This module contains a list of words and expressions supporting the language. It is not intended to be used directly (other Date::Manip modules will load it as needed).</p><h2>LANGUAGE EXPRESSIONS</h2>
<p>The following is a list of all language words and expressions used to write times and/or dates.</p>
<p>All strings are case insensitive.</p>
<dl> 
<dt><b>Month names and abbreviations</b></dt> 
<dd>When writing out the name of the month, several different variations may exist including full names and abbreviations. <p>The following month names may be used:</p>  <pre>   ocak
   şubat
   subat
   þubat
   mart
   nisan
   mayıs
   mayis
   mayýs
   mayys
   haziran
   temmuz
   ağustos
   agustos
   aðustos
   aoustos
   eylül
   eylul
   ekim
   kasım
   kasim
   kasým
   kasym
   aralık
   aralik
   aralýk
   aralyk
    </pre> <p>The following abbreviations may be used:</p>  <pre>   oca
   şub
   sub
   þub
   mar
   nis
   may
   haz
   tem
   ağu
   agu
   aðu
   aou
   eyl
   eki
   kas
   ara
    </pre> </dd> 
<dt><b>Day names and abbreviations</b></dt> 
<dd>When writing out the name of the day, several different variations may exist including full names and abbreviations. <p>The following day names may be used:</p>  <pre>   pazartesi
   salı
   sali
   salý
   saly
   çarşamba
   carsamba
   Çarşamba
   çarþamba
   perşembe
   persembe
   perþembe
   cuma
   cumartesi
   pazar
    </pre> <p>The following abbreviations may be used:</p>  <pre>   pzt
   pts
   sal
   çar
   car
   çrş
   crs
   çrþ
   per
   prş
   prs
   prþ
   cum
   cts
   cmt
   paz
    </pre> <p>The following short (1-2 characters) abbreviations may be used:</p>  <pre>   Pt
   S
   Ç
   Cr
   Pr
   C
   Ct
   P
    </pre> </dd> 
<dt><b>Delta field names</b></dt> 
<dd>These are the names (and abbreviations) for the fields in a delta. There are 7 fields: years, months, weeks, days, hours, minutes, seconds. <p>The names and abbreviations for these fields are:</p>  <pre>   yil
   y
   ay
   a
   hafta
   h
   gun
   g
   saat
   s
   dakika
   dak
   d
   saniye
   sn
    </pre> </dd> 
<dt><b>Morning/afternoon times</b></dt> 
<dd>This is a list of expressions use to designate morning or afternoon time when a time is entered as a 12-hour time rather than a 24-hour time. For example, in English, the time &quot;17:00&quot; could be specified as &quot;5:00 PM&quot;. <p>Morning and afternoon time may be designated by the following sets of words:</p>  <pre>   ögleden önce
   ogleden once
   öğleden sonra
   ogleden sonra
    </pre> </dd> 
<dt><b>Each or every</b></dt> 
<dd>There are a list of words that specify every occurrence of something. These are used in the following phrases:  <pre>   EACH Monday
   EVERY Monday
   EVERY month
    </pre> <p>The following words may be used:</p>  <pre>   her
    </pre> </dd> 
<dt><b>Next/Previous/Last occurrence</b></dt> 
<dd>There are a list of words that may be used to specify the next, previous, or last occurrence of something. These words could be used in the following phrases:  <pre>   NEXT week
   LAST Tuesday
   PREVIOUS Tuesday
   LAST day of the month
    </pre> <p>The following words may be used:</p> <p>Next occurrence:</p>  <pre>   gelecek
   sonraki
    </pre> <p>Previous occurrence:</p>  <pre>   onceki
   önceki
    </pre> <p>Last occurrence:</p>  <pre>   son
   sonuncu
    </pre> </dd> 
<dt><b>Delta words for going forward/backward in time</b></dt> 
<dd>When parsing deltas, there are words that may be used to specify the the delta will refer to a time in the future or to a time in the past (relative to some date). In English, for example, you might say:  <pre>   IN 5 days
   5 days AGO
    </pre> <p>The following words may be used to specify deltas that refer to dates in the past or future respectively:</p>  <pre>   gecmis
   geçmiş
   gecen
   geçen
   gelecek
   sonra
    </pre> </dd> 
<dt><b>Business mode</b></dt> 
<dd>This contains two lists of words which can be used to specify a standard (i.e. non-business) delta or a business delta. <p>Previously, it was used to tell whether the delta was approximate or exact, but now this list is not used except to force the delta to be standard.</p> <p>The following words may be used:</p>  <pre>   tam
   yaklasik
   yaklaşık
    </pre> <p>The following words may be used to specify a business delta:</p>  <pre>   is
   iş
   çalışma
   calisma
    </pre> </dd> 
<dt><b>Numbers</b></dt> 
<dd>Numbers may be spelled out in a variety of ways. The following sets correspond to the numbers from 1 to 53:  <pre>   bir
   ilk
   birinci
   iki
   ikinci
   üç
   uc
   üçüncü
   ucuncu
   dört
   dort
   dördüncü
   dorduncu
   beş
   bes
   beşinci
   besinci
   altı
   alti
   altıncı
   yedi
   yedinci
   sekiz
   sekizinci
   dokuz
   dokuzuncu
   on
   onuncu
   on bir
   on birinci
   on iki
   on ikinci
   on üç
   on uc
   on üçüncü
   on ucuncu
   on dört
   on dort
   on dördüncü
   on dorduncu
   on beş
   on bes
   on beşinci
   on besinci
   on altı
   on alti
   on altıncı
   on yedi
   on yedinci
   on sekiz
   on sekizinci
   on dokuz
   on dokuzuncu
   yirmi
   yirminci
   yirmi bir
   yirminci birinci
   yirmi iki
   yirminci ikinci
   yirmi üç
   yirmi uc
   yirminci üçüncü
   yirminci ucuncu
   yirmi dört
   yirmi dort
   yirminci dördüncü
   yirminci dorduncu
   yirmi beş
   yirmi bes
   yirminci beşinci
   yirminci besinci
   yirmi altı
   yirmi alti
   yirminci altıncı
   yirmi yedi
   yirminci yedinci
   yirmi sekiz
   yirminci sekizinci
   yirmi dokuz
   yirminci dokuzuncu
   otuz
   otuzuncu
   otuz bir
   otuz birinci
   otuz iki
   otuz ikinci
   otuz üç
   otuz uc
   otuz üçüncü
   otuz ucuncu
   otuz dört
   otuz dort
   otuz dördüncü
   otuz dorduncu
   otuz beş
   otuz bes
   otuz beşinci
   otuz besinci
   otuz altı
   otuz alti
   otuz altıncı
   otuz yedi
   otuz yedinci
   otuz sekiz
   otuz sekizinci
   otuz dokuz
   otuz dokuzuncu
   kırk
   kirk
   kırkıncı
   kirkinci
   kırk bir
   kirk bir
   kırk birinci
   kirk birinci
   kırk iki
   kirk iki
   kırk ikinci
   kirk ikinci
   kırk üç
   kirk uc
   kırk üçüncü
   kirk ucuncu
   kırk dört
   kirk dort
   kırk dördüncü
   kirk dorduncu
   kırk beş
   kirk bes
   kırk beşinci
   kirk besinci
   kırk altı
   kirk alti
   kırk altıncı
   kirk altıncı
   kırk yedi
   kirk yedi
   kırk yedinci
   kirk yedinci
   kırk sekiz
   kirk sekiz
   kırk sekizinci
   kirk sekizinci
   kırk dokuz
   kirk dokuz
   kırk dokuzuncu
   kirk dokuzuncu
   elli
   ellinci
   elli bir
   elli birinci
   elli iki
   elli ikinci
   elli üç
   elli uc
   elli üçüncü
   elli ucuncu
    </pre> </dd> 
<dt><b>Ignored words</b></dt> 
<dd>In writing out dates in common forms, there are a number of words that are typically not important. <p>There is frequently a word that appears in a phrase to designate that a time is going to be specified next. In English, you would use the word AT in the example:</p>  <pre>   December 3 at 12:00
    </pre> <p>The following words may be used:</p>  <pre>   saat
    </pre> <p>Another word is used to designate one member of a set. In English, you would use the words IN or OF:</p>  <pre>   1st day OF December
   1st day IN December
    </pre> <p>The following words may be used:</p>  <pre>   of
    </pre> <p>Another word is use to specify that something is on a certain date. In English, you would use ON:</p>  <pre>   ON July 5th
    </pre> <p>The following words may be used:</p>  <pre>   on
    </pre> </dd> 
<dt><b>Words that set the date, time, or both</b></dt> 
<dd>There are some words that can be used to specify a date, a time, or both relative to now. <p>Words that set the date are similar to the English words 'yesterday' or 'tomorrow'. These are specified as a delta which is added to the current time to get a date. The time is NOT set however, so the delta is only partially used (it should only include year, month, week, and day fields).</p> <p>The following words may be used:</p>  <pre>   bugun                0:0:0:0:0:0:0
   bugün                0:0:0:0:0:0:0
   dun                  -0:0:0:1:0:0:0
   dün                  -0:0:0:1:0:0:0
   yarin                +0:0:0:1:0:0:0
   yarın                +0:0:0:1:0:0:0
    </pre> <p>Words that set only the time of day are similar to the English words 'noon' or 'midnight'.</p> <p>The following words may be used:</p>  <pre>   gece yarisi          00:00:00
   gece yarısı          00:00:00
   oglen                12:00:00
   yarim                12:30:00
   yarım                12:30:00
   öğlen                12:00:00
    </pre> <p>Words that set the entire time and date (relative to the current time and date) are also available.</p> <p>In English, the word 'now' is one of these.</p> <p>The following words may be used:</p>  <pre>   simdi                0:0:0:0:0:0:0
   şimdi                0:0:0:0:0:0:0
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
