---
title: "nbdkit-ddrescue-filter(1)"
name: "nbdkit-ddrescue-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-ddrescue-filter/"
description: "nbdkit-ddrescue-filter – nbdkit filter for serving from ddrescue dump"
---

<p>nbdkit-ddrescue-filter – nbdkit filter for serving from ddrescue dump</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=ddrescue plugin [plugin-args...]
                                 ddrescue-mapfile=file.map
 nbdkit --filter=ddrescue file file=file.img ddrescue-mapfile=file.map
                               [plugin-args...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-ddrescue-filter&quot; is a filter for <b>nbdkit</b>(1) which overlays bad blocks according to a GNU <b><a href="/docs/linux/man/1-ddrescue/">ddrescue</a></b>(1) mapfile. This is mainly useful for testing disk images recovered with ddrescue, to detect which files or filesystem structures are impacted, or attempting fsck on them.</p>
<p>Note that the current implementation is read-only.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Expose a rescued disk image with detected bad sectors:</dt> 
<dd> <pre> nbdkit --filter=ddrescue file file=disk.img ddrescue-mapfile=disk.map
    </pre> <p>The above command serves the disk image disk.img and maps the bad sectors listed in disk.img so that read attempts on them do not return a valid block full of zeroes.</p> </dd>
</dl> <h2>PARAMETERS</h2>
<p>The &quot;ddrescue-mapfile&quot; parameter must point to a valid GNU ddrescue mapfile.</p> <h2>DATA FORMAT</h2>
<p>The file pointed to by the &quot;ddrescue-mapfile&quot; parameter should conform to the format of a GNU <b><a href="/docs/linux/man/1-ddrescue/">ddrescue</a></b>(1) mapfile.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-ddrescue-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-ddrescue-filter&quot; first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-ddrescue/">ddrescue</a></b>(1), https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html.</p> <h2>AUTHORS</h2>
<p>François Revol</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 François Revol</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
