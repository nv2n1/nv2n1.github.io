---
title: "nbdkit-nbd-plugin(1)"
name: "nbdkit-nbd-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-nbd-plugin/"
description: "nbdkit-nbd-plugin – proxy / forward to another NBD server"
---

<p>nbdkit-nbd-plugin – proxy / forward to another NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit nbd { command=COMMAND [arg=ARG [...]] |
              hostname=HOST [port=PORT] |
              vhost-cid=CID [port=PORT] |
              socket=SOCKNAME |
              socket-fd=FD |
              [uri=]URI }
            [dynamic-export=BOOL] [export=NAME] [retry=N] [shared=BOOL]
            [tls=MODE] [tls-certificates=DIR] [tls-verify=BOOL]
            [tls-username=NAME] [tls-psk=FILE]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-nbd-plugin&quot; is a plugin for <b>nbdkit</b>(1) that lets you forward the connection to another NBD server. There are several uses for this plugin:</p>
<ul> <li>Adjust the set of features seen by the ultimate NBD client without having to change the original server. For example, convert between the oldstyle and newstyle protocols, or add TLS support if the original server lacks it.</li> <li>Apply nbdkit filters to any other NBD server.</li> <li>With <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8), read and write qcow2 files with nbdkit (see also <b>nbdkit-qcow2dec-filter</b>(1)).</li>
</ul> <h2>PARAMETERS</h2>
<p>One of <b>socket</b>, <b>hostname</b> (optionally with <b>port</b>), <b>vsock</b> (optionally with <b>port</b>), <b>uri</b>, <b>socket-fd</b> or <b>command</b> must be given to specify which NBD server to forward to:</p>
<dl> 
<dt><b>command=</b>COMMAND</dt> 
 
<dt><b>arg=</b>ARG</dt> 
<dd>(nbdkit ≥ 1.22) <p>Run an NBD server, usually <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8), as an external command. See &quot;EXAMPLES&quot; below.</p> <p>&quot;COMMAND&quot; is the program to run, followed by zero or more &quot;arg=ARG&quot; parameters for each argument. For example:</p>  <pre> nbdkit nbd command=qemu-nbd arg=-f arg=qcow2 arg=$PWD/disk.qcow2
    </pre> <p>would run the command &quot;qemu-nbd -f qcow2 $PWD/disk.qcow2&quot;. Because nbdkit may change directory before running the command, you may need to ensure that all file paths used in parameters (like the disk name above) are absolute paths.</p> <p>This uses the libnbd API <b>nbd_connect_systemd_socket_activation</b>(3). This option implies &quot;shared=true&quot;.</p> </dd> 
<dt><b>hostname=</b>HOST</dt> 
 
<dt><b>port=</b>PORT</dt> 
<dd>(nbdkit ≥ 1.14) <p>Connect to the NBD server at the remote &quot;HOST&quot; using a TCP socket. The optional port parameter overrides the default port (10809), and may be a 16-bit number or a non-numeric string to look up the well-known port for a service name.</p> </dd> 
<dt><b>vsock=</b>CID</dt> 
 
