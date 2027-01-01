---
title: "Stdlib.Printf(3)"
name: "stdlib-printf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-printf/"
description: "Stdlib.Printf – no description"
---

<p>Stdlib.Printf – no description</p> <h2>Module</h2>
<p>Module Stdlib.Printf</p> <h2>Documentation</h2>
<p>Module <b>Printf</b> <br/> : <b>(module Stdlib__Printf)</b></p>

<p><i>val fprintf</i> : <b>out_channel -&gt; ('a, out_channel, unit) format -&gt; 'a</b></p>

<p><b>fprintf outchan format arg1 ... argN</b> formats the arguments <b>arg1</b> to <b>argN</b> according to the format string <b>format</b> , and outputs the resulting string on the channel <b>outchan</b> .</p>
<p>The format string is a character string which contains two types of objects: plain characters, which are simply copied to the output channel, and conversion specifications, each of which causes conversion and printing of arguments.</p>
<p>Conversion specifications have the following form:</p>

<p><b>% [flags] [width] [.precision] type</b></p>
<p>In short, a conversion specification consists in the <b>%</b> character, followed by optional modifiers and a type which is made of one or two characters.</p>
<p>The types and their meanings are:</p>

<p>- <b>d</b> , <b>i</b> : convert an integer argument to signed decimal. The flag <b>#</b> adds underscores to large values for readability.</p>
<p>- <b>u</b> , <b>n</b> , <b>l</b> , <b>L</b> , or <b>N</b> : convert an integer argument to unsigned decimal. Warning: <b>n</b> , <b>l</b> , <b>L</b> , and <b>N</b> are used for <b>scanf</b> , and should not be used for <b>printf</b> . The flag <b>#</b> adds underscores to large values for readability.</p>
<p>- <b>x</b> : convert an integer argument to unsigned hexadecimal, using lowercase letters. The flag <b>#</b> adds a <b>0x</b> prefix to non zero values.</p>
<p>- <b>X</b> : convert an integer argument to unsigned hexadecimal, using uppercase letters. The flag <b>#</b> adds a <b>0X</b> prefix to non zero values.</p>
<p>- <b>o</b> : convert an integer argument to unsigned octal. The flag <b>#</b> adds a <b>0</b> prefix to non zero values.</p>
<p>- <b>s</b> : insert a string argument.</p>
<p>- <b>S</b> : convert a string argument to OCaml syntax (double quotes, escapes).</p>
<p>- <b>c</b> : insert a character argument.</p>
<p>- <b>C</b> : convert a character argument to OCaml syntax (single quotes, escapes).</p>
<p>- <b>f</b> : convert a floating-point argument to decimal notation, in the style <b>dddd.ddd</b> .</p>
<p>- <b>F</b> : convert a floating-point argument to OCaml syntax ( <b>dddd.</b> or <b>dddd.ddd</b> or <b>d.ddd e+-dd</b> ). Converts to hexadecimal with the <b>#</b> flag (see <b>h</b> ).</p>
<p>- <b>e</b> or <b>E</b> : convert a floating-point argument to decimal notation, in the style <b>d.ddd e+-dd</b> (mantissa and exponent).</p>
<p>- <b>g</b> or <b>G</b> : convert a floating-point argument to decimal notation, in style <b>f</b> or <b>e</b> , <b>E</b> (whichever is more compact). Moreover, any trailing zeros are removed from the fractional part of the result and the decimal-point character is removed if there is no fractional part remaining.</p>
<p>- <b>h</b> or <b>H</b> : convert a floating-point argument to hexadecimal notation, in the style <b>0xh.hhhh p+-dd</b> (hexadecimal mantissa, exponent in decimal and denotes a power of 2).</p>
<p>- <b>B</b> : convert a boolean argument to the string <b>true</b> or <b>false</b></p>

<p>- <b>b</b> : convert a boolean argument (deprecated; do not use in new programs).</p>
<p>- <b>ld</b> , <b>li</b> , <b>lu</b> , <b>lx</b> , <b>lX</b> , <b>lo</b> : convert an <b>int32</b> argument to the format specified by the second letter (decimal, hexadecimal, etc).</p>
<p>- <b>nd</b> , <b>ni</b> , <b>nu</b> , <b>nx</b> , <b>nX</b> , <b>no</b> : convert a <b>nativeint</b> argument to the format specified by the second letter.</p>
<p>- <b>Ld</b> , <b>Li</b> , <b>Lu</b> , <b>Lx</b> , <b>LX</b> , <b>Lo</b> : convert an <b>int64</b> argument to the format specified by the second letter.</p>
<p>- <b>a</b> : user-defined printer. Take two arguments and apply the first one to <b>outchan</b> (the current output channel) and to the second argument. The first argument must therefore have type <b>out_channel -&gt; 'b -&gt; unit</b> and the second <b>'b</b> . The output produced by the function is inserted in the output of <b>fprintf</b> at the current point.</p>
<p>- <b>t</b> : same as <b>%a</b> , but take only one argument (with type <b>out_channel -&gt; unit</b> ) and apply it to <b>outchan</b> .</p>
<p>- <b>{ fmt %}</b> : convert a format string argument to its type digest. The argument must have the same type as the internal format string <b>fmt</b> .</p>
<p>- <b>( fmt %)</b> : format string substitution. Take a format string argument and substitute it to the internal format string <b>fmt</b> to print following arguments. The argument must have the same type as the internal format string <b>fmt</b> .</p>
<p>- <b>!</b> : take no argument and flush the output.</p>
<p>- <b>%</b> : take no argument and output one <b>%</b> character.</p>
<p>- <b>@</b> : take no argument and output one <b>@</b> character.</p>
<p>- <b>,</b> : take no argument and output nothing: a no-op delimiter for conversion specifications.</p>
<p>The optional <b>flags</b> are:</p>
<p>- <b>-</b> : left-justify the output (default is right justification).</p>
<p>- <b>0</b> : for numerical conversions, pad with zeroes instead of spaces.</p>
<p>- <b>+</b> : for signed numerical conversions, prefix number with a <b>+</b> sign if positive.</p>
<p>-space: for signed numerical conversions, prefix number with a space if positive.</p>
<p>- <b>#</b> : request an alternate formatting style for the integer types and the floating-point type <b>F</b> .</p>
<p>The optional <b>width</b> is an integer indicating the minimal width of the result. For instance, <b>%6d</b> prints an integer, prefixing it with spaces to fill at least 6 characters.</p>
<p>The optional <b>precision</b> is a dot <b>.</b> followed by an integer indicating how many digits follow the decimal point in the <b>%f</b> , <b>%e</b> , <b>%E</b> , <b>%h</b> , and <b>%H</b> conversions or the maximum number of significant digits to appear for the <b>%F</b> , <b>%g</b> and <b>%G</b> conversions. For instance, <b>%.4f</b> prints a <b>float</b> with 4 fractional digits.</p>
<p>The integer in a <b>width</b> or <b>precision</b> can also be specified as <b>*</b> , in which case an extra integer argument is taken to specify the corresponding <b>width</b> or <b>precision</b> . This integer argument precedes immediately the argument to print. For instance, <b>%.*f</b> prints a <b>float</b> with as many fractional digits as the value of the argument given before the float.</p>

<p><i>val printf</i> : <b>('a, out_channel, unit) format -&gt; 'a</b></p>
<p>Same as <b>Printf.fprintf</b> , but output on <b>stdout</b> .</p>

<p><i>val eprintf</i> : <b>('a, out_channel, unit) format -&gt; 'a</b></p>
<p>Same as <b>Printf.fprintf</b> , but output on <b>stderr</b> .</p>

<p><i>val sprintf</i> : <b>('a, unit, string) format -&gt; 'a</b></p>
<p>Same as <b>Printf.fprintf</b> , but instead of printing on an output channel, return a string containing the result of formatting the arguments.</p>

<p><i>val bprintf</i> : <b>Buffer.t -&gt; ('a, Buffer.t, unit) format -&gt; 'a</b></p>
<p>Same as <b>Printf.fprintf</b> , but instead of printing on an output channel, append the formatted arguments to the given extensible buffer (see module <b>Buffer</b> ).</p>

<p><i>val ifprintf</i> : <b>'b -&gt; ('a, 'b, 'c, unit) format4 -&gt; 'a</b></p>
<p>Same as <b>Printf.fprintf</b> , but does not print anything. Useful to ignore some material when conditionally printing.</p>

<p><b>Since</b> 3.10</p>

<p><i>val ibprintf</i> : <b>Buffer.t -&gt; ('a, Buffer.t, unit) format -&gt; 'a</b></p>
<p>Same as <b>Printf.bprintf</b> , but does not print anything. Useful to ignore some material when conditionally printing.</p>

<p><b>Since</b> 4.11</p>

<p>Formatted output functions with continuations.</p>
<p><i>val kfprintf</i> : <b>(out_channel -&gt; 'd) -&gt;</b> <b>out_channel -&gt; ('a, out_channel, unit, 'd) format4 -&gt; 'a</b></p>
<p>Same as <b>fprintf</b> , but instead of returning immediately, passes the out channel to its first argument at the end of printing.</p>

<p><b>Since</b> 3.09</p>

<p><i>val ikfprintf</i> : <b>('b -&gt; 'd) -&gt; 'b -&gt; ('a, 'b, 'c, 'd) format4 -&gt; 'a</b></p>
<p>Same as <b>kfprintf</b> above, but does not print anything. Useful to ignore some material when conditionally printing.</p>

<p><b>Since</b> 4.01</p>

<p><i>val ksprintf</i> : <b>(string -&gt; 'd) -&gt; ('a, unit, string, 'd) format4 -&gt; 'a</b></p>
<p>Same as <b>sprintf</b> above, but instead of returning the string, passes it to the first argument.</p>

<p><b>Since</b> 3.09</p>

<p><i>val kbprintf</i> : <b>(Buffer.t -&gt; 'd) -&gt;</b> <b>Buffer.t -&gt; ('a, Buffer.t, unit, 'd) format4 -&gt; 'a</b></p>
<p>Same as <b>bprintf</b> , but instead of returning immediately, passes the buffer to its first argument at the end of printing.</p>

<p><b>Since</b> 3.10</p>

<p><i>val ikbprintf</i> : <b>(Buffer.t -&gt; 'd) -&gt;</b> <b>Buffer.t -&gt; ('a, Buffer.t, unit, 'd) format4 -&gt; 'a</b></p>
<p>Same as <b>kbprintf</b> above, but does not print anything. Useful to ignore some material when conditionally printing.</p>

<p><b>Since</b> 4.11</p>

<p>Deprecated</p>
<p><i>val kprintf</i> : <b>(string -&gt; 'b) -&gt; ('a, unit, string, 'b) format4 -&gt; 'a</b></p>
<p><b>Deprecated.</b> Use Printf.ksprintf instead.</p>

<p>A deprecated synonym for <b>ksprintf</b> .</p>
