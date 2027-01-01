---

title: "x86_64-linux-gnu-gfortran(1)"
name: "x86_64-linux-gnu-gfortran"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-linux-gnu-gfortran/"
description: "gfortran – GNU Fortran compiler"
---

<p>gfortran – GNU Fortran compiler</p> <h2>SYNOPSIS</h2>
<p>gfortran [-c|-S|-E] [-g] [-pg] [-Olevel] [-Wwarn...] [-pedantic] [-Idir...] [-Ldir...] [-Dmacro[=defn]...] [-Umacro] [-foption...] [-mmachine-option...] [-o outfile] infile...</p><p>Only the most useful options are listed here; see below for the remainder.</p><h2>DESCRIPTION</h2>
<p>The <b>gfortran</b> command supports all the options supported by the <b>gcc</b> command. Only options specific to GNU Fortran are documented here.</p>
<p>All GCC and GNU Fortran options are accepted both by <b>gfortran</b> and by <b>gcc</b> (as well as any other drivers built at the same time, such as <b>g++</b>), since adding GNU Fortran to the GCC distribution enables acceptance of GNU Fortran options by all of the relevant drivers.</p>
<p>In some cases, options have positive and negative forms; the negative form of <b>-ffoo</b> would be <b>-fno-foo</b>. This manual documents only one of these two forms, whichever one is not the default.</p> <h2>OPTIONS</h2>
<p>Here is a summary of all the options specific to GNU Fortran, grouped by type. Explanations are in the following sections.</p>
<dl> 
<dt><i>Fortran Language Options</i></dt> 
<dd><b>-fall-intrinsics -fallow-argument-mismatch -fallow-invalid-boz</b> <b>-fbackslash -fcray-pointer -fd-lines-as-code -fd-lines-as-comments</b> <b>-fdec -fdec-char-conversions -fdec-structure -fdec-intrinsic-ints</b> <b>-fdec-static -fdec-math -fdec-include -fdec-format-defaults</b> <b>-fdec-blank-format-item -fdefault-double-8 -fdefault-integer-8</b> <b>-fdefault-real-8 -fdefault-real-10 -fdefault-real-16 -fdollar-ok</b> <b>-ffixed-line-length-</b><i>n</i> <b>-ffixed-line-length-none -fpad-source</b> <b>-ffree-form -ffree-line-length-</b><i>n</i> <b>-ffree-line-length-none</b> <b>-fimplicit-none -finteger-4-integer-8 -fmax-identifier-length</b> <b>-fmodule-private -ffixed-form -fno-range-check -fopenacc -fopenmp</b> <b>-fopenmp-allocators -fopenmp-simd -freal-4-real-10 -freal-4-real-16</b> <b>-freal-4-real-8 -freal-8-real-10 -freal-8-real-16 -freal-8-real-4</b> <b>-std=</b><i>std</i> <b>-ftest-forall-temp -funsigned</b></dd> 
<dt><i>Preprocessing Options</i></dt> 
<dd><b>-A-</b><i>question</i>[<b>=</b><i>answer</i>] <b>-A</b><i>question</i><b>=</b><i>answer</i> <b>-C -CC -D</b><i>macro</i>[<b>=</b><i>defn</i>] <b>-H -P</b> <b>-U</b><i>macro</i> <b>-cpp -dD -dI -dM -dN -dU -fworking-directory</b> <b>-imultilib</b> <i>dir</i> <b>-iprefix</b> <i>file</i> <b>-iquote -isysroot</b> <i>dir</i> <b>-isystem</b> <i>dir</i> <b>-nocpp</b> <b>-nostdinc</b> <b>-undef</b></dd> 
<dt><i>Error and Warning Options</i></dt> 
<dd><b>-Waliasing -Wall -Wampersand -Warray-bounds</b> <b>-Wc-binding-type -Wcharacter-truncation -Wconversion</b> <b>-Wdo-subscript -Wfunction-elimination -Wimplicit-interface</b> <b>-Wimplicit-procedure -Wintrinsic-shadow -Wuse-without-only</b> <b>-Wintrinsics-std -Wline-truncation -Wno-align-commons</b> <b>-Wno-overwrite-recursive -Wno-tabs -Wreal-q-constant -Wsurprising</b> <b>-Wunderflow -Wunused-parameter -Wrealloc-lhs -Wrealloc-lhs-all</b> <b>-Wfrontend-loop-interchange -Wtarget-lifetime -fmax-errors=</b><i>n</i> <b>-fsyntax-only -pedantic</b> <b>-pedantic-errors</b></dd> 
<dt><i>Debugging Options</i></dt> 
<dd><b>-fbacktrace -fdebug-aux-vars -ffpe-trap=</b><i>list</i> <b>-ffpe-summary=</b><i>list</i><b> </b></dd> 
<dt><i>Directory Options</i></dt> 
<dd><b>-I</b><i>dir</i> <b>-J</b><i>dir</i> <b>-fintrinsic-modules-path</b> <i>dir</i></dd> 
<dt><i>Link Options</i></dt> 
<dd><b>-static-libgfortran -static-libquadmath</b></dd> 
<dt><i>Runtime Options</i></dt> 
<dd><b>-fconvert=</b><i>conversion</i> <b>-fmax-subrecord-length=</b><i>length</i> <b>-frecord-marker=</b><i>length</i> <b>-fsign-zero</b></dd> 
<dt><i>Interoperability Options</i></dt> 
<dd><b>-fc-prototypes -fc-prototypes-external</b></dd> 
<dt><i>Code Generation Options</i></dt> 
<dd><b>-faggressive-function-elimination -fblas-matmul-limit=</b><i>n</i> <b>-fbounds-check -ftail-call-workaround -ftail-call-workaround=</b><i>n</i> <b>-fcheck-array-temporaries</b> <b>-fcheck=&lt;all|array-temps|bits|bounds|do|mem|pointer|recursion&gt;</b> <b>-fcoarray=&lt;none|single|lib&gt; -fexternal-blas -ff2c</b> <b>-ffrontend-loop-interchange -ffrontend-optimize</b> <b>-finit-character=</b><i>n</i> <b>-finit-integer=</b><i>n</i> <b>-finit-local-zero</b> <b>-finit-derived -finit-logical=&lt;true|false&gt;</b> <b>-finit-real=&lt;zero|inf|-inf|nan|snan&gt;</b> <b>-finline-intrinsics[=&lt;</b><i>minloc</i><b>,</b><i>maxloc</i><b>&gt;]</b> <b>-finline-matmul-limit=</b><i>n</i> <b>-finline-arg-packing -fmax-array-constructor=</b><i>n</i> <b>-fmax-stack-var-size=</b><i>n</i> <b>-fno-align-commons -fno-automatic</b> <b>-fno-protect-parens -fno-underscoring -fsecond-underscore</b> <b>-fpack-derived -frealloc-lhs -frecursive -frepack-arrays</b> <b>-fshort-enums -fstack-arrays</b></dd> 
<dt><i>Developer Options</i></dt> 
<dd><b>-fdump-fortran-global -fdump-fortran-optimized</b> <b>-fdump-fortran-original -fdump-parse-tree -save-temps</b></dd>
</dl> <h3>Options controlling Fortran dialect</h3>
<p>The following options control the details of the Fortran dialect accepted by the compiler:</p>
<dl> 
<dt><b>-ffree-form</b></dt> 
 
<dt><b>-ffixed-form</b></dt> 
<dd>Specify the layout used by the source file. The free form layout was introduced in Fortran 90. Fixed form was traditionally used in older Fortran programs. When neither option is specified, the source form is determined by the file extension.</dd> 
<dt><b>-fall-intrinsics</b></dt> 
<dd>This option causes all intrinsic procedures (including the GNU-specific extensions) to be accepted. This can be useful with <b>-std=</b> to force standard compliance but get access to the full range of intrinsics available with <b>gfortran</b>. As a consequence, <b>-Wintrinsics-std</b> is ignored and no user-defined procedure with the same name as any intrinsic is called except when it is explicitly declared &quot;EXTERNAL&quot;.</dd> 
<dt><b>-fallow-argument-mismatch</b></dt> 
<dd>Some code contains calls to external procedures with mismatches between the calls and the procedure definition, or with mismatches between different calls. Such code is nonconforming, and is usually flagged with an error. This options degrades the error to a warning that can only be disabled by disabling all warnings via <b>-w</b>. Only a single occurrence per argument is flagged by this warning. <b>-fallow-argument-mismatch</b> is implied by <b>-std=legacy</b>. <p>Using this option is <i>strongly</i> discouraged. It is possible to provide standard-conforming code that allows different types of arguments by using an explicit interface and TYPE(*).</p> </dd> 
<dt><b>-fallow-invalid-boz</b></dt> 
<dd>A BOZ literal constant can occur in a limited number of contexts in standard conforming Fortran. This option degrades an error condition to a warning, and allows a BOZ literal constant to appear where the Fortran standard would otherwise prohibit its use.</dd> 
<dt><b>-fd-lines-as-code</b></dt> 
 
