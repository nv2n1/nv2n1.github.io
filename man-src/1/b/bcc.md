---

title: "bcc(1)"
name: "bcc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bcc/"
description: "bcc – Bruce's C compiler"
---

<p>bcc – Bruce's C compiler</p> <h2>SYNOPSIS</h2>
<pre><code>bcc [-03EGNOPSVcegvwxW] [-Aas_option] [-Bexecutable_prefix] [-Ddefine] [-Uundef] [-Mc_mode] [-o outfile] [-ansi] [-Ccc1_option] [-Pcpp_option] [-Iinclude_dir] [-Lld_option] [-Ttmpdir] [-Qc386_option] [-ttext_segno] [ld_options] [infiles]</code></pre><h2>DESCRIPTION</h2>
<p><b>Bcc</b> is a simple C compiler that produces 8086 assembler, in addition compiler compile time options allow 80386 or 6809 versions. The compiler understands traditional K&amp;R C with just the restriction that bit fields are mapped to one of the other integer types.</p>
<p>The default operation is to produce an 8086 executable called <b>a.out</b> from the source file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-ansi</b></dt> 
<dd>Pass the C source through <b>unprotoize</b> after preprocessing and before code generation. This will allow <i>some</i> ansi C to be compiled but it is definitely <b>NOT</b> a true ansi-C compiler.</dd> 
<dt><b>-0</b></dt> 
<dd>8086 target (works on 80386 host, but not 6809)</dd> 
<dt><b>-3</b></dt> 
<dd>80386 target (may work on 8086 host, but not 6809)</dd> 
<dt><b>-A</b></dt> 
<dd>pass remainder of option to assembler (e.g. -A-l -Alistfile for a listing)</dd> 
<dt><b>-B</b></dt> 
<dd>prefix for executable search path (as usual; the search order is all paths specified using <b>-B</b>, in order, then the path given in the environment variable <b>BCC_EXEC_PREFIX</b> if that is set, then the compiled-in defaults (something like /usr/lib/bcc/ followed by /usr/bin/)</dd> 
<dt><b>-C</b></dt> 
<dd>pass remainder of option to bcc-cc1, see code generation options.</dd> 
<dt><b>-D</b></dt> 
<dd>preprocessor define</dd> 
<dt><b>-E</b></dt> 
<dd>produce preprocessor output to standard out.</dd> 
<dt><b>-G</b></dt> 
<dd>produce GCC objects (Same as -Mg)</dd> 
<dt><b>-Ixyz</b></dt> 
<dd>include search 'xyz' path</dd> 
<dt><b>-I</b></dt> 
<dd>don't add default include to search list</dd> 
<dt><b>-Lxyz</b></dt> 
<dd>add directory name 'xyz' to the head of the list of library directories searched</dd> 
<dt><b>-L</b></dt> 
<dd>don't add default library to search list</dd> 
<dt><b>-Md</b></dt> 
<dd>alters the arguments for all passes to produce MSDOS executable COM files. These are small model executables, use <b>-i</b> to get tiny model.</dd> 
<dt><b>-Mf</b></dt> 
<dd>sets bcc to pass the <b>-c</b> and <b>-f</b> arguments to the code generator for smaller faster code. Note this code is not compatible with the standard calling conventions so a different version of the C library is linked too.</dd> 
<dt><b>-Mc</b></dt> 
<dd>sets bcc to pass the <b>-c</b> argument to the code generator for smaller faster code. Note the standard libc is normally transparent to this, but there are exceptions.</dd> 
<dt><b>-Ms</b></dt> 
<dd>alters the arguments for all passes and selects C-library to produce standalone Linux-86 executables</dd> 
<dt><b>-Ml</b></dt> 
<dd>switches to i386-Linux code generator and library. This configuration accepts the <b>-z</b> flag to generate QMAGIC a.out files instead of the normal OMAGIC.</dd> 
<dt><b>-Mg</b></dt> 
<dd>switches to i386-Linux code generator and generates OMAGIC object files that can be linked with some versions of gcc; unfortunately the most recent versions use 'collect2' to link and this crashes.</dd> 
<dt><b>-N</b></dt> 
<dd>makes the linker produce a native a.out file (Linux OMAGIC) if combined with -3 the executable will run under Linux-i386.</dd> 
<dt><b>-O</b></dt> 
<dd>optimize, call <b>copt</b>(<b>1</b>) to optimize 8086 code. Specifiers to choose which rules <b>copt</b> should use can be appended to the <b>-O</b> and the option can be repeated.</dd> 
<dt><b>-P</b></dt> 
<dd>produce preprocessor output with no line numbers to standard output.</dd> 
<dt><b>-Q</b></dt> 
<dd>pass full option to c386 (Only for c386 version)</dd> 
<dt><b>-S</b></dt> 
<dd>produce assembler file</dd> 
<dt><b>-T</b></dt> 
<dd>temporary directory (overrides previous value and default; default is from the environment variable TMPDIR if that is set, otherwise /tmp)</dd> 
<dt><b>-U</b></dt> 
<dd>preprocessor undefine</dd> 
<dt><b>-V</b></dt> 
<dd>print names of files being compiled</dd> 
<dt><b>-X</b></dt> 
<dd>pass remainder of option to linker (e.g. -X-Ofile is passed to the linker as -Ofile)</dd> 
<dt><b>-c</b></dt> 
<dd>produce object file</dd> 
<dt><b>-f</b></dt> 
<dd>turn on floating point support, no effect with i386, changes libc library with 8086 code.</dd> 
<dt><b>-g</b></dt> 
<dd>produce debugging info (ignored.)</dd> 
<dt><b>-o</b></dt> 
<dd>output file name follows (assembler, object or executable) (as usual)</dd> 
<dt><b>-p</b></dt> 
<dd>produce profiling info (ignored.)</dd> 
<dt><b>-t1</b></dt> 
<dd>pass to the assembler to renumber the text segment for multi-segment programs.</dd> 
<dt><b>-v</b></dt> 
<dd>print names and args of subprocesses being run. Two or more -v's print names of files being unlinked. Three or more -v's print names of paths being searched.</dd> 
<dt><b>-w</b></dt> 
<dd>Suppress any warning diagnostics.</dd> 
<dt><b>-W</b></dt> 
<dd>Turn <b>on</b> assembler warning messages.</dd> 
<dt><b>-x</b></dt> 
<dd>don't include crt0.o in the link.</dd> 
<dt><b>-i</b></dt> 
<dd>don't pass <b>-i</b> to the linker so that it will create an impure executable.</dd> 
<dt><b>-7</b></dt> 
<dd>Turn on ancient C mode (see CODE GENERATOR OPTIONS below). Among other things, this disables valuable error checks and even parses certain constructs incompatibly (e.g. <i>=-</i> is postdecrement instead of an assignment of a negative number) to later C standards, so this option should only be used with ancient code. To generate executables for a V7 variant you should tell linker to generate old a.out header with <b>-X-7</b> option.</dd>
</dl>
<p>Other options are passed to the linker, in particular -lx, -M, -m, -s, -H.</p>
 <h2>CODE GENERATOR OPTIONS</h2>
<p>These are all options that the code generator pass <b>bcc-cc1</b> understands, only some will be useful for the <b>-C</b> option of bcc.</p>
<dl> 
<dt><b>-0</b></dt> 
<dd>8086 target (works even on 80386 host, not on 6809)</dd> 
<dt><b>-3</b></dt> 
<dd>80386 target (may work even on 8086 host, not on 6809)</dd> 
<dt><b>-D</b></dt> 
<dd>define (as usual)</dd> 
<dt><b>-E</b></dt> 
<dd>produce preprocessor output (as usual)</dd> 
<dt><b>-I</b></dt> 
<dd>include search path (as usual)</dd> 
<dt><b>-P</b></dt> 
<dd>produce preprocessor output with no line numbers (as usual)</dd> 
<dt><b>-c</b></dt> 
<dd>produce code with caller saving regs before function calls</dd> 
<dt><b>-d</b></dt> 
<dd>print debugging information in assembly output</dd> 
<dt><b>-f</b></dt> 
<dd>produce code with 1st argument passed in a register (AX, EAX or X)</dd> 
<dt><b>-l</b></dt> 
<dd>produce code for 2 3 1 0 long byte order (only works in 16-bit code), a special library of compiler helper functions is needed for this mode.</dd> 
<dt><b>-o</b></dt> 
<dd>assembler output file name follows</dd> 
<dt><b>-p</b></dt> 
<dd>produce (almost) position-independent code (only for the 6809)</dd> 
<dt><b>-t</b></dt> 
<dd>print source code in assembly output</dd> 
<dt><b>-w</b></dt> 
<dd>print what cc1 thinks is the location counter in assembly output</dd> 
<dt><b>-7</b></dt> 
<dd>Accept various obsolete construct for ancient C compilers, including Ritchie's Sixth Edition UNIX C compiler and Seventh Edition UNIX Portable C compiler. Enough of these compilers is emulated to compile all of Seventh Edition userspace and kernel.</dd>
</dl>
<p>All the options except -D, -I and -o may be turned off by following the option letter by a '-'. Options are processed left to right so the last setting has precedence.</p>
 <h2>PREPROCESSOR DEFINES</h2>
<p>The preprocessor has a number of manifest constants.</p>
<dl> 
<dt><b>__BCC__ 1</b></dt> 
<dd>The compiler identifier, normally used to avoid compiler limitations.</dd> 
<dt><b>__FILE__</b></dt> 
<dd>stringized name of current input file</dd> 
<dt><b>__LINE__</b></dt> 
<dd>current line number</dd> 
<dt><b>__MSDOS__ 1</b></dt> 
<dd>compiler is configured for generating MSDOS executable COM files.</dd> 
<dt><b>__STANDALONE__ 1</b></dt> 
<dd>compiler is configured for generating standalone executables.</dd> 
<dt><b>__AS386_16__ 1</b></dt> 
<dd>compiler is generating 16 bit 8086 assembler and the <b>#asm</b> keyword is available for including 8086 code.</dd> 
<dt><b>__AS386_32__ 1</b></dt> 
<dd>compiler is generating 32 bit 80386 assembler and the <b>#asm</b> keyword is available for including 80386 code.</dd> 
<dt><b>__CALLER_SAVES__ 1</b></dt> 
<dd>compiler calling conventions are altered so the calling function must save the <i>SI</i> and <i>DI</i> registers if they are in use (ESI and EDI on the 80386)</dd> 
<dt><b>__FIRST_ARG_IN_AX__ 1</b></dt> 
<dd>compiler calling conventions are altered so the calling function is passing the first argument to the function in the <i>AX</i> (or <i>EAX</i>) register.</dd> 
<dt><b>__LONG_BIG_ENDIAN__ 1</b></dt> 
<dd>alters the word order of code generated by the 8086 compiler.</dd>
</dl>
<p>These defines only occur in the 6809 version of the compiler.</p>
<dl> 
<dt><b>__AS09__ 1</b></dt> 
<dd>compiler is generating 6809 code</dd> 
<dt><b>__FIRST_ARG_IN_X__ 1</b></dt> 
<dd>the first argument to functions is passed in the <i>X</i> register.</dd> 
<dt><b>__POS_INDEPENDENT__ 1</b></dt> 
<dd>the code generated is (almost) position independent.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>BCC_EXEC_PREFIX</b></dt> 
<dd>default directory to search for compiler passes</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>directory to place temporary files (default /tmp)</dd>
</dl> <h2>DIRECTORIES</h2>
<p>All the include, library and compiler components are stored under the <i>/usr/lib/bcc</i> directory under Linux-i386, this is laid out the same as a <i>/usr</i> filesystem and if bcc is to be the primary compiler on a system it should be moved there. The configuration for this is in the <b>bcc.c</b> source file only, all other executables are independent of location.</p>
<p>The library installation also creates the file <b>/usr/lib/liberror.txt</b>, this path is hardcoded into the C library.</p>
<p>The <b>bcc</b> executable itself, <b>as86</b> and <b>ld86</b> are in /usr/bin.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-as86/">as86</a></b>(1), <b><a href="/docs/linux/man/1-ld86/">ld86</a></b>(1), <b><a href="/docs/linux/man/1-elksemu/">elksemu</a></b>(1)</p> <h2>BUGS</h2>
<p>The bcc.c compiler driver source is very untidy.</p>
<p>The linker, ld86, produces a broken a.out object file if given one input and the <b>-r</b> option this is so it is compatible with pre-dev86 versions.</p>
 <h2>AUTHOR</h2>
<p><b>bcc</b> was written by Bruce Evans.</p>
