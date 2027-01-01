---
title: "nbdkit-captive(1)"
name: "nbdkit-captive"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-captive/"
description: "nbdkit-captive – run nbdkit under another process and have it reliably cleaned up"
---

<p>nbdkit-captive – run nbdkit under another process and have it reliably cleaned up</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit PLUGIN [...] [-e|--exportname EXPORTNAME] \
                     --name NAME \
                     --run 'COMMAND ARGS ...'
 nbdkit --exit-with-parent PLUGIN [...]</code></pre><h2>DESCRIPTION</h2>
<p>You can run nbdkit under another process and have nbdkit reliably clean up. There are two techniques depending on whether you want nbdkit to start the other process (&quot;CAPTIVE NBDKIT&quot;), or if you want the other process to start nbdkit (&quot;EXIT WITH PARENT&quot;). Another way is to have nbdkit exit after the last client connection (<b>nbdkit-exitlast-filter</b>(1)) or after an event (<b>nbdkit-exitwhen-filter</b>(1)).</p> <h2>CAPTIVE NBDKIT</h2>
<p>You can run nbdkit as a &quot;captive process&quot;, using the <i>--run</i> option. This means that nbdkit runs as long as (for example) <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1), <b>nbdinfo</b>(1) or <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) is running. When those exit, nbdkit is killed.</p>
<p>Some examples should make this clear.</p>
<p>To run nbdkit captive under qemu:</p>

<pre> nbdkit file disk.img --run 'qemu -drive file=&quot;$uri&quot;,if=virtio'
</pre>
<p>On the qemu command line, $uri is substituted automatically with the right NBD path so it can connect to nbdkit. When qemu exits, nbdkit is killed and cleaned up automatically.</p>
<p>Running nbdkit captive under guestfish:</p>

<pre> nbdkit file disk.img --run 'guestfish --format=raw -a &quot;$uri&quot; -i'
</pre>
<p>When guestfish exits, nbdkit is killed.</p>
<p>Running nbdkit captive under nbdsh for unit testing:</p>

<pre> nbdkit memory 1 --run 'nbdsh -u &quot;$uri&quot; -c &quot;print(h.pread(1, 0))&quot;'
</pre>
<p>Running nbdkit captive and inspecting the plugin's capabilities with nbdinfo:</p>

<pre> nbdkit file disk.img --run 'nbdinfo &quot;$uri&quot;'
</pre>
<p>Running an fio benchmark:</p>

<pre> nbdkit -f null 1G --run 'export uri; fio fio.git/examples/nbd.fio'
</pre>
<p>The following shell variables are available in the <i>--run</i> argument (local to the run script unless you use &quot;export&quot;):</p>
<dl> 
<dt>$uri</dt> 
 
<dt>$nbd</dt> 
<dd>A URI that refers to the nbdkit port or socket in the preferred form documented by the NBD project. <p>As this variable may contain a bare &quot;?&quot; for Unix sockets, it is safest to use $uri within double quotes to avoid unintentional globbing. For plugins that support distinct data based on export names, the <i>-e</i> option to nbdkit controls which export name will be set in the URI.</p> <p>In nbdkit ≤ 1.22 $nbd tried to guess if you were using qemu or guestfish and expanded differently. Since NBD URIs are now widely supported this magic is no longer necessary. In nbdkit ≥ 1.24 both variables expand to the same URI.</p> <p>See also &quot;NBD URIs and endpoints&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt>$port</dt> 
<dd>If ≠ &quot;&quot;, the port number that nbdkit is listening on.</dd> 
<dt>$unixsocket</dt> 
<dd>If ≠ &quot;&quot;, the Unix domain socket that nbdkit is listening on.</dd> 
<dt>$exportname</dt> 
<dd>The export name (which may be &quot;&quot;) that the process should use when connecting to nbdkit, as set by the <i>-e</i> (<i>--exportname</i>) command line option of nbdkit. This only matters to plugins that differentiate what they serve based on the export name requested by the client.</dd> 
<dt>$tls</dt> 
<dd>Corresponds to the <i>--tls</i> option passed to nbdkit. If <i>--tls=off</i> this is not set. If <i>--tls=on</i> this is set to &quot;1&quot;. If <i>--tls=require</i> this is set to &quot;2&quot;.</dd> 
<dt>$tls_certificates</dt> 
<dd>If <i>--tls-certificates</i> was passed to nbdkit, the value is copied here. It is usually the directory containing PKI certificates. Note that the path might not be an absolute path, or even valid.</dd> 
<dt>$tls_psk</dt> 
<dd>If <i>--tls-psk</i> was passed to nbdkit, the value is copied here. It is usually the filename of a TLS Pre-Shared Keys (PSK) file. Note that the filename might not be an absolute path, or even valid.</dd>
</dl>
<p><i>--run</i> implies <i>--foreground</i>. It is not possible, and probably not desirable, to have nbdkit fork into the background when using <i>--run</i>.</p> <h3>Copying data in and out of plugins with captive nbdkit</h3>
<p>Captive nbdkit + <b>nbdcopy</b>(1) or <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) can be used to copy data into and out of nbdkit plugins. For example <b>nbdkit-example1-plugin</b>(1) contains an embedded disk image. To copy it out:</p>

