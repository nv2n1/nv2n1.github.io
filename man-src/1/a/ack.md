---

title: "ack(1)"
name: "ack"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ack/"
description: "ack – grep-like text finder"
---

<p>ack – grep-like text finder</p> <h2>SYNOPSIS</h2>
<pre><code>    ack [options] PATTERN [FILE...]
    ack -f [options] [DIRECTORY...]</code></pre><h2>DESCRIPTION</h2>
<p>ack is designed as an alternative to <i>grep</i> for programmers.</p>
<p>ack searches the named input FILEs or DIRECTORYs for lines containing a match to the given PATTERN. By default, ack prints the matching lines. If no FILE or DIRECTORY is given, the current directory will be searched.</p>
<p>PATTERN is a Perl regular expression. Perl regular expressions are commonly found in other programming languages, but for the particulars of their behavior, please consult perlreref &lt;https://perldoc.perl.org/perlreref.html&gt;. If you don't know how to use regular expression but are interested in learning, you may consult perlretut &lt;https://perldoc.perl.org/perlretut.html&gt;. If you do not need or want ack to use regular expressions, please see the &quot;-Q&quot;/&quot;--literal&quot; option.</p>
<p>Ack can also list files that would be searched, without actually searching them, to let you take advantage of ack's file-type filtering capabilities.</p> <h2>FILE SELECTION</h2>
<p>If files are not specified for searching, either on the command line or piped in with the &quot;-x&quot; option, <i>ack</i> delves into subdirectories selecting files for searching.</p>
<p><i>ack</i> is intelligent about the files it searches. It knows about certain file types, based on both the extension on the file and, in some cases, the contents of the file. These selections can be made with the <b>--type</b> option.</p>
<p>With no file selection, <i>ack</i> searches through regular files that are not explicitly excluded by <b>--ignore-dir</b> and <b>--ignore-file</b> options, either present in <i>ackrc</i> files or on the command line.</p>
<p>The default options for <i>ack</i> ignore certain files and directories. These include:</p>
<ul> <li>Backup files: Files matching <i>#*#</i> or ending with <i>~</i>.</li> <li>Coredumps: Files matching <i>core.\d+</i></li> <li>Version control directories like <i>.svn</i> and <i>.git</i>.</li>
</ul>
<p>Run <i>ack</i> with the &quot;--dump&quot; option to see what settings are set.</p>
<p>However, <i>ack</i> always searches the files given on the command line, no matter what type. If you tell <i>ack</i> to search in a coredump, it will search in a coredump.</p> <h2>DIRECTORY SELECTION</h2>
<p><i>ack</i> descends through the directory tree of the starting directories specified. If no directories are specified, the current working directory is used. However, it will ignore the shadow directories used by many version control systems, and the build directories used by the Perl MakeMaker system. You may add or remove a directory from this list with the <b>--[no]ignore-dir</b> option. The option may be repeated to add/remove multiple directories from the ignore list.</p>
<p>For a complete list of directories that do not get searched, run &quot;ack --dump&quot;.</p> <h2>MATCHING IN A RANGE OF LINES</h2>
<p>The &quot;--range-start&quot; and &quot;--range-end&quot; options let you specify ranges of lines to search within each file.</p>
<p>Say you had the following file, called <i>testfile</i>:</p>

<pre>    # This function calls print on &quot;foo&quot;.
    sub foo {
        print 'foo';
    }
    my $print = 1;
    sub bar {
        print 'bar';
    }
    my $task = 'print';
</pre>
<p>Calling &quot;ack print&quot; will give us five matches:</p>

<pre>    $ ack print testfile
    # This function calls print on &quot;foo&quot;.
        print 'foo';
    my $print = 1;
        print 'bar';
    my $task = 'print';
</pre>
<p>What if we only want to search for &quot;print&quot; within the subroutines? We can specify ranges of lines that we want ack to search. The range starts with any line that matches the pattern &quot;^sub \w+&quot;, and stops with any line that matches &quot;^}&quot;.</p>

<pre>    $ ack --range-start='^sub \w+' --range-end='^}' print testfile
        print 'foo';
        print 'bar';
</pre>
<p>Note that ack searched two ranges of lines. The listing below shows which lines were in a range and which were out of the range.</p>

<pre>    Out # This function calls print on &quot;foo&quot;.
    In  sub foo {
    In      print 'foo';
    In  }
    Out my $print = 1;
    In  sub bar {
    In      print 'bar';
    In  }
    Out my $task = 'print';
</pre>
<p>You don't have to specify both &quot;--range-start&quot; and &quot;--range-end&quot;. IF &quot;--range-start&quot; is omitted, then the range runs from the first line in the file until the first line that matches &quot;--range-end&quot;. Similarly, if &quot;--range-end&quot; is omitted, the range runs from the first line matching &quot;--range-start&quot; to the end of the file.</p>
<p>For example, if you wanted to search all HTML files up until the first instance of the &quot;&lt;body&gt;&quot;, you could do</p>

<pre>    ack foo --html --range-end='&lt;body&gt;'
</pre>
<p>Or to search after Perl's `__DATA__` or `__END__` markers, you would do</p>

<pre>    ack pattern --perl --range-start='^__(END|DATA)__'
</pre>
<p>It's possible for a range to start and stop on the same line. For example</p>

<pre>    --range-start='&lt;title&gt;' --range-end='&lt;/title&gt;'
</pre>
<p>would match this line as both the start and end of the range, making a one-line range.</p>

<pre>    &lt;title&gt;Page title&lt;/title&gt;
</pre>
<p>Note that the patterns in &quot;--range-start&quot; and &quot;--range-end&quot; are not affected by options like &quot;-i&quot;, &quot;-w&quot; and &quot;-Q&quot; that modify the behavior of the main pattern being matched.</p>
<p>Again, ranges only affect where matches are looked for. Everything else in ack works the same way. Using &quot;-c&quot; option with a range will give a count of all the matches that appear within those ranges. The &quot;-l&quot; shows those files that have a match within a range, and the &quot;-L&quot; option shows files that do not have a match within a range.</p>
<p>The &quot;-v&quot; option for negating a match works inside the range, too. To see lines that don't match &quot;google&quot; within the &quot;&lt;head&gt;&quot; section of your HTML files, you could do:</p>

