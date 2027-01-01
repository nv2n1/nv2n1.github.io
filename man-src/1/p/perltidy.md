---

title: "perltidy(1)"
name: "perltidy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perltidy/"
description: "perltidy – a perl script indenter and reformatter"
---

<p>perltidy – a perl script indenter and reformatter</p> <h2>SYNOPSIS</h2>
<pre><code>    perltidy [ options ] file1 file2 file3 ...
            (output goes to file1.tdy, file2.tdy, file3.tdy, ...)
    perltidy [ options ] file1 -o outfile
    perltidy [ options ] file1 -st &gt;outfile
    perltidy [ options ] &lt;infile &gt;outfile</code></pre><h2>DESCRIPTION</h2>
<p>Perltidy reads a perl script and writes an indented, reformatted script. The formatting process involves converting the script into a string of tokens, removing any non-essential whitespace, and then rewriting the string of tokens with whitespace using whatever rules are specified, or defaults. This happens in a series of operations which can be controlled with the parameters described in this document.</p>
<p>Perltidy is a commandline frontend to the module Perl::Tidy. For documentation describing how to call the Perl::Tidy module from other applications see the separate documentation for Perl::Tidy. It is the file Perl::Tidy.pod in the source distribution.</p>
<p>Many users will find enough information in &quot;EXAMPLES&quot; to get started. New users may benefit from the short tutorial which can be found at http://perltidy.sourceforge.net/tutorial.html</p>
<p>A convenient aid to systematically defining a set of style parameters can be found at http://perltidy.sourceforge.net/stylekey.html</p>
<p>Perltidy can produce output on either of two modes, depending on the existence of an <b>-html</b> flag. Without this flag, the output is passed through a formatter. The default formatting tries to follow the recommendations in <b><a href="/docs/linux/man/1-perlstyle/">perlstyle</a></b>(1), but it can be controlled in detail with numerous input parameters, which are described in &quot;FORMATTING OPTIONS&quot;.</p>
<p>When the <b>-html</b> flag is given, the output is passed through an HTML formatter which is described in &quot;HTML OPTIONS&quot;.</p> <h2>EXAMPLES</h2>
<p>Here are some example perltidy commands followed by their meanings:</p>

<pre>  perltidy somefile.pl
</pre>
<p>This will produce a file <i>somefile.pl.tdy</i> containing the script reformatted using the default options, which approximate the style suggested in <b><a href="/docs/linux/man/1-perlstyle/">perlstyle</a></b>(1). The source file <i>somefile.pl</i> is unchanged.</p>

<pre>  perltidy *.pl
</pre>
<p>Execute perltidy on all <i>.pl</i> files in the current directory with the default options. The output will be in files with an appended <i>.tdy</i> extension. For any file with an error, there will be a file with extension <i>.ERR</i>.</p>

<pre>  perltidy -b file1.pl file2.pl
</pre>
<p>Modify <i>file1.pl</i> and <i>file2.pl</i> in place, and backup the originals to <i>file1.pl.bak</i> and <i>file2.pl.bak</i>. If <i>file1.pl.bak</i> and/or <i>file2.pl.bak</i> already exist, they will be overwritten.</p>

<pre>  perltidy -b -bext='/' file1.pl file2.pl
</pre>
<p>Same as the previous example except that the backup files <i>file1.pl.bak</i> and <i>file2.pl.bak</i> will be deleted if there are no errors.</p>

<pre>  perltidy -gnu somefile.pl
</pre>
<p>Execute perltidy on file <i>somefile.pl</i> with a style which approximates the GNU Coding Standards for C programs. The output will be <i>somefile.pl.tdy</i>.</p>

<pre>  perltidy -i=3 somefile.pl
</pre>
<p>Execute perltidy on file <i>somefile.pl</i>, with 3 columns for each level of indentation (<b>-i=3</b>) instead of the default 4 columns. There will not be any tabs in the reformatted script, except for any which already exist in comments, pod documents, quotes, and here documents. Output will be <i>somefile.pl.tdy</i>.</p>

<pre>  perltidy -i=3 -et=8 somefile.pl
</pre>
<p>Same as the previous example, except that leading whitespace will be entabbed with one tab character per 8 spaces.</p>

<pre>  perltidy -ce -l=72 somefile.pl
</pre>
<p>Execute perltidy on file <i>somefile.pl</i> with all defaults except use &quot;cuddled elses&quot; (<b>-ce</b>) and a maximum line length of 72 columns (<b>-l=72</b>) instead of the default 80 columns.</p>

<pre>  perltidy -g somefile.pl
</pre>
<p>Execute perltidy on file <i>somefile.pl</i> and save a log file <i>somefile.pl.LOG</i> which shows the nesting of braces, parentheses, and square brackets at the start of every line.</p>

<pre>   perltidy -dbs -dbl=10 somefile.pl &gt;blocks.csv
</pre>
<p>This will dump a table of comma-separated metrics for subroutines longer than 10 lines to <i>blocks.csv</i>.</p>

<pre>    perltidy -duv somefile.pl &gt;vars.txt
</pre>
<p>This will dump a list of unused and reused lexical variable names to <i>vars.txt</i>.</p>

<pre>  perltidy -html somefile.pl
</pre>
<p>This will produce a file <i>somefile.pl.html</i> containing the script with html markup. The output file will contain an embedded style sheet in the &quot;&lt;HEAD&quot;&gt; section which may be edited to change the appearance.</p>

<pre>  perltidy -html -css=mystyle.css somefile.pl
</pre>
<p>This will produce a file <i>somefile.pl.html</i> containing the script with html markup. This output file will contain a link to a separate style sheet file <i>mystyle.css</i>. If the file <i>mystyle.css</i> does not exist, it will be created. If it exists, it will not be overwritten.</p>

<pre>  perltidy -html -pre somefile.pl
</pre>
<p>Write an html snippet with only the &quot;&lt;PRE&quot;&gt; section to <i>somefile.pl.html</i>. This is useful when code snippets are being formatted for inclusion in a larger web page. No style sheet will be written in this case.</p>

<pre>  perltidy -html -ss &gt;mystyle.css
</pre>
<p>Write a style sheet to <i>mystyle.css</i> and exit.</p>

<pre>  perltidy -html -frm mymodule.pm
</pre>
<p>Write html with a frame holding a table of contents and the source code. The output files will be <i>mymodule.pm.html</i> (the frame), <i>mymodule.pm.toc.html</i> (the table of contents), and <i>mymodule.pm.src.html</i> (the source code).</p> <h2>OPTIONS - OVERVIEW</h2>
<p>The entire command line is scanned for options, and they are processed before any files are processed. As a result, it does not matter whether flags are before or after any filenames. However, the relative order of parameters is important, with later parameters overriding the values of earlier parameters.</p>
<p>For each parameter, there is a long name and a short name. The short names are convenient for keyboard input, while the long names are self-documenting and therefore useful in scripts. It is customary to use two leading dashes for long names, but one may be used.</p>
<p>Most parameters which serve as on/off flags can be negated with a leading &quot;n&quot; (for the short name) or a leading &quot;no&quot; or &quot;no-&quot; (for the long name). For example, the flag to outdent long quotes is <b>-olq</b> or <b>--outdent-long-quotes</b>. The flag to skip this is <b>-nolq</b> or <b>--nooutdent-long-quotes</b> or <b>--no-outdent-long-quotes</b>.</p>
<p>Options may not be bundled together. In other words, options <b>-q</b> and <b>-g</b> may NOT be entered as <b>-qg</b>.</p>
<p>Option names may be terminated early as long as they are uniquely identified. For example, instead of <b>--dump-token-types</b>, it would be sufficient to enter <b>--dump-tok</b>, or even <b>--dump-t</b>, to uniquely identify this command.</p> <h3>I/O Control</h3>
<p>The following parameters concern the files which are read and written.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of usage and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show perltidy VERSION number and exit.</dd> 
<dt><b>-o</b>=filename, <b>--outfile</b>=filename</dt> 
<dd>Name of the output file (only if a single input file is being processed). If no output file is specified, and output is not redirected to the standard output (see <b>-st</b>), the output will go to <i>filename.tdy</i>. [Note: - does not redirect to standard output. Use <b>-st</b> instead.]</dd> 
<dt><b>-st</b>, <b>--standard-output</b></dt> 
<dd>Perltidy must be able to operate on an arbitrarily large number of files in a single run, with each output being directed to a different output file. Obviously this would conflict with outputting to the single standard output device, so a special flag, <b>-st</b>, is required to request outputting to the standard output. For example,  <pre>  perltidy somefile.pl -st &gt;somefile.new.pl
    </pre> <p>This option may only be used if there is just a single input file. The default is <b>-nst</b> or <b>--nostandard-output</b>.</p> </dd> 
<dt><b>-se</b>, <b>--standard-error-output</b></dt> 
<dd>If perltidy detects an error when processing file <i>somefile.pl</i>, its default behavior is to write error messages to file <i>somefile.pl.ERR</i>. Use <b>-se</b> to cause all error messages to be sent to the standard error output stream instead. This directive may be negated with <b>-nse</b>. Thus, you may place <b>-se</b> in a <i>.perltidyrc</i> and override it when desired with <b>-nse</b> on the command line.</dd> 
<dt><b>-oext</b>=ext, <b>--output-file-extension</b>=ext</dt> 
<dd>Change the extension of the output file to be <i>ext</i> instead of the default <i>tdy</i> (or <i>html</i> in case the -<b>-html</b> option is used). See &quot;Specifying File Extensions&quot;.</dd> 
<dt><b>-opath</b>=path, <b>--output-path</b>=path</dt> 
<dd>When perltidy creates a filename for an output file, by default it merely appends an extension to the path and basename of the input file. This parameter causes the path to be changed to <i>path</i> instead. <p>The path should end in a valid path separator character, but perltidy will try to add one if it is missing.</p> <p>For example</p>  <pre> perltidy somefile.pl -opath=/tmp/
    </pre> <p>will produce <i>/tmp/somefile.pl.tdy</i>. Otherwise, <i>somefile.pl.tdy</i> will appear in whatever directory contains <i>somefile.pl</i>.</p> <p>If the path contains spaces, it should be placed in quotes.</p> <p>This parameter will be ignored if output is being directed to standard output, or if it is being specified explicitly with the <b>--outfile=s</b> parameter.</p> </dd> 
<dt><b>-b</b>, <b>--backup-and-modify-in-place</b></dt> 
<dd>Modify the input file or files in-place and save the original with the extension <i>.bak</i>. Any existing <i>.bak</i> file will be deleted. See next item for changing the default backup extension, and for eliminating the backup file altogether. <p><b>Please Note</b>: Writing back to the input file increases the risk of data loss or corruption in the event of a software or hardware malfunction. Before using the <b>-b</b> parameter please be sure to have backups and verify that it works correctly in your environment and operating system.</p> <p>A <b>-b</b> flag will be ignored if input is from standard input or goes to standard output, or if the <b>-html</b> flag is set.</p> <p>In particular, if you want to use both the <b>-b</b> flag and the <b>--perl-best-practices</b> (<b>-pbp</b>) flag, then you must put a <b>--nostandard-output</b> (<b>-nst</b>) flag after the <b>-pbp</b> flag because it contains a <b>--standard-output</b> flag as one of its components, which means that output will go to the standard output stream.</p> </dd> 
<dt><b>-bext</b>=ext, <b>--backup-file-extension</b>=ext</dt> 
<dd>This parameter serves two purposes: (1) to change the extension of the backup file to be something other than the default <i>.bak</i>, and (2) to indicate that no backup file should be saved. <p>To change the default extension to something other than <i>.bak</i> see &quot;Specifying File Extensions&quot;.</p> <p>A backup file of the source is always written, but you can request that it be deleted at the end of processing if there were no errors. This is risky unless the source code is being maintained with a source code control system.</p> <p>To indicate that the backup should be deleted include one forward slash, <b>/</b>, in the extension. If any text remains after the slash is removed it will be used to define the backup file extension (which is always created and only deleted if there were no errors).</p> <p>Here are some examples:</p>  <pre>  Parameter          Extension      Backup File Treatment
  -bext=bak         .bak            Keep (same as default behavior)
  -bext='/'         .bak            Delete if no errors
  -bext='/backup'   .backup         Delete if no errors
  -bext='original/' .original       Delete if no errors
    </pre> </dd> 
<dt><b>-bm=s</b>, <b>--backup-method=s</b></dt> 
<dd>This parameter should not normally be used but is available in the event that problems arise as a transition is made from an older implementation of the backup logic to a newer implementation. The newer implementation is the default and is specified with <b>-bm='copy'</b>. The older implementation is specified with <b>-bm='move'</b>. The difference is that the older implementation made the backup by moving the input file to the backup file, and the newer implementation makes the backup by copying the input file. The newer implementation preserves the file system <b>inode</b> value. This may avoid problems with other software running simultaneously. This change was made as part of issue <b>git #103</b> at github.</dd> 
<dt><b>-w</b>, <b>--warning-output</b></dt> 
<dd>Setting <b>-w</b> causes any non-critical warning messages to be reported as errors. These include messages about possible pod problems, possibly bad starting indentation level, and cautions about indirect object usage. The default, <b>-nw</b> or <b>--nowarning-output</b>, is not to include these warnings.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Deactivate error messages (for running under an editor). <p>For example, if you use a vi-style editor, such as vim, you may execute perltidy as a filter from within the editor using something like</p>  <pre> :n1,n2!perltidy -q
    </pre> <p>where &quot;n1,n2&quot; represents the selected text. Without the <b>-q</b> flag, any error message may mess up your screen, so be prepared to use your &quot;undo&quot; key.</p> </dd> 
<dt><b>-log</b>, <b>--logfile</b></dt> 
<dd>Save the <i>.LOG</i> file, which has many useful diagnostics. Perltidy always creates a <i>.LOG</i> file, but by default it is deleted unless a program bug is suspected. Setting the <b>-log</b> flag forces the log file to be saved.</dd> 
<dt><b>-g=n</b>, <b>--logfile-gap=n</b></dt> 
<dd>Set maximum interval between input code lines in the logfile. This purpose of this flag is to assist in debugging nesting errors. The value of &quot;n&quot; is optional. If you set the flag <b>-g</b> without the value of &quot;n&quot;, it will be taken to be 1, meaning that every line will be written to the log file. This can be helpful if you are looking for a brace, paren, or bracket nesting error. <p>Setting <b>-g</b> also causes the logfile to be saved, so it is not necessary to also include <b>-log</b>.</p> <p>If no <b>-g</b> flag is given, a value of 50 will be used, meaning that at least every 50th line will be recorded in the logfile. This helps prevent excessively long log files.</p> <p>Setting a negative value of &quot;n&quot; is the same as not setting <b>-g</b> at all.</p> </dd> 
<dt><b>-npro</b> <b>--noprofile</b></dt> 
<dd>Ignore any <i>.perltidyrc</i> command file. Normally, perltidy looks first in your current directory for a <i>.perltidyrc</i> file of parameters. (The format is described below). If it finds one, it applies those options to the initial default values, and then it applies any that have been defined on the command line. If no <i>.perltidyrc</i> file is found, it looks for one in your home directory. <p>If you set the <b>-npro</b> flag, perltidy will not look for this file.</p> </dd> 
<dt><b>-pro=filename</b> or <b>--profile=filename</b></dt> 
<dd>To simplify testing and switching .perltidyrc files, this command may be used to specify a configuration file which will override the default name of <i>.perltidyrc</i>. There must not be a space on either side of the '=' sign. For example, the line  <pre>   perltidy -pro=testcfg
    </pre> <p>would cause file <i>testcfg</i> to be used instead of the default <i>.perltidyrc</i>.</p> <p>A pathname begins with three dots, e.g. &quot;.../.perltidyrc&quot;, indicates that the file should be searched for starting in the current directory and working upwards. This makes it easier to have multiple projects each with their own .perltidyrc in their root directories.</p> </dd> 
<dt><b>-opt</b>, <b>--show-options</b></dt> 
<dd>Write a list of all options used to the <i>.LOG</i> file. Please see <b>--dump-options</b> for a simpler way to do this.</dd> 
<dt><b>-f</b>, <b>--force-read-binary</b></dt> 
<dd>Force perltidy to process binary files. To avoid producing excessive error messages, perltidy skips files identified by the system as non-text. However, valid perl scripts containing binary data may sometimes be identified as non-text, and this flag forces perltidy to process them.</dd> 
<dt><b>-ast</b>, <b>--assert-tidy</b></dt> 
<dd>This flag asserts that the input and output code streams are identical, or in other words that the input code is already 'tidy' according to the formatting parameters. If this is not the case, an error message noting this is produced. This error message will cause the process to return a non-zero exit code. The test for this is made by comparing an MD5 hash value for the input and output code streams. This flag has no other effect on the functioning of perltidy. This might be useful for certain code maintenance operations. Note: you will not see this message if you have error messages turned off with the -quiet flag.</dd> 
<dt><b>-asu</b>, <b>--assert-untidy</b></dt> 
<dd>This flag asserts that the input and output code streams are different, or in other words that the input code is 'untidy' according to the formatting parameters. If this is not the case, an error message noting this is produced. This flag has no other effect on the functioning of perltidy.</dd> 
<dt><b>-tos=n</b>, <b>--timeout-in-seconds=n</b></dt> 
<dd>When the standard input supplies the input stream, and the input has not been received within <b>n</b> seconds, perltidy will end with a timeout message. The intention is to catch a situation where perltidy is accidentally invoked without a file to process and therefore waits for input from the system standard input (stdin), which never arrives. The default is <b>n=10</b> seconds. This check can be turned off with <b>n=0</b>.</dd>
</dl> <h2>FORMATTING OPTIONS</h2> <h3>Basic Options</h3>
<dl> 
<dt><b>-fmt=s</b>, <b>--format=s</b></dt> 
<dd>If <b>--format=tidy</b> (the default) then perltidy will reformat the input file, and if <b>--format=html</b> then perltidy will produce html output. <p>For convenience, the abbreviation <b>--tidy</b> is equivalent to <b>--format=tidy</b>, and <b>-html</b> is equivalent to <b>--format=html</b>.</p> </dd> 
<dt><b>--notidy</b></dt> 
<dd>This flag disables all formatting and causes the input to be copied unchanged to the output except for possible changes in line ending characters and any pre- and post-filters. This can be useful in conjunction with a hierarchical set of <i>.perltidyrc</i> files to avoid unwanted code tidying. See also &quot;Skipping Selected Sections of Code&quot; for a way to avoid tidying specific sections of code.</dd> 
<dt><b>-i=n</b>, <b>--indent-columns=n</b></dt> 
<dd>Use n columns per indentation level (default n=4).</dd> 
<dt><b>-l=n</b>, <b>--maximum-line-length=n</b></dt> 
<dd>The default maximum line length is <b>n=80</b> characters. Perltidy will try to find line break points to keep lines below this length. However, long quotes and side comments may cause lines to exceed this length. And long lines may sometimes be broken at a length less than <b>n</b> characters because some of the line break decisions employ small tolerances to prevent formatting instabilities. <p>The default length of 80 comes from the past when this was the standard CRT screen width. Many programmers prefer to increase this to something like 120.</p> <p>Setting <b>-l=0</b> is equivalent to setting <b>-l=(a very large number)</b>. But this is not recommended because, for example, a very long list will be formatted in a single long line.</p> </dd> 
<dt><b>-vmll</b>, <b>--variable-maximum-line-length</b></dt> 
<dd>A problem arises using a fixed maximum line length with very deeply nested code and data structures because eventually the amount of leading whitespace used for indicating indentation takes up most or all of the available line width, leaving little or no space for the actual code or data. One solution is to use a very long line length. Another solution is to use the <b>-vmll</b> flag, which basically tells perltidy to ignore leading whitespace when measuring the line length. <p>To be precise, when the <b>-vmll</b> parameter is set, the maximum line length of a line of code will be M+L*I, where</p>  <pre>      M is the value of --maximum-line-length=M (-l=M), default 80,
      I is the value of --indent-columns=I (-i=I), default 4,
      L is the indentation level of the line of code
    </pre> <p>When this flag is set, the choice of breakpoints for a block of code should be essentially independent of its nesting depth. However, the absolute line lengths, including leading whitespace, can still be arbitrarily large. This problem can be avoided by including the next parameter.</p> <p>The default is not to do this (<b>-nvmll</b>).</p> </dd> 
<dt><b>-wc=n</b>, <b>--whitespace-cycle=n</b></dt> 
<dd>This flag also addresses problems with very deeply nested code and data structures. When the nesting depth exceeds the value <b>n</b> the leading whitespace will be reduced and start at a depth of 1 again. The result is that blocks of code will shift back to the left rather than moving arbitrarily far to the right. This occurs cyclically to any depth. <p>For example if one level of indentation equals 4 spaces (<b>-i=4</b>, the default), and one uses <b>-wc=15</b>, then if the leading whitespace on a line exceeds about 4*15=60 spaces it will be reduced back to 4*1=4 spaces and continue increasing from there. If the whitespace never exceeds this limit the formatting remains unchanged.</p> <p>The combination of <b>--variable-maximum-line-length</b> and <b>--whitespace-cycle=n</b> provides a solution to the problem of displaying arbitrarily deep data structures and code in a finite window, although <b>--whitespace-cycle=n</b> may of course be used without <b>--variable-maximum-line-length</b>.</p> <p>The default is not to use this, which can also be indicated using <b>-wc=0</b>.</p> </dd> 
<dt><b>Tabs</b></dt> 
<dd>Using tab characters will almost certainly lead to future portability and maintenance problems, so the default and recommendation is not to use them. For those who prefer tabs, however, there are two different options. <p>Except for possibly introducing tab indentation characters, as outlined below, perltidy does not introduce any tab characters into your file, and it removes any tabs from the code (unless requested not to do so with <b>--freeze-whitespace</b>). If you have any tabs in your comments, quotes, or here-documents, they will remain.</p> </dd>
</dl> <dl> 
<dt><b>-et=n</b>, <b>--entab-leading-whitespace</b></dt> 
<dd>This flag causes each <b>n</b> leading space characters produced by the formatting process to be replaced by one tab character. The formatting process itself works with space characters. The <b>-et=n</b> parameter is applied as a last step, after formatting is complete, to convert leading spaces into tabs. Before starting to use tabs, it is essential to first get the indentation controls set as desired without tabs, particularly the two parameters <b>--indent-columns=n</b> (or <b>-i=n</b>) and <b>--continuation-indentation=n</b> (or <b>-ci=n</b>). <p>The value of the integer <b>n</b> can be any value but can be coordinated with the number of spaces used for indentation. For example, <b>-et=4 -ci=4 -i=4</b> will produce one tab for each indentation level and and one for each continuation indentation level. You may want to coordinate the value of <b>n</b> with what your display software assumes for the spacing of a tab.</p> <p>The default is not to use this, which can also be indicated using <b>-et=0</b>.</p> </dd> 
<dt><b>-t</b>, <b>--tabs</b></dt> 
<dd>This flag causes one leading tab character to be inserted for each level of indentation. Certain other features are incompatible with this option, and if these options are also given, then a warning message will be issued and this flag will be unset. One example is the <b>--line-up-parentheses</b> option. This flag is retained for backwards compatibility, but if you use tabs, the <b>--entab-leading-whitespace=n</b> flag is recommended. If both <b>--tabs</b> and <b>--entab-leading-whitespace=n</b> are set, then <b>--entab-leading-whitespace=n</b> is used.</dd> 
<dt><b>-dt=n</b>, <b>--default-tabsize=n</b></dt> 
<dd>If the first line of code passed to perltidy contains leading tabs but no tab scheme is specified for the output stream then perltidy must guess how many spaces correspond to each leading tab. This number of spaces <b>n</b> corresponding to each leading tab of the input stream may be specified with <b>-dt=n</b>. The default is <b>n=8</b>. <p>This flag has no effect if a tab scheme is specified for the output stream, because then the input stream is assumed to use the same tab scheme and indentation spaces as for the output stream (any other assumption would lead to unstable editing).</p> </dd>
</dl> 
<dl> 
<dt><b>-io</b>, <b>--indent-only</b></dt> 
<dd>This flag is used to deactivate all whitespace and line break changes within non-blank lines of code. When it is in effect, the only change to the script will be to the indentation and to the number of blank lines. And any flags controlling whitespace and newlines will be ignored. You might want to use this if you are perfectly happy with your whitespace and line breaks, and merely want perltidy to handle the indentation. (This also speeds up perltidy by well over a factor of two, so it might be useful when perltidy is merely being used to help find a brace error in a large script). <p>Setting this flag is equivalent to setting <b>--freeze-newlines</b> and <b>--freeze-whitespace</b>.</p> <p>If you also want to keep your existing blank lines exactly as they are, you can add <b>--freeze-blank-lines</b>.</p> <p>With this option perltidy is still free to modify the indenting (and outdenting) of code and comments as it normally would. If you also want to prevent long comment lines from being outdented, you can add either <b>--nooutdent-long-lines</b> (<b>-noll</b>) or <b>--maximum-line-length=0</b> (<b>l=0</b>).</p> <p>Setting this flag will prevent perltidy from doing any special operations on closing side comments. You may still delete all side comments however when this flag is in effect.</p> </dd> 
<dt><b>-enc=s</b>, <b>--character-encoding=s</b></dt> 
<dd>This flag indicates if the input data stream uses a character encoding. Perltidy does not look for the encoding directives in the source stream, such as <b>use utf8</b>, and instead relies on this flag to determine the encoding. (This is because perltidy often works on snippets of code rather than complete files, so it cannot rely on <b>use utf8</b> directives). Consequently perltidy is likely to encounter problems formatting a file which is only partially encoded. <p>The possible values for <b>s</b> are:</p>  <pre> -enc=none if no encoding is used, or
 -enc=utf8 for encoding in utf8
 -enc=guess if perltidy should guess between these two possibilities.
    </pre> <p>The value <b>none</b> causes the stream to be processed without special encoding assumptions. This is appropriate for files which are written in single-byte character encodings such as latin-1.</p> <p>The value <b>utf8</b> causes the stream to be read and written as UTF-8. If the input stream cannot be decoded with this encoding then processing is not done.</p> <p>The value <b>guess</b> tells perltidy to guess between either utf8 encoding or no encoding (meaning one character per byte). The <b>guess</b> option uses the Encode::Guess module which has been found to be reliable at detecting if a file is encoded in utf8 or not.</p> <p>The current default is <b>guess</b>.</p> <p>The abbreviations <b>-utf8</b> or <b>-UTF8</b> are equivalent to <b>-enc=utf8</b>, and the abbreviation <b>-guess</b> is equivalent to <b>-enc=guess</b>. So to process a file named <b>file.pl</b> which is encoded in UTF-8 you can use:</p>  <pre>   perltidy -utf8 file.pl
    </pre> <p>or</p>  <pre>   perltidy -guess file.pl
    </pre> <p>or simply</p>  <pre>   perltidy file.pl
    </pre> <p>since <b>-guess</b> is the default.</p> <p>To process files with an encoding other than UTF-8, it would be necessary to write a short program which calls the Perl::Tidy module with some pre- and post-processing to handle decoding and encoding.</p> </dd> 
<dt><b>-eos=s</b>, <b>--encode-output-strings=s</b></dt> 
<dd>This flag was added to resolve an issue involving the interface between Perl::Tidy and calling programs, and in particular <b>Code::TidyAll (tidyall)</b>. <p>If you only run the <b>perltidy</b> binary this flag has no effect. If you run a program which calls the Perl::Tidy module and receives a string in return, then the meaning of the flag is as follows:</p> </dd>
</dl> <ul> <li>The setting <b>-eos</b> means Perl::Tidy should encode any string which it decodes. This is the default because it makes perltidy behave well as a filter, and is the correct setting for most programs.</li> <li>The setting <b>-neos</b> means that a string should remain decoded if it was decoded by Perl::Tidy. This is only appropriate if the calling program will handle any needed encoding before outputting the string.</li>
</ul> <p>The default was changed from <b>-neos</b> to <b>-eos</b> in versions after 20220217. If this change causes a program to start running incorrectly on encoded files, an emergency fix might be to set <b>-neos</b>. Additional information can be found in the man pages for the <b>Perl::Tidy</b> module and also in &lt;https://github.com/perltidy/perltidy/blob/master/docs/eos_flag.md&gt;.</p> <dl> 
<dt><b>-gcs</b>, <b>--use-unicode-gcstring</b></dt> 
<dd>This flag controls whether or not perltidy may use module Unicode::GCString to obtain accurate display widths of wide characters. The default is <b>--nouse-unicode-gcstring</b>. <p>If this flag is set, and text is encoded, perltidy will look for the module Unicode::GCString and, if found, will use it to obtain character display widths. This can improve displayed vertical alignment for files with wide characters. It is a nice feature but it is off by default to avoid conflicting formatting when there are multiple developers. Perltidy installation does not require Unicode::GCString, so users wanting to use this feature need set this flag and also to install Unicode::GCString separately.</p> <p>If this flag is set and perltidy does not find module Unicode::GCString, a warning message will be produced and processing will continue but without the potential benefit provided by the module.</p> <p>Also note that actual vertical alignment depends upon the fonts used by the text display software, so vertical alignment may not be optimal even when Unicode::GCString is used.</p> </dd> 
<dt><b>-ole=s</b>, <b>--output-line-ending=s</b></dt> 
<dd>where s=&quot;win&quot;, &quot;dos&quot;, &quot;unix&quot;, or &quot;mac&quot;. This flag tells perltidy to output line endings for a specific system. Normally, perltidy writes files with the line separator character of the host system. The &quot;win&quot; and &quot;dos&quot; flags have an identical result.</dd> 
<dt><b>-ple</b>, <b>--preserve-line-endings</b></dt> 
<dd>This flag tells perltidy to write its output files with the same line endings as the input file, if possible. It should work for <b>dos</b>, <b>unix</b>, and <b>mac</b> line endings. It will only work if perltidy input comes from a filename (rather than stdin, for example). If perltidy has trouble determining the input file line ending, it will revert to the default behavior of using the line ending of the host system.</dd> 
<dt><b>-atnl</b>, <b>--add-terminal-newline</b></dt> 
<dd>This flag, which is enabled by default, allows perltidy to terminate the last line of the output stream with a newline character, regardless of whether or not the input stream was terminated with a newline character. If this flag is negated, with <b>-natnl</b>, then perltidy will add a terminal newline to the the output stream only if the input stream is terminated with a newline. <p>Negating this flag may be useful for manipulating one-line scripts intended for use on a command line.</p> </dd> 
<dt><b>-it=n</b>, <b>--iterations=n</b></dt> 
<dd>This flag causes perltidy to do <b>n</b> complete iterations. The reason for this flag is that code formatting is an iterative process and in some cases the output from perltidy can be different if it is applied a second time. For most purposes the default of <b>n=1</b> should be satisfactory. However <b>n=2</b> can be useful when a major style change is being made, or when code is being beautified on check-in to a source code control system. It has been found to be extremely rare for the output to change after 2 iterations. If a value <b>n</b> is greater than 2 is input then a convergence test will be used to stop the iterations as soon as possible, almost always after 2 iterations. See the next item for a simplified iteration control. <p>This flag has no effect when perltidy is used to generate html.</p> </dd> 
<dt><b>-conv</b>, <b>--converge</b></dt> 
<dd>This flag is equivalent to <b>-it=4</b> and is included to simplify iteration control. Perltidy will check for convergence and stop iterating as soon as possible. The default is <b>-nconv</b> (no convergence check). Using <b>-conv</b> will approximately double run time since typically one extra iteration is required to verify convergence. No extra iterations are required if no new line breaks are made, and two extra iterations are occasionally needed when reformatting complex code structures, such as deeply nested ternary statements.</dd>
</dl> <h3>Code Indentation Control</h3>
<dl> 
<dt><b>-ci=n</b>, <b>--continuation-indentation=n</b></dt> 
<dd>Continuation indentation is extra indentation spaces applied when a long line is broken. The default is n=2, illustrated here:  <pre> my $level =   # -ci=2
   ( $max_index_to_go &gt;= 0 ) ? $levels_to_go[0] : $last_output_level;
    </pre> <p>The same example, with n=0, is a little harder to read:</p>  <pre> my $level =   # -ci=0
 ( $max_index_to_go &gt;= 0 ) ? $levels_to_go[0] : $last_output_level;
    </pre> <p>The value given to <b>-ci</b> is also used by some commands when a small space is required. Examples are commands for outdenting labels, <b>--outdent-labels</b> (<b>-ola</b>), and control keywords, <b>--outdent-keywords</b> (<b>-okw</b>).</p> <p>When default values are not used, it is recommended that either</p> <p>(1) the value <b>n</b> given with <b>-ci=n</b> be no more than about one-half of the number of spaces assigned to a full indentation level on the <b>-i=n</b> command, or</p> <p>(2) the flag <b>--extended-continuation-indentation</b> is used (see next section).</p> </dd> 
<dt><b>-xci</b>, <b>--extended-continuation-indentation</b></dt> 
<dd>This flag allows perltidy to use some improvements which have been made to its indentation model. One of the things it does is &quot;extend&quot; continuation indentation deeper into structures, hence the name. The improved indentation is particularly noticeable when the flags <b>-ci=n</b> and <b>-i=n</b> use the same value of <b>n</b>. There are no significant disadvantages to using this flag, but to avoid disturbing existing formatting the default is not to use it, <b>-nxci</b>. <p>Please see the section &quot;<b>-pbp</b>, <b>--perl-best-practices</b>&quot; for an example of how this flag can improve the formatting of ternary statements. It can also improve indentation of some multiline qw lists as shown below.</p>  <pre>        # perltidy
        foreach $color (
            qw(
            AntiqueWhite3 Bisque1 Bisque2 Bisque3 Bisque4
            SlateBlue3 RoyalBlue1 SteelBlue2 DeepSkyBlue3
            ),
            qw(
            LightBlue1 DarkSlateGray1 Aquamarine2 DarkSeaGreen2
            SeaGreen1 Yellow1 IndianRed1 IndianRed2 Tan1 Tan4
            )
          )
        # perltidy -xci
        foreach $color (
            qw(
                AntiqueWhite3 Bisque1 Bisque2 Bisque3 Bisque4
                SlateBlue3 RoyalBlue1 SteelBlue2 DeepSkyBlue3
            ),
            qw(
                LightBlue1 DarkSlateGray1 Aquamarine2 DarkSeaGreen2
                SeaGreen1 Yellow1 IndianRed1 IndianRed2 Tan1 Tan4
            )
          )
    </pre> </dd> 
