---

title: "ptop(1)"
name: "ptop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptop/"
description: "ptop – display sorted information about processes"
---

<p><code>ptop</code> – display sorted information about processes</p> <h2>SYNOPSIS</h2>
<pre><code>ptop [--debug]</code></pre><h2>DESCRIPTION</h2>
<p><code>ptop</code> periodically displays a sorted list of system processes. Processes are sorted with the highest CPU users at the top. CPU usage is measured from when <code>ptop</code> was started, to make the list stabilize over time.</p>
<p>The top screen line shows you the system load. The number tells you how many processes want to run right now, check <a href="/docs/linux/man/3-getloadavg/">getloadavg</a>(3) for details.</p>
<p>The histogram shows you how system load has evolved over the last fifteen minutes. The current system load is at the right of the histogram.</p>
<p>The green / yellow / red bar shows you the current system load in relation to the number of cores on the system. Green means load on physical cores, yellow means load on logical cores, and red means that the system load is higher than the number of cores available on the system.</p>
<p>To exit <code>ptop</code>, press ‘<code>q</code>’.</p>
<p>With the <code>--debug</code> flag, extra log messages are sometimes printed after <code>ptop</code> finishes.</p> <h2>PROCESS NAMING</h2>
<p><code>ptop</code> tries to be helpful about naming processes, and avoid printing names of various VMs.</p>
<p>For example, if you do ‘<code>java -jar foo.jar</code>’, <code>ptop</code> will show this process as ‘<code>foo.jar</code>’ rather than ‘<code>java</code>’.</p>
<p><code>ptop</code> parses command lines from:</p>
<ul> <li>Java</li> <li>Python</li> <li>Node</li> <li>Ruby</li> <li>Various shells</li> <li>Perl</li>
</ul> <h2>SEE ALSO</h2>
<p>px(1), pxtree(1), <a href="/docs/linux/man/1-top/">top</a>(1)</p> <h2>HOMEPAGE</h2>
<p><code>ptop</code> lives at http://github.com/walles/px</p>
