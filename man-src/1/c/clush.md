---

title: "clush(1)"
name: "clush"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clush/"
description: "clush – execute shell commands on a cluster"
---

<p>clush – execute shell commands on a cluster</p> <h2>SYNOPSIS</h2>
<p>clush -a | -g group | -w nodes [OPTIONS]</p><p>clush -a | -g group | -w nodes [OPTIONS] command</p><p>clush -a | -g group | -w nodes [OPTIONS] --copy file | dir [ file | dir ...] [ --dest path ]</p><p>clush -a | -g group | -w nodes [OPTIONS] --rcopy file | dir [ file | dir ...] [ --dest path ]</p><h2>DESCRIPTION</h2>
<p><b>clush</b> is a program for executing commands in parallel on a cluster and for gathering their results. <b>clush</b> executes commands interactively or can be used within shell scripts and other applications. It is a partial front-end to the ClusterShell library that ensures a light, unified and robust parallel command execution framework. Thus, it allows traditional shell scripts to benefit from some of the library features. <b>clush</b> currently makes use of the Ssh worker of ClusterShell, by default, that only requires <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) (OpenSSH SSH client).</p> <h2>INVOCATION</h2>
<p><b>clush</b> can be started non-interactively to run a shell <i>command</i>, or can be invoked as an interactive shell. To start a <b>clush</b> interactive session, invoke the <b>clush</b> command without providing <i>command</i>.</p> <dl> 
<dt><b>Non-interactive mode</b></dt> 
<dd>When <b>clush</b> is started non-interactively, the <i>command</i> is executed on the specified remote hosts in parallel. If option <b>-b</b> or <b>--dshbak</b> is specified, <b>clush</b> waits for command completion and then displays gathered output results. <p>The <b>-w</b> option allows you to specify remote hosts by using ClusterShell NodeSet syntax, including the node groups <b>@group</b> special syntax and the <b>Extended Patterns</b> syntax to benefit from NodeSet basic arithmetic (like <b>@Agroup\&amp;@Bgroup</b>). See EXTENDED PATTERNS in <b><a href="/docs/linux/man/1-nodeset/">nodeset</a></b>(1) and also <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) for more information.</p> <p>Unless the option <b>--nostdin</b> (or <b>-n</b>) is specified, <b>clush</b> detects when its standard input is connected to a terminal (as determined by <b><a href="/docs/linux/man/3-isatty/">isatty</a></b>(3)). If actually connected to a terminal, <b>clush</b> listens to standard input when commands are running, waiting for an <i>Enter</i> key press. Doing so will display the status of current nodes. If standard input is not connected to a terminal, and unless the option <b>--nostdin</b> is specified, <b>clush</b> binds the standard input of the remote commands to its own standard input, allowing scripting methods like:</p> </dd>
</dl> <pre># echo foo | clush -w node[40-42] -b cat
---------------
node[40-42]
---------------
foo</pre>

<p>Please see some other great examples in the EXAMPLES section below.</p>
<dl> 
<dt><b>Interactive session</b></dt> 
<dd>If a <i>command</i> is not specified, and its standard input is connected to a terminal, <b>clush</b> runs interactively. In this mode, <b>clush</b> uses the GNU <b>readline</b> library to read command lines. Readline provides commands for searching through the command history for lines containing a specified string. For instance, type Control-R to search in the history for the next entry matching the search string typed so far. <b>clush</b> also recognizes special single-character prefixes that allow the user to see and modify the current nodeset (the nodes where the commands are executed).</dd>
</dl> <dl> 
<dt><b>Single-character interactive commands are:</b></dt> 

