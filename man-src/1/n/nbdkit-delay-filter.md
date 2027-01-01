---
title: "nbdkit-delay-filter(1)"
name: "nbdkit-delay-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-delay-filter/"
description: "nbdkit-delay-filter – nbdkit delay filter"
---

<p>nbdkit-delay-filter – nbdkit delay filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=delay plugin [plugin-args ...]
          delay-read=DELAY
          delay-write=DELAY
          delay-zero=DELAY
          delay-trim=DELAY
          delay-extents=DELAY
          delay-cache=DELAY
          delay-open=DELAY
          delay-close=DELAY
          delay-fast-zero=BOOL
          delay-trigger=FILENAME
 nbdkit --filter=delay plugin rdelay=DELAY wdelay=DELAY [plugin-args...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-delay-filter&quot; is a filter for <b>nbdkit</b>(1) that delays read and write requests. This is used to simulate a slow or remote server, or to test certain kinds of race conditions in Linux. To limit server bandwidth use <b>nbdkit-rate-filter</b>(1) instead. To simulate a spinning disk see <b>nbdkit-spinning-filter</b>(1).</p> <h2>EXAMPLES</h2>
<p>Delays reads and writes by 100ms:</p>

<pre> nbdkit --filter=delay file disk.img rdelay=100ms wdelay=100ms
</pre>
<p>Delay only zero operations by 1 second, nothing else is affected:</p>

<pre> nbdkit --filter=delay file disk.img delay-zero=1
</pre> <h2>DELAY FORMAT</h2>
<p>In nbdkit ≥ 1.40, <b>nbdkit_parse_delay</b>(3) is used to parse the delay parameters, so a wide variety of formats are accepted, such as:</p>
<dl> 
<dt>delay-read=1.5</dt> 
 
<dt>delay-write=100ms</dt> 
 
<dt>delay-zero=1.2μs</dt> 
 
<dt>delay-trim=1000ns</dt> 

</dl>
<p>In nbdkit ≤ 1.38, only a whole number of seconds, or a whole number of milliseconds (if suffixed by &quot;ms&quot;) were allowed.</p> <h2>TRIGGERED DELAYS</h2>
<p>Using the &quot;delay-trigger=FILENAME&quot; option, you can disable this filter until the named <i>FILENAME</i> is created. If the file is deleted, then the filter is disabled again. This allows you to boot up a virtual machine before turning on delays.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>delay-cache=</b>DELAY</dt> 
<dd>(nbdkit ≥ 1.14) <p>Delay advisory cache operations by &quot;DELAY&quot;.</p> </dd> 
<dt><b>delay-close=</b>DELAY</dt> 
<dd>(nbdkit ≥ 1.28) <p>Delay close (client disconnection) by &quot;DELAY&quot;. This can also cause server shutdown to be delayed if clients are connected at the time. This only affects clients that gracefully disconnect (using &quot;NBD_CMD_DISC&quot; / libnbd function <b>nbd_shutdown</b>(3)). Clients that abruptly disconnect from the server cannot be delayed.</p> </dd> 
<dt><b>delay-extents=</b>DELAY</dt> 
<dd>(nbdkit ≥ 1.12) <p>Delay block status (extents) operations by &quot;DELAY&quot;.</p> </dd> 
<dt><b>delay-fast-zero=</b>BOOL</dt> 
<dd>(nbdkit ≥ 1.16) <p>The NBD specification documents an extension called fast zero, in which the client may request that a server should reply with &quot;ENOTSUP&quot; as soon as possible if the zero operation offers no real speedup over a corresponding write. By default, this parameter is true, and fast zero requests are serviced by the plugin after the same delay as any other zero request; but setting this parameter to false instantly fails a fast zero response without waiting for or consulting the plugin.</p> </dd> 
<dt><b>delay-open=</b>DELAY</dt> 
<dd>(nbdkit ≥ 1.28) <p>Delay open (client connection) by &quot;DELAY&quot;.</p> </dd> 
<dt><b>delay-read=</b>DELAY</dt> 
 
<dt><b>rdelay=</b>DELAY</dt> 
<dd>Delay read operations by &quot;DELAY&quot;. <p>The two forms &quot;delay-read&quot; and &quot;rdelay&quot; work identically.</p> </dd> 
<dt><b>delay-trigger=</b>FILENAME</dt> 
<dd>(nbdkit ≥ 1.46) <p>If this option is used, the filter is only enabled when the file called <i>FILENAME</i> exists. Therefore this file may be created and deleted while nbdkit is running to enable and disable delays.</p> </dd> 
<dt><b>delay-trim=</b>DELAY</dt> 
<dd>(nbdkit ≥ 1.10) <p>Delay trim/discard operations by &quot;DELAY&quot;.</p> </dd> 
<dt><b>delay-write=</b>DELAY</dt> 
<dd>Delay write operations by &quot;DELAY&quot;.</dd> 
<dt><b>delay-zero=</b>DELAY</dt> 
<dd>(nbdkit ≥ 1.10) <p>Delay zero operations by &quot;DELAY&quot;. See also the &quot;delay-fast-zero&quot; option.</p> </dd> 
<dt><b>wdelay=</b>DELAY</dt> 
<dd>Delay write, zero and trim operations by &quot;DELAY&quot;. (This is the same as setting &quot;delay-write&quot;, &quot;delay-zero&quot; and &quot;delay-trim&quot; options together.)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-delay-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-delay-filter&quot; first appeared in nbdkit 1.2, based on earlier &quot;rdelay&quot; and &quot;wdelay&quot; options in <b>nbdkit-file-plugin</b>(1).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-pause-filter</b>(1), <b>nbdkit-rate-filter</b>(1), <b>nbdkit-spinning-filter</b>(1), <b>nbdkit_parse_delay</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
