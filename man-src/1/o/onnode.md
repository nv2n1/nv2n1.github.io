---

title: "onnode(1)"
name: "onnode"
section: "1"
letter: "o"
url: "/docs/linux/man/1-onnode/"
description: "onnode – run commands on CTDB cluster nodes"
---

<p>onnode – run commands on CTDB cluster nodes</p> <h2>SYNOPSIS</h2>
<pre><code>onnode [OPTION...] {NODES} {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p>onnode is a utility to run commands on a specific node of a CTDB cluster, or on all nodes.</p>
<p><i>NODES</i> specifies which node(s) to run a command on. See section NODES SPECIFICATION for details.</p>
<p><i>COMMAND</i> can be any shell command. The onnode utility uses ssh or rsh to connect to the remote nodes and run the command.</p> <h2>OPTIONS</h2>
<p>-c</p>
<p>Execute COMMAND in the current working directory on the specified nodes.</p>
<p>-f <i>FILENAME</i></p>
<p>Specify an alternative nodes FILENAME to use instead of the default. See the discussion of /etc/ctdb/nodes in the FILES section for more details.</p>
<p>-i</p>
<p>Keep standard input open, allowing data to be piped to onnode. Normally onnode closes stdin to avoid surprises when scripting. Note that this option is ignored when using <b>-p</b> or if <b>ONNODE_SSH</b> is set to anything other than &quot;ssh&quot;.</p>
<p>-n</p>
<p>Allow nodes to be specified by name rather than node numbers. These nodes don't need to be listed in the nodes file. You can avoid the nodes file entirely by combining this with -f /dev/null.</p>
<p>-p</p>
<p>Run COMMAND in parallel on the specified nodes. The default is to run COMMAND sequentially on each node.</p>
<p>-P</p>
<p>Push files to nodes. Names of files to push are specified rather than the usual command. Quoting is fragile/broken - filenames with whitespace in them are not supported.</p>
<p>-q</p>
<p>Do not print node addresses. Normally, onnode prints informational node addresses if more than one node is specified. This overrides -v.</p>
<p>-v</p>
<p>Print node addresses even if only one node is specified. Normally, onnode prints informational node addresses when more than one node is specified.</p>
<p>-h, --help</p>
<p>Show a short usage guide.</p> <h2>NODES SPECIFICATION</h2>
<p>Nodes can be specified via numeric node numbers (from 0 to N-1) or mnemonics. Multiple nodes are specified using lists of nodes, separated by commas, and ranges of numeric node numbers, separated by dashes. If nodes are specified multiple times then the command will be executed multiple times on those nodes. The order of nodes is significant.</p>
<p>The following mnemonics are available:</p>
<p>all</p>
<p>All nodes.</p>
<p>any</p>
<p>A node where ctdbd is running. This semi-random but there is a bias towards choosing a low numbered node.</p>
<p>ok | healthy</p>
<p>All nodes that are not disconnected, banned, disabled or unhealthy.</p>
<p>con | connected</p>
<p>All nodes that are not disconnected.</p> <h2>EXAMPLES</h2>
<p>The following command would show the process ID of ctdbd on all nodes</p>
 <pre>      onnode all ctdb getpid
    </pre> <p>The following command would show the last 5 lines of log on each node, preceded by the node's hostname</p>
 <pre>      onnode all &quot;hostname; tail -5 /var/log/ctdb/log.ctdb&quot;
    </pre> <p>The following command would restart the ctdb service on all nodes, in parallel.</p>
 <pre>      onnode -p all service ctdb restart
    </pre> <p>The following command would run ./foo in the current working directory, in parallel, on nodes 0, 2, 3 and 4.</p>
 <pre>      onnode -c -p 0,2-4 ./foo
    </pre> <h2>FILES</h2>
<p>/etc/ctdb/nodes</p>
<p>Default file containing a list of each node's IP address or hostname.</p><p>As above, a file specified via the <b>-f</b> is given precedence. If a relative path is specified and no corresponding file exists relative to the current directory then the file is also searched for in the CTDB configuration directory.</p>
<p>Otherwise the default is /etc/ctdb/nodes.</p> <p>/etc/ctdb/onnode.conf</p>
<p>If this file exists it is sourced by onnode. The main purpose is to allow the administrator to set <b>ONNODE_SSH</b> to something other than &quot;ssh&quot;. In this case the -t option is ignored.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Andrew Tridgell, Martin Schwenke</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Andrew Tridgell, Ronnie Sahlberg <br/> Copyright © 2008 Martin Schwenke <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
