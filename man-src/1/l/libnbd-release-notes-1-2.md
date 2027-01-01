---
title: "libnbd-release-notes-1.2(1)"
name: "libnbd-release-notes-1-2"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-2/"
description: "libnbd-release-notes-1.2 – release notes for libnbd 1.2"
---

<p>libnbd-release-notes-1.2 – release notes for libnbd 1.2</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.2. This describes the major changes since 1.0.</p>
<p>libnbd 1.2.0 was released on 14th November 2019.</p> <h3>Security</h3>
<p>Two security problems were found during development of libnbd 1.2. Both were backported to the 1.0 stable branch. Upgrading is highly advisable.</p>
<p><i>CVE-2019-14842 protocol downgrade attack when using </i><i>&quot;LIBNBD_TLS_REQUIRE&quot;</i></p>
<p>See the full announcement and links to mitigation, tests and fixes here: https://www.redhat.com/archives/libguestfs/2019-September/msg00128.html</p>
<p><i>remote code execution vulnerability</i></p>
<p>See the full announcement here: https://www.redhat.com/archives/libguestfs/2019-October/msg00060.html</p> <h3>New APIs</h3>
<dl> 
<dt><b>nbd_can_fast_zero</b>(3)</dt> 
<dd>Test support by the server for fast zeroing (Eric Blake).</dd> 
<dt><b>nbd_connect_socket</b>(3)</dt> 
 
<dt><b>nbd_aio_connect_socket</b>(3)</dt> 
<dd>Connect to a local connected socket which you create in your main program using your own chosen method.</dd> 
<dt><b>nbd_connect_systemd_socket_activation</b>(3)</dt> 
 
<dt><b>nbd_aio_connect_systemd_socket_activation</b>(3)</dt> 
<dd>Connect to local processes that support systemd socket activation.</dd> 
<dt><b>nbd_connect_vsock</b>(3)</dt> 
 
<dt><b>nbd_aio_connect_vsock</b>(3)</dt> 
<dd>Used to connect to servers over &quot;AF_VSOCK&quot;.</dd> 
<dt><b>nbd_get_handshake_flags</b>(3)</dt> 
 
<dt><b>nbd_set_handshake_flags</b>(3)</dt> 
 
<dt><b>nbd_get_request_structured_replies</b>(3)</dt> 
 
<dt><b>nbd_set_request_structured_replies</b>(3)</dt> 
 
<dt><b>nbd_get_structured_replies_negotiated</b>(3)</dt> 
<dd>Can be used when testing NBD servers to avoid various NBD features (Eric Blake).</dd> 
<dt><b>nbd_get_protocol</b>(3)</dt> 
<dd>Get the NBD protocol variant that the server supports.</dd> 
<dt><b>nbd_get_tls_negotiated</b>(3)</dt> 
<dd>Did we actually negotiate a TLS connection?</dd> 
<dt><b>nbd_set_uri_allow_local_file</b>(3)</dt> 
 
<dt><b>nbd_set_uri_allow_tls</b>(3)</dt> 
 
<dt><b>nbd_set_uri_allow_transports</b>(3)</dt> 
<dd>These can be used to filter NBD URIs before calling <b>nbd_connect_uri</b>(3).</dd>
</dl> <h3>New features</h3>
<p>New tool <b><a href="/docs/linux/man/1-nbdfuse/">nbdfuse</a></b>(1) lets you create a loop-mounted file backed by an NBD server without needing root.</p>
<p>&quot;AF_VSOCK&quot; is now a supported protocol (thanks Stefan Hajnoczi and Stefano Garzarella).</p>
<p>Support for the &quot;FAST_ZERO&quot; flag (Eric Blake).</p>
<p>Allow disabling certain protocol features, to make it easier to test servers (Eric Blake).</p>
<p>Stack-allocated Variable Length Arrays (VLAs) are now banned throughout the library, making the library easier to consume from threads and other small stack situations.</p>
<p>Reproducible builds (Chris Lamb).</p>
<p>Support for filtering potentially dangerous or undesirable NBD URI features.</p> <h3>Documentation</h3>
<p>Many improvements to the generated manual pages, including:</p>
<ul> <li>Separate &quot;RETURN VALUE&quot; and &quot;ERRORS&quot; sections for each API function.</li> <li>Example code.</li> <li>Relevant links can be added to the &quot;SEE ALSO&quot; section.</li> <li>Link to NBD URI specification where relevant, and improve documentation around what URIs libnbd supports.</li> <li>Document libnbd version number scheme.</li> <li>Document limits on export name length, encoding etc.</li>
</ul>
<p>New <b>libnbd-security</b>(3) man page listing past security issues and remediations (Eric Blake).</p> <h3>Tools</h3>
<p><b>nbdsh</b>(1) has a new <i>--base-allocation</i> option which can be used to request &quot;base:allocation&quot; metadata context.</p>
<p>New <b>nbdsh</b>(1) <i>--uri</i> (<i>-u</i>) option to connect to URIs.</p> <h3>Tests</h3>
<p>You can now fuzz libnbd using either American Fuzzy Lop or clang’s libFuzzer.</p>
<p>Add unit tests for <b>nbdsh</b>(1) (Eric Blake).</p>
<p>Improved interop testing with various NBD servers and features.</p> <h3>Other improvements and bug fixes</h3>
<p><b>nbd_connect_tcp</b>(3) now tries to return the correct <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) from the underlying <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) call when that fails.</p>
<p>The <i>nbd-protocol.h</i> header file is now shared between libnbd and nbdkit.</p>
<p>Better fork-safety in &quot;nbd_connect_*&quot; APIs.</p>
<p>The code was analyzed with Coverity and various problems identified and fixed.</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
