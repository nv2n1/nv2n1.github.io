---
title: "lxc-checkpoint(1)"
name: "lxc-checkpoint"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-checkpoint/"
description: "lxc-checkpoint – checkpoint a container"
---

<p>lxc-checkpoint – checkpoint a container</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-checkpoint
{-n name} {-D PATH} [-r] [-s] [-v] [-d] [-F]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-checkpoint</b> checkpoints and restores containers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r, --restore</b></dt> 
<dd>Restore the checkpoint for the container, instead of dumping it. This option is incompatible with <b>-s</b>.</dd> 
<dt><b>-D </b><i>PATH</i><b>, --checkpoint-dir=</b><i>PATH</i></dt> 
<dd>The directory to dump the checkpoint metadata.</dd> 
<dt><b>-s, --stop</b></dt> 
<dd>Optionally stop the container after dumping. This option is incompatible with <b>-r</b>.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose criu logging.</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Restore the container in the background (this is the default). Only available when providing <b>-r</b>.</dd> 
<dt><b>-F, --foreground</b></dt> 
<dd>Restore the container in the foreground. Only available when providing <b>-r</b>.</dd>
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
<dt>lxc-checkpoint -n foo -D /tmp/checkpoint</dt> 
<dd>Checkpoint the container foo into the directory /tmp/checkpoint.</dd> 
<dt>lxc-checkpoint -r -n foo -D /tmp/checkpoint</dt> 
<dd>Restore the checkpoint from the directory /tmp/checkpoint.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
