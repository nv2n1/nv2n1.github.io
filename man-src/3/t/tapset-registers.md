---
title: "tapset::registers(3)"
name: "tapset-registers"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-registers/"
description: "tapset::registers – systemtap registers tapset"
---

<p>tapset::registers – systemtap registers tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>register</b></dt> 
<dd>Return the signed value of the named CPU register</dd>
<dd>See <i>function::register</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>u_register</b></dt> 
<dd>Return the unsigned value of the named CPU register</dd>
<dd>See <i>function::u_register</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>int_arg</b></dt> 
<dd>Return function argument as signed int</dd>
<dd>See <i>function::int_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_int_arg</b></dt> 
<dd>Set function argument as signed int</dd>
<dd>See <i>function::set_int_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>uint_arg</b></dt> 
<dd>Return function argument as unsigned int</dd>
<dd>See <i>function::uint_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_uint_arg</b></dt> 
<dd>Set argument as unsigned int</dd>
<dd>See <i>function::set_uint_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>long_arg</b></dt> 
<dd>Return function argument as signed long</dd>
<dd>See <i>function::long_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_long_arg</b></dt> 
<dd>Set argument as signed long</dd>
<dd>See <i>function::set_long_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ulong_arg</b></dt> 
<dd>Return function argument as unsigned long</dd>
<dd>See <i>function::ulong_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_ulong_arg</b></dt> 
<dd>Set function argument as unsigned long</dd>
<dd>See <i>function::set_ulong_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>longlong_arg</b></dt> 
<dd>Return function argument as 64-bit value</dd>
<dd>See <i>function::longlong_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_longlong_arg</b></dt> 
<dd>Set function argument as 64-bit value</dd>
<dd>See <i>function::set_longlong_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ulonglong_arg</b></dt> 
<dd>Return function argument as 64-bit value</dd>
<dd>See <i>function::ulonglong_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_ulonglong_arg</b></dt> 
<dd>Set function argument as 64-bit value</dd>
<dd>See <i>function::set_ulonglong_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pointer_arg</b></dt> 
<dd>Return function argument as pointer value</dd>
<dd>See <i>function::pointer_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_pointer_arg</b></dt> 
<dd>Set function argument as pointer value</dd>
<dd>See <i>function::set_pointer_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>s32_arg</b></dt> 
<dd>Return function argument as signed 32-bit value</dd>
<dd>See <i>function::s32_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_s32_arg</b></dt> 
<dd>Set function argument as signed 32-bit value</dd>
<dd>See <i>function::set_s32_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>u32_arg</b></dt> 
<dd>Return function argument as unsigned 32-bit value</dd>
<dd>See <i>function::u32_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_u32_arg</b></dt> 
<dd>Set function argument as unsigned 32-bit value</dd>
<dd>See <i>function::set_u32_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>s64_arg</b></dt> 
<dd>Return function argument as signed 64-bit value</dd>
<dd>See <i>function::s64_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_s64_arg</b></dt> 
<dd>Set function argument as signed 64-bit value</dd>
<dd>See <i>function::set_s64_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>u64_arg</b></dt> 
<dd>Return function argument as unsigned 64-bit value</dd>
<dd>See <i>function::u64_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>set_u64_arg</b></dt> 
<dd>Set function argument as unsigned 64-bit value</dd>
<dd>See <i>function::set_u64_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>asmlinkage</b></dt> 
<dd>Mark function as declared asmlinkage</dd>
<dd>See <i>function::asmlinkage</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>fastcall</b></dt> 
<dd>Mark function as declared fastcall</dd>
<dd>See <i>function::fastcall</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>regparm</b></dt> 
<dd>Specify regparm value used to compile function</dd>
<dd>See <i>function::regparm</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::register</i>(3stap), <i>function::u_register</i>(3stap), <i>function::int_arg</i>(3stap), <i>function::set_int_arg</i>(3stap), <i>function::uint_arg</i>(3stap), <i>function::set_uint_arg</i>(3stap), <i>function::long_arg</i>(3stap), <i>function::set_long_arg</i>(3stap), <i>function::ulong_arg</i>(3stap), <i>function::set_ulong_arg</i>(3stap), <i>function::longlong_arg</i>(3stap), <i>function::set_longlong_arg</i>(3stap), <i>function::ulonglong_arg</i>(3stap), <i>function::set_ulonglong_arg</i>(3stap), <i>function::pointer_arg</i>(3stap), <i>function::set_pointer_arg</i>(3stap), <i>function::s32_arg</i>(3stap), <i>function::set_s32_arg</i>(3stap), <i>function::u32_arg</i>(3stap), <i>function::set_u32_arg</i>(3stap), <i>function::s64_arg</i>(3stap), <i>function::set_s64_arg</i>(3stap), <i>function::u64_arg</i>(3stap), <i>function::set_u64_arg</i>(3stap), <i>function::asmlinkage</i>(3stap), <i>function::fastcall</i>(3stap), <i>function::regparm</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