<pre>    ack google -v --html --range-start='&lt;head' --range-end='&lt;/head&gt;'
</pre>
<p>Specifying a range to search does not affect how matches are displayed. The context for a match will still be the same, and</p>
<p>Using the context options work the same way, and will show context lines for matches even if the context lines fall outside the range. Similarly, &quot;--passthru&quot; will show all lines in the file, but only show matches for lines within the range.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ackrc</b></dt> 
<dd>Specifies an ackrc file to load after all others; see &quot;ACKRC LOCATION SEMANTICS&quot;.</dd> 
<dt><b>--and=PATTERN</b></dt> 
<dd>Specifies a <i>PATTERN</i> that MUST ALSO be found on a given line for a match to occur. This option can be repeated. <p>If you want to find all the lines with both &quot;dogs&quot; or &quot;cats&quot;, use:</p>  <pre>    ack dogs --and cats
    </pre> <p>Note that the options that affect &quot;dogs&quot; also affect &quot;cats&quot;, so if you have</p>  <pre>    ack -i -w dogs --and cats
    </pre> <p>then the search for both &quot;dogs&quot; and &quot;cats&quot; will be case-insensitive and be word-limited.</p> <p>See also the other two boolean options &quot;--or&quot; and &quot;--not&quot;, neither of which can be used with &quot;--and&quot;.</p> </dd> 
<dt><b>-A </b><b><i>NUM</i></b>, <b>--after-context=</b><b><i>NUM</i></b><b></b></dt> 
<dd>Print <i>NUM</i> lines of trailing context after matching lines.</dd> 
<dt><b>-B </b><b><i>NUM</i></b>, <b>--before-context=</b><b><i>NUM</i></b><b></b></dt> 
<dd>Print <i>NUM</i> lines of leading context before matching lines.</dd> 
<dt><b>--[no]break</b></dt> 
<dd>Print a break between results from different files. On by default when used interactively.</dd> 
<dt><b>-C [</b><b><i>NUM</i></b><b>]</b>, <b>--context[=</b><b><i>NUM</i></b><b>]</b></dt> 
<dd>Print <i>NUM</i> lines (default 2) of context around matching lines. You can specify zero lines of context to override another context specified in an ackrc.</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Suppress normal output; instead print a count of matching lines for each input file. If <b>-l</b> is in effect, it will only show the number of lines for each file that has lines matching. Without <b>-l</b>, some line counts may be zeroes. <p>If combined with <b>-h</b> (<b>--no-filename</b>) ack outputs only one total count.</p> </dd> 
<dt><b>--[no]color</b>, <b>--[no]colour</b></dt> 
<dd><b>--color</b> highlights the matching text. <b>--nocolor</b> suppresses the color. This is on by default unless the output is redirected. <p>On Windows, this option is off by default unless the Win32::Console::ANSI module is installed or the &quot;ACK_PAGER_COLOR&quot; environment variable is used.</p> </dd> 
<dt><b>--color-filename=</b><b><i>color</i></b></dt> 
<dd>Sets the color to be used for filenames.</dd> 
<dt><b>--color-match=</b><b><i>color</i></b></dt> 
<dd>Sets the color to be used for matches.</dd> 
<dt><b>--color-colno=</b><b><i>color</i></b></dt> 
<dd>Sets the color to be used for column numbers.</dd> 
<dt><b>--color-lineno=</b><b><i>color</i></b></dt> 
<dd>Sets the color to be used for line numbers.</dd> 
<dt><b>--[no]column</b></dt> 
<dd>Show the column number of the first match. This is helpful for editors that can place your cursor at a given position.</dd> 
<dt><b>--create-ackrc</b></dt> 
<dd>Dumps the default ack options to standard output. This is useful for when you want to customize the defaults.</dd> 
<dt><b>--dump</b></dt> 
<dd>Writes the list of options loaded and where they came from to standard output. Handy for debugging.</dd> 
<dt><b>--[no]env</b></dt> 
<dd><b>--noenv</b> disables all environment processing. No <i>.ackrc</i> is read and all environment variables are ignored. By default, <i>ack</i> considers <i>.ackrc</i> and settings in the environment.</dd> 
<dt><b>--flush</b></dt> 
<dd><b>--flush</b> flushes output immediately. This is off by default unless ack is running interactively (when output goes to a pipe or file).</dd> 
<dt><b>-f</b></dt> 
<dd>Only print the files that would be searched, without actually doing any searching. PATTERN must not be specified, or it will be taken as a path to search.</dd> 
<dt><b>--files-from=</b><b><i>FILE</i></b></dt> 
<dd>The list of files to be searched is specified in <i>FILE</i>. The list of files are separated by newlines. If <i>FILE</i> is &quot;-&quot;, the list is loaded from standard input. <p>Note that the list of files is <b>not</b> filtered in any way. If you add &quot;--type=html&quot; in addition to &quot;--files-from&quot;, the &quot;--type&quot; will be ignored.</p> </dd> 
<dt><b>--[no]filter</b></dt> 
<dd>Forces ack to act as if it were receiving input via a pipe.</dd> 
<dt><b>--[no]follow</b></dt> 
<dd>Follow or don't follow symlinks, other than whatever starting files or directories were specified on the command line. <p>This is off by default.</p> </dd> 
<dt><b>-g </b><b><i>PATTERN</i></b></dt> 
<dd>Print searchable files where the relative path + filename matches <i>PATTERN</i>. <p>Note that</p>  <pre>    ack -g foo
    </pre> <p>is exactly the same as</p>  <pre>    ack -f | ack foo
    </pre> <p>This means that just as ack will not search, for example, <i>.jpg</i> files, &quot;-g&quot; will not list <i>.jpg</i> files either. ack is not intended to be a general-purpose file finder.</p> <p>Note also that if you have &quot;-i&quot; in your .ackrc that the filenames to be matched will be case-insensitive as well.</p> <p>This option can be combined with <b>--color</b> to make it easier to spot the match.</p> </dd> 
