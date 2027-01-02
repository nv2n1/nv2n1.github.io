---
title: "Date::Simple(3)"
name: "date-simple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-simple/"
description: "Date::Simple – a simple date object"
---

<p>Date::Simple – a simple date object</p> <h2>SYNOPSIS</h2>
<pre><code>    use Date::Simple ('date', 'today');
    # Difference in days between two dates:
    $diff = date('2001-08-27') - date('1977-10-05');
    # Offset $n days from now:
    $date = today() + $n;
    print "$date\n";  # uses ISO 8601 format (YYYY-MM-DD)
    use Date::Simple ();
    my $date  = Date::Simple-&gt;new('1972-01-17');
    my $year  = $date-&gt;year;
    my $month = $date-&gt;month;
    my $day   = $date-&gt;day;
    use Date::Simple (':all');
    my $date2 = ymd($year, $month, $day);
    my $date3 = d8('19871218');
    my $today = today();
    my $tomorrow = $today + 1;
    if ($tomorrow-&gt;year != $today-&gt;year) {
        print "Today is New Year's Eve!\n";
    }
    if ($today &gt; $tomorrow) {
        die "warp in space-time continuum";
    }
    print "Today is ";
    print(('Sun','Mon','Tues','Wednes','Thurs','Fri','Satur')
          [$today-&gt;day_of_week]);
    print "day.\n";
    # you can also do this:
    ($date cmp "2001-07-01")
    # and this
    ($date &lt;=&gt; [2001, 7, 1])</code></pre><h2>DESCRIPTION</h2>
<p>Dates are complex enough without times and timezones. This module may be used to create simple date objects. It handles:</p>
<dl> 
<dt>Validation.</dt> 
<dd>Reject 1999-02-29 but accept 2000-02-29.</dd> 
<dt>Interval arithmetic.</dt> 
<dd>How many days were between two given dates? What date comes N days after today?</dd> 
<dt>Day-of-week calculation.</dt> 
<dd>What day of the week is a given date?</dd> 
<dt>Transparent date formatting.</dt> 
<dd>How should a date object be formatted.</dd>
</dl>
<p>It does <b>not</b> deal with hours, minutes, seconds, and time zones.</p>
<p>A date is uniquely identified by year, month, and day integers within valid ranges. This module will not allow the creation of objects for invalid dates. Attempting to create an invalid date will return undef. Month numbering starts at 1 for January, unlike in C and Java. Years are 4-digit.</p>
<p>Gregorian dates up to year 9999 are handled correctly, but we rely on Perl's builtin &quot;localtime&quot; function when the current date is requested. On some platforms, &quot;localtime&quot; may be vulnerable to rollovers such as the Unix &quot;time_t&quot; wraparound of 18 January 2038.</p>
<p>Overloading is used so you can compare or subtract two dates using standard numeric operators such as &quot;==&quot;, and the sum of a date object and an integer is another date object.</p>
<p>Date::Simple objects are immutable. After assigning $date1 to $date2, no change to $date1 can affect $date2. This means, for example, that there is nothing like a &quot;set_year&quot; operation, and &quot;$date++&quot; assigns a new object to $date.</p>
<p>This module contains various undocumented functions. They may not be available on all platforms and are likely to change or disappear in future releases. Please let the author know if you think any of them should be public.</p> <h3>Controlling output format.</h3>
<p>As of version 3.0 new ways of controlling the output formats of Date::Simple objects has been provided. However Date::Simple has traditionally provided few ways of stringification, a primary one via the <b>format()</b> method and another primary one via direct stringification. However the later is currently implemented as an XS routine and the former is implemented through a perl routine. This means that using <b>format()</b> is more expensive than stringification and that the stringification format is class specific.</p>
<p>In order to alleviate some of these problems a new mechanism has been introduced to Date::Simple that allows for a per object level format default. In addition a set of utility classes that have different stringification overloads provided. These classes are simple subclasses of Date::Simple and beside the default <b>format()</b> and the overloaded stringification behaviour are identical to Date::Simple. In fact one is totally identical to Date::Simple and is provided mostly for completeness.</p>
<p>The classes included are:</p>
<dl> 
<dt>Date::Simple::ISO</dt> 
<dd>Identical to Date::Simple in every respect but name.</dd> 
<dt>Date::Simple::D8</dt> 
<dd>Uses the D8 format (%Y%m%d) as the default format for printing. Uses XS for the overloaded stringification.</dd> 
<dt>Date::Simple::Fmt</dt> 
<dd>Uses the perl implemented <b>format()</b> as the default stringification mechanism. The first argument to the constructor is expected to be the format to use for the object.</dd>
</dl>
<p><b>NOTE</b> its important to remember that the primary difference between the behaviour of objects of the different classes is how they are stringified when quoted, and what date format is used by default when the <b>format()</b> method is called. Nothing else differs.</p> <h2>CONSTRUCTORS</h2>
<p>Several functions take a string or numeric representation and generate a corresponding date object. The most general is &quot;new&quot;, whose argument list may be empty (returning the current date), a string in format YYYY-MM-DD or YYYYMMDD, a list or arrayref of year, month, and day number, or an existing date object.</p>
<dl> 
<dt>Date::Simple-&gt;new ([ARG, ...])</dt> 
 
