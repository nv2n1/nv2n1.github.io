---
title: "nbdkit-release-notes-1.24(1)"
name: "nbdkit-release-notes-1-24"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-24/"
description: "nbdkit-release-notes-1.24 – release notes for nbdkit 1.24"
---

<p>nbdkit-release-notes-1.24 – release notes for nbdkit 1.24</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.24. This describes the major changes since 1.22.</p>
<p>nbdkit 1.24.0 was released on <b>7 January 2021</b>.</p> <h3>Security</h3>
<p>There were no security issues found. All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Server</h3>
<p>The server and a subset of the plugins and filters have been ported to Windows using the Win32 API. Only the mingw-w64 toolchain is supported for building nbdkit (not MSVC). You can also cross-compile from Linux and test under Wine. Some features are missing although it is very usable.</p>
<p>New <i>-D nbdkit.tls.log</i> and <i>-D nbdkit.tls.session</i> debug flags which enable additional debugging for TLS sessions.</p>
<p>The server now responds to &quot;NBD_INFO_NAME&quot; (Eric Blake).</p>
<p>Options <i>--run</i> and <i>--vsock</i> may now be used together.</p>
<p>In <i>--run</i>, $nbd is now a synonym for $uri instead of having confusing magical properties.</p> <h3>Plugins</h3>
<p>New <b>nbdkit-S3-plugin</b>(1) to access disks stored on AWS S3 and Ceph.</p>
<p>New <b>nbdkit-sparse-random-plugin</b>(1) which generates large disks sparsely filled with random blocks of data. These look like virtual disk images and can be used to benchmark copying tools.</p>
<p><b>nbdkit-data-plugin</b>(1) has been greatly enhanced. New features include: &quot;(...)[N:M]&quot; (slice syntax), assignments, comments, variables, &quot;&lt;(SCRIPT)&quot; (inlined shell script). In addition a parse tree is built, allowing optimizations and other enhancements. The plugin is now 64 bit clean allowing patterns larger than 2^32 bytes to work correctly.</p>
<p><b>nbdkit-random-plugin</b>(1) can now be used to test copying tools.</p>
<p><b>nbdkit-vddk-plugin</b>(1) supports enabling compression between VDDK and the VMware server which in some situations can improve performance.</p> <h3>Filters</h3>
<p>New <b>nbdkit-exportname-filter</b>(1) can be used to extend, mask and modify the exports exposed by a plugin (Eric Blake).</p>
<p>New <b>nbdkit-exitwhen-filter</b>(1) allowing the server to gracefully exit on various events including external scripts.</p>
<p>New <b>nbdkit-checkwrite-filter</b>(1) can be used to benchmark copying tools.</p>
<p><b>nbdkit-ip-filter</b>(1) now supports filtering clients by PID, user ID or group ID, for clients connected over a Unix domain socket. Also you can filter clients using &quot;AF_VSOCK&quot; and vsock port number.</p>
<p><b>nbdkit-log-filter</b>(1) now logs &quot;get_ready&quot;, &quot;after_fork&quot; and &quot;preconnect&quot; methods, and there is a new &quot;logscript&quot; feature allowing scripts to be run on logging events.</p>
<p><b>nbdkit-ext2-filter</b>(1) new option &quot;ext2file=exportname&quot; can be used to allow the client to select which file to see from the filesystem using the NBD export name (Eric Blake).</p> <h3>Language bindings</h3>
<p>Python style cleanups (Eric Blake).</p>
<p>The OCaml plugin now correctly acquires and releases the GC lock on all paths in and out.</p>
<p>There is a new OCaml &quot;NBDKit.version&quot; function returning the version of nbdkit that the plugin was compiled against.</p>
<p>Multiple enhancements to the Rust plugin (Alan Somers).</p> <h3>API</h3>
<p>New &quot;.list_exports&quot;, &quot;.default_export&quot; and &quot;.export_description&quot; plugin methods allowing plugins to be queried about what export names they support, and give additional descriptions of exports. New &quot;nbdkit_use_default_export&quot; helper function (Eric Blake).</p>
<p>New &quot;nbdkit_strdup_intern&quot;, &quot;nbdkit_strndup_intern&quot; &quot;nbdkit_printf_intern&quot; and &quot;nbdkit_vprintf_intern&quot; functions which allow you to allocate a string in a plugin without worrying about freeing it (Eric Blake).</p>
<p>New &quot;nbdkit_peer_pid&quot;, &quot;nbdkit_peer_uid&quot; and &quot;nbdkit_peer_gid&quot; allows plugins and filters to read the client’s credentials, for clients connected over a Unix domain socket.</p> <h3>Tests</h3>
<p>Many tests now use <b>libnbd</b>(3), <b>nbdsh</b>(1), <b>nbdinfo</b>(1) and <b>nbdcopy</b>(1) as lighter weight replacements for qemu tools.</p>
<p>Fix compatibility with qemu &gt; 5.2.0.</p> <h3>Build</h3>
<p>Downstream packagers can now use this to add extra downstream information which is printed in version strings etc: <br/> ./configure --with-extra=...</p>
<p>If <b><a href="/docs/linux/man/1-ocamldoc/">ocamldoc</a></b>(1) is installed at build time, then it will be used to build the <b>NBDKit</b>(3) manual page for OCaml documentation.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.24:</p>
<ul> <li>Alan Somers</li> <li>Eric Blake</li> <li>Richard W.M. Jones</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
