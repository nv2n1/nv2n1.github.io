---
title: "binary2ascii(1)"
name: "binary2ascii"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binary2ascii/"
description: "binary2ascii – Convert binary numbers to textual representation"
---

<p>binary2ascii – Convert binary numbers to textual representation</p> <h2>SYNOPSIS</h2>
<pre><code>binary2ascii [flags]</code></pre><h2>DESCRIPTION</h2>
<p><i>binary2ascii</i> reads input consisting of binary numbers and converts them to their textual representation. Command line flags specify the type and size of the binary numbers and provide control over the format of the output. Unsigned integers may be written out in binary, octal, decimal, or hexadecimal. Signed integers may be written out only in binary or decimal. Floating point numbers may be written out only in decimal, either in standard or scientific notation. (If you want to examine the binary representation of floating point numbers, just treat the input as a sequence of unsigned characters.)</p> <h2>COMMAND LINE FLAGS</h2>
<p>Long options may not be available on some systems.</p>
<dl> 
<dt>-b,--base &lt;base&gt;</dt> 
<dd>Base for integer conversions: b(binary),d(ecimal), h(exadecimal), o(ctal), or 2,8,10, or 16.</dd> 
<dt>-d,--delimit</dt> 
<dd>Delimit the output as per the locale. This is the default on systems in which <i><a href="/docs/linux/man/3-printf/">printf</a>(3)</i> supports delimitation. If delimitation is not enabled, floating point numbers will have a decimal point and no separation of groups, integers no delimiters at all. With this option, the decimal separator will be chosen according to the locale (which, for example, may make it a comma), and non-fractional digits will be grouped and separated according to the rules for the locale in force. For American English, this means groups of three digits separated by commas, whereas for German in Germany it means groups of three digits separated by periods.</dd> 
<dt>-D,--do-not-delimit</dt> 
<dd>Do not delimit the output as per the <i>-d</i> option.</dd> 
<dt>-e,--exponential</dt> 
<dd>Use exponential (scientific) notation.</dd> 
<dt>-h,--help</dt> 
<dd>print help message</dd> 
<dt>-l,--linefeed</dt> 
<dd>add a linefeed after every 0x0A value if the size is char, short, int, or long, that is, the sizes that might represent a character.</dd> 
<dt>-L,locale &lt;locale&gt;</dt> 
<dd>Set the LC_NUMERIC facet of the locale to &lt;locale&gt;.</dd> 
<dt>-n,--number &lt;number&gt;</dt> 
<dd>number of items to print per line.</dd> 
<dt>-o,--offset &lt;offset&gt;</dt> 
<dd>byte offset at which to start.</dd> 
<dt>-p,--precision &lt;precision&gt;</dt> 
<dd>the precision to use when printing floating point numbers.</dd> 
<dt>-s,--sizes</dt> 
<dd>print sizes of types on current machine and related information</dd> 
<dt>-t,--type &lt;type&gt;</dt> 
<dd>set type and size of input</dd> 
<dt>-x,--no-hex-mark</dt> 
<dd>do not mark hexadecimal output with the prefix 0x.</dd> 
<dt>-V,--verbose</dt> 
<dd>be verbose.</dd> 
<dt>-v,--version</dt> 
<dd>print version information.</dd> 
<dt>-w,--width</dt> 
<dd>minimum field width.</dd> 
<dt>-X,--explain-exit-codes</dt> 
<dd>print a summary of the exit status codes.</dd> 
<dt>-z,--zero-pad-integers</dt> 
<dd>zero pad on left.</dd> 
<dt>-Z,--do-not-zero-pad-integers</dt> 
<dd>do not zero pad on left  </dd>
</dl> <h2>INPUT TYPES</h2>
<p>The following are the possible input types. Note that some types may not be available on some machines.</p>
<p>d double</p>
<p>f float</p>
<p>q long double</p>
<p>sc signed char</p>
<p>ss signed short</p>
<p>si signed int</p>
<p>sl signed long</p>
<p>sq signed long long</p>
<p>uc unsigned char</p>
<p>us unsigned short</p>
<p>ui unsigned int</p>
<p>ul unsigned long</p>
<p>uq unsigned long long</p>
 <h2>EXIT STATUS</h2>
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
<dt>5 INPUT ERROR</dt> 
<dd>This means that the input was ill-formed, that is that it could not be interpreted as a number of the required type. For example, if the input is 0x2A and a decimal value is called for, an INPUT ERROR will be returned since 0x2A is not a valid representation of a decimal integer.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Bill Poser (billposer@alum.mit.edu)</p> <h2>LICENSE</h2>
<p>GNU General Public License, version 3</p> <h2>SEE ALSO</h2>
<p>ascii2binary(1)</p>
