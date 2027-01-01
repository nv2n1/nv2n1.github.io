---
title: "nbdkit-release-notes-1.32(1)"
name: "nbdkit-release-notes-1-32"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-32/"
description: "nbdkit-release-notes-1.32 – release notes for nbdkit 1.32"
---

<p>nbdkit-release-notes-1.32 – release notes for nbdkit 1.32</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.32. This describes the major changes since 1.30.</p>
<p>nbdkit 1.32.0 was released on <b>1 August 2022</b>.</p> <h3>Security</h3>
<p>There were no security issues found. All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p><b>nbdkit-ssh-plugin</b>(1) has new &quot;create=(true|false)&quot;, &quot;create-size&quot; and &quot;create-mode&quot; parameters to allow remote files to be created.</p>
<p><b>nbdkit-S3-plugin</b>(1) was largely rewritten and should have better performance and compatibility. It also supports splitting/concatenating multiple S3 objects into one virtual disk. (Nikolaus Rath)</p> <h3>Filters</h3>
<p>New <b>nbdkit-luks-filter</b>(1) allows you to open, read and write LUKSv1 disk images. It is compatible with qemu and dm-crypt.</p>
<p>New <b>nbdkit-scan-filter</b>(1) which simply scans across the disk issuing prefetches.</p>
<p><b>nbdkit-readahead-filter</b>(1) has been completely rewritten so now it uses prefetching from a parallel thread. The old readahead filter was deprecated, but if you are using it you should carefully read the new documentation because it may require changes.</p>
<p><b>nbdkit-stats-filter</b>(1) now summarises block size and alignment of requests (Nikolaus Rath).</p>
<p><b>nbdkit-blocksize-filter</b>(1) now handles parallel writes without losing writes because of overlapping read-modify-write cycles. If you are using the blocksize filter it is recommended to upgrade. (Eric Blake)</p>
<p><b>nbdkit-rate-filter</b>(1) has a new &quot;burstiness&quot; parameter allowing the bucket capacity to be adjusted, which helps with smoothing out large, lumpy client requests.</p> <h3>Language bindings</h3>
<p>Add &quot;nbdkit.parse_size()&quot; binding for Python (Nikolaus Rath).</p>
<p>Compatibility with OCaml 4.14.</p>
<p>Compatibility with Perl 5.36.</p> <h3>Server</h3>
<p>Add macOS (Darwin) support. See the relevant section in the top level <i>README.md</i> file.</p>
<p>kTLS should now work (transparently) when available in the kernel and GnuTLS. Use of kTLS will be indicated in debug output. (Daiki Ueno, František Krenželok)</p> <h3>Bug fixes</h3>
<p><b>nbdkit-sh-plugin</b>(3) now handles inline scripts correctly on non-glibc platforms (Martin Kletzander).</p>
<p>Catch the case where nbdkit ends up linked to OpenSSL (because of a transient dependency through GnuTLS) which broke <b>nbdkit-vddk-plugin</b>(1). For more details see https://bugzilla.redhat.com/2057490.</p>
<p>Fix memory leak in <b>nbdkit-python-plugin</b>(3) which would lead to large amounts of memory being leaked if your plugin implemented &quot;list_exports&quot; or &quot;extents&quot; callbacks (Eric Blake).</p>
<p>The <b>nbdkit-curl-plugin</b>(1) cookie/header scripts feature now generates an error properly if the shell script fails.</p>
<p>Fix further &quot;phone home&quot; messages in <b>nbdkit-vddk-plugin</b>(1) (thanks Ming Xie).</p>
<p>Improve error message from <b>nbdkit-vddk-plugin</b>(1) when the thumbprint parameter is wrong (Laszlo Ersek).</p>
<p>Fix &quot;NBDKIT_CACHE_EMULATE&quot; and &quot;NBDKIT_ZERO_EMULATE&quot; in filters. These could cause assertion failures before. (Eric Blake)</p>
<p>Fix <b>nbdkit-protect-filter</b>(1) test if dependencies are missing (thanks Jim Fehlig).</p>
<p>Fix a bounds error in <b>nbdkit-checkwrite-filter</b>(1).</p>
<p>The server will now fail and exit early if the <i>--tls-verify-peer</i> option is used on platforms which do not support it. Previously it would only fail when a client connected using TLS.</p>
<p>Various bugs found by Coverity were analysed and fixed (Eric Blake).</p> <h3>Documentation</h3>
<p>Document how to write plugins and filters in C++. This has always been possible, but was never documented before.</p>
<p>Document how to run nbdkit from inetd or xinetd superservers.</p>
<p>Fix how verbatim paragraphs in the documentation are rendered in HTML.</p>
<p>Document how to use nbdkit + TLS with <b>nbd-client</b>(1).</p> <h3>Tests</h3>
<p>Various enhancements to fuzzing including supporting AFL++, AFL++ clang-LTO. Add &quot;./configure --disable-linker-script&quot; which is needed to use ASAN, and document how to use ASAN when fuzzing.</p>
<p>Improve runtime of linuxdisk test (Eric Blake).</p>
<p>Add interoperability tests with <b>nbd-client</b>(1), the Linux kernel client, including TLS support.</p> <h3>Build</h3>
<p>Add GitLab continuous integration (CI) at https://gitlab.com/nbdkit/nbdkit/-/pipelines and many miscellaneous build fixes (Martin Kletzander).</p>
<p>There are now &quot;string_vector&quot; and &quot;const_string_vector&quot; defined under <i>common/utils</i> and used consistently throughout the code.</p>
<p>Microsoft Visual Studio Code formatting settings are available (in <i>.vscode/</i>) (Nikolaus Rath).</p>
<p>Remove <i>scripts/vddk-open.sh</i>. It is now available as a separate project: https://gitlab.com/nbdkit/vddk-remote</p>
<p>&quot;ARRAY_SIZE&quot; macro added to simplify static array sizing (thanks Laszlo Ersek).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.32:</p>
<dl> 
<dt>Alan Somers</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Martin Kletzander</dt> 
 
<dt>Nikolaus Rath</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
