---
title: "nbdkit-count-filter(1)"
name: "nbdkit-count-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-count-filter/"
description: "nbdkit-count-filter – count bytes read, written, zeroed and trimmed"
---

<p>nbdkit-count-filter – count bytes read, written, zeroed and trimmed</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit -fv --filter=count plugin</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-count-filter&quot; is a filter for <b>nbdkit</b>(1) that simply counts the number of bytes that are read, written, zeroed and trimmed, and reports this number in debugging output when the filter is unloaded (usually when nbdkit exits). The filter output can only be seen when debugging is enabled (<i>-v</i>) which usually implies using the foreground (<i>-f</i>) option as well.</p>
<p>This is a very simple and lightweight filter. For much more comprehensive stats and logging of operations, use <b>nbdkit-stats-filter</b>(1) or <b>nbdkit-log-filter</b>(1) instead.</p> <h2>EXAMPLE</h2>
<pre> $ nbdkit -fv null 4k --filter=count \
          --run 'nbdsh -u &quot;$uri&quot; -c &quot;h.pread(4096,0)&quot;'
 [lots of output]
 nbdkit: debug: null: unload plugin
 nbdkit: debug: count: unload filter
 nbdkit: debug: count bytes: read 4096, written 0, zeroed 0, trimmed 0
</pre> <h2>PARAMETERS</h2>
<p>There are no parameters specific to this filter. All parameters are passed through to the underlying plugin.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-count-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-count-filter&quot; first appeared in nbdkit 1.46.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-log-filter</b>(1), <b>nbdkit-stats-filter</b>(1), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
