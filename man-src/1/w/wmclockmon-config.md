---
title: "wmclockmon-config(1)"
name: "wmclockmon-config"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmclockmon-config/"
description: "wmclockmon-config – A program to configure wmclockmon"
---

<p>wmclockmon-config – A program to configure wmclockmon</p>

 <h2>SYNOPSIS</h2>
<pre><code>wmclockmon-config [-h] [-v] [-f configfile]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>wmclockmon-config</b> command.</p>
<p><b>wmclockmon-config</b> is a program to control the behaviour of wmclockmon. You can change it's style and add alarms. Command-line options override the default configuration file options. But if a file is given at command-line (with the -f option), its options will override those given before.</p>

 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show help text and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show program version and exit.</dd> 
<dt><b>-f, --cfgfile</b></dt> 
<dd>load specified configuration file   </dd>
</dl> <h2>FILE</h2>
<p><b>wmclockmon-config</b> uses one default file : ~/.wmclockmonrc. Empty lines or lines beginning with a # are ignored.</p>

 <h2>SEE ALSO</h2>
<p>wmclockmon(1), wmclockmon-cal(1)</p>

 <h2>AUTHOR</h2>
<p>WMClockMon-config was written by Thomas Nemeth &lt;tnemeth@free.fr&gt;.</p>
<p>This manpage was written by Marc Brockschmidt &lt;marc@dch-faq.de&gt; for the Debian GNU/Linux distribution.</p>
