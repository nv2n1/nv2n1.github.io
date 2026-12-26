---

title: "lxc-user-nic(1)"
name: "lxc-user-nic"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-user-nic/"
description: "lxc-user-nic – Manage nics in another network namespace"
---

<p>lxc-user-nic – Manage nics in another network namespace</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-user-nic
create {lxcpath} {name} {pid} {type} {bridge} {container nicname}
lxc-user-nic
delete {lxcpath} {name} {path to network namespace} {type} {bridge} {container nicname}</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-user-nic</b> is a setuid-root program with which unprivileged users may manage network interfaces for use by a lxc container.</p>
<p>It will consult the configuration file <i>/etc/lxc/lxc-usernet</i> to determine the number of interfaces which the calling user is allowed to create, and which bridge they may attach them to. It tracks the number of interfaces each user has created using the file <i>/run/lxc/nics</i>. It ensures that the calling user is privileged over the network namespace to which the interface will be attached. <b>lxc-user-nic</b> also allows one to delete network devices. Currently only ovs ports can be deleted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>lxcpath</i></dt> 
<dd>The path of the container. This is currently not used.</dd> 
<dt><i>name</i></dt> 
<dd>The name of the container. This is currently not used.</dd> 
<dt><i>pid</i></dt> 
<dd>The process id for the task to whose network namespace the interface should be attached.</dd> 
<dt><i>type</i></dt> 
<dd>The network interface type to attach. Currently only veth is supported. With this type, two interfaces representing each tunnel endpoint are created. One endpoint will be attached to the specified bridge, while the other will be passed into the container.</dd> 
<dt><i>bridge</i></dt> 
<dd>The bridge to which to attach the network interface, for instance <i>lxcbr0</i>.</dd> 
<dt><i>container nicname</i></dt> 
<dd>The desired interface name in the container. This will be <i>eth0</i> if unspecified.</dd> 
<dt><i>path to network namespace</i></dt> 
<dd>A path to open to get a file descriptor for the target network namespace. This is only relevant when an veth device is deleted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lxc</b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/5-lxc-usernet/">lxc-usernet</a></b>(5)</p>