<dt><b>-mci</b>, <b>--minimize-continuation-indentation</b></dt> 
<dd>This flag allows perltidy to remove continuation indentation in some special cases where it is not really unnecessary. For a simple example, the default formatting for the following snippet is:  <pre>    # perltidy -nmci
    $self-&gt;blurt( &quot;Error: No INPUT for type '$type', typekind '&quot;
          . $type-&gt;xstype
          . &quot;' found&quot; );
    </pre> <p>The second and third lines are one level deep in a container, and are also statement continuations, so they get indented by the sum of the full indentation <b>-i</b> value and the continuation indentation <b>-ci</b> value. If this flag is set, the indentation is reduced by <b>-ci</b> spaces, giving</p>  <pre>    # perltidy -mci
    $self-&gt;blurt( &quot;Error: No INPUT for type '$type', typekind '&quot;
        . $type-&gt;xstype
        . &quot;' found&quot; );
    </pre> <p>This flag is off by default.</p> </dd> 
<dt><b>-sil=n</b> <b>--starting-indentation-level=n</b></dt> 
<dd>By default, perltidy examines the input file and tries to determine the starting indentation level. While it is often zero, it may not be zero for a code snippet being sent from an editing session. <p>To guess the starting indentation level perltidy simply assumes that indentation scheme used to create the code snippet is the same as is being used for the current perltidy process. This is the only sensible guess that can be made. It should be correct if this is true, but otherwise it probably won't. For example, if the input script was written with <b>-i=2</b> and the current perltidy flags have <b>-i=4</b>, the wrong initial indentation will be guessed for a code snippet which has non-zero initial indentation. Likewise, if an entabbing scheme is used in the input script and not in the current process then the guessed indentation will be wrong.</p> <p>If the default method does not work correctly, or you want to change the starting level, use <b>-sil=n</b>, to force the starting level to be n.</p> </dd> 
<dt><b>List indentation</b> using <b>--line-up-parentheses</b>, <b>-lp</b> or <b>--extended--line-up-parentheses</b> , <b>-xlp</b></dt> 
<dd>These flags provide an alternative indentation method for list data. The original flag for this is <b>-lp</b>, but it has some limitations (explained below) which are avoided with the newer <b>-xlp</b> flag. So <b>-xlp</b> is probably the better choice for new work, but the <b>-lp</b> flag is retained to minimize changes to existing formatting. If you enter both <b>-lp</b> and <b>-xlp</b>, then <b>-xlp</b> will be used. <p>In the default indentation method perltidy indents lists with 4 spaces, or whatever value is specified with <b>-i=n</b>. Here is a small list formatted in this way:</p>  <pre>    # perltidy (default)
    @month_of_year = (
        'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
        'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
    );
    </pre> <p>The <b>-lp</b> or <b>-xlp</b> flags add extra indentation to cause the data to begin past the opening parentheses of a sub call or list, or opening square bracket of an anonymous array, or opening curly brace of an anonymous hash. With this option, the above list would become:</p>  <pre>    # perltidy -lp or -xlp
    @month_of_year = (
                       'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                       'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
    );
    </pre> <p>If the available line length (see <b>-l=n</b> ) does not permit this much space, perltidy will use less. For alternate placement of the closing paren, see the next section.</p> <p>These flags have no effect on code BLOCKS, such as if/then/else blocks, which always use whatever is specified with <b>-i=n</b>.</p> <p>Some limitations on these flags are:</p> </dd>
</dl> <ul> <li>A limitation on <b>-lp</b>, but not <b>-xlp</b>, occurs in situations where perltidy does not have complete freedom to choose line breaks. Then it may temporarily revert to its default indentation method. This can occur for example if there are blank lines, block comments, multiline quotes, or side comments between the opening and closing parens, braces, or brackets. It will also occur if a multiline anonymous sub occurs within a container since that will impose specific line breaks (such as line breaks after statements).</li> <li>For both the <b>-lp</b> and <b>-xlp</b> flags, any parameter which significantly restricts the ability of perltidy to choose newlines will conflict with these flags and will cause them to be deactivated. These include <b>--indent-only</b>, <b>--freeze-newlines</b>, <b>--noadd-newlines</b>, and <b>--nodelete-old-newlines</b>.</li> <li>The <b>-lp</b> and <b>-xlp</b> options may not be used together with the <b>-t</b> tabs option. They may, however, be used with the <b>-et=n</b> tab method</li>
</ul> <p>There are some potential disadvantages of this indentation method compared to the default method that should be noted:</p>
<ul> <li>The available line length can quickly be used up if variable names are long. This can cause deeply nested code to quickly reach the line length limit, and become badly formatted, much sooner than would occur with the default indentation method.</li> <li>Since the indentation depends on the lengths of variable names, small changes in variable names can cause changes in indentation over many lines in a file. This means that minor name changes can produce significant file differences. This can be annoying and does not occur with the default indentation method.</li>
</ul> <p>Some things that can be done to minimize these problems are:</p>
<ul> <li>Increase <b>--maximum-line-length=n</b> above the default <b>n=80</b> characters if necessary.</li> <li>If you use <b>-xlp</b> then long side comments can limit the indentation over multiple lines. Consider adding the flag <b>--ignore-side-comment-lengths</b> to prevent this, or minimizing the use of side comments.</li> <li>Apply this style in a limited way. By default, it applies to all list containers (not just lists in parentheses). The next section describes how to limit this style to, for example, just function calls. The default indentation method will be applied elsewhere.</li>
</ul> 
<dl> 
<dt><b>-lpil=s</b>, <b>--line-up-parentheses-inclusion-list</b> and <b>-lpxl=s</b>, <b>--line-up-parentheses-exclusion-list</b></dt> 
<dd>The following discussion is written for <b>-lp</b> but applies equally to the newer <b>-xlp</b> version. By default, the <b>-lp</b> flag applies to as many containers as possible. The set of containers to which the <b>-lp</b> style applies can be reduced by either one of these two flags: <p>Use <b>--line-up-parentheses-inclusion-list=s</b> (<b>-lpil=s</b>) to specify the containers to which <b>-lp</b> applies, or</p> <p>use <b>--line-up-parentheses-exclusion-list=s</b> (<b>-lpxl=s</b>) to specify the containers to which <b>-lp</b> does NOT apply.</p> <p>Only one of these two flags may be used. Both flags can achieve the same result, but the <b>-lpil=s</b> flag is much easier to describe and use and is recommended. The <b>-lpxl=s</b> flag was the original implementation and is only retained for backwards compatibility.</p> <p>This list <b>s</b> for these parameters is a string with space-separated items. Each item consists of up to three pieces of information in this order: (1) an optional letter code (2) a required container type, and (3) an optional numeric code.</p> <p>The only required piece of information is a container type, which is one of '(', '[', or '{'. For example the string</p>  <pre>  -lpil='('
    </pre> <p>means use -lp formatting only on lists within parentheses, not lists in square-brackets or braces. The same thing could alternatively be specified with</p>  <pre>  -lpxl = '[ {'
    </pre> <p>which says to exclude lists within square-brackets and braces. So what remains is lists within parentheses.</p> <p>A second optional item of information which can be given for parentheses is an alphanumeric letter which is used to limit the selection further depending on the type of token immediately before the paren. The possible letters are currently 'k', 'K', 'f', 'F', 'w', and 'W', with these meanings for matching whatever precedes an opening paren:</p>  <pre> 'k' matches if the previous nonblank token is a perl keyword
     (such as 'if', 'while'),
 'K' matches if 'k' does not: previous token is not a keyword
 'f' matches if previous token is a function (not a keyword)
 'F' matches if 'f' does not.
 'w' matches if either 'k' or 'f' match.
 'W' matches if 'w' does not.
    </pre> <p>For example:</p>  <pre>  -lpil = 'f('
    </pre> <p>means only apply -lp to function calls, and</p>  <pre>  -lpil = 'w('
    </pre> <p>means only apply -lp to parenthesized lists which follow a function or a keyword.</p> <p>This last example could alternatively be written using the <b>-lpxl=s</b> flag as</p>  <pre>  -lpxl = '[ { W('
    </pre> <p>which says exclude <b>-lp</b> for lists within square-brackets, braces, and parens NOT preceded by a keyword or function. Clearly, the <b>-lpil=s</b> method is easier to understand.</p> <p>An optional numeric code may follow any of the container types to further refine the selection based on container contents. The numeric codes are:</p>  <pre>  '0' or blank: no restriction is placed on container contents
  '1' the container contents must be a simple list without sublists
  '2' the container contents must be a simple list without sublists,
      without code blocks, and without ternary operators
    </pre> <p>For example,</p>  <pre>  -lpil = 'f(2'
    </pre> <p>means only apply -lp to function calls with simple lists (not containing any sublists, code blocks or ternary expressions).</p> </dd> 
<dt><b>-cti=n</b>, <b>--closing-token-indentation</b></dt> 
<dd>The <b>-cti=n</b> flag controls the indentation of a line beginning with a &quot;)&quot;, &quot;]&quot;, or a non-block &quot;}&quot;. Such a line receives:  <pre> -cti = 0 no extra indentation (default)
 -cti = 1 extra indentation such that the closing token
        aligns with its opening token.
 -cti = 2 one extra indentation level if the line looks like:
        );  or  ];  or  };
 -cti = 3 one extra indentation level always
    </pre> <p>The flags <b>-cti=1</b> and <b>-cti=2</b> work well with the <b>--line-up-parentheses</b> (<b>-lp</b>) flag (previous section).</p>  <pre>    # perltidy -lp -cti=1
    @month_of_year = (
                       'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                       'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
                     );
    # perltidy -lp -cti=2
    @month_of_year = (
                       'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                       'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
                       );
    </pre> <p>These flags are merely hints to the formatter and they may not always be followed. In particular, if -lp is not being used, the indentation for <b>cti=1</b> is constrained to be no more than one indentation level.</p> <p>If desired, this control can be applied independently to each of the closing container token types. In fact, <b>-cti=n</b> is merely an abbreviation for <b>-cpi=n -csbi=n -cbi=n</b>, where: <b>-cpi</b> or <b>--closing-paren-indentation</b> controls <b>)</b>'s, <b>-csbi</b> or <b>--closing-square-bracket-indentation</b> controls <b>]</b>'s, <b>-cbi</b> or <b>--closing-brace-indentation</b> controls non-block <b>}</b>'s.</p> </dd> 
<dt><b>-icp</b>, <b>--indent-closing-paren</b></dt> 
<dd>The <b>-icp</b> flag is equivalent to <b>-cti=2</b>, described in the previous section. The <b>-nicp</b> flag is equivalent <b>-cti=0</b>. They are included for backwards compatibility.</dd> 
<dt><b>-icb</b>, <b>--indent-closing-brace</b></dt> 
<dd>The <b>-icb</b> option gives one extra level of indentation to a brace which terminates a code block . For example,  <pre>        if ($task) {
            yyy();
            }    # -icb
        else {
            zzz();
            }
    </pre> <p>The default is not to do this, indicated by <b>-nicb</b>.</p> </dd> 
<dt><b>-ils</b>, <b>--indent-leading-semicolon</b></dt> 
<dd>A line which begins with a leading semicolon will, by default, have the extra number of indentation spaces defined by <b>--continuation-indentation=n</b>. This extra indentation can be removed by setting <b>-nils</b>.  <pre>    # default
    $z = sqrt( $x**2 + $y**2 )
      ;    # &lt;-- indented by ci spaces
    # -nils
    $z = sqrt( $x**2 + $y**2 )
    ;    # &lt;-- not indented by ci spaces
    </pre> <p>Note that leading semicolons do not normally occur unless requested with <b>--break-at-old-semicolon-breakpoints</b> or forced, for example by a blank line as in this example.</p> </dd> 
<dt><b>-nib</b>, <b>--non-indenting-braces</b></dt> 
<dd>Normally, lines of code contained within a pair of block braces receive one additional level of indentation. This flag, which is enabled by default, causes perltidy to look for opening block braces which are followed by a special side comment. This special side comment is <b>#&lt;&lt;&lt;</b> by default. If found, the code between this opening brace and its corresponding closing brace will not be given the normal extra indentation level. For example:  <pre>        { #&lt;&lt;&lt;   a closure to contain lexical vars
        my $var;  # this line does not get one level of indentation
        ...
        }
        # this line does not 'see' $var;
    </pre> <p>This can be useful, for example, when combining code from different files. Different sections of code can be placed within braces to keep their lexical variables from being visible to the end of the file. To keep the new braces from causing all of their contained code to be indented if you run perltidy, and possibly introducing new line breaks in long lines, you can mark the opening braces with this special side comment.</p> <p>Only the opening brace needs to be marked, since perltidy knows where the closing brace is. Braces contained within marked braces may also be marked as non-indenting.</p> <p>If your code happens to have some opening braces followed by '#&lt;&lt;&lt;', and you don't want this behavior, you can use <b>-nnib</b> to deactivate it. To make it easy to remember, the default string is the same as the string for starting a <b>format-skipping</b> section. There is no confusion because in that case it is for a block comment rather than a side-comment.</p> <p>The special side comment can be changed with the next parameter.</p> </dd> 
<dt><b>-nibp=s</b>, <b>--non-indenting-brace-prefix=s</b></dt> 
<dd>The <b>-nibp=string</b> parameter may be used to change the marker for non-indenting braces. The default is equivalent to -nibp='#&lt;&lt;&lt;'. The string that you enter must begin with a # and should be in quotes as necessary to get past the command shell of your system. This string is the leading text of a regex pattern that is constructed by prepending a '^' and appending a'\s', so you must also include backslashes for characters to be taken literally rather than as patterns. <p>For example, to match the side comment '#++', the parameter would be</p>  <pre>  -nibp='#\+\+'
    </pre> </dd> 
<dt><b>-olq</b>, <b>--outdent-long-quotes</b></dt> 
<dd>When <b>-olq</b> is set, lines which is a quoted string longer than the value <b>maximum-line-length</b> will have their indentation removed to make them more readable. This is the default. To prevent such out-denting, use <b>-nolq</b>.</dd> 
<dt><b>-oll</b>, <b>--outdent-long-lines</b></dt> 
<dd>This command is equivalent to the combination <b>--outdent-long-quotes</b> and <b>--outdent-long-comments</b>, and it is included for compatibility with previous versions of perltidy. The negation of this also works, <b>-noll</b> or <b>--nooutdent-long-lines</b>, and is equivalent to setting <b>-nolq</b> and <b>-nolc</b>.</dd> 
<dt><b>Outdenting Labels:</b> <b>-ola</b>, <b>--outdent-labels</b></dt> 
<dd>This command will cause labels to be outdented by the number of spaces defined by <b>--continuation-indentation=n</b>, if possible. This is the default. For example:  <pre>        my $i;
      LOOP: while ( $i = &lt;FOTOS&gt; ) {
            chomp($i);
            next unless $i;
            fixit($i);
        }
    </pre> <p>Use <b>-nola</b> to prevent this. To control line breaks after labels see &quot;-bal=n, --break-after-labels=n&quot;.</p> </dd> 
<dt><b>Outdenting Keywords</b></dt> 

</dl> <dl> 
<dt><b>-okw</b>, <b>--outdent-keywords</b></dt> 
<dd>The command <b>-okw</b> will cause certain leading control keywords to be outdented by the number of spaces defined by <b>--continuation-indentation=n</b>spaces, if possible. By default, these keywords are &quot;redo&quot;, &quot;next&quot;, &quot;last&quot;, &quot;goto&quot;, and &quot;return&quot;. The intention is to make these control keywords easier to see. To change this list of keywords being outdented, see the next section. <p>For example, using &quot;perltidy -okw&quot; on the previous example gives:</p>  <pre>        my $i;
      LOOP: while ( $i = &lt;FOTOS&gt; ) {
            chomp($i);
          next unless $i;
            fixit($i);
        }
    </pre> <p>Notice that the keyword <b>next</b> has been outdented. The default is not to do this.</p> </dd> 
