---

title: "sparse(1)"
name: "sparse"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sparse/"
description: "sparse – Semantic Parser for C"
---

<p>sparse – Semantic Parser for C</p> <h2>SYNOPSIS</h2>
<pre><code>sparse [WARNING OPTIONS]... file.c</code></pre><h2>DESCRIPTION</h2>
<p>Sparse parses C source and looks for errors, producing warnings on standard error.</p>
<p>Sparse accepts options controlling the set of warnings to generate. To turn on warnings Sparse does not issue by default, use the corresponding warning option <b>-Wsomething</b>. Sparse issues some warnings by default; to turn off those warnings, pass the negation of the associated warning option, <b>-Wno-something</b>.</p> <h2>WARNING OPTIONS</h2>
<dl> 
<dt><b>-fmax-errors=COUNT</b></dt> 
<dd>Set the maximum number of displayed errors to COUNT, which should be a numerical value or 'unlimited'. The default limit is 100.</dd> 
<dt><b>-fmax-warnings=COUNT</b></dt> 
<dd>Set the maximum number of displayed warnings to COUNT, which should be a numerical value or 'unlimited'. The default limit is 100.</dd> 
<dt><b>-Wsparse-all</b></dt> 
<dd>Turn on all sparse warnings, except for those explicitly disabled via <b>-Wno-something</b>.</dd> 
<dt><b>-Wsparse-error</b></dt> 
<dd>Turn all sparse warnings into errors.</dd> 
<dt><b>-Waddress-space</b></dt> 
<dd>Warn about code which mixes pointers to different address spaces. <p>Sparse allows an extended attribute <b>__attribute__((address_space(</b><i>id</i><b>)))</b> on pointers, which designates a pointer target in address space <i>id</i> (an identifier or a constant integer). With <b>-Waddress-space</b>, Sparse treats pointers with identical target types but different address spaces as distinct types and will warn accordingly.</p> <p>Sparse will also warn on casts which remove the address space (casts to an integer type or to a plain pointer type). An exception to this is when the destination type is <b>uintptr_t</b> (or <b>unsigned long</b>) since such casts are often used to &quot;get a pointer value representation in an integer type&quot; and such values are independent of the address space.</p> <p>To override these warnings, use a type that includes <b>__attribute__((force))</b>.</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-address-space</b>.</p> </dd> 
<dt><b>-Wbitwise</b></dt> 
<dd>Warn about unsupported operations or type mismatches with restricted integer types. <p>Sparse supports an extended attribute, <b>__attribute__((bitwise))</b>, which creates a new restricted integer type from a base integer type, distinct from the base integer type and from any other restricted integer type not declared in the same declaration or <b>typedef</b>. For example, this allows programs to create <b>typedef</b>s for integer types with specific endianness. With <b>-Wbitwise</b>, Sparse will warn on any use of a restricted type in arithmetic operations other than bitwise operations, and on any conversion of one restricted type into another, except via a cast that includes <b>__attribute__((force))</b>.</p> <p>__bitwise ends up being a &quot;stronger integer separation&quot;, one that doesn't allow you to mix with non-bitwise integers, so now it's much harder to lose the type by mistake.</p> <p>__bitwise is for *unique types* that cannot be mixed with other types, and that you'd never want to just use as a random integer (the integer 0 is special, though, and gets silently accepted iirc - it's kind of like &quot;NULL&quot; for pointers). So &quot;gfp_t&quot; or the &quot;safe endianness&quot; types would be __bitwise: you can only operate on them by doing specific operations that know about *that* particular type.</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-bitwise</b>.</p> </dd> 
<dt><b>-Wbitwise-pointer</b></dt> 
<dd>Same as <b>-Wbitwise</b> but for casts to or from pointers to bitwise types. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wcast-from-as</b></dt> 
<dd>Warn about casts which remove an address space from a pointer type. <p>This is similar to <b>-Waddress-space</b> but will also warn on casts to <b>unsigned long</b>.</p> <p>Sparse does not issues these warnings by default.</p> </dd> 
<dt><b>-Wcast-to-as</b></dt> 
<dd>Warn about casts which add an address space to a pointer type. <p>A cast that includes <b>__attribute__((force))</b> will suppress this warning. No warning is generated if the original type is <b>uintptr_t</b> (or <b>unsigned long</b>).</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wcast-truncate</b></dt> 
<dd>Warn about casts that truncate constant values. <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-cast-truncate</b>.</p> </dd> 
<dt><b>-Wconstant-suffix</b></dt> 
<dd>Warn if an integer constant is larger than the maximum representable value of the type indicated by its type suffix (if any). For example, on a system where ints are 32-bit and longs 64-bit, the constant <b>0x100000000U</b> is larger than can be represented by an <b>unsigned int</b> but fits in an <b>unsigned long</b>. So its type is <b>unsigned long</b> but this is not indicated by its suffix. In this case, the warning could be suppressed by using the suffix <b>UL</b>: <b>0x100000000UL</b>. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wconstexpr-not-const</b></dt> 
<dd>Warn if a non-constant expression is encountered when really expecting a constant expression instead. Currently, this warns when initializing an object of static storage duration with an initializer which is not a constant expression. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wcontext</b></dt> 
<dd>Warn about potential errors in synchronization or other delimited contexts. <p>Sparse supports several means of designating functions or statements that delimit contexts, such as synchronization. Functions with the extended attribute <b>__attribute__((context(</b><i>expression</i><b>,</b><i>in_context</i><b>,</b><i>out_context</i><b>))</b> require the context <i>expression</i> (for instance, a lock) to have the value <i>in_context</i> (a constant nonnegative integer) when called, and return with the value <i>out_context</i> (a constant nonnegative integer). For APIs defined via macros, use the statement form <b>__context__(</b><i>expression</i><b>,</b><i>in_value</i><b>,</b><i>out_value</i><b>)</b> in the body of the macro.</p> <p>With <b>-Wcontext</b> Sparse will warn when it sees a function change the context without indicating this with a <b>context</b> attribute, either by decreasing a context below zero (such as by releasing a lock without acquiring it), or returning with a changed context (such as by acquiring a lock without releasing it). Sparse will also warn about blocks of code which may potentially execute with different contexts.</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-context</b>.</p> </dd> 
<dt><b>-Wdecl</b></dt> 
<dd>Warn about any non-<b>static</b> variable or function definition that has no previous declaration. <p>Private symbols (functions and variables) internal to a given source file should use <b>static</b>, to allow additional compiler optimizations, allow detection of unused symbols, and prevent other code from relying on these internal symbols. Public symbols used by other source files will need declarations visible to those other source files, such as in a header file. All declarations should fall into one of these two categories. Thus, with <b>-Wdecl</b>, Sparse warns about any symbol definition with neither <b>static</b> nor a declaration. To fix this warning, declare private symbols <b>static</b>, and ensure that the files defining public symbols have the symbol declarations available first (such as by including the appropriate header file).</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-decl</b>.</p> </dd> 
<dt><b>-Wdeclaration-after-statement</b></dt> 
<dd>Warn about declarations that are not at the start of a block. <p>These declarations are permitted in C99 but not in C89.</p> <p>Sparse issues these warnings by default only when the C dialect is C89 (i.e. -ansi or -std=c89). To turn them off, use <b>-Wno-declaration-after-statement</b>.</p> </dd> 
<dt><b>-Wdefault-bitfield-sign</b></dt> 
<dd>Warn about any bitfield with no explicit signedness. <p>Bitfields have no standard-specified default signedness. (C99 6.7.2) A bitfield without an explicit <b>signed</b> or <b>unsigned</b> creates a portability problem for software that relies on the available range of values. To fix this, specify the bitfield type as <b>signed</b> or <b>unsigned</b> explicitly.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wdesignated-init</b></dt> 
<dd>Warn about positional initialization of structs marked as requiring designated initializers. <p>Sparse allows an attribute <b>__attribute__((designated_init))</b> which marks a struct as requiring designated initializers. Sparse will warn about positional initialization of a struct variable or struct literal of a type that has this attribute.</p> <p>Requiring designated initializers for a particular struct type will insulate code using that struct type from changes to the layout of the type, avoiding the need to change initializers for that type unless they initialize a removed or incompatibly changed field.</p> <p>Common examples of this type of struct include collections of function pointers for the implementations of a class of related operations, for which the default NULL for an unmentioned field in a designated initializer will correctly indicate the absence of that operation.</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-designated-init</b>.</p> </dd> 
<dt><b>-Wdo-while</b></dt> 
<dd>Warn about do-while loops that do not delimit the loop body with braces. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wenum-mismatch</b></dt> 
<dd>Warn about the use of an expression of an incorrect <b>enum</b> type when initializing another <b>enum</b> type, assigning to another <b>enum</b> type, or passing an argument to a function which expects another <b>enum</b> type. <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-enum-mismatch</b>.</p> </dd> 
<dt><b>-Wexternal-function-has-definition</b></dt> 
<dd>Warn about function definitions that are declared with external linkage. <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-external-function-has-definition</b>.</p> </dd> 
<dt><b>-Wflexible-array-array</b></dt> 
<dd>Warn about arrays of structures containing a flexible array. <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-flexible-array-array</b>.</p> </dd> 
<dt><b>-Wflexible-array-nested</b></dt> 
<dd>Warn about structures containing a flexible array being contained into another structure, union or array. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wflexible-array-sizeof</b></dt> 
<dd>Warn about using the sizeof operator on a structure containing a flexible array, possibly recursively. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wflexible-array-union</b></dt> 
<dd>Enable the warnings regarding flexible arrays and unions. To have any effect, at least one of <b>-Wflexible-array-array</b>, <b>-Wflexible-array-nested</b> or <b>-Wflexible-array-sizeof</b> must also be enabled. <p>Sparse does issue these warnings by default.</p> </dd> 
<dt><b>-Winit-cstring</b></dt> 
<dd>Warn about initialization of a char array with a too long constant C string. <p>If the size of the char array and the length of the string are the same, there is no space for the last nul char of the string in the array:</p>  <pre>char s[3] = &quot;abc&quot;;</pre> <p>If the array is used as a byte array, not as C string, this warning is just noise. However, if the array is passed to functions dealing with C string like printf(%s) and strcmp, it may cause a trouble.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wmemcpy-max-count</b></dt> 
<dd>Warn about call of <b>memcpy()</b>, <b>memset()</b>, <b>copy_from_user()</b>, or <b>copy_to_user()</b> with a large compile-time byte count. <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-memcpy-max-count</b>.</p> <p>The limit can be changed with <b>-fmemcpy-max-count=COUNT</b>, the default being <b>100000</b>.</p> </dd> 
<dt><b>-Wnewline-eof</b></dt> 
<dd>Warn if the input file doesn't end with a newline. <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-newline-eof</b>.</p> </dd> 
<dt><b>-Wnon-pointer-null</b></dt> 
<dd>Warn about the use of 0 as a NULL pointer. <p>0 has integer type. NULL has pointer type.</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-non-pointer-null</b>.</p> </dd> 
<dt><b>-Wold-initializer</b></dt> 
<dd>Warn about the use of the pre-C99 GCC syntax for designated initializers. <p>C99 provides a standard syntax for designated fields in <b>struct</b> or <b>union</b> initializers:</p>  <pre>struct structname var = { .field = value };</pre> <p>GCC also has an old, non-standard syntax for designated initializers which predates C99:</p>  <pre>struct structname var = { field: value };</pre> <p>Sparse will warn about the use of GCC's non-standard syntax for designated initializers. To fix this warning, convert designated initializers to use the standard C99 syntax.</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-old-initializer</b>.</p> </dd> 
<dt><b>-Wone-bit-signed-bitfield</b></dt> 
<dd>Warn about any one-bit <b>signed</b> bitfields. <p>A one-bit <b>signed</b> bitfield can only have the values 0 and -1, or with some compilers only 0; this results in unexpected behavior for programs which expected the ability to store 0 and 1.</p> <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-one-bit-signed-bitfield</b>.</p> </dd> 
<dt><b>-Wparen-string</b></dt> 
<dd>Warn about the use of a parenthesized string to initialize an array. <p>Standard C syntax does not permit a parenthesized string as an array initializer. GCC allows this syntax as an extension. With <b>-Wparen-string</b>, Sparse will warn about this syntax.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wpast-deep-designator</b></dt> 
<dd>Warn when, in a initializer-list, a initializer with a deep (nested) designator is followed by a non-designated one. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wpointer-arith</b></dt> 
<dd>Warn about anything that depends on the <b>sizeof</b> a void or function type. <p>C99 does not allow the <b>sizeof</b> operator to be applied to function types or to incomplete types such as void. GCC allows <b>sizeof</b> to be applied to these types as an extension and assigns these types a size of <i>1</i>. With <b>-pointer-arith</b>, Sparse will warn about pointer arithmetic on void or function pointers, as well as expressions which directly apply the <b>sizeof</b> operator to void or function types.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wptr-subtraction-blows</b></dt> 
<dd>Warn when subtracting two pointers to a type with a non-power-of-two size. <p>Subtracting two pointers to a given type gives a difference in terms of the number of items of that type. To generate this value, compilers will usually need to divide the difference by the size of the type, an potentially expensive operation for sizes other than powers of two.</p> <p>Code written using pointer subtraction can often use another approach instead, such as array indexing with an explicit array index variable, which may allow compilers to generate more efficient code.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wreturn-void</b></dt> 
<dd>Warn if a function with return type void returns a void expression. <p>C99 permits this, and in some cases this allows for more generic code in macros that use typeof or take a type as a macro argument. However, some programs consider this poor style, and those programs can use <b>-Wreturn-void</b> to get warnings about it.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wshadow</b></dt> 
<dd>Warn when declaring a symbol which shadows a declaration with the same name in an outer scope. <p>Such declarations can lead to error-prone code.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wshift-count-negative</b></dt> 
<dd>Warn if a shift count is negative. <p>Sparse issues these warnings by default.</p> </dd> 
<dt><b>-Wshift-count-overflow</b></dt> 
<dd>Warn if a shift count is bigger than the operand's width. <p>Sparse issues these warnings by default.</p> </dd> 
<dt><b>-Wsizeof-bool</b></dt> 
<dd>Warn when checking the sizeof a _Bool. <p>C99 does not specify the size of a _Bool. GCC, by default, uses <i>1</i>.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wtransparent-union</b></dt> 
<dd>Warn about any declaration using the GCC extension <b>__attribute__((transparent_union))</b>. <p>Sparse issues these warnings by default. To turn them off, use <b>-Wno-transparent-union</b>.</p> </dd> 
<dt><b>-Wtypesign</b></dt> 
<dd>Warn when converting a pointer to an integer type into a pointer to an integer type with different signedness. <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wundef</b></dt> 
<dd>Warn about preprocessor conditionals that use the value of an undefined preprocessor symbol. <p>Standard C (C99 6.10.1) permits using the value of an undefined preprocessor symbol in preprocessor conditionals, and specifies it has a value of 0. However, this behavior can lead to subtle errors.</p> <p>Sparse does not issue these warnings by default.</p> </dd> 
<dt><b>-Wuniversal-initializer</b></dt> 
<dd>Do not suppress warnings caused by using '{ 0 }' instead of '{ }' on aggregate types, ignoring its special status as universal initializer. The concerned warnings are, for example, those triggered by <b>-Wdesignated-init</b> or <b>-Wnon-pointer-null</b>. <p>Sparse does not issue these warnings by default, processing '{ 0 }' the same as '{ }'.</p> </dd> 
<dt><b>-Wunion-cast</b></dt> 
<dd>Warn on casts to union types. <p>Sparse does not issues these warnings by default.</p> </dd>
</dl> <h2>MISC OPTIONS</h2>
<dl> 
<dt><b>--arch=<i>ARCH</i></b></dt> 
<dd>Specify the target architecture. For architectures having both a 32-bit and a 64-bit variant (mips, powerpc, riscv and sparc) the architecture name can be suffixed with <i>32</i> or <i>64</i>. <p>The default architecture and size is the one of the machine used to build Sparse.</p> </dd> 
<dt><b>-gcc-base-dir <i>dir</i></b></dt> 
<dd>Look for compiler-provided system headers in <i>dir</i>/include/ and <i>dir</i>/include-fixed/.</dd> 
<dt><b>-multiarch-dir <i>dir</i></b></dt> 
<dd>Look for system headers in the multiarch subdirectory <i>dir</i>. The <i>dir</i> name would normally take the form of the target's normalized GNU triplet. (e.g. i386-linux-gnu).</dd> 
<dt><b>--os=<i>OS</i></b></dt> 
<dd>Specify the target Operating System. This only makes a few differences with the predefined types. The accepted values are: linux, unix, freebsd, netbsd, opensd, sunos, darwin and cygwin. <p>The default OS is the one of the machine used to build Sparse if it can be detected, otherwise some generic settings are used.</p> </dd>
</dl> <h2>DEBUG OPTIONS</h2>
<dl> 
<dt><b>-fmem-report</b></dt> 
<dd>Report some statistics about memory allocation used by the tool.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-fdiagnostic-prefix[=PREFIX]</b></dt> 
<dd>Prefix all diagnostics by the given PREFIX, followed by &quot;: &quot;. If no one is given &quot;sparse&quot; is used. The default is to not use a prefix at all.</dd> 
<dt><b>-fmemcpy-max-count=COUNT</b></dt> 
<dd>Set the limit for the warnings given by <b>-Wmemcpy-max-count</b>. A COUNT of 'unlimited' or '0' will effectively disable the warning. The default limit is 100000.</dd> 
<dt><b>-ftabstop=WIDTH</b></dt> 
<dd>Set the distance between tab stops. This helps sparse report correct column numbers in warnings or errors. If the value is less than 1 or greater than 100, the option is ignored. The default is 8.</dd> 
<dt><b>-f[no-]unsigned-bitfields, -f[no-]signed-bitfields</b></dt> 
<dd>Determine the signedness of bitfields declared without an explicit sign ('signed' or 'unsigned'). By default such bitfields are signed, like others plain integers.</dd> 
<dt><b>-f[no-]unsigned-char, -f[no-]signed-char</b></dt> 
<dd>Let plain 'char' be unsigned or signed. By default chars are signed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cgcc/">cgcc</a></b>(1)</p> <h2>HOMEPAGE</h2>
<p>https://sparse.docs.kernel.org</p> <h2>MAILING LIST</h2>
<p>linux-sparse@vger.kernel.org</p> <h2>CONTRIBUTING AND REPORTING BUGS</h2>
<p>Submission of patches and reporting of bugs, as well as discussions related to Sparse, should be done via the mailing list (linux-sparse@vger.kernel.org) where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
<p>Bugs can also be reported and tracked via the Linux kernel's bugzilla: http://bugzilla.kernel.org/enter_bug.cgi?component=Sparse&amp;product=Tools .</p> <h2>DOCUMENTATION</h2>
<p>More documentation about Sparse can be found at https://sparse.docs.kernel.org</p> <h2>AUTHORS</h2>
<p>Sparse was started by Linus Torvalds. The complete list of contributors can be find at https://www.openhub.net/p/sparse/contributors .</p>
<p>Luc Van Oostenryck is Sparse's current maintainer.</p>
