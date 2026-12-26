---

title: "lxc-device(1)"
name: "lxc-device"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-device/"
description: "lxc-device – manage devices of running containers"
---

<p>lxc-device – manage devices of running containers</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-device
[-h] [-n name] [add] [DEVICE] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-device</b> manages devices in running container.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>The full command help message.</dd> 
<dt><b>-n, --name=</b><i>NAME</i></dt> 
<dd>The name of the target container.</dd> 
<dt><b>action</b></dt> 
<dd>What action to perform. Only 'add' is supported at this point.</dd> 
<dt><b>DEVICE</b></dt> 
<dd>The device to add to the container. It can either be the path to a device under /dev or a network interface name.</dd> 
<dt><b>[NAME]</b></dt> 
<dd>Name for the device within the container.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>lxc-device -n p1 add /dev/video0</dt> 
<dd>Creates a /dev/video0 device in container p1 based on the matching device on the host.</dd> 
<dt>lxc-device -n p1 add eth0 eth1</dt> 
<dd>Moves eth0 from the host as eth1 in p1.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