<dt><b>--[no]group</b></dt> 
<dd><b>--group</b> groups matches by file name. This is the default when used interactively. <p><b>--nogroup</b> prints one result per line, like grep. This is the default when output is redirected.</p> </dd> 
<dt><b>-H</b>, <b>--with-filename</b></dt> 
<dd>Print the filename for each match. This is the default unless searching a single explicitly specified file.</dd> 
<dt><b>-h</b>, <b>--no-filename</b></dt> 
<dd>Suppress the prefixing of filenames on output when multiple files are searched.</dd> 
<dt><b>--[no]heading</b></dt> 
<dd>Print a filename heading above each file's results. This is the default when used interactively.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a short help statement.</dd> 
<dt><b>--help-types</b></dt> 
<dd>Print all known types.</dd> 
<dt><b>--help-colors</b></dt> 
<dd>Print a chart of various color combinations.</dd> 
<dt><b>--help-rgb-colors</b></dt> 
<dd>Like <b>--help-colors</b> but with more precise RGB colors.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Ignore case distinctions in PATTERN. Overrides <b>--smart-case</b> and <b>-I</b>.</dd> 
<dt><b>-I</b>, <b>--no-ignore-case</b></dt> 
<dd>Turns on case distinctions in PATTERN. Overrides <b>--smart-case</b> and <b>-i</b>.</dd> 
<dt><b>--ignore-ack-defaults</b></dt> 
<dd>Tells ack to completely ignore the default definitions provided with ack. This is useful in combination with <b>--create-ackrc</b> if you <i>really</i> want to customize ack.</dd> 
<dt><b>--[no]ignore-dir=</b><b><i>DIRNAME</i></b>, <b>--[no]ignore-directory=</b><b><i>DIRNAME</i></b><b></b></dt> 
<dd>Ignore directory (as CVS, .svn, etc are ignored). May be used multiple times to ignore multiple directories. For example, mason users may wish to include <b>--ignore-dir=data</b>. The <b>--noignore-dir</b> option allows users to search directories which would normally be ignored (perhaps to research the contents of <i>.svn/props</i> directories). <p>The <i>DIRNAME</i> must always be a simple directory name. Nested directories like <i>foo/bar</i> are NOT supported. You would need to specify <b>--ignore-dir=foo</b> and then no files from any foo directory are taken into account by ack unless given explicitly on the command line.</p> </dd> 
<dt><b>--ignore-file=</b><b><i>FILTER:ARGS</i></b></dt> 
<dd>Ignore files matching <i>FILTER:ARGS</i>. The filters are specified identically to file type filters as seen in &quot;Defining your own types&quot;.</dd> 
<dt><b>-k</b>, <b>--known-types</b></dt> 
<dd>Limit selected files to those with types that ack knows about.</dd> 
<dt><b>-l</b>, <b>--files-with-matches</b></dt> 
<dd>Only print the filenames of matching files, instead of the matching text.</dd> 
<dt><b>-L</b>, <b>--files-without-matches</b></dt> 
<dd>Only print the filenames of files that do <i>NOT</i> match.</dd> 
<dt><b>--match </b><b><i>PATTERN</i></b></dt> 
<dd>Specify the <i>PATTERN</i> explicitly. This is helpful if you don't want to put the regex as your first argument, e.g. when executing multiple searches over the same set of files.  <pre>    # search for foo and bar in given files
    ack file1 t/file* --match foo
    ack file1 t/file* --match bar
    </pre> </dd> 
<dt><b>-m=</b><b><i>NUM</i></b>, <b>--max-count=</b><b><i>NUM</i></b><b></b></dt> 
<dd>Print only <i>NUM</i> matches out of each file. If you want to stop ack after printing the first match of any kind, use the <b>-1</b> options.</dd> 
<dt><b>--man</b></dt> 
<dd>Print this manual page.</dd> 
<dt><b>-n</b>, <b>--no-recurse</b></dt> 
<dd>No descending into subdirectories.</dd> 
<dt><b>--not=PATTERN</b></dt> 
<dd>Specifies a <i>PATTERN</i> that must NOT be true on a given line for a match to occur. This option can be repeated. <p>If you want to find all the lines with &quot;dogs&quot; but not if &quot;cats&quot; or &quot;fish&quot; appear on the line, use:</p>  <pre>    ack dogs --not cats --not fish
    </pre> <p>Note that the options that affect &quot;dogs&quot; also affect &quot;cats&quot; and &quot;fish&quot;, so if you have</p>  <pre>    ack -i -w dogs --not cats
    </pre> <p>then the search for both &quot;dogs&quot; and &quot;cats&quot; will be case-insensitive and be word-limited.</p> <p>See also the other two boolean options &quot;--and&quot; and &quot;--or&quot;, neither of which can be used with &quot;--not&quot;.</p> </dd> 
<dt><b>-o</b></dt> 
<dd>Show only the part of each line matching PATTERN (turns off text highlighting). This is exactly the same as &quot;--output=$&amp;&quot;.</dd> 
<dt><b>--or=PATTERN</b></dt> 
<dd>Specifies a <i>PATTERN</i> that MAY be found on a given line for a match to occur. This option can be repeated. <p>If you want to find all the lines with &quot;dogs&quot; or &quot;cats&quot;, use:</p>  <pre>    ack dogs --or cats
    </pre> <p>Note that the options that affect &quot;dogs&quot; also affect &quot;cats&quot;, so if you have</p>  <pre>    ack -i -w dogs --or cats
    </pre> <p>then the search for both &quot;dogs&quot; and &quot;cats&quot; will be case-insensitive and be word-limited.</p> <p>See also the other two boolean options &quot;--and&quot; and &quot;--not&quot;, neither of which can be used with &quot;--or&quot;.</p> </dd> 
