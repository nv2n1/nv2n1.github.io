---
title: "systemd-ssh-proxy(1)"
name: "systemd-ssh-proxy"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-ssh-proxy/"
description: "systemd-ssh-proxy – SSH client plugin for connecting to AF_VSOCK and AF_UNIX sockets"
---

<p>systemd-ssh-proxy – SSH client plugin for connecting to <b>AF_VSOCK</b> and <b>AF_UNIX</b> sockets</p> <h2>SYNOPSIS</h2>
<pre><code>Host unix/* unix%* vsock/* vsock%* vsock-mux/* vsock-mux%*
    ProxyCommand /usr/lib/systemd/systemd-ssh-proxy %h %p
    ProxyUseFdpass yes</code></pre><p>/usr/lib/systemd/systemd-ssh-proxy [ADDRESS] [PORT]</p><h2>DESCRIPTION</h2>
<p><b>systemd-ssh-proxy</b> is a small &quot;proxy&quot; plugin for the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) tool that allows connecting to <b>AF_UNIX</b> and <b>AF_VSOCK</b> sockets. It implements the interface defined by ssh's <i>ProxyCommand</i> configuration option. It's supposed to be used with an <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5) configuration fragment like the following:</p>
 <pre>Host unix/* unix%* vsock/* vsock%* vsock-mux/* vsock-mux%*
    ProxyCommand /usr/lib/systemd/systemd-ssh-proxy %h %p
    ProxyUseFdpass yes
    CheckHostIP no
Host .host
    ProxyCommand /usr/lib/systemd/systemd-ssh-proxy unix/run/ssh-unix-local/socket %p
    ProxyUseFdpass yes
    CheckHostIP no</pre> <p>A configuration fragment along these lines is by default installed into /etc/ssh/ssh_config.d/20-systemd-ssh-proxy.conf.</p>
<p>With this in place, SSH connections to host string &quot;unix/&quot; followed by an absolute <b>AF_UNIX</b> file system path to a socket will be directed to the specified socket, which must be of type <b>SOCK_STREAM</b>. Similar, SSH connections to &quot;vsock/&quot; followed by an <b>AF_VSOCK</b> CID will result in an SSH connection made to that CID. &quot;vsock-mux/&quot; followed by an absolute <b>AF_UNIX</b> file system path to a socket is similar but for cloud-hypervisor/firecracker which do not allow direct <b>AF_VSOCK</b> communication between the host and guests, and provide their own multiplexer over <b>AF_UNIX</b> sockets. See <b>cloud-hypervisor VSOCK support</b>[1] and <b>Using the Firecracker Virtio-vsock Device</b>[2]. Note that &quot;%&quot; can be used as a separator instead of &quot;/&quot; to be compatible with tools like &quot;scp&quot; and &quot;rsync&quot;.</p>
<p>Moreover, connecting to &quot;.host&quot; will connect to the local host via SSH, without involving networking.</p>
<p>This tool is supposed to be used together with <b>systemd-ssh-generator</b>(8) which when run inside a VM or container will bind SSH to suitable addresses. <b>systemd-ssh-generator</b> is supposed to run in the container or VM guest, and <b>systemd-ssh-proxy</b> is run on the host, in order to connect to the container or VM guest.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Talk to a local VM with CID 4711</b></p>
 <pre>ssh vsock/4711</pre> <p><b>Example 2. Talk to a VM guest hosted with cloud-hypervisor/firecracker</b></p>
 <pre>ssh vsock-mux/run/vm-1234.sock</pre> <p><b>Example 3. Talk to the local host via ssh</b></p>
 <pre>ssh .host</pre> <p>or equivalent:</p>
 <pre>ssh unix/run/ssh-unix-local/socket</pre> <p><b>Example 4. Copy local 'foo' file to a local VM with CID 1348</b></p>
 <pre>scp foo vsock%1348:</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-ssh-generator</b>(8), <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>cloud-hypervisor VSOCK support</dd>
</dl>
<p>https://github.com/cloud-hypervisor/cloud-hypervisor/blob/main/docs/vsock.md</p>
<dl> 
<dt> 2.</dt> 
<dd>Using the Firecracker Virtio-vsock Device</dd>
</dl>
<p>https://github.com/firecracker-microvm/firecracker/blob/main/docs/vsock.md</p>
