---
title: "ctype(3)"
name: "ctype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ctype/"
description: "ctype – <ctype.h>: Character Operations"
---

<p>ctype – &lt;ctype.h&gt;: Character Operations</p> <h2>SYNOPSIS</h2>
<h3>Character classification routines</h3><pre><code>These functions perform character classification. They return true or false status depending whether the character passed to the function falls into the function's classification (i.e. isdigit() returns true if its argument is any value '0' though '9', inclusive). If the input is not an unsigned char value, all of this function return false.
int isalnum (int __c)
int isalpha (int __c)
int isascii (int __c)
int isblank (int __c)
int iscntrl (int __c)
int isdigit (int __c)
int isgraph (int __c)
int islower (int __c)
int isprint (int __c)
int ispunct (int __c)
int isspace (int __c)
int isupper (int __c)
int isxdigit (int __c)</code></pre><h3>Character convertion routines</h3><pre><code>This realization permits all possible values of integer argument. The toascii() function clears all highest bits. The tolower() and toupper() functions return an input argument as is, if it is not an unsigned char value.
int toascii (int __c)
int tolower (int __c)
int toupper (int __c)</code></pre><h2>Detailed Description</h2>
<p>These functions perform various operations on characters.</p>

<pre>#include &lt;ctype.h&gt;</pre> <h2>Function Documentation</h2> <h3>int isalnum (int __c) [extern]</h3>
<p>Checks for an alphanumeric character. It is equivalent to (isalpha(c) || isdigit(c)).</p> <h3>int isalpha (int __c) [extern]</h3>
<p>Checks for an alphabetic character. It is equivalent to (isupper(c) || islower(c)).</p> <h3>int isascii (int __c) [extern]</h3>
<p>Checks whether c is a 7-bit unsigned char value that fits into the ASCII character set.</p> <h3>int isblank (int __c) [extern]</h3>
<p>Checks for a blank character, that is, a space or a tab.</p> <h3>int iscntrl (int __c) [extern]</h3>
<p>Checks for a control character.</p> <h3>int isdigit (int __c) [extern]</h3>
<p>Checks for a digit (0 through 9).</p> <h3>int isgraph (int __c) [extern]</h3>
<p>Checks for any printable character except space.</p> <h3>int islower (int __c) [extern]</h3>
<p>Checks for a lower-case character.</p> <h3>int isprint (int __c) [extern]</h3>
<p>Checks for any printable character including space.</p> <h3>int ispunct (int __c) [extern]</h3>
<p>Checks for any printable character which is not a space or an alphanumeric character.</p> <h3>int isspace (int __c) [extern]</h3>
<p>Checks for white-space characters. For the AVR-LibC library, these are: space, form-feed ('\f'), newline ('\n'), carriage return ('\r'), horizontal tab ('\t'), and vertical tab ('\v').</p> <h3>int isupper (int __c) [extern]</h3>
<p>Checks for an uppercase letter.</p> <h3>int isxdigit (int __c) [extern]</h3>
<p>Checks for a hexadecimal digits, i.e. one of 0 1 2 3 4 5 6 7 8 9 a b c d e f A B C D E F.</p> <h3>int toascii (int __c) [extern]</h3>
<p>Converts c to a 7-bit unsigned char value that fits into the ASCII character set, by clearing the high-order bits.</p>

<p><b>Warning</b></p>
<p>Many people will be unhappy if you use this function. This function will convert accented letters into random characters.</p> <h3>int tolower (int __c) [extern]</h3>
<p>Converts the letter c to lower case, if possible.</p> <h3>int toupper (int __c) [extern]</h3>
<p>Converts the letter c to upper case, if possible.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
