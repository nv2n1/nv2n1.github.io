---

title: "datetime(3)"
name: "datetime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime/"
description: "FBB::DateTime – Performs Date and Time Computations"
---

<p>FBB::DateTime – Performs Date and Time Computations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/datetime&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::DateTime</b> objects contain and represent date and time values. Individual date and time fields can be requested or modified, returning `sanitized’ times (e.g., a date like March 33 or a time like 56 hours are never returned; instead the next month or day is returned). Times may be specified in local time (according to the computer’s idea of what the local time is), in <i>Universal Time Coordinated</i> (<i>UTC</i>) time values, as a time in a named timezone, or as a time in a user-defined timezone. Refer to the section <b>TIMEZONES</b> below for a detailed description of how timezones can be specified.</p>
<p>Dates/times represented by <i>DateTime</i> objects may be modified by adding, subtracting, or setting (<i>std::chrono</i>) seconds, minutes, or hours, or by specifying (a selection of) fields of <i>tm structs</i>.</p>
<p>Date/time modificationsthese are always performed relative to the <i>DateTime</i> object’s current timezone (which may be <i>UTC</i>, local or another timezone). Conversions between timezones (including the <i>UTC</i> `timezone’) are also supported.</p>
<p><i>DateTime</i> objects can be constructed in many ways. Dates and times may be specified as UTC time, as local time, as (<i>std::chrono::minutes</i>) shifts with respect to UTC time, or as a date and time in other (user defined) time zones. Negative time offsets refer to timezones West of Greenwich, and positive offsets refer to timezones East of Greenwich: these offsets represent the zones’ local time differences with UTC time. Timezone offsets are always computed modulo 12 hours, as timezones may at most differ 12 hours from UTC.</p>
<p><i>DateTime</i> objects always contain date and time points in seconds since the beginning of the `epoch’ (midnight Jan 1, 1970 UTC). The <b>C</b> function <b><a href="/docs/linux/man/2-time/">time</a></b>(2) returns this value for the current date and time (assuming that the computer’s clock has properly been synchronized).</p>
<p>Daylight Saving Time (DST), when defined for <i>DateTime</i> objects’ zones is automatically applied when DST is active. E.g., when a <i>DateTime</i> object’s time represents 12:00 hr., and it zone’s DST (using a standard +1 hour shift) becomes active tomorrow, then the object’s time shows 13:00 hr. when 1 day is added to its current date/time.</p>
<p>Handling time is complex. The <b>C</b> function <b><a href="/docs/linux/man/2-time/">time</a></b>(2) returns the time in seconds since the beginning of the epoch. Beyond that, simplicity ends, and the reader is referred to Eric S. Raymond’s (2007) coverage of the complexities of handling time: see http://www.catb.org/esr/time-programming (this document is also included in bobcat’s repository).</p> <h2>TIMEZONES</h2>
<p><i>DateTime’s</i> nested class <i>Zone</i> is used to specify time zones. Time zones have various configurable components:</p>
<dl> 
<dt>o</dt> 
<dd>The time shift itself. E.g., Central European Time (CET) uses a shift of one hour: when UTC time is noon, then it’s 13:00 h. CET. The time shift doesn’t have to be multiples of full hours. E.g., India uses a time shift of +5:30 h relative to UTC.</dd> 
<dt>o</dt> 
<dd>Maybe a Daylight Saving Time. Most timezones use a +1 hour DST shift: when in the previous example DST is active then CET’s local time is 14:00 h. Some countries do not use DST shifts. E.g., Afghanistan doesn’t use a DST shift.</dd> 
<dt>o</dt> 
<dd>A date-interval in which the DST is used may be standard. E.g., it starts at 02:00 h. (local time, becoming 03:00 DST), the last Sunday in March, and ends at 02:00 h. (local time, resetting DST 03:00 to 02:00) the last Sunday in October.</dd> 
<dt>o</dt> 
<dd>Other calendar intervals may apply. E.g., in 2019 New Zealand’s DST starts September 29, and ends April 7th.</dd> 
<dt>o</dt> 
<dd>In practice, DST shifts are equal to 1 hour, although there’s no formal requirement for that.  </dd>
</dl>
<p><i>DataTime::Zone’s</i> class offers a variety of means for specifying time zones with or without support for DST. Time shifts can be positive or negative and are specified in hours and optionally minutes. E.g., -8 or -8:00 for a timezone 8 hours earlier than UTC (noon at UTC becomes 04:00 in this timezone) or +5:30 for a time zone later than UTC (noon at UTC becomes 17:30 in that timezone). Timezones can be given names (which may or may not be the names of the `standard’ time zones like CET or PST) but can also be constructed by providing</p>
<dl> 
<dt>o</dt> 
<dd>a mere shift relative to UTC, no DST.</dd> 
<dt>o</dt> 
<dd>a shift relative to UTC, using a standard DST (1 hour) time shift. In this case the computer’s idea of the calendar interval in which DST is active is used;</dd> 
<dt>o</dt> 
<dd>a shift relative to UTC, using a specified DST time shift as well as a specified calendar interval, optionally specifying the time when the DST calendar interval starts and/or ends.  </dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMS</h2>
<p>The class <i>DateTime</i> defines the following enums:</p>
<p><b>DateTime::Month</b> <br/> This enumeration has the following values which are ordered using the default <b>C++</b> <i>enum</i> values:</p>
<dl> 
<dt>o</dt> 
<dd><b>JANUARY</b>,</dd> 
<dt>o</dt> 
<dd><b>FEBRUARY</b>,</dd> 
<dt>o</dt> 
<dd><b>MARCH</b>,</dd> 
<dt>o</dt> 
<dd><b>APRIL</b>,</dd> 
<dt>o</dt> 
<dd><b>MAY</b>,</dd> 
<dt>o</dt> 
<dd><b>JUNE</b>,</dd> 
<dt>o</dt> 
<dd><b>JULY</b>,</dd> 
<dt>o</dt> 
<dd><b>AUGUST</b>,</dd> 
<dt>o</dt> 
<dd><b>SEPTEMBER</b>,</dd> 
<dt>o</dt> 
<dd><b>OCTOBER</b>,</dd> 
<dt>o</dt> 
<dd><b>NOVEMBER</b>,</dd> 
<dt>o</dt> 
<dd><b>DECEMBER</b>.  </dd>
</dl>
<p>Standard 3-letter abbreviations can also be used (e.g., <i>DateTime::Jul</i>):</p>
<dl> 
<dt>o</dt> 
<dd><b>Jan</b>,</dd> 
<dt>o</dt> 
<dd><b>Feb</b>,</dd> 
<dt>o</dt> 
<dd><b>Mar</b>,</dd> 
<dt>o</dt> 
<dd><b>Apr</b>,</dd> 
<dt>o</dt> 
<dd><b>May </b>,</dd> 
<dt>o</dt> 
<dd><b>Jun</b>,</dd> 
<dt>o</dt> 
<dd><b>Jul</b>,</dd> 
<dt>o</dt> 
<dd><b>Aug</b>,</dd> 
<dt>o</dt> 
<dd><b>Sep</b>,</dd> 
<dt>o</dt> 
<dd><b>Oct</b>,</dd> 
<dt>o</dt> 
<dd><b>Nov</b>,</dd> 
<dt>o</dt> 
<dd><b>Dec</b>.  </dd>
</dl>
<p><b>DateTime::Relative</b> <br/> This enumeration is used with the <i>setMonth()</i> member (see below). It has the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>THIS_WEEK</b>,</dd> 
<dt>o</dt> 
<dd><b>THIS_YEAR</b>,</dd> 
<dt>o</dt> 
<dd><b>LAST</b>,</dd> 
<dt>o</dt> 
<dd><b>NEXT</b>  </dd>
</dl>
<p><b>DateTime::TimeFields</b> <br/> This enumeration has the following values which can be <i>bit_or</i>-ed when calling the member <i>setFields()</i>:</p>
<dl> 
<dt>o</dt> 
<dd><b>SECONDS</b></dd> 
<dt>o</dt> 
<dd><b>MINUTES</b></dd> 
<dt>o</dt> 
<dd><b>HOURS</b></dd> 
<dt>o</dt> 
<dd><b>MONTHDAY</b></dd> 
<dt>o</dt> 
<dd><b>MONTH</b></dd> 
<dt>o</dt> 
<dd><b>YEAR</b>  </dd>
</dl>
<p><b>DateTime::TimeType</b> <br/> This enumeration has the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>LOCALTIME</b>: the <i>DateTime</i> object’s date and time use a shift relative to UTC according to the object’s configured time zone.</dd> 
<dt>o</dt> 
<dd><b>UTC</b>: the object’s date and time represent the Universal Time Coordinated.  </dd>
</dl>
<p><b>DateTime::Weekday</b> <br/> This enumeration has the following values which are ordered using the default <b>C++</b> <i>enum</i> values:</p>
<dl> 
<dt>o</dt> 
<dd><b>SUNDAY</b>,</dd> 
<dt>o</dt> 
<dd><b>MONDAY</b>,</dd> 
<dt>o</dt> 
<dd><b>TUESDAY</b>,</dd> 
<dt>o</dt> 
<dd><b>WEDNESDAY</b>,</dd> 
<dt>o</dt> 
<dd><b>THURSDAY</b>,</dd> 
<dt>o</dt> 
<dd><b>FRIDAY</b>,</dd> 
<dt>o</dt> 
<dd><b>SATURDAY</b>.  </dd>
</dl>
<p>Standard 3-letter abbreviations can also be used (e.g., <i>DateTime::Wed</i>):</p>
<dl> 
<dt>o</dt> 
<dd><b>Sun</b>,</dd> 
<dt>o</dt> 
<dd><b>Mon</b>,</dd> 
<dt>o</dt> 
<dd><b>Tue</b>,</dd> 
<dt>o</dt> 
<dd><b>Wed</b>,</dd> 
<dt>o</dt> 
<dd><b>Thu</b>,</dd> 
<dt>o</dt> 
<dd><b>Fri</b>,</dd> 
<dt>o</dt> 
<dd><b>Sat</b>.  </dd>
</dl> <h2>TEXTUAL TIME REPRESENTATIONS</h2>
<p><i>DateTime</i> objects may also be defined using textual time-representations. In addition, the date/time represented by <i>DateTime</i> objects may be altered using textual time representations extracted from <i>istreams</i>.</p>
<p>The following time formats (shown by example) are recognized:</p>
<dl> 
<dt>o</dt> 
<dd><i>Mon Dec 3 13:29:11 2018</i>, as displayed by <i>put_time(..., &quot;%c&quot;)</i>;</dd> 
<dt>o</dt> 
<dd><i>Mon Dec 3 13:29:11 CET 2018</i>, as displayed by the <b><a href="/docs/linux/man/1-date/">date</a></b>(1) program. When this format is used the specified zone name must have been defined. <i>CET</i> is defined by default, other time zones can easily be defined using, e.g., the member <i>DateTime::Zone::read</i> (see section <b>ZONE MEMBERS</b>).</dd> 
<dt>o</dt> 
<dd><i>Mon, 03 Dec 2018 13:29:11 +0100</i>, as displayed by the <i>date -R</i> command (and the <i>rfc2822()</i> member, see below);</dd> 
<dt>o</dt> 
<dd><i>2018-12-03 13:29:11+01:00</i>, as displayed by the <i>date</i> <i>--rfc-3339=seconds</i> command.  </dd>
</dl> <h2>ZONE CONSTRUCTORS</h2>
<p>The class <i>DateTime::Zone</i> defines how time zones can be defined and used. Time zone objects are expected by several <i>DateTime</i> constructors and by the <i>DateTime::setZone</i> member. The class <i>DateTime::Zone</i> supports the following constructors:</p>
<dl> 
<dt>o</dt> 
<dd><b>Zone(std::string const &amp;name)</b>: <br/> The argument <i>name</i> refers to a predefined zone name. By default the zone <i>CET</i> is available. Other zone names can be defined using the members <i>DateTime::Zone::read</i> and <i>DateTime::Zone::store</i>;</dd> 
<dt>o</dt> 
<dd><b>Zone(std::string const &amp;specification)</b>: <br/> The argument <i>specification</i> refers to a zone specification that’s available under the directory referred to by <i>/etc/localtime</i> (e.g., <i>/usr/share/zoneinfo</i>). The specification must start with a colon, followed by the name of an entry that is found below <i>/usr/share/zoneinfo</i>. E.g, to specify the <i>Europe/Amsterdam</i> zone use <i>DateTime::Zone{ &quot;:Europe/Amsterdam&quot; }</i>. If the specified zone uses DST then a +1 hour DST shift is used;</dd> 
<dt>o</dt> 
<dd><b>Zone(std::string const &amp;shift)</b>: <br/> The argument <i>shift</i> defines the zone’s shift in hours and minutes relative to UTC. Shift’s format is <i>[+-]hh[:mm]</i>, where negative time shifts refer to time zones West of Greenwich and positive time shifts to time zones East of Greenwich. No DST is used;</dd> 
<dt>o</dt> 
<dd><b>Zone(std::string const &amp;shift, string const &amp;dstSpec)</b>: <br/> The argument <i>shift</i> defines the zone’s shift in hours and minutes relative to UTC. Shift’s format is <i>[+-]hh[:mm]</i>, where negative time shifts refer to time zones West of Greenwich and positive time shifts to time zones East of Greenwich. The <i>dstSpec</i> argument defines the time shift to use when DST is active. It uses the same format as <i>shift</i>, or <i>=</i> may be specified, in which case the (standard) DST shift of +1:00 hour is used;</dd> 
<dt>o</dt> 
<dd><b>Zone(std::string const &amp;shift, std::string const &amp;dstSpec,</b> <b>std::string const &amp;beginDST, std::string const &amp;endDST)</b>: <br/> Like the previous constructor, but in addition <i>beginDST</i> and <i>endDST</i> are used to define the date/time interval in which the DST is active. These arguments use the following format: <pre>    Mon, weekSpec Day [hh[:mm]]
            </pre> For <i>Mon</i> a standard 3-letter month specification is used, like <i>&quot;Jan&quot;</i> for January, for <i>Day</i> a standard 3-letter day specification is used, like <i>&quot;Sun&quot;</i> for Sunday (cf. the standard 3-letter abbreviations listed in the section <i>ENUMS</i>).</dd> 
 
