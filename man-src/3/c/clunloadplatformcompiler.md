---
title: "clUnloadPlatformCompiler(3)"
name: "clunloadplatformcompiler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clunloadplatformcompiler/"
description: "clUnloadPlatformCompiler – Allows the implementation to release the resources allocated by the OpenCL compiler for platform."
---

<p>clUnloadPlatformCompiler – Allows the implementation to release the resources allocated by the OpenCL compiler for platform.</p> <h2></h2>
<p><b>cl_int clUnloadPlatformCompiler(cl_platform_id </b><i>platform</i><b>);</b></p> <h2>NOTES</h2>
<p>This is a hint from the application and does not guarantee that the compiler will not be used in the future or that the compiler will actually be unloaded by the implementation. Calls to <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc), or <b>clLinkProgram</b>(3clc) after <b>clUnloadPlatformCompiler</b> will reload the compiler, if necessary, to build the appropriate program executable.</p> <h2>ERRORS</h2>
<p><b>clUnloadPlatformCompiler</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_PLATFORM if <i>platform</i> is not a valid platform.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 149, section 5.6.6 - Unloading the OpenCL Compiler</p>