<dt><b>--output=</b><b><i>expr</i></b></dt> 
<dd>Output the evaluation of <i>expr</i> for each line (turns off text highlighting). If PATTERN matches more than once then a line is output for each non-overlapping match. <p><i>expr</i> may contain the strings &quot;\n&quot;, &quot;\r&quot; and &quot;\t&quot;, which will be expanded to their corresponding characters line feed, carriage return and tab, respectively.</p> <p><i>expr</i> may also contain the following Perl special variables:</p> </dd>
</dl> <dl> 
<dt>$1 through $9</dt> 
<dd>The subpattern from the corresponding set of capturing parentheses. If your pattern is &quot;(.+) and (.+)&quot;, and the string is &quot;this and that', then $1 is &quot;this&quot; and $2 is &quot;that&quot;.</dd> 
<dt>$_</dt> 
<dd>The contents of the line in the file.</dd> 
<dt>$.</dt> 
<dd>The number of the line in the file.</dd> 
<dt>$&amp;, &quot;$`&quot; and &quot;$'&quot;</dt> 
<dd>$&amp; is the string matched by the pattern, &quot;$`&quot; is what precedes the match, and &quot;$'&quot; is what follows it. If the pattern is gra(ph|nd) and the string is &quot;lexicographic&quot;, then $&amp; is &quot;graph&quot;, &quot;$`&quot; is &quot;lexico&quot; and &quot;$'&quot; is &quot;ic&quot;. <p>Use of these variables in your output will slow down the pattern matching.</p> </dd> 
<dt>$+</dt> 
<dd>The match made by the last parentheses that matched in the pattern. For example, if your pattern is &quot;Version: (.+)|Revision: (.+)&quot;, then $+ will contain whichever set of parentheses matched.</dd> 
<dt>$f</dt> 
<dd>$f is available, in &quot;--output&quot; only, to insert the filename. This is a stand-in for the discovered $filename usage in old &quot;ack2 --output&quot;, which is disallowed with &quot;ack3&quot; improved security. <p>The intended usage is to provide the grep or compile-error syntax needed for editor/IDE go-to-line integration, e.g. &quot;--output=$f:$.:$_&quot; or &quot;--output=$f\t$.\t$&amp;&quot;</p> </dd>
</dl> 
<dl> 
<dt><b>--pager=</b><b><i>program</i></b>, <b>--nopager</b></dt> 
<dd><b>--pager</b> directs ack's output through <i>program</i>. This can also be specified via the &quot;ACK_PAGER&quot; and &quot;ACK_PAGER_COLOR&quot; environment variables. <p>Using --pager does not suppress grouping and coloring like piping output on the command-line does.</p> <p><b>--nopager</b> cancels any setting in <i>~/.ackrc</i>, &quot;ACK_PAGER&quot; or &quot;ACK_PAGER_COLOR&quot;. No output will be sent through a pager.</p> </dd> 
<dt><b>--passthru</b></dt> 
<dd>Prints all lines, whether or not they match the expression. Highlighting will still work, though, so it can be used to highlight matches while still seeing the entire file, as in:  <pre>    # Watch a log file, and highlight a certain IP address.
    $ tail -f ~/access.log | ack --passthru 123.45.67.89
    </pre> </dd> 
<dt><b>--print0</b></dt> 
<dd>Only works in conjunction with <b>-f</b>, <b>-g</b>, <b>-l</b> or <b>-c</b>, options that only list filenames. The filenames are output separated with a null byte instead of the usual newline. This is helpful when dealing with filenames that contain whitespace, e.g.  <pre>    # Remove all files of type HTML.
    ack -f --html --print0 | xargs -0 rm -f
    </pre> </dd> 
<dt><b>-p[N]</b>, <b>--proximate[=N]</b></dt> 
<dd>Groups together match lines that are within N lines of each other. This is useful for visually picking out matches that appear close to other matches. <p>For example, if you got these results without the &quot;--proximate&quot; option,</p>  <pre>    15: First match
    18: Second match
    19: Third match
    37: Fourth match
    </pre> <p>they would look like this with &quot;--proximate=1&quot;</p>  <pre>    15: First match
    18: Second match
    19: Third match
    37: Fourth match
    </pre> <p>and this with &quot;--proximate=3&quot;.</p>  <pre>    15: First match
    18: Second match
    19: Third match
    37: Fourth match
    </pre> <p>If N is omitted, N is set to 1.</p> </dd> 
<dt><b>-P</b></dt> 
<dd>Negates the effect of the <b>--proximate</b> option. Shortcut for <b>--proximate=0</b>.</dd> 
<dt><b>-Q</b>, <b>--literal</b></dt> 
<dd>Quote all metacharacters in PATTERN, it is treated as a literal.</dd> 
<dt><b>-r</b>, <b>-R</b>, <b>--recurse</b></dt> 
<dd>Recurse into sub-directories. This is the default and just here for compatibility with grep. You can also use it for turning <b>--no-recurse</b> off.</dd> 
<dt><b>--range-start=PATTERN</b>, <b>--range-end=PATTERN</b></dt> 
<dd>Specifies patterns that mark the start and end of a range. See &quot;MATCHING IN A RANGE OF LINES&quot; for details.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress error messages about nonexistent or unreadable files. This is taken from fgrep.</dd> 
<dt><b>-S</b>, <b>--[no]smart-case</b>, <b>--no-smart-case</b></dt> 
<dd>Ignore case in the search strings if PATTERN contains no uppercase characters. This is similar to &quot;smartcase&quot; in the vim text editor. The options overrides <b>-i</b> and <b>-I</b>. <p><b>-S</b> is a synonym for <b>--smart-case</b>.</p> <p><b>-i</b> always overrides this option.</p> </dd> 
<dt><b>--sort-files</b></dt> 
<dd>Sorts the found files lexicographically. Use this if you want your file listings to be deterministic between runs of <i>ack</i>.</dd> 
<dt><b>--show-types</b></dt> 
<dd>Outputs the filetypes that ack associates with each file. <p>Works with <b>-f</b> and <b>-g</b> options.</p> </dd> 
<dt><b>-t TYPE</b>, <b>--type=TYPE</b>, <b>--TYPE</b></dt> 
<dd>Specify the types of files to include in the search. TYPE is a filetype, like <i>perl</i> or <i>xml</i>. <b>--type=perl</b> can also be specified as <b>--perl</b>, although this is deprecated. <p>Type inclusions can be repeated and are ORed together.</p> <p>See <i>ack --help-types</i> for a list of valid types.</p> </dd> 
<dt><b>-T TYPE</b>, <b>--type=noTYPE</b>, <b>--noTYPE</b></dt> 
<dd>Specifies the type of files to exclude from the search. <b>--type=noperl</b> can be done as <b>--noperl</b>, although this is deprecated. <p>If a file is of both type &quot;foo&quot; and &quot;bar&quot;, specifying both <b>--type=foo</b> and <b>--type=nobar</b> will exclude the file, because an exclusion takes precedence over an inclusion.</p> </dd> 
<dt><b>--type-add </b><b><i>TYPE</i></b><b>:</b><b><i>FILTER</i></b><b>:</b><b><i>ARGS</i></b></dt> 
<dd>Files with the given ARGS applied to the given FILTER are recognized as being of (the existing) type TYPE. See also &quot;Defining your own types&quot;.</dd> 
<dt><b>--type-set </b><b><i>TYPE</i></b><b>:</b><b><i>FILTER</i></b><b>:</b><b><i>ARGS</i></b></dt> 
<dd>Files with the given ARGS applied to the given FILTER are recognized as being of type TYPE. This replaces an existing definition for type TYPE. See also &quot;Defining your own types&quot;.</dd> 
<dt><b>--type-del </b><b><i>TYPE</i></b></dt> 
<dd>The filters associated with TYPE are removed from Ack, and are no longer considered for searches.</dd> 
<dt><b>--[no]underline</b></dt> 
<dd>Turns on underlining of matches, where &quot;underlining&quot; is printing a line of carets under the match.  <pre>    $ ack -u foo
    peanuts.txt
    17: Come kick the football you fool
                      ^^^          ^^^
    623: Price per square foot
                          ^^^
    </pre> <p>This is useful if you're dumping the results of an ack run into a text file or printer that doesn't support ANSI color codes.</p> <p>The setting of underline does not affect highlighting of matches.</p> </dd> 