<dd>The <i>weekSpec</i> defines the number of the week of the month containing <i>Day</i>. Use <i>1st, 2nd, 3rd, 4th, 5th</i> or <i>last</i>. Here, <i>1st</i> refers to the first week having day <i>Day</i>, while <i>last</i> and <i>5th</i> refer to the last week (so not necessarily the 5th week) having day <i>Day</i>.</dd> 
 
<dd>The time specification defines the time when the DST starts or ends. Some examples: <pre>    Mar, last Sunday 02:00
    Oct, 1st Monday 03:00
    </pre>  </dd>
</dl>
<p>Copy and move constructors as well as assignment operators are available.</p> <h2>ZONE MEMBERS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;spec() const</b>: <br/> The constructors’ zone specifications are converted to a form recognized by the function <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3). This member returns the converted string;</dd> 
<dt>o</dt> 
<dd><b>int dstSeconds() const</b>: <br/> If DST is active for a local date/time point then the DST shift in seconds is returned by this member. Use the member <i>DateTime::dst()</i> to determine whether or not DST is active.</dd> 
<dt>o</dt> 
<dd><b>int zoneSeconds() const</b>: <br/> The zone’s time shift relative to UTC in seconds. Negative values represent zone shifts West of Greenwich, positive values represent zone shifts East of Greenwich.  </dd>
</dl> <h2>ZONE STATIC MEMBERS</h2>
<dl> 
<dt>o</dt> 
<dd><b>DateTime::Zone const &amp;DateTime::Zone::get(std::string const &amp;name)</b>: <br/> The time zone object named <i>name</i> is returned. E.g., to retrieve the time zone object for <i>CET</i> use <i>DateTime::Zone::get(&quot;CET&quot;)</i>. If the named zone has not been defined an <i>std::exception</i> is thrown;</dd> 
<dt>o</dt> 
<dd><b>DateTime::Zone const &amp;DateTime::Zone::store(std::string const &amp;name,</b> <b>...)</b>: <br/> A time zone object is defined and stored as zone <i>name</i>. Zone names must consists of (at least three) letters. The ellipsis should be replaced by the arguments of the <i>Zone</i> constructors (except for the arguments of the first, copy, and move constructors). A reference to the newly defined <i>Zone</i> object is returned;</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;DateTime::Zone::defaultTZ()</b>: <br/> The TZ specification that is active when the program using <i>DateTime</i> objects starts. It returns the return value of <i>getenv(&quot;TZ&quot;)</i> or an empty string if the <i>TZ</i> environment variable was not defined;</dd> 
<dt>o</dt> 
<dd><b>void DateTime::Zone::read(std::string const &amp;fname)</b>: <br/> Time zone specifications as expected by the above <i>store</i> member are read from the file named <i>fname</i> (one specification per line, using blanks between the elements, and inserting <i>until</i> between the <i>dstBegin</i> and <i>dstEnd</i> specifications (if provided)). For cosmetic reasons a colon may be appended to zone names. Examples: <pre>    ccu:   +5:50
    nyc:   -5:00 +1:00
    cal:   -8:00 =
    eet:   +2:00 +1:00 Mar, last Sun 02:00 until Oct, last Sun 02:00
    same:  +2:00 =     Mar, last Sun 02:00 until Oct, last Sun 02:00
       </pre> If the first character on a line is a hash-tag (<i>#</i>) or if a line only contains blanks it is ignored;</dd> 
<dt>o</dt> 
<dd><b>time_t DateTime::Zone::thisZoneShift()</b>: <br/> Returns this computer’s zone shift in seconds.  </dd>
</dl> <h2>DATETIME CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>DateTime(TimeType type = UTC)</b>: <br/> The object’s date/time is initialized to the current date and time. By default UTC time (no zone-shift or dst correction) is used. When specifying <i>LOCALTIME</i>, the computer’s timezone and DST correction are used;</dd> 
<dt>o</dt> 
<dd><b>DateTime(std::chrono::minutes zoneMinutes)</b>: <br/> The object’s local time is initialized to the current UTC time to which a zone shift of zoneMinutes minutes is added. DST is not used. Note that by specifying a zone shift in, e.g., <i>std::chrono::hours</i> a conversion to minutes is automatically applied;</dd> 
<dt>o</dt> 
<dd><b>DateTime(Datetime::Zone const &amp;zone)</b>: <br/> The object’s local time is initialized to the the current UTC time to which a zone shift defined by the <i>Zone</i> argument is added;</dd> 
<dt>o</dt> 
<dd><b>DateTime(time_t time, TimeType type = UTC)</b>: <br/> The object uses <i>time</i> to set its UTC time in seconds since the epoch. When <i>LOCALTIME</i> is specified its local time is obtained by applying the computer’s timezone and DST correction;</dd> 
<dt>o</dt> 
<dd><b>DateTime(time_t time, std::chrono::minutes zoneMinutes)</b>: <br/> The object’s uses <i>time</i> to set its UTC time in seconds since the epoch. Its local time is then obtained by adding a zone shift of zoneMinutes minutes. DST is not used.;</dd> 
<dt>o</dt> 
<dd><b>DateTime(time_t time, Datetime::Zone const &amp;zone)</b>: <br/> The object’s uses <i>time</i> to set its UTC time in seconds since the epoch. Its local time is then obtained by adding a zone shift as defined by the <i>Zone</i> argument.</dd> 
<dt>o</dt> 
<dd><b>DateTime(tm const &amp;ts, TimeType type = UTC)</b>: <br/> The <i>tm</i> argument is a struct defined as: <pre>    struct tm
    {
        int tm_sec;     // seconds          0..59, or 60: leap second
        int tm_min;     // minutes          0..59
        int tm_hour;    // hours            0..23
        int tm_mday;    // day of the month 1..31
        int tm_mon;     // month            0..11
        int tm_year;    // year                     see below!!
        int tm_wday;    // day of the week  0..6
        int tm_yday;    // day in the year  0..365
        int tm_isdst;   // daylight saving time
                        // &gt; 0: yes, 0: no, &lt; 0: unknown
    };
        </pre> Values outside of these ranges may be specified to compute points in time in the future or in the past. E.g., <i>tm_hour == 30</i> is normalized to <i>tm_hour == 6</i> of the next day.</dd> 
 
<dd>Note that functions like <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3) expect <i>tm_year</i> to be specified relative to 1900. The <i>DateTime</i> constructor does <i>not</i> expect this: the <i>tm_year</i> field should be the specified as the (calendar) year, e.g., 2019.</dd> 
 
