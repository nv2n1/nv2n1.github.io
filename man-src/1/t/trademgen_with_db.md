---

title: "trademgen_with_db(1)"
name: "trademgen_with_db"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trademgen_with_db/"
description: "trademgen_with_db –"
---

<p> trademgen_with_db &#8211; </p>
<pre>
  Database-enabled C++ Simulated Travel Demand Generation Library
</pre>
<h2>SYNOPSIS</h2>
<p> <code>trademgen_with_db</code> [&#8211;prefix] [-v|&#8211;version] [-h|&#8211;help] [-b|&#8211;builtin] [-i|&#8211;input &lt;path-to-input&gt;] [-l|&#8211;log &lt;path-to-output-log-file&gt;]</p>
<h2>DESCRIPTION</h2>
<p> <i>trademgen_with_db</i> is the database-enabled version of the <i>trademgen</i> executable, i.e., a small program showing how to use the TraDemGen library. </p>
<p> <i>trademgen_with_db</i> accepts the following options: </p>
<p> <code>--prefix</code> </p>
<p>&nbsp;Show the TraDemGen installation prefix. </p>
<p> <code>-v</code>, <code>--version</code> </p>
<p>&nbsp;Print the currently installed version of TraDemGen on the standard output. </p>
<p> <code>-h</code>, <code>--help</code> </p>
<p>&nbsp;Produce that message and show usage. </p>
<p> <code>-b</code>, <code>--builtin</code> </p>
<p>&nbsp;The sample BOM tree can be either built-in or parsed from an input file. That latter must then be given with the -i/&#8211;input option. </p>
<p> <code>-s</code>, <code>--see</code> </p>
<p>&nbsp;Seed for the random generation. It allows to reproduce exactly any demand generation. </p>
<p> <code>-d</code>, <code>--draws</code> Number of runs for the demand generation. </p>
<p> <code>-G</code>, <code>--demandgeneration</code> Method used to generate the demand (i.e., the booking requests): Poisson Process (P) or Order Statistics (S). </p>
<p> <code>-i</code>, <code>--input</code> &lt;path-to-input-file&gt; </p>
<p>&nbsp;Path&nbsp;(absolute or relative)&nbsp;of the&nbsp;(CSV)&nbsp;input file specifying the demand rule sets. </p>
<p> <code>-l</code>, <code>--log</code> &lt;path-to-output-log-file&gt; </p>
<p>&nbsp;Path&nbsp;(absolute or relative)&nbsp;of the output log file. </p>
<p> <code>-u</code>, <code>--user</code> &lt;database-user-name&gt; </p>
<p>&nbsp;SQL database user&nbsp;(e.g., dsim). </p>
<p> <code>-p</code>, <code>--passwd</code> &lt;database-user-password&gt; </p>
<p>&nbsp;SQL database password&nbsp;(e.g., dsim). </p>
<p> <code>-H</code>, <code>--host</code> &lt;database-server-host-name&gt; </p>
<p>&nbsp;SQL database hostname&nbsp;(e.g., localhost). </p>
<p> <code>-P</code>, <code>--port</code> &lt;database-server-port&gt; </p>
<p>&nbsp;SQL database port&nbsp;(e.g., 3306). </p>
<p> <code>-m</code>, <code>--dbname</code> &lt;database-name&gt; </p>
<p>&nbsp;SQL database name&nbsp;(e.g., sim_dsim). </p>
<p> See the output of the `trademgen_with_db &#8211;help&#8217; command for default options.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-trademgen/">trademgen</a>(1)</code>, <code><a href="/docs/linux/man/1-pytrademgen/">pytrademgen</a>(1)</code>, <code><a href="/docs/linux/man/1-trademgen-config/">trademgen-config</a></code>(1), <code><a href="/docs/linux/man/3-trademgen-library/">trademgen-library</a></code>(3)</p>
<h2>SUPPORT</h2>
<p> Please report any bugs to <a rel="nofollow" href="http://github.com/airsim/trademgen/issues">http://github.com/airsim/trademgen/issues</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright © 2009-2013 Denis Arnaud </p>
<p> See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet: </p>
<p>&nbsp;<a rel="nofollow" href="http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html">http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html</a>&nbsp; </p>
