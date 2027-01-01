---
title: "nbdkit-time-limit-filter(1)"
name: "nbdkit-time-limit-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-time-limit-filter/"
description: "nbdkit-time-limit-filter – set an overall time limit for each connection"
---

<p>nbdkit-time-limit-filter – set an overall time limit for each connection</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=time-limit PLUGIN [time-limit=TIME]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-time-limit-filter&quot; is an <b>nbdkit</b>(1) filter that sets an overall limit on the length of time that a client may be connected for. After this time limit is exceeded, client commands are rejected and we attempt to disconnect the client.</p>
<p><b>Note:</b> because of current limitations in the filter API, a client can hold an idle connection open for longer than the time limit. The time limit is only enforced when the client sends a command to the server.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>time-limit=</b>TIME</dt> 
<dd>Limit the length of a connection to &quot;TIME&quot; seconds. You can also use other formats as specified in <b>nbdkit_parse_delay</b>(3). <p>The default is 60 seconds.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-time-limit-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-time-limit-filter&quot; first appeared in nbdkit 1.42.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1) <i>--timeout</i> parameter, <b>nbdkit-exitlast-filter</b>(1), <b>nbdkit-exitwhen-filter</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-noparallel-filter</b>(1), <b>nbdkit-rate-filter</b>(1), <b>nbdkit_disconnect</b>(3), <b>nbdkit_parse_delay</b>(3), <b>nbdkit-filter</b>(3), <b>nbdkit-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
