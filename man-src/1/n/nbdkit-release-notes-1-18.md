---
title: "nbdkit-release-notes-1.18(1)"
name: "nbdkit-release-notes-1-18"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-18/"
description: "nbdkit-release-notes-1.18 – release notes for nbdkit 1.18"
---

<p>nbdkit-release-notes-1.18 – release notes for nbdkit 1.18</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.18. This describes the major changes since 1.16.</p>
<p>nbdkit 1.18.0 was released on 27th February 2020.</p> <h3>Security</h3>
<p>There were no security issues found. All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p>New <b>nbdkit-eval-plugin</b>(1) lets you write a plugin entirely on a single command line. It is similar to <b>nbdkit-sh-plugin</b>(3).</p>
<p>nbdkit-ext2-plugin is deprecated and will be removed in the next release after this one (nbdkit 1.20). As a replacement use <b>nbdkit-ext2-filter</b>(1) like this:</p>

<pre> nbdkit --filter=ext2 file fs.img ext2file=/disks/disk.raw
</pre>
<p><b>nbdkit-python-plugin</b>(3) now offers a version 2 API which avoids copying the data buffer, improving performance. The original protocol (now retrospectively called version 1) is still supported for backwards compatibility. The version 1 protocol was also enhanced to support the buffer protocol for the pread method, and memoryview for pwrite, improving performance by reducing copies (Nir Soffer).</p>
<p>The Python plugin now prints readable stack traces when an exception is thrown (Nir Soffer).</p>
<p>New methods implemented in the Python plugin: cache, can_cache, can_zero, can_fast_zero, can_multi_conn, can_fua.</p>
<p>In <b>nbdkit-curl-plugin</b>(1), new options &quot;cainfo&quot; and &quot;capath&quot; (Wiktor Gołgowski).</p>
<p><b>nbdkit-split-plugin</b>(1) now supports extents (Eric Blake).</p>
<p>In <b>nbdkit-vddk-plugin</b>(1), &quot;file=&quot; is now a magic config key, meaning it can be omitted in most circumstances (Eric Blake).</p>
<p>The VDDK plugin now no longer needs $LD_LIBRARY_PATH to be set. The correct library load path is automatically inferred from the &quot;libdir&quot; parameter (Eric Blake).</p>
<p>Verbose messages about calls to VDDK functions Read and Write can now be suppressed by setting <i>-D vddk.datapath=0</i>.</p> <h3>Filters</h3>
<p>New <b>nbdkit-ext2-filter</b>(1), which replaces the deprecated nbdkit-ext2-plugin. This filter allows you to read and write files inside ext2, ext3 or ext4 filesystems. The new filter has the same features as the plugin, and one enhancement: optionally the name of the file to serve can be picked from the client-supplied exportname. The old plugin will be removed in nbdkit 1.20 (Eric Blake).</p>
<p>New <b>nbdkit-extentlist-filter</b>(1) lets you specify a static list of extents from a file which can be placed on top of plugins which don't export extent information.</p>
<p>New <b>nbdkit-ip-filter</b>(1) lets you allow and deny incoming connections by client IP address, similar to TCP wrappers or a firewall.</p>
<p>New <b>nbdkit-nofilter-filter</b>(1) is a null filter, used for testing.</p>
<p>The stats filter now collects time elapsed per operation, per operation and total rates, and adds stats for the flush method. The output is shown in human sizes making it easier to understand. (Nir Soffer).</p> <h3>Server</h3>
<p>New <i>--swap</i> option which allows nbdkit to be safely used to serve swap space to the same machine.</p>
<p>Debug flags (<i>-D</i>) can now be applied to the server core (using <i>-D nbdkit.*</i>). Underscores in debug flags can now be replaced by dots, allowing a kind of namespacing. Debug flags which are not consumed now no longer give an error, so you can use them without needing to detect if the plugin supports them. New server debug flags <i>-D nbdkit.backend.controlpath=0</i> and <i>-D nbdkit.backend.datapath=0</i> were added to suppress some very verbose messages when verbose mode is enabled.</p> <h3>API</h3>
<p>There is a new &quot;.get_ready&quot; method which is called after &quot;.config_complete&quot; and before the server forks or changes directory. It is the last chance to do any global preparation that is needed to serve connections. Plugins have previously done this work in &quot;.config_complete&quot;, but by splitting this into a new method it makes the API clearer. (Note that existing plugins may continue to use &quot;.config_complete&quot; for this work if they prefer.)</p>
<p>There is a new &quot;.preconnect&quot; method available which is called just after the client makes a connection but before any NBD negotiation or TLS authentication is done. It can be used for early whitelisting or rate limiting of connections, and in particular is used by the new <b>nbdkit-ip-filter</b>(1).</p> <h3>Bug fixes</h3>
<p>In <b>nbdkit-curl-plugin</b>(1), &quot;CURLINFO_CONTENT_LENGTH_DOWNLOAD_T&quot; is used (if available) so that file sizes up to 63 bits should now work on all platforms (Pino Toscano and Adrian Ambrożewicz).</p>
<p>nbdkit is now compatible with OCaml 4.10.</p>
<p><b>nbdkit-memory-plugin</b>(1) now supports &quot;size=0&quot; (Eric Blake).</p> <h3>Documentation</h3>
<p>Plugins which were actually added in nbdkit 1.0.0 are now documented as such properly.</p>
<p>Improved methods for probing plugins and filters are documented in <b>nbdkit-probing</b>(1).</p> <h3>Tests</h3>
<p>Old plugins from nbdkit 1.0, 1.2, 1.8 and 1.12 are now bundled with the nbdkit sources and tested to try to ensure that they do not accidentally regress. Note these are included as binary blobs. See <i>tests/old-plugins/README</i> for more information about this, including how to delete these tests.</p>
<p>Various tests, especially ones which rely on timeouts, have been made more stable so they should not fail on slow or overloaded machines.</p>
<p>Many tests now use libnbd and nbdsh (instead of libguestfs and guestfish) as the test client. This should improve the performance of the tests for most people.</p>
<p>The <i>--vsock</i> option (added in nbdkit 1.16) can now be tested if the host is running Linux ≥ 5.6 (Stefano Garzarella).</p> <h3>Build</h3>
<p>You can use &quot;./configure --disable-nbd-plugin&quot; to completely disable the NBD plugin.</p>
<p>The automake feature &quot;subdir-objects&quot; is no longer used, which may improve compatibility on platforms with ancient and buggy automake (RHEL 7 being one such platform).</p> <h3>Internals</h3>
<p>The explicit connection parameter passed around many functions in the server is now fetched from thread-local storage.</p>
<p>The server no longer calls the finalize method if prepare fails. Also failing to reopen the plugin from <b>nbdkit-retry-filter</b>(1) no longer hangs (Eric Blake).</p>
<p>&quot;git.orderfile&quot; was enhanced to make patches easier to read (Eric Blake).</p>
<p>Internal calls to methods like get_size, can_write will now no longer produce debug messages <i>if</i> the data is simply being returned from the internal cache (but calls into the plugin are still logged).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.18:</p>
<dl> 
<dt>Adrian Ambrożewicz</dt> 
<dd>(1 commit)</dd> 
<dt>Eric Blake</dt> 
<dd>(30 commits)</dd> 
<dt>Wiktor Gołgowski</dt> 
<dd>(1 commit)</dd> 
<dt>Richard W.M. Jones</dt> 
<dd>(130 commits)</dd> 
<dt>Nir Soffer</dt> 
<dd>(11 commits)</dd> 
<dt>Pino Toscano</dt> 
<dd>(1 commit)</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
