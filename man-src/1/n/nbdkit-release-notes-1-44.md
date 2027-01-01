---
title: "nbdkit-release-notes-1.44(1)"
name: "nbdkit-release-notes-1-44"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-44/"
description: "nbdkit-release-notes-1.44 – release notes for nbdkit 1.44"
---

<p>nbdkit-release-notes-1.44 – release notes for nbdkit 1.44</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.44. This describes the major changes since 1.42.</p>
<p>nbdkit 1.44.0 was released on <b>1 July 2025</b>.</p> <h3>Security</h3>
<p>Fix off-by-one for maximum block_status length (CVE-2025-47711), and a 32-bit overflow in extents handling (CVE-2025-47712) (reported by Nikolay Ivanets and Eric Blake, and fixed by Eric Blake).</p>
<p>Thread-local storage is now used when printing certain protocol messages in verbose mode, which avoids possible output corruption. Since these messages were generated based on untrusted client input, the existing code was examined to see if this could have been exploitable, but it is not thought so. Nevertheless the fix was backported to stable version 1.42.2 and updating is recommended.</p>
<p>See <b>nbdkit-security</b>(1) for past security issues.</p> <h3>Plugins</h3>
<p>New <b>nbdkit-nfs-plugin</b>(1) which allows access to disk images stored on NFS servers (thanks Ronnie Sahlberg).</p>
<p><b>nbdkit-file-plugin</b>(1) is now much more careful about checking for errors from certain Linux system calls that we previously thought were just advisory (thanks Eric Sandeen, Dave Chinner).</p>
<p><b>nbdkit-file-plugin</b>(1) can now trim LVM thin block devices (thanks Germano Veit Michel, Eric Blake).</p>
<p><b>nbdkit-curl-plugin</b>(1) adds new &quot;proxy-cafile&quot; and &quot;proxy-capath&quot; parameters (Adi Aloni).</p>
<p><b>nbdkit-vddk-plugin</b>(1) adds a new &quot;export&quot; parameter which allows the client to choose which file to serve via the NBD protocol export name. This plugin has also been optimized so that querying extent information no longer slows down reads. Debugging information has also be improved, and we can now track the time taken to run asynchronous commands.</p>
<p><b>nbdkit-info-plugin</b>(1) adds a new &quot;mode=version&quot; method.</p>
<p><b>nbdkit-torrent-plugin</b>(1) now supports prefetching. This plugin now also generates additional information in <i>--dump-plugin</i> output.</p>
<p><b>nbdkit-data-plugin</b>(1) allows @offset to use scaling suffixes, eg. @4M to move the offset to 4194304 (Eric Blake).</p> <h3>Filters</h3>
<p>New <b>nbdkit-openonce-filter</b>(1) which can be used to open the underlying plugin once, sharing the plugin across connections.</p>
<p><i>nbdkit-cacheextents-filter has been deprecated</i>, and is expected to be removed in nbdkit 1.46.</p>
<p><b>nbdkit-cow-filter</b>(1) now understands that the NBD protocol export name causes multiple disk images to be exported, and correctly creates an overlay per export. (See also &quot;Documentation&quot; below.)</p>
<p><b>nbdkit-ext2-filter</b>(1) now permits concurrent client connections (Eric Blake).</p>
<p><b>nbdkit-fua-filter</b>(1) adds a new &quot;flush-on-close=true&quot; flag which can be used to force a flush to persistent storage when the connection closes even if the client does not request one.</p>
<p><b>nbdkit-blocksize-policy-filter</b>(1) will now round unaligned extents from plugins. Also adjust &quot;blocksize-error-policy=error&quot; to allow access to the unaligned tail of the disk image, but at the same time add new &quot;blocksize-error-policy=strict-error&quot; mode which can be used to block that. (Eric Blake).</p> <h3>Language bindings</h3>
<p>Plugins written in Golang now issue a warning if <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) is called, since that will likely cause the plugin to break.</p>
<p>For the Rust plugin and Rust examples, clippy warnings are now only enabled if the &quot;./configure --enable-gcc-warnings&quot; build option is used.</p> <h3>Server</h3>
<p>New <i>--log=/path</i> option allowing error logging to be sent to a file. Also new <i>--log=default</i> option which just directs logging to the default output (the same as if <i>--log</i> is not used at all).</p> <h3>API</h3>
<p>The filter API (which is not part of our API promise) changes the &quot;.thread_model&quot; call, allowing the current thread model to be changed conditionally based on what the plugin sets it to.</p> <h3>Documentation</h3>
<p>Filters which are &quot;export-safe&quot; — that is, they correctly handle the case where plugins serve different content depending on the NBD protocol export name — are now documented in &quot;EXPORT-SAFE FILTERS&quot; in <b>nbdkit-protocol</b>(1).</p>
<p>A common macro is used for all references in the documentation to magic parameters.</p> <h3>Tests</h3>
<p>The particularly long-running &quot;test-spinning-mkfs.sh&quot; test has been modified to finish more quickly.</p>
<p>Previously running the whole test suite would leave many <i>/tmp/nbdkitXXXXXX</i> temporary directories behind. These have been reduced although not quite eliminated.</p>
<p>New &quot;define&quot; function in <i>tests/functions.sh</i> which provides a simpler way to add inline plugins and scripts to tests, reducing concerns around quoting.</p>
<p>Several tests were modified to use the <i>--run</i> method to start the test client. This improves performance and reduces fragility of the tests.</p>
<p>Tests now use &quot;set -u&quot; (error if an undefined variable is used) to reduce a common cause of errors.</p> <h3>Build</h3>
<p>The &quot;./configure&quot; output has been beautified, which also helps to highlight problems when glancing at the output.</p>
<p>Fix build issues with GCC 15.</p>
<p>Allow User Statically Defined Tracing (USDT) probes to be added into the server. Few actual probes are added so far, but the build system has been modified to allow it.</p>
<p><b>nbdkit-vddk-plugin</b>(1) drops support for VDDK 6.5, so the minimum required version is now VDDK ≥ 6.7. Support for VDDK 9.0.0.0 has been added.</p>
<p>Builds on clang were complaining about unused <i>-pthread</i> option. This warning has been fixed (Eric Blake).</p> <h3>Internals</h3>
<p>In Python code, remove unnecessary &quot;global&quot; statements (thanks Nir Soffer).</p>
<p><b>nbdkit-file-plugin</b>(1) now produces more detailed information in error messages, particularly about the file being accessed and the offset and size of the request that failed.</p>
<p>In debug mode, when the server starts up it prints a debug message summarising the flow of request processing through filters and the plugin, making this easier to understand.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.44:</p>
<dl> 
<dt>Adi Aloni</dt> 
 
<dt>Daniel P. Berrangé</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
