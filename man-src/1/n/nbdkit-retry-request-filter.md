---
title: "nbdkit-retry-request-filter(1)"
name: "nbdkit-retry-request-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-retry-request-filter/"
description: "nbdkit-retry-request-filter – retry single requests on error"
---

<p>nbdkit-retry-request-filter – retry single requests on error</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=retry-request PLUGIN
                   [retry-request-retries=N] [retry-request-delay=N]
                   [retry-request-open=false]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-retry-request-filter&quot; is a filter for nbdkit that transparently retries single requests if they fail. This is useful for plugins that are not completely reliable or have random behaviour. For example <b>nbdkit-curl-plugin</b>(1) might behave this way if pointed at a load balancer which sometimes redirects to a web server that is not responsive.</p>
<p>An alternative filter with different trade-offs is <b>nbdkit-retry-filter</b>(1). That filter is more heavyweight because it always reopens the whole plugin connection on failure.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>retry-request-retries=</b>N</dt> 
<dd>The number of times any single request will be retried before we give up and fail the operation. The default is 2.</dd> 
<dt><b>retry-request-delay=</b>DELAY</dt> 
<dd>The time to wait before retrying. The default is 2 seconds. Any format supported by <b>nbdkit_parse_delay</b>(3) is allowed here.</dd> 
<dt><b>retry-request-open=false</b></dt> 
<dd>If set to false, do not retry opening the plugin. The default is to treat plugin open in the same way as other requests.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-retry-request-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-retry-filter&quot; first appeared in nbdkit 1.30.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-readahead-filter</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit_parse_delay</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
