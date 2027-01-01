---
title: "solar_declinationf(3)"
name: "solar_declinationf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solar_declinationf/"
description: "avr_time – <time.h>: Time"
---

<p>avr_time – &lt;time.h&gt;: Time</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct tm struct week_date</p><h3>Macros</h3><pre><code>#define ONE_HOUR 3600
#define ONE_DEGREE 3600
#define ONE_DAY 86400
#define UNIX_OFFSET 946684800
#define NTP_OFFSET 3155673600</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t time_t</code></pre><h3>Enumerations</h3><p>enum _WEEK_DAYS_ { SUNDAY, MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY } enum _MONTHS_ { JANUARY, FEBRUARY, MARCH, APRIL, MAY, JUNE, JULY, AUGUST, SEPTEMBER, OCTOBER, NOVEMBER, DECEMBER }</p><h3>Functions</h3><pre><code>time_t time (time_t *timer)
int32_t difftime (time_t time1, time_t time0)
time_t mktime (struct tm *timeptr)
time_t mk_gmtime (const struct tm *timeptr)
struct tm * gmtime (const time_t *timer)
void gmtime_r (const time_t *timer, struct tm *timeptr)
struct tm * localtime (const time_t *timer)
void localtime_r (const time_t *timer, struct tm *timeptr)
char * asctime (const struct tm *timeptr)
void asctime_r (const struct tm *timeptr, char *buf)
char * ctime (const time_t *timer)
void ctime_r (const time_t *timer, char *buf)
char * isotime (const struct tm *tmptr)
void isotime_r (const struct tm *, char *)
size_t strftime (char *s, size_t maxsize, const char *format, const struct tm *timeptr)
void set_dst (int(*)(const time_t *, int32_t *))
void set_zone (int32_t)
void set_system_time (time_t timestamp)
void system_tick (void)
uint8_t is_leap_year (int16_t year)
uint8_t month_length (int16_t year, uint8_t month)
uint8_t week_of_year (const struct tm *timeptr, uint8_t start)
uint8_t week_of_month (const struct tm *timeptr, uint8_t start)
struct week_date * iso_week_date (int year, int yday)
void iso_week_date_r (int year, int yday, struct week_date *)
uint32_t fatfs_time (const struct tm *timeptr)
void set_position (int32_t latitude, int32_t longitude)
int16_t equation_of_time (const time_t *timer)
int32_t daylight_seconds (const time_t *timer)
time_t solar_noon (const time_t *timer)
time_t sun_rise (const time_t *timer)
time_t sun_set (const time_t *timer)
float solar_declinationf (const time_t *timer)
double solar_declination (const time_t *timer)
long double solar_declinationl (const time_t *timer)
int8_t moon_phase (const time_t *timer)
unsigned long gm_sidereal (const time_t *timer)
unsigned long lm_sidereal (const time_t *timer)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;time.h&gt; 
</pre> <h3>Introduction to the Time functions</h3>
<p>This file declares the time functions implemented in AVR-LibC.</p>

<p>The implementation aspires to conform with ISO/IEC 9899 (C90). However, due to limitations of the target processor and the nature of its development environment, a practical implementation must of necessity deviate from the standard.</p>

<p>Section 7.23.2.1 clock() The type clock_t, the macro CLOCKS_PER_SEC, and the function clock() are not implemented. We consider these items belong to operating system code, or to application code when no operating system is present.</p>

<p>Section 7.23.2.3 <b>mktime()</b> The standard specifies that <b>mktime()</b> should return (<b>time_t</b>) -1, if the time cannot be represented. This implementation always returns a 'best effort' representation.</p>

<p>Section 7.23.2.4 <b>time()</b> The standard specifies that <b>time()</b> should return (<b>time_t</b>) -1, if the time is not available. Since the application must initialize the time system, this functionality is not implemented.</p>

<p>Section 7.23.2.2, <b>difftime()</b> Due to the lack of a 64 bit double, the function <b>difftime()</b> returns a long integer. In most cases this change will be invisible to the user, handled automatically by the compiler.</p>

<p>Section 7.23.1.4 struct tm Per the standard, struct tm-&gt;tm_isdst is greater than zero when Daylight Saving time is in effect. This implementation further specifies that, when positive, the value of tm_isdst represents the amount time is advanced during Daylight Saving time.</p>

<p>Section 7.23.3.5 <b>strftime()</b> Only the 'C' locale is supported, therefore the modifiers 'E' and 'O' are ignored. The 'Z' conversion is also ignored, due to the lack of time zone name.</p>

