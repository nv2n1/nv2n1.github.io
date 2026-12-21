---

title: "strip(1)"
name: "strip"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strip/"
description: "strip – discard symbols and other data from object files"
---

<p>strip – discard symbols and other data from object files</p> <h2>SYNOPSIS</h2>
<pre><code>strip [-F bfdname |--target=bfdname]
  
   [-I bfdname |--input-target=bfdname]
  
   [-O bfdname |--output-target=bfdname]
  
   [-s|--strip-all]
  
   [-S|-g|-d|--strip-debug]
  
   [--strip-dwo]
  
   [-K symbolname|--keep-symbol=symbolname]
  
   [-M|--merge-notes][--no-merge-notes]
  
   [-N symbolname |--strip-symbol=symbolname]
  
   [-w|--wildcard]
  
   [-x|--discard-all] [-X |--discard-locals]
  
   [-R sectionname |--remove-section=sectionname]
  
   [--keep-section=sectionpattern]
  
   [--remove-relocations=sectionpattern]
  
   [--strip-section-headers]
  
   [-o file] [-p|--preserve-dates]
  
   [-D|--enable-deterministic-archives]
  
   [-U|--disable-deterministic-archives]
  
   [--keep-section-symbols]
  
   [--keep-file-symbols]
  
   [--only-keep-debug]
  
   [--plugin name]
  
   [-v |--verbose] [-V|--version]
  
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
<dd>Remove any section named <i>sectionname</i> from the output file, in addition to whatever sections would otherwise be removed. This option may be given more than once. Note that using this option inappropriately may make the output file unusable. The wildcard character <b>*</b> may be given at the end of <i>sectionname</i>. If so, then any section starting with <i>sectionname</i> will be removed. <p>If the first character of <i>sectionpattern</i> is the exclamation point (!) then matching sections will not be removed even if an earlier use of <b>--remove-section</b> on the same command line would otherwise remove it. For example:</p>  <pre>          --remove-section=.text.* --remove-section=!.text.foo
    </pre> <p>will remove all sections matching the pattern '.text.*', but will not remove the section '.text.foo'.</p> </dd> 
<dt><b>--keep-section=</b><i>sectionpattern</i></dt> 
<dd>When removing sections from the output file, keep sections that match <i>sectionpattern</i>.</dd> 
<dt><b>--remove-relocations=</b><i>sectionpattern</i></dt> 
<dd>Remove relocations from the output file for any section matching <i>sectionpattern</i>. This option may be given more than once. Note that using this option inappropriately may make the output file unusable. Wildcard characters are accepted in <i>sectionpattern</i>. For example:  <pre>          --remove-relocations=.text.*
    </pre> <p>will remove the relocations for all sections matching the patter '.text.*'.</p> <p>If the first character of <i>sectionpattern</i> is the exclamation point (!) then matching sections will not have their relocation removed even if an earlier use of <b>--remove-relocations</b> on the same command line would otherwise cause the relocations to be removed. For example:</p>  <pre>          --remove-relocations=.text.* --remove-relocations=!.text.foo
    </pre> <p>will remove all relocations for sections matching the pattern '.text.*', but will not remove relocations for the section '.text.foo'.</p> </dd> 
<dt><b>--strip-section-headers</b></dt> 
<dd>Strip section headers. This option is specific to ELF files. Implies <b>--strip-all</b> and <b>--merge-notes</b>.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--strip-all</b></dt> 
<dd>Remove all symbols.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>-S</b></dt> 
 
<dt><b>-d</b></dt> 
 
<dt><b>--strip-debug</b></dt> 
<dd>Remove debugging symbols only.</dd> 
<dt><b>--strip-dwo</b></dt> 
<dd>Remove the contents of all DWARF .dwo sections, leaving the remaining debugging sections and all symbols intact. See the description of this option in the <b>objcopy</b> section for more information.</dd> 
<dt><b>--strip-unneeded</b></dt> 
<dd>Remove all symbols that are not needed for relocation processing in addition to debugging symbols and sections stripped by <b>--strip-debug</b>.</dd> 
<dt><b>-K</b> <i>symbolname</i></dt> 
 
<dt><b>--keep-symbol=</b><i>symbolname</i></dt> 
<dd>When stripping symbols, keep symbol <i>symbolname</i> even if it would normally be stripped. This option may be given more than once.</dd> 
<dt><b>-M</b></dt> 
 
<dt><b>--merge-notes</b></dt> 
 
<dt><b>--no-merge-notes</b></dt> 
<dd>For ELF files, attempt (or do not attempt) to reduce the size of any SHT_NOTE type sections by removing duplicate notes. The default is to attempt this reduction unless stripping debug or DWO information.</dd> 
<dt><b>-N</b> <i>symbolname</i></dt> 
 
<dt><b>--strip-symbol=</b><i>symbolname</i></dt> 
<dd>Remove symbol <i>symbolname</i> from the source file. This option may be given more than once, and may be combined with strip options other than <b>-K</b>.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Put the stripped output in <i>file</i>, rather than replacing the existing file. When this argument is used, only one <i>objfile</i> argument may be specified.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--preserve-dates</b></dt> 
<dd>Preserve the access and modification dates of the file.</dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--enable-deterministic-archives</b></dt> 
<dd>Operate in <i>deterministic</i> mode. When copying archive members and writing the archive index, use zero for UIDs, GIDs, timestamps, and use consistent file modes for all files. <p>If <i>binutils</i> was configured with <b>--enable-deterministic-archives</b>, then this mode is on by default. It can be disabled with the <b>-U</b> option, below.</p> </dd> 
<dt><b>-U</b></dt> 
 
