---
title: "printf_ngettext(1)"
name: "printf_ngettext"
section: "1"
letter: "p"
url: "/docs/linux/man/1-printf_ngettext/"
description: "printf_ngettext – translate format string and apply it"
---

<p>printf_ngettext – translate format string and apply it</p> <h2>SYNOPSIS</h2>
<pre><code>printf_ngettext [OPTION] FORMAT FORMAT-PLURAL COUNT [ARGUMENT]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>printf_ngettext</b> program translates a format string into the user's language, by looking up the translation in a message catalog and then choosing the appropriate plural form, which depends on the number <i>COUNT</i> and the language of the message catalog where the translation was found, and applies the translated format string to the specified arguments.</p>
<p>Produces formatted output, applying the native language translation of FORMAT and FORMAT-PLURAL, depending on COUNT, to the ARGUMENTs.</p> <h3>Options and arguments:</h3>
<dl> 
<dt><b>-c</b>, <b>--context</b>=<i>CONTEXT</i></dt> 
<dd>specify context for FORMAT</dd> 
<dt>FORMAT</dt> 
<dd>English singular form of format string</dd> 
<dt>FORMAT-PLURAL</dt> 
<dd>English plural form of format string</dd> 
<dt>COUNT</dt> 
<dd>choose singular/plural form based on this value</dd> 
<dt>ARGUMENT</dt> 
<dd>string or numeric argument</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p>Each format string consists of</p>
<dl> 
 
<dd>- plain text, - directives, that start with '%', - escape sequences, that start with a backslash.</dd>
</dl>
<p>A directive that consumes an argument</p>
<dl> 
 
<dd>- starts with '%' or '%m$' where m is a positive integer, - is optionally followed by any of the characters '#', '0', '-', ' ', '+',</dd> 
 
<dd>each of which acts as a flag,</dd> 
 
<dd>- is optionally followed by a width specification (a nonnegative integer), - is optionally followed by '.' and a precision specification (an optional</dd> 
 
<dd>nonnegative integer),</dd> 
 
<dd>- is finished by a specifier</dd> 
 
<dd>- 'c', that prints a character, - 's', that prints a string, - 'i', 'd', that print an integer, - 'u', 'o', 'x', 'X', that print an unsigned (nonnegative) integer, - 'e', 'E', that print a floating-point number in scientific notation, - 'f', 'F', that print a floating-point number without an exponent, - 'g', 'G', that print a floating-point number in general notation, - 'a', 'A', that print a floating-point number in hexadecimal notation.</dd>
</dl>
<p>Additionally there is the directive '%%', that prints a single '%'.</p>
<p>If a directive specifies the argument by its number ('%m$' notation), all directives that consume an argument must do so.</p>
<p>The escape sequences are:</p>
<dl> 
<dt>\\</dt> 
<dd>backslash</dd> 
<dt>\a</dt> 
<dd>alert (BEL)</dd> 
<dt>\b</dt> 
<dd>backspace (BS)</dd> 
<dt>\f</dt> 
<dd>form feed (FF)</dd> 
<dt>\n</dt> 
<dd>new line (LF)</dd> 
<dt>\r</dt> 
<dd>carriage return (CR)</dd> 
<dt>\t</dt> 
<dd>horizontal tab (HT)</dd> 
<dt>\v</dt> 
<dd>vertical tab (VT)</dd> 
<dt>\nnn</dt> 
<dd>octal number with 1 to 3 octal digits</dd>
</dl>
<p>Environment variables:</p>
<p>The translation of the format string is looked up in the translation domain given by the environment variable TEXTDOMAIN. It is looked up in the catalogs directory given by the environment variable TEXTDOMAINDIR or, if not present, in the default catalogs directory. This binary is configured to use the default catalogs directory: /usr/share/locale</p> <h2>AUTHOR</h2>
<p>Written by Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>printf_ngettext</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>printf_ngettext</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info printf_ngettext</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
