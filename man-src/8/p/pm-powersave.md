---
title: "pm-powersave(8)"
name: "pm-powersave"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pm-powersave/"
description: "pm-powersave – Put your computer into low power mode"
---

<p>pm-powersave – Put your computer into low power mode</p> <h2>SYNOPSIS</h2>
<pre><code>pm-powersave [{true | false}]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pm-powersave</b> command.</p>
<p><b>pm-powersave</b> can be used to set your system into low power mode.</p> <h2>OPTIONS</h2>
<p><b>true</b></p>
<p>Put the computer into low power mode to reduce energy consumption and extend your laptop's battery life.</p>
<p><b>false</b></p>
<p>Turn off low power mode.</p> <h2>FILES</h2>
<p>/etc/pm/power.d/, /usr/lib/pm-utils/power.d/</p>
<p>When you run <b>pm-powersave</b> it combines the scripts in these two directories and executes them in sorted order. If both directories contain a script with the same name, the one in /etc/pm/power.d/ has a higher precedence and only this one will be executed.</p><p>Therefore to disable a script from /usr/lib/pm-utils/power.d/ simply create an empty file in /etc/pm/power.d/ with the same name and without the executable bit set.</p> <h2>SEE ALSO</h2>
<p><b>pm-suspend</b>(8), <b>pm-hibernate</b>(8)</p> <h2>AUTHOR</h2>
<p><b>Michael Biebl</b> &lt;biebl@debian.org&gt;</p>
<p>Manpage author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Michael Biebl <br/>
</p>
<p>This manual page was originally written for the Debian(TM) system, and has been adopted by the pm-utils project.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
