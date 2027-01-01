---
title: "nbdkit-release-notes-1.30(1)"
name: "nbdkit-release-notes-1-30"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-30/"
description: "nbdkit-release-notes-1.30 – release notes for nbdkit 1.30"
---

<p>nbdkit-release-notes-1.30 – release notes for nbdkit 1.30</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.30. This describes the major changes since 1.28.</p>
<p>nbdkit 1.30.0 was released on <b>24 February 2022</b>.</p> <h3>Security</h3>
<p>There were no security issues found. All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p><b>nbdkit-streaming-plugin</b> has been removed. It was deprecated in 1.26 and scheduled for removal in this release. If you were using this plugin, use <b>nbdcopy</b>(1) instead.</p>
<p><b>nbdkit-vddk-plugin</b>(1) has several changes:</p>
<ul> <li>This plugin can now create (as well as reading and writing) local VMDK files. See the new &quot;create=true&quot; option and the various &quot;create-*&quot; options.</li> <li>Read and write is now implemented using the VDDK Async functions, which improves performance. The full nbdkit parallel thread model is supported.</li> <li>VDDK ≥ 6.5 (released Nov 2016) is now the minimum required version.</li> <li>Stats collected when using <i>-D vddk.stats=1</i> have been extended to include number of calls and bytes transferred.</li> <li><i>--dump-plugin</i> output now includes the VDDK major version and information about each VDDK API that is implemented by the library.</li> <li>A new example <i>scripts/vddk-open.sh</i> is provided to help with automating connections to remote ESXi virtual machines.</li>
</ul>
<p><b>nbdkit-curl-plugin</b>(1) adds support for choosing TLS/SSL versions and ciphers and TLS 1.3 cipher versions (Przemyslaw Czarnowski).</p>
<p><b>nbdkit-file-plugin</b>(1) now implements &quot;cache=none&quot; for writes so that the Linux page cache is not destroyed when writing huge files.</p>
<p><b>nbdkit-cc-plugin</b>(1) now implements the &quot;.cleanup&quot; callback. Also we document how to use this plugin to implement OCaml plugin scripts.</p>
<p><b>nbdkit-info-plugin</b>(1) <i>--dump-plugin</i> option now prints &quot;info_address=yes&quot; when the platform supports &quot;mode=address&quot;.</p> <h3>Filters</h3>
<p>New <b>nbdkit-retry-request-filter</b>(1), which is similar to <b>nbdkit-retry-filter</b>(1) but only retries a single failing request.</p>
<p>New <b>nbdkit-protect-filter</b>(1) lets you add write-protection over regions of a plugin.</p>
<p>New <b>nbdkit-blocksize-policy-filter</b>(1) lets you adjust or set the block size constraints and policy of underlying plugins. See &quot;API&quot; below.</p>
<p><b>nbdkit-cow-filter</b>(1) now permits the COW block size to be set as small as 4096 bytes.</p>
<p>Debug messages in <b>nbdkit-error-filter</b>(1) are now easier to read because they no longer all have an &quot;error:&quot; prefix (Eric Blake).</p> <h3>Language bindings</h3>
<p>For plugins written in OCaml the minimum version of OCaml is now 4.03 (instead of 4.02.2 previously). Various source-level incompatible changes were made to OCaml plugins in this release. Please consult the new documentation and example if writing plugins in OCaml.</p>
<p>OCaml plugins now support &quot;magic_config_key&quot;.</p>
<p>Several fixes to the handling of integers in Python plugins (Nir Soffer).</p>
<p>New Python example which simulates request errors (Nir Soffer).</p> <h3>Server</h3>
<p>The server no longer requests the &quot;AI_ADDRCONFIG&quot; hint when opening a server socket. This improves handling of IPv6. In a related change, the <i>-i</i> (<i>--ipaddr</i>) option now works as intended, and new <i>-4</i> and <i>-6</i> options have been added to restrict the listening socket to IPv4 or IPv6 addresses (Laszlo Ersek).</p> <h3>API</h3>
<p>There is a new &quot;.block_size&quot; callback for plugins and filters. nbdkit uses this to export block size constraints to clients, specifically the minimum, preferred and maximum block size that clients should use.</p>
<p>As well as regular C plugins, <b>nbdkit-cc-plugin</b>(3), <b>nbdkit-eval-plugin</b>(1), <b>nbdkit-ocaml-plugin</b>(3), <b>nbdkit-python-plugin</b>(3) and <b>nbdkit-sh-plugin</b>(3) support block size constraints. <b>nbdkit-nbd-plugin</b>(1) reexports block size constraints from the proxied NBD server. <b>nbdkit-vddk-plugin</b>(1) now advertises a minimum 512 byte block size.</p>
<p><b>nbdkit-blocksize-filter</b>(1), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-cow-filter</b>(1) and <b>nbdkit-swab-filter</b>(1) adjust block size constraints from plugins (Eric Blake).</p>
<p><b>nbdkit-blocksize-filter</b>(1) can also use the block size hints from the plugin instead of needing manual adjustment on the command line. <b>nbdkit-log-filter</b>(1) logs block size constraints (Eric Blake).</p>
<p><b>nbdkit-blocksize-policy-filter</b>(1) can be used to add block size constraints to plugins which don't support it, or adjust constraints, or set the error policy.</p> <h3>Bug fixes</h3>
<p><b>nbdkit-memory-plugin</b>(1) (and others), using &quot;allocator=malloc,mlock=true&quot; was broken. This was especially evident on non-Linux or on Linux with 64K pages (eg. POWER). It should now work correctly.</p> <h3>Tests</h3>
<p>&quot;./configure --disable-libguestfs-tests&quot; can now be used to disable tests which need libguestfs, without disabling <b>nbdkit-guestfs-plugin</b>(1).</p>
<p>We now use <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) instead of <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) to create the ext4 test image. On armv7 this allows the test suite to run much more quickly.</p>
<p>The time taken to run the test suite has been reduced significantly.</p> <h3>Build</h3>
<p>Multiple fixes to the Windows (MinGW) build. The test suite should now pass fully if you have the version of Wine with the unofficial &quot;AF_UNIX&quot; patch.</p>
<p>The top level <i>bash</i> source directory has been renamed to <i>bash-completion</i>. This prevents problems when setting $PATH to the source directory and trying to run bash.</p> <h3>Internals</h3>
<p>The performance of the internal vector library has been improved greatly and overflow is now handled correctly (Nir Soffer, Laszlo Ersek and Eric Blake).</p>
<p>New &quot;nbdkit-string.h&quot; header file which defines a common string type (based on vector). Existing places which defined a string based on vector have been updated to use it.</p>
<p>&quot;MIN&quot; and &quot;MAX&quot; macros can be nested (thanks Eric Blake).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.30:</p>
<dl> 
<dt>Alan Somers</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Hilko Bengen</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Nir Soffer</dt> 
 
<dt>Przemyslaw Czarnowski</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
