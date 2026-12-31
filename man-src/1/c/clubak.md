---

title: "clubak(1)"
name: "clubak"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clubak/"
description: "clubak – format output from clush/pdsh-like output and more"
---

<p>clubak – format output from clush/pdsh-like output and more</p> <h2>SYNOPSIS</h2>
<pre><code>clubak [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>clubak</b> formats text from standard input containing lines of the form &quot;<i>node:output</i>&quot;. It is fully backward compatible with <b><a href="/docs/linux/man/1-dshbak/">dshbak</a></b>(1) but provides additional features. For instance, <b>clubak</b> always displays its results sorted by node/nodeset.</p>
<p>You do not need to use <b>clubak</b> when using <b><a href="/docs/linux/man/1-clush/">clush</a></b>(1) as all output formatting features are already included in it. It is provided for other usages, like post-processing results of the form &quot;<i>node:output</i>&quot;.</p>
<p>Like <b><a href="/docs/linux/man/1-clush/">clush</a></b>(1), <b>clubak</b> uses the <i>ClusterShell.MsgTree</i> module of the ClusterShell library (see <b>pydoc ClusterShell.MsgTree</b>).</p> <h2>INVOCATION</h2>
<p><b>clubak</b> should be started with connected standard input.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show <b>clubak</b> version number and exit</dd> 
<dt><b>-b<b>,</b><b> -c</b><b>,</b><b> --dshbak</b></b></dt> 
<dd>gather nodes with same output (-c and --dshbak are provided for <b><a href="/docs/linux/man/1-dshbak/">dshbak</a></b>(1) compatibility)</dd> 
<dt><b>-B</b></dt> 
<dd>same as -b; accepted for compatibility with <b><a href="/docs/linux/man/1-clush/">clush</a></b>(1), where -B also gathers standard error</dd> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>be quiet, print essential output only (e.g. suppress the node count displayed next to gathered nodeset headers)</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>be verbose, print informative messages; also echo each input line to standard output prefixed by <b>INPUT</b></dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>output more messages for debugging purpose</dd> 
<dt><b>-L</b></dt> 
<dd>disable header block and order output by nodes</dd> 
<dt><b>-N</b></dt> 
<dd>disable labeling of command output</dd> 
<dt><b>-r<b>,</b><b> --regroup</b></b></dt> 
<dd>fold nodeset using node groups</dd> 
<dt><b>--axis<b>=</b></b><i><b>RANGESET</b></i></dt> 
<dd>for nD nodesets, fold the displayed nodeset (e.g. in gathered output headers) along provided axis only. Axes are indexed from 1 to n and can be specified here either using the rangeset syntax, e.g. '1', '1-2', '1,3', or by a single negative number meaning that the index is counted from the end. Because some nodesets may have several different dimensions, axis indices are silently truncated to fall in the allowed range. This is the per-invocation equivalent of the <b>fold_axis</b> library default.</dd> 
<dt><b>-s</b><i> GROUPSOURCE,<b></b></i><b><b> --groupsource</b><b>=</b></b><i><b>GROUPSOURCE</b></i></dt> 
<dd>optional <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) group source to use</dd> 
<dt><b>--groupsconf<b>=</b></b><i><b>FILE</b></i></dt> 
<dd>use alternate config file for <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5)</dd> 
<dt><b>-G<b>,</b><b> --groupbase</b></b></dt> 
<dd>do not display group source prefix (always <i>@groupname</i>)</dd> 
<dt><b>-S</b><i> SEPARATOR,<b></b></i><b><b> --separator</b><b>=</b></b><i><b>SEPARATOR</b></i></dt> 
<dd>node / line content separator string (default: <i>:</i>)</dd> 
<dt><b>-F<i>,</i><b> --fast</b></b></dt> 
<dd>faster but memory hungry mode (preload all messages per node)</dd> 
<dt><b>-T<b>,</b><b> --tree</b></b></dt> 
<dd>message tree trace mode; switch to enable <b>ClusterShell.MsgTree</b> trace mode, all keys/nodes being kept for each message element of the tree, thus allowing special output display</dd> 
<dt><b>--interpret-keys<b>=</b></b><i><b>INTERPRET_KEYS</b></i></dt> 
<dd>whether to interpret keys (the field before the separator on each input line) as node sets. <i>INTERPRET_KEYS</i> is <b>never</b>, <b>always</b> or <b>auto</b> (the default). With <b>never</b>, each key is kept as a plain string; with <b>always</b>, every key must be a valid node set; with <b>auto</b>, keys are interpreted as node sets, but if any key cannot be parsed, <b>clubak</b> silently switches to treating all keys as plain strings.</dd> 
<dt><b>--color<b>=</b></b><i><b>WHENCOLOR</b></i></dt> 
<dd><b>clubak</b> can use NO_COLOR, CLICOLOR and CLICOLOR_FORCE environment variables. <b>--color</b> command line option always takes precedence over environment variables. NO_COLOR takes precedence over CLICOLOR_FORCE which takes precedence over CLICOLOR. <b>--color</b> tells whether to use ANSI colors to surround node or nodeset prefix/header with escape sequences to display them in color on the terminal. <i>WHENCOLOR</i> is <b>never</b>, <b>always</b> or <b>auto</b> (which uses color if standard output refers to a terminal). Color is set to [34m (blue foreground text) and cannot be modified.</dd> 
<dt><b>--diff</b></dt> 
<dd>show diff between gathered outputs</dd>
</dl><h2>EXIT STATUS</h2>
<p>An exit status of zero indicates success of the <b>clubak</b> command.</p> <h2>EXAMPLES</h2> <dl> 
<dt>1.</dt> 
<dd><b>clubak</b> can be used to gather some recorded <b><a href="/docs/linux/man/1-clush/">clush</a></b>(1) results:</dd>
</dl><dl> 
<dt><b>Record <b><a href="/docs/linux/man/1-clush/">clush</a></b>(1) results in a file:</b></dt> 
<dd> <pre># clush -w node[1-7] uname -r &gt;/tmp/clush_output
# clush -w node[32-159] uname -r &gt;&gt;/tmp/clush_output</pre>  </dd> 
<dt><b>Display file gathered results (in line-mode):</b></dt> 
<dd> <pre># clubak -bL &lt;/tmp/clush_output</pre>  </dd>
</dl><dl> 
<dt>2.</dt> 
<dd>Another example, iterate over <i>node*</i> text files in current directory and gather characters count for all of them:</dd>
</dl> <pre># find -name &quot;node*&quot; -exec wc -c {} ; | awk '{ gsub(&quot;./&quot;,&quot;&quot;,$2); print $2&quot;: &quot;$1 }' | clubak -bL
node[1,3]: 7
node2: 9</pre>

<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cluset/">cluset</a></b>(1), <b><a href="/docs/linux/man/1-clush/">clush</a></b>(1), <b><a href="/docs/linux/man/1-nodeset/">nodeset</a></b>(1), <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5).</p>
<p><i>https://clustershell.readthedocs.io/</i></p> <h2>BUG REPORTS</h2> <dl> 
<dt><b>Use the following URL to submit a bug report or feedback:</b></dt> 
<dd><i>https://github.com/clustershell/clustershell/issues</i></dd>
</dl><h2>AUTHOR</h2>
<p>Stephane Thiell</p> <h2>COPYRIGHT</h2>
<p>GNU Lesser General Public License version 2.1 or later (LGPLv2.1+)</p>
