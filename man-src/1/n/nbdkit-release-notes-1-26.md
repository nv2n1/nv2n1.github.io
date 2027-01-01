---
title: "nbdkit-release-notes-1.26(1)"
name: "nbdkit-release-notes-1-26"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-26/"
description: "nbdkit-release-notes-1.26 – release notes for nbdkit 1.26"
---

<p>nbdkit-release-notes-1.26 – release notes for nbdkit 1.26</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.26. This describes the major changes since 1.24.</p>
<p>nbdkit 1.26.0 was released on <b>7 June 2021</b>.</p>
<p>nbdkit is now hosted on gitlab: https://listman.redhat.com/archives/libguestfs/2021-February/msg00021.html</p> <h3>Security</h3>
<p>There were no security issues found. All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p>nbdkit-gzip-plugin and nbdkit-tar-plugin have been removed. They were deprecated in nbdkit 1.22. The functionality has been replaced by <b>nbdkit-gzip-filter</b>(1) and <b>nbdkit-tar-filter</b>(1) respectively.</p>
<p><b>nbdkit-streaming-plugin</b>(1) has been deprecated and will be removed in nbdkit 1.30. You can use <b>nbdcopy</b>(1) instead.</p>
<p><b>nbdkit-curl-plugin</b>(1) adds these features: &quot;followlocation=false&quot; to disable following redirects. &quot;cookiefile&quot; and &quot;cookiejar&quot; to control saving cookies.</p>
<p><b>nbdkit-ssh-plugin</b>(1) now advertises multi-conn if the server is OpenSSH, improving performance (Eric Blake).</p>
<p><b>nbdkit-ondemand-plugin</b>(1) has a new &quot;wait=true&quot; flag allowing you to choose between clients waiting for an export to become free or being immediately rejected.</p>
<p><b>nbdkit-sparse-random-plugin</b>(1) now does not generate fully random data within each block. Using perf we observed that the plugin was spending 34% of the total time during benchmarks just doing this. You can enable the old behaviour using &quot;random-content=true&quot;.</p>
<p><b>nbdkit-file-plugin</b>(1) now checks if the file is read-only and exports a read-only NBD connection in this case (Eric Blake).</p>
<p><b>nbdkit-vddk-plugin</b>(1) has been tested with VDDK 7.0.2.</p> <h3>Filters</h3>
<p>There is a new API for use by filters to manage &quot;contexts&quot;. Instead of the previous 1-1 relationship between filter connections and plugin connections, filters can now open more than one context into the backend from a single connection, or share contexts between connections (Eric Blake).</p>
<p>New <b>nbdkit-multi-conn-filter</b>(1) which allows you to add multi-conn support to plugins which don't support it (although the emulation is expensive), or change whether multi-conn is advertised to clients (Eric Blake).</p>
<p><b>nbdkit-cow-filter</b>(1) now ignores flush/FUA requests (which are not useful for a temporary overlay). The filter now implements extents and efficient trimming. Fine-grained locking is used around shared structures, greatly improving parallel performance. Added support for multi-conn.</p>
<p><b>nbdkit-cache-filter</b>(1) advertises multi-conn when possible (Eric Blake).</p>
<p>nbdkit-cache-filter and nbdkit-cow-filter can now handle arbitrary sized disks, instead of rounding the disk size down.</p>
<p><b>nbdkit-blocksize-filter</b>(1) supports parallel requests (Eric Blake).</p>
<p><b>nbdkit-checkwrite-filter</b>(1) supports multi-conn (Eric Blake).</p>
<p><b>nbdkit-ext2-filter</b>(1) no longer supports multi-conn. The filter is single-threaded so it does not matter, but it was not safe. Fix trim, zero and flush support (Eric Blake).</p>
<p><b>nbdkit-readahead-filter</b>(1) fixes multi-conn support (Eric Blake).</p>
<p><b>nbdkit-gzip-filter</b>(1) and <b>nbdkit-xz-filter</b>(1) now both support multi-conn (Eric Blake).</p> <h3>Language bindings</h3>
<p><b>nbdkit-python-plugin</b>(3) supports the following new features: &quot;after_fork&quot; and &quot;preconnect&quot; methods. &quot;nbdkit.shutdown()&quot; binding.</p>
<p><b>nbdkit-rust-plugin</b>(3) updated for newer Rust compiler versions (Alan Somers).</p>
<p><b>nbdkit-golang-plugin</b>(3) now uses and requires golang modules. Golang ≥ 1.13 must be used.</p> <h3>API</h3>
<p>New &quot;.cleanup&quot; callback for plugins and filters. This is called shortly before &quot;.unload&quot;, but unlike &quot;.unload&quot; it is guaranteed that no plugin or filter code has been dlclosed (Eric Blake).</p>
<p>New &quot;nbdkit_extents_full&quot; is a helper function for filters which can be used to read all extents from a plugin covering a region.</p> <h3>Tests</h3>
<p>Old plugins that we use for testing were rebuilt so they no longer depend on libselinux (thanks Thomas Weißschuh).</p>
<p><b>nbdkit-ssh-plugin</b>(1) can still be built even if ssh-keygen is unavailable for testing it (thanks Thomas Weißschuh).</p>
<p>Improve <i>tests/test-captive.sh</i> to avoid crashes during testing.</p>
<p>Test coverage on FreeBSD has been improved, fewer tests should skip unnecessarily.</p> <h3>Build</h3>
<p>nbdkit and plugins can now be built with <i>-fvisibility=hidden</i>, which allows the compiler to make some optimizations.</p>
<p>Add a dependency so nbdkit is relinked if the linker script (<i>nbdkit.syms</i>) changes (Eric Blake).</p>
<p>xorriso is now preferred over genisoimage or mkisofs (see https://wiki.debian.org/genisoimage).</p>
<p>It is now possible to compile nbdkit with clang with warnings enabled. Several warnings have been suppressed or fixed.</p>
<p>&quot;MALLOC_CHECK_&quot; and &quot;MALLOC_PERTURB_&quot; are only enabled when running the tests, not when running nbdkit from the build directory. This makes it easier to do benchmarks.</p>
<p>&quot;nbdkit_peer_*&quot; implemented on OpenBSD.</p> <h3>Internals</h3>
<p>When fuzzing nbdkit we now recommend using the <i>-t 1</i> flag (which disables threads). This improves the fuzz-stability of nbdkit.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.26:</p>
<ul> <li>Alan Somers</li> <li>Eric Blake</li> <li>Michael Ablassmeier</li> <li>Richard W.M. Jones</li> <li>Timm Bäder</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
