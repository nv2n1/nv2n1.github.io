---

title: "lxc-info(1)"
name: "lxc-info"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-info/"
description: "lxc-info – query information about a container"
---

<p>lxc-info – query information about a container</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-info
{-n name} [-c KEY] [-s] [-p] [-i] [-S] [-H]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-info</b> queries and shows information about a container.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config </b><i>KEY</i></dt> 
<dd>Print a configuration key from the container. This option may be given multiple times to print out multiple key = value pairs.</dd> 
<dt><b>-s, --state</b></dt> 
<dd>Just print the container's state.</dd> 
<dt><b>-p, --pid</b></dt> 
<dd>Just print the container's pid.</dd> 
<dt><b>-i, --ips</b></dt> 
<dd>Just print the container's IP addresses.</dd> 
<dt><b>-S, --stats</b></dt> 
<dd>Just print the container's statistics. Note that for performance reasons the kernel does not account kernel memory use unless a kernel memory limit is set. If a limit is not set, <b>lxc-info</b> will display kernel memory use as 0. A limit can be set by specifying  <pre>            lxc.cgroup.memory.kmem.limit_in_bytes = <i>number</i>
            </pre> <p>in your container configuration file, see <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5).</p> </dd> 
<dt><b>-H, --no-humanize</b></dt> 
<dd>Print the container's statistics in raw, non-humanized form. The default is to print statistics in humanized form.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to most of lxc commands.</p>
<dl> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print a longer usage message than normal.</dd> 
<dt><b>--usage</b></dt> 
<dd>Give the usage message</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>mute on</dd> 
<dt><b>-P, --lxcpath=</b><i>PATH</i></dt> 
<dd>Use an alternate container path. The default is /var/lib/lxc.</dd> 
<dt><b>-o, --logfile=</b><i>FILE</i></dt> 
<dd>Output to an alternate log <i>FILE</i>. The default is no log.</dd> 
<dt><b>-l, --logpriority=</b><i>LEVEL</i></dt> 
<dd>Set log priority to <i>LEVEL</i>. The default log priority is ERROR. Possible values are : FATAL, ALERT, CRIT, WARN, ERROR, NOTICE, INFO, DEBUG, TRACE. <p>Note that this option is setting the priority of the events log in the alternate log file. It do not have effect on the ERROR events log on stderr.</p> </dd> 
<dt><b>-n, --name=</b><i>NAME</i></dt> 
<dd>Use container identifier <i>NAME</i>. The container identifier format is an alphanumeric string.</dd> 
<dt><b>--rcfile=</b><i>FILE</i></dt> 
<dd>Specify the configuration file to configure the virtualization and isolation functionalities for the container. <p>This configuration file if present will be used even if there is already a configuration file present in the previously created container (via lxc-create).</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>lxc-info -n foo</dt> 
<dd>Show information for foo.</dd> 
<dt>lxc-info -n 'ubuntu.*'</dt> 
<dd>Show information for all containers whose name starts with ubuntu.</dd> 
<dt>lxc-info -n foo -c lxc.net.0.veth.pair</dt> 
<dd>prints the veth pair name of foo.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
