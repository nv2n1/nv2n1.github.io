---

title: "lxc-ls(1)"
name: "lxc-ls"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-ls/"
description: "lxc-ls – list the containers existing on the system"
---

<p>lxc-ls – list the containers existing on the system</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-ls
[-1] [--active] [--frozen] [--running] [--stopped] [--defined] [-f] [-F format] [-g groups] [--nesting=NUM] [--filter=regex]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-ls</b> list the containers existing on the system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>Show one entry per line. (default when /dev/stdout isn't a tty)</dd> 
<dt><b>--active</b></dt> 
<dd>List only active containers (same as --frozen --running).</dd> 
<dt><b>--frozen</b></dt> 
<dd>List only frozen containers.</dd> 
<dt><b>--running</b></dt> 
<dd>List only running containers.</dd> 
<dt><b>--stopped</b></dt> 
<dd>List only stopped containers.</dd> 
<dt><b>--defined</b></dt> 
<dd>List only defined containers.</dd> 
<dt><b>-f,--fancy</b></dt> 
<dd>Use a fancy, column-based output.</dd> 
<dt><b>-F,--fancy-format </b><i>format</i></dt> 
<dd>Comma separated list of columns to show in the fancy output. The list of accepted and default fields is listed in --help.</dd> 
<dt><b>-g,--groups </b><i>groups</i></dt> 
<dd>Comma separated list of groups the container must have to be displayed. The parameter may be passed multiple times.</dd> 
<dt><b>--nesting=</b><i>NUM</i></dt> 
<dd>Show nested containers. The number of nesting levels to be shown can be specified by passing a number as argument.</dd> 
<dt><b>--filter=</b><i>regex</i></dt> 
<dd>The regular expression passed to <b>lxc-ls</b> will be applied to the container name. The format is a POSIX extended regular expression. It can also be given as additional argument without explicitly using <b>--filter</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>lxc-ls --fancy</dt> 
<dd>list all the containers, listing one per line along with its name, state, ipv4 and ipv6 addresses.</dd> 
<dt>lxc-ls --active -1</dt> 
<dd>list active containers and display the list in one column.</dd>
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
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p> <h2>HISTORY</h2>
<p>Written originally as a shell script by Daniel Lezcano and Serge Hallyn. Later reimplemented and extended in Python by Stéphane Graber and then reimplemented and extended in C by Christian Brauner.</p>
