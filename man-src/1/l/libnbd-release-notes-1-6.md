---
title: "libnbd-release-notes-1.6(1)"
name: "libnbd-release-notes-1-6"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-6/"
description: "libnbd-release-notes-1.6 – release notes for libnbd 1.6"
---

<p>libnbd-release-notes-1.6 – release notes for libnbd 1.6</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.6. This describes the major changes since 1.4.</p>
<p>libnbd 1.6.0 was released on <b>7 January 2021</b>.</p> <h3>Security</h3>
<p>There were no security issues found in this release.</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<dl> 
<dt><b>nbd_set_strict_mode</b>(3)</dt> 
 
<dt><b>nbd_get_strict_mode</b>(3)</dt> 
<dd>This API allows you to control how libnbd handles requests from the program that it thinks would trigger undefined behaviour in the server (such as sending unknown commands, zero-sized or out-of-bounds requests, etc). Normally libnbd is very strict and will prevent you from sending such requests, but you can use this API to relax these restrictions, leaving it up to the server to handle or reject them. Some servers may crash if you do this.</dd> 
<dt><b>nbd_get_nr_meta_contexts</b>(3)</dt> 
 
<dt><b>nbd_get_meta_context</b>(3)</dt> 
 
<dt><b>nbd_clear_meta_contexts</b>(3)</dt> 
<dd>These APIs allow you to review or clear the requested metadata contexts.</dd> 
<dt><b>nbd_opt_list_meta_context</b>(3)</dt> 
 
<dt><b>nbd_aio_opt_list_meta_context</b>(3)</dt> 
<dd>Request that the server lists available metadata contexts. You can only use this in opt mode.</dd>
</dl>
<p>Thanks: Eric Blake for all of the new APIs.</p> <h3>Enhancements to existing APIs</h3>
<p><b>nbd_shutdown</b>(3) new flag &quot;LIBNBD_SHUTDOWN_ABANDON_PENDING&quot; drops any commands in flight which have not been sent to the server yet (Eric Blake).</p>
<p>All APIs which have flag (bitmask) parameters now define a &quot;LIBNBD_*_MASK&quot; constant allowing you to tell which bits represent valid flags at compilation time (Eric Blake).</p> <h3>New features</h3>
<p>The performance of the <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) tool has been greatly improved. Also it supports numerous new features.</p>
<p>New <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) <i>--map</i> option showing the allocated and sparse extents of an NBD server. This can also show other information such as dirty bitmaps.</p> <h3>Tools</h3>
<p><b><a href="/docs/linux/man/1-nbdfuse/">nbdfuse</a></b>(1) can now mount the NBD export on top of any regular file, it does not have to mount over a directory.</p>
<p><b>nbdsh</b>(1) now produces a nice error message if the URI in the <i>-u</i> option or the command in the <i>-c</i> option is wrong (Eric Blake).</p>
<p>New <b>nbdsh</b>(1) <i>--opt-mode</i> option which requests opt mode on the handle before connecting.</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) <i>--list</i> option now shows the supported metadata contexts of the server (Eric Blake).</p>
<p>The output of <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) is now usually printed atomically, ie. it will either print the complete output or an error message, but not partial output followed by an error.</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) can now decode &quot;qemu:allocation-depth&quot; metacontext (Eric Blake).</p> <h3>Other improvements and bug fixes</h3>
<p>Multiple improvements to handling of NBD protocol (Eric Blake).</p>
<p>Fix handling of booleans in Python bindings (Eric Blake).</p>
<p>Fix handling of flags parameters in OCaml bindings (Eric Blake).</p>
<p>Python style fixes (Eric Blake).</p>
<p>Fix multiple memory leaks (Eric Blake).</p>
<p>OCaml bindings now include ocamldoc-generated documentation, if ocamldoc is installed at build time.</p>
<p>The &quot;vector&quot; library from nbdkit is now used by libnbd, simplifying places where we used to use <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
