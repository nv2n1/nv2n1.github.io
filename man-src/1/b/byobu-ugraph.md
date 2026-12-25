---

title: "byobu-ugraph(1)"
name: "byobu-ugraph"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu-ugraph/"
description: "byobu-ugraph – helper script for notification history graphs"
---

<p><b>byobu-ugraph</b> - helper script for notification history graphs</p>
 <h2>DESCRIPTION</h2>
<p><b>byobu-ugraph</b> is a helper script that can be used to create history graphs</p>
 <h2>USAGE</h2>
<p><b>byobu-ugraph</b> [options] [command [args...]]</p>
 <h2>OPTIONS</h2><p> -f &lt;file&gt; : File to read data points from. (only required if no command specified). <br/> -h : Show this help. <br/> -m &lt;num&gt; : Minimum value (default=$min_default). <br/> -n : Suppress output of newline character. <br/> -p &lt;points&gt; : Specify number of data points in graph (default=$points_default). <br/> -r : Do not rotate file &lt;file&gt; (default is to rotate). Option implies file &lt;file&gt; should not be written to so a command cannot follow script options in this case. <br/> -t &lt;theme&gt; : 'byobu-ulevel' theme to use (default=$theme_default). <br/> -x &lt;num&gt; : Maximum value (default=$max_default).</p>
 <h2>EXAMPLES</h2>
<p>Using byobu-ugraph to run a command, rotate log and display graph.</p>
<p>Here we specify a command to display available memory. Trailing echo adds a required newline Note no filename specified.</p>
<p> <br/> byobu-ugraph &quot;(/usr/lib/byobu/mem_used | sed -e 's/% //g';echo)&quot;</p>
<p>Using byobu-ugraph just to rotate log and display the graph</p>
<p> <br/> file=/tmp/load.dat <br/> awk '{ print $1}' /proc/loadavg &gt;&gt; $file <br/> # Note: we need to specify what we consider to be a &quot;reasonable&quot; maximum load <br/> byobu-ugraph -m 3.0 -f $file</p>
 <h2>NOTES</h2>
<p>If you specify 'command', care must be taken with shell quoting to avoid expansion prior to this script running the command.</p>
<p>If '-r' is not specified, the file &lt;file&gt; will be rotated such that at most &lt;points&gt; lines are retained on each invocation of this script.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1)</p>

<dl> 
<dt><i>https://byobu.org</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This utility was written by James Hunt &lt;james.hunt@canonical.com&gt;, and this manpage was written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
