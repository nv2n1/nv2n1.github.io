---

title: "tv_augment_tz(1)"
name: "tv_augment_tz"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_augment_tz/"
description: "tv_augment_tz – Convert floating time to explicit time."
---

<p>tv_augment_tz – Convert floating time to explicit time.</p> <h2>SYNOPSIS</h2>
<pre><code>tv_augment_tz [--help] [--output FILE] [--tz TIMEZONE] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>Read XMLTV data and augment all times with the correct offset. Times that are already explicit will be converted to TIMEZONE as well.</p>
<p><b>--output FILE</b> write to FILE rather than standard output</p>
<p><b>--tz TIMEZONE</b> use TIMEZONE (e.g. Europe/Berlin) rather then the default of UTC</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHOR</h2>
<p>Karl Dietz, &lt;dekarl@spaetfruehstuecken.org&gt;</p> <h2>BUGS</h2>
<p>Guessing the right time when local time is abigous doesn't work properly.</p>
