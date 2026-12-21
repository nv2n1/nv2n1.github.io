---
title: "adjtime_config(5)"
name: "adjtime_config"
section: "5"
letter: "a"
url: "/docs/linux/man/5-adjtime_config/"
description: "adjtime_config – information about hardware clock setting and drift factor"
---

<p>adjtime_config – information about hardware clock setting and drift factor</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/adjtime</code></pre><h2>DESCRIPTION</h2>
<p>The file <i>/etc/adjtime</i> contains descriptive information about the hardware mode clock setting and clock drift factor. The file is read and write by <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8); and read by programs like rtcwake to get RTC time mode.</p>
<p>The file is usually located in <i>/etc</i>, but tools like <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8) or <b><a href="/docs/linux/man/8-rtcwake/">rtcwake</a></b>(8) can use alternative location by command line options if write access to <i>/etc</i> is unwanted. The default clock mode is &quot;UTC&quot; if the file is missing.</p>
<p>The Hardware Clock is usually not very accurate. However, much of its inaccuracy is completely predictable - it gains or loses the same amount of time every day. This is called systematic drift. The util <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8) keeps the file <i>/etc/adjtime</i>, that keeps some historical information. For more details see &quot;<b>The Adjust Function</b>&quot; and &quot;<b>The Adjtime File</b>&quot; sections from <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8) man page.</p>
<p>The <i>adjtime</i> file is formatted in ASCII.</p> <h3>First line</h3>
<p>Three numbers, separated by blanks:</p>
<p><b>drift factor</b></p>
<p>the systematic drift rate in seconds per day (floating point decimal)</p>
<p><b>last adjust time</b></p>
<p>the resulting number of seconds since 1969 UTC of most recent adjustment or calibration (decimal integer)</p>
<p><b>adjustment status</b></p>
<p>zero (for compatibility with <b><a href="/docs/linux/man/8-clock/">clock</a></b>(8)) as a floating point decimal</p> <h3>Second line</h3>
<p><b>last calibration time</b></p>
<p>The resulting number of seconds since 1969 UTC of most recent calibration. Zero if there has been no calibration yet or it is known that any previous calibration is moot (for example, because the Hardware Clock has been found, since that calibration, not to contain a valid time). This is a decimal integer.</p> <h3>Third line</h3>
<p><b>clock mode</b></p>
<p>Supported values are <b>UTC</b> or <b>LOCAL</b>. Tells whether the Hardware Clock is set to Coordinated Universal Time or local time. You can always override this value with options on the <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8) command line.</p> <h2>FILES</h2>
<p><i>/etc/adjtime</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8), <b><a href="/docs/linux/man/8-rtcwake/">rtcwake</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>adjtime_config</b> is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
