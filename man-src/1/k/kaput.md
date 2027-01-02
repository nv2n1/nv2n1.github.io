---
title: "kaput(1)"
name: "kaput"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kaput/"
description: "kanif – a TakTuk wrapper for cluster management"
---

<p>kanif – a TakTuk wrapper for cluster management</p> <h2>SYNOPSIS</h2>
<pre><code>kash|kaget|kaput [-aFHhimqsV] [-f conf-file] [-l login] [-M machines-list] [-n|-w nodes] [-o options] [-p level] [-r command] [-T options] [-t timeout] [-u timeout] [-x nodes] [machines specifications] [command body]</code></pre><h2>DESCRIPTION</h2>
<p><b>kanif</b> is a tool for cluster management and administration. It combines main features of well known cluster management tools such as c3, pdsh and dsh and mimics their syntax. For the effective cluster management it relies on <b>TakTuk</b>, a tool for large scale remote execution deployment.</p>
<p>For simple parallel tasks that have to be executed on regular machines such as clusters, <b>TakTuk</b> syntax is too complicated. The goal of <b>kanif</b> is to provide an easier and familiar syntax to cluster administrators while still taking advantage of <b>TakTuk</b> characteristics and features (adaptivity, scalability, portability, autopropagation and information redirection).</p>
<p>To work, <b>kanif</b> needs to find the &quot;taktuk&quot; command (version 3.3 and above) in the user path. The other requirements are the same as <b>TakTuk</b>: it requires, on all the nodes of the cluster, a working Perl interpreter (version 5.8 and above) and a command to log without password (such as &quot;ssh&quot; with proper rsa keys installed).</p>
<p><b>kanif</b> provides three simple commands for clusters administration and management:</p>
<dl> 
<dt><b>kash</b>: runs the same command on multiple nodes</dt> 
 
<dt><b>kaput</b>: broadcasts the copy of files or directories to several nodes</dt> 
 
<dt><b>kaget</b>: gathers several remote files or directories</dt> 

</dl>
<p><b>kanif</b> combines the advantages of several cluster management tools. Its main features can be summarized as follows:</p>
<ul> <li>C3-style configuration file for static clusters setups</li> <li>pdsh-like options such as nodes ranges and timeouts</li> <li>dshbak-like gathering, sorting and merging of output</li>
</ul>
<p>As with &quot;pdsh&quot;, <b>kanif</b> deployment can be monitored and controlled by signals. When <b>kanif</b> receives a SIGINT (usually sent by typing Ctrl-C), it displays a brief summary of its deployment state and commands execution progress. After this first SIGINT, if <b>kanif</b> receives a second signal within one second:</p>
<ul> <li>it terminates its execution (cancelling any ongoing task) if this is a SIGINT</li> <li>it cancels any ongoing connections and start executions on the already deployed nodes if this is a SIGTSTP (usually sent by typing Ctrl-Z)</li>
</ul>
<p>At the end of executions, <b>kanif</b> also reports a quick summary of failures: connections and commands execution.</p> <h2>OPTIONS</h2>
<p>To help administrators in their task, <b>kanif</b> options syntax is as close as possible to C3/pdsh/dsh well known tools.</p>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--all</b></dt> 
<dd>Deploys on all nodes of all configured clusters.</dd> 
<dt><b>-f</b> conf-file</dt> 
 
<dt><b>--file</b> conf-file</dt> 
<dd>Uses &quot;conf-file&quot; as configuration file instead of default. Several possibilities are examined for default configuration file, in order: &quot;$HOME/.kanif.conf&quot;, &quot;/etc/kanif.conf&quot;, &quot;/etc/c3.conf&quot;.</dd> 
<dt><b>-F</b></dt> 
 
