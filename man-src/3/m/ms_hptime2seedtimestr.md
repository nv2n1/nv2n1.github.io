---
title: "ms_hptime2seedtimestr(3)"
name: "ms_hptime2seedtimestr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_hptime2seedtimestr/"
description: "ms_time – Time conversion and string generation"
---

<p>ms_time – Time conversion and string generation</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MS_EPOCH2HPTIME(X) X * (hptime_t) HPTMODULUS
MS_HPTIME2EPOCH(X) X / HPTMODULUS
hptime_t ms_btime2hptime ( BTime *btime );
char    *ms_btime2isotimestr ( BTime *btime, char *isotimestr );
char    *ms_btime2mdtimestr ( BTime *btime, char *mdtimestr );
char    *ms_btime2seedtimestr ( BTime *btime, char *seedtimestr );
int      ms_hptime2btime ( hptime_t hptime, BTime *btime );
char    *ms_hptime2isotimestr ( hptime_t hptime, char *isotimestr,
                                flag subseconds );
char    *ms_hptime2mdtimestr ( hptime_t hptime, char *mdtimestr,
                               flag subseconds );
char    *ms_hptime2seedtimestr ( hptime_t hptime, char *seedtimestr,
                                 flag subseconds );
hptime_t ms_time2hptime ( int year, int day, int hour, int min,
                          int sec, int usec );
hptime_t ms_seedtimestr2hptime ( char *seedtimestr );
hptime_t ms_timestr2hptime ( char *timestr );</code></pre><h2>DESCRIPTION</h2>
<p>These routines convert between various time formats. Internally, libmseed represents time values as high precision epoch times (hptime), the number of ticks from the epoch: 00:00:00.00 1 January 1970. By default a tick is defined as a microsecond (0.000001 seconds). See <b>INTERNAL HPTIME</b> below for more details. Also used is the SEED binary time represented by the following data structure (defined in libmseed.h):</p>

<pre>typedef struct btime_s
{
  uint16_t  year;     /* year with century                 */
  uint16_t  day;      /* day, 1 - 366                      */
  uint8_t   hour;     /* hour, 0 - 23                      */
  uint8_t   min;      /* minute, 0 - 59                    */
  uint8_t   sec;      /* second, 0 - 60 (60 = leap second) */
  uint8_t   unused;   /* unused alignment byte             */
  uint16_t  fract;    /* fractional seconds, 0 - 9999      */
} BTime;</pre>
<p><b>MS_EPOCH2HPTIME</b> is a macro which converts a Unix/POSIX epoch time (elapsed seconds since 1 January 1970) to a hptime which are related by a simple scaling factor.</p>
<p><b>MS_HPTIME2EPOCH</b> is a macro which converts an hptime to a Unix/POSIX epoch time (elapsed seconds since 1 January 1970) which are related by a simple scaling factor. The result can be cast to an integer, in which cast no rounding is performed and sub-second precision is truncated, or can be cast into a double to get a double precision epoch time.</p>
<p><b>ms_btime2hptime</b> converts a <i>btime</i> to a hptime.</p>
<p><b>ms_btime2isotimestr</b> generates an ISO recommended format time string from a <i>btime</i>. Example: '2001-07-29T12:38:00.0000'. The <i>isotimestr</i> must have enough room for 25 characters. The resulting string will be NULL terminated.</p>
<p><b>ms_btime2mdtimestr</b> generates a month-day formatted time string from a <i>btime</i>. Example: '2001-07-29 12:38:00.0000'. The <i>mdtimestr</i> must have enough room for 25 characters. The resulting string will be NULL terminated.</p>
<p><b>ms_btime2seedtimestr</b> generates a SEED format time string from a <i>btime</i>. Example: '2001,195,12:38:00.0000'. The <i>seedtimestr</i> must have enough room for 23 characters. The resulting string will be NULL terminated.</p>
<p><b>ms_hptime2btime</b> converts a <i>hptime</i> to a <i>btime</i>. By default, hptime has microsecond precision whereas a BTime structure can only represent time to 0.0001 seconds. The precision will be lost during this conversion, it will not be accounted for by rounding but will be truncated. This behavior is by design.</p>
<p><b>ms_hptime2isotimestr</b> generates an ISO recommended format time string from a <i>hptime</i>. Example: '2001-07-29T12:38:00.000000' or '2001-07-29T12:38:00'. The <i>isotimestr</i> must have enough room for 27 characters. The <i>subseconds</i> flag controls whether the sub-second precision is included or not. The resulting string will be NULL terminated.</p>
<p><b>ms_hptime2mdtimestr</b> generates a month-day formatted time string from a <i>hptime</i>. Example: '2001-07-29 12:38:00.000000' or '2001-07-29 12:38:00'. The <i>isotimestr</i> must have enough room for 27 characters. The <i>subseconds</i> flag controls whether the sub-second precision is included or not. The resulting string will be NULL terminated.</p>
<p><b>ms_hptime2seedtimestr</b> generates a SEED format time string from a <i>hptime</i>. Example: '2001,195,12:38:00.000000' or '2001,195,12:38:00'. The <i>seedtimestr</i> must have enough room for 25 characters. The <i>subseconds</i> flag controls whether the sub-second precision is included or not. The resulting string will be NULL terminated.</p>
<p><b>ms_time2hptime</b> converts the time represented by the specified <i>year</i>, <i>day</i>, <i>hour</i>, <i>min</i>, <i>sec</i> and <i>usec</i> (microseconds) to an hptime. The range expected for each value is as follows:</p>