<p>In addition to the above departures from the standard, there are some behaviors which are different from what is often expected, though allowed under the standard.</p>

<p>There is no 'platform standard' method to obtain the current time, time zone, or daylight savings 'rules' in the AVR environment. Therefore the application must initialize the time system with this information. The functions <b>set_zone()</b>, <b>set_dst()</b>, and <b>set_system_time()</b> are provided for initialization. Once initialized, system time is maintained by calling the function <b>system_tick()</b> at one second intervals.</p>

<p>Though not specified in the standard, it is often expected that <b>time_t</b> is a signed integer representing an offset in seconds from Midnight Jan 1 1970... i.e. 'Unix time'. This implementation uses an unsigned 32 bit integer offset from Midnight Jan 1 2000. The use of this 'epoch' helps to simplify the conversion functions, while the 32 bit value allows time to be properly represented until Tue Feb 7 06:28:15 2136 UTC. The macros UNIX_OFFSET and NTP_OFFSET are defined to assist in converting to and from Unix and NTP time stamps.</p>

<p>Unlike desktop counterparts, it is impractical to implement or maintain the 'zoneinfo' database. Therefore no attempt is made to account for time zone, daylight saving, or leap seconds in past dates. All calculations are made according to the currently configured time zone and daylight saving 'rule'.</p>

<p>In addition to C standard functions, re-entrant versions of <b>ctime()</b>, <b>asctime()</b>, <b>gmtime()</b> and <b>localtime()</b> are provided which, in addition to being re-entrant, have the property of claiming less permanent storage in RAM. An additional time conversion, <b>isotime()</b> and its re-entrant version, uses far less storage than either <b>ctime()</b> or <b>asctime()</b>.</p>

<p>Along with the usual smattering of utility functions, such as <b>is_leap_year()</b>, this library includes a set of functions related the sun and moon, as well as sidereal time functions.</p> <h2>Macro Definition Documentation</h2> <h3>#define NTP_OFFSET 3155673600</h3>
<p>Difference between the Y2K and the NTP epochs, in seconds. To convert a Y2K timestamp to NTP...</p>

<pre>unsigned long ntp;
time_t y2k;
y2k = time(NULL);
ntp = y2k + NTP_OFFSET;
</pre> <h3>#define ONE_DAY 86400</h3>
<p>One day, expressed in seconds</p> <h3>#define ONE_DEGREE 3600</h3>
<p>Angular degree, expressed in arc seconds</p> <h3>#define ONE_HOUR 3600</h3>
<p>One hour, expressed in seconds</p> <h3>#define UNIX_OFFSET 946684800</h3>
<p>Difference between the Y2K and the UNIX epochs, in seconds. To convert a Y2K timestamp to UNIX...</p>

<pre>long unix;
time_t y2k;
y2k = time(NULL);
unix = y2k + UNIX_OFFSET;
</pre> <h2>Typedef Documentation</h2> <h3>typedef <b>uint32_t</b> <b>time_t</b></h3>
<p><b>time_t</b> represents seconds elapsed from Midnight, Jan 1 2000 UTC (the Y2K 'epoch'). Its range allows this implementation to represent time up to Tue Feb 7 06:28:15 2136 UTC.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>_MONTHS_</b></h3>
<p>Enumerated labels for the months.</p> <h3>enum <b>_WEEK_DAYS_</b></h3>
<p>Enumerated labels for the days of the week.</p> <h2>Function Documentation</h2> <h3>char * asctime (const struct <b>tm</b> * timeptr)</h3>
<p>The asctime function converts the broken-down time of timeptr, into an ascii string in the form</p>

<p>Sun Mar 23 01:03:52 2013</p> <h3>void asctime_r (const struct <b>tm</b> * timeptr, char * buf)</h3>
<p>Re entrant version of <b>asctime()</b>.</p> <h3>char * ctime (const <b>time_t</b> * timer)</h3>
<p>The ctime function is equivalent to asctime(localtime(timer))</p> <h3>void ctime_r (const <b>time_t</b> * timer, char * buf)</h3>
<p>Re entrant version of <b>ctime()</b>.</p> <h3><b>int32_t</b> daylight_seconds (const <b>time_t</b> * timer)</h3>
<p>Computes the amount of time the sun is above the horizon, at the location of the observer.</p>

<p>NOTE: At observer locations inside a polar circle, this value can be zero during the winter, and can exceed ONE_DAY during the summer.</p>