<dd>Using <i>tm’s</i> fields the object’s date/time is initialized to either UTC or LOCALTIME. The DST, day of the year, and day of the week fields of the <i>tm</i> argument are ignored;</dd> 
<dt>o</dt> 
<dd><b>DateTime(tm const &amp;ts, Datetime::Zone const &amp;zone)</b>: <br/> The fields of <i>ts</i> (see the previous constructor) define a <i>LOCALTIME</i> time point in the specified <i>Zone</i>.</dd> 
<dt>o</dt> 
<dd><b>DateTime(std::string const &amp;timeStr, TimeType type = UTC)</b>: <br/> The object’s date/time is initialized to either UTC or LOCALTIME using <i>DateTime’s</i> supported textual time representations. The time representation without explicit timezone shift (e.g., <i>Mon Dec 3</i> <i>13:29:11 2018</i> is interpreted as UTC time when <i>type == UTC</i> is specified, otherwise as local time (<i>type == LOCALTIME</i>), using the computer’s time zone and DST correction). The other textual time representations provide zone specifications which are used to obtain the requested time representation (e.g., when UTC is requested, and the textual time specification contains <i>13:29:11 +0100</i> then the object’s (UTC) time is set to <i>12:29:11</i>). DST specifications are ignored, except when named time zones are used, as in <i>on Dec 3</i> <i>13:29:11 CET 2018</i>;</dd> 
<dt>o</dt> 
<dd><b>DateTime(std::istream &amp;in, TimeType type = UTC)</b>: <br/> The object’s date/time is initialized to either UTC or LOCALTIME extracting a supported textual time representation from <i>in</i> as destribed at the <i>DateTime(std::string const &amp;timeStr, ...)</i> constructor. The <i>std::istream &amp;in</i> stream may also be a rvalue reference.</dd> 
<dt>o</dt> 
<dd><b>DateTime(std::istream &amp;&amp;in, TimeType type = UTC)</b>: <br/> Same as the previous constructor, but receeiving an r-value reference as its first argumnt.  </dd>
</dl>
<p>Copy and move constructors are available.</p> <h2>OVERLOADED OPERATORS</h2>
<p>All class-less overloaded operators are defined in the <i>FBB</i> namespace. All overloaded operators modifying <i>DateTime</i> objects support `commit or roll-back’: if the operation cannot be performed an exception is thrown, without modifying the destination object.</p>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;std::operator&lt;&lt;(std::ostream &amp;str, DateTime const</b> <b>&amp;dt)</b>: <br/> Inserts <i>dt’s</i> date/time into <i>str</i> using the zone-less supported textual time representation (e.g., <i>Mon Dec 3 13:29:11 2018</i>);</dd> 
<dt>o</dt> 
<dd><b>std::istream &amp;std::operator&gt;&gt;(std::istream &amp;str, DateTime &amp;dt)</b>: <br/> Extracts a supported textual time representation from <i>str</i> and assigns the implied date/time point to <i>dt</i>;</dd> 
<dt>o</dt> 
<dd><b>bool operator==(DateTime const &amp;left, DateTime const &amp;right)</b>: <br/> Returns <i>true</i> if <i>left</i> represents the same UTC time as <i>right</i>;</dd> 
<dt>o</dt> 
<dd><b>bool operator!=(DateTime const &amp;left, DateTime const &amp;right)</b>: <br/> Returns <i>true</i> if <i>left</i> represents a different UTC time as <i>right</i>;</dd> 
<dt>o</dt> 
<dd><b>bool operator&lt;(DateTime const &amp;left, DateTime const &amp;right)</b>: <br/> Returns <i>true</i> if <i>left</i> represents an earlier UTC time as <i>right</i>;</dd> 
<dt>o</dt> 
<dd><b>bool operator&lt;=(DateTime const &amp;left, DateTime const &amp;right)</b>: <br/> Returns <i>true</i> if <i>left</i> represents an earlier or equal UTC time as <i>right</i>;</dd> 
<dt>o</dt> 
<dd><b>bool operator&gt;(DateTime const &amp;left, DateTime const &amp;right)</b>: <br/> Returns <i>true</i> if <i>left</i> represents a later UTC time as <i>right</i>;</dd> 
<dt>o</dt> 
<dd><b>bool operator&gt;=(DateTime const &amp;left, DateTime const &amp;right)</b>: <br/> Returns <i>true</i> if <i>left</i> represents a later or equal UTC time as <i>right</i>.</dd> 
<dt>o</dt> 
<dd><b>DateTime operator+(DateTime const &amp;obj, std::chrono::seconds</b> <b>seconds)</b>: <br/> Returns a copy of <i>obj</i> to which <i>seconds</i> were added;</dd> 
<dt>o</dt> 
<dd><b>DateTime operator+(DateTime const &amp;obj, tm const &amp;ts)</b>: <br/> Returns a copy of <i>obj</i> to which the <i>tm_sec, tm_min, tm_hour,</i> <i>tm_mday, tm_mon</i> and <i>tm_year</i> fields of <i>ts</i> were added;</dd> 
 
<dd>Caveat: note that this is an <i>addition</i> operation: if you want to add 1 year specify <i>ts.tm_year = 1</i>, and not the finally expected calendar year!</dd> 
<dt>o</dt> 
<dd><b>DateTime &amp;operator+=(std::chrono::seconds seconds)</b>: <br/> Adds <i>seconds</i> to the time represented by the current object;</dd> 
<dt>o</dt> 
<dd><b>DateTime &amp;operator+=(tm const &amp;ts)</b>: <br/> Adds the <i>tm_sec, tm_min, tm_hour, tm_mday, tm_mon</i> and <i>tm_year</i> fields of <i>ts</i> to the time represented by the current object.</dd> 
 
<dd>Caveat: note that this is an <i>addition</i> operation: if you want to add 1 year specify <i>ts.tm_year = 1</i>, and not the finally expected calendar year!</dd> 
<dt>o</dt> 
<dd><b>DateTime operator-(DateTime const &amp;obj, std::chrono::seconds</b> <b>seconds)</b>: <br/> Returns a copy of <i>obj</i> to which <i>seconds</i> were subtracted;</dd> 
<dt>o</dt> 
<dd><b>DateTime operator-(DateTime const &amp;obj, tm const &amp;ts)</b>: <br/> Returns a copy of <i>obj</i> to which the <i>tm_sec, tm_min, tm_hour,</i> <i>tm_mday, tm_mon</i> and <i>tm_year</i> fields of <i>ts</i> were subtracted.</dd> 
 
<dd>Caveat: note that this is an <i>addition</i> operation: if you want to subtract 1 year specify <i>ts.tm_year = 1</i>, and not the finally expected calendar year!</dd> 
<dt>o</dt> 
<dd><b>DateTime &amp;operator-=(std::chrono::seconds seconds)</b>: <br/> Subtracts <i>seconds</i> from the time represented by the current object;</dd> 
<dt>o</dt> 
<dd><b>DateTime &amp;operator-=(tm const &amp;ts)</b>: <br/> Subtracts the <i>tm_sec, tm_min,</i> <i>tm_hour, tm_mday, tm_mon</i> and <i>tm_year</i> fields of <i>ts</i> from the time represented by the current object.</dd> 
 
<dd>Caveat: note that this is an <i>addition</i> operation: if you want to subtract 1 year specify <i>ts.tm_year = 1</i>, and not the finally expected calendar year!</dd> 
 
<dd>E.g., the following program fragment displays midnight, December 31, 1969: <pre>DateTime dt{ 0, DateTime::UTC };    // set UTC at begin of era
tm era{ 0 };                        // define a tm with tm_mday == 1
era.tm_mday = 1;
dt -= era;                          // subtract from dt and display
cout &lt;&lt; dt &lt;&lt; endl;</pre>  </dd> 
 
<dd>Copy and move assignment operators are available.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All members returning a time-element do so according to the latest time-representation (i.e., <i>UTC</i>, <i>LOCALTIME</i>, or using an explicitly set display zone shift value). All members returning numeric values use 0 as their smallest return value, except for the <b>...Nr()</b> members, which start at 1.</p>
<dl> 
<dt>o</dt> 
<dd><b>bool dst() const</b>: <br/> Returns <i>true</i> if the current object’s time includes a DST shift, otherwise <i>false</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>unsigned hours() const</b>: <br/> Returns the number of hours represented by the current object’s time (0-23);</dd> 
<dt>o</dt> 
<dd><b>unsigned minutes() const</b>: <br/> Returns the number of minutes represented by the current object (0-59);</dd> 
<dt>o</dt> 
<dd><b>DateTime::Month month() const</b>: <br/> Returns the <i>Month</i> represented by the current object;</dd> 
<dt>o</dt> 
<dd><b>unsigned monthDayNr() const</b>: <br/> Returns the day number of the month represented by the current object’s date (1-31);</dd> 
<dt>o</dt> 
<dd><b>string rfc2822() const</b>: <br/> Returns the current object’s date/time displayed according to the RFC 2822 format. This format is used, e.g., by the <i>date -R</i> command (cf. <b><a href="/docs/linux/man/1-date/">date</a></b>(1)). For example: <pre>    Mon,  3 Dec 2018 13:49:10 +0100
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>string rfc3339() const</b>: <br/> Returns the current object’s date/time displayed according to the the RFC 3339 format. This format is used, e.g., by the <i>date</i> <i>--rfc-3339=seconds</i> command (cf. <b><a href="/docs/linux/man/1-date/">date</a></b>(1)). For example: <pre>    2018-12-03 13:29:11+01:00
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>unsigned seconds() const</b>: <br/> Returns the number of seconds represented by the current object’s time (0-59, but 60 and 61 may occur at leap seconds). Note that this member does not return the current UTC time in seconds (since the epoch): if that’s required use the member <i>utcSeconds</i>;</dd> 
<dt>o</dt> 
<dd><b>void setDay(int dayNr)</b>: <br/> Assigns <i>dayNr</i> to the day number of the object’s current month.</dd> 
 
<dd>Caveat: since day numbers start at 1, passing 0 or negative values to <i>setDay</i> results in resetting the objects date to an earlier month;</dd> 
<dt>o</dt> 
<dd><b>void setFields(tm const &amp;ts, DateTime::TimeFields fields)</b>: <br/> Assigns the fields of <i>ts</i> indicated by a <i>bit_or</i> combination of <i>TimeFields fields’</i> value to the corresponding current object’s date/time <i>tm</i> fields;</dd> 
<dt>o</dt> 
<dd><b>void setHours(int hours)</b>: <br/> Assigns <i>hours</i> to the number of hours of the current object’s time;</dd> 
<dt>o</dt> 
<dd><b>void setMinutes(int minutes)</b>: <br/> Assigns <i>minutes</i> to the number of minutes of the current object’s time;</dd> 
<dt>o</dt> 
<dd><b>void setMonth(int month)</b>: <br/> Assigns <i>month</i> to the current object’s month. January is represented by 0, December by 11. Smaller or larger values refer to previous or future years;</dd> 
<dt>o</dt> 
<dd><b>void setMonth(DateTime::Month month)</b>: <br/> Assigns <i>month</i> to the current object’s month;</dd> 
<dt>o</dt> 
<dd><b>void setMonth(DateTime::Month month, DateTime::Relative where =</b> <b>THIS_YEAR)</b>: <br/> Assigns <i>month</i> to the current object’s month. By default the month of the current year is updated (<i>where == THIS_YEAR</i>). Use <i>LAST</i> to ensure that the month is set before the current object’s month (e.g., if the current month is <i>JUNE</i>, then requesting <i>AUGUST, LAST</i> will decrement the object’s year, but requesting <i>MAY, LAST</i> won’t). Analogously, when specifying <i>DateTime::NEXT</i> the resulting month is set after the current object’s month.</dd> 
 
<dd>Caveat: If the day number of the current month exceeds the number of days in the requested month, the object’s month and day number are updated to the next month. E.g., if the current day number equals 31, and <i>NOVEMBER</i> is requested, then the object’s date is updated to December 1;</dd> 
<dt>o</dt> 
<dd><b>void setSeconds(int seconds)</b>: <br/> Assigns <i>seconds</i> to the number of seconds of the current object’s time;</dd> 
<dt>o</dt> 
<dd><b>void setUTCseconds(time_t utcSeconds)</b>: <br/> Assigns <i>utcSeconds</i> as the number of seconds since the epoch to the current object’s UTC time;</dd> 
<dt>o</dt> 
<dd><b>void setWeekday(Weekday day, Relative where = NEXT)</b>: <br/> Assigns <i>day</i> to the current object’s day of the week. By default (<i>where == NEXT</i>) the day will be the next occurrence of <i>day</i> (maybe the current week, maybe in the next week: if the current day equals Monday and Friday is specified, the current week is used. If the current day equals Friday and Monday is requested the next week is used). By specifying <i>where = LAST</i> the day will be most recent occurrence of <i>day</i>: if the current day equals Friday and Monday is requested, the current week is used. By specifying <i>where =</i> <i>THIS_WEEK</i> then <i>day</i> is selected in the current week;</dd> 
<dt>o</dt> 
<dd><b>void setYear(unsigned year)</b>: <br/> Assigns <i>year</i> to the current object’s date. Note that <i>year</i> is the actual calendar year, and not, e.g., the year relative to the beginning of the epoch or 1900;</dd> 
<dt>o</dt> 
<dd><b>void setZone(Datetime::Zone const &amp;zone)</b>: <br/> The current object’s time zone is set to <i>zone</i>. This does not alter the object’s UTC time, but merely its time zone. If the object represented UTC time before calling <i>setZone</i> it will represent a local time after calling <i>setZone</i>;</dd> 
<dt>o</dt> 
<dd><b>void swap(DateTime &amp;other)</b>: <br/> Swaps the current and other <i>DateTime</i> object;</dd> 
<dt>o</dt> 
<dd><b>DateTime thisTime() const</b>: <br/> Returns a <i>DateTime</i> object using the current object’s UTC time, applying the computer’s default time zone;</dd> 
<dt>o</dt> 
<dd><b>tm const *timeStruct() const</b>: <br/> Returns a pointer to the object’s current <i>tm</i> representing its object’s broken down time elements. If the object holds a local time the <i>tm</i> struct represents the local time (if applicable: including a DST shift), otherwise it represents UTC;</dd> 
<dt>o</dt> 
<dd><b>DateTime utc() const</b>: <br/> Returns a copy of the current object representing its UTC time;</dd> 
<dt>o</dt> 
<dd><b>time_t utcSeconds() const</b>: <br/> Returns the current object’s (UTC) time in seconds since the epoch;</dd> 
<dt>o</dt> 
<dd><b>DateTime::Weekday weekday() const</b>: <br/> Returns the current object’s <i>Weekday</i> value;</dd> 
<dt>o</dt> 
<dd><b>unsigned weekNr() const</b>: <br/> Returns the week number of the current object’s date. Week numbers are numbers of complete weeks. If Jan 1st is a Sunday then the week numbers of Jan 1st through Jan 6th are returned as 1, otherwise the week numbers of Jan 1st through the date of the first Saturday of the year (which could very well be Jan 1st) are returned as 52;</dd> 
<dt>o</dt> 
<dd><b>unsigned year() const</b>: <br/> Returns the year of the current object’s date (note: this is the actual calendar year, not the year since the epoch or relative to 1900);</dd> 
<dt>o</dt> 
<dd><b>unsigned yearDay() const</b>: <br/> Returns the day in the year of the current object’s date. January 1st is returned as 0;</dd> 
<dt>o</dt> 
<dd><b>unsigned yearDayNr() const</b>: <br/> Returns the day in the year of the current object’s date. January 1 is returned as 1;</dd> 
<dt>o</dt> 
<dd><b>DateTime::Zone const &amp;zone() const</b>: <br/> Returns the current object’s <i>Zone</i> object.  </dd>
</dl> <h2>STATIC MEMBER</h2>
<dl> 
<dt>o</dt> 
<dd><b>void tm2cout(char const *label, TM const &amp;ts)</b>: <br/> This static member is primarily used for debugging purposes. It displays the values of <i>ts’s</i> fields, preceded by <i>label</i> and <i>&quot;: &quot;</i>.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Many examples illustrating the use of <i>DateTime</i> objects are provided in the source archive’s <i>bobcat/datetime/driver</i> directory. Here is an example:</p>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/datetime&gt;
using namespace std;
using namespace FBB;
void show(DateTime const &amp;dt, char const *label)
{
    cout &lt;&lt;
        label &lt;&lt; &quot;: &quot; &lt;&lt; dt &lt;&lt; &quot;\n&quot;
        &quot;dst: &quot; &lt;&lt; dt.dst() &lt;&lt; &quot;\n&quot;
        &quot;hh:mm:ss: &quot; &lt;&lt; dt.hours() &lt;&lt; ’:’ &lt;&lt; dt.minutes() &lt;&lt; ’:’ &lt;&lt;
                        dt.seconds() &lt;&lt; &quot;\n&quot;
        &quot;year-month-monthdaynr: &quot; &lt;&lt; dt.year() &lt;&lt; ’-’ &lt;&lt; dt.month() &lt;&lt; ’-’ &lt;&lt;
                                     dt.monthDayNr() &lt;&lt; &quot;\n&quot;
        &quot;weekday/weeknr/yearday/yeardaynr: &quot; &lt;&lt;
            dt.weekday() &lt;&lt; ’/’ &lt;&lt; dt.weekNr() &lt;&lt; ’/’ &lt;&lt;
            dt.yearDay() &lt;&lt; ’/’ &lt;&lt; dt.yearDayNr() &lt;&lt; &quot;\n&quot;
        &quot;\n&quot;;
}
int main()
{
    time_t now = time(0);
    DateTime utc{ now, DateTime::UTC };
    show(utc, &quot;Current UTC time&quot;);
    DateTime local{ utc.thisTime() };
    cout &lt;&lt; &quot;The COMPUTER’S LOCAL TIME: &quot; &lt;&lt; local &lt;&lt; ’\n’;
    DateTime dt{ now, DateTime::LOCALTIME };
    show(dt, &quot;Current LOCAL TIME&quot;);
    DateTime utc2{ dt.utc() };
    cout &lt;&lt; &quot;UTC obtained from LOCAL TIME: &quot; &lt;&lt; utc2 &lt;&lt; ’\n’;
    DateTime jan1{ &quot;2019-01-01 13:00:00+01:00&quot;, DateTime::LOCALTIME };
    cout &lt;&lt; &quot;Jan 1, 1919, 13:00h: &quot; &lt;&lt; jan1 &lt;&lt; ’\n’;
    show(jan1, &quot;Jan 1, details:&quot;);
    cout &lt;&lt; &quot;\nOptionally rerun specifying another time zone specification\n&quot;
            &quot;\n&quot;;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/datetime</i> defines the class interface.</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>Exception</b>(3bobcat), <b><a href="/docs/linux/man/3-gmtime_r/">gmtime_r</a></b>(3), <b><a href="/docs/linux/man/3-localtime_r/">localtime_r</a></b>(3), <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3), <br/> <b>http://www.catb.org/esr/time-programming</b>, <br/> <b>https://www.timeanddate.com/time/dst/events.html</b></p> <h2>BUGS</h2>
<p>See bobcat’s changelog file for an overview of members that were discontinued at release 5.00.00. <br/> The class <i>DateTime</i> assumes that <b><a href="/docs/linux/man/2-time/">time</a></b>(2) returns the time in UTC. <br/> English is used/expected when specifying named date components.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
