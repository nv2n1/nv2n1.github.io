---
title: "SbTime(3)"
name: "sbtime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbtime/"
description: "SbTime – class for representation of a time"
---

<p>SbTime – class for representation of a time</p> <h2>INHERITS FROM</h2>
<p>SbTime</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbTime.h&gt;</code></pre><p>Methods from class SbTime:</p><p>SbTime() SbTime(double sec) SbTime(int32_t sec, long usec) SbTime(const struct timeval *tv) static SbTime getTimeOfDay() void setToTimeOfDay() static SbTime zero() static SbTime max() void setValue(double sec) void setValue(int32_t sec, long usec) void setValue(const struct timeval *tv) void setMsecValue(unsigned long msec) double getValue() const void getValue(int32_t &amp;sec, long &amp;usec) const void getValue(struct timeval *tv) const unsigned long getMsecValue() const SbString format(const char *fmt = "%S.%i") const SbString formatDate(const char *fmt = "%A, %D %r") const SbTime operator +(const SbTime &amp;t0, const SbTime &amp;t1) SbTime operator -(const SbTime &amp;t0, const SbTime &amp;t1) SbTime &amp; operator +=(const SbTime &amp;tm) SbTime &amp; operator -=(const SbTime &amp;tm) SbTime operator -() const SbTime operator *(double s, const SbTime &amp;tm) SbTime operator *(const SbTime &amp;tm, double s) SbTime operator /(const SbTime &amp;tm, double s) SbTime &amp; operator *=(double s) SbTime &amp; operator /=(double s) double operator /(const SbTime &amp;tm) const SbTime operator %(const SbTime &amp;tm) const int operator ==(const SbTime &amp;tm) const int operator !=(const SbTime &amp;tm) const SbBool operator &lt;(const SbTime &amp;tm) const SbBool operator &gt;(const SbTime &amp;tm) const SbBool operator &lt;=(const SbTime &amp;tm) const SbBool operator &gt;=(const SbTime &amp;tm) const</p><h2>DESCRIPTION</h2>
<p>This class represents and performs operations on time. Operations may be done in seconds, seconds and microseconds, or using a <b>struct timeval</b> (defined in <i>/usr/include/sys/time.h</i>).</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbTime</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbTime</b><b>(double sec)</b> <br/> <br/> <b>	</b><b></b><b>SbTime</b><b>(int32_t sec, long usec)</b> <br/> <br/> <b>	</b><b></b><b>SbTime</b><b>(const struct timeval *tv)</b> <br/> <br/> Constructors taking seconds, seconds and microseconds, or a <b>struct timeval</b>. NOTE that an integer parameter will not automatically cast to a double to invoke the constructor taking seconds; that is, <b>SbTime(1)</b> will result in a compilation error. <b>SbTime(1.0)</b> must be used instead. This is to avoid errors in upgrading from an earlier release, in which <b>SbTime(1)</b> had different semantics. In future releases, this distinction will be eliminated, and the effect of <b>SbTime(1.0)</b> and that of <b>SbTime(1)</b> will be identical.</p>
<p> <br/> <br/> <b>static SbTime	</b><b></b><b>getTimeOfDay</b><b>()</b> <br/> <br/> Get the current time (seconds since Jan 1, 1970).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setToTimeOfDay</b><b>()</b> <br/> <br/> Set to the current time (seconds since Jan 1, 1970).</p>
<p> <br/> <br/> <b>static SbTime	</b><b></b><b>zero</b><b>()</b> <br/> <br/> Get a zero time.</p>
<p> <br/> <br/> <b>static SbTime	</b><b></b><b>max</b><b>()</b> <br/> <br/> Get a time far, far into the future.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(double sec)</b> <br/> <br/> Set time from a double (in seconds).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(int32_t sec, long usec)</b> <br/> <br/> Set time from seconds + microseconds.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const struct timeval *tv)</b> <br/> <br/> Set time from a <b>struct timeval</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setMsecValue</b><b>(unsigned long msec)</b> <br/> <br/> Set time from milliseconds.</p>
<p> <br/> <br/> <b>double	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Get time in seconds as a double.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(int32_t &amp;sec, long &amp;usec) const</b> <br/> <br/> Get time in seconds and microseconds.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(struct timeval *tv) const</b> <br/> <br/> Get time in a <b>struct timeval</b>.</p>
<p> <br/> <br/> <b>unsigned long	</b><b></b><b>getMsecValue</b><b>() const</b> <br/> <br/> Get time in milliseconds (for Xt).</p>
<p> <br/> <br/> <b>SbString	</b><b></b><b>format</b><b>(const char *fmt = &quot;%S.%i&quot;) const</b> <br/> <br/> Convert to a string. The default format is seconds with 3 digits of fraction precision. <b>fmt</b> is a character string that consists of field descriptors and text characters, in a manner analogous to <b>cftime (3C)</b> and <b>printf (3S)</b>. Each field descriptor consists of a % character followed by another character which specifies the replacement for the field descriptor. All other characters are copied from <b>fmt</b> into the result. The following field descriptors are supported:</p>
<pre>%   the `%' character
D   total number of days
H   total number of hours 
M   total number of minutes
S   total number of seconds
I   total number of milliseconds
U   total number of microseconds
h   hours remaining after the days (00-23)
m   minutes remaining after the hours (00-59)
s   seconds remaining after the minutes (00-59)
i   milliseconds remaining after the seconds (000-999)
u   microseconds remaining after the seconds (000000-999999)
</pre><p><br/>
The uppercase descriptors are formatted with a leading `—' for negative times; the lowercase descriptors are formatted fixed width, with leading zeros. For example, a reasonable format string might be &quot;elapsed time: %M minutes, %s seconds&quot;. The default value of <b>fmt</b>, &quot;%S.%i&quot;, formats the time as seconds with 3 digits of fractional precision.</p><p> <br/> <br/> <b>SbString	</b><b></b><b>formatDate</b><b>(const char *fmt = &quot;%A, %D %r&quot;) const</b> <br/> <br/> Convert to a date string, interpreting the time as seconds since Jan 1, 1970. The default format gives &quot;Tuesday, 01/26/93 11:23:41 AM&quot;. See the <b>cftime()</b> reference page for explanation of the format string.</p>
<p> <br/> <br/> <b>SbTime	</b><b></b><b>operator +</b><b>(const SbTime &amp;t0, const SbTime &amp;t1)</b> <br/> <br/> <b>SbTime	</b><b></b><b>operator -</b><b>(const SbTime &amp;t0, const SbTime &amp;t1)</b> <br/> <br/> Addition and subtraction of two times.</p>
<p> <br/> <br/> <b>SbTime &amp;	</b><b></b><b>operator +=</b><b>(const SbTime &amp;tm)</b> <br/> <br/> <b>SbTime &amp;	</b><b></b><b>operator -=</b><b>(const SbTime &amp;tm)</b> <br/> <br/> Addition and subtraction of two times which modifies the time structure.</p>
<p> <br/> <br/> <b>SbTime	</b><b></b><b>operator -</b><b>() const</b> <br/> <br/> Unary negation.</p>
<p> <br/> <br/> <b>SbTime	</b><b></b><b>operator *</b><b>(double s, const SbTime &amp;tm)</b> <br/> <br/> <b>SbTime	</b><b></b><b>operator *</b><b>(const SbTime &amp;tm, double s)</b> <br/> <br/> <b>SbTime	</b><b></b><b>operator /</b><b>(const SbTime &amp;tm, double s)</b> <br/> <br/> Multiplication and division by scalar.</p>
<p> <br/> <br/> <b>SbTime &amp;	</b><b></b><b>operator *=</b><b>(double s)</b> <br/> <br/> <b>SbTime &amp;	</b><b></b><b>operator /=</b><b>(double s)</b> <br/> <br/> Destructive multiplication and division by scalar.</p>
<p> <br/> <br/> <b>double	</b><b></b><b>operator /</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> Division by another time.</p>
<p> <br/> <br/> <b>SbTime	</b><b></b><b>operator %</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> Modulus for two times (remainder when time1 is divided by time2).</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> Equality operators.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>operator &lt;</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> <b>SbBool	</b><b></b><b>operator &gt;</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> <b>SbBool	</b><b></b><b>operator &lt;=</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> <b>SbBool	</b><b></b><b>operator &gt;=</b><b>(const SbTime &amp;tm) const</b> <br/> <br/> Relational operators.</p>
 <h2>SEE ALSO</h2>
<p><b>cftime</b></p>
