---
title: "Date::Calc::Object(3)"
name: "date-calc-object"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-calc-object/"
description: "Date::Calc::Object – Object-oriented add-on for Date::Calc with overloaded operators"
---

<p>Date::Calc::Object – Object-oriented add-on for Date::Calc with overloaded operators</p> <h2>MOTTO</h2>
<p>Make frequent things easy and infrequent or hard things possible</p> <h2>PREFACE</h2>
<p>Note that you do <b>NOT</b> need to &quot;&quot;use Date::Calc qw(...);&quot;&quot; in addition to this module.</p>
<p>Simply</p>

<pre>  use Date::Calc::Object qw(...);
</pre>
<p><b>INSTEAD OF</b></p>

<pre>  use Date::Calc qw(...);
</pre>
<p>with the same &quot;&quot;qw(...)&quot;&quot; as you would with the &quot;Date::Calc&quot; module, and then forget about &quot;Date::Calc::Object&quot; altogether.</p>
<p>The rest of your existing code doesn't change at all.</p>
<p>Note also that in order to create a new date object, you do not need to use</p>

<pre>  $date_object = Date::Calc::Object-&gt;new(...);
</pre>
<p>(but you may), and should use</p>

<pre>  $date_object = Date::Calc-&gt;new(...);
</pre>
<p>instead (saves you some typing and is a trifle faster).</p> <h2>SYNOPSIS</h2>
<h3>Export tags</h3><pre><code>  :all  -  all functions from Date::Calc
  :aux  -  auxiliary functions shift_*
  :ALL  -  both :all and :aux</code></pre><h3>Functions</h3><p>See Date::Calc(3) for a list of available functions.</p><pre><code>  $year                          = shift_year(\@_);
  ($year,$mm,$dd)                = shift_date(\@_);
  ($hrs,$min,$sec)               = shift_time(\@_);
  ($year,$mm,$dd,$hrs,$min,$sec) = shift_datetime(\@_);</code></pre><h3>Methods</h3><pre><code>  $old = Date::Calc-&gt;accurate_mode([FLAG]);
  $old = Date::Calc-&gt;normalized_mode([FLAG]);
  $old = Date::Calc-&gt;number_format([NUMBER|CODEREF]);
  $old = Date::Calc-&gt;delta_format([NUMBER|CODEREF]);  # global default
  $old = Date::Calc-&gt;date_format([NUMBER|CODEREF]);   # global default
  $old = Date::Calc-&gt;language([LANGUAGE]);            # global default - DEPRECATED
  $old = $date-&gt;accurate_mode([FLAG]);           # is global nevertheless!
  $old = $date-&gt;normalized_mode([FLAG]);         # is global nevertheless!
  $old = $date-&gt;number_format([NUMBER|CODEREF]); # is global nevertheless!
  $old = $date-&gt;delta_format([NUMBER|CODEREF]);  # individual override
  $old = $date-&gt;date_format([NUMBER|CODEREF]);   # individual override
  $old = $date-&gt;language([LANGUAGE]);            # individual override
  $flag = $date-&gt;is_delta();
  $flag = $date-&gt;is_date();
  $flag = $date-&gt;is_short(); # i.e., has no time part
  $flag = $date-&gt;is_long();  # i.e., has time part
  $flag = $date-&gt;is_valid();
  $date = Date::Calc-&gt;new([TYPE]);
  $date = Date::Calc-&gt;new([TYPE,]YEAR,MONTH,DAY[,HRS,MIN,SEC]);
  $date = Date::Calc-&gt;new($arrayref);
  $newdate = $somedate-&gt;new([TYPE]);
  $newdate = $somedate-&gt;new([TYPE,]YEAR,MONTH,DAY[,HRS,MIN,SEC]);
  $newdate = $somedate-&gt;new($arrayref);
  $datecopy = $date-&gt;clone();
  $targetdate-&gt;copy($sourcedate);
  $targetdate-&gt;copy($arrayref);
  $targetdate-&gt;copy(@list);
  ($year,$month,$day) = $date-&gt;date([TYPE]);
  ($year,$month,$day) = $date-&gt;date([TYPE,]YEAR,MONTH,DAY[,HRS,MIN,SEC]);
  ($year,$month,$day) = $date-&gt;date($arrayref);
  ([$hrs,$min,$sec])  = $date-&gt;time([TYPE]);
  ($hrs,$min,$sec)    = $date-&gt;time([TYPE,]HRS,MIN,SEC);
  ([$hrs,$min,$sec])  = $date-&gt;time($arrayref);
  ($year,$month,$day,$hrs,$min,$sec) =
      $date-&gt;datetime([TYPE]);
  ($year,$month,$day,$hrs,$min,$sec) =
      $date-&gt;datetime([TYPE,]YEAR,MONTH,DAY[,HRS,MIN,SEC]);
  $date  = Date::Calc-&gt;today([FLAG]);
  $date  = Date::Calc-&gt;now([FLAG]); # shorthand for --+
  $date  = Date::Calc-&gt;today_and_now([FLAG]); # &lt;-----+
  $date  = Date::Calc-&gt;gmtime([time]);    # UTC/GMT
  $date  = Date::Calc-&gt;localtime([time]); # local time
  $delta = Date::Calc-&gt;tzoffset([time]);
  $date  = Date::Calc-&gt;time2date([time]); # UTC/GMT
  $date-&gt;today([FLAG]);         # updates the date part only
  $date-&gt;now([FLAG]);           # updates the time part only
  $date-&gt;today_and_now([FLAG]); # updates both date and time
  $date-&gt;gmtime([time]);        # updates both date and time (UTC/GMT)
  $date-&gt;localtime([time]);     # updates both date and time (local time)
  $delta-&gt;tzoffset([time]);     # updates both date and time
  $date-&gt;time2date([time]);     # updates both date and time (UTC/GMT)
  $time = Date::Calc-&gt;mktime();    # same as "$time = CORE::time();"
  $time = Date::Calc-&gt;date2time(); # same as "$time = CORE::time();"
  $time = $date-&gt;mktime();      # converts into Unix time (local time)
  $time = $date-&gt;date2time();   # converts into Unix time (UTC/GMT)
  $year    = $date-&gt;year([YEAR]);
  $month   = $date-&gt;month([MONTH]);
  $day     = $date-&gt;day([DAY]);
  $hours   = $date-&gt;hours([HRS]);
  $minutes = $date-&gt;minutes([MIN]);
  $seconds = $date-&gt;seconds([SEC]);
  $number = $date-&gt;number([NUMBER|CODEREF]);
  $string = $date-&gt;string([NUMBER|CODEREF][,LANGUAGE]);
  $delta-&gt;normalize(); # renormalizes a delta vector</code></pre><h3>Overloaded Operators</h3><pre><code>  #####################################################
  # Scalar operands are always converted into a delta #
  # vector with that many days, i.e., [1,0,0,SCALAR]  #
  #####################################################</code></pre><h3>Comparison Operators:</h3><pre><code>  if ($date1 &lt;  $date2) { # compares date part only
  if ($date1 &lt;= $date2) { # compares date part only
  if ($date1 &gt;  $date2) { # compares date part only
  if ($date1 &gt;= $date2) { # compares date part only
  if ($date1 == $date2) { # compares date part only
  if ($date1 != $date2) { # compares date part only
  $comp = $date1 &lt;=&gt; $date2; # compares date part only
  if ($date1 lt $date2) { # compares both date and time
  if ($date1 le $date2) { # compares both date and time
  if ($date1 gt $date2) { # compares both date and time
  if ($date1 ge $date2) { # compares both date and time
  if ($date1 eq $date2) { # compares both date and time
  if ($date1 ne $date2) { # compares both date and time
  $comp = $date1 cmp $date2; # compares both date and time</code></pre><p>Note that you can of course also compare two deltas, but not a date and a delta!</p><pre><code>  ##################################################
  # Default TYPE for array refs in comparisons is: #
  # Same as other operand                          #
  ##################################################
  if ([2000,4,1] == $date) {
  if ($today &gt; [2000,4,1]) {
  if ($now ge [2000,3,26,2,0,0]) {
  if ($delta == [18,0,0]) {
  if ($delta == -1) {</code></pre><h3>Plus:</h3><pre><code>  $date2 = $date1 + $delta;
  $date2 = $delta + $date1;
  $date += $delta;
  $this = $date++;
  $next = ++$date;
  $delta3 = $delta1 + $delta2;
  $delta1 += $delta2;
  $delta += $date; # beware of implicit type change!
  $delta++;
  ++$delta;
  #####################################################
  # Default TYPE for array refs in '+' operations is: #
  # Opposite of other operand                         #
  #####################################################
  $date2 = [2000,3,26] + $delta;
  $date2 = $date1 + [+1,0,0];
  $date2 = [0,0,-1] + $date1;
  $date2 = $date1 + 1;
  $date += [0,0,+1];
  $date += 2;
  $delta3 = [1,+1,0,-1] + $delta2;
  $delta3 = $delta1 + [1,0,0,+1];
  $delta3 = $delta1 + 1;
  $delta += [1,0,+1,0];
  $delta += [2000,3,26]; # beware of implicit type change!
  $delta += 7;</code></pre><h3>Unary Minus:</h3><pre><code>  $delta2 = -$delta1;</code></pre><h3>Minus:</h3><pre><code>  $delta = $date2 - $date1;
  $date2 = $date1 - $delta;
  $date -= $delta;
  $date2 -= $date1; # beware of implicit type change!
  $this = $date--;
  $prev = --$date;
  $delta3 = $delta2 - $delta1;
  $delta2 -= $delta1;
  $delta--;
  --$delta;
  #####################################################
  # Default TYPE for array refs in '-' operations is: #
  # Always a date                                     #
  #####################################################
  $delta = $today - [2000,3,26];
  $delta = [2000,4,1] - $date;
  $date2 = [2000,3,26] - $delta;
  $date2 = $date1 - [1,0,0,+7];
  $date2 = $date1 - 7;
  $date -= [1,0,0,+1]; # better add [0,0,-1] instead!
  $date2 -= [2000,3,26]; # beware of implicit type change!
  $date2 -= 1;
  $delta3 = [1,0,+1,0] - $delta1;
  $delta3 = $delta2 - [1,0,0,-1];
  $delta -= [1,0,0,+1];
  $delta -= 7;</code></pre><h3>Miscellaneous Operators:</h3><pre><code>  $string = "$date";
  $string = "$delta";
  print "$date\n";
  print "$delta\n";
  if ($date) { # date is valid
  if ($delta) { # delta is valid
  $days = abs($date);
  $diff = abs($delta); # can be negative!
  $diff = abs(abs($delta)); # always positive</code></pre><h2>DESCRIPTION</h2>
<ul> <li>FLAG <p>&quot;FLAG&quot; is either 0 (for &quot;false&quot;) or 1 (for &quot;true&quot;).</p> <p>In the case of &quot;&quot;accurate_mode()&quot;&quot; and &quot;&quot;normalized_mode()&quot;&quot;, this switches the corresponding mode on and off (see further below for an explanation of what these are).</p> <p>In the case of &quot;&quot;today()&quot;&quot;, &quot;&quot;now()&quot;&quot; and &quot;&quot;today_and_now()&quot;&quot;, a &quot;true&quot; value indicates &quot;GMT&quot; (Greenwich Mean Time), as opposed to local time, which is the default.</p> </li> <li>NUMBER <p>&quot;NUMBER&quot; is a number between 0 and 2 (for &quot;<b>number_format()</b>&quot; and &quot;<b>number()</b>&quot;) or between 0 and 4 (for &quot;<b>delta_format()</b>&quot;, &quot;<b>date_format()</b>&quot; and &quot;<b>string()</b>&quot;), indicating which of the three/five predefined formats, respectively, should be used for converting a date into numeric representation (needed for comparing dates, for instance) or string representation.</p> <p>Format #0 is the default at startup and the simplest of all (and should be fastest to calculate, too).</p> <p>The string representation of dates in format #0 also has the advantage of being sortable in chronological order (and of complying with ISO 8601).</p> <p>(The numeric formats are (trivially) always sortable in chronological order of course.)</p> <p>The other formats are (mostly) increasingly more sophisticated (in terms of esthetics and computation time) with increasing number (except for format #4):</p>  <pre>  Delta number formats (short):
      0    13603
      1    13603
      2    13603
  Delta string formats (short):
      0    '+0+0+13603'
      1    '+0 +0 +13603'
      2    '+0Y +0M +13603D'
      3    '+0 Y +0 M +13603 D'
      4    '(0,0,13603)'
  Date number formats (short):
      0    20010401
      1    730576
      2    730576
  Date string formats (short):
      0    '20010401'
      1    '01-Apr-2001'
      2    'Sun 1-Apr-2001'
      3    'Sunday, April 1st 2001'
      4    '[2001,4,1]'
  Delta number formats (long):
      0    13603.012959
      1    13603.012959
      2    13603.0624884259
  Delta string formats (long):
      0    '+0+0+13603+1+29+59'
      1    '+0 +0 +13603 +1 +29 +59'
      2    '+0Y +0M +13603D +1h +29m +59s'
      3    '+0 Y +0 M +13603 D +1 h +29 m +59 s'
      4    '(0,0,13603,1,29,59)'
  Date number formats (long):
      0    20010401.082959
      1    730576.082959
      2    730576.354155093
  Date string formats (long):
      0    '20010401082959'
      1    '01-Apr-2001 08:29:59'
      2    'Sun 1-Apr-2001 08:29:59'
      3    'Sunday, April 1st 2001 08:29:59'
      4    '[2001,4,1,8,29,59]'
    </pre> <p>If a number outside of the permitted range is specified, or if the value is not a code reference (see also the next section below for more details), the default format #0 is used instead.</p> </li> <li>CODEREF <p>&quot;CODEREF&quot; is the reference of a subroutine which can be passed to the methods &quot;<b>number_format()</b>&quot;, &quot;<b>delta_format()</b>&quot; and &quot;<b>date_format()</b>&quot; in order to install a callback function which will be called subsequently whenever a date (or delta) object needs to be (implicitly) converted into a number or string.</p> <p>This happens for instance when you compare two date objects, or when you put a date object reference in a string between double quotes.</p> <p>Such a &quot;CODEREF&quot; can also be passed to the methods &quot;<b>number()</b>&quot; and &quot;<b>string()</b>&quot; for explicitly converting a date object as desired.</p> </li> <li>LANGUAGE <p>&quot;LANGUAGE&quot; is either a number in the range &quot;[1..Languages()]&quot;, or one of the strings &quot;&quot;Language_to_Text(1..Languages())&quot;&quot; (see also <b>Date::Calc</b>(3)).</p> </li> <li>TYPE <p>&quot;TYPE&quot; is 0 for a regular date and 1 for a delta vector (a list of year, month, day and optionally hours, minutes and seconds offsets).</p> </li> <li>Storage <p>&quot;Date::Calc&quot; objects are implemented as two nested arrays.</p> <p>The &quot;blessed&quot; array (whose reference is the object reference you receive when calling the &quot;<b>new()</b>&quot; method) contains an anonymous array at position zero and the object's data in its remaining fields.</p> <p>The embedded anonymous array is used for storing the object's attributes (flags).</p> <p>Dates and delta vectors always comprise either 3 or 6 data values: Year, month, day plus (optionally) hours, minutes and seconds.</p> <p>These values are stored in the &quot;blessed&quot; array at positions 1..3 or 1..6, respectively.</p> <p>An object without the time values is therefore called &quot;short&quot;, and an object having time values is called &quot;long&quot; throughout this manual.</p> <p>Hint: Whenever possible, if you do not need the time values, omit them, i.e., always use the &quot;short&quot; form of the object if possible, this will speed up calculations a little (the short form uses different (faster) functions for all calculations internally).</p> <p>The embedded anonymous array contains various flags:</p> <p>At position zero, it contains the &quot;TYPE&quot; indicator which determines whether the object is a date or a delta vector.</p> <p>At position 1, the object stores the &quot;NUMBER&quot; of one of the delta vector formats, or the reference of a callback function which converts the contents of the object into string representation if it's a delta vector, or &quot;undef&quot; if the global settings apply.</p> <p>At position 2, the object stores the &quot;NUMBER&quot; of one of the date formats, or the reference of a callback function which converts the contents of the object into string representation if it's a date, or &quot;undef&quot; if the global settings apply.</p> <p>At position 3, the object stores the &quot;LANGUAGE&quot; to be used for all conversions into strings (where applicable), or &quot;undef&quot; if the global language setting applies.</p> <p>Note that your callback functions (see the section &quot;Callback Functions&quot; further below for more details) should not pay attention to this value at position 3, because they get a parameter which tells them which language to use (this is necessary in order to allow temporary overrides).</p> <p>If your callback handlers use the &quot;*_to_Text*&quot; functions (or any other language-dependent function) from the &quot;Date::Calc&quot; module, your handlers should pass on this language parameter to these functions (and not the value from position 3).</p> <p>Be reminded though that you should <b>NEVER</b> access the object's internal data directly, i.e., through their positional numbers, but <b>ALWAYS</b> through their respective accessor methods, e.g.:</p>  <pre>        year()
        month()
        day()
        hours()
        minutes()
        seconds()
        date()
        time()
        datetime()
        is_delta()
        is_date()
        is_short()
        is_long()
        delta_format()
        date_format()
        language()
    </pre> <p>And although position 4 and onward in the embedded anonymous array is currently unused, it might not stay so in future releases of this module.</p> <p>Therefore, in case you need more attributes in a subclass of the &quot;Date::Calc[::Object]&quot; class, I suggest using values starting at positions a bit further up, e.g. 6, 8 or 10.</p> </li> <li>Invalid Dates <p>Only &quot;<b>new()</b>&quot; allows one to create objects containing possibly invalid dates (needed for reading in and evaluating user input, for example).</p> </li> <li>Usage <p>The methods</p>  <pre>        accurate_mode()
        normalized_mode()
        number_format()
        delta_format()
        date_format()
        language()
        date()
        time()
        datetime()
        year()
        month()
        day()
        hours()
        minutes()
        seconds()
    </pre> <p>are used for reading as well as for setting attributes. They simply return the values in question if they are called without parameters.</p> <p>The methods</p>  <pre>        accurate_mode()
        normalized_mode()
        number_format()
        delta_format()
        date_format()
        language()
    </pre> <p>always return the previous value if a new value is set. This allows you to change these values temporarily and to restore their old value afterwards more easily (but you can also override the &quot;format&quot; and &quot;language&quot; settings directly when calling the &quot;<b>number()</b>&quot; or &quot;<b>string()</b>&quot; method).</p> <p>The methods</p>  <pre>        date()
        time()
        datetime()
        year()
        month()
        day()
        hours()
        minutes()
        seconds()
    </pre> <p>always return the new values when the corresponding values have been changed.</p> <p>The method &quot;<b>date()</b>&quot; NEVER returns the time values (hours, minutes, seconds) even if they have just been set using this method (which the method optionally allows). Otherwise it would be very hard to predict the exact number of values it returns, which might lead to errors (wrong number of parameters) elsewhere in your program.</p> <p>The method &quot;<b>datetime()</b>&quot; ALWAYS returns the time values (hours, minutes, seconds) even if the object in question lacks a time part. In that case, zeros are returned for hours, minutes and seconds instead (but the stored time part is left unchanged, whether it exists or not).</p> <p>If you do not provide values for hours, minutes and seconds when using the method &quot;<b>date()</b>&quot; to set the values for year, month and day, the time part will not be changed (whether it exists or not).</p> <p>If you do not provide values for hours, minutes and seconds when using the method &quot;<b>datetime()</b>&quot; to set the values for year, month and day, the time part will be filled with zeros (the time part will be created if necessary).</p> <p>If the object is short, i.e., if it does not have any time values, the method &quot;<b>time()</b>&quot; returns an empty list.</p> <p>If the object is short and the methods &quot;<b>hours()</b>&quot;, &quot;<b>minutes()</b>&quot; or &quot;<b>seconds()</b>&quot; are used to set any of these time values, the object is automatically promoted to the &quot;long&quot; form, and the other two time values are filled with zeros.</p> <p>The following methods can also return &quot;undef&quot; under certain circumstances:</p>  <pre>        delta_format()
        date_format()
        language()
        is_delta()
        is_date()
        is_short()
        is_long()
        is_valid()
        hours()
        minutes()
        seconds()
        number()
        string()
    </pre> <p>The methods &quot;<b>delta_format()</b>&quot;, &quot;<b>date_format()</b>&quot; and &quot;<b>language()</b>&quot; return &quot;undef&quot; when they are called as object methods and no individual override has been defined for the object in question.</p> <p>The &quot;is_*()&quot; predicate methods return &quot;undef&quot; if the object in question does not have the expected internal structure. This can happen for instance when you create an empty object with &quot;<b>new()</b>&quot;.</p> <p>When called without parameters, the methods &quot;<b>hours()</b>&quot;, &quot;<b>minutes()</b>&quot; and &quot;<b>seconds()</b>&quot; return &quot;undef&quot; if the object in question does not have a time part.</p> <p>The methods &quot;<b>number()</b>&quot; and &quot;<b>string()</b>&quot; return &quot;undef&quot; if the object in question is not valid (i.e., if &quot;<b>is_valid()</b>&quot; returns &quot;undef&quot; or false).</p> <p>And finally, the methods</p>  <pre>        copy()
        today()
        now()
        today_and_now()
        gmtime()
        localtime()
        tzoffset()
        time2date()
        normalize()
    </pre> <p>return the object reference of the (target) object in question for convenience.</p> </li> <li>Import/Export <p>Note that you can import and export Unix &quot;time&quot; values using the methods &quot;<b>gmtime()</b>&quot;, &quot;<b>localtime()</b>&quot;, &quot;<b>mktime()</b>&quot;, &quot;<b>date2time()</b>&quot; and &quot;<b>time2date()</b>&quot;, both as local time or as UTC/GMT.</p> </li> <li>Accurate Mode and Normalized Mode <p>The method &quot;<b>accurate_mode()</b>&quot; controls the internal flag which determines which of two fundamental modes of operation is used.</p> <p>When set to true (the default at startup), delta vectors are calculated to give the exact difference in days between two dates. The &quot;year&quot; and &quot;month&quot; entries in the resulting delta vector are always zero in that case.</p> <p>If &quot;accurate mode&quot; is switched off (when the corresponding flag is set to false), delta vectors are calculated with year and month differences.</p> <p>E.g., the difference between &quot;[1999,12,6]&quot; and &quot;[2000,6,24]&quot; is &quot;[+0 +0 +201]&quot; (plus 201 days) in accurate mode and &quot;[+1 -6 +18]&quot; (plus one year, minus 6 months, plus 18 days) when accurate mode is switched off, and is &quot;[+0 +6 +18]&quot; (plus 6 months, plus 18 days) if additionally, &quot;normalized mode&quot; is switched on.</p> <p>The delta vector is calculated by simply taking the difference in years, the difference in months and the difference in days (if &quot;accurate mode&quot; is switched off and if &quot;normalized mode&quot; has not been switched on). This is called &quot;one-by-one&quot; semantics or &quot;year-month-day mode&quot;; &quot;YMD mode&quot; for short.</p> <p>When &quot;normalized mode&quot; is switched on (while &quot;accurate mode&quot; is switched off), the delta vector is calculated in a more complex way involving the functions &quot;&quot;Add_Delta_YM()&quot;&quot; (for &quot;truncation&quot;) and &quot;&quot;Delta_Days()&quot;&quot;.</p> <p>Moreover, the result is normalized, i.e., the return values are guaranteed to all have the same sign (or to be zero), and to all be &quot;minimal&quot;, i.e., not to exceed the ranges &quot;[-11..+11]&quot; for months, &quot;[-30..+30]&quot; for days, &quot;[-23..+23]&quot; for hours and &quot;[-59..+59]&quot; for minutes and seconds.</p> <p>The rule is to add these result values to a date in a left-to-right order, and to truncate invalid intermediate dates, such as e.g. &quot;[2009,2,29]&quot;, to the last valid day of that same month, e.g. &quot;[2009,2,28]&quot;. This is called &quot;left-to-right with truncation&quot; semantics or &quot;normalized mode&quot;; &quot;N_YMD mode&quot; for short.</p> <p>The method &quot;<b>normalized_mode()</b>&quot; controls the internal flag which determines whether &quot;YMD mode&quot; is used (the default at startup, for reasons of backward compatibility) or &quot;N_YMD mode&quot;.</p> <p>Note that also for reasons of backward compatibility, this flag only has effect when &quot;accurate mode&quot; is switched off.</p> <p>Both flags can be set and reset independently from each other, however.</p> <p>Therefore, at startup, you can for instance switch &quot;normalized mode&quot; on, without having any immediate effect, and switch off &quot;accurate mode&quot; later, which instantly also causes &quot;normalized mode&quot; to spring into effect.</p> <p>Because years and months have varying lengths in terms of days, the &quot;YMD&quot; and &quot;N_YMD&quot; modes are less accurate than &quot;accurate mode&quot;, because these modes depend on the context of the two dates of which the delta vector is the difference. Added to a different date, a delta vector calculated in &quot;YMD mode&quot; or &quot;N_YMD mode&quot; may yield a different offset in terms of days, i.e., the final result may sometimes vary seemingly unpredictably (or in other situations may give you the expected result, at the expense of actually representing a varying difference in days, determined exclusively by context).</p> <p>Beware also that - for the same reason - the absolute value (&quot;&quot;abs()&quot;&quot;) of a delta vector returns a fictitious number of days if the delta vector contains non-zero values for &quot;year&quot; and/or &quot;month&quot; (see also the next section &quot;Absolute Value&quot; below for more details).</p> <p>Example:</p> <p>The difference between &quot;[2000,1,1]&quot; and &quot;[2000,3,1]&quot; is &quot;[+0 +0 +60]&quot; in &quot;accurate mode&quot; and &quot;[+0 +2 +0]&quot; in &quot;YMD mode&quot; (in this &quot;benign&quot; example, the result is the same in &quot;YMD mode&quot; and in &quot;N_YMD mode&quot;).</p> <p>When added to the date &quot;[2000,4,1]&quot;, the &quot;accurate&quot; delta vector yields the date &quot;[2000,5,31]&quot;, whereas the &quot;YMD mode&quot; delta vector yields the date &quot;[2000,6,1]&quot; (which is actually a difference of 61 days).</p> <p>Moreover, when added to the date &quot;[1999,1,1]&quot;, the &quot;accurate&quot; delta vector yields the date &quot;[1999,3,2]&quot;, whereas the &quot;inaccurate&quot; &quot;YMD Mode&quot; delta vector yields the date &quot;[1999,3,1]&quot; (which is actually a difference of 59 days).</p> <p>Depending on what you want, either mode may suit you better.</p> </li> <li>Absolute Value <p>Note that &quot;&quot;abs($date)&quot;&quot; and &quot;&quot;abs($delta)&quot;&quot; are just shorthands for &quot;&quot;$date-&gt;number()&quot;&quot; and &quot;&quot;$delta-&gt;number()&quot;&quot;.</p> <p>The operator &quot;&quot;abs()&quot;&quot;, when applied to a date or delta vector, returns the corresponding number of days (see below for an exception to this), with the time part (if available) represented by a fraction after the decimal point.</p> <p>In the case of dates, the absolute value (to the left of the decimal point) is the number of days since the 1st of January 1 A.D. (by extrapolating the Gregorian calendar back beyond its &quot;natural&quot; limit of 1582 A.D.) <b>PLUS ONE</b>.</p> <p>(I.e., the absolute value of the 1st of January 1 A.D. is 1.)</p> <p>Exception:</p> <p>If the &quot;NUMBER&quot; or &quot;<b>number_format()</b>&quot; is set to 0 (the default setting), the absolute value of a date to the left of the decimal point is &quot;yyyymmdd&quot;, i.e., the number in which the uppermost four digits correspond to the year, the next lower two digits to the month and the lowermost two digits to the day.</p> <p>In the case of delta vectors, the absolute value (to the left of the decimal point) is simply the difference in days (but see also below).</p> <p>Note that the absolute value of a delta vector can be negative!</p> <p>If you want a positive value in all cases, apply the &quot;&quot;abs()&quot;&quot; operator again, i.e., &quot;&quot;$posdiff = abs(abs($delta));&quot;&quot;.</p> <p>If the delta vector contains non-zero values for &quot;year&quot; and/or &quot;month&quot; (see also the discussion of &quot;Accurate Mode&quot; in the section above), an exact representation in days cannot be calculated, because years and months do not have fixed equivalents in days.</p> <p>If nevertheless you attempt to calculate the absolute value of such a delta vector, a fictitious value is returned, which is calculated by simply multiplying the year difference with 12, adding the month difference, multiplying this sum with 31 and finally adding the day difference.</p> <p>Beware that because of this, the absolute values of delta vectors are not necessarily contiguous.</p> <p>Moreover, since there is more than one way to express the difference between two dates, comparisons of delta vectors may not always yield the expected result.</p> <p>Example:</p> <p>The difference between the two dates &quot;[2000,4,30]&quot; and &quot;[2001,5,1]&quot; can be expressed as &quot;[+1 +1 -29]&quot;, or as &quot;[+1 +0 +1]&quot;.</p> <p>The first delta vector has an absolute value of 374, whereas the latter delta vector has an absolute value of only 373 (while the true difference in days between the two dates is 366).</p> <p>If the date or delta vector has a time part, the time is returned as a fraction of a full day after the decimal point as follows:</p> <p>If the &quot;NUMBER&quot; or &quot;<b>number_format()</b>&quot; is set to 0 (the default setting) or 1, this fraction is simply &quot;.hhmmss&quot;, i.e., the two digits after the decimal point represent the hours, the next two digits the minutes and the last two digits the seconds.</p> <p>Note that you cannot simply add and subtract these values to yield meaningful dates or deltas again, you can only use them for comparisons (equal, not equal, less than, greater than, etc.). If you want to add/subtract, read on:</p> <p>Only when the &quot;NUMBER&quot; or &quot;<b>number_format()</b>&quot; is set to 2, this fraction will be the equivalent number of seconds (i.e., &quot;(((hours * 60) + minutes) * 60) + seconds&quot;) divided by the number of seconds in a full day (i.e., &quot;24*60*60 = 86400&quot;), or &quot;0/86400&quot;, &quot;1/86400&quot;, ... , &quot;86399/86400&quot;.</p> <p>In other words, the (mathematically correct) fraction of a day.</p> <p>You can safely perform arithmetics with these values as far as the internal precision of your vendor's implementation of the C run-time library (on which Perl depends) will permit.</p> </li> <li>Renormalizing Delta Vectors <p>When adding or subtracting delta vectors to/from one another, the addition or subtraction takes place component by component.</p> <p>Example:</p>  <pre>  [+0 +0 +0 +3 +29 +50] + [+0 +0 +0 +0 +55 +5] = [+0 +0 +0 +3 +84 +55]
  [+0 +0 +0 +3 +29 +50] - [+0 +0 +0 +0 +55 +5] = [+0 +0 +0 +3 -26 +45]
    </pre> <p>This may result in time values outside the usual ranges (&quot;[-23..+23]&quot; for hours and &quot;[-59..+59]&quot; for minutes and seconds).</p> <p>Note that even though the delta value for days will often become quite large, it is impossible to renormalize this value because there is no constant conversion factor from days to months (should it be 28, 29, 30 or 31?).</p> <p>If accurate mode (see further above for what that is) is switched off, delta vectors can also contain non-zero values for years and months. If you add or subtract these, the value for months can lie outside the range &quot;[-11..11]&quot;, which isn't wrong, but may seem funny.</p> <p>Therefore, the &quot;<b>normalize()</b>&quot; method will also renormalize the &quot;months&quot; value, if and only if accurate mode has been switched off. (!)</p> <p>(Hence, switch accurate mode <b>ON</b> temporarily if you <b>DON'T</b> want the renormalization of the &quot;months&quot; value to happen.)</p> <p>If you want to force the time values from the example above back into their proper ranges, use the &quot;<b>normalize()</b>&quot; method as follows:</p>  <pre>  print &quot;[$delta]\n&quot;;
  $delta-&gt;normalize();
  print &quot;[$delta]\n&quot;;
    </pre> <p>This will print</p>  <pre>  [+0 +0 +0 +3 +84 +55]
  [+0 +0 +0 +4 +24 +55]
    </pre> <p>for the first and</p>  <pre>  [+0 +0 +0 +3 -26 +45]
  [+0 +0 +0 +2 +34 +45]
    </pre> <p>for the second delta vector from the example further above.</p> <p>Note that the values for days, hours, minutes and seconds are guaranteed to have the same sign after the renormalization.</p> <p>Under &quot;normal&quot; circumstances, i.e., when accurate mode is on (the default), this method only has an effect on the time part of the delta vector.</p> <p>If the delta vector in question does not have a time part, nothing happens.</p> <p>If accurate mode is off, the &quot;months&quot; value is also normalized, i.e., if it lies outside of the range &quot;[-11..11]&quot;, integer multiples of 12 are added to the &quot;years&quot; value and subtracted from the &quot;months&quot; value. Moreover, the &quot;months&quot; value is guaranteed to have the same sign as the values for days, hours, minutes and seconds, unless the &quot;months&quot; value is zero or the values for days, hours, minutes and seconds are all zero.</p> <p>If the object in question is a date and if warnings are enabled, the message &quot;normalizing a date is a no-op&quot; will be printed to STDERR.</p> <p>If the object in question is not a valid &quot;Date::Calc&quot; object, nothing happens.</p> <p>The method returns its object's reference, which allows chaining of method calls, as in the following example:</p>  <pre>  @time = $delta-&gt;normalize()-&gt;time();
    </pre> </li> <li>Callback Functions <p>Note that you are not restricted to the built-in formats (numbered from 0 to 2 for &quot;<b>number_format()</b>&quot; and &quot;<b>number()</b>&quot; and from 0 to 4 for &quot;<b>delta_format()</b>&quot;, &quot;<b>date_format()</b>&quot; and &quot;<b>string()</b>&quot;) for converting a date or delta object into a number or string.</p> <p>You can also provide your own function(s) for doing so, in order to suit your own taste or needs, by passing a subroutine reference to the appropriate method, i.e., &quot;<b>number_format()</b>&quot;, &quot;<b>number()</b>&quot;, &quot;<b>delta_format()</b>&quot;, &quot;<b>date_format()</b>&quot; and &quot;<b>string()</b>&quot;.</p> <p>You can pass a handler to only one or more of these methods, or to all of them, as you like. You can use different callback functions, or the same for all.</p> <p>In order to facilitate the latter, and in order to make the decoding of the various cases easier for you, the callback function receives a uniquely identifying function code as its second parameter:</p>  <pre>  0  =  TO_NUMBER | IS_DATE  | IS_SHORT  (number[_format])
  1  =  TO_NUMBER | IS_DATE  | IS_LONG   (number[_format])
  2  =  TO_NUMBER | IS_DELTA | IS_SHORT  (number[_format])
  3  =  TO_NUMBER | IS_DELTA | IS_LONG   (number[_format])
  4  =  TO_STRING | IS_DATE  | IS_SHORT  (string|date_format)
  5  =  TO_STRING | IS_DATE  | IS_LONG   (string|date_format)
  6  =  TO_STRING | IS_DELTA | IS_SHORT  (string|delta_format)
  7  =  TO_STRING | IS_DELTA | IS_LONG   (string|delta_format)
    </pre> <p>The first parameter of the callback function is of course the reference of the object in question itself (therefore, the callback function can actually be an object method - but not a class method, for obvious reasons).</p> <p>The third parameter is the number of the language (in the range &quot;[1..Languages()]&quot;) which you should always pass along when using any of the following functions from the &quot;Date::Calc&quot; module in your handler:</p> <p>&quot;<b>Decode_Month()</b>&quot;, &quot;<b>Decode_Day_of_Week()</b>&quot;, &quot;<b>Compressed_to_Text()</b>&quot;, &quot;<b>Date_to_Text()</b>&quot;, &quot;<b>Date_to_Text_Long()</b>&quot;, &quot;<b>Calendar()</b>&quot;, &quot;<b>Month_to_Text()</b>&quot;, &quot;<b>Day_of_Week_to_Text()</b>&quot;, &quot;<b>Day_of_Week_Abbreviation()</b>&quot;, &quot;<b>Decode_Date_EU()</b>&quot;, &quot;<b>Decode_Date_US()</b>&quot;, &quot;<b>Decode_Date_EU2()</b>&quot;, &quot;<b>Decode_Date_US2()</b>&quot;, &quot;<b>Parse_Date()</b>&quot;.</p> <p>The callback handler should return the resulting number or string, as requested.</p> <p>BEWARE that you should NEVER rely upon any knowledge of the object's internal structure, as this may be subject to change!</p> <p>ALWAYS use the test and access methods provided by this module!</p> <p>Example:</p>  <pre>  sub handler
  {
      my($self,$code,$lang) = @_;
      if    ($code == 0) # TO_NUMBER | IS_DATE  | IS_SHORT
      {
          return Date_to_Days( $self-&gt;date() );
      }
      elsif ($code == 1) # TO_NUMBER | IS_DATE  | IS_LONG
      {
          return Date_to_Days( $self-&gt;date() ) +
                           ( ( $self-&gt;hours() * 60 +
                               $self-&gt;minutes() ) * 60 +
                               $self-&gt;seconds() ) / 86400;
      }
      elsif ($code == 2) # TO_NUMBER | IS_DELTA | IS_SHORT
      {
          return ( $self-&gt;year() * 12 +
                   $self-&gt;month() ) * 31 +
                   $self-&gt;day();
      }
      elsif ($code == 3) # TO_NUMBER | IS_DELTA | IS_LONG
      {
          return ( $self-&gt;year() * 12 +
                   $self-&gt;month() ) * 31 +
                   $self-&gt;day() +
               ( ( $self-&gt;hours() * 60 +
                   $self-&gt;minutes() ) * 60 +
                   $self-&gt;seconds() ) / 86400;
      }
      elsif ($code == 4) # TO_STRING | IS_DATE  | IS_SHORT
      {
          return join( &quot;/&quot;, $self-&gt;date() );
      }
      elsif ($code == 5) # TO_STRING | IS_DATE  | IS_LONG
      {
          return join( &quot;/&quot;, $self-&gt;date() ) . &quot; &quot; .
                 join( &quot;:&quot;, $self-&gt;time() );
      }
      elsif ($code == 6) # TO_STRING | IS_DELTA | IS_SHORT
      {
          return join( &quot;|&quot;, $self-&gt;date() );
      }
      elsif ($code == 7) # TO_STRING | IS_DELTA | IS_LONG
      {
          return join( &quot;|&quot;, $self-&gt;datetime() );
      }
      else
      {
          die &quot;internal error&quot;;
      }
  }
  Date::Calc-&gt;number_format(\&amp;handler);
  Date::Calc-&gt;delta_format(\&amp;handler);
  Date::Calc-&gt;date_format(\&amp;handler);
    </pre> <p>This sets our handler to take care of all automatic conversions, such as needed when comparing dates or when interpolating a string in double quotes which contains a date object.</p> <p>To deactivate a handler, simply pass a valid format number to the method in question, e.g.:</p>  <pre>  Date::Calc-&gt;number_format(0);
  Date::Calc-&gt;delta_format(2);
  Date::Calc-&gt;date_format(3);
    </pre> <p>When calling the &quot;<b>number()</b>&quot; or &quot;<b>string()</b>&quot; method explicitly, you can pass a different format number (than the global setting), like this:</p>  <pre>  $number = $date-&gt;number(2);
  $string = $date-&gt;string(1);
    </pre> <p>You can also pass a handler's reference, like so:</p>  <pre>  $number = $date-&gt;number(\&amp;handler);
  $string = $date-&gt;string(\&amp;handler);
    </pre> <p>This overrides the global setting and the individual object's local setting for the duration of the call of &quot;<b>number()</b>&quot; or &quot;<b>string()</b>&quot; (but doesn't change the global or local settings themselves).</p> <p>Moreover, you can also define individual overrides for the date and the delta vector formats (but not the number format) for individual objects, e.g.:</p>  <pre>  $date-&gt;delta_format(1);
  $date-&gt;date_format(2);
  $date-&gt;delta_format(\&amp;handler);
  $date-&gt;date_format(\&amp;handler);
    </pre> <p>In order to deactivate an individual handler for an object, and/or in order to deactivate any override altogether (so that the global settings apply again), you have to pass &quot;undef&quot; explicitly to the method in question:</p>  <pre>  $date-&gt;delta_format(undef);
  $date-&gt;date_format(undef);
    </pre> <p>You can also define a language for individual objects (see the next section immediately below for more details).</p> <p>If such an individual language override has been set, it will be passed to your callback handlers as the third parameter (in the case of &quot;string&quot; conversions, but not in the case of &quot;number&quot; conversions).</p> <p>Otherwise, the global settings as defined by &quot;Language($lang);&quot; or &quot;Date::Calc-&quot;language($lang);&gt; will be passed to your handler.</p> </li> <li>Languages <p>Note that this module is completely transparent to the setting of a language in &quot;Date::Calc&quot;. This means that you can choose a language in &quot;Date::Calc&quot; (with the &quot;<b>Language()</b>&quot; function) and all dates subsequently printed by this module will automatically be in that language - provided that you use the built-in formats of this module, or that you pass the third parameter of the callback function to the functions of the &quot;Date::Calc&quot; module which accept it.</p> <p>However, this global language setting can be overridden for individual date (or delta) objects by using the <b>OBJECT</b> method</p>  <pre>    $oldlang = $date-&gt;language($newlang);
    </pre> <p>(The global setting is not altered by this in any way.)</p> <p>In order to deactivate such an individual language setting (so that the global setting applies again), simply pass the value &quot;undef&quot; explicitly to the &quot;<b>language()</b>&quot; object method:</p>  <pre>  $date-&gt;language(undef);
    </pre> <p>The <b>CLASS</b> method</p>  <pre>    $oldlang = Date::Calc-&gt;language($newlang);
    </pre> <p>is just a convenient wrapper around the &quot;<b>Language()</b>&quot; function, which allows you to enter language numbers (as returned by the &quot;<b>Decode_Language()</b>&quot; function) or strings (as returned by the &quot;<b>Language_to_Text()</b>&quot; function), whatever you prefer.</p> <p>The &quot;<b>language()</b>&quot; method (both class and object) always returns the <b>NAME</b> (one of &quot;&quot;Language_to_Text(1..Languages())&quot;&quot;) of the current setting (and never its number).</p> <p>BEWARE that in order to avoid possible conflicts between threads or modules running concurrently, you should NEVER use the global function &quot;Language($lang);&quot; or the class method &quot;Date::Calc-&quot;language($lang);&gt; in this module!</p> <p>The class method is retained only for backward compatibility and for convenience in stand-alone applications when it is guaranteed that no such conflicts can arise.</p> <p>But you should probably avoid to use global settings anyway, because it may be especially troublesome to fix your code later when suddenly the need arises to use your code with threads or when your code needs to use other modules which also use &quot;Date::Calc&quot; (with different settings!).</p> <p>By exclusively using local settings, you are making your code invulnerable against other, concurrent modules also using &quot;Date::Calc&quot; which still use global settings.</p> </li> <li>Exported Functions <p>The &quot;Date::Calc::Object&quot; package imports &quot;:all&quot; functions exported by the &quot;Date::Calc&quot; module and re-exports them, for conveniency.</p> <p>This allows you to write</p>  <pre>  use Date::Calc::Object qw(...);
    </pre> <p>instead of</p>  <pre>  use Date::Calc qw(...);
    </pre> <p>but with exactly the same semantics. The difference is that the object-oriented frontend is loaded additionally in the first case.</p> <p>As with &quot;Date::Calc&quot; you can use the &quot;:all&quot; tag to import all of &quot;Date::Calc&quot;'s functions:</p>  <pre>  use Date::Calc::Object qw(:all);
    </pre> <p>In addition to the functions exported by &quot;Date::Calc&quot;, the &quot;Date::Calc::Object&quot; package offers some utility functions of its own for export:</p>  <pre>    $year                          = shift_year(\@_);
    ($year,$mm,$dd)                = shift_date(\@_);
    ($hrs,$min,$sec)               = shift_time(\@_);
    ($year,$mm,$dd,$hrs,$min,$sec) = shift_datetime(\@_);
    </pre> <p>These functions enable your subroutines or methods to accept a &quot;Date::Calc&quot; (or subclass) date object, an (anonymous) array or a list (containing the necessary values) as parameters <b>INTERCHANGEABLY</b>.</p> <p>You can import all of these auxiliary functions by using an &quot;:aux&quot; tag:</p>  <pre>  use Date::Calc::Object qw(:aux);
    </pre> <p>If you want to import both all of the &quot;Date::Calc&quot; functions as well as all these auxiliary functions, use the &quot;:ALL&quot; tag:</p>  <pre>  use Date::Calc::Object qw(:ALL);
    </pre> </li> <li>Subclassing <p>In case you want to subclass &quot;Date::Calc&quot; objects and to add new attributes of your own, it is recommended that you proceed as follows (the following will be considered as a part of the module's &quot;contract of use&quot; - which might be subject to change in the future, however):</p> <p>Define a constant for the index of each attribute you want to add, currently starting no lower than &quot;4&quot;, at the top of your subclass:</p>  <pre>    use constant ATTRIB1 =&gt; 4;
    use constant ATTRIB2 =&gt; 5;
    use constant ATTRIB3 =&gt; 6;
    ...
    </pre> <p>It is recommended that you use constants (which are easy to change), because I someday might want to require the element with index &quot;4&quot; for a new attribute of my own... &quot;:-)&quot;</p> <p>Then access your attributes like so (e.g. after calling &quot;&quot;$self = SUPER-&gt;new();&quot;&quot; in your constructor method):</p>  <pre>    $self-&gt;[0][ATTRIB1] = 'value1';
    $self-&gt;[0][ATTRIB2] = 'value2';
    $self-&gt;[0][ATTRIB3] = 'value3';
    ...
    </pre> <p>Beware that if you put anything other than numbers or strings into your attributes, the methods &quot;<b>clone()</b>&quot; and &quot;<b>copy()</b>&quot; might not work as expected anymore!</p> <p>Especially if your attributes contain references to other data structures, only the references will be copied, but not the data structures themselves.</p> <p>This may not be what you want.</p> <p>(You will have to override these two methods and write some of your own if not.)</p> <p>In order for the overloaded operators and the &quot;shift_*()&quot; auxiliary functions from the &quot;Date::Calc::Object&quot; package to work properly (the latter of which are heavily used in the &quot;Date::Calendar[::Year]&quot; modules, for instance), the package name of your subclass (= the one your objects will be blessed into) is <b>REQUIRED</b> to contain a &quot;::&quot;.</p> <p>Note that you should <b>ONLY</b> subclass &quot;Date::Calc&quot;, <b>NEVER</b> &quot;Date::Calc::Object&quot;, since subclassing the latter is less efficient (because &quot;Date::Calc::Object&quot; is just an empty class which inherits from &quot;Date::Calc&quot; - subclassing &quot;Date::Calc::Object&quot; would thus just introduce an additional name space layer to search during Perl's runtime method binding process).</p> <p>If you give your subclass a package name below/inside the &quot;Date::&quot; namespace, you will also benefit from the fact that all error messages produced by the &quot;Date::Calc[::Object]&quot; module (and also the &quot;Date::Calendar[::Year]&quot; modules, by the way) will appear to have originated from the place outside of all &quot;&quot;/^Date::/&quot;&quot; modules (including yours) where one of the &quot;Date::&quot; modules was first called - i.e., all errors are always blamed on the user, no matter how deeply nested inside the &quot;Date::&quot; modules they occur, and do not usually refer to places inside any of the &quot;Date::&quot; modules (this assumes that there are no bugs in the &quot;Date::&quot; modules, and that all errors are always the user's fault &quot;:-)&quot;).</p> <p>Moreover, your module's own error messages will behave in the same way if you &quot;&quot;use Carp::Clan qw(^Date::);&quot;&quot; at the top of your module and if you produce all error messages using &quot;<b>carp()</b>&quot; and &quot;<b>croak()</b>&quot; (instead of &quot;<b>warn()</b>&quot; and &quot;<b>die()</b>&quot;, respectively).</p> </li>
</ul> <h2>EXAMPLES</h2>
<dl> 
<dt>1)</dt> 
<dd> <pre>  # Switch to summer time:
  $now = Date::Calc-&gt;now();
  if (($now ge [2000,3,26,2,0,0]) and
      ($now lt [2000,3,26,3,0,0]))
  {
      $now += [0,0,0,1,0,0];
  }
    </pre> </dd> 
<dt>2)</dt> 
<dd> <pre>  use Date::Calc::Object qw(:all);
  Date::Calc-&gt;date_format(3);
  $date = 0;
  while (!$date)
  {
      print &quot;Please enter the date of your birthday (day-month-year): &quot;;
      $date = Date::Calc-&gt;new( Decode_Date_EU( scalar(&lt;STDIN&gt;) ) );
      if ($date)
      {
          $resp = 0;
          while ($resp !~ /^\s*[YyNn]/)
          {
              print &quot;Your birthday is: $date\n&quot;;
              print &quot;Is that correct? (yes/no) &quot;;
              $resp = &lt;STDIN&gt;;
          }
          $date = 0 unless ($resp =~ /^\s*[Yy]/)
      }
      else
      {
          print &quot;Unable to parse your birthday. Please try again.\n&quot;;
      }
  }
  if ($date + [18,0,0] &lt;= [Today()])
      { print &quot;Ok, you are over 18.\n&quot;; }
  else
      { print &quot;Sorry, you are under 18!\n&quot;; }
    </pre> </dd>
</dl>
<p>For more examples, see the &quot;examples&quot; subdirectory in this distribution, and their descriptions in the file &quot;EXAMPLES.txt&quot;.</p> <h2>SEE ALSO</h2>
<p><b>Date::Calc</b>(3), <b>Date::Calc::Util</b>(3), <b>Date::Calendar</b>(3), <b>Date::Calendar::Year</b>(3), <b>Date::Calendar::Profiles</b>(3).</p> <h2>VERSION</h2>
<p>This man page documents &quot;Date::Calc::Object&quot; version 6.4.</p> <h2>AUTHOR</h2>
<pre>  Steffen Beyer
  mailto:STBEY@cpan.org
  http://www.engelschall.com/u/sb/download/
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 - 2015 by Steffen Beyer. All rights reserved.</p> <h2>LICENSE</h2>
<p>This package is free software; you can use, modify and redistribute it under the same terms as Perl itself, i.e., at your option, under the terms either of the &quot;Artistic License&quot; or the &quot;GNU General Public License&quot;.</p>
<p>The C library at the core of the module &quot;Date::Calc::XS&quot; can, at your discretion, also be used, modified and redistributed under the terms of the &quot;GNU Library General Public License&quot;.</p>
<p>Please refer to the files &quot;Artistic.txt&quot;, &quot;GNU_GPL.txt&quot; and &quot;GNU_LGPL.txt&quot; in the &quot;license&quot; subdirectory of this distribution for any details!</p> <h2>DISCLAIMER</h2>
<p>This package is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>See the &quot;GNU General Public License&quot; for more details.</p>
