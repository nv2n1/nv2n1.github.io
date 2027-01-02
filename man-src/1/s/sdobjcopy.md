---
title: "sdobjcopy(1)"
name: "sdobjcopy"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdobjcopy/"
description: "sdobjcopy – copy and translate object files. A part of SDCC"
---

<p>sdobjcopy – copy and translate object files. A part of SDCC</p> <h2>SYNOPSIS</h2>
<pre><code>sdobjcopy [option(s)] in-file [out-file]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Copies a binary file, possibly transforming it in the process The options are:</dd>
</dl>
<dl> 
<dt><b>-I</b> <b>--input-target</b> &lt;bfdname&gt;</dt> 
<dd>Assume input file is in format &lt;bfdname&gt;</dd> 
<dt><b>-O</b> <b>--output-target</b> &lt;bfdname&gt;</dt> 
<dd>Create an output file in format &lt;bfdname&gt;</dd> 
<dt><b>-B</b> <b>--binary-architecture</b> &lt;arch&gt;</dt> 
<dd>Set output arch, when input is arch-less</dd> 
<dt><b>-F</b> <b>--target</b> &lt;bfdname&gt;</dt> 
<dd>Set both input and output format to &lt;bfdname&gt;</dd> 
<dt><b>--debugging</b></dt> 
<dd>Convert debugging information, if possible</dd> 
<dt><b>-p</b> <b>--preserve-dates</b></dt> 
<dd>Copy modified/access timestamps to the output</dd> 
<dt><b>-D</b> <b>--enable-deterministic-archives</b></dt> 
<dd>Produce deterministic output when stripping archives</dd> 
<dt><b>-U</b> <b>--disable-deterministic-archives</b></dt> 
<dd>Disable <b>-D</b> behavior (default)</dd> 
<dt><b>-j</b> <b>--only-section</b> &lt;name&gt;</dt> 
<dd>Only copy section &lt;name&gt; into the output</dd> 
<dt><b>--add-gnu-debuglink=</b>&lt;file&gt;</dt> 
<dd>Add section .gnu_debuglink linking to &lt;file&gt;</dd> 
<dt><b>-R</b> <b>--remove-section</b> &lt;name&gt;</dt> 
<dd>Remove section &lt;name&gt; from the output</dd> 
<dt><b>-S</b> <b>--strip-all</b></dt> 
<dd>Remove all symbol and relocation information</dd> 
<dt><b>-g</b> <b>--strip-debug</b></dt> 
<dd>Remove all debugging symbols &amp; sections</dd> 
<dt><b>--strip-dwo</b></dt> 
<dd>Remove all DWO sections</dd> 
<dt><b>--strip-unneeded</b></dt> 
<dd>Remove all symbols not needed by relocations</dd> 
<dt><b>-N</b> <b>--strip-symbol</b> &lt;name&gt;</dt> 
<dd>Do not copy symbol &lt;name&gt;</dd> 
<dt><b>--strip-unneeded-symbol</b> &lt;name&gt;</dt> 
<dd>Do not copy symbol &lt;name&gt; unless needed by</dd>
<dd>relocations</dd></dl>
<dl> 
<dt><b>--only-keep-debug</b></dt> 
<dd>Strip everything but the debug information</dd> 
<dt><b>--extract-dwo</b></dt> 
<dd>Copy only DWO sections</dd> 
<dt><b>--extract-symbol</b></dt> 
<dd>Remove section contents but keep symbols</dd> 
<dt><b>-K</b> <b>--keep-symbol</b> &lt;name&gt;</dt> 
<dd>Do not strip symbol &lt;name&gt;</dd> 
<dt><b>--keep-file-symbols</b></dt> 
<dd>Do not strip file symbol(s)</dd> 
<dt><b>--localize-hidden</b></dt> 
<dd>Turn all ELF hidden symbols into locals</dd> 
<dt><b>-L</b> <b>--localize-symbol</b> &lt;name&gt;</dt> 
<dd>Force symbol &lt;name&gt; to be marked as a local</dd> 
<dt><b>--globalize-symbol</b> &lt;name&gt;</dt> 
<dd>Force symbol &lt;name&gt; to be marked as a global</dd> 
<dt><b>-G</b> <b>--keep-global-symbol</b> &lt;name&gt;</dt> 
<dd>Localize all symbols except &lt;name&gt;</dd> 
<dt><b>-W</b> <b>--weaken-symbol</b> &lt;name&gt;</dt> 
<dd>Force symbol &lt;name&gt; to be marked as a weak</dd> 
<dt><b>--weaken</b></dt> 
<dd>Force all global symbols to be marked as weak</dd> 
<dt><b>-w</b> <b>--wildcard</b></dt> 
<dd>Permit wildcard in symbol comparison</dd> 
<dt><b>-x</b> <b>--discard-all</b></dt> 
<dd>Remove all non-global symbols</dd> 
<dt><b>-X</b> <b>--discard-locals</b></dt> 
<dd>Remove any compiler-generated symbols</dd> 
<dt><b>-i</b> <b>--interleave</b> [&lt;number&gt;]</dt> 
<dd>Only copy N out of every &lt;number&gt; bytes</dd> 
<dt><b>--interleave-width</b> &lt;number&gt;</dt> 
<dd>Set N for <b>--interleave</b></dd> 
<dt><b>-b</b> <b>--byte</b> &lt;num&gt;</dt> 
<dd>Select byte &lt;num&gt; in every interleaved block</dd> 
<dt><b>--gap-fill</b> &lt;val&gt;</dt> 
<dd>Fill gaps between sections with &lt;val&gt;</dd> 
<dt><b>--pad-to</b> &lt;addr&gt;</dt> 
<dd>Pad the last section up to address &lt;addr&gt;</dd> 
<dt><b>--set-start</b> &lt;addr&gt;</dt> 
<dd>Set the start address to &lt;addr&gt;</dd> 
<dt>{--change-start|--adjust-start} &lt;incr&gt;</dt> 
<dd>Add &lt;incr&gt; to the start address</dd> 
<dt>{--change-addresses|--adjust-vma} &lt;incr&gt;</dt> 
<dd>Add &lt;incr&gt; to LMA, VMA and start addresses</dd> 
<dt>{--change-section-address|--adjust-section-vma} &lt;name&gt;{=|+|-}&lt;val&gt;</dt> 
<dd>Change LMA and VMA of section &lt;name&gt; by &lt;val&gt;</dd> 
<dt><b>--change-section-lma</b> &lt;name&gt;{=|+|-}&lt;val&gt;</dt> 
<dd>Change the LMA of section &lt;name&gt; by &lt;val&gt;</dd> 
<dt><b>--change-section-vma</b> &lt;name&gt;{=|+|-}&lt;val&gt;</dt> 
<dd>Change the VMA of section &lt;name&gt; by &lt;val&gt;</dd> 
<dt>{--[no-]change-warnings|--[no-]adjust-warnings}</dt> 
<dd>Warn if a named section does not exist</dd> 
<dt><b>--set-section-flags</b> &lt;name&gt;=&lt;flags&gt;</dt> 
<dd>Set section &lt;name&gt;'s properties to &lt;flags&gt;</dd> 
<dt><b>--add-section</b> &lt;name&gt;=&lt;file&gt;</dt> 
<dd>Add section &lt;name&gt; found in &lt;file&gt; to output</dd>
</dl>
<p><b>--rename-section</b> &lt;old&gt;=&lt;new&gt;[,&lt;flags&gt;] Rename section &lt;old&gt; to &lt;new&gt;</p>
<dl> 
<dt><b>--long-section-names</b> {enable|disable|keep}</dt> 
<dd>Handle long section names in Coff objects.</dd> 
<dt><b>--change-leading-char</b></dt> 
<dd>Force output format's leading character style</dd> 
<dt><b>--remove-leading-char</b></dt> 
<dd>Remove leading character from global symbols</dd> 
<dt><b>--reverse-bytes=</b>&lt;num&gt;</dt> 
<dd>Reverse &lt;num&gt; bytes at a time, in output sections with content</dd> 
<dt><b>--redefine-sym</b> &lt;old&gt;=&lt;new&gt;</dt> 
<dd>Redefine symbol name &lt;old&gt; to &lt;new&gt;</dd> 
<dt><b>--redefine-syms</b> &lt;file&gt; <b>--redefine-sym</b> for all symbol pairs</dt> 
<dd>listed in &lt;file&gt;</dd> 
<dt><b>--srec-len</b> &lt;number&gt;</dt> 
<dd>Restrict the length of generated Srecords</dd> 
<dt><b>--srec-forceS3</b></dt> 
<dd>Restrict the type of generated Srecords to S3</dd>
</dl>
<p><b>--strip-symbols</b> &lt;file&gt; <b>-N</b> for all symbols listed in &lt;file&gt;</p>
<dl> 
<dt><b>--strip-unneeded-symbols</b> &lt;file&gt;</dt> 
<dd><b>--strip-unneeded-symbol</b> for all symbols listed</dd>
<dd>in &lt;file&gt;</dd></dl>
<p><b>--keep-symbols</b> &lt;file&gt; <b>-K</b> for all symbols listed in &lt;file&gt;</p>
<p><b>--localize-symbols</b> &lt;file&gt; <b>-L</b> for all symbols listed in &lt;file&gt;</p>
<p><b>--globalize-symbols</b> &lt;file&gt; <b>--globalize-symbol</b> for all in &lt;file&gt;</p>
<p><b>--keep-global-symbols</b> &lt;file&gt; <b>-G</b> for all symbols listed in &lt;file&gt;</p>
<p><b>--weaken-symbols</b> &lt;file&gt; <b>-W</b> for all symbols listed in &lt;file&gt;</p>
<dl> 
<dt><b>--alt-machine-code</b> &lt;index&gt;</dt> 
<dd>Use the target's &lt;index&gt;'th alternative machine</dd> 
<dt><b>--writable-text</b></dt> 
<dd>Mark the output text as writable</dd> 
<dt><b>--readonly-text</b></dt> 
<dd>Make the output text write protected</dd> 
<dt><b>--pure</b></dt> 
<dd>Mark the output file as demand paged</dd> 
<dt><b>--impure</b></dt> 
<dd>Mark the output file as impure</dd> 
<dt><b>--prefix-symbols</b> &lt;prefix&gt;</dt> 
<dd>Add &lt;prefix&gt; to start of every symbol name</dd> 
<dt><b>--prefix-sections</b> &lt;prefix&gt;</dt> 
<dd>Add &lt;prefix&gt; to start of every section name</dd> 
<dt><b>--prefix-alloc-sections</b> &lt;prefix&gt;</dt> 
<dd>Add &lt;prefix&gt; to start of every allocatable</dd>
<dd>section name</dd></dl>
<dl> 
<dt><b>--file-alignment</b> &lt;num&gt;</dt> 
<dd>Set PE file alignment to &lt;num&gt;</dd> 
<dt><b>--heap</b> &lt;reserve&gt;[,&lt;commit&gt;]</dt> 
<dd>Set PE reserve/commit heap to &lt;reserve&gt;/ &lt;commit&gt;</dd> 
<dt><b>--image-base</b> &lt;address&gt;</dt> 
<dd>Set PE image base to &lt;address&gt;</dd> 
<dt><b>--section-alignment</b> &lt;num&gt;</dt> 
<dd>Set PE section alignment to &lt;num&gt;</dd> 
<dt><b>--stack</b> &lt;reserve&gt;[,&lt;commit&gt;]</dt> 
<dd>Set PE reserve/commit stack to &lt;reserve&gt;/ &lt;commit&gt;</dd> 
<dt><b>--subsystem</b> &lt;name&gt;[:&lt;version&gt;]</dt> 
<dd>Set PE subsystem to &lt;name&gt; [&amp; &lt;version&gt;]</dd> 
<dt><b>--compress-debug-sections</b></dt> 
<dd>Compress DWARF debug sections using zlib</dd> 
<dt><b>--decompress-debug-sections</b></dt> 
<dd>Decompress DWARF debug sections using zlib</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>List all object files modified</dd> 
<dt>@&lt;file&gt;</dt> 
<dd>Read options from &lt;file&gt;</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>Display this program's version number</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display this output</dd> 
<dt><b>--info</b></dt> 
<dd>List object formats &amp; architectures supported</dd>
</dl>
<p>/usr/bin/sdobjcopy: supported targets: asxxxx srec symbolsrec binary ihex</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://sourceforge.net/tracker/?group_id=599@report_bugs_to@atid=100599&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Free Software Foundation, Inc. This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or (at your option) any later version. This program has absolutely no warranty.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>objcopy</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>objcopy</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info objcopy</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