<p>The returned value is in seconds.</p> <h3><b>int32_t</b> difftime (<b>time_t</b> time1, <b>time_t</b> time0)</h3>
<p>The difftime function returns the difference between two binary time stamps, time1 - time0.</p> <h3><b>int16_t</b> equation_of_time (const <b>time_t</b> * timer)</h3>
<p>Computes the difference between apparent solar time and mean solar time. The returned value is in seconds.</p> <h3><b>uint32_t</b> fatfs_time (const struct <b>tm</b> * timeptr)</h3>
<p>Convert a Y2K time stamp into a FAT file system time stamp.</p> <h3>unsigned long gm_sidereal (const <b>time_t</b> * timer)</h3>
<p>Returns Greenwich Mean Sidereal Time, as seconds into the sidereal day. The returned value will range from 0 through 86399 seconds.</p> <h3>struct <b>tm</b> * gmtime (const <b>time_t</b> * timer)</h3>
<p>The gmtime function converts the time stamp pointed to by timer into broken-down time, expressed as UTC.</p> <h3>void gmtime_r (const <b>time_t</b> * timer, struct <b>tm</b> * timeptr)</h3>
<p>Re entrant version of <b>gmtime()</b>.</p> <h3><b>uint8_t</b> is_leap_year (<b>int16_t</b> year)</h3>
<p>Return 1 if year is a leap year, zero if it is not.</p> <h3>struct <b>week_date</b> * iso_week_date (int year, int yday)</h3>
<p>Return a <b>week_date</b> structure with the ISO_8601 week based date corresponding to the given year and day of year. See http://en.wikipedia.org/wiki/ISO_week_date for more information.</p> <h3>void iso_week_date_r (int year, int yday, struct <b>week_date</b> * iso)</h3>
<p>Re-entrant version of iso-week_date.</p> <h3>char * isotime (const struct <b>tm</b> * tmptr)</h3>
<p>The isotime function constructs an ascii string in the form</p>

<pre>2013-03-23 01:03:52
</pre> <h3>void isotime_r (const struct <b>tm</b> * tmptr, char * buffer)</h3>
<p>Re entrant version of <b>isotime()</b></p> <h3>unsigned long lm_sidereal (const <b>time_t</b> * timer)</h3>
<p>Returns Local Mean Sidereal Time, as seconds into the sidereal day. The returned value will range from 0 through 86399 seconds.</p> <h3>struct <b>tm</b> * localtime (const <b>time_t</b> * timer)</h3>
<p>The localtime function converts the time stamp pointed to by timer into broken-down time, expressed as Local time.</p> <h3>void localtime_r (const <b>time_t</b> * timer, struct <b>tm</b> * timeptr)</h3>
<p>Re entrant version of <b>localtime()</b>.</p> <h3><b>time_t</b> mk_gmtime (const struct <b>tm</b> * timeptr)</h3>
<p>This function 'compiles' the elements of a broken-down time structure, returning a binary time stamp. The elements of timeptr are interpreted as representing UTC.</p>

<p>The original values of the tm_wday and tm_yday elements of the structure are ignored, and the original values of the other elements are not restricted to the ranges stated for struct tm.</p>

<p>Unlike <b>mktime()</b>, this function DOES NOT modify the elements of timeptr.</p> <h3><b>time_t</b> mktime (struct <b>tm</b> * timeptr)</h3>
<p>This function 'compiles' the elements of a broken-down time structure, returning a binary time stamp. The elements of timeptr are interpreted as representing Local Time.</p>

<p>The original values of the tm_wday and tm_yday elements of the structure are ignored, and the original values of the other elements are not restricted to the ranges stated for struct tm.</p>

<p>The element tm_isdst is used for input and output. If set to 0 or a positive value on input, this requests calculation for Daylight Savings Time being off or on, respectively. If set to a negative value on input, it requests calculation to return whether Daylight Savings Time is in effect or not according to the other values.</p>

<p>On successful completion, the values of all elements of timeptr are set to the appropriate range.</p> <h3><b>uint8_t</b> month_length (<b>int16_t</b> year, <b>uint8_t</b> month)</h3>
<p>Return the length of month, given the year and month, where month is in the range 1 to 12.</p> <h3><b>int8_t</b> moon_phase (const <b>time_t</b> * timer)</h3>
<p>Returns an approximation to the phase of the moon. The sign of the returned value indicates a waning or waxing phase. The magnitude of the returned value indicates the percentage illumination.</p> <h3>void set_dst (int(* d )(const <b>time_t</b> *, <b>int32_t</b> *))</h3>
<p>Specify the Daylight Saving function.</p>

<p>The Daylight Saving function should examine its parameters to determine whether Daylight Saving is in effect, and return a value appropriate for tm_isdst.</p>

