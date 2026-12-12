---
title: "stdendian(3)"
name: "stdendian"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdendian/"
description: "std::endian - std::endian"
---

std::endian - std::endian

<h2>Synopsis</h2>

<pre><code>Defined in header &lt;type_traits&gt;
enum class endian
{
    little = /*implementation-defined*/, (1) (since C++20)
    big = /*implementation-defined*/,
    native = /*implementation-defined*/
};</code></pre> 
Indicates the endianness of all scalar_types: 
* If all scalar types are little-endian, std::endian::native equals std::endian::little 
* If all scalar types are big-endian, std::endian::native equals std::endian::big 
Corner case platforms are also supported: 
* If all scalar types have sizeof equal to 1, endianness does not matter and all three values, std::endian::little, std::endian::big, and std::endian::native are the same 
* If the platform uses mixed endian, std::endian::native does not equal either std::endian::big nor std::endian::little 

<h2>Possible implementation</h2>

&nbsp;&nbsp;enum class endian 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;#ifdef _WIN32 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;little = 0, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;big = 1, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;native = little 
&nbsp;&nbsp;#else 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;little = __ORDER_LITTLE_ENDIAN__, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;big = __ORDER_BIG_ENDIAN__, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;native = __BYTE_ORDER__ 
&nbsp;&nbsp;#endif 
&nbsp;&nbsp;};

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 
