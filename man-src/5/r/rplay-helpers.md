---
title: "rplay.helpers(5)"
name: "rplay-helpers"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rplay-helpers/"
description: "rplay.helpers – rplay helper applications"
---

<p>rplay.helpers – rplay helper applications</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/local/etc/rplay.helpers</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rplay.helpers</i> file contains a list of regex and application pairs used by <i>rplayd</i> to convert unknown file formats. The application must be configured to accept input from stdin and output data to stdout in the given audio format. Each line of this file is of the form:</p>
<dl> 
 
<dd>&lt;regex&gt; &lt;audio-format&gt; &lt;application&gt;</dd>
</dl> <h2>EXAMPLE</h2><p> .*mp3$ linear16,44100,16,2,little-endian /usr/bin/mpg123 -s -q -r 44100 --stereo -</p> <h2>FILES</h2>
<p><b>/usr/local/etc/rplay.helpers</b></p> <h2>SEE ALSO</h2>
<p><b>rplayd</b>(8)</p>
