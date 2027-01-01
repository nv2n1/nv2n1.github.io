---
title: "nbdkit-service(1)"
name: "nbdkit-service"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-service/"
description: "nbdkit-service – running nbdkit as a service, and systemd socket activation"
---

<p>nbdkit-service – running nbdkit as a service, and systemd socket activation</p> <h2>DESCRIPTION</h2>
<p>Most people start nbdkit from the command line or run it from another program (see <b>nbdkit-captive</b>(1). It is also possible to run nbdkit as a standalone service, which is what this page describes.</p> <h2>SOCKET ACTIVATION</h2>
<p>nbdkit supports socket activation (sometimes called systemd socket activation). This is a simple protocol where instead of nbdkit itself opening the listening socket(s), the parent process (typically systemd or libnbd) passes in pre-opened file descriptors.</p>
<p>One use for socket activation is to serve infrequent NBD requests using a superserver without needing nbdkit to be running the whole time. Another use is to run nbdkit from a controlling libnbd process.</p>
<p>Socket activation is triggered when both the &quot;LISTEN_FDS&quot; and &quot;LISTEN_PID&quot; environment variables are set. In this mode using <i>-i</i>, <i>-p</i>, <i>--run</i>, <i>-s</i> or <i>-U</i> flags on the command line will cause an error. Also in this mode nbdkit does not fork into the background (ie. <i>-f</i> is implied).</p> <h3>Using socket activation with systemd</h3>
<p>To use nbdkit with socket activation from systemd, create a unit file ending in &quot;.socket&quot; (eg. <i>/etc/systemd/system/nbdkit.socket</i>) containing:</p>

<pre> [Unit]
 Description=NBDKit Network Block Device server
 [Socket]
 ListenStream=10809
 # Optional settings to detect dead clients:
 #KeepAlive=true
 #KeepAliveTimeSec=60
 #KeepAliveIntervalSec=10
 #KeepAliveProbes=5
 [Install]
 WantedBy=sockets.target
</pre>
<p>There are various formats for the &quot;ListenStream&quot; key. See <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5) for more information.</p>
<p>Also create a service unit (eg. <i>/etc/systemd/system/nbdkit.service</i>) containing:</p>

<pre> [Service]
 ExecStart=/usr/sbin/nbdkit file /path/to/serve
 # Optional settings to run as non-root:
 #User=nbd
 #Group=nbd
</pre>
<p>For more information on systemd and socket activation, see http://0pointer.de/blog/projects/socket-activation.html</p> <h3>Using socket activation with libnbd</h3>
<p><b>libnbd</b>(3) <b>nbd_connect_systemd_socket_activation</b>(3) lets you run nbdkit from a program using libnbd. An example is:</p>

<pre> struct nbd_handle *nbd = nbd_create ();
 if (nbd == NULL) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   exit (EXIT_FAILURE);
 }
 char *argv[] = {
   &quot;nbdkit&quot;, &quot;--exit-with-parent&quot;, &quot;memory&quot;, &quot;1G&quot;, NULL
 };
 if (nbd_connect_systemd_socket_activation (nbd,
                                            args) == -1) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   exit (EXIT_FAILURE);
 }
</pre> <h2>INETD AND XINETD</h2>
<p>You can run nbdkit from <b>inetd</b>(8) or <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8). For inetd use:</p>

<pre> nbd stream tcp nowait root /usr/sbin/nbdkit nbdkit -s file /tmp/disk.img
</pre>
<p>For xinetd create a file <i>/etc/xinetd.d/nbdkit</i> containing:</p>

<pre> service nbd
 {
     socket_type = stream
     wait = no
     user = root
     server = /usr/sbin/nbdkit
     server_args = -s file /tmp/disk.img
 }
</pre> <h2>AF_VSOCK</h2>
<p>On Linux nbdkit supports the &quot;AF_VSOCK&quot; address family / protocol. This allows you to serve NBD devices into virtual machines without using a regular network connection.</p>
<p><b>Note</b> that this is different from the usual case where you present NBD as a virtual block device to a guest (which the guest sees as something like a SATA or virtio-scsi disk). With &quot;AF_VSOCK&quot; the virtual machine sees a raw NBD socket which it can connect to by opening an &quot;AF_VSOCK&quot; connection. For more about this protocol, see https://wiki.qemu.org/Features/VirtioVsock</p> <h3>AF_VSOCK example</h3>
<p>To set up an &quot;AF_VSOCK&quot; server, use for example:</p>

<pre> nbdkit --vsock [--port PORT] memory 1G
</pre>
<p>The optional <i>-p</i>/<i>--port</i> argument is used to change the &quot;AF_VSOCK&quot; port number. These port numbers exist in a different namespace from TCP/IP port numbers. Also unlike TCP, the port numbers are 32 bit. The default port is 10809.</p>
<p>The guest that wishes to access nbdkit must be configured for virtio-vsock. On the qemu command line use:</p>

<pre> qemu ... -device vhost-vsock-pci,id=vhost-vsock-pci0
</pre>
<p>For libvirt add this element to the &quot;&lt;devices&gt;&quot; section:</p>

<pre> &lt;vsock/&gt;
</pre>
<p>If you see the error &quot;unable to open vhost-vsock device&quot; then you may have to unload the VMCI transport on the host:</p>

<pre> modprobe -r vmw_vsock_vmci_transport
</pre>
<p>Once nbdkit and the guest are running, from inside the guest you can connect to nbdkit on the host using libnbd:</p>

<pre> nbdinfo nbd+vsock:///
 nbdsh -c 'h.connect_vsock(2, 10809)' -c 'print(h.get_size())'
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;LISTEN_FDS&quot;</dt> 
 
<dt>&quot;LISTEN_PID&quot;</dt> 
<dd>If present in the environment when nbdkit starts up, these trigger &quot;SOCKET ACTIVATION&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-client</b>(1), <b>nbdkit-exitlast-filter</b>(1), <b>nbdkit-exitwhen-filter</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5), <b>inetd</b>(8), <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b><a href="/docs/linux/man/8-rsyslogd/">rsyslogd</a></b>(8), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b>libnbd</b>(3), <b>nbd_connect_systemd_socket_activation</b>(3), <b>nbdsh</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Pino Toscano</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
