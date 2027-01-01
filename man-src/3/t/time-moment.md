---
title: "Time::Moment(3)"
name: "time-moment"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-moment/"
description: "Time::Moment – Represents a date and time of day with an offset from UTC"
---

<p>Time::Moment – Represents a date and time of day with an offset from UTC</p> <h2>SYNOPSIS</h2>
<pre><code>    $tm = Time::Moment-&gt;new(
        year       =&gt; 2012,
        month      =&gt; 12,
        day        =&gt; 24,
        hour       =&gt; 15,
        minute     =&gt; 30,
        second     =&gt; 45,
        nanosecond =&gt; 123456789,
        offset     =&gt; 0,
    );
    $tm = Time::Moment-&gt;now;
    $tm = Time::Moment-&gt;now_utc;
    $tm = Time::Moment-&gt;from_epoch($seconds);
    $tm = Time::Moment-&gt;from_object($object);
    $tm = Time::Moment-&gt;from_string($string);
    $tm = Time::Moment-&gt;from_rd($rd);
    $tm = Time::Moment-&gt;from_jd($jd);
    $tm = Time::Moment-&gt;from_mjd($mjd);
    
    $year         = $tm-&gt;year;                      # [1, 9999]
    $quarter      = $tm-&gt;quarter;                   # [1, 4]
    $month        = $tm-&gt;month;                     # [1, 12]
    $week         = $tm-&gt;week;                      # [1, 53]
    
    $day          = $tm-&gt;day_of_year;               # [1, 366]
    $day          = $tm-&gt;day_of_quarter;            # [1, 92]
    $day          = $tm-&gt;day_of_month;              # [1, 31]
    $day          = $tm-&gt;day_of_week;               # [1=Monday, 7=Sunday]
    
    $hour         = $tm-&gt;hour;                      # [0, 23]
    $minute       = $tm-&gt;minute;                    # [0, 59]
    $minute       = $tm-&gt;minute_of_day;             # [0, 1439]
    $second       = $tm-&gt;second;                    # [0, 59]
    $second       = $tm-&gt;second_of_day;             # [0, 86_399]
    $millisecond  = $tm-&gt;millisecond;               # [0, 999]
    $millisecond  = $tm-&gt;millisecond_of_day;        # [0, 86_399_999]
    $microsecond  = $tm-&gt;microsecond;               # [0, 999_999]
    $microsecond  = $tm-&gt;microsecond_of_day;        # [0, 86_399_999_999]
    $nanosecond   = $tm-&gt;nanosecond;                # [0, 999_999_999]
    $nanosecond   = $tm-&gt;nanosecond_of_day;         # [0, 86_399_999_999_999]
    
    $epoch        = $tm-&gt;epoch;
    $offset       = $tm-&gt;offset;                    # [-1080, 1080] (±18:00)
    
    $jd           = $tm-&gt;jd;                        # Julian Date
    $mjd          = $tm-&gt;mjd;                       # Modified Julian Date
    $rd           = $tm-&gt;rd;                        # Rata Die
    
    $tm2          = $tm1-&gt;with($adjuster);
    $tm2          = $tm1-&gt;with_year($year);
    $tm2          = $tm1-&gt;with_quarter($quarter);
    $tm2          = $tm1-&gt;with_month($month);
    $tm2          = $tm1-&gt;with_week($week);
    $tm2          = $tm1-&gt;with_day_of_year($day);
    $tm2          = $tm1-&gt;with_day_of_quarter($day);
    $tm2          = $tm1-&gt;with_day_of_month($day);
    $tm2          = $tm1-&gt;with_day_of_week($day);
    $tm2          = $tm1-&gt;with_hour($hour);
    $tm2          = $tm1-&gt;with_minute($minute);
    $tm2          = $tm1-&gt;with_minute_of_day($minute);
    $tm2          = $tm1-&gt;with_second($second);
    $tm2          = $tm1-&gt;with_second_of_day($second);
    $tm2          = $tm1-&gt;with_millisecond($millisecond);
    $tm2          = $tm1-&gt;with_millisecond_of_day($millisecond);
    $tm2          = $tm1-&gt;with_microsecond($microsecond);
    $tm2          = $tm1-&gt;with_microsecond_of_day($microsecond);
    $tm2          = $tm1-&gt;with_nanosecond($nanosecond);
    $tm2          = $tm1-&gt;with_nanosecond_of_day($nanosecond);
    
    $tm2          = $tm1-&gt;with_offset_same_instant($offset);
    $tm2          = $tm1-&gt;with_offset_same_local($offset);
    
    $tm2          = $tm1-&gt;with_precision($precision);
    
    $tm2          = $tm1-&gt;plus_years($years);
    $tm2          = $tm1-&gt;plus_months($months);
    $tm2          = $tm1-&gt;plus_weeks($weeks);
    $tm2          = $tm1-&gt;plus_days($days);
    $tm2          = $tm1-&gt;plus_hours($hours);
    $tm2          = $tm1-&gt;plus_minutes($minutes);
    $tm2          = $tm1-&gt;plus_seconds($seconds);
    $tm2          = $tm1-&gt;plus_milliseconds($milliseconds);
    $tm2          = $tm1-&gt;plus_microseconds($microseconds);
    $tm2          = $tm1-&gt;plus_nanoseconds($nanoseconds);
    
    $tm2          = $tm1-&gt;minus_years($years);
    $tm2          = $tm1-&gt;minus_months($months);
    $tm2          = $tm1-&gt;minus_weeks($weeks);
    $tm2          = $tm1-&gt;minus_days($days);
    $tm2          = $tm1-&gt;minus_hours($hours);
    $tm2          = $tm1-&gt;minus_minutes($minutes);
    $tm2          = $tm1-&gt;minus_seconds($seconds);
    $tm2          = $tm1-&gt;minus_milliseconds($milliseconds);
    $tm2          = $tm1-&gt;minus_microseconds($microseconds);
    $tm2          = $tm1-&gt;minus_nanoseconds($nanoseconds);
    
    $years        = $tm1-&gt;delta_years($tm2);
    $months       = $tm1-&gt;delta_months($tm2);
    $weeks        = $tm1-&gt;delta_weeks($tm2);
    $days         = $tm1-&gt;delta_days($tm2);
    $hours        = $tm1-&gt;delta_hours($tm2);
    $minutes      = $tm1-&gt;delta_minutes($tm2);
    $seconds      = $tm1-&gt;delta_seconds($tm2);
    $milliseconds = $tm1-&gt;delta_milliseconds($tm2);
    $microseconds = $tm1-&gt;delta_microseconds($tm2);
    $nanoseconds  = $tm1-&gt;delta_nanoseconds($tm2);
    
    $tm2          = $tm1-&gt;at_utc;
    
    $tm2          = $tm1-&gt;at_midnight;              # T00:00:00.0
    $tm2          = $tm1-&gt;at_noon;                  # T12:00:00.0
    
    $tm2          = $tm1-&gt;at_last_day_of_year;
    $tm2          = $tm1-&gt;at_last_day_of_quarter;
    $tm2          = $tm1-&gt;at_last_day_of_month;
    
    $boolean      = $tm1-&gt;is_before($tm2);
    $boolean      = $tm1-&gt;is_after($tm2);
    $boolean      = $tm1-&gt;is_equal($tm2);
    
    $integer      = $tm1-&gt;compare($tm2);
    
    $boolean      = $tm-&gt;is_leap_year;
    
    $string       = $tm-&gt;to_string;
    $string       = $tm-&gt;strftime($format);
    
    $integer      = $tm-&gt;length_of_year;            # [365, 366]
    $integer      = $tm-&gt;length_of_quarter;         # [90, 92]
    $integer      = $tm-&gt;length_of_month;           # [28, 31]
    $integer      = $tm-&gt;length_of_week_year;       # [52, 53]
    
    @values       = $tm-&gt;utc_rd_values;
    $seconds      = $tm-&gt;utc_rd_as_seconds;
    @values       = $tm-&gt;local_rd_values;
    $seconds      = $tm-&gt;local_rd_as_seconds;
    
    $integer      = $tm1 &lt;=&gt; $tm2;
    
    $boolean      = $tm1 == $tm2;
    $boolean      = $tm1 != $tm2;
    $boolean      = $tm1 &lt;  $tm2;
    $boolean      = $tm1 &gt;  $tm2;
    $boolean      = $tm1 &lt;= $tm2;
    $boolean      = $tm1 &gt;= $tm2;
    
    $string       = "$tm";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Time::Moment&quot; is an immutable object that represents a specific date and time of day, along with an offset from UTC, within the ISO 8601 calendar system. Time is measured in nanoseconds since &quot;0001-01-01T00Z&quot;. Leap seconds are not accounted for in &quot;Time::Moment&quot;; each day is assumed to have exactly &quot;86,400,000,000,000&quot; nanoseconds.</p>
<p>Time::Moment supports all epoch integers from &quot;-62,135,596,800&quot; to &quot;253,402,300,799&quot;, allowing for nanosecond precision for any instant within the range &quot;0001-01-01T00:00:00Z&quot; to &quot;9999-12-31T23:59:59Z&quot;.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>    $tm = Time::Moment-&gt;new(
        year       =&gt; 2012,
        month      =&gt; 12,
        day        =&gt; 24,
        hour       =&gt; 15,
        minute     =&gt; 30,
        second     =&gt; 45,
        nanosecond =&gt; 123456789,
        offset     =&gt; 0,
    );
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; from the given components.</p>
<p><b>Parameters:</b></p>
<dl> 
<dt>year</dt> 
<dd>The year [1, 9999].</dd> 
<dt>month</dt> 
<dd>The month of the year [1, 12].</dd> 
<dt>day</dt> 
<dd>The day of the month [1, 31]. The day must be valid for the year and month, otherwise an exception is raised.</dd> 
<dt>hour</dt> 
<dd>The hour of the day [0, 23].</dd> 
<dt>minute</dt> 
<dd>The minute of the hour [0, 59].</dd> 
<dt>second</dt> 
<dd>The second of the minute [0, 59].</dd> 
<dt>nanosecond</dt> 
<dd>The nanosecond of the second [0, 999_999_999].</dd> 
<dt>offset</dt> 
<dd>The offset from UTC in minutes [-1080, 1080] (±18:00).</dd>
</dl> <h3>now</h3>
<pre>    $tm = Time::Moment-&gt;now;
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; that is set to the current date and time from the system clock in the system time zone, with the offset set to the system's time zone offset from UTC.</p> <h3>now_utc</h3>
<pre>    $tm = Time::Moment-&gt;now_utc;
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; that is set to the current date and time from the system clock in the UTC time zone.</p> <h3>from_epoch</h3>
<pre>    $tm = Time::Moment-&gt;from_epoch($seconds);
    $tm = Time::Moment-&gt;from_epoch($seconds, $nanosecond);
    $tm = Time::Moment-&gt;from_epoch($seconds [, nanosecond =&gt; 0] [, precision =&gt; 6]);
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; from the given <i>seconds</i> from the epoch of 1970-01-01T00Z. Fractional seconds is supported if the constructor is invoked with <i>seconds</i> only, the default precision is 6 (microseconds).</p>
<p><b>Parameters:</b></p>
<dl> 
<dt>nanosecond</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_epoch($seconds, nanosecond =&gt; 0);
    </pre> <p>The optional parameter <i>nanosecond</i> [0, 999_999_999] specifies the nanosecond of the second.</p> </dd> 
