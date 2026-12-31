---

title: "convdate(1)"
name: "convdate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convdate/"
description: "convdate – Convert to/from RFC 5322 dates and seconds since epoch"
---

<p>convdate – Convert to/from RFC 5322 dates and seconds since epoch</p> <h2>SYNOPSIS</h2>
<pre><code>convdate [-dhl] [-c | -n | -s] [date ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>convdate</b> translates the date/time strings given on the command line, outputting the results one to a line. The input can either be a date in RFC 5322 format (accepting the variations on that format that <a href="/docs/linux/man/8-innd/">innd</a>(8) is willing to accept), or the number of seconds since epoch (if <b>-c</b> is given). The output is either <a href="/docs/linux/man/3-ctime/">ctime</a>(3) results, the number of seconds since epoch, or a Usenet Date header field body, depending on the options given.</p>
<p>If <i>date</i> is not given, <b>convdate</b> outputs the current date.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Each argument is taken to be the number of seconds since epoch (a time_t) rather than a date.</dd> 
<dt><b>-d</b></dt> 
<dd>Output a valid Usenet Date header field body instead of the results of <a href="/docs/linux/man/3-ctime/">ctime</a>(3) for each date given on the command line. This is useful for testing the algorithm used to generate Date header field bodies for local posts. Normally, the date will be in UTC, but see the <b>-l</b> option.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-l</b></dt> 
<dd>Only makes sense in combination with <b>-d</b>. If given, Date header field bodies generated will use the local time zone instead of UTC.</dd> 
<dt><b>-n</b></dt> 
<dd>Rather than outputting the results of <a href="/docs/linux/man/3-ctime/">ctime</a>(3) or a Date header field body, output each date given as the number of seconds since epoch (a time_t). This option doesn't make sense in combination with <b>-d</b>.</dd> 
<dt><b>-s</b></dt> 
<dd>Pass each given date to the RFC 5322 date parser and print the results of <a href="/docs/linux/man/3-ctime/">ctime</a>(3) (or a Date header field body if <b>-d</b> is given). This is the default behavior.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Most of these examples are taken, with modifications from the original manual page dating from 1991 and were run in the EST/EDT time zone.</p>

<pre>    % convdate '10 Feb 1991 10:00:00 -0500'
    Sun Feb 10 10:00:00 1991
    % convdate '13 Dec 91 12:00 EST' '04 May 1990 0:0:0'
    Fri Dec 13 12:00:00 1991
    Fri May  4 00:00:00 1990
    % convdate -n '10 feb 1991 10:00' '4 May 90 12:00'
    666198000
    641880000
    % convdate -c 666198000
    Sun Feb 10 10:00:00 1991
</pre>
<p><a href="/docs/linux/man/3-ctime/">ctime</a>(3) results are in the local time zone. Compare to:</p>

<pre>    % convdate -dc 666198000
    Sun, 10 Feb 1991 15:00:00 -0000 (UTC)
    % env TZ=America/Los_Angeles convdate -dlc 666198000
    Sun, 10 Feb 1991 07:00:00 -0800 (PST)
    % env TZ=America/New_York convdate -dlc 666198000
    Sun, 10 Feb 1991 10:00:00 -0500 (EST)
</pre>
<p>The system library functions generally use the environment variable TZ to determine (or at least override) the local time zone.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt;, rewritten and updated by Russ Allbery &lt;eagle@eyrie.org&gt; for the <b>-d</b> and <b>-l</b> flags.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active-times/">active.times</a>(5).</p>
