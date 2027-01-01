---
title: "EXTENSION(3)"
name: "extension"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extension/"
description: "EXTENSION – A #pragma directive to set the behavior for OpenCL extensions."
---

<p>EXTENSION – A #pragma directive to set the behavior for OpenCL extensions.</p> <h3></h3>
<table> <tr> <td>#pragma OPENCL EXTENSION <i>extension_name</i> : <i>behavior</i> #pragma OPENCL EXTENSION all : <i>behavior</i></td> </tr>
</table>
 <h2>PARAMETERS</h2>
<p><i> </i><i></i><i> extension_name </i></p>
<p>The name of the extension. The <i>extension_name</i> will have names of the form <b>cl_khr_</b>&lt;<i>name</i>&gt; for an extension approved by the OpenCL working group and will have names of the form <b>cl_</b>&lt;<i>vendor_name</i>&gt;_&lt;<i>name</i>&gt; for vendor extensions. The token <b>all</b> means that the behavior applies to all extensions supported by the compiler. The table below shows the legal values for <i>extension_name</i>:</p><table border="1" style="border-style: solid;"> <tr> <td><b>Extension name</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>cl_khr_int64_base_atomics</b>(3clc)</td> <td>64-bit integer base atomic operations</td> </tr> <tr> <td><b>cl_khr_int64_extended_atomics</b>(3clc)</td> <td>64-bit integer extended atomic operations</td> </tr> <tr> <td><b>cl_khr_3d_image_writes</b>(3clc)</td> <td>Writes to 3D image objects</td> </tr> <tr> <td><b>cl_khr_fp16</b>(3clc)</td> <td>Half-precision floating-point</td> </tr> <tr> <td>cl_apple_gl_sharing</td> <td>MacOS X OpenGL sharing</td> </tr> <tr> <td><b>cl_khr_gl_sharing</b>(3clc)</td> <td>OpenGL sharing</td> </tr> <tr> <td><b>cl_khr_gl_event</b>(3clc)</td> <td>CL event objects from GL sync objects</td> </tr> <tr> <td><b>cl_khr_d3d10_sharing</b>(3clc)</td> <td>Sharing memory objects wth Direct3D 10</td> </tr> <tr> <td><b>cl_khr_d3d11_sharing</b>(3clc)</td> <td>Sharing memory objects wth Direct3D 11</td> </tr> <tr> <td><b>cl_khr_dx9_media_sharing</b>(3clc)</td> <td>Sharing memory objects wth Direct3D 9</td> </tr> <tr> <td><b>cl_khr_icd</b>(3clc)</td> <td>Access Khronos OpenCL installable client driver loader (ICD Loader.</td> </tr>
</table>
 <p><i> </i><i></i><i> behavior </i></p>
<p>One of the following values:</p><table border="1" style="border-style: solid;"> <tr> <td><b>behavior</b></td> <td><b>Description</b></td> </tr> <tr> <td>enable</td> <td>Behave as specified by the extension <i>extension_name</i>. Report an error on the <b>#pragma OPENCL EXTENSION</b> if the <i>extension_name</i> is not supported, or if <b>all</b> is specified.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>disable</td> <td>Behave (including issuing errors and warnings) as if the extension <i>extension_name</i> is not part of the language definition. If <b>all</b> is specified, then behavior must revert back to that of the non-extended core version of the language being compiled to. Warn on the <b>#pragma OPENCL EXTENSION</b> if the extension <i>extension_name</i> is not supported.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The <b>#pragma OPENCL EXTENSION</b> directive is a simple, low-level mechanism to set the behavior for each extension. It does not define policies such as which combinations are appropriate; those must be defined elsewhere. The order of directives matter in setting the behavior for each extension. Directives that occur later override those seen earlier. The <b>all</b> variant sets the behavior for all extensions, overriding all previously issued extension directives, but only if the <i>behavior</i> is set to <b>disable</b>.</p>
<p>The initial state of the compiler is as if the directive <b>#pragma OPENCL EXTENSION all : disable</b> was issued, telling the compiler that all error and warning reporting must be done according to this specification, ignoring any extensions.</p>
<p>Every extension which affects the OpenCL language semantics, syntax or adds built-in functions to the language must create a preprocessor #define that matches the extension name string. This #define would be available in the language if and only if the extension is supported on a given implementation.</p> <h2>NOTES</h2>
<p>This document describes the list of optional features supported by OpenCL 1.2. Optional extensions may be supported by some OpenCL devices. Optional extensions are not required to be supported by a conformant OpenCL implementation, but are expected to be widely available; they define functionality that is likely to move into the required feature set in a future revision of the OpenCL specification</p>
<p>OpenCL extensions approved by the OpenCL working group can be promoted to required core features in later revisions of OpenCL. When this occurs, the extension specifications are merged into the core specification. Functions and enumerants that are part of such promoted extensions will have the KHR affix removed. OpenCL implementations of such later revisions must also export the name strings of promoted extensions in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string, and support the KHR-affixed versions of functions and enumerants as a transition aid.</p> <h3>Example</h3>
<p>An extension which adds the extension string &quot;cl_khr_3d_image_writes&quot; should also add a preprocessor #define called <b>cl_khr_3d_image_writes</b>. A kernel can now use this preprocessor #define to do something like the following:</p>
<table> <tr> <td>#ifdef cl_khr_3d_image_writes // do something using the extension #else // do something else or #error! #endif</td> </tr>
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
<p>page 6, section 9.1 - Compiler Directives for Optional Extensions</p>
