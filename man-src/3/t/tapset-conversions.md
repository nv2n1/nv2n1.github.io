---
title: "tapset::conversions(3)"
name: "tapset-conversions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-conversions/"
description: "tapset::conversions – systemtap conversions tapset"
---

<p>tapset::conversions – systemtap conversions tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>kernel_string</b></dt> 
<dd>Retrieves string from kernel memory</dd>
<dd>See <i>function::kernel_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string</b></dt> 
<dd>Retrieves string from kernel memory with alternative error string</dd>
<dd>See <i>function::kernel_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_quoted</b></dt> 
<dd>Retrieves and quotes string from kernel memory</dd>
<dd>See <i>function::kernel_string_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_or_user_string_quoted</b></dt> 
<dd>Retrieves and quotes string from kernel or user memory</dd>
<dd>See <i>function::kernel_or_user_string_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_n</b></dt> 
<dd>Retrieves string of given length from kernel memory</dd>
<dd>See <i>function::kernel_string_n</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_utf32</b></dt> 
<dd>Retrieves UTF-32 string from kernel memory</dd>
<dd>See <i>function::kernel_string_utf32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_utf32</b></dt> 
<dd>Retrieves UTF-32 string from kernel memory with alternative error string</dd>
<dd>See <i>function::kernel_string_utf32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_quoted_utf32</b></dt> 
<dd>Quote given UTF-32 kernel string.</dd>
<dd>See <i>function::kernel_string_quoted_utf32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_or_user_string_quoted_utf32</b></dt> 
<dd>Retrieves and quotes UTF-32 string from kernel or user memory</dd>
<dd>See <i>function::kernel_or_user_string_quoted_utf32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_utf16</b></dt> 
<dd>Retrieves UTF-16 string from kernel memory</dd>
<dd>See <i>function::kernel_string_utf16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_utf16</b></dt> 
<dd>Retrieves UTF-16 string from kernel memory with alternative error string</dd>
<dd>See <i>function::kernel_string_utf16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_string_quoted_utf16</b></dt> 
<dd>Quote given kernel UTF-16 string.</dd>
<dd>See <i>function::kernel_string_quoted_utf16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_or_user_string_quoted_utf16</b></dt> 
<dd>Retrieves and quotes UTF-16 string from kernel or user memory</dd>
<dd>See <i>function::kernel_or_user_string_quoted_utf16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_long</b></dt> 
<dd>Retrieves a long value stored in kernel memory</dd>
<dd>See <i>function::kernel_long</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_int</b></dt> 
<dd>Retrieves an int value stored in kernel memory</dd>
<dd>See <i>function::kernel_int</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_short</b></dt> 
<dd>Retrieves a short value stored in kernel memory</dd>
<dd>See <i>function::kernel_short</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_char</b></dt> 
<dd>Retrieves a char value stored in kernel memory</dd>
<dd>See <i>function::kernel_char</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_pointer</b></dt> 
<dd>Retrieves a pointer value stored in kernel memory</dd>
<dd>See <i>function::kernel_pointer</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_buffer_quoted</b></dt> 
<dd>Retrieves and quotes buffer from kernel space</dd>
<dd>See <i>function::kernel_buffer_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_buffer_quoted</b></dt> 
<dd>Retrieves and quotes buffer from kernel space</dd>
<dd>See <i>function::kernel_buffer_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kernel_buffer_quoted_error</b></dt> 
<dd>Retrieves and quotes buffer from kernel space</dd>
<dd>See <i>function::kernel_buffer_quoted_error</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::kernel_string</i>(3stap), <i>function::kernel_string_quoted</i>(3stap), <i>function::kernel_or_user_string_quoted</i>(3stap), <i>function::kernel_string_n</i>(3stap), <i>function::kernel_string_utf32</i>(3stap), <i>function::kernel_string_quoted_utf32</i>(3stap), <i>function::kernel_or_user_string_quoted_utf32</i>(3stap), <i>function::kernel_string_utf16</i>(3stap), <i>function::kernel_string_quoted_utf16</i>(3stap), <i>function::kernel_or_user_string_quoted_utf16</i>(3stap), <i>function::kernel_long</i>(3stap), <i>function::kernel_int</i>(3stap), <i>function::kernel_short</i>(3stap), <i>function::kernel_char</i>(3stap), <i>function::kernel_pointer</i>(3stap), <i>function::kernel_buffer_quoted</i>(3stap), <i>function::kernel_buffer_quoted_error</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
