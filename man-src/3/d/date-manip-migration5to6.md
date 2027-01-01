---
title: "Date::Manip::Migration5to6(3)"
name: "date-manip-migration5to6"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-migration5to6/"
description: "Date::Manip::Migration5to6 – how to upgrade from 5.xx to 6.00"
---

<p>Date::Manip::Migration5to6 – how to upgrade from 5.xx to 6.00</p> <h2>SYNOPSIS</h2>
<p>When upgrading from Date::Manip 5.xx to 6.00, a few changes may be necessary to your scripts.</p><p>The Date::Manip::Changes5to6 document lists in more detail the ways in which Date::Manip changed, but very few of these actually entail changes to your script.</p><p>It should be noted that once the changes are made to your script, it will no longer run correctly in 5.xx.</p><h2>NECESSARY AND SUGGESTED CHANGES</h2>
<p>The following changes are necessary, or strongly suggested:</p>
<dl> 
<dt><b>Reading config files with Date_Init</b></dt> 
<dd>If you use Date_Init to read any config files (if you do business mode calculations, you probably do), you should remove all of the following config variables from your call to Date_Init:  <pre>   GlobalCnf=FILE
   PersonalCnf=FILE
   PathSep=*
   IgnoreGlobalCnf=*
   PersonalCnfPath=*
    </pre> <p>and replace them with:</p>  <pre>   ConfigFile=FILE
    </pre> <p>where FILE is now the full path to a config file. Also, the ConfigFile argument should be the first argument in Date_Init.</p> </dd> 
<dt><b>Date_ConvTZ</b></dt> 
<dd>The Date_ConvTZ function has changed. It should now take 3 arguments:  <pre>   $date = Date_ConvTZ($date,$from,$to);
    </pre> <p>If $from is not given, it defaults to the local time zone. If $to is not given, it defaults to the local time zone.</p> <p>The date is converted from the $from time zone into the $to time zone. Both should be any time zone (or alias) supported by Date::Manip.</p> <p>The old $errlevel argument is no longer handled.</p> </dd> 
<dt><b>ConvTZ and TZ config variables</b></dt> 
<dd>If you use either the ConvTZ or TZ config variables, you should replace them with either SetDate or ForceDate. See the Date::Manip::Config document for information. <p>The TZ variable will continue to work until Dec 2015 at which point it will be removed.</p> </dd> 
<dt><b>Other deprecated config variables</b></dt> 
<dd>The following config variables have been deprecated, but will continue to function (though they will be removed at a future date):  <pre>   TZ           (removed Mar 2016)
    </pre> <p>The following variables have been removed. If you use any of them, you may need to modify your scripts:</p>  <pre>   IntCharSet
   GlobalCnf
   PersonalCnf
   PathSep
   IgnoreGlobalCnf
   PersonalCnfPath
   ConvTZ
   Internal
   TodayIsMidnight
   DeltaSigns
   UpdateCurrTZ
   ResetWorkdDay
    </pre> </dd> 
<dt><b>today, yesterday, tomorrow</b></dt> 
<dd>If you parse the strings &quot;today&quot;, &quot;yesterday&quot;, or &quot;tomorrow&quot; in order to get the time now, or 24 hours in the past/future, this will no longer work. These strings now refer strictly to the date (so &quot;today&quot; is the current day at midnight, &quot;yesterday&quot; is the previous day at midnight, etc.). <p>To get the time now, 24 hours ago, or 24 hours in the future, you would need to parse the strings &quot;now&quot;, &quot;-24:00:00&quot;, or &quot;+24:00:00&quot; respectively.</p> </dd> 
<dt><b>Do not use Memoize</b></dt> 
<dd>In 5.xx, it was documented that you could use the module Memoize to speed up Date::Manip, especially when sorting dates. <p>This information is no longer accurate. Using Memoize in conjunction with Date::Manip should have little impact on performance, and may lead to incorrect results, especially if you change config variables.</p> <p>Please refer to &quot;GENERAL CHANGES&quot; in Date::Manip::Changes5to6 for more information.</p> </dd>
</dl>
<p>If you find other instances where it is necessary to modify your script, please email me so that I can add that information to this document.</p> <h2>BUGS AND QUESTIONS</h2>
<p>Please refer to the Date::Manip::Problems documentation for information on submitting bug reports or questions to the author.</p> <h2>SEE ALSO</h2>
<p>Date::Manip - main module documentation</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
