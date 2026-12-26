---
title: "llvm-strip(1)"
name: "llvm-strip"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-strip/"
description: "llvm-strip – object stripping tool"
---

<p>llvm-strip – object stripping tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-strip [options] inputs…</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-strip</b> is a tool to strip sections and symbols from object files. If no other stripping or remove options are specified, <b>--strip-all</b> will be enabled.</p>
<p>By default, the input files are modified in-place. If “-” is specified for the input file, the input is read from the program’s standard input stream.</p>
<p>If the input is an archive, any requested operations will be applied to each archive member individually.</p>
<p>The tool is still in active development, but in most scenarios it works as a drop-in replacement for GNU’s <b>strip</b>.</p> <h2>GENERIC AND CROSS-PLATFORM OPTIONS</h2>
<p>The following options are either agnostic of the file format, or apply to multiple file formats.</p> <dl> 
<dt><b>--disable-deterministic-archives, -U</b></dt> 
<dd>Use real values for UIDs, GIDs and timestamps when updating archive member headers.</dd>
</dl><dl> 
<dt><b>--discard-all, -x</b></dt> 
<dd>Remove most local symbols not referenced by relocations from the output. Different file formats may limit this to a subset of the local symbols. For example, file and section symbols in ELF objects will not be discarded. Additionally, remove all debug sections.</dd>
</dl><dl> 
<dt><b>--enable-deterministic-archives, -D</b></dt> 
<dd>Enable deterministic mode when stripping archives, i.e. use 0 for archive member header UIDs, GIDs and timestamp fields. On by default.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>--no-strip-all</b></dt> 
<dd>Disable <b>--strip-all</b>.</dd>
</dl><dl> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Write output to &lt;file&gt;. Multiple input files cannot be used in combination with -o.</dd>
</dl><dl> 
<dt><b>--only-keep-debug</b></dt> 
<dd>Produce a debug file as the output that only preserves contents of sections useful for debugging purposes. <p>For ELF objects, this removes the contents of <i>SHF_ALLOC</i> sections that are not <i>SHT_NOTE</i> by making them <i>SHT_NOBITS</i> and shrinking the program headers where possible.</p> </dd>
</dl><dl> 
<dt><b>--regex</b></dt> 
<dd>If specified, symbol and section names specified by other switches are treated as extended POSIX regular expression patterns.</dd>
</dl><dl> 
<dt><b>--remove-section &lt;section&gt;, -R</b></dt> 
<dd>Remove the specified section from the output. Can be specified multiple times to remove multiple sections simultaneously.</dd>
</dl><dl> 
<dt><b>--strip-all-gnu</b></dt> 
<dd>Remove all symbols, debug sections and relocations from the output. This option is equivalent to GNU <b>strip</b>’s <b>--strip-all</b> switch.</dd>
</dl><dl> 
<dt><b>--strip-all, -s</b></dt> 
<dd>For ELF objects, remove from the output all symbols and non-alloc sections not within segments, except for .gnu.warning, .ARM.attribute sections and the section name table. <p>For COFF objects, remove all symbols, debug sections, and relocations from the output.</p> </dd>
</dl><dl> 
<dt><b>--strip-debug, -d, -g, -S</b></dt> 
<dd>Remove all debug sections from the output.</dd>
</dl><dl> 
<dt><b>--strip-symbol &lt;symbol&gt;, -N</b></dt> 
<dd>Remove all symbols named <b>&lt;symbol&gt;</b> from the output. Can be specified multiple times to remove multiple symbols.</dd>
</dl><dl> 
<dt><b>--strip-unneeded</b></dt> 
<dd>Remove from the output all local or undefined symbols that are not required by relocations. Also remove all debug sections.</dd>
</dl><dl> 
<dt><b>--version, -V</b></dt> 
<dd>Display the version of the <b>llvm-strip</b> executable.</dd>
</dl><dl> 
<dt><b>--wildcard, -w</b></dt> 
<dd>Allow wildcard syntax for symbol-related flags. On by default for section-related flags. Incompatible with –regex. <p>Wildcard syntax allows the following special symbols:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Character</td> <td style="border-right-style: solid;">Meaning</td> <td>Equivalent</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>*</b></td> <td style="border-right-style: solid;">Any number of characters</td> <td><b>.*</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>?</b></td> <td style="border-right-style: solid;">Any single character</td> <td><b>.</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>\</b></td> <td style="border-right-style: solid;">Escape the next character</td> <td><b>\</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[a-z]</b></td> <td style="border-right-style: solid;">Character class</td> <td><b>[a-z]</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>[!a-z]</b>, <b>[^a-z]</b></td> <td style="border-right-style: solid;">Negated character class</td> <td><b>[^a-z]</b></td> </tr> </table> <p>Additionally, starting a wildcard with ‘!’ will prevent a match, even if another flag matches. For example <b>-w -N '*' -N '!x'</b> will strip all symbols except for <b>x</b>.</p> <p>The order of wildcards does not matter. For example, <b>-w -N '*' -N '!x'</b> is the same as <b>-w -N '!x' -N '*'</b>.</p> </dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options and commands from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>ELF-SPECIFIC OPTIONS</h2>
<p>The following options are implemented only for ELF objects. If used with other objects, <b>llvm-strip</b> will either emit an error or silently ignore them.</p> <dl> 
<dt><b>--allow-broken-links</b></dt> 
<dd>Allow <b>llvm-strip</b> to remove sections even if it would leave invalid section references. Any invalid sh_link fields will be set to zero.</dd>
</dl><dl> 
<dt><b>--discard-locals, -X</b></dt> 
<dd>Remove local symbols starting with “.L” not referenced by relocations from the output.</dd>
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
<dt><b>--preserve-dates, -p</b></dt> 
<dd>Preserve access and modification timestamps in the output.</dd>
</dl><dl> 
<dt><b>--strip-sections</b></dt> 
<dd>Remove from the output all section headers and all section data not within segments. Note that many tools will not be able to use an object without section headers.</dd>
</dl><h2>MACH-O-SPECIFIC OPTIONS</h2>
<p>The following options are implemented only for Mach-O objects. If used with other objects, <b>llvm-strip</b> will either emit an error or silently ignore them.</p> <dl> 
<dt><b>-T</b></dt> 
<dd>Remove Swift symbols.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-strip</b> exits with a non-zero exit code if there is an error. Otherwise, it exits with code 0.</p> <h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/labels/tools:llvm-objcopy%2Fstrip&gt;&gt;.</p> <h2>SEE ALSO</h2>
<p><b>llvm-objcopy(1) &lt;llvm-objcopy.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
