---
title: "Date::Manip::Base(3)"
name: "date-manip-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-base/"
description: "Date::Manip::Base – Base methods for date manipulation"
---

<p>Date::Manip::Base – Base methods for date manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>   use Date::Manip::Base;
   $dmb = new Date::Manip::Base;</code></pre><h2>DESCRIPTION</h2>
<p>The Date::Manip package of modules consists of several modules for doing high level date operations with full error checking and a lot of flexibility.</p>
<p>The high level operations, though intended to be used in most situations, have a lot of overhead associated with them. As such, a number of the most useful low level routines (which the high level routines use to do much of the real work) are included in this module and are available directly to users.</p>
<p>These low level routines are powerful enough that they can be used independent of the high level routines and perform useful (though much simpler) operations. They are also significantly faster than the high level routines.</p>
<p>These routines do little error checking on input. Invalid data will result in meaningless results. If you need error checking, you must call the higher level Date::Manip routines instead of these.</p>
<p>These routines also ignore all effects of time zones and daylight saving time. One way to think of these routines is working with times and dates in the GMT time zone.</p> <h2>BASE METHODS</h2>
<p>This class inherits several base methods from the Date::Manip::Obj class. Please refer to the documentation for that class for a description of those methods.</p>
<dl> 
<dt><b>err</b></dt> 
 
<dt><b>new</b></dt> 
 
<dt><b>new_config</b></dt> 
<dd>Please refer to the Date::Manip::Obj documentation for these methods.</dd> 
<dt><b>config</b></dt> 
<dd> <pre>   $dmb-&gt;config($var1,$val1,$var2,$val2,...);
    </pre> <p>This will set the value of any configuration variable. Please refer to the Date::Manip::Config manual for a list of all configuration variables and their description.</p> </dd>
</dl> <h2>DATE METHODS</h2>
<p>In all of the following method descriptions, the following variables are used:</p>
<dl> 
<dt><b>$date</b><b></b></dt> 
<dd>This is a list reference containing a full date and time:  <pre>   [$y, $m, $d, $h, $mn, $s]
    </pre> </dd> 
<dt><b>$ymd</b><b></b></dt> 
<dd>A list reference containing only the date portion:  <pre>   [$y, $m, $d]
    </pre> </dd> 
<dt><b>$hms</b><b></b></dt> 
<dd>A list reference containing only the time portion:  <pre>   [$h, $mn, $s]
    </pre> </dd> 
<dt><b>$delta</b><b></b></dt> 
<dd>A list containing a full delta (an amount of time elapsed, or a duration):  <pre>   [$dy, $dm, $dw, $dd, $dh, $dmn, $ds]
    </pre> </dd> 
<dt><b>$time</b><b></b></dt> 
<dd>A list reference containing the hour/minute/second portion of a delta:  <pre>   [$dh, $dmn, $ds]
    </pre> </dd> 
<dt><b>$offset</b><b></b></dt> 
<dd>A list containing a time zone expressed as an offset:  <pre>   [ $offh, $offm, $offs ]
    </pre> <p>Although this module does not make use of timezone information, a few of the functions perform operations on time zone offsets, primarily because these operations are needed in the higher level modules.</p> </dd>
</dl>
<p>The elements &quot;($y, $m, $d, $h, $mn, $s)&quot; are all numeric. In most of the routines described below, no error checking is done on the input. $y should be between 1 and 9999, $m between 1 and 12, $d between 1 and 31, $h should be between 0 and 23, $mn and $s between 0 and 59.</p>
<p>$hms can be between 00:00:00 and 24:00:00, but an $offset must be between -23:59:59 and +23:59:59.</p>
<p>Years are not translated to 4 digit years, so passing in a year of &quot;04&quot; will be equivalent to &quot;0004&quot;, NOT &quot;2004&quot;.</p>
<p>The elements &quot;($dy, $dm, $dw, $dd, $dh, $dmn, $ds)&quot; are all numeric, but can be positive or negative. They represent an elapsed amount of time measured in years, months, weeks, etc.</p>
<p>Since no error checking is done, passing in &quot;($y,$m,$d) = (2004,2,31)&quot; will NOT trigger an error, even though February does not have 31 days. Instead, some meaningless result will be returned.</p>
<dl> 
<dt><b>calc_date_date</b></dt> 
 
<dt><b>calc_date_days</b></dt> 
 
<dt><b>calc_date_delta</b></dt> 
 
<dt><b>calc_date_time</b></dt> 
 
