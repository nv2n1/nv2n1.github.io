---
title: "nbdkit-spinning-filter(1)"
name: "nbdkit-spinning-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-spinning-filter/"
description: "nbdkit-spinning-filter – add seek delays to simulate a spinning hard disk"
---

<p>nbdkit-spinning-filter – add seek delays to simulate a spinning hard disk</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=spinning PLUGIN [heads=N] [separate-heads=true|false]
                                 [max-seek-time=N] [half-seek-time=N]
                                 [min-seek-time=N]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-spinning-filter&quot; is a filter for <b>nbdkit</b>(1) which adds seek delays to simulate a spinning hard disk with a mechanical arm and head. You can use this to test the NBD rotational property.</p>
<p>In the default configuration this filter simulates a disk with one head. Accesses which are close to the current position of this head have a very small delay. Accesses which are far away suffer increasingly larger delays as the simulated head seeks to that position on the disk. Each access moves the simulated position of the head.</p>
<p>For example to turn <b>nbdkit-memory-plugin</b>(1) (a RAM disk) into something which behaves more like a spinning disk:</p>

<pre> nbdkit --filter=spinning memory 1G
</pre> <h3>Multiple heads</h3>
<p>You can control the number of heads and whether they can move independently or not. Setting &quot;heads=4&quot; and &quot;separate-heads=false&quot; simulates a disk with a single mechanical arm, two platters and four heads. From the point of view of logical blocks this looks like the following, where the heads move in tandem over 4 equally spaced sections of the disk:</p>

<pre>                         arm
                          │                       head
      ┌────────────┬──────┴─────┬────────────┐  ↙
      ⇓            ⇓            ⇓            ⇓
 ┌─────────────────────────────────────────────────┐
 └─────────────────────────────────────────────────┘
</pre>
<p>In this mode, requests are serialized waiting for the arm to move even if the requests are for different heads (as happens on a real disk).</p>
<p>Using &quot;separate-heads=true&quot; simulates heads which move on independent arms (but each head is still confined to its quarter of the disk):</p>

<pre>                            range of movement for 4ᵗʰ arm/head
                                     ┌──────┴─────┐
    ⇓                 ⇓    ⇓            ⇓
 ┌─────────────────────────────────────────────────┐
 └─────────────────────────────────────────────────┘
</pre>
<p>In this mode, requests may operate in parallel if they are handled by different heads.</p> <h3>The rotational property</h3>
<p>The rotational property is a boolean flag in the NBD protocol which hints to the client whether the plugin behaves like a spinning disk (if rotational is true) or like a solid state disk or RAM (if rotational is false).</p>
<p>This filter always advertises the rotational property, because it behaves like a spinning disk.</p>
<p>Well-behaved NBD clients should observe this property and adjust their behaviour, for instance by scheduling disk accesses to reduce seeking.</p>
<p>You can place <b>nbdkit-rotational-filter</b>(1) in front of this filter if you want to simulate what happens with a spinning disk which does not advertise the property correctly:</p>

<pre> nbdkit --filter=rotational --filter=spinning PLUGIN rotational=false
</pre>
<p>Use <b>nbdinfo</b>(1) to examine the rotational property of an NBD server.</p> <h3>Seek times</h3>
<p>By default, seeks to adjacent tracks take 10 milliseconds, seeking from the first sector to the last sector of the disk takes ½ second, and seeking half way across the disk takes 0.2 seconds (so the curve of seek times is mildly quadratic). Note these seek times are at least an order of magnitude larger than a typical hard disk, in order to exaggerate the effect for testing purposes.</p>
<p>You can adjust the time taken to seek across the whole disk (&quot;max-seek-time&quot;), across half of the disk (&quot;half-seek-time&quot;), and from one track to an adjacent track (&quot;min-seek-time&quot;) in order to change this curve. For example, setting &quot;half-seek-time=500ms max-seek-time=1000ms&quot; will make seek times twice as slow as the default and approximately linear with distance.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>heads=</b>N</dt> 
<dd>Set the number of simulated heads to &quot;N&quot; (default is 1).</dd> 
<dt><b>separate-heads=true</b></dt> 
 
<dt><b>separate-heads=false</b></dt> 
<dd>Simulate separate, independently moving heads (true), or heads connected together on a single arm (false). See the description above. The default is &quot;false&quot;.</dd> 
<dt><b>min-seek-time=</b>N</dt> 
 
<dt><b>half-seek-time=</b>N</dt> 
 
<dt><b>max-seek-time=</b>N</dt> 
<dd>Adjust the time taken to seek to an adjacent track, seek across half of the disk, and seek across the whole disk. All numbers are in seconds. The defaults are &quot;min-seek-time=10ms&quot;, &quot;half-seek-time=200ms&quot; and &quot;max-seek-time=500ms&quot;. <p>See <b>nbdkit_parse_delay</b>(3) for the precise format of these parameters.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-spinning-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-spinning-filter&quot; first appeared in nbdkit 1.40.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-delay-filter</b>(1), <b>nbdkit-rate-filter</b>(1), <b>nbdkit-rotational-filter</b>(1), <b>nbdkit-memory-plugin</b>(1), <b>nbdinfo</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit_parse_delay</b>(3), https://en.wikipedia.org/wiki/Hard_disk_drive, https://en.wikipedia.org/wiki/Hard_disk_drive_performance_characteristics, https://blog.stuffedcow.net/2019/09/hard-disk-geometry-microbenchmarking/</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
