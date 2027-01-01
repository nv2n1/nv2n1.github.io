---
title: "nbdkit-release-notes-1.16(1)"
name: "nbdkit-release-notes-1-16"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-16/"
description: "nbdkit-release-notes-1.16 – release notes for nbdkit 1.16"
---

<p>nbdkit-release-notes-1.16 – release notes for nbdkit 1.16</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.16. This describes the major changes since 1.14.</p>
<p>nbdkit 1.16.0 was released on 14th November 2019.</p> <h3>Security</h3>
<p>Two security issues were found during development of nbdkit 1.16. Fixes for these were backported to older stable branches. Upgrading to the fixed versions is highly recommended. The new <b>nbdkit-security</b>(1) man page contains an up to date list of past security issues.</p>
<p><i>CVE-2019-14850 denial of service due to premature opening of back-end connection</i></p>
<p>See the full announcement and links to mitigation, tests and fixes here: https://www.redhat.com/archives/libguestfs/2019-September/msg00084.html</p>
<p><i>CVE-2019-14851 assertion failure by issuing commands in the wrong order</i></p>
<p>This CVE was caused by the fix to the previous issue.</p>
<p>See the full announcement and links to mitigation, tests and fixes here: https://www.redhat.com/archives/libguestfs/2019-September/msg00272.html</p> <h3>New features</h3>
<p>Add support for fast zeroing. Plugins can expose this using the new &quot;.can_fast_zero&quot; method (Eric Blake).</p>
<p><b>nbdkit-partitioning-plugin</b>(1) allows use of &quot;mbr-id=default&quot; or &quot;type-guid=default&quot; to go back to the default MBR byte or partition type GUID.</p>
<p>New <i>--mask-handshake</i> server flag can be used for testing client feature negotiation (Eric Blake).</p>
<p>The client export name is passed to <b>nbdkit-captive</b>(1) <i>--run</i> parameter as $exportname (Eric Blake).</p>
<p>Captive <i>--run</i> commands which fail (eg. aborting) now cause nbdkit to exit with an error instead of errors being silently ignored (Eric Blake).</p>
<p>File descriptors can be passed to password parameters, eg: &quot;password=-3&quot; which means that the password should be read from file descriptor 3.</p>
<p>nbdkit can now serve over the &quot;AF_VSOCK&quot; protocol (thanks Stefan Hajnoczi).</p>
<p>New <i>--log=null</i> option discards error messages.</p> <h3>Plugins</h3>
<p>Python 2 support has been <b>dropped</b> from <b>nbdkit-python-plugin</b>(3) in line with Python 2 end of life at the beginning of 2020. Python ≥ 3.3 is required by this plugin. If you wish to continue to use Python 2 then you will need to use nbdkit 1.14.</p>
<p>New <b>nbdkit-info-plugin</b>(1) which returns various server information back to the client. It can be used for testing server latency amongst other things.</p>
<p><b>nbdkit-data-plugin</b>(1) now allows you to write &quot;BYTE*N&quot; to get repeated bytes (eg. &quot;nbdkit data data=&quot;0x55*4096&quot;&quot;).</p>
<p><b>nbdkit-ssh-plugin</b>(1) new parameter &quot;compression=true|false&quot; to control transport compression.</p>
<p><b>nbdkit-vddk-plugin</b>(1) is no longer compiled on non-x86 platforms since VMware has only ever shipped VDDK on x86.</p>
<p><b>nbdkit-sh-plugin</b>(3) scripts can now see the client exportname and can use the &quot;magic_config_key&quot; feature.</p> <h3>Filters</h3>
<p>New <b>nbdkit-retry-filter</b>(1) which can reopen the plugin transparently on certain types of failures (lots of help from Eric Blake).</p> <h3>API</h3>
<p>Macros &quot;NBDKIT_VERSION_MAJOR&quot;, &quot;NBDKIT_VERSION_MINOR&quot;, &quot;NBDKIT_VERSION_MICRO&quot; expose the compile-time version of nbdkit to plugins and filters (Eric Blake).</p>
<p>Filters (which unlike plugins do <i>not</i> have a public stable API) must now exactly match the version of nbdkit when loaded (Eric Blake).</p>
<p>New &quot;.can_fast_zero&quot; method (Eric Blake).</p>
<p>New &quot;nbdkit_export_name&quot; server function for reading the export name passed by the client.</p>
<p>New &quot;nbdkit_peer_name&quot; server function to return the client address (like <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2)).</p>
<p>New server functions for safely parsing integers: &quot;nbdkit_parse_int&quot;, &quot;nbdkit_parse_unsigned&quot;, &quot;nbdkit_parse_int8_t&quot;, &quot;nbdkit_parse_uint8_t&quot;, &quot;nbdkit_parse_int16_t&quot;, &quot;nbdkit_parse_uint16_t&quot;, &quot;nbdkit_parse_int32_t&quot;, &quot;nbdkit_parse_uint32_t&quot;, &quot;nbdkit_parse_int64_t&quot;, &quot;nbdkit_parse_uint64_t&quot;.</p> <h3>Bug fixes</h3>
<p>&quot;.trim&quot; with FUA flag set now works (Eric Blake).</p> <h3>Documentation</h3>
<p>The previous release notes have been turned into man pages.</p> <h3>Tests</h3>
<p>Several tests now optionally use <b>nbdsh</b>(1) instead of qemu-io.</p>
<p>You can now fuzz nbdkit using either American Fuzzy Lop or clang’s libFuzzer.</p>
<p>Several tests have had sleep times increased to make them more stable when run on slow or heavily loaded machines.</p> <h3>Internals</h3>
<p>Reproducible builds (Chris Lamb).</p>
<p>Compile code with <i>-Wshadow</i> warning (Eric Blake).</p>
<p>The internal backend system has been extensively overhauled. In particular this means that we now validate request ranges as requests are passed between filters and down to the plugin, making it easier to find bugs in filters early (Eric Blake).</p>
<p>Plugin size and &quot;can_*&quot; flags are cached more aggressively by the server (Eric Blake).</p>
<p>Variable Length Arrays (VLAs) on stack are now banned throughout the code.</p>
<p>The <i>nbd-protocol.h</i> header describing the NBD protocol is now shared with <b>libnbd</b>(3).</p>
<p>Plugin &quot;.unload&quot; method is now called after all worker threads have exited, avoiding races at server shutdown.</p>
<p>Code was audited using Coverity and various problems were fixed.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
