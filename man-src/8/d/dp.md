---
title: "dp(8)"
name: "dp"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dp/"
description: "dp – nmh parser of RFC 822-style dates"
---

<p>dp – nmh parser of RFC 822-style dates</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/dp [-help] [-version] [-form formatfile] [-format string] [-width columns] dates ...</code></pre><h2>DESCRIPTION</h2>
<p><b>dp</b> is a program that parses dates according to the ARPA Internet standard. It also understands many non-standard formats, such as those produced by TOPS-20 sites and some Unix sites using <i><a href="/docs/linux/man/3-ctime/">ctime</a></i>(3). It is useful for seeing how <b>nmh</b> will interpret a date.</p>
<p>The <b>dp</b> program treats each argument as a single date, and prints the date out in the official RFC 822 format. Hence, it is usually best to enclose each argument in quotes for the shell.</p>
<p>To override the output format used by <b>dp</b>, the <b>-format</b> <i>string</i> or <b>-format</b> <i>file</i> switches are used. This permits individual fields of the address to be extracted with ease. The string is simply a format string and the file is simply a format file. See <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for the details.</p>
<p>Here is the default format string used by <b>dp</b>:</p>

<p>%&lt;(nodate{text})error: %{text}%|%(putstr(pretty{text}))%&gt;</p>
<p>which says that if an error was detected, print the error, a `:', and the date in error. Otherwise, output the RFC 822-proper format of the date.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fmttest/">fmttest</a></i>(1), <i><a href="/docs/linux/man/8-ap/">ap</a></i>(8)</p>
<p><i>Standard for the Format of ARPA Internet Text Messages</i> (RFC 822)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>-format</dt> 
<dd>As described above.</dd> 
<dt>-width</dt> 
<dd>The width of the terminal.</dd>
</dl> <h2>CONTEXT</h2>
<p>None</p>
