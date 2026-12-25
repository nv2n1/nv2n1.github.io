---

title: "tzselect(1)"
name: "tzselect"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tzselect/"
description: "tzselect – view timezones"
---

<p>tzselect – view timezones</p> <h2>SYNOPSIS</h2>
<pre><code>tzselect</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains how you can use the <b>tzselect</b> utility to view the installed timezone. It comes handy when you want to know what time it is in other countries, or if you just wonder what timezones exist.</p>
<p><b>tzselect</b> is called without any parameters from the shell. It shows a list of about one dozen geographic areas one can roughly recognize as continents. After choosing a geographic area by number, a list of countries and cities in this area will be shown.</p>
<p>You can press the <b>Enter</b> key to reprint the list. To choose a timezone, just press the number left to it. If your input is invalid, the list will be reprinted.</p>
<p>You may press <b>Ctrl-C</b> to interrupt the script at any time.</p>
<p>Note that <b>tzselect</b> will not actually change the timezone for you. Use 'dpkg-reconfigure tzdata' to achieve this.</p> <h2>FILES</h2>
<p><i>/usr/share/zoneinfo/</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Copyright 1998 Marcus Brinkmann &lt;brinkmd@debian.org&gt;</p>
<p>Please see nroff source for legal notice.</p>