<dt><b>-fd-lines-as-comments</b></dt> 
<dd>Enable special treatment for lines beginning with &quot;d&quot; or &quot;D&quot; in fixed form sources. If the <b>-fd-lines-as-code</b> option is given they are treated as if the first column contained a blank. If the <b>-fd-lines-as-comments</b> option is given, they are treated as comment lines.</dd> 
<dt><b>-fdec</b></dt> 
<dd>DEC compatibility mode. Enables extensions and other features that mimic the default behavior of older compilers (such as DEC). These features are nonstandard and should be avoided at all costs. For details on GNU Fortran's implementation of these extensions see the full documentation. <p>Other flags enabled by this switch are: <b>-fdollar-ok</b> <b>-fcray-pointer</b> <b>-fdec-char-conversions</b> <b>-fdec-structure</b> <b>-fdec-intrinsic-ints</b> <b>-fdec-static</b> <b>-fdec-math</b> <b>-fdec-include</b> <b>-fdec-blank-format-item</b> <b>-fdec-format-defaults</b></p> <p>If <b>-fd-lines-as-code</b>/<b>-fd-lines-as-comments</b> are unset, then <b>-fdec</b> also sets <b>-fd-lines-as-comments</b>.</p> </dd> 
<dt><b>-fdec-char-conversions</b></dt> 
<dd>Enable the use of character literals in assignments and &quot;DATA&quot; statements for non-character variables.</dd> 
<dt><b>-fdec-structure</b></dt> 
<dd>Enable DEC &quot;STRUCTURE&quot; and &quot;RECORD&quot; as well as &quot;UNION&quot;, &quot;MAP&quot;, and dot ('.') as a member separator (in addition to '%'). This is provided for compatibility only; Fortran 90 derived types should be used instead where possible.</dd> 
<dt><b>-fdec-intrinsic-ints</b></dt> 
<dd>Enable B/I/J/K kind variants of existing integer functions (e.g. &quot;BIAND&quot;, &quot;IIAND&quot;, &quot;JIAND&quot;, etc...). For a complete list of intrinsics see <b>Intrinsic Procedures</b>.</dd> 
<dt><b>-fdec-math</b></dt> 
<dd>Obsolete flag. The purpose of this option was to enable legacy math intrinsics such as &quot;COTAN&quot; and degree-valued trigonometric functions (e.g. &quot;TAND&quot;, &quot;ATAND&quot;, etc...) for compatibility with older code. This option is no longer operable. The trigonometric functions are now either part of Fortran 2023 or GNU extensions.</dd> 
<dt><b>-fdec-static</b></dt> 
<dd>Enable DEC-style &quot;STATIC&quot; and &quot;AUTOMATIC&quot; attributes to explicitly specify the storage of variables and other objects.</dd> 
<dt><b>-fdec-include</b></dt> 
<dd>Enable parsing of &quot;INCLUDE&quot; as a statement in addition to parsing it as &quot;INCLUDE&quot; line. When parsed as &quot;INCLUDE&quot; statement, &quot;INCLUDE&quot; does not have to be on a single line and can use line continuations.</dd> 
<dt><b>-fdec-format-defaults</b></dt> 
<dd>Enable format specifiers <b>F</b>, <b>G</b> and <b>I</b> to be used without width specifiers; default widths are used instead.</dd> 
<dt><b>-fdec-blank-format-item</b></dt> 
<dd>Enable a blank format item at the end of a format specification i.e. nothing following the final comma.</dd> 
<dt><b>-fdollar-ok</b></dt> 
<dd>Allow <b>$</b> as a valid non-first character in a symbol name. Symbols that start with <b>$</b> are rejected since it is unclear which rules to apply to implicit typing as different vendors implement different rules. Using <b>$</b> in &quot;IMPLICIT&quot; statements is also rejected.</dd> 
<dt><b>-fbackslash</b></dt> 
<dd>Change the interpretation of backslashes in string literals from a single backslash character to &quot;C-style&quot; escape characters. The following combinations are expanded: <b>\a</b>, <b>\b</b>, <b>\f</b>, <b>\n</b>, <b>\r</b>, <b>\t</b>, <b>\v</b>, <b>\\</b>, and <b>\0</b> to the ASCII characters alert, backspace, form feed, newline, carriage return, horizontal tab, vertical tab, backslash, and NUL, respectively. Additionally, <b>\x</b><i>nn</i>, <b>\u</b><i>nnnn</i> and <b>\U</b><i>nnnnnnnn</i> (where each <i>n</i> is a hexadecimal digit) are translated into the Unicode characters corresponding to the specified code points. All other combinations of a character preceded by <b>\</b> are unexpanded.</dd> 
<dt><b>-fmodule-private</b></dt> 
<dd>Set the default accessibility of module entities to &quot;PRIVATE&quot;. Use-associated entities are not accessible unless they are explicitly declared as &quot;PUBLIC&quot;.</dd> 
<dt><b>-ffixed-line-length-</b><i>n</i></dt> 
<dd>Set column after which characters are ignored in typical fixed-form lines in the source file, and, unless &quot;-fno-pad-source&quot;, through which spaces are assumed (as if padded to that length) after the ends of short fixed-form lines. <p>Popular values for <i>n</i> include 72 (the standard and the default), 80 (card image), and 132 (corresponding to &quot;extended-source&quot; options in some popular compilers). <i>n</i> may also be <b>none</b>, meaning that the entire line is meaningful and that continued character constants never have implicit spaces appended to them to fill out the line. <b>-ffixed-line-length-0</b> means the same thing as <b>-ffixed-line-length-none</b>.</p> </dd> 
<dt><b>-fno-pad-source</b></dt> 
<dd>By default fixed-form lines have spaces assumed (as if padded to that length) after the ends of short fixed-form lines. This is not done either if <b>-ffixed-line-length-0</b>, <b>-ffixed-line-length-none</b> or if <b>-fno-pad-source</b> option is used. With any of those options continued character constants never have implicit spaces appended to them to fill out the line.</dd> 
<dt><b>-ffree-line-length-</b><i>n</i></dt> 
<dd>Set column after which characters are ignored in typical free-form lines in the source file. The default value is 132. <i>n</i> may be <b>none</b>, meaning that the entire line is meaningful. <b>-ffree-line-length-0</b> means the same thing as <b>-ffree-line-length-none</b>.</dd> 
<dt><b>-fmax-identifier-length=</b><i>n</i></dt> 
<dd>Specify the maximum allowed identifier length. Typical values are 31 (Fortran 95) and 63 (Fortran 2003 and later).</dd> 
<dt><b>-fimplicit-none</b></dt> 
<dd>Specify that no implicit typing is allowed, unless overridden by explicit &quot;IMPLICIT&quot; statements. This is the equivalent of adding &quot;implicit none&quot; to the start of every procedure.</dd> 
<dt><b>-fcray-pointer</b></dt> 
<dd>Enable the Cray pointer extension, which provides C-like pointer functionality.</dd> 
<dt><b>-fopenacc</b></dt> 
<dd>Enable handling of OpenACC directives <b>!$acc</b> in free-form Fortran and <b>!$acc</b>, <b>c$acc</b> and <b>*$acc</b> in fixed-form Fortran. When <b>-fopenacc</b> is specified, the compiler generates accelerated code according to the OpenACC Application Programming Interface v2.6 &lt;<b>https://www.openacc.org</b>&gt;. This option implies <b>-pthread</b>, and thus is only supported on targets that have support for <b>-pthread</b>. The option <b>-fopenacc</b> implies <b>-frecursive</b>.</dd> 
<dt><b>-fopenmp</b></dt> 
<dd>Enable handling of OpenMP directives <b>!$omp</b> in Fortran. It additionally enables the conditional compilation sentinel <b>!$</b> in Fortran. In fixed source form Fortran, the sentinels can also start with <b>c</b> or <b>*</b>. When <b>-fopenmp</b> is specified, the compiler generates parallel code according to the OpenMP Application Program Interface v4.5 &lt;<b>https://www.openmp.org</b>&gt;. This option implies <b>-pthread</b>, and thus is only supported on targets that have support for <b>-pthread</b>. <b>-fopenmp</b> implies <b>-fopenmp-simd</b> and <b>-frecursive</b>.</dd> 
<dt><b>-fopenmp-allocators</b></dt> 
<dd>Enables handling of allocation, reallocation and deallocation of Fortran allocatable and pointer variables that are allocated using the <b>!$omp allocators</b> and <b>!$omp allocate</b> constructs. Files containing either directive have to be compiled with this option in addition to <b>-fopenmp</b>. Additionally, all files that might deallocate or reallocate a variable that has been allocated with an OpenMP allocator have to be compiled with this option. This includes intrinsic assignment to allocatable variables when reallocation may occur and deallocation due to either of the following: end of scope, explicit deallocation, <b>intent(out)</b>, deallocation of allocatable components etc. Files not changing the allocation status or only for components of a derived type that have not been allocated using those two directives do not need to be compiled with this option. Nor do files that handle such variables after they have been deallocated or allocated by the normal Fortran allocator.</dd> 
<dt><b>-fopenmp-simd</b></dt> 
<dd>Enable handling of OpenMP's &quot;simd&quot;, &quot;declare simd&quot;, &quot;declare reduction&quot;, &quot;assume&quot;, &quot;ordered&quot;, &quot;scan&quot; and &quot;loop&quot; directive, and of combined or composite directives with &quot;simd&quot; as constituent with &quot;!$omp&quot; in Fortran. It additionally enables the conditional compilation sentinel <b>!$</b> in Fortran. In fixed source form Fortran, the sentinels can also start with <b>c</b> or <b>*</b>. Other OpenMP directives are ignored. Unless <b>-fopenmp</b> is additionally specified, the &quot;loop&quot; region binds to the current task region, independent of the specified &quot;bind&quot; clause.</dd> 
<dt><b>-fno-range-check</b></dt> 
<dd>Disable range checking on results of simplification of constant expressions during compilation. For example, GNU Fortran gives an error at compile time when simplifying &quot;a = 1. / 0&quot;. With this option, no error is given and &quot;a&quot; is assigned the value &quot;+Infinity&quot;. If an expression evaluates to a value outside of the relevant range of [&quot;-HUGE()&quot;:HUGE()], then the expression is replaced by &quot;-Inf&quot; or &quot;+Inf&quot; as appropriate. Similarly, &quot;DATA i/Z'FFFFFFFF'/&quot; results in an integer overflow on most systems, but with <b>-fno-range-check</b> the value &quot;wraps around&quot; and &quot;i&quot; is initialized to -1 instead.</dd> 
<dt><b>-fdefault-integer-8</b></dt> 
<dd>Set the default integer and logical types to an 8 byte wide type. This option also affects the kind of integer constants like 42. Unlike <b>-finteger-4-integer-8</b>, it does not promote variables with explicit kind declaration.</dd> 
<dt><b>-fdefault-real-8</b></dt> 
<dd>Set the default real type to an 8 byte wide type. This option also affects the kind of non-double real constants like 1.0. This option promotes the default width of &quot;DOUBLE PRECISION&quot; and double real constants like &quot;1.d0&quot; to 16 bytes if possible. If &quot;-fdefault-double-8&quot; is given along with &quot;fdefault-real-8&quot;, &quot;DOUBLE PRECISION&quot; and double real constants are not promoted. Unlike <b>-freal-4-real-8</b>, &quot;fdefault-real-8&quot; does not promote variables with explicit kind declarations.</dd> 
<dt><b>-fdefault-real-10</b></dt> 
<dd>Set the default real type to an 10 byte wide type. This option also affects the kind of non-double real constants like 1.0. This option promotes the default width of &quot;DOUBLE PRECISION&quot; and double real constants like &quot;1.d0&quot; to 16 bytes if possible. If &quot;-fdefault-double-8&quot; is given along with &quot;fdefault-real-10&quot;, &quot;DOUBLE PRECISION&quot; and double real constants are not promoted. Unlike <b>-freal-4-real-10</b>, &quot;fdefault-real-10&quot; does not promote variables with explicit kind declarations.</dd> 
<dt><b>-fdefault-real-16</b></dt> 
<dd>Set the default real type to an 16 byte wide type. This option also affects the kind of non-double real constants like 1.0. This option promotes the default width of &quot;DOUBLE PRECISION&quot; and double real constants like &quot;1.d0&quot; to 16 bytes if possible. If &quot;-fdefault-double-8&quot; is given along with &quot;fdefault-real-16&quot;, &quot;DOUBLE PRECISION&quot; and double real constants are not promoted. Unlike <b>-freal-4-real-16</b>, &quot;fdefault-real-16&quot; does not promote variables with explicit kind declarations.</dd> 
<dt><b>-fdefault-double-8</b></dt> 
<dd>Set the &quot;DOUBLE PRECISION&quot; type and double real constants like &quot;1.d0&quot; to an 8 byte wide type. Do nothing if this is already the default. This option prevents <b>-fdefault-real-8</b>, <b>-fdefault-real-10</b>, and <b>-fdefault-real-16</b>, from promoting &quot;DOUBLE PRECISION&quot; and double real constants like &quot;1.d0&quot; to 16 bytes.</dd> 
<dt><b>-finteger-4-integer-8</b></dt> 
<dd>Promote all INTEGER(KIND=4) entities to an INTEGER(KIND=8) entities. If &quot;KIND=8&quot; is unavailable, then an error is issued. This option should be used with care and may not be suitable for your codes. Areas of possible concern include calls to external procedures, alignment in &quot;EQUIVALENCE&quot; and/or &quot;COMMON&quot;, generic interfaces, BOZ literal constant conversion, and I/O. Inspection of the intermediate representation of the translated Fortran code, produced by <b>-fdump-tree-original</b>, is suggested.</dd> 
<dt><b>-freal-4-real-8</b></dt> 
 