<dt><b>-v</b>, <b>--invert-match</b></dt> 
<dd>Invert match: select non-matching lines.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information.</dd> 
<dt><b>-w</b>, <b>--word-regexp</b></dt> 
<dd>Force PATTERN to match only whole words.</dd> 
<dt><b>-x</b></dt> 
<dd>An abbreviation for <b>--files-from=-</b>. The list of files to search are read from standard input, with one line per file. <p>Note that the list of files is <b>not</b> filtered in any way. If you add &quot;--type=html&quot; in addition to &quot;-x&quot;, the &quot;--type&quot; will be ignored.</p> </dd> 
<dt><b>-1</b></dt> 
<dd>Stops after reporting first match of any kind. This is different from <b>--max-count=1</b> or <b>-m1</b>, where only one match per file is shown. Also, <b>-1</b> works with <b>-f</b> and <b>-g</b>, where <b>-m</b> does not.</dd> 
<dt><b>--thpppt</b></dt> 
<dd>Display the all-important Bill The Cat logo. Note that the exact spelling of <b>--thpppppt</b> is not important. It's checked against a regular expression.</dd> 
<dt><b>--bar</b></dt> 
<dd>Check with the admiral for traps.</dd> 
<dt><b>--cathy</b></dt> 
<dd>Chocolate, Chocolate, Chocolate!</dd>
</dl> <h2>THE .ackrc FILE</h2>
<p>The <i>.ackrc</i> file contains command-line options that are prepended to the command line before processing. Multiple options may live on multiple lines. Lines beginning with a # are ignored. A <i>.ackrc</i> might look like this:</p>

<pre>    # Always sort the files
    --sort-files
    # Always color, even if piping to another program
    --color
    # Use &quot;less -r&quot; as my pager
    --pager=less -r
</pre>
<p>Note that arguments with spaces in them do not need to be quoted, as they are not interpreted by the shell. Basically, each <i>line</i> in the <i>.ackrc</i> file is interpreted as one element of @ARGV.</p>
<p><i>ack</i> looks in several locations for <i>.ackrc</i> files; the searching process is detailed in &quot;ACKRC LOCATION SEMANTICS&quot;. These files are not considered if <b>--noenv</b> is specified on the command line.</p> <h2>Defining your own types</h2>
<p>ack allows you to define your own types in addition to the predefined types. This is done with command line options that are best put into an <i>.ackrc</i> file - then you do not have to define your types over and over again. In the following examples the options will always be shown on one command line so that they can be easily copy &amp; pasted.</p>
<p>File types can be specified both with the <i>--type=xxx</i> option, or the file type as an option itself. For example, if you create a filetype of &quot;cobol&quot;, you can specify <i>--type=cobol</i> or simply <i>--cobol</i>. File types must be at least two characters long. This is why the C language is <i>--cc</i> and the R language is <i>--rr</i>.</p>
<p><i>ack --perl foo</i> searches for foo in all perl files. <i>ack --help-types</i> tells you, that perl files are files ending in .pl, .pm, .pod or .t. So what if you would like to include .xs files as well when searching for --perl files? <i>ack --type-add perl:ext:xs --perl foo</i> does this for you. <b>--type-add</b> appends additional extensions to an existing type.</p>
<p>If you want to define a new type, or completely redefine an existing type, then use <b>--type-set</b>. <i>ack --type-set eiffel:ext:e,eiffel</i> defines the type <i>eiffel</i> to include files with the extensions .e or .eiffel. So to search for all eiffel files containing the word Bertrand use <i>ack --type-set eiffel:ext:e,eiffel --eiffel Bertrand</i>. As usual, you can also write <b>--type=eiffel</b> instead of <b>--eiffel</b>. Negation also works, so <b>--noeiffel</b> excludes all eiffel files from a search. Redefining also works: <i>ack --type-set cc:ext:c,h</i> and <i>.xs</i> files no longer belong to the type <i>cc</i>.</p>
<p>When defining your own types in the <i>.ackrc</i> file you have to use the following:</p>

<pre>  --type-set=eiffel:ext:e,eiffel
</pre>
<p>or writing on separate lines</p>

<pre>  --type-set
  eiffel:ext:e,eiffel
</pre>
<p>The following does <b>NOT</b> work in the <i>.ackrc</i> file:</p>

<pre>  --type-set eiffel:ext:e,eiffel
</pre>
<p>In order to see all currently defined types, use <i>--help-types</i>, e.g. <i>ack --type-set backup:ext:bak --type-add perl:ext:perl --help-types</i></p>
<p>In addition to filtering based on extension, ack offers additional filter types. The generic syntax is <i>--type-set TYPE:FILTER:ARGS</i>; <i>ARGS</i> depends on the value of <i>FILTER</i>.</p>
<dl> 
<dt>is:<i>FILENAME</i></dt> 
<dd><i>is</i> filters match the target filename exactly. It takes exactly one argument, which is the name of the file to match. <p>Example:</p>  <pre>    --type-set make:is:Makefile
    </pre> </dd> 
