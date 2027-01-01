---
title: "nbdkit-release-notes-1.36(1)"
name: "nbdkit-release-notes-1-36"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-36/"
description: "nbdkit-release-notes-1.36 – release notes for nbdkit 1.36"
---

<p>nbdkit-release-notes-1.36 – release notes for nbdkit 1.36</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.36. This describes the major changes since 1.34.</p>
<p>nbdkit 1.36.0 was released on <b>27 September 2023</b>.</p> <h3>Security</h3>
<p>No security issues were identified in this release.</p>
<p>All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p>New <b>nbdkit-ones-plugin</b>(1) which creates a fully allocated disk containing all 0xff (all ones), or another byte of your choice.</p>
<p><b>nbdkit-curl-plugin</b>(1) now uses a curl &quot;multi&quot; interface. This enables much better performance, and also allows the curl plugin to handle requests in parallel. The curl plugin now falls back to making a &quot;GET&quot; request to get the size of the remote file for certain servers which do not support &quot;HEAD&quot; requests. This plugin adds new options: &quot;ipresolve&quot; (force IPv4 or IPv6), &quot;resolve&quot; (force a particular IP address), <i>-D curl.times=1</i> (print detailed timing stats), and <i>-D curl.verbose.ids=1</i> (display connection and transfer IDs).</p>
<p><b>nbdkit-memory-plugin</b>(1) now uses a read-write lock to protect internal structures, resulting in improved performance for mostly read workloads.</p>
<p><b>nbdkit-data-plugin</b>(1) now has more optimizations.</p>
<p><b>nbdkit-file-plugin</b>(1) now supports 4k sector sizes on Windows (Brian Carnes).</p> <h3>Filters</h3>
<p>New <b>nbdkit-evil-filter</b>(1) adds random but consistent data corruption to the underlying plugin.</p>
<p>New <b>nbdkit-qcow2dec-filter</b>(1) which can decode qcow2 files (but not write to them).</p>
<p><b>nbdkit-ip-filter</b>(1) can now filter by client SELinux label.</p>
<p><b>nbdkit-partition-filter</b>(1) now supports 4k sector sizes (Brian Carnes).</p>
<p><b>nbdkit-retry-request-filter</b>(1) allows the &quot;get_size&quot; operation to be retried.</p>
<p><b>nbdkit-tar-filter</b>(1) adds new &quot;tar-limit&quot; parameter which can be used to ensure the filter does not read indefinite amounts of input when opening the tar file.</p>
<p>Filters can now append their own output to nbdkit <i>--dump-plugin</i> output.</p> <h3>Language bindings</h3>
<p>Rust bindings add support for &quot;after_fork&quot;, &quot;block_size&quot;, &quot;nbdkit_debug&quot;, &quot;nbdkit_is_tls&quot;, &quot;nbdkit_parse_size&quot;, &quot;nbdkit_parse_bool&quot; and &quot;nbdkit_parse_probability&quot;. The &quot;open&quot; method can now return an error; note this is not backwards compatible and requires a small source code change to Rust plugins. (Thanks Alan Somers)</p>
<p><b>nbdkit-ocaml-plugin</b>(3) now supports OCaml 5.</p>
<p>OCaml bindings add support for &quot;nbdkit_stdio_safe&quot;, &quot;nbdkit_is_tls&quot;, &quot;nbdkit_peer_name&quot; and &quot;nbdkit_peer_security_context&quot;.</p>
<p><b>nbdkit-perl-plugin</b>(3) now supports Perl 5.38.</p>
<p>Shell script plugins (<b>nbdkit-sh-plugin</b>(3)) may now ignore stdin in their &quot;pwrite&quot; method, whereas previously it was required to read and discard stdin along error paths (thanks Eric Blake).</p> <h3>Server</h3>
<p>When using the <i>--run</i> option, the default is now to use a private Unix domain socket (as if <i>-U -</i> was specified), whereas in nbdkit ≤ 1.34 the default was to open a TCP port. The new default reflects the most common and safest way to use the <i>--run</i> option. You can find out if nbdkit has the new behaviour by checking &quot;nbdkit --dump-config&quot; and looking for &quot;run_default_socket=Unix&quot; in the output.</p>
<p>Debug strings containing control codes and other non-printable characters are now escaped properly.</p>
<p>New flag <i>-D nbdkit.environ=1</i> can be used to dump the server environment in debug output.</p> <h3>API</h3>
<p>New &quot;nbdkit_parse_probability&quot; function which can be used to parse probabilities in various formats, like &quot;10%&quot; or &quot;1:10&quot;.</p>
<p>New &quot;nbdkit_peer_security_context&quot; function which returns the security context (usually SELinux label) of the client.</p> <h3>Bug fixes</h3>
<p>Fix long-standing double-free in <b>nbdkit-file-plugin</b>(1) when the client closes the connection during negotiation (thanks Eric Blake).</p>
<p>nbdkit-file-plugin now has improved error messages when you try to open a file with an empty name (&quot;&quot;).</p> <h3>Documentation</h3>
<p>Miscellaneous documentation improvements for Windows (Brian Carnes).</p>
<p>Fuzzing instructions updated for Clang 17, AFL++ 4.08c.</p> <h3>Tests</h3>
<p>Ongoing CI maintenance and fixes (Laszlo Ersek, Eric Blake).</p>
<p>Many fixes in the test suite for MinGW and Wine.</p>
<p>Several internal consistency checks were added to the test suite, to ensure, for example, that we always use &quot;requires_run&quot; when the test uses the nbdkit <i>--run</i> option.</p> <h3>Build</h3>
<p>Optionally &quot;zlib-ng&quot; can be used (instead of &quot;zlib&quot;) for faster decompression in various places.</p>
<p>No longer link with msvcrt on Windows.</p>
<p>&quot;awk&quot; is a build requirement. It was implicitly required before (because it is needed by the &quot;./configure&quot; script generated by autoconf), but now the dependency is explicit (Eric Blake).</p> <h3>Internals</h3>
<p>&quot;podwrapper&quot; has a new <i>--replace</i> parameter which makes it easier to use &quot;AC_SUBST&quot;-substitutions in documentation.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.36:</p>
<dl> 
<dt>Alan Somers</dt> 
 
<dt>Brian Carnes</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
