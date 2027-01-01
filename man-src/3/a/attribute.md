---
title: "attribute(3)"
name: "attribute"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attribute/"
description: "__attribute__"
---

<p>__attribute__</p> <h3></h3>
<table> <tr> <td>__attribute__ ((<i>attribute-list</i>)) attribute-list: attribute&lt;sub&gt;opt&lt;/sub&gt; attribute-list, attribute&lt;sub&gt;opt&lt;/sub&gt; attribute: attribute-token attribute-argument-clause&lt;sub&gt;opt&lt;/sub&gt; attribute-token: identifier attribute-argument-clause: ( attribute-argument-list ) attribute-argument-list: attribute-argument attribute-argument-list, attribute-argument attribute-argument: assignment-expression</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>This section describes the syntax with which __attribute__ may be used, and the constructs to which attribute specifiers bind.</p>
<p>An attribute specifier is of the form <b>__attribute__ ((</b><b></b><i>attribute-list</i><b>))</b>.</p>
<p>This syntax is taken directly from GCC but unlike GCC, which allows attributes to be applied only to functions, types, and variables, OpenCL attributes can be associated with:</p>

<p>•<b>attributes-types</b>(3clc)</p>

<p>•<b>functionQualifiers</b>(3clc)</p>

<p>•<b>attributes-variables</b>(3clc)</p>

<p>•<b>attributes-blocksAndControlFlow</b>(3clc)</p>

<p>•<b>attributes-blocksAndControlFlow</b>(3clc)</p>
<p>In general, the rules for how an attribute binds for a given context are non-trivial and the reader is pointed to GCC's documentation and Maurer and Wong's paper (See the &quot;References&quot; section in the <b>OpenCL specification</b>[1] for details.)</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[2]</p> <h2>SEE ALSO</h2>
<p><b>attributes-types</b>(3clc), <b>attributes-variables</b>(3clc), <b>attributes-blocksAndControlFlow</b>(3clc), <b>functionQualifiers</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL specification</dd>
</dl>
<p>page 355, section 11 - References (to Wong paper)</p>
<dl> 
<dt> 2.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 236, section 6.11. - Attribute Qualifiers</p>