</dl> <dl> 
<dt><b>clush&gt; ?</b></dt> 
<dd>show current nodeset</dd> 
<dt><b>clush&gt; @&lt;NODESET&gt;</b></dt> 
<dd>set current nodeset</dd> 
<dt><b>clush&gt; +&lt;NODESET&gt;</b></dt> 
<dd>add nodes to current nodeset</dd> 
<dt><b>clush&gt; -&lt;NODESET&gt;</b></dt> 
<dd>remove nodes from current nodeset</dd> 
<dt><b>clush&gt; !COMMAND</b></dt> 
<dd>execute COMMAND on the local system</dd> 
<dt><b>clush&gt; =</b></dt> 
<dd>toggle the output format (gathered or standard mode)</dd>
</dl>
<p>To leave an interactive session, type <b>quit</b> or Control-D.</p>
<dl> 
<dt><b>Local execution ( <b>--worker=exec</b> or <b>-R exec</b> )</b></dt> 
<dd>Instead of running provided command on remote nodes, <b>clush</b> can use the dedicated <i>exec</i> worker to launch the command <i>locally</i>, for each node. Some parameters could be used in the command line to make a different command for each node. <b>%h</b> or <b>%host</b> will be replaced by node name and <b>%n</b> or <b>%rank</b> by the remote rank [0-N] (to get a literal % use %%). <b>%hosts</b> will be replaced by the full target nodeset, in which case the command is executed only once.</dd> 
<dt><b>File copying mode ( <b>--copy</b> )</b></dt> 
<dd>When <b>clush</b> is started with the <b>-c</b> or <b>--copy</b> option, it will attempt to copy specified <i>files</i> and/or <i>directories</i> to the provided cluster nodes. The <b>--dest</b> option can be used to specify a single path where all the file(s) should be copied to on the target nodes. In the absence of <b>--dest</b>, <b>clush</b> will attempt to copy each file or directory found in the command line to their same location on the target nodes.</dd> 
<dt><b>Reverse file copying mode ( <b>--rcopy</b> )</b></dt> 
<dd>When <b>clush</b> is started with the <b>--rcopy</b> option, it will attempt to retrieve specified <i>file</i> and/or <i>dir</i> from provided cluster nodes. If the <b>--dest</b> option is specified, it must be a directory path where the files will be stored with their hostname appended. If the destination path is not specified, it will take each <i>file</i> or <i>directory</i>'s parent directory as the local destination.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show <b>clush</b> version number and exit</dd> 
<dt><b>-s</b><i> GROUPSOURCE,<b></b></i><b><b> --groupsource</b><b>=</b></b><i><b>GROUPSOURCE</b></i></dt> 
<dd>optional <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) group source to use</dd> 
<dt><b>-n<b>,</b><b> --nostdin</b></b></dt> 
<dd>do not watch for possible input from stdin; this should be used when <b>clush</b> is run in the background (or in scripts).</dd> 
<dt><b>--groupsconf<b>=</b></b><i><b>FILE</b></i></dt> 
<dd>use alternate config file for <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5)</dd> 
<dt><b>--conf<b>=</b></b><i><b>FILE</b></i></dt> 
<dd>use alternate config file for <b><a href="/docs/linux/man/5-clush-conf/">clush.conf</a></b>(5)</dd> 
<dt><b>-O</b><i> &lt;KEY=VALUE&gt;,<b></b></i><b><b> --option</b><b>=</b></b><i><b>&lt;KEY=VALUE&gt;</b></i></dt> 
<dd>override any key=value <b><a href="/docs/linux/man/5-clush-conf/">clush.conf</a></b>(5) options (repeat as needed)</dd>
</dl><dl> 
<dt><b>Selecting target nodes:</b></dt> 

</dl> <dl> 
<dt><b>-w</b><i> NODES</i></dt> 
<dd>nodes where to run the command</dd> 
<dt><b>-x</b><i> NODES</i></dt> 
<dd>exclude nodes from the node list</dd> 
<dt><b>-a<b>,</b><b> --all</b></b></dt> 
<dd>run command on all nodes</dd> 
<dt><b>-g</b><i> GROUP,<b></b></i><b><b> --group</b><b>=</b></b><i><b>GROUP</b></i></dt> 
<dd>run command on a group of nodes</dd> 
<dt><b>-X</b><i> GROUP</i></dt> 
<dd>exclude nodes from this group</dd> 
<dt><b>--hostfile<b>=</b></b><i><b>FILE</b>,<b></b></i><b><b> --machinefile</b><b>=</b></b><i><b>FILE</b></i></dt> 
<dd>path to a file containing a list of single hosts, node sets or node groups, separated by spaces and lines (may be specified multiple times, one per file)</dd> 
<dt><b>--topology<b>=</b></b><i><b>FILE</b></i></dt> 
<dd>topology configuration file to use for tree mode</dd> 
<dt><b>--pick<b>=</b></b><i><b>N</b></i></dt> 
<dd>pick N node(s) at random in nodeset</dd>
</dl>
<dl> 
<dt><b>Output behavior:</b></dt> 

