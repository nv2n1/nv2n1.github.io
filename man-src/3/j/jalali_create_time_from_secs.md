---
title: "jalali_create_time_from_secs(3)"
name: "jalali_create_time_from_secs"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jalali_create_time_from_secs/"
description: "jasctime, jctime, jgmtime, jlocaltime, jmktime, jasctime_r, jctime_r, jgmtime_r, jlocaltime_r – transform jalali date and time to broken-down jalali time or ASCII"
---

<p>jasctime, jctime, jgmtime, jlocaltime, jmktime, jasctime_r, jctime_r, jgmtime_r, jlocaltime_r – transform jalali date and time to broken-down jalali time or ASCII</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;jtime.h&gt;
char *jasctime(const struct jtm *jtm);
char *jasctime_r(const struct jtm *jtm, char *buf);
char *jctime(const time_t *timep);
char *jctime_r(const time_t *timep, char *buf);
struct jtm *jgmtime(const time_t *timep);
struct jtm *jgmtime_r(const time_t *timep, struct jtm *result);
struct jtm *jlocaltime(const time_t *timep);
struct jtm *jlocaltime_r(const time_t *timep, struct jtm *result);
time_t jmktime(struct jtm *jtm);
#include &lt;jalali.h&gt;
int jalali_is_jleap(int year);
void jalali_create_time_from_secs(time_t time, struct ab_jtm* ab_jtm);
time_t jalali_create_secs_from_time(const struct ab_jtm* ab_jtm);
int jalali_create_date_from_days(struct jtm* jtm);
int jalali_create_days_from_date(struct jtm* jtm);
void jalali_get_jyear_info(struct jyinfo* jyinfo);
void jalali_get_date(int p, struct jtm* jtm);
int jalali_get_diff(const struct jtm* jtm);
void jalali_update(struct jtm* jtm);</code></pre><p>Link with -ljalali</p><h2>DESCRIPTION</h2>
<p>The <b>jctime</b>(), <b>jgmtime</b>() and <b>jlocaltime</b>() functions all take an argument of data type <i>time_t</i> which represents calendar time. When interpreted as an absolute time value, it represents the number of seconds elapsed since the Epoch, 1970-01-01 (1348-10-11 in Jalali) 00:00:00 +0000 (UTC).</p>
<p>The <b>jasctime</b>() and <b>jmktime</b>() functions both take an argument representing broken-down jalali time which is a representation separated into year, month, day, etc.</p>
<p>Broken-down jalali time is stored in the structure <i>jtm</i> which is defined in <i>&lt;jtime.h&gt;</i> as follows:</p>

<pre>struct jtm {
    int tm_sec;         /* seconds */
    int tm_min;         /* minutes */
    int tm_hour;        /* hours */
    int tm_mday;        /* day of the month */
    int tm_mon;         /* month */
    int tm_year;        /* year */
    int tm_wday;        /* day of the week */
    int tm_yday;        /* day in the year */
    int tm_isdst;       /* daylight saving time */
};</pre><p>The members of the <i>jtm</i> structure are:</p>
<dl> 
<dt><i>tm_sec</i></dt> 
<dd>The number of seconds after the minute, in the range 0 to 59.</dd> 
<dt><i>tm_min</i></dt> 
<dd>The number of minutes after the hour, in the range 0 to 59.</dd> 
<dt><i>tm_hour</i></dt> 
<dd>The number of hours past midnight, in the range 0 to 23.</dd> 
<dt><i>tm_mday</i></dt> 
<dd>The day of the month, in the range 1 to 31.</dd> 
<dt><i>tm_mon</i></dt> 
<dd>The number of months since Farvadin, in the range 0 to 11.</dd> 
<dt><i>tm_year</i></dt> 
<dd>Absolute year number including the century.</dd> 
<dt><i>tm_wday</i></dt> 
<dd>The number of days since Saturday, in the range 0 to 6.</dd> 
<dt><i>tm_yday</i></dt> 
<dd>The number of days since Farvadin 1, in the range 0 to 365.</dd> 
<dt><i>tm_isdst</i></dt> 
<dd>A flag that indicates whether daylight saving time is in effect at the time described. The value is positive if daylight saving time is in effect, zero otherwise.</dd>
</dl>
<p>Information about a certain year in jalali system is stored in the structure <i>jyinfo</i> in the following format:</p>