<dt><b>--flat-deployment</b></dt> 
<dd>Deploys all remote execution from the root node (which executes kanif). Useful when remote nodes cannot log on each other.</dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--head</b></dt> 
<dd>Deploys only on clusters &quot;head&quot; node (using local interface) for all specified clusters.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Prints a short help text and exits.</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--interactive</b></dt> 
<dd>Asks confirmation before any action. An action is either the execution of one command on all the hosts (default) or the execution of one command on one host (sequential mode, see <b>-s</b> switch).</dd> 
<dt><b>-l</b> login</dt> 
 
<dt><b>--login</b> login</dt> 
<dd>Uses the given &quot;login&quot; to connect to remote hosts.</dd> 
<dt><b>-M</b> machines-list</dt> 
 
<dt><b>--list</b> machines-list</dt> 
<dd>Adds to the remote hosts the names contained in the file named &quot;machines-list&quot;. <b>kanif</b> accepts as many <b>-M</b> options as you wish.</dd> 
<dt><b>-m</b></dt> 
 
<dt><b>--monitoring</b></dt> 
<dd>Makes <b>kanif</b> more verbose about whats happening during deployment commands execution.</dd> 
<dt><b>-n</b> nodes</dt> 
 
<dt><b>--nodes</b> nodes</dt> 
<dd>Adds the given &quot;nodes&quot; to the deployment. See section &quot;HOSTNAMES SPECIFICATION&quot; for more information about &quot;nodes&quot; syntax. <b>kanif</b> accepts as many <b>-n</b> options as you wish.</dd> 
<dt><b>-o</b> options</dt> 
 
<dt><b>--remote-opts</b> options</dt> 
<dd>Sets additional options to be passed to the remote shell command.</dd> 
<dt><b>-p</b> level</dt> 
 
<dt><b>--postprocess</b> level</dt> 
<dd>Sets the level of output formatting made in <b>kanif</b>. The general idea is: the higher the level, the more sorted, merged and human readable the output. Default is 4, different levels are:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>No processing at all: raw commands output is printed to stdout and raw commands error is printed to stderr. Connections and executions errors are not reported.</dd> 
<dt>1</dt> 
<dd>Same as 0 except that the name of the host which produced the output is prepended before each line.</dd> 
<dt>2</dt> 
<dd>Same as 1 except that the output is sorted by command (one complete command execution is outputed entirely before another one). Connections and executions errors are summarized at the end to stderr.</dd> 
<dt>3</dt> 
<dd>Same as 2 except that the hostname is printed once, formatted as a title, before its output.</dd> 
<dt>4</dt> 
<dd>Same as 3 except that identical output produced by multiple nodes is printed once with all the hosts summarized in the title.</dd>
</dl> 
<dl> 
<dt><b>-q</b></dt> 
 
<dt><b>--dry-run</b></dt> 
<dd>When this option is given, <b>kanif</b> does nothing and prints its configuration, the remote nodes it would have tried to contact and the <b>TakTuk</b> command that would have been executed.</dd> 
<dt><b>-r</b> command</dt> 
 
<dt><b>--remote-cmd</b> command</dt> 
<dd>Sets the name of the &quot;command&quot; used to contact remote hosts (default is &quot;ssh -o StrictHostKeyChecking=no -o BatchMode=yes&quot;).</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--sequential</b></dt> 
<dd>Each command is executed sequentially on remote hosts (using the order given on the command line as hosts order).</dd> 
<dt><b>-T</b> options</dt> 
 
<dt><b>--taktuk-options</b> options</dt> 
<dd>Allows power users to pass some options to the <b>TakTuk</b> command executed (caution: always include <b>-s</b> which is the default unless you really know what you are doing).</dd> 
<dt><b>-t</b> timeout</dt> 
 
<dt><b>--timeout</b> timeout</dt> 
<dd>Gives a timeout value for connection attempts. At expiration, connection is canceled and deployment on the remote host is aborted.</dd> 
<dt><b>-u</b> timeout</dt> 
 
