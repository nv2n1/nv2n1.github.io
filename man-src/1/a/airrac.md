---

title: "airrac(1)"
name: "airrac"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airrac/"
description: "airrac –"
---

<p> airrac &#8211; </p>
<pre>
  Command-line utility for the C++ Simulated Revenue Accounting (RAC) System Library
</pre>
<h2>SYNOPSIS</h2>
<p> <code>airrac</code> [&#8211;prefix] [-v|&#8211;version] [-h|&#8211;help] [-b|&#8211;builtin] [-i|&#8211;input &lt;path-to-input&gt;] [-l|&#8211;log &lt;path-to-output-log-file&gt;]</p>
<h2>DESCRIPTION</h2>
<p> <i>airrac</i> is a small program showing how to use the AirRAC library. </p>
<p> <i>airrac</i> accepts the following options: </p>
<p> <code>--prefix</code> </p>
<p>&nbsp;Show the AirRAC installation prefix. </p>
<p> <code>-v</code>, <code>--version</code> </p>
<p>&nbsp;Print the currently installed version of AirRAC on the standard output. </p>
<p> <code>-h</code>, <code>--help</code> </p>
<p>&nbsp;Produce that message and show usage. </p>
<p> <code>-b</code>, <code>--builtin</code> </p>
<p>&nbsp;The sample BOM tree can be either built-in or parsed from an input file. When that option is selected, an input file must then be given with the -y/&#8211;yield option. When that option is not selected, the&nbsp;<code>airrac</code>&nbsp;program builds a simple use case directly from internal hard-coded parameters&nbsp;(yield rules). </p>
<p> <code>-y</code>, <code>--yield</code> &lt;path-to-input-file&gt; </p>
<p>&nbsp;Path&nbsp;(absolute or relative)&nbsp;of the&nbsp;(CSV)&nbsp;input file specifying the yield rules. </p>
<p> <code>-l</code>, <code>--log</code> &lt;path-to-output-log-file&gt; </p>
<p>&nbsp;Path&nbsp;(absolute or relative)&nbsp;of the output log file. </p>
<p> See the output of the `airrac &#8211;help&#8217; command for default options.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-airrac-config/">airrac-config</a></code>(1), <code><a href="/docs/linux/man/3-airrac-library/">airrac-library</a></code>(3)</p>
<h2>SUPPORT</h2>
<p> Please report any bugs to <a rel="nofollow" href="https://sourceforge.net/apps/trac/airrac/report">https://sourceforge.net/apps/trac/airrac/report</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright © 2009-2011 Denis Arnaud </p>
<p> See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet: </p>
<p>&nbsp;<a rel="nofollow" href="http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html">http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html</a>&nbsp; </p>
