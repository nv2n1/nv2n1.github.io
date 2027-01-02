---
title: "Devel::MAT::Tool::ListDanglingPtrs(3)"
name: "devel-mat-tool-listdanglingptrs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-listdanglingptrs/"
description: "\"Devel::MAT::Tool::ListDanglingPtrs\" – display a list of SV pointer fields that do not point at known SVs"
---

<p>&quot;Devel::MAT::Tool::ListDanglingPtrs&quot; – display a list of SV pointer fields that do not point at known SVs</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool displays a list of fields from known SVs containing non-NULL addresses, but which do not point to other known SVs. These are so-called &quot;dangling pointers&quot;.</p> <h2>COMMANDS</h2> <h3>list-dangling-ptrs</h3>
<pre>   pmat&gt; list-dangling-ptrs
   CODE(proto) at 0x55b9d83ae3d8 has no constval SV at addr 0x55b9d83963f0
   ...
</pre>
<p>Prints a list of fields in SVs which do not point at other valid SVs.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