<dt><b>-freal-4-real-10</b></dt> 
 
<dt><b>-freal-4-real-16</b></dt> 
 
<dt><b>-freal-8-real-4</b></dt> 
 
<dt><b>-freal-8-real-10</b></dt> 
 
<dt><b>-freal-8-real-16</b></dt> 
<dd>Promote all REAL(KIND=M) entities to REAL(KIND=N) entities. If REAL(KIND=N) is unavailable, then an error is issued. The &quot;-freal-4-&quot; flags also affect the default real kind and the &quot;-freal-8-&quot; flags also the double-precision real kind. All other real-kind types are unaffected by this option. The promotion is also applied to real literal constants of default and double-precision kind and a specified kind number of 4 or 8, respectively. However, &quot;-fdefault-real-8&quot;, &quot;-fdefault-real-10&quot;, &quot;-fdefault-real-10&quot;, and &quot;-fdefault-double-8&quot; take precedence for the default and double-precision real kinds, both for real literal constants and for declarations without a kind number. Note that for &quot;REAL(KIND=KIND(1.0))&quot; the literal may get promoted and then the result may get promoted again. These options should be used with care and may not be suitable for your codes. Areas of possible concern include calls to external procedures, alignment in &quot;EQUIVALENCE&quot; and/or &quot;COMMON&quot;, generic interfaces, BOZ literal constant conversion, and I/O and calls to intrinsic procedures when passing a value to the &quot;kind=&quot; dummy argument. Inspection of the intermediate representation of the translated Fortran code, produced by <b>-fdump-fortran-original</b> or <b>-fdump-tree-original</b>, is suggested.</dd> 
<dt><b>-std=</b><i>std</i></dt> 
<dd>Specify the standard to which the program is expected to conform, which may be one of <b>f95</b>, <b>f2003</b>, <b>f2008</b>, <b>f2018</b>, <b>f2023</b>, <b>gnu</b>, or <b>legacy</b>. The default value for <i>std</i> is <b>gnu</b>, which specifies a superset of the latest Fortran standard that includes all of the extensions supported by GNU Fortran, although warnings are given for obsolete extensions not recommended for use in new code. The <b>legacy</b> value is equivalent but without the warnings for obsolete extensions, and may be useful for old nonstandard programs. The <b>f95</b>, <b>f2003</b>, <b>f2008</b>, <b>f2018</b>, and <b>f2023</b> values specify strict conformance to the Fortran 95, Fortran 2003, Fortran 2008, Fortran 2018 and Fortran 2023 standards, respectively; errors are given for all extensions beyond the relevant language standard, and warnings are given for the Fortran 77 features that are permitted but obsolescent in later standards. The deprecated option <b>-std=f2008ts</b> acts as an alias for <b>-std=f2018</b>. It is only present for backwards compatibility with earlier gfortran versions and should not be used any more. <b>-std=f202y</b> acts as an alias for <b>-std=f2023</b> and enables proposed features for testing Fortran 202y. As the Fortran 202y standard develops, implementation might change or the experimental new features might be removed.</dd> 
<dt><b>-ftest-forall-temp</b></dt> 
<dd>Enhance test coverage by forcing most forall assignments to use temporary.</dd> 
<dt><b>-funsigned</b></dt> 
<dd>Allow the experimental unsigned extension.</dd>
</dl> <h3>Enable and customize preprocessing</h3>
<p>Many Fortran compilers including GNU Fortran allow passing the source code through a C preprocessor (CPP; sometimes also called the Fortran preprocessor, FPP) to allow for conditional compilation. In the case of GNU Fortran, this is the GNU C Preprocessor in the traditional mode. On systems with case-preserving file names, the preprocessor is automatically invoked if the filename extension is <i>.F</i>, <i>.FOR</i>, <i>.FTN</i>, <i>.fpp</i>, <i>.FPP</i>, <i>.F90</i>, <i>.F95</i>, <i>.F03</i> or <i>.F08</i>. To manually invoke the preprocessor on any file, use <b>-cpp</b>, to disable preprocessing on files where the preprocessor is run automatically, use <b>-nocpp</b>.</p>
<p>If a preprocessed file includes another file with the Fortran &quot;INCLUDE&quot; statement, the included file is not preprocessed. To preprocess included files, use the equivalent preprocessor statement &quot;#include&quot;.</p>
<p>If GNU Fortran invokes the preprocessor, &quot;__GFORTRAN__&quot; is defined. The macros &quot;__GNUC__&quot;, &quot;__GNUC_MINOR__&quot; and &quot;__GNUC_PATCHLEVEL__&quot; can be used to determine the version of the compiler. See <b>Top,,Overview,cpp,The C Preprocessor</b> for details.</p>
<p>GNU Fortran supports a number of &quot;INTEGER&quot; and &quot;REAL&quot; kind types in additional to the kind types required by the Fortran standard. The availability of any given kind type is architecture dependent. The following predefined preprocessor macros can be used to conditionally include code for these additional kind types: &quot;__GFC_INT_1__&quot;, &quot;__GFC_INT_2__&quot;, &quot;__GFC_INT_8__&quot;, &quot;__GFC_INT_16__&quot;, &quot;__GFC_REAL_10__&quot;, and &quot;__GFC_REAL_16__&quot;.</p>
<p>While CPP is the de facto standard for preprocessing Fortran code, Part 3 of the Fortran 95 standard (ISO/IEC 1539-3:1998) defines Conditional Compilation, which is not widely used and not directly supported by the GNU Fortran compiler.</p>
<p>The following options control preprocessing of Fortran code:</p>
<dl> 
<dt><b>-cpp</b></dt> 
 
<dt><b>-nocpp</b></dt> 
<dd>Enable preprocessing. The preprocessor is automatically invoked if the file extension is <i>.fpp</i>, <i>.FPP</i>, <i>.F</i>, <i>.FOR</i>, <i>.FTN</i>, <i>.F90</i>, <i>.F95</i>, <i>.F03</i> or <i>.F08</i>. Use this option to manually enable preprocessing of any kind of Fortran file. <p>To disable preprocessing of files with any of the above listed extensions, use the negative form: <b>-nocpp</b>.</p> <p>The preprocessor is run in traditional mode. Any restrictions of the file format, especially the limits on line length, apply for preprocessed output as well, so it might be advisable to use the <b>-ffree-line-length-none</b> or <b>-ffixed-line-length-none</b> options.</p> </dd> 
<dt><b>-dM</b></dt> 
<dd>Instead of the normal output, generate a list of '#define' directives for all the macros defined during the execution of the preprocessor, including predefined macros. This gives you a way of finding out what is predefined in your version of the preprocessor. Assuming you have no file <i>foo.f90</i>, the command  <pre>          touch foo.f90; gfortran -cpp -E -dM foo.f90
    </pre> <p>shows all the predefined macros.</p> </dd> 
