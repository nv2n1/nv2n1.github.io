---
title: "nbdkit-retry-filter(1)"
name: "nbdkit-retry-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-retry-filter/"
description: "nbdkit-retry-filter – reopen connection on error"
---

<p>nbdkit-retry-filter – reopen connection on error</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=retry PLUGIN [retries=N] [retry-delay=N]
                              [retry-exponential=yes|no]
                              [retry-readonly=yes|no]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-retry-filter&quot; is a filter that transparently reopens the plugin connection when an error is encountered. It can be used to make long-running copy operations reliable in the presence of temporary network failures, without requiring any changes to the plugin or the NBD client.</p>
<p>An alternative and more fine-grained filter is <b>nbdkit-retry-request-filter</b>(1) which will retry only single requests that fail.</p>
<p>Several optional parameters are available to control:</p>
<ul> <li>how many times we retry,</li> <li>the delay between retries, and whether we wait longer each time (known as “exponential back-off”),</li> <li>if we reopen the plugin in read-only mode after the first failure.</li>
</ul>
<p>The default (with no parameters) is designed to offer a happy medium between recovering from short temporary failures but not doing anything too bad when permanent or unrecoverable failures happen. The default behaviour is: we retry 5 times with exponential back-off, waiting in total about 1 minute before we give up.</p> <h2>EXAMPLE</h2>
<p>In this example we copy and convert a large file using <b>nbdkit-ssh-plugin</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) and <b>nbdkit-captive</b>(1).</p>

<pre> nbdkit \
   ssh host=remote.example.com /var/tmp/test.iso \
   --filter=retry \
   --run 'qemu-img convert -p -f raw &quot;$uri&quot; -O qcow2 test.qcow2'
</pre>
<p>Without <i>--filter=retry</i> a temporary failure would cause the copy to fail (for example, the remote host’s firewall is restarted causing the SSH connection to be dropped). Adding this filter means that it may be possible to transparently recover.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>retries=</b>N</dt> 
<dd>The number of times any single operation will be retried before we give up and fail the operation. The default is 5.</dd> 
<dt><b>retry-delay=</b>N</dt> 
<dd>The number of seconds to wait before retrying. The default is 2 seconds. Any format supported by <b>nbdkit_parse_delay</b>(3) is allowed here.</dd> 
<dt><b>retry-exponential=yes</b></dt> 
<dd>Use exponential back-off. The retry delay is doubled between each retry. This is the default.</dd> 
<dt><b>retry-exponential=no</b></dt> 
<dd>Do not use exponential back-off. The retry delay is the same between each retry.</dd> 
<dt><b>retry-readonly=yes</b></dt> 
<dd>As soon as a failure occurs, switch the underlying plugin to read-only mode for the rest of this connection. (A new NBD client connection will still open the plugin in the original mode.)</dd> 
<dt><b>retry-readonly=no</b></dt> 
<dd>Do not change the read-write/read-only mode of the plugin when retrying. This is the default.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-retry-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-retry-filter&quot; first appeared in nbdkit 1.16.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-openonce-filter</b>(1), <b>nbdkit-readahead-filter</b>(1), <b>nbdkit-retry-request-filter</b>(1), <b>nbdkit_parse_delay</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
