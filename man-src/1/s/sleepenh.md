---

title: "sleepenh(1)"
name: "sleepenh"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sleepenh/"
description: "sleepenh – an enhanced sleep program"
---

<p>sleepenh – an enhanced sleep program</p>
 <h2>SYNOPSIS</h2>
<pre><code>sleepenh [[--warp|-w] INITIALTIME] TIMETOSLEEP</code></pre><h2>DESCRIPTION</h2>
<p><b>sleepenh</b> is a program that can be used when there is a need to execute some functions periodically in a shell script. It was not designed to be accurate for a single sleep, but to be accurate in a sequence of consecutive sleeps. <br/> After a successful execution, it returns to stdout the timestamp it finished running, that can be used as <b>INITIALTIME</b> to a successive execution of <b>sleepenh</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-w</b>, <b>--warp</b></dt> 
<dd>warp resulting timestamp, when there is no need to sleep. An immediately following call of sleepenh with the resulting TIMESTAMP would most probably result in a real sleep.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>ARGUMENTS</h2>
<p><b>TIMETOSLEEP</b> is a real number in seconds, with microseconds resolution (1 minute, 20 seconds and 123456 microseconds would be 80.123456). <br/> <b>INITIALTIME</b> is a real number in seconds, with microseconds resolution. This number is system dependent. In GNU/Linux systems, it is the number of seconds since midnight 1970-01-01 GMT. Do not try to get a good value of <b>INITIALTIME</b>. Use the value supplied by a previous execution of <b>sleepenh</b>. <br/> If you don't specify <b>INITIALTIME</b>, it is assumed the current time.</p>
 <h2>EXIT STATUS</h2>
<p>An exit status greater or equal to 10 means failure. Known exit status:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>Success. There was no need to sleep. (means that INITIALTIME + TIMETOSLEEP was greater than current time).</dd> 
<dt><b>10</b></dt> 
<dd>Failure. Missing command line arguments.</dd> 
<dt><b>11</b></dt> 
<dd>Failure. Did not receive SIGALRM.</dd> 
<dt><b>12</b></dt> 
<dd>Failure. Argument is not a number.</dd> 
<dt><b>13</b></dt> 
<dd>Failure. System error, could not get current time.  </dd>
</dl> <h2>USAGE EXAMPLE</h2>
<p>Suppose you need to send the char 'A' to the serial port ttyS0 every 4 seconds. This will do that:</p>
<p><br/> #!/bin/sh
<br/> TIMESTAMP=$(sleepenh 0)
<br/> while true; do
<br/> # send the byte to ttyS0
<br/> echo -n &quot;A&quot; &gt; /dev/ttyS0;</p><p> <br/> # just print a nice message on screen <br/> echo -n &quot;I sent 'A' to ttyS0, time now is &quot;; <br/> sleepenh 0;</p>
<p> <br/> # wait the required time <br/> TIMESTAMP=$(sleepenh $TIMESTAMP 4.0); <br/> done</p>  <h2>HINT</h2>
<p>This program can be used to get the current time. Just execute:</p>
<dl> 
<dt>sleepenh 0</dt> 

</dl> <h2>BUGS</h2>
<p>It is not accurate for a single sleep. Short TIMETOSLEEPs will also not be accurate.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/1-sleep/">sleep</a></b>(1).</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Pedro Zorzenon Neto.</p>