<pre>struct jyinfo {
    int lf;                /* leap indicator flag */
    int y;                 /* year */
    int r;                 /* reamining years in grand cycle */
    int p;                 /* passed years from grand cycle*/
    int rl;                /* remaining leap years in grand cycle */
    int pl;                /* passed leap years in grand cycle */
    int apl;               /* absolute passed leaps */
};</pre><p>The members of the <i>jyinfo</i> structure are:</p>
<dl> 
<dt><i>lf</i></dt> 
<dd>A flag that indicates whether a year is leap or not.</dd> 
<dt><i>y</i></dt> 
<dd>Absolute year number including the century.</dd> 
<dt><i>r</i></dt> 
<dd>The number of remaining years in the grand cycle. (2820 years in length)</dd> 
<dt><i>p</i></dt> 
<dd>The number of passed years in the grand cycle.</dd> 
<dt><i>rl</i></dt> 
<dd>The number of remaining leap years in the grand cycle.</dd> 
<dt><i>pl</i></dt> 
<dd>The number of passed leap years in the grand cycle.</dd> 
<dt><i>apl</i></dt> 
<dd>The absolute number of passed leaps since Epoch.</dd>
</dl>
<p>Internal jalali date functions make use of passed days since UTC Epoch to calculate date and time. To store these information, the following structure is also defined:</p>

<pre>struct ab_jtm {
    int ab_sec;
    int ab_min;
    int ab_hour;
    int ab_days;
};</pre><p>The members of the <i>ab_jtm</i> structure are as follows:</p>
<dl> 
<dt><i>ab_sec</i></dt> 
<dd>The number of seconds.</dd> 
<dt><i>ab_min</i></dt> 
<dd>The number of minutes.</dd> 
<dt><i>ab_hour</i></dt> 
<dd>The number of hours</dd> 
<dt><i>ab_days</i></dt> 
<dd>The absolute number of days since UTC Epoch. (1348-10-11)</dd>
</dl>
<p>The call <b>jctime(</b><i>t</i><b>)</b> is equivalent to <b>jasctime(jlocaltime(</b><i>t</i><b>))</b><i>.</i> It converts the calendar time <i>t</i> into a null-terminated string of the form</p>