<pre> nbdkit example1 --run 'nbdcopy &quot;$uri&quot; disk.img'
 nbdkit example1 --run 'qemu-img convert &quot;$uri&quot; disk.img'
</pre>
<p>If the source suffers from temporary network failures <b>nbdkit-retry-filter</b>(1) or <b>nbdkit-retry-request-filter</b>(1) may help.</p>
<p>To overwrite a file inside an uncompressed tar file (the file being overwritten must be the same size), use <b>nbdkit-tar-filter</b>(1) like this:</p>

<pre> nbdkit file data.tar --filter=tar tar-entry=disk.img \
   --run 'nbdcopy disk.img &quot;$uri&quot;'
</pre> <h2>EXIT WITH PARENT</h2>
<p>The <i>--exit-with-parent</i> option is almost the opposite of &quot;CAPTIVE NBDKIT&quot; described in the previous section.</p>
<p>Running nbdkit with this option, for example from a script:</p>

<pre> nbdkit --exit-with-parent plugin ... &amp;
</pre>
<p>means that nbdkit will exit automatically if the parent program exits for any reason. This can be used to avoid complicated cleanups or orphaned nbdkit processes.</p>
<p><i>--exit-with-parent</i> is incompatible with forking into the background (because when we fork into the background we lose track of the parent process). Therefore <i>-f</i> / <i>--foreground</i> is implied.</p>
<p>If the parent application is multithreaded, then (in the Linux implementation) if the parent <i>thread</i> exits, that will cause nbdkit to exit. Thus in multithreaded applications you usually want to run &quot;nbdkit --exit-with-parent&quot; only from the main thread (unless you actually want nbdkit to exit with the thread, but that may not work reliably on all operating systems).</p>
<p>To exit when an unrelated process exits, use <b>nbdkit-exitwhen-filter</b>(1) &quot;exit-when-process-exits&quot; feature.</p> <h3>Support for --exit-with-parent</h3>
<p>This is currently implemented using a non-POSIX feature available in Linux ≥ 2.1.57, FreeBSD ≥ 11.2 and macOS. It won't work on other operating systems (patches welcome to make it work).</p>
<p>To test if the current binary supports this feature the most backwards compatible way is:</p>

<pre> nbdkit --exit-with-parent --version &amp;&amp; echo &quot;supported&quot;
</pre>
<p>In nbdkit ≥ 1.34, &quot;nbdkit --dump-config&quot; prints either &quot;exit_with_parent=yes&quot; or &quot;exit_with_parent=no&quot; but earlier versions did not have this.</p> <h2>nbdkit <i>--name</i></h2>
<p>The <i>--name=NAME</i> option is useful with captive nbdkit instances, as it allows you to give a name to each instance. This appears in error and debug messages, making it possible to distinguish between nbdkit instances in log files.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-exitlast-filter</b>(1), <b>nbdkit-exitwhen-filter</b>(1), <b>nbdcopy</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) (on Linux), <b>procctl</b>(2) (on FreeBSD).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Pino Toscano</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
