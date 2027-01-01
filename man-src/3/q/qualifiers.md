---
title: "qualifiers(3)"
name: "qualifiers"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qualifiers/"
description: "Qualifiers – OpenCL qualifiers."
---

<p>Qualifiers – OpenCL qualifiers.</p> <h2>DESCRIPTION</h2>
<p>These are the qualifiers available in the OpenCL C programming language. Click on a category name in the table below to see information about specific qualifiers.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc)</td> <td>__read_only, read_only __write_only, write_only __read_write, read_write</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>Address Space Qualifiers</b></td> <td><b>local</b>(3clc) <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) <b>private</b>(3clc)</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>functionQualifiers</b>(3clc)</td> <td>__kernel, kernel __attribute__ with work_group_size_hint, reqd_work_group_size, vec_type_hint</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b><a href="/docs/linux/man/3-attributes-types/">attributes-types</a></b>(3clc)</td> <td>__attribute__ with aligned, packed</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-attributes-variables/">attributes-variables</a></b>(3clc)</td> <td>__attribute__ with aligned, packed, endian</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-attributes-blocksandcontrolflow/">attributes-blocksAndControlFlow</a></b>(3clc)</td> <td>__attribute__</td> </tr> <tr> <td><b>storageQualifiers</b>(3clc)</td> <td>typedef, extern, static</td> </tr> <tr> <td><b>C99 Type Qualifiers</b></td> <td>const, restrict, volatile The type qualifiers const, restrict and volatile as defined by the C99 specification are supported. These qualifiers cannot be used with <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc) and <b>otherDataTypes</b>(3clc) types. Types other than pointer types shall not use the restrict qualifier.</td> </tr>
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
<p>page 222, section 6.5 - Address Space Qualifiers</p>
