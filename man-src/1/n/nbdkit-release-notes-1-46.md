---
title: "nbdkit-release-notes-1.46(1)"
name: "nbdkit-release-notes-1-46"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-46/"
description: "nbdkit-release-notes-1.46 – release notes for nbdkit 1.46"
---

<p>nbdkit-release-notes-1.46 – release notes for nbdkit 1.46</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.46. This describes the major changes since 1.44.</p>
<p>nbdkit 1.46.0 was released on <b>20 December 2025</b>.</p> <h3>Security</h3>
<p>On certain types of storage, notably where a disk image is on an NFS mount, nbdkit would truncate zero requests to 64M. As <b>nbdcopy</b>(1) defaults to 128M block size, this could leave parts of a disk unzeroed, exposing older content. This was fixed in 1.44.1 and the fix was backported all the way back to the 1.38 branch. For more details see https://gitlab.com/nbdkit/nbdkit/-/commit/20b23fc9838faeddfd42664a7f497a9b29dc5921 (thanks Alex Kalenyuk).</p>
<p>See <b>nbdkit-security</b>(1) for past security issues.</p> <h3>Plugins</h3>
<p>New <b>nbdkit-vram-plugin</b>(1) which allows Video RAM to be turned into an NBD disk, using OpenCL.</p>
<p><b>nbdkit-vddk-plugin</b>(1) &quot;export&quot; parameter (added in 1.44) now allows exports from subdirectories on the ESXi server (thanks Ming Xie).</p>
<p><b>nbdkit-data-plugin</b>(1) now supports &quot;base64:...&quot; in format strings.</p>
<p><b>nbdkit-sh-plugin</b>(3) and <b>nbdkit-extentlist-filter</b>(1) both now allow blank lines and comments in the list of extents (Eric Blake).</p>
<p><b>nbdkit-ssh-plugin</b>(1) can now handle remote block devices properly (thanks trainzkid). Also we display information about the remote SSH server in debug output.</p>
<p><b>nbdkit-random-plugin</b>(1) has a new &quot;fast=true&quot; mode which trades increased performance for less randomness.</p>
<p><b>nbdkit-pattern-plugin</b>(1) has new &quot;stride&quot; and &quot;upper&quot; parameters. Stride is used for creating patterns that align to filesystem or device block boundaries. Upper is used to modify the upper bits of each pattern, so that a different pattern appears on each run. This plugin also now supports checking writes.</p>
<p><b>nbdkit-file-plugin</b>(1) prints more useful debugging (when the <i>-v</i> option is used). On Windows this plugin now displays complete error messages instead of just error codes. The existing &quot;cache=none&quot; parameter has been renamed &quot;reduce-memory-pressure=true&quot; to reflect what it actually does (but the old parameter can still be used).</p> <h3>Filters</h3>
<p>nbdkit-cacheextents-filter was deprecated before and has been removed in this release of nbdkit. If you used this filter before, the advice is simply to remove it from the filter chain as it usually wasn't effective.</p>
<p>New <b>nbdkit-count-filter</b>(1) which produces a simple summary of the number of bytes read, written, etc.</p>
<p>New <b>nbdkit-indexed-gzip-filter</b>(1) which can be used to random access gzip files efficiently (Shasheen Ediriweera).</p>
<p>New <b>nbdkit-map-filter</b>(1) which can remap disk blocks arbitrarily.</p>
<p><b>nbdkit-delay-filter</b>(1) has a new &quot;delay-trigger=FILE&quot; option that lets you enable the filter based on the existence of a file.</p> <h3>Language bindings</h3>
<p>Python binding for <b>nbdkit_parse_bool</b>(3).</p>
<p>Fix crasher when unloading OCaml plugins (Guillaume Munch-Maccagnoni). Also we document that &quot;nbdkit -s&quot; does not work for OCaml plugins, you must use systemd socket activation instead.</p> <h3>Server</h3>
<p>New nbdkit <i>--name</i> parameter which allows you to name nbdkit instances. This is useful when you have multiple copies of nbdkit running, especially if they are all writing debug or error messages into a single log file, so you can tell which instance produced a particular message (thanks Ming Xie).</p>
<p>You can now read nbdkit command line parameters from an external file using @PATH syntax.</p>
<p>nbdkit <i>--long-options</i> and <i>--short-options</i> are used to implement bash completion. Previously they were hidden, implementation-specific options. However they are useful enough to support and document.</p>
<p>During the negotiation phase we now allow the client to send more than one &quot;OPT_LIST&quot; request (Eric Blake).</p>
<p>Post-Quantum Cryptography (PQC) is now fully supported (thanks Dan Berrange).</p>
<p>New command line option <i>--tls-priority</i> allows you to temporarily override the system TLS priority string.</p> <h3>API</h3>
<p>New <b>nbdkit_debug_hexdump</b>(3) function which can be used to print a buffer in canonical hexdump format, for debugging.</p> <h3>Bug fixes</h3>
<p><b>nbdkit-file-plugin</b>(1) trimming and zeroing paths were fixed so they should work on a wider range of backing storage.</p>
<p>Empty string is now rejected as either a plugin or filter name. This caused us to try to dlopen(&quot;&quot;) which actually opens the current executable (apparently a glibc extension). It would fail with a very confusing error.</p>
<p>Fix <b>nbdkit_parse_delay</b>(3) on i386 without SSE. The previous code used the wrong floating point rounding mode.</p>
<p>The way that <b>nbdkit-linuxdisk-plugin</b>(1) parsed the output of <b><a href="/docs/linux/man/1-du/">du</a></b>(1) using <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3) was not POSIX compliant, and a change to glibc broke it. This was fixed in nbdkit, but also caused POSIX to reconsider the wording of the getline standard (thanks Eric Blake).</p>
<p>Fix our use of <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) when creating a test disk for <b>nbdkit-ext2-filter</b>(1). This greatly reduces the amount of disk space used for nbdkit builds (Mykola Ivanets).</p>
<p>Fix crashing bugs in <b>nbdkit-checkwrite-filter</b>(1) (Eric Blake).</p>
<p>Fix order of inclusion of Python header file because of changes in recent Python 3.14.</p>
<p><b>nbdkit-readonly-filter</b>(1) now advertises the correct readonly status down to plugins (Eric Blake).</p>
<p>Review Coverity warnings.</p> <h3>Documentation</h3>
<p>Document how to attach NBD devices to QEMU VMs, either when using qemu directly, or with libvirt (thanks Vadim Rozenfeld, Peter Krempa).</p>
<p>TODO and SECURITY files in the git repository now use markdown.</p> <h3>Tests</h3>
<p>Tests no longer fail if <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) is not available at build time.</p> <h3>Build</h3>
<p>Installed package names are printed by &quot;./configure&quot;.</p> <h3>Internals</h3>
<p>New ONCE() macro which runs code only once. This is used for some informational debug messages where we want the message to be printed once, the first time the situation is encountered.</p>
<p>Several extensions to the internal vector type, including &quot;vector_uniq&quot;, &quot;vector_append_array&quot;, &quot;vector_insert_array&quot;, &quot;vector_remove_range&quot;.</p>
<p>Fix the memory allocation behaviour of the internal vector library, which should reduce memory usage in some situations (Eric Blake).</p>
<p>New tests functions &quot;requires_tls&quot;, &quot;requires_tls_certificates&quot;, &quot;requires_tls_psk&quot;.</p>
<p>Use &quot;__attribute__((nonnull))&quot; in more places, and add &quot;__attribute__((malloc))&quot; annotation on certain functions.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.46:</p>
<dl> 
<dt>Eric Blake</dt> 
 
<dt>Michael Ablassmeier</dt> 
 
<dt>Mykola Ivanets</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Shasheen Ediriweera</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
