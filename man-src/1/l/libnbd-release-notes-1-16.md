---
title: "libnbd-release-notes-1.16(1)"
name: "libnbd-release-notes-1-16"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-16/"
description: "libnbd-release-notes-1.16 – release notes for libnbd 1.16"
---

<p>libnbd-release-notes-1.16 – release notes for libnbd 1.16</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.16. This describes the major changes since 1.14.</p>
<p>libnbd 1.16.0 was released on <b>18 April 2023</b>.</p> <h3>Security</h3>
<p>No security issues were found in this release.</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<p>New API <b>nbd_supports_vsock</b>(3) can be used to test if the client has vsock support (Eric Blake).</p>
<p>New API <b>nbd_poll2</b>(3) which allows an extra file descriptor to be passed in (Ming Lei).</p>
<p>New <b>nbd_stats_bytes_sent</b>(3), <b>nbd_stats_bytes_received</b>(3), <b>nbd_stats_chunks_sent</b>(3) and <b>nbd_stats_chunks_received</b>(3) APIs which expose the number of bytes and messages sent and received on the current connection (Eric Blake).</p>
<p>New <b>nbd_opt_list_meta_context_queries</b>(3) and <b>nbd_aio_opt_list_meta_context_queries</b>(3) APIs allow you to query the available meta contexts interactively with the server during the negotiation phase of the protocol (Eric Blake).</p>
<p>New <b>nbd_set_request_meta_context</b>(3) lets you control whether the meta context is set during negotiation. This can make certain operations faster, especially &quot;nbdinfo --list&quot;. (Eric Blake)</p>
<p>New <b>nbd_opt_set_meta_context</b>(3), <b>nbd_opt_set_meta_context_queries</b>(3), <b>nbd_aio_opt_set_meta_context</b>(3) and <b>nbd_aio_opt_set_meta_context_queries</b>(3) APIs let you request meta contexts when using <b>nbd_set_opt_mode</b>(3) (Eric Blake).</p>
<p>New <b>nbd_opt_structured_reply</b>(3) and <b>nbd_aio_opt_structured_reply</b>(3) APIs let you fine-tune when structured replies are requested during the negotiation phase (Eric Blake).</p>
<p>New <b>nbd_opt_starttls</b>(3) and <b>nbd_aio_opt_starttls</b>(3) APIs let you fine-tune when STARTTLS is negotiated (Eric Blake).</p>
<p>New <b>nbd_set_socket_activation_name</b>(3) and <b>nbd_get_socket_activation_name</b>(3) APIs which allow you to name the socket used for socket activation. Certain servers such as qemu-storage-daemon will use this name on the command line and in scripts. (Thanks Laszlo Ersek).</p> <h3>Enhancements to existing APIs</h3>
<p><b>nbd_connect_command</b>(3) called with NULL argv parameter previously crashed, but now returns an error (Eric Blake).</p>
<p><b>nbd_opt_list_meta_context</b>(3) can now be called without having negotiated structured replies (Eric Blake).</p>
<p><b>nbd_set_strict_mode</b>(3) has a new &quot;LIBNBD_STRICT_PAYLOAD&quot; flag which can be used to control whether send oversize messages, in order to test servers (Eric Blake).</p>
<p>C API pointer parameters that cannot be NULL are now annotated with &quot;attribute((nonnull))&quot; (if the compiler supports it) so that you will get a compile time warning if they are used improperly (thanks Eric Blake).</p>
<p>C APIs which allocate are now marked with &quot;attribute((malloc))&quot; and similar attributions to improve static analysis of programs using libnbd (Eric Blake).</p>
<p>C APIs expressing flag values now use unsigned types, removing some undefined corner-cases with bitwise math on signed ints. This change is API and ABI backwards compatible. (Eric Blake)</p> <h3>Tools</h3>
<p>New <b>nbdublk</b>(1) program which is used to create a Linux <i>/dev/ublkb&lt;N&gt;</i> block device from an NBD server (thanks Ming Lei).</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) now has colorized output (use <i>--no-color</i> to disable).</p>
<p>nbdinfo has new <i>--is tls</i> and <i>--can structured-reply</i> options to let you test for these features on the server (Eric Blake).</p>
<p><b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) now writes progress messages to stderr (previously they were written to <i>/dev/tty</i>). This makes it consistent with other tools like dd. (Eric Blake).</p>
<p><b>nbdsh</b>(1) options <i>-c</i> and <i>-u</i> can now be interleaved, making it easier to toggle optional URI features (Eric Blake).</p> <h3>Language bindings</h3>
<p>Documentation for the OCaml bindings now includes parameter names.</p>
<p>The OCaml bindings now return OCaml error values in exceptions instead of raw C errno numbers.</p>
<p>OCaml bindings now support <b>nbd_aio_connect</b>(3) which uses the sockaddr type directly.</p>
<p>The Python bindings now have an explicit &quot;h.close()&quot; method. Letting the handle go out of scope still works for closing the handle, but now you have the choice to explicitly close the handle before it goes out of scope. If you try to use the handle after closing it, a new &quot;nbd.ClosedHandle&quot; exception will be thrown.</p>
<p>The Python bindings now provide a contextlib decorated function, so you can write the more natural &quot;with nbd.nbd() as h: ...&quot;</p> <h3>Tests</h3>
<p>Wider CI coverage (Eric Blake).</p> <h3>Other improvements and bug fixes</h3>
<p>The state machine can now cope with and recover from some bad structured reply messages and unknown cookies sent by the server (Eric Blake).</p>
<p>The library is now annotated with &quot;-z nodelete&quot;, preventing it from being &quot;really&quot; unloaded when you call <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3). This is the only way to prevent a crash in multi-threaded code. See commit 368e3d0d5a887 for details.</p>
<p>Improve debugging when the handle enters the %DEAD state.</p>
<p>The library is now much more POSIX-compliant and resilient when running subcommands, no longer relying on quirks of the glibc implementation of execvp and other non-async-signal-safe functions (Laszlo Ersek).</p>
<p>Source files reformatted to use ≤ 80 columns (Laszlo Ersek).</p> <h3>Build</h3>
<p>Fix build on Alpine Linux + musl which declares &quot;AF_VSOCK&quot; but does not define the associated structures (Eric Blake).</p>
<p>Python distutils, deprecated in Python ≥ 3.10, has been replaced by sysconfig (thanks Miro Hrončok).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Daniel P. Berrangé</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Ming Lei</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
