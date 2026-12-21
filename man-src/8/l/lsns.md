---
title: "lsns(8)"
name: "lsns"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsns/"
description: "lsns – list namespaces"
---

<p>lsns – list namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>lsns [options] [namespace ID]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsns</b> lists information about all the currently accessible namespaces or about the given <i>namespace</i>. The <i>namespace</i> identifier is an inode number.</p>
<p>The default output is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected output mode (<b>--tree</b> or <b>--list</b>) and columns by using the <b>--output</b> option together with a columns list in environments where a stable output is required.</p>
<p>The <b>NSFS</b> column, printed when <b>net</b> is specified for the <b>--type</b> option, is special; it uses multi-line cells. Use the option <b>--nowrap</b> to switch to &quot;,&quot;-separated single-line representation.</p>
<p>Note that <b>lsns</b> reads information directly from the <i>/proc</i> filesystem and for non-root users it may return incomplete information. The current <i>/proc</i> filesystem may be unshared and affected by a PID namespace (see <b>unshare --mount-proc</b> for more details). <b>lsns</b> is not able to see persistent namespaces without processes where the namespace instance is held by a bind mount to /proc/<i>pid</i>/ns/<i>type</i>.</p> <h2>OPTIONS</h2>
<p><b>-H</b>, <b>--list-columns</b></p>
<p>List the columns that can be specified with the <b>--output</b> option. Can be used with <b>--json</b> or <b>--raw</b> to get the list in a machine-readable format.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>Use list output format.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns.</p><p>The default list of columns may be extended if <i>list</i> is specified in the format <b>+</b><i>list</i> (e.g., <b>lsns -o +PATH</b>).</p> <p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-P</b>, <b>--persistent</b></p>
<p>Display only the namespaces without processes (aka persistent namespaces), created by bind mounting /proc/pid/ns/type files to a filesystem path.</p>
<p><b>-p</b>, <b>--task</b> <i>PID</i></p>
<p>Display only the namespaces held by the process with this <i>PID</i>.</p>
<p><b>-Q</b>, <b>--filter</b> <i>expr</i></p>
<p>Print only the namespaces that meet the conditions specified by the expr.</p><p>This feature is EXPERIMENTAL. See also <b>scols-filter</b>(5). For example exclude root as username, but print every namespaces more than one process belongs to:</p>  <pre>lsns --filter 'USER != &quot;root&quot; and NPROCS &gt; 1'</pre>

<p><b>-r</b>, <b>--raw</b></p>
<p>Use the raw output format.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Display the specified <i>type</i> of namespaces only. The supported types are <b>mnt</b>, <b>net</b>, <b>ipc</b>, <b>user</b>, <b>pid</b>, <b>uts</b>, <b>cgroup</b> and <b>time</b>. This option may be given more than once.</p>
<p><b>-u</b>, <b>--notruncate</b></p>
<p>Do not truncate text in columns.</p>
<p><b>-W</b>, <b>--nowrap</b></p>
<p>Do not use multi-line text in columns.</p>
<p><b>-T</b>, <b>--tree</b>[<b>=</b><i>rel</i>]</p>
<p>Use tree-like output format. If <b>process</b> is given as <i>rel</i>, print process tree(s) in each name space. This is default when <b>--tree</b> is not specified. If <b>parent</b> is given, print tree(s) constructed by the parent/child relationship. If <b>owner</b> is given, print tree(s) constructed by the owner/owned relationship. <b>owner</b> is used as default when <i>rel</i> is omitted.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>The <b>lsns</b> utility exits with one of the following values:</p>
<p><b>0</b></p>
<p>Success.</p>
<p><b>1</b></p>
<p>General error.</p>
<p><b>2</b></p>
<p>An ioctl was unknown to the kernel.</p> <h2>ENVIRONMENT</h2>
<p><b>LSNS_DEBUG</b>=all</p>
<p>enables <b>lsns</b> debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nsenter/">nsenter</a></b>(1), <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), <b><a href="/docs/linux/man/2-ioctl_ns/">ioctl_ns</a></b>(2), <b><a href="/docs/linux/man/8-ip-netns/">ip-netns</a></b>(8), <b>scols-filter</b>(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lsns</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