<dt>ext:<i>EXTENSION</i>[,<i>EXTENSION2</i>[,...]]</dt> 
<dd><i>ext</i> filters match the extension of the target file against a list of extensions. No leading dot is needed for the extensions. <p>Example:</p>  <pre>    --type-set perl:ext:pl,pm,t
    </pre> </dd> 
<dt>match:<i>PATTERN</i></dt> 
<dd><i>match</i> filters match the target filename against a regular expression. The regular expression is made case-insensitive for the search. <p>Example:</p>  <pre>    --type-set make:match:/(gnu)?makefile/
    </pre> </dd> 
<dt>firstlinematch:<i>PATTERN</i></dt> 
<dd><i>firstlinematch</i> matches the first line of the target file against a regular expression. Like <i>match</i>, the regular expression is made case insensitive. <p>Example:</p>  <pre>    --type-add perl:firstlinematch:/perl/
    </pre> </dd>
</dl> <h2>ACK COLORS</h2>
<p>ack allows customization of the colors it uses when presenting matches onscreen. It uses the colors available in Perl's Term::ANSIColor module, which provides the following listed values. Note that case does not matter when using these values.</p>
<p>There are four different colors ack uses:</p>

<pre>    Aspect      Option              Env. variable       Default
    --------    -----------------   ------------------  ---------------
    filename    --color-filename    ACK_COLOR_FILENAME  black on_yellow
    match       --color-match       ACK_COLOR_MATCH     bold green
    line no.    --color-lineno      ACK_COLOR_LINENO    bold yellow
    column no.  --color-colno       ACK_COLOR_COLNO     bold yellow
</pre>
<p>The column number column is only used if the column number is shown because of the --column option.</p>
<p>Colors may be specified by command-line option, such as &quot;ack --color-filename='red on_white'&quot;, or by setting an environment variable, such as &quot;ACK_COLOR_FILENAME='red on_white'&quot;. Options for colors can be set in your ACKRC file (See &quot;THE .ackrc FILE&quot;).</p>
<p>ack can understand the following colors for the foreground:</p>

<pre>    black red green yellow blue magenta cyan white
</pre>
<p>The optional background color is specified by prepending &quot;on_&quot; to one of the foreground colors:</p>

<pre>    on_black on_red on_green on_yellow on_blue on_magenta on_cyan on_white
</pre>
<p>Each of the foreground colors can be modified with the following attributes, which may or may not be supported by your terminal:</p>

<pre>    bold faint italic underline blink reverse concealed
</pre>
<p>Any combinations of modifiers can be added to the foreground color. If your terminal supports it, and you enjoy visual punishment, you can specify:</p>

<pre>    ack --color-filename=&quot;blink italic underline bold red on_yellow&quot;
</pre>
<p>For charts of the colors and what they look like, run &quot;ack --help-colors&quot; and &quot;ack --help-rgb-colors&quot;.</p>
<p>If the eight standard colors, in their bold, faint and unmodified states, aren't enough for you to choose from, you can also specify colors by their RGB values. They are specified as &quot;rgbXYZ&quot; where X, Y, and Z are values between 0 and 5 giving the intensity of red, green and blue, respectively. Therefore, &quot;rgb500&quot; is pure red, &quot;rgb505&quot; is purple, and so on.</p>
<p>Background colors can be specified with the &quot;on_&quot; prefix prepended on an RGB color, so that &quot;on_rgb505&quot; would be a purple background.</p>
<p>The modifier attributes of blink, italic, underscore and so on may or may not work on the RGB colors.</p>
<p>For a chart of the 216 possible RGB colors, run &quot;ack --help-rgb-colors&quot;.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>For commonly-used ack options, environment variables can make life much easier. These variables are ignored if <b>--noenv</b> is specified on the command line.</p>
<dl> 
<dt>ACKRC</dt> 
<dd>Specifies the location of the user's <i>.ackrc</i> file. If this file doesn't exist, <i>ack</i> looks in the default location.</dd> 
<dt>ACK_COLOR_COLNO</dt> 
<dd>Color specification for the column number in ack's output. By default, the column number is not shown. You have to enable it with the <b>--column</b> option. See the section &quot;ack Colors&quot; above.</dd> 
<dt>ACK_COLOR_FILENAME</dt> 
<dd>Color specification for the filename in ack's output. See the section &quot;ack Colors&quot; above.</dd> 
<dt>ACK_COLOR_LINENO</dt> 
<dd>Color specification for the line number in ack's output. See the section &quot;ack Colors&quot; above.</dd> 
<dt>ACK_COLOR_MATCH</dt> 
<dd>Color specification for the matched text in ack's output. See the section &quot;ack Colors&quot; above.</dd> 
<dt>ACK_PAGER</dt> 
<dd>Specifies a pager program, such as &quot;more&quot;, &quot;less&quot; or &quot;most&quot;, to which ack will send its output. <p>Using &quot;ACK_PAGER&quot; does not suppress grouping and coloring like piping output on the command-line does, except that on Windows ack will assume that &quot;ACK_PAGER&quot; does not support color.</p> <p>&quot;ACK_PAGER_COLOR&quot; overrides &quot;ACK_PAGER&quot; if both are specified.</p> </dd> 
<dt>ACK_PAGER_COLOR</dt> 
<dd>Specifies a pager program that understands ANSI color sequences. Using &quot;ACK_PAGER_COLOR&quot; does not suppress grouping and coloring like piping output on the command-line does. <p>If you are not on Windows, you never need to use &quot;ACK_PAGER_COLOR&quot;.</p> </dd>
</dl> <h2>ACK &amp; OTHER TOOLS</h2> <h3>Simple vim integration</h3>
<p><i>ack</i> integrates easily with the Vim text editor. Set this in your <i>.vimrc</i> to use <i>ack</i> instead of <i>grep</i>:</p>

<pre>    set grepprg=ack\ -k
</pre>
<p>That example uses &quot;-k&quot; to search through only files of the types ack knows about, but you may use other default flags. Now you can search with <i>ack</i> and easily step through the results in Vim:</p>

