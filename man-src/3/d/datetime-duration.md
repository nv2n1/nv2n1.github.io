---
title: "DateTime::Duration(3)"
name: "datetime-duration"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-duration/"
description: "DateTime::Duration – Duration objects for date math"
---

<p>DateTime::Duration – Duration objects for date math</p> <h2>VERSION</h2>
<p>version 1.65</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::Duration;
    $dur = DateTime::Duration-&gt;new(
        years        =&gt; 3,
        months       =&gt; 5,
        weeks        =&gt; 1,
        days         =&gt; 1,
        hours        =&gt; 6,
        minutes      =&gt; 15,
        seconds      =&gt; 45,
        nanoseconds  =&gt; 12000,
        end_of_month =&gt; 'limit',
    );
    my ( $days, $hours, $seconds )
        = $dur-&gt;in_units( 'days', 'hours', 'seconds' );
    # Human-readable accessors, always positive, but consider using
    # DateTime::Format::Duration instead
    $dur-&gt;years;
    $dur-&gt;months;
    $dur-&gt;weeks;
    $dur-&gt;days;
    $dur-&gt;hours;
    $dur-&gt;minutes;
    $dur-&gt;seconds;
    $dur-&gt;nanoseconds;
    $dur-&gt;is_wrap_mode;
    $dur-&gt;is_limit_mode;
    $dur-&gt;is_preserve_mode;
    print $dur-&gt;end_of_month_mode;
    # Multiply all values by -1
    my $opposite = $dur-&gt;inverse;
    my $bigger  = $dur1 + $dur2;
    my $smaller = $dur1 - $dur2;    # the result could be negative
    my $bigger  = $dur1 * 3;
    my $base_dt = DateTime-&gt;new( year =&gt; 2000 );
    my @sorted
        = sort { DateTime::Duration-&gt;compare( $a, $b, $base_dt ) } @durations;
    if ( $dur-&gt;is_positive ) {...}
    if ( $dur-&gt;is_zero )     {...}
    if ( $dur-&gt;is_negative ) {...}</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple class for representing duration objects. These objects are used whenever you do date math with DateTime.</p>
<p>See the How DateTime Math Works section of the DateTime documentation for more details. The short course: One cannot in general convert between seconds, minutes, days, and months, so this class will never do so. Instead, create the duration with the desired units to begin with, for example by calling the appropriate subtraction/delta method on a DateTime object.</p> <h2>METHODS</h2>
<p>Like DateTime itself, &quot;DateTime::Duration&quot; returns the object from mutator methods in order to make method chaining possible.</p>
<p>&quot;DateTime::Duration&quot; has the following methods:</p> <h3>DateTime::Duration-&gt;new( ... )</h3>
<p>This class method accepts the following parameters:</p>
<ul> <li>years <p>An integer containing the number of years in the duration. This is optional.</p> </li> <li>months <p>An integer containing the number of months in the duration. This is optional.</p> </li> <li>weeks <p>An integer containing the number of weeks in the duration. This is optional.</p> </li> <li>days <p>An integer containing the number of days in the duration. This is optional.</p> </li> <li>hours <p>An integer containing the number of hours in the duration. This is optional.</p> </li> <li>minutes <p>An integer containing the number of minutes in the duration. This is optional.</p> </li> <li>seconds <p>An integer containing the number of seconds in the duration. This is optional.</p> </li> <li>nanoseconds <p>An integer containing the number of nanoseconds in the duration. This is optional.</p> </li> <li>end_of_month <p>This must be either &quot;wrap&quot;, &quot;limit&quot;, or &quot;preserve&quot;. This parameter specifies how date math that crosses the end of a month is handled.</p> <p>In &quot;wrap&quot; mode, adding months or years that result in days beyond the end of the new month will roll over into the following month. For instance, adding one year to Feb 29 will result in Mar 1.</p> <p>If you specify &quot;limit&quot;, the end of the month is never crossed. Thus, adding one year to Feb 29, 2000 will result in Feb 28, 2001. If you were to then add three more years this will result in Feb 28, 2004.</p> <p>If you specify &quot;preserve&quot;, the same calculation is done as for &quot;limit&quot; except that if the original date is at the end of the month the new date will also be. For instance, adding one month to Feb 29, 2000 will result in Mar 31, 2000.</p> <p>For positive durations, this parameter defaults to &quot;wrap&quot;. For negative durations, the default is &quot;preserve&quot;. This should match how most people &quot;intuitively&quot; expect datetime math to work.</p> </li>
</ul>
<p>All of the duration units can be positive or negative. However, if any of the numbers are negative, the entire duration is negative.</p>
<p>All of the numbers <b>must be integers</b>.</p>
<p>Internally, years as just treated as 12 months. Similarly, weeks are treated as 7 days, and hours are converted to minutes. Seconds and nanoseconds are both treated separately.</p> <h3>$dur-&gt;clone</h3>
<p>Returns a new object with the same properties as the object on which this method was called.</p> <h3>$dur-&gt;in_units( ... )</h3>
<p>Returns the length of the duration in the units (any of those that can be passed to &quot;DateTime::Duration-&gt;new&quot;) given as arguments. All lengths are integral, but may be negative. Smaller units are computed from what remains after taking away the larger units given, so for example:</p>

