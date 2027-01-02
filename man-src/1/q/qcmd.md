---
title: "qcmd(1)"
name: "qcmd"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qcmd/"
description: "qmv, qcp – Rename or copy files quickly, editing the file names in a text editor"
---

<p>qmv, qcp – Rename or copy files quickly, editing the file names in a text editor</p> <h2>SYNOPSIS</h2>
<p>qcp [OPTION]... [FILE]...</p><p>qmv [OPTION]... [FILE]...</p><p>qcmd --command=COMMAND [OPTION]... [FILE]...</p><h2>DESCRIPTION</h2>
<p>This manual page document describes the <b>qcp</b>, <b>qmv</b> and <b>qcmd</b> commands.</p>
<p>The <b>qmv</b> program allows files to be renamed by editing their names in any text editor. By changing a letter in a text document, a letter in a filename can be changed. Since the files are listed after each other, common changes can be made more quickly.</p>
<p>The <b>qcp</b> program works like qmv, but copies files instead of moving them.</p>
<p>The <b>qmv</b> program was built with safety in mind - bogus renames caused by human error are avoided by performing as many checks as possible. Because of this, <b>qmv</b> supports an interactive mode where each step in the rename procedure can be executed manually. The default is to start <b>qmv</b> in non-interactive mode. However, when there is a conflict or error, <b>qmv</b> will drop to interactive mode (instead of losing all user-made changes). For more information on the renaming process and interactive mode, see below. This also applies to <b>qcp</b>.</p>
<p>The <b>qcmd</b> program works just like <b>qmv</b> and <b>qcp</b> but allows you to specify which command to execute.</p>
<p>The <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) program is used to list files to rename or copy. Therefore <b>qmv</b>, <b>qcp</b>, and <b>qcmd</b> accepts some <b>ls</b> options.</p> <h2>RENAMING/COPYING PROCESS</h2>
<p>The process of renaming or copying files consists of many steps. They are:</p>
<dl> 
<dt><b>List files</b></dt> 
<dd>Generate a list files to rename from command-line arguments by using <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1).</dd> 
<dt><b>Create an editable text file</b></dt> 
<dd>The edit format creates an editable text file with the file names.</dd> 
<dt><b>Start the editor</b></dt> 
<dd>Start the text editor and wait until the user has finished editing it.</dd> 
<dt><b>Read the edited text file</b></dt> 
<dd>The edit format reads the edited text file now with updated file names.</dd> 
<dt><b>Check rename and reorder to resolve conflicts (qmv only)</b></dt> 
<dd>This is a complicated step which involves the following tasks: <p>Tag renames where the destination file already exists, renames where the old file is now missing or inaccessible, and renames renames where the new name was not changed. Perform a topologic sort on the renames, so that renaming b-&gt;c, a-&gt;b is possible. Resolve cross references by renaming into temporary names, so that renaming e-&gt;f, f-&gt;e (or e-&gt;f, f-&gt;g, g-&gt;e and so on) is possible.</p> <p>This step results in a plan of renames.</p> </dd> 
<dt><b>Display the plan.</b></dt> 
<dd>Display the plan to the user.</dd> 
<dt><b>Apply the plan.</b></dt> 
<dd>Apply the plan by actually renaming or copying files (unless --dummy was specified).</dd>
</dl>
<p>If an error occurs during any of the above steps (except the first), <b>qmv</b>/<b>qcp</b> drops the user into the interactive mode. This way no changes should be lost, and errors can be corrected manually before continuing. See below for a description of the interactive mode.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>(Passed to <b>ls</b>.) Do not hide entries starting with `.'.</dd> 
<dt><b>-A, --almost-all</b></dt> 
<dd>(Passed to <b>ls</b>.) Do not list implied `.' and `..'.</dd> 
<dt><b>-B, --ignore-backups</b></dt> 
<dd>(Passed to <b>ls</b>.) Do not list implied entries ending with `~'.</dd> 
<dt><b>-c</b></dt> 
<dd>(Passed to <b>ls</b>.) Sort by ctime (time of last modification).</dd> 
<dt><b>--command=<i>COMMAND</i></b></dt> 
<dd>Execute <i>COMMAND</i> instead of mv or cp.</dd> 
<dt><b>-d, --directory</b></dt> 
<dd>(Passed to <b>ls</b>.) List directory entires instead of contents.</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>(Passed to <b>ls</b>.) Reverse order while sorting.</dd> 
<dt><b>-R, --recursive</b></dt> 
<dd>(Passed to <b>ls</b>.) List subdirectories recursively.</dd> 
<dt><b>-S</b></dt> 
<dd>(Passed to <b>ls</b>.) Sort by file size.</dd> 
<dt><b>--sort=<i>WORD</i></b></dt> 
<dd>(Passed to <b>ls</b>.) Sort by extension (-X), none (-U), size (-S), time (-t), version (-v), status (-c), time (-t), atime (-u), or access (-u).</dd> 
<dt><b>--time=<i>WORD</i></b></dt> 
<dd>(Passed to <b>ls</b>.) If sorting is done by time (--sort=time), sort by atime, access, use, ctime or status time.</dd> 
<dt><b>-t</b></dt> 
<dd>(Passed to <b>ls</b>.) Sort by modification time.</dd> 
<dt><b>-u</b></dt> 
<dd>(Passed to <b>ls</b>.) Sort by access time.</dd> 
<dt><b>-U</b></dt> 
<dd>(Passed to <b>ls</b>.) Do not sort; list entries in directory order.</dd> 
<dt><b>-X</b></dt> 
<dd>(Passed to <b>ls</b>.) Sort alphabetically by entry extension.</dd> 
<dt><b>-f, --format=<i>FORMAT</i></b></dt> 
<dd>Change edit format of text file. See below for possible values.</dd> 
<dt><b>-o, --options=<i>OPTIONS</i></b></dt> 
<dd>Pass options to the selected edit format. <i>OPTIONS</i> is in the format <p><i>OPTION</i>[=<i>VALUE</i>][,<i>OPTION</i>[=<i>VALUE</i>]...]</p> <p>For a list of available options for each format, use --options=help or see below.</p> </dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>Start in command mode (see below for information on this mode).</dd> 
<dt><b>-e, --editor=<i>PROGRAM</i></b></dt> 
<dd>Specify program to edit text file with. The default program is determined by looking at the <b>VISUAL</b> environment variable, or if that is not set, the <b>EDITOR</b> environment variable. If that is not set either, use the program called <b>editor</b>.</dd> 
<dt><b>--ls=<i>PROGRAM</i></b></dt> 
<dd>Specify path of the ls program. If you omit the directory, the executable will be searched for in the directories specified by the PATH environment variable.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be more verbose about what is being done.</dd> 
<dt><b>--dummy</b></dt> 
<dd>Do everything as usually, except actually renaming any files (&quot;dummy&quot; mode).</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>EDIT FORMATS</h2>
<p>An edit format is responsible for generating a text file for editing, and parsing it once it has been edited. The default format is dual-column, but there are other formats as well.</p>
<p>Not all edit formats take the same options. Therefore, it is necessary to specify them using the --options (-o) option. This option takes a list of &quot;suboptions&quot; similar to the -o option in <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
<p>Available edit formats are `single-column' (or `sc'), `dual-column' (or `dc'), and `destination-only' (or `do'). The default format is dual-column.</p> <h2>DUAL-COLUMN FORMAT</h2>
<p>The <b>dual-column</b> format (`dual-column' or `dc') displays files in two columns. This is the default and recommended format. The leftmost column is usually the source file name (which should not be edited), and the rightmost column the destination file name.</p>
<p>Supported options:</p>
<dl> 
<dt><b>swap</b></dt> 
<dd>Swap location of old and new names when editing. I.e. the leftmost column is now the destination file name, and the rightmost the source file name.</dd> 
<dt><b>separate</b></dt> 
<dd>Put a blank line between all renames.</dd> 
<dt><b>tabsize=<i>SIZE</i></b></dt> 
<dd>By default, tab characters of size 8 are used to separate the columns. With this option the width of these tab characters can be changed.</dd> 
<dt><b>spaces</b></dt> 
<dd>Use space characters instead of tab characters when indenting.</dd> 
<dt><b>width=<i>WIDTH</i></b></dt> 
<dd>This option specifies the character position (horizontally) which the second file name starts at.</dd> 
<dt><b>autowidth</b></dt> 
<dd>Normally, if the source file name is longer than <b>width</b> characters, the destination name is printed on the next line instead. With this option enabled however, qmv/qcp will adjust the width so that source and destination file names can be displayed on one line. <p>If a width has been specified with <b>width</b> prior to <b>autowidth</b>, that width will be used as a minimum width.</p> <p>Example: Assume that <b>width=10,autowidth</b> is specified. Even if all source file names are shorter than five characters, the split width would be 10. If there had been one file name longer than 10 characters, the final width would have been more than 10 characters.</p> <p>This option is enabled by default.</p> </dd> 
<dt><b>indicator1=<i>TEXT</i></b></dt> 
<dd>Text to put before the first file name (column).</dd> 
<dt><b>indicator2=<i>TEXT</i></b></dt> 
<dd>Text to put before the second file name (column).</dd> 
<dt><b>help</b></dt> 
<dd>Show summary of edit format options.</dd>
</dl> <h2>SINGLE-COLUMN FORMAT</h2>
<p>The <b>single-column</b> format (`single-column' or `sc') displays files in a single column - first source file name and on the next line the destination file name.</p>
<p>Supported options:</p>
<dl> 
<dt><b>swap</b></dt> 
<dd>Swap location of old and new names when editing. I.e. the first line will contain the destination file name, and the next line the source file name.</dd> 
<dt><b>separate</b></dt> 
<dd>Put a blank line between all renames.</dd> 
<dt><b>indicator1=<i>TEXT</i></b></dt> 
<dd>Text to put before the first file name.</dd> 
<dt><b>indicator2=<i>TEXT</i></b></dt> 
<dd>Text to put before the second file name.</dd> 
<dt><b>help</b></dt> 
<dd>Show summary of edit format options.</dd>
</dl> <h2>DESTINATION-ONLY FORMAT</h2>
<p>The <b>destination-only</b> format (`destination-only' or `do') displays files only the destination file name, one on each line. This format is generally not recommended, since the only way to identify source file name is by looking at the line number. But it may be useful with some text editors.</p>
<p>Supported options:</p>
<dl> 
<dt><b>separate</b></dt> 
<dd>Put a blank line between all renames (file names).</dd>
</dl> <h2>INTERACTIVE MODE</h2>
<p>In interactive mode <b>qmv</b>/<b>qcp</b> reads commands from the keyboard, parses them, and executes them. This is done using GNU readline.</p>
<p>The following commands are available:</p>
<dl> 
<dt><b>ls, list [<i>OPTIONS</i>].. [<i>FILES</i>]..</b></dt> 
<dd>Select files to rename. If no files are specified, select all files in current directory. The accepted options are those which are passed to <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1). Use `help ls' to display a list of these.</dd> 
<dt><b>import <i>FILE</i></b></dt> 
<dd>Read files to rename from a text file. Each line should correspond to an existing file to rename.</dd> 
<dt><b>ed, edit</b></dt> 
<dd>Edit renames in a text editor. If this command has been run before, and not `all' is specified, only edit renames with errors.</dd> 
<dt><b>plan</b></dt> 
<dd>Display the current rename-plan. (This plan is created after `edit'.)</dd> 
<dt><b>apply</b></dt> 
<dd>Apply the current plan, i.e. rename files. Only those files marked as OK in the plan will be renamed.</dd> 
<dt><b>retry</b></dt> 
<dd>If some rename failed earlier during `apply', this command will try those renames again.</dd> 
<dt><b>show</b></dt> 
<dd>Display the value of the specified configuration variable, or all variables if none specified. See below for a list of configuration variables.</dd> 
<dt><b>set VARIABLE VALUE</b></dt> 
<dd>Set the value of a configuration variable.</dd> 
<dt><b>exit, quit</b></dt> 
<dd>Exit the program. If there are unapplied changes, the user will be notified so, and it will be necessary to run this command an extra time to exit the program.</dd> 
<dt><b>help [<i>ls</i>|<i>usage</i>]</b></dt> 
<dd>If `ls' is specified, display list options. If `usage' is specified, display accepted command line options. Otherwise display help on commands in interactive mode.</dd> 
<dt><b>version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>VARIABLES</h2>
<p>The following variables are available in interactive mode:</p>
<dl> 
<dt><b>dummy <i>BOOLEAN</i></b></dt> 
 
<dt><b>editor <i>STRING</i></b></dt> 
 
<dt><b>format <i>STRING</i></b></dt> 
 
<dt><b>options <i>STRING</i></b></dt> 
<dd>These variables corresponds to the options with the same name.</dd> 
<dt><b>tempfile <i>STRING</i></b></dt> 
<dd>This variable contains the name of the temporary file which is edited with `edit'. It cannot be set; only be read with `show'.</dd>
</dl>
<p>A boolean value is specified as `0', `false', `no', `off' or `1', `true', `yes', and `on'. Strings are specified without quotes.</p> <h2>EXAMPLES</h2>
<p>Edit names of files in current directory. <br/> <b>qmv</b></p>
<p>Edit names of files with extension `.c'. Sort files by modification time. <br/> <b>qmv -t *.c</b></p>
<p>Edit names of files using the nedit editor and with column width 100. <br/> <b>qmv -enedit -owidth=100</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>AUTHOR</h2>
<p>The author of <b>renameutils</b> and this manual page is Oskar Liljeblad &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2002, 2004, 2005, 2007, 2008, 2011 Oskar Liljeblad</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