<dt><b>calc_time_time</b></dt> 
<dd>These are all routines for doing simple date and time calculations. As mentioned above, they ignore all affects of time zones and daylight saving time. <p>The following methods are available:</p>  <pre>   $time = $dmb-&gt;calc_date_date($date1,$date2);
    </pre> <p>This take two dates and determine the amount of time between them.</p>  <pre>   $date = $dmb-&gt;calc_date_days($date,$n [,$subtract]);
   $ymd  = $dmb-&gt;calc_date_days($ymd,$n [,$subtract]);
    </pre> <p>This returns a date $n days later (if &quot;$n&gt;0&quot;) or earlier (if &quot;$n&lt;0&quot;) than the date passed in. If $subtract is passed in, the sign of $n is reversed.</p>  <pre>   $date = $dmb-&gt;calc_date_delta($date,$delta [,$subtract]);
    </pre> <p>This take a date and add the given delta to it (or subtract the delta if $subtract is non-zero).</p>  <pre>   $date = $dmb-&gt;calc_date_time($date,$time [,$subtract]);
    </pre> <p>This take a date and add the given time to it (or subtract the time if $subtract is non-zero).</p>  <pre>   $time = $dmb-&gt;calc_time_time(@time1,@time2 [,$subtract]);
    </pre> <p>This take two times and add them together (or subtract the second from the first if $subtract is non-zero).</p> </dd> 
<dt><b>check</b></dt> 
 
<dt><b>check_time</b></dt> 
<dd> <pre>   $valid = $dmb-&gt;check($date);
   $valid = $dmb-&gt;check_time($hms);
    </pre> <p>This tests a list of values to see if they form a valid date or time ignoring all time zone affects. The date/time would be valid in GMT, but perhaps not in all time zones.</p> <p>1 is returned if the the fields are valid, 0 otherwise.</p> <p>$hms is in the range 00:00:00 to 24:00:00.</p> </dd> 
<dt><b>cmp</b></dt> 
<dd> <pre>   $flag = $dmb-&gt;cmp($date1,$date2);
    </pre> <p>Returns -1, 0, or 1 if date1 is before, the same as, or after date2.</p> </dd> 
<dt><b>day_of_week</b></dt> 
<dd> <pre>   $day = $dmb-&gt;day_of_week($date);
   $day = $dmb-&gt;day_of_week($ymd);
    </pre> <p>Returns the day of the week (1 for Monday, 7 for Sunday).</p> </dd> 
<dt><b>day_of_year</b></dt> 
<dd> <pre>   $day = $dmb-&gt;day_of_year($ymd);
   $day = $dmb-&gt;day_of_year($date);
    </pre> <p>In the first case, returns the day of the year (1 to 366) for &quot;($y, $m, $d)&quot;. In the second case, it returns a fractional day (1.0 &lt;= $day &lt; 367.0). For example, day 1.5 falls on Jan 1, at noon. The somewhat non-intuitive answer (1.5 instead of 0.5) is to make the two forms return numerically equivalent answers for times of 00:00:00 . You can look at the integer part of the number as being the day of the year, and the fractional part of the number as the fraction of the day that has passed at the given time.</p> <p>The inverse operations can also be done:</p>  <pre>   $ymd   = $dmb-&gt;day_of_year($y,$day);
   $date  = $dmb-&gt;day_of_year($y,$day);
    </pre> <p>If $day is an integer, the year, month, and day is returned. If $day is a floating point number, it returns the year, month, day, hour, minutes, and decimal seconds.</p> <p>$day must be greater than or equal to 1 and less than 366 on non-leap years or 367 on leap years.</p> </dd> 
<dt><b>days_in_month</b></dt> 
<dd> <pre>   $days = $dmb-&gt;days_in_month($y,$m);
    </pre> <p>Returns the number of days in the month.</p>  <pre>   @days = $dmb-&gt;days_in_month($y,0);
    </pre> <p>Returns a list of 12 elements with the days in each month of the year.</p> </dd> 
<dt><b>days_in_year</b></dt> 
<dd> <pre>   $days = $dmb-&gt;days_in_year($y);
    </pre> <p>Returns the number of days in the year (365 or 366)</p> </dd> 
<dt><b>days_since_1BC</b></dt> 
<dd> <pre>   $days = $dmb-&gt;days_since_1BC($date);
   $days = $dmb-&gt;days_since_1BC($ymd);
    </pre> <p>Returns the number of days since Dec 31, 1BC. Since the calendar has changed a number of times, the number returned is based on the current calendar projected backwards in time, and in no way reflects a true number of days since then. As such, the result is largely meaningless, except when called twice as a means of determining the number of days separating two dates.</p> <p>The inverse operation is also available:</p>  <pre>   $ymd = $dmb-&gt;days_since_1BC($days);
    </pre> <p>Returns the date $days since Dec 31, 1BC. So day 1 is Jan 1, 0001.</p> </dd> 
