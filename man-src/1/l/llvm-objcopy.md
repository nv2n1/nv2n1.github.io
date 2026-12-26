---
title: "llvm-objcopy(1)"
name: "llvm-objcopy"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-objcopy/"
description: "llvm-objcopy – object copying and editing tool"
---

<p>llvm-objcopy – object copying and editing tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-objcopy [options] input
  [output]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-objcopy</b> is a tool to copy and manipulate objects. In basic usage, it makes a semantic copy of the input to the output. If any options are specified, the output may be modified along the way, e.g. by removing sections.</p>
<p>If no output file is specified, the input file is modified in-place. If “-” is specified for the input file, the input is read from the program’s standard input stream. If “-” is specified for the output file, the output is written to the standard output stream of the program.</p>
<p>If the input is an archive, any requested operations will be applied to each archive member individually.</p>
<p>The tool is still in active development, but in most scenarios it works as a drop-in replacement for GNU’s <b>objcopy</b>.</p> <h2>GENERIC AND CROSS-PLATFORM OPTIONS</h2>
<p>The following options are either agnostic of the file format, or apply to multiple file formats.</p> <dl> 
<dt><b>--add-gnu-debuglink &lt;debug-file&gt;</b></dt> 
<dd>Add a .gnu_debuglink section for <b>&lt;debug-file&gt;</b> to the output.</dd>
</dl><dl> 
<dt><b>--add-section &lt;section=file&gt;</b></dt> 
<dd>Add a section named <b>&lt;section&gt;</b> with the contents of <b>&lt;file&gt;</b> to the output. For ELF objects the section will be of type <i>SHT_NOTE</i>, if the name starts with “.note”. Otherwise, it will have type <i>SHT_PROGBITS</i>. Can be specified multiple times to add multiple sections. <p>For MachO objects, <b>&lt;section&gt;</b> must be formatted as <b>&lt;segment name&gt;,&lt;section name&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>--binary-architecture &lt;arch&gt;, -B</b></dt> 
<dd>Ignored for compatibility.</dd>
</dl><dl> 
<dt><b>--disable-deterministic-archives, -U</b></dt> 
<dd>Use real values for UIDs, GIDs and timestamps when updating archive member headers.</dd>
</dl><dl> 
<dt><b>--discard-all, -x</b></dt> 
<dd>Remove most local symbols not referenced by relocations from the output. Different file formats may limit this to a subset of the local symbols. For example, file and section symbols in ELF objects will not be discarded. Additionally, remove all debug sections.</dd>
</dl><dl> 
<dt><b>--dump-section &lt;section&gt;=&lt;file&gt;</b></dt> 
<dd>Dump the contents of section <b>&lt;section&gt;</b> into the file <b>&lt;file&gt;</b>. Can be specified multiple times to dump multiple sections to different files. <b>&lt;file&gt;</b> is unrelated to the input and output files provided to <b>llvm-objcopy</b> and as such the normal copying and editing operations will still be performed. No operations are performed on the sections prior to dumping them. <p>For MachO objects, <b>&lt;section&gt;</b> must be formatted as <b>&lt;segment name&gt;,&lt;section name&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>--enable-deterministic-archives, -D</b></dt> 
<dd>Enable deterministic mode when copying archives, i.e. use 0 for archive member header UIDs, GIDs and timestamp fields. On by default.</dd>
</dl><dl> 
<dt><b>--extract-section &lt;section&gt;=&lt;file&gt;</b></dt> 
<dd>Extract the specified section <b>&lt;section&gt;</b> into the file <b>&lt;file&gt;</b> as a seperate object. Can be specified multiple times to extract multiple sections. <b>&lt;file&gt;</b> is unrelated to the input and output files provided to <b>llvm-objcopy</b> and as such the normal copying and editing operations will still be performed. No operations are performed on the sections prior to dumping them.</dd>
</dl><dl> 
<dt><b>--globalize-symbol &lt;symbol&gt;</b></dt> 
<dd>Mark any defined symbols named <b>&lt;symbol&gt;</b> as global symbols in the output. Can be specified multiple times to mark multiple symbols.</dd>
</dl><dl> 
<dt><b>--globalize-symbols &lt;filename&gt;</b></dt> 
<dd>Read a list of names from the file <b>&lt;filename&gt;</b> and mark defined symbols with those names as global in the output. In the file, each line represents a single symbol, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>--keep-global-symbol &lt;symbol&gt;, -G</b></dt> 
<dd>Mark all symbols local in the output, except for symbols with the name <b>&lt;symbol&gt;</b>. Can be specified multiple times to ignore multiple symbols.</dd>
</dl><dl> 
<dt><b>--keep-global-symbols &lt;filename&gt;</b></dt> 
<dd>Mark all symbols local in the output, except for symbols named in the file <b>&lt;filename&gt;</b>. In the file, each line represents a single symbol, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--localize-symbol &lt;symbol&gt;, -L</b></dt> 
<dd>Mark any defined non-common symbol named <b>&lt;symbol&gt;</b> as a local symbol in the output. Can be specified multiple times to mark multiple symbols as local.</dd>
</dl><dl> 
<dt><b>--localize-symbols &lt;filename&gt;</b></dt> 
<dd>Read a list of names from the file <b>&lt;filename&gt;</b> and mark defined non-common symbols with those names as local in the output. In the file, each line represents a single symbol, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--only-keep-debug</b></dt> 
<dd>Produce a debug file as the output that only preserves contents of sections useful for debugging purposes. <p>For ELF objects, this removes the contents of <i>SHF_ALLOC</i> sections that are not <i>SHT_NOTE</i> by making them <i>SHT_NOBITS</i> and shrinking the program headers where possible.</p> </dd>
</dl><dl> 
<dt><b>--only-section &lt;section&gt;, -j</b></dt> 
<dd>Remove all sections from the output, except for sections named <b>&lt;section&gt;</b>. Can be specified multiple times to keep multiple sections. <p>For MachO objects, <b>&lt;section&gt;</b> must be formatted as <b>&lt;segment name&gt;,&lt;section name&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>--redefine-sym &lt;old&gt;=&lt;new&gt;</b></dt> 
<dd>Rename symbols called <b>&lt;old&gt;</b> to <b>&lt;new&gt;</b> in the output. Can be specified multiple times to rename multiple symbols.</dd>
</dl><dl> 
<dt><b>--redefine-syms &lt;filename&gt;</b></dt> 
<dd>Rename symbols in the output as described in the file <b>&lt;filename&gt;</b>. In the file, each line represents a single symbol to rename, with the old name and new name separated by whitespace. Leading and trailing whitespace is ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--regex</b></dt> 
<dd>If specified, symbol and section names specified by other switches are treated as extended POSIX regular expression patterns.</dd>
</dl><dl> 
<dt><b>--remove-symbol-prefix &lt;prefix&gt;</b></dt> 
<dd>Remove <b>&lt;prefix&gt;</b> from the start of every symbol name. No-op for symbols that do not start with <b>&lt;prefix&gt;</b>.</dd>
</dl><dl> 
<dt><b>--remove-section &lt;section&gt;, -R</b></dt> 
<dd>Remove the specified section from the output. Can be specified multiple times to remove multiple sections simultaneously. <p>For MachO objects, <b>&lt;section&gt;</b> must be formatted as <b>&lt;segment name&gt;,&lt;section name&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>--set-section-alignment &lt;section&gt;=&lt;align&gt;</b></dt> 
<dd>Set the alignment of section <b>&lt;section&gt;</b> to <b>&lt;align&gt;</b>. Can be specified multiple times to update multiple sections.</dd>
</dl><dl> 
<dt><b>--set-section-flags &lt;section&gt;=&lt;flag&gt;[,&lt;flag&gt;,...]</b></dt> 
<dd>Set section properties in the output of section <b>&lt;section&gt;</b> based on the specified <b>&lt;flag&gt;</b> values. Can be specified multiple times to update multiple sections. <p>Supported flag names are <i>alloc</i>, <i>load</i>, <i>noload</i>, <i>readonly</i>, <i>exclude</i>, <i>debug</i>, <i>code</i>, <i>data</i>, <i>rom</i>, <i>share</i>, <i>contents</i>, <i>merge</i>, <i>strings</i>, and <i>large</i>. Not all flags are meaningful for all object file formats or target architectures.</p> <p>For ELF objects, the flags have the following effects:</p> </dd>
</dl> <ul> <li><i>alloc</i> = add the <i>SHF_ALLOC</i> flag.</li> <li><i>load</i> = if the section has <i>SHT_NOBITS</i> type, mark it as a <i>SHT_PROGBITS</i> section.</li> <li><i>readonly</i> = if this flag is not specified, add the <i>SHF_WRITE</i> flag.</li> <li><i>exclude</i> = add the <i>SHF_EXCLUDE</i> flag.</li> <li><i>code</i> = add the <i>SHF_EXECINSTR</i> flag.</li> <li><i>merge</i> = add the <i>SHF_MERGE</i> flag.</li> <li><i>strings</i> = add the <i>SHF_STRINGS</i> flag.</li> <li><i>contents</i> = if the section has <i>SHT_NOBITS</i> type, mark it as a <i>SHT_PROGBITS</i> section.</li> <li><i>large</i> = add the <i>SHF_X86_64_LARGE</i> on x86_64; rejected if the target architecture is not x86_64.</li>
</ul>
<p>For COFF objects, the flags have the following effects:</p> <ul> <li><i>alloc</i> = add the <i>IMAGE_SCN_CNT_UNINITIALIZED_DATA</i> and <i>IMAGE_SCN_MEM_READ</i> flags, unless the <i>load</i> flag is specified.</li> <li><i>noload</i> = add the <i>IMAGE_SCN_LNK_REMOVE</i> and <i>IMAGE_SCN_MEM_READ</i> flags.</li> <li><i>readonly</i> = if this flag is not specified, add the <i>IMAGE_SCN_MEM_WRITE</i> flag.</li> <li><i>exclude</i> = add the <i>IMAGE_SCN_LNK_REMOVE</i> and <i>IMAGE_SCN_MEM_READ</i> flags.</li> <li><i>debug</i> = add the <i>IMAGE_SCN_CNT_INITIALIZED_DATA</i>, <i>IMAGE_SCN_MEM_DISCARDABLE</i> and <i>IMAGE_SCN_MEM_READ</i> flags.</li> <li><i>code</i> = add the <i>IMAGE_SCN_CNT_CODE</i>, <i>IMAGE_SCN_MEM_EXECUTE</i> and <i>IMAGE_SCN_MEM_READ</i> flags.</li> <li><i>data</i> = add the <i>IMAGE_SCN_CNT_INITIALIZED_DATA</i> and <i>IMAGE_SCN_MEM_READ</i> flags.</li> <li><i>share</i> = add the <i>IMAGE_SCN_MEM_SHARED</i> and <i>IMAGE_SCN_MEM_READ</i> flags.</li>
</ul>
<dl> 
<dt><b>--skip-symbol &lt;symbol&gt;</b></dt> 
<dd>Do not change the parameters of symbol <b>&lt;symbol&gt;</b> when executing other options that can change the symbol’s name, binding or visibility.</dd>
</dl><dl> 
<dt><b>--skip-symbols &lt;filename&gt;</b></dt> 
<dd>Do not change the parameters of symbols named in the file <b>&lt;filename&gt;</b> when executing other options that can change the symbol’s name, binding or visibility. In the file, each line represents a single symbol, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--strip-all-gnu</b></dt> 
<dd>Remove all symbols, debug sections and relocations from the output. This option is equivalent to GNU <b>objcopy</b>’s <b>--strip-all</b> switch.</dd>
</dl><dl> 
<dt><b>--strip-all, -S</b></dt> 
<dd>For ELF objects, remove from the output all symbols and non-alloc sections not within segments, except for .gnu.warning, .ARM.attribute sections and the section name table. <p>For COFF and Mach-O objects, remove all symbols, debug sections, and relocations from the output.</p> </dd>
</dl><dl> 
<dt><b>--strip-debug, -g</b></dt> 
<dd>Remove all debug sections from the output.</dd>
</dl><dl> 
<dt><b>--strip-symbol &lt;symbol&gt;, -N</b></dt> 
<dd>Remove all symbols named <b>&lt;symbol&gt;</b> from the output. Can be specified multiple times to remove multiple symbols.</dd>
</dl><dl> 
<dt><b>--strip-symbols &lt;filename&gt;</b></dt> 
<dd>Remove all symbols whose names appear in the file <b>&lt;filename&gt;</b>, from the output. In the file, each line represents a single symbol name, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--strip-unneeded-symbol &lt;symbol&gt;</b></dt> 
<dd>Remove from the output all symbols named <b>&lt;symbol&gt;</b> that are local or undefined and are not required by any relocation.</dd>
</dl><dl> 
<dt><b>--strip-unneeded-symbols &lt;filename&gt;</b></dt> 
<dd>Remove all symbols whose names appear in the file <b>&lt;filename&gt;</b>, from the output, if they are local or undefined and are not required by any relocation. In the file, each line represents a single symbol name, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--strip-unneeded</b></dt> 
<dd>Remove from the output all local or undefined symbols that are not required by relocations. Also remove all debug sections.</dd>
</dl><dl> 
<dt><b>--update-section &lt;name&gt;=&lt;file&gt;</b></dt> 
<dd>Replace the contents of the section <b>&lt;name&gt;</b> with contents from the file <b>&lt;file&gt;</b>. If the section <b>&lt;name&gt;</b> is part of a segment, the new contents cannot be larger than the existing section.</dd>
</dl><dl> 
<dt><b>--version, -V</b></dt> 
<dd>Display the version of the <b>llvm-objcopy</b> executable.</dd>
</dl><dl> 
<dt><b>--wildcard, -w</b></dt> 
<dd>Allow wildcard syntax for symbol-related flags. On by default for section-related flags. Incompatible with –regex. <p>Wildcard syntax allows the following special symbols:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Character</td> <td style="border-right-style: solid;">Meaning</td> <td>Equivalent</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>*</b></td> <td style="border-right-style: solid;">Any number of characters</td> <td><b>.*</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>?</b></td> <td style="border-right-style: solid;">Any single character</td> <td><b>.</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>\</b></td> <td style="border-right-style: solid;">Escape the next character</td> <td><b>\</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[a-z]</b></td> <td style="border-right-style: solid;">Character class</td> <td><b>[a-z]</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>[!a-z]</b>, <b>[^a-z]</b></td> <td style="border-right-style: solid;">Negated character class</td> <td><b>[^a-z]</b></td> </tr> </table> <p>Additionally, starting a wildcard with ‘!’ will prevent a match, even if another flag matches. For example <b>-w -N '*' -N '!x'</b> will strip all symbols except for <b>x</b>.</p> <p>The order of wildcards does not matter. For example, <b>-w -N '*' -N '!x'</b> is the same as <b>-w -N '!x' -N '*'</b>.</p> </dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options and commands from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>ELF-SPECIFIC OPTIONS</h2>
<p>The following options are implemented only for ELF objects. If used with other objects, <b>llvm-objcopy</b> will either emit an error or silently ignore them.</p> <dl> 
<dt><b>--add-symbol &lt;name&gt;=[&lt;section&gt;:]&lt;value&gt;[,&lt;flags&gt;]</b></dt> 
<dd>Add a new symbol called <b>&lt;name&gt;</b> to the output symbol table, in the section named <b>&lt;section&gt;</b>, with value <b>&lt;value&gt;</b>. If <b>&lt;section&gt;</b> is not specified, the symbol is added as an absolute symbol. The <b>&lt;flags&gt;</b> affect the symbol properties. Accepted values are:</dd>
</dl> <ul> <li><i>global</i> = the symbol will have global binding.</li> <li><i>local</i> = the symbol will have local binding.</li> <li><i>weak</i> = the symbol will have weak binding.</li> <li><i>default</i> = the symbol will have default visibility.</li> <li><i>hidden</i> = the symbol will have hidden visibility.</li> <li><i>protected</i> = the symbol will have protected visibility.</li> <li><i>file</i> = the symbol will be an <i>STT_FILE</i> symbol.</li> <li><i>section</i> = the symbol will be an <i>STT_SECTION</i> symbol.</li> <li><i>object</i> = the symbol will be an <i>STT_OBJECT</i> symbol.</li> <li><i>function</i> = the symbol will be an <i>STT_FUNC</i> symbol.</li> <li><i>indirect-function</i> = the symbol will be an <i>STT_GNU_IFUNC</i> symbol.</li>
</ul>
<p>Additionally, the following flags are accepted but ignored: <i>debug</i>, <i>constructor</i>, <i>warning</i>, <i>indirect</i>, <i>synthetic</i>, <i>unique-object</i>, <i>before</i>.</p>
<p>Can be specified multiple times to add multiple symbols.</p><dl> 
<dt><b>--allow-broken-links</b></dt> 
<dd>Allow <b>llvm-objcopy</b> to remove sections even if it would leave invalid section references. Any invalid sh_link fields will be set to zero.</dd>
</dl><dl> 
<dt><b>--change-section-lma \*{+-}&lt;val&gt;</b></dt> 
<dd>Shift LMA of non-zero-sized segments by <b>&lt;val&gt;</b>.</dd>
</dl><dl> 
<dt><b>--change-section-address &lt;section&gt;{=+-}&lt;val&gt;, --adjust-section-vma</b></dt> 
<dd>Change the address of sections that match <b>&lt;section&gt;</b> pattern to the specified value, or apply <b>+&lt;val&gt;</b>/<b>-&lt;val&gt;</b> to the current value. Can be specified multiple times to specify multiple patterns. Each section is only modified by one <b>--change-section-address</b> argument. If a section name matches multiple patterns, the rightmost change applies. The object file needs to be of ET_REL type.</dd>
</dl><dl> 
<dt><b>--change-start &lt;incr&gt;, --adjust-start</b></dt> 
<dd>Add <b>&lt;incr&gt;</b> to the program’s start address. Can be specified multiple times, in which case the values will be applied cumulatively.</dd>
</dl><dl> 
<dt><b>--compress-debug-sections [&lt;format&gt;]</b></dt> 
<dd>Compress DWARF debug sections in the output, using the specified format. Supported formats are <b>zlib</b> and <b>zstd</b>. Use <b>zlib</b> if <b>&lt;format&gt;</b> is omitted.</dd>
</dl><dl> 
<dt><b>--compress-sections &lt;section&gt;=&lt;format&gt;</b></dt> 
<dd>Compress or decompress sections matched by <b>&lt;section&gt;</b> using the specified format. Supported formats are <b>zlib</b> and <b>zstd</b>. Specify <b>none</b> for decompression. When a section is matched by multiple options, the last one wins. A wildcard <b>&lt;section&gt;</b> starting with ‘!’ is disallowed. Sections within a segment cannot be (de)compressed.</dd>
</dl><dl> 
<dt><b>--decompress-debug-sections</b></dt> 
<dd>Decompress any compressed DWARF debug sections in the output.</dd>
</dl><dl> 
<dt><b>--discard-locals, -X</b></dt> 
<dd>Remove local symbols starting with “.L” not referenced by relocations from the output.</dd>
</dl><dl> 
<dt><b>--extract-dwo</b></dt> 
<dd>Remove all sections that are not DWARF .dwo sections from the output.</dd>
</dl><dl> 
<dt><b>--extract-main-partition</b></dt> 
<dd>Extract the main partition from the output.</dd>
</dl><dl> 
<dt><b>--extract-partition &lt;name&gt;</b></dt> 
<dd>Extract the named partition from the output.</dd>
</dl><dl> 
<dt><b>--gap-fill &lt;value&gt;</b></dt> 
<dd>For binary outputs, fill the gaps between sections with <b>&lt;value&gt;</b> instead of zero. The value must be an unsigned 8-bit integer.</dd>
</dl><dl> 
<dt><b>--input-target &lt;format&gt;, -I</b></dt> 
<dd>Read the input as the specified format. See SUPPORTED FORMATS for a list of valid <b>&lt;format&gt;</b> values. If unspecified, <b>llvm-objcopy</b> will attempt to determine the format automatically.</dd>
</dl><dl> 
<dt><b>--keep-file-symbols</b></dt> 
<dd>Keep symbols of type <i>STT_FILE</i>, even if they would otherwise be stripped.</dd>
</dl><dl> 
<dt><b>--keep-section &lt;section&gt;</b></dt> 
<dd>When removing sections from the output, do not remove sections named <b>&lt;section&gt;</b>. Can be specified multiple times to keep multiple sections.</dd>
</dl><dl> 
<dt><b>--keep-symbol &lt;symbol&gt;, -K</b></dt> 
<dd>When removing symbols from the output, do not remove symbols named <b>&lt;symbol&gt;</b>. Can be specified multiple times to keep multiple symbols.</dd>
</dl><dl> 
<dt><b>--keep-symbols &lt;filename&gt;</b></dt> 
<dd>When removing symbols from the output do not remove symbols named in the file <b>&lt;filename&gt;</b>. In the file, each line represents a single symbol, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--localize-hidden</b></dt> 
<dd>Mark all symbols with hidden or internal visibility local in the output.</dd>
</dl><dl> 
<dt><b>--new-symbol-visibility &lt;visibility&gt;</b></dt> 
<dd>Specify the visibility of the symbols automatically created when using binary input or <b>--add-symbol</b>. Valid options are:</dd>
</dl> <ul> <li><i>default</i></li> <li><i>hidden</i></li> <li><i>internal</i></li> <li><i>protected</i></li>
</ul>
<p>The default is <i>default</i>.</p><dl> 
<dt><b>--no-verify-note-sections</b></dt> 
<dd>When adding note sections, do not verify if the section format is valid.</dd>
</dl><dl> 
<dt><b>--output-target &lt;format&gt;, -O</b></dt> 
<dd>Write the output as the specified format. See SUPPORTED FORMATS for a list of valid <b>&lt;format&gt;</b> values. If unspecified, the output format is assumed to be the same as the value specified for <b>--input-target</b> or the input file’s format if that option is also unspecified.</dd>
</dl><dl> 
<dt><b>--pad-to &lt;address&gt;</b></dt> 
<dd>For binary outputs, pad the output to the load address <b>&lt;address&gt;</b> using a value of zero or the value specified by <b>--gap-fill</b>.</dd>
</dl><dl> 
<dt><b>--prefix-alloc-sections &lt;prefix&gt;</b></dt> 
<dd>Add <b>&lt;prefix&gt;</b> to the front of the names of all allocatable sections in the output.</dd>
</dl><dl> 
<dt><b>--prefix-symbols &lt;prefix&gt;</b></dt> 
<dd>Add <b>&lt;prefix&gt;</b> to the front of every symbol name in the output.</dd>
</dl><dl> 
<dt><b>--preserve-dates, -p</b></dt> 
<dd>Preserve access and modification timestamps in the output.</dd>
</dl><dl> 
<dt><b>--remove-note [&lt;name&gt;/]&lt;type&gt;</b></dt> 
<dd>Remove notes of integer type <b>&lt;type&gt;</b> and name <b>&lt;name&gt;</b> from SHT_NOTE sections that are not in a segment. Can be specified multiple times.</dd>
</dl><dl> 
<dt><b>--rename-section &lt;old&gt;=&lt;new&gt;[,&lt;flag&gt;,...]</b></dt> 
<dd>Rename sections called <b>&lt;old&gt;</b> to <b>&lt;new&gt;</b> in the output, and apply any specified <b>&lt;flag&gt;</b> values. See <b>--set-section-flags</b> for a list of supported flags. Can be specified multiple times to rename multiple sections.</dd>
</dl><dl> 
<dt><b>--set-section-type &lt;section&gt;=&lt;type&gt;</b></dt> 
<dd>Set the type of section <b>&lt;section&gt;</b> to the integer <b>&lt;type&gt;</b>. Can be specified multiple times to update multiple sections.</dd>
</dl><dl> 
<dt><b>--set-start &lt;addr&gt;</b></dt> 
<dd>Set the start address of the output to <b>&lt;addr&gt;</b>. Overrides any previously specified <b>--change-start</b> or <b>--adjust-start</b> options.</dd>
</dl><dl> 
<dt><b>--set-symbol-visibility &lt;symbol&gt;=&lt;visibility&gt;</b></dt> 
<dd>Change the visibility of a symbol to the specified value.</dd>
</dl><dl> 
<dt><b>--set-symbols-visibility &lt;filename&gt;=&lt;visibility&gt;</b></dt> 
<dd>Read a list of symbols from &lt;filename&gt; and change their visibility to the specified value. Visibility values: default, internal, hidden, protected.</dd>
</dl><dl> 
<dt><b>--split-dwo &lt;dwo-file&gt;</b></dt> 
<dd>Equivalent to running <b>llvm-objcopy</b> with <b>--extract-dwo</b> and <b>&lt;dwo-file&gt;</b> as the output file and no other options, and then with <b>--strip-dwo</b> on the input file.</dd>
</dl><dl> 
<dt><b>--strip-dwo</b></dt> 
<dd>Remove all DWARF .dwo sections from the output.</dd>
</dl><dl> 
<dt><b>--strip-non-alloc</b></dt> 
<dd>Remove from the output all non-allocatable sections that are not within segments.</dd>
</dl><dl> 
<dt><b>--strip-sections</b></dt> 
<dd>Remove from the output all section headers and all section data not within segments. Note that many tools will not be able to use an object without section headers.</dd>
</dl><dl> 
<dt><b>--target &lt;format&gt;, -F</b></dt> 
<dd>Equivalent to <b>--input-target</b> and <b>--output-target</b> for the specified format. See SUPPORTED FORMATS for a list of valid <b>&lt;format&gt;</b> values.</dd>
</dl><dl> 
<dt><b>--verify-note-sections</b></dt> 
<dd>When adding note sections, verify if the section format is valid. On by default.</dd>
</dl><dl> 
<dt><b>--weaken-symbol &lt;symbol&gt;, -W</b></dt> 
<dd>Mark global symbols named <b>&lt;symbol&gt;</b> as weak symbols in the output. Can be specified multiple times to mark multiple symbols as weak.</dd>
</dl><dl> 
<dt><b>--weaken-symbols &lt;filename&gt;</b></dt> 
<dd>Read a list of names from the file <b>&lt;filename&gt;</b> and mark global symbols with those names as weak in the output. In the file, each line represents a single symbol, with leading and trailing whitespace ignored, as is anything following a ‘#’. Can be specified multiple times to read names from multiple files.</dd>
</dl><dl> 
<dt><b>--weaken</b></dt> 
<dd>Mark all defined global symbols as weak in the output.</dd>
</dl><h2>MACH-O-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--keep-undefined</b></dt> 
<dd>Keep undefined symbols, even if they would otherwise be stripped.</dd>
</dl><h2>COFF-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--subsystem &lt;name&gt;[:&lt;version&gt;]</b></dt> 
<dd>Set the PE subsystem, and optionally subsystem version.</dd>
</dl><h2>SUPPORTED FORMATS</h2>
<p>The following values are currently supported by <b>llvm-objcopy</b> for the <b>--input-target</b>, <b>--output-target</b>, and <b>--target</b> options. For GNU <b>objcopy</b> compatibility, the values are all bfdnames.</p> <ul> <li><i>binary</i></li> <li><i>ihex</i></li> <li><i>elf32-i386</i></li> <li><i>elf32-x86-64</i></li> <li><i>elf64-x86-64</i></li> <li><i>elf32-iamcu</i></li> <li><i>elf32-littlearm</i></li> <li><i>elf64-aarch64</i></li> <li><i>elf64-littleaarch64</i></li> <li><i>elf32-littleriscv</i></li> <li><i>elf64-littleriscv</i></li> <li><i>elf32-powerpc</i></li> <li><i>elf32-powerpcle</i></li> <li><i>elf64-powerpc</i></li> <li><i>elf64-powerpcle</i></li> <li><i>elf32-bigmips</i></li> <li><i>elf32-ntradbigmips</i></li> <li><i>elf32-ntradlittlemips</i></li> <li><i>elf32-tradbigmips</i></li> <li><i>elf32-tradlittlemips</i></li> <li><i>elf64-tradbigmips</i></li> <li><i>elf64-tradlittlemips</i></li> <li><i>elf32-sparc</i></li> <li><i>elf32-sparcel</i></li> <li><i>elf32-hexagon</i></li> <li><i>elf32-loongarch</i></li> <li><i>elf64-loongarch</i></li> <li><i>elf64-s390</i></li>
</ul><p>The following formats are supported by <b>llvm-objcopy</b> for the <b>--output-target</b> only:</p> <dl> 
<dt>•</dt> 
<dd><i>srec</i></dd>
</dl><p>Additionally, all targets except <i>binary</i>, <i>ihex</i>, and <i>srec</i> can have <i>-freebsd</i> as a suffix.</p> <h2>BINARY INPUT AND OUTPUT</h2>
<p>If <i>binary</i> is used as the value for <b>--input-target</b>, the input file will be embedded as a data section in an ELF relocatable object, with symbols <b>_binary_&lt;file_name&gt;_start</b>, <b>_binary_&lt;file_name&gt;_end</b>, and <b>_binary_&lt;file_name&gt;_size</b> representing the start, end and size of the data, where <b>&lt;file_name&gt;</b> is the path of the input file as specified on the command line with non-alphanumeric characters converted to <b>_</b>.</p>
<p>If <i>binary</i> is used as the value for <b>--output-target</b>, the output file will be a raw binary file, containing the memory image of the input file. Symbols and relocation information will be discarded. The image will start at the address of the first loadable section in the output.</p> <h2>EXIT STATUS</h2>
<p><b>llvm-objcopy</b> exits with a non-zero exit code if there is an error. Otherwise, it exits with code 0.</p> <h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/labels/tools:llvm-objcopy/strip/&gt;&gt;.</p>
<p>There is a known issue with <b>--input-target</b> and <b>--target</b> causing only <b>binary</b> and <b>ihex</b> formats to have any effect. Other values will be ignored and <b>llvm-objcopy</b> will attempt to guess the input format.</p> <h2>SEE ALSO</h2>
<p><b>llvm-strip(1) &lt;llvm-strip.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
