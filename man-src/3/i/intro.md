---

title: "intro(3)"
name: "intro"
section: "3"
letter: "i"
url: "/docs/linux/man/3-intro/"
description: "intro – introduction to library functions"
---

<p>intro – introduction to library functions</p> <h2>DESCRIPTION</h2>
<p>Section 3 of the manual describes all library functions excluding the library functions (system call wrappers) described in Section 2, which implement system calls.</p>
<p>Many of the functions described in the section are part of the Standard C Library (<i>libc</i>). Some functions are part of other libraries (e.g., the math library, <i>libm</i>, or the real-time library, <i>librt</i>) in which case the manual page will indicate the linker option needed to link against the required library (e.g., <i>-lm</i> and <i>-lrt</i>, respectively, for the aforementioned libraries).</p>
<p>In some cases, the programmer must define a feature test macro in order to obtain the declaration of a function from the header file specified in the man page SYNOPSIS section. (Where required, these <i>feature test macros</i> must be defined before including <i>any</i> header files.) In such cases, the required macro is described in the man page. For further information on feature test macros, see <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7).</p> <h3>Subsections</h3>
<p>Section 3 of this manual is organized into subsections that reflect the complex structure of the standard C library and its many implementations:</p>
<dl> 
<dt>•</dt> 
<dd>3const</dd> 
<dt>•</dt> 
<dd>3head</dd> 
<dt>•</dt> 
<dd>3type</dd>
</dl>
<p>This difficult history frequently makes it a poor example to follow in design, implementation, and presentation.</p>
<p>Ideally, a library for the C language is designed such that each header file presents the interface to a coherent software module. It provides a small number of function declarations and exposes only data types and constants that are required for use of those functions. Together, these are termed an API or <i>application program interface</i>. Types and constants to be shared among multiple APIs should be placed in header files that declare no functions. This organization permits a C library module to be documented concisely with one header file per manual page. Such an approach improves the readability and accessibility of library documentation, and thereby the usability of the software.</p> <h2>STANDARDS</h2>
<p>Certain terms and abbreviations are used to indicate UNIX variants and standards to which calls in this section conform. See <b><a href="/docs/linux/man/7-standards/">standards</a></b>(7).</p> <h2>NOTES</h2> <h3>Authors and copyright conditions</h3>
<p>Look at the header of the manual page source for the author(s) and copyright conditions. Note that these can be different from page to page!</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-intro/">intro</a></b>(2), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7), <b><a href="/docs/linux/man/7-libc/">libc</a></b>(7), <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/7-standards/">standards</a></b>(7), <b><a href="/docs/linux/man/7-system_data_types/">system_data_types</a></b>(7)</p>
