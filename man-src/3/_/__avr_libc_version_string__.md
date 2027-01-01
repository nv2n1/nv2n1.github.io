---
title: "__AVR_LIBC_VERSION_STRING__(3)"
name: "__avr_libc_version_string__"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__avr_libc_version_string__/"
description: "avr_version – <avr/version.h>: avr-libc version macros"
---

<p>avr_version – &lt;avr/version.h&gt;: avr-libc version macros</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define __AVR_LIBC_VERSION_STRING__ '2.2.1'
#define __AVR_LIBC_VERSION__ 20201UL
#define __AVR_LIBC_DATE_STRING__ '20240718'
#define __AVR_LIBC_DATE_ 20240718UL
#define __AVR_LIBC_MAJOR__ 2
#define __AVR_LIBC_MINOR__ 2
#define __AVR_LIBC_REVISION__ 1</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/version.h&gt; 
</pre>
<p>This header file defines macros that contain version numbers and strings describing the current version of avr-libc.</p>

<p>The version number itself basically consists of three pieces that are separated by a dot: the major number, the minor number, and the revision number. For development versions (which use an odd minor number), the string representation additionally gets the date code (YYYYMMDD) appended.</p>

<p>This file will also be included by &lt;<b>avr/io.h</b>&gt;<b>. That way, portable tests can be implemented using </b>&lt;<b>avr/io.h</b>&gt;<b> that can be used in code that wants to remain backwards-compatible to library versions prior to the date when the library version API had been added, as referenced but undefined C preprocessor macros automatically evaluate to 0.</b></p> <h2>Macro Definition Documentation</h2> <h3>#define __AVR_LIBC_DATE_ 20240718UL</h3>
<p>Numerical representation of the release date.</p> <h3>#define __AVR_LIBC_DATE_STRING__ '20240718'</h3>
<p>String literal representation of the release date.</p> <h3>#define __AVR_LIBC_MAJOR__ 2</h3>
<p>Library major version number.</p> <h3>#define __AVR_LIBC_MINOR__ 2</h3>
<p>Library minor version number.</p> <h3>#define __AVR_LIBC_REVISION__ 1</h3>
<p>Library revision number.</p> <h3>#define __AVR_LIBC_VERSION__ 20201UL</h3>
<p>Numerical representation of the current library version.</p>

<p>In the numerical representation, the major number is multiplied by 10000, the minor number by 100, and all three parts are then added. It is intented to provide a monotonically increasing numerical value that can easily be used in numerical checks.</p> <h3>#define __AVR_LIBC_VERSION_STRING__ '2.2.1'</h3>
<p>String literal representation of the current library version.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