<dt>precision</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_epoch($seconds, precision =&gt; 6);
    </pre> <p>The optional parameter <i>precision</i> [0, 9] specifies the precision of the fractional seconds. The default precision is 6 (microseconds).</p> </dd>
</dl> <h3>from_object</h3>
<pre>    $tm = Time::Moment-&gt;from_object($object);
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; from the given <i>object</i>. If the given object is an instance of &quot;Time::Moment&quot; it's returned otherwise an attempt is made to coerce the given object to an instance of &quot;Time::Moment&quot;.</p>
<p>&quot;Time::Moment&quot; implements coercion handlers for the following object types:</p>
<dl> 
<dt>DateTime</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_object( DateTime-&gt;now );
    </pre> <p>The given &quot;DateTime&quot; object must be within the supported range and must have a time zone or an offset from UTC, coercing from the 'floating' time zone is not supported.</p> </dd> 
<dt>Time::Piece</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_object( scalar Time::Piece::localtime() );
    </pre> <p>The given &quot;Time::Piece&quot; object must be within the supported date range.</p> </dd>
</dl>
<p>The coercion scheme is extensible and implemented as documented in Params::Coerce:</p>

<pre>    $tm = Params::Coerce::coerce('Time::Moment', scalar Time::Piece::localtime());
    $tm = Params::Coerce::coerce('Time::Moment', DateTime-&gt;now);
</pre>
<p>&quot;Time::Moment&quot; also implements a coercion handler from &quot;Time::Moment&quot; to &quot;DateTime&quot; and &quot;Time::Piece&quot;:</p>

<pre>    $dt = Params::Coerce::coerce('DateTime', Time::Moment-&gt;now);
    $tp = Params::Coerce::coerce('Time::Piece', Time::Moment-&gt;now);
</pre> <h3>from_string</h3>
<pre>    $tm = Time::Moment-&gt;from_string($string);
    $tm = Time::Moment-&gt;from_string($string [, lenient =&gt; false]);
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; from the given <i>string</i>. The string must consist of a complete date representation and time of day followed by a zone designator. The time of day may be reduced to hour of the day, the second of the minute may have a decimal fraction. The decimal sign can be either the comma [,] or the full stop [.]. A decimal fraction must have at least one digit and may have a total of nine digits, if the fractional precision is greater than nine digits, the value will be truncated.</p>
<p>The following are examples of complete date and time of day representations:</p>

<pre>    Basic format:                 Example:
    YYYYMMDDThhmmssZ              20121224T121530Z
    YYYYMMDDThhmmss±hhmm          20121224T121530+0100
    YYYYMMDDThhmmss±hh            20121224T121530+01
    
    YYYYMMDDThhmmss.ssZ           20121224T121530.500Z
    YYYYMMDDThhmmss.ss±hhmm       20121224T121530.500+0100
    YYYYMMDDThhmmss.ss±hh         20121224T121530.500+01
    
    YYYYMMDDThhZ                  20121224T12Z              (reduced accuracy)
    YYYYMMDDThhmmZ                20121224T1215Z            (reduced accuracy)
    YYYYMMDDThhmm±hhmm            20121224T1215+0100        (reduced accuracy)
    YYYYMMDDThhmm±hh              20121224T1215+01          (reduced accuracy)
    
    Extended format:              Example:
    YYYY-MM-DDThh:mm:ssZ          2012-12-24T12:15:30Z
    YYYY-MM-DDThh:mm:ss±hh:mm     2012-12-24T12:15:30+01:00
    YYYY-MM-DDThh:mm:ss±hh        2012-12-24T12:15:30+01
    
    YYYY-MM-DDThh:mm:ss.ssZ       2012-12-24T12:15:30.500Z
    YYYY-MM-DDThh:mm:ss.ss±hh:mm  2012-12-24T12:15:30.500+01:00
    YYYY-MM-DDThh:mm:ss.ss±hh     2012-12-24T12:15:30.500+01
    
    YYYY-MM-DDThhZ                2012-12-24T12Z            (reduced accuracy)
    YYYY-MM-DDThh:mmZ             2012-12-24T12:15Z         (reduced accuracy)
    YYYY-MM-DDThh:mm±hh:mm        2012-12-24T12:15+01:00    (reduced accuracy)
    YYYY-MM-DDThh:mm±hh           2012-12-24T12:15+01       (reduced accuracy)
</pre>
<p>Where representations using calendar dates are shown, ordinal dates or week dates may be substituted. This ISO 8601 profile correspond to a subset of ISO 8601:2004 4.3 Date and time of day.</p>
<p>If the optional boolean parameter <i>lenient</i> is true, the following examples are also accepted:</p>

<pre>    YYYY-MM-DD hh:mm:ssZ          2012-12-24 12:15:30Z
    YYYY-MM-DD hh:mm:ssz          2012-12-24 12:15:30z
    YYYY-MM-DD hh:mm:ss±hhmm      2012-12-24 12:15:30+0100
    YYYY-MM-DD hh:mm:ss±hh:mm     2012-12-24 12:15:30+01:00
    YYYY-MM-DD hh:mm:ss±hh        2012-12-24 12:15:30+01
    
    YYYY-MM-DD hh:mm:ss.ssZ       2012-12-24 12:15:30.500Z
    YYYY-MM-DD hh:mm:ss.ssz       2012-12-24 12:15:30.500z
    YYYY-MM-DD hh:mm:ss.ss±hhmm   2012-12-24 12:15:30.500+0100
    YYYY-MM-DD hh:mm:ss.ss±hh:mm  2012-12-24 12:15:30.500+01:00
    YYYY-MM-DD hh:mm:ss.ss±hh     2012-12-24 12:15:30.500+01
    
    YYYY-MM-DD hh:mmZ             2012-12-24 12:15Z
    YYYY-MM-DD hh:mmz             2012-12-24 12:15z
    YYYY-MM-DD hh:mm±hhmm         2012-12-24 12:15+0100
    YYYY-MM-DD hh:mm±hh:mm        2012-12-24 12:15+01:00
    YYYY-MM-DD hh:mm±hh           2012-12-24 12:15+01
    
    YYYY-MM-DD hh:mm:ss ±hh:mm    2012-12-24 12:15:30 +01:00
    YYYY-MM-DD hh:mm:ss ±hhmm     2012-12-24 12:15:30 +0100
    YYYY-MM-DD hh:mm:ss ±hh       2012-12-24 12:15:30 +01
    YYYY-MM-DD hh:mm:ss GMT       2012-12-24 12:15:30 GMT
    YYYY-MM-DD hh:mm:ss GMT±hh    2012-12-24 12:15:30 GMT+01
    YYYY-MM-DD hh:mm:ss UTC       2012-12-24 12:15:30 UTC
    YYYY-MM-DD hh:mm:ss UTC±hh    2012-12-24 12:15:30 UTC+01
    
    YYYY-MM-DD hh:mm:ss.ss ±hhmm  2012-12-24 12:15:30.500 +0100
    YYYY-MM-DD hh:mm:ss.ss ±hh:mm 2012-12-24 12:15:30.500 +01:00
    YYYY-MM-DD hh:mm:ss.ss ±hh    2012-12-24 12:15:30.500 +01
    
    YYYY-MM-DD hh:mm ±hh:mm       2012-12-24 12:15 +01:00
    YYYY-MM-DD hh:mm ±hhmm        2012-12-24 12:15 +0100
    YYYY-MM-DD hh:mm ±hh          2012-12-24 12:15 +01
</pre>
<p>The string representation may consist of a mixture of the basic format and the extended format. The time designator [T] may be in lower case [t] or replaced with a single space. A single space is also accepted between the time of day and the zone designator. The UTC designator [Z] may also be in lower case [z]. The literal string GMT or UTC may be used as a UTC designator and may have an offset. Usage of these string representations is strongly discouraged as they do not conform to the ISO 8601 standard.</p> <h3>from_rd</h3>
<pre>    $tm = Time::Moment-&gt;from_rd($rd);
    $tm = Time::Moment-&gt;from_rd($rd [, offset =&gt; 0] [, precision =&gt; 3] [, epoch =&gt; 0]);
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; from the given Rata Die. The Rata Die is a count of days elapsed since 0000-12-31T00. The fractional part corresponds to the fraction of the day after midnight. The minimum acceptable Rata Die is 1 which corresponds to 0001-01-01T00.</p>
<p><b>Parameters:</b></p>
<dl> 
<dt>offset</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_rd($rd, offset =&gt; 0);
    </pre> <p>The optional parameter <i>offset</i> [-1080, 1080] (±18:00) specifies the offset from UTC in minutes. The default offset is 0.</p> </dd> 
<dt>precision</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_rd($rd, precision =&gt; 3);
    </pre> <p>The optional parameter <i>precision</i> [0, 9] specifies the precision of the fractional seconds. The default precision is 3 (milliseconds).</p> </dd> 
<dt>epoch</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_rd($rd, epoch =&gt; 0);
    </pre> <p>The optional parameter <i>epoch</i> specifies the epoch date relative to 0000-12-31T00. The epoch date for the Rata Die is 0.</p> </dd>