<dt><b>-dD</b></dt> 
<dd>Like <b>-dM</b> except in two respects: it does not include the predefined macros, and it outputs both the &quot;#define&quot; directives and the result of preprocessing. Both kinds of output go to the standard output file.</dd> 
<dt><b>-dN</b></dt> 
<dd>Like <b>-dD</b>, but emit only the macro names, not their expansions.</dd> 
<dt><b>-dU</b></dt> 
<dd>Like <b>dD</b> except that only macros that are expanded, or whose definedness is tested in preprocessor directives, are output; the output is delayed until the use or test of the macro; and '#undef' directives are also output for macros tested but undefined at the time.</dd> 
<dt><b>-dI</b></dt> 
<dd>Output '#include' directives in addition to the result of preprocessing.</dd> 
<dt><b>-fworking-directory</b></dt> 
<dd>Enable generation of linemarkers in the preprocessor output that let the compiler know the current working directory at the time of preprocessing. When this option is enabled, the preprocessor emits, after the initial linemarker, a second linemarker with the current working directory followed by two slashes. GCC uses this directory, when it is present in the preprocessed input, as the directory emitted as the current working directory in some debugging information formats. This option is implicitly enabled if debugging information is enabled, but this can be inhibited with the negated form <b>-fno-working-directory</b>. If the <b>-P</b> flag is present in the command line, this option has no effect, since no &quot;#line&quot; directives are emitted whatsoever.</dd> 
<dt><b>-idirafter</b> <i>dir</i></dt> 
<dd>Search <i>dir</i> for include files, but do it after all directories specified with <b>-I</b> and the standard system directories have been exhausted. <i>dir</i> is treated as a system include directory. If dir begins with &quot;=&quot;, then the &quot;=&quot; is replaced by the sysroot prefix; see <b>--sysroot</b> and <b>-isysroot</b>.</dd> 
<dt><b>-imultilib</b> <i>dir</i></dt> 
<dd>Use <i>dir</i> as a subdirectory of the directory containing target-specific C++ headers.</dd> 
<dt><b>-iprefix</b> <i>prefix</i></dt> 
<dd>Specify <i>prefix</i> as the prefix for subsequent <b>-iwithprefix</b> options. If the <i>prefix</i> represents a directory, you should include the final '/'.</dd> 
<dt><b>-isysroot</b> <i>dir</i></dt> 
<dd>This option is like the <b>--sysroot</b> option, but applies only to header files. See the <b>--sysroot</b> option for more information.</dd> 
<dt><b>-iquote</b> <i>dir</i></dt> 
<dd>Search <i>dir</i> only for header files requested with &quot;#include &quot;file&quot;&quot;; they are not searched for &quot;#include &lt;file&gt;&quot;, before all directories specified by <b>-I</b> and before the standard system directories. If <i>dir</i> begins with &quot;=&quot;, then the &quot;=&quot; is replaced by the sysroot prefix; see <b>--sysroot</b> and <b>-isysroot</b>.</dd> 
<dt><b>-isystem</b> <i>dir</i></dt> 
<dd>Search <i>dir</i> for header files, after all directories specified by <b>-I</b> but before the standard system directories. Mark it as a system directory, so that it gets the same special treatment as is applied to the standard system directories. If <i>dir</i> begins with &quot;=&quot;, then the &quot;=&quot; is replaced by the sysroot prefix; see <b>--sysroot</b> and <b>-isysroot</b>.</dd> 
<dt><b>-nostdinc</b></dt> 
<dd>Do not search the standard system directories for header files. Only the directories you have specified with <b>-I</b> options (and the directory of the current file, if appropriate) are searched.</dd> 
<dt><b>-undef</b></dt> 
<dd>Do not predefine any system-specific or GCC-specific macros. The standard predefined macros remain defined.</dd> 
<dt><b>-A</b><i>predicate</i><b>=</b><i>answer</i></dt> 
<dd>Make an assertion with the predicate <i>predicate</i> and answer <i>answer</i>. This form is preferred to the older form -A predicate(answer), which is still supported, because it does not use shell special characters.</dd> 
<dt><b>-A-</b><i>predicate</i><b>=</b><i>answer</i></dt> 
<dd>Cancel an assertion with the predicate <i>predicate</i> and answer <i>answer</i>.</dd> 
<dt><b>-C</b></dt> 
<dd>Do not discard comments. All comments are passed through to the output file, except for comments in processed directives, which are deleted along with the directive. <p>You should be prepared for side effects when using <b>-C</b>; it causes the preprocessor to treat comments as tokens in their own right. For example, comments appearing at the start of what would be a directive line have the effect of turning that line into an ordinary source line, since the first token on the line is no longer a '#'.</p> <p>Warning: this currently handles C-Style comments only. The preprocessor does not yet recognize Fortran-style comments.</p> </dd> 
<dt><b>-CC</b></dt> 
<dd>Do not discard comments, including during macro expansion. This is like <b>-C</b>, except that comments contained within macros are also passed through to the output file where the macro is expanded. <p>In addition to the side-effects of the <b>-C</b> option, the <b>-CC</b> option causes all C++-style comments inside a macro to be converted to C-style comments. This is to prevent later use of that macro from inadvertently commenting out the remainder of the source line. The <b>-CC</b> option is generally used to support lint comments.</p> <p>Warning: this currently handles C- and C++-Style comments only. The preprocessor does not yet recognize Fortran-style comments.</p> </dd> 
<dt><b>-D</b><i>name</i></dt> 
<dd>Predefine name as a macro, with definition 1.</dd> 
<dt><b>-D</b><i>name</i><b>=</b><i>definition</i></dt> 
<dd>The contents of <i>definition</i> are tokenized and processed as if they appeared during translation phase three in a '#define' directive. In particular, the definition is truncated by embedded newline characters. <p>If you are invoking the preprocessor from a shell or shell-like program you may need to use the shell's quoting syntax to protect characters such as spaces that have a meaning in the shell syntax.</p> <p>If you wish to define a function-like macro on the command line, write its argument list with surrounding parentheses before the equals sign (if any). Parentheses are meaningful to most shells, so you need to quote the option. With sh and csh, &quot;-D'name(args...)=definition'&quot; works.</p> <p><b>-D</b> and <b>-U</b> options are processed in the order they are given on the command line. All -imacros file and -include file options are processed after all -D and -U options.</p> </dd> 
<dt><b>-H</b></dt> 
<dd>Print the name of each header file used, in addition to other normal activities. Each name is indented to show how deep in the '#include' stack it is.</dd> 
<dt><b>-P</b></dt> 
<dd>Inhibit generation of linemarkers in the output from the preprocessor. This might be useful when running the preprocessor on something that is not C code, and is sent to a program that might be confused by the linemarkers.</dd> 
<dt><b>-U</b><i>name</i></dt> 
<dd>Cancel any previous definition of <i>name</i>, either built in or provided with a <b>-D</b> option.</dd>
</dl> <h3>Options to request or suppress errors and warnings</h3>
<p>Errors are diagnostic messages that report that the GNU Fortran compiler cannot compile the relevant piece of source code. The compiler continues to process the program in an attempt to report further errors to aid in debugging, but does not produce any compiled output.</p>
<p>Warnings are diagnostic messages that report constructions that are not inherently erroneous but that are risky or suggest there is likely to be a bug in the program. Unless <b>-Werror</b> is specified, they do not prevent compilation of the program.</p>
<p>You can request many specific warnings with options beginning <b>-W</b>, for example <b>-Wimplicit</b> to request warnings on implicit declarations. Each of these specific warning options also has a negative form beginning <b>-Wno-</b> to turn off warnings; for example, <b>-Wno-implicit</b>. This manual lists only one of the two forms, whichever is not the default.</p>
<p>These options control the amount and kinds of errors and warnings produced by GNU Fortran:</p>
<dl> 
<dt><b>-fmax-errors=</b><i>n</i></dt> 
<dd>Limits the maximum number of error messages to <i>n</i>, at which point GNU Fortran bails out rather than attempting to continue processing the source code. If <i>n</i> is 0, there is no limit on the number of error messages produced.</dd> 
<dt><b>-fsyntax-only</b></dt> 
<dd>Check the code for syntax errors, but do not actually compile it. This generates module files for each module present in the code, but no other output file.</dd> 
<dt><b>-Wpedantic</b></dt> 
 
<dt><b>-pedantic</b></dt> 
<dd>Issue warnings for uses of extensions to Fortran. <b>-pedantic</b> also applies to C-language constructs where they occur in GNU Fortran source files, such as use of <b>\e</b> in a character constant within a directive like &quot;#include&quot;. <p>Valid Fortran programs should compile properly with or without this option. However, without this option, certain GNU extensions and traditional Fortran features are supported as well. With this option, many of them are rejected.</p> <p>Some users try to use <b>-pedantic</b> to check programs for conformance. They soon find that it does not do quite what they want---it finds some nonstandard practices, but not all. However, improvements to GNU Fortran in this area are welcome.</p> <p>This should be used in conjunction with <b>-std=f95</b>, <b>-std=f2003</b>, <b>-std=f2008</b>, <b>-std=f2018</b> or <b>-std=f2023</b>.</p> </dd> 
<dt><b>-pedantic-errors</b></dt> 
<dd>Like <b>-pedantic</b>, except that errors are produced rather than warnings.</dd> 
<dt><b>-Wall</b></dt> 
<dd>Enables commonly used warning options pertaining to usage that we recommend avoiding and that we believe are easy to avoid. This currently includes <b>-Waliasing</b>, <b>-Wampersand</b>, <b>-Wconversion</b>, <b>-Wsurprising</b>, <b>-Wc-binding-type</b>, <b>-Wintrinsics-std</b>, <b>-Wtabs</b>, <b>-Wintrinsic-shadow</b>, <b>-Wline-truncation</b>, <b>-Wtarget-lifetime</b>, <b>-Winteger-division</b>, <b>-Wreal-q-constant</b>, <b>-Wunused</b> and <b>-Wundefined-do-loop</b>.</dd> 
<dt><b>-Waliasing</b></dt> 
<dd>Warn about possible aliasing of dummy arguments. Specifically, it warns if the same actual argument is associated with a dummy argument with INTENT(IN) and a dummy argument with INTENT(OUT) in a call with an explicit interface. <p>The following example triggers the warning.</p>  <pre>          interface
            subroutine bar(a,b)
              integer, intent(in) :: a
              integer, intent(out) :: b
            end subroutine
          end interface
          integer :: a
        
          call bar(a,a)
    </pre> </dd> 
