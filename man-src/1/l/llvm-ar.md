---

title: "llvm-ar(1)"
name: "llvm-ar"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-ar/"
description: "llvm-ar – LLVM archiver"
---

<p>llvm-ar – LLVM archiver</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-ar [-]{dmpqrstx}[abcDilLNoOPsSTuUvV] [relpos] [count]
    archive [files…]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-ar</b> command is similar to the common Unix utility, <b>ar</b>. It archives several files, such as objects and LLVM bitcode files into a single archive library that can be linked into a program. However, the archive can contain any kind of file. By default, <b>llvm-ar</b> generates a symbol table that makes linking faster because only the symbol table needs to be consulted, not each individual file member of the archive.</p>
<p>The <b>llvm-ar</b> command can be used to <i>read</i> archive files in SVR4, GNU, BSD , Big Archive, and Darwin format, and <i>write</i> in the GNU, BSD, Big Archive, and Darwin style archive files. If an SVR4 format archive is used with the <b>r</b> (replace), <b>d</b> (delete), <b>m</b> (move) or <b>q</b> (quick update) operations, the archive will be reconstructed in the format defined by <b>--format</b>.</p>
<p>Here’s where <b>llvm-ar</b> departs from previous <b>ar</b> implementations:</p>
<p><i>The following option is not supported</i></p> <p>[f] - truncate inserted filenames</p><p><i>The following options are ignored for compatibility</i></p> <p>–plugin=&lt;string&gt; - load a plugin which adds support for other file formats</p><p>[l] - ignored in <b>ar</b></p>
<p><i>Symbol Table</i></p> <p>Since <b>llvm-ar</b> supports bitcode files, the symbol table it creates includes both native and bitcode symbols.</p><p><i>Deterministic Archives</i></p> <p>By default, <b>llvm-ar</b> always uses zero for timestamps and UIDs/GIDs to write archives in a deterministic mode. This is equivalent to the <b>D</b> modifier being enabled by default. If you wish to maintain compatibility with other <b>ar</b> implementations, you can pass the <b>U</b> modifier to write actual timestamps and UIDs/GIDs.</p><p><i>Windows Paths</i></p> <p>When on Windows <b>llvm-ar</b> treats the names of archived <i>files</i> in the same case sensitive manner as the operating system. When on a non-Windows machine <b>llvm-ar</b> does not consider character case.</p><h2>OPTIONS</h2>
<p><b>llvm-ar</b> operations are compatible with other <b>ar</b> implementations. However, there are a few modifiers (<b>L</b>) that are not found in other <b>ar</b> implementations. The options for <b>llvm-ar</b> specify a single basic Operation to perform on the archive, a variety of Modifiers for that Operation, the name of the archive file, and an optional list of file names. If the <i>files</i> option is not specified, it generally means either “none” or “all” members, depending on the operation. The Options, Operations and Modifiers are explained in the sections below.</p>
<p>The minimal set of options is at least one operator and the name of the archive.</p> <h3>Operations</h3> <dl> 
<dt><b>d [NT]</b></dt> 
<dd>Delete files from the <b>archive</b>. The <b>N</b> and <b>T</b> modifiers apply to this operation. The <i>files</i> options specify which members should be removed from the archive. It is not an error if a specified file does not appear in the archive. If no <i>files</i> are specified, the archive is not modified.</dd>
</dl><dl> 
<dt><b>m [abi]</b></dt> 
<dd>Move files from one location in the <b>archive</b> to another. The <b>a</b>, <b>b</b>, and <b>i</b> modifiers apply to this operation. The <i>files</i> will all be moved to the location given by the modifiers. If no modifiers are used, the files will be moved to the end of the archive. If no <i>files</i> are specified, the archive is not modified.</dd>
</dl><dl> 
<dt><b>p [v]</b></dt> 
<dd>Print <i>files</i> to the standard output stream. If no <i>files</i> are specified, the entire <b>archive</b> is printed. With the <b>v</b> modifier, <b>llvm-ar</b> also prints out the name of the file being output. Printing binary files is ill-advised as they might confuse your terminal settings. The <b>p</b> operation never modifies the archive.</dd>
</dl><dl> 
<dt><b>q [LT]</b></dt> 
<dd>Quickly append files to the end of the <b>archive</b> without removing duplicates. If no <i>files</i> are specified, the archive is not modified. The behavior when appending one archive to another depends upon whether the <b>L</b> and <b>T</b> modifiers are used:</dd>
</dl> <ul> <li>Appending a regular archive to a regular archive will append the archive file. If the <b>L</b> modifier is specified the members will be appended instead.</li> <li>Appending a regular archive to a thin archive requires the <b>T</b> modifier and will append the archive file. The <b>L</b> modifier is not supported.</li> <li>Appending a thin archive to a regular archive will append the archive file. If the <b>L</b> modifier is specified the members will be appended instead.</li> <li>Appending a thin archive to a thin archive will always quick append its members.</li>
</ul>
<dl> 
<dt><b>r [abTu]</b></dt> 
<dd>Replace existing <i>files</i> or insert them at the end of the <b>archive</b> if they do not exist. The <b>a</b>, <b>b</b>, <b>T</b> and <b>u</b> modifiers apply to this operation. If no <i>files</i> are specified, the archive is not modified.</dd>
</dl><p>t[v] .. option:: t [vO]</p> <p>Print the table of contents. Without any modifiers, this operation just prints the names of the members to the standard output stream. With the <b>v</b> modifier, <b>llvm-ar</b> also prints out the file type (B=bitcode, S=symbol table, blank=regular file), the permission mode, the owner and group, are ignored when extracting <i>files</i> and set to placeholder values when adding size, and the date. With the <b>O</b> modifier, display member offsets. If any <i>files</i> are specified, the listing is only for those files. If no <i>files</i> are specified, the table of contents for the whole archive is printed.</p><dl> 
<dt><b>V</b></dt> 
<dd>A synonym for the <b>--version</b> option.</dd>
</dl><dl> 
<dt><b>x [oP]</b></dt> 
<dd>Extract <b>archive</b> members back to files. The <b>o</b> modifier applies to this operation. This operation retrieves the indicated <i>files</i> from the archive and writes them back to the operating system’s file system. If no <i>files</i> are specified, the entire archive is extracted.</dd>
</dl><h3>Modifiers (operation specific)</h3>
<p>The modifiers below are specific to certain operations. See the Operations section to determine which modifiers are applicable to which operations.</p> <dl> 
<dt><b>a</b></dt> 
<dd>When inserting or moving member files, this option specifies the destination of the new files as being after the <i>relpos</i> member. If <i>relpos</i> is not found, the files are placed at the end of the <b>archive</b>. <i>relpos</i> cannot be consumed without either <b>a</b>, <b>b</b> or <b>i</b>.</dd>
</dl><dl> 
<dt><b>b</b></dt> 
<dd>When inserting or moving member files, this option specifies the destination of the new files as being before the <i>relpos</i> member. If <i>relpos</i> is not found, the files are placed at the end of the <b>archive</b>. <i>relpos</i> cannot be consumed without either <b>a</b>, <b>b</b> or <b>i</b>. This modifier is identical to the <b>i</b> modifier.</dd>
</dl><dl> 
<dt><b>i</b></dt> 
<dd>A synonym for the <b>b</b> option.</dd>
</dl><dl> 
<dt><b>L</b></dt> 
<dd>When quick appending an <b>archive</b>, instead quick append its members. This is a feature for <b>llvm-ar</b> that is not found in gnu-ar.</dd>
</dl><dl> 
<dt><b>N</b></dt> 
<dd>When extracting or deleting a member that shares its name with another member, the <i>count</i> parameter allows you to supply a positive whole number that selects the instance of the given name, with “1” indicating the first instance. If <b>N</b> is not specified the first member of that name will be selected. If <i>count</i> is not supplied, the operation fails.*count* cannot be</dd>
</dl><dl> 
<dt><b>o</b></dt> 
<dd>When extracting files, use the modification times of any <i>files</i> as they appear in the <b>archive</b>. By default <i>files</i> extracted from the archive use the time of extraction.</dd>
</dl><dl> 
<dt><b>O</b></dt> 
<dd>Display member offsets inside the archive.</dd>
</dl><dl> 
<dt><b>T</b></dt> 
<dd>Alias for <b>--thin</b>. In many ar implementations <b>T</b> has a different meaning, as specified by X/Open System interface.</dd>
</dl><dl> 
<dt><b>v</b></dt> 
<dd>When printing <i>files</i> or the <b>archive</b> table of contents, this modifier instructs <b>llvm-ar</b> to include additional information in the output.</dd>
</dl><h3>Modifiers (generic)</h3>
<p>The modifiers below may be applied to any operation.</p> <dl> 
<dt><b>c</b></dt> 
<dd>For the <b>r</b> (replace)and <b>q</b> (quick update) operations, <b>llvm-ar</b> will always create the archive if it doesn’t exist. Normally, <b>llvm-ar</b> will print a warning message indicating that the <b>archive</b> is being created. Using this modifier turns off that warning.</dd>
</dl><dl> 
<dt><b>D</b></dt> 
<dd>Use zero for timestamps and UIDs/GIDs. This is set by default.</dd>
</dl><dl> 
<dt><b>P</b></dt> 
<dd>Use full paths when matching member names rather than just the file name. This can be useful when manipulating an <b>archive</b> generated by another archiver, as some allow paths as member names. This is the default behavior for thin archives.</dd>
</dl><dl> 
<dt><b>s</b></dt> 
<dd>This modifier requests that an archive index (or symbol table) be added to the <b>archive</b>, as if using ranlib. The symbol table will contain all the externally visible functions and global variables defined by all the bitcode files in the archive. By default <b>llvm-ar</b> generates symbol tables in archives. This can also be used as an operation.</dd>
</dl><dl> 
<dt><b>S</b></dt> 
<dd>This modifier is the opposite of the <b>s</b> modifier. It instructs <b>llvm-ar</b> to not build the symbol table. If both <b>s</b> and <b>S</b> are used, the last modifier to occur in the options will prevail.</dd>
</dl><dl> 
<dt><b>u</b></dt> 
<dd>Only update <b>archive</b> members with <i>files</i> that have more recent timestamps.</dd>
</dl><dl> 
<dt><b>U</b></dt> 
<dd>Use actual timestamps and UIDs/GIDs.</dd>
</dl><h3>Other</h3> <dl> 
<dt><b>--format=&lt;type&gt;</b></dt> 
<dd>This option allows for default, gnu, darwin, bsd or coff <b>&lt;type&gt;</b> to be selected. When creating an <b>archive</b> with the default <b>&lt;type&gt;</b>, :program:<b>llvm-ar</b> will attempt to infer it from the input files and fallback to the default toolchain target if unable to do so.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a summary of command-line options and their meanings.</dd>
</dl><dl> 
<dt><b>-M</b></dt> 
<dd>This option allows for MRI scripts to be read through the standard input stream. No other options are compatible with this option.</dd>
</dl><dl> 
<dt><b>--output=&lt;dir&gt;</b></dt> 
<dd>Specify a directory where archive members should be extracted to. By default the current working directory is used.</dd>
</dl><dl> 
<dt><b>--rsp-quoting=&lt;type&gt;</b></dt> 
 