<p>&quot;Jom Kho 06 22:59:17 1390\n&quot;</p>
<p>The abbreviations for the days of the week are &quot;Sun&quot;, &quot;Mon&quot;, &quot;Tue&quot;, &quot;Wed&quot;, &quot;Thu&quot;, &quot;Fri&quot;, and &quot;Sat&quot;. Farsi transliteration for the days of the week are &quot;Sha&quot;, &quot;Yek&quot;, &quot;Dos&quot;, &quot;Ses&quot;, &quot;Cha&quot;, &quot;Pan&quot;, and &quot;Jom&quot;. The abbreviations for the months are &quot;Far&quot;, &quot;Ord&quot;, &quot;Kho&quot;, &quot;Tir&quot;, &quot;Mor&quot;, &quot;Sha&quot;, &quot;Meh&quot;, &quot;Aba&quot;, &quot;Aza&quot;, &quot;Dey&quot;, &quot;Bah&quot;, and &quot;Esf&quot;. The return value points to a statically allocated string which might be overwritten by subsequent calls to any of the date and time functions. The reentrant version <b>jctime_r</b>() does the same, but stores the string in a user-supplied buffer which should have room for at least 26 bytes.</p>
<p>The <b>jgmtime</b>() function converts the calendar time <i>timep</i> to broken-down jalali time representation, expressed in Coordinated Universal Time (UTC). The return value points to a statically allocated struct which might be overwritten by subsequent calls to any of the jalali date and time functions. The <b>jgmtime_r</b>() function does the same, but stores the data in a user-supplied struct. The function acts as if it called <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3)</p>
<p>The <b>jlocaltime</b>() function converts the calendar time <i>timep</i> to broken-down jalali time representation, expressed relative to the user's specified timezone. The function acts as if it called <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3) and sets the external variables <i>tzname</i> with information about the current timezone, <i>timezone</i> with the difference between Coordinated Universal Time (UTC) and local standard time in seconds, and <i>daylight</i> to a nonzero value if daylight savings time rules apply during some part of the year. The return value points to a statically allocated struct which might be overwritten by subsequent calls to any of the jalali date and time functions. The <b>jlocaltime_r</b>() function does the same, but stores the data in a user-supplied struct.</p>
<p>The <b>jasctime</b>() function converts the broken-down jalali time value <i>jtm</i> into a null-terminated string with the same format as <b>jctime</b>(). The return value points to a statically allocated string which might be overwritten by subsequent calls to any of the date and time functions. The <b>jasctime_r</b>() function does the same, but stores the string in a user-supplied buffer which should have room for at least 26 bytes.</p>
<p>The <b>jmktime</b>() function converts a broken-down jalali time structure, expressed as local time, to calendar time representation. The function ignores the values supplied by the caller in the <i>tm_wday</i> field. The value specified in the <i>tm_isdst</i> field informs <b>jmktime</b>() whether or not daylight saving time (DST) is in effect for the time supplied in the <i>jtm</i> structure: a positive value means DST is in effect; zero means that DST is not in effect;</p>
<p>The <b>jmktime</b>() function modifies the fields of the <i>jtm</i> structure as follows: <i>tm_wday</i> and <i>tm_yday</i> are set to values determined from the contents of the other fields; if structure members are outside their valid interval, they will be normalized (so that, for example, 40 Bahman is changed into 10 Esfand); Calling <b>jmktime</b>() also sets the external variable <i>tzname</i> with information about the current timezone.</p>

<p>There are a number of non-standard functions also provided to work with jalali date and time.</p>

<p>The <b>jalali_is_jleap</b>() function returns an integer indicating whether the year specified is leap or not. It returns 1 on the event of encountering a leap year, 0 otherwise.</p>

<p>The <b>jalali_create_time_from_secs</b>() function fills out the <i>ab_jtm</i> structure members based on the absolute number of seconds elapsed since UTC Epoch.</p>

<p>The <b>jalali_create_secs_from_time</b>() function is the converse function to <b>jalali_create_time_from_secs</b>() which returns absolute number of seconds elapsed since UTC Epoch based on the supplied <i>ab_jtm</i> structure.</p>

<p>The <b>jalali_create_date_from_days</b>() function alters <i>tm_mon</i> and <i>tm_mday</i> fields of the broken-down jalali time strucutre based on it's <i>tm_yday</i> field. It returns -1 on the event of encountering any errors and structure fields remain untouched.</p>

<p>The <b>jalali_create_days_from_date</b>() function alters <i>tm_yday</i> field of the broken-down jalali time structure based on it's <i>tm_mon</i> and <i>tm_mday</i> fields. It returns -1 on the event of encountering any errors and structure fields remain untouched.</p>

<p>The <b>jalali_get_jyear_info</b>() function modifies <i>jyinfo</i> structure fields to match information for year specified by it's <i>y</i> field. Information regarding a year in jalali system includes leap flag, passed and reamining years in the grand cycle, passed and remaining leap years in the grand cycle and absolute number of passed leaps since UTC Epoch.</p>

<p>The <b>jalali_get_date</b>() function calculates the jalali date based on number of days since UTC epoch. It alters the broken-down jalali time structure fields accordingly.</p>