</dl> <dl> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>be quiet, print essential output only</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>be verbose, print informative messages</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>output more messages for debugging purpose</dd> 
<dt><b>-G<b>,</b><b> --groupbase</b></b></dt> 
<dd>do not display group source prefix (always <b>@groupname</b>)</dd> 
<dt><b>-L</b></dt> 
<dd>disable header block and order output by nodes; if -b/-B is not specified, <b>clush</b> will wait for all commands to finish and then display aggregated output of commands with same return codes, ordered by node name; alternatively, when used in conjunction with -b/-B (e.g. -bL), <b>clush</b> will enable a &quot;live gathering&quot; of results by line, so that the next line is displayed as soon as possible (e.g. when all nodes have sent the line)</dd> 
<dt><b>-N</b></dt> 
<dd>disable labeling of command output</dd> 
<dt><b>-P<b>,</b><b> --progress</b></b></dt> 
<dd>show progress during command execution; if writing is performed to standard input, the live progress indicator will display the global bandwidth of data written to the target nodes</dd> 
<dt><b>-b<b>,</b><b> --dshbak</b></b></dt> 
<dd>display gathered results in a dshbak-like way (note: it will only try to aggregate the output of commands with same return codes)</dd> 
<dt><b>-B</b></dt> 
<dd>like -b but including standard error</dd> 
<dt><b>-r<b>,</b><b> --regroup</b></b></dt> 
<dd>fold nodeset using node groups</dd> 
<dt><b>--axis<b>=</b></b><i><b>RANGESET</b></i></dt> 
<dd>for nD nodesets, fold the displayed nodeset (e.g. in gathered output headers) along provided axis only. Axes are indexed from 1 to n and can be specified here either using the rangeset syntax, e.g. '1', '1-2', '1,3', or by a single negative number meaning that the index is counted from the end. Because some nodesets may have several different dimensions, axis indices are silently truncated to fall in the allowed range. This is the per-invocation equivalent of the <b>fold_axis</b> library default.</dd> 
<dt><b>-S<b>,</b><b> --maxrc</b></b></dt> 
<dd>return the largest of command return codes</dd> 
<dt><b>--color<b>=</b></b><i><b>WHENCOLOR</b></i></dt> 
<dd><b>clush</b> can use NO_COLOR, CLICOLOR and CLICOLOR_FORCE environment variables. NO_COLOR takes precedence over CLICOLOR_FORCE which takes precedence over CLICOLOR. When <b>--color</b> option is used these environment variables are not taken into account. <b>--color</b> tells whether to use ANSI colors to surround node or nodeset prefix/header with escape sequences to display them in color on the terminal. <i>WHENCOLOR</i> is <b>never</b>, <b>always</b> or <b>auto</b> (which uses color if standard output/error refer to a terminal). Colors are set to [34m (blue foreground text) for stdout and [31m (red foreground text) for stderr, and cannot be modified.</dd> 
<dt><b>--diff</b></dt> 
<dd>show diff between common outputs (find the best reference output by focusing on largest nodeset and also smaller command return code)</dd> 
<dt><b>--outdir<b>=</b></b><i><b>OUTDIR</b></i></dt> 
<dd>output directory for stdout files (OPTIONAL)</dd> 
<dt><b>--errdir<b>=</b></b><i><b>ERRDIR</b></i></dt> 
<dd>output directory for stderr files (OPTIONAL)</dd>
</dl>
<dl> 
<dt><b>File copying:</b></dt> 

</dl> <dl> 
<dt><b>-c<b>,</b><b> --copy</b></b></dt> 
<dd>copy local file or directory to remote nodes</dd> 
<dt><b>--rcopy</b></dt> 
<dd>copy file or directory from remote nodes</dd> 
<dt><b>--dest<b>=</b></b><i><b>DEST_PATH</b></i></dt> 
<dd>destination file or directory on the nodes (optional: use the first source directory path when not specified)</dd> 
<dt><b>-p</b></dt> 
<dd>preserve modification times and modes</dd>
</dl>
<dl> 
<dt><b>Connection options:</b></dt> 

</dl> <dl> 
<dt><b>-f</b><i> FANOUT,<b></b></i><b><b> --fanout</b><b>=</b></b><i><b>FANOUT</b></i></dt> 
<dd>do not execute more than FANOUT commands at the same time, useful to limit resource usage. In tree mode, the same <i>fanout</i> value is used on the head node and on each gateway (the <i>fanout</i> value is propagated). That is, if the <i>fanout</i> is <b>16</b>, each gateway will initiate up to <b>16</b> connections to their target nodes at the same time. Default <i>fanout</i> value is defined in <b><a href="/docs/linux/man/5-clush-conf/">clush.conf</a></b>(5).</dd> 
<dt><b>-l</b><i> USER,<b></b></i><b><b> --user</b><b>=</b></b><i><b>USER</b></i></dt> 
<dd>execute remote command as user</dd> 
<dt><b>-o</b><i> OPTIONS,<b></b></i><b><b> --options</b><b>=</b></b><i><b>OPTIONS</b></i></dt> 
<dd>can be used to give ssh options, e.g. <b>-o &quot;-p 2022 -i ~/.ssh/myidrsa&quot;</b>; these options are added first to ssh and override default ones</dd> 
<dt><b>-t</b><i> CONNECT_TIMEOUT,<b></b></i><b><b> --connect_timeout</b><b>=</b></b><i><b>CONNECT_TIMEOUT</b></i></dt> 
<dd>limit time to connect to a node</dd> 
<dt><b>-u</b><i> COMMAND_TIMEOUT,<b></b></i><b><b> --command_timeout</b><b>=</b></b><i><b>COMMAND_TIMEOUT</b></i></dt> 
<dd>limit time for command to run on the node</dd> 
<dt><b>-m</b><i> MODE,<b></b></i><b><b> --mode</b><b>=</b></b><i><b>MODE</b></i></dt> 
<dd>run mode; define MODEs in <b>&lt;confdir&gt;/*.conf</b></dd> 
<dt><b>-R</b><i> WORKER,<b></b></i><b><b> --worker</b><b>=</b></b><i><b>WORKER</b></i></dt> 
<dd>worker name to use for connection (<b>exec</b>, <b>ssh</b>, <b>rsh</b>, <b>pdsh</b>, or the name of a Python worker module), default is <b>ssh</b></dd> 
<dt><b>--remote<b>=</b></b><i><b>REMOTE</b></i></dt> 
<dd>whether to enable remote execution: in tree mode, 'yes' forces connections to the leaf nodes for execution, 'no' establishes connections up to the leaf parent nodes for execution (default is 'yes')</dd>
</dl>
<p>For a short explanation of these options, see <b>-h, --help</b>.</p> <h2>EXIT STATUS</h2>
<p>By default, an exit status of zero indicates success of the <b>clush</b> command but gives no information about the remote commands exit status. However, when the <b>-S</b> option is specified, the exit status of <b>clush</b> is the largest value of the remote commands return codes.</p>
<p>For failed remote commands whose exit status is non-zero, and unless the combination of options <b>-qS</b> is specified, <b>clush</b> displays messages similar to:</p> <dl> 
<dt><b>clush: node[40-42]: exited with exit code 1</b></dt> 

</dl><h2>EXAMPLES</h2> <h3>Remote parallel execution</h3> <dl> 
<dt><b># clush -w node[3-5,62] uname -r</b></dt> 
<dd>Run command <i>uname -r</i> in parallel on nodes: node3, node4, node5 and node62</dd>
</dl><h3>Local parallel execution</h3> <dl> 
<dt><b># clush -w node[1-3] --worker=exec ping -c1 %host</b></dt> 
<dd>Run locally, in parallel, a ping command for nodes: node1, node2 and node3. You may also use <b>-R exec</b> as the shorter and pdsh compatible option.</dd>
</dl><h3>Display features</h3> <dl> 
<dt><b># clush -w node[3-5,62] -b uname -r</b></dt> 
<dd>Run command <i>uname -r</i> on nodes[3-5,62] and display gathered output results (integrated <b>dshbak</b>-like).</dd> 
<dt><b># clush -w node[3-5,62] -bL uname -r</b></dt> 
<dd>Line mode: run command <i>uname -r</i> on nodes[3-5,62] and display gathered output results without default header block.</dd> 
<dt><b># ssh node32 find /etc/yum.repos.d -type f | clush -w node[40-42] -b xargs ls -l</b></dt> 
<dd>Search some files on node32 in /etc/yum.repos.d and use clush to list the matching ones on node[40-42], and use <b>-b</b> to display gathered results.</dd> 
<dt><b># clush -w node[3-5,62] --diff dmidecode -s bios-version</b></dt> 
<dd>Run this Linux command to get BIOS version on nodes[3-5,62] and show version differences (if any).</dd> 
<dt><b># clush -w dc[1-2]n[1-2] --axis=1 -b uname -r</b></dt> 
<dd>Gather output and fold the displayed nodeset header along axis 1 only, e.g. show <b>dc[1-2]n1,dc[1-2]n2</b> rather than <b>dc[1-2]n[1-2]</b> in the header block. See also <b>fold_axis</b> in the Library Defaults configuration to change it permanently.</dd>
</dl><h3>All nodes</h3> <dl> 
<dt><b># clush -a uname -r</b></dt> 
<dd>Run command <i>uname -r</i> on all cluster nodes, see <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) to set up all cluster nodes (<i>all:</i> field).</dd> 
<dt><b># clush -a -x node[5,7] uname -r</b></dt> 
<dd>Run command <i>uname -r</i> on all cluster nodes except on nodes node5 and node7.</dd> 
<dt><b># clush -a --diff cat /some/file</b></dt> 
<dd>Run command <i>cat /some/file</i> on all cluster nodes and show differences (if any), line by line, between common outputs.</dd>
</dl><h3>Node groups</h3> <dl> 
<dt><b># clush -w @oss modprobe lustre</b></dt> 
<dd>Run command <i>modprobe lustre</i> on nodes from node group named <i>oss</i>, see <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) to setup node groups (<i>map:</i> field).</dd> 
<dt><b># clush -g oss modprobe lustre</b></dt> 
<dd>Same as previous example but using <b>-g</b> to avoid <i>@</i> group prefix.</dd> 
<dt><b># clush -w @mds,@oss modprobe lustre</b></dt> 
<dd>You may specify several node groups by separating them with commas (please see EXTENDED PATTERNS in <b><a href="/docs/linux/man/1-nodeset/">nodeset</a></b>(1) and also <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) for more information).</dd>
</dl><h3>Copy files</h3> <dl> 
<dt><b># clush -w node[3-5,62] --copy /etc/motd</b></dt> 
<dd>Copy local file <i>/etc/motd</i> to remote nodes node[3-5,62].</dd> 
<dt><b># clush -w node[3-5,62] --copy /etc/motd --dest /tmp/motd2</b></dt> 
<dd>Copy local file <i>/etc/motd</i> to remote nodes node[3-5,62] at path <i>/tmp/motd2</i>.</dd> 
<dt><b># clush -w node[3-5,62] -c /usr/share/doc/clustershell</b></dt> 
<dd>Recursively copy local directory <i>/usr/share/doc/clustershell</i> to the same path on remote nodes node[3-5,62].</dd> 
<dt><b># clush -w node[3-5,62] --rcopy /etc/motd --dest /tmp</b></dt> 
<dd>Copy <i>/etc/motd</i> from remote nodes node[3-5,62] to local <i>/tmp</i> directory, each file having their remote hostname appended, e.g. <i>/tmp/motd.node3</i>.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><i>$CLUSTERSHELL_CFGDIR/clush.conf</i></b></dt> 
<dd>Global clush configuration file. If $CLUSTERSHELL_CFGDIR is not defined, <i>/etc/clustershell/clush.conf</i> is used instead.</dd> 
<dt><b><i>$XDG_CONFIG_HOME/clustershell/clush.conf</i></b></dt> 
<dd>User configuration file for clush. If $XDG_CONFIG_HOME is not defined, <i>$HOME/.config/clustershell/clush.conf</i> is used instead.</dd> 
<dt><b><i>{sys.prefix}/etc/clustershell/clush.conf</i></b></dt> 
<dd>Configuration file when ClusterShell is installed in a Python virtual environment.</dd> 
<dt><b><i>$HOME/.local/etc/clustershell/clush.conf</i></b></dt> 
<dd>Local user configuration file for clush (default installation for pip --user)</dd> 
<dt><b><i>~/.clush.conf</i></b></dt> 
<dd>Deprecated per-user clush configuration file (no longer read since version 1.9).</dd> 
<dt><b><i>~/.clush_history</i></b></dt> 
<dd>File in which interactive <b>clush</b> command history is saved.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-clubak/">clubak</a></b>(1), <b><a href="/docs/linux/man/1-cluset/">cluset</a></b>(1), <b><a href="/docs/linux/man/1-nodeset/">nodeset</a></b>(1), <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3), <b><a href="/docs/linux/man/5-clush-conf/">clush.conf</a></b>(5), <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5).</p>
<p><i>https://clustershell.readthedocs.io/</i></p> <h2>BUG REPORTS</h2> <dl> 
<dt><b>Use the following URL to submit a bug report or feedback:</b></dt> 
<dd><i>https://github.com/clustershell/clustershell/issues</i></dd>
</dl><h2>AUTHOR</h2>
<p>Stephane Thiell</p> <h2>COPYRIGHT</h2>
<p>GNU Lesser General Public License version 2.1 or later (LGPLv2.1+)</p>
