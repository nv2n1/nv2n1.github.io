---
title: "tapset::uconversions(3)"
name: "tapset-uconversions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-uconversions/"
description: "tapset::uconversions – systemtap uconversions tapset"
---

<p>tapset::uconversions – systemtap uconversions tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>user_string</b></dt> 
<dd>Retrieves string from user space</dd>
<dd>See <i>function::user_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_nofault</b></dt> 
<dd>Retrieves string from user space</dd>
<dd>See <i>function::user_string_nofault</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string</b></dt> 
<dd>Retrieves string from user space with alternative error string</dd>
<dd>See <i>function::user_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_warn</b></dt> 
<dd>Retrieves string from user space</dd>
<dd>See <i>function::user_string_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_warn</b></dt> 
<dd>Retrieves string from user space with alternative warning string</dd>
<dd>See <i>function::user_string_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_quoted</b></dt> 
<dd>Retrieves and quotes string from user space</dd>
<dd>See <i>function::user_string_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_n</b></dt> 
<dd>Retrieves string of given length from user space</dd>
<dd>See <i>function::user_string_n</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_n_nofault</b></dt> 
<dd>Retrieves string of given length from user space</dd>
<dd>See <i>function::user_string_n_nofault</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_n</b></dt> 
<dd>Retrieves string of given length from user space</dd>
<dd>See <i>function::user_string_n</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_n_warn</b></dt> 
<dd>Retrieves string from user space</dd>
<dd>See <i>function::user_string_n_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_n_warn</b></dt> 
<dd>Retrieves string from user space with alternative warning string</dd>
<dd>See <i>function::user_string_n_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_n_quoted</b></dt> 
<dd>Retrieves and quotes string from user space</dd>
<dd>See <i>function::user_string_n_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_n_quoted</b></dt> 
<dd>Retrieves and quotes string from user space</dd>
<dd>See <i>function::user_string_n_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_utf32</b></dt> 
<dd>Retrieves UTF-32 string from user memory</dd>
<dd>See <i>function::user_string_utf32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_utf32</b></dt> 
<dd>Retrieves UTF-32 string from user memory with alternative error string</dd>
<dd>See <i>function::user_string_utf32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_quoted_utf32</b></dt> 
<dd>Quote given user UTF-32 string.</dd>
<dd>See <i>function::user_string_quoted_utf32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_utf16</b></dt> 
<dd>Retrieves UTF-16 string from user memory</dd>
<dd>See <i>function::user_string_utf16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_utf16</b></dt> 
<dd>Retrieves UTF-16 string from user memory with alternative error string</dd>
<dd>See <i>function::user_string_utf16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_string_quoted_utf16</b></dt> 
<dd>Quote given user UTF-16 string.</dd>
<dd>See <i>function::user_string_quoted_utf16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_char_error</b></dt> 
<dd>Retrieves a char value stored in user space</dd>
<dd>See <i>function::user_char_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_char</b></dt> 
<dd>Retrieves a char value stored in user space</dd>
<dd>See <i>function::user_char</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_char_warn</b></dt> 
<dd>Retrieves a char value stored in user space</dd>
<dd>See <i>function::user_char_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_short_error</b></dt> 
<dd>Retrieves a short value stored in user space</dd>
<dd>See <i>function::user_short_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_short</b></dt> 
<dd>Retrieves a short value stored in user space</dd>
<dd>See <i>function::user_short</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_short_warn</b></dt> 
<dd>Retrieves a short value stored in user space</dd>
<dd>See <i>function::user_short_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_ushort_error</b></dt> 
<dd>Retrieves an unsigned short value stored in user space</dd>
<dd>See <i>function::user_ushort_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_ushort</b></dt> 
<dd>Retrieves an unsigned short value stored in user space</dd>
<dd>See <i>function::user_ushort</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_ushort_warn</b></dt> 
<dd>Retrieves an unsigned short value stored in user space</dd>
<dd>See <i>function::user_ushort_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int_error</b></dt> 
<dd>Retrieves an int value stored in user space</dd>
<dd>See <i>function::user_int_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int</b></dt> 
<dd>Retrieves an int value stored in user space</dd>
<dd>See <i>function::user_int</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int_warn</b></dt> 
<dd>Retrieves an int value stored in user space</dd>
<dd>See <i>function::user_int_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_long_error</b></dt> 
<dd>Retrieves a long value stored in user space</dd>
<dd>See <i>function::user_long_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_long</b></dt> 
<dd>Retrieves a long value stored in user space</dd>
<dd>See <i>function::user_long</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_long_warn</b></dt> 
<dd>Retrieves a long value stored in user space</dd>
<dd>See <i>function::user_long_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_ulong_error</b></dt> 
<dd>Retrieves a unsigned long value stored in user space</dd>
<dd>See <i>function::user_ulong_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_ulong</b></dt> 
<dd>Retrieves an unsigned long value stored in user space</dd>
<dd>See <i>function::user_ulong</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_ulong_warn</b></dt> 
<dd>Retrieves an unsigned long value stored in user space</dd>
<dd>See <i>function::user_ulong_warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int8_error</b></dt> 
<dd>Retrieves a 8-bit integer value stored in user space</dd>
<dd>See <i>function::user_int8_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int8</b></dt> 
<dd>Retrieves a 8-bit integer value stored in user space</dd>
<dd>See <i>function::user_int8</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint8_error</b></dt> 
<dd>Retrieves a unsigned 8-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint8_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint8</b></dt> 
<dd>Retrieves a unsigned 8-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint8</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int16_error</b></dt> 
<dd>Retrieves a 16-bit integer value stored in user space</dd>
<dd>See <i>function::user_int16_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int16</b></dt> 
<dd>Retrieves a 16-bit integer value stored in user space</dd>
<dd>See <i>function::user_int16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint16_error</b></dt> 
<dd>Retrieves an unsigned 16-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint16_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint16</b></dt> 
<dd>Retrieves an unsigned 16-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint16</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int32_error</b></dt> 
<dd>Retrieves a 32-bit integer value stored in user space</dd>
<dd>See <i>function::user_int32_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int32</b></dt> 
<dd>Retrieves a 32-bit integer value stored in user space</dd>
<dd>See <i>function::user_int32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint32_error</b></dt> 
<dd>Retrieves an unsigned 32-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint32_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint32</b></dt> 
<dd>Retrieves an unsigned 32-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint32</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int64_error</b></dt> 
<dd>Retrieves a 64-bit integer value stored in user space</dd>
<dd>See <i>function::user_int64_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_int64</b></dt> 
<dd>Retrieves a 64-bit integer value stored in user space</dd>
<dd>See <i>function::user_int64</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint64_error</b></dt> 
<dd>Retrieves an unsigned 64-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint64_error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_uint64</b></dt> 
<dd>Retrieves an unsigned 64-bit integer value stored in user space</dd>
<dd>See <i>function::user_uint64</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_buffer_quoted</b></dt> 
<dd>Retrieves and quotes buffer from user space</dd>
<dd>See <i>function::user_buffer_quoted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_buffer_quoted_error</b></dt> 
<dd>Retrieves and quotes buffer from user space</dd>
<dd>See <i>function::user_buffer_quoted_error</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::user_string</i>(3stap), <i>function::user_string_nofault</i>(3stap), <i>function::user_string</i>(3stap), <i>function::user_string_warn</i>(3stap), <i>function::user_string_quoted</i>(3stap), <i>function::user_string_n</i>(3stap), <i>function::user_string_n_nofault</i>(3stap), <i>function::user_string_n</i>(3stap), <i>function::user_string_n_warn</i>(3stap), <i>function::user_string_n_quoted</i>(3stap), <i>function::user_string_utf32</i>(3stap), <i>function::user_string_quoted_utf32</i>(3stap), <i>function::user_string_utf16</i>(3stap), <i>function::user_string_quoted_utf16</i>(3stap), <i>function::user_char_error</i>(3stap), <i>function::user_char</i>(3stap), <i>function::user_char_warn</i>(3stap), <i>function::user_short_error</i>(3stap), <i>function::user_short</i>(3stap), <i>function::user_short_warn</i>(3stap), <i>function::user_ushort_error</i>(3stap), <i>function::user_ushort</i>(3stap), <i>function::user_ushort_warn</i>(3stap), <i>function::user_int_error</i>(3stap), <i>function::user_int</i>(3stap), <i>function::user_int_warn</i>(3stap), <i>function::user_long_error</i>(3stap), <i>function::user_long</i>(3stap), <i>function::user_long_warn</i>(3stap), <i>function::user_ulong_error</i>(3stap), <i>function::user_ulong</i>(3stap), <i>function::user_ulong_warn</i>(3stap), <i>function::user_int8_error</i>(3stap), <i>function::user_int8</i>(3stap), <i>function::user_uint8_error</i>(3stap), <i>function::user_uint8</i>(3stap), <i>function::user_int16_error</i>(3stap), <i>function::user_int16</i>(3stap), <i>function::user_uint16_error</i>(3stap), <i>function::user_uint16</i>(3stap), <i>function::user_int32_error</i>(3stap), <i>function::user_int32</i>(3stap), <i>function::user_uint32_error</i>(3stap), <i>function::user_uint32</i>(3stap), <i>function::user_int64_error</i>(3stap), <i>function::user_int64</i>(3stap), <i>function::user_uint64_error</i>(3stap), <i>function::user_uint64</i>(3stap), <i>function::user_buffer_quoted</i>(3stap), <i>function::user_buffer_quoted_error</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