<p>The <b>jalali_get_diff</b>() function is the converse function of <b>jalali_get_date</b>() and calculates the number of days passed since UTC Epoch based on a broken-down jalali time structure supplied to it.</p>

<p>The <b>jalali_update</b>() function updates <i>tm_wday</i> and <i>tm_yday</i> fields of the broken-down jalali time structure based on it's <i>tm_year</i>, <i>tm_mon</i>, <i>tm_mday</i>, <i>tm_hour</i>, <i>tm_min</i> and <i>tm_sec</i> fields. If structure members are outside their valid interval, they will be normalized (so that, for example, 40 Bahman is changed into 10 Esfand). <i>tm_isdst</i>, <i>tm_gmtoff</i> and <i>tm_zone</i> fields are set accordingly.</p>
 <h2>EXAMPLES</h2>
<p>The following program converts a jalali date to gregorian</p>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
#include &lt;jalali.h&gt;
#include &lt;jtime.h&gt;
int
main(int argc, char ** argv)
{
    struct tm tm;
    struct jtm jtm;
    time_t t;
    jtm.tm_year = atoi(argv[1]);
    jtm.tm_mon = atoi(argv[2]);
    jtm.tm_mday = atoi(argv[3]);
    t = jmktime(&amp;jtm);
    localtime_r(&amp;t, &amp;tm);
    printf(&quot;%d/%d/%d \n&quot;, tm.tm_year, tm.tm_mon, tm.tm_mday);
    exit(EXIT_SUCCESS);
}
</pre> <h2>RETURN VALUE</h2>
<p>Each of these functions returns the value described, or NULL (-1 in case of <b>jmktime</b>()) in case an error was detected.</p> <h2>CONFORMING TO</h2>
<p>C99 Standards. These functions are provided with APIs similar to that of POSIX.1-2001 date and time manipulation and are <b>NOT</b> part of POSIX standard. For thread safety <b>jasctime</b>(), <b>jctime</b>(), <b>gmtime</b>(), <b>localtime</b>(), and <b>mktime</b>() set of functions should nout be used. See reentrant versions.</p>
<p>like POSIX.1-2008, the following functions: <b>jasctime</b>(), <b>jasctime_r</b>(), <b>jctime</b>(), and <b>jctime_r</b>() should be considered obsolete. Use <b>jstrftime</b>(3) instead.</p> <h2>NOTES</h2>
<p>The four functions <b>jasctime</b>(), <b>jctime</b>(), <b>jgmtime</b>() and <b>jlocaltime</b>() return a pointer to static data and hence are not thread-safe. Thread-safe versions are <b>jasctime_r</b>(), <b>jctime_r</b>(), <b>jgmtime_r</b>() and <b>jlocaltime_r</b>()</p>

<p>libjalali version of <i>struct jtm</i> has additional fields</p>
 <pre>long tm_gmtoff;           /* Seconds east of UTC */
const char *tm_zone;      /* Timezone abbreviation */</pre>
 <h2>SEE ALSO</h2>
<p><b>jdate</b>(1), <b>jcal</b>(1), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), <b><a href="/docs/linux/man/3-clock/">clock</a></b>(3), <b><a href="/docs/linux/man/3-difftime/">difftime</a></b>(3), <b>jstrftime</b>(3), <b>jstrptime</b>(3), <b><a href="/docs/linux/man/3-timegm/">timegm</a></b>(3), <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p> <h2>COLOPHON</h2>
<p>This page is part of release 0.2 of the libjalali <i>man-pages</i></p> <h2>AUTHOR</h2>
<p>Written by Ashkan Ghassemi. &lt;ghassemi@ftml.net&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report libjalali bugs to &lt;ghassemi@ftml.net&gt;</p>
<p>libjalali home page: &lt;http://savannah.nongnu.org/projects/jcal/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Ashkan Ghassemi.</p>
<p>License LGPLv3+: GNU LGPL version 3 or later &lt;http://gnu.org/licenses/lgpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
