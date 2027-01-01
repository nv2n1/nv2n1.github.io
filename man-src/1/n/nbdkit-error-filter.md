---
title: "nbdkit-error-filter(1)"
name: "nbdkit-error-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-error-filter/"
description: "nbdkit-error-filter – inject errors for testing clients"
---

<p>nbdkit-error-filter – inject errors for testing clients</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=error PLUGIN
     [error=EPERM|EIO|ENOMEM|EINVAL|ENOSPC|ESHUTDOWN]
     [error-rate=10%|0.1|1:10]
     [error-file=/tmp/inject]
     [error-pread=...] [error-pread-rate=...] [error-pread-file=...]
     [error-pwrite=...] [error-pwrite-rate=...] [error-pwrite-file=...]
     [error-trim=...] [error-trim-rate=...] [error-trim-file=...]
     [error-zero=...] [error-zero-rate=...] [error-zero-file=...]
     [error-extents=...] [error-extents-rate=...] [error-extents-file=...]
     [error-cache=...] [error-cache-rate=...] [error-cache-file=...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-error-filter&quot; is an nbdkit filter that injects random errors into replies from the server. This is used for testing that NBD clients can handle errors.</p>
<p>All parameters are optional, but you should usually specify one of the &quot;error-rate&quot; or &quot;error-*-rate&quot; parameters, <b>otherwise this filter will do nothing</b>.</p>
<p><b>nbdkit-evil-filter</b>(1) is a related filter that injects data corruption instead of errors. <b>nbdkit-readonly-filter</b>(1) is another filter which can change a plugin from read-write to read-only (and vice versa).</p> <h2>EXAMPLES</h2>
<p>Inject a low rate of errors randomly into the connection:</p>

<pre> nbdkit --filter=error file disk.img error-rate=1%
</pre>
<p>Reading, trimming, cache and extents (block status) requests will be successful, but all writes and zeroing will return &quot;No space left on device&quot;:</p>

<pre> nbdkit --filter=error file disk.img \
                            error=ENOSPC \
                            error-pwrite-rate=100% \
                            error-zero-rate=100%
</pre>
<p>(see also <b>nbdkit-readonly-filter</b>(1)).</p>
<p>To make all connections fail hard 60 seconds after the server is started, use:</p>

<pre> rm -f /tmp/inject
 nbdkit --filter=error file disk.img \
                            error-rate=100% \
                            error-file=/tmp/inject
 sleep 60; touch /tmp/inject
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt><b>error=EPERM|EIO|ENOMEM|EINVAL|ENOSPC|ESHUTDOWN</b></dt> 
<dd>When a random error is injected, you can select which one from the range of possible NBD errors (the NBD protocol only supports a limited range of error codes). <p>This parameter is optional and the default is &quot;EIO&quot; (&quot;Input/output error&quot;).</p> </dd> 
<dt><b>error-rate=</b>N<b>%</b></dt> 
 
<dt><b>error-rate=</b>0..1</dt> 
 
<dt><b>error-rate=</b>N<b>:</b>M</dt> 
<dd>The rate of injected errors per NBD request. This can be expressed as a percentage between &quot;0%&quot; and &quot;100%&quot;, or as a probability between 0 and 1, or as a ratio like &quot;1:10&quot;. If &quot;0%&quot; or 0 is used then no errors are ever injected, and if &quot;100%&quot; or 1 is used then all requests return errors. <p>This parameter is optional and the default is &quot;0%&quot;. <b>Unless you set this, the filter will do nothing.</b></p> </dd> 
<dt><b>error-file=</b>FILENAME</dt> 
<dd>Errors will only be injected when <i>FILENAME</i> exists. (Note you must also specify the &quot;error-rate&quot;). <p>You can use this for fine-grained control over when to inject errors, for example if you want to trigger an error at an exact moment during a test, arrange for this file to be created at the appropriate time. Or conversely to test error recovery in a client, create the file initially, and then delete it to check the client can recover.</p> <p>This parameter is optional.</p> </dd> 
<dt><b>error-pread</b>, <b>error-pread-rate</b>, <b>error-pread-file</b>.</dt> 
<dd>Same as &quot;error&quot;, &quot;error-rate&quot; and &quot;error-file&quot; but only apply the settings to NBD pread requests.</dd> 
<dt><b>error-pwrite</b>, <b>error-pwrite-rate</b>, <b>error-pwrite-file</b>.</dt> 
<dd>Same as &quot;error&quot;, &quot;error-rate&quot; and &quot;error-file&quot; but only apply the settings to NBD pwrite requests.</dd> 
<dt><b>error-trim</b>, <b>error-trim-rate</b>, <b>error-trim-file</b>.</dt> 
<dd>Same as &quot;error&quot;, &quot;error-rate&quot; and &quot;error-file&quot; but only apply the settings to NBD trim requests.</dd> 
<dt><b>error-zero</b>, <b>error-zero-rate</b>, <b>error-zero-file</b>.</dt> 
<dd>Same as &quot;error&quot;, &quot;error-rate&quot; and &quot;error-file&quot; but only apply the settings to NBD zero requests.</dd> 
<dt><b>error-extents</b>, <b>error-extents-rate</b>, <b>error-extents-file</b>.</dt> 
<dd>(nbdkit ≥ 1.12) <p>Same as &quot;error&quot;, &quot;error-rate&quot; and &quot;error-file&quot; but only apply the settings to NBD block status requests to read extents.</p> </dd> 
<dt><b>error-cache</b>, <b>error-cache-rate</b>, <b>error-cache-file</b>.</dt> 
<dd>(nbdkit ≥ 1.14) <p>Same as &quot;error&quot;, &quot;error-rate&quot; and &quot;error-file&quot; but only apply the settings to NBD cache requests.</p> </dd>
</dl> <h2>NOTES</h2> <h3>Peculiar debug output</h3>
<p>If you are looking at the debugging output (using &quot;nbdkit -f -v&quot;) references to the name of this filter show up as &quot;error-inject:&quot;, and such lines indicate that the filter is not altering output, for example:</p>

<pre> nbdkit: file.9: debug: error-inject: pread count=1024 offset=0 flags=0x0
</pre>
<p>Conversely, references to the string &quot;error:&quot; occur when the <b>nbdkit_error</b>(3) API was used, including when this filter injects an error, as in:</p>

<pre> nbdkit: file.4: error: injecting ENOSPC error into pwrite
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-error-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-error-filter&quot; first appeared in nbdkit 1.6.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-evil-filter</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-full-plugin</b>(1), <b>nbdkit-readonly-filter</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit-retry-request-filter</b>(1), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
