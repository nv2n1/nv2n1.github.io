---

title: "dwz(1)"
name: "dwz"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dwz/"
description: "dwz – DWARF optimization and duplicate removal tool"
---

<p>dwz – DWARF optimization and duplicate removal tool</p> <h2>SYNOPSIS</h2>
<pre><code>dwz [OPTION...] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p><b>dwz</b> is a program that attempts to optimize DWARF debugging information contained in ELF shared libraries and ELF executables for size, by replacing DWARF information representation with equivalent smaller representation where possible and by reducing the amount of duplication using techniques from DWARF standard appendix E - creating <i>DW_TAG_partial_unit</i> compilation units (CUs) for duplicated information and using <i>DW_TAG_imported_unit</i> to import it into each CU that needs it.</p>
<p>The tool handles DWARF 32-bit format debugging sections of versions 2, 3, 4, most of version 5 and GNU extensions on top of those. It is strongly recommended to use at least DWARF 3, but using DWARF 4 or higher will work much better.</p>
<p>While most of DWARF 5 is supported dwz doesn't yet generate spec compliant DWARF Supplementary Object Files (DWARF 5, section 7.3.6) unless the <i>--dwarf-5</i> option is used. Instead of a <i>.debug_sup</i> section it will generate by default a <i>.gnu_debugaltlink</i> section. And it will use the <i>DW_FORM_GNU_strp_alt</i> and <i>DW_FORM_GNU_reg_alt</i>, instead of <i>DW_FORM_strp_sup</i> and <i>DW_FORM_ref_sup</i> to keep compatibility with existing DWARF consumers.</p>
<p>DWARF 4 <i>.debug_types</i> are supported, but DWARF 5 <i>DW_UT_type</i> units are not. Likewise <i>.gdb_index</i> is supported, but the DWARF 5 <i>.debug_names</i> is not. Also some forms and sections that are only emitted by GCC when generating Split DWARF, <i>DW_FORM_strx</i> and <i>.debug_str_offsets</i>, <i>DW_FORM_addrx</i> and <i>.debug_addr</i>, <i>DW_FORM_rnglistx</i> and <i>DW_FORM_loclistsx</i>, are not supported yet.</p>
<p>Compressed debug sections are supported on input: both the gABI <i>SHF_COMPRESSED</i> scheme (with <i>ELFCOMPRESS_ZLIB</i> or <i>ELFCOMPRESS_ZSTD</i>) and the legacy GNU <i>.zdebug_*</i> scheme. Each section is re-emitted in the same scheme it was read in; uncompressed inputs stay uncompressed. In multifile mode the shared object created by <i>-m</i> is always written uncompressed.</p>
<p>The tool has two main modes of operation, without the <i>-m</i> option it attempts to optimize DWARF debugging information in each given object (executable or shared library) individually, with the <i>-m</i> option it afterwards attempts to optimize even more by moving DWARF debugging information entries (DIEs), strings and macro descriptions duplicated in more than one object into a newly created ELF ET_REL object whose filename is given as <i>-m</i> option argument. The debug sections in the executables and shared libraries specified on the command line are then modified again, referring to the entities in the newly created object.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m FILE --multifile FILE</b></dt> 
<dd>Multifile mode. After processing all named executables and shared libraries, attempt to create ELF object <i>FILE</i> and put debugging information duplicated in more than one object there, afterwards optimize each named executable or shared library even further if possible.</dd> 
<dt><b>-h --hardlink</b></dt> 
<dd>Look for executables or shared libraries hardlinked together, instead of rewriting them individually rewrite just one of them and hardlink the rest to the first one again.</dd> 
<dt><b>-M NAME --multifile-name NAME</b></dt> 
<dd>Specify the name of the common file that should be put into the <i>.gnu_debugaltlink</i> section alongside with its build ID. By default <b>dwz</b> puts there the argument of the <b>-m</b> option.</dd> 
<dt><b>-r --relative</b></dt> 
<dd>Specify that the name of the common file to be put into the <i>.gnu_debugaltlink</i> section is supposed to be relative path from the directory containing the executable or shared library to the file named in the argument of the <b>-m</b> option. Either <b>-M</b> or <b>-r</b> option can be specified, but not both.</dd> 
<dt><b>-p N --multifile-pointer-size &lt;N|auto|native&gt;</b></dt> 
<dd>Specify the pointer size of the multifile, in bytes. If auto, use the pointer size of the files, provided they match. If native, use native pointer size, as specified in the help message.</dd> 
<dt><b>-p &lt;l|b|auto&gt; --multifile-endian &lt;l|b|auto|native&gt;</b></dt> 
<dd>Specify the endianity of the multifile. If auto, use the endianity of the files, provided they match. If native, use native endianity, as specified in the help message.</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>Silence up some of the most common messages.</dd> 
<dt><b>-o FILE --output FILE</b></dt> 
<dd>This option instructs <b>dwz</b> not to overwrite the specified file, but instead store the new content into <b>FILE</b>. Nothing is written if <b>dwz</b> exits with non-zero exit code. Can be used only with a single executable or shared library (if there are no arguments at all, <i>a.out</i> is assumed).</dd> 
<dt><b>-l &lt;COUNT|none&gt; --low-mem-die-limit &lt;COUNT|none&gt;</b></dt> 
<dd>Handle executables or shared libraries containing more than <i>COUNT</i> debugging information entries in their <i>.debug_info</i> section using a slower and more memory usage friendly mode and don't attempt to optimize that object in multifile mode. The default is 10 million DIEs. There is a risk that for very large amounts of debugging information in a single shared library or executable there might not be enough memory (especially when <b>dwz</b> tool is 32-bit binary, it might run out of available virtual address space even sooner). Specifying none as argument disables the limit.</dd> 
<dt><b>-L &lt;COUNT|none&gt; --max-die-limit &lt;COUNT|none&gt;</b></dt> 
<dd>Don't attempt to optimize executables or shared libraries containing more than <i>COUNT</i> DIEs at all. The default is 50 million DIEs. Specifying none as argument disables the limit.</dd> 
<dt><b>-5 --dwarf-5</b></dt> 
<dd>Emit standard DWARF 5 Supplementary Object Files with <i>.debug_sup</i> and corresponding forms, instead of the GNU extension <i>.gnu_debugaltlink</i> and corresponding forms.</dd> 
<dt><b>-j &lt;N&gt; --jobs &lt;N&gt;</b></dt> 
<dd>Process <i>N</i> files in parallel. The default is processors / 2. Disabled when multifile is used.</dd> 
<dt><b>--odr / --no-odr</b></dt> 
<dd><b>Experimental.</b> Enable/disable One-Definition-Rule optimization for C++ compilation units. This optimization causes struct/union/class DIEs with the same name to be considered equal. This has the effect that DIEs referring to distinct DIEs representing the same type (like f.i. pointer type DIEs) are considered equal, and may be deduplicated. The status of this optimization is experimental. It's disabled in low-mem mode. Disabled by default.</dd> 
<dt><b>--odr-mode=&lt;basic|link&gt;</b></dt> 
<dd>Set the One-Definition-Rule optimization aggressiveness: basic or link. When using the link setting, the optimization will attempt to replace declarations of a struct/union/class with a corresponding definition. When using the basic setting, that part of the optimization is disabled. In normal operation, the link setting should be used. The basic setting is provided only as fallback in case of problems with the link setting. Set to link by default.</dd> 
<dt><b>--import-optimize / --no-import-optimize</b></dt> 
<dd>Enable/disable optimization that reduces the number of <i>DW_TAG_imported_unit</i> DIEs generated to import the partial units created by <b>dwz</b>. Disabling the optimization can be used to work around problems in the optimization, or to make it easier to observe which CU imports which PU. Enabled by default.</dd> 
<dt><b>-? --help</b></dt> 
<dd>Print short help and exit.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print version number and short licensing notice and exit.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>Command-line arguments should be the executables, shared libraries or their stripped to file separate debug information objects.</p> <h2>EXAMPLES</h2>
<p>$ dwz -m .dwz/foobar-1.2.debug -rh \
<br/> bin/foo.debug bin/foo2.debug foo/lib/libbar.so.debug</p>
<p>will attempt to optimize debugging information in <i>bin/foo.debug</i>, <i>bin/foo2.debug</i> and <i>lib/libbar.so.debug</i> (by modifying the files in place) and when beneficial also will create <i>.dwz/foobar-1.2.debug</i> file. <i>.gnu_debugaltlink</i> section in the first two files will refer to <i>../.dwz/foobar-1.2.debug</i> and in the last file to <i>../../.dwz/foobar-1.2.debug</i>. If e.g. <i>bin/foo.debug</i> and <i>bin/foo2.debug</i> were hardlinked together initially, they will be hardlinked again and for multifile optimizations considered just as a single file rather than two.</p>
<p>$ dwz -o foo.dwz foo</p><p>will not modify <i>foo</i> but instead store the ELF object with optimized debugging information if successful into <i>foo.dwz</i> file it creates.</p><p>$ dwz *.debug foo/*.debug</p><p>will attempt to optimize debugging information in *.debug and foo/*.debug files, optimizing each file individually in place.</p><p>$ dwz</p><p>is equivalent to <i>dwz a.out</i> command.</p><h2>SEE ALSO</h2>
<p><b>http://dwarfstd.org/doc/DWARF4.pdf</b> , <b>http://dwarfstd.org/doc/DWARF5.pdf</b> , <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Jakub Jelinek &lt;jakub@redhat.com&gt;, Tom de Vries &lt;tdevries@suse.de&gt;, Mark Wielaard &lt;mark@klomp.org&gt;</p> <h2>BUGS</h2>
<p>Use the Bugzilla link of the project web page or our mailing list. <b>https://sourceware.org/dwz/</b>, <b>&lt;dwz@sourceware.org&gt;</b>.</p>
