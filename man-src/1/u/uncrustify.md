---

title: "uncrustify(1)"
name: "uncrustify"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uncrustify/"
description: "uncrustify – C, C++, C#, D, Java and Pawn source code beautifier"
---

<p>uncrustify – C, C++, C#, D, Java and Pawn source code beautifier</p>
 <h2>SYNOPSIS</h2>
<pre><code>uncrustify [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>If no input files are specified, the input is read from stdin. <br/> If reading from stdin, you should specify the language using -l.</p>
<p>If -F is used or files are specified on the command line, the output filename is <i>PFX</i> + &quot;/&quot; + filename + <i>SFX</i>. <br/> Unless, of course, the options <b>--replace</b> or <b>--no-backup</b> are used.</p>
<p>When reading from stdin or doing a single file via the '-f' option, the output is dumped to stdout, unless redirected with -o FILE.</p>
<p>Errors are always dumped to stderr</p>
 <h2>OPTIONS</h2> <h3>Basic Options:</h3>
<dl> 
<dt><b>-c</b><i> CFG</i></dt> 
<dd>Use the config file <i>CFG</i>, or defaults if <i>CFG</i> is set to '-'. <br/> If not specified, uncrustify will use <b>$UNCRUSTIFY_CONFIG</b> or <b>$HOME/.uncrustify.cfg</b>.</dd> 
<dt><b>-f</b><i> FILE</i></dt> 
<dd>Process the single file <i>FILE</i>, sending output to stdout or the file specified with <b>-o</b>.</dd> 
<dt><b>-o</b><i> FILE</i></dt> 
<dd>Redirect output to <i>FILE</i>. <br/> Use with <b>-f</b>, <b>--update-config</b>, <b>--update-config-with-doc</b>, <b>--universalindent</b>.</dd> 
<dt><b>--check</b></dt> 
<dd>Do not output the new text, instead verify that nothing changes when the file(s) are processed. The status of every file is printed to stderr. The exit code is EXIT_SUCCESS if there were no changes, EXIT_FAILURE otherwise.</dd> 
<dt><b>-F</b><i> FILE</i></dt> 
<dd>Read files to process from <i>FILE</i>, one filename per line. If <i>FILE</i> is ´-´ then read filenames from standard input instead of a file. <br/> You can create this file using something like ´<b>find . -name &quot;*.c&quot; &gt; list.txt</b>´. <br/> This cannot be combined with <b>-f</b>.</dd> 
<dt><b>--prefix</b><i> PFX</i></dt> 
<dd>Prepend <i>PFX</i> to the output filename path. <br/> This cannot be combined with <b>-f</b>, <b>--replace</b>, or <b>--no-backup</b>.</dd> 
<dt><b>--suffix</b><i> SFX</i></dt> 
<dd>Append <i>SFX</i> to the output filename. <br/> The default is '.uncrustify' if neither <i>SFX</i> or <i>PFX</i> are specified. <br/> This cannot be combined with <b>-f</b>, <b>--replace</b>, or <b>--no-backup</b>.</dd> 
<dt><b>--frag</b></dt> 
<dd>Assume the input is a code fragment and the first line is properly indented.</dd> 
<dt><b>--replace</b></dt> 
<dd>Replace source files (creates a backup). <br/> This cannot be combined with <b>-f</b>, <b>--prefix</b>, or <b>--suffix</b>.</dd> 
<dt><b>--no-backup</b></dt> 
<dd>Replace files, no backup. Useful if files are under source control <br/> This cannot be combined with <b>-f</b>, <b>--prefix</b>, or <b>--suffix</b>.</dd> 
<dt><b>--mtime</b></dt> 
<dd>Preserve mtime on replaced files.</dd> 
<dt><b>-l</b></dt> 
<dd>Language override: C, CPP, D, CS, JAVA, PAWN, VALA, OC, OC+</dd> 
<dt><b>-t</b></dt> 
<dd>Load a file with types (usually not needed)</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode - no output on stderr (<b>-L</b> will override)</dd>
</dl> <h3>Config/Help Options:</h3>
<dl> 
<dt><b>-h</b> -? <b>--help</b> <b>--usage</b></dt> 
<dd>Print this message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit</dd> 
<dt><b>--count-options</b></dt> 
<dd>Print the number of available options and exit</dd> 
<dt><b>--show-config</b></dt> 
<dd>Print out option documentation and exit</dd> 
<dt><b>--update-config</b></dt> 
<dd>Output a new config file.</dd> 
<dt><b>--update-config-with-doc</b></dt> 
<dd>Output a new config file with embedded usage comments.</dd> 
<dt><b>--universalindent</b></dt> 
<dd>Output a config file for Universal Indent GUI.</dd> 
<dt><b>--detect</b></dt> 
<dd>Detects the config from a source file. Use with '-f <i>FILE</i>'. Detection is currently fairly limited.  </dd>
</dl> <h3>Debug Options:</h3>
<dl> 
<dt><b>-p </b><i>FILE</i></dt> 
<dd>Dump debug info into <i>FILE</i>, or to stdout if <i>FILE</i> is set to '-'. <br/> Must be used in combination with '-f <i>FILE</i>'.</dd> 
<dt><b>-ds </b><i>FILE</i> <b>--dump-steps </b><i>FILE</i></dt> 
<dd>Dump parsing info at various moments of the formatting process. <br/> This creates a series of files named '<i>FILE</i>_nnn.log', each <br/> corresponding to a formatting step in uncrustify. <br/> The file '<i>FILE</i>_000.log' lists the formatting options in use. <br/> Must be used in combination with '-f <i>FILE</i>'.</dd> 
<dt><b>-L</b><i> SEV</i></dt> 
<dd>Set the log severity (see log_levels.h)</dd> 
<dt><b>-s</b></dt> 
<dd>Show the log severity in the logs</dd> 
<dt><b>--decode</b><i> FLAG</i></dt> 
<dd>Print <i>FLAG</i> as text and exit  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Read a D file from stdin, output to stdout.</dt> 
<dd>cat foo.d | uncrustify -q -c my.cfg -l d</dd> 
<dt>Process a file, output to stdout.</dt> 
<dd>uncrustify -c my.cfg -d foo.d</dd> 
<dt>Process a source tree, output to a different tree.</dt> 
<dd>find src -name &quot;*.[ch]&quot; &gt; files.txt <br/> uncrustify -c my.cfg -F files.txt --prefix out</dd> 
<dt>Process a source tree in‐place.</dt> 
<dd>uncrustify -c my.cfg --no-backup $(find src -name &quot;*.[ch]&quot;)  </dd>
</dl> <h2>NOTES</h2>
<p>Use comments containing ' *INDENT-OFF*' and ' *INDENT-ON*' to disable processing of parts of the source file.</p>
 <h2>AUTHOR</h2>
<p>Written by Ben Gardner</p>
 <h2>REPORTING BUGS</h2>
<p>Use the issue tracker at &lt;http://sourceforge.net/projects/uncrustify&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006‐2014 Ben Gardner <br/> Copyright (C) 2015, 2016 Guy Maurel</p>
 <h2>LICENSE</h2>
<p>GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