<dt><b>--upper-limit</b> timeout</dt> 
<dd>Gives a timeout value for commands execution. At expiration the command is killed with a TERM signal.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Prints <b>kanif</b> version and exits.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>-wcoll</b></dt> 
<dd>Synonym to <b>-n</b>.</dd> 
<dt><b>-x</b> nodes</dt> 
 
<dt><b>--exclude</b> nodes</dt> 
<dd>Excludes some nodes from the ones given using <b>-n</b> or <b>-w</b>. Applies to all hosts sets that do not already contain an exclusion part. Does not apply to host given with <b>-M</b> option.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Usually all <b>kanif</b> options can be set by environment variables. The rationale is that boolean options have 0/1 value and environment settings are overridden by command line switches.</p>
<p>The name of an environment variable used by <b>kanif</b> is made of the long option name capitalized with dashes replaced by underscores and &quot;KANIF_&quot; prepended (for instance &quot;KANIF_ALL&quot;, &quot;KANIF_HEAD&quot;, and so on). This rule admits the following exceptions (that have been chosen to mimic C3/dsh behavior):</p>
<dl> 
<dt>KANIF_CONF</dt> 
<dd>Instead of KANIF_FILE for configuration file.</dd> 
<dt>KANIF_USER</dt> 
<dd>Instead of KANIF_LOGIN for login name.</dd>
</dl>
<p>Notice also that the variable KANIF_WCOLL has no meaning to <b>kanif</b>.</p> <h2>HOSTNAMES SPECIFICATION</h2>
<p>Hostnames given to <b>kanif</b> might be simple machine name or complex hosts lists specifications. In its general form, an hostname is made of an host set and an optional exclusion set separated by a slash. Each of those sets is a comma separated list of host templates. Each of these templates is made of constant parts (characters outside brackets) and optional range parts (characters inside brackets). Each range part is a comma separated list of intervals or single values. Each interval is made of two single values separated by a dash. This is true for all hostnames given to <b>kanif</b> (both with <b>-M</b> or <b>-n/-w</b> options).</p>
<p>In other words, the following expressions are valid host specifications: <br/> node1 <br/> node[19] <br/> node[1-3] <br/> node[1-3],otherhost/node2 <br/> node[1-3,5]part[a-b]/node[3-5]parta,node1partb</p>
<p>they respectively expand to: <br/> node1 <br/> node19 <br/> node1 node2 node3 <br/> node1 node3 otherhost <br/> node1parta node2parta node2partb node3partb node5partb</p>
<p>Notice that these list of values are not regular expressions (&quot;node[19]&quot; is &quot;node19&quot; and not &quot;node1, node2, ...., node9&quot;). Intervals are implemented using the perl magical auto increment feature, thus you can use alphanumeric values as interval bounds (see perl documentation, operator ++ for limitations of this auto increment).</p> <h2>MACHINES SPECIFICATIONS</h2>
<p>With <b>kanif</b>, you can specify the remote nodes on which you want to do some stuff using the command line switches (<b>-n</b> and <b>-x</b>, pdsh/dsh style), using machines specifications (C3 style) or both. Thus, this part of the documentation might be ignored if you do not want to use C3 style nodes management.</p>
<p>To use machines specification you must describe your cluster in a configuration file (see <b>-f</b> option and <b>kanif.conf</b>(5)). Machines specifications are nodes intervals taken from clusters defined in this file.</p>
<p>A machine specification is an optional cluster name followed by a colon and an optional range. The default cluster is taken if no cluster name is given. All the nodes of the cluster are taken if no range is given. Notice that if none of <b>-n</b>/<b>-w</b>, <b>-M</b> or machine specification is given on the command line, the remote hosts are assumed to be all the nodes of the default cluster.</p> <h2>COMMAND BODY</h2>
<p>Depending on the name used to invoke it (<b>kash</b>, <b>kaput</b> or <b>kaget</b>), <b>kanif</b> does not perform the same task. Here are its various behavior:</p>
<dl> 
<dt><b>kash</b> [options] [command line]</dt> 
<dd>Executes the last part of the command line on all the remote hosts. If this last part is empty, enters interactive mode in which <b>kanif</b> waits for command (one per line) on stdin. In interactive mode, just send an EOF character (Ctrl-D) to exit kash.</dd> 
<dt><b>kaput</b> [options] src1 [src2 ...] dest</dt> 
<dd>Copies one ore more files or directories to all the remote hosts. The last argument is the path to the destination file or directory on the remote machine. The other arguments are local files or directories to copy. Behavior and limitations are similar to the command <a href="/docs/linux/man/1-cp/">cp</a>(1).</dd> 
<dt><b>kaget</b> [options] src1 [src2 ...] dest</dt> 
<dd>Download one ore more files or directories from all the remote hosts. The last argument is the path to the destination directory on the local machine. The other arguments are path to files or directories on remote hosts. Each source must be present on all the remote hosts. Sources are copied to the destination directory having the originating host appended to their name.</dd>
</dl>
<p>Notice that when using <b>kaget</b> or <b>kaput</b> each file or directory is completely copied before proceeding to the next one.</p> <h2>EXAMPLES</h2>
<p>When a configuration file exists on the system or is given on the command line (see option <b>-f</b>), remote machines can be specified via clusters names. For instance, the simple execution of the command &quot;ls -l&quot; on all the nodes of the cluster named &quot;megacluster&quot; can be written:</p>

