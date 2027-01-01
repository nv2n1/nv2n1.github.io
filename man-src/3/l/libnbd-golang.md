---
title: "libnbd-golang(3)"
name: "libnbd-golang"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnbd-golang/"
description: "libnbd-golang – how to use libnbd from Go"
---

<p>libnbd-golang – how to use libnbd from Go</p> <h2>SYNOPSIS</h2>
<pre><code> import "libguestfs.org/libnbd"
 h, err := libnbd.Create()
 if err != nil {
     panic(err)
 }
 defer h.Close()
 uri := "nbd://localhost"
 err = h.ConnectUri(uri)
 if err != nil {
     panic(err)
 }
 size, err := h.GetSize()
 if err != nil {
     panic(err)
 }
 fmt.Printf("size of %s = %d\n", uri, size)</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents how to use libnbd to access Network Block Device (NBD) servers from the Go programming language. The Go bindings work very similarly to the C bindings so you should start by reading <b>libnbd</b>(3).</p> <h2>HANDLES</h2>
<p>Create a libnbd handle of type &quot;Libnbd&quot; by calling Create().</p>
<p>You can either close the handle explicitly by a deferred call to &quot;h.Close()&quot; or it will be closed automatically when it is garbage collected.</p> <h2>ERRORS</h2>
<p>Most calls return either a single &quot;LibnbdError&quot; or a pair &quot;(ret, LibnbdError)&quot;.</p> <h2>EXAMPLES</h2>
<p>This directory contains examples written in Go:</p>
<p>https://gitlab.com/nbdkit/libnbd/tree/master/golang/examples</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
