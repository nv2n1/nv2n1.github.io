---
title: "libnbd-ocaml(3)"
name: "libnbd-ocaml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnbd-ocaml/"
description: "libnbd-ocaml – how to use libnbd from OCaml"
---

<p>libnbd-ocaml – how to use libnbd from OCaml</p> <h2>SYNOPSIS</h2>
<pre><code> let nbd = NBD.create () in
 NBD.connect_uri nbd "nbd://localhost";
 let size = NBD.get_size nbd in
 printf "%Ld\n" size;
 NBD.close ()</code></pre><p>Alternate syntax which ensures that close is called even if an exception is thrown:</p><pre><code> let size =
   NBD.with_handle (
     fun nbd -&gt;
       NBD.connect_uri nbd "nbd://localhost";
       NBD.get_size nbd
   ) in
 printf "%Ld\n" size</code></pre><p>To compile:</p><pre><code> ocamlopt -I +nbd mlnbd.cmxa prog.ml -o prog</code></pre><p>or using findlib:</p><pre><code> ocamlfind opt -package nbd -linkpkg prog.ml -o prog</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents how to use libnbd to access Network Block Device (NBD) servers from the OCaml programming language.</p>
<p>The OCaml bindings work very similarly to the C bindings so you should start by reading <b>libnbd</b>(3).</p>
<p>For OCaml API documentation see <b>NBD</b>(3).</p> <h2>HANDLES</h2>
<p>Create a libnbd handle of type &quot;NBD.t&quot; by calling &quot;NBD.create ()&quot;.</p>
<p>You can either close the handle explicitly by calling &quot;NBD.close&quot; or it will be closed automatically when it is garbage collected. If you call any other method on a handle which you have explicitly closed then the API will throw an &quot;NBD.Closed&quot; exception.</p>
<p>&quot;NBD.with_handle&quot; can be used to make sure the handle is closed in a timely manner. See the example in the &quot;SYNOPSIS&quot; above.</p> <h2>ERRORS</h2>
<p>Libnbd errors are turned automatically into exceptions of type:</p>

<pre> NBD.Error (str, Unix.error option)
</pre>
<p>The first exception parameter is a string which is the printable error message. The second is the OCaml &quot;Unix.error&quot; code, if available (see <b>nbd_get_errno</b>(3)).</p> <h3>Callbacks with &quot;int ref&quot; error parameter</h3>
<p>Some callbacks take an error parameter of type &quot;int ref&quot;, corresponding to the &quot;int *error&quot; passed to those callbacks in C. See also: &quot;Callbacks with &quot;int *error&quot; parameter&quot; in <b>libnbd</b>(3)</p>
<p>If an error occurs during the callback you can update the &quot;int&quot; in the reference, setting it to a <i>C-compatible errno</i>. To convert an OCaml &quot;Unix.error&quot; into a C-compatible errno call &quot;NBD.errno_of_unix_error&quot;.</p> <h2>EXAMPLES</h2>
<p>This directory contains examples written in OCaml:</p>
<p>https://gitlab.com/nbdkit/libnbd/tree/master/ocaml/examples</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3), <b>NBD</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
