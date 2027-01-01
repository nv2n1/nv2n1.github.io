---
title: "nbdkit-rate-filter(1)"
name: "nbdkit-rate-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-rate-filter/"
description: "nbdkit-rate-filter – limit bandwidth by connection or server"
---

<p>nbdkit-rate-filter – limit bandwidth by connection or server</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=rate PLUGIN [PLUGIN-ARGS...]
                      [rate=BITSPERSEC]
                      [connection-rate=BITSPERSEC]
                      [rate-file=FILENAME]
                      [connection-rate-file=FILENAME]
                      [burstiness=SECS]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-rate-filter&quot; is a filter that limits the bandwidth that can be used by the server. Limits can be applied per connection and/or for the server as a whole.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>nbdkit --filter=rate memory 64M rate=1M</dt> 
<dd>Create a 64M RAM disk and limit server bandwidth as a whole to a maximum of 1 Mbps (megabit per second).</dd> 
<dt>nbdkit --filter=rate memory 64M connection-rate=50K</dt> 
<dd>Limit each connection to 50 Kbps (kilobits per second). However as there is no limit to the number of simultaneous connections this does not limit overall server bandwidth.</dd> 
<dt>nbdkit --filter=rate memory 64M connection-rate=50K rate=1M</dt> 
<dd>Limit each connection to 50 Kbps. Additionally the total bandwidth across all connections to the server is limited to 1 Mbps.</dd> 
<dt>nbdkit --filter=rate memory 64M rate=1M rate-file=/tmp/rate</dt> 
<dd>Initially limit bandwidth to 1 Mbps. While the server is running the rate can be adjusted dynamically by writing a different rate into <i>/tmp/rate</i>.</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><b>connection-rate=</b>BITSPERSEC</dt> 
<dd>Limit each connection to &quot;BITSPERSEC&quot;.</dd> 
<dt><b>rate=</b>BITSPERSEC</dt> 
<dd>Limit total bandwidth across all connections to &quot;BITSPERSEC&quot;.</dd> 
<dt><b>connection-rate-file=</b>FILENAME</dt> 
 
<dt><b>rate-file=</b>FILENAME</dt> 
<dd>Adjust the per-connection or total bandwidth dynamically by writing &quot;BITSPERSEC&quot; into &quot;FILENAME&quot;. See &quot;DYNAMIC ADJUSTMENT&quot; below.</dd> 
<dt><b>burstiness=</b>SECS</dt> 
<dd>Control the bucket capacity, expressed as a length of time in &quot;rate-equivalent seconds&quot; that the client is allowed to burst for after a period of inactivity. The default is 2.0 seconds. It's not recommended to set this smaller than the default.</dd>
</dl>
<p>&quot;BITSPERSEC&quot; can be specified as a simple number, or you can use a number followed by &quot;K&quot;, &quot;M&quot; etc to mean kilobits, megabits and so on.</p> <h2>DYNAMIC ADJUSTMENT</h2>
<p>Using the &quot;connection-rate-file&quot; or &quot;rate-file&quot; parameters you can dynamically adjust the bandwidth while the server is running.</p>
<p>If the file is not present when the server starts up then the initial rate is taken from the associated &quot;connection-rate&quot; or &quot;rate&quot; parameter (or if that is not present, then it is unlimited). If the file is deleted while the server is running then the last rate read from the file continues to be used.</p>
<p>The file should be updated atomically (eg. create a new file, then rename or <b><a href="/docs/linux/man/1-mv/">mv</a></b>(1) the new file over the old file).</p>
<p>There will be a short delay between the file being updated and the new rate coming into effect.</p> <h2>NOTES</h2>
<p>You can specify &quot;rate&quot; and &quot;connection-rate&quot; on their own or together. If you specify neither, the filter is turned off.</p>
<p>The rate filter approximates the bandwidth used by the NBD protocol on the wire. Some operations such as zeroing and trimming are effectively free (because only a tiny NBD message is sent over the network) and so do not count against the bandwidth limit. NBD and TCP protocol overhead is not included, so you may find that other tools such as <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8) and <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) give more accurate results.</p>
<p>There are separate bandwidth limits for read and write (ie. download and upload to the server).</p>
<p>If the size of requests made by your client is much larger than the rate limit then you can see long, lumpy sleeps in this filter. In the future we may modify the filter to break up large requests automatically in order to limit the length of sleeps. Placing the <b>nbdkit-blocksize-filter</b>(1) in front of this filter, or adjusting &quot;burstiness&quot; upwards may help.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-rate-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-rate-filter&quot; first appeared in nbdkit 1.12.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-blocksize-filter</b>(1), <b>nbdkit-delay-filter</b>(1), <b>nbdkit-exitlast-filter</b>(1), <b>nbdkit-exitwhen-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-pause-filter</b>(1), <b>nbdkit-spinning-filter</b>(1), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
