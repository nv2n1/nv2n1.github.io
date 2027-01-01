---
title: "nbdkit-release-notes-1.38(1)"
name: "nbdkit-release-notes-1-38"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-38/"
description: "nbdkit-release-notes-1.38 – release notes for nbdkit 1.38"
---

<p>nbdkit-release-notes-1.38 – release notes for nbdkit 1.38</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.38. This describes the major changes since 1.36.</p>
<p>nbdkit 1.38.0 was released on <b>5 April 2024</b>.</p> <h3>Security</h3>
<p>No security issues were found in this release.</p>
<p>All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p>New <b>nbdkit-gcs-plugin</b>(1) providing support for Google Cloud Storage (Mykola Ivanets).</p>
<p><b>nbdkit-data-plugin</b>(1), <b>nbdkit-memory-plugin</b>(1), <b>nbdkit-floppy-plugin</b>(1), <b>nbdkit-iso-plugin</b>(1), <b>nbdkit-sparse-random-plugin</b>(1) and <b>nbdkit-torrent-plugin</b>(1) all now advertise suitable minimum, preferred and maximum block sizes, which means clients should be able to access them more efficiently.</p>
<p><b>nbdkit-vddk-plugin</b>(1) now supports VDDK up to version 8.0.2.1.</p>
<p><b>nbdkit-S3-plugin</b>(1) now reads sensitive tokens as passwords, allowing more flexibility on how to safely pass them to nbdkit.</p> <h3>Filters</h3>
<p>New <b>nbdkit-readonly-filter</b>(1) which allows more fine-grained control over whether a plugin is read-only (and also to change it at runtime) compared to the normal nbdkit <i>-r</i> command line option.</p> <h3>Language bindings</h3>
<p><b>nbdkit-python-plugin</b>(3) adds bindings for &quot;nbdkit.is_tls&quot;, &quot;nbdkit.stdio_safe&quot;, &quot;nbdkit.nanosleep&quot; &quot;nbdkit.peer_pid&quot;, &quot;nbdkit.peer_uid&quot;, &quot;nbdkit.peer_gid&quot;, &quot;nbdkit.peer_security_context&quot;, &quot;nbdkit.read_password&quot;.</p>
<p><b>nbdkit-ocaml-plugin</b>(3) implements zero-copy pread and pwrite calls. This change is not backwards compatible for OCaml plugin code. (Thanks Nicolas Ojeda Bar, Anil Madhavapeddy, Simon Cruanes).</p>
<p>nbdkit-ocaml-plugin also adds extra OCaml version information to <i>--dump-plugin</i> output; and adds an example of how to use debug flags.</p>
<p><b>nbdkit-rust-plugin</b>(3) minimum Rust version (MSRV) increased to 1.63.0. Various issues found by clippy have been fixed (Alan Somers).</p> <h3>Server</h3>
<p>New <i>--no-meta-contexts</i> (<i>--no-mc</i>) option which stops the server from advertising metadata contexts, improving interoperability testing (Eric Blake).</p>
<p>nbdkit <i>--dump-plugin</i> outputs additional fields: The internal &quot;soext&quot;, either &quot;so&quot; or &quot;dll&quot; so you can tell what plugin/filter extension the server is looking for. The &quot;max_api_version&quot; is the maximum plugin API version supported.</p> <h3>Bug fixes</h3>
<p>Fix compilation with GCC 14 (Florian Weimer).</p>
<p>Fix the default block size exposed by <b>nbdkit-S3-plugin</b>(1), fix the zero callback, and other bug fixes (Mykola Ivanets).</p>
<p><b>nbdkit-luks-filter</b>(1) could enter an infinite loop in some error cases (Wilko Nienhaus).</p>
<p>Several plugins would crash or behave strangely if no parameters were passed. These have been fixed and a regression test added.</p> <h3>Documentation</h3>
<p>Update fio benchmarking documentation (Eric Blake).</p>
<p>Add example of how to export a variable to <i>--run</i> subcommands (Eric Blake).</p> <h3>Tests</h3>
<p>Fix Cirros CI tests (Peter Krempa).</p> <h3>Build</h3>
<p>bash ≥ 4 is required. (This was always true, but now the <i>./configure</i> script checks it.)</p>
<p>You can now use both environment variables &quot;NBDKIT_VALGRIND=1 NBDKIT_GDB=1&quot; together to run valgrind and gdbserver, in order to debug valgrinded nbdkit and plugins.</p> <h3>Internals</h3>
<p>Important internal structs now contain magic values which are checked by optional assertions, improving type safety.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.38:</p>
<dl> 
<dt>Alan Somers</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Mykola Ivanets</dt> 
 
<dt>Peter Krempa</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