<dt>date ([ARG, ...])</dt> 
<dd> <pre>    my $date = Date::Simple-&gt;new('1972-01-17');
    </pre> <p>The &quot;new&quot; method will return a date object if the values passed in specify a valid date. (See above.) If an invalid date is passed, the method returns undef. If the argument is invalid in form as opposed to numeric range, &quot;new&quot; dies.</p> <p>The &quot;date&quot; function provides the same functionality but must be imported or qualified as &quot;Date::Simple::date&quot;. (To import all public functions, do &quot;use Date::Simple (':all');&quot;.) This function returns undef on all invalid input, rather than dying in some cases like &quot;new&quot;.</p> </dd> 
<dt>date_fmt (FMT,[ARG, ...])</dt> 
<dd>Equivelent to &quot;date&quot; but creates a Date::Simple::Fmt object instead. The format is expected to be a valid POSIX::strftime format string.</dd> 
<dt>date_iso ([ARG, ...])</dt> 
<dd>Identical to &quot;date&quot; but creates a Date::Simple::ISO object instead.</dd> 
<dt>date_d8 ([ARG, ...])</dt> 
<dd>Equivelent to &quot;date&quot; but creates a Date::Simple::D8 object instead.</dd> 
<dt><b>today()</b></dt> 
<dd>Returns the current date according to &quot;localtime&quot;. <p><b>Caution:</b> To get tomorrow's date (or any fixed offset from today), do not use &quot;today + 1&quot;. Perl parses this as today(+1). You need to put empty parentheses after the function: &quot;today() + 1&quot;.</p> </dd> 
<dt>ymd (YEAR, MONTH, DAY)</dt> 
<dd>Returns a date object with the given year, month, and day numbers. If the arguments do not specify a valid date, undef is returned. <p>Example:</p>  <pre>    use Date::Simple ('ymd');
    $pbd = ymd(1987, 12, 18);
    </pre> </dd> 
<dt>d8 (STRING)</dt> 
<dd>Parses STRING as &quot;YYYYMMDD&quot; and returns the corresponding date object, or undef if STRING has the wrong format or specifies an invalid date. <p>Example:</p>  <pre>    use Date::Simple ('d8');
    $doi = d8('17760704');
    </pre> <p>Mnemonic: The string matches &quot;/\d{8}/&quot;. Also, &quot;d8&quot; spells &quot;date&quot;, if 8 is expanded phonetically.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>DATE-&gt;next</dt> 
<dd> <pre>    my $tomorrow = $today-&gt;next;
    </pre> <p>Returns an object representing tomorrow.</p> </dd> 
<dt>DATE-&gt;prev</dt> 
<dd> <pre>   my $yesterday = $today-&gt;prev;
    </pre> <p>Returns an object representing yesterday.</p> </dd> 
<dt>DATE-&gt;year</dt> 
<dd> <pre>    my $year  = $date-&gt;year;
    </pre> <p>Return the year of DATE as an integer.</p> </dd> 
<dt>DATE-&gt;month</dt> 
<dd> <pre>    my $month = $date-&gt;month;
    </pre> <p>Return the month of DATE as an integer from 1 to 12.</p> </dd> 
<dt>DATE-&gt;day</dt> 
<dd> <pre>    my $day   = $date-&gt;day;
    </pre> <p>Return the DATE's day of the month as an integer from 1 to 31.</p> </dd> 
<dt>DATE-&gt;day_of_week</dt> 
<dd>Return a number representing DATE's day of the week from 0 to 6, where 0 means Sunday.</dd> 
<dt>DATE-&gt;as_ymd</dt> 
<dd> <pre>    my ($year, $month, $day) = $date-&gt;as_ymd;
    </pre> <p>Returns a list of three numbers: year, month, and day.</p> </dd> 
<dt>DATE-&gt;as_d8</dt> 
<dd>Returns the &quot;d8&quot; representation (see &quot;d8&quot;), like &quot;$date-&gt;format(&quot;%Y%m%d&quot;)&quot;.</dd> 
<dt>DATE-&gt;as_iso</dt> 
<dd>Returns the ISO 8601 representation of the date (eg '2004-01-01'), like &quot;$date-&gt;format(&quot;%Y-%m-%d&quot;)&quot;. This is in fact the default overloaded stringification mechanism and is provided mostly so other subclasses with different overloading can still do fast ISO style date output.</dd> 
<dt>DATE-&gt;as_str ([STRING])</dt> 
 