<pre>    kash megacluster: ls -l
</pre>
<p>Intervals can also be given. The following command copies the local .cshrc file to the login directory of a subset of the default cluster and another subset of the &quot;megacluster&quot;:</p>

<pre>    kaput :3-6 megacluster:2-5 $HOME/.cshrc .
</pre>
<p>Finally, one can take advantage of the default behavior to gather a file named &quot;results.txt&quot; placed in the &quot;/tmp&quot; directory on all the nodes of the default cluster to the local directory &quot;results&quot;:</p>

<pre>    kaget /tmp/results.txt results
</pre>
<p>When a user does not want to write a configuration file or just wants to deploy on some other nodes, it is possible to give remote hosts on the command line:</p>

<pre>    kash -n localhost,supernode uptime
</pre>
<p>This last command will just execute &quot;uptime&quot; on &quot;localhost&quot; and &quot;supernode&quot;. Giving intervals and exclusion lists is also possible on the command line. The following command copie the file &quot;/tmp/temporary.txt&quot; to the remote &quot;/tmp&quot; directories of node1 and node5:</p>

<pre>    kaput -n node[1-6] -x node[2-4],node6 /tmp/temporary.txt /tmp
</pre>
<p>Finally, without entering into the details of each option, the final command illustrates the <b>-u</b> option. It executes during 5 seconds a &quot;ping&quot; to &quot;gateway&quot; from 5 nodes:</p>

<pre>    kash -n node[1-2],node[4-6] -u 5 ping gateway
</pre> <h2>BUGS</h2>
<p>Missing features:</p>
<ul> <li>indirect clusters not supported (see C3 documentation about such clusters)</li> <li>when there are no machine to deploy and <b>kanif</b> runs in interactive mode, kanif still waits for a command (or eof) before exiting</li>
</ul>
<p>Performance issues:</p>
<dl> 
<dt>•</dt> 
<dd>the algorithm used by <b>kaput</b> is not very efficient for transferring large files. Although the precise limit depends on the machine, it should not scale well above a few hundreds of megabytes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>taktuk</b>(1), <b>kanif.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>The author of <b>kanif</b> and current maintainer of the package is Guillaume Huard. Acknowledgements to Lucas Nussbaum for the idea of the name &quot;kanif&quot;.</p> <h2>COPYRIGHT</h2>
<p><b>kanif</b> is provided under the terms of the GNU General Public License version 2 or later.</p>