<pre>    my $dur = DateTime::Duration-&gt;new( years =&gt; 1, months =&gt; 15 );
    $dur-&gt;in_units('years');                # 2
    $dur-&gt;in_units('months');               # 27
    $dur-&gt;in_units( 'years', 'months' );    # (2, 3)
    $dur-&gt;in_units( 'weeks', 'days' );      # (0, 0) !
</pre>
<p>The last example demonstrates that there will not be any conversion between units which don't have a fixed conversion rate. The only conversions possible are:</p>
<ul> <li>years &lt;=&gt; months</li> <li>weeks &lt;=&gt; days</li> <li>hours &lt;=&gt; minutes</li> <li>seconds &lt;=&gt; nanoseconds</li>
</ul>
<p>For the explanation of why this is the case, please see the How DateTime Math Works section of the DateTime documentation</p>
<p>Note that the numbers returned by this method may not match the values given to the constructor.</p>
<p>In list context, &quot;$dur-&gt;in_units&quot; returns the lengths in the order of the units given. In scalar context, it returns the length in the first unit (but still computes in terms of all given units).</p>
<p>If you need more flexibility in presenting information about durations, please take a look a DateTime::Format::Duration.</p> <h3>$dur-&gt;is_positive, $dur-&gt;is_zero, $dur-&gt;is_negative</h3>
<p>Indicates whether or not the duration is positive, zero, or negative.</p>
<p>If the duration contains both positive and negative units, then it will return false for <b>all</b> of these methods.</p> <h3>$dur-&gt;is_wrap_mode, $dur-&gt;is_limit_mode, $dur-&gt;is_preserve_mode</h3>
<p>Indicates what mode is used for end of month wrapping.</p> <h3>$dur-&gt;end_of_month_mode</h3>
<p>Returns one of &quot;wrap&quot;, &quot;limit&quot;, or &quot;preserve&quot;.</p> <h3>$dur-&gt;calendar_duration</h3>
<p>Returns a new object with the same <i>calendar</i> delta (months and days only) and end of month mode as the current object.</p> <h3>$dur-&gt;clock_duration</h3>
<p>Returns a new object with the same <i>clock</i> deltas (minutes, seconds, and nanoseconds) and end of month mode as the current object.</p> <h3>$dur-&gt;inverse( ... )</h3>
<p>Returns a new object with the same deltas as the current object, but multiplied by -1. The end of month mode for the new object will be the default end of month mode, which depends on whether the new duration is positive or negative.</p>
<p>You can set the end of month mode in the inverted duration explicitly by passing an &quot;end_of_month&quot; parameter to the &quot;$dur-&gt;inverse&quot; method.</p> <h3>$dur-&gt;add_duration($duration_object), $dur-&gt;subtract_duration($duration_object)</h3>
<p>Adds or subtracts one duration from another.</p> <h3>$dur-&gt;add( ... ), $dur-&gt;subtract( ... )</h3>
<p>These accept either constructor parameters for a new &quot;DateTime::Duration&quot; object or an already-constructed duration object.</p> <h3>$dur-&gt;multiply($number)</h3>
<p>Multiplies each unit in the &quot;DateTime::Duration&quot; object by the specified integer number.</p> <h3>DateTime::Duration-&gt;compare( $duration1, $duration2, $base_datetime )</h3>
<p>This is a class method that can be used to compare or sort durations. Comparison is done by adding each duration to the specified DateTime object and comparing the resulting datetimes. This is necessary because without a base, many durations are not comparable. For example, 1 month may or may not be longer than 29 days, depending on what datetime it is added to.</p>
<p>If no base datetime is given, then the result of &quot;DateTime-&gt;now&quot; is used instead. Using this default will give non-repeatable results if used to compare two duration objects containing different units. It will also give non-repeatable results if the durations contain multiple types of units, such as months and days.</p>
<p>However, if you know that both objects only consist of one type of unit (months <i>or</i> days <i>or</i> hours, etc.), and each duration contains the same type of unit, then the results of the comparison will be repeatable.</p> <h3>$dur-&gt;delta_months, $dur-&gt;delta_days, $dur-&gt;delta_minutes, $dur-&gt;delta_seconds, $dur-&gt;delta_nanoseconds</h3>
<p>These methods provide the information DateTime needs for doing date math. The numbers returned may be positive or negative. This is mostly useful for doing date math in DateTime.</p> <h3>$dur-&gt;deltas</h3>
<p>Returns a hash with the keys &quot;months&quot;, &quot;days&quot;, &quot;minutes&quot;, &quot;seconds&quot;, and &quot;nanoseconds&quot;, containing all the delta information for the object. This is mostly useful for doing date math in DateTime.</p> <h3>$dur-&gt;years, $dur-&gt;months, $dur-&gt;weeks, $dur-&gt;days, $dur-&gt;hours, $dur-&gt;minutes, $dur-&gt;seconds, $dur-&gt;nanoseconds</h3>
<p>These methods return numbers indicating how many of the given unit the object represents, after having done a conversion to any larger units. For example, days are first converted to weeks, and then the remainder is returned. These numbers are always positive.</p>
<p>Here's what each method returns:</p>

