---
title: "nbdkit-example4-plugin(1)"
name: "nbdkit-example4-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-example4-plugin/"
description: "nbdkit-example4-plugin – example nbdkit plugin written in Perl"
---

<p>nbdkit-example4-plugin – example nbdkit plugin written in Perl</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit example4 size=&lt;N&gt;</code></pre><h2>EXAMPLE</h2>
<pre> nbdkit example4 size=1048576
 guestfish -a nbd://localhost
</pre> <h2>DESCRIPTION</h2>
<p>&quot;nbdkit-example4-plugin&quot; is an example <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) plugin written in Perl.</p>
<p>The &quot;size=N&quot; parameter is required. It specifies the disk size in bytes. A single disk image, initially all zeroes, is created and can be read and written by all clients. When nbdkit shuts down the disk image is thrown away.</p>
<p>Mainly this is useful for testing and as an example of nbdkit plugins written in Perl. You should also read <b>nbdkit-plugin</b>(3) and <b>nbdkit-perl-plugin</b>(3). Note that nbdkit plugins may be written in C or other scripting languages.</p> <h2>VERSION</h2>
<p>&quot;nbdkit-example4-plugin&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p>https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/example4/example4.pl, <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-perl-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
