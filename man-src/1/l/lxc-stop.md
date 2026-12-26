---

title: "lxc-stop(1)"
name: "lxc-stop"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-stop/"
description: "lxc-stop – stop the application running inside a container"
---

<p>lxc-stop – stop the application running inside a container</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-stop
{-n name} [-W] [-r] [-t timeout] [-k] [--nokill] [--nolock]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-stop</b> reboots, cleanly shuts down, or kills all the processes inside the container. By default, it will request a clean shutdown of the container by sending <b>lxc.signal.halt</b> (defaults to SIGPWR) to the container's init process, waiting up to 60 seconds for the container to exit, and then returning. If the container fails to cleanly exit in 60 seconds, it will be sent the <b>lxc.signal.stop</b> (defaults to SIGKILL) to force it to shut down. A request to reboot will send the <b>lxc.signal.reboot</b> (defaults to SIGINT) to the container's init process.</p>
<p>The [-W], [-r], [-k] and [--nokill] options specify the action to perform. [-W] indicates that after performing the specified action, <b>lxc-stop</b> should immediately exit, while [-t TIMEOUT] specifies the maximum amount of time to wait for the container to complete the shutdown or reboot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r,--reboot </b></dt> 
<dd>Request a reboot of the container.</dd> 
<dt><b>-k,--kill </b></dt> 
<dd>Rather than requesting a clean shutdown of the container, explicitly kill all tasks in the container. This is the legacy <b>lxc-stop</b> behavior.</dd> 
<dt><b>--nokill</b></dt> 
<dd>Only request a clean shutdown, do not kill the container tasks if the clean shutdown fails.</dd> 
<dt><b>--nolock </b></dt> 
<dd>This option avoids the use of any of the API lxc locking, and should only be used if <b>lxc-stop</b> is hanging due to a bad system state.</dd> 
<dt><b>-W,--nowait </b></dt> 
<dd>Simply perform the requestion action (reboot, shutdown, or hard kill) and exit.</dd> 
<dt><b>-t,--timeout </b><i>TIMEOUT</i></dt> 
<dd>Wait TIMEOUT seconds before hard-stopping the container.</dd>
</dl> <h2>EXIT VALUE</h2>
<dl> 
<dt>0</dt> 
<dd>The container was successfully stopped.</dd> 
<dt>1</dt> 
<dd>An error occurred while stopping the container.</dd> 
<dt>2</dt> 
<dd>The specified container exists but was not running.</dd>
</dl> <h2>DIAGNOSTIC</h2>
<dl> 
<dt>The container was not found</dt> 
<dd>The specified container was not created before with the <b>lxc-create</b> command.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