<pre>  :grep Dumper perllib
</pre> <h3>Editor integration</h3>
<p>Many users have integrated ack into their preferred text editors. For details and links, see &lt;https://beyondgrep.com/more-tools/&gt;.</p> <h3>Shell and Return Code</h3>
<p>For greater compatibility with <i>grep</i>, <i>ack</i> in normal use returns shell return or exit code of 0 only if something is found and 1 if no match is found.</p>
<p>(Shell exit code 1 is &quot;$?=256&quot; in perl with &quot;system&quot; or backticks.)</p>
<p>The <i>grep</i> code 2 for errors is not used.</p>
<p>If &quot;-f&quot; or &quot;-g&quot; are specified, then 0 is returned if at least one file is found. If no files are found, then 1 is returned.</p> <h2>DEBUGGING ACK PROBLEMS</h2>
<p>If ack gives you output you're not expecting, start with a few simple steps.</p> <h3>Try it with <b>--noenv</b></h3>
<p>Your environment variables and <i>.ackrc</i> may be doing things you're not expecting, or forgotten you specified. Use <b>--noenv</b> to ignore your environment and <i>.ackrc</i>.</p> <h3>Use <b>-f</b> to see what files have been selected for searching</h3>
<p>Ack's <b>-f</b> was originally added as a debugging tool. If ack is not finding matches you think it should find, run <i>ack -f</i> to see what files have been selected. You can also add the &quot;--show-types&quot; options to show the type of each file selected.</p> <h3>Use <b>--dump</b></h3>
<p>This lists the ackrc files that are loaded and the options loaded from them. You may be loading an <i>.ackrc</i> file that you didn't know you were loading.</p> <h2>ACKRC LOCATION SEMANTICS</h2>
<p>Ack can load its configuration from many sources. The following list specifies the sources Ack looks for configuration files; each one that is found is loaded in the order specified here, and each one overrides options set in any of the sources preceding it. (For example, if I set --sort-files in my user ackrc, and --nosort-files on the command line, the command line takes precedence)</p>
<ul> <li>Defaults are loaded from App::Ack::ConfigDefaults. This can be omitted using &quot;--ignore-ack-defaults&quot;.</li> <li>Global ackrc <p>Options are then loaded from the global ackrc. This is located at &quot;/etc/ackrc&quot; on Unix-like systems.</p> <p>Under Windows XP and earlier, the global ackrc is at &quot;C:\Documents and Settings\All Users\Application Data\ackrc&quot;</p> <p>Under Windows Vista/7, the global ackrc is at &quot;C:\ProgramData\ackrc&quot;</p> <p>The &quot;--noenv&quot; option prevents all ackrc files from being loaded.</p> </li> <li>User ackrc <p>Options are then loaded from the user's ackrc. This is located at &quot;$HOME/.ackrc&quot; on Unix-like systems.</p> <p>Under Windows XP and earlier, the user's ackrc is at &quot;C:\Documents and Settings\$USER\Application Data\ackrc&quot;.</p> <p>Under Windows Vista/7, the user's ackrc is at &quot;C:\Users\$USER\AppData\Roaming\ackrc&quot;.</p> <p>If you want to load a different user-level ackrc, it may be specified with the $ACKRC environment variable.</p> <p>The &quot;--noenv&quot; option prevents all ackrc files from being loaded.</p> </li> <li>Project ackrc <p>Options are then loaded from the project ackrc. The project ackrc is the first ackrc file with the name &quot;.ackrc&quot; or &quot;_ackrc&quot;, first searching in the current directory, then the parent directory, then the grandparent directory, etc. This can be omitted using &quot;--noenv&quot;.</p> </li> <li>--ackrc <p>The &quot;--ackrc&quot; option may be included on the command line to specify an ackrc file that can override all others. It is consulted even if &quot;--noenv&quot; is present.</p> </li> <li>Command line <p>Options are then loaded from the command line.</p> </li>
</ul> <h2>BUGS &amp; ENHANCEMENTS</h2>
<p>ack is based at GitHub at &lt;https://github.com/beyondgrep/ack3&gt;</p>
<p>Please report any bugs or feature requests to the issues list at GitHub: &lt;https://github.com/beyondgrep/ack3/issues&gt;.</p>
<p>Please include the operating system that you're using; the output of the command &quot;ack --version&quot;; and any customizations in your <i>.ackrc</i> you may have.</p>
<p>To suggest enhancements, please submit an issue at &lt;https://github.com/beyondgrep/ack3/issues&gt;. Also read the <i>DEVELOPERS.md</i> file in the ack code repository.</p>
<p>Also, feel free to discuss your issues on the ack mailing list at &lt;https://groups.google.com/group/ack-users&gt;.</p> <h2>SUPPORT</h2>
<p>Support for and information about <i>ack</i> can be found at:</p>
<ul> <li>The ack homepage <p>&lt;https://beyondgrep.com/&gt;</p> </li> <li>Source repository <p>&lt;https://github.com/beyondgrep/ack3&gt;</p> </li> <li>The ack issues list at GitHub <p>&lt;https://github.com/beyondgrep/ack3/issues&gt;</p> </li> <li>The ack announcements mailing list <p>&lt;https://groups.google.com/group/ack-announcement&gt;</p> </li> <li>The ack users' mailing list <p>&lt;https://groups.google.com/group/ack-users&gt;</p> </li> <li>The ack development mailing list <p>&lt;https://groups.google.com/group/ack-users&gt;</p> </li>
</ul> <h2>COMMUNITY</h2>
<p>There are ack mailing lists and a Slack channel for ack. See &lt;https://beyondgrep.com/community/&gt; for details.</p> <h2>FAQ</h2>
<p>This is the Frequently Asked Questions list for ack.</p> <h3>Can I stop using grep now?</h3>
<p>Many people find <i>ack</i> to be better than <i>grep</i> as an everyday tool 99% of the time, but don't throw <i>grep</i> away, because there are times you'll still need it. For example, you might be looking through huge log files and not using regular expressions. In that case, <i>grep</i> will probably perform better.</p> <h3>Why isn't ack finding a match in (some file)?</h3>
<p>First, take a look and see if ack is even looking at the file. ack is intelligent in what files it will search and which ones it won't, but sometimes that can be surprising.</p>
<p>Use the &quot;-f&quot; switch, with no regex, to see a list of files that ack will search for you. If your file doesn't show up in the list of files that &quot;ack -f&quot; shows, then ack never looks in it.</p> <h3>Wouldn't it be great if <i>ack</i> did search &amp; replace?</h3>
<p>No, ack will always be read-only. Perl has a perfectly good way to do search &amp; replace in files, using the &quot;-i&quot;, &quot;-p&quot; and &quot;-n&quot; switches.</p>
<p>You can certainly use ack to select your files to update. For example, to change all &quot;foo&quot; to &quot;bar&quot; in all PHP files, you can do this from the Unix shell:</p>

