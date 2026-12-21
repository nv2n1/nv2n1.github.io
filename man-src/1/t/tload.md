---

title: "tload(1)"
name: "tload"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tload/"
description: "tload – graphic representation of system load average"
---

<p>tload – graphic representation of system load average</p> <h2>SYNOPSIS</h2>
<pre><code>tload [option ...] [tty]</code></pre><h2>DESCRIPTION</h2>
<p><b>tload</b> prints a graph of the current system load average to the specified <i>tty</i> (or the tty of the <b>tload</b> process if none is specified).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--scale</b> <i>number</i></dt> 
<dd>The scale option allows a vertical scale to be specified for the display (in characters between graph ticks); thus, a smaller value represents a larger scale, and vice versa.</dd> 
<dt><b>-d</b>, <b>--delay</b> <i>seconds</i></dt> 
<dd>The delay sets the delay between graph updates in <i>seconds</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help text.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>FILES</h2>
<p><i>/proc/loadavg</i> load average information</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1), <b><a href="/docs/linux/man/1-w/">w</a></b>(1)</p> <h2>BUGS</h2>
<p>The <b>-d</b><i> delay</i> option sets the time argument for an <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2); if -d 0 is specified, the alarm is set to 0, which will never send the <b>SIGALRM</b> and update the display.</p> <h2>AUTHORS</h2>
<p>Branko Lankester, <a href="mailto:david@ods.com">David Engel</a>, and <a href="mailto:johnsonm@redhat.com">Michael K. Johnson</a>.</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
