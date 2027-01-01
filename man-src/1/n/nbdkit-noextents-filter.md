---
title: "nbdkit-noextents-filter(1)"
name: "nbdkit-noextents-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-noextents-filter/"
description: "nbdkit-noextents-filter – disable extents in the underlying plugin"
---

<p>nbdkit-noextents-filter – disable extents in the underlying plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=noextents plugin</code></pre><h2>DESCRIPTION</h2>
<p>“Extents” are a feature of the NBD protocol / nbdkit which allow the client to detect sparse regions of the underlying disk. &quot;nbdkit-noextents-filter&quot; disables this so that the plugin appears to be fully allocated, at least to a client that requests structured replies. It is also possible to use the <i>--no-meta-contexts</i> or <i>--no-sr</i> options to nbdkit to prevent the client from negotiating extents at all, but that is accompanied by more side effects than this filter.</p>
<p>This filter can be useful when combined with <b>nbdkit-file-plugin</b>(1) serving a file from a file system known to have poor <a href="/docs/linux/man/2-lseek/">lseek</a>(2) performance (&quot;tmpfs&quot; is known to be one such system).</p> <h2>PARAMETERS</h2>
<p>There are no parameters specific to nbdkit-noextents-filter. Any parameters are passed through to and processed by the underlying plugin in the normal way.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-noextents-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-noextents-filter&quot; first appeared in nbdkit 1.14.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-extentlist-filter</b>(1), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-multi-conn-filter</b>(1), <b>nbdkit-nocache-filter</b>(1), <b>nbdkit-noparallel-filter</b>(1), <b>nbdkit-nozero-filter</b>(1), <b>nbdkit-file-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