<pre>    $ perl -i -p -e's/foo/bar/g' $(ack -f --php)
</pre> <h3>Can I make ack recognize <i>.xyz</i> files?</h3>
<p>Yes! Please see &quot;Defining your own types&quot; in the ack manual.</p> <h3>Will you make ack recognize <i>.xyz</i> files by default?</h3>
<p>We might, depending on how widely-used the file format is.</p>
<p>Submit an issue at in the GitHub issue queue at &lt;https://github.com/beyondgrep/ack3/issues&gt;. Explain what the file format is, where we can find out more about it, and what you have been using in your <i>.ackrc</i> to support it.</p>
<p>Please do not bother creating a pull request. The code for filetypes is trivial compared to the rest of the process we go through.</p> <h3>Why is it called ack if it's called ack-grep?</h3>
<p>The name of the program is &quot;ack&quot;. Some packagers have called it &quot;ack-grep&quot; when creating packages because there's already a package out there called &quot;ack&quot; that has nothing to do with this ack.</p>
<p>I suggest you make a symlink named <i>ack</i> that points to <i>ack-grep</i> because one of the crucial benefits of ack is having a name that's so short and simple to type.</p>
<p>To do that, run this with <i>sudo</i> or as root:</p>

<pre>   ln -s /usr/bin/ack-grep /usr/bin/ack
</pre>
<p>Alternatively, you could use a shell alias:</p>

<pre>    # bash/zsh
    alias ack=ack-grep
    # csh
    alias ack ack-grep
</pre> <h3>What does <i>ack</i> mean?</h3>
<p>Nothing. I wanted a name that was easy to type and that you could pronounce as a single syllable.</p> <h3>Can I do multi-line regexes?</h3>
<p>No, ack does not support regexes that match multiple lines. Doing so would require reading in the entire file at a time.</p>
<p>If you want to see lines near your match, use the &quot;--A&quot;, &quot;--B&quot; and &quot;--C&quot; switches for displaying context.</p> <h3>Why is ack telling me I have an invalid option when searching for &quot;+foo&quot;?</h3>
<p>ack treats command line options beginning with &quot;+&quot; or &quot;-&quot; as options; if you would like to search for these, you may prefix your search term with &quot;--&quot; or use the &quot;--match&quot; option. (However, don't forget that &quot;+&quot; is a regular expression metacharacter!)</p> <h3>Why does &quot;ack '.{40000,}'&quot; fail? Isn't that a valid regex?</h3>
<p>The Perl language limits the repetition quantifier to 32K. You can search for &quot;.{32767}&quot; but not &quot;.{32768}&quot;.</p> <h3>Ack does &quot;X&quot; and shouldn't, should it?</h3>
<p>We try to remain as close to grep's behavior as possible, so when in doubt, see what grep does! If there's a mismatch in functionality there, please submit an issue to GitHub, and/or bring it up on the ack-users mailing list.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>How appropriate to have <i>ack</i>nowledgements!</p>
<p>Thanks to everyone who has contributed to ack in any way, including Geraint Edwards, Loren Howard, Yaroslav Halchenko, Thiago Perrotta, Thomas Gossler, Kieran Mace, Volker Glave, Axel Beckert, Eric Pement, Gabor Szabo, Frieder Bluemle, Grzegorz Kaczmarczyk, Dan Book, Tomasz Konojacki, Salomon Smeke, M. Scott Ford, Anders Eriksson, H.Merijn Brand, Duke Leto, Gerhard Poul, Ethan Mallove, Marek Kubica, Ray Donnelly, Nikolaj Schumacher, Ed Avis, Nick Morrott, Austin Chamberlin, Varadinsky, Sébastien Feugère, Jakub Wilk, Pete Houston, Stephen Thirlwall, Jonah Bishop, Chris Rebert, Denis Howe, Raúl Gundín, James McCoy, Daniel Perrett, Steven Lee, Jonathan Perret, Fraser Tweedale, Raál Gundán, Steffen Jaeckel, Stephan Hohe, Michael Beijen, Alexandr Ciornii, Christian Walde, Charles Lee, Joe McMahon, John Warwick, David Steinbrunner, Kara Martens, Volodymyr Medvid, Ron Savage, Konrad Borowski, Dale Sedivic, Michael McClimon, Andrew Black, Ralph Bodenner, Shaun Patterson, Ryan Olson, Shlomi Fish, Karen Etheridge, Olivier Mengue, Matthew Wild, Scott Kyle, Nick Hooey, Bo Borgerson, Mark Szymanski, Marq Schneider, Packy Anderson, JR Boyens, Dan Sully, Ryan Niebur, Kent Fredric, Mike Morearty, Ingmar Vanhassel, Eric Van Dewoestine, Sitaram Chamarty, Adam James, Richard Carlsson, Pedro Melo, AJ Schuster, Phil Jackson, Michael Schwern, Jan Dubois, Christopher J. Madsen, Matthew Wickline, David Dyck, Jason Porritt, Jjgod Jiang, Thomas Klausner, Uri Guttman, Peter Lewis, Kevin Riggle, Ori Avtalion, Torsten Blix, Nigel Metheringham, Gábor Szabó, Tod Hagan, Michael Hendricks, Ævar Arnfjörð Bjarmason, Piers Cawley, Stephen Steneker, Elias Lutfallah, Mark Leighton Fisher, Matt Diephouse, Christian Jaeger, Bill Sully, Bill Ricker, David Golden, Nilson Santos F. Jr, Elliot Shank, Merijn Broeren, Uwe Voelker, Rick Scott, Ask Bjørn Hansen, Jerry Gay, Will Coleda, Mike O'Regan, Slaven Rezić, Mark Stosberg, David Alan Pisoni, Adriano Ferreira, James Keenan, Leland Johnson, Ricardo Signes, Pete Krawczyk and Rob Hoelz.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy at petdance.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2024 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
<p>See https://www.perlfoundation.org/artistic-license-20.html or the LICENSE.md file that comes with the ack distribution.</p>