</dl> <h3>from_jd</h3>
<pre>    $tm = Time::Moment-&gt;from_jd($jd);
    $tm = Time::Moment-&gt;from_jd($jd [, precision =&gt; 3] [, epoch =&gt; -1721424.5]);
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; from the given Julian Date. The Julian Date is a count of days elapsed since -4713-11-24T12Z. The fractional part corresponds to the fraction of the day after noon. The minimum acceptable Julian Date is 1721425.5 which corresponds to 0001-01-01T00Z.</p>
<p><b>Parameters:</b></p>
<dl> 
<dt>precision</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_jd($jd, precision =&gt; 3);
    </pre> <p>The optional parameter <i>precision</i> [0, 9] specifies the precision of the fractional seconds. The default precision is 3 (milliseconds).</p> </dd> 
<dt>epoch</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_jd($jd, epoch =&gt; -1721424.5);
    </pre> <p>The optional parameter <i>epoch</i> specifies the epoch date relative to 0000-12-31T00Z. The epoch date for the Julian Date is -1721424.5.</p> </dd>
</dl> <h3>from_mjd</h3>
<pre>    $tm = Time::Moment-&gt;from_mjd($mjd);
    $tm = Time::Moment-&gt;from_mjd($mjd [, precision =&gt; 3] [, epoch =&gt; 678576]);
</pre>
<p>Constructs an instance of &quot;Time::Moment&quot; from the given Modified Julian Date. The Modified Julian Date is a count of days elapsed since 1858-11-17T00Z. The fractional part corresponds to the fraction of the day after midnight. The minimum acceptable Modified Julian Date is -678575 which corresponds to 0001-01-01T00Z.</p>
<p><b>Parameters:</b></p>
<dl> 
<dt>precision</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_mjd($mjd, precision =&gt; 3);
    </pre> <p>The optional parameter <i>precision</i> [0, 9] specifies the precision of the fractional seconds. The default precision is 3 (milliseconds).</p> </dd> 
<dt>epoch</dt> 
<dd> <pre>    $tm = Time::Moment-&gt;from_mjd($mjd, epoch =&gt; 678576);
    </pre> <p>The optional parameter <i>epoch</i> specifies the epoch date relative to 0000-12-31T00Z. The epoch date for the Modified Julian Date is 678576.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2> <h3>year</h3>
<pre>    $year = $tm-&gt;year;
</pre>
<p>Returns the year [1, 9999].</p> <h3>quarter</h3>
<pre>    $quarter = $tm-&gt;quarter;
</pre>
<p>Returns the quarter of the year [1, 4].</p> <h3>month</h3>
<pre>    $month = $tm-&gt;month;
</pre>
<p>Returns the month of the year [1, 12].</p> <h3>week</h3>
<pre>    $week = $tm-&gt;week;
</pre>
<p>Returns the week of the year [1, 53].</p> <h3>day_of_year</h3>
<pre>    $day = $tm-&gt;day_of_year;
</pre>
<p>Returns the day of the year [1, 366].</p> <h3>day_of_quarter</h3>
<pre>    $day = $tm-&gt;day_of_quarter;
</pre>
<p>Returns the day of the quarter [1, 92].</p> <h3>day_of_month</h3>
<pre>    $day = $tm-&gt;day_of_month;
</pre>
<p>Returns the day of the month [1, 31].</p> <h3>day_of_week</h3>
<pre>    $day = $tm-&gt;day_of_week;
</pre>
<p>Returns the day of the week [1=Monday, 7=Sunday].</p> <h3>hour</h3>
<pre>    $hour = $tm-&gt;hour;
</pre>
<p>Returns the hour of the day [0, 23].</p> <h3>minute</h3>
<pre>    $minute = $tm-&gt;minute;
</pre>
<p>Returns the minute of the hour [0, 59].</p> <h3>minute_of_day</h3>
<pre>    $minute = $tm-&gt;minute_of_day;
</pre>
<p>Returns the minute of the day [0, 1439].</p> <h3>second</h3>
<pre>    $second = $tm-&gt;second;
</pre>
<p>Returns the second of the minute [0, 59].</p> <h3>second_of_day</h3>
<pre>    $second = $tm-&gt;second_of_day;
</pre>
<p>Returns the second of the day [0, 86_399].</p> <h3>millisecond</h3>
<pre>    $millisecond = $tm-&gt;millisecond;
</pre>
<p>Returns the millisecond of the second [0, 999].</p> <h3>millisecond_of_day</h3>
<pre>    $millisecond = $tm-&gt;millisecond_of_day;
</pre>
<p>Returns the millisecond of the day [0, 86_399_999].</p> <h3>microsecond</h3>
<pre>    $microsecond = $tm-&gt;microsecond;
</pre>
<p>Returns the microsecond of the second [0, 999_999].</p> <h3>microsecond_of_day</h3>
<pre>    $microsecond = $tm-&gt;microsecond_of_day;
</pre>
<p>Returns the microsecond of the day [0, 86_399_999_999].</p> <h3>nanosecond</h3>
<pre>    $nanosecond = $tm-&gt;nanosecond;
</pre>
<p>Returns the nanosecond of the second [0, 999_999_999].</p> <h3>nanosecond_of_day</h3>
<pre>    $nanosecond = $tm-&gt;nanosecond_of_day;
</pre>
<p>Returns the nanosecond of the day [0, 86_399_999_999_999].</p> <h3>epoch</h3>
<pre>    $epoch = $tm-&gt;epoch;
</pre>
<p>Returns the number of integral seconds from the epoch of 1970-01-01T00Z.</p> <h3>offset</h3>
<pre>    $offset = $tm-&gt;offset;
</pre>
<p>Returns the offset from UTC in minutes [-1080, 1080] (±18:00).</p> <h3>precision</h3>
<pre>    $precision = $tm-&gt;precision;
</pre>
<p>Returns the precision of the time of the day [-3, 9]. Please see with_precision for an explanation of the returned precision value.</p> <h3>jd</h3>
<pre>    $jd = $tm-&gt;jd;
    $jd = $tm-&gt;jd([precision =&gt; 3]);
</pre>
<p>Returns the Julian Date. The Julian Date is a count of days elapsed since -4713-11-24T12Z. The fractional part corresponds to the fraction of the day after noon. The optional named parameter <i>precision</i> [0, 9] specifies the precision of the fractional seconds. The default precision is 3 (milliseconds).</p> <h3>mjd</h3>
<pre>    $mjd = $tm-&gt;mjd;
    $mjd = $tm-&gt;mjd([precision =&gt; 3]);
</pre>
<p>Returns the Modified Julian Date. The Modified Julian Date is a count of days elapsed since 1858-11-17T00Z. The fractional part corresponds to the fraction of the day after midnight. The optional named parameter <i>precision</i> [0, 9] specifies the precision of the fractional seconds. The default precision is 3 (milliseconds).</p> <h3>rd</h3>
<pre>    $rd = $tm-&gt;rd;
    $rd = $tm-&gt;rd([precision =&gt; 3]);
</pre>
<p>Returns the Rata Die. The Rata Die is a count of days elapsed since 0000-12-31T00. The fractional part corresponds to the fraction of the day after midnight. The optional named parameter <i>precision</i> [0, 9] specifies the precision of the fractional seconds. The default precision is 3 (milliseconds).</p> <h3>with</h3>
<pre>    $tm2 = $tm1-&gt;with($adjuster);
</pre>
<p>Returns a copy of this instance adjusted by the given <i>adjuster</i>. The adjuster is a CODE reference invoked with an instance of Time::Moment and is expected to return an instance of Time::Moment. Please see Time::Moment::Adjusters for available adjusters.</p> <h3>with_year</h3>
<pre>    $tm2 = $tm1-&gt;with_year($year);
</pre>
<p>Returns a copy of this instance with the given <i>year</i> [1, 9999] altered. The day of the month of the date is unchanged unless the day does not exist in the month. In that case, the day is set to the last day of the month.</p> <h3>with_quarter</h3>
<pre>    $tm2 = $tm1-&gt;with_quarter($quarter);
</pre>
<p>Returns a copy of this instance with the given <i>quarter</i> of the year [1, 4] altered. The day of the month of the date is unchanged unless the day does not exist in the month of the quarter. In that case, the day is set to the last day of the month.</p> <h3>with_month</h3>
<pre>    $tm2 = $tm1-&gt;with_month($month);
</pre>
<p>Returns a copy of this instance with the given <i>month</i> of the year [1, 12] altered. The day of the month of the date is unchanged unless the day does not exist in the given month. In that case, the day is set to the last day of the given month.</p> <h3>with_week</h3>
<pre>    $tm2 = $tm1-&gt;with_week($week);
</pre>
<p>Returns a copy of this instance with the given <i>week</i> of the year [1, 53] altered. The week must be valid for the year, otherwise an exception is raised.</p> <h3>with_day_of_year</h3>
<pre>    $tm2 = $tm1-&gt;with_day_of_year($day);
</pre>
<p>Returns a copy of this instance with the given <i>day</i> of the year [1, 366] altered. The day must be valid for the year, otherwise an exception is raised.</p> <h3>with_day_of_quarter</h3>
<pre>    $tm2 = $tm1-&gt;with_day_of_quarter($day);
</pre>
<p>Returns a copy of this instance with the given <i>day</i> of the quarter [1, 92] altered. The day must be valid for the year and quarter, otherwise an exception is raised.</p> <h3>with_day_of_month</h3>
<pre>    $tm2 = $tm1-&gt;with_day_of_month($day);
</pre>
<p>Returns a copy of this instance with the given <i>day</i> of the month [1, 31] altered. The day must be valid for the year and month, otherwise an exception is raised.</p> <h3>with_day_of_week</h3>
<pre>    $tm2 = $tm1-&gt;with_day_of_week($day);
</pre>
<p>Returns a copy of this instance with the given <i>day</i> of the week [1=Monday, 7=Sunday] altered.</p> <h3>with_hour</h3>
<pre>    $tm2 = $tm1-&gt;with_hour($hour);
</pre>
<p>Returns a copy of this instance with the given <i>hour</i> of the day [0, 23] altered.</p> <h3>with_minute</h3>
<pre>    $tm2 = $tm1-&gt;with_minute($minute);
</pre>
<p>Returns a copy of this instance with the given <i>minute</i> of the hour [0, 59] altered.</p> <h3>with_minute_of_day</h3>
<pre>    $tm2 = $tm1-&gt;with_minute_of_day($minute);
</pre>
<p>Returns a copy of this instance with the given <i>minute</i> of the day [0, 1439] altered, any lower-order time elements is unaltered.</p> <h3>with_second</h3>
<pre>    $tm2 = $tm1-&gt;with_second($second);
</pre>
<p>Returns a copy of this instance with the given <i>second</i> of the minute [0, 59] altered.</p> <h3>with_second_of_day</h3>
<pre>    $tm2 = $tm1-&gt;with_second_of_day($second);
</pre>
<p>Returns a copy of this instance with the given <i>second</i> of the day [0, 86_399] altered, any lower-order time elements is unaltered.</p> <h3>with_millisecond</h3>
<pre>    $tm2 = $tm1-&gt;with_millisecond($millisecond);
</pre>
<p>Returns a copy of this instance with the given <i>millisecond</i> of the second [0, 999] altered. The nanosecond of the second is replaced with the given <i>millisecond</i> multiplied by 1,000,000.</p> <h3>with_millisecond_of_day</h3>
<pre>    $tm2 = $tm1-&gt;with_millisecond_of_day($millisecond);
</pre>
<p>Returns a copy of this instance with the given <i>millisecond</i> of the day [0, 86_400_000] altered. A millisecond value of 86_400_000 (T24:00) is normalized to midnight of the following day, any lower-order time elements is truncated.</p> <h3>with_microsecond</h3>
<pre>    $tm2 = $tm1-&gt;with_microsecond($microsecond);
</pre>
<p>Returns a copy of this instance with the given <i>microsecond</i> of the second [0, 999_999] altered. The nanosecond of the second is replaced with the given <i>microsecond</i> multiplied by 1,000.</p> <h3>with_microsecond_of_day</h3>
<pre>    $tm2 = $tm1-&gt;with_microsecond_of_day($microsecond);
</pre>
<p>Returns a copy of this instance with the given <i>microsecond</i> of the day [0, 86_400_000_000] altered. A microsecond value of 86_400_000_000 (T24:00) is normalized to midnight of the following day, any lower-order time elements is truncated.</p> <h3>with_nanosecond</h3>
<pre>    $tm2 = $tm1-&gt;with_nanosecond($nanosecond);
</pre>
<p>Returns a copy of this instance with the given <i>nanosecond</i> of the second [0, 999_999_999] altered.</p> <h3>with_nanosecond_of_day</h3>
<pre>    $tm2 = $tm1-&gt;with_nanosecond_of_day($nanosecond);
</pre>
<p>Returns a copy of this instance with the given <i>nanosecond</i> of the day [0, 86_400_000_000_000] altered. A nanosecond value of 86_400_000_000_000 (T24:00) is normalized to midnight of the following day.</p> <h3>with_offset_same_instant</h3>
<pre>    $tm2 = $tm1-&gt;with_offset_same_instant($offset);
</pre>
<p>Returns a copy of this instance with the given <i>offset</i> from UTC in minutes [-1080, 1080] (±18:00) altered. The resulting time is at the same instant.</p>
<p>This method ensures the exact UTC instant remains unchanged, but the local date and time are recalculated based on the new offset.</p>

