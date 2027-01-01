---
title: "preprocessorDirectives(3)"
name: "preprocessordirectives"
section: "3"
letter: "p"
url: "/docs/linux/man/3-preprocessordirectives/"
description: "Preprocessor_Directives_and_Macros – Preprocessor Directives and Macros."
---

<p>Preprocessor_Directives_and_Macros – Preprocessor Directives and Macros.</p> <h3></h3>
<table> <tr> <td># <b>pragma</b> <i>pp-tokens</i>&lt;sub&gt;opt&lt;/sub&gt; <i>new-line</i></td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The preprocessing directives defined by the C99 specification are supported.</p>
<p>A <b># pragma</b> directive where the preprocessing token <b>OPENCL</b> (used instead of <b>STDC</b>) does not immediately follow <b>pragma</b> in the directive (prior to any macro replacement) causes the implementation to behave in an implementation-defined manner. The behavior might cause translation to fail or cause the translator or the resulting program to behave in a non-conforming manner. Any such <b>pragma</b> that is not recognized by the implementation is ignored. If the preprocessing token <b>OPENCL</b> does immediately follow <b>pragma</b> in the directive (prior to any macro replacement), then no macro replacement is performed on the directive, and the directive shall have one of the following forms whose meanings are described elsewhere:</p>
 <pre><b>          #pragma OPENCL </b><b></b><b>FP_CONTRACT</b>(3clc)<b> </b><b></b><i>on-off-switch</i><b></b>
<b></b><b></b><i>on-off-switch</i><b>: one of ON OFF DEFAULT</b>
<b>#pragma OPENCL </b><b></b><b>EXTENSION</b>(3clc)<b> </b><b></b><i>extensionname : behavior</i><b></b>
<b>#pragma OPENCL </b><b></b><b>EXTENSION</b>(3clc)<b> all : </b><b></b><i>behavior</i></pre> <p>The following predefined macro names are available.</p>

<p>•__FILE__ The presumed name of the current source file (a character string literal).</p>

<p>•__LINE__ The presumed line number (within the current source file) of the current source line (an integer constant).</p>

<p>•__OPENCL_VERSION__ substitutes an integer reflecting the version number of the OpenCL supported by the OpenCL device. The version of OpenCL described in this document will have __OPENCL_VERSION__ substitute the integer 120.</p>

<p>•CL_VERSION_1_0 substitutes the integer 100 reflecting the OpenCL 1.0 version.</p>

<p>•CL_VERSION_1_1 substitutes the integer 110 reflecting the OpenCL 1.1 version.</p>

<p>•CL_VERSION_1_2 substitutes the integer 120 reflecting the OpenCL 1.2 version.</p>

<p>•__OPENCL_C_VERSION__ substitutes an integer reflecting the OpenCL C version specified by the -cl-std build option to <b><a href="/docs/linux/man/3-clbuildprogram/">clBuildProgram</a></b>(3clc) or <b><a href="/docs/linux/man/3-clcompileprogram/">clCompileProgram</a></b>(3clc). If the -cl-std build option is not specified, the OpenCL C version supported by the compiler for this OpenCL device will be used. The version of OpenCL C described in this document will have __OPENCL_C_VERSION__ substitute the integer 120.</p>

<p>•__ENDIAN_LITTLE__ is used to determine if the OpenCL device is a little endian architecture or a big endian architecture (an integer constant of 1 if device is little endian and is undefined otherwise). Also refer to <b>CL_DEVICE_ENDIAN_LITTLE</b> specified in the table of OpenCL Device Queries for <b><a href="/docs/linux/man/3-clgetdeviceinfo/">clGetDeviceInfo</a></b>(3clc).</p>

<p>•__kernel_exec(X, type<i>n</i>) (and kernel_exec(X, type<i>n</i>)) is defined as follows:</p>

 <pre>__kernel __attribute__((work_group_size_hint(X, 1, 1))) \
__attribute__((vec_type_hint(type<i>n</i>)))</pre>  
<p>•__IMAGE_SUPPORT__ is used to determine if the OpenCL device supports images. This is an integer constant of 1 if images are supported and is undefined otherwise. Also refer to <b>CL_DEVICE_IMAGE_SUPPORT</b> specified in the table of OpenCL Device Queries for <b><a href="/docs/linux/man/3-clgetdeviceinfo/">clGetDeviceInfo</a></b>(3clc).</p>

<p>•__FAST_RELAXED_MATH__ is used to determine if the cl-fast-relaxed-math optimization option is specified in build options given to <b><a href="/docs/linux/man/3-clbuildprogram/">clBuildProgram</a></b>(3clc) or <b><a href="/docs/linux/man/3-clcompileprogram/">clCompileProgram</a></b>(3clc). This is an integer constant of 1 if the cl-fast-relaxed-math build option is specified and is undefined otherwise.</p>

<p>• The macro names defined by the C99 specification but not currently supported by OpenCL are reserved for future use.</p>

<p>•__EMBEDDED_PROFILE__ will be the integer constant 1 for OpenCL devices that implement the embedded profile and is undefined otherwise. <b>CL_PLATFORM_PROFILE</b> defined in table 4.1 (see <b><a href="/docs/linux/man/3-clgetplatforminfo/">clGetPlatformInfo</a></b>(3clc)) will return the string EMBEDDED_PROFILE if the OpenCL implementation supports the embedded profile only.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>mathConstants</b>(3clc) <b><a href="/docs/linux/man/3-clbuildprogram/">clBuildProgram</a></b>(3clc), <b><a href="/docs/linux/man/3-fp_contract/">FP_CONTRACT</a></b>(3clc), <b><a href="/docs/linux/man/3-extension/">EXTENSION</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 234, section 6.10 - Preprocessor Directives and Macros</p>
