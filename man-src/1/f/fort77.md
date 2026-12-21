---
title: "fort77(1)"
name: "fort77"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fort77/"
description: "fort77 – FORTRAN compiler (FORTRAN)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fort77 – FORTRAN compiler (<b>FORTRAN</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>fort77 [-c] [-g] [-L directory]... [-O optlevel] [-o outfile] [-s]
    [-w] operand...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fort77</i> utility is the interface to the FORTRAN compilation system; it shall accept the full FORTRAN-77 language defined by the ANSI X3.9‐1978 standard. The system conceptually consists of a compiler and link editor. The files referenced by <i>operand</i>s are compiled and linked to produce an executable file. It is unspecified whether the linking occurs entirely within the operation of <i>fort77</i>; some implementations may produce objects that are not fully resolved until the file is executed.</p>
<p>If the <b>-c</b> option is present, for all pathname operands of the form <i>file</i><b>.f</b>, the files:</p>
 <pre>$(basename <i>pathname</i>.f).o</pre> <p>shall be created or overwritten as the result of successful compilation. If the <b>-c</b> option is not specified, it is unspecified whether such <b>.o</b> files are created or deleted for the <i>file</i><b>.f</b> operands.</p>
<p>If there are no options that prevent link editing (such as <b>-c</b>) and all operands compile and link without error, the resulting executable file shall be written into the file named by the <b>-o</b> option (if present) or to the file <b>a.out</b>. The executable file shall be created as specified in the System Interfaces volume of POSIX.1‐2017, except that the file permissions shall be set to: S_IRWXO | S_IRWXG | S_IRWXU</p>
<p>and that the bits specified by the <i>umask</i> of the process shall be cleared.</p> <h2>OPTIONS</h2>
<p>The <i>fort77</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except that:</p>
<dl> 
<dt> *</dt> 
<dd>The <b>-l</b> <i>library</i> operands have the format of options, but their position within a list of operands affects the order in which libraries are searched.</dd> 
<dt> *</dt> 
<dd>The order of specifying the multiple <b>-L</b> options is significant.</dd> 
<dt> *</dt> 
<dd>Conforming applications shall specify each option separately; that is, grouping option letters (for example, <b>-cg</b>) need not be recognized by all implementations.</dd>
</dl>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Suppress the link-edit phase of the compilation, and do not remove any object files that are produced.</dd> 
<dt><b>-g</b></dt> 
<dd>Produce symbolic information in the object or executable files; the nature of this information is unspecified, and may be modified by implementation-defined interactions with other options.</dd> 
<dt><b>-s</b></dt> 
<dd>Produce object or executable files, or both, from which symbolic and other information not required for proper execution using the <i>exec</i> family of functions defined in the System Interfaces volume of POSIX.1‐2017 has been removed (stripped). If both <b>-g</b> and <b>-s</b> options are present, the action taken is unspecified.</dd> 
<dt><b>-o </b><i>outfile</i></dt> 
<dd>Use the pathname <i>outfile</i>, instead of the default <b>a.out</b>, for the executable file produced. If the <b>-o</b> option is present with <b>-c</b>, the result is unspecified.</dd> 
<dt><b>-L </b><i>directory</i></dt> 
<dd>Change the algorithm of searching for the libraries named in <b>-l</b> operands to look in the directory named by the <i>directory</i> pathname before looking in the usual places. Directories named in <b>-L</b> options shall be searched in the specified order. At least ten instances of this option shall be supported in a single <i>fort77</i> command invocation. If a directory specified by a <b>-L</b> option contains a file named <b>libf.a</b>, the results are unspecified.</dd> 
<dt><b>-O </b><i>optlevel</i></dt> 
<dd>Specify the level of code optimization. If the <i>optlevel</i> option-argument is the digit <b>'0'</b>, all special code optimizations shall be disabled. If it is the digit <b>'1'</b>, the nature of the optimization is unspecified. If the <b>-O</b> option is omitted, the nature of the system's default optimization is unspecified. It is unspecified whether code generated in the presence of the <b>-O</b> 0 option is the same as that generated when <b>-O</b> is omitted. Other <i>optlevel</i> values may be supported.</dd> 
<dt><b>-w</b></dt> 
<dd>Suppress warnings.</dd>
</dl>
<p>Multiple instances of <b>-L</b> options can be specified.</p> <h2>OPERANDS</h2>
<p>An <i>operand</i> is either in the form of a pathname or the form <b>-l</b> <i>library</i>. At least one operand of the pathname form shall be specified. The following operands shall be supported:</p>
<dl> 
<dt><i>file.</i><b>f</b></dt> 
<dd>The pathname of a FORTRAN source file to be compiled and optionally passed to the link editor. The filename operand shall be of this form if the <b>-c</b> option is used.</dd> 
<dt><i>file.</i><b>a</b></dt> 
<dd>A library of object files typically produced by <i>ar</i>, and passed directly to the link editor. Implementations may recognize implementation-defined suffixes other than <b>.a</b> as denoting object file libraries.</dd> 
<dt><i>file.</i><b>o</b></dt> 
<dd>An object file produced by <i>fort77</i> <b>-c</b> and passed directly to the link editor. Implementations may recognize implementation-defined suffixes other than <b>.o</b> as denoting object files.</dd>
</dl>
<p>The processing of other files is implementation-defined.</p>
<dl> 
<dt><b>-l </b><i>library</i></dt> 
<dd>(The letter ell.) Search the library named:</dd>
</dl>  <pre>lib<i>library</i>.a</pre> <p>A library is searched when its name is encountered, so the placement of a <b>-l</b> operand is significant. Several standard libraries can be specified in this manner, as described in the EXTENDED DESCRIPTION section. Implementations may recognize implementation-defined suffixes other than <b>.a</b> as denoting libraries.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>The input file shall be one of the following: a text file containing FORTRAN source code; an object file in the format produced by <i>fort77</i> <b>-c</b>; or a library of object files, in the format produced by archiving zero or more object files, using <i>ar</i>. Implementations may supply additional utilities that produce files in these formats. Additional input files are implementation-defined.</p>
<p>A &lt;tab&gt; encountered within the first six characters on a line of source code shall cause the compiler to interpret the following character as if it were the seventh character on the line (that is, in column 7).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>fort77</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd> 
<dt><i>TMPDIR</i></dt> 
<dd>Determine the pathname that should override the default directory for temporary files, if any.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages. If more than one <i>file</i> operand ending in <b>.f</b> (or possibly other unspecified suffixes) is given, for each such file:</p>
 <pre>&quot;%s:\n&quot;, &lt;<i>file</i>&gt;</pre> <p>may be written to allow identification of the diagnostic message with the appropriate input file.</p>