<pre>    $tm = Time::Moment-&gt;from_string('2012-12-24T15-05')
                      -&gt;with_offset_same_instant(0);
    say $tm; # 2012-12-24T20Z
</pre> <h3>with_offset_same_local</h3>
<pre>    $tm2 = $tm1-&gt;with_offset_same_local($offset);
</pre>
<p>Returns a copy of this instance with the given <i>offset</i> from UTC in minutes [-1080, 1080] (±18:00) altered. The resulting time has the same local time.</p>
<p>This method ensures the local date and time remain unchanged, but the offset changes to reflect the new timezone. As a result, the UTC instant represented by the instance also changes.</p>

<pre>    $tm = Time::Moment-&gt;from_string('2012-12-24T15-05')
                      -&gt;with_offset_same_local(0);
    say $tm; # 2012-12-24T15Z
</pre> <h3>with_precision</h3>
<pre>    $tm2 = $tm1-&gt;with_precision($precision);
</pre>
<p>Returns a copy of this instance with the time of the day altered to the given <i>precision</i> [-3, 9]. A precision value between [0, 9] alters the precision of the fractional seconds. A precision of -1 truncates to minute of the hour; -2 truncates to hour of the day; -3 truncates to midnight of the day.</p>

<pre>    $tm = Time::Moment-&gt;from_string('2012-12-24T12:30:45.123456789Z');
    say $tm-&gt;with_precision(6);  # T12:30:45.123456Z
    say $tm-&gt;with_precision(3);  # T12:30:45.123Z
    say $tm-&gt;with_precision(0);  # T12:30:45Z
    say $tm-&gt;with_precision(-1); # T12:30:00Z
    say $tm-&gt;with_precision(-2); # T12:00:00Z
    say $tm-&gt;with_precision(-3); # T00:00:00Z