<dt><b>Specifying Outdented Keywords:</b> <b>-okwl=string</b>, <b>--outdent-keyword-list=string</b></dt> 
<dd>This command can be used to change the keywords which are outdented with the <b>-okw</b> command. The parameter <b>string</b> is a required list of perl keywords, which should be placed in quotes if there are more than one. By itself, it does not cause any outdenting to occur, so the <b>-okw</b> command is still required. <p>For example, the commands &quot;-okwl=&quot;next last redo goto&quot; -okw&quot; will cause those four keywords to be outdented.</p> </dd>
</dl>  <h3>Whitespace Control</h3>
<p>Whitespace refers to the blank space between variables, operators, and other code tokens.</p>
<dl> 
<dt><b>-fws</b>, <b>--freeze-whitespace</b></dt> 
<dd>This flag causes your original whitespace to remain unchanged, and causes the rest of the whitespace commands in this section, the Code Indentation section, and the Comment Control section to be ignored.</dd> 
<dt><b>Tightness of curly braces, parentheses, and square brackets</b></dt> 
<dd>Here the term &quot;tightness&quot; will mean the closeness with which pairs of enclosing tokens, such as parentheses, contain the quantities within. A numerical value of 0, 1, or 2 defines the tightness, with 0 being least tight and 2 being most tight. Spaces within containers are always symmetric, so if there is a space after a &quot;(&quot; then there will be a space before the corresponding &quot;)&quot;. <p>The <b>-pt=n</b> or <b>--paren-tightness=n</b> parameter controls the space within parens. The example below shows the effect of the three possible values, 0, 1, and 2:</p>  <pre> if ( ( my $len_tab = length( $tabstr ) ) &gt; 0 ) {  # -pt=0
 if ( ( my $len_tab = length($tabstr) ) &gt; 0 ) {    # -pt=1 (default)
 if ((my $len_tab = length($tabstr)) &gt; 0) {        # -pt=2
    </pre> <p>When n is 0, there is always a space to the right of a '(' and to the left of a ')'. For n=2 there is never a space. For n=1, the default, there is a space unless the quantity within the parens is a single token, such as an identifier or quoted string.</p> <p>Likewise, the parameter <b>-sbt=n</b> or <b>--square-bracket-tightness=n</b> controls the space within square brackets, as illustrated below.</p>  <pre> $width = $col[ $j + $k ] - $col[ $j ];  # -sbt=0
 $width = $col[ $j + $k ] - $col[$j];    # -sbt=1 (default)
 $width = $col[$j + $k] - $col[$j];      # -sbt=2
    </pre> <p>Curly braces which do not contain code blocks are controlled by the parameter <b>-bt=n</b> or <b>--brace-tightness=n</b>.</p>  <pre> $obj-&gt;{ $parsed_sql-&gt;{ 'table' }[0] };    # -bt=0
 $obj-&gt;{ $parsed_sql-&gt;{'table'}[0] };      # -bt=1 (default)
 $obj-&gt;{$parsed_sql-&gt;{'table'}[0]};        # -bt=2
    </pre> <p>And finally, curly braces which contain blocks of code are controlled by the parameter <b>-bbt=n</b> or <b>--block-brace-tightness=n</b> as illustrated in the example below (<b>-bbt=0</b> is the default).</p>  <pre> %bf = map { $_ =&gt; -M $_ } grep { /\.deb$/ } dirents '.'; # -bbt=0
 %bf = map { $_ =&gt; -M $_ } grep {/\.deb$/} dirents '.';   # -bbt=1
 %bf = map {$_ =&gt; -M $_} grep {/\.deb$/} dirents '.';     # -bbt=2
    </pre> <p>To simplify input in the case that all of the tightness flags have the same value <b>n</b>, the parameter <b>-act=n</b> or <b>--all-containers-tightness=n</b> is an abbreviation for the combination <b>-pt=n -sbt=n -bt=n -bbt=n</b>.</p> </dd> 
<dt><b>-mutt=s</b>, <b>--multiple-token-tightness=s</b></dt> 
<dd>To review, the tightness controls described in the previous section have three possible integer values: 0, 1, and 2, where <b>n=0</b> always adds a space, and <b>n=2</b> never adds a space. <p>The default value <b>n=1</b> adds space only if the container holds multiple tokens. Some perltidy tokens may be rather long, and it can be preferable to space some of them as if they were multple tokens. This can be done with this paramter.</p> <p>For example, in the following expression the &quot;qw&quot; list is a single token and therefore there the default formatting does not put spaces within the square brackets:</p>  <pre>    my $rlist = [qw(alpha beta gamma)];
    </pre> <p>This can be changed with</p>  <pre>    # perltidy -mutt='qw'
    my $rlist = [ qw(alpha beta gamma) ];
    </pre> <p>This tells perltidy to space a &quot;qw&quot;list as if it were multiple tokens when the default tightness is used.</p> <p>The parameter <b>s</b> may contain any of the following perl operators:</p>  <pre>    qw q qq qx qr s y tr m
    </pre> <p>Other possible specifications are</p>  <pre>    q*   - all of the above operators
    Q    - all of the above plus any quoted text
    h    - a here-doc target, such as '&lt;&lt;EOT'
    &lt;&lt;&gt;&gt; - the double-diamond operator
    </pre> <p>A symbol may be negated by preceding it with a carat <b>^</b> symbol. The double-diamond operator is always included unless negated in this way.</p> </dd> 
<dt><b>-xbt</b>, <b>--extended-block-tightness</b></dt> 
<dd>There are two controls for spacing within curly braces, namely <b>--block-brace-tightness=n</b> for code block braces and <b>--brace-tightness=n</b> for all other braces. <p>There is a little fuzziness in this division of brace types though because the curly braces considered by perltidy to contain code blocks for formatting purposes, such as highlighting code structure, exclude some of the small code blocks used by Perl mainly for isolating terms. These include curly braces following a keyword where an indirect object might occur, or curly braces following a type symbol. For example, perltidy does not mark the following braces as code block braces:</p>  <pre>    print {*STDERR} $message;
    return ${$foo};
    </pre> <p>Consequently, the spacing within these small braced containers by default follows the flag <b>--brace-tightness=n</b> rather than <b>--block-brace-tightness=n</b>, as one might expect.</p> <p>If desired, small blocks such as these can be made to instead follow the spacing defined by the <b>--block-brace-tightness=n</b> flag by setting <b>--extended-block-tightness</b>. The specific types of small blocks to which this parameter applies is controlled by a companion control parameter, described in the next section.</p> <p>Note that if the two flags <b>--block-brace-tightness=n</b> and <b>--brace-tightness=n</b> have the same value <b>n</b> then there would be no reason to set this flag.</p> </dd> 
<dt><b>-xbtl=s</b>, <b>--extended-block-tightness-list=s</b></dt> 
<dd>The previous parameter <b>--extended-block-tightness</b> (<b>-xbt</b>) can be made to apply to curly braces preceded by any of the keywords  <pre>    print printf exec system say
    </pre> <p>and/or the special symbols</p>  <pre>    $ @ % &amp; * $#
    </pre> <p>The parameter string <b>s</b> may contain a selection of these keywords and symbols to indicate the brace types to which <b>--extended-block-tightness</b> applies. For convenience, all of the keywords can be selected with 'k', and all of the special symbols can be selected with 't'. The default is equivalent to <b>-xbtl='k'</b>, which selects all of the keywords.</p> <p>Examples:</p>  <pre>  -xbtl='k'          # selects just the keywords [DEFAULT]
  -xbtl=&quot;t&quot;          # selects just the special type symbols
  -xbtl=&quot;k t&quot;        # selects all keywords and symbols, or simply
  -xbtl=&quot;kt&quot;         # selects all keywords and symbols
  -xbtl=&quot;print say&quot;  # selects just keywords B&lt;print&gt; and B&lt;say&gt;:
    </pre> <p>Here are some formatting examples using the default values of <b>--brace-tightness=n</b> and <b>--block-brace-tightness=n</b>. Note that in these examples <b>$ref</b><b></b> is in block braces but <b></b><b>$key</b><b></b> is not.</p>  <pre>    # default formatting
    print {*STDERR} $message;
    my $val = ${$ref}{$key};
    # perltidy -xbt           or
    # perltidy -xbt -xbtl=k
    print { *STDERR } $message;
    my $val = ${$ref}{$key};
    # perltidy -xbt -xbtl=t
    print {*STDERR} $message;
    my $val = ${ $ref }{$key};
    # perltidy -xbt -xbtl=kt
    print { *STDERR } $message;
    my $val = ${ $ref }{$key};
    </pre> <p>Finally, note that this parameter merely changes the way that the parameter <b>--extended-block-tightness</b> works. It has no effect unless <b>--extended-block-tightness</b> is actually set.</p> </dd> 
<dt><b>-tso</b>, <b>--tight-secret-operators</b></dt> 
<dd>The flag <b>-tso</b> causes certain perl token sequences (secret operators) which might be considered to be a single operator to be formatted &quot;tightly&quot; (without spaces). The operators currently modified by this flag are:  <pre>     0+  +0  ()x!! ~~&lt;&gt;  ,=&gt;   =( )=
    </pre> <p>For example the sequence <b>0 +</b>, which converts a string to a number, would be formatted without a space: <b>0+</b> when the <b>-tso</b> flag is set. This flag is off by default.</p> </dd> 
<dt><b>-sts</b>, <b>--space-terminal-semicolon</b></dt> 
<dd>Some programmers prefer a space before all terminal semicolons. The default is for no such space, and is indicated with <b>-nsts</b> or <b>--nospace-terminal-semicolon</b>.  <pre>        $i = 1 ;     #  -sts
        $i = 1;      #  -nsts   (default)
    </pre> </dd> 
<dt><b>-sfs</b>, <b>--space-for-semicolon</b></dt> 
<dd>Semicolons within <b>for</b> loops may sometimes be hard to see, particularly when commas are also present. This option places spaces on both sides of these special semicolons, and is the default. Use <b>-nsfs</b> or <b>--nospace-for-semicolon</b> to deactivate it.  <pre> for ( @a = @$ap, $u = shift @a ; @a ; $u = $v ) {  # -sfs (default)
 for ( @a = @$ap, $u = shift @a; @a; $u = $v ) {    # -nsfs
    </pre> </dd> 
<dt><b>-asc</b>, <b>--add-semicolons</b></dt> 
<dd>Setting <b>-asc</b> allows perltidy to add any missing optional semicolon at the end of a line which is followed by a closing curly brace on the next line. This is the default, and may be deactivated with <b>-nasc</b> or <b>--noadd-semicolons</b>.</dd> 
<dt><b>-dsm</b>, <b>--delete-semicolons</b></dt> 
<dd>Setting <b>-dsm</b> allows perltidy to delete extra semicolons which are simply empty statements. This is the default, and may be deactivated with <b>-ndsm</b> or <b>--nodelete-semicolons</b>. (Such semicolons are not deleted, however, if they would promote a side comment to a block comment).</dd> 
<dt><b>-aws</b>, <b>--add-whitespace</b></dt> 
<dd>Setting this option allows perltidy to add certain whitespace to improve code readability. This is the default. If you do not want any whitespace added, but are willing to have some whitespace deleted, use <b>-naws</b>. (Use <b>--freeze-whitespace</b> (<b>-fws</b>) to leave whitespace completely unchanged).</dd> 
<dt><b>-dws</b>, <b>--delete-old-whitespace</b></dt> 
<dd>Setting this option allows perltidy to remove optional whitespace between characters in the input file. The default is to not to do this (<b>-nodelete-old-whitespace</b>). This parameter has little effect by itself. But in combination with <b>--noadd-whitespace</b> it will cause most of the whitespace in a file to be removed.</dd> 
<dt><b>Detailed whitespace controls around tokens</b></dt> 
<dd>For those who want more detailed control over the whitespace around tokens, there are four parameters which can directly modify the default whitespace rules built into perltidy for any token. They are: <p><b>-wls=s</b> or <b>--want-left-space=s</b>,</p> <p><b>-nwls=s</b> or <b>--nowant-left-space=s</b>,</p> <p><b>-wrs=s</b> or <b>--want-right-space=s</b>,</p> <p><b>-nwrs=s</b> or <b>--nowant-right-space=s</b>.</p> <p>These parameters are each followed by a quoted string, <b>s</b>, containing a list of token types. No more than one of each of these parameters should be specified, because repeating a command-line parameter always overwrites the previous one before perltidy ever sees it.</p> <p>To illustrate how these are used, suppose it is desired that there be no space on either side of the token types <b>= + - / *</b>. The following two parameters would specify this desire:</p>  <pre>  -nwls=&quot;= + - / *&quot;    -nwrs=&quot;= + - / *&quot;
    </pre> <p>(Note that the token types are in quotes, and that they are separated by spaces). With these modified whitespace rules, the following line of math:</p>  <pre>  $root = -$b + sqrt( $b * $b - 4. * $a * $c ) / ( 2. * $a );
    </pre> <p>becomes this:</p>  <pre>  $root=-$b+sqrt( $b*$b-4.*$a*$c )/( 2.*$a );
    </pre> <p>These parameters should be considered to be hints to perltidy rather than fixed rules, because perltidy must try to resolve conflicts that arise between them and all of the other rules that it uses. One conflict that can arise is if, between two tokens, the left token wants a space and the right one doesn't. In this case, the token not wanting a space takes priority.</p> <p>It is necessary to have a list of all token types in order to create this type of input. Such a list can be obtained by the command <b>--dump-token-types</b>. Also try the <b>-D</b> flag on a short snippet of code and look at the <i>.DEBUG</i> file to see the tokenization.</p> <p>To illustrate, suppose we do not want a space after a colon which introduces a sub attribute. We need to know its type. It is not a colon because that is the type of a ternary operator. The output of <b>--dump-token-types</b> states that it is token type 'A'. To verify this, we can run &quot;perltidy -D&quot; on a short piece of code containing such a colon, such as</p>  <pre>    sub foo : lvalue;
    </pre> <p>This produces a <i>.DEBUG</i> file which contains</p>  <pre>    1: sub foo : lvalue;
    1: SSSSSSSbAbwwwwww;
    </pre> <p>The top line is the input, and the bottom line shows the token types. The 'A' beneath the colon verifies that it is type <b>A</b>.</p> <p>So to prevent a space on the right of this colon we can use</p>  <pre>    # perltidy -nwrs='A'
    sub foo :lvalue;
    </pre> <p><b>WARNING</b> Be sure to put these tokens in quotes to avoid having them misinterpreted by your command shell.</p> </dd> 
<dt><b>Note1: Perltidy does always follow whitespace controls</b></dt> 
<dd>The various parameters controlling whitespace within a program are requests which perltidy follows as well as possible, but there are a number of situations where changing whitespace could change program behavior and is not done. Some of these are obvious; for example, we should not remove the space between the two plus symbols in '$x+ +$y' to avoid creating a '++' operator. Some are more subtle and involve the whitespace around bareword symbols and locations of possible filehandles. For example, consider the problem of formatting the following subroutine:  <pre>   sub print_div {
      my ($x,$y)=@_;
      print $x/$y;
   }
    </pre> <p>Suppose the user requests that / signs have a space to the left but not to the right. Perltidy will refuse to do this, but if this were done the result would be</p>  <pre>   sub print_div {
       my ($x,$y)=@_;
       print $x /$y;
   }
    </pre> <p>If formatted in this way, the program will not run (at least with recent versions of perl) because the $x is taken to be a filehandle and / is assumed to start a quote. In a complex program, there might happen to be a / which terminates the multiline quote without a syntax error, allowing the program to run, but not as intended.</p> <p>Related issues arise with other binary operator symbols, such as + and -, and in older versions of perl there could be problems with ternary operators. So to avoid changing program behavior, perltidy has the simple rule that whitespace around possible filehandles is left unchanged. Likewise, whitespace around unknown barewords is left unchanged. The reason is that if the barewords are defined in other modules, or in code that has not even been written yet, perltidy will not have seen their prototypes and must treat them cautiously.</p> <p>In perltidy this is implemented in the tokenizer by marking token following a <b>print</b> keyword as a special type <b>Z</b>. When formatting is being done, whitespace following this token type is generally left unchanged as a precaution against changing program behavior. This is excessively conservative but simple and easy to implement. Keywords which are treated similarly to <b>print</b> include <b>printf</b>, <b>sort</b>, <b>exec</b>, <b>system</b>. Changes in spacing around parameters following these keywords may have to be made manually. For example, the space, or lack of space, after the parameter $foo in the following line will be unchanged in formatting.</p>  <pre>   system($foo );
   system($foo);
    </pre> <p>To find if a token is of type <b>Z</b> you can use <b>perltidy -DEBUG</b>. For the first line above the result is</p>  <pre>   1: system($foo );
   1: kkkkkk{ZZZZb};
    </pre> <p>which shows that <b>system</b> is type <b>k</b> (keyword) and $foo is type <b>Z</b>.</p> </dd> 
<dt><b>Note2: Perltidy's whitespace rules are not perfect</b></dt> 
<dd>Despite these precautions, it is still possible to introduce syntax errors with some asymmetric whitespace rules, particularly when call parameters are not placed in containing parens or braces. For example, the following two lines will be parsed by perl without a syntax error:  <pre>  # original programming, syntax ok
  my @newkeys = map $_-$nrecs+@data, @oldkeys;
  # perltidy default, syntax ok
  my @newkeys = map $_ - $nrecs + @data, @oldkeys;
    </pre> <p>But the following will give a syntax error:</p>  <pre>  # perltidy -nwrs='-'
  my @newkeys = map $_ -$nrecs + @data, @oldkeys;
    </pre> <p>For another example, the following two lines will be parsed without syntax error:</p>  <pre>  # original programming, syntax ok
  for my $severity ( reverse $LOWEST+1 .. $HIGHEST ) { ...  }
  # perltidy default, syntax ok
  for my $severity ( reverse $LOWEST + 1 .. $HIGHEST ) { ... }
    </pre> <p>But the following will give a syntax error:</p>  <pre>  # perltidy -nwrs='+', syntax error:
  for my $severity ( reverse $LOWEST +1 .. $HIGHEST ) { ... }
    </pre> <p>To avoid subtle parsing problems like this, it is best to avoid spacing a binary operator asymmetrically with a space on the left but not on the right.</p> </dd> 
<dt><b>Space between specific keywords and opening paren</b></dt> 
<dd>When an opening paren follows a Perl keyword, no space is introduced after the keyword, unless it is (by default) one of these:  <pre>   my local our state and or xor err eq ne if else elsif until unless
   while for foreach return switch case given when catch
    </pre> <p>These defaults can be modified with two commands:</p> <p><b>-sak=s</b> or <b>--space-after-keyword=s</b> adds keywords.</p> <p><b>-nsak=s</b> or <b>--nospace-after-keyword=s</b> removes keywords.</p> <p>where <b>s</b> is a list of keywords (in quotes if necessary). For example,</p>  <pre>  my ( $a, $b, $c ) = @_;    # default
  my( $a, $b, $c ) = @_;     # -nsak=&quot;my local our&quot;
    </pre> <p>The abbreviation <b>-nsak='*'</b> is equivalent to including all of the keywords in the above list.</p> <p>When both <b>-nsak=s</b> and <b>-sak=s</b> commands are included, the <b>-nsak=s</b> command is executed first. For example, to have space after only the keywords (my, local, our) you could use <b>-nsak=&quot;*&quot; -sak=&quot;my local our&quot;</b>.</p> <p>To put a space after all keywords, see the next item.</p> </dd> 
<dt><b>Space between all keywords and opening parens</b></dt> 
<dd>When an opening paren follows a function or keyword, no space is introduced after the keyword except for the keywords noted in the previous item. To always put a space between a function or keyword and its opening paren, use the command: <p><b>-skp</b> or <b>--space-keyword-paren</b></p> <p>You may also want to use the flag <b>-sfp</b> (next item) too.</p> </dd> 
<dt><b>Space between all function names and opening parens</b></dt> 
<dd>When an opening paren follows a function the default and recommended formatting is not to introduce a space. To cause a space to be introduced use: <p><b>-sfp</b> or <b>--space-function-paren</b></p>  <pre>  myfunc( $a, $b, $c );    # default
  myfunc ( $a, $b, $c );   # -sfp
    </pre> <p>You will probably also want to use the flag <b>-skp</b> (previous item) too.</p> <p>The parameter is not recommended because spacing a function paren can make a program vulnerable to parsing problems by Perl. For example, the following two-line program will run as written but will have a syntax error if reformatted with -sfp:</p>  <pre>  if ( -e filename() ) { print &quot;I'm here\n&quot;; }
  sub filename { return $0 }
    </pre> <p>In this particular case the syntax error can be removed if the line order is reversed, so that Perl parses 'sub filename' first.</p> </dd> 
<dt><b>-fpva</b> or <b>--function-paren-vertical-alignment</b></dt> 
<dd>A side-effect of using the <b>-sfp</b> flag is that the parens may become vertically aligned. For example,  <pre>    # perltidy -sfp
    myfun     ( $aaa, $b, $cc );
    mylongfun ( $a, $b, $c );
    </pre> <p>This is the default behavior. To prevent this alignment use <b>-nfpva</b>:</p>  <pre>    # perltidy -sfp -nfpva
    myfun ( $aaa, $b, $cc );
    mylongfun ( $a, $b, $c );
    </pre> </dd> 
<dt><b>-spp=n</b> or <b>--space-prototype-paren=n</b></dt> 
<dd>This flag can be used to control whether a function prototype is preceded by a space. For example, the following prototype does not have a space.  <pre>      sub usage();
    </pre> <p>This integer <b>n</b> may have the value 0, 1, or 2 as follows:</p>  <pre>    -spp=0 means no space before the paren
    -spp=1 means follow the example of the source code [DEFAULT]
    -spp=2 means always put a space before the paren
    </pre> <p>The default is <b>-spp=1</b>, meaning that a space will be used if and only if there is one in the source code. Given the above line of code, the result of applying the different options would be:</p>  <pre>        sub usage();    # n=0 [no space]
        sub usage();    # n=1 [default; follows input]
        sub usage ();   # n=2 [space]
    </pre> </dd> 
<dt><b>-ssp=n</b> or <b>--space-signature-paren=n</b></dt> 
<dd>This flag is analogous to the previous except that it applies to the space before the opening paren of a sub <b>signature</b> rather than a sub <b>prototype</b>. <p>For example, consider the following line:</p>  <pre>      sub circle( $xc, $yc, $rad )
    </pre> <p>This space before the opening paren can be controlled with integer <b>n</b> which may have the value 0, 1, or 2 with these meanings:</p>  <pre>    -ssp=0 means no space before the paren
    -ssp=1 means follow the example of the source code [DEFAULT]
    -ssp=2 means always put a space before the paren
    </pre> <p>The default is <b>-ssp=1</b>, meaning that will be a space in the output if, and only if, there is one in the input. Given the above line of code, the result of applying the different options would be:</p>  <pre>    sub circle( $xc, $yc, $rad )   # n=0 [no space]
    sub circle( $xc, $yc, $rad )   # n=1 [default; same as input]
    sub circle ( $xc, $yc, $rad )  # n=2 [space]
    </pre> </dd> 
<dt><b>-kpit=n</b> or <b>--keyword-paren-inner-tightness=n</b></dt> 
<dd>The space inside of an opening paren, which itself follows a certain keyword, can be controlled by this parameter. The space on the inside of the corresponding closing paren will be treated in the same (balanced) manner. This parameter has precedence over any other paren spacing rules. The values of <b>n</b> are as follows:  <pre>   -kpit=0 means always put a space (not tight)
   -kpit=1 means ignore this parameter [default]
   -kpit=2 means never put a space (tight)
    </pre> <p>To illustrate, the following snippet is shown formatted in three ways:</p>  <pre>    if ( seek( DATA, 0, 0 ) ) { ... }    # perltidy (default)
    if (seek(DATA, 0, 0)) { ... }        # perltidy -pt=2
    if ( seek(DATA, 0, 0) ) { ... }      # perltidy -pt=2 -kpit=0
    </pre> <p>In the second case the -pt=2 parameter makes all of the parens tight. In the third case the -kpit=0 flag causes the space within the 'if' parens to have a space, since 'if' is one of the keywords to which the -kpit flag applies by default. The remaining parens are still tight because of the -pt=2 parameter.</p> <p>The set of keywords to which this parameter applies are by default are:</p>  <pre>   if elsif unless while until for foreach
    </pre> <p>These can be changed with the parameter <b>-kpitl=s</b> described in the next section.</p> </dd> 
<dt><b>-kpitl=string</b> or <b>--keyword-paren-inner-tightness-list=string</b></dt> 
<dd>This command can be used to change the keywords to which the previous parameter, <b>-kpit=n</b>, applies. The parameter <b>string</b> is a required list either keywords or functions, which should be placed in quotes if there are more than one. By itself, this parameter does not cause any change in spacing, so the <b>-kpit=n</b> command is still required. <p>For example, the commands &quot;-kpitl=&quot;if else while&quot; -kpit=2&quot; will cause the just the spaces inside parens following 'if', 'else', and 'while' keywords to follow the tightness value indicated by the <b>-kpit=2</b> flag.</p> </dd> 
<dt><b>-lop</b> or <b>--logical-padding</b></dt> 
<dd>In the following example some extra space has been inserted on the second line between the two open parens. This extra space is called &quot;logical padding&quot; and is intended to help align similar things vertically in some logical or ternary expressions.  <pre>    # perltidy [default formatting]
    $same =
      (      ( $aP eq $bP )
          &amp;&amp; ( $aS eq $bS )
          &amp;&amp; ( $aT eq $bT )
          &amp;&amp; ( $a-&gt;{'title'} eq $b-&gt;{'title'} )
          &amp;&amp; ( $a-&gt;{'href'} eq $b-&gt;{'href'} ) );
    </pre> <p>Note that this is considered to be a different operation from &quot;vertical alignment&quot; because space at just one line is being adjusted, whereas in &quot;vertical alignment&quot; the spaces at all lines are being adjusted. So it is sort of a local version of vertical alignment.</p> <p>Here is an example involving a ternary operator:</p>  <pre>    # perltidy [default formatting]
    $bits =
        $top &gt; 0xffff ? 32
      : $top &gt; 0xff   ? 16
      : $top &gt; 1      ? 8
      :                 1;
    </pre> <p>This behavior is controlled with the flag <b>--logical-padding</b>, which is set 'on' by default. If it is not desired it can be turned off using <b>--nological-padding</b> or <b>-nlop</b>. The above two examples become, with <b>-nlop</b>:</p>  <pre>    # perltidy -nlop
    $same =
      ( ( $aP eq $bP )
          &amp;&amp; ( $aS eq $bS )
          &amp;&amp; ( $aT eq $bT )
          &amp;&amp; ( $a-&gt;{'title'} eq $b-&gt;{'title'} )
          &amp;&amp; ( $a-&gt;{'href'} eq $b-&gt;{'href'} ) );
    # perltidy -nlop
    $bits =
      $top &gt; 0xffff ? 32
      : $top &gt; 0xff ? 16
      : $top &gt; 1    ? 8
      :               1;
    </pre> </dd> 
<dt><b>Trimming whitespace around </b><b>&quot;qw&quot;</b><b> quotes</b></dt> 
<dd><b>-tqw</b> or <b>--trim-qw</b> provide the default behavior of trimming spaces around multiline &quot;qw&quot; quotes and indenting them appropriately. <p><b>-ntqw</b> or <b>--notrim-qw</b> cause leading and trailing whitespace around multiline &quot;qw&quot; quotes to be left unchanged. This option will not normally be necessary, but was added for testing purposes, because in some versions of perl, trimming &quot;qw&quot; quotes changes the syntax tree.</p> </dd> 
<dt><b>-sbq=n</b> or <b>--space-backslash-quote=n</b></dt> 
<dd>lines like  <pre>       $str1=\&quot;string1&quot;;
       $str2=\'string2';
    </pre> <p>can confuse syntax highlighters unless a space is included between the backslash and the single or double quotation mark.</p> <p>this can be controlled with the value of <b>n</b> as follows:</p>  <pre>    -sbq=0 means no space between the backslash and quote
    -sbq=1 means follow the example of the source code
    -sbq=2 means always put a space between the backslash and quote
    </pre> <p>The default is <b>-sbq=1</b>, meaning that a space will be used if there is one in the source code.</p> </dd> 
<dt><b>Trimming trailing whitespace from lines of POD</b></dt> 
<dd><b>-trp</b> or <b>--trim-pod</b> will remove trailing whitespace from lines of POD. The default is not to do this.</dd>
</dl> <h3>Comment Controls</h3>
<p>Perltidy has a number of ways to control the appearance of both block comments and side comments. The term <b>block comment</b> here refers to a full-line comment, whereas <b>side comment</b> will refer to a comment which appears on a line to the right of some code.</p>
<p>Perltidy does not do any word wrapping of commented text to match a selected maximum line length. This is because there is no way to determine if this is appropriate for the given content. However, an interactive program named <b>perlcomment.pl</b> is available in the <b>examples</b> folder of the perltidy distribution which can assist in doing this.</p>
<dl> 
<dt><b>-ibc</b>, <b>--indent-block-comments</b></dt> 
<dd>Block comments normally look best when they are indented to the same level as the code which follows them. This is the default behavior, but you may use <b>-nibc</b> to keep block comments left-justified. Here is an example:  <pre>             # this comment is indented      (-ibc, default)
             if ($task) { yyy(); }
    </pre> <p>The alternative is <b>-nibc</b>:</p>  <pre> # this comment is not indented              (-nibc)
             if ($task) { yyy(); }
    </pre> <p>See also the next item, <b>-isbc</b>, as well as <b>-sbc</b>, for other ways to have some indented and some outdented block comments.</p> </dd> 
<dt><b>-isbc</b>, <b>--indent-spaced-block-comments</b></dt> 
<dd>If there is no leading space on the line, then the comment will not be indented, and otherwise it may be. <p>If both <b>-ibc</b> and <b>-isbc</b> are set, then <b>-isbc</b> takes priority.</p> </dd> 
<dt><b>-olc</b>, <b>--outdent-long-comments</b></dt> 
<dd>When <b>-olc</b> is set, lines which are full-line (block) comments longer than the value <b>maximum-line-length</b> will have their indentation removed. This is the default; use <b>-nolc</b> to prevent outdenting.</dd> 
<dt><b>-msc=n</b>, <b>--minimum-space-to-comment=n</b></dt> 
<dd>Side comments look best when lined up several spaces to the right of code. Perltidy will try to keep comments at least n spaces to the right. The default is n=4 spaces.</dd> 
<dt><b>-fpsc=n</b>, <b>--fixed-position-side-comment=n</b></dt> 
<dd>This parameter tells perltidy to line up side comments in column number <b>n</b> whenever possible. The default, n=0, will not do this.</dd> 
<dt><b>-iscl</b>, <b>--ignore-side-comment-lengths</b></dt> 
<dd>This parameter causes perltidy to ignore the length of side comments when setting line breaks. The default, <b>-niscl</b>, is to include the length of side comments when breaking lines to stay within the length prescribed by the <b>-l=n</b> maximum line length parameter. For example, the following long single line would remain intact with -l=80 and -iscl:  <pre>     perltidy -l=80 -iscl
        $vmsfile =~ s/;[\d\-]*$//; # Clip off version number; we can use a newer version
    </pre> <p>whereas without the -iscl flag the line will be broken:</p>  <pre>     perltidy -l=80
        $vmsfile =~ s/;[\d\-]*$//
          ;    # Clip off version number; we can use a newer version
    </pre> </dd> 
<dt><b>-ipc</b>, <b>--ignore-perlcritic-comments</b></dt> 
<dd>Perltidy, by default, will look for side comments beginning with <b>## no critic</b> and ignore their lengths when making line break decisions, even if the user has not set <b>-iscl</b>. The reason is that an unwanted line break can make these special comments ineffective in controlling <b>perlcritic</b>. <p>Setting <b>--ignore-perlcritic-comments</b> tells perltidy not to look for these <b>## no critic</b> comments.</p> </dd> 
<dt><b>-hsc</b>, <b>--hanging-side-comments</b></dt> 
<dd>By default, perltidy tries to identify and align &quot;hanging side comments&quot;, which are something like this:  <pre>        my $IGNORE = 0;    # This is a side comment
                           # This is a hanging side comment
                           # And so is this
    </pre> <p>A comment is considered to be a hanging side comment if (1) it immediately follows a line with a side comment, or another hanging side comment, and (2) there is some leading whitespace on the line. To deactivate this feature, use <b>-nhsc</b> or <b>--nohanging-side-comments</b>. If block comments are preceded by a blank line, or have no leading whitespace, they will not be mistaken as hanging side comments.</p> </dd> 
<dt><b>Closing Side Comments</b></dt> 
<dd>A closing side comment is a special comment which perltidy can automatically create and place after the closing brace of a code block. They can be useful for code maintenance and debugging. The command <b>-csc</b> (or <b>--closing-side-comments</b>) adds or updates closing side comments. For example, here is a small code snippet  <pre>        sub message {
            if ( !defined( $_[0] ) ) {
                print(&quot;Hello, World\n&quot;);
            }
            else {
                print( $_[0], &quot;\n&quot; );
            }
        }
    </pre> <p>And here is the result of processing with &quot;perltidy -csc&quot;:</p>  <pre>        sub message {
            if ( !defined( $_[0] ) ) {
                print(&quot;Hello, World\n&quot;);
            }
            else {
                print( $_[0], &quot;\n&quot; );
            }
        } ## end sub message
    </pre> <p>A closing side comment was added for &quot;sub message&quot; in this case, but not for the &quot;if&quot; and &quot;else&quot; blocks, because they were below the 6 line cutoff limit for adding closing side comments. This limit may be changed with the <b>-csci</b> command, described below.</p> <p>The command <b>-dcsc</b> (or <b>--delete-closing-side-comments</b>) reverses this process and removes these comments.</p> <p>Several commands are available to modify the behavior of these two basic commands, <b>-csc</b> and <b>-dcsc</b>:</p> </dd>
</dl> <dl> 
<dt><b>-csci=n</b>, or <b>--closing-side-comment-interval=n</b></dt> 
<dd>where &quot;n&quot; is the minimum number of lines that a block must have in order for a closing side comment to be added. The default value is &quot;n=6&quot;. To illustrate:  <pre>        # perltidy -csci=2 -csc
        sub message {
            if ( !defined( $_[0] ) ) {
                print(&quot;Hello, World\n&quot;);
            } ## end if ( !defined( $_[0] ))
            else {
                print( $_[0], &quot;\n&quot; );
            } ## end else [ if ( !defined( $_[0] ))
        } ## end sub message
    </pre> <p>Now the &quot;if&quot; and &quot;else&quot; blocks are commented. However, now this has become very cluttered.</p> </dd> 
<dt><b>-cscp=string</b>, or <b>--closing-side-comment-prefix=string</b></dt> 
<dd>where string is the prefix used before the name of the block type. The default prefix, shown above, is &quot;## end&quot;. This string will be added to closing side comments, and it will also be used to recognize them in order to update, delete, and format them. Any comment identified as a closing side comment will be placed just a single space to the right of its closing brace.</dd> 
<dt><b>-cscl=string</b>, or <b>--closing-side-comment-list</b></dt> 
<dd>where &quot;string&quot; is a list of block types to be tagged with closing side comments. By default, all code block types preceded by a keyword or label (such as &quot;if&quot;, &quot;sub&quot;, and so on) will be tagged. The <b>-cscl</b> command changes the default list to be any selected block types; see &quot;Specifying Block Types&quot;. For example, the following command requests that only &quot;sub&quot;'s, labels, &quot;BEGIN&quot;, and &quot;END&quot; blocks be affected by operations which add (<b>-csc</b>) or delete (<b>-dcsc</b>) closing side comments:  <pre>   --closing-side-comment-list='sub : BEGIN END'
    </pre> </dd> 
<dt><b>-cscxl=string</b>, or <b>--closing-side-comment-exclusion-list</b></dt> 
<dd>where &quot;string&quot; is a list of block types which should NOT be tagged with closing side comments. If a block type appears in both <b>-cscl</b> and <b>-cscxl</b>, then <b>-cscxl</b> has priority and the block will not be tagged. <p>For example, the following command requests that anonymous subs should not be affected by any <b>-csc</b> or <b>-dcsc</b> operation:</p>  <pre>   --closing-side-comment-exclusion-list='asub'
    </pre> <p>By default, no block types are excluded.</p> </dd> 
<dt><b>-csct=n</b>, or <b>--closing-side-comment-maximum-text=n</b></dt> 
<dd>The text appended to certain block types, such as an &quot;if&quot; block, is whatever lies between the keyword introducing the block, such as &quot;if&quot;, and the opening brace. Since this might be too much text for a side comment, there needs to be a limit, and that is the purpose of this parameter. The default value is &quot;n=20&quot;, meaning that no additional tokens will be appended to this text after its length reaches 20 characters. Omitted text is indicated with &quot;...&quot;. (Tokens, including sub names, are never truncated, however, so actual lengths may exceed this). To illustrate, in the above example, the appended text of the first block is &quot; ( !defined( $_[0] )...&quot;. The existing limit of &quot;n=20&quot; caused this text to be truncated, as indicated by the &quot;...&quot;. See the next flag for additional control of the abbreviated text.</dd> 
<dt><b>-cscb</b>, or <b>--closing-side-comments-balanced</b></dt> 
<dd>As discussed in the previous item, when the closing-side-comment-maximum-text limit is exceeded the comment text must be truncated. Older versions of perltidy terminated with three dots, and this can still be achieved with -ncscb:  <pre>  perltidy -csc -ncscb
  } ## end foreach my $foo (sort { $b cmp $a ...
    </pre> <p>However this causes a problem with editors which cannot recognize comments or are not configured to do so because they cannot &quot;bounce&quot; around in the text correctly. The <b>-cscb</b> flag has been added to help them by appending appropriate balancing structure:</p>  <pre>  perltidy -csc -cscb
  } ## end foreach my $foo (sort { $b cmp $a ... })
    </pre> <p>The default is <b>-cscb</b>.</p> </dd> 
<dt><b>-csce=n</b>, or <b>--closing-side-comment-else-flag=n</b></dt> 
<dd>The default, <b>n=0</b>, places the text of the opening &quot;if&quot; statement after any terminal &quot;else&quot;. <p>If <b>n=2</b> is used, then each &quot;elsif&quot; is also given the text of the opening &quot;if&quot; statement. Also, an &quot;else&quot; will include the text of a preceding &quot;elsif&quot; statement. Note that this may result some long closing side comments.</p> <p>If <b>n=1</b> is used, the results will be the same as <b>n=2</b> whenever the resulting line length is less than the maximum allowed.</p> </dd> 
<dt><b>-cscb</b>, or <b>--closing-side-comments-balanced</b></dt> 
<dd>When using closing-side-comments, and the closing-side-comment-maximum-text limit is exceeded, then the comment text must be abbreviated. It is terminated with three dots if the <b>-cscb</b> flag is negated:  <pre>  perltidy -csc -ncscb
  } ## end foreach my $foo (sort { $b cmp $a ...
    </pre> <p>This causes a problem with older editors which do not recognize comments because they cannot &quot;bounce&quot; around in the text correctly. The <b>-cscb</b> flag tries to help them by appending appropriate terminal balancing structures:</p>  <pre>  perltidy -csc -cscb
  } ## end foreach my $foo (sort { $b cmp $a ... })
    </pre> <p>The default is <b>-cscb</b>.</p> </dd> 
<dt><b>-cscw</b>, or <b>--closing-side-comment-warnings</b></dt> 
<dd>This parameter is intended to help make the initial transition to the use of closing side comments. It causes two things to happen if a closing side comment replaces an existing, different closing side comment: first, an error message will be issued, and second, the original side comment will be placed alone on a new specially marked comment line for later attention. <p>The intent is to avoid clobbering existing hand-written side comments which happen to match the pattern of closing side comments. This flag should only be needed on the first run with <b>-csc</b>.</p> </dd>
</dl> <p><b>Important Notes on Closing Side Comments:</b></p>
<ul> <li>Closing side comments are only placed on lines terminated with a closing brace. Certain closing styles, such as the use of cuddled elses (<b>-ce</b>), preclude the generation of some closing side comments.</li> <li>Please note that adding or deleting of closing side comments takes place only through the commands <b>-csc</b> or <b>-dcsc</b>. The other commands, if used, merely modify the behavior of these two commands.</li> <li>It is recommended that the <b>-cscw</b> flag be used along with <b>-csc</b> on the first use of perltidy on a given file. This will prevent loss of any existing side comment data which happens to have the csc prefix.</li> <li>Once you use <b>-csc</b>, you should continue to use it so that any closing side comments remain correct as code changes. Otherwise, these comments will become incorrect as the code is updated.</li> <li>If you edit the closing side comments generated by perltidy, you must also change the prefix to be different from the closing side comment prefix. Otherwise, your edits will be lost when you rerun perltidy with <b>-csc</b>. For example, you could simply change &quot;## end&quot; to be &quot;## End&quot;, since the test is case sensitive. You may also want to use the <b>-ssc</b> flag to keep these modified closing side comments spaced the same as actual closing side comments.</li> <li>Temporarily generating closing side comments is a useful technique for exploring and/or debugging a perl script, especially one written by someone else. You can always remove them with <b>-dcsc</b>.</li>
</ul> 
<dl> 
<dt><b>Static Block Comments</b></dt> 
<dd>Static block comments are block comments with a special leading pattern, &quot;##&quot; by default, which will be treated slightly differently from other block comments. They effectively behave as if they had glue along their left and top edges, because they stick to the left edge and previous line when there is no blank spaces in those places. This option is particularly useful for controlling how commented code is displayed.</dd>
</dl> <dl> 
<dt><b>-sbc</b>, <b>--static-block-comments</b></dt> 
<dd>When <b>-sbc</b> is used, a block comment with a special leading pattern, &quot;##&quot; by default, will be treated specially. <p>Comments so identified are treated as follows:</p> </dd>
</dl> <ul> <li>If there is no leading space on the line, then the comment will not be indented, and otherwise it may be,</li> <li>no new blank line will be inserted before such a comment, and</li> <li>such a comment will never become a hanging side comment.</li>
</ul> <p>For example, assuming @month_of_year is left-adjusted:</p>

<pre>    @month_of_year = (    # -sbc (default)
        'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct',
    ##  'Dec', 'Nov'
        'Nov', 'Dec');
</pre>
<p>Without this convention, the above code would become</p>

<pre>    @month_of_year = (   # -nsbc
        'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct',
        ##  'Dec', 'Nov'
        'Nov', 'Dec'
    );
</pre>
<p>which is not as clear. The default is to use <b>-sbc</b>. This may be deactivated with <b>-nsbc</b>.</p> <dl> 
<dt><b>-sbcp=string</b>, <b>--static-block-comment-prefix=string</b></dt> 
<dd>This parameter defines the prefix used to identify static block comments when the <b>-sbc</b> parameter is set. The default prefix is &quot;##&quot;, corresponding to &quot;-sbcp=##&quot;. The prefix is actually part of a perl pattern used to match lines and it must either begin with &quot;#&quot; or &quot;^#&quot;. In the first case a prefix ^\s* will be added to match any leading whitespace, while in the second case the pattern will match only comments with no leading whitespace. For example, to identify all comments as static block comments, one would use &quot;-sbcp=#&quot;. To identify all left-adjusted comments as static block comments, use &quot;-sbcp='^#'&quot;. <p>Please note that <b>-sbcp</b> merely defines the pattern used to identify static block comments; it will not be used unless the switch <b>-sbc</b> is set. Also, please be aware that since this string is used in a perl regular expression which identifies these comments, it must enable a valid regular expression to be formed.</p> <p>A pattern which can be useful is:</p>  <pre>    -sbcp=^#{2,}[^\s#]
    </pre> <p>This pattern requires a static block comment to have at least one character which is neither a # nor a space. It allows a line containing only '#' characters to be rejected as a static block comment. Such lines are often used at the start and end of header information in subroutines and should not be separated from the intervening comments, which typically begin with just a single '#'.</p> </dd> 
<dt><b>-osbc</b>, <b>--outdent-static-block-comments</b></dt> 
<dd>The command <b>-osbc</b> will cause static block comments to be outdented by the number of <b>--continuation-spaces=n</b>, if possible.</dd>
</dl> 
<dl> 
<dt><b>Static Side Comments</b></dt> 
<dd>Static side comments are side comments with a special leading pattern. This option can be useful for controlling how commented code is displayed when it is a side comment.</dd>
</dl> <dl> 
<dt><b>-ssc</b>, <b>--static-side-comments</b></dt> 
<dd>When <b>-ssc</b> is used, a side comment with a static leading pattern, which is &quot;##&quot; by default, will be spaced only a single space from previous character, and it will not be vertically aligned with other side comments. <p>The default is <b>-nssc</b>.</p> </dd> 
<dt><b>-sscp=string</b>, <b>--static-side-comment-prefix=string</b></dt> 
<dd>This parameter defines the prefix used to identify static side comments when the <b>-ssc</b> parameter is set. The default prefix is &quot;##&quot;, corresponding to &quot;-sscp=##&quot;. <p>Please note that <b>-sscp</b> merely defines the pattern used to identify static side comments; it will not be used unless the switch <b>-ssc</b> is set. Also, note that this string is used in a perl regular expression which identifies these comments, so it must enable a valid regular expression to be formed.</p> </dd>
</dl>  <h3>Skipping Selected Sections of Code</h3>
<p>Selected lines of code may be passed verbatim to the output without any formatting by marking the starting and ending lines with special comments. There are two options for doing this. The first option is called <b>--format-skipping</b> or <b>-fs</b>, and the second option is called <b>--code-skipping</b> or <b>-cs</b>.</p>
<p>In both cases the lines of code will be output without any changes. The difference is that in <b>--format-skipping</b> perltidy will still parse the marked lines of code and check for errors, whereas in <b>--code-skipping</b> perltidy will simply pass the lines to the output without any checking.</p>
<p>Both of these features are enabled by default and are invoked with special comment markers. <b>--format-skipping</b> uses starting and ending markers '#&lt;&lt;&lt;' and '#&gt;&gt;&gt;', like this:</p>

<pre> #&lt;&lt;&lt;  format skipping: do not let perltidy change my nice formatting
    my @list = (1,
                1, 1,
                1, 2, 1,
                1, 3, 3, 1,
                1, 4, 6, 4, 1,);
 #&gt;&gt;&gt;
</pre>
<p><b>--code-skipping</b> uses starting and ending markers '#&lt;&lt;V' and '#&gt;&gt;V', like this:</p>

<pre> #&lt;&lt;V  code skipping: perltidy passes this verbatim, no error checking
    token ident_digit {
        [ [ &lt;?word&gt; | _ | &lt;?digit&gt; ] &lt;?ident_digit&gt;
        |   &lt;''&gt;
        ]
    };
 #&gt;&gt;V
</pre>
<p>(The last character V is like a &lt; or &gt; rotated 90 degrees). Additional text may appear on the special comment lines provided that it is separated from the marker by at least one space to highlight the sign, as in the above examples.</p>
<p>Any number of code-skipping or format-skipping sections may appear in a file. If an opening code-skipping or format-skipping comment is not followed by a corresponding closing comment, then skipping continues to the end of the file. If a closing code-skipping or format-skipping comment appears in a file but does not follow a corresponding opening comment, then it is treated as an ordinary comment without any special meaning.</p>
<p>It is recommended to use <b>--code-skipping</b> only if you need to hide a block of an extended syntax which would produce errors if parsed by perltidy, and use <b>--format-skipping</b> otherwise. This is because the <b>--format-skipping</b> option provides the benefits of error checking, and there are essentially no limitations on which lines to which it can be applied. The <b>--code-skipping</b> option, on the other hand, does not do error checking and its use is more restrictive because the code which remains, after skipping the marked lines, must be syntactically correct code with balanced containers.</p>
<p>These features should be used sparingly to avoid littering code with markers, but they can be helpful for working around occasional problems.</p>
<p>Note that it may be possible to avoid the use of <b>--format-skipping</b> for the specific case of a comma-separated list of values, as in the above example, by simply inserting a blank or comment somewhere between the opening and closing parens. See the section &quot;Controlling List Formatting&quot;.</p>
<p>The following sections describe the available controls for these options. They should not normally be needed.</p>
<dl> 
<dt><b>-fs</b>, <b>--format-skipping</b></dt> 
<dd>As explained above, this flag, which is enabled by default, causes any code between special beginning and ending comment markers to be passed to the output without formatting. The code between the comments is still checked for errors however. The default beginning marker is #&lt;&lt;&lt; and the default ending marker is #&gt;&gt;&gt;. <p>Format skipping begins when a format skipping beginning comment is seen and continues until a format-skipping ending comment is found.</p> <p>This feature can be disabled with <b>-nfs</b>. This should not normally be necessary.</p> </dd> 
<dt><b>-fsb=string</b>, <b>--format-skipping-begin=string</b></dt> 
<dd>This and the next parameter allow the special beginning and ending comments to be changed. However, it is recommended that they only be changed if there is a conflict between the default values and some other use. If they are used, it is recommended that they only be entered in a <b>.perltidyrc</b> file, rather than on a command line. This is because properly escaping these parameters on a command line can be difficult. <p>If changed comment markers do not appear to be working, use the <b>-log</b> flag and examine the <i>.LOG</i> file to see if and where they are being detected.</p> <p>The <b>-fsb=string</b> parameter may be used to change the beginning marker for format skipping. The default is equivalent to -fsb='#&lt;&lt;&lt;'. The string that you enter must begin with a # and should be in quotes as necessary to get past the command shell of your system. It is actually the leading text of a pattern that is constructed by appending a '\s', so you must also include backslashes for characters to be taken literally rather than as patterns.</p> <p>Some examples show how example strings become patterns:</p>  <pre> -fsb='#\{\{\{' becomes /^#\{\{\{\s/ which matches #{{{ but not #{{{{
 -fsb='#\*\*'   becomes /^#\*\*\s/   which matches #** but not #***
 -fsb='#\*{2,}' becomes /^#\*{2,}\s/ which matches #** and #*****
    </pre> </dd> 
<dt><b>-fse=string</b>, <b>--format-skipping-end=string</b></dt> 
<dd>The <b>-fse=string</b> is the corresponding parameter used to change the ending marker for format skipping. The default is equivalent to -fse='#&lt;&lt;&lt;'. <p>The beginning and ending strings may be the same, but it is preferable to make them different for clarity.</p> </dd> 
<dt><b>-cs</b>, <b>--code-skipping</b></dt> 
<dd>As explained above, this flag, which is enabled by default, causes any code between special beginning and ending comment markers to be directly passed to the output without any error checking or formatting. Essentially, perltidy treats it as if it were a block of arbitrary text. The default beginning marker is #&lt;&lt;V and the default ending marker is #&gt;&gt;V. <p>This feature can be disabled with <b>-ncs</b>. This should not normally be necessary.</p> </dd> 
<dt><b>-csb=string</b>, <b>--code-skipping-begin=string</b></dt> 
<dd>This may be used to change the beginning comment for a <b>--code-skipping</b> section, and its use is similar to the <b>-fsb=string</b>. The default is equivalent to -csb='#&lt;&lt;V'.</dd> 
<dt><b>-cse=string</b>, <b>--code-skipping-end=string</b></dt> 
<dd>This may be used to change the ending comment for a <b>--code-skipping</b> section, and its use is similar to the <b>-fse=string</b>. The default is equivalent to -cse='#&gt;&gt;V'.</dd>
</dl> <h3>Formatting a Limited Range of Lines</h3>
<p>A command <b>--line-range-tidy=n1:n2</b> is available to process just a selected range of lines of an input stream with perltidy. This command is mainly of interest for programming interactive code editors. When it is used, the entire input stream is read but just the selected range of lines of the input file are processed by the perltidy tokenizer and formatter, and then the stream is reassembled for output. The selected lines need to contain a complete statement or balanced container. Otherwise, a syntax error will occur and the code will not be tidied. There are a couple of limitations on the use of this command: (1) it may not be applied to multiple files, and (2) it only applies to code tidying and not, for example, html formatting.</p>
<dl> 
<dt><b>-lrt=n1:n2</b>, <b>--line-range-tidy=n1:n2</b></dt> 
<dd>The range of lines is specified by integers <b>n1</b> and <b>n2</b>, where <b>n1</b> is the first line number to be formatted (start counting with 1) and <b>n2</b> is the last line number to be formatted. If <b>n2</b> is not given, or exceeds the actual number of lines, then formatting continues to the end of the file. <p>Examples:</p>  <pre> --line-range-tidy=43:109      # tidy lines 43 through 109
 --line-range-tidy=' 43 : 109' # tidy lines 43 through 109
 --line-range-tidy=1:          # tidy all lines
 --line-range-tidy=0:90        # ERROR (n1 must be &gt;= 1)
    </pre> <p>The second example shows that spaces are okay if placed in quotes.</p> </dd>
</dl> <h3>Line Break Control</h3>
<p>The parameters in this and the next sections control breaks after non-blank lines of code. Blank lines are controlled separately by parameters in the section &quot;Blank Line Control&quot;.</p>
<dl> 
<dt><b>-dnl</b>, <b>--delete-old-newlines</b></dt> 
<dd>By default, perltidy first deletes all old line break locations, and then it looks for good break points to match the desired line length. Use <b>-ndnl</b> or <b>--nodelete-old-newlines</b> to force perltidy to retain all old line break points.</dd> 
<dt><b>-anl</b>, <b>--add-newlines</b></dt> 
<dd>By default, perltidy will add line breaks when necessary to create continuations of long lines and to improve the script appearance. Use <b>-nanl</b> or <b>--noadd-newlines</b> to prevent any new line breaks. <p>This flag does not prevent perltidy from eliminating existing line breaks; see <b>--freeze-newlines</b> to completely prevent changes to line break points.</p> </dd> 
<dt><b>-fnl</b>, <b>--freeze-newlines</b></dt> 
<dd>If you do not want any changes to the line breaks within lines of code in your script, set <b>-fnl</b>, and they will remain fixed, and the rest of the commands in this section and sections &quot;Controlling List Formatting&quot;, &quot;Retaining or Ignoring Existing Line Breaks&quot;. You may want to use <b>--nooutdent-long-lines</b> with this. <p>Note: If you also want to keep your blank lines exactly as they are, you can use the <b>--freeze-blank-lines</b> flag which is described in the section &quot;Blank Line Control&quot;.</p> </dd>
</dl> <h3>Controlling Breaks at Braces, Parens, and Square Brackets</h3>
<dl> 
<dt><b>-ce</b>, <b>--cuddled-else</b></dt> 
<dd>Enable the &quot;cuddled else&quot; style, in which &quot;else&quot; and &quot;elsif&quot; are follow immediately after the curly brace closing the previous block. The default is not to use cuddled elses, and is indicated with the flag <b>-nce</b> or <b>--nocuddled-else</b>. Here is a comparison of the alternatives:  <pre>  # -ce
  if ($task) {
      yyy();
  } else {
      zzz();
  }
  # -nce (default)
  if ($task) {
      yyy();
  }
  else {
      zzz();
  }
    </pre> <p>In this example the keyword <b>else</b> is placed on the same line which begins with the preceding closing block brace and is followed by its own opening block brace on the same line. Other keywords and function names which are formatted with this &quot;cuddled&quot; style are <b>elsif</b>, <b>continue</b>, <b>catch</b>, <b>finally</b>.</p> <p>Other block types can be formatted by specifying their names on a separate parameter <b>--cuddled-block-list</b>, described in a later section.</p> <p>Cuddling between a pair of code blocks requires that the closing brace of the first block start a new line. If this block is entirely on one line in the input file, it is necessary to decide if it should be broken to allow cuddling. This decision is controlled by the flag <b>--cuddled-break-options=n</b> (<b>-cbo=n</b>) discussed below. The default and recommended value of <b>-cbo=1</b> bases this decision on the first block in the chain. If it spans multiple lines then cuddling is made and continues along the chain, regardless of the sizes of subsequent blocks. Otherwise, short lines remain intact.</p> <p>So for example, the <b>--cuddled-else</b> flag would not have any effect if the above snippet is rewritten as</p>  <pre>  if ($task) { yyy() }
  else {    zzz() }
    </pre> <p>If the first block spans multiple lines, then cuddling can be done and will continue for the subsequent blocks in the chain, as illustrated in the previous snippet.</p> <p>If there are blank lines between cuddled blocks they will be eliminated. If there are comments after the closing brace where cuddling would occur then cuddling will be prevented. If this occurs, cuddling will restart later in the chain if possible.</p> </dd> 
<dt><b>-cb</b>, <b>--cuddled-blocks</b></dt> 
<dd>This flag is equivalent to <b>--cuddled-else</b> (<b>-ce</b>).</dd> 
<dt><b>-cbl</b>, <b>--cuddled-block-list</b></dt> 
<dd>The built-in default cuddled block types are <b>else, elsif, continue, catch, finally</b>. <p>Additional block types to which the <b>--cuddled-blocks</b> style applies can be defined by this parameter. This parameter is a character string, giving a list of block types separated by commas or spaces. For example, to cuddle code blocks of type sort, map and grep, in addition to the default types, the string could be set to</p>  <pre>  -cbl=&quot;sort map grep&quot;
    </pre> <p>or equivalently</p>  <pre>  -cbl=sort,map,grep
    </pre> <p>Note however that these particular block types are typically short so there might not be much opportunity for the cuddled format style.</p> <p>Using commas avoids the need to protect spaces with quotes.</p> <p>As a diagnostic check, the flag <b>--dump-cuddled-block-list</b> or <b>-dcbl</b> can be used to view the hash of values that are generated by this flag.</p> <p>Finally, note that the <b>--cuddled-block-list</b> parameter by itself merely specifies which blocks are formatted with the cuddled format. It has no effect unless this formatting style is activated with <b>--cuddled-else</b>.</p> </dd> 
<dt><b>-cblx</b>, <b>--cuddled-block-list-exclusive</b></dt> 
<dd>When cuddled else formatting is selected with <b>--cuddled-else</b>, setting this flag causes perltidy to ignore its built-in defaults and rely exclusively on the block types specified on the <b>--cuddled-block-list</b> flag described in the previous section. For example, to avoid using cuddled <b>catch</b> and <b>finally</b>, which are among the defaults, the following set of parameters could be used:  <pre>  perltidy -ce -cbl='else elsif continue' -cblx
    </pre> </dd> 
<dt><b>-cbo=n</b>, <b>--cuddled-break-option=n</b></dt> 
<dd>Cuddled formatting is only possible between a pair of code blocks if the closing brace of the first block starts a new line. If a block is encountered which is entirely on a single line, and cuddled formatting is selected, it is necessary to make a decision as to whether or not to &quot;break&quot; the block, meaning to cause it to span multiple lines. This parameter controls that decision. The options are:  <pre>   cbo=0  Never force a short block to break.
   cbo=1  If the first of a pair of blocks is broken in the input
          file, then break the second [DEFAULT].
   cbo=2  Break open all blocks for maximal cuddled formatting.
    </pre> <p>The default and recommended value is <b>cbo=1</b>. With this value, if the starting block of a chain spans multiple lines, then a cascade of breaks will occur for remaining blocks causing the entire chain to be cuddled.</p> <p>The option <b>cbo=0</b> can produce erratic cuddling if there are numerous one-line blocks.</p> <p>The option <b>cbo=2</b> produces maximal cuddling but will not allow any short blocks.</p> </dd> 
<dt><b>-bl</b>, <b>--opening-brace-on-new-line</b>, or <b>--brace-left</b></dt> 
<dd>Use the flag <b>-bl</b> to place an opening block brace on a new line:  <pre>  if ( $input_file eq '-' )
  {
      ...
  }
    </pre> <p>By default it applies to all structural blocks except <b>sort map grep eval</b> and anonymous subs.</p> <p>The default is <b>-nbl</b> which places an opening brace on the same line as the keyword introducing it if possible. For example,</p>  <pre>  # default
  if ( $input_file eq '-' ) {
     ...
  }
    </pre> <p>When <b>-bl</b> is set, the blocks to which this applies can be controlled with the parameters <b>--brace-left-list</b> and <b>--brace-left-exclusion-list</b> described in the next sections.</p> </dd> 
<dt><b>-bll=s</b>, <b>--brace-left-list=s</b></dt> 
<dd>Use this parameter to change the types of block braces for which the <b>-bl</b> flag applies; see &quot;Specifying Block Types&quot;. For example, <b>-bll='if elsif else sub'</b> would apply it to only &quot;if/elsif/else&quot; and named sub blocks. The default is all blocks, <b>-bll='*'</b>.</dd> 
<dt><b>-blxl=s</b>, <b>--brace-left-exclusion-list=s</b></dt> 
<dd>Use this parameter to exclude types of block braces for which the <b>-bl</b> flag applies; see &quot;Specifying Block Types&quot;. For example, the default settings <b>-bll='*'</b> and <b>-blxl='sort map grep eval asub'</b> mean all blocks except <b>sort map grep eval</b> and anonymous sub blocks. <p>Note that the lists <b>-bll=s</b> and <b>-blxl=s</b> control the behavior of the <b>-bl</b> flag but have no effect unless the <b>-bl</b> flag is set. These two lists provide complete control for this flag, but two shortcut flags are available and described in the next sections.</p> </dd> 
<dt><b>-sbl</b>, <b>--opening-sub-brace-on-new-line</b></dt> 
<dd>The flag <b>-sbl</b> provides a shortcut way to turn on <b>-bl</b> just for named subs. The same effect can be achieved by turning on <b>-bl</b> with the block list set as <b>-bll='sub'</b>. To avoid conflicts, it is recommended to either use the more general list method described above to control <b>-bl</b>, or this shortcut method, but not both. <p>For example,</p>  <pre> perltidy -sbl
    </pre> <p>produces this result:</p>  <pre> sub message
 {
    if (!defined($_[0])) {
        print(&quot;Hello, World\n&quot;);
    }
    else {
        print($_[0], &quot;\n&quot;);
    }
 }
    </pre> <p>This negative version of this flag, <b>-nsbl</b>, turns off <b>-bl</b> for named subs. The same effect can be achieved with the exclusion list method, <b>-blxl=sub</b>.</p> </dd> 
<dt><b>-asbl</b>, <b>--opening-anonymous-sub-brace-on-new-line</b></dt> 
<dd>The flag <b>-asbl</b> is like the <b>-sbl</b> flag except that it applies to anonymous sub's instead of named subs. The same effect can be achieved by turning on <b>-bl</b> with the block list set to include <b>-bll='asub'</b>. <p>For example</p>  <pre> perltidy -asbl
    </pre> <p>produces this result:</p>  <pre> $a = sub
 {
     if ( !defined( $_[0] ) ) {
         print(&quot;Hello, World\n&quot;);
     }
     else {
         print( $_[0], &quot;\n&quot; );
     }
 };
    </pre> <p>This negative version of this flag, <b>-nasbl</b>, turns off <b>-bl</b> for anonymous subs.</p> </dd> 
<dt><b>-bli</b>, <b>--brace-left-and-indent</b></dt> 
<dd>The flag <b>-bli</b> is similar to the <b>-bl</b> flag but in addition it causes one unit of continuation indentation ( see <b>--continuation-indentation</b> ) to be placed before an opening and closing block braces. <p>For example</p>  <pre>        # perltidy -bli
        if ( $input_file eq '-' )
          {
            important_function();
          }
    </pre> <p>By default, this extra indentation occurs for block types: <b>if</b>, <b>elsif</b>, <b>else</b>, <b>unless</b>, <b>while</b>, <b>for</b>, <b>foreach</b>, <b>do</b>, and also <b>named subs</b> and blocks preceded by a <b>label</b>. The next item shows how to change this.</p> <p><b>Note</b>: The <b>-bli</b> flag is similar to the <b>-bl</b> flag, with the difference being that braces get indented. But these two flags are implemented independently, and have different default settings for historical reasons. If desired, a mixture of effects can be achieved if desired by turning them both on with different <b>-list</b> settings. In the event that both settings are selected for a certain block type, the <b>-bli</b> style has priority.</p> </dd> 
<dt><b>-blil=s</b>, <b>--brace-left-and-indent-list=s</b></dt> 
<dd>Use this parameter to change the types of block braces for which the <b>-bli</b> flag applies; see &quot;Specifying Block Types&quot;. <p>The default is <b>-blil='if else elsif unless while for foreach do : sub'</b>.</p> </dd> 
<dt><b>-blixl=s</b>, <b>--brace-left-and-indent-exclusion-list=s</b></dt> 
<dd>Use this parameter to exclude types of block braces for which the <b>-bli</b> flag applies; see &quot;Specifying Block Types&quot;. <p>This might be useful in conjunction with selecting all blocks <b>-blil='*'</b>. The default setting is <b>-blixl=' '</b>, which does not exclude any blocks.</p> <p>Note that the two parameters <b>-blil</b> and <b>-blixl</b> control the behavior of the <b>-bli</b> flag but have no effect unless the <b>-bli</b> flag is set.</p> </dd> 
<dt><b>-bar</b>, <b>--opening-brace-always-on-right</b></dt> 
<dd>The default style, <b>-nbl</b> places the opening code block brace on a new line if it does not fit on the same line as the opening keyword, like this:  <pre>        if ( $bigwasteofspace1 &amp;&amp; $bigwasteofspace2
          || $bigwasteofspace3 &amp;&amp; $bigwasteofspace4 )
        {
            big_waste_of_time();
        }
    </pre> <p>To force the opening brace to always be on the right, use the <b>-bar</b> flag. In this case, the above example becomes</p>  <pre>        if ( $bigwasteofspace1 &amp;&amp; $bigwasteofspace2
          || $bigwasteofspace3 &amp;&amp; $bigwasteofspace4 ) {
            big_waste_of_time();
        }
    </pre> <p>A conflict occurs if both <b>--opening-brace-on_new-line</b> (<b>-bl</b>) and <b>-bar</b> are specified.</p> </dd> 
<dt><b>-cpb</b>, <b>--cuddled-paren-brace</b></dt> 
<dd>A related parameter, <b>--cuddled-paren-brace</b>, causes perltidy to join two lines which otherwise would be  <pre>      )
    {
    </pre> <p>to be</p>  <pre>    ) {
    </pre> <p>For example:</p>  <pre>    # default
    foreach my $dir (
        '05_lexer', '07_token', '08_regression', '11_util',
        '13_data',  '15_transform'
      )
    {
        ...
    }
    # perltidy -cpb
    foreach my $dir (
        '05_lexer', '07_token', '08_regression', '11_util',
        '13_data',  '15_transform'
    ) {
        ...;
    }
    </pre> </dd> 
<dt><b>-otr</b>, <b>--opening-token-right</b> and related flags</dt> 
<dd>The <b>-otr</b> flag is a hint that perltidy should not place a break between a comma and an opening token. For example:  <pre>    # default formatting
    push @{ $self-&gt;{$module}{$key} },
      {
        accno       =&gt; $ref-&gt;{accno},
        description =&gt; $ref-&gt;{description}
      };
    # perltidy -otr
    push @{ $self-&gt;{$module}{$key} }, {
        accno       =&gt; $ref-&gt;{accno},
        description =&gt; $ref-&gt;{description}
      };
    </pre> <p>The flag <b>-otr</b> is actually an abbreviation for three other flags which can be used to control parens, hash braces, and square brackets separately if desired:</p>  <pre>  -opr  or --opening-paren-right
  -ohbr or --opening-hash-brace-right
  -osbr or --opening-square-bracket-right
    </pre> </dd> 
<dt><b>-bbhb=n</b>, <b>--break-before-hash-brace=n</b> and related flags</dt> 
<dd>When a list of items spans multiple lines, the default formatting is to place the opening brace (or other container token) at the end of the starting line, like this:  <pre>    $romanNumerals = {
        one   =&gt; 'I',
        two   =&gt; 'II',
        three =&gt; 'III',
        four  =&gt; 'IV',
    };
    </pre> <p>This flag can change the default behavior to cause a line break to be placed before the opening brace according to the value given to the integer <b>n</b>:</p>  <pre>  -bbhb=0 never break [default]
  -bbhb=1 stable: break if the input script had a break
  -bbhb=2 break if list is 'complex' (see note below)
  -bbhb=3 always break
    </pre> <p>For example,</p>  <pre>    # perltidy -bbhb=3
    $romanNumerals =
      {
        one   =&gt; 'I',
        two   =&gt; 'II',
        three =&gt; 'III',
        four  =&gt; 'IV',
      };
    </pre> <p>There are several points to note about this flag:</p> </dd>
</dl> <ul> <li>This parameter only applies if the opening brace is preceded by an '=' or '=&gt;'.</li> <li>This parameter only applies if the contents of the container looks like a list. The contents need to contain some commas or '=&gt;'s at the next interior level to be considered a list.</li> <li>For the <b>n=2</b> option, a list is considered 'complex' if it is part of a nested list structure which spans multiple lines in the input file.</li> <li>If multiple opening tokens have been 'welded' together with the <b>-wn</b> parameter, then this parameter has no effect.</li> <li>The indentation of the braces will normally be one level of continuation indentation by default. This can be changed with the parameter <b>-bbhbi=n</b> in the next section.</li> <li>Similar flags for controlling parens and square brackets are given in the subsequent section.</li>
</ul> 
<dl> 
<dt><b>-bbhbi=n</b>, <b>--break-before-hash-brace-and-indent=n</b></dt> 
<dd>This flag is a companion to <b>-bbhb=n</b> for controlling the indentation of an opening hash brace which is placed on a new line by that parameter. The indentation is as follows:  <pre>  -bbhbi=0 one continuation level [default]
  -bbhbi=1 outdent by one continuation level
  -bbhbi=2 indent one full indentation level
    </pre> <p>For example:</p>  <pre>    # perltidy -bbhb=3 -bbhbi=1
    $romanNumerals =
    {
        one   =&gt; 'I',
        two   =&gt; 'II',
        three =&gt; 'III',
        four  =&gt; 'IV',
    };
    # perltidy -bbhb=3 -bbhbi=2
    $romanNumerals =
        {
        one   =&gt; 'I',
        two   =&gt; 'II',
        three =&gt; 'III',
        four  =&gt; 'IV',
        };
    </pre> <p>Note that this parameter has no effect unless <b>-bbhb=n</b> is also set.</p> </dd> 
<dt><b>-bbsb=n</b>, <b>--break-before-square-bracket=n</b></dt> 
<dd>This flag is similar to the flag described above, except it applies to lists contained within square brackets.  <pre>  -bbsb=0 never break [default]
  -bbsb=1 stable: break if the input script had a break
  -bbsb=2 break if list is 'complex' (part of nested list structure)
  -bbsb=3 always break
    </pre> </dd> 
<dt><b>-bbsbi=n</b>, <b>--break-before-square-bracket-and-indent=n</b></dt> 
<dd>This flag is a companion to <b>-bbsb=n</b> for controlling the indentation of an opening square bracket which is placed on a new line by that parameter. The indentation is as follows:  <pre>  -bbsbi=0 one continuation level [default]
  -bbsbi=1 outdent by one continuation level
  -bbsbi=2 indent one full indentation level
    </pre> </dd> 
<dt><b>-bbp=n</b>, <b>--break-before-paren=n</b></dt> 
<dd>This flag is similar to <b>-bbhb=n</b>, described above, except it applies to lists contained within parens.  <pre>  -bbp=0 never break [default]
  -bbp=1 stable: break if the input script had a break
  -bpb=2 break if list is 'complex' (part of nested list structure)
  -bbp=3 always break
    </pre> </dd> 
<dt><b>-bbpi=n</b>, <b>--break-before-paren-and-indent=n</b></dt> 
<dd>This flag is a companion to <b>-bbp=n</b> for controlling the indentation of an opening paren which is placed on a new line by that parameter. The indentation is as follows:  <pre>  -bbpi=0 one continuation level [default]
  -bbpi=1 outdent by one continuation level
  -bbpi=2 indent one full indentation level
    </pre> </dd> 
<dt><b>-bfvt=n</b>, <b>--brace-follower-vertical-tightness=n</b></dt> 
<dd>Some types of closing block braces, such as <b>eval</b>, may be followed by additional code. A line break may be inserted between such a closing brace and the following code depending on the parameter <b>n</b> and the length of the trailing code, as follows: <p>If the trailing code fits on a single line, then</p>  <pre>  -bfvt=0 Follow the input style regarding break/no-break
  -bfvt=1 Follow the input style regarding break/no-break [Default]
  -bfvt=2 Do not insert a line break
    </pre> <p>If the trailing code requires multiple lines, then</p>  <pre>  -bfvt=0 Insert a line break
  -bfvt=1 Insert a line break except for a cuddled block chain
  -bfvt=2 Do not insert a line break
    </pre> <p>The default is <b>-bfvt=1</b>. The most compact code is achieved with <b>-bfvt=2</b>.</p> <p>Example (non-cuddled, multiple lines ):</p>  <pre>    # -bfvt=0 or -bvft=1 [DEFAULT]
    eval {
        ( $line, $cond ) = $self-&gt;_normalize_if_elif($line);
        1;
    }
      or die sprintf &quot;Error at line %d\nLine %d: %s\n%s&quot;,
      ( $line_info-&gt;start_line_num() ) x 2, $line, $@;
    # -bfvt=2
    eval {
        ( $line, $cond ) = $self-&gt;_normalize_if_elif($line);
        1;
    } or die sprintf &quot;Error at line %d\nLine %d: %s\n%s&quot;,
      ( $line_info-&gt;start_line_num() ) x 2, $line, $@;
    </pre> <p>Example (cuddled, multiple lines):</p>  <pre>    # -bfvt=0
    eval {
        #STUFF;
        1;    # return true
    }
      or do {
        ##handle error
      };
    # -bfvt=1 [DEFAULT] or -bfvt=2
    eval {
        #STUFF;
        1;    # return true
    } or do {
        ##handle error
    };
    </pre> </dd>
</dl> <h3>Welding</h3>
<dl> 
<dt><b>-wn</b>, <b>--weld-nested-containers</b></dt> 
<dd>The <b>-wn</b> flag causes closely nested pairs of opening and closing container symbols (curly braces, brackets, or parens) to be &quot;welded&quot; together, meaning that they are treated as if combined into a single unit, with the indentation of the innermost code reduced to be as if there were just a single container symbol. <p>For example:</p>  <pre>        # default formatting
        do {
            {
                next if $x == $y;
            }
        } until $x++ &gt; $z;
        # perltidy -wn
        do { {
            next if $x == $y;
        } } until $x++ &gt; $z;
    </pre> <p>When this flag is set perltidy makes a preliminary pass through the file and identifies all nested pairs of containers. To qualify as a nested pair, the closing container symbols must be immediately adjacent and the opening symbols must either (1) be adjacent as in the above example, or (2) have an anonymous sub declaration following an outer opening container symbol which is not a code block brace, or (3) have an outer opening paren separated from the inner opening symbol by any single non-container symbol or something that looks like a function evaluation, as illustrated in the next examples. An additional option (4) which can be turned on with the flag <b>--weld-fat-comma</b> is when the opening container symbols are separated by a hash key and fat comma (=&gt;).</p> <p>Any container symbol may serve as both the inner container of one pair and as the outer container of an adjacent pair. Consequently, any number of adjacent opening or closing symbols may join together in weld. For example, here are three levels of wrapped function calls:</p>  <pre>        # default formatting
        my (@date_time) = Localtime(
            Date_to_Time(
                Add_Delta_DHMS(
                    $year, $month,  $day, $hour, $minute, $second,
                    '0',   $offset, '0',  '0'
                )
            )
        );
        # perltidy -wn
        my (@date_time) = Localtime( Date_to_Time( Add_Delta_DHMS(
            $year, $month,  $day, $hour, $minute, $second,
            '0',   $offset, '0',  '0'
        ) ) );
    </pre> <p>Notice how the indentation of the inner lines are reduced by two levels in this case. This example also shows the typical result of this formatting, namely it is a sandwich consisting of an initial opening layer, a central section of any complexity forming the &quot;meat&quot; of the sandwich, and a final closing layer. This predictable structure helps keep the compacted structure readable.</p> <p>The inner sandwich layer is required to be at least one line thick. If this cannot be achieved, welding does not occur. This constraint can cause formatting to take a couple of iterations to stabilize when it is first applied to a script. The <b>--converge</b> flag can be used to insure that the final format is achieved in a single run.</p> <p>Here is an example illustrating a welded container within a welded containers:</p>  <pre>    # default formatting
    $x-&gt;badd(
        bmul(
            $class-&gt;new(
                abs(
                    $sx * int( $xr-&gt;num() ) &amp; $sy * int( $yr-&gt;num() )
                )
            ),
            $m
        )
    );
    # perltidy -wn
    $x-&gt;badd( bmul(
        $class-&gt;new( abs(
            $sx * int( $xr-&gt;num() ) &amp; $sy * int( $yr-&gt;num() )
        ) ),
        $m
    ) );
    </pre> <p>The welded closing tokens are by default on a separate line but this can be modified with the <b>--vertical-tightness-closing=n</b> (<b>-vtc=n</b>) flag (described in the next section). For example, the same example adding <b>-vtc=2</b> is</p>  <pre>    # perltidy -wn -vtc=2
    $x-&gt;badd( bmul(
        $class-&gt;new( abs(
            $sx * int( $xr-&gt;num() ) &amp; $sy * int( $yr-&gt;num() ) ) ),
        $m ) );
    </pre> <p>This format option is quite general but there are some limitations.</p> <p>One limitation is that any line length limit still applies and can cause long welded sections to be broken into multiple lines.</p> <p>Also, the stacking of containers defined by this flag have priority over any other container stacking flags. This is because any welding is done first.</p> </dd> 
<dt><b>-wfc</b>, <b>--weld-fat-comma </b></dt> 
<dd>When the <b>-wfc</b> flag is set, along with <b>-wn</b> (<b>--weld-nested-containers</b>), perltidy is allowed to weld an opening paren to an inner opening container when they are separated by a hash key and fat comma (=&gt;). for example  <pre>    # perltidy -wn -wfc
    elf-&gt;call_method( method_name_foo =&gt; {
        some_arg1       =&gt; $foo,
        some_other_arg3 =&gt; $bar-&gt;{'baz'},
    } );
    </pre> <p>This option is off by default.</p> </dd> 
<dt><b>-wnxl=s</b>, <b>--weld-nested-exclusion-list</b></dt> 
<dd>The <b>-wnxl=s</b> flag provides some control over the types of containers which can be welded. The <b>-wn</b> flag by default is &quot;greedy&quot; in welding adjacent containers. If it welds more types of containers than desired, this flag provides a capability to reduce the amount of welding by specifying a list of things which should <b>not</b> be welded. <p>The logic in perltidy to apply this is straightforward. As each container token is being considered for joining a weld, any exclusion rules are consulted and used to reject the weld if necessary.</p> <p>This list is a string with space-separated items. Each item consists of up to three pieces of information: (1) an optional position, (2) an optional preceding type, and (3) a container type.</p> <p>The only required piece of information is a container type, which is one of '(', '[', '{' or 'q'. The first three of these are container tokens and the last represents a quoted list. For example the string</p>  <pre>  -wnxl='[ { q'
    </pre> <p>means do <b>NOT</b> include square-brackets, braces, or quotes in any welds. The only unspecified container is '(', so this string means that only welds involving parens will be made.</p> <p>To illustrate, following welded snippet consists of a chain of three welded containers with types '(' '[' and 'q':</p>  <pre>    # perltidy -wn
    skip_symbols( [ qw(
        Perl_dump_fds
        Perl_ErrorNo
        Perl_GetVars
        PL_sys_intern
    ) ] );
    </pre> <p>Even though the qw term uses parens as the quote delimiter, it has a special type 'q' here. If it appears in a weld it always appears at the end of the welded chain.</p> <p>Any of the container types '[', '{', and '(' may be prefixed with a position indicator which is either '^', to indicate the first token of a welded sequence, or '.', to indicate an interior token of a welded sequence. (Since a quoted string 'q' always ends a chain it does need a position indicator).</p> <p>For example, if we do not want a sequence of welded containers to start with a square bracket we could use</p>  <pre>  -wnxl='^['
    </pre> <p>In the above snippet, there is a square bracket but it does not start the chain, so the formatting would be unchanged if it were formatted with this restriction.</p> <p>A third optional item of information which can be given is an alphanumeric letter which is used to limit the selection further depending on the type of token immediately before the container. If given, it goes just before the container symbol. The possible letters are currently 'k', 'K', 'f', 'F', 'w', and 'W', with these meanings:</p>  <pre> 'k' matches if the previous nonblank token is a perl keyword
     (such as 'if', 'while'),
 'K' matches if 'k' does not: previous token is not a keyword
 'f' matches if previous token is a function (not a keyword)
 'F' matches if 'f' does not
 'w' matches if either 'k' or 'f' match
 'W' matches if 'w' does not
    </pre> <p>For example, compare</p>  <pre>        # perltidy -wn
        if ( defined( $_Cgi_Query{
            $Config{'methods'}{'auth'}{'remote'}{'cgi'}{'username'}
        } ) )
    </pre> <p>with</p>  <pre>        # perltidy -wn -wnxl='^K( {'
        if ( defined(
            $_Cgi_Query{ $Config{'methods'}{'auth'}{'remote'}{'cgi'}
                  {'username'} }
        ) )
    </pre> <p>The first case does maximum welding. In the second case the leading paren is retained by the rule (it would have been rejected if preceded by a non-keyword) but the curly brace is rejected by the rule.</p> <p>Here are some additional example strings and their meanings:</p>  <pre> '^('   - the weld must not start with a paren
 '.('   - second and later tokens may not be parens
 '.w('  - second and later tokens may not be a keyword or call parens
 '('    - no parens in a weld
 '^K('  - exclude a leading paren preceded by a non-keyword
 '.k('  - exclude a secondary paren preceded by a keyword
 '[ {'  - exclude all brackets and braces
 '[ ( ^K{' - exclude all except nested structures like do {{  ... }}
    </pre> </dd> 
<dt><b>Vertical tightness</b> of non-block curly braces, parentheses, and square brackets.</dt> 
<dd>These parameters control what shall be called vertical tightness. Here are the main points:</dd>
</dl> <ul> <li>Opening tokens (except for block braces) are controlled by <b>-vt=n</b>, or <b>--vertical-tightness=n</b>, where  <pre> -vt=0 always break a line after opening token (default).
 -vt=1 do not break unless this would produce more than one
         step in indentation in a line.
 -vt=2 never break a line after opening token
    </pre> </li> <li>You must also use the <b>-lp</b> (<b>--line-up-parentheses</b>) flag when you use the <b>-vt</b> flag; the reason is explained below.</li> <li>Closing tokens (except for block braces) are controlled by <b>-vtc=n</b>, or <b>--vertical-tightness-closing=n</b>, where  <pre> -vtc=0 always break a line before a closing token (default),
 -vtc=1 do not break before a closing token which is followed
        by a semicolon or another closing token, and is not in
        a list environment.
 -vtc=2 never break before a closing token.
 -vtc=3 Like -vtc=1 except always break before a closing token
        if the corresponding opening token follows an = or =&gt;.
    </pre> <p>The rules for <b>-vtc=1</b> and <b>-vtc=3</b> are designed to maintain a reasonable balance between tightness and readability in complex lists.</p> </li> <li>Different controls may be applied to different token types, and it is also possible to control block braces; see below.</li> <li>Finally, please note that these vertical tightness flags are merely hints to the formatter, and it cannot always follow them. Things which make it difficult or impossible include comments, blank lines, blocks of code within a list, and possibly the lack of the <b>--line-up-parentheses</b> parameter. Also, these flags may be ignored for very small lists (2 or 3 lines in length).</li>
</ul> <p>Here are some examples:</p>

<pre>    # perltidy -lp -vt=0 -vtc=0
    %romanNumerals = (
                       one   =&gt; 'I',
                       two   =&gt; 'II',
                       three =&gt; 'III',
                       four  =&gt; 'IV',
    );
    # perltidy -lp -vt=1 -vtc=0
    %romanNumerals = ( one   =&gt; 'I',
                       two   =&gt; 'II',
                       three =&gt; 'III',
                       four  =&gt; 'IV',
    );
    # perltidy -lp -vt=1 -vtc=1
    %romanNumerals = ( one   =&gt; 'I',
                       two   =&gt; 'II',
                       three =&gt; 'III',
                       four  =&gt; 'IV', );
    # perltidy -vtc=3
    my_function(
        one   =&gt; 'I',
        two   =&gt; 'II',
        three =&gt; 'III',
        four  =&gt; 'IV', );
    # perltidy -vtc=3
    %romanNumerals = (
        one   =&gt; 'I',
        two   =&gt; 'II',
        three =&gt; 'III',
        four  =&gt; 'IV',
    );
</pre>
<p>In the last example for <b>-vtc=3</b>, the opening paren is preceded by an equals so the closing paren is placed on a new line.</p>
<p>The difference between <b>-vt=1</b> and <b>-vt=2</b> is shown here:</p>

<pre>  # perltidy -lp -vt=1
  $init-&gt;add(
              mysprintf( &quot;(void)find_threadsv(%s);&quot;,
                         cstring( $threadsv_names[ $op-&gt;targ ] )
              )
  );
  # perltidy -lp -vt=2
  $init-&gt;add( mysprintf( &quot;(void)find_threadsv(%s);&quot;,
                         cstring( $threadsv_names[ $op-&gt;targ ] )
              )
  );
</pre>
<p>With <b>-vt=1</b>, the line ending in &quot;add(&quot; does not combine with the next line because the next line is not balanced. This can help with readability, but <b>-vt=2</b> can be used to ignore this rule.</p>
<p>The tightest, and least readable, code is produced with both &quot;-vt=2&quot; and &quot;-vtc=2&quot;:</p>

<pre>  # perltidy -lp -vt=2 -vtc=2
  $init-&gt;add( mysprintf( &quot;(void)find_threadsv(%s);&quot;,
                         cstring( $threadsv_names[ $op-&gt;targ ] ) ) );
</pre>
<p>Notice how the code in all of these examples collapses vertically as <b>-vt</b> increases, but the indentation remains unchanged. This is because perltidy implements the <b>-vt</b> parameter by first formatting as if <b>-vt=0</b>, and then simply overwriting one output line on top of the next, if possible, to achieve the desired vertical tightness. The <b>-lp</b> (<b>--line-up-parentheses</b>) indentation style has been designed to allow this vertical collapse to occur, which is why it is required for the <b>-vt</b> parameter.</p>
<p>The <b>-vt=n</b> and <b>-vtc=n</b> parameters apply to each type of container token. If desired, vertical tightness controls can be applied independently to each of the closing container token types.</p>
<p>The parameters for controlling parentheses are <b>-pvt=n</b> or <b>--paren-vertical-tightness=n</b>, and <b>-pvtc=n</b> or <b>--paren-vertical-tightness-closing=n</b>.</p>
<p>Likewise, the parameters for square brackets are <b>-sbvt=n</b> or <b>--square-bracket-vertical-tightness=n</b>, and <b>-sbvtc=n</b> or <b>--square-bracket-vertical-tightness-closing=n</b>.</p>
<p>Finally, the parameters for controlling non-code block braces are <b>-bvt=n</b> or <b>--brace-vertical-tightness=n</b>, and <b>-bvtc=n</b> or <b>--brace-vertical-tightness-closing=n</b>.</p>
<p>In fact, the parameter <b>-vt=n</b> is actually just an abbreviation for <b>-pvt=n -bvt=n sbvt=n</b>, and likewise <b>-vtc=n</b> is an abbreviation for <b>-pvtc=n -bvtc=n -sbvtc=n</b>.</p> <dl> 
<dt><b>-bbvt=n</b> or <b>--block-brace-vertical-tightness=n</b></dt> 
<dd>The <b>-bbvt=n</b> flag is just like the <b>-vt=n</b> flag but applies to opening code block braces.  <pre> -bbvt=0 break after opening block brace (default).
 -bbvt=1 do not break unless this would produce more than one
         step in indentation in a line.
 -bbvt=2 do not break after opening block brace.
    </pre> <p>It is necessary to also use either <b>-bl</b> or <b>-bli</b> for this to work, because, as with other vertical tightness controls, it is implemented by simply overwriting a line ending with an opening block brace with the subsequent line. For example:</p>  <pre>    # perltidy -bli -bbvt=0
    if ( open( FILE, &quot;&lt; $File&quot; ) )
      {
        while ( $File = &lt;FILE&gt; )
          {
            $In .= $File;
            $count++;
          }
        close(FILE);
      }
    # perltidy -bli -bbvt=1
    if ( open( FILE, &quot;&lt; $File&quot; ) )
      { while ( $File = &lt;FILE&gt; )
          { $In .= $File;
            $count++;
          }
        close(FILE);
      }
    </pre> <p>By default this applies to blocks associated with keywords <b>if</b>, <b>elsif</b>, <b>else</b>, <b>unless</b>, <b>for</b>, <b>foreach</b>, <b>sub</b>, <b>while</b>, <b>until</b>, and also with a preceding label. This can be changed with the parameter <b>-bbvtl=string</b>, or <b>--block-brace-vertical-tightness-list=string</b>, where <b>string</b> is a space-separated list of block types. For more information on the possible values of this string, see &quot;Specifying Block Types&quot;</p> <p>For example, if we want to just apply this style to &quot;if&quot;, &quot;elsif&quot;, and &quot;else&quot; blocks, we could use &quot;perltidy -bli -bbvt=1 -bbvtl='if elsif else'&quot;.</p> <p>There is no vertical tightness control for closing block braces; with one exception they will be placed on separate lines. The exception is that a cascade of closing block braces may be stacked on a single line. See <b>--stack-closing-block-brace</b>.</p> </dd> 
<dt><b>-sot</b>, <b>--stack-opening-tokens</b> and related flags</dt> 
<dd>The <b>-sot</b> flag tells perltidy to &quot;stack&quot; opening tokens when possible to avoid lines with isolated opening tokens. <p>For example:</p>  <pre>    # default
    $opt_c = Text::CSV_XS-&gt;new(
        {
            binary       =&gt; 1,
            sep_char     =&gt; $opt_c,
            always_quote =&gt; 1,
        }
    );
    # -sot
    $opt_c = Text::CSV_XS-&gt;new( {
            binary       =&gt; 1,
            sep_char     =&gt; $opt_c,
            always_quote =&gt; 1,
        }
    );
    </pre> <p>For detailed control of individual closing tokens the following controls can be used:</p>  <pre>  -sop  or --stack-opening-paren
  -sohb or --stack-opening-hash-brace
  -sosb or --stack-opening-square-bracket
  -sobb or --stack-opening-block-brace
    </pre> <p>The flag <b>-sot</b> is an abbreviation for <b>-sop -sohb -sosb</b>.</p> <p>The flag <b>-sobb</b> is an abbreviation for <b>-bbvt=2 -bbvtl='*'</b>. This will case a cascade of opening block braces to appear on a single line, although this an uncommon occurrence except in test scripts.</p> </dd> 
<dt><b>-sct</b>, <b>--stack-closing-tokens</b> and related flags</dt> 
<dd>The <b>-sct</b> flag tells perltidy to &quot;stack&quot; closing tokens when possible to avoid lines with isolated closing tokens. <p>For example:</p>  <pre>    # default
    $opt_c = Text::CSV_XS-&gt;new(
        {
            binary       =&gt; 1,
            sep_char     =&gt; $opt_c,
            always_quote =&gt; 1,
        }
    );
    # -sct
    $opt_c = Text::CSV_XS-&gt;new(
        {
            binary       =&gt; 1,
            sep_char     =&gt; $opt_c,
            always_quote =&gt; 1,
        } );
    </pre> <p>The <b>-sct</b> flag is somewhat similar to the <b>-vtc</b> (<b>--vertical-tightness-closing</b> flags, and in some cases it can give a similar result. The difference is that the <b>-vtc</b> flags try to avoid lines with leading opening tokens by &quot;hiding&quot; them at the end of a previous line, whereas the <b>-sct</b> flag merely tries to reduce the number of lines with isolated closing tokens by stacking them but does not try to hide them. For example:</p>  <pre>    # -vtc=2
    $opt_c = Text::CSV_XS-&gt;new(
        {
            binary       =&gt; 1,
            sep_char     =&gt; $opt_c,
            always_quote =&gt; 1, } );
    </pre> <p>For detailed control of the stacking of individual closing tokens the following controls can be used:</p>  <pre>  -scp  or --stack-closing-paren
  -schb or --stack-closing-hash-brace
  -scsb or --stack-closing-square-bracket
  -scbb or --stack-closing-block-brace
    </pre> <p>The flag <b>-sct</b> is an abbreviation for stacking the non-block closing tokens, <b>-scp -schb -scsb</b>.</p> <p>Stacking of closing block braces, <b>-scbb</b>, causes a cascade of isolated closing block braces to be combined into a single line as in the following example:</p>  <pre>    # -scbb:
    for $w1 (@w1) {
        for $w2 (@w2) {
            for $w3 (@w3) {
                for $w4 (@w4) {
                    push( @lines, &quot;$w1 $w2 $w3 $w4\n&quot; );
                } } } }
    </pre> <p>To simplify input even further for the case in which both opening and closing non-block containers are stacked, the flag <b>-sac</b> or <b>--stack-all-containers</b> is an abbreviation for <b>--stack-opening-tokens --stack-closing-tokens</b>.</p> <p>Please note that if both opening and closing tokens are to be stacked, then the newer flag <b>--weld-nested-containers</b> may be preferable because it insures that stacking is always done symmetrically. It also removes an extra level of unnecessary indentation within welded containers. It is able to do this because it works on formatting globally rather than locally, as the <b>--stack-opening-tokens</b> and <b>--stack-closing-tokens</b> flags do.</p> </dd>
</dl> <h3>Breaking Before or After Operators</h3>
<p>Four command line parameters provide some control over whether a line break should be before or after specific token types. Two parameters give detailed control:</p>
<p><b>-wba=s</b> or <b>--want-break-after=s</b>, and</p>
<p><b>-wbb=s</b> or <b>--want-break-before=s</b>.</p>
<p>These parameters are each followed by a quoted string, <b>s</b>, containing a list of token types (separated only by spaces). No more than one of each of these parameters should be specified, because repeating a command-line parameter always overwrites the previous one before perltidy ever sees it.</p>
<p>By default, perltidy breaks <b>after</b> these token types: <br/> % + - * / x != == &gt;= &lt;= =~ !~ &lt; &gt; | &amp; <br/> = **= += *= &amp;= &lt;&lt;= &amp;&amp;= -= /= |= &gt;&gt;= ||= //= .= %= ^= x=</p>
<p>And perltidy breaks <b>before</b> these token types by default: <br/> . &lt;&lt; &gt;&gt; -&gt; &amp;&amp; || //</p>
<p>To illustrate, to cause a break after a concatenation operator, '.', rather than before it, the command line would be</p>

<pre>  -wba=&quot;.&quot;
</pre>
<p>As another example, the following command would cause a break before math operators '+', '-', '/', and '*':</p>

<pre>  -wbb=&quot;+ - / *&quot;
</pre>
<p>These commands should work well for most of the token types that perltidy uses (use <b>--dump-token-types</b> for a list). Also try the <b>-D</b> flag on a short snippet of code and look at the .DEBUG file to see the tokenization. However, for a few token types there may be conflicts with hardwired logic which cause unexpected results. One example is curly braces, which should be controlled with the parameter <b>--opening-brace-on-new-line</b> provided for that purpose.</p>
<p><b>WARNING</b> Be sure to put these tokens in quotes to avoid having them misinterpreted by your command shell.</p>
<p>Two additional parameters are available which, though they provide no further capability, can simplify input are:</p>
<p><b>-baao</b> or <b>--break-after-all-operators</b>,</p>
<p><b>-bbao</b> or <b>--break-before-all-operators</b>.</p>
<p>The -baao sets the default to be to break after all of the following operators:</p>

<pre>    % + - * / x != == &gt;= &lt;= =~ !~ &lt; &gt; | &amp;
    = **= += *= &amp;= &lt;&lt;= &amp;&amp;= -= /= |= &gt;&gt;= ||= //= .= %= ^= x=
    . : ? &amp;&amp; || and or err xor
</pre>
<p>and the <b>-bbao</b> flag sets the default to break before all of these operators. These can be used to define an initial break preference which can be fine-tuned with the <b>--want-break-after</b> and <b>--want-break-before</b> flags. For example, to break before all operators except an <b>=</b> one could use &quot;-bbao -wba='='&quot; rather than listing every single perl operator except <b>=</b> on a <b>-wbb</b> flag.</p>
<dl> 
<dt><b>-bal=n, --break-after-labels=n</b></dt> 
<dd>This flag controls whether or not a line break occurs after a label. There are three possible values for <b>n</b>:  <pre>  -bal=0  break if there is a break in the input [DEFAULT]
  -bal=1  always break after a label
  -bal=2  never break after a label
    </pre> <p>For example,</p>  <pre>      # perltidy -bal=1
      RETURN:
        return;
      # perltidy -bal=2
      RETURN: return;
    </pre> </dd>
</dl> <h3>Controlling List Formatting</h3>
<p>Perltidy attempts to format lists of comma-separated values in tables which look good. Its default algorithms usually work well, but sometimes they don't. In this case, there are several methods available to control list formatting.</p>
<p>A very simple way to prevent perltidy from changing the line breaks within a comma-separated list of values is to insert a blank line, comment, or side-comment anywhere between the opening and closing parens (or braces or brackets). This causes perltidy to skip over its list formatting logic. (The reason is that any of these items put a constraint on line breaks, and perltidy needs complete control over line breaks within a container to adjust a list layout). For example, let us consider</p>

<pre>    my @list = (1,
                1, 1,
                1, 2, 1,
                1, 3, 3, 1,
                1, 4, 6, 4, 1,);
</pre>
<p>The default formatting, which allows a maximum line length of 80, will flatten this down to one line:</p>

<pre>    # perltidy (default)
    my @list = ( 1, 1, 1, 1, 2, 1, 1, 3, 3, 1, 1, 4, 6, 4, 1, );
</pre>
<p>This formatting loses the nice structure. The original line breaks can be retained by adding comment or a blank line somewhere between the two parens. For example,</p>

<pre>  my @list = (
      1,    # a side comment forces the original breakpoints to be kept
      1, 1,
      1, 2, 1,
      1, 3, 3, 1,
      1, 4, 6, 4, 1,
  );
</pre>
<p>We could achieve the same result with a blank line or full comment anywhere between the opening and closing parens. Vertical alignment of the list items will still occur if possible. The blank line method is shown here:</p>

<pre>    my @list = (
        1,
        1, 1,
        1, 2, 1,
        1, 3, 3, 1,
        1, 4, 6, 4, 1,
    );
</pre>
<p>For another possibility see the -fs flag in &quot;Skipping Selected Sections of Code&quot;.</p>
<dl> 
<dt><b>-boc</b>, <b>--break-at-old-comma-breakpoints</b></dt> 
<dd>The <b>-boc</b> flag is another way to prevent comma-separated lists from being reformatted. Using <b>-boc</b> on the above example, plus additional flags to retain the original style, yields  <pre>    # perltidy -boc -lp -pt=2 -vt=1 -vtc=1
    my @list = (1,
                1, 1,
                1, 2, 1,
                1, 3, 3, 1,
                1, 4, 6, 4, 1,);
    </pre> <p>A disadvantage of this flag compared to the methods discussed above is that all tables in the file must already be nicely formatted.</p> </dd> 
<dt><b>-btct=s</b>, <b>--break-at-trailing-comma-types=s</b></dt> 
<dd>A <b>trailing comma</b> is an optional comma following the last item of a list. The <b>-btct=s</b> tells perltidy to end a line at selected trailing commas. The string <b>s</b> selects the trailing commas, as follows:  <pre>  s=1 or '*' : every trailing comma
  s=m a trailing comma in a multiline list
  s=b a bare trailing comma
  s=0 none
    </pre> <p>For example, given the following input</p>  <pre>        $w-&gt;bind(
            '&lt;Page_Down&gt;' =&gt; xx,
        );
    </pre> <p>The default formatting would flatten this into a single line. But the container can be kept open with</p>  <pre>        # perltidy -btct='b'
        $w-&gt;bind(
            '&lt;Page_Down&gt;' =&gt; xx,
        );
    </pre> <p>This can be particularly useful for short function calls like this, where the default perltidy formatting does not keep the container open.</p> <p>The options <b>s=m</b> and <b>s=1</b> can be used to open up containers with non-bare trailing commas. For example, given this input</p>  <pre>        $w-&gt;bind( '&lt;Page_Down&gt;' =&gt; xx, );
    </pre> <p>we can break it open with</p>  <pre>        # perltidy -btct=1
        $w-&gt;bind(
            '&lt;Page_Down&gt;' =&gt; xx,
        );
    </pre> <p>Afterwards, we could switch to <b>-btct='b'</b> since the trailing comma is now bare. But the <b>-btct</b> parameter must be retained in this case because otherwise this small list will be flattened the next time it is formatted.</p> <p>This logic can be restricted to specific container types by including an opening token ahead of the letter in the above table. For example</p>  <pre>    -btct='(b'
    </pre> <p>means that this operation should only apply to bare trailing commas within parentheses.</p> <p>For parentheses, an additional item of information which can be given is an alphanumeric letter which is used to limit the selection further depending on the type of token immediately before the opening paren. The possible letters are currently 'k', 'K', 'f', 'F', 'w', and 'W', with these meanings for matching whatever precedes an opening paren:</p>  <pre> 'k' matches if the previous nonblank token is a perl keyword
     (such as 'if', 'while'),
 'K' matches if 'k' does not: previous token is not a keyword
 'f' matches if previous token is a function (not a keyword)
 'F' matches if 'f' does not.
 'w' matches if either 'k' or 'f' match.
 'W' matches if 'w' does not.
    </pre> <p>These are the same codes used for <b>--line-up-parentheses-inclusion-list</b>. For example,</p>  <pre>    -btct='f(b'
    </pre> <p>means that bare trailing commas in function call lists in the input stream should be followed by line breaks in the formatted output stream.</p> <p>The section &quot;Adding and Deleting Commas&quot; describes additional controls for working with trailing commas. These can be combined with the <b>-break-trailing-comma-types</b> parameter for additional control of list formatting.</p> </dd> 
<dt><b>-mft=n</b>, <b>--maximum-fields-per-table=n</b></dt> 
<dd>If <b>n</b> is a positive number, and the computed number of fields for any table exceeds <b>n</b>, then it will be reduced to <b>n</b>. This parameter might be used on a small section of code to force a list to have a particular number of fields per line, and then either the <b>-boc</b> flag could be used to retain this formatting, or a blank line or comment could be introduced somewhere to freeze the formatting in future applications of perltidy. For example  <pre>    # perltidy -mft=2
    @month_of_year = (
        'Jan', 'Feb',
        'Mar', 'Apr',
        'May', 'Jun',
        'Jul', 'Aug',
        'Sep', 'Oct',
        'Nov', 'Dec'
    );
    </pre> <p>The default value is <b>n=0</b>, which does not place a limit on the number of fields in a table.</p> </dd> 
<dt><b>-cab=n</b>, <b>--comma-arrow-breakpoints=n</b></dt> 
<dd>A comma which follows a comma arrow, '=&gt;', is given special consideration. In a long list, it is common to break at all such commas. This parameter can be used to control how perltidy breaks at these commas. (However, it will have no effect if old comma breaks are being forced because <b>-boc</b> is used). The possible values of <b>n</b> are:  <pre> n=0 break at all commas after =&gt;
 n=1 stable: break at all commas after =&gt; if container is open,
     EXCEPT FOR one-line containers
 n=2 break at all commas after =&gt;, BUT try to form the maximum
     one-line container lengths
 n=3 do not treat commas after =&gt; specially at all
 n=4 break everything: like n=0 but ALSO break a short container with
     a =&gt; not followed by a comma when -vt=0 is used
 n=5 stable: like n=1 but ALSO break at open one-line containers when
     -vt=0 is used (default)
    </pre> <p>For example, given the following single line, perltidy by default will not add any line breaks because it would break the existing one-line container:</p>  <pre>    bless { B =&gt; $B, Root =&gt; $Root } =&gt; $package;
    </pre> <p>Using <b>-cab=0</b> will force a break after each comma-arrow item:</p>  <pre>    # perltidy -cab=0:
    bless {
        B    =&gt; $B,
        Root =&gt; $Root
    } =&gt; $package;
    </pre> <p>If perltidy is subsequently run with this container broken, then by default it will break after each '=&gt;' because the container is now broken. To reform a one-line container, the parameter <b>-cab=2</b> could be used.</p> <p>The flag <b>-cab=3</b> can be used to prevent these commas from being treated specially. In this case, an item such as &quot;01&quot; =&gt; 31 is treated as a single item in a table. The number of fields in this table will be determined by the same rules that are used for any other table. Here is an example.</p>  <pre>    # perltidy -cab=3
    my %last_day = (
        &quot;01&quot; =&gt; 31, &quot;02&quot; =&gt; 29, &quot;03&quot; =&gt; 31, &quot;04&quot; =&gt; 30,
        &quot;05&quot; =&gt; 31, &quot;06&quot; =&gt; 30, &quot;07&quot; =&gt; 31, &quot;08&quot; =&gt; 31,
        &quot;09&quot; =&gt; 30, &quot;10&quot; =&gt; 31, &quot;11&quot; =&gt; 30, &quot;12&quot; =&gt; 31
    );
    </pre> </dd> 
<dt><b>-qwaf</b>, <b>--qw-as-function</b></dt> 
<dd>This option tells perltidy to format a <b>qw</b> list which is delimited with parentheses as if it were a function call whose call args are a list of quoted items. Normally, a <b>qw</b> list is output verbatim except for an adjustment of leading whitespace to indicate the indentation level. For example, here is an example of the default formatting of a poorly formatted <b>qw</b> list:  <pre>    # perltidy
    @fields = qw( $st_dev     $st_ino    $st_mode $st_nlink   $st_uid
      $st_gid $st_rdev    $st_size $st_atime   $st_mtime  $st_ctime
      $st_blksize $st_blocks);
    </pre> <p>If we format with <b>-qwaf</b> then the result will be:</p>  <pre>    # perltidy -qwaf
    @fields = qw(
        $st_dev   $st_ino   $st_mode  $st_nlink
        $st_uid   $st_gid   $st_rdev  $st_size
        $st_atime $st_mtime $st_ctime $st_blksize
        $st_blocks
    );
    </pre> <p>The way this works is that just before formatting begins, the tokens of the <b>qw</b> text are replaced with the tokens of an equivalent function call with a comma-separated list of quoted items as call args. Then it is formatted like any other list. Special comma tokens are employed which have no display text, so when the code is eventually displayed it remains a valid <b>qw</b> quote.</p> <p>Some things to note are:</p> </dd>
</dl> <ul> <li>This only works for <b>qw</b> quotes which begin with <b>qw(</b>, with no space before the paren.</li> <li>If the option <b>--space-function-paren</b> is employed, it is ignored for these special function calls because it would deactivate them.</li> <li>Otherwise the various formatting control flags operate on these lists the same as for other comma-separated lists. In particular, note that if <b>--break-at-old-comma-breakpoints</b>, or <b>-boc</b>, is set, then the old line break locations will be retained. And old line breaks will be retained if there are any blank lines between the opening and closing parens.</li> <li>Before using this option for the first time, it is a good idea to scan the code and decide if any lists have a special order which should be retained. This can be accomplished for example by changing the quote delimiters to something other than parens, or by inserting a blank line as discussed at the start of this section.</li>
</ul>  <h3>Adding and Deleting Commas</h3>
<dl> 
<dt><b>-drc</b>, <b>--delete-repeated-commas</b></dt> 
<dd>This option causes repeated commas to be removed. For example, given this list with a repeated comma  <pre>      ignoreSpec( $file, &quot;file&quot;,, \%spec, \%Rspec );
    </pre> <p>we can remove it with -drc</p>  <pre>      # perltidy -drc:
      ignoreSpec( $file, &quot;file&quot;, \%spec, \%Rspec );
    </pre> <p>This parameter also deletes repeated fat commas, '=&gt;'. The complete list of actions taken when this flag is set are as follows:</p> </dd>
</dl> <ul> <li>Repeated commas like ',,' are removed with a warning.</li> <li>Repeated fat commas like '=&gt; =&gt;' are removed with a warning.</li> <li>The combination '=&gt;,' produces a warning but is not changed (it is likely an error but only its author would know how to fix it).</li> <li>The remaining combination ',=&gt;' (sometimes called a 'winking fat comma') is ignored by this parameter.</li> <li>These warnings are only output if the <b>--warning-output</b>, or <b>-w</b>, flag is set.</li>
</ul> <p>This option is on by default. Use <b>-ndrc</b> to turn it off.</p> <dl> 
<dt><b>Adding and Deleting Trailing Commas</b></dt> 
<dd>A <b>trailing comma</b> is a comma following the last item of a list. Perl allows trailing commas but they are not required. Including them can sometimes simplify the maintenance of large or complex lists, and help display structure. But they may not be appropriate in all lists, for example in a list which always has just one term. By default, perltidy does not add or delete trailing commas, but it is possible to manipulate them with the following set of related parameters:</dd>
</dl> <ul> <li><b>--want-trailing-commas=s, -wtc=s</b> - defines where trailing commas are wanted (the style)</li> <li><b>--add-trailing-commas, -atc</b> - gives permission to add trailing commas to match the style wanted</li> <li><b>--delete-trailing-commas, -dtc</b> - gives permission to delete trailing commas which do not match the style wanted</li>
</ul> <p>The parameter <b>--want-trailing-commas=s</b>, or <b>-wtc=s</b>, defines a preferred style. The string <b>s</b> indicates which lists should get trailing commas, as follows:</p>

<pre> s=1 or '*' : every list
 s=m a multiline list
 s=b a multiline list, bare trailing comma
 s=i a multiline list, bare trailing comma, about one comma per line
 s=h a multiline list, bare trailing comma, about one key=&gt;value
       pair per line
 s=0 : no list
 s=' ' or not defined : leave trailing commas unchanged [DEFAULT]
</pre>
<p>where:</p>
<ul> <li>A <b>list</b> here is basically taken to be a container of items (parens, square brackets, or braces), which is not a code block, which contains one or more commas or fat commas. These parameters only apply to something that fits this definition of a list. <p>A paren-less list of parameters is not a list by this definition, so these parameters do not apply to a paren-less list.</p> </li> <li>A <b>multiline list</b> is a list for which the opening and closing brackets on different lines.</li> <li>A <b>bare trailing comma</b> is a comma which is at the end of a line. That is, the closing container token follows on a different line. So a list with a bare trailing comma is a special case of a multiline list.</li> <li>In fact the above options for trailing commas can be seen as a hierarchy of nesting sets which can be expressed as  <pre>   1 &gt; m &gt; b &gt; i &gt; h &gt; 0
    </pre> <p>This indicates that multiline trailing commas <b>m</b> are a subset of all trailing commas, and bare trailing commas <b>b</b> are a subset of all multiline trailing commas, and so on.</p> </li>
</ul> <p>This parameter by itself only indicates where trailing commas are wanted. Perltidy only adds these trailing commas if permission is granted by setting the flag <b>--add-trailing-commas</b>, or <b>-atc</b>. And perltidy only removes unwanted trailing commas if the flag <b>--delete-trailing-commas</b>, or <b>-dtc</b> is set.</p>
<p>Here are some example parameter combinations and their meanings</p>

<pre> -wtc=0 -dtc   : delete all trailing commas
 -wtc=1 -atc   : add trailing commas to all lists
 -wtc=m -atc   : add trailing commas to all multiline lists
                 (single line lists remain unchanged)
 -wtc=b -atc   : add commas so that all lists whose closing
                 bracket starts a new line have trailing commas
 -wtc=b -dtc   : all trailing commas which are not bare
                 (not followed by a newline) get deleted.
 -wtc=b -atc -dtc  : do both of the above operations so that
                     all trailing commas are bare
</pre>
<p>For example, given the following input</p>

<pre>    $wine_list = $top-&gt;Box(
        &quot;-length&quot; =&gt; 5,
        &quot;-width&quot;  =&gt; 3
    )-&gt;select( &quot;red&quot;, &quot;white&quot;, &quot;gold&quot;, );
</pre>
<p>we have</p>

<pre>    # perltidy -wtc=b -atc -dtc
    $wine_list = $top-&gt;Box(
        &quot;-length&quot; =&gt; 5,
        &quot;-width&quot;  =&gt; 3,
    )-&gt;select( &quot;red&quot;, &quot;white&quot;, &quot;gold&quot; );
</pre>
<p>A comma was added after the 3, since it is bare, and a comma was removed after &quot;gold&quot;, since it not bare.</p>
<p>It is possible to apply a different style to each type of container token by including an opening token ahead of the style character in the above table. For example</p>

<pre>    -wtc='(m [b'
</pre>
<p>means that lists within parens should have multiline trailing commas, and that lists within square brackets have bare trailing commas. Since there is no specification for curly braces in this example, their trailing commas would remain unchanged.</p>
<p>For parentheses, an additional item of information which can be given is an alphanumeric letter which is used to limit the selection further depending on the type of token immediately before the opening paren. The possible letters are currently 'k', 'K', 'f', 'F', 'w', and 'W', with these meanings for matching whatever precedes an opening paren:</p>

<pre> 'k' matches if the previous nonblank token is a perl keyword
     (such as 'if', 'while'),
 'K' matches if 'k' does not: previous token is not a keyword
 'f' matches if previous token is a function (not a keyword)
 'F' matches if 'f' does not.
 'w' matches if either 'k' or 'f' match.
 'W' matches if 'w' does not.
</pre>
<p>These are the same codes used for <b>--line-up-parentheses-inclusion-list</b>. For example,</p>

<pre>  -wtc='w(m'
</pre>
<p>means that trailing commas are wanted for multiline parenthesized lists following a function call or keyword.</p>
<p>Finally, a leading <b>+</b> can be placed on any term to indicate that it only applies when adding commas. A leading <b>-</b> indicates that it only applies when deleting commas. For example,</p>

<pre>  -wtc='+h -b' -atc -dtc
</pre>
<p>means that missing trailing commas should be added to lists of key =&gt; value pairs, and trailing commas which are not bare should be removed. No other changes are made. When both plus and minus terms are used like this, they must not be in conflict. There is no conflict in this example because the trailing comma locations of the key=&gt;value pairs selected by the <b>+h</b> term are a subset of all bare trailing commas, and thus will not be deleted by the <b>-b</b> term. The general rule is that the letter of the plus term should occur after the letter of the minus term in the hierarchical nesting order, <b>1 &gt; m &gt; b &gt; i &gt; h &gt; 0</b>.</p>
<p><b>Some points to note</b> regarding adding and deleting trailing commas:</p>
<ul> <li>It is recommended to also use the <b>--converge</b> parameter when adding and/or deleting trailing commas, especially if the formatter may be making other line break changes at the same time. The reason is that the decision regarding whether or not a list is multiline or bare is made based on the <b>input</b> stream if only one iteration is made, which is the default. <p>When iterations are requested with the <b>--converge</b> parameter, any comma deletion operations are postponed until the start of the <b>second iteration</b>, after most changes in line breaks have been made.</p> <p>To illustrate, if we start with</p>  <pre>        f(
            a =&gt; 1,
            b =&gt; 2, );
    </pre> <p>and attempt to delete non-bare commas,</p>  <pre>        # perltidy -wtc=b -dtc
        f(
            a =&gt; 1,
            b =&gt; 2
        );
    </pre> <p>we delete a comma which has become bare, which is not what is wanted. This happened because the change was based on the starting rather than the final line breaks. Running with <b>--converge</b> gives the desired result:</p>  <pre>        # perltidy -wtc=b -dtc --converge
        f(
            a =&gt; 1,
            b =&gt; 2,
        );
    </pre> <p>because comma changes are based on the line breaks after the first iteration.</p> <p>A parameter <b>--delay-trailing-comma-operations</b>, or <b>-dtco</b>, is available to control this behavior if desired. Negating this parameter, with <b>-ndtco</b>, tells perltidy to always use the starting state to make decisions regarding comma addition and deletion, even when iterations are requested. This should not normally be necessary.</p> </li> <li>Perltidy does not add a trailing comma in some <b>edge cases</b> which appear to be near a stability limit. So if a comma is unexpectedly not added, this is probably the reason.</li> <li>If the parameter <b>--break-at-trailing-comma-types</b>, or <b>-btct</b>. is also employed, it operates on the state after any adding or deleting of commas. And it will allow trailing commas to be added in most edge cases. For example, given the following input text  <pre>    plot(
        'g', Canvas =&gt; $overview_canvas
    );
    </pre> <p>formatting with &quot;-wtc=f(b) -atc&quot; will not add a trailing comma because the list will be flattened and the comma will not remain bare. But we can add a trailing comma, and keep the container open, with</p>  <pre>    # perltidy -wtc='f(b' -atc -btct='f(b'
    plot(
        'g', Canvas =&gt; $overview_canvas,
    );
    </pre> <p>As another example, given the same text on a single line without a trailing comma</p>  <pre>    plot( 'g', Canvas =&gt; $overview_canvas );
    </pre> <p>we can add a trailing comma and break the container open with</p>  <pre>    # perltidy -wtc=1 -atc -btct=1
    plot(
        'g', Canvas =&gt; $overview_canvas,
    );
    </pre> <p>After that, we could use &quot;-btct='f(b'&quot; to keep the container open.</p> </li> <li>When using these parameters for the first time it is a good idea to practice on some test scripts and verify that the results are as expected.</li>
</ul> <p><b>Special Considerations for Lone Trailing Commas</b></p>
<p>Adding or deleting the only comma in a list can have some implications which need to be explained and possibly controlled. Two additional controls are available for these lone commas:</p>
<ul> <li><b>--add-lone-trailing-commas, -altc</b> - gives permission to add a comma if it will be the only comma. This is on by default and explained below.</li> <li><b>--delete-lone-trailing-commas, -dltc</b> - gives permission to delete the only comma in a list. This is on by default and explained below.</li>
</ul> <p>One issue with deleting a lone comma is that if it is deleted, then it might not be possible add it back automatically since perltidy uses the existence of commas to help locate containers where commas are appropriate. For example, given</p>

<pre>    my ( $self, ) = @_;
</pre>
<p>and if we remove the comma with</p>

<pre>    # perltidy -wtc=m -dtc
    my ( $self ) = @_;
</pre>
<p>then we cannot use the trailing comma controls to add this comma back. The parameter <b>--delete-lone-trailing-commas</b> allows such a comma to be deleted, and is on by default, but can be turned off to prevent this. This might be useful if one is experimenting with formatting options and wants to restrict testing to operations which are reversible. Note that this parameter is a fine-tuning control for <b>--delete-trailing-commas</b> which must also be set for it to have any effect.</p>
<p>However, if a single item in a list is itself is a list with multiple lines, such as the item in braces here</p>

<pre>    $self-&gt;make_grammar(
        {
            iterator =&gt; $self-&gt;_iterator,
            parser   =&gt; $self,
        }
    );
</pre>
<p>then perltidy can add and/or delete a lone comma:</p>

<pre>    # perltidy -atc -wtc=b
    $self-&gt;make_grammar(
        {
            iterator =&gt; $self-&gt;_iterator,
            parser   =&gt; $self,
        },
    );
</pre>
<p>But it turns out that these cases usually coincide with situations where the <b>--weld-nested-containers</b>, or <b>-wn</b>, parameter would apply, and adding such commas can block welding. For example, the <b>-wn</b> parameter would succeed on the first of the above snippets, but it would fail on the second because of the added trailing comma.</p>
<p>The parameter <b>--add-lone-trailing-commas</b>, or <b>-altc</b> allows these commas to be added, provide that <b>--add-trailing-commas</b> is also set. It is on by default. Users of <b>-wn</b> may want to turn it off with <b>--noadd-lone-trailing-commas</b>, <b>-naltc</b> to prevent such commas from being added.</p>
<p>If such commas do get added, then can be removed to allow welding with the control described in the next section.</p> <dl> 
<dt><b>-dwic</b>, <b>--delete-weld-interfering-commas</b></dt> 
<dd>If the closing tokens of two nested containers are separated by a comma, then welding requested with <b>--weld-nested-containers</b> cannot occur. Any commas in this situation are optional trailing commas and can be removed with <b>-dwic</b>. For example, a comma in this script prevents welding:  <pre>    # perltidy -wn
    $self-&gt;make_grammar(
        {
            iterator =&gt; $self-&gt;_iterator,
            parser   =&gt; $self,
        },
    );
    </pre> <p>Adding <b>-dwic</b> removes the comma and allows welding:</p>  <pre>    # perltidy -wn -dwic
    $self-&gt;make_grammar( {
        iterator =&gt; $self-&gt;_iterator,
        parser   =&gt; $self,
    } );
    </pre> <p>This feature is off by default. Here are some points to note about the <b>-dwic</b> parameter</p> </dd>
</dl> <ul> <li>This operation is not always reversible, so please check results of using this parameter carefully.</li> <li>Removing this type of isolated trailing comma is necessary for welding to be possible, but not sufficient. So welding will not always occur where these commas are removed.</li> <li>This operation is independent of <b>--add-trailing-commas</b> and <b>--delete-trailing-commas</b>. If it conflicts with any of those settings, it has priority.</li>
</ul>  <h3>Adding and Deleting Interbracket Arrows</h3>
<p>In the following expression, the arrow operator '-&gt;' between the closing and opening brackets of hash keys and array indexes are optional:</p>

<pre>   return $self-&gt;{'commandline'}-&gt;{'args'}-&gt;[0]-&gt;[0]-&gt;{'hgroups'};
</pre>
<p>These will be called <b>interbracket arrows</b> here, for lack of a better term. Perltidy will not change them by default, but they can be added or removed with the following parameters.</p>
<dl> 
<dt><b>-dia</b>, <b>--delete-interbracket-arrows</b></dt> 
<dd>This parameter deletes interbracket arrows. Applied to the above example we have  <pre>    # perltidy -dia
    return $self-&gt;{'commandline'}{'args'}[0][0]{'hgroups'};
    </pre> <p>By default this applies to all interbracket arrows, but selective deletion is possible with controls described below.</p> </dd> 
<dt><b>-aia</b>, <b>--add-interbracket-arrows</b></dt> 
<dd>This parameter adds interbracket arrows. Applied to the line of code above, we get back the original line.  <pre>    # perltidy -aia
    return $self-&gt;{'commandline'}-&gt;{'args'}-&gt;[0]-&gt;[0]-&gt;{'hgroups'};
    </pre> <p>Selective changes can be made with controls described below.</p> </dd> 
<dt><b>-ias=s</b>, <b>--interbracket-arrow-style=s</b></dt> 
<dd>By default the <b>-add-</b> and <b>-delete-</b> parameters apply to all interbracket arrows. <p>An optional style can be specified with this parameter string <b>s</b>. In that case the parameters <b>--add-interbracket-arrows</b> and <b>--delete-interbracket-arrows</b> only apply where they would bring the formatting into agreement with the specified style. They may both be used in a single run if a mixed style is specified since there is no conflict.</p> <p>The style string <b>s</b> gives a graphical description of the desired style. It lists up to four possible pairs of bracket types with an optional arrow between them. For example:</p>  <pre>   -ias='][   }-&gt;{'
    </pre> <p>This means no arrows are wanted between '][' but arrows should be between '}{'. And it means that the unlisted pairs ']{' and '}[' should remain unchanged, either with or without arrows.</p> <p>In this particular example, if the parameter <b>--delete-interbracket-arrows</b> is used, then only arrows like ']-&gt;[' will be deleted, since they are the only ones which disagree with the style.</p> <p>And likewise, if <b>--add-interbracket-arrows</b> is used, then arrows will only be inserted between brackets like '}{' to bring the formatting into conformity with the style in this example.</p> <p>Spaces in the string <b>s</b> are optional. They are ignored when the expression is parsed.</p> <p>The style corresponding to all possible arrows is</p>  <pre>      -ias=']-&gt;[ ]-&gt;{ }-&gt;[ }-&gt;{'
    </pre> <p>For convenience, this may also be requested with <b>-ias=1</b> or <b>-ias='*'</b>.</p> <p>The style corresponding to no interbracket arrows is</p>  <pre>      -ias=']  [ ]  { }  [ }  {'
    </pre> <p>which may also be requested with <b>-ias=0</b>.</p> </dd> 
<dt><b>-wia</b>, <b>--warn-interbracket-arrows</b></dt> 
<dd>If this parameter is set, then a message is written to the error file in the following cases:</dd>
</dl> <ul> <li>If an arrow is added or deleted by an add or delete command.</li> <li>If a style is defined and an arrow would have been added or deleted if requested. So for example, the command  <pre>   perltidy -wia -ias=']['
    </pre> <p>will show where a file has arrows like ]-&gt;[' since they do not match the style, but no changes will be made because the delete command <b>-dia</b> has not been given. And</p>  <pre>   perltidy -wia -ias=0
    </pre> <p>will warn if any arrows exist, since the flag -ias=0 means that no arrows are wanted.</p> </li>
</ul> 
<dl> 
<dt><b>-iac=n</b>, <b>--interbracket-arrow-complexity=n</b></dt> 
<dd>This parameter makes it possible to skip adding or deleting arrows following a container which is complex in some sense. Three levels of complexity can be specified with the integer <b>n</b>, as follows:  <pre> n=0  the left container must contain be a single thing (token)
 n=1  the left container must not contain other containers [DEFAULT]
 n=2  the left container may contain anything
    </pre> <p>Some examples:</p>  <pre> # Container               complexity
 {'commandline'}           0 single token         OK by default
 { $type . $name }         1 multiple tokens      OK by default
 [ $plot{'x-axis'} - 1 ]   2 contains a container SKIPPED by default
    </pre> <p>So, with the default complexity level of 1, an arrow could be added or deleted following the first two of these containers but not the third.</p> </dd>
</dl>
<p><b>Some points to consider</b> when working with these parameters are:</p>
<ul> <li>There are no known bugs, but this is a relatively new feature. So please carefully check file differences and run tests when interbracket arrows are added or removed.</li> <li>For some unusual spacing parameters, it could take an extra iteration for the spaces between brackets to reach their final state after arrows are added or deleted.</li> <li>Any comments between brackets will prevent the adding and deleting of arrows.</li>
</ul> <h3>Missing Else Blocks</h3>
<p>A defensive programming technique is to require that every <b>if-elsif-</b> chain be terminated with an <b>else</b> block, even though it is not strictly required. This helps insure that there are no holes in the logic.</p>
<p>For example, consider the following snippet:</p>

<pre>    my $type = get_cards();
    if    ( $type = 1 ) { action(&quot;hold 'em&quot;) }
    elsif ( $type = 2 ) { action(&quot;fold 'em&quot;) }
    elsif ( $type = 3 ) { action(&quot;walk away&quot;) }
</pre>
<p>What if the variable <b>$type</b><b></b> is some other value? It might have been obvious that this was okay when the code was first written, but it might not be so clear when the code is reviewed a few years later. A terminal <b>else</b> block with a comment would help clarify things.</p>
<p>The parameters in this section can help by either issuing a warning if an <b>else</b> is missing, or even inserting an empty <b>else</b> block where one is missing, or both.</p>
<dl> 
<dt><b>-wme</b>, <b>--warn-missing-else</b></dt> 
<dd>This flag tells perltidy to issue a warning if a program is missing a terminal <b>else</b> block. The default is not to issue such a warning.</dd> 
<dt><b>-ame</b>, <b>--add-missing-else</b></dt> 
<dd>This flag tells perltidy to output an empty else block wherever a program is missing a terminal <b>else</b> block. To get a warning when this is done you should also set <b>-wme</b>. The default is not to add missing else blocks.</dd> 
<dt><b>-amec=s</b>, <b>--add-missing-else-comment=s</b></dt> 
<dd>This string is a side comment which will be written to highlight a new empty else block. The default is:  <pre>    -amec='##FIXME - added with perltidy -ame'
    </pre> </dd>
</dl>
<p>For example, on the above example we can add a missing else and also get a warning notice with:</p>

<pre>    # perltidy -ame -wme
    my $type = get_cards();
    if    ( $type == 1 ) { action(&quot;hold 'em&quot;) }
    elsif ( $type == 2 ) { action(&quot;fold 'em&quot;) }
    elsif ( $type == 3 ) { action(&quot;walk away&quot;) }
    else {
        ##FIXME - added with perltidy -ame
    }
</pre>
<p>Any <b>##FIXME</b> comments created in this way should be reviewed and changed appropriately. For example, one might decide that the code fine as is, and just change the comment to indicate that nothing has been overlooked:</p>

<pre>    my $type = get_cards();
    if    ( $type == 1 ) { action(&quot;hold 'em&quot;) }
    elsif ( $type == 2 ) { action(&quot;fold 'em&quot;) }
    elsif ( $type == 3 ) { action(&quot;walk away&quot;) }
    else {
        # ok - no worries
    }
</pre>
<p>Or maybe a deeper analysis reveals that something was missed:</p>

<pre>    my $type = get_cards();
    if    ( $type == 1 ) { action(&quot;hold 'em&quot;) }
    elsif ( $type == 2 ) { action(&quot;fold 'em&quot;) }
    elsif ( $type == 3 ) { action(&quot;walk away&quot;) }
    else                 { action(&quot;run&quot;) }
</pre>
<p>Sometimes it turns out that the else block should not reachable, in which case an error exit might be appropriate. In any case, having the <b>else</b> block can improve code maintainability.</p> <h3>Retaining or Ignoring Existing Line Breaks</h3>
<p>Several additional parameters are available for controlling the extent to which line breaks in the input script influence the output script. In most cases, the default parameter values are set so that, if a choice is possible, the output style follows the input style. For example, if a short logical container is broken in the input script, then the default behavior is for it to remain broken in the output script.</p>
<p>Most of the parameters in this section would only be required for a one-time conversion of a script from short container lengths to longer container lengths. The opposite effect, of converting long container lengths to shorter lengths, can be obtained by temporarily using a short maximum line length.</p>
<dl> 
<dt><b>-bol</b>, <b>--break-at-old-logical-breakpoints</b></dt> 
<dd>By default, if a logical expression is broken at a &quot;&amp;&amp;&quot;, &quot;||&quot;, &quot;and&quot;, or &quot;or&quot;, then the container will remain broken. Also, breaks at internal keywords &quot;if&quot; and &quot;unless&quot; will normally be retained. To prevent this, and thus form longer lines, use <b>-nbol</b>. <p>Please note that this flag does not duplicate old logical breakpoints. They are merely used as a hint with this flag that a statement should remain broken. Without this flag, perltidy will normally try to combine relatively short expressions into a single line.</p> <p>For example, given this snippet:</p>  <pre>    return unless $cmd = $cmd || ($dot
        &amp;&amp; $Last) || &amp;prompt('|');
    # perltidy -bol [default]
    return
      unless $cmd = $cmd
      || ( $dot
        &amp;&amp; $Last )
      || &amp;prompt('|');
    # perltidy -nbol
    return unless $cmd = $cmd || ( $dot &amp;&amp; $Last ) || &amp;prompt('|');
    </pre> </dd> 
<dt><b>-bom</b>, <b>--break-at-old-method-breakpoints</b></dt> 
<dd>By default, a method call arrow &quot;-&gt;&quot; is considered a candidate for a breakpoint, but method chains will fill to the line width before a break is considered. With <b>-bom</b>, breaks before the arrow are preserved, so if you have pre-formatted a method chain:  <pre>    # perltidy -bom
    $Document
      -&gt;schild(0)
      -&gt;schildren();
    </pre> <p>the flag <b>-bom</b> will <b>keep</b> these line breaks, rather than become this:</p>  <pre>    # perltidy [DEFAULT]
    $Document-&gt;schild(0)-&gt;schildren();
    </pre> <p>This flag will also look for and keep a 'cuddled' style of calls, in which lines begin with a closing paren followed by a call arrow, as in this example:</p>  <pre>    # perltidy -bom
    my $q = $rs-&gt;related_resultset(
        'CDs'
    )-&gt;related_resultset(
        'Tracks'
    )-&gt;search(
        {
            'track.id' =&gt; { -ident =&gt; 'none_search.id' },
        }
    )-&gt;as_query;
    </pre> </dd> 
<dt><b>-bos</b>, <b>--break-at-old-semicolon-breakpoints</b></dt> 
<dd>Semicolons are normally placed at the end of a statement. This means that formatted lines do not normally begin with semicolons. If the input stream has some lines which begin with semicolons, these can be retained by setting this flag. For example, consider the following two-line input snippet:  <pre>  $z = sqrt($x**2 + $y**2)
  ;
    </pre> <p>The default formatting will be:</p>  <pre>  $z = sqrt( $x**2 + $y**2 );
    </pre> <p>Using the <b>-bos</b> flag keeps the isolated semicolon:</p>  <pre>  # perltidy -bos
  $z = sqrt( $x**2 + $y**2 )
    ;
    </pre> <p>The extra continuation indentation spaces on the semicolon can be removed by also setting <b>--noindent-leading-semicolon</b>.</p>  <pre>  # perltidy -bos -nils
  $z = sqrt( $x**2 + $y**2 )
  ;
    </pre> <p>The default is not to do this, <b>-nbos</b>.</p> </dd> 
<dt><b>-bok</b>, <b>--break-at-old-keyword-breakpoints</b></dt> 
<dd>By default, perltidy will retain a breakpoint before keywords which may return lists, such as &quot;sort&quot; and &quot;map&quot;. This allows chains of these operators to be displayed one per line. Use <b>-nbok</b> to prevent retaining these breakpoints.</dd> 
<dt><b>-bot</b>, <b>--break-at-old-ternary-breakpoints</b></dt> 
<dd>By default, if a conditional (ternary) operator is broken at a &quot;:&quot;, then it will remain broken. To prevent this, and thereby form longer lines, use <b>-nbot</b>.</dd> 
<dt><b>-boa</b>, <b>--break-at-old-attribute-breakpoints</b></dt> 
<dd>By default, if an attribute list is broken at a &quot;:&quot; in the source file, then it will remain broken. For example, given the following code, the line breaks at the ':'s will be retained:  <pre>                    my @field
                      : field
                      : Default(1)
                      : Get('Name' =&gt; 'foo') : Set('Name');
    </pre> <p>If the attributes are on a single line in the source code then they will remain on a single line if possible.</p> <p>To prevent this, and thereby always form longer lines, use <b>-nboa</b>.</p> </dd> 
<dt><b>Keeping old breakpoints at specific token types</b></dt> 
<dd>It is possible to override the choice of line breaks made by perltidy, and force it to follow certain line breaks in the input stream, with these two parameters: <p><b>-kbb=s</b> or <b>--keep-old-breakpoints-before=s</b>, and</p> <p><b>-kba=s</b> or <b>--keep-old-breakpoints-after=s</b></p> <p>These parameters are each followed by a quoted string, <b>s</b>, containing a list of token types (separated only by spaces). No more than one of each of these parameters should be specified, because repeating a command-line parameter always overwrites the previous one before perltidy ever sees it.</p> <p>For example, -kbb='=&gt;' means that if an input line begins with a '=&gt;' then the output script should also have a line break before that token.</p> <p>For example, given the script:</p>  <pre>    method 'foo'
      =&gt; [ Int, Int ]
      =&gt; sub {
        my ( $self, $x, $y ) = ( shift, @_ );
        ...;
      };
    # perltidy [default]
    method 'foo' =&gt; [ Int, Int ] =&gt; sub {
        my ( $self, $x, $y ) = ( shift, @_ );
        ...;
    };
    # perltidy -kbb='=&gt;'
    method 'foo'
      =&gt; [ Int, Int ]
      =&gt; sub {
        my ( $self, $x, $y ) = ( shift, @_ );
        ...;
      };
    </pre> <p>For the container tokens '{', '[' and '(' and, their closing counterparts, use the token symbol. Thus, the command to keep a break after all opening parens is:</p>  <pre>   perltidy -kba='('
    </pre> <p>It is possible to be more specific in matching parentheses by preceding them with a letter. The possible letters are 'k', 'K', 'f', 'F', 'w', and 'W', with these meanings (these are the same as used in the <b>--weld-nested-exclusion-list</b> and <b>--line-up-parentheses-exclusion-list</b> parameters):</p>  <pre> 'k' matches if the previous nonblank token is a perl keyword
     (such as 'if', 'while'),
 'K' matches if 'k' does not: previous token is not a keyword
 'f' matches if previous token is a function (not a keyword)
 'F' matches if 'f' does not.
 'w' matches if either 'k' or 'f' match.
 'W' matches if 'w' does not.
    </pre> <p>So for example the the following parameter will keep breaks after opening function call parens:</p>  <pre>   perltidy -kba='f('
    </pre> <p><b>NOTE</b>: A request to break before an opening container, such as <b>-kbb='('</b>, will be silently ignored because it can lead to formatting instability. Likewise, a request to break after a closing container, such as <b>-kba</b>=')', will also be silently ignored.</p> </dd> 
<dt><b>-iob</b>, <b>--ignore-old-breakpoints</b></dt> 
<dd>Use this flag to tell perltidy to ignore existing line breaks to the maximum extent possible. This will tend to produce the longest possible containers, regardless of type, which do not exceed the line length limit. But please note that this parameter has priority over all other parameters requesting that certain old breakpoints be kept. <p>To illustrate, consider the following input text:</p>  <pre>    has subcmds =&gt; (
        is =&gt; 'ro',
        default =&gt; sub { [] },
    );
    </pre> <p>The default formatting will keep the container broken, giving</p>  <pre>    # perltidy [default]
    has subcmds =&gt; (
        is      =&gt; 'ro',
        default =&gt; sub { [] },
    );
    </pre> <p>If old breakpoints are ignored, the list will be flattened:</p>  <pre>    # perltidy -iob
    has subcmds =&gt; ( is =&gt; 'ro', default =&gt; sub { [] }, );
    </pre> <p>Besides flattening lists, this parameter also applies to lines broken at certain logical breakpoints such as 'if' and 'or'.</p> <p>Even if this is parameter is not used globally, it provides a convenient way to flatten selected lists from within an editor.</p> </dd> 
<dt><b>-kis</b>, <b>--keep-interior-semicolons</b></dt> 
<dd>Use the <b>-kis</b> flag to prevent breaking at a semicolon if there was no break there in the input file. Normally perltidy places a newline after each semicolon which terminates a statement unless several statements are contained within a one-line brace block. To illustrate, consider the following input lines:  <pre>    dbmclose(%verb_delim); undef %verb_delim;
    dbmclose(%expanded); undef %expanded;
    </pre> <p>The default is to break after each statement, giving</p>  <pre>    dbmclose(%verb_delim);
    undef %verb_delim;
    dbmclose(%expanded);
    undef %expanded;
    </pre> <p>With <b>perltidy -kis</b> the multiple statements are retained:</p>  <pre>    dbmclose(%verb_delim); undef %verb_delim;
    dbmclose(%expanded);   undef %expanded;
    </pre> <p>The statements are still subject to the specified value of <b>maximum-line-length</b> and will be broken if this maximum is exceeded.</p> </dd>
</dl> <h3>Blank Line Control</h3>
<p>Blank lines can improve the readability of a script if they are carefully placed. Perltidy has several commands for controlling the insertion, retention, and removal of blank lines.</p>
<dl> 
<dt><b>-fbl</b>, <b>--freeze-blank-lines</b></dt> 
<dd>Set <b>-fbl</b> if you want to the blank lines in your script to remain exactly as they are. The rest of the parameters in this section may then be ignored. (Note: setting the <b>-fbl</b> flag is equivalent to setting <b>-mbl=0</b> and <b>-kbl=2</b>).</dd> 
<dt><b>-bbc</b>, <b>--blanks-before-comments</b></dt> 
<dd>A blank line will be introduced before a full-line comment. This is the default. Use <b>-nbbc</b> or <b>--noblanks-before-comments</b> to prevent such blank lines from being introduced.</dd> 
<dt><b>-blbs=n</b>, <b>--blank-lines-before-subs=n</b></dt> 
<dd>The parameter <b>-blbs=n</b> requests that least <b>n</b> blank lines precede a sub definition which does not follow a comment and which is more than one-line long. The default is <b>-blbs=1</b>. <b>BEGIN</b> and <b>END</b> blocks are included. <p>The requested number of blanks statement will be inserted regardless of the value of <b>--maximum-consecutive-blank-lines=n</b> (<b>-mbl=n</b>) with the exception that if <b>-mbl=0</b> then no blanks will be output.</p> <p>This parameter interacts with the value <b>k</b> of the parameter <b>--maximum-consecutive-blank-lines=k</b> (<b>-mbl=k</b>) as follows:</p> <p>1. If <b>-mbl=0</b> then no blanks will be output. This allows all blanks to be suppressed with a single parameter. Otherwise,</p> <p>2. If the number of old blank lines in the script is less than <b>n</b> then additional blanks will be inserted to make the total <b>n</b> regardless of the value of <b>-mbl=k</b>.</p> <p>3. If the number of old blank lines in the script equals or exceeds <b>n</b> then this parameter has no effect, however the total will not exceed value specified on the <b>-mbl=k</b> flag.</p> </dd> 
<dt><b>-blbp=n</b>, <b>--blank-lines-before-packages=n</b></dt> 
<dd>The parameter <b>-blbp=n</b> requests that least <b>n</b> blank lines precede a package which does not follow a comment. The default is <b>-blbp=1</b>. <p>This parameter interacts with the value <b>k</b> of the parameter <b>--maximum-consecutive-blank-lines=k</b> (<b>-mbl=k</b>) in the same way as described for the previous item <b>-blbs=n</b>.</p> </dd> 
<dt><b>-bbs</b>, <b>--blanks-before-subs</b></dt> 
<dd>For compatibility with previous versions, <b>-bbs</b> or <b>--blanks-before-subs</b> is equivalent to <b>-blbp=1</b> and <b>-blbs=1</b>. <p>Likewise, <b>-nbbs</b> or <b>--noblanks-before-subs</b> is equivalent to <b>-blbp=0</b> and <b>-blbs=0</b>.</p> </dd> 
<dt><b>-bbb</b>, <b>--blanks-before-blocks</b></dt> 
<dd>A blank line will be introduced before blocks of coding delimited by <b>for</b>, <b>foreach</b>, <b>while</b>, <b>until</b>, and <b>if</b>, <b>unless</b>, in the following circumstances:</dd>
</dl> <ul> <li>The block is not preceded by a comment.</li> <li>The block is not a one-line block.</li> <li>The number of consecutive non-blank lines at the current indentation depth is at least <b>-lbl</b> (see next section).</li>
</ul> <p>This is the default. The intention of this option is to introduce some space within dense coding. This is negated with <b>-nbbb</b> or <b>--noblanks-before-blocks</b>.</p> <dl> 
<dt><b>-lbl=n</b> <b>--long-block-line-count=n</b></dt> 
<dd>This controls how often perltidy is allowed to add blank lines before certain block types (see previous section). The default is 8. Entering a value of <b>0</b> is equivalent to entering a very large number.</dd> 
<dt><b>-blao=i</b> or <b>--blank-lines-after-opening-block=i</b></dt> 
<dd>This control places a minimum of <b>i</b> blank lines <b>after</b> a line which <b>ends</b> with an opening block brace of a specified type. By default, this only applies to the block of a named <b>sub</b>, but this can be changed (see <b>-blaol</b> below). The default is not to do this (<b>i=0</b>). <p>Please see the note below on using the <b>-blao</b> and <b>-blbc</b> options.</p> </dd> 
<dt><b>-blbc=i</b> or <b>--blank-lines-before-closing-block=i</b></dt> 
<dd>This control places a minimum of <b>i</b> blank lines <b>before</b> a line which <b>begins</b> with a closing block brace of a specified type. By default, this only applies to the block of a named <b>sub</b>, but this can be changed (see <b>-blbcl</b> below). The default is not to do this (<b>i=0</b>).</dd> 
<dt><b>-blaol=s</b> or <b>--blank-lines-after-opening-block-list=s</b></dt> 
<dd>The parameter <b>s</b> is a list of block type keywords to which the flag <b>-blao</b> should apply. The section &quot;Specifying Block Types&quot; explains how to list block types.</dd> 
<dt><b>-blbcl=s</b> or <b>--blank-lines-before-closing-block-list=s</b></dt> 
<dd>This parameter is a list of block type keywords to which the flag <b>-blbc</b> should apply. The section &quot;Specifying Block Types&quot; explains how to list block types.</dd> 
<dt><b>Note on using the</b> <b>-blao</b> and <b>-blbc</b> options.</dt> 
<dd>These blank line controls introduce a certain minimum number of blank lines in the text, but the final number of blank lines may be greater, depending on values of the other blank line controls and the number of old blank lines. A consequence is that introducing blank lines with these and other controls cannot be exactly undone, so some experimentation with these controls is recommended before using them. <p>For example, suppose that for some reason we decide to introduce one blank space at the beginning and ending of all blocks. We could do this using</p>  <pre>  perltidy -blao=2 -blbc=2 -blaol='*' -blbcl='*' filename
    </pre> <p>Now suppose the script continues to be developed, but at some later date we decide we don't want these spaces after all. We might expect that running with the flags <b>-blao=0</b> and <b>-blbc=0</b> will undo them. However, by default perltidy retains single blank lines, so the blank lines remain.</p> <p>We can easily fix this by telling perltidy to ignore old blank lines by including the added parameter <b>--keep-old-blank-lines=0</b> and rerunning. Then the unwanted blank lines will be gone. However, this will cause all old blank lines to be ignored, perhaps even some that were added by hand to improve formatting. So please be cautious when using these parameters.</p> </dd> 
<dt><b>-mbl=n</b> <b>--maximum-consecutive-blank-lines=n</b></dt> 
<dd>This parameter specifies the maximum number of consecutive blank lines which will be output within code sections of a script. The default is n=1. If the input file has more than n consecutive blank lines, the number will be reduced to <b>n</b> except as noted above for the <b>--blank-lines-before-subs</b> and <b>--blank-lines-before-subs</b> parameters. If <b>n=0</b> then no blank lines will be output (unless all old blank lines are retained with the <b>--keep-old-blank-lines=2</b> flag of the next section). <p>This flag obviously does not apply to pod sections, here-documents, and quotes.</p> </dd> 
<dt><b>-kbl=n</b>, <b>--keep-old-blank-lines=n</b></dt> 
<dd>The <b>-kbl=n</b> flag gives you control over how your existing blank lines are treated. <p>The possible values of <b>n</b> are:</p>  <pre> n=0 ignore all old blank lines
 n=1 stable: keep old blanks, but limited by the B&lt;-mbl=n&gt; flag
 n=2 keep all old blank lines, regardless of the B&lt;-mbl=n&gt; flag
    </pre> <p>The default is <b>n=1</b>.</p> </dd> 
<dt><b>-sob</b>, <b>--swallow-optional-blank-lines</b></dt> 
<dd>This is equivalent to <b>--keep-old-blank-lines=0</b> and is included for compatibility with previous versions.</dd> 
<dt><b>-nsob</b>, <b>--noswallow-optional-blank-lines</b></dt> 
<dd>This is equivalent to <b>--keep-old-blank-lines=1</b> and is included for compatibility with previous versions.</dd>
</dl>
<p><b>Controls for blank lines around lines of consecutive keywords</b></p>
<p>The parameters in this section provide some control over the placement of blank lines within and around groups of statements beginning with selected keywords. These blank lines are called here <b>keyword group blanks</b>, and all of the parameters begin with <b>--keyword-group-blanks*</b>, or <b>-kgb*</b> for short. The default settings do not employ these controls but they can be enabled with the following parameters:</p>
<p><b>-kgbl=s</b> or <b>--keyword-group-blanks-list=s</b>; <b>s</b> is a quoted string of keywords</p>
<p><b>-kgbs=s</b> or <b>--keyword-group-blanks-size=s</b>; <b>s</b> gives the number of keywords required to form a group.</p>
<p><b>-kgbb=n</b> or <b>--keyword-group-blanks-before=n</b>; <b>n</b> = (0, 1, or 2) controls a leading blank</p>
<p><b>-kgba=n</b> or <b>--keyword-group-blanks-after=n</b>; <b>n</b> = (0, 1, or 2) controls a trailing blank</p>
<p><b>-kgbi</b> or <b>--keyword-group-blanks-inside</b> is a switch for adding blanks between subgroups</p>
<p><b>-kgbd</b> or <b>--keyword-group-blanks-delete</b> is a switch for removing initial blank lines between keywords</p>
<p><b>-kgbr=n</b> or <b>--keyword-group-blanks-repeat-count=n</b> can limit the number of times this logic is applied</p>
<p>In addition, the following abbreviations are available to for simplified usage:</p>
<p><b>-kgb</b> or <b>--keyword-group-blanks</b> is short for <b>-kgbb=2 -kgba=2 kgbi</b></p>
<p><b>-nkgb</b> or <b>--nokeyword-group-blanks</b>, is short for <b>-kgbb=1 -kgba=1 nkgbi</b></p>
<p>Before describing the meaning of the parameters in detail let us look at an example which is formatted with default parameter settings.</p>

<pre>    print &quot;Entering test 2\n&quot;;
    use Test;
    use Encode qw(from_to encode decode
      encode_utf8 decode_utf8
      find_encoding is_utf8);
    use charnames qw(greek);
    my @encodings     = grep( /iso-?8859/, Encode::encodings() );
    my @character_set = ( '0' .. '9', 'A' .. 'Z', 'a' .. 'z' );
    my @source        = qw(ascii iso8859-1 cp1250);
    my @destiny       = qw(cp1047 cp37 posix-bc);
    my @ebcdic_sets   = qw(cp1047 cp37 posix-bc);
    my $str           = join( '', map( chr($_), 0x20 .. 0x7E ) );
    return unless ($str);
</pre>
<p>using <b>perltidy -kgb</b> gives:</p>

<pre>    print &quot;Entering test 2\n&quot;;
                              &lt;----------this blank controlled by -kgbb
    use Test;
    use Encode qw(from_to encode decode
      encode_utf8 decode_utf8
      find_encoding is_utf8);
    use charnames qw(greek);
                              &lt;---------this blank controlled by -kgbi
    my @encodings     = grep( /iso-?8859/, Encode::encodings() );
    my @character_set = ( '0' .. '9', 'A' .. 'Z', 'a' .. 'z' );
    my @source        = qw(ascii iso8859-1 cp1250);
    my @destiny       = qw(cp1047 cp37 posix-bc);
    my @ebcdic_sets   = qw(cp1047 cp37 posix-bc);
    my $str           = join( '', map( chr($_), 0x20 .. 0x7E ) );
                              &lt;----------this blank controlled by -kgba
    return unless ($str);
</pre>
<p>Blank lines have been introduced around the <b>my</b> and <b>use</b> sequences. What happened is that the default keyword list includes <b>my</b> and <b>use</b> but not <b>print</b> and <b>return</b>. So a continuous sequence of nine <b>my</b> and <b>use</b> statements was located. This number exceeds the default threshold of five, so blanks were placed before and after the entire group. Then, since there was also a subsequence of six <b>my</b> lines, a blank line was introduced to separate them.</p>
<p>Finer control over blank placement can be achieved by using the individual parameters rather than the <b>-kgb</b> flag. The individual controls are as follows.</p>
<p><b>-kgbl=s</b> or <b>--keyword-group-blanks-list=s</b>, where <b>s</b> is a quoted string, defines the set of keywords which will be formed into groups. The string is a space separated list of keywords. The default set is <b>s=&quot;use require local</b> <b>our my&quot;</b>, but any list of keywords may be used. Comment lines may also be included in a keyword group, even though they are not keywords. To include ordinary block comments, include the symbol <b>BC</b>. To include static block comments (which normally begin with '##'), include the symbol <b>SBC</b>.</p>
<p><b>-kgbs=s</b> or <b>--keyword-group-blanks-size=s</b>, where <b>s</b> is a string describing the number of consecutive keyword statements forming a group (Note: statements separated by blank lines in the input file are considered consecutive for purposes of this count). If <b>s</b> is an integer then it is the minimum number required for a group. A maximum value may also be given with the format <b>s=min.max</b>, where <b>min</b> is the minimum number and <b>max</b> is the maximum number, and the min and max values are separated by one or more dots. No groups will be found if the maximum is less than the minimum. The maximum is unlimited if not given. The default is <b>s=5</b>. Some examples:</p>

<pre>    s      min   max         number for group
    3      3     unlimited   3 or more
    1.1    1     1           1
    1..3   1     3           1 to 3
    1.0    1     0           (no match)
</pre>
<p>There is no really good default value for this parameter. If it is set too small, then an excessive number of blank lines may be generated. However, some users may prefer reducing the value somewhat below the default, perhaps to <b>s=3</b>.</p>
<p><b>-kgbb=n</b> or <b>--keyword-group-blanks-before=n</b> specifies whether a blank should appear before the first line of the group, as follows:</p>

<pre>   n=0 =&gt; (delete) an existing blank line will be removed
   n=1 =&gt; (stable) no change to the input file is made  [DEFAULT]
   n=2 =&gt; (insert) a blank line is introduced if possible
</pre>
<p><b>-kgba=n</b> or <b>--keyword-group-blanks-after=n</b> likewise specifies whether a blank should appear after the last line of the group, using the same scheme (0=delete, 1=stable, 2=insert).</p>
<p><b>-kgbi</b> or <b>--keyword-group-blanks-inside</b> controls the insertion of blank lines between the first and last statement of the entire group. If there is a continuous run of a single statement type with more than the minimum threshold number (as specified with <b>-kgbs=s</b>) then this switch causes a blank line be inserted between this subgroup and the others. In the example above this happened between the <b>use</b> and <b>my</b> statements.</p>
<p><b>-kgbd</b> or <b>--keyword-group-blanks-delete</b> controls the deletion of any blank lines that exist in the the group when it is first scanned. When statements are initially scanned, any existing blank lines are included in the collection. Any such original blank lines will be deleted before any other insertions are made when the parameter <b>-kgbd</b> is set. The default is not to do this, <b>-nkgbd</b>.</p>
<p><b>-kgbr=n</b> or <b>--keyword-group-blanks-repeat-count=n</b> specifies <b>n</b>, the maximum number of times this logic will be applied to any file. The special value <b>n=0</b> is the same as n=infinity which means it will be applied to an entire script [Default]. A value <b>n=1</b> could be used to make it apply just one time for example. This might be useful for adjusting just the <b>use</b> statements in the top part of a module for example.</p>
<p><b>-kgb</b> or <b>--keyword-group-blanks</b> is an abbreviation equivalent to setting <b>-kgbb=1 -kgba=1 -kgbi</b>. This turns on keyword group formatting with a set of default values.</p>
<p><b>-nkgb</b> or <b>--nokeyword-group-blanks</b> is equivalent to <b>-kgbb=0 -kgba</b> <b>nkgbi</b>. This flag turns off keyword group blank lines and is the default setting.</p>
<p>Here are a few notes about the functioning of this technique.</p>
<ul> <li>These parameters are probably more useful as part of a major code reformatting operation rather than as a routine formatting operation. <p>In particular, note that deleting old blank lines with <b>-kgbd</b> is an irreversible operation so it should be applied with care. Existing blank lines may be serving an important role in controlling vertical alignment.</p> </li> <li>Conflicts which arise among these <b>kgb*</b> parameters and other blank line controls are generally resolved by producing the maximum number of blank lines implied by any parameter. <p>For example, if the flags <b>--freeze-blank-lines</b>, or <b>--keep-old-blank-lines=2</b>, are set, then they have priority over any blank line deletion implied by the <b>-kgb</b> flags of this section, so no blank lines will be deleted.</p> <p>For another example, if a keyword group ends at a <b>sub</b> and the flag <b>kgba=0</b> requests no blank line there, but we also have <b>--blank-lines-before-subs=2</b>, then two blank lines will still be introduced before the sub.</p> </li> <li>The introduction of blank lines does not occur if it would conflict with other input controls or code validity. For example, a blank line will not be placed within a here-doc or within a section of code marked with format skipping comments. And in general, a blank line will only be introduced at the end of a group if the next statement is a line of code.</li> <li>The count which is used to determine the group size is not the number of lines but rather the total number of keywords which are found. Individual statements with a certain leading keyword may continue on multiple lines, but if any of these lines is nested more than one level deep then that group will be ended.</li> <li>The search for groups of lines with similar leading keywords is based on the input source, not the final formatted source. Consequently, if the source code is badly formatted, it would be best to make a first formatting pass without these options.</li>
</ul> <h3>Styles</h3>
<p>A style refers to a convenient collection of existing parameters.</p>
<dl> 
<dt><b>-gnu</b>, <b>--gnu-style</b></dt> 
<dd><b>-gnu</b> gives an approximation to the GNU Coding Standards (which do not apply to perl) as they are sometimes implemented. At present, this style overrides the default style with the following parameters:  <pre>    -lp -bl -noll -pt=2 -bt=2 -sbt=2 -icp
    </pre> <p>To use this style with <b>-xlp</b> (<b>--extended-line-up-parentheses</b>) instead of <b>-lp</b> (<b>--line-up-parentheses</b>) use <b>-gnu -xlp</b>.</p> </dd> 
<dt><b>-pbp</b>, <b>--perl-best-practices</b></dt> 
<dd><b>-pbp</b> is an abbreviation for the parameters in the book <b>Perl Best Practices</b> by Damian Conway:  <pre>    -l=78 -i=4 -ci=4 -st -se -vt=2 -cti=0 -pt=1 -bt=1 -sbt=1 -bbt=1
    -nsfs -nolq
    -wbb=&quot;% + - * / x != == &gt;= &lt;= =~ !~ &lt; &gt; | &amp; =
          **= += *= &amp;= &lt;&lt;= &amp;&amp;= -= /= |= &gt;&gt;= ||= //= .= %= ^= x=&quot;
    </pre> <p>Please note that this parameter set includes <b>-st</b> (<b>--standard-output</b>) and <b>-se</b> (<b>--standard-error-output</b>) flags, which make perltidy act as a filter on one file only. These can be overridden by placing <b>-nst</b> and/or <b>-nse</b> after the -pbp parameter.</p> <p>Also note that the value of continuation indentation, <b>-ci=4</b>, is equal to the value of the full indentation, <b>-i=4</b>. It is recommended that the either (1) the parameter <b>-ci=2</b> be used instead, or (2) the flag <b>-xci</b> be set. This will help show structure, particularly when there are ternary statements. The following snippet illustrates these options.</p>  <pre>    # perltidy -pbp
    $self-&gt;{_text} = (
         !$section        ? ''
        : $type eq 'item' ? &quot;the $section entry&quot;
        :                   &quot;the section on $section&quot;
        )
        . (
        $page
        ? ( $section ? ' in ' : '' ) . &quot;the $page_ext manpage&quot;
        : ' elsewhere in this document'
        );
    # perltidy -pbp -ci=2
    $self-&gt;{_text} = (
         !$section        ? ''
        : $type eq 'item' ? &quot;the $section entry&quot;
        :                   &quot;the section on $section&quot;
      )
      . (
        $page
        ? ( $section ? ' in ' : '' ) . &quot;the $page_ext manpage&quot;
        : ' elsewhere in this document'
      );
    # perltidy -pbp -xci
    $self-&gt;{_text} = (
         !$section        ? ''
        : $type eq 'item' ? &quot;the $section entry&quot;
        :                   &quot;the section on $section&quot;
        )
        . ( $page
            ? ( $section ? ' in ' : '' ) . &quot;the $page_ext manpage&quot;
            : ' elsewhere in this document'
        );
    </pre> <p>The <b>-xci</b> flag was developed after the <b>-pbp</b> parameters were published so you need to include it separately.</p> </dd> 
<dt><b>Making a file unreadable</b></dt> 
<dd>The goal of perltidy is to improve the readability of files, but there are two commands which have the opposite effect, <b>--mangle</b> and <b>--extrude</b>. They are actually merely aliases for combinations of other parameters. Both of these strip all possible whitespace, but leave comments and pod documents, so that they are essentially reversible. The difference between these is that <b>--mangle</b> puts the fewest possible line breaks in a script while <b>--extrude</b> puts the maximum possible. Note that these options do not provided any meaningful obfuscation, because perltidy can be used to reformat the files. They were originally developed to help test the tokenization logic of perltidy, but they have other uses. One use for <b>--mangle</b> is the following:  <pre>  perltidy --mangle myfile.pl -st | perltidy -o myfile.pl.new
    </pre> <p>This will form the maximum possible number of one-line blocks (see next section), and can sometimes help clean up a badly formatted script.</p> <p>A similar technique can be used with <b>--extrude</b> instead of <b>--mangle</b> to make the minimum number of one-line blocks.</p> <p>Another use for <b>--mangle</b> is to combine it with <b>--delete-all-comments (-dac)</b> to reduce the file size of a perl script.</p> </dd>
</dl> <h3>One-Line Blocks</h3>
<p>A one-line block is a block of code where the contents within the curly braces is short enough to fit on a single line. For example,</p>

<pre>    if ( -e $file ) { print &quot;'$file' exists\n&quot; }
</pre>
<p>The alternative, a block which spans multiple lines, is said to be a broken block. With few exceptions, perltidy retains existing one-line blocks, if it is possible within the line-length constraint, but it does not attempt to form new ones. In other words, perltidy will try to follow the input file regarding broken and unbroken blocks.</p>
<p>The main exception to this rule is that perltidy will attempt to form new one-line blocks following the keywords &quot;map&quot;, &quot;eval&quot;, and &quot;sort&quot;, &quot;eval&quot;, because these code blocks are often small and most clearly displayed in a single line. This behavior can be controlled with the flag <b>--one-line-block-exclusion-list</b> described below.</p>
<p>When the <b>cuddled-else</b> style is used, the default treatment of one-line blocks may interfere with the cuddled style. In this case, the default behavior may be changed with the flag <b>--cuddled-break-option=n</b> described elsewhere.</p>
<p>When an existing one-line block is longer than the maximum line length, and must therefore be broken into multiple lines, perltidy checks for and adds any optional terminating semicolon (unless the <b>-nasc</b> option is used) if the block is a code block.</p>
<dl> 
<dt><b>-olbxl=s</b>, <b>--one-line-block-exclusion-list=s</b></dt> 
<dd>As noted above, perltidy will, by default, attempt to create new one-line blocks for certain block types. This flag allows the user to prevent this behavior for the block types listed in the string <b>s</b>. The list <b>s</b> may include any of the words &quot;sort&quot;, &quot;map&quot;, &quot;grep&quot;, &quot;eval&quot;, or it may be &quot;*&quot; to indicate all of these. <p>So for example to prevent multiline <b>eval</b> blocks from becoming one-line blocks, the command would be <b>-olbxl='eval'</b>. In this case, existing one-line <b>eval</b> blocks will remain on one-line if possible, and existing multiline <b>eval</b> blocks will remain multiline blocks.</p> </dd> 
<dt><b>-olbn=n</b>, <b>--one-line-block-nesting=n</b></dt> 
<dd>Nested one-line blocks are lines with code blocks which themselves contain code blocks. For example, the following line is a nested one-line block.  <pre>         foreach (@list) { if ($_ eq $asked_for) { last } ++$found }
    </pre> <p>The default behavior is to break such lines into multiple lines, but this behavior can be controlled with this flag. The values of n are:</p>  <pre>  n=0 break nested one-line blocks into multiple lines [DEFAULT]
  n=1 stable: keep existing nested-one line blocks intact
    </pre> <p>For the above example, the default formatting (<b>-olbn=0</b>) is</p>  <pre>    foreach (@list) {
        if ( $_ eq $asked_for ) { last }
        ++$found;
    }
    </pre> <p>If the parameter <b>-olbn=1</b> is given, then the line will be left intact if it is a single line in the source, or it will be broken into multiple lines if it is broken in multiple lines in the source.</p> </dd> 
<dt><b>-olbs=n</b>, <b>--one-line-block-semicolons=n</b></dt> 
<dd>This flag controls the placement of semicolons at the end of one-line blocks. Semicolons are optional before a closing block brace, and frequently they are omitted at the end of a one-line block containing just a single statement. By default, perltidy follows the input file regarding these semicolons, but this behavior can be controlled by this flag. The values of n are:  <pre> n=0 remove terminal semicolons in single-statement one-line blocks
 n=1 stable; keep input terminal semicolons [DEFAULT ]
 n=2 add terminal semicolons in all one-line blocks
    </pre> <p>Note that the <b>n=2</b> option has no effect if adding semicolons is prohibited with the <b>-nasc</b> flag. Also not that while <b>n=2</b> adds missing semicolons to all one-line blocks, regardless of complexity, the <b>n=0</b> option only removes ending semicolons which terminate one-line blocks containing just one semicolon. So these two options are not exact inverses.</p> </dd> 
<dt><b>Forming new one-line blocks</b></dt> 
<dd>Sometimes it might be desirable to convert a script to have one-line blocks whenever possible. Although there is currently no flag for this, a simple workaround is to execute perltidy twice, once with the flag <b>--noadd-newlines</b> and then once again with normal parameters, like this:  <pre>     cat infile | perltidy -nanl | perltidy &gt;outfile
    </pre> <p>When executed on this snippet</p>  <pre>    if ( $? == -1 ) {
        die &quot;failed to execute: $!\n&quot;;
    }
    if ( $? == -1 ) {
        print &quot;Had enough.\n&quot;;
        die &quot;failed to execute: $!\n&quot;;
    }
    </pre> <p>the result is</p>  <pre>    if ( $? == -1 ) { die &quot;failed to execute: $!\n&quot;; }
    if ( $? == -1 ) {
        print &quot;Had enough.\n&quot;;
        die &quot;failed to execute: $!\n&quot;;
    }
    </pre> <p>This shows that blocks with a single statement become one-line blocks.</p> </dd> 
<dt><b>Breaking existing one-line blocks</b></dt> 
<dd>There is no automatic way to break existing long one-line blocks into multiple lines, but this can be accomplished by processing a script, or section of a script, with a short value of the parameter <b>maximum-line-length=n</b>. Then, when the script is reformatted again with the normal parameters, the blocks which were broken will remain broken (with the exceptions noted above). <p>Another trick for doing this for certain block types is to format one time with the <b>--cuddled-else</b> flag and <b>--cuddled-break-option=2</b>. Then format again with the normal parameters. This will break any one-line blocks which are involved in a cuddled-else style.</p> </dd>
</dl> <h3>Controlling Vertical Alignment</h3>
<p>Vertical alignment refers to lining up certain symbols in a list of consecutive similar lines to improve readability. For example, the &quot;fat commas&quot; are aligned in the following statement:</p>

<pre>        $data = $pkg-&gt;new(
            PeerAddr =&gt; join( &quot;.&quot;, @port[ 0 .. 3 ] ),
            PeerPort =&gt; $port[4] * 256 + $port[5],
            Proto    =&gt; 'tcp'
        );
</pre>
<p>Vertical alignment can be completely turned off using the <b>-novalign</b> flag mentioned below. However, vertical alignment can be forced to stop and restart by selectively introducing blank lines. For example, a blank has been inserted in the following code to keep somewhat similar things aligned.</p>

<pre>    %option_range = (
        'format'             =&gt; [ 'tidy', 'html', 'user' ],
        'output-line-ending' =&gt; [ 'dos',  'win',  'mac', 'unix' ],
        'character-encoding' =&gt; [ 'none', 'utf8' ],
        'block-brace-tightness'    =&gt; [ 0, 2 ],
        'brace-tightness'          =&gt; [ 0, 2 ],
        'paren-tightness'          =&gt; [ 0, 2 ],
        'square-bracket-tightness' =&gt; [ 0, 2 ],
    );
</pre>
<p>Vertical alignment is implemented by locally increasing an existing blank space to produce alignment with an adjacent line. It cannot occur if there is no blank space to increase. So if a particular space is removed by one of the existing controls then vertical alignment cannot occur. Likewise, if a space is added with one of the controls, then vertical alignment might occur.</p>
<p>For example,</p>

<pre>        # perltidy -nwls='=&gt;'
        $data = $pkg-&gt;new(
            PeerAddr=&gt; join( &quot;.&quot;, @port[ 0 .. 3 ] ),
            PeerPort=&gt; $port[4] * 256 + $port[5],
            Proto=&gt; 'tcp'
        );
</pre>
<dl> 
<dt><b>Completely turning off vertical alignment with -novalign</b></dt> 
<dd>The default is to use vertical alignment, but vertical alignment can be completely turned of with the <b>-novalign</b> flag. <p>A lower level of control of vertical alignment is possible with three parameters <b>-vc</b>, <b>-vsc</b>, and <b>-vbc</b>. These independently control alignment of code, side comments and block comments. They are described in the next section.</p> <p>The parameter <b>-valign</b> is in fact an alias for <b>-vc -vsc -vbc</b>, and its negative <b>-novalign</b> is an alias for <b>-nvc -nvsc -nvbc</b>.</p> </dd> 
<dt><b>Controlling code alignment with --valign-code or -vc</b></dt> 
<dd>The <b>-vc</b> flag enables alignment of code symbols such as <b>=</b>. The default is <b>-vc</b>. For detailed control of which symbols to align, see the <b>-valign-exclude-list</b> parameter below.</dd> 
<dt><b>Controlling side comment alignment with --valign-side-comments or -vsc</b></dt> 
<dd>The <b>-vsc</b> flag enables alignment of side comments and is enabled by default. If side comment alignment is disabled with <b>-nvsc</b> they will appear at a fixed space from the preceding code token. The default is <b>-vsc</b></dd> 
<dt><b>Controlling block comment alignment with --valign-block-comments or -vbc</b></dt> 
<dd>When <b>-vbc</b> is enabled, block comments can become aligned for example if one comment of a consecutive sequence of comments becomes outdented due a length in excess of the maximum line length. If this occurs, the entire group of comments will remain aligned and be outdented by the same amount. This coordinated alignment will not occur if <b>-nvbc</b> is set. The default is <b>-vbc</b>.</dd> 
<dt><b>Finer alignment control with --valign-exclusion-list=s or -vxl=s and --valign-inclusion-list=s or -vil=s</b></dt> 
<dd>More detailed control of alignment types is available with these two parameters. Most of the vertical alignments in typical programs occur at one of the tokens ',', '=', and '=&gt;', but many other alignments are possible and are given in the following list:  <pre>  = **= += *= &amp;= &lt;&lt;= &amp;&amp;= -= /= |= &gt;&gt;= ||= //= .= %= ^= x=
  { ( ? : , ; =&gt; &amp;&amp; || ~~ !~~ =~ !~ // &lt;=&gt; -&gt; q
  if unless and or err for foreach while until
    </pre> <p>These alignment types correspond to perl symbols, operators and keywords except for 'q', which refers to the special case of alignment in a 'use' statement of qw quotes and empty parens.</p> <p>They are all enabled by default, but they can be selectively disabled by including one or more of these tokens in the space-separated list <b>valign-exclusion-list=s</b>. For example, the following would prevent alignment at <b>=</b> and <b>if</b>:</p>  <pre>  --valign-exclusion-list='= if'
    </pre> <p>If it is simpler to specify only the token types which are to be aligned, then include the types which are to be aligned in the list of <b>--valign-inclusion-list</b>. In that case you may leave the <b>valign-exclusion-list</b> undefined, or use the special symbol <b>*</b> for the exclusion list. For example, the following parameters enable alignment only at commas and 'fat commas':</p>  <pre> --valign-inclusion-list=', =&gt;'
 --valign-exclusion-list='*'  ( this is optional and may be omitted )
    </pre> <p>These parameter lists should consist of space-separated tokens from the above list of possible alignment tokens, or a '*'. If an unrecognized token appears, it is simply ignored. And if a specific token is entered in both lists by mistake then the exclusion list has priority.</p> <p>The default values of these parameters enable all alignments and are equivalent to</p>  <pre>  --valign-exclusion-list=' '
  --valign-inclusion-list='*'
    </pre> <p>To illustrate, consider the following snippet with default formatting</p>  <pre>  # perltidy
  $co_description = ($color) ? 'bold cyan'  : '';           # descr
  $co_prompt      = ($color) ? 'bold green' : '';           # prompt
  $co_unused      = ($color) ? 'on_green'   : 'reverse';    # unused
    </pre> <p>To exclude all alignments except the equals (i.e., include only equals) we could use:</p>  <pre>  # perltidy -vil='='
  $co_description = ($color) ? 'bold cyan' : '';          # descr
  $co_prompt      = ($color) ? 'bold green' : '';         # prompt
  $co_unused      = ($color) ? 'on_green' : 'reverse';    # unused
    </pre> <p>To exclude only the equals we could use:</p>  <pre>  # perltidy -vxl='='
  $co_description = ($color) ? 'bold cyan' : '';     # descr
  $co_prompt = ($color) ? 'bold green' : '';         # prompt
  $co_unused = ($color) ? 'on_green' : 'reverse';    # unused
    </pre> <p>Notice in this last example that although only the equals alignment was excluded, the ternary alignments were also lost. This happens because the vertical aligner sweeps from left-to-right and usually stops if an important alignment cannot be made for some reason.</p> <p>But also notice that side comments remain aligned because their alignment is controlled separately with the parameter <b>--valign-side-comments</b> described above.</p> </dd> 
<dt><b>Aligning postfix unless and if with --valign-if-unless or -viu</b></dt> 
<dd>By default, postfix <b>if</b> terms align and postfix <b>unless</b> terms align, but separately. For example,  <pre>  # perltidy [DEFAULT]
  print &quot;Tried to add: @Resolve\n&quot; if ( @Resolve and !$Quiet );
  print &quot;Would need: @DepList\n&quot;   if ( @DepList and !$Quiet );
  print &quot;Output:\n&quot;                  unless $Quiet;
  print join( &quot;\n&quot;, @Output ) . &quot;\n&quot; unless $Quiet;
    </pre> <p>The <b>-viu</b> flag causes a postfix <b>unless</b> to be treated as if it were a postfix <b>if</b> for purposes of alignment, and thus they align:</p>  <pre>  # perltidy -viu
  print &quot;Tried to add: @Resolve\n&quot;   if ( @Resolve and !$Quiet );
  print &quot;Would need: @DepList\n&quot;     if ( @DepList and !$Quiet );
  print &quot;Output:\n&quot;                  unless $Quiet;
  print join( &quot;\n&quot;, @Output ) . &quot;\n&quot; unless $Quiet;
    </pre> </dd> 
<dt><b>Aligning signed numbers with --valign-signed-numbers or -vsn</b></dt> 
<dd>Setting <b>-vsn</b> causes columns of numbers containing both signed and unsigned values to have leading signs placed in their own column. For example:  <pre>    # perltidy -vsn
    my @correct = (
        [  123456.79,   86753090000.868,  11 ],
        [ -123456.79,  -86753090000.868, -11 ],
        [  123456.001,  80.080,           10 ],
        [ -123456.001, -80.080,           0 ],
        [  10.9,        10.9,             11 ],
    );
    </pre> <p>The default is <b>-vsn</b>. This can be turned off to get is strict left justification:</p>  <pre>    # perltidy -nvsn
    my @correct = (
        [ 123456.79,   86753090000.868,  11 ],
        [ -123456.79,  -86753090000.868, -11 ],
        [ 123456.001,  80.080,           10 ],
        [ -123456.001, -80.080,          0 ],
        [ 10.9,        10.9,             11 ],
    );
    </pre> <p>Some points regarding <b>-vsn</b> are:</p> </dd>
</dl> <ul> <li>This option works by inserting a single space ahead of unsigned numbers when possible. This is not done if it would require increasing the maximum width of a column.</li> <li>This option is mainly limited to lists of comma-separated numbers. For multiline lists of numbers, having trailing commas can sometimes improve the results. If missing, perltidy can add them for example with parameters <b>-wtc=b -atc</b>. See &quot;Adding and Deleting Commas&quot;.</li> <li>This option has a control parameter <b>--valign-signed-number-limit=N</b>, or <b>-vsnl=N</b>. This value controls formatting of very long columns of numbers and should not normally need to be changed. To see its purpose, consider a very long column of just unsigned numbers, say 1000 lines. If we add a single negative number, it is undesirable to move all of the other numbers over by one space. This could create many lines of file differences but not really improve the appearance when a local section of the table was viewed. The number <b>N</b> avoids this problem by not adding extra indentation to a run of more than <b>N</b> lines of unsigned numbers. The default value, <b>N=20</b>, is set to be a number of lines for which the ends of a long column of unsigned numbers are not normally both in view.</li>
</ul> 
<dl> 
<dt><b>Aligning assignment operators with --valign-wide-equals or -vwe</b></dt> 
<dd>The following assignment operators are aligned independently by default:  <pre>      = **= += *= &amp;= &lt;&lt;= &amp;&amp;= -= /= |= &gt;&gt;= ||= //= .= %= ^= x=
    </pre> <p>Setting <b>--valign-wide-equals</b>, or <b>-vwe</b>, causes them to be vertically aligned together with the trailing <b>=</b> all aligned. For example, here is the default formatting for some code with several of these operators:</p>  <pre>            $str .= SPACE x $total_pad_count;
            $str_len += $total_pad_count;
            $total_pad_count = 0;
            $str .= $rfields-&gt;[$j];
            $str_len += $rfield_lengths-&gt;[$j];
    </pre> <p>And here is the same code formatted with <b>-vme</b>:</p>  <pre>            # perltidy -vme
            $str             .= SPACE x $total_pad_count;
            $str_len         += $total_pad_count;
            $total_pad_count  = 0;
            $str             .= $rfields-&gt;[$j];
            $str_len         += $rfield_lengths-&gt;[$j];
    </pre> <p>This option was added for issue git #135 and can improve readability, but it is off by default to avoid changing existing formatting.</p> </dd>
</dl> <h3>Extended Syntax</h3>
<p>This section describes some parameters for dealing with extended syntax.</p>
<p>For another method of handling extended syntax see the section &quot;Skipping Selected Sections of Code&quot;.</p>
<p>Also note that the module <i>Perl::Tidy</i> supplies a pre-filter and post-filter capability. This requires calling the module from a separate program rather than through the binary <i>perltidy</i>.</p>
<dl> 
<dt><b>-xs</b>, <b>--extended-syntax</b></dt> 
<dd>This flag allows perltidy to handle certain common extensions to the standard syntax without complaint. <p>For example, without this flag a structure such as the following would generate a syntax error:</p>  <pre>    Method deposit( Num $amount) {
        $self-&gt;balance( $self-&gt;balance + $amount );
    }
    </pre> <p>This flag is enabled by default but it can be deactivated with <b>-nxs</b>. Probably the only reason to deactivate this flag is to generate more diagnostic messages when debugging a script.</p> </dd> 
<dt><b>-sal=s</b>, <b>--sub-alias-list=s</b></dt> 
<dd>This flag causes one or more words to be treated the same as if they were the keyword <b>sub</b>. The string <b>s</b> contains one or more alias words, separated by spaces or commas. <p>For example,</p>  <pre>        perltidy -sal='method fun _sub M4'
    </pre> <p>will cause the perltidy to treat the words 'method', 'fun', '_sub' and 'M4' the same as if they were 'sub'. Note that if the alias words are separated by spaces then the string of words should be placed in quotes.</p> <p>Note that several other parameters accept a list of keywords, including 'sub' (see &quot;Specifying Block Types&quot;). You do not need to include any sub aliases in these lists. Just include keyword 'sub' if you wish, and all aliases are automatically included.</p> </dd> 
<dt><b>-gal=s</b>, <b>--grep-alias-list=s</b></dt> 
<dd>This flag allows a code block following an external 'list operator' function to be formatted as if it followed one of the built-in keywords <b>grep</b>, <b>map</b> or <b>sort</b>. The string <b>s</b> contains the names of one or more such list operators, separated by spaces or commas. <p>By 'list operator' is meant a function which is invoked in the form</p>  <pre>      word {BLOCK} @list
    </pre> <p>Perltidy tries to keep code blocks for these functions intact, since they are usually short, and does not automatically break after the closing brace since a list may follow. It also does some special handling of continuation indentation.</p> <p>For example, the code block arguments to functions 'My_grep' and 'My_map' can be given formatting like 'grep' with</p>  <pre>        perltidy -gal='My_grep My_map'
    </pre> <p>By default, the following list operators in List::Util are automatically included:</p>  <pre>      all any first none notall reduce reductions
    </pre> <p>Any operators specified with <b>--grep-alias-list</b> are added to this list. The next parameter can be used to remove words from this default list.</p> </dd> 
<dt><b>-gaxl=s</b>, <b>--grep-alias-exclusion-list=s</b></dt> 
<dd>The <b>-gaxl=s</b> flag provides a method for removing any of the default list operators given above by listing them in the string <b>s</b>. To remove all of the default operators use <b>-gaxl='*'</b>.</dd> 
<dt><b>-uf=s</b>, <b>--use-feature=s</b></dt> 
<dd>This flag tells perltidy to allow or disallow the syntax associated a pragma in string <b>s</b>. The current possible settings are:</dd>
</dl> <ul> <li><b>--use-feature='class'</b>. This tells perltidy to recognized the special words <b>class</b>, <b>method</b>, <b>field</b>, and <b>ADJUST</b> as defined for this feature.</li> <li><b>--use-feature='noclass'</b>. This tells perltidy <b>not</b> to treat words <b>class</b>, <b>method</b>, <b>field</b>, <b>ADJUST</b> specially.</li> <li><b>Neither of these</b> (<b>--use-feature</b> not defined). This is the DEFAULT and recommended setting. In this case perltidy will try to automatically handle both the newer --use-feature 'class' syntax as well as some conflicting uses of some of these special words by existing modules.</li>
</ul> <p>Note that this parameter is independent of any <b>use feature</b> control lines within a script. Perltidy does not look for or read such control lines. This is because perltidy must be able to work on small chunks of code sent from an editor, so it cannot assume that such lines will be within the lines being formatted.</p> <dl> 
<dt><b>Working around problems with older version of Perl</b></dt> 
<dd>Perltidy contains a number of rules which help avoid known subtleties and problems with older versions of perl, and these rules always take priority over whatever formatting flags have been set. For example, perltidy will usually avoid starting a new line with a bareword, because this might cause problems if &quot;use strict&quot; is active. <p>There is no way to override these rules.</p> </dd>
</dl> <h3>Deleting and Extracting Pod or Comments</h3>
<dl> 
<dt><b>Deleting selected text</b></dt> 
<dd>Perltidy can selectively delete comments and/or pod documentation. The command <b>-dac</b> or <b>--delete-all-comments</b> will delete all comments <b>and</b> all pod documentation, leaving just code and any leading system control lines. <p>The command <b>-dp</b> or <b>--delete-pod</b> will remove all pod documentation (but not comments).</p> <p>Two commands which remove comments (but not pod) are: <b>-dbc</b> or <b>--delete-block-comments</b> and <b>-dsc</b> or <b>--delete-side-comments</b>. (Hanging side comments will be deleted with side comments here.)</p> <p>When side comments are deleted, any special control side comments for non-indenting braces will be retained unless they are deactivated with a <b>-nnib</b> flag.</p> <p>The negatives of these commands also work, and are the defaults. When block comments are deleted, any leading 'hash-bang' will be retained. Also, if the <b>-x</b> flag is used, any system commands before a leading hash-bang will be retained (even if they are in the form of comments).</p> </dd> 
<dt><b>Writing selected text to a file</b></dt> 
<dd>When perltidy writes a formatted text file, it has the ability to also send selected text to a file with a <i>.TEE</i> extension. This text can include comments and pod documentation. <p>The command <b>-tac</b> or <b>--tee-all-comments</b> will write all comments <b>and</b> all pod documentation.</p> <p>The command <b>-tp</b> or <b>--tee-pod</b> will write all pod documentation (but not comments).</p> <p>The commands which write comments (but not pod) are: <b>-tbc</b> or <b>--tee-block-comments</b> and <b>-tsc</b> or <b>--tee-side-comments</b>. (Hanging side comments will be written with side comments here.)</p> <p>The negatives of these commands also work, and are the defaults.</p> </dd>
</dl> <h3>The perltidyrc file</h3>
<dl> 
<dt><b>Using a </b><b><i>.perltidyrc</i></b><b> command file</b></dt> 
<dd>If you use perltidy frequently, you probably won't be happy until you create a <i>.perltidyrc</i> file to avoid typing commonly-used parameters. Perltidy will first look in your current directory for a command file named <i>.perltidyrc</i>. If it does not find one, it will continue looking for one in other standard locations. <p>These other locations are system-dependent, and may be displayed with the command &quot;perltidy -dpro&quot;. Under Unix systems, it will first look for an environment variable <b>PERLTIDY</b>. Then it will look for a <i>.perltidyrc</i> file in the home directory, and then for a system-wide file <i>/usr/local/etc/perltidyrc</i>, and then it will look for <i>/etc/perltidyrc</i>. Note that these last two system-wide files do not have a leading dot. Further system-dependent information will be found in the INSTALL file distributed with perltidy.</p> <p>Under Windows, perltidy will also search for a configuration file named <i>perltidy.ini</i> since Windows does not allow files with a leading period (.). Use &quot;perltidy -dpro&quot; to see the possible locations for your system. An example might be <i>C:\Documents and Settings\All Users\perltidy.ini</i>.</p> <p>Another option is the use of the PERLTIDY environment variable. The method for setting environment variables depends upon the version of Windows that you are using.</p> <p>Under Windows NT / 2000 / XP the PERLTIDY environment variable can be placed in either the user section or the system section. The later makes the configuration file common to all users on the machine. Be sure to enter the full path of the configuration file in the value of the environment variable. Ex. PERLTIDY=C:\Documents and Settings\perltidy.ini</p> <p>The configuration file is free format, and simply a list of parameters, just as they would be entered on a command line. Any number of lines may be used, with any number of parameters per line, although it may be easiest to read with one parameter per line. Comment text begins with a #, and there must also be a space before the # for side comments. It is a good idea to put complex parameters in either single or double quotes.</p> <p>Here is an example of a <i>.perltidyrc</i> file:</p>  <pre>  # This is a simple of a .perltidyrc configuration file
  # This implements a highly spaced style
  -se    # errors to standard error output
  -w     # show all warnings
  -bl    # braces on new lines
  -pt=0  # parens not tight at all
  -bt=0  # braces not tight
  -sbt=0 # square brackets not tight
    </pre> <p>The parameters in the <i>.perltidyrc</i> file are installed first, so any parameters given on the command line will have priority over them.</p> <p>To avoid confusion, perltidy ignores any command in the .perltidyrc file which would cause some kind of dump and an exit. These include:</p>  <pre> -h -v -ddf -dln -dop -dsn -dtt -dwls -dwrs -ss
    </pre> <p>There are several options may be helpful in debugging a <i>.perltidyrc</i> file:</p> </dd>
</dl> <ul> <li>A very helpful command is <b>--dump-profile</b> or <b>-dpro</b>. It writes a list of all configuration filenames tested to standard output, and if a file is found, it dumps the content to standard output before exiting. So, to find out where perltidy looks for its configuration files, and which one if any it selects, just enter  <pre>  perltidy -dpro
    </pre> </li> <li>It may be simplest to develop and test configuration files with alternative names, and invoke them with <b>-pro=filename</b> on the command line. Then rename the desired file to <i>.perltidyrc</i> when finished.</li> <li>The parameters in the <i>.perltidyrc</i> file can be switched off with the <b>-npro</b> option on the command line.</li> <li>Any parameter in the <i>.perltidyrc</i> file can be overridden with a replacement value on the command line. This is because the command line is processed after the <i>.perltidyrc</i> file.</li> <li>The commands <b>--dump-options</b>, <b>--dump-defaults</b>, <b>--dump-long-names</b>, and <b>--dump-short-names</b>, all described below, may all be helpful.</li>
</ul> 
<dl> 
<dt><b>Skipping a line with an unknown parameter</b></dt> 
<dd>Versions of perltidy greater than 20240511 have an option to filter unrecognized parameters from a perltidy command file. If a line in the file begins with <b>three dashes</b> followed by a parameter name (rather than one or two), then the line will be removed if the parameter is unknown. Otherwise, a dash will be removed to make the line valid. This option was added to allow a single command file to be used during the transition to a new version of perltidy.</dd> 
<dt><b>Creating a new abbreviation</b></dt> 
<dd>A special notation is available for use in a <i>.perltidyrc</i> file for creating an abbreviation for a group of options. This can be used to create a shorthand for one or more styles which are frequently, but not always, used. The notation is to group the options within curly braces which are preceded by the name of the alias (without leading dashes), like this:  <pre>        newword {
        -opt1
        -opt2
        }
    </pre> <p>where <b>newword</b> is the abbreviation, and <b>opt1</b>, etc, are existing parameters <i>or other abbreviations</i>. The main syntax requirement is that the new abbreviation along with its opening curly brace must begin on a new line. Space before and after the curly braces is optional.</p> <p>For a specific example, the following line</p>  <pre>  oneliner { --maximum-line-length=0 --noadd-newlines --noadd-terminal-newline}
    </pre> <p>or equivalently with abbreviations</p>  <pre>  oneliner { -l=0 -nanl -natnl }
    </pre> <p>could be placed in a <i>.perltidyrc</i> file to temporarily override the maximum line length with a large value, to temporarily prevent new line breaks from being added, and to prevent an extra newline character from being added the file. All other settings in the <i>.perltidyrc</i> file still apply. Thus it provides a way to format a long 'one liner' when perltidy is invoked with</p>  <pre>        perltidy --oneliner ...
    </pre> <p>(Either &quot;-oneliner&quot; or &quot;--oneliner&quot; may be used).</p> </dd> 
<dt>Skipping leading non-perl commands with <b>-x</b> or <b>--look-for-hash-bang</b></dt> 
<dd>If your script has leading lines of system commands or other text which are not valid perl code, and which are separated from the start of the perl code by a &quot;hash-bang&quot; line, ( a line of the form &quot;#!...perl&quot; ), you must use the <b>-x</b> flag to tell perltidy not to parse and format any lines before the &quot;hash-bang&quot; line. This option also invokes perl with a -x flag when checking the syntax. This option was originally added to allow perltidy to parse interactive VMS scripts, but it should be used for any script which is normally invoked with &quot;perl -x&quot;. <p>Please note: do not use this flag unless you are sure your script needs it. Parsing errors can occur if it does not have a hash-bang, or, for example, if the actual first hash-bang is in a here-doc. In that case a parsing error will occur because the tokenization will begin in the middle of the here-doc.</p> </dd>
</dl> <h3>Debugging perltidy input</h3>
<dl> 
<dt>The <b>--dump-...</b> parameters</dt> 
<dd>The following flags are available for debugging. Note that all commands named <b>--dump-...</b> will simply write some requested information to standard output and then immediately exit. <p><b>--dump-cuddled-block-list</b> or <b>-dcbl</b> will dump to standard output the internal hash of cuddled block types created by a <b>--cuddled-block-list</b> input string.</p> <p><b>--dump-defaults</b> or <b>-ddf</b> will write the default option set to standard output and quit</p> <p><b>--dump-integer-option-range</b> or <b>-dior</b> will write a list of comma-separated values. Each line contains the name of an integer option along with its minimum, maximum, and default values.</p> <p><b>--dump-profile</b> or <b>-dpro</b> will write the name of the current configuration file and its contents to standard output and quit.</p> <p><b>--dump-options</b> or <b>-dop</b> will write current option set to standard output and quit.</p> <p><b>--dump-long-names</b> or <b>-dln</b> will write all command line long names (passed to Get_options) to standard output and quit.</p> <p><b>--dump-short-names</b> or <b>-dsn</b> will write all command line short names to standard output and quit.</p> <p><b>--dump-token-types</b> or <b>-dtt</b> will write a list of all token types to standard output and quit.</p> <p><b>--dump-want-left-space</b> or <b>-dwls</b> will write the hash %want_left_space to standard output and quit. See the section on controlling whitespace around tokens.</p> <p><b>--dump-want-right-space</b> or <b>-dwrs</b> will write the hash %want_right_space to standard output and quit. See the section on controlling whitespace around tokens.</p> <p>See &quot;Analyzing Code&quot; for additional <b>--dump-</b> parameters.</p> </dd> 
<dt><b>Other parameters related to processing</b></dt> 
<dd><b>--no-memoize</b> or <b>-nmem</b> will turn of memoizing. Memoization can reduce run time when running perltidy repeatedly in a single process. It is on by default but can be deactivated for testing with <b>-nmem</b>. <p><b>--no-timestamp</b> or <b>-nts</b> will eliminate any time stamps in output files to prevent differences in dates from causing test installation scripts to fail. There are just a couple of places where timestamps normally occur. One is in the headers of html files, and another is when the <b>-cscw</b> option is selected. The default is to allow timestamps (<b>--timestamp</b> or <b>-ts</b>).</p> <p><b>--file-size-order</b> or <b>-fso</b> will cause files to be processed in order of increasing size, when multiple files are being processed. This is particularly useful during program development, when large numbers of files with varying sizes are processed, because it can reduce virtual memory usage. This is the default and can be deactivated with <b>-nfso</b>.</p> <p><b>--maximum-file-size-mb=n</b> or <b>-maxfs=n</b> specifies the maximum file size in megabytes that perltidy will attempt to format. This parameter is provided to avoid causing system problems by accidentally attempting to format an extremely large data file. Most perl scripts are less than about 2 MB in size. The integer <b>n</b> has a default value of 10, so perltidy will skip formatting files which have a size greater than 10 MB. The command to increase the limit to 20 MB for example would be</p>  <pre>  perltidy -maxfs=20
    </pre> <p>This length test is applied to named files before they are read into memory. It is applied to files arriving from standard input after they are read into memory. It is not applied to character strings arriving by a call to the Perl::Tidy module.</p> </dd> 
<dt><b>Controls for when to stop processing</b></dt> 
<dd><b>--maximum-level-errors=n</b> or <b>-maxle=n</b> specifies the maximum number of indentation level errors are allowed before perltidy skips formatting and just outputs a file verbatim. The default is <b>n=1</b>. This means that if the final indentation of a script differs from the starting indentation by more than 1 levels, the file will be output verbatim. To avoid formatting if there are any indentation level errors use -maxle=0. To skip this check you can either set n equal to a large number, such as <b>n=100</b>, or set <b>n=-1</b>. <p>For example, the following script has level error of 3 and will be output verbatim</p>  <pre>    Input and default output:
    {{{
    perltidy -maxle=100
    {
        {
            {
    </pre> <p><b>--maximum-unexpected-errors=n</b> or <b>-maxue=n</b> specifies the maximum number of unexpected tokenization errors are allowed before formatting is skipped and a script is output verbatim. The intention is to avoid accidentally formatting a non-perl script, such as an html file for example. This check can be turned off by setting <b>n=0</b>.</p> <p>A recommended value is <b>n=3</b>. However, the default is <b>n=0</b> (skip this check) to avoid causing problems with scripts which have extended syntaxes.</p> </dd> 
<dt><b>Handling errors in options which take integer values</b></dt> 
<dd>Many of the input parameters take integer values. Before processing begins, a check is made to see if any of these integer parameters exceed their valid ranges. The default behavior when a range is exceeded is to write a warning message and reset the value to its default setting. This default behavior can be changed with the parameter <b>--integer-range-check=n</b>, or <b>-irc=n</b>, as follows:  <pre>    n=0  skip check completely (for stress-testing perltidy only)
    n=1  reset bad values to defaults but do not issue a warning
    n=2  reset bad values to defaults and issue warning [DEFAULT]
    n=3  stop if any values are out of bounds
    </pre> <p>The values <b>n=0</b> and <b>n=1</b> are mainly useful for testing purposes.</p> </dd> 
<dt><b>Debugging perltidy tokenization</b></dt> 
<dd><b>-DEBUG, -D</b> will write a file with extension <i>.DEBUG</i> for each input file showing the tokenization of all lines of code. This can produce a lot of output and is mainly useful for debugging tokenization issues during perltidy development.</dd>
</dl> <h3>Analyzing Code</h3>
<p>Perltidy reports any obvious issues that are found during formatting, such as unbalanced braces. But several parameters are available for making certain additional checks for issues which might be of interest to a programmer. These parameters fall into two categories as indicated by their prefix, <b>--dump-</b> or <b>--warn-</b>:</p>
<ul> <li>The <b>--dump-</b> parameters read a file, write information to the standard output, and then exit without doing any formatting.</li> <li>The <b>--warn-</b> parameters, on the other hand, cause perltidy to function normally but issue warnings to the error output when certain conditions are encountered.</li>
</ul>
<p>Some of these have associated control parameters.</p>
<dl> 
<dt><b>Use --dump-block-summary to make a table of information on code blocks</b></dt> 
<dd>A table listing information about the blocks of code in a file can be made with <b>--dump-block-summary</b>, or <b>-dbs</b>. This causes perltidy to read and parse the file, write a table of comma-separated values for selected code blocks to the standard output, and then exit. This parameter must be on the command line, not in a <i>.perlticyrc</i> file, and it requires a single file name on the command line. For example  <pre>   perltidy -dbs somefile.pl &gt;blocks.csv
    </pre> <p>produces an output file <i>blocks.csv</i> whose lines hold these parameters:</p>  <pre>  filename     - name of the file
  line         - line number of the opening brace of this block
  line_count   - number of lines between opening and closing braces
  code_lines   - number of lines excluding blanks, comments, and pod
  type         - block type (sub, for, foreach, ...)
  name         - block name if applicable (sub or asub name, label..)
  depth        - nesting depth of the opening block brace
  max_change   - change in depth to the most deeply nested code block
  block_count  - total number of code blocks nested in this block
  mccabe_count - McCabe complexity measure of this code block
    </pre> <p>This feature was developed to help identify complex sections of code as an aid in refactoring. The McCabe complexity measure follows the definition used by Perl::Critic. By default the table contains these values for subroutines, but the user may request them for any or all blocks of code or packages. For blocks which are loops nested within loops, a postfix '+' to the &quot;type&quot; is added to indicate possible code complexity. Although the table does not otherwise indicate which blocks are nested in other blocks, this can be determined by computing and comparing the block ending line numbers.</p> <p>For subroutines, the number of call arguments (args) is listed in parentheses in the &quot;type&quot; column. For example, sub(9) indicates a sub with 9 args. Subroutines whose arg count cannot easily be determined are indicated as sub(*). The count includes any leading object passed in a method call (such as <b>$self</b><b></b>).</p> <p>By default the table lists subroutines with more than 20 &quot;code_lines&quot;, but this can be changed with the following two parameters:</p> <p><b>--dump-block-minimum-lines=n</b>, or <b>-dbl=n</b>, where <b>n</b> is the minimum number of &quot;code_lines&quot; to be included. The default is <b>-n=20</b>. Note that &quot;code_lines&quot; is the number of lines excluding comments, blanks and pod.</p> <p><b>--dump-block-types=s</b>, or <b>-dbt=s</b>, where string <b>s</b> is a list of block types to be included. The type of a block is either the name of the perl builtin keyword for that block (such as <b>sub if elsif else for foreach ..</b>) or the word immediately before the opening brace. In addition, there are a few symbols for special block types, as follows:</p>  <pre>   if elsif else for foreach ... any keyword introducing a block
   sub  - any sub or anonymous sub
   asub - any anonymous sub
   *    - any block except nameless blocks
   +    - any nested inner block loop
   package - any package or class
   closure - any nameless block
   elsif3  - an if-elsif- chain with 3 or more elsif's (see below)
    </pre> <p>A chain of <b>if-elsif-...</b> blocks may be reported as a single line item by entering the word <b>elsif</b> with an appended integer, as indicated by the last item in this list. The integer indicates the number of <b>elsif</b> blocks required for a chain to be reported. If you use this, you may want to also use <b>-dbl=n</b>, with a smaller number of lines <b>n</b> than the default.</p> <p>In addition, specific block loop types which are nested in other loops can be selected by adding a <b>+</b> after the block name. (Nested loops are sometimes good candidates for restructuring).</p> <p>The default is <b>-dbt='sub'</b>.</p> <p>In the following examples a table &quot;block.csv&quot; is created for a file &quot;somefile.pl&quot;:</p> </dd>
</dl> <ul> <li>This selects both &quot;subs&quot; and &quot;packages&quot; which have 20 or more lines of code. This can be useful in code which contains multiple packages.  <pre>    perltidy -dbs -dbt='sub package' somefile.pl &gt;blocks.csv
    </pre> </li> <li>This selects block types &quot;sub for foreach while&quot; with 10 or more code lines.  <pre>    perltidy -dbs -dbl=10 -dbt='sub for foreach while' somefile.pl &gt;blocks.csv
    </pre> </li> <li>This selects blocks with 2 or more code lines which are type &quot;sub&quot; or which are inner loops.  <pre>    perltidy -dbs -dbl=2 -dbt='sub +' somefile.pl &gt;blocks.csv
    </pre> </li> <li>This selects every block and package.  <pre>    perltidy -dbs -dbl=1 -dbt='* closure' somefile.pl &gt;blocks.csv
    </pre> </li> <li>This selects every if-chain which contains 2 or more &quot;elsif&quot; blocks:  <pre>    perltidy -dbs -dbl=1 -dbt='elsif2' somefile.pl &gt;blocks.csv
    </pre> </li> <li>This selects every &quot;while&quot; block with 6 or more code lines  <pre>    perltidy -dbs -dbt=while -dbl=6 somfile.pl &gt;while.csv
    </pre> </li>
</ul> 
<dl> 
<dt><b>Use --dump-unusual-variables to find unused, reused, and certain other variables of interest</b></dt> 
<dd>Variables with certain properties of interest to a programmer can be listed with <b>--dump-unusual-variables</b> or <b>-duv</b>. This parameter must be on the command line, along with a single file name. It causes perltidy to scan the file for certain variable types, write any found to the standard output, and then immediately exit without doing any formatting. For example  <pre>    perltidy -duv somefile.pl &gt;vars.txt
    </pre> <p>produces a file with lines which look something like</p>  <pre>    1778:u: my $input_file
    6089:r: my $j: reused - see line 6076
    </pre> <p>The values on the line are separated by colons and have the following meaning:</p>  <pre>    line number   - the number of the line of the input file
    issue         - a single letter indicating the issue, see below
    variable name - the name of the variable, preceded by a keyword
    note          - an optional note referring to another line
    </pre> <p>If there are a large number of issues it can be convenient to read the file into a spreadsheet.</p> <p>The checks are made for variables introduced by the keywords <b>my</b>, <b>state</b>, and <b>our</b>, along with variables defined with <b>use vars</b> and <b>use constant</b>. It is a good idea to also set <b>use strict</b> in a script so that Perl itself can find issues with variables which appear in a script without one of these methods.</p> <p>The types of checks which are made are identified in the output with one of the letters <b>r</b>, <b>s</b>, <b>p</b>, <b>u</b>, and <b>c</b> as follows:</p> </dd>
</dl> <dl> 
<dt><b>r: reused variable name</b></dt> 
<dd>These are variables which are re-declared in the scope of a variable with the identical name. This can be confusing, perhaps not when the code is first written, but possibly later during maintenance work. For example, this can make it difficult to locate the correct variable with an editor when changes are being made. This issue can be avoided by renaming one of the conflicting variables. Note that this is similar to the <b>Perl::Critic</b> policy <b>Variables::ProhibitReusedNames</b>.</dd> 
<dt><b>s: sigil change but reused bareword</b></dt> 
<dd>These are variables which have the same bareword name but a different sigil (<b>$</b>, <b>@</b>, or <b>%</b>) as another variable in the same scope. For example, this occurs if variables <b>$data</b><b></b> and <b></b><b>%data</b><b></b> share the same scope. This can also be confusing for the reasons mentioned above and can be avoided by renaming one of the variables.</dd> 
<dt><b>p: package-crossing variables</b></dt> 
<dd>These are lexical variables which are declared in one package and still visible in subroutines of a different package in the same file. This can be confusing, and it might cause the program to run differently, or fail, if the the packages were ever split into separate files. This issue can usually be avoided by placing code in block braces of some type. For example, this issue is often found in test code and can sometimes be fixed by using the structure  <pre>    main();
    sub main { #&lt;&lt;&lt;
    ## old main code goes here
    }
    </pre> <p>The <b>non-indenting-braces</b> side comment &quot;#&lt;&lt;&lt;&quot; is not required but will keep the indentation of the old code unchanged.</p> <p>This check is only applied to package statements which are not enclosed in block braces in order avoid warnings at temporary package changes.</p> </dd> 
<dt><b>u: unused variables</b></dt> 
<dd>These are lexical variables declared with &quot;my&quot; or &quot;state&quot; (but not &quot;our&quot;) and not referenced again within their scope. Calling them <b>unused</b> is convenient but not really accurate; this is a &quot;gray area&quot; for a program. There are some good reasons for having such variables. For example, they might occur in a list of values provided by another routine or data structure, and therefore must be listed, even though they might not be referenced again. Having such variables can make them immediately available for future development and debugging, and can be beneficial for program clarity. <p><b>But</b> sometimes they can occur due to being orphaned by a coding change, due to a misspelling, or by having an unintentional preceding &quot;my&quot;. So it is worth reviewing them, especially for new code. Here is an example of an unused variable in a script located with this method:</p>  <pre>   BEGIN { my $string = &quot;&quot; }
   ...
   $string .= &quot;ok&quot;;
    </pre> <p>This looks nice at first glance, but the scope of the &quot;my&quot; declaration is limited to the surrounding braces, so it is not the same variable as the other $string and must therefore be reported as unused. This particular problem would have also been caught by perl if the author had used &quot;strict&quot;.</p> </dd> 
<dt><b>c: unused constants</b></dt> 
<dd>These are names which are declared with a &quot;use constant&quot; and a reference was not seen again within their package. They might be needed by an external package, or a set of standard definitions, or available for future development. And in some unusual cases a reference may have been missed by perltidy. But they might also be unused remnants from code development, or due to a misspelling, so it can be worthwhile reviewing them.</dd>
</dl> <p><b>Exception</b>: The following <b>our</b> variables are exempt from warnings: <b>$VERSION</b><b></b>, <b></b><b>@EXPORT</b><b></b>, <b></b><b>@EXPORT_OK</b><b></b>, <b></b><b>%EXPORT_TAGS</b><b></b>, <b></b><b>@ISA</b><b>, </b><b>$AUTOLOAD</b><b></b>.</p> <dl> 
<dt><b>Use --warn-variable-types to warn about certain variable types</b></dt> 
<dd>The flag <b>--warn-variable-types=string</b>, or <b>-wvt=string</b>, is the <b>--warn</b> counterpart to <b>--dump-unusual-variables</b>, and can be used to produce a warning message if certain of the above variable types are encountered during formatting. All possible variable warnings may be requested with <b>-wvt='*'</b> or <b>-wvt=1</b>. <p>For example,</p>  <pre>   perltidy -wvt='*' somefile.pl
    </pre> <p>The default is not to do any of these checks, and it can also be indicated with <b>-wvt=0</b>.</p> <p>To restrict the check to a specific set warnings, set the input <b>string</b> to be a space-separated or comma-separated list of the letters associated with the types of variables to be checked. For example:</p>  <pre>   perltidy -wvt='s r' somefile.pl
    </pre> <p>will process <i>somefile.pl</i> normally but issue a warning if either of the issues <b>s</b> or <b>r</b>, described above, are encountered.</p> <p>A companion flag, <b>--warn-variable-exclusion-list=string</b>, or <b>-wvxl=string</b>, can be used to skip warning checks for a list of variable names. A leading and/or trailing '*' may be placed on any of these variable names to allow a partial match.</p> <p>For example,</p>  <pre>   perltidy -wvt=1 -wvxl='$self $class *_unused'  somefile.pl
    </pre> <p>will do all possible checks but not report any warnings for variables $self, $class, and for example $value_unused.</p> <p>This partial match option provides a way to trigger a warning message when a new unused variable is detected in a script. This can be accomplished by adding a unique suffix to the names of existing unused variables, such as &quot;_unused&quot;. This suffix is then added to the exclusion list.</p> <p>As a specific example, consider the following line which is part of some debug code which only references the latter three variables (but might someday need to reference the package variable too).</p>  <pre>    my ( $package_uu, $filename, $line, $subroutine ) = caller();
    </pre> <p>The unused variable, $package_uu, has been specially marked with suffix &quot;_uu&quot;. No type <b>u</b> (unused variable) warning will be produced provided that this wildcard suffix is in the exclusion list:</p>  <pre>    -wvxl='*_uu'
    </pre> </dd> 
<dt><b>Use --dump-unique-keys</b> to help locate misspelled hash keys</dt> 
<dd>The parameter <b>--dump-unique-keys</b>, or <b>-duk</b>, dumps a list of hash keys which appear to be used just once, and do not appear among the quoted strings in a file. For example:  <pre>   perltidy -duk File.pm &gt;output.txt
    </pre> <p>The lines in the output file list each unique key and its line number. Typically, most of the listed keys listed will be perfectly valid keys needed, for example, for communication with other modules or for future development. But the list might also include something unexpected, such as a misspelled key.</p> <p>A program &quot;dump_unique_keys.pl&quot; at &lt;https://github.com/perltidy/perltidy/tree/master/examples&gt; can run perltidy with <b>-duk</b> on multiple files, and then remove any common keys from the list.</p> </dd> 
<dt><b>Use --dump-mixed-call-parens to find functions called both with and without parens</b></dt> 
<dd>The parameter <b>--dump-mixed-call-parens</b>, or <b>-dmcp</b>, provides information on the use of call parens within a program. It produces a list of keywords and sub names which occur both both with and without parens. In other words, with a mixed style. This might be useful if one is working to standardize the call style for some particular keyword or function. For example,  <pre>   perltidy -dmcp somefile.pl &gt;output.txt
    </pre> <p>will analyze the text of <i>somefile.pl</i>, write the results to <i>output.txt</i>, and then immediately exit (like all <b>dump-</b> parameters).</p> <p>The output shows a list of operators and the number of times they were used with parens and the number of times without parens. For example, here is a small section of the output from one file in a past Perl distribution:</p>  <pre>    k:length:17:9
    k:open:30:9
    k:pop:3:4
    </pre> <p>The first line shows that the &quot;length&quot; function occurs 17 times with parens and 9 times without parens. The 'k' indicates that &quot;length&quot; is a Perl builtin keyword ('U' would mean user-defined sub, and 'w' would mean unknown bareword). So from this partial output we see that the author had a preference for parens around the args of &quot;length&quot; and &quot;open&quot;, whereas &quot;pop&quot; was about equally likely to have parens as not.</p> <p>More detailed information can be obtained with the parameters described in the next section.</p> </dd> 
<dt><b>Use --want-call-parens=s and --nowant-call-parens=s to warn about specific missing or extra call parens</b></dt> 
<dd>The parameter <b>--want-call-parens=s</b>, or <b>-wcp=s</b>, can be used to to produce a warning message if call parens are missing from selected functions. Likewise, <b>--nowant-call-parens=s</b>, or <b>-nwcp=s</b>, can warn if call parens exist for selected functions. When either of these parameters are set, perltidy will report any discrepancies from the requested style in its error output. <p>Before using either of these parameters, it may be helpful to first use <b>--dump-mixed-call-parens=s</b>, described in the previous section, to get an overview of the existing paren usage in a file.</p> <p>The string arguments <b>s</b> are space-separated lists of the names of the functions to be checked. The function names may be builtin keywords or user-defined subs. They may not include a package prefix or sigil. To illustrate,</p>  <pre>   perltidy -wcp='length open' -nwcp='pop'   somefile.pl
    </pre> <p>means that the builtin functions &quot;length&quot; and &quot;open&quot; should have parens around their call args but &quot;pop&quot; should not. The error output might contain lines such as:</p>  <pre>    2314:open FD_TO_CLOSE: no call parens
    3652:pop (: has call parens
    3783:length $DB: no call parens
    ...
    </pre> <p>For builtin keywords which have both a block form and a trailing modifier form, such as &quot;if&quot;, only the trailing modifier form will be checked since parens are mandatory for the block form.</p> <p>The symbol <b>&amp;</b> may entered instead of a function name to mean all user-defined subs not explicitly listed. So the compact expression</p>  <pre>   perltidy -wcp='&amp;' somefile.pl
    </pre> <p>means that calls to all user-defined subs in the file being processed should have their call arguments enclosed in parens.</p> <p>Perltidy does not have the ability to add or delete call parens because it is difficult to automate, so changes must be made manually. When adding or removing parentheses, it is essential to pay attention to operator precedence issues. For example, if the parens in the following statement are removed, then &quot;||&quot; must be changed to &quot;or&quot;:</p>  <pre>    open( IN, &quot;&lt;&quot;, $infile ) || die(&quot;cannot open $infile:$!\n&quot;);
    </pre> <p>Otherwise, the &quot;||&quot; will operate on $infile rather than the return value of &quot;open&quot;.</p> </dd> 
<dt><b>Use --dump-mismatched-args to find function calls with args not matching sub declarations</b></dt> 
<dd>The parameter <b>--dump-mismatched-args</b>, or <b>-dma</b>, causes perltidy to examine the definitions of subroutines in a file, and calls to those subs, and report certain differences. Like all <b>--dump</b> commands, it writes its report to standard output and exits immediately. For example  <pre>    perltidy -dma somefile.pl &gt;results.txt
    </pre> <p>Four types of issues are reported, types <b>a</b>, <b>o</b>, <b>u</b>, and <b>i</b>:</p> </dd>
</dl> <dl> 
<dt><b>a:</b> calls made to a sub both with and without the <b>arrow</b> operator</dt> 
<dd>For example the following two lines would be reported as a mismatch:  <pre>     Fault();
    </pre> <p>and</p>  <pre>     $self-&gt;Fault();
    </pre> <p>This may or may not be an error, but it is worth checking. It might become an error in the future if sub &quot;Fault&quot; starts to access $self.</p> </dd> 
<dt><b>o:</b> (<b>overcount</b>): the number of call args exceeds the expected number.</dt> 
 
<dt><b>u:</b> (<b>undercount</b>): the number of call args is less than the expected number.</dt> 
<dd>For example  <pre>     sub gnab_gib {
         my $self=shift;
         my ($v1,$v2)=@_;
         ...
     }
     $self-&gt;gnab_gib(42);
    </pre> <p>In this case, the sub is expecting a total of three args ($self, $v1, and $v2) but only receives two ($self and 42), so an undercount is reported. This is not necessarily an error because the sub may allow for this possibility, but it is worth checking.</p> <p>Although it is not possible to automatically determine which sub args are optional, if optional sub args are enclosed in an extra set of parentheses, perltidy will take this a signal that they are optional and not issue a warning. So if the above example is written as</p>  <pre>    sub gnab_gib {
        my $self = shift;
        my ( $v1, ($v2) ) = @_;  # &lt;-- $v2 is optional
        ...;
    }
    </pre> <p>then perltidy will consider that the second arg is optional and not issue a warning for:</p>  <pre>    $self-&gt;gnab_gib(42);
    </pre> <p>For multiple default call args, place one set of parens around them all. Some examples:</p>  <pre>    my ( ($v1) ) = @_;              # &lt;-- $v1 is optional
    my ( $v1, ( $v2, $v3 ) ) = @_;  # &lt;-- $v2, $v3 are optional
    </pre> </dd> 
<dt><b>i:</b> <b>indeterminate:</b> a specific number of expected args for a sub could not be determined, but it is called with a specific number. This issue is reported for the <b>--dump-</b> option but not the <b>--warn-</b> option.</dt> 

</dl> <p><b>Notes and Limitations:</b></p>
<ul> <li>This option works best for subs which unpack call args in an orderly manner near the beginning of the sub from @_ and/or with &quot;shift&quot; operations. It will also work for direct access to specific elements of the @_ array. However if the coding for arg extraction is complex then the number of sub args will be considered indeterminate and a count cannot be checked.</li> <li>Sub calls made without parentheses around the args are not checked.</li> <li>Anonymous subs and lexical subs (introduced with &quot;my&quot;) are not checked.</li> <li>Only calls which appear to be to subs defined within the file being processed are checked. But note that a file may contain multiple packages.</li>
</ul> 
<dl> 
<dt><b>Use --warn-mismatched-args to produce a warning for function calls with args not matching sub declarations</b>.</dt> 
<dd>This is similar to the <b>-dump</b> parameter described above except that any mismatches are reported in the error file and otherwise formatting continues normally. The basic usage is  <pre>    perltidy -wma somefile.pl
    </pre> <p>Several companion controls are available to avoid unwanted error messages:</p> </dd>
</dl> <ul> <li><b>--warn-mismatched-arg-types=s</b>, or <b>-wmat=s</b>, can be used to select specific tests, type <b>a</b> (arrow test) or <b>o</b> (overcounts) or <b>u</b> (undercounts). All checks may be requested with <b>-wmat='*'</b> or <b>-wmat=1</b>. This is the default. <p>To restrict the check to a specific warning type, set the string equal to the letter of that warning, any <b>a</b>, <b>o</b>, or <b>u</b>. For example</p>  <pre>   perltidy -wmat='a o' somefile.pl
    </pre> <p>will format <i>somefile.pl</i> and report any arrow-type mismatches and overcount mismatches, but will skip undercount mismatches.</p> </li> <li><b>--warn-mismatched-arg-exclusion-list</b>, or <b>-wmaxl=string</b>, can be given to skip the warning checks for a list of subroutine names, entered as a quoted string of space- or comma-separated names, without a package prefix. All subs with those names will be skipped, regardless of package. A leading and/or trailing <b>*</b> on a name may be used to indicate a partial string match.</li> <li><b>--warn-mismatched-arg-undercount-cutoff=n</b>, or <b>-wmauc=n</b>, can be used to avoid <b>undercount</b> warnings when the expected number of args is less than <b>n</b>. Please note that this number <b>n</b> is the number of args from the point of view of the sub definition, so an object like $self passed with an arrow operator counts as one arg. <p>The default value is <b>n=4</b>. This has been found to allow most programs to pass without warnings, but it should be reduced if possible for better error checking. The minimum possible value of <b>n</b> needed to avoid triggering an error for a program can be determined by running with <b>-wma -wmauc=0</b>. If there are undercount errors, a note at the bottom of the error output indicates the value of <b>n</b> required to avoid reporting them.</p> <p>As noted above for the parameter <b>--dump-mismatched-args</b>, if optional call args are enclosed in separate parentheses, then perltidy will recognize them as optional args and avoid needless warnings. If this method is used, then <b>-wmauc=0</b> should be used for maximal checking.</p> </li> <li><b>--warn-mismatched-arg-overcount-cutoff=n</b>, or <b>-wmaoc=n</b>, can be used to avoid <b>overcount</b> warnings when the expected number of args is less than <b>n</b>. The default value is <b>n=1</b>. This avoids warning messages for subroutines which are dummy placeholders for possible expansion.</li>
</ul> <p>To illustrate these controls,</p>

<pre>   perltidy -wma -wmat='o u' -wmaxl='new old' -wmauc=2 somefile.pl
</pre>
<p>means format <i>somefile.pl</i> as usual and check for mismatched overcounts and undercounts but not arrows. Skip checking for any sub named &quot;new&quot; or &quot;old&quot;, and only warn of undercounts for subs expecting more than 2 args.</p> <dl> 
<dt><b>Use --dump-mismatched-returns</b> to find function calls where the number of requested values may disagree with sub return statements</dt> 
<dd>The parameter <b>--dump-mismatched-returns</b>, or <b>-dmr</b>, examines the return side of sub call statements. Like all <b>--dump</b> commands, it writes its report to standard output and exits immediately. For example  <pre>    perltidy -dmr somefile.pl &gt;results.txt
    </pre> <p>The following types of issues are reported:</p> </dd>
</dl> <dl> 
<dt><b>x:</b> calls requesting an array from a sub with no return statements.</dt> 
 
<dt><b>y:</b> calls requesting a scalar from a sub with no return statements.</dt> 
 
<dt><b>o:</b> (<b>overwant</b>): calls requesting an array with a count which exceeds the maximum number returned by the sub.</dt> 
 
<dt><b>u:</b> (<b>underwant</b>): calls requesting an array with a count which is below the maximum and which does not match a number returned by the sub.</dt> 
 
<dt><b>s:</b> calls requesting a scalar from a sub which only returns two or more items.</dt> 

</dl> <p>These issue types are illustrated with the following code</p>

<pre>    sub macho {
        ...
        ( $name, $flags ); # 2 values but no 'return' statement
    }
    ( $name, $flags ) = macho();  # 'x' (want array, but no return)
    $name = macho();              # 'y' (want scalar but no return)
    sub wimp {
        ...;
        return ( $name, $flags );  # 2 values with 'return' statement
    }
    ( $name, $flags, $access) = wimp(); # 'o' (want array 3 &gt; 2)
    ($name) = wimp();                   # 'u' (want array 1 &lt; 2)
    $name   = wimp();  # 's' (want scalar but 2 values returned)
</pre>
<p>This analysis works by scanning all call statements and all sub return statements, and comparing the the number of items wanted with the possible number of items returned. If a specific value for either of these numbers cannot be determined for a call then it cannot be checked.</p>
<p>Since only return statements are scanned for return values, this analysis will not be useful for programming which relies on the default return mechanism, as in the first sub above. Note that the <b>Perl::Critic</b> policy <b>RequireFinalReturn</b> can be used to check for code in this situation.</p>
<p>Reported issues are not necessarily errors, but they might be, or they might indicate potentially confusing code.</p> <dl> 
<dt><b>Use --warn-mismatched-returns</b> to issue warnings when the number of requested values may disagree with sub return statements</dt> 
<dd>This is similar to the <b>-dump</b> parameter described above except that any mismatches are reported in the error file and otherwise formatting continues normally. The basic usage is  <pre>    perltidy -wmr somefile.pl
    </pre> <p>The following companion controls are available to avoid unwanted error messages:</p> </dd>
</dl> <ul> <li><b>--warn-mismatched-return-types=string</b>, or <b>-wmrt=string</b>, can be used to limit checks. <p>To restrict the checking, set the string equal to the letter(s) of that warning, any <b>x</b>, <b>y</b>, <b>o</b>, <b>u</b>, or <b>s</b>. For example</p>  <pre>   perltidy -wmrt='x o s' somefile.pl
    </pre> <p>will format <i>somefile.pl</i> and report issue types <b>x</b>, <b>o</b>, and <b>s</b> but not types <b>u</b> and <b>y</b>. All checks may be requested with <b>-wmrt='*'</b> or <b>-wmrt=1</b>. This is the default.</p> </li> <li><b>--warn-mismatched-return-exclusion-list</b>, or <b>-wmrxl=string</b>, can be given to skip the warning checks for a list of subroutine names, entered as a quoted string of space- or comma-separated names, without a package prefix. All subs with those names will be skipped, regardless of package. A leading and/or trailing <b>*</b> on a name may be used to indicate a partial string match.</li>
</ul>  <h3><b>Working with MakeMaker, AutoLoader and SelfLoader</b></h3>
<p>The first $VERSION line of a file which might be eval'd by MakeMaker is passed through unchanged except for indentation. The default <b>--pass-version-line</b>, or <b>-pvl</b>, is to do this. Use <b>--nopass-version-line</b>, or <b>-npvl</b>, to deactivate this feature.</p>
<p>If the AutoLoader module is used, perltidy will continue formatting code after seeing an __END__ line. The default <b>--look-for-autoloader</b>, or <b>-lal</b>, is to do this. Use <b>--nolook-for-autoloader</b>, or <b>-nlal</b>, to deactivate this feature.</p>
<p>Likewise, if the SelfLoader module is used, perltidy will continue formatting code after seeing a __DATA__ line. The default <b>--look-for-selfloader</b>, or <b>-lsl</b>, is to do this. Use <b>--nolook-for-selfloader</b>, or <b>-nlsl</b>, to deactivate this feature.</p> <h2>HTML OPTIONS</h2>
<dl> 
<dt>The <b>-html</b> master switch</dt> 
<dd>The flag <b>-html</b> causes perltidy to write an html file with extension <i>.html</i>. So, for example, the following command  <pre>        perltidy -html somefile.pl
    </pre> <p>will produce a syntax-colored html file named <i>somefile.pl.html</i> which may be viewed with a browser.</p> <p><b>Please Note</b>: In this case, perltidy does not do any formatting to the input file, and it does not write a formatted file with extension <i>.tdy</i>. This means that two perltidy runs are required to create a fully reformatted, html copy of a script.</p> </dd> 
<dt>The <b>-pre</b> flag for code snippets</dt> 
<dd>When the <b>-pre</b> flag is given, only the pre-formatted section, within the &quot;&lt;PRE&quot;&gt; and &quot;&lt;/PRE&quot;&gt; tags, will be output. This simplifies inclusion of the output in other files. The default is to output a complete web page.</dd> 
<dt>The <b>-nnn</b> flag for line numbering</dt> 
<dd>When the <b>-nnn</b> flag is given, the output lines will be numbered.</dd> 
<dt>The <b>-toc</b>, or <b>--html-table-of-contents</b> flag</dt> 
<dd>By default, a table of contents to packages and subroutines will be written at the start of html output. Use <b>-ntoc</b> to prevent this. This might be useful, for example, for a pod document which contains a number of unrelated code snippets. This flag only influences the code table of contents; it has no effect on any table of contents produced by pod2html (see next item).</dd> 
<dt>The <b>-pod</b>, or <b>--pod2html</b> flag</dt> 
<dd>There are two options for formatting pod documentation. The default is to pass the pod through the Pod::Html module (which forms the basis of the pod2html utility). Any code sections are formatted by perltidy, and the results then merged. Note: perltidy creates a temporary file when Pod::Html is used; see &quot;FILES&quot;. Also, Pod::Html creates temporary files for its cache. <p>NOTE: Perltidy counts the number of &quot;=cut&quot; lines, and either moves the pod text to the top of the html file if there is one &quot;=cut&quot;, or leaves the pod text in its original order (interleaved with code) otherwise.</p> <p>Most of the flags accepted by pod2html may be included in the perltidy command line, and they will be passed to pod2html. In some cases, the flags have a prefix &quot;pod&quot; to emphasize that they are for the pod2html, and this prefix will be removed before they are passed to pod2html. The flags which have the additional &quot;pod&quot; prefix are:</p>  <pre>   --[no]podheader --[no]podindex --[no]podrecurse --[no]podquiet
   --[no]podverbose --podflush
    </pre> <p>The flags which are unchanged from their use in pod2html are:</p>  <pre>   --backlink=s --cachedir=s --htmlroot=s --libpods=s --title=s
   --podpath=s --podroot=s
    </pre> <p>where 's' is an appropriate character string. Not all of these flags are available in older versions of Pod::Html. See your Pod::Html documentation for more information.</p> <p>The alternative, indicated with <b>-npod</b>, is not to use Pod::Html, but rather to format pod text in italics (or whatever the stylesheet indicates), without special html markup. This is useful, for example, if pod is being used as an alternative way to write comments.</p> </dd> 
<dt>The <b>-frm</b>, or <b>--frames</b> flag</dt> 
<dd>By default, a single html output file is produced. This can be changed with the <b>-frm</b> option, which creates a frame holding a table of contents in the left panel and the source code in the right side. This simplifies code browsing. Assume, for example, that the input file is <i>MyModule.pm</i>. Then, for default file extension choices, these three files will be created:  <pre> MyModule.pm.html      - the frame
 MyModule.pm.toc.html  - the table of contents
 MyModule.pm.src.html  - the formatted source code
    </pre> <p>Obviously this file naming scheme requires that output be directed to a real file (as opposed to, say, standard output). If this is not the case, or if the file extension is unknown, the <b>-frm</b> option will be ignored.</p> </dd> 
<dt>The <b>-text=s</b>, or <b>--html-toc-extension</b> flag</dt> 
<dd>Use this flag to specify the extra file extension of the table of contents file when html frames are used. The default is &quot;toc&quot;. See &quot;Specifying File Extensions&quot;.</dd> 
<dt>The <b>-sext=s</b>, or <b>--html-src-extension</b> flag</dt> 
<dd>Use this flag to specify the extra file extension of the content file when html frames are used. The default is &quot;src&quot;. See &quot;Specifying File Extensions&quot;.</dd> 
<dt>The <b>-hent</b>, or <b>--html-entities</b> flag</dt> 
<dd>This flag controls the use of Html::Entities for html formatting. By default, the module Html::Entities is used to encode special symbols. This may not be the right thing for some browser/language combinations. Use --nohtml-entities or -nhent to prevent this.</dd> 
<dt><b>Style Sheets</b></dt> 
<dd>Style sheets make it very convenient to control and adjust the appearance of html pages. The default behavior is to write a page of html with an embedded style sheet. <p>An alternative to an embedded style sheet is to create a page with a link to an external style sheet. This is indicated with the <b>-css=filename</b>, where the external style sheet is <i>filename</i>. The external style sheet <i>filename</i> will be created if and only if it does not exist. This option is useful for controlling multiple pages from a single style sheet.</p> <p>To cause perltidy to write a style sheet to standard output and exit, use the <b>-ss</b>, or <b>--stylesheet</b>, flag. This is useful if the style sheet could not be written for some reason, such as if the <b>-pre</b> flag was used. Thus, for example,</p>  <pre>  perltidy -html -ss &gt;mystyle.css
    </pre> <p>will write a style sheet with the default properties to file <i>mystyle.css</i>.</p> <p>The use of style sheets is encouraged, but a web page without a style sheets can be created with the flag <b>-nss</b>. Use this option if you must to be sure that older browsers (roughly speaking, versions prior to 4.0 of Netscape Navigator and Internet Explorer) can display the syntax-coloring of the html files.</p> </dd> 
<dt><b>Controlling HTML properties</b></dt> 
<dd>Note: It is usually more convenient to accept the default properties and then edit the stylesheet which is produced. However, this section shows how to control the properties with flags to perltidy. <p>Syntax colors may be changed from their default values by flags of the either the long form, <b>-html-color-xxxxxx=n</b>, or more conveniently the short form, <b>-hcx=n</b>, where <b>xxxxxx</b> is one of the following words, and <b>x</b> is the corresponding abbreviation:</p>  <pre>      Token Type             xxxxxx           x
      ----------             --------         --
      comment                comment          c
      number                 numeric          n
      identifier             identifier       i
      bareword, function     bareword         w
      keyword                keyword          k
      quote, pattern         quote            q
      here doc text          here-doc-text    h
      here doc target        here-doc-target  hh
      punctuation            punctuation      pu
      parentheses            paren            p
      structural braces      structure        s
      semicolon              semicolon        sc
      colon                  colon            co
      comma                  comma            cm
      label                  label            j
      sub definition name    subroutine       m
      pod text               pod-text         pd
    </pre> <p>A default set of colors has been defined, but they may be changed by providing values to any of the following parameters, where <b>n</b> is either a 6 digit hex RGB color value or an ascii name for a color, such as 'red'.</p> <p>To illustrate, the following command will produce an html file <i>somefile.pl.html</i> with &quot;aqua&quot; keywords:</p>  <pre>        perltidy -html -hck=00ffff somefile.pl
    </pre> <p>and this should be equivalent for most browsers:</p>  <pre>        perltidy -html -hck=aqua somefile.pl
    </pre> <p>Perltidy merely writes any non-hex names that it sees in the html file. The following 16 color names are defined in the HTML 3.2 standard:</p>  <pre>        black   =&gt; 000000,
        silver  =&gt; c0c0c0,
        gray    =&gt; 808080,
        white   =&gt; ffffff,
        maroon  =&gt; 800000,
        red     =&gt; ff0000,
        purple  =&gt; 800080,
        fuchsia =&gt; ff00ff,
        green   =&gt; 008000,
        lime    =&gt; 00ff00,
        olive   =&gt; 808000,
        yellow  =&gt; ffff00
        navy    =&gt; 000080,
        blue    =&gt; 0000ff,
        teal    =&gt; 008080,
        aqua    =&gt; 00ffff,
    </pre> <p>Many more names are supported in specific browsers, but it is safest to use the hex codes for other colors. Helpful color tables can be located with an internet search for &quot;HTML color tables&quot;.</p> <p>Besides color, two other character attributes may be set: bold, and italics. To set a token type to use bold, use the flag <b>--html-bold-xxxxxx</b> or <b>-hbx</b>, where <b>xxxxxx</b> or <b>x</b> are the long or short names from the above table. Conversely, to set a token type to NOT use bold, use <b>--nohtml-bold-xxxxxx</b> or <b>-nhbx</b>.</p> <p>Likewise, to set a token type to use an italic font, use the flag <b>--html-italic-xxxxxx</b> or <b>-hix</b>, where again <b>xxxxxx</b> or <b>x</b> are the long or short names from the above table. And to set a token type to NOT use italics, use <b>--nohtml-italic-xxxxxx</b> or <b>-nhix</b>.</p> <p>For example, to use bold braces and lime color, non-bold, italics keywords the following command would be used:</p>  <pre>        perltidy -html -hbs -hck=00FF00 -nhbk -hik somefile.pl
    </pre> <p>The background color can be specified with <b>--html-color-background=n</b>, or <b>-hcbg=n</b> for short, where n is a 6 character hex RGB value. The default color of text is the value given to <b>punctuation</b>, which is black as a default.</p> <p>Here are some notes and hints:</p> <p>1. If you find a preferred set of these parameters, you may want to create a <i>.perltidyrc</i> file containing them. See the perltidy man page for an explanation.</p> <p>2. Rather than specifying values for these parameters, it is probably easier to accept the defaults and then edit a style sheet. The style sheet contains comments which should make this easy.</p> <p>3. The syntax-colored html files can be very large, so it may be best to split large files into smaller pieces to improve download times.</p> </dd>
</dl> <h2>SOME COMMON INPUT CONVENTIONS</h2> <h3>Specifying Block Types</h3>
<p>Several parameters which refer to code block types may be customized by also specifying an associated list of block types. The type of a block is the name of the keyword which introduces that block, such as <b>if</b>, <b>else</b>, or <b>sub</b>. An exception is a labeled block, which has no keyword, and should be specified with just a colon. To specify all blocks use <b>'*'</b>.</p>
<p>The keyword <b>sub</b> indicates a named sub. For anonymous subs, use the special keyword <b>asub</b>.</p>
<p>For example, the following parameter specifies &quot;sub&quot;, labels, &quot;BEGIN&quot;, and &quot;END&quot; blocks:</p>

<pre>   -cscl=&quot;sub : BEGIN END&quot;
</pre>
<p>(the meaning of the -cscl parameter is described above.) Note that quotes are required around the list of block types because of the spaces. For another example, the following list specifies all block types for vertical tightness:</p>

<pre>   -bbvtl='*'
</pre> <h3>Specifying File Extensions</h3>
<p>Several parameters allow default file extensions to be overridden. For example, a backup file extension may be specified with <b>-bext=ext</b>, where <b>ext</b> is some new extension. In order to provides the user some flexibility, the following convention is used in all cases to decide if a leading '.' should be used. If the extension &quot;ext&quot; begins with &quot;A-Z&quot;, &quot;a-z&quot;, or &quot;0-9&quot;, then it will be appended to the filename with an intermediate '.' (or perhaps a '_' on VMS systems). Otherwise, it will be appended directly.</p>
<p>For example, suppose the file is <i>somefile.pl</i>. For &quot;-bext=old&quot;, a '.' is added to give <i>somefile.pl.old</i>. For &quot;-bext=.old&quot;, no additional '.' is added, so again the backup file is <i>somefile.pl.old</i>. For &quot;-bext=~&quot;, then no dot is added, and the backup file will be <i>somefile.pl~</i> .</p> <h2>SWITCHES WHICH MAY BE NEGATED</h2>
<p>The following list shows all short parameter names which allow a prefix 'n' to produce the negated form:</p>

<pre> D      aia    altc   ame    anl    asbl   asc    ast    asu    atc
 atnl   aws    b      baa    baao   bar    bbao   bbb    bbc    bbs
 bl     bli    boa    boc    bok    bol    bom    bos    bot    cblx
 ce     conv   cpb    cs     csc    cscb   cscw   dac    dbc    dbs
 dcbl   dcsc   ddf    dia    dior   dln    dltc   dma    dmcp   dmr
 dnl    dop    dp     dpro   drc    dsc    dsm    dsn    dtc    dtco
 dtt    duk    duv    dwic   dwls   dwrs   dws    eos    f      fpva
 frm    fs     fso    gcs    hbc    hbcm   hbco   hbh    hbhh   hbi
 hbj    hbk    hbm    hbn    hbp    hbpd   hbpu   hbq    hbs    hbsc
 hbv    hbw    hent   hic    hicm   hico   hih    hihh   hii    hij
 hik    him    hin    hip    hipd   hipu   hiq    his    hisc   hiv
 hiw    hsc    html   ibc    icb    icp    ils    iob    ipc    isbc
 iscl   kgb    kgbd   kgbi   kis    lal    log    lop    lp     lsl
 mci    mem    nib    ohbr   okw    ola    olc    oll    olq    opr
 opt    osbc   osbr   otr    ple    pod    pvl    q      qwaf   sac
 sbc    sbl    scbb   schb   scp    scsb   sct    se     sfp    sfs
 skp    sob    sobb   sohb   sop    sosb   sot    ssc    st     sts
 t      tac    tbc    toc    tp     tqw    trp    ts     tsc    tso
 vbc    vc     viu    vmll   vsc    vsn    vwe    w      wfc    wia
 wma    wme    wmr    wn     x      xbt    xci    xlp    xs
</pre>
<p>Equivalently, the prefix 'no' or 'no-' on the corresponding long names may be used.</p> <h2>LIMITATIONS</h2>
<dl> 
<dt><b>Parsing Limitations</b></dt> 
<dd>Perltidy should work properly on most perl scripts. It does a lot of self-checking, but still, it is possible that an error could be introduced and go undetected. Therefore, it is essential to make careful backups and to test reformatted scripts. <p>The main current limitation is that perltidy does not scan modules included with 'use' statements. This makes it necessary to guess the context of any bare words introduced by such modules. Perltidy has good guessing algorithms, but they are not infallible. When it must guess, it leaves a message in the log file.</p> <p>If you encounter a bug, please report it.</p> </dd> 
<dt><b>What perltidy does not parse and format</b></dt> 
<dd>Perltidy indents but does not reformat comments and &quot;qw&quot; quotes. Perltidy does not in any way modify the contents of here documents or quoted text, even if they contain source code. (You could, however, reformat them separately). Perltidy does not format 'format' sections in any way. And, of course, it does not modify pod documents.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>Temporary files</b></dt> 
<dd>Under the -html option with the default --pod2html flag, a temporary file is required to pass text to Pod::Html. Unix systems will try to use the POSIX <b>tmpnam()</b> function. Otherwise the file <i>perltidy.TMP</i> will be temporarily created in the current working directory.</dd> 
<dt><b>Special files when standard input is used</b></dt> 
<dd>When standard input is used, the log file, if saved, is <i>perltidy.LOG</i>, and any errors are written to <i>perltidy.ERR</i> unless the <b>-se</b> flag is set. These are saved in the current working directory.</dd> 
<dt><b>Files overwritten</b></dt> 
<dd>The following file extensions are used by perltidy, and files with these extensions may be overwritten or deleted: <i>.ERR</i>, <i>.LOG</i>, <i>.TEE</i>, and/or <i>.tdy</i>, <i>.html</i>, and <i>.bak</i>, depending on the run type and settings.</dd> 
<dt><b>Files extensions limitations</b></dt> 
<dd>Perltidy does not operate on files for which the run could produce a file with a duplicated file extension. These extensions include <i>.LOG</i>, <i>.ERR</i>, <i>.TEE</i>, and perhaps <i>.tdy</i> and <i>.bak</i>, depending on the run type. The purpose of this rule is to prevent generating confusing filenames such as <i>somefile.tdy.tdy.tdy</i>.</dd>
</dl> <h2>ERROR HANDLING</h2>
<p>An exit value of 0, 1, or 2 is returned by perltidy to indicate the status of the result.</p>
<p>A exit value of 0 indicates that perltidy ran to completion with no error messages.</p>
<p>A non-zero exit value indicates some kind of problem was detected.</p>
<p>An exit value of 1 indicates that perltidy terminated prematurely, usually due to some kind of errors in the input parameters. This can happen for example if a parameter is misspelled or given an invalid value. Error messages in the standard error output will indicate the cause of any problem. If perltidy terminates prematurely then no output files will be produced.</p>
<p>An exit value of 2 indicates that perltidy was able to run to completion but there there are (1) warning messages in the standard error output related to parameter errors or problems and/or (2) warning messages in the perltidy error file(s) relating to possible syntax errors in one or more of the source script(s) being tidied. When multiple files are being processed, an error detected in any single file will produce this type of exit condition.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perlstyle/">perlstyle</a></b>(1), <b>Perl::Tidy</b>(3)</p> <h2>INSTALLATION</h2>
<p>The perltidy binary uses the Perl::Tidy module and is installed when that module is installed. The module name is case-sensitive. For example, the basic command for installing with cpanm is 'cpanm Perl::Tidy'.</p> <h2>VERSION</h2>
<p>This man page documents perltidy version 20250105</p> <h2>BUG REPORTS</h2>
<p>The source code repository is at &lt;https://github.com/perltidy/perltidy&gt;.</p>
<p>To report a new bug or problem, use the &quot;issues&quot; link on this page.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2025 by Steve Hancock</p> <h2>LICENSE</h2>
<p>This package is free software; you can redistribute it and/or modify it under the terms of the &quot;GNU General Public License&quot;.</p>
<p>Please refer to the file &quot;COPYING&quot; for details.</p> <h2>DISCLAIMER</h2>
<p>This package is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>See the &quot;GNU General Public License&quot; for more details.</p>