<dt><b>--disable-deterministic-archives</b></dt> 
<dd>Do <i>not</i> operate in <i>deterministic</i> mode. This is the inverse of the <b>-D</b> option, above: when copying archive members and writing the archive index, use their actual UID, GID, timestamp, and file mode values. <p>This is the default unless <i>binutils</i> was configured with <b>--enable-deterministic-archives</b>.</p> </dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--wildcard</b></dt> 
<dd>Permit regular expressions in <i>symbolname</i>s used in other command line options. The question mark (?), asterisk (*), backslash (\) and square brackets ([]) operators can be used anywhere in the symbol name. If the first character of the symbol name is the exclamation point (!) then the sense of the switch is reversed for that symbol. For example:  <pre>          -w -K !foo -K fo*
    </pre> <p>would cause strip to only keep symbols that start with the letters &quot;fo&quot;, but to discard the symbol &quot;foo&quot;.</p> </dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--discard-all</b></dt> 
<dd>Remove non-global symbols.</dd> 
<dt><b>-X</b></dt> 
 
<dt><b>--discard-locals</b></dt> 
<dd>Remove compiler-generated local symbols. (These usually start with <b>L</b> or <b>.</b>.)</dd> 
<dt><b>--keep-section-symbols</b></dt> 
<dd>When stripping a file, perhaps with <b>--strip-debug</b> or <b>--strip-unneeded</b>, retain any symbols specifying section names, which would otherwise get stripped.</dd> 
<dt><b>--keep-file-symbols</b></dt> 
<dd>When stripping a file, perhaps with <b>--strip-debug</b> or <b>--strip-unneeded</b>, retain any symbols specifying source file names, which would otherwise get stripped.</dd> 
<dt><b>--only-keep-debug</b></dt> 
<dd>Strip a file, emptying the contents of any sections that would not be stripped by <b>--strip-debug</b> and leaving the debugging sections intact. In ELF files, this preserves all the note sections in the output as well. <p>Note - the section headers of the stripped sections are preserved, including their sizes, but the contents of the section are discarded. The section headers are preserved so that other tools can match up the debuginfo file with the real executable, even if that executable has been relocated to a different address space.</p> <p>The intention is that this option will be used in conjunction with <b>--add-gnu-debuglink</b> to create a two part executable. One a stripped binary which will occupy less space in RAM and in a distribution and the second a debugging information file which is only needed if debugging abilities are required. The suggested procedure to create these files is as follows:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Link the executable as normal. Assuming that it is called &quot;foo&quot; then...</dd> 
<dt>2.</dt> 
<dd>Run &quot;objcopy --only-keep-debug foo foo.dbg&quot; to create a file containing the debugging info.</dd> 
<dt>3.</dt> 
<dd>Run &quot;strip --strip-debug foo&quot; to create a stripped executable.</dd> 
<dt>4.</dt> 
<dd>Run &quot;objcopy --add-gnu-debuglink=foo.dbg foo&quot; to add a link to the debugging info into the stripped executable.</dd>
</dl> <p>Note---the choice of &quot;.dbg&quot; as an extension for the debug info file is arbitrary. Also the &quot;--only-keep-debug&quot; step is optional. You could instead do this:</p>
<dl> 
<dt>1.</dt> 
<dd>Link the executable as normal.</dd> 
<dt>2.</dt> 
<dd>Copy &quot;foo&quot; to &quot;foo.full&quot;.</dd> 
<dt>3.</dt> 
<dd>Run &quot;strip --strip-debug foo&quot;.</dd> 
<dt>4.</dt> 
<dd>Run &quot;objcopy --add-gnu-debuglink=foo.full foo&quot;.</dd>
</dl> <p>i.e., the file pointed to by the <b>--add-gnu-debuglink</b> can be the full executable. It does not have to be a file created by the <b>--only-keep-debug</b> switch.</p>
<p>Note---this switch is only intended for use on fully linked files. It does not make sense to use it on object files where the debugging information may be incomplete. Besides the gnu_debuglink feature currently only supports the presence of one filename containing debugging information, not multiple filenames on a one-per-object-file basis.</p> <dl> 
<dt><b>--plugin</b> <i>name</i></dt> 
<dd>Load the plugin called <i>name</i> to add support for extra target types. This option is only available if the toolchain has been built with plugin support enabled. <p>If <b>--plugin</b> is not provided, but plugin support has been enabled then <b>strip</b> iterates over the files in <i>${libdir}/bfd-plugins</i> in alphabetic order and the first plugin that claims the object in question is used.</p> <p>Please note that this plugin search directory is <i>not</i> the one used by <b>ld</b>'s <b>-plugin</b> option. In order to make <b>strip</b> use the linker plugin it must be copied into the <i>${libdir}/bfd-plugins</i> directory. For GCC based compilations the linker plugin is called <i>liblto_plugin.so.0.0.0</i>. For Clang based compilations it is called <i>LLVMgold.so</i>. The GCC plugin is always backwards compatible with earlier versions, so it is sufficient to just copy the newest one.</p> </dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show the version number for <b>strip</b>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Verbose output: list all object files modified. In the case of archives, <b>strip -v</b> lists all members of the archive.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
