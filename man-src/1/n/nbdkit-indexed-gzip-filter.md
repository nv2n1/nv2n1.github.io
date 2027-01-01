---
title: "nbdkit-indexed-gzip-filter(1)"
name: "nbdkit-indexed-gzip-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-indexed-gzip-filter/"
description: "nbdkit-indexed-gzip-filter – access .gz contents efficiently"
---

<p>nbdkit-indexed-gzip-filter – access .gz contents efficiently</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=indexed-gzip PLUGIN gzip-index-path=PATH
                                     [gzip-index-span=SIZE]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-indexed-gzip-filter&quot; is a filter for nbdkit that provides fast and efficient random-access to gzip-compressed data.</p>
<p>The standard <b>nbdkit-gzip-filter</b>(1) decompresses the entire archive to a temporary file, which means you need to have enough storage or memory to store the complete uncompressed input.</p>
<p>With this filter, the entire archive still needs to be decompressed once, but only an index file needs to be stored in storage or memory, which (depending on user-specified distance between index points) may be 0.3% to 3% of the size of the uncompressed archive.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>gzip-index-path=</b>PATH</dt> 
<dd>Path to the complete gzip index file (created if it doesn't exist, reused if it does). <p>This parameter is required.</p> </dd> 
<dt><b>gzip-index-span=</b>SIZE</dt> 
<dd>Number of bytes between index points. Eg. 1M, 10M etc. (default: 1MB) <p>A span of 10M produces an index file of eg, ~0.3% of uncompressed input</p> <p>A span of 1M produces an index file of eg, ~3% of uncompressed input.</p> <p>Smaller span improves random-access performance, since on average it means fewer bytes to decompress until reaching the requested byte (with the trade-off of a larger index file).</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-indexed-gzip-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>nbdkit-indexed-gzip-filter first appeared in nbdkit 1.46.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-gzip-filter</b>(1)</p> <h2>AUTHORS</h2>
<p>Shasheen Ediriweera</p>
<p>Mark Adler</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Shasheen Ediriweera</p>
<p>Copyright (C) 2005, 2012, 2018, 2023, 2024 Mark Adler</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
