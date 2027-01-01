---
title: "clCreateProgramWithSource(3)"
name: "clcreateprogramwithsource"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreateprogramwithsource/"
description: "clCreateProgramWithSource – Creates a program object for a context, and loads the source code specified by the text strings in the strings array into the program object."
---

<p>clCreateProgramWithSource – Creates a program object for a context, and loads the source code specified by the text strings in the strings array into the program object.</p> <h2></h2>
<p><b>cl_program clCreateProgramWithSource(cl_context </b><i>context</i><b>, cl_uint </b><i>count</i><b>, const char *</b><i>*strings</i><b>, const size_t *</b><i>lengths</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>Must be a valid OpenCL context.</p>
<p><i> strings </i></p>
<p>An array of <i>count</i> pointers to optionally null-terminated character strings that make up the source code.</p>
<p><i> lengths </i></p>
<p>An array with the number of chars in each string (the string length). If an element in <i>lengths</i> is zero, its accompanying string is null-terminated. If <i>lengths</i> is NULL, all strings in the <i>strings</i> argument are considered null-terminated. Any length value passed in that is greater than zero excludes the null terminator in its count.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>DESCRIPTION</h2>
<p>This function creates a program object for a context, and loads the source code specified by the text strings in the <i>strings</i> array into the program object. The devices associated with the program object are the devices associated with <i>context</i>. The source code specified by <i>strings</i> is either an OpenCL C program source, header or implementation-defined source for custom devices that support an online compiler.</p> <h2>ERRORS</h2>
<p><b>clCreateProgramWithSource</b> returns a valid non-zero program object and <i>errcode_ret</i> is set to CL_SUCCESS if the program object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if <i>count</i> is zero or if <i>strings</i> or any entry in <i>strings</i> is NULL.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateProgramWithBinary</b>(3clc), <b>clReleaseProgram</b>(3clc), <b>clRetainProgram</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 132, section 5.6.1 - Creating Program Objects</p>
