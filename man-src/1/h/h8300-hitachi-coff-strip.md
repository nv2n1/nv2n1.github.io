---
title: "h8300-hitachi-coff-strip(1)"
name: "h8300-hitachi-coff-strip"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-strip/"
description: "strip – Discard symbols from object files."
---

<p>strip – Discard symbols from object files.</p> <h2>SYNOPSIS</h2>
<pre><code>strip [-F bfdname ⎪--target=bfdname]
[-I bfdname ⎪--input-target=bfdname]
[-O bfdname ⎪--output-target=bfdname]
[-s⎪--strip-all]
[-S⎪-g⎪-d⎪--strip-debug]
[-K symbolname ⎪--keep-symbol=symbolname]
[-N symbolname ⎪--strip-symbol=symbolname]
[-w⎪--wildcard]
[-x⎪--discard-all] [-X ⎪--discard-locals]
[-R sectionname ⎪--remove-section=sectionname]
[-o file] [-p⎪--preserve-dates]
[--only-keep-debug]
[-v ⎪--verbose] [-V⎪--version]
[--help] [--info]
objfile...</code></pre><h2>DESCRIPTION</h2>
<p>GNU <b>strip</b> discards all symbols from object files <i>objfile</i>. The list of object files may include archives. At least one object file must be given.</p>
<p><b>strip</b> modifies the files named in its argument, rather than writing modified copies under different names.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b> <i>bfdname</i></dt> 
 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Treat the original <i>objfile</i> as a file with the object code format <i>bfdname</i>, and rewrite it in the same format.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a summary of the options to <b>strip</b> and exit.</dd> 
<dt><b>--info</b></dt> 
<dd>Display a list showing all architectures and object formats available.</dd> 
<dt><b>-I</b> <i>bfdname</i></dt> 
 
<dt><b>--input-target=</b><i>bfdname</i></dt> 
<dd>Treat the original <i>objfile</i> as a file with the object code format <i>bfdname</i>.</dd> 
<dt><b>-O</b> <i>bfdname</i></dt> 
 
<dt><b>--output-target=</b><i>bfdname</i></dt> 
<dd>Replace <i>objfile</i> with a file in the output format <i>bfdname</i>.</dd> 
<dt><b>-R</b> <i>sectionname</i></dt> 
 
<dt><b>--remove-section=</b><i>sectionname</i></dt> 
<dd>Remove any section named <i>sectionname</i> from the output file. This option may be given more than once. Note that using this option inappropriately may make the output file unusable.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--strip-all</b></dt> 
<dd>Remove all symbols.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>-S</b></dt> 
 
<dt><b>-d</b></dt> 
 
<dt><b>--strip-debug</b></dt> 
<dd>Remove debugging symbols only.</dd> 
<dt><b>--strip-unneeded</b></dt> 
<dd>Remove all symbols that are not needed for relocation processing.</dd> 
<dt><b>-K</b> <i>symbolname</i></dt> 
 
<dt><b>--keep-symbol=</b><i>symbolname</i></dt> 
<dd>Keep only symbol <i>symbolname</i> from the source file. This option may be given more than once.</dd> 
<dt><b>-N</b> <i>symbolname</i></dt> 
 
<dt><b>--strip-symbol=</b><i>symbolname</i></dt> 
<dd>Remove symbol <i>symbolname</i> from the source file. This option may be given more than once, and may be combined with strip options other than <b>-K</b>.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Put the stripped output in <i>file</i>, rather than replacing the existing file. When this argument is used, only one <i>objfile</i> argument may be specified.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--preserve-dates</b></dt> 
<dd>Preserve the access and modification dates of the file.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--wildcard</b></dt> 
<dd>Permit regular expressions in <i>symbolname</i>s used in other command line options. The question mark (?), asterisk (*), backslash (\) and square brackets ([]) operators can be used anywhere in the symbol name. If the first character of the symbol name is the exclamation point (!) then the sense of the switch is reversed for that symbol. For example:  <pre>          -w -K !foo -K fo*
    </pre> <p>would cause strip to only keep symbols that start with the letters ``fo'', but to discard the symbol ``foo''.</p> </dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--discard-all</b></dt> 
<dd>Remove non-global symbols.</dd> 
<dt><b>-X</b></dt> 
 
<dt><b>--discard-locals</b></dt> 
<dd>Remove compiler-generated local symbols. (These usually start with <b>L</b> or <b>.</b>.)</dd> 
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
 
<dt>1.&lt;Run &quot;strip --strip-debug foo&quot;&gt;</dt> 
 
<dt>1.&lt;Run &quot;objcopy --add-gnu-debuglink=foo.full foo&quot;&gt;</dt> 

</dl> <p>ie the file pointed to by the <b>--add-gnu-debuglink</b> can be the full executable. It does not have to be a file created by the <b>--only-keep-debug</b> switch.</p> <dl> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show the version number for <b>strip</b>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Verbose output: list all object files modified. In the case of archives, <b>strip -v</b> lists all members of the archive.</dd>
</dl> <h2>SEE ALSO</h2>
<p>the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
