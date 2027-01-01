---
title: "nbdkit-rotational-filter(1)"
name: "nbdkit-rotational-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-rotational-filter/"
description: "nbdkit-rotational-filter – set if a plugin is rotational or not"
---

<p>nbdkit-rotational-filter – set if a plugin is rotational or not</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=rotational PLUGIN [rotational=true|false]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-rotational-filter&quot; is a filter for <b>nbdkit</b>(1) which lets you change the rotational property of a plugin.</p>
<p>The rotational property is a boolean flag which hints to the client whether the plugin behaves like a spinning disk (if rotational is true) or like a solid state disk or RAM (if rotational is false). If a disk is rotational, then the client may attempt to schedule disk accesses to reduce seek times using the elevator algorithm (https://en.wikipedia.org/wiki/Elevator_algorithm).</p>
<p>Adding this filter without using the &quot;rotational&quot; parameter forces the plugin to advertise that it is rotational. You can explicitly set the rotational property by using &quot;rotational=true&quot; or &quot;rotational=false&quot;.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>rotational=true</b></dt> 
<dd>Set the rotational property, indicating that the plugin behaves like a spinning disk. This is the default when you enable this filter.</dd> 
<dt><b>rotational=false</b></dt> 
<dd>Clear the rotational property, indicating that the plugin behaves like a solid state disk or RAM.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-rotational-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-rotational-filter&quot; first appeared in nbdkit 1.40.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-readonly-filter</b>(1), <b>nbdkit-spinning-filter</b>(1), <b>nbdinfo</b>(1), <b>nbdkit-filter</b>(3), https://en.wikipedia.org/wiki/Elevator_algorithm.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
