---
title: "attributes-variables(3)"
name: "attributes-variables"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attributes-variables/"
description: "Attributes_of_Variables – Attributes of Variables."
---

<p>Attributes_of_Variables – Attributes of Variables.</p> <h3></h3>
<table> <tr> <td>__attribute__ ((aligned)) __attribute__ ((aligned (<i>n</i>))) __attribute__ ((packed)) __attribute__ ((endian(host))) __attribute__ ((endian(device)))</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The keyword <b>__attribute__</b> allows you to specify special attributes of variables or structure fields. This keyword is followed by an attribute specification inside double parentheses. The aligned, packed, and endian attribute qualifiers are defined below.</p> <h3>aligned (<i>alignment</i>)</h3>
<p>This attribute specifies a minimum alignment for the variable or structure field, measured in bytes. For example, the declaration:</p>

<table> <tr> <td>int x __attribute__ ((aligned (16))) = 0;</td> </tr>
</table>

<p>causes the compiler to allocate the global variable x on a 16-byte boundary. The alignment value specified must be a power of two.</p>
<p>You can also specify the alignment of structure fields. For example, to create double-word aligned int pair, you could write:</p>

<table> <tr> <td>struct foo { int x[2] __attribute__ ((aligned (8))); };</td> </tr>
</table>

<p>This is an alternative to creating a union with a double member that forces the union to be double-word aligned.</p>
<p>As in the preceding examples, you can explicitly specify the alignment (in bytes) that you wish the compiler to use for a given variable or structure field. Alternatively, you can leave out the alignment factor and just ask the compiler to align a variable or field to the maximum useful alignment for the target machine you are compiling for. For example, you could write:</p>

<table> <tr> <td>short array[3] __attribute__ ((aligned));</td> </tr>
</table>

<p>Whenever you leave out the alignment factor in an aligned attribute specification, the OpenCL compiler automatically sets the alignment for the declared variable or field to the largest alignment which is ever used for any data type on the target device you are compiling for.</p>
<p>When used on a struct, or struct member, the aligned attribute can only increase the alignment; in order to decrease it, the packed attribute must be specified as well. When used as part of a typedef, the aligned attribute can both increase and decrease alignment, and specifying the packed attribute will generate a warning.</p>
<p>Note that the effectiveness of aligned attributes may be limited by inherent limitations of the OpenCL device and compiler. For some devices, the OpenCL compiler may only be able to arrange for variables to be aligned up to a certain maximum alignment. If the OpenCL compiler is only able to align variables up to a maximum of 8 byte alignment, then specifying aligned(16) in an __attribute__ will still only provide you with 8 byte alignment. See your platform-specific documentation for further information.</p> <h3>packed</h3>
<p>The packed attribute specifies that a variable or structure field should have the smallest possible alignment -- one byte for a variable, unless you specify a larger value with the aligned attribute.</p>
<p>Here is a structure in which the field x is packed, so that it immediately follows a:</p>

<table> <tr> <td>struct foo { char a; int x[2] __attribute__ ((packed)); };</td> </tr>
</table>

<p>An attribute list placed at the beginning of a user-defined type applies to the variable of that type and not the type, while attributes following the type body apply to the type.</p>
<p>For example:</p>

<table> <tr> <td>/* a has alignment of 128 */ __attribute__((aligned(128))) struct A {int i;} a; /* b has alignment of 16 */ __attribute__((aligned(16))) struct B {double d;} __attribute__((aligned(32))) b ; struct A a1; /* a1 has alignment of 4 */ struct B b1; /* b1 has alignment of 32 */</td> </tr>
</table>
 <h3>endian (<i>endiantype</i>)</h3>
<p>The endian attribute determines the byte ordering of a variable. endiantype can be set to host indicating the variable uses the endianness of the host processor or can be set to device indicating the variable uses the endianness of the device on which the kernel will be executed. The default is device. For example:</p>

<table> <tr> <td>float4 *p __attribute__ ((endian(host)));</td> </tr>
</table>

<p>specifies that data stored in memory pointed to by p will be in the host endian format.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>attribute</b>(3clc), <b>attributes-blocksAndControlFlow</b>(3clc), <b>attributes-types</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 239, section 6.11.3 - Specifying Attributes of Variables</p>
