---
title: "accessQualifiers(3)"
name: "accessqualifiers"
section: "3"
letter: "a"
url: "/docs/linux/man/3-accessqualifiers/"
description: "Access_Qualifiers – Access Qualifiers for image memory objects."
---

<p>Access_Qualifiers – Access Qualifiers for image memory objects.</p> <h3></h3>
<table> <tr> <td>__read_only __write_only read_only write_only</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>Image objects specified as arguments to a kernel can be declared to be read-only or write-only. A kernel cannot read from and write to the same image object. The <b>__read_only</b> (or <b>read_only</b>) and <b>__write_only</b> (or <b>write_only</b>) qualifiers must be used with image object arguments to declare if the image object is being read or written by a kernel. The default qualifier is <b>__read_only</b>.</p> <h2>NOTES</h2>
<p>The <b>__read_only</b>, <b>__write_only</b>, <b>__read_write</b>, <b>read_only</b>, <b>write_only</b> and <b>read_write</b> names are reserved for use as access qualifiers and shall not be used otherwise.</p> <h3>Example</h3>
<p>In the example below, <b>imageA</b> is a read-only 2D image object, and <b>imageB</b> is a write-only 2D image object.</p>
<table> <tr> <td>__kernel void foo (read_only image2d_t imageA, write_only image2d_t imageB) { ... }</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 226, section 6.6 - Access Qualifiers</p>
