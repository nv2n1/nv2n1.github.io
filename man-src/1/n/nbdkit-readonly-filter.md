---
title: "nbdkit-readonly-filter(1)"
name: "nbdkit-readonly-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-readonly-filter/"
description: "nbdkit-readonly-filter – switch a plugin between read-only and writable"
---

<p>nbdkit-readonly-filter – switch a plugin between read-only and writable</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=readonly PLUGIN
 nbdkit --filter=readonly PLUGIN readonly-file=/tmp/ro</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-readonly-filter&quot; is an nbdkit filter that has two modes:</p>
<ul> <li>When the &quot;readonly-file&quot; parameter is <b>not</b> used, make the underlying plugin completely read-only. This is similar to using the nbdkit <i>-r</i> option on the command line.</li> <li>When the &quot;readonly-file&quot; parameter is used, make the underlying plugin read-only when that file is present on disk, but leave it writable when the file is not present (or if the file is deleted). This way you can switch a plugin between being writable and write-protected at run time.</li>
</ul>
<p>Trying to write to the filter when the filter is enforcing read-only mode will cause &quot;EPERM&quot; (&quot;Operation not permitted&quot;) to be returned to the client.</p>
<p><b>nbdkit-protect-filter</b>(1) is a related filter which can write-protect parts of a plugin (eg only the boot sector). <b>nbdkit-error-filter</b>(1) is another filter which can be used for the same purpose as this filter but is more complicated to use. See also the <i>-r</i> option described in the <b>nbdkit</b>(1) manual.</p> <h2>EXAMPLE</h2>
<p>Make a disk read-only 60 seconds after nbdkit is started:</p>

<pre> rm -f /tmp/ro
 nbdkit --filter=readonly file disk.img readonly-file=/tmp/ro
 sleep 60; touch /tmp/ro
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt><b>readonly-file=</b>PATHNAME</dt> 
<dd>If this parameter is used, the filter makes the underlying plugin read-only when <i>PATHNAME</i> exists, otherwise the plugin is writable as usual. <p>If this parameter is not used, the filter always makes the underlying plugin read-only.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-readonly-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-readonly-filter&quot; first appeared in nbdkit 1.38.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-error-filter</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-full-plugin</b>(1), <b>nbdkit-protect-filter</b>(1), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