<p>Working examples for the USA and the EU are available..</p>

<pre>#include &lt;util/eu_dst.h&gt;</pre>
<p> <br/> for the European Union, and</p>

<pre>#include &lt;util/usa_dst.h&gt;
</pre>
<p> <br/> for the United States</p>

<p>If a Daylight Saving function is not specified, the system will ignore Daylight Saving.</p> <h3>void set_position (<b>int32_t</b> latitude, <b>int32_t</b> longitude)</h3>
<p>Set the geographic coordinates of the 'observer', for use with several of the following functions. Parameters are passed as seconds of North Latitude, and seconds of East Longitude.</p>

<p>For New York City...</p>

<pre>set_position( 40.7142 * ONE_DEGREE, -74.0064 * ONE_DEGREE); 
</pre> <h3>void set_system_time (<b>time_t</b> timestamp)</h3>
<p>Initialize the system time. Examples are...</p>

<p>From a Clock / Calendar type RTC:</p>

<pre>struct tm rtc_time;
read_rtc(&amp;rtc_time);
rtc_time.tm_isdst = 0;
set_system_time( mktime(&amp;rtc_time) );
</pre>
<p>From a Network Time Protocol time stamp:</p>

<pre>set_system_time(ntp_timestamp - NTP_OFFSET);
</pre>
<p>From a UNIX time stamp:</p>

<pre>set_system_time(unix_timestamp - UNIX_OFFSET);
</pre> <h3>void set_zone (<b>int32_t</b> )</h3>
<p>Set the 'time zone'. The parameter is given in seconds East of the Prime Meridian. Example for New York City:</p>

<pre>set_zone(-5 * ONE_HOUR);
</pre>
<p>If the time zone is not set, the time system will operate in UTC only.</p> <h3>double solar_declination (const <b>time_t</b> * timer)</h3>
<p>Returns the declination of the sun in radians.</p>

<p>This implementation is only available when double is a 32-bit type.</p> <h3>float solar_declinationf (const <b>time_t</b> * timer)</h3>
<p>Returns the declination of the sun in radians.</p> <h3>long double solar_declinationl (const <b>time_t</b> * timer)</h3>
<p>Returns the declination of the sun in radians.</p>

<p>This implementation is only available when long double is a 32-bit type.</p> <h3><b>time_t</b> solar_noon (const <b>time_t</b> * timer)</h3>
<p>Computes the time of solar noon, at the location of the observer.</p> <h3>size_t strftime (char * s, size_t maxsize, const char * format, const struct <b>tm</b> * timeptr)</h3>
<p>A complete description of <b>strftime()</b> is beyond the pale of this document. Refer to ISO/IEC document 9899 for details.</p>

<p>All conversions are made using the 'C Locale', ignoring the E or O modifiers. Due to the lack of a time zone 'name', the 'Z' conversion is also ignored.</p> <h3><b>time_t</b> sun_rise (const <b>time_t</b> * timer)</h3>
<p>Return the time of sunrise, at the location of the observer. See the note about <b>daylight_seconds()</b>.</p> <h3><b>time_t</b> sun_set (const <b>time_t</b> * timer)</h3>
<p>Return the time of sunset, at the location of the observer. See the note about <b>daylight_seconds()</b>.</p> <h3>void system_tick (void )</h3>
<p>Maintain the system time by calling this function at a rate of 1 Hertz.</p>

<p>It is anticipated that this function will typically be called from within an Interrupt Service Routine, (though that is not required). It therefore includes code which makes it simple to use from within a 'Naked' ISR, avoiding the cost of saving and restoring all the cpu registers.</p>

<p>Such an ISR may resemble the following example...</p>

<pre>ISR(RTC_OVF_vect, ISR_NAKED)
{
    system_tick();
    reti();
}
</pre> <h3><b>time_t</b> time (<b>time_t</b> * timer)</h3>
<p>The time function returns the systems current time stamp. If timer is not a null pointer, the return value is also assigned to the object it points to.</p> <h3><b>uint8_t</b> week_of_month (const struct <b>tm</b> * timeptr, <b>uint8_t</b> start)</h3>
<p>Return the calendar week of month, where the first week is considered to begin on the day of week specified by 'start'. The returned value may range from zero to 5.</p> <h3><b>uint8_t</b> week_of_year (const struct <b>tm</b> * timeptr, <b>uint8_t</b> start)</h3>
<p>Return the calendar week of year, where week 1 is considered to begin on the day of week specified by 'start'. The returned value may range from zero to 52.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
