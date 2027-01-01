---
title: "nbdkit-exitlast-filter(1)"
name: "nbdkit-exitlast-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-exitlast-filter/"
description: "nbdkit-exitlast-filter – exit on last client connection"
---

<p>nbdkit-exitlast-filter – exit on last client connection</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=exitlast PLUGIN</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-exitlast-filter&quot; is an nbdkit filter that causes nbdkit to exit when there are no more client connections. Note that it doesn't exit before the first client connection.</p>
<p>One use for this is in combination with a superserver, to save resources when nbdkit is not in use (see <b>nbdkit-service</b>(1)). Another use is to ensure nbdkit exits after the client has finished (but see also <b>nbdkit-captive</b>(1) for other ways to do this).</p>
<p>To exit when an event occurs, try <b>nbdkit-exitwhen-filter</b>(1).</p> <h2>PARAMETERS</h2>
<p>There are no parameters specific to nbdkit-exitlast-filter. Any parameters are passed through to and processed by the underlying plugin in the normal way.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-exitlast-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-exitlast-filter&quot; first appeared in nbdkit 1.20.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-exitwhen-filter</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-rate-filter</b>(1), <b>nbdkit-time-limit-filter</b>(1), <b>nbdkit-captive</b>(1), <b>nbdkit-service</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