<dt><b>port=</b>PORT</dt> 
<dd>(nbdkit ≥ 1.22) <p>Connect to the NBD server at the given vsock &quot;CID&quot; (for example, in a guest VM, using the cid 2 will connect to a server in the host). The optional port parameter overrides the default port (10809), and must be a 32-bit number. This only works for platforms with the &quot;AF_VSOCK&quot; family of sockets and libnbd new enough to use it; &quot;nbdkit --dump-plugin nbd&quot; will contain &quot;libnbd_vsock=1&quot; if this is the case. For more details on AF_VSOCK, see &quot;AF_VSOCK&quot; in <b>nbdkit-service</b>(1).</p> </dd> 
<dt><b>socket=</b>SOCKNAME</dt> 
<dd>Connect to the NBD server using Unix domain socket &quot;SOCKNAME&quot;.</dd> 
<dt><b>socket-fd=</b>FD</dt> 
<dd>(nbdkit ≥ 1.22) <p>Connect to the NBD server over a socket file descriptor inherited by nbdkit. This uses the libnbd API <b>nbd_connect_socket</b>(3). This option implies &quot;shared=true&quot;.</p> </dd> 
<dt>[<b>uri=</b>]URI</dt> 
<dd>(nbdkit ≥ 1.14) <p>When &quot;uri&quot; is supplied, decode &quot;URI&quot; to determine the address to connect to. A URI can specify a TCP connection (such as &quot;nbd://localhost:10809/export&quot;), a Unix socket (such as &quot;nbd+unix:///export?socket=/path/to/sock&quot;), or a vsock connection (such as &quot;nbd+vsock:///2:10809/export&quot;). Remember you may need to quote the parameter to protect it from the shell.</p> <p>The &quot;uri&quot; parameter is only available when the plugin was compiled against libnbd with URI support; &quot;nbdkit --dump-plugin nbd&quot; will contain &quot;libnbd_uri=1&quot; if this is the case.</p> <p>The export portion of the URI is ignored when using &quot;dynamic-export=true&quot;.</p> <p>&quot;uri=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd>
</dl>
<p>Other parameters control the NBD connection:</p>
<dl> 
<dt><b>export=</b>NAME</dt> 
<dd>If this parameter is given, and the server speaks new style protocol, then connect to the named export instead of the default export (the empty string). If &quot;uri&quot; is supplied, the export name should be embedded in the URI instead. This is incompatible with &quot;dynamic-export=true&quot;.</dd> 
<dt><b>retry=</b>N</dt> 
<dd>(nbdkit ≥ 1.14) <p>If the initial connection attempt to the server fails, retry up to &quot;N&quot; times more after a one-second delay between tries (default 0).</p> </dd> 
<dt><b>shared=false</b></dt> 
 
<dt><b>shared=true</b></dt> 
<dd>(nbdkit ≥ 1.14) <p>If using &quot;command&quot; or &quot;socket-fd&quot; modes then this defaults to true, otherwise false.</p> <p>If false the plugin will open a new connection to the server for each client making a connection to nbdkit. The remote server does not have to be started until immediately before the first nbdkit client connects.</p> <p>If this parameter is set to &quot;true&quot;, the plugin will open a single connection to the server when nbdkit is first started (the &quot;retry&quot; parameter may be necessary to coordinate timing of the remote server startup), and all clients to nbdkit will share that single connection. This mode is incompatible with <b>dynamic-export=true</b>.</p> </dd> 
<dt><b>dynamic-export=false</b></dt> 
 
<dt><b>dynamic-export=true</b></dt> 
<dd>(nbdkit ≥ 1.24) <p>This parameter defaults to false, in which case all clients to nbdkit use the same export of the server, as set by &quot;export&quot; or &quot;uri&quot;, regardless of the client's export name request. If it is set to true, nbdkit will pass the client's requested export name over to the final NBD server, which means clients requesting different export names can see different content when the server differentiates content by export name. Dynamic exports prevent the use of &quot;shared&quot; mode, and thus are not usable with &quot;command&quot; or &quot;socket-fd&quot;.</p> <p>If libnbd is new enough, dynamic export mode is able to advertise the same exports as listed by the server; &quot;nbdkit --dump-plugin nbd&quot; will contain &quot;libnbd_dynamic_list=1&quot; if this is the case. Regardless of what this plugin lists, it is also possible to use <b>nbdkit-exportname-filter</b>(1) to adjust what export names the client sees or uses as a default.</p> </dd> 
<dt><b>tls=off</b></dt> 
 
<dt><b>tls=on</b></dt> 
 
<dt><b>tls=require</b></dt> 
<dd>(nbdkit ≥ 1.14) <p>Selects which TLS mode to use with the server. If no other tls option is present, this defaults to &quot;off&quot;, where the client does not attempt encryption (and may be rejected by a server that requires it). If omitted but another tls option is present, this defaults to &quot;on&quot;, where the client opportunistically attempts a TLS handshake, but will continue running unencrypted if the server does not support encryption. If set to &quot;require&quot; or if the &quot;uri&quot; parameter is used with a scheme that requires encryption (such as &quot;nbds://host&quot;), then this requires an encrypted connection to the server.</p> <p>The &quot;tls&quot; parameter is only available when the plugin was compiled against libnbd with TLS support; &quot;nbdkit --dump-plugin nbd&quot; will contain &quot;libnbd_tls=1&quot; if this is the case. Note the difference between <i>--tls=...</i> controlling what nbdkit serves, and &quot;tls=...&quot; controlling what the nbd plugin connects to as a client.</p> </dd> 
<dt><b>tls-certificates=</b>DIR</dt> 
<dd>(nbdkit ≥ 1.14) <p>This specifies the directory containing X.509 client certificates to present to the server.</p> </dd> 
<dt><b>tls-verify=false</b></dt> 
<dd>(nbdkit ≥ 1.14) <p>Setting this parameter to false disables server name verification, which opens you to potential Man-in-the-Middle (MITM) attacks, but allows for a simpler setup for distributing certificates.</p> </dd> 
<dt><b>tls-username=</b>NAME</dt> 
<dd>(nbdkit ≥ 1.14) <p>If provided, this overrides the user name to present to the server alongside the certificate.</p> </dd> 
<dt><b>tls-psk=</b>FILE</dt> 
<dd>(nbdkit ≥ 1.14) <p>If provided, this is the filename containing the Pre-Shared Keys (PSK) to present to the server. While this is easier to set up than X.509, it requires that the PSK file be transmitted over a secure channel.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Convert oldstyle server to encrypted newstyle</h3>
<p>Expose the contents of an export served by an old style server over a Unix socket to TCP network clients that only want to consume encrypted data. Use <i>--exit-with-parent</i> to clean up nbdkit at the same time that the old server exits.</p>

<pre> ( sock=`mktemp -u`
   nbdkit --exit-with-parent --tls=require nbd socket=$sock &amp;
   exec /path/to/oldserver --socket=$sock )
</pre>

<pre> ┌────────────┐   TLS    ┌────────┐  plaintext  ┌────────────┐
 │ new client │ ────────▶│ nbdkit │ ───────────▶│ old server │
 └────────────┘   TCP    └────────┘    Unix     └────────────┘
</pre> <h3>Use qemu-nbd to open a qcow2 file</h3>
<p>Run qemu-nbd as the server, allowing you to read and write qcow2 files (since nbdkit does not have a native qcow2 plugin). This allows you to use nbdkit filters on top, see the next example.</p>

<pre> nbdkit nbd command=qemu-nbd arg=-f arg=qcow2 arg=/path/to/image.qcow2
</pre>
<p>qemu-nbd is cleaned up when nbdkit exits.</p> <h3>Add nbdkit-partition-filter to qemu-nbd</h3>
<p>Combine <b>nbdkit-partition-filter</b>(1) with <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8)’s ability to visit qcow2 files:</p>

<pre> nbdkit --filter=partition nbd \
        command=qemu-nbd arg=-f arg=qcow2 arg=/path/to/image.qcow2 \
        partition=1
</pre>
<p>This performs the same task as the deprecated qemu-nbd <i>-P</i> option:</p>

<pre> qemu-nbd -P 1 -f qcow2 /path/to/image.qcow2
</pre> <h3>Convert newstyle server for oldstyle-only client</h3>
<p>Expose the contents of export &quot;foo&quot; from a newstyle server with encrypted data to a client that can only consume unencrypted old style. Use <i>--run</i> to clean up nbdkit at the time the client exits. In general, note that it is best to keep the plaintext connection limited to a Unix socket on the local machine.</p>

<pre> nbdkit -o --tls=off nbd hostname=example.com export=foo tls=require \
  --run '/path/to/oldclient --socket=$unixsocket'
</pre>

<pre> ┌────────────┐  plaintext  ┌────────┐   TLS    ┌────────────┐
 │ old client │ ───────────▶│ nbdkit │ ────────▶│ new server │
 └────────────┘    Unix     └────────┘   TCP    └────────────┘
</pre> <h2>DUMP PLUGIN OUTPUT</h2>
<p>You can learn which features are provided by libnbd by inspecting the &quot;libnbd_*&quot; lines in <i>--dump-plugin</i> output:</p>

<pre> $ nbdkit --dump-plugin nbd
 [...]
 libnbd_version=1.2.3
 libnbd_tls=1
 libnbd_uri=1
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-nbd-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-nbd-plugin&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-captive</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-exportname-filter</b>(1), <b>nbdkit-qcow2dec-filter</b>(1), <b>nbdkit-tls</b>(1), <b>nbdkit-plugin</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