<p>This utility may produce warning messages about certain conditions that do not warrant returning an error (non-zero) exit value.</p> <h2>OUTPUT FILES</h2>
<p>Object files, listing files, and executable files shall be produced in unspecified formats.</p> <h2>EXTENDED DESCRIPTION</h2> <h3>Standard Libraries</h3>
<p>The <i>fort77</i> utility shall recognize the following <b>-l</b> operand for the standard library:</p>
<dl> 
<dt><b>-l f</b></dt> 
<dd>This library contains all functions referenced in the ANSI X3.9‐1978 standard. This operand shall not be required to be present to cause a search of this library.</dd>
</dl>
<p>In the absence of options that inhibit invocation of the link editor, such as <b>-c</b>, the <i>fort77</i> utility shall cause the equivalent of a <b>-l f</b> operand to be passed to the link editor as the last <b>-l</b> operand, causing it to be searched after all other object files and libraries are loaded.</p>
<p>It is unspecified whether the library <b>libf.a</b> exists as a regular file. The implementation may accept as <b>-l</b> operands names of objects that do not exist as regular files.</p> <h3>External Symbols</h3>
<p>The FORTRAN compiler and link editor shall support the significance of external symbols up to a length of at least 31 bytes; case folding is permitted. The action taken upon encountering symbols exceeding the implementation-defined maximum symbol length is unspecified.</p>
<p>The compiler and link editor shall support a minimum of 511 external symbols per source or object file, and a minimum of 4095 external symbols total. A diagnostic message is written to standard output if the implementation-defined limit is exceeded; other actions are unspecified.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful compilation or link edit.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>When <i>fort77</i> encounters a compilation error, it shall write a diagnostic to standard error and continue to compile other source code operands. It shall return a non-zero exit status, but it is implementation-defined whether an object module is created. If the link edit is unsuccessful, a diagnostic message shall be written to standard error, and <i>fort77</i> shall exit with a non-zero status.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>The following usage example compiles <b>xyz.f</b> and creates the executable file <b>foo</b>:</p>
 <pre>fort77 -o foo xyz.f</pre> <p>The following example compiles <b>xyz.f</b> and creates the object file <b>xyz.o</b>:</p>
 <pre>fort77 -c xyz.f</pre> <p>The following example compiles <b>xyz.f</b> and creates the executable file <b>a.out</b>:</p>
 <pre>fort77 xyz.f</pre> <p>The following example compiles <b>xyz.f</b>, links it with <b>b.o</b>, and creates the executable <b>a.out</b>:</p>
 <pre>fort77 xyz.f b.o</pre> <h2>RATIONALE</h2>
