---
title: "ascii2binary(1)"
name: "ascii2binary"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascii2binary/"
description: "ascii2binary – Convert ASCII numbers to binary"
---

<p>ascii2binary – Convert ASCII numbers to binary</p> <h2>SYNOPSIS</h2>
<pre><code>ascii2binary [flags]</code></pre><h2>DESCRIPTION</h2>
<p><i>ascii2binary</i> reads input consisting of a sequence of ASCII textual representations of numbers, separated by whitespace, and produces as output the binary equivalents. The type (unsigned integer, signed integer, or floating point number) and size of the binary output is selected by means of command line flags. The default is unsigned character. Input is checked both for format errors and to ensure that the number requested can be represented in a number of the requested binary type and size.</p> <h2>INPUT FORMAT</h2>
<p>The input formats supported are exactly those supported by <i><a href="/docs/linux/man/3-strtod/">strtod</a>(3)</i> for floating point numbers, by <i><a href="/docs/linux/man/3-strtoll/">strtoll</a>(3)</i> for signed integers, and by <i><a href="/docs/linux/man/3-strtoull/">strtoull</a>(3)</i> for unsigned integers, except that, unlike <i><a href="/docs/linux/man/3-strtod/">strtod</a>(3)</i> floating point numbers may have thousands separators. This means that by default integers may be decimal, octal, or hexadecimal, determined by the usual conventions. The command line flag <i>-b</i> may be used to specify another base for integer conversions.</p> <h2>COMMAND LINE FLAGS</h2>
<p>Long options may not be available on some systems.</p>

<dl> 
<dt>-b,--base &lt;base&gt;</dt> 
<dd>set base in range [2,36] for integer conversions. The base may be either an integer or: <p>(b)binary</p> <p>(o)octal</p> <p>(d)ecimal</p> <p>(h)exadecimal.</p>  </dd> 
<dt>-h,--help</dt> 
<dd>print help message</dd> 
<dt>-L,locale &lt;locale&gt;</dt> 
<dd>Set the LC_NUMERIC facet of the locale to &lt;locale&gt;.</dd> 
<dt>-s,--sizes</dt> 
<dd>print sizes of types on current machine and related information</dd> 
<dt>-t,--type &lt;type&gt;</dt> 
<dd>set type and size of output <p>The following are the possible output types. Note that some types may not be available on some machines.</p> <p>d double</p> <p>f float</p> <p>sc signed char</p> <p>ss signed short</p> <p>si signed int</p> <p>sl signed long</p> <p>sq signed long long</p> <p>uc unsigned char</p> <p>us unsigned short</p> <p>ui unsigned int</p> <p>ul unsigned long</p> <p>uq unsigned long long</p> </dd> 
<dt>-v,--version</dt> 
<dd>identify version</dd> 
<dt>-X,--explain-exit-codes</dt> 
<dd>print a summary of the exit status codes.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following values are returned on exit:</p>

<dl> 
<dt>0 SUCCESS</dt> 
<dd>The input was successfully converted.  </dd> 
<dt>1 INFO</dt> 
<dd>The user requested information such as the version number or usage synopsis and this has been provided.  </dd> 
<dt>2 SYSTEM ERROR</dt> 
<dd>An error resulted from a failure of the operating system such as an i/o error or inability to allocate storage.  </dd> 
<dt>3 COMMAND LINE ERROR</dt> 
<dd>The program was called with invalid or inconsistent command line flags.  </dd> 
<dt>4 RANGE ERROR</dt> 
<dd>This means that the input may be well-formed but cannot be represented as the required type. For example, if the input is the string 983 and ascii2binary is requested to convert this into an unsigned byte, ascii2binary will exit with a RANGE ERROR because 983 exceeds the maximum value representable in an unsigned byte, which is 255.  </dd> 
<dt>5 INPUT ERROR</dt> 
<dd>This means that the input was ill-formed, that is that it could not be interpreted as a number of the required type. For example, if the input is 0x2A and a decimal value is called for, an INPUT ERROR will be returned since 0x2A is not a valid representation of a decimal integer.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Bill Poser (billposer@alum.mit.edu)</p> <h2>LICENSE</h2>
<p>GNU General Public License, version 3</p> <h2>SEE ALSO</h2>
<p>binary2ascii(1), <a href="/docs/linux/man/3-strtod/">strtod</a>(3), <a href="/docs/linux/man/3-strtoll/">strtoll</a>(3), <a href="/docs/linux/man/3-strtoull/">strtoull</a>(3)</p>
