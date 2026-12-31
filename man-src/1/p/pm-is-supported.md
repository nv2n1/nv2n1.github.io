---

title: "pm-is-supported(1)"
name: "pm-is-supported"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pm-is-supported/"
description: "pm-is-supported – Test whether suspend or hibernate is supported."
---

<p>pm-is-supported – Test whether suspend or hibernate is supported.</p> <h2>SYNOPSIS</h2>
<pre><code>pm-is-supported [{--suspend | --hibernate | --suspend-hybrid}]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pm-is-supported</b> command.</p>
<p>The intended purpose of <b>pm-is-supported</b> is to find out which power management modes are supported by the system. <a href="/docs/linux/man/8-hald/">hald</a>(8) will call it to do just that. (Note that UPower does not use this.)</p> <h2>OPTIONS</h2>
<p><b>--suspend</b></p>
<p>Test whether suspend is supported. Suspend is a state where most devices are shutdown, except for RAM. This state still draws power.</p>
<p><b>--hibernate</b></p>
<p>Test whether hibernate is supported. During hibernate the state of the system is saved to disk, the system is fully powered off.</p>
<p><b>--suspend-hybrid</b></p>
<p>Test whether hybrid-suspend is supported. Hybrid-suspend is the process where first the state of the system is saved to disk -- just like with hibernate -- but instead of poweroff, the system goes in suspend state, which means it can wakeup quicker than for normal hibernation. The advantage over suspend is that you can resume even if you run out of power. s2both is a hybrid-suspend implementation.</p> <h2>RETURN VALUE</h2>
<p>The result of the test for a certain powermanagement state is defined by the following exit codes.</p>
<table> <tr> <td><i>Code</i></td> <td><i>Diagnostic</i></td> </tr> <tr> <td><b>0</b></td> <td>State available.</td> </tr> <tr> <td><b>1</b></td> <td>State NOT available.</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-hald/">hald</a></b>(8), <b>pm-suspend</b>(8), <b>s2both</b>(8), <b><a href="/docs/linux/man/7-upower/">UPower</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Tim Dijkstra</b> &lt;tim@famdijkstra.org&gt;</p>
<p>Manpage author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Tim Dijkstra <br/>
</p>
<p>This manual page was originally written for the Debian(TM) system, and has been adopted by the pm-utils project.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
