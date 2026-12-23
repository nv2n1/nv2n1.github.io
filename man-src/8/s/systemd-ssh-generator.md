---
title: "systemd-ssh-generator(8)"
name: "systemd-ssh-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-ssh-generator/"
description: "systemd-ssh-generator – Generator for binding a socket-activated SSH server to local AF_VSOCK and AF_UNIX sockets"
---

<p>systemd-ssh-generator – Generator for binding a socket-activated SSH server to local <b>AF_VSOCK</b> and <b>AF_UNIX</b> sockets</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-ssh-generator</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-ssh-generator</b> binds a socket-activated SSH server to local <b>AF_VSOCK</b> and <b>AF_UNIX</b> sockets under certain conditions. It only has an effect if the <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) binary is installed. Specifically, it does the following:</p>

<p>•If invoked in a VM with <b>AF_VSOCK</b> support, a socket-activated SSH per-connection service is bound to <b>AF_VSOCK</b> port 22.</p>

<p>•If invoked in a container environment with a writable directory /run/host/unix-export/ pre-mounted it binds SSH to an <b>AF_UNIX</b> socket /run/host/unix-export/ssh. The assumption is that this directory is bind mounted to the host side as well, and can be used to connect to the container from there. See <b>Container Interface</b>[1] for more information about this interface.</p>

<p>•A local <b>AF_UNIX</b> socket /run/ssh-unix-local/socket is also bound, unconditionally. This may be used for SSH communication from the host to itself, without involving networking, for example to traverse security boundaries safely and with secure authentication.</p>

<p>•Additional <b>AF_UNIX</b> and <b>AF_VSOCK</b> sockets are optionally bound, based on the <i>systemd.ssh_listen=</i> kernel command line option or the ssh.listen system credential (see below).</p>
<p>See <b><a href="/docs/linux/man/1-systemd-ssh-proxy/">systemd-ssh-proxy</a></b>(1) for details on how to connect to these sockets via the <b>ssh</b> client.</p>
<p>The <i>ssh.authorized_keys.root</i> credential can be used to allow specific public keys to log in over SSH. See <b>systemd.system-credentials</b>(7) for more information.</p>
<p>The generator will use a packaged sshd@.service service template file if one exists, and otherwise generate a suitable service template file.</p>
<p><b>systemd-ssh-generator</b> implements <b>systemd.generator</b>(7).</p> <h2>KERNEL COMMAND LINE</h2>
<p><b>systemd-ssh-generator</b> understands the following <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7) parameters:</p>
<p><i>systemd.ssh_auto=</i></p>
<p>This option takes an optional boolean argument, and defaults to yes. If enabled, the automatic binding to the <b>AF_VSOCK</b> and <b>AF_UNIX</b> sockets listed above is done. If disable, this is not done, except for those explicitly requested via <i>systemd.ssh_listen=</i> on the kernel command line or via the <i>ssh.listen</i> system credential.</p><p>Added in version 256.</p> <p><i>systemd.ssh_listen=</i></p>
<p>This option configures an additional socket to bind SSH to. It may be used multiple times to bind multiple sockets. The syntax should follow the one of <i>ListenStream=</i>, see <b>systemd.socket</b>(5) for details. This functionality supports all socket families <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) supports, including <b>AF_INET</b> and <b>AF_INET6</b>.</p><p>Added in version 256.</p> <h2>CREDENTIALS</h2>
<p><b>systemd-ssh-generator</b> supports the system credentials logic. The following credentials are used when passed in:</p>
<p><i>ssh.listen</i></p>
<p>This credential should be a text file, with each line referencing one additional socket to bind SSH to. The syntax should follow the one of <i>ListenStream=</i>, see <b>systemd.socket</b>(5) for details. This functionality supports all socket families systemd supports, including <b>AF_INET</b> and <b>AF_INET6</b>.</p><p>Added in version 256.</p> <p><i>ssh.ephemeral-authorized_keys-all</i></p>
<p>Provides additional public keys, given in the customary authorized_keys format, for all users, for incoming connections via the generated <b>AF_VSOCK</b> and <b>AF_UNIX</b> socket units.</p><p>The intended use of this is for a host system (in either VM or container configurations) to generate a keypair and inject the public key into the guest, using the private key to connect to any user account on the guest via ssh, without further authentication.</p>
<p>Added in version 256.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7), <b>systemd.system-credentials</b>(7), <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Container Interface</dd>
</dl>
<p>https://systemd.io/CONTAINER_INTERFACE</p>
