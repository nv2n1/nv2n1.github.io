---
title: "gcal(1)"
name: "gcal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcal/"
description: "Gcal – a program for calculating and printing calendars."
---

<p>Gcal – a program for calculating and printing calendars.</p> <h2>SYNOPSIS</h2>
<pre><code>gcal [[Option...] [%Date] [@File...]] [Command]</code></pre><h2>DESCRIPTION</h2>
<p><b>Gcal</b> is a program similar the standard calendar programs BSD-`<b>cal</b><i>'</i> and `<b>calendar</b><i>'.</i></p>
<p><b>Gcal</b> displays hybrid and proleptic Julian and Gregorian calendar sheets, respectively, for one month, three months or a whole year. It also displays eternal holiday lists for many countries around the globe, and features a very powerful creation of fixed date lists that can be used for reminding purposes. Gcal can calculate various astronomical data and times of the Sun and the Moon for at pleasure any location, precisely enough for most civil purposes. Gcal supports some other calendar systems, for example the Chinese and Japanese calendar, the Hebrew calendar and the civil Islamic calendar, too.</p>
<p>If <b>Gcal</b> is started without any <i>options</i> or <i>commands,</i> a calendar of the current month is displayed.</p>
<p>If the calendar of a definite year is wanted, the year must be fully specified,</p>
<pre>e.g.:  gcal 94
</pre><p>displays a year calendar of the year 94, not of the year 1994.</p><p>If two arguments are given in the <i>command</i> part, the first argument denotes the month and the second argument denotes the year. In case any illegal <i>commands</i> are given running <b>Gcal</b> , the program will use internal defaults.</p> <h2>MORE PROGRAM INFORMATION</h2>
<p>You obtain more program information if you start <b>Gcal</b> as follows:</p>
<pre>gcal -h
gcal -?
gcal --help
respectively,
gcal -hh
gcal -??
gcal --long-help[=ARG]|[=?]
gcal --usage[=ARG]|[=?]
</pre>
<p>A Hypertext file <i>gcal.info</i> containing detailed online information should be available, which you can inspect using your GNU Infobrowser.</p> <h2>COPYRIGHT</h2><p><b>Gcal</b> Copyright (c) 1994, 95, 96, 1997, 2000 Thomas Esken</p>
<p>This software doesn't claim completeness, correctness or usability. On principle I will not be liable for any damages or losses (implicit or explicit), which result from using or handling my software. If you use this software, you agree without any exception to this agreement, which binds you <i>LEGALLY !!</i></p>
<p><b>Gcal</b> is free software and distributed under the terms of the `GNU General Public License'; published by the `Free Software Foundation'; version 2 or (at your option) any later version.</p>
<p>Any suggestions, improvements, extensions, bug reports, donations, proposals for contract work, and so forth are welcome! If you like this tool, I'd appreciate a <i>postcard</i> from you!</p>
<p>Enjoy it =8^)</p> <h2>AUTHOR</h2><pre>------------------------oOO      \\\_''/      OOo---------------------------
Thomas Esken               O     (/o-o\)     O  eMail: esken@gmx.net
Im Hagenfeld 84                 ((  ^  ))       Phone: +49 251 232585
D-48147 Muenster; Germany    \____) ~ (____/    MotD : 2old2live, 2young2die</pre> <h2>SEE ALSO</h2>
<p>tcal(1), txt2gcal(1), gcal2txt(1), <a href="/docs/linux/man/1-cal/">cal</a>(1), <a href="/docs/linux/man/1-calendar/">calendar</a>(1).</p>