<p>The name of this utility was chosen as <i>fort77</i> to parallel the renaming of the C compiler. The name <i>f77</i> was not chosen to avoid problems with historical implementations. The ANSI X3.9‐1978 standard was selected as a normative reference because the ISO/IEC version of FORTRAN-77 has been superseded by the ISO/IEC 1539:1991 standard.</p>
<p>The file inclusion and symbol definition <b>#define</b> mechanisms used by the <i>c99</i> utility were not included in this volume of POSIX.1‐2017—even though they are commonly implemented—since there is no requirement that the FORTRAN compiler use the C preprocessor.</p>
<p>The <b>-onetrip</b> option was not included in this volume of POSIX.1‐2017, even though many historical compilers support it, because it is derived from FORTRAN-66; it is an anachronism that should not be perpetuated.</p>
<p>Some implementations produce compilation listings. This aspect of FORTRAN has been left unspecified because there was controversy concerning the various methods proposed for implementing it: a <b>-V</b> option overlapped with historical vendor practice and a naming convention of creating files with <b>.l</b> suffixes collided with historical <i>lex</i> file naming practice.</p>
<p>There is no <b>-I</b> option in this version of this volume of POSIX.1‐2017 to specify a directory for file inclusion. An INCLUDE directive has been a part of the Fortran-90 discussions, but an interface supporting that standard is not in the current scope.</p>
<p>It is noted that many FORTRAN compilers produce an object module even when compilation errors occur; during a subsequent compilation, the compiler may patch the object module rather than recompiling all the code. Consequently, it is left to the implementor whether or not an object file is created.</p>
<p>A reference to MIL-STD-1753 was removed from an early proposal in response to a request from the POSIX FORTRAN-binding standard developers. It was not the intention of the standard developers to require certification of the FORTRAN compiler, and IEEE Std 1003.9‐1992 does not specify the military standard or any special preprocessing requirements. Furthermore, use of that document would have been inappropriate for an international standard.</p>
<p>The specification of optimization has been subject to changes through early proposals. At one time, <b>-O</b> and <b>-N</b> were Booleans: optimize and do not optimize (with an unspecified default). Some historical practice led this to be changed to:</p>
<dl> 
<dt><b>-O</b> 0</dt> 
<dd>No optimization.</dd> 
<dt><b>-O</b> 1</dt> 
<dd>Some level of optimization.</dd> 
<dt><b>-O </b><i>n</i></dt> 
<dd>Other, unspecified levels of optimization.</dd>
</dl>
<p>It is not always clear whether ``good code generation'' is the same thing as optimization. Simple optimizations of local actions do not usually affect the semantics of a program. The <b>-O</b> 0 option has been included to accommodate the very particular nature of scientific calculations in a highly optimized environment; compilers make errors. Some degree of optimization is expected, even if it is not documented here, and the ability to shut it off completely could be important when porting an application. An implementation may treat <b>-O</b> 0 as ``do less than normal'' if it wishes, but this is only meaningful if any of the operations it performs can affect the semantics of a program. It is highly dependent on the implementation whether doing less than normal is logical. It is not the intent of the <b>-O</b> 0 option to ask for inefficient code generation, but rather to assure that any semantically visible optimization is suppressed.</p>
<p>The specification of standard library access is consistent with the C compiler specification. Implementations are not required to have <b>/usr/lib/libf.a</b>, as many historical implementations do, but if not they are required to recognize <b>f</b> as a token.</p>
<p>External symbol size limits are in normative text; conforming applications need to know these limits. However, the minimum maximum symbol length should be taken as a constraint on a conforming application, not on an implementation, and consequently the action taken for a symbol exceeding the limit is unspecified. The minimum size for the external symbol table was added for similar reasons.</p>
<p>The CONSEQUENCES OF ERRORS section clearly specifies the behavior of the compiler when compilation or link-edit errors occur. The behavior of several historical implementations was examined, and the choice was made to be silent on the status of the executable, or <b>a.out</b>, file in the face of compiler or linker errors. If a linker writes the executable file, then links it on disk with <i>lseek</i>()s and <i>write</i>()s, the partially linked executable file can be left on disk and its execute bits turned off if the link edit fails. However, if the linker links the image in memory before writing the file to disk, it need not touch the executable file (if it already exists) because the link edit fails. Since both approaches are historical practice, a conforming application shall rely on the exit status of <i>fort77</i>, rather than on the existence or mode of the executable file.</p>
<p>The <b>-g</b> and <b>-s</b> options are not specified as mutually-exclusive. Historically, these two options have been mutually-exclusive, but because both are so loosely specified, it seemed appropriate to leave their interaction unspecified.</p>
<p>The requirement that conforming applications specify compiler options separately is to reserve the multi-character option name space for vendor-specific compiler options, which are known to exist in many historical implementations. Implementations are not required to recognize, for example, <b>-gc</b> as if it were <b>-g</b> <b>-c</b>; nor are they forbidden from doing so. The SYNOPSIS shows all of the options separately to highlight this requirement on applications.</p>
<p>Echoing filenames to standard error is considered a diagnostic message because it would otherwise be difficult to associate an error message with the erring file. They are described with ``may'' to allow implementations to use other methods of identifying files and to parallel the description in <i>c99</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>Future versions of this standard may withdraw this utility. There are implementations of compilers that conform to much more recent versions of the FORTRAN programming language. Since there is no active FORTRAN binding to POSIX.1‐2008, this standard does not need to specify any compiler.</p> <h2>SEE ALSO</h2>
<p><i><i>ar</i></i>, <i><i>asa</i></i>, <i><i>c99</i></i>, <i><i>umask</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>exec</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