<pre>    $dur-&gt;years       == abs( $dur-&gt;in_units('years') )
    $dur-&gt;months      == abs( ( $dur-&gt;in_units( 'months', 'years' ) )[0] )
    $dur-&gt;weeks       == abs( $dur-&gt;in_units( 'weeks' ) )
    $dur-&gt;days        == abs( ( $dur-&gt;in_units( 'days', 'weeks' ) )[0] )
    $dur-&gt;hours       == abs( $dur-&gt;in_units( 'hours' ) )
    $dur-&gt;minutes     == abs( ( $dur-&gt;in_units( 'minutes', 'hours' ) )[0] )
    $dur-&gt;seconds     == abs( $dur-&gt;in_units( 'seconds' ) )
    $dur-&gt;nanoseconds == abs( ( $dur-&gt;in_units( 'nanoseconds', 'seconds' ) )[0] )
</pre>
<p>If this seems confusing, remember that you can always use the &quot;$dur-&gt;in_units&quot; method to specify exactly what you want.</p>
<p>Better yet, if you are trying to generate output suitable for humans, use the &quot;DateTime::Format::Duration&quot; module.</p> <h3>Overloading</h3>
<p>This class overloads addition, subtraction, and mutiplication.</p>
<p>Comparison is <b>not</b> overloaded. If you attempt to compare durations using &quot;&lt;=&gt;&quot; or &quot;cmp&quot;, then an exception will be thrown! Use the &quot;compare&quot; class method instead.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime.pm/issues&gt;.</p>
<p>There is a mailing list available for users of this distribution, &lt;mailto:datetime@perl.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime can be found at &lt;https://github.com/houseabsolute/DateTime.pm&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2003 - 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