</pre> <h3>plus_years</h3>
<pre>    $tm2 = $tm1-&gt;plus_years($years);
</pre>
<p>Returns a copy of this instance with the given number of <i>years</i> added. The day of the month of the date is unchanged unless the day does not exist in the resulting month. In that case, the day is set to the last day of the resulting month. For example, 2012-02-29 plus one year results in 2013-02-28.</p> <h3>plus_months</h3>
<pre>    $tm2 = $tm1-&gt;plus_months($months);
</pre>
<p>Returns a copy of this instance with the given number of <i>months</i> added. The day of the month of the date is unchanged unless the day does not exist in the resulting month. In that case, the day is set to the last day of the resulting month. For example, 2013-01-31 plus one month results in 2013-02-28; 2013-02-28 plus one month results in 2013-03-28.</p> <h3>plus_weeks</h3>
<pre>    $tm2 = $tm1-&gt;plus_weeks($weeks);
</pre>
<p>Returns a copy of this instance with the given number of <i>weeks</i> added.</p> <h3>plus_days</h3>
<pre>    $tm2 = $tm1-&gt;plus_days($days);
</pre>
<p>Returns a copy of this instance with the given number of <i>days</i> added.</p> <h3>plus_hours</h3>
<pre>    $tm2 = $tm1-&gt;plus_hours($hours);
</pre>
<p>Returns a copy of this instance with the given number of <i>hours</i> added.</p> <h3>plus_minutes</h3>
<pre>    $tm2 = $tm1-&gt;plus_minutes($minutes);
</pre>
<p>Returns a copy of this instance with the given number of <i>minutes</i> added.</p> <h3>plus_seconds</h3>
<pre>    $tm2 = $tm1-&gt;plus_seconds($seconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>seconds</i> added.</p> <h3>plus_milliseconds</h3>
<pre>    $tm2 = $tm1-&gt;plus_milliseconds($milliseconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>milliseconds</i> added.</p> <h3>plus_microseconds</h3>
<pre>    $tm2 = $tm1-&gt;plus_microseconds($microseconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>microseconds</i> added.</p> <h3>plus_nanoseconds</h3>
<pre>    $tm2 = $tm1-&gt;plus_nanoseconds($nanoeconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>nanoseconds</i> added.</p> <h3>minus_years</h3>
<pre>    $tm2 = $tm1-&gt;minus_years($years);
</pre>
<p>Returns a copy of this instance with the given number of <i>years</i> subtracted. The day of the month of the date is unchanged unless the day does not exist in the resulting month. In that case, the day is set to the last day of the resulting month. For example, 2012-02-29 minus one year results in 2011-02-28.</p> <h3>minus_months</h3>
<pre>    $tm2 = $tm1-&gt;minus_months($months);
</pre>
<p>Returns a copy of this instance with the given number of <i>months</i> subtracted. The day of the month of the date is unchanged unless the day does not exist in the resulting month. In that case, the day is set to the last day of the resulting month. For example, 2013-03-31 minus one month results in 2013-02-28; 2013-02-28 minus one month results in 2013-01-28.</p> <h3>minus_weeks</h3>
<pre>    $tm2 = $tm1-&gt;minus_weeks($weeks);
</pre>
<p>Returns a copy of this instance with the given number of <i>weeks</i> subtracted.</p> <h3>minus_days</h3>
<pre>    $tm2 = $tm1-&gt;minus_days($days);
</pre>
<p>Returns a copy of this instance with the given number of <i>days</i> subtracted.</p> <h3>minus_hours</h3>
<pre>    $tm2 = $tm1-&gt;minus_hours($hours);
</pre>
<p>Returns a copy of this instance with the given number of <i>hours</i> subtracted.</p> <h3>minus_minutes</h3>
<pre>    $tm2 = $tm1-&gt;minus_minutes($minutes);
</pre>
<p>Returns a copy of this instance with the given number of <i>minutes</i> subtracted.</p> <h3>minus_seconds</h3>
<pre>    $tm2 = $tm1-&gt;minus_seconds($seconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>seconds</i> subtracted.</p> <h3>minus_milliseconds</h3>
<pre>    $tm2 = $tm1-&gt;minus_milliseconds($milliseconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>milliseconds</i> subtracted.</p> <h3>minus_microseconds</h3>
<pre>    $tm2 = $tm1-&gt;minus_microseconds($microseconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>microseconds</i> subtracted.</p> <h3>minus_nanoseconds</h3>
<pre>    $tm2 = $tm1-&gt;minus_nanoseconds($nanoseconds);
</pre>
<p>Returns a copy of this instance with the given number of <i>nanoseconds</i> subtracted.</p> <h3>delta_years</h3>
<pre>    $years = $tm-&gt;delta_years($other);
</pre>
<p>Returns the difference between the <b>local date</b> of this moment and the <i>other</i> in terms of complete <b>calendar years</b>. The result will be negative if the local date of the <i>other</i> moment is before this.</p> <h3>delta_months</h3>
<pre>    $months = $tm-&gt;delta_months($other);
</pre>
<p>Returns the difference between the <b>local date</b> of this moment and the <i>other</i> in terms of complete <b>calendar months</b>. The result will be negative if the local date of the <i>other</i> moment is before this.</p> <h3>delta_weeks</h3>
<pre>    $weeks = $tm-&gt;delta_weeks($other);
</pre>
<p>Returns the difference between the <b>local date</b> of this moment and the <i>other</i> in terms of complete <b>calendar weeks</b>. The result will be negative if the local date of the <i>other</i> moment is before this.</p> <h3>delta_days</h3>
<pre>    $days = $tm-&gt;delta_days($other);
</pre>
<p>Returns the difference between the <b>local date</b> of this moment and the <i>other</i> in terms of complete <b>calendar days</b>. The result will be negative if the local date of the <i>other</i> moment is before this.</p> <h3>delta_hours</h3>
<pre>    $hours = $tm-&gt;delta_hours($other);
</pre>
<p>Returns the difference between the <b>instant</b> of this moment and the <i>other</i> in terms of complete hours. The result will be negative if the instant of the <i>other</i> moment is before this.</p> <h3>delta_minutes</h3>
<pre>    $minutes = $tm-&gt;delta_minutes($other);
</pre>
<p>Returns the difference between the <b>instant</b> of this moment and the <i>other</i> in terms of complete minutes. The result will be negative if the instant of the <i>other</i> moment is before this.</p> <h3>delta_seconds</h3>
<pre>    $seconds = $tm-&gt;delta_seconds($other);
</pre>
<p>Returns the difference between the <b>instant</b> of this moment and the <i>other</i> in terms of complete seconds. The result will be negative if the instant of the <i>other</i> moment is before this.</p> <h3>delta_milliseconds</h3>
<pre>    $milliseconds = $tm-&gt;delta_milliseconds($other);
</pre>
<p>Returns the difference between the <b>instant</b> of this moment and the <i>other</i> in terms of complete milliseconds. The result will be negative if the instant of the <i>other</i> moment is before this.</p> <h3>delta_microseconds</h3>
<pre>    $microseconds = $tm-&gt;delta_microseconds($other);
</pre>
<p>Returns the difference between the <b>instant</b> of this moment and the <i>other</i> in terms of complete microseconds. The result will be negative if the instant of the <i>other</i> moment is before this.</p> <h3>delta_nanoseconds</h3>
<pre>    $nanoseconds = $tm-&gt;delta_nanoseconds($other);
</pre>
<p>Returns the difference between the <b>instant</b> of this moment and the <i>other</i> in terms of complete nanoseconds. The result will be negative if the instant of the <i>other</i> moment is before this.</p> <h3>at_utc</h3>
<pre>    $tm2 = $tm1-&gt;at_utc;
</pre>
<p>Returns a copy of this instance with the offset from UTC set to zero. This method is equivalent to:</p>

<pre>    $tm2 = $tm1-&gt;with_offset_same_instant(0);
</pre> <h3>at_midnight</h3>
<pre>    $tm2 = $tm1-&gt;at_midnight;
</pre>
<p>Returns a copy of this instance with the time of day set to midnight, T00:00:00.0. This method is equivalent to:</p>

<pre>    $tm2 = $tm1-&gt;with_hour(0)
               -&gt;with_minute(0)
               -&gt;with_second(0)
               -&gt;with_nanosecond(0);
</pre> <h3>at_noon</h3>
<pre>    $tm2 = $tm1-&gt;at_noon;
</pre>
<p>Returns a copy of this instance with the time of day set to noon, T12:00:00.0. This method is equivalent to:</p>

<pre>    $tm2 = $tm1-&gt;with_hour(12)
               -&gt;with_minute(0)
               -&gt;with_second(0)
               -&gt;with_nanosecond(0);
</pre> <h3>at_last_day_of_year</h3>
<pre>    $tm2 = $tm1-&gt;at_last_day_of_year;
</pre>
<p>Returns a copy of this instance with the date adjusted to the last day of the year, the time of the day is unaltered.</p> <h3>at_last_day_of_quarter</h3>
<pre>    $tm2 = $tm1-&gt;at_last_day_of_quarter;
</pre>
<p>Returns a copy of this instance with the date adjusted to the last day of the quarter, the time of the day is unaltered.</p> <h3>at_last_day_of_month</h3>
<pre>    $tm2 = $tm1-&gt;at_last_day_of_month;
</pre>
<p>Returns a copy of this instance with the date adjusted to the last day of the month, the time of the day is unaltered.</p> <h3>is_before</h3>
<pre>    $boolean = $tm-&gt;is_before($other);
</pre>
<p>Returns a boolean indicating whether or not the instant of this time is before the <i>other</i> time.</p> <h3>is_after</h3>
<pre>    $boolean = $tm-&gt;is_after($other);
</pre>
<p>Returns a boolean indicating whether or not the instant of this time is after the <i>other</i> time.</p> <h3>is_equal</h3>
<pre>    $boolean = $tm-&gt;is_equal($other);
</pre>
<p>Returns a boolean indicating whether or not the instant of this time is equal the <i>other</i> time.</p> <h3>compare</h3>
<pre>    $integer = $tm-&gt;compare($other);
    $integer = $tm-&gt;compare($other [, precision =&gt; 9]);
</pre>
<p>Returns an integer indicating whether the instant of this time is before, after or equal the <i>other</i> time. Returns a value less than zero if this time is before the other; zero if this date is equal the other time; a value greater than zero if this time is after the other time. The optional parameter <i>precision</i> [-3, 9] specifies the precision of the comparison. The default precision is 9 (nanoseconds). Please see with_precision for an explanation of the precision value.</p> <h3>is_leap_year</h3>
<pre>    $boolean = $tm-&gt;is_leap_year;
</pre>
<p>Returns a boolean indicating whether or not the year of the local date of this moment is a leap year.</p> <h3>to_string</h3>
<pre>    $string = $tm-&gt;to_string;
    $string = $tm-&gt;to_string([reduced =&gt; false]);
</pre>
<p>Returns a string representation of the instance. If the optional named boolean parameter <i>reduced</i> is true a shorter representation is attempted.</p>
<p>The string will be in one of the following representations:</p>

<pre>    YYYY-MM-DDThh:mm                (only if reduced =&gt; true)
    YYYY-MM-DDThh:mm:ss
    YYYY-MM-DDThh:mm:ss.fff
    YYYY-MM-DDThh:mm:ss.ffffff
    YYYY-MM-DDThh:mm:ss.fffffffff
</pre>
<p>Followed by a zone designator in one of the following representations:</p>

<pre>    Z
    ±hh                             (only if reduced =&gt; true)
    ±hh:mm
</pre>
<p>The shortest representation will be used where the omitted parts are implied to be zero.</p> <h3>strftime</h3>
<pre>    $string = $tm-&gt;strftime($format);
</pre>
<p>Formats time according to the conversion specifications in the given $format string. The format string consists of zero or more conversion specifications and ordinary characters. All ordinary characters are copied directly into the resulting string. A conversion specification consists of a percent sign &quot;%&quot; and one other character.</p>
<p>The following conversion specifications are supported:</p>
<dl> 
<dt>%a</dt> 
<dd>Replaced by the C locale's abbreviated day of the week name. Example: Mon, Tue, ..., Sun.</dd> 
<dt>%A</dt> 
<dd>Replaced by the C locale's full day of the week name. Example: Monday, Tuesday, ..., Sunday.</dd> 
<dt>%b</dt> 
<dd>Replaced by the C locale's abbreviated month name. Example: Jan, Feb, ..., Dec.</dd> 
<dt>%B</dt> 
<dd>Replaced by the C locale's full month name. Example: January, February, ..., December.</dd> 
<dt>%c</dt> 
<dd>Replaced by the C locale's date and time representation. Equivalent to &quot;%a %b %e %H:%M:%S %Y&quot;.</dd> 
<dt>%C</dt> 
<dd>Replaced by the year divided by 100 and truncated to an integer, as a decimal number [00, 99].</dd> 
<dt>%d</dt> 
<dd>Replaced by the day of the month as a decimal number [01, 31].</dd> 
<dt>%D</dt> 
<dd>Equivalent to &quot;%m/%d/%y&quot;.</dd> 
<dt>%e</dt> 
<dd>Replaced by the day of the month as a decimal number [1, 31]; a single digit is preceded by a space.</dd> 
<dt>%f</dt> 
<dd>Replaced by the fractional second including the preceding decimal point or by an empty string if no fractional seconds are present. This conversion specification permits use of an optional maximum field width [0, 9] where the default field width of 0 will use the shortest of the following representations:  <pre>    .fff        (millisecond)
    .ffffff     (microsecond)
    .fffffffff  (nanosecond)
    </pre> <p>Example:</p>  <pre>    $tm = Time::Moment-&gt;from_string('2012-12-24T15:30:45.123456Z');
    $tm-&gt;strftime('%f');    # '.123456'
    $tm-&gt;strftime('%3f');   # '.123'
    $tm-&gt;strftime('%9f');   # '.123456000'
    
    $tm = Time::Moment-&gt;from_string('2012-12-24T15:30:45Z');
    $tm-&gt;strftime('%f');    # ''
    $tm-&gt;strftime('%3f');   # ''
    </pre> <p>%3f is replaced by decimal point and exactly three fractional digits (zero-padded on the right or truncated if needed) if fractional seconds are present.</p> <p><i>This conversion specification is an extension to the</i> <i>&quot;IEEE Std 1003.1&quot; &lt;http://pubs.opengroup.org/onlinepubs/9699919799/functions/strftime.html&gt;</i>.</p> </dd> 
<dt>%F</dt> 
<dd>Equivalent to &quot;%Y-%m-%d&quot;.</dd> 
<dt>%g</dt> 
<dd>Replaced by the last 2 digits of the year of the week as a decimal number [00, 99].</dd> 
<dt>%G</dt> 
<dd>Replaced by the week-based year as a decimal number [0001, 9999].</dd> 
<dt>%h</dt> 
<dd>Equivalent to %b.</dd> 
<dt>%H</dt> 
<dd>Replaced by the hour of day (24-hour clock) as a decimal number [00, 23].</dd> 
<dt>%I</dt> 
<dd>Replaced by the hour of day (12-hour clock) as a decimal number [01, 12].</dd> 
<dt>%j</dt> 
<dd>Replaced by the day of the year as a decimal number [001, 366].</dd> 
<dt>%k</dt> 
<dd>Replaced by the hour of day (24-hour clock) as a decimal number [1, 23]; a single digit is preceded by a space. <p><i>This conversion specification is an extension to the</i> <i>&quot;IEEE Std 1003.1&quot; &lt;http://pubs.opengroup.org/onlinepubs/9699919799/functions/strftime.html&gt;</i>.</p> </dd> 
<dt>%l</dt> 
<dd>Replaced by the hour of day (12-hour clock) as a decimal number [1, 12]; a single digit is preceded by a space. <p><i>This conversion specification is an extension to the</i> <i>&quot;IEEE Std 1003.1&quot; &lt;http://pubs.opengroup.org/onlinepubs/9699919799/functions/strftime.html&gt;</i>.</p> </dd> 
<dt>%m</dt> 
<dd>Replaced by the month of the year as a decimal number [01, 12].</dd> 
<dt>%M</dt> 
<dd>Replaced by the minute of hour as a decimal number [00, 59].</dd> 
<dt>%n</dt> 
<dd>Replaced by a &lt;newline&gt; character.</dd> 
<dt>%N</dt> 
<dd>Replaced by the fractional second as a decimal number. This conversion specification permits use of an optional maximum field width [0, 9] where the default field width of 0 will use the shortest of the following representations:  <pre>    fff        (millisecond)
    ffffff     (microsecond)
    fffffffff  (nanosecond)
    </pre> <p>Example:</p>  <pre>    $tm = Time::Moment-&gt;from_string('2012-12-24T15:30:45.123456Z');
    $tm-&gt;strftime('%N');    # '123456'
    $tm-&gt;strftime('%3N');   # '123'
    $tm-&gt;strftime('%9N');   # '123456000'
    </pre> <p>%3N is replaced by exactly three fractional digits (zero-padded on the right or truncated if needed).</p> <p><i>This conversion specification is an extension to the</i> <i>&quot;IEEE Std 1003.1&quot; &lt;http://pubs.opengroup.org/onlinepubs/9699919799/functions/strftime.html&gt;</i>.</p> </dd> 
<dt>%p</dt> 
<dd>Replaced by the C locale's meridian notation. Example: AM, PM.</dd> 
<dt>%r</dt> 
<dd>Replaced by the C locale's time in a.m. and p.m. notation. Equivalent to &quot;%I:%M:%S %p&quot;.</dd> 
<dt>%R</dt> 
<dd>Replaced by the time in 24-hour notation. Equivalent to &quot;%H:%M&quot;.</dd> 
<dt>%s</dt> 
<dd>Replaced by the number of seconds from the epoch of 1970-01-01T00:00:00Z as a decimal number. <p><i>This conversion specification is an extension to the</i> <i>&quot;IEEE Std 1003.1&quot; &lt;http://pubs.opengroup.org/onlinepubs/9699919799/functions/strftime.html&gt;</i>.</p> </dd> 
<dt>%S</dt> 
<dd>Replaced by the second of hour as a decimal number [00, 59].</dd> 
<dt>%t</dt> 
<dd>Replaced by a &lt;tab&gt; character.</dd> 
<dt>%T</dt> 
<dd>Replaced by the time of day. Equivalent to &quot;%H:%M:%S&quot;.</dd> 
<dt>%u</dt> 
<dd>Replaced by the day of the week as a decimal number [1, 7], with 1 representing Monday.</dd> 
<dt>%U</dt> 
<dd>Replaced by the week number of the year as a decimal number [00, 53]. The first Sunday of January is the first day of week 1; days in the new year before this are in week 0.</dd> 
<dt>%V</dt> 
<dd>Replaced by the week number of the year (Monday as the first day of the week) as a decimal number [01, 53]. If the week containing 1 January has four or more days in the new year, then it is considered week 1. Otherwise, it is the last week of the previous year, and the next week is week 1. Both January 4th and the first Thursday of January are always in week 1.</dd> 
<dt>%w</dt> 
<dd>Replaced by the day of the week as a decimal number [0, 6], with 0 representing Sunday.</dd> 
<dt>%W</dt> 
<dd>Replaced by the week number of the year as a decimal number [00, 53]. The first Monday of January is the first day of week 1; days in the new year before this are in week 0.</dd> 
<dt>%x</dt> 
<dd>Replaced by the C locale's date representation. Equivalent to &quot;%m/%d/%y&quot;.</dd> 
<dt>%X</dt> 
<dd>Replaced by the C locale's time representation. Equivalent to &quot;%H:%M:%S&quot;.</dd> 
<dt>%y</dt> 
<dd>Replaced by the last two digits of the year as a decimal number [00, 99].</dd> 
<dt>%Y</dt> 
<dd>Replaced by the year as a decimal number [0001, 9999].</dd> 
<dt>%z</dt> 
<dd>Replaced by the offset from UTC in the ISO 8601 basic format (±hhmm).</dd> 
<dt>%:z</dt> 
<dd>Replaced by the offset from UTC in the ISO 8601 extended format (±hh:mm).</dd> 
<dt>%Z</dt> 
<dd>Replaced by the offset from UTC in the ISO 8601 extended format or by UTC designator (±hh:mm or Z).</dd> 
<dt>&quot;%%&quot;</dt> 
<dd>Replaced by %.</dd>
</dl> <h3>length_of_year</h3>
<pre>    $integer = $tm-&gt;length_of_year;
</pre>
<p>Returns the length of the year in days [365, 366].</p> <h3>length_of_quarter</h3>
<pre>    $integer = $tm-&gt;length_of_quarter;
</pre>
<p>Returns the length of the quarter of the year in days [90, 92].</p> <h3>length_of_month</h3>
<pre>    $integer = $tm-&gt;length_of_month;
</pre>
<p>Returns the length of the month of the year in days [28, 31].</p> <h3>length_of_week_year</h3>
<pre>    $integer = $tm-&gt;length_of_week_year;
</pre>
<p>Returns the length of the week of the year in weeks [52, 53].</p> <h3>utc_rd_values</h3>
<pre>    ($rdn, $sod, $nanosecond) = $tm-&gt;utc_rd_values;
</pre>
<p>Returns a list of three elements:</p>
<dl> 
<dt>$rdn</dt> 
<dd>The number of integral days from the Rata Die epoch of 0000-12-31.</dd> 
<dt>$sod</dt> 
<dd>The second of the day [0, 86_399].</dd> 
<dt>$nanosecond</dt> 
<dd>The nanosecond of the second [0, 999_999_999].</dd>
</dl> <h3>utc_rd_as_seconds</h3>
<pre>    $seconds = $tm-&gt;utc_rd_as_seconds;
</pre>
<p>Returns the number of integral seconds from the Rata Die epoch of 0000-12-31T00:00:00Z.</p> <h3>local_rd_values</h3>
<pre>    ($rdn, $sod, $nanosecond) = $tm-&gt;local_rd_values;
</pre>
<p>Returns a list of three elements:</p>
<dl> 
<dt>$rdn</dt> 
<dd>The number of integral days from the Rata Die epoch of 0000-12-31.</dd> 
<dt>$sod</dt> 
<dd>The second of the day [0, 86_399].</dd> 
<dt>$nanosecond</dt> 
<dd>The nanosecond of the second [0, 999_999_999].</dd>
</dl> <h3>local_rd_as_seconds</h3>
<pre>    $seconds = $tm-&gt;local_rd_as_seconds;
</pre>
<p>Returns the number of integral seconds from the Rata Die epoch of 0000-12-31T00:00:00.</p> <h2>OVERLOADED OPERATORS</h2> <h3>stringification</h3>
<pre>    $string = &quot;$tm&quot;;
</pre>
<p>The $string will be in one of the following representations:</p>

<pre>    YYYY-MM-DDThh:mm:ss
    YYYY-MM-DDThh:mm:ss.fff
    YYYY-MM-DDThh:mm:ss.ffffff
    YYYY-MM-DDThh:mm:ss.fffffffff
</pre>
<p>Followed by a zone designator in one of the following representations:</p>

<pre>    Z
    ±hh:mm
</pre>
<p>The shortest representation will be used where the omitted parts are implied to be zero. This representation is conformant with ISO 8601 profiles, such as:</p>
<ul> <li>RFC 3339 Date and Time on the Internet: Timestamps &lt;http://tools.ietf.org/html/rfc3339&gt;</li> <li>RFC 4287 The Atom Syndication Format &lt;http://tools.ietf.org/html/rfc4287#section-3.3&gt;</li> <li>W3C Date and Time Formats &lt;http://www.w3.org/TR/NOTE-datetime&gt;</li> <li>HTML5 &lt;http://www.w3.org/TR/html5/infrastructure.html#global-dates-and-times&gt;</li> <li>XML Schema &lt;http://www.w3.org/TR/xmlschema-2/#dateTime&gt;</li>
</ul>
<p>The &quot;to_string&quot; method or the &quot;strftime&quot; format string &quot;%Y-%m-%dT%H:%M:%S%f%Z&quot; produces an equivalent string representation:</p>

<pre>    &quot;$tm&quot; eq $tm-&gt;to_string;
    &quot;$tm&quot; eq $tm-&gt;strftime(&quot;%Y-%m-%dT%H:%M:%S%f%Z&quot;);
</pre>
<p>The total length of the string representation will be between 20 and 35 characters (inclusive).</p> <h3>comparison</h3>
<pre>    $integer      = $tm1 &lt;=&gt; $tm2;
    
    $boolean      = $tm1 == $tm2;
    $boolean      = $tm1 != $tm2;
    $boolean      = $tm1 &lt;  $tm2;
    $boolean      = $tm1 &gt;  $tm2;
    $boolean      = $tm1 &lt;= $tm2;
    $boolean      = $tm1 &gt;= $tm2;
</pre> <h2>SERIALIZATION</h2> <h3>Storable</h3>
<p>The serialized representation of a &quot;Time::Moment&quot; is a string of 16 bytes that contains MAGIC (2 bytes), time zone offset from UTC (2 bytes), the number of days from Rata Die (4 bytes), second of the day (4 bytes) and nanosecond of the second (4 bytes).</p>
<p>The total size of the serialized &quot;Time::Moment&quot; instance using &quot;nfreeze&quot; is 34 bytes.</p> <h3>JSON</h3>
<p>&quot;Time::Moment&quot; implements a &quot;TO_JSON&quot; method that returns the stringified representation of the instance.</p> <h3>CBOR</h3>
<p>&quot;Time::Moment&quot; implements a &quot;TO_CBOR&quot; method that returns the stringified representation of the instance using tag 0 (<i>standard date/time string</i>).</p>
<p>See CBOR::XS, RFC 7049 Section 2.4.1 &lt;http://tools.ietf.org/html/rfc7049#section-2.4.1&gt; and &quot;eg/cbor.pl&quot; for an example how to roundtrip instances of &quot;Time::Moment&quot;.</p> <h3>Sereal</h3>
<p>Sereal version 2.030 or later implements support for the generic serialization protocol &quot;FREEZE/THAW&quot;.</p> <h3>FREEZE/THAW</h3>
<p>&quot;Time::Moment&quot; implements a &quot;FREEZE&quot; method that returns the stringified representation of the instance and a &quot;THAW&quot; method according to the serialization protocol specified in Types::Serialiser.</p> <h2>EXAMPLE FORMAT STRINGS</h2> <h3>ISO 8601 - Data elements and interchange formats</h3>
<p><i>Date</i></p>
<p>Calendar date - 24 December 2012</p>

<pre>    Basic format:               Example:
    %Y%m%d                      20121224
    %Y%m                        201212      (reduced accuracy)
    Extended format:            Example:
    %Y-%m-%d                    2012-12-24
    %Y-%m                       2012-12     (reduced accuracy)
</pre>
<p>Ordinal date - 24 December 2012</p>

<pre>    Basic format:               Example:
    %Y%j                        2012359
    
    Extended format:            Example:
    %Y-%j                       2012-359
</pre>
<p>Week date - Monday, 24 December 2012</p>

<pre>    Basic format:               Example:
    %GW%V%u                     2012W521
    %GW%V                       2012W52     (reduced accuracy)
    Extended format:            Example:
    %G-W%V-%u                   2012-W52-1
    %G-W%V                      2012-W52    (reduced accuracy)
</pre>
<p><i>Time of day</i></p>
<p>Local time - 30 minutes and 45 seconds past 15 hours</p>

<pre>    Basic format:               Example:
    %H%M%S                      153045
    %H%M                        1530        (reduced accuracy)
    Extended format:            Example:
    %H:%M:%S                    15:30:45
    %H:%M                       15:30       (reduced accuracy)
</pre>
<p>Local time with decimal fractions - 30 minutes and 45 and a half second past 15 hours</p>

<pre>    Basic format:               Example:
    %H%M%S%f                    153045.500
    %H%M%S.%1N                  153045.5
    Extended format:            Example:
    %H:%M:%S%f                  15:30:45.500
    %H:%M:%S.%1N                15:30:45.5
</pre>
<p>Local time and the difference from UTC - 30 minutes and 45 seconds past 15 hours, one hour ahead of UTC</p>

<pre>    Basic format:               Example:
    %H%M%S%z                    153045+0100
    Extended format:            Example:
    %H:%M:%S%Z                  15:30:45+01:00
</pre>
<p><i>Date and time of day</i></p>
<p>Combinations of calendar date and time of day</p>

<pre>    Basic format:               Example:
    %Y%m%dT%H%M%S%z             20121224T153045+0100
    %Y%m%dT%H%M%S%f%z           20121224T153045.500+0100
    %Y%m%dT%H%M%z               20121224T1530+0100      (reduced accuracy)
    Extended format:            Example:
    %Y-%m-%dT%H:%M:%S%Z         2012-12-24T15:30:45+01:00
    %Y-%m-%dT%H:%M:%S%f%Z       2012-12-24T15:30:45.500+01:00
    %Y-%m-%dT%H:%M%Z            2012-12-24T15:30+01:00  (reduced accuracy)
</pre>
<p>Combinations of ordinal date and time of day</p>

<pre>    Basic format:               Example:
    %Y%jT%H%M%S%z               2012359T153045+0100
    %Y%jT%H%M%S%f%z             2012359T153045.500+0100
    %Y%jT%H%M%z                 2012359T1530+0100       (reduced accuracy)
    Extended format:            Example:
    %Y-%jT%H:%M:%S%Z            2012-359T15:30:45+01:00
    %Y-%jT%H:%M:%S%f%Z          2012-359T15:30:45.500+01:00
    %Y-%jT%H:%M%Z               2012-359T15:30+01:00    (reduced accuracy)
</pre>
<p>Combinations of week date and time of day</p>

<pre>    Basic format:               Example:
    %GW%V%uT%H%M%S%z            2012W521T153045+0100
    %GW%V%uT%H%M%S%f%z          2012W521T153045.500+0100
    %GW%V%uT%H%M%f%z            2012W521T1530+0100      (reduced accuracy)
    Extended format:            Example:
    %G-W%V-%uT%H:%M:%S%Z        2012-W52-1T15:30:45+01:00
    %G-W%V-%uT%H:%M:%S%f%Z      2012-W52-1T15:30:45.500+01:00
    %G-W%V-%uT%H:%M%Z           2012-W52-1T15:30+01:00  (reduced accuracy)
</pre> <h3>ISO 9075 - Information technology - Database languages - SQL</h3>
<p>Literal values from Part 2: Foundation (SQL/Foundation)</p>

<pre>    Date:                       Example:
    %Y-%m-%d                    2012-12-24
    
    Time:                       Example:
    %H:%M:%S                    15:30:45
    %H:%M:%S%f                  15:30:45.500
    
    Timestamp:                  Example:
    %Y-%m-%d %H:%M:%S           2012-12-24 15:30:45
    %Y-%m-%d %H:%M:%S %:z       2012-12-24 15:30:45 +01:00
    %Y-%m-%d %H:%M:%S%f         2012-12-24 15:30:45.500
    %Y-%m-%d %H:%M:%S%f %:z     2012-12-24 15:30:45.500 +01:00
</pre> <h3>RFC 1123 - Requirements for Internet Hosts</h3>
<p>RFC 822 &lt;http://tools.ietf.org/html/rfc822#section-5&gt; as updated by RFC 1123 &lt;http://tools.ietf.org/html/rfc1123&gt;.</p>

<pre>    Format:                     Example:
    %a, %d %b %Y %H:%M:%S %z    Mon, 24 Dec 2012 15:30:45 +0100
</pre> <h3>RFC 2616 - HTTP/1.1</h3>
<p>RFC 2616 - 3.3.1 Full Date &lt;http://tools.ietf.org/html/rfc2616#section-3.3.1&gt;.</p>

<pre>    Format:                     Example:
    %a, %d %b %Y %H:%M:%S GMT   Mon, 24 Dec 2012 14:30:45 GMT
</pre>
<p>An HTTP date value represents time as an instance of UTC:</p>

<pre>    $string = $tm-&gt;at_utc-&gt;strftime(&quot;%a, %d %b %Y %H:%M:%S GMT&quot;);
</pre> <h3>RFC 5322 - Internet Message Format</h3>
<p>RFC 5322 - 3.3. Date and Time Specification &lt;http://tools.ietf.org/html/rfc5322#section-3.3&gt;.</p>

<pre>    Format:                     Example:
    %a, %d %b %Y %H:%M:%S %z    Mon, 24 Dec 2012 15:30:45 +0100
    %a, %d %b %Y %H:%M %z       Mon, 24 Dec 2012 15:30 +0100
    %d %b %Y %H:%M:%S %z        24 Dec 2012 15:30:45 +0100
    %d %b %Y %H:%M %z           24 Dec 2012 15:30 +0100
</pre> <h2>SUPPORTED CALENDARS</h2>
<p>Time::Moment primarily supports four distinct calendars through &quot;-&gt;from_string&quot; as well as accessor and adjustor (&quot;-&gt;with&quot;) methods.</p> <h3>Calendar Date (ISO 8601)</h3>
<p>The calendar date format represents a traditional date system based on the year, month, and day. It is structured as &quot;YYYY-MM-DD&quot; where &quot;YYYY&quot; is the year, &quot;MM&quot; is the two-digit month number (ranging from 01 for January to 12 for December), and &quot;DD&quot; is the two-digit day of the month (ranging from 01 to 31, depending on the month).</p>
<p>Examples in both basic and extended formats:</p>
<dl> 
<dt>•</dt> 
<dd>December 17, 2024</dd>
</dl> <ul> <li>Extended format: &quot;2024-12-17&quot;</li> <li>Basic format: 20241217</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>July 1, 2024</dd>
</dl> <ul> <li>Extended format: &quot;2024-07-01&quot;</li> <li>Basic format: 20240701</li>
</ul> 
<p>To construct a Time::Moment instance for July 1, 2024:</p>

<pre>    $tm = Time::Moment-&gt;new( year =&gt; 2024, month =&gt; 7, day =&gt; 1 );
</pre>
<p>See &quot;Date&quot; for example &quot;strftime&quot; conversion specifications.</p> <h3>Ordinal Date (ISO 8601)</h3>
<p>The ordinal date format represents a date using the year and the day of the year. It is structured as &quot;YYYY-DDD&quot;, where &quot;YYYY&quot; represents the year, and &quot;DDD&quot; is the day of the year, a three-digit number ranging from 001 to 365 (or 366 for leap years).</p>
<p>Examples in both basic and extended formats:</p>
<dl> 
<dt>•</dt> 
<dd>First day of 2024</dd>
</dl> <ul> <li>Extended format: &quot;2024-001&quot;</li> <li>Basic format: 2024001</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>366th day of 2024 (last day of the year, leap year)</dd>
</dl> <ul> <li>Extended format: &quot;2024-366&quot;</li> <li>Basic format: 2024366</li>
</ul> 
<p>To construct a Time::Moment instance for the 366th day of 2024:</p>

<pre>    $tm = Time::Moment-&gt;new( year =&gt; 2024 )
                      -&gt;with_day_of_year(366);
</pre>
<p>See &quot;Date&quot; for example &quot;strftime&quot; conversion specifications.</p> <h3>Week Date (ISO 8601)</h3>
<p>The week date format is a standardized way to represent dates based on the week of the year. It is structured as &quot;YYYY-Www-D&quot;, where &quot;YYYY&quot; represents the week-based year, which may differ from the calendar year in certain cases. &quot;Www&quot; is the two-digit week number, ranging from 01 to 53, indicating the specific week of the year. The final component, &quot;D&quot;, represents the day of the week, with values from 1 (Monday) to 7 (Sunday).</p>
<p>The system standardizes the structure of years by defining the first week (&quot;W01&quot;) as the week that includes the first Thursday of the calendar year. Consequently, most years consist of 52 weeks, but some may have 53 weeks depending on how the weeks align with the calendar.</p>
<p>The week year may differ from the calendar year at the beginning or end of the year, for example:</p>
<ul> <li>If January 1 falls on a Friday, Saturday, or Sunday, those days will belong to the last week of the previous week year.</li> <li>Similarly, if December 31 falls on a Monday, Tuesday, or Wednesday, those days will belong to the first week of the next week year.</li>
</ul>
<p>This system ensures consistency for weeks but can cause overlaps or shifts between calendar and week years.</p>
<p>Examples in both basic and extended formats:</p>
<dl> 
<dt>•</dt> 
<dd>Monday of the first week of 2024</dd>
</dl> <ul> <li>Extended format: &quot;2024-W01-1&quot;</li> <li>Basic format: &quot;2024W011&quot;</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Sunday of the 52nd week of 2023</dd>
</dl> <ul> <li>Extended format: &quot;2023-W52-7&quot;</li> <li>Basic format: &quot;2023W527&quot;</li>
</ul> 
<p>Note: The standard defines week 01 as the week containing the first Thursday of the calendar year, which is equivalent to the week that includes January 4, due to the interdependent properties of the week.</p>
<p>To construct a Time::Moment instance for Sunday of the 52nd week of 2023:</p>

<pre>    $tm = Time::Moment-&gt;new( year =&gt; 2023, day =&gt; 4 )
                      -&gt;with_week(52)
                      -&gt;with_day_of_week(7);
</pre>
<p>See &quot;Date&quot; for example &quot;strftime&quot; conversion specifications.</p> <h3>Quarter Date (Non-Standard)</h3>
<p>The quarter date format represents a date based on the year, the quarter of the year, and day within the quarter. It is structured as &quot;YYYY-Qq-dd&quot;, where &quot;YYYY&quot; is the year, &quot;Qq&quot; indicates the quarter (&quot;Q1&quot;, &quot;Q2&quot;, &quot;Q3&quot;, or &quot;Q4&quot;), and &quot;dd&quot; is the day of the quarter, ranging from 01 to 92 depending on the quarter. For example, &quot;Q1&quot; refers to the first quarter, which includes January, February, and March; &quot;Q2&quot; refers to the second quarter (April, May, and June), and so on.</p>
<p>Examples in both basic and extended formats:</p>
<dl> 
<dt>•</dt> 
<dd>First day of the first quarter of 2024</dd>
</dl> <ul> <li>Extended format: &quot;2024-Q1-01&quot;</li> <li>Basic format: &quot;2024Q101&quot;</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>45th day of the second quarter of 2023</dd>
</dl> <ul> <li>Extended format: &quot;2023-Q2-45&quot;</li> <li>Basic format: &quot;2023Q245&quot;</li>
</ul> 
<p>To construct a Time::Moment instance for 45th day of the second quarter of 2023:</p>

<pre>    $tm = Time::Moment-&gt;new( year =&gt; 2023 )
                      -&gt;with_quarter(2)
                      -&gt;with_day_of_quarter(45);
</pre> <h2>TIME AND CALENDAR ARITHMETIC</h2>
<p>Time and Calendar Arithmetic refers to operations involving the addition, subtraction, or comparison of temporal values. These operations can involve either <b>precise time units</b> (such as seconds, minutes, and hours) or <b>calendar units</b> (like days, months, and years). These two types of arithmetic are fundamentally different due to their distinct characteristics.</p>
<p>Mixing <b>calendar units</b> and <b>time units</b> can lead to confusion and inaccuracies because they adhere to different principles:</p> <h3>1. Calendar Units Are Variable</h3>
<dl> 
<dt>•</dt> 
<dd><b>Days, months, and years</b> do not have consistent lengths:</dd>
</dl> <ul> <li>A day is generally 24 hours, but events like daylight saving time changes or leap seconds can alter this.</li> <li>A month can vary between 28, 29, 30, or 31 days.</li> <li>A year can be 365 or 366 days (leap years).</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>In contrast, time units such as seconds, minutes, and hours are fixed. For instance, there are always 60 seconds in a minute and 60 minutes in an hour.</dd>
</dl>
<p><b>Example:</b> Adding 1 calendar month to January 31 may result in February 28 (or 29 in a leap year) rather than February 31, which does not exist.</p> <h3>2. Conceptual Differences Between Calendar and Time Units</h3>
<ul> <li><b>Calendar units</b> are positional and relate to transitions within a calendar system. For example, moving from &quot;December 31 to January 1&quot; indicates crossing into a new day, even if only 1 second has passed.</li> <li><b>Time units</b> measure exact durations, such as the total number of seconds, minutes, or hours between two timestamps.</li>
</ul>
<p><b>Example:</b> The difference between &quot;2012-12-31T23:59:59Z&quot; and &quot;2013-01-01T00:59:59Z&quot;:</p>
<ul> <li>In <b>calendar terms</b>, this spans 2 calendar days, as moving even 1 second into January 1 is considered a new day.</li> <li>In <b>time units</b>, the difference is precisely 1 hour or 60 minutes.</li>
</ul> <h3>3. Risks of Mixing Units</h3>
<dl> 
<dt>•</dt> 
<dd>Mixing calendar and time units can lead to misleading interpretations:</dd>
</dl> <ul> <li>Phrases like &quot;1 day and 2 hours&quot; might be ambiguous if not explicitly tied to a specific time context.</li> <li>A span of &quot;24 hours&quot; does not always equate to &quot;1 calendar day,&quot; particularly when factors like daylight saving time come into play.</li>
</ul>  <h3>When to Use Each Type of Arithmetic</h3>
<ul> <li>Use <b>calendar units</b> when dealing with schedules, recurring events, or positional changes within a date system (e.g., adding months to calculate an anniversary).</li> <li>Use <b>time units</b> when working with precise durations, such as timers, interval measurements, or elapsed time calculations.</li>
</ul> <h2>TIME ZONES</h2>
<p>A &quot;Time::Moment&quot; instance represents a precise point in time but does not account for time zones. When performing arithmetic or modifying components of the local date/time, it may be necessary to apply a time zone conversion to ensure accurate representation.</p>
<p>&quot;Time::Moment&quot; is API compatible with DateTime::TimeZone and DateTime::TimeZone::Tzfile.</p> <h3>Converting from instant time to designated time zone</h3>
<pre>    $tm = Time::Moment-&gt;new(
        year   =&gt; 2012,
        month  =&gt; 12,
        day    =&gt; 24,
        hour   =&gt; 15
    );
    $zone   = DateTime::TimeZone-&gt;new(name =&gt; 'America/New_York');
    $offset = $zone-&gt;offset_for_datetime($tm) / 60;
    
    say $tm-&gt;with_offset_same_instant($offset); # 2012-12-24T10-05
</pre> <h3>Converting from local time to designated time zone</h3>
<pre>    $tm = Time::Moment-&gt;new(
        year   =&gt; 2012,
        month  =&gt; 12,
        day    =&gt; 24,
        hour   =&gt; 15
    );
    $zone   = DateTime::TimeZone-&gt;new(name =&gt; 'America/New_York');
    $offset = $zone-&gt;offset_for_local_datetime($tm) / 60;
    
    say $tm-&gt;with_offset_same_local($offset); # 2012-12-24T15-05
</pre> <h3>The Effect of Daylight Saving Time</h3>
<p>The time zone <i>Europe/Brussels</i> has 01:00 UTC as standard time, and 02:00 UTC as daylight savings time, with transition dates according to the European Summer Time &lt;http://en.wikipedia.org/wiki/Summer_Time_in_Europe&gt;.</p>

<pre>    $zone = DateTime::TimeZone-&gt;new(name =&gt; 'Europe/Brussels');
    
    sub convert_from_instant {
        my ($tm, $zone) = @_;
        my $offset = $zone-&gt;offset_for_datetime($tm) / 60;
        return $tm-&gt;with_offset_same_instant($offset);
    }
    
    sub convert_from_local {
        my ($tm, $zone) = @_;
        my $offset = $zone-&gt;offset_for_local_datetime($tm) / 60;
        return $tm-&gt;with_offset_same_local($offset);
    }
</pre>
<p>European Summer Time begins (clocks go forward) at 01:00 UTC on the last Sunday in March, in 2014 the transition date was March 30.</p>

<pre>    $tm1 = Time::Moment-&gt;from_string('2014-03-29T12+01');
    $tm2 = $tm1-&gt;plus_hours(24);
    say convert_from_instant($tm2, $zone); # 2014-03-30T13+02
    say convert_from_local($tm2, $zone);   # 2014-03-30T12+02
</pre>
<p>During the transition from standard time to daylight savings time, the local time interval between 02:00:00 and 02:59:59 does not exist. Local time values in that interval are invalid. &quot;DateTime::TimeZone&quot; raises an exception when attempting to convert non-existing local time.</p>

<pre>    $tm1 = Time::Moment-&gt;from_string('2014-03-29T22+01');
    $tm2 = $tm1-&gt;plus_hours(4);
    say convert_from_instant($tm2, $zone); # 2014-03-30T03+02
    say convert_from_local($tm2, $zone);   # raises an exception
</pre>
<p>European Summer Time ends (clocks go backward) at 01:00 UTC on the last Sunday in October, in 2014 the transition date was October 26.</p>

<pre>    $tm1 = Time::Moment-&gt;from_string('2014-10-25T12+02');
    $tm2 = $tm1-&gt;plus_hours(24);
    say convert_from_instant($tm2, $zone); # 2014-10-26T11+01
    say convert_from_local($tm2, $zone);   # 2014-10-26T12+01
</pre>
<p>During the transition from daylight savings time to standard time, the local time interval between 02:00:00 and 02:59:59 is repeated. Local time values in that interval are ambiguous because they occur twice. When &quot;DateTime::TimeZone&quot; converts an ambiguous local time it returns the numerically lowest offset (usually the standard one).</p>

<pre>    $tm1 = Time::Moment-&gt;from_string('2014-10-25T22+02');
    $tm2 = $tm1-&gt;plus_hours(4);
    say convert_from_instant($tm2, $zone); # 2014-10-26T02+02
    say convert_from_local($tm2, $zone);   # 2014-10-26T02+01
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>(F)</b> Usage: %s</dt> 
<dd>Method called with wrong number of arguments.</dd> 
<dt><b>(F)</b> Parameter '%s' is out of range</dt> 
 
<dt><b>(F)</b> Parameter '%s' is out of the range [%d, %d]</dt> 
 
<dt><b>(F)</b> Cannot coerce object of type %s to Time::Moment</dt> 
 
<dt><b>(F)</b> Could not parse the given string</dt> 
 
<dt><b>(F)</b> %s is not an instance of Time::Moment</dt> 
 
<dt><b>(F)</b> A %s object can only be compared to another %s object ('%s', '%s')</dt> 

</dl> <h2>THREAD SAFETY</h2>
<p>&quot;Time::Moment&quot; is thread safe.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>Time::Piece</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/chansen/p5-time-moment/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>SOURCE CODE</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/chansen/p5-time-moment&gt;</p>

<pre>    git clone https://github.com/chansen/p5-time-moment
</pre> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2017 by Christian Hansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