<dt><b>leapyear</b></dt> 
<dd> <pre>   $flag = $dmb-&gt;leapyear($y);
    </pre> <p>Returns 1 if the argument is a leap year.</p> </dd> 
<dt><b>nth_day_of_week</b></dt> 
<dd> <pre>   $ymd = $dmb-&gt;nth_day_of_week($y,$n,$dow);
    </pre> <p>Returns the $nth occurrence of $dow (1 for Monday, 7 for Sunday) in the year. $n must be between 1 and 53 or -1 through -53.</p>  <pre>   $ymd = $dmb-&gt;nth_day_of_week($y,$n,$dow,$m);
    </pre> <p>Returns the $nth occurrence of $dow in the given month. $n must be between 1 and 5 or it can be -1 through -5.</p> <p>In all cases, nothing is returned if $n is beyond the last actual result (i.e. the 5th Sunday in a month with only four Sundays).</p> </dd> 
<dt><b>secs_since_1970</b></dt> 
<dd> <pre>   $secs = $dmb-&gt;secs_since_1970($date);
    </pre> <p>Returns the number of seconds since Jan 1, 1970 00:00:00 (negative if date is earlier).</p>  <pre>   $date = $dmb-&gt;secs_since_1970($secs);
    </pre> <p>Translates number of seconds into a date.</p> </dd> 
<dt><b>split</b></dt> 
 
<dt><b>join</b></dt> 
<dd>The split and join functions are used to take a string containing a common type of time data and split it into a list of fields. The join function takes the list and forms it into a string. <p>The general format for these is:</p>  <pre>  $obj    = $dmb-&gt;split($type,$string,\%opts);
  $string = $dmb-&gt;join($type,$obj,\%opts);
    </pre> <p>An older format is also supported:</p>  <pre>  $obj    = $dmb-&gt;split($type,$string,[$no_normalize]);
  $string = $dmb-&gt;join($type,$obj,[$no_normalize]);
    </pre> <p>but this is deprecated and will be removed in Date::Manip 7.00. These are equivalent to:</p>  <pre>  $obj    = $dmb-&gt;split($type,$string,{ 'nonorm' =&gt; $no_normalize });
  $string = $dmb-&gt;join($type,$obj,{ 'nonorm' =&gt; $no_normalize });
    </pre> <p>The value of $type determines what type of join/split operation occurs.</p> <p>Rudimentary error checking is performed with both of these functions and undef is returned in the case of any error. No error checking is done on the specific values.</p> </dd>
</dl> <dl> 
<dt><b>$type</b><b> = 'date'</b></dt> 
<dd> <pre>   $date = $dmb-&gt;split(&quot;date&quot;,$string);
   $string = $dmb-&gt;join(&quot;date&quot;,$date);
    </pre> <p>This splits a string containing a date or creates one from a list reference. The string split must be of one of the forms:</p>  <pre>   YYYYMMDDHH:MN:SS
   YYYYMMDDHHMNSS
   YYYY-MM-DD-HH:MN:SS
    </pre> <p>The string formed by join is one of the above, depending on the value of the Printable config variable. The default format is YYYYMMDDHH:MN:SS, but if Printable is set to 1, YYYYMMDDHHMNSS is produced, and if Printable is set to 2, the YYYY-MM-DD-HH:MN:SS form is produced.</p> </dd> 
<dt><b>$type</b><b> = 'hms'</b></dt> 
<dd> <pre>   $hms = $dmb-&gt;split(&quot;hms&quot;,$string);
   $string = $dmb-&gt;join(&quot;hms&quot;,$hms);
    </pre> <p>This works with the hours, minutes, and seconds portion of a date.</p> <p>When splitting a string, the string can be of any of the forms:</p>  <pre>   H
   H:MN
   H:MN:SS
   HH
   HHMN
   HHMNSS
    </pre> <p>Here, H is a 1 or 2 digit representation of the hours but HH (and all other fields) are two digit representations.</p> <p>The string formed by the join function will always be of the form HH:MN:SS.</p> <p>The time must be between 00:00:00 and 24:00:00.</p> </dd> 
