---
title: "attributes-blocksAndControlFlow(3)"
name: "attributes-blocksandcontrolflow"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attributes-blocksandcontrolflow/"
description: "Attributes_of_Blocks_and_Control-Flow-Statements – Attributes of Blocks and Control-Flow Statements."
---

<p>Attributes_of_Blocks_and_Control-Flow-Statements – Attributes of Blocks and Control-Flow Statements.</p> <h3></h3>
<table> <tr> <td>__attribute__((attr1)) {...}</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>For basic blocks and control-flow-statements the attribute is placed before the structure in question, for example:</p> <h3></h3>
<table> <tr> <td>__attribute__((attr1)) {...} for __attribute__((attr2)) (...) __attribute__((attr3)) {...}</td> </tr>
</table>  
<p>Here attr1 applies to the block in braces and attr2 and attr3 apply to the loop's control construct and body, respectively.</p>
<p>No attribute qualifiers for blocks and control-flow-statements are currently defined.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>attribute</b>(3clc), <b>attributes-types</b>(3clc), <b>attributes-variables</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 241, section 6.11.4 - Specifying Attributes of Blocks and Control...</p>