<dt><b>-Wampersand</b></dt> 
<dd>Warn about missing ampersand in continued character constants. The warning is given with <b>-Wampersand</b>, <b>-pedantic</b>, <b>-std=f95</b>, <b>-std=f2003</b>, <b>-std=f2008</b>, <b>-std=f2018</b> and <b>-std=f2023</b>. Note: With no ampersand given in a continued character constant, GNU Fortran assumes continuation at the first non-comment, non-whitespace character after the ampersand that initiated the continuation.</dd> 
<dt><b>-Warray-temporaries</b></dt> 
<dd>Warn about array temporaries generated by the compiler. The information generated by this warning is sometimes useful in optimization, in order to avoid such temporaries.</dd> 
<dt><b>-Wc-binding-type</b></dt> 
<dd>Warn if the a variable might not be C interoperable. In particular, warn if the variable has been declared using an intrinsic type with default kind instead of using a kind parameter defined for C interoperability in the intrinsic &quot;ISO_C_Binding&quot; module. This option is implied by <b>-Wall</b>.</dd> 
<dt><b>-Wcharacter-truncation</b></dt> 
<dd>Warn when a character assignment truncates the assigned string.</dd> 
<dt><b>-Wline-truncation</b></dt> 
<dd>Warn when a source code line is truncated. This option is implied by <b>-Wall</b>. For free-form source code, the default is <b>-Werror=line-truncation</b> such that truncations are reported as error.</dd> 
<dt><b>-Wconversion</b></dt> 
<dd>Warn about implicit conversions that are likely to change the value of the expression after conversion. Implied by <b>-Wall</b>.</dd> 
<dt><b>-Wconversion-extra</b></dt> 
<dd>Warn about implicit conversions between different types and kinds. This option does <i>not</i> imply <b>-Wconversion</b>.</dd> 
<dt><b>-Wexternal-argument-mismatch</b></dt> 
<dd>Warn about argument mismatches for dummy external procedures. This is implied by <b>-fc-prototypes-external</b> because generation of a valid C23 interface is not possible in such a case. Also implied by <b>-Wall</b>.</dd> 
<dt><b>-Wextra</b></dt> 
<dd>Enables some warning options for usages of language features that may be problematic. This currently includes <b>-Wcompare-reals</b>, <b>-Wunused-parameter</b> and <b>-Wdo-subscript</b>.</dd> 
<dt><b>-Wfrontend-loop-interchange</b></dt> 
<dd>Warn when using <b>-ffrontend-loop-interchange</b> for performing loop interchanges.</dd> 
<dt><b>-Wimplicit-interface</b></dt> 
<dd>Warn if a procedure is called without an explicit interface. Note this only checks that an explicit interface is present. It does not check that the declared interfaces are consistent across program units.</dd> 
<dt><b>-Wimplicit-procedure</b></dt> 
<dd>Warn if a procedure is called that has neither an explicit interface nor has been declared as &quot;EXTERNAL&quot;.</dd> 
<dt><b>-Winteger-division</b></dt> 
<dd>Warn if a constant integer division truncates its result. As an example, 3/5 evaluates to 0.</dd> 
<dt><b>-Wintrinsics-std</b></dt> 
<dd>Warn if <b>gfortran</b> finds a procedure named like an intrinsic not available in the currently selected standard (with <b>-std</b>) and treats it as &quot;EXTERNAL&quot; procedure because of this. <b>-fall-intrinsics</b> can be used to never trigger this behavior and always link to the intrinsic regardless of the selected standard.</dd> 
<dt><b>-Wno-overwrite-recursive</b></dt> 
<dd>Do not warn when <b>-fno-automatic</b> is used with <b>-frecursive</b>. Recursion is broken if the relevant local variables do not have the attribute &quot;AUTOMATIC&quot; explicitly declared. This option can be used to suppress the warning when it is known that recursion is not broken. Useful for build environments that use <b>-Werror</b>.</dd> 
<dt><b>-Wreal-q-constant</b></dt> 
<dd>Produce a warning if a real-literal-constant contains a &quot;q&quot; exponent-letter.</dd> 
<dt><b>-Wsurprising</b></dt> 
<dd>Produce a warning when &quot;suspicious&quot; code constructs are encountered. While technically legal these usually indicate that an error has been made. <p>This currently produces a warning under the following circumstances:</p> </dd>
</dl> <ul> <li>An &quot;INTEGER&quot;-typed &quot;SELECT CASE&quot; construct has a &quot;CASE&quot; that can never be matched as its lower value is greater than its upper value.</li> <li>A &quot;LOGICAL&quot;-typed &quot;SELECT CASE&quot; construct has three &quot;CASE&quot; statements.</li> <li>A &quot;TRANSFER&quot; specifies a source that is shorter than the destination.</li> <li>The type of a function result is declared more than once with the same type. If <b>-pedantic</b> or standard-conforming mode is enabled, this is an error.</li> <li>A &quot;CHARACTER&quot; variable is declared with negative length.</li> <li>With <b>-fopenmp</b>, for fixed-form source code, when an &quot;omx&quot; vendor-extension sentinel is encountered. (The equivalent &quot;ompx&quot;, used in free-form source code, is diagnosed by default.)</li>
</ul> 
<dl> 
<dt><b>-Wtabs</b></dt> 
<dd>By default, tabs are accepted as whitespace, but tabs are not members of the Fortran Character Set. For continuation lines, a tab followed by a digit between 1 and 9 is supported. <b>-Wtabs</b> causes a warning to be issued if a tab is encountered. Note, <b>-Wtabs</b> is active for <b>-pedantic</b>, <b>-std=f95</b>, <b>-std=f2003</b>, <b>-std=f2008</b>, <b>-std=f2018</b>, <b>-std=f2023</b> and <b>-Wall</b>.</dd> 
<dt><b>-Wundefined-do-loop</b></dt> 
<dd>Warn if a &quot;DO&quot; loop with step either 1 or -1 yields an underflow or an overflow during iteration of an induction variable of the loop. This option is implied by <b>-Wall</b>.</dd> 
<dt><b>-Wunderflow</b></dt> 
<dd>Produce a warning when numerical constant expressions that yield an underflow are encountered during compilation. Enabled by default.</dd> 
<dt><b>-Wintrinsic-shadow</b></dt> 
<dd>Warn if a user-defined procedure or module procedure has the same name as an intrinsic; in this case, an explicit interface or &quot;EXTERNAL&quot; or &quot;INTRINSIC&quot; declaration might be needed to get calls later resolved to the desired intrinsic/procedure. This option is implied by <b>-Wall</b>.</dd> 
<dt><b>-Wuse-without-only</b></dt> 
<dd>Warn if a &quot;USE&quot; statement has no &quot;ONLY&quot; qualifier and thus implicitly imports all public entities of the used module.</dd> 
<dt><b>-Wunused-dummy-argument</b></dt> 
<dd>Warn about unused dummy arguments. This option is implied by <b>-Wall</b>.</dd> 
<dt><b>-Wunused-parameter</b></dt> 
<dd>Contrary to <b>gcc</b>'s meaning of <b>-Wunused-parameter</b>, <b>gfortran</b>'s implementation of this option does not warn about unused dummy arguments (see <b>-Wunused-dummy-argument</b>), but about unused &quot;PARAMETER&quot; values. <b>-Wunused-parameter</b> is implied by <b>-Wextra</b> if also <b>-Wunused</b> or <b>-Wall</b> is used.</dd> 
<dt><b>-Walign-commons</b></dt> 
<dd>By default, <b>gfortran</b> warns about any occasion of variables being padded for proper alignment inside a &quot;COMMON&quot; block. This warning can be turned off via <b>-Wno-align-commons</b>. See also <b>-falign-commons</b>.</dd> 
<dt><b>-Wfunction-elimination</b></dt> 
<dd>Warn if any calls to impure functions are eliminated by the optimizations enabled by the <b>-ffrontend-optimize</b> option. This option is implied by <b>-Wextra</b>.</dd> 
<dt><b>-Wrealloc-lhs</b></dt> 
<dd>Warn when the compiler might insert code to for allocation or reallocation of an allocatable array variable of intrinsic type in intrinsic assignments. In hot loops, the Fortran 2003 reallocation feature may reduce the performance. If the array is already allocated with the correct shape, consider using a whole-array array-spec (e.g. &quot;(:,:,:)&quot;) for the variable on the left-hand side to prevent the reallocation check. Note that in some cases the warning is shown, even if the compiler optimizes reallocation checks away. For instance, when the right-hand side contains the same variable multiplied by a scalar. See also <b>-frealloc-lhs</b>.</dd> 
<dt><b>-Wrealloc-lhs-all</b></dt> 
<dd>Warn when the compiler inserts code to for allocation or reallocation of an allocatable variable; this includes scalars and derived types.</dd> 
<dt><b>-Wcompare-reals</b></dt> 
<dd>Warn when comparing real or complex types for equality or inequality. This option is implied by <b>-Wextra</b>.</dd> 
<dt><b>-Wtarget-lifetime</b></dt> 
<dd>Warn if the pointer in a pointer assignment might be longer than the its target. This option is implied by <b>-Wall</b>.</dd> 
<dt><b>-Wzerotrip</b></dt> 
<dd>Warn if a &quot;DO&quot; loop is known to execute zero times at compile time. This option is implied by <b>-Wall</b>.</dd> 
<dt><b>-Wdo-subscript</b></dt> 
<dd>Warn if an array subscript inside a &quot;DO&quot; loop could lead to an out-of-bounds access even if the compiler cannot prove that the statement is actually executed, in cases like  <pre>          real a(3)
          do i=1,4
            if (condition(i)) then
              a(i) = 1.2
            end if
          end do
    </pre> <p>This option is implied by <b>-Wextra</b>.</p> </dd> 
