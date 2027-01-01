---
title: "libnbd-release-notes-1.4(1)"
name: "libnbd-release-notes-1-4"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-4/"
description: "libnbd-release-notes-1.4 – release notes for libnbd 1.4"
---

<p>libnbd-release-notes-1.4 – release notes for libnbd 1.4</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.4. This describes the major changes since 1.2.</p>
<p>libnbd 1.4.0 was released on 25 August 2020.</p> <h3>Security</h3>
<p>There were no security issues found in this release. If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<dl> 
<dt><b>nbd_set_opt_mode</b>(3)</dt> 
 
<dt><b>nbd_get_opt_mode</b>(3)</dt> 
 
<dt><b>nbd_aio_is_negotiating</b>(3)</dt> 
<dd>libnbd 1.4 adds a new “negotiating” state during NBD handshaking. For backwards compatibility programs must request this before starting the connection by calling <b>nbd_set_opt_mode</b>(3). You can find out if the connection is in this state by calling <b>nbd_aio_is_negotiating</b>(3). <p>For an in-depth description of how this extra state can be used to negotiate server options, see &quot;CONTROLLING NEGOTIATION&quot; in <b>libnbd</b>(3).</p> </dd> 
<dt><b>nbd_aio_opt_abort</b>(3)</dt> 
 
<dt><b>nbd_opt_abort</b>(3)</dt> 
<dd>During the negotiating state, abort the connection.</dd> 
<dt><b>nbd_aio_opt_go</b>(3)</dt> 
 
<dt><b>nbd_opt_go</b>(3)</dt> 
<dd>During the negotiating state, complete the handshake.</dd> 
<dt><b>nbd_aio_opt_info</b>(3)</dt> 
 
<dt><b>nbd_opt_info</b>(3)</dt> 
<dd>During the negotiating state, request full information about the server export.</dd> 
<dt><b>nbd_aio_opt_list</b>(3)</dt> 
 
<dt><b>nbd_opt_list</b>(3)</dt> 
<dd>During the negotiating state, request the list of exports that the server provides.</dd> 
<dt><b>nbd_get_block_size</b>(3)</dt> 
<dd>Return the minimum, preferred or maximum block size constraints for requests sent to the server.</dd> 
<dt><b>nbd_get_canonical_export_name</b>(3)</dt> 
<dd>Return the canonical export name that the server defaults to. This information may only be available if you call <b>nbd_set_full_info</b>(3) before connecting.</dd> 
<dt><b>nbd_get_export_description</b>(3)</dt> 
<dd>Return the optional text description of the current export. This information may only be available if you call <b>nbd_set_full_info</b>(3) before connecting.</dd> 
<dt><b>nbd_set_full_info</b>(3)</dt> 
 
<dt><b>nbd_get_full_info</b>(3)</dt> 
<dd>Enable extended information about exports from the server.</dd>
</dl>
<p>Thanks: Eric Blake for all of the new APIs.</p> <h3>New features</h3>
<p>Bindings are now available in the Go programming language.</p>
<p>FreeBSD and OpenBSD are now fully supported platforms.</p>
<p>Bash tab completion is available for all of the command line tools.</p> <h3>Documentation</h3>
<p>Verbatim text in man pages that wrapped over several lines is now typeset correctly.</p>
<p>Links within the documentation have been enhanced, and are now checked for correctness.</p> <h3>Tools</h3>
<p>New <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) tool lets you copy between an NBD server and a local file, or stream to and from an NBD server.</p>
<p>New <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) tool lets you print extended information about an NBD server’s exports (Eric Blake).</p> <h3>Tests</h3>
<p>Test sockets are created in <i>/tmp</i> (instead of the local directory). This stops the test suite from failing if the local directory path is longer than the Unix domain socket maximum path length.</p> <h3>Other improvements and bug fixes</h3>
<p>Trace messages have been improved: long strings are truncated, strings with non-printable characters are escaped, and lists of strings are printed.</p>
<p>The generator was split from a large single script into several small files. To build from git the OCaml bytecode compiler (<b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1)) is now required instead of the interpreter (<b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1)).</p>
<p>Long login names are supported in <b>nbd_get_tls_username</b>(3).</p>
<p>The handle name in <b>nbdsh</b>(1) is now set to &quot;nbdsh&quot; (instead of a randomly generated name).</p>
<p>Compatibility with OCaml 4.10.0 and 4.11.0.</p>
<p>Python AIO buffer adds a new &quot;is_zero&quot; method allowing Python clients to do sparsification when copying.</p>
<p>Compatibility with Python 3.9.</p>
<p>External C programs can now be compiled against libnbd’s build directory using &quot;../libnbd/run ./configure&quot;.</p>
<p>Honggfuzz can be used as another external fuzzing option.</p>
<p>Fix compilation with glibc 2.32 which deprecates &quot;sys_errlist&quot;.</p>
<p>Many examples added or extended to demonstrate uses of the new APIs (Eric Blake).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
