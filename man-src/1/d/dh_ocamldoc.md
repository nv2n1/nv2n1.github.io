---
title: "dh_ocamldoc(1)"
name: "dh_ocamldoc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_ocamldoc/"
description: "dh_ocamldoc – Generates documentation for OCaml libraries"
---

<p>dh_ocamldoc – Generates documentation for OCaml libraries</p> <h2>SYNOPSIS</h2>
<pre><code>dh_ocamldoc [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_ocamldoc looks for all files matching &quot;debian/$package.ocamldoc*&quot; where it can find the flags that will be given to ocamldoc, which will be called with all the .mli files (or .ml if there is no matching .mli) found in debian/package/usr/lib/ocaml. Each &quot;.ocamldoc*&quot; file is used to generate a different documentation where the part coming after &quot;ocamldoc&quot; in the filename is used as document ID in the doc-base file.</p>
<p>You can have several flags per line. Lines beginning with &quot;--include&quot; have a special meaning: whatever follows &quot;--include&quot; will be considered as a list of directories where .mli or .ml files will be searched for the documentation generation. The directories will also be added to ocamldoc library search path. This can be useful for generating the documentation in its own binary package. Note that, to that end, you should ensure that the package shipping the documentation is treated by dh_ocamldoc after the package shipping the actual objects.</p>
<p>The &quot;-d&quot; flag is detected and used to generate the appropriate doc-base file. It contains the path of the documentation directory and is relative to &quot;/usr/share/doc/$package/&quot;. The default value is &quot;html/api&quot;.</p>
<p>dh_ocamldoc detects automatically if &quot;ocamlfind ocamldoc&quot; should be called instead of plain &quot;ocamldoc&quot; (it does so by looking for common ocamlfind options such as: -package, -predicates, etc.).</p>
<p>Lines starting with &quot;#&quot; in *ocamldoc files are comments and hence ignored.</p>
<p>If you want to install the documentation present in upstream's tarball (if any), you may add &quot;--doc-base-generate&quot; in your .ocamldoc file in order to tell dh_ocamldoc generate the .doc-base file only.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b> <i>files</i></dt> 
<dd>Exclude files from documentation processing.</dd> 
<dt><b>-u</b> <i>flags</i></dt> 
<dd>Additional flags to &quot;ocamldoc&quot; or &quot;ocamlfind ocamldoc&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>dh_ocaml</b>(1)</p>
<p>This program is meant to be used together with debhelper.</p> <h2>AUTHOR</h2>
<p>Mehdi Dogguy &lt;mehdi@debian.org&gt;</p>