<dt><b>-Werror</b></dt> 
<dd>Turns all warnings into errors.</dd>
</dl>
<p>Some of these have no effect when compiling programs written in Fortran.</p> <h3>Options for debugging your program</h3>
<p>GNU Fortran has various special options that are used for debugging your program.</p>
<dl> 
<dt><b>-fdebug-aux-vars</b></dt> 
<dd>Renames internal variables created by the gfortran front end and makes them accessible to a debugger. The name of the internal variables then start with uppercase letters followed by an underscore. This option is useful for debugging the compiler's code generation together with &quot;-fdump-tree-original&quot; and enabling debugging of the executable program by using &quot;-g&quot; or &quot;-ggdb3&quot;.</dd> 
<dt><b>-ffpe-trap=</b><i>list</i></dt> 
<dd>Specify a list of floating point exception traps to enable. On most systems, if a floating point exception occurs and the trap for that exception is enabled, a &quot;SIGFPE&quot; signal is sent and the program being aborted, producing a core file useful for debugging. <i>list</i> is a (possibly empty) comma-separated list of either <b>none</b> (to clear the set of exceptions to be trapped), or of the following exceptions: <b>invalid</b> (invalid floating point operation, such as SQRT(-1.0)), <b>zero</b> (division by zero), <b>overflow</b> (overflow in a floating point operation), <b>underflow</b> (underflow in a floating point operation), <b>inexact</b> (loss of precision during operation), and <b>denormal</b> (operation performed on a denormal value). The first five exceptions correspond to the five IEEE 754 exceptions, whereas the last one (<b>denormal</b>) is not part of the IEEE 754 standard but is available on some common architectures such as x86. <p>The first three exceptions (<b>invalid</b>, <b>zero</b>, and <b>overflow</b>) often indicate serious errors, and unless the program has provisions for dealing with these exceptions, enabling traps for these three exceptions is probably a good idea.</p> <p>If the option is used more than once in the command line, the lists are joined: '&quot;ffpe-trap=&quot;<i>list1</i> &quot;ffpe-trap=&quot;<i>list2</i>' is equivalent to &quot;ffpe-trap=&quot;<i>list1</i>,<i>list2</i>.</p> <p>Note that once enabled an exception cannot be disabled (no negative form), except by clearing all traps by specifying <b>none</b>.</p> <p>Many, if not most, floating point operations incur loss of precision due to rounding, and hence the &quot;ffpe-trap=inexact&quot; is likely to be uninteresting in practice.</p> <p>By default no exception traps are enabled.</p> </dd> 
<dt><b>-ffpe-summary=</b><i>list</i></dt> 
<dd>Specify a list of floating-point exceptions, whose flag status is printed to &quot;ERROR_UNIT&quot; when invoking &quot;STOP&quot; and &quot;ERROR STOP&quot;. <i>list</i> can be either <b>none</b>, <b>all</b> or a comma-separated list of the following exceptions: <b>invalid</b>, <b>zero</b>, <b>overflow</b>, <b>underflow</b>, <b>inexact</b> and <b>denormal</b>. (See <b>-ffpe-trap</b> for a description of the exceptions.) <p>If the option is used more than once in the command line, only the last one is used.</p> <p>By default, a summary for all exceptions but <b>inexact</b> is shown.</p> </dd> 
<dt><b>-fno-backtrace</b></dt> 
<dd>When a serious runtime error is encountered or a deadly signal is emitted (segmentation fault, illegal instruction, bus error, floating-point exception, and the other POSIX signals that have the action <b>core</b>), the Fortran runtime library tries to output a backtrace of the error. &quot;-fno-backtrace&quot; disables the backtrace generation. This option only has influence for compilation of the Fortran main program.</dd>
</dl> <h3>Options for directory search</h3>
<p>These options affect how GNU Fortran searches for files specified by the &quot;INCLUDE&quot; directive and where it searches for previously compiled modules.</p>
<p>It also affects the search paths used by <b>cpp</b> when used to preprocess Fortran source.</p>
<dl> 
<dt><b>-I</b><i>dir</i></dt> 
<dd>These affect interpretation of the &quot;INCLUDE&quot; directive (as well as of the &quot;#include&quot; directive of the <b>cpp</b> preprocessor). <p>Also note that the general behavior of <b>-I</b> and &quot;INCLUDE&quot; is pretty much the same as of <b>-I</b> with &quot;#include&quot; in the <b>cpp</b> preprocessor, with regard to looking for <i>header.gcc</i> files and other such things.</p> <p>This path is also used to search for <i>.mod</i> files when previously compiled modules are required by a &quot;USE&quot; statement.</p> </dd> 
<dt><b>-J</b><i>dir</i></dt> 
<dd>This option specifies where to put <i>.mod</i> files for compiled modules. It is also added to the list of directories to searched by an &quot;USE&quot; statement. <p>The default is the current directory.</p> </dd> 
<dt><b>-fintrinsic-modules-path</b> <i>dir</i></dt> 
<dd>This option specifies the location of pre-compiled intrinsic modules, if they are not in the default location expected by the compiler.</dd>
</dl> <h3>Influencing the linking step</h3>
<p>These options come into play when the compiler links object files into an executable output file. They are meaningless if the compiler is not doing a link step.</p>
<dl> 
<dt><b>-static-libgfortran</b></dt> 
<dd>On systems that provide <i>libgfortran</i> as a shared and a static library, this option forces the use of the static version. If no shared version of <i>libgfortran</i> was built when the compiler was configured, this option has no effect.</dd> 
<dt><b>-static-libquadmath</b></dt> 
<dd>On systems that provide <i>libquadmath</i> as a shared and a static library, this option forces the use of the static version. If no shared version of <i>libquadmath</i> was built when the compiler was configured, this option has no effect. <p>Please note that the <i>libquadmath</i> runtime library is licensed under the GNU Lesser General Public License (LGPL), and linking it statically introduces requirements when redistributing the resulting binaries.</p> </dd>
</dl> <h3>Influencing runtime behavior</h3>
<p>These options affect the runtime behavior of programs compiled with GNU Fortran.</p>
<dl> 
<dt><b>-fconvert=</b><i>conversion</i></dt> 
<dd>Specify the representation of data for unformatted files. Valid values for conversion on most systems are: <b>native</b>, the default; <b>swap</b>, swap between big- and little-endian; <b>big-endian</b>, use big-endian representation for unformatted files; <b>little-endian</b>, use little-endian representation for unformatted files. <p>On POWER systems that suppport <b>-mabi=ieeelongdouble</b>, there are additional options, which can be combined with others with commas. Those are</p> </dd>
</dl> <dl> 
<dt>@w&lt;<b>-fconvert=r16_ieee</b> Use IEEE 128-bit format for&gt;</dt> 
<dd>REAL(KIND=16).</dd> 
<dt>@w&lt;<b>-fconvert=r16_ibm</b> Use IBM long double format for&gt;</dt> 
<dd>REAL(KIND=16).</dd>
</dl> <p>This option has an effect only when used in the main program. The &quot;CONVERT&quot; specifier and the <b>GFORTRAN_CONVERT_UNIT</b> environment variable override the default specified by <b>-fconvert</b>.</p> <dl> 
<dt><b>-frecord-marker=</b><i>length</i></dt> 
<dd>Specify the length of record markers for unformatted files. Valid values for <i>length</i> are 4 and 8. Default is 4. <i>This is different from previous versions of</i> <b>gfortran</b>, which specified a default record marker length of 8 on most systems. If you want to read or write files compatible with earlier versions of <b>gfortran</b>, use <b>-frecord-marker=8</b>.</dd> 
<dt><b>-fmax-subrecord-length=</b><i>length</i></dt> 
<dd>Specify the maximum length for a subrecord. The maximum permitted value for length is 2147483639, which is also the default. Only really useful for use by the gfortran testsuite.</dd> 
<dt><b>-fsign-zero</b></dt> 
<dd>When enabled, floating point numbers of value zero with the sign bit set are written as negative number in formatted output and treated as negative in the &quot;SIGN&quot; intrinsic. <b>-fno-sign-zero</b> does not print the negative sign of zero values (or values rounded to zero for I/O) and regards zero as positive number in the &quot;SIGN&quot; intrinsic for compatibility with Fortran 77. The default is <b>-fsign-zero</b>.</dd>
</dl> <h3>GNU Fortran Developer Options</h3>
<p>GNU Fortran has various special options that are used for debugging the GNU Fortran compiler.</p>
<dl> 
<dt><b>-fdump-fortran-global</b></dt> 
<dd>Output a list of the global identifiers after translating into middle-end representation. Mostly useful for debugging the GNU Fortran compiler itself. The output generated by this option might change between releases. This option may also generate internal compiler errors for features that have only recently been added.</dd> 
<dt><b>-fdump-fortran-optimized</b></dt> 
<dd>Output the parse tree after front-end optimization. Mostly useful for debugging the GNU Fortran compiler itself. The output generated by this option might change between releases. This option may also generate internal compiler errors for features that have only recently been added.</dd> 
<dt><b>-fdump-fortran-original</b></dt> 
<dd>Output the internal parse tree after translating the source program into internal representation. This option is mostly useful for debugging the GNU Fortran compiler itself. The output generated by this option might change between releases. This option may also generate internal compiler errors for features that have only recently been added.</dd> 
<dt><b>-fdump-parse-tree</b></dt> 
<dd>Output the internal parse tree after translating the source program into internal representation. Mostly useful for debugging the GNU Fortran compiler itself. The output generated by this option might change between releases. This option may also generate internal compiler errors for features that have only recently been added. This option is deprecated; use &quot;-fdump-fortran-original&quot; instead.</dd> 
<dt><b>-save-temps</b></dt> 
<dd>Store the usual &quot;temporary&quot; intermediate files permanently; name them as auxiliary output files, as specified described under GCC <b>-dumpbase</b> and <b>-dumpdir</b>.  <pre>        gfortran -save-temps -c foo.F90
    </pre> <p>preprocesses input file <i>foo.F90</i> to <i>foo.fii</i>, compiles to an intermediate <i>foo.s</i>, and then assembles to the (implied) output file <i>foo.o</i>, whereas:</p>  <pre>        gfortran -save-temps -S foo.F
    </pre> <p>saves the preprocessor output in <i>foo.fi</i>, and then compiles to the (implied) output file <i>foo.s</i>.</p> </dd>
</dl> <h3>Options for code generation conventions</h3>
<p>These machine-independent options control the interface conventions used in code generation.</p>
<p>Most of them have both positive and negative forms; the negative form of <b>-ffoo</b> would be <b>-fno-foo</b>. In the table below, only one of the forms is listed---the one that is not the default. You can figure out the other form by either removing <b>no-</b> or adding it.</p>
<dl> 
<dt><b>-fno-automatic</b></dt> 
<dd>Treat each program unit (except those marked as &quot;RECURSIVE&quot;) as if the &quot;SAVE&quot; statement were specified for every local variable and array referenced in it. Does not affect common blocks. (Some Fortran compilers provide this option under the name <b>-static</b> or <b>-save</b>.) The default, which is <b>-fautomatic</b>, uses the stack for local variables smaller than the value given by <b>-fmax-stack-var-size</b>. Use the option <b>-frecursive</b> to use no static memory. <p>Local variables or arrays having an explicit &quot;SAVE&quot; attribute are silently ignored unless the <b>-pedantic</b> option is added.</p> </dd> 
<dt><b>-ff2c</b></dt> 
<dd>Generate code designed to be compatible with code generated by <b>g77</b> and <b>f2c</b>. <p>The calling conventions used by <b>g77</b> (originally implemented in <b>f2c</b>) require functions that return type default &quot;REAL&quot; to actually return the C type &quot;double&quot;, and functions that return type &quot;COMPLEX&quot; to return the values via an extra argument in the calling sequence that points to where to store the return value. Under the default GNU calling conventions, such functions simply return their results as they would in GNU C---default &quot;REAL&quot; functions return the C type &quot;float&quot;, and &quot;COMPLEX&quot; functions return the GNU C type &quot;complex&quot;. Additionally, this option implies the <b>-fsecond-underscore</b> option, unless <b>-fno-second-underscore</b> is explicitly requested.</p> <p>This does not affect the generation of code that interfaces with the <b>libgfortran</b> library.</p> <p><i>Caution:</i> It is not a good idea to mix Fortran code compiled with <b>-ff2c</b> with code compiled with the default <b>-fno-f2c</b> calling conventions as, calling &quot;COMPLEX&quot; or default &quot;REAL&quot; functions between program parts that were compiled with different calling conventions will break at execution time.</p> <p><i>Caution:</i> This breaks code that passes intrinsic functions of type default &quot;REAL&quot; or &quot;COMPLEX&quot; as actual arguments, as the library implementations use the <b>-fno-f2c</b> calling conventions.</p> </dd> 
<dt><b>-fno-underscoring</b></dt> 
<dd>Do not transform names of entities specified in the Fortran source file by appending underscores to them. <p>With <b>-funderscoring</b> in effect, GNU Fortran appends one underscore to external names. This is done to ensure compatibility with code produced by many UNIX Fortran compilers. Note this does not apply to names declared with C binding, or within a module.</p> <p><i>Caution</i>: The default behavior of GNU Fortran is incompatible with <b>f2c</b> and <b>g77</b>, please use the <b>-ff2c</b> option if you want object files compiled with GNU Fortran to be compatible with object code created with these tools.</p> <p>Use of <b>-fno-underscoring</b> is not recommended unless you are experimenting with issues such as integration of GNU Fortran into existing system environments (vis-à-vis existing libraries, tools, and so on).</p> <p>For example, with <b>-funderscoring</b>, and assuming that j() and max_count() are external functions while &quot;my_var&quot; and &quot;lvar&quot; are local variables, a Fortran statement like</p>  <pre>        I = J() + MAX_COUNT (MY_VAR, LVAR)
    </pre> <p>is implemented as something akin to the C code:</p>  <pre>        i = j_() + max_count_(&amp;my_var, &amp;lvar);
    </pre> <p>With <b>-fno-underscoring</b>, the same statement is implemented as:</p>  <pre>        i = j() + max_count(&amp;my_var, &amp;lvar);
    </pre> <p>Use of <b>-fno-underscoring</b> allows direct specification of user-defined names while debugging and when interfacing GNU Fortran code with other languages.</p> <p>Note that just because the names match does <i>not</i> mean that the interface implemented by GNU Fortran for an external name matches the interface implemented by some other language for that same name. That is, getting code produced by GNU Fortran to link to code produced by some other compiler using this or any other method can be only a small part of the overall solution---getting the code generated by both compilers to agree on issues other than naming can require significant effort, and, unlike naming disagreements, linkers normally cannot detect disagreements in these other areas.</p> <p>Also, note that with <b>-fno-underscoring</b>, the lack of appended underscores introduces the very real possibility that a user-defined external name conflicts with a name in a system library, which could make finding unresolved-reference bugs quite difficult in some cases---they might occur at program run time, and show up only as buggy behavior at run time.</p> <p>Also note that declaring symbols as bind(C) is a more robust way to interface with code written in other languages or compiled with different Fortran compilers than the command-line options documented in this section.</p> </dd> 
<dt><b>-fsecond-underscore</b></dt> 
<dd>By default, GNU Fortran appends an underscore to external names. If this option is used, GNU Fortran appends two underscores to names with underscores and one underscore to names with no underscores. <p>For example, an external name such as &quot;MAX_COUNT&quot; is implemented as a reference to the link-time external symbol &quot;max_count__&quot;, instead of &quot;max_count_&quot;. This is required for compatibility with <b>g77</b> and <b>f2c</b>, and is implied by use of the <b>-ff2c</b> option.</p> <p>This option has no effect if <b>-fno-underscoring</b> is in effect. It is implied by the <b>-ff2c</b> option.</p> </dd> 
<dt><b>-fcoarray=</b><i>&lt;keyword&gt;</i></dt> 

</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Disable coarray support; using coarray declarations and image-control statements produces a compile-time error. (Default)</dd> 
<dt><b>single</b></dt> 
<dd>Single-image mode, i.e. num_images() is always one.</dd> 
<dt><b>lib</b></dt> 
<dd>Library-based coarray parallelization; a suitable GNU Fortran coarray library such as &lt;<b>http://opencoarrays.org</b>&gt; needs to be linked. Alternatively, GCC's &quot;libcaf_single&quot; library can be linked, albeit it only supports a single image.</dd>
</dl> 
<dl> 
<dt><b>-fcheck=</b><i>&lt;keyword&gt;</i></dt> 
<dd>Enable the generation of run-time checks; the argument shall be a comma-delimited list of the following keywords. Prefixing a check with <b>no-</b> disables it if it was activated by a previous specification.</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Enable all run-time test of <b>-fcheck</b>.</dd> 
<dt><b>array-temps</b></dt> 
<dd>Warns at run time when for passing an actual argument a temporary array had to be generated. The information generated by this warning is sometimes useful in optimization, in order to avoid such temporaries. <p>Note: The warning is only printed once per location.</p> </dd> 
<dt><b>bits</b></dt> 
<dd>Enable generation of run-time checks for invalid arguments to the bit manipulation intrinsics.</dd> 
<dt><b>bounds</b></dt> 
<dd>Enable generation of run-time checks for array subscripts and against the declared minimum and maximum values. It also checks array indices for assumed and deferred shape arrays against the actual allocated bounds and ensures that all string lengths are equal for character array constructors without an explicit typespec. <p>Some checks require that <b>-fcheck=bounds</b> is set for the compilation of the main program.</p> <p>Note: In the future this may also include other forms of checking, e.g., checking substring references.</p> </dd> 
<dt><b>do</b></dt> 
<dd>Enable generation of run-time checks for invalid modification of loop iteration variables.</dd> 
<dt><b>mem</b></dt> 
<dd>Enable generation of run-time checks for memory allocation. Note: This option does not affect explicit allocations using the &quot;ALLOCATE&quot; statement, which are always checked.</dd> 
<dt><b>pointer</b></dt> 
<dd>Enable generation of run-time checks for pointers and allocatables.</dd> 
<dt><b>recursion</b></dt> 
<dd>Enable generation of run-time checks for recursively called subroutines and functions that are not marked as recursive. See also <b>-frecursive</b>. Note: This check does not work for OpenMP programs and is disabled if used together with <b>-frecursive</b> and <b>-fopenmp</b>.</dd>
</dl> <p>Example: Assuming you have a file <i>foo.f90</i>, the command</p>

<pre>          gfortran -fcheck=all,no-array-temps foo.f90
</pre>
<p>compiles the file with all checks enabled as specified above except warnings for generated array temporaries.</p> <dl> 
<dt><b>-fbounds-check</b></dt> 
<dd>Deprecated alias for <b>-fcheck=bounds</b>.</dd> 
<dt><b>-ftail-call-workaround</b></dt> 
 
<dt><b>-ftail-call-workaround=</b><i>n</i></dt> 
<dd>Some C interfaces to Fortran codes violate the gfortran ABI by omitting the hidden character length arguments as described in <br/> This can lead to crashes because pushing arguments for tail calls can overflow the stack. <p>To provide a workaround for existing binary packages, this option disables tail call optimization for gfortran procedures with character arguments. With <b>-ftail-call-workaround=2</b> tail call optimization is disabled in all gfortran procedures with character arguments, with <b>-ftail-call-workaround=1</b> or equivalent <b>-ftail-call-workaround</b> only in gfortran procedures with character arguments that call implicitly prototyped procedures.</p> <p>Using this option can lead to problems including crashes due to insufficient stack space.</p> <p>It is <i>very strongly</i> recommended to fix the code in question. The <b>-fc-prototypes-external</b> option can be used to generate prototypes that conform to gfortran's ABI, for inclusion in the source code.</p> <p>Support for this option will likely be withdrawn in a future release of gfortran.</p> <p>The negative form, <b>-fno-tail-call-workaround</b> or equivalent <b>-ftail-call-workaround=0</b>, can be used to disable this option.</p> <p>Default is currently <b>-ftail-call-workaround</b>, this will change in future releases.</p> </dd> 
<dt><b>-fcheck-array-temporaries</b></dt> 
<dd>Deprecated alias for <b>-fcheck=array-temps</b>.</dd> 
<dt><b>-fmax-array-constructor=</b><i>n</i></dt> 
<dd>This option can be used to increase the upper limit permitted in array constructors. The code below requires this option to expand the array at compile time.  <pre>        program test
        implicit none
        integer j
        integer, parameter :: n = 100000
        integer, parameter :: i(n) = (/ (2*j, j = 1, n) /)
        print '(10(I0,1X))', i
        end program test
    </pre> <p><i>Caution: This option can lead to long compile times and excessively</i> <i>large object files.</i></p> <p>The default value for <i>n</i> is 65535.</p> </dd> 
<dt><b>-fmax-stack-var-size=</b><i>n</i></dt> 
<dd>This option specifies the size in bytes of the largest array that is put on the stack; if the size is exceeded static memory is used (except in procedures marked as &quot;RECURSIVE&quot;). Use the option <b>-frecursive</b> to allow for recursive procedures that do not have a &quot;RECURSIVE&quot; attribute or for parallel programs. Use <b>-fno-automatic</b> to never use the stack. <p>This option currently only affects local arrays declared with constant bounds, and may not apply to all character variables. Future versions of GNU Fortran may improve this behavior.</p> <p>The default value for <i>n</i> is 65536.</p> </dd> 
<dt><b>-fstack-arrays</b></dt> 
<dd>Adding this option makes the Fortran compiler put all arrays of unknown size and array temporaries onto stack memory. If your program uses very large local arrays it is possible that you have to extend your runtime limits for stack memory on some operating systems. This flag is enabled by default at optimization level <b>-Ofast</b> unless <b>-fmax-stack-var-size</b> is specified.</dd> 
<dt><b>-fpack-derived</b></dt> 
<dd>This option tells GNU Fortran to pack derived type members as closely as possible. Code compiled with this option is likely to be incompatible with code compiled without this option, and may execute slower.</dd> 
<dt><b>-frepack-arrays</b></dt> 
<dd>In some circumstances GNU Fortran may pass assumed shape array sections via a descriptor describing a noncontiguous area of memory. This option adds code to the function prologue to repack the data into a contiguous block at runtime. <p>This should result in faster accesses to the array. However it can introduce significant overhead to the function call, especially when the passed data is noncontiguous.</p> </dd> 
<dt><b>-fshort-enums</b></dt> 
<dd>This option is provided for interoperability with C code that was compiled with the <b>-fshort-enums</b> option. It makes GNU Fortran choose the smallest &quot;INTEGER&quot; kind a given enumerator set fits in, and give all its enumerators this kind.</dd> 
<dt><b>-finline-arg-packing</b></dt> 
<dd>When passing an assumed-shape argument of a procedure as actual argument to an assumed-size or explicit size or as argument to a procedure that does not have an explicit interface, the argument may have to be packed; that is, put into contiguous memory. An example is the call to &quot;foo&quot; in  <pre>          subroutine foo(a)
             real, dimension(*) :: a
          end subroutine foo
          subroutine bar(b)
             real, dimension(:) :: b
             call foo(b)
          end subroutine bar
    </pre> <p>When <b>-finline-arg-packing</b> is in effect, this packing is performed by inline code. This allows for more optimization while increasing code size.</p> <p><b>-finline-arg-packing</b> is implied by any of the <b>-O</b> options except when optimizing for size via <b>-Os</b>. If the code contains a very large number of argument that have to be packed, code size and also compilation time may become excessive. If that is the case, it may be better to disable this option. Instances of packing can be found by using <b>-Warray-temporaries</b>.</p> </dd> 
<dt><b>-fexternal-blas</b></dt> 
<dd>This option makes <b>gfortran</b> generate calls to BLAS functions for some matrix operations like &quot;MATMUL&quot;, instead of using our own algorithms, if the size of the matrices involved is larger than a given limit (see <b>-fblas-matmul-limit</b>). This may be profitable if an optimized vendor BLAS library is available. The BLAS library has to be specified at link time.</dd> 
<dt><b>-fblas-matmul-limit=</b><i>n</i></dt> 
<dd>Only significant when <b>-fexternal-blas</b> is in effect. Matrix multiplication of matrices with size larger than (or equal to) <i>n</i> is performed by calls to BLAS functions, while others are handled by <b>gfortran</b> internal algorithms. If the matrices involved are not square, the size comparison is performed using the geometric mean of the dimensions of the argument and result matrices. <p>The default value for <i>n</i> is 30.</p> </dd> 
<dt><b>-finline-intrinsics</b></dt> 
 
<dt><b>-finline-intrinsics=</b><i>intr1</i><b>,</b><i>intr2</i><b>,...</b></dt> 
<dd>Prefer generating inline code over calls to libgfortran functions to implement intrinsics. <p>Usage of intrinsics can be implemented either by generating a call to the libgfortran library function or by directly generating inline code. For most intrinsics, only a single variant is available, and there is no choice of implementation. However, some intrinsics can use a library function or inline code, where inline code typically offers opportunities for additional optimization over a library function. With &quot;-finline-intrinsics=...&quot; or &quot;-fno-inline-intrinsics=...&quot;, the choice applies only to the intrinsics present in the comma-separated list provided as argument.</p> <p>For each intrinsic, if no choice of implementation was made through either of the flag variants, a default behavior is chosen depending on optimization: library calls are generated when not optimizing or when optimizing for size; otherwise inline code is preferred.</p> <p>The set of intrinsics allowed as argument to &quot;-finline-intrinsics=&quot; is currently limited to &quot;MAXLOC&quot; and &quot;MINLOC&quot;. The effect of the flag is moreover limited to calls of those intrinsics without &quot;DIM&quot; argument and with &quot;ARRAY&quot; of a non-&quot;CHARACTER&quot; type. The case of rank-1 argument and &quot;DIM&quot; argument present, i.e. &quot;MAXLOC(A(:),DIM=1)&quot; or &quot;MINLOC(A(:),DIM=1)&quot; is inlined unconditionally for numeric rank-1 array argument &quot;A&quot;.</p> </dd> 
<dt><b>-finline-matmul-limit=</b><i>n</i></dt> 
<dd>When front-end optimization is active, some calls to the &quot;MATMUL&quot; intrinsic function are inlined. This may result in code size increase if the size of the matrix cannot be determined at compile time, as code for both cases is generated. Setting &quot;-finline-matmul-limit=0&quot; disables inlining in all cases. Setting this option with a value of <i>n</i> produces inline code for matrices with size up to <i>n</i>. If the matrices involved are not square, the size comparison is performed using the geometric mean of the dimensions of the argument and result matrices. <p>The default value for <i>n</i> is 30. The &quot;-fblas-matmul-limit&quot; can be used to change this value.</p> </dd> 
<dt><b>-frecursive</b></dt> 
<dd>Allow indirect recursion by forcing all local arrays to be allocated on the stack. This flag cannot be used together with <b>-fmax-stack-var-size=</b> or <b>-fno-automatic</b>.</dd> 
<dt><b>-finit-local-zero</b></dt> 
 
<dt><b>-finit-derived</b></dt> 
 
<dt><b>-finit-integer=</b><i>n</i></dt> 
 
<dt><b>-finit-real=&lt;zero|inf|-inf|nan|snan&gt;</b></dt> 
 
<dt><b>-finit-logical=&lt;true|false&gt;</b></dt> 
 
<dt><b>-finit-character=</b><i>n</i></dt> 
<dd>The <b>-finit-local-zero</b> option instructs the compiler to initialize local &quot;INTEGER&quot;, &quot;REAL&quot;, and &quot;COMPLEX&quot; variables to zero, &quot;LOGICAL&quot; variables to false, and &quot;CHARACTER&quot; variables to a string of null bytes. Finer-grained initialization options are provided by the <b>-finit-integer=</b><i>n</i>, <b>-finit-real=&lt;zero|inf|-inf|nan|snan&gt;</b> (which also initializes the real and imaginary parts of local &quot;COMPLEX&quot; variables), <b>-finit-logical=&lt;true|false&gt;</b>, and <b>-finit-character=</b><i>n</i> (where <i>n</i> is an ASCII character value) options. <p>With <b>-finit-derived</b>, components of derived type variables are initialized according to these flags. Components whose type is not covered by an explicit <b>-finit-*</b> flag are treated as described above with <b>-finit-local-zero</b>.</p> <p>These options do not initialize</p> </dd>
</dl> <ul> <li>objects with the &quot;POINTER&quot; attribute</li> <li>allocatable arrays</li> <li>variables that appear in an &quot;EQUIVALENCE&quot; statement.</li>
</ul> <p>(These limitations may be removed in future releases).</p>
<p>Note that the <b>-finit-real=nan</b> option initializes &quot;REAL&quot; and &quot;COMPLEX&quot; variables with a quiet NaN. For a signalling NaN use <b>-finit-real=snan</b>; note, however, that compile-time optimizations may convert them into quiet NaN and that trapping needs to be enabled (e.g. via <b>-ffpe-trap</b>).</p>
<p>The <b>-finit-integer</b> option parses the value into an integer of type INTEGER(kind=C_LONG) on the host. Said value is then assigned to the integer variables in the Fortran code, which might result in wraparound if the value is too large for the kind.</p>
<p>Finally, note that enabling any of the <b>-finit-*</b> options silences warnings that would have been emitted by <b>-Wuninitialized</b> for the affected local variables.</p> <dl> 
<dt><b>-falign-commons</b></dt> 
<dd>By default, <b>gfortran</b> enforces proper alignment of all variables in a &quot;COMMON&quot; block by padding them as needed. On certain platforms this is mandatory, on others it increases performance. If a &quot;COMMON&quot; block is not declared with consistent data types everywhere, this padding can cause trouble, and <b>-fno-align-commons</b> can be used to disable automatic alignment. The same form of this option should be used for all files that share a &quot;COMMON&quot; block. To avoid potential alignment issues in &quot;COMMON&quot; blocks, it is recommended to order objects from largest to smallest.</dd> 
<dt><b>-fno-protect-parens</b></dt> 
<dd>By default the parentheses in expression are honored for all optimization levels such that the compiler does not do any reassociation. Using <b>-fno-protect-parens</b> allows the compiler to reorder &quot;REAL&quot; and &quot;COMPLEX&quot; expressions to produce faster code. Note that for the reassociation optimization <b>-fno-signed-zeros</b> and <b>-fno-trapping-math</b> need to be in effect. The parentheses protection is enabled by default, unless <b>-Ofast</b> is given.</dd> 
<dt><b>-frealloc-lhs</b></dt> 
<dd>An allocatable left-hand side of an intrinsic assignment is automatically (re)allocated if it is either unallocated or has a different shape. The option is enabled by default except when <b>-std=f95</b> is given. See also <b>-Wrealloc-lhs</b>.</dd> 
<dt><b>-faggressive-function-elimination</b></dt> 
<dd>Functions with identical argument lists are eliminated within statements, regardless of whether these functions are marked &quot;PURE&quot; or not. For example, in  <pre>          a = f(b,c) + f(b,c)
    </pre> <p>there is only a single call to &quot;f&quot;. This option only works if <b>-ffrontend-optimize</b> is in effect.</p> </dd> 
<dt><b>-ffrontend-optimize</b></dt> 
<dd>This option performs front-end optimization, based on manipulating parts of the Fortran parse tree. Enabled by default by any <b>-O</b> option except <b>-O0</b> and <b>-Og</b>. Optimizations enabled by this option include:</dd>
</dl> <dl> 
<dt>*&lt;inlining calls to &quot;MATMUL&quot;,&gt;</dt> 
 
<dt>*&lt;elimination of identical function calls within expressions,&gt;</dt> 
 
<dt>*&lt;removing unnecessary calls to &quot;TRIM&quot; in comparisons and assignments,&gt;</dt> 
 
<dt>*&lt;replacing TRIM(a) with &quot;a(1:LEN_TRIM(a))&quot; and&gt;</dt> 
 
<dt>*&lt;short-circuiting of logical operators (&quot;.AND.&quot; and &quot;.OR.&quot;).&gt;</dt> 

</dl> <p>It can be deselected by specifying <b>-fno-frontend-optimize</b>.</p> <dl> 
<dt><b>-ffrontend-loop-interchange</b></dt> 
<dd>Attempt to interchange loops in the Fortran front end where profitable. Enabled by default by any <b>-O</b> option. At the moment, this option only affects &quot;FORALL&quot; and &quot;DO CONCURRENT&quot; statements with several forall triplets.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The <b>gfortran</b> compiler currently does not make use of any environment variables to control its operation above and beyond those that affect the operation of <b>gcc</b>.</p> <h2>BUGS</h2>
<p>For instructions on reporting bugs, see &lt;<b>file:///usr/share/doc/gcc-15/README.Bugs</b>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gpl/">gpl</a></b>(7), <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7), <b><a href="/docs/linux/man/7-fsf-funding/">fsf-funding</a></b>(7), <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1), <b><a href="/docs/linux/man/1-gcov/">gcov</a></b>(1), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-as/">as</a></b>(1), <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b>dbx</b>(1) and the Info entries for <i>gcc</i>, <i>cpp</i>, <i>gfortran</i>, <i>as</i>, <i>ld</i>, <i>binutils</i> and <i>gdb</i>.</p> <h2>AUTHOR</h2>
<p>See the Info entry for <b>gfortran</b> for contributors to GCC and GNU Fortran.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;Funding Free Software&quot;, the Front-Cover Texts being (a) (see below), and with the Back-Cover Texts being (b) (see below). A copy of the license is included in the <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7) man page.</p>
<p>(a) The FSF's Front-Cover Text is:</p>

<pre>     A GNU Manual
</pre>
<p>(b) The FSF's Back-Cover Text is:</p>

<pre>     You have freedom to copy and modify this GNU Manual, like GNU
     software.  Copies published by the Free Software Foundation raise
     funds for GNU development.
</pre>
