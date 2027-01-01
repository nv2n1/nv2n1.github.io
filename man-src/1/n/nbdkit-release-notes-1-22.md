---
title: "nbdkit-release-notes-1.22(1)"
name: "nbdkit-release-notes-1-22"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-22/"
description: "nbdkit-release-notes-1.22 – release notes for nbdkit 1.22"
---

<p>nbdkit-release-notes-1.22 – release notes for nbdkit 1.22</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.22. This describes the major changes since 1.20.</p>
<p>nbdkit 1.22.0 was released on <b>27 August 2020</b>.</p> <h3>Security</h3>
<p>There were no security issues found. All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p>New <b>nbdkit-cdi-plugin</b>(1) (Containerized Data Importer) lets you export a single layer from a container image, allowing you to access disk images distributed using container registry infrastructure.</p>
<p>New <b>nbdkit-ondemand-plugin</b>(1) creates filesystems for clients on demand.</p>
<p>New <b>nbdkit-torrent-plugin</b>(1) serves a BitTorrent file or magnet link over NBD.</p>
<p><b>nbdkit-data-plugin</b>(1) and <b>nbdkit-memory-plugin</b>(1) have a new &quot;allocator&quot; parameter giving more fine-grained control over the allocation strategy. Currently implemented strategies are: sparse array, sparse array with zstd compression, malloc, and malloc with mlock.</p>
<p><b>nbdkit-data-plugin</b>(1) data format now supports strings and alignment. The &quot;disk2data.pl&quot; script has been enhanced to detect repeated sequences and produce a more compact output.</p>
<p><b>nbdkit-curl-plugin</b>(1) adds support for arbitrary custom request headers. Also it now supports scripts for generating cookies and custom request headers. This is especially useful when accessing web servers that require authentication which has to be renewed periodically.</p>
<p><b>nbdkit-curl-plugin</b>(1) now supports HTTP/2 servers (David Edmondson, Pino Toscano, Zi Liu).</p>
<p><b>nbdkit-curl-plugin</b>(1) adds support for the &quot;User-Agent&quot; header.</p>
<p><b>nbdkit-file-plugin</b>(1) can export multiple files in a directory as separate exports (Eric Blake).</p>
<p><b>nbdkit-file-plugin</b>(1) supports new &quot;cache=none&quot; and &quot;fadvise=normal|random|sequential&quot; parameters which can be used to optimize access patterns and avoid filling the page cache.</p>
<p><b>nbdkit-nbd-plugin</b>(1) supports proxying to another NBD server over &quot;AF_VSOCK&quot; (Eric Blake).</p>
<p><b>nbdkit-nbd-plugin</b>(1) supports new &quot;command=&quot; and &quot;socket-fd=&quot; parameters which allow you to run a subordinate NBD server as a command directly from the plugin, or pass in an already connected NBD endpoint.</p>
<p><b>nbdkit-streaming-plugin</b>(1) supports streaming to and from local pipes.</p>
<p><b>nbdkit-vddk-plugin</b>(1) now has support for VDDK 7.0. A new and useless &quot;error&quot; message printed by VDDK 7 has been suppressed (thanks Ming Xie, Pino Toscano).</p>
<p>nbdkit-ext2-plugin has been removed. It was deprecated in nbdkit 1.17.8. All existing uses can be replaced with <b>nbdkit-ext2-filter</b>(1).</p>
<p>The &quot;-&quot; character is now permitted within plugin and filter names (Eric Blake).</p> <h3>Filters</h3>
<p>New <b>nbdkit-ddrescue-filter</b>(1) lets you test disk images recovered by <b><a href="/docs/linux/man/1-ddrescue/">ddrescue</a></b>(1) (François Revol).</p>
<p>New <b>nbdkit-gzip-filter</b>(1) can decompress a plugin that contains gzip-compressed data. It replaces nbdkit-gzip-plugin which is deprecated and will be removed in nbdkit 1.26.</p>
<p>New <b>nbdkit-pause-filter</b>(1) can temporarily stop and later resume NBD requests. This can be used when taking snapshots.</p>
<p>New <b>nbdkit-swab-filter</b>(1) swaps bytes in the underlying plugin, which can be used to adjust images that have an incorrect byte order (François Revol).</p>
<p>New <b>nbdkit-tar-filter</b>(1) reads and writes files inside a tar file in the underlying plugin. It replaces nbdkit-tar-plugin which is deprecated and will be removed in nbdkit 1.26.</p>
<p>New <b>nbdkit-tls-fallback-filter</b>(1) provides alternate content when a client connects without using TLS to a server that permits but does not require TLS (Eric Blake).</p>
<p><b>nbdkit-fua-filter</b>(1) has new option &quot;fuamode=pass&quot; to pass through FUA and flush requests unchanged (disabling the filter). A new, unsafe &quot;fuamode=discard&quot; mode was added which discards FUA and flush requests.</p> <h3>Language bindings</h3>
<p>New <b>nbdkit-cc-plugin</b>(3) lets you write small nbdkit plugins as inline C, C++ or OCaml &quot;scripts&quot; (and potentially other ahead-of-time compiled programming languages).</p>
<p><b>nbdkit-rust-plugin</b>(3) bindings have been replaced by higher level and more idiomatic bindings. These also support a greater range of server features (Alan Somers).</p>
<p><b>nbdkit-python-plugin</b>(3) now supports parallel plugins. These cannot run Python code in parallel (because of the Python GIL), but for Python code that blocks, eg. calling out to external services, requests can now be handled in parallel (thanks Nir Soffer).</p>
<p><b>nbdkit-python-plugin</b>(3) has a greater range of examples (Nir Soffer).</p>
<p><b>nbdkit-python-plugin</b>(3) adds support for getting the client export name, calling &quot;nbdkit_debug&quot;, and also for extents.</p> <h3>Server</h3>
<p>&quot;nbdkit --dump-config&quot; has new fields: &quot;version_major&quot; and &quot;version_minor&quot; to allow easier version parsing from scripts. &quot;host_cpu&quot; and &quot;host_os&quot; so you can find out if nbdkit was cross-compiled for another platform. &quot;zstd=(yes|no)&quot; so you can find out if nbdkit was compiled with zstd compression support.</p>
<p>The <i>-e</i>/<i>--exportname</i> option (which never did anything useful previously) is now used to pass the preferred exportname to the <i>--run</i> option. In general you should never use this option except in very limited and exceptional circumstances (Eric Blake).</p> <h3>API</h3>
<p>New &quot;.after_fork&quot; callback which can be used for plugins which need to create background threads, since those threads would otherwise be stranded if the server forks into the background. The VDDK plugin now defers VDDK library initialization til &quot;.after_fork&quot; because it is thought that the library creates background threads especially when accessing remote servers.</p>
<p>New API &quot;nbdkit_extents_aligned&quot; is a helper function for filters that retrieves extents as needed until at least a certain range is covered (Eric Blake).</p>
<p>New &quot;nbdkit_is_tls&quot; can be called to determine if TLS was negotiated on the connection. Plugins could use this to hide certain exports from non-authenticated/non-encrypted clients (Eric Blake).</p>
<p>&quot;nbdkit_read_password&quot; with &quot;password=-&quot; will now return an error if the input is not a tty. Also &quot;password=-FD&quot; is disallowed if the file descriptor is 0, 1 or 2.</p> <h3>Bug fixes</h3>
<p>The VDDK plugin was extensively refactored to fix many bugs: Reading passwords from a tty should work again. The plugin should now work properly when daemonized or using the <i>--run</i> option. The threading model has been relaxed to &quot;SERIALIZE_REQUESTS&quot; which should give small performance improvements when using multiple connections.</p>
<p>The &quot;base64&quot; option of <b>nbdkit-data-plugin</b>(1) has been fixed so it sets the implicit size correctly.</p>
<p>The &quot;&lt;FILE&quot; formatter of <b>nbdkit-data-plugin</b>(1) now works if you use it more than once.</p> <h3>Documentation</h3>
<p>New <b>nbdkit-client</b>(1) manual page documents how to mount filesystems from NBD exports on client machines, either directly or using systemd mountpoints.</p>
<p>Examples now use &quot;NBDKIT_API_VERSION 2&quot; so that the examples match the documentation.</p> <h3>Tests</h3>
<p>The tests should now pass on OpenBSD ≥ 6.4.</p>
<p><i>tests/Makefile.am</i> was refactored: There is now no longer a single massive &quot;EXTRA_DIST&quot;. Creation of test disks was refactored.</p>
<p>Some tests will now use new libnbd 1.4 tools <b>nbdcopy</b>(1) and <b>nbdinfo</b>(1) if available, and skip the tests otherwise.</p>
<p>New test functions &quot;requires_plugin&quot; and &quot;requires_filter&quot; allows tests to be skipped if the corresponding plugin/filter was not compiled on a particular platform. So tests should now not fail when an optional external library needed by a plugin/filter is not available.</p> <h3>Build</h3>
<p>Honggfuzz may now be used for fuzz testing.</p>
<p>If <b>nbdkit-python-plugin</b>(3) is enabled, Python ≥ 3.6 must be used.</p> <h3>Internals</h3>
<p>The export name is now passed down through filter &quot;.open&quot; callbacks, allowing filters to modify the export name passed through to plugins.</p>
<p>The final thread model is passed to filter &quot;.get_ready&quot; callbacks.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.22:</p>
<dl> 
<dt>Alan Somers</dt> 
<dd>(7 commits)</dd> 
<dt>Eric Blake</dt> 
<dd>(53 commits)</dd> 
<dt>François Revol</dt> 
<dd>(2 commits)</dd> 
<dt>Nir Soffer</dt> 
<dd>(2 commits)</dd> 
<dt>Richard W.M. Jones</dt> 
<dd>(285 commits)</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