<pre>year : 1800 - 5000
day  : 1 - 366  (366 = last day of leap year)
hour : 0 - 23
min  : 0 - 59
sec  : 0 - 60   (60 = leap second)
usec : 0 - 999999</pre>
<p><b>NOTE:</b> miniSEED data records are only supported by limbseed with a year range between 1900 and 2100. These routines allow a wider range to support times for metadata, etc.</p>
<p><b>ms_seedtimestr2hptime</b> converts a SEED time string (day-of-year style) to a high precision epoch time. The time format expected is &quot;YYYY[,DDD,HH,MM,SS.FFFFFF]&quot;, the delimiter can be a comma [,], dash [-], colon [:] or period [.]. Additionally a 'T' or space may be used to seprate the day and hour fields. The fractional seconds (&quot;FFFFFF&quot;) must begin with a period [.] if present.</p>
<p><b>ms_timestr2hptime</b> converts a generic time string to a high precision epoch time. SEED time format is &quot;YYYY[/MM/DD HH:MM:SS.FFFF]&quot;, the delimiter can be a dash [-], comma[,], slash [/], colon [:], or period [.]. Additionally a 'T' or space may be used between the date and time fields. The fractional seconds (&quot;FFFFFF&quot;) must begin with a period [.] if present.</p>
<p>For both <b>ms_seedtimestr2hptime</b> and <b>ms_timestr2hptime</b> the input time string may be &quot;short&quot;, in which case the vales omitted on the right hand side are assumed to be 0 (with the exception of month and day which are assumed to be 1). The year is always required. This characteristic means that these time string parsers are very lenient and should not be used for validation or considered to be applying any strict validation.</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_btime2hptime</b>, <b>ms_time2hptime</b>, <b>ms_seedtimestr2hptime</b> and <b>ms_timestr2hptime</b> return a hptime on success and HPTERROR on error.</p>
<p><b>ms_btime2isotimestr</b>, <b>ms_btime2mdtimestr</b>, <b>ms_btime2seedtimestr</b>, <b>ms_hptime2isotimestr</b>, <b>ms_hptime2mdtimestr</b> and <b>ms_hptime2seedtimestr</b> return a pointer to the resulting string or NULL on error.</p>
<p><b>ms_hptime2btime</b> returns 0 on success and -1 on error.</p>
 <h2>INTERNAL HPTIME</h2>
<p>The time values internal to libmseed are defined as the number of ticks from the epoch: 00:00:00.00 1 January 1970 and often referred to as hptime. By default a tick is defined as a microsecond (0.000001 seconds). The tick interval, and thus hptime precision, is controlled by the definition of HPTMODULUS in libmseed.h. It is not recommended to change HPTMODULUS from the default value of 1000000.</p>
<p>This epoch time system is similar to the Unix/POSIX epoch times except that the ticks are higher precision than the 1-second ticks used in POSIX. An hptime can always be converted to a Unix/POSIX epoch time by dividing hptime by HPTMODULUS (reducing the hptime to second precision) and vise-versa, see the documentation for the MS_HPTIME2EPOCH and MS_EPOCH2HPTIME macros above.</p>
<p>As long as the system's <b>gmtime</b> function supports negative epoch times the internal time routines will be able to represent times earlier than the epoch, i.e. times earlier than 1 January 1970.</p>
<p>The hptime values are stored as 64-bit integers to allow high precision and avoid accumulation errors associated with floating point values.</p>
<p>A special value defined as HPTERROR in libmseed.h is used to represent errors for routines returning hptime.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>With software provided by http://2038bug.com/ (site offline, checked Oct. 2017)</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
