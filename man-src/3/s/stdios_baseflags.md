---
title: "stdios_baseflags(3)"
name: "stdios_baseflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdios_baseflags/"
description: "std::ios_base::flags – std::ios_base::flags"
---

<p>std::ios_base::flags &#8211; std::ios_base::flags</p>
<h2>Synopsis</h2>
<p>fmtflags flags() const; <code>(1)</code><br/>
fmtflags flags( fmtflags flags ); <code>(2)</code><br/>
Manages format flags.<br/>
1) returns current formatting setting<br/>
2) replaces current settings with given ones. </p>
<h2>Parameters</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;new formatting setting. It can be a combination of the following constants: </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constant Explanation<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;dec use decimal base for integer I/O: see std::dec<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;oct use octal base for integer I/O: see std::oct<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hex use hexadecimal base for integer I/O: see std::hex<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;basefield dec|oct|hex. Useful for masking operations<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;left left adjustment (adds fill characters to the right): see std::left<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;right right adjustment (adds fill characters to the left): see std::right<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;internal internal adjustment (adds fill characters to the internal designated point): see std::internal<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adjustfield left|right|internal. Useful for masking operations<br/>
flags &#8211; scientific generate floating point types using scientific notation, or hex notation if combined with fixed: see std::scientific<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fixed generate floating point types using fixed notation, or hex notation if combined with scientific: see std::fixed<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;floatfield scientific|fixed. Useful for masking operations<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;boolalpha insert and extract bool type in alphanumeric format: see std::boolalpha<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;showbase generate a prefix indicating the numeric base for integer output, require the currency indicator in monetary I/O: see std::showbase<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;showpoint generate a decimal-point character unconditionally for floating-point number output: see std::showpoint<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;showpos generate a + character for non-negative numeric output: see std::showpos<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;skipws skip leading whitespace before certain input operations: see std::skipws<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unitbuf flush the output after each output operation: see std::unitbuf<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;uppercase replace certain lowercase letters with their uppercase<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;equivalents in certain output operations: see std::uppercase</p>
<h2>Return value</h2>
<p>the formatting flags before the call to the function </p>
<h2>Example</h2>
<p>&nbsp;This section is incomplete<br/>
&nbsp;Reason: no example </p>
<h2>See also</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sets specific format flag<br/>
setf <i>(public member function)</i><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;clears specific format flag<br/>
unsetf <i>(public member function)</i> </p>
