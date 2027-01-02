---
title: "h8300-hitachi-coff-objcopy(1)"
name: "h8300-hitachi-coff-objcopy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-objcopy/"
description: "objcopy – copy and translate object files"
---

<p>objcopy – copy and translate object files</p> <h2>SYNOPSIS</h2>
<pre><code>objcopy [-F bfdname⎪--target=bfdname]
[-I bfdname⎪--input-target=bfdname]
[-O bfdname⎪--output-target=bfdname]
[-B bfdarch⎪--binary-architecture=bfdarch]
[-S⎪--strip-all]
[-g⎪--strip-debug]
[-K symbolname⎪--keep-symbol=symbolname]
[-N symbolname⎪--strip-symbol=symbolname]
[--strip-unneeded-symbol=symbolname]
[-G symbolname⎪--keep-global-symbol=symbolname]
[-L symbolname⎪--localize-symbol=symbolname]
[-W symbolname⎪--weaken-symbol=symbolname]
[-w⎪--wildcard]
[-x⎪--discard-all]
[-X⎪--discard-locals]
[-b byte⎪--byte=byte]
[-i interleave⎪--interleave=interleave]
[-j sectionname⎪--only-section=sectionname]
[-R sectionname⎪--remove-section=sectionname]
[-p⎪--preserve-dates]
[--debugging]
[--gap-fill=val]
[--pad-to=address]
[--set-start=val]
[--adjust-start=incr]
[--change-addresses=incr]
[--change-section-address section{=,+,-}val]
[--change-section-lma section{=,+,-}val]
[--change-section-vma section{=,+,-}val]
[--change-warnings] [--no-change-warnings]
[--set-section-flags section=flags]
[--add-section sectionname=filename]
[--rename-section oldname=newname[,flags]]
[--change-leading-char] [--remove-leading-char]
[--srec-len=ival] [--srec-forceS3]
[--redefine-sym old=new]
[--redefine-syms=filename]
[--weaken]
[--keep-symbols=filename]
[--strip-symbols=filename]
[--strip-unneeded-symbols=filename]
[--keep-global-symbols=filename]
[--localize-symbols=filename]
[--weaken-symbols=filename]
[--alt-machine-code=index]
[--prefix-symbols=string]
[--prefix-sections=string]
[--prefix-alloc-sections=string]
[--add-gnu-debuglink=path-to-file]
[--only-keep-debug]
[--writable-text]
[--readonly-text]
[--pure]
[--impure]
[-v⎪--verbose]
[-V⎪--version]
[--help] [--info]
infile [outfile]</code></pre><h2>DESCRIPTION</h2>
<p>The GNU <b>objcopy</b> utility copies the contents of an object file to another. <b>objcopy</b> uses the GNU BFD Library to read and write the object files. It can write the destination object file in a format different from that of the source object file. The exact behavior of <b>objcopy</b> is controlled by command-line options. Note that <b>objcopy</b> should be able to copy a fully linked file between any two formats. However, copying a relocatable object file between any two formats may not work as expected.</p>
<p><b>objcopy</b> creates temporary files to do its translations and deletes them afterward. <b>objcopy</b> uses BFD to do all its translation work; it has access to all the formats described in BFD and thus is able to recognize most formats without being told explicitly.</p>
<p><b>objcopy</b> can be used to generate S-records by using an output target of <b>srec</b> (e.g., use <b>-O srec</b>).</p>
<p><b>objcopy</b> can be used to generate a raw binary file by using an output target of <b>binary</b> (e.g., use <b>-O binary</b>). When <b>objcopy</b> generates a raw binary file, it will essentially produce a memory dump of the contents of the input object file. All symbols and relocation information will be discarded. The memory dump will start at the load address of the lowest section copied into the output file.</p>
<p>When generating an S-record or a raw binary file, it may be helpful to use <b>-S</b> to remove sections containing debugging information. In some cases <b>-R</b> will be useful to remove sections which contain information that is not needed by the binary file.</p>
<p>Note---<b>objcopy</b> is not able to change the endianness of its input files. If the input format has an endianness (some formats do not), <b>objcopy</b> can only copy the inputs into file formats that have the same endianness or which have no endianness (e.g., <b>srec</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>infile</i></dt> 
 
<dt><i>outfile</i></dt> 
<dd>The input and output files, respectively. If you do not specify <i>outfile</i>, <b>objcopy</b> creates a temporary file and destructively renames the result with the name of <i>infile</i>.</dd> 
<dt><b>-I</b> <i>bfdname</i></dt> 
 
<dt><b>--input-target=</b><i>bfdname</i></dt> 
<dd>Consider the source file's object format to be <i>bfdname</i>, rather than attempting to deduce it.</dd> 
<dt><b>-O</b> <i>bfdname</i></dt> 
 
<dt><b>--output-target=</b><i>bfdname</i></dt> 
<dd>Write the output file using the object format <i>bfdname</i>.</dd> 
<dt><b>-F</b> <i>bfdname</i></dt> 
 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Use <i>bfdname</i> as the object format for both the input and the output file; i.e., simply transfer data from source to destination with no translation.</dd> 
<dt><b>-B</b> <i>bfdarch</i></dt> 
 
<dt><b>--binary-architecture=</b><i>bfdarch</i></dt> 
<dd>Useful when transforming a raw binary input file into an object file. In this case the output architecture can be set to <i>bfdarch</i>. This option will be ignored if the input file has a known <i>bfdarch</i>. You can access this binary data inside a program by referencing the special symbols that are created by the conversion process. These symbols are called _binary_<i>objfile</i>_start, _binary_<i>objfile</i>_end and _binary_<i>objfile</i>_size. e.g. you can transform a picture file into an object file and then access it in your code using these symbols.</dd> 
<dt><b>-j</b> <i>sectionname</i></dt> 
 
<dt><b>--only-section=</b><i>sectionname</i></dt> 
<dd>Copy only the named section from the input file to the output file. This option may be given more than once. Note that using this option inappropriately may make the output file unusable.</dd> 
<dt><b>-R</b> <i>sectionname</i></dt> 
 
<dt><b>--remove-section=</b><i>sectionname</i></dt> 
<dd>Remove any section named <i>sectionname</i> from the output file. This option may be given more than once. Note that using this option inappropriately may make the output file unusable.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--strip-all</b></dt> 
<dd>Do not copy relocation and symbol information from the source file.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--strip-debug</b></dt> 
<dd>Do not copy debugging symbols or sections from the source file.</dd> 
<dt><b>--strip-unneeded</b></dt> 
<dd>Strip all symbols that are not needed for relocation processing.</dd> 
<dt><b>-K</b> <i>symbolname</i></dt> 
 
<dt><b>--keep-symbol=</b><i>symbolname</i></dt> 
<dd>Copy only symbol <i>symbolname</i> from the source file. This option may be given more than once.</dd> 
<dt><b>-N</b> <i>symbolname</i></dt> 
 
<dt><b>--strip-symbol=</b><i>symbolname</i></dt> 
<dd>Do not copy symbol <i>symbolname</i> from the source file. This option may be given more than once.</dd> 
<dt><b>--strip-unneeded-symbol=</b><i>symbolname</i></dt> 
<dd>Do not copy symbol <i>symbolname</i> from the source file unless it is needed by a relocation. This option may be given more than once.</dd> 
<dt><b>-G</b> <i>symbolname</i></dt> 
 
<dt><b>--keep-global-symbol=</b><i>symbolname</i></dt> 
<dd>Keep only symbol <i>symbolname</i> global. Make all other symbols local to the file, so that they are not visible externally. This option may be given more than once.</dd> 
<dt><b>-L</b> <i>symbolname</i></dt> 
 
<dt><b>--localize-symbol=</b><i>symbolname</i></dt> 
<dd>Make symbol <i>symbolname</i> local to the file, so that it is not visible externally. This option may be given more than once.</dd> 
<dt><b>-W</b> <i>symbolname</i></dt> 
 
<dt><b>--weaken-symbol=</b><i>symbolname</i></dt> 
<dd>Make symbol <i>symbolname</i> weak. This option may be given more than once.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--wildcard</b></dt> 
<dd>Permit regular expressions in <i>symbolname</i>s used in other command line options. The question mark (?), asterisk (*), backslash (\) and square brackets ([]) operators can be used anywhere in the symbol name. If the first character of the symbol name is the exclamation point (!) then the sense of the switch is reversed for that symbol. For example:  <pre>          -w -W !foo -W fo*
    </pre> <p>would cause objcopy to weaken all symbols that start with ``fo'' except for the symbol ``foo''.</p> </dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--discard-all</b></dt> 
<dd>Do not copy non-global symbols from the source file.</dd> 
<dt><b>-X</b></dt> 
 
<dt><b>--discard-locals</b></dt> 
<dd>Do not copy compiler-generated local symbols. (These usually start with <b>L</b> or <b>.</b>.)</dd> 
<dt><b>-b</b> <i>byte</i></dt> 
 
<dt><b>--byte=</b><i>byte</i></dt> 
<dd>Keep only every <i>byte</i>th byte of the input file (header data is not affected). <i>byte</i> can be in the range from 0 to <i>interleave</i>-1, where <i>interleave</i> is given by the <b>-i</b> or <b>--interleave</b> option, or the default of 4. This option is useful for creating files to program ROM. It is typically used with an &quot;srec&quot; output target.</dd> 
<dt><b>-i</b> <i>interleave</i></dt> 
 
<dt><b>--interleave=</b><i>interleave</i></dt> 
<dd>Only copy one out of every <i>interleave</i> bytes. Select which byte to copy with the <b>-b</b> or <b>--byte</b> option. The default is 4. <b>objcopy</b> ignores this option if you do not specify either <b>-b</b> or <b>--byte</b>.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--preserve-dates</b></dt> 
<dd>Set the access and modification dates of the output file to be the same as those of the input file.</dd> 
<dt><b>--debugging</b></dt> 
<dd>Convert debugging information, if possible. This is not the default because only certain debugging formats are supported, and the conversion process can be time consuming.</dd> 
<dt><b>--gap-fill</b> <i>val</i></dt> 
<dd>Fill gaps between sections with <i>val</i>. This operation applies to the <i>load address</i> (LMA) of the sections. It is done by increasing the size of the section with the lower address, and filling in the extra space created with <i>val</i>.</dd> 
<dt><b>--pad-to</b> <i>address</i></dt> 
<dd>Pad the output file up to the load address <i>address</i>. This is done by increasing the size of the last section. The extra space is filled in with the value specified by <b>--gap-fill</b> (default zero).</dd> 
<dt><b>--set-start</b> <i>val</i></dt> 
<dd>Set the start address of the new file to <i>val</i>. Not all object file formats support setting the start address.</dd> 
<dt><b>--change-start</b> <i>incr</i></dt> 
 
<dt><b>--adjust-start</b> <i>incr</i></dt> 
<dd>Change the start address by adding <i>incr</i>. Not all object file formats support setting the start address.</dd> 
<dt><b>--change-addresses</b> <i>incr</i></dt> 
 
<dt><b>--adjust-vma</b> <i>incr</i></dt> 
<dd>Change the VMA and LMA addresses of all sections, as well as the start address, by adding <i>incr</i>. Some object file formats do not permit section addresses to be changed arbitrarily. Note that this does not relocate the sections; if the program expects sections to be loaded at a certain address, and this option is used to change the sections such that they are loaded at a different address, the program may fail.</dd> 
<dt><b>--change-section-address</b> <i>section</i><b>{=,+,-}</b><i>val</i></dt> 
 
<dt><b>--adjust-section-vma</b> <i>section</i><b>{=,+,-}</b><i>val</i></dt> 
<dd>Set or change both the VMA address and the LMA address of the named <i>section</i>. If <b>=</b> is used, the section address is set to <i>val</i>. Otherwise, <i>val</i> is added to or subtracted from the section address. See the comments under <b>--change-addresses</b>, above. If <i>section</i> does not exist in the input file, a warning will be issued, unless <b>--no-change-warnings</b> is used.</dd> 
<dt><b>--change-section-lma</b> <i>section</i><b>{=,+,-}</b><i>val</i></dt> 
<dd>Set or change the LMA address of the named <i>section</i>. The LMA address is the address where the section will be loaded into memory at program load time. Normally this is the same as the VMA address, which is the address of the section at program run time, but on some systems, especially those where a program is held in ROM, the two can be different. If <b>=</b> is used, the section address is set to <i>val</i>. Otherwise, <i>val</i> is added to or subtracted from the section address. See the comments under <b>--change-addresses</b>, above. If <i>section</i> does not exist in the input file, a warning will be issued, unless <b>--no-change-warnings</b> is used.</dd> 
<dt><b>--change-section-vma</b> <i>section</i><b>{=,+,-}</b><i>val</i></dt> 
<dd>Set or change the VMA address of the named <i>section</i>. The VMA address is the address where the section will be located once the program has started executing. Normally this is the same as the LMA address, which is the address where the section will be loaded into memory, but on some systems, especially those where a program is held in ROM, the two can be different. If <b>=</b> is used, the section address is set to <i>val</i>. Otherwise, <i>val</i> is added to or subtracted from the section address. See the comments under <b>--change-addresses</b>, above. If <i>section</i> does not exist in the input file, a warning will be issued, unless <b>--no-change-warnings</b> is used.</dd> 
<dt><b>--change-warnings</b></dt> 
 
<dt><b>--adjust-warnings</b></dt> 
<dd>If <b>--change-section-address</b> or <b>--change-section-lma</b> or <b>--change-section-vma</b> is used, and the named section does not exist, issue a warning. This is the default.</dd> 
<dt><b>--no-change-warnings</b></dt> 
 
<dt><b>--no-adjust-warnings</b></dt> 
<dd>Do not issue a warning if <b>--change-section-address</b> or <b>--adjust-section-lma</b> or <b>--adjust-section-vma</b> is used, even if the named section does not exist.</dd> 
<dt><b>--set-section-flags</b> <i>section</i><b>=</b><i>flags</i></dt> 
<dd>Set the flags for the named section. The <i>flags</i> argument is a comma separated string of flag names. The recognized names are <b>alloc</b>, <b>contents</b>, <b>load</b>, <b>noload</b>, <b>readonly</b>, <b>code</b>, <b>data</b>, <b>rom</b>, <b>share</b>, and <b>debug</b>. You can set the <b>contents</b> flag for a section which does not have contents, but it is not meaningful to clear the <b>contents</b> flag of a section which does have contents--just remove the section instead. Not all flags are meaningful for all object file formats.</dd> 
<dt><b>--add-section</b> <i>sectionname</i><b>=</b><i>filename</i></dt> 
<dd>Add a new section named <i>sectionname</i> while copying the file. The contents of the new section are taken from the file <i>filename</i>. The size of the section will be the size of the file. This option only works on file formats which can support sections with arbitrary names.</dd> 
<dt><b>--rename-section</b> <i>oldname</i><b>=</b><i>newname</i><b>[,</b><i>flags</i><b>]</b></dt> 
<dd>Rename a section from <i>oldname</i> to <i>newname</i>, optionally changing the section's flags to <i>flags</i> in the process. This has the advantage over usng a linker script to perform the rename in that the output stays as an object file and does not become a linked executable. <p>This option is particularly helpful when the input format is binary, since this will always create a section called .data. If for example, you wanted instead to create a section called .rodata containing binary data you could use the following command line to achieve it:</p>  <pre>          objcopy -I binary -O &lt;output_format&gt; -B &lt;architecture&gt; \
           --rename-section .data=.rodata,alloc,load,readonly,data,contents \
           &lt;input_binary_file&gt; &lt;output_object_file&gt;
    </pre> </dd> 
<dt><b>--change-leading-char</b></dt> 
<dd>Some object file formats use special characters at the start of symbols. The most common such character is underscore, which compilers often add before every symbol. This option tells <b>objcopy</b> to change the leading character of every symbol when it converts between object file formats. If the object file formats use the same leading character, this option has no effect. Otherwise, it will add a character, or remove a character, or change a character, as appropriate.</dd> 
<dt><b>--remove-leading-char</b></dt> 
<dd>If the first character of a global symbol is a special symbol leading character used by the object file format, remove the character. The most common symbol leading character is underscore. This option will remove a leading underscore from all global symbols. This can be useful if you want to link together objects of different file formats with different conventions for symbol names. This is different from <b>--change-leading-char</b> because it always changes the symbol name when appropriate, regardless of the object file format of the output file.</dd> 
<dt><b>--srec-len=</b><i>ival</i></dt> 
<dd>Meaningful only for srec output. Set the maximum length of the Srecords being produced to <i>ival</i>. This length covers both address, data and crc fields.</dd> 
<dt><b>--srec-forceS3</b></dt> 
<dd>Meaningful only for srec output. Avoid generation of S1/S2 records, creating S3-only record format.</dd> 
<dt><b>--redefine-sym</b> <i>old</i><b>=</b><i>new</i></dt> 
<dd>Change the name of a symbol <i>old</i>, to <i>new</i>. This can be useful when one is trying link two things together for which you have no source, and there are name collisions.</dd> 
<dt><b>--redefine-syms=</b><i>filename</i></dt> 
<dd>Apply <b>--redefine-sym</b> to each symbol pair &quot;<i>old</i> <i>new</i>&quot; listed in the file <i>filename</i>. <i>filename</i> is simply a flat file, with one symbol pair per line. Line comments may be introduced by the hash character. This option may be given more than once.</dd> 
<dt><b>--weaken</b></dt> 
<dd>Change all global symbols in the file to be weak. This can be useful when building an object which will be linked against other objects using the <b>-R</b> option to the linker. This option is only effective when using an object file format which supports weak symbols.</dd> 
<dt><b>--keep-symbols=</b><i>filename</i></dt> 
<dd>Apply <b>--keep-symbol</b> option to each symbol listed in the file <i>filename</i>. <i>filename</i> is simply a flat file, with one symbol name per line. Line comments may be introduced by the hash character. This option may be given more than once.</dd> 
<dt><b>--strip-symbols=</b><i>filename</i></dt> 
<dd>Apply <b>--strip-symbol</b> option to each symbol listed in the file <i>filename</i>. <i>filename</i> is simply a flat file, with one symbol name per line. Line comments may be introduced by the hash character. This option may be given more than once.</dd> 
<dt><b>--strip-unneeded-symbols=</b><i>filename</i></dt> 
<dd>Apply <b>--strip-unneeded-symbol</b> option to each symbol listed in the file <i>filename</i>. <i>filename</i> is simply a flat file, with one symbol name per line. Line comments may be introduced by the hash character. This option may be given more than once.</dd> 
<dt><b>--keep-global-symbols=</b><i>filename</i></dt> 
<dd>Apply <b>--keep-global-symbol</b> option to each symbol listed in the file <i>filename</i>. <i>filename</i> is simply a flat file, with one symbol name per line. Line comments may be introduced by the hash character. This option may be given more than once.</dd> 
<dt><b>--localize-symbols=</b><i>filename</i></dt> 
<dd>Apply <b>--localize-symbol</b> option to each symbol listed in the file <i>filename</i>. <i>filename</i> is simply a flat file, with one symbol name per line. Line comments may be introduced by the hash character. This option may be given more than once.</dd> 
<dt><b>--weaken-symbols=</b><i>filename</i></dt> 
<dd>Apply <b>--weaken-symbol</b> option to each symbol listed in the file <i>filename</i>. <i>filename</i> is simply a flat file, with one symbol name per line. Line comments may be introduced by the hash character. This option may be given more than once.</dd> 
<dt><b>--alt-machine-code=</b><i>index</i></dt> 
<dd>If the output architecture has alternate machine codes, use the <i>index</i>th code instead of the default one. This is useful in case a machine is assigned an official code and the tool-chain adopts the new code, but other applications still depend on the original code being used.</dd> 
<dt><b>--writable-text</b></dt> 
<dd>Mark the output text as writable. This option isn't meaningful for all object file formats.</dd> 
<dt><b>--readonly-text</b></dt> 
<dd>Make the output text write protected. This option isn't meaningful for all object file formats.</dd> 
<dt><b>--pure</b></dt> 
<dd>Mark the output file as demand paged. This option isn't meaningful for all object file formats.</dd> 
<dt><b>--impure</b></dt> 
<dd>Mark the output file as impure. This option isn't meaningful for all object file formats.</dd> 
<dt><b>--prefix-symbols=</b><i>string</i></dt> 
<dd>Prefix all symbols in the output file with <i>string</i>.</dd> 
<dt><b>--prefix-sections=</b><i>string</i></dt> 
<dd>Prefix all section names in the output file with <i>string</i>.</dd> 
<dt><b>--prefix-alloc-sections=</b><i>string</i></dt> 
<dd>Prefix all the names of all allocated sections in the output file with <i>string</i>.</dd> 
<dt><b>--add-gnu-debuglink=</b><i>path-to-file</i></dt> 
<dd>Creates a .gnu_debuglink section which contains a reference to <i>path-to-file</i> and adds it to the output file.</dd> 
<dt><b>--only-keep-debug</b></dt> 
<dd>Strip a file, removing any sections that would be stripped by <b>--strip-debug</b> and leaving the debugging sections. <p>The intention is that this option will be used in conjunction with <b>--add-gnu-debuglink</b> to create a two part executable. One a stripped binary which will occupy less space in RAM and in a distribution and the second a debugging information file which is only needed if debugging abilities are required. The suggested procedure to create these files is as follows:</p> </dd>
</dl> <dl> 
<dt>1.&lt;Link the executable as normal. Assuming that is is called&gt;</dt> 
<dd>&quot;foo&quot; then...</dd> 
<dt>1.&lt;Run &quot;objcopy --only-keep-debug foo foo.dbg&quot; to&gt;</dt> 
<dd>create a file containing the debugging info.</dd> 
<dt>1.&lt;Run &quot;objcopy --strip-debug foo&quot; to create a&gt;</dt> 
<dd>stripped executable.</dd> 
<dt>1.&lt;Run &quot;objcopy --add-gnu-debuglink=foo.dbg foo&quot;&gt;</dt> 
<dd>to add a link to the debugging info into the stripped executable.</dd>
</dl> <p>Note - the choice of &quot;.dbg&quot; as an extension for the debug info file is arbitrary. Also the &quot;--only-keep-debug&quot; step is optional. You could instead do this:</p>
<dl> 
<dt>1.&lt;Link the executable as normal.&gt;</dt> 
 
<dt>1.&lt;Copy &quot;foo&quot; to &quot;foo.full&quot;&gt;</dt> 
 
<dt>1.&lt;Run &quot;objcopy --strip-debug foo&quot;&gt;</dt> 
 
<dt>1.&lt;Run &quot;objcopy --add-gnu-debuglink=foo.full foo&quot;&gt;</dt> 

</dl> <p>ie the file pointed to by the <b>--add-gnu-debuglink</b> can be the full executable. It does not have to be a file created by the <b>--only-keep-debug</b> switch.</p> <dl> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show the version number of <b>objcopy</b>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Verbose output: list all object files modified. In the case of archives, <b>objcopy -V</b> lists all members of the archive.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a summary of the options to <b>objcopy</b>.</dd> 
<dt><b>--info</b></dt> 
<dd>Display a list showing all architectures and object formats available.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ld/">ld</a></i>(1), <i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
