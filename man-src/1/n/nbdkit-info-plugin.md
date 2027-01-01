---
title: "nbdkit-info-plugin(1)"
name: "nbdkit-info-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-info-plugin/"
description: "nbdkit-info-plugin – serve client and server information"
---

<p>nbdkit-info-plugin – serve client and server information</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit info [mode=]exportname|base64exportname|address|
                    time|uptime|conntime|version</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-info-plugin&quot; is a test plugin which serves information about the client and server in a disk image back to the client.</p>
<p>In its default mode (&quot;mode=exportname&quot;) it converts the export name passed from the client into a disk image. &quot;mode=base64exportname&quot; is similar except the client must base64-encode the data in the export name, allowing arbitrary binary data to be sent (see &quot;EXAMPLES&quot; below to make this clearer). Export names are limited to 4096 bytes by the NBD protocol, although some clients have smaller limits.</p>
<p>&quot;mode=address&quot; creates a disk which contains the client's IP address and port number as a string.</p>
<p>&quot;mode=time&quot;, &quot;mode=uptime&quot; and &quot;mode=conntime&quot; report server wallclock time, nbdkit uptime, or time since the connection was opened respectively and may be used to measure latency.</p>
<p>&quot;mode=version&quot; reports the version of nbdkit as a string.</p>
<p>The plugin only supports read-only access. To make the disk writable, add <b>nbdkit-cow-filter</b>(1) on top.</p> <h2>EXAMPLES</h2>
<p>Create a “reflection disk”. By setting the export name to &quot;hello&quot; when we open it, a virtual disk of only 5 bytes containing these characters is created. We then display the contents:</p>

<pre> $ nbdkit --exit-with-parent info mode=exportname &amp;
 $ nbdsh -u 'nbd://localhost/hello' -c - &lt;&lt;'EOF'
 size = h.get_size()
 print(&quot;size = %d&quot; % size)
 buf = h.pread(size, 0)
 print(&quot;buf = %r&quot; % buf)
 EOF
</pre>

<pre> size = 5
 buf = b&quot;hello&quot;
</pre>
<p>By running the info plugin, you can pass whole bootable VMs on the qemu command line:</p>

<pre> $ nbdkit info mode=base64exportname
 $ qemu-system-x86_64 \
   -drive 'snapshot=on,file.driver=nbd,file.host=localhost,file.port=10809,file.export=
 tACwA80QtBOzCrABuRwAtgCyAL0ZfM0Q9CoqKiBIZWxsbyBmcm9tIG5iZGtp
 dCEgKioqDQoAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
 AAAAAAAAAAAAAAAAAAAAVao=
 '
</pre>
<p>Another use for the info plugin is to send back the client's IP address:</p>

<pre> $ nbdkit info mode=address
 $ nbdsh -u 'nbd://localhost' -c 'print(h.pread(h.get_size(), 0))'
</pre>
<p>which will print something like:</p>

<pre> b'[::1]:58912'
</pre>
<p>This plugin can also return the wallclock time:</p>

<pre> $ nbdkit info time --run 'nbdsh -u &quot;$uri&quot; -c &quot;sys.stdout.buffer.write(h.pread(12,0))&quot; | hexdump -C'
 00000000  00 00 00 00 5d 8f 24 c7  00 04 24 01
                      └─────┬─────┘
                          ┌─┘
                          │
 $ date --date=&quot;@$(( 0x5d8f24c7 ))&quot;
 Sat 28 Sep 10:15:51 BST 2019
</pre>
<p>or the nbdkit server uptime:</p>

<pre> $ nbdkit info uptime --run 'nbdsh -u &quot;$uri&quot; -c &quot;sys.stdout.buffer.write(h.pread(12,0))&quot; | hexdump -C'
 00000000  00 00 00 00 00 00 00 00  00 00 60 4b
                                         └──┬──┘
                                   0x604b is about 25ms
</pre>
<p>or the time since the client opened the connection:</p>

<pre> $ nbdkit info conntime --run 'nbdsh -u &quot;$uri&quot; -c &quot;sys.stdout.buffer.write(h.pread(12,0))&quot; | hexdump -C'
 00000000  00 00 00 00 00 00 00 00  00 00 00 e0
                                            └─┬─┘
                                     0xe0 is about 200μs
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>mode=</b>]<b>address</b></dt> 
<dd>Send the client's IP address and client port number as a string in the usual format. For Unix sockets this sets the disk to the string &quot;unix&quot; to avoid leaking host paths. <p>This mode is only supported on some platforms. You can find out if it is supported by checking if:</p>  <pre> $ nbdkit info --dump-plugin
    </pre> <p>contains:</p>  <pre> info_address=yes
    </pre> </dd> 
<dt>[<b>mode=</b>]<b>base64exportname</b></dt> 
<dd>Send the export name passed by the client, assuming the client string is base64 encoded. <p>This mode is only supported if nbdkit was compiled with GnuTLS ≥ 3.6.0. You can find out by checking if:</p>  <pre> $ nbdkit info --dump-plugin
    </pre> <p>contains:</p>  <pre> info_base64=yes
    </pre> </dd> 
<dt>[<b>mode=</b>]<b>exportname</b></dt> 
<dd>Send the raw export name passed by the client. Note the export name cannot contain ASCII NUL characters. <p>This is the default mode.</p> </dd> 
<dt>[<b>mode=</b>]<b>time</b></dt> 
<dd>Reflect server wallclock time as seconds and microseconds since the Epoch (see <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2)):  <pre> ┌────────┬────────┬────────────┬──────────────────────┐
 │ offset │ length │ format     │ field                │
 ╞════════╪════════╪════════════╪══════════════════════╡
 │   0    │    8   │ 64 bit int │ seconds              │
 │        │        │ big endian │                      │
 ├────────┼────────┼────────────┼──────────────────────┤
 │   8    │    4   │ 32 bit int │ microseconds         │
 │        │        │ big endian │                      │
 └────────┴────────┴────────────┴──────────────────────┘
    </pre> <p>To be able to read this atomically you must read the whole 12 bytes in a single request.</p> <p>Note that exposing server time may be insecure. It is safer to use &quot;mode=uptime&quot; or &quot;mode=conntime&quot; instead.</p> </dd> 
<dt>[<b>mode=</b>]<b>uptime</b></dt> 
<dd>Reflect nbdkit uptime in seconds and microseconds (ie. both fields are 0 immediately after nbdkit starts, although a client would never be able to observe this). The format is exactly the same as for &quot;mode=time&quot; above. <p>In the current implementation this can jump forwards or backwards discontinuously if the server time is adjusted. In future we may fix this bug.</p> </dd> 
<dt>[<b>mode=</b>]<b>conntime</b></dt> 
<dd>Reflect time since the NBD client connection was opened in seconds and microseconds. The format is exactly the same as for &quot;mode=time&quot; above. <p>In the current implementation this can jump forwards or backwards discontinuously if the server time is adjusted. In future we may fix this bug.</p> </dd> 
<dt>[<b>mode=</b>]<b>version</b></dt> 
<dd>Reflect the nbdkit version as a string. This is the version when the plugin was compiled, not the running version. <p>&quot;mode=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-info-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-info-plugin&quot; first appeared in nbdkit 1.16.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-data-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