<dt><b>This option selects the quoting style ``&lt;type&gt;`` for response files, either</b></dt> 
 
<dt><b>``posix`` or ``windows``. The default when on Windows is ``windows``, otherwise the</b></dt> 
 
<dt><b>default is ``posix``.</b></dt> 

</dl><dl> 
<dt><b>--thin</b></dt> 
<dd>When creating or modifying an archive, this option specifies that the <b>archive</b> will be thin. By default, archives are not created as thin archives and when modifying a thin archive, it will be converted to a regular archive.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display the version of the <b>llvm-ar</b> executable.</dd>
</dl><dl> 
<dt><b>-X mode</b></dt> 
<dd>Specifies the type of object file <b>llvm-ar</b> will recognise. The mode must be one of the following:</dd>
</dl> <dl> 
<dt><b>32</b></dt> 
<dd>Process only 32-bit object files.</dd> 
<dt><b>64</b></dt> 
<dd>Process only 64-bit object files.</dd> 
<dt><b>32_64</b></dt> 
<dd>Process both 32-bit and 64-bit object files.</dd> 
<dt><b>any</b></dt> 
<dd>Process all object files.</dd>
</dl>
<p>The default is to process 32-bit object files (ignore 64-bit objects). The mode can also be set with the OBJECT_MODE environment variable. For example, OBJECT_MODE=64 causes ar to process any 64-bit objects and ignore 32-bit objects. The -X flag overrides the OBJECT_MODE variable.</p><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options and commands from response file <b>&lt;FILE&gt;</b>.</dd>
</dl><h2>MRI SCRIPTS</h2>
<p><b>llvm-ar</b> understands a subset of the MRI scripting interface commonly supported by archivers following in the ar tradition. An MRI script contains a sequence of commands to be executed by the archiver. The <b>-M</b> option allows for an MRI script to be passed to <b>llvm-ar</b> through the standard input stream.</p>
<p>Note that <b>llvm-ar</b> has known limitations regarding the use of MRI scripts:</p> <ul> <li>Each script can only create one archive.</li> <li>Existing archives can not be modified.</li>
</ul><h3>MRI Script Commands</h3>
<p>Each command begins with the command’s name and must appear on its own line. Some commands have arguments, which must be separated from the name by whitespace. An MRI script should begin with either a <b>CREATE</b> or <b>CREATETHIN</b> command and will typically end with a <b>SAVE</b> command. Any text after either ‘*’ or ‘;’ is treated as a comment.</p> <dl> 
<dt><b>CREATE archive</b></dt> 
<dd>Begin creation of a regular archive with the specified name. Subsequent commands act upon this <b>archive</b>.</dd>
</dl><dl> 
<dt><b>CREATETHIN archive</b></dt> 
<dd>Begin creation of a thin archive with the specified name. Subsequent commands act upon this <b>archive</b>.</dd>
</dl><dl> 
<dt><b>ADDLIB archive</b></dt> 
<dd>Append the contents of <b>archive</b> to the current archive.</dd>
</dl><dl> 
<dt><b>ADDMOD &lt;file&gt;</b></dt> 
<dd>Append <b>&lt;file&gt;</b> to the current archive.</dd>
</dl><dl> 
<dt><b>DELETE &lt;file&gt;</b></dt> 
<dd>Delete the member of the current archive whose file name, excluding directory components, matches <b>&lt;file&gt;</b>.</dd>
</dl><dl> 
<dt><b>SAVE</b></dt> 
<dd>Write the current archive to the path specified in the previous <b>CREATE</b>/<b>CREATETHIN</b> command.</dd>
</dl><dl> 
<dt><b>END</b></dt> 
<dd>Ends the MRI script (optional).</dd>
</dl><h2>EXIT STATUS</h2>
<p>If <b>llvm-ar</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