<dt><b>$type</b><b> = 'offset'</b></dt> 
<dd> <pre>   $offset = $dmb-&gt;split(&quot;offset&quot;,$string);
   $string = $dmb-&gt;join(&quot;offset&quot;,$offset);
    </pre> <p>An offset string should have a sign (though it is optional if it is positive) and is any of the forms:</p>  <pre>   +H
   +H:MN
   +H:MN:SS
   +HH
   +HHMN
   +HHMNSS
    </pre> <p>Here, H is a 1 or 2 digit representation of the hours. All other fields are two digit representations.</p> <p>The string formed by the join function will always be of the form +HH:MN:SS.</p> <p>The offset must be between -23:59:59 and +23:59:59 .</p> </dd> 
<dt><b>$type</b><b> = 'time'</b></dt> 
<dd> <pre>   $time = $dmb-&gt;split(&quot;time&quot;,$string,\%opts]);
   $string = $dmb-&gt;join(&quot;time&quot;,$time,\%opts);
    </pre> <p>The only option supported is:</p>  <pre>   'nonorm'   0/1
    </pre> <p>This works with an amount of time in hours, minutes, and seconds. The string is of the format:</p>  <pre>   +H:MN:S
    </pre> <p>where all signs are optional. The returned value (whether a list reference from the split function, or a string from the join function) will have all fields normalized unless &quot;no_norm&quot; is true.</p> </dd> 
<dt><b>$type</b><b> = 'delta'</b></dt> 
<dd> <pre>   $delta = $dmb-&gt;split(&quot;delta&quot;,$string,\%opts);
   $string = $dmb-&gt;join(&quot;delta&quot;,$delta,\%opts);
    </pre> <p>Options recognized are:</p>  <pre>  mode     : standard/business
  nonorm   : 0/1
  type     : exact/semi/approx/estimated
    </pre> <p>A second format is also supported, but is deprecated and will be removed in Date::Manip 7.0.</p>  <pre>   $delta = $dmb-&gt;split(&quot;business&quot;,$string,\%opts);
   $string = $dmb-&gt;join(&quot;business&quot;,$delta,\%opts);
    </pre> <p>These are equivalent to using 'delta' with an option of &quot;'mode' =&quot; 'business'&gt;.</p> <p>These split a string containing a delta, or create a string containing one using the rules described in the Date::Manip::Delta documentation.</p> <p>The string that can be split is of the form:</p>  <pre>  Y:M:W:D:H:MN:S
    </pre> <p>Any field may have a sign, but they are optional.</p> <p>Fields may be omitted entirely. For example:</p>  <pre>  D:H:MN:S
  D:::S
    </pre> <p>are both valid.</p> <p>The string or list output is normalized unless the <b>nonorm</b> option is passed in.</p> <p>The type of the delta (which determines how it will be normalized) will be automatically determined if not specified. The type will default to the value given in the table below based on the FIRST condition that is true.</p>  <pre>   default_type  condition
   estimated     any field is a non-integer
   approx        any of the approximate fields are non-zero
   semi          any of the semi-exact fields are non-zero
   exact         only the exact fields are non-zero
    </pre> </dd>
</dl> 
<dl> 
<dt><b>week1_day1</b></dt> 
<dd> <pre>   $ymd = $dmb-&gt;week1_day1($y);
    </pre> <p>This returns the date of the 1st day of the 1st week in the given year.</p> <p>Note that this uses the config variable Week1ofYear (and possibly FirstDay) to define when the first week begins, so refer to them for more information. Also note that it depending on the value of these two variables, the date of the 1st day of the 1st week might actually be in the previous year.</p> </dd> 
<dt><b>weeks_in_year</b></dt> 
<dd> <pre>   $w = $dmb-&gt;weeks_in_year($y);
    </pre> <p>This returns the number of ISO 8601 weeks in the year. It will always be 52 or 53.</p> </dd> 
<dt><b>week_of_year</b></dt> 
<dd> <pre>   ($y,$w) = $dmb-&gt;week_of_year($date);
   ($y,$w) = $dmb-&gt;week_of_year($ymd);
    </pre> <p>This returns the week number (1-53) of the given date and the year that it falls in. Since the ISO 8601 definition of a week is used, the year returned is not necessarily the one passed in (it may differ for the first or last week of the year).</p> <p>The inverse operation is also available:</p>  <pre>   $ymd = $dmb-&gt;week_of_year($y,$w);
    </pre> <p>which returns the first day of the given week.</p> <p>Note that this uses the config variable Week1ofYear (and possibly FirstDay) to define when the first week begins, so refer to them for more information.</p> </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>None known.</p> <h2>BUGS AND QUESTIONS</h2>
<p>Please refer to the Date::Manip::Problems documentation for information on submitting bug reports or questions to the author.</p> <h2>SEE ALSO</h2>
<p>Date::Manip - main module documentation</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
