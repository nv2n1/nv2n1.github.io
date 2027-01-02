---
title: "rax2(1)"
name: "rax2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rax2/"
description: "rax2 – Radare2 Base Converter"
---

<p><code>rax2</code> – Radare2 Base Converter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rax2</code></td> <td>[<code>-abcCdDeEfFhHijkKnoqrsStuUvwxXzZ</code>] [[expr] ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A versatile calculator for numerical base conversions, string encoding/decoding, and data representation within Radare2, supporting C-string encoding, hexpairs, Base64, and other formats.</p>
<p>The most common numerical bases include binary (base 2) for direct machine code interaction, hexadecimal (base 16) for memory addresses and compact data representation, and decimal (base 10) for human-readable calculations and interpretations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>Show ASCII table</dd> 
<dt><code>-b</code> <var>base</var></dt> 
<dd>Force output mode (numeric base) <p> <br/> f floating point <br/> 2 binary <br/> 3 ternary <br/> 8 octal <br/> 10 decimal <br/> 16 hexadecimal</p> </dd> 
<dt><code>-c</code></dt> 
<dd>Show hexadecimal C string from integer value</dd> 
<dt><code>-C</code></dt> 
<dd>Dump stdin to C array in stdout (xxd replacement)</dd> 
<dt><code>-d</code></dt> 
<dd>Print the result in decimal (base 10)</dd> 
<dt><code>-D</code></dt> 
<dd>Decode the input data using base64</dd> 
<dt><code>-e</code></dt> 
<dd>Swap endianness</dd> 
<dt><code>-E</code></dt> 
<dd>Encode the input data using base64</dd> 
<dt><code>-f</code></dt> 
<dd>Interpret the input number as a 32bit dword and display it using IEEE 754 standard for floating point arithmetic</dd> 
<dt><code>-F</code></dt> 
<dd>Read C strings from stdin and output in hexpairs. Useful to load shellcodes</dd> 
<dt><code>-h</code></dt> 
<dd>Show usage help message</dd> 
<dt><code>-H</code></dt> 
<dd>Convert a string into a hash</dd> 
<dt><code>-i</code></dt> 
<dd>Convert LONG to/from IP ADDRESS</dd> 
<dt><code>-j</code></dt> 
<dd>Show the output in json format, the same as the r2 `?j 0x804` command</dd> 
<dt><code>-k</code></dt> 
<dd>Keep the same base as the input data</dd> 
<dt><code>-K</code></dt> 
<dd>Show randomart key asciiart for values or hexpairs</dd> 
<dt><code>-n</code></dt> 
<dd>Append newline to the decoded output for human friendliness</dd> 
<dt><code>-o</code></dt> 
<dd>Convert from octal string to char (rax2 -o 162 62)</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet. Show less information or drop the superfluous details in the output</dd> 
<dt><code>-r</code></dt> 
<dd>Show the same output as the r2's `? 0x804` command. When combined with -S (-rS) it will print r2 commands to write the actual binary into radare2</dd> 
<dt><code>-s</code></dt> 
<dd>Convert from hex pairs string to character (rax2 -s 43 4a 50)</dd> 
<dt><code>-S</code></dt> 
<dd>Convert from character to hex string (rax2 -S C J P)</dd> 
<dt><code>-t</code></dt> 
<dd>Convert epoch timestamp to human readable date format</dd> 
<dt><code>-u</code></dt> 
<dd>Convert given value to human readable units format</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information</dd> 
<dt><code>-w</code></dt> 
<dd>Display the result as 16bit signed integer value</dd> 
<dt><code>-x</code></dt> 
<dd>Show hexpairs from integer value</dd> 
<dt><code>-X</code></dt> 
<dd>Convert a bit stream (an arbitrary sequence of 0 and 1 of any length) to hexadecimal. The result can be larger than 64bits</dd> 
<dt><code>-z</code></dt> 
<dd>Convert from character string to binary (rax2 -z hello)</dd> 
<dt><code>-Z</code></dt> 
<dd>Convert from binary string to string (rax2 -Z 01000101)</dd>
</dl> <h2>USAGE</h2>
<p>Available variable types are:</p>
<p> <br/> int -&gt; hex rax2 10 <br/> hex -&gt; int rax2 0xa <br/> -int -&gt; hex rax2 -77 <br/> -hex -&gt; int rax2 0xffffffb3 <br/> int -&gt; bin rax2 b30 <br/> int -&gt; ternary rax2 t42 <br/> bin -&gt; int rax2 1010d <br/> ternary -&gt; int rax2 1010dt <br/> float -&gt; hex rax2 3.33f <br/> hex -&gt; float rax2 Fx40551ed8 <br/> oct -&gt; hex rax2 35o <br/> hex -&gt; oct rax2 Ox12 (O is a letter) <br/> bin -&gt; hex rax2 1100011b <br/> hex -&gt; bin rax2 Bx63 <br/> ternary -&gt; hex rax2 212t <br/> hex -&gt; ternary rax2 Tx23 <br/> raw -&gt; hex rax2 -S &lt; /binfile <br/> hex -&gt; raw rax2 -s 414141</p> <h2>EXAMPLES</h2>
<p>With no arguments, rax2 reads values from stdin. You can pass one or more values as arguments.</p>
<p> <br/> $ rax2 33 0x41 0101b <br/> 0x21 <br/> 65 <br/> 0x5</p>
<p>You can do 'unpack' hexpair encoded strings easily.</p>
<p> <br/> $ rax2 -s 41 42 43 <br/> ABC</p>
<p>It supports some math operations:</p>
<p> <br/> $ rax2 1+1 &quot;0x5*101b+5&quot; <br/> 2 <br/> 30</p>
<p>Encode and decode binary file using base64:</p>
<p> <br/> $ rax2 -E &lt; /bin/ls &gt; ls.b64 <br/> $ rax2 -D &lt; ls.b64 &gt; ls</p>
<p> <br/> $ cmp /bin/ls ls &amp;&amp; echo $? <br/> 0</p>
<p>Use -z/-Z to convert between binary and string:</p>
<p> <br/> $ rax2 -z hello <br/> 01101000011001010110110001101100011011110000000000000000 <br/> $ rax2 -Z 01101000011001010110110001101100011011110000000000000000 <br/> hello</p>
<p>Hash strings:</p>
<p> <br/> $ rax2 -H linux osx <br/> linux: 0x5ccc1772 <br/> osx: 0x099bf94f</p>
<p>Work with IP addresses:</p>
<p> <br/> $ rax2 -i 127.0.0.1 <br/> 0x0100007f <br/> $ rax2 -i 0x0100007f <br/> 127.0.0.1</p>
<p>It is a very useful tool for scripting, so you can read floating point values, or get the integer offset of a jump or a stack delta when analyzing programs.</p> <h2>ENVIRONMENT</h2>
<p>rax2 does not use any environment variables.</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>WWW</h2>
<p>https://www.radare.org</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