<dt>DATE-&gt;format ([STRING])</dt> 
 
<dt>DATE-&gt;strftime ([STRING])</dt> 
<dd>These functions are equivalent. Return a string representing the date, in the format specified. If you don't pass a parameter, the default date format for the object is used if one has been specified, otherwise uses the default date format for the class the object is a member of, or as a last fallback uses the $Date::Simple::Standard_Format which is changeable, but probably shouldn't be modified. See &quot;default_format&quot; for details.  <pre>    my $change_date = $date-&gt;format(&quot;%d %b %y&quot;);
    my $iso_date1 = $date-&gt;format(&quot;%Y-%m-%d&quot;);
    my $iso_date2 = $date-&gt;format;
    </pre> <p>The formatting parameter is similar to one you would pass to <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). This is because we actually do pass it to strftime to format the date. This may result in differing behavior across platforms and locales and may not even work everywhere.</p> </dd> 
<dt>DATE-&gt;default_format ([FORMAT])</dt> 
<dd>This method sets or gets the default_format for the DATE object or class that it is called on.</dd>
</dl> <h2>OPERATORS</h2>
<p>Some operators can be used with Date::Simple instances. If one side of an expression is a date object, and the operator expects two date objects, the other side is interpreted as date(ARG), so an array reference or ISO 8601 string will work.</p>
<dl> 
<dt>DATE + NUMBER</dt> 
 
<dt>DATE - NUMBER</dt> 
<dd>You can construct a new date offset by a number of days using the &quot;+&quot; and &quot;-&quot; operators.</dd> 
<dt>DATE1 - DATE2</dt> 
<dd>You can subtract two dates to find the number of days between them.</dd> 
<dt>DATE1 == DATE2</dt> 
 
<dt>DATE1 &lt; DATE2</dt> 
 
<dt>DATE1 &lt;=&gt; DATE2</dt> 
 
<dt>DATE1 cmp DATE2</dt> 
 
<dt>etc.</dt> 
<dd>You can compare two dates using the arithmetic or string comparison operators. Equality tests (&quot;==&quot; and &quot;eq&quot;) return false when one of the expressions can not be converted to a date. Other comparison tests die in such cases. This is intentional, because in a sense, all non-dates are not &quot;equal&quot; to all dates, but in no sense are they &quot;greater&quot; or &quot;less&quot; than dates.</dd> 
<dt>DATE += NUMBER</dt> 
 
<dt>DATE -= NUMBER</dt> 
<dd>You can increment or decrement a date by a number of days using the += and -= operators. This actually generates a new date object and is equivalent to &quot;$date = $date + $number&quot;.</dd> 
<dt>&quot;$date&quot;</dt> 
<dd>You can interpolate a date instance directly into a string, in the format specified by ISO 8601 (eg: 2000-01-17) for Date::Simple and Date::Simple::ISO, for Date::Simple::D8 this is the same as calling <b>as_d8()</b> on the object, and for Date::Simple::Fmt this is the same as calling <b>format()</b> on the object.</dd>
</dl> <h2>UTILITIES</h2>
<dl> 
<dt>leap_year (YEAR)</dt> 
<dd>Returns true if YEAR is a leap year.</dd> 
<dt>days_in_month (YEAR, MONTH)</dt> 
<dd>Returns the number of days in MONTH, YEAR.</dd> 
<dt>leap_year (YEAR)</dt> 
<dd>Returns true if YEAR is a leap year.</dd> 
<dt>days_in_month (YEAR, MONTH)</dt> 
<dd>Returns the number of days in MONTH, YEAR.</dd>
</dl> <h2>AUTHOR</h2>
<pre>    Marty Pauley &lt;marty@kasei.com&gt;
    John Tobey &lt;jtobey@john-edwin-tobey.org&gt;
    Yves Orton &lt;demerphq@hotmail.com&gt;
</pre> <h2>COPYRIGHT</h2>
<pre>      Copyright (C) 2001  Kasei.
      Copyright (C) 2001,2002 John Tobey.
      Copyright (C) 2004 Yves Orton.
      This program is free software; you can redistribute it and/or
      modify it under the terms of either:
      a) the GNU General Public License;
         either version 2 of the License, or (at your option) any later
         version.  You should have received a copy of the GNU General
         Public License along with this program; see the file COPYING.
         If not, write to the Free Software Foundation, Inc., 59
         Temple Place, Suite 330, Boston, MA 02111-1307 USA
      b) the Perl Artistic License.
      This program is distributed in the hope that it will be useful,
      but WITHOUT ANY WARRANTY; without even the implied warranty of
      MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre> <h2>SEE ALSO</h2>
<p>Date::Simple::Fmt Date::Simple::ISO Date::Simple::D8 and of course perl</p>
