---

title: "cross-strings(1)"
name: "cross-strings"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cross-strings/"
description: "strings – print the strings of printable characters in files."
---

<p> strings &#8211; print the strings of printable characters in files. </p>
<h2>SYNOPSIS</h2>
<p> strings [<code>-afovV</code>] [<code>--</code><i>min-len</i>]<br/>
&nbsp;&nbsp;[<code>-n</code>&nbsp;<i>min-len</i>]&nbsp;[<code>--bytes=</code><i>min-len</i>]<br/>
&nbsp;&nbsp;[<code>-t</code>&nbsp;<i>radix</i>]&nbsp;[<code>--radix=</code><i>radix</i>]<br/>
&nbsp;&nbsp;[<code>-e</code>&nbsp;<i>encoding</i>]&nbsp;[<code>--encoding=</code><i>encoding</i>]<br/>
&nbsp;&nbsp;[<code>--</code>]&nbsp;[<code>--all</code>]&nbsp;[<code>--print-file-name</code>]<br/>
&nbsp;&nbsp;[<code>-T</code>&nbsp;<i>bfdname</i>]&nbsp;[<code>--target=</code><i>bfdname</i>]<br/>
&nbsp;&nbsp;[<code>-w</code>]&nbsp;[<code>--include-all-whitespace</code>]<br/>
&nbsp;&nbsp;[<code>-s</code>]&nbsp;[<code>--output-separator</code><i>sep_string</i>]<br/>
&nbsp;&nbsp;[<code>--help</code>]&nbsp;[<code>--version</code>]&nbsp;<i>file</i>&#8230;</p>
<h2>DESCRIPTION</h2>
<p> For each <i>file</i> given, GNU <code>strings</code> prints the printable character sequences that are at least 4 characters long (or the number given with the options below) and are followed by an unprintable character. </p>
<p> Depending upon how the strings program was configured it will default to either displaying all the printable sequences that it can find in each file, or only those sequences that are in loadable, initialized data sections. If the file type in unrecognizable, or if strings is reading from stdin then it will always display all of the printable sequences that it can find. </p>
<p> For backwards compatibility any file that occurs after a command line option of just <code>--</code> will also be scanned in full, regardless of the presence of any <code>-d</code> option. </p>
<p> <code>strings</code> is mainly useful for determining the contents of non-text files.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-a</code></dt>
<dt><code>--all</code></dt>
<dt><code>--</code></dt>
<dd> Scan the whole file, regardless of what sections it contains or whether those sections are loaded or initialized. Normally this is the default behaviour, but strings can be configured so that the <code>-d</code> is the default instead. </dd>
<p> The <code>--</code> option is position dependent and forces strings to perform full scans of any file that is mentioned after the <code>--</code> on the command line, even if the <code>-d</code> option has been specified.</p>
<dt><code>-d</code></dt>
<dt><code>--data</code></dt>
<dd> Only print strings from initialized, loaded data sections in the file. This may reduce the amount of garbage in the output, but it also exposes the strings program to any security flaws that may be present in the BFD library used to scan and load sections. Strings can be configured so that this option is the default behaviour. In such cases the <code>-a</code> option can be used to avoid using the BFD library and instead just print all of the strings found in the file.</dd>
<dt><code>-f</code></dt>
<dt><code>--print-file-name</code></dt>
<dd> Print the name of the file before each string.</dd>
<dt><code>--help</code></dt>
<dd> Print a summary of the program usage on the standard output and exit.</dd>
<dt><code>--</code><i>min-len</i></dt>
<dt><code>-n</code> <i>min-len</i></dt>
<dt><code>--bytes=</code><i>min-len</i></dt>
<dd> Print sequences of characters that are at least <i>min-len</i> characters long, instead of the default 4.</dd>
<dt><code>-o</code></dt>
<dd> Like <code>-t o</code>. Some other versions of <code>strings</code> have <code>-o</code> act like <code>-t d</code> instead. Since we can not be compatible with both ways, we simply chose one.</dd>
<dt><code>-t</code> <i>radix</i></dt>
<dt><code>--radix=</code><i>radix</i></dt>
<dd> Print the offset within the file before each string. The single character argument specifies the radix of the offset&#8212;<code>o</code> for octal, <code>x</code> for hexadecimal, or <code>d</code> for decimal.</dd>
<dt><code>-e</code> <i>encoding</i></dt>
<dt><code>--encoding=</code><i>encoding</i></dt>
<dd> Select the character encoding of the strings that are to be found. Possible values for <i>encoding</i> are: <code>s</code> = single-7-bit-byte characters (ASCII, ISO 8859, etc., default), <code>S</code> = single-8-bit-byte characters, <code>b</code> = 16-bit bigendian, <code>l</code> = 16-bit littleendian, <code>B</code> = 32-bit bigendian, <code>L</code> = 32-bit littleendian. Useful for finding wide character strings. (<code>l</code> and <code>b</code> apply to, for example, Unicode UTF-16/UCS-2 encodings).</dd>
<dt><code>-T</code> <i>bfdname</i></dt>
<dt><code>--target=</code><i>bfdname</i></dt>
<dd> Specify an object code format other than your system&#8217;s default format.</dd>
<dt><code>-v</code></dt>
<dt><code>-V</code></dt>
<dt><code>--version</code></dt>
<dd> Print the program version number on the standard output and exit.</dd>
<dt><code>-w</code></dt>
<dt><code>--include-all-whitespace</code></dt>
<dd> By default tab and space characters are included in the strings that are displayed, but other whitespace characters, such a newlines and carriage returns, are not. The <code>-w</code> option changes this so that all whitespace characters are considered to be part of a string.</dd>
<dt><code>-s</code></dt>
<dt><code>--output-separator</code></dt>
<dd> By default, output strings are delimited by a new-line. This option allows you to supply any string to be used as the output record separator. Useful with &#8211;include-all-whitespace where strings may contain new-lines internally.</dd>
<dt><code>@</code><i>file</i></dt>
<dd> Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. </dd>
<p> Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</dl>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-ar/">ar</a></i>(1), <i><a href="/docs/linux/man/1-nm/">nm</a></i>(1), <i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), <i><a href="/docs/linux/man/1-ranlib/">ranlib</a></i>(1), <i><a href="/docs/linux/man/1-readelf/">readelf</a></i>(1) and the Info entries for <i>binutils</i>.</p>
<h2>COPYRIGHT</h2>
<p> Copyright (c) 1991-2015 Free Software Foundation, Inc. </p>
<p> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &#8220;GNU Free Documentation License&#8221;. </p>
