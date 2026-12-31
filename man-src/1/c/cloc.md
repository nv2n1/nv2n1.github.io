---

title: "cloc(1)"
name: "cloc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cloc/"
description: "cloc – Count, or compute differences of, lines of source code and comments."
---

<p>cloc – Count, or compute differences of, lines of source code and comments.</p> <h2>SYNOPSIS</h2>
<pre><code>  cloc [options] &lt;FILE|DIR&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Count, or compute differences of, physical lines of source code in the given files (may be archives such as compressed tarballs or zip files, or git commit hashes or branch names) and/or recursively below the given directories. It is written entirely in Perl, using only modules from the standard distribution.</p> <h2>OPTIONS</h2> <h3>Input Options</h3>
<p>To count standard input, use the special filename <b>-</b> and either <b>--stdin-name=FILE</b> to tell cloc the name of the file being piped in, or <b>--force-lang=LANG</b> to apply the LANG counter to all input.</p>
<dl> 
<dt><b>--extract-with=CMD</b></dt> 
<dd>This option is only needed if cloc is unable to figure out how to extract the contents of the input file(s) by itself. Use CMD to extract binary archive files (e.g.: .tar.gz, .zip, .Z). Use the literal '&gt;FILE&lt;' as a stand-in for the actual file(s) to be extracted. For example, to count lines of code in the input files gcc-4.2.tar.gz perl-5.8.8.tar.gz on Unix use:  <pre>    --extract-with='gzip -dc &gt;FILE&lt; | tar xf -
    </pre> <p>or, if you have GNU tar:</p>  <pre>    --extract-with='tar zxf &gt;FILE&lt;'
    </pre> <p>and on Windows, use, for example:</p>  <pre>    --extract-with=&quot;\&quot;c:\Program Files\WinZip\WinZip32.exe\&quot; -e -o &gt;FILE&lt;
    </pre> </dd> 
<dt><b>--list-file=FILE</b></dt> 
<dd>Take the list of file and/or directory names to process from FILE, which has one file/directory name per line. Only exact matches are counted; relative path names will be resolved starting from the directory where cloc is invoked. Set FILE to - to read file names from a STDIN pipe. See also <b>--exclude-list-file</b>, <b>--config</b>.</dd> 
<dt><b>--diff-list-file=FILE</b></dt> 
<dd>Take the pairs of file names to be diff'ed from FILE, whose format matches the output of <b>--diff-alignment</b>. (Run with that option to see a sample.) The language identifier at the end of each line is ignored. This enables <b>--diff</b> mode and by-passes file pair alignment logic. See also <b>--config</b>.</dd> 
<dt><b>--vcs=VCS</b></dt> 
<dd>Invoke a system call to VCS to obtain a list of files to work on. If VCS is 'git', then will invoke 'git ls-files' to get a file list and 'git submodule status' to get a list of submodules whose contents will be ignored. See also <b>--git</b> which accepts git commit hashes and branch names. If VCS is 'svn' then will invoke 'svn list -R'. The primary benefit is that cloc will then skip files explicitly excluded by the versioning tool in question, ie, those in .gitignore or have the svn:ignore property. Alternatively VCS may be any system command that generates a list of files. Note: cloc must be in a directory which can read the files as they are returned by VCS. cloc will not download files from remote repositories. 'svn list -R' may refer to a remote repository to obtain file names (and therefore may require authentication to the remote repository), but the files themselves must be local. Setting VCS to 'auto' selects between 'git' and 'svn' (or neither) depending on the presence of a .git or .svn subdirectory below the directory where cloc is invoked.</dd> 
<dt><b>--unicode</b></dt> 
<dd>Check binary files to see if they contain Unicode expanded ASCII text. This causes performance to drop noticeably.</dd>
</dl> <h3>Processing Options</h3>
<dl> 
<dt><b>--autoconf</b></dt> 
<dd>Count .in files (as processed by GNU autoconf) of recognized languages. See also <b>--no-autogen</b>.</dd> 
<dt><b>--by-file</b></dt> 
<dd>Report results for every source file encountered.</dd> 
<dt><b>--by-file-by-lang</b></dt> 
<dd>Report results for every source file encountered in addition to reporting by language.</dd> 
<dt><b>--config FILE</b></dt> 
<dd>Read command line switches from FILE instead of the default location of ~/.config/cloc/options.txt. The file should contain one switch, along with arguments (if any), per line. Blank lines and lines beginning with '#' are skipped. Options given on the command line take priority over entries read from the file. If a directory is also given with any of these switches: --list-file, <b>--exclude-list-file</b>, <b>--read-lang-def</b>, <b>--force-lang-def</b>, <b>--diff-list-file</b> and a config file exists in that directory, it will take priority over ~/.config/cloc/options.txt.</dd> 
<dt><b>--count-and-diff SET1 SET2</b></dt> 
<dd>First perform direct code counts of source file(s) of SET1 and SET2 separately, then perform a diff of these. Inputs may be pairs of files, directories, or archives. If --out or --report-file is given, three output files will be created, one for each of the two counts and one for the diff. See also <b>--diff</b>, <b>--diff-alignment</b>, <b>--diff-timeout</b>, <b>--ignore-case</b>, <b>--ignore-whitespace</b>.</dd> 
<dt><b>--diff SET1 SET2</b></dt> 
<dd>Compute differences in code and comments between source file(s) of SET1 and SET2. The inputs may be pairs of files, directories, or archives. Use <b>--diff-alignment</b> to generate a list showing which file pairs where compared. See also <b>--count-and-diff</b>, <b>--diff-alignment</b>, <b>--diff-timeout</b>, <b>--ignore-case</b>, <b>--ignore-whitespace</b>.</dd> 
<dt><b>--diff-timeout N</b></dt> 
<dd>Ignore files which take more than N seconds to process. Default is 10 seconds. Setting N to 0 allows unlimited time. (Large files with many repeated lines can cause <b>Algorithm::Diff::sdiff()</b> to take hours.)</dd> 
<dt><b>--docstring-as-code</b></dt> 
<dd>cloc considers docstrings to be comments, but this is not always correct as docstrings represent regular strings when they appear on the right hand side of an assignment or as function arguments. This switch forces docstrings to be counted as code.</dd> 
<dt><b>--follow-links</b></dt> 
<dd>[Unix only] Follow symbolic links to directories (sym links to files are always followed).</dd> 
<dt><b>--force-lang=LANG[,EXT]</b></dt> 
<dd>Process all files that have a EXT extension with the counter for language LANG. For example, to count all .f files with the Fortran 90 counter (which expects files to end with .f90) instead of the default Fortran 77 counter, use:  <pre>        --force-lang=&quot;Fortran 90&quot;,f
    </pre> <p>If EXT is omitted, every file will be counted with the LANG counter. This option can be specified multiple times (but that is only useful when EXT is given each time). See also <b>--script-lang</b>, <b>--lang-no-ext</b>.</p> </dd> 
<dt><b>--force-lang-def=FILE</b></dt> 
<dd>Load language processing filters from FILE, then use these filters instead of the built-in filters. Note: languages which map to the same file extension (for example: MATLAB/Objective-C/MUMPS; Pascal/PHP; Lisp/OpenCL; Lisp/Julia; Perl/Prolog) will be ignored as these require additional processing that is not expressed in language definition files. Use <b>--read-lang-def</b> to define new language filters without replacing built-in filters (see also <b>--write-lang-def</b>, <b>--write-lang-def-incl-dup</b>).</dd> 
<dt><b>--git</b></dt> 
<dd>Forces the inputs to be interpreted as git targets (commit hashes, branch names, et cetera) if these are not first identified as file or directory names. This option overrides the --vcs=git logic if this is given; in other words, --git gets its list of files to work on directly from git using the hash or branch name rather than from 'git ls-files'. This option can be used with --diff to perform line count diffs between git commits, or between a git commit and a file, directory, or archive. Use -v/--verbose to see the git system commands cloc issues.</dd> 
<dt><b>--git-diff-rel</b></dt> 
<dd>Same as <b>--git --diff</b>, or just <b>--diff</b> if the inputs are recognized as git targets. Only files which have changed in either commit are compared.</dd> 
<dt><b>--git-diff-all</b></dt> 
<dd>Git diff strategy #2: compare all files in the repository between the two commits.</dd> 
<dt><b>--ignore-whitespace</b></dt> 
<dd>Ignore horizontal white space when comparing files with <b>--diff</b>. See also <b>--ignore-case</b>.</dd> 
<dt><b>--ignore-case</b></dt> 
<dd>Ignore changes in case within file contents; consider upper- and lowercase letters equivalent when comparing files with <b>--diff</b>. See also <b>--ignore-whitespace</b>.</dd> 
<dt><b>--ignore-case-ext</b></dt> 
<dd>Ignore case of file name extensions. This will cause problems counting some languages (specifically, .c and .C are associated with C and C++; this switch would count .C files as C rather than C++ on *nix operating systems). File name case insensitivity is always true on Windows.</dd> 
<dt><b>--ignore-regex</b></dt> 
<dd>Ignore lines in source files that match the given Perl regular expression for the given language(s). This option can be specified multiple times. Language names are comma separated and are followed by the pipe character and the regular expression. Use * to match all languages. Examples:  <pre>  --ignore-regex='C,Java,C++|^\s*[{};]\s*$'
  --ignore-regex='*|DEBUG|TEST\s+ONLY'
    </pre> <p>These filters are applied after comments are removed. Use --strip-comments=EXT to create new files that show these filters applied. The primary use case is to ignore lines containing only braces, brackets, or puctuation.</p> </dd> 
<dt><b>--include-submodules</b></dt> 
<dd>When using <b>--vcs=git</b>, include files in git submodules.</dd> 
<dt><b>--lang-no-ext=LANG</b></dt> 
<dd>Count files without extensions using the LANG counter. This option overrides internal logic for files without extensions (where such files are checked against known scripting languages by examining the first line for &quot;#!&quot;). See also <b>--force-lang</b>, <b>--script-lang</b>.</dd> 
<dt><b>--max-file-size=MB</b></dt> 
<dd>Skip files larger than &quot;MB&quot; megabytes when traversing directories. By default, &quot;MB&quot;=100. cloc's memory requirement is roughly twenty times larger than the largest file so running with files larger than 100 MB on a computer with less than 2 GB of memory will cause problems. Note: this check does not apply to files explicitly passed as command line arguments.</dd> 
<dt><b>--no-autogen[=list]</b></dt> 
<dd>Ignore files generated by code-production systems such as GNU autoconf. To see a list of these files (then exit), run with <b>--no-autogen list</b> See also <b>--autoconf</b>.</dd> 
<dt><b>--no-recurse</b></dt> 
<dd>Count files in the given directories without recursively descending below them.</dd> 
<dt><b>--only-count-files</b></dt> 
<dd>Only count files by language. Blank, comment, and code counts will be zero.</dd> 
<dt><b>--original-dir</b></dt> 
<dd>Only effective in combination with <b>--strip-comments</b>. Write the stripped files to the same directory as the original files.</dd> 
<dt><b>--read-binary-files</b></dt> 
<dd>Process binary files in addition to text files. This is usually a bad idea and should only be attempted with text files that have embedded binary data.</dd> 
<dt><b>--read-lang-def=FILE</b></dt> 
<dd>Load new language processing filters from FILE and merge them with those already known to cloc. If FILE defines a language cloc already knows about, cloc's definition will take precedence. Use <b>--force-lang-def</b> to over-ride cloc's definitions. (see also <b>--write-lang-def</b>).</dd> 
<dt><b>--script-lang=LANG,S</b></dt> 
<dd>Process all files that invoke &quot;S&quot; as a &quot;#!&quot; scripting language with the counter for language LANG. For example, files that begin with &quot;#!/usr/local/bin/perl5.8.8&quot; will be counted with the Perl counter by using  <pre>        --script-lang=Perl,perl5.8.8
    </pre> <p>The language name is case insensitive but the name of the script language executable, &quot;S&quot;, must have the right case. This option can be specified multiple times. See also <b>--force-lang</b>.</p> </dd> 
<dt><b>--sdir=DIR</b></dt> 
<dd>Use DIR as the scratch directory instead of letting <i>File::Temp</i> chose the location. Files written to this location are not removed at the end of the run (as they are with <i>File::Temp</i>).</dd> 
<dt><b>--skip-leading=N[,ext]</b></dt> 
<dd> <pre> Skip the first &lt;N&gt; lines of each file.  If a
comma separated list of extensions is also given,
only skip lines from those file types.  Example:
        --skip-leading=10,cpp,h
    </pre> <p>will skip the first ten lines of *.cpp and *.h files. This is useful for ignoring boilerplate text.</p> </dd> 
<dt><b>--skip-uniqueness</b></dt> 
<dd>Skip the file uniqueness check. This will give a performance boost at the expense of counting files with identical contents multiple times (if such duplicates exist).</dd> 
<dt><b>--stat</b></dt> 
<dd>Some file systems (AFS, CD-ROM, FAT, HPFS, SMB) do not have directory 'nlink' counts that match the number of its subdirectories. Consequently cloc may undercount or completely skip the contents of such file systems. This switch forces File::Find to stat directories to obtain the correct count. File search speed will decrease. See also <b>--follow-links</b>.</dd> 
<dt><b>--stdin-name=FILE</b></dt> 
<dd>Count lines streamed via <i>STDIN</i> as if they came from a file named FILE.</dd> 
<dt><b>--strip-code=EXT</b></dt> 
<dd>For each file processed, write to the current directory a version of the file which has blank and code lines removed. The name of each stripped file is the original file name with &quot;.EXT&quot; appended to it. It is written to the current directory unless <b>--original-dir</b> is on.</dd> 
<dt><b>--strip-comments=EXT</b></dt> 
<dd>For each file processed, write to the current directory a version of the file which has blank and commented lines removed (in-line comments persist). The name of each stripped file is the original file name with &quot;.EXT&quot; appended to it. It is written to the current directory unless <b>--original-dir</b> is on.</dd> 
<dt><b>--strip-str-comments</b></dt> 
<dd>Replace comment markers embedded in strings with 'xx'. This attempts to work around a limitation in Regexp::Common::Comment where comment markers embedded in strings are seen as actual comment markers and not strings, often resulting in a 'Complex regular subexpression recursion limit' warning and incorrect counts. There are two disadvantages to using this switch: 1/code count performance drops, and 2/code generated with <b>--strip-comments</b> will contain different strings where ever embedded comments are found.</dd> 
<dt><b>--sum-reports</b></dt> 
<dd>Input arguments are report files previously created with the <b>--report-file</b> option. Makes a cumulative set of results containing the sum of data from the individual report files.</dd> 
<dt><b>--timeout=N</b></dt> 
<dd>Ignore files which take more than &lt;N&gt; seconds to process at any of the language's filter stages. The default maximum number of seconds spent on a filter stage is the number of lines in the file divided by one thousand. Setting <b>N</b> to 0 allows unlimited time. See also <b>--diff-timeout</b>.</dd> 
<dt><b>--processes=NUM</b></dt> 
<dd>[Available only on systems with a recent version of the Parallel::ForkManager module. Not available on Windows.] Sets the maximum number of cores that cloc uses. The default value of 0 disables multiprocessing.</dd> 
<dt><b>--unix</b></dt> 
<dd>Over-ride the operating system detection logic and run in UNIX mode. See also <b>--windows</b>, <b>--show-os</b>.</dd> 
<dt><b>--use-sloccount</b></dt> 
<dd>If SLOCCount is installed, use its compiled executables c_count, java_count, pascal_count, php_count, and xml_count instead of cloc's counters. SLOCCount's compiled counters are substantially faster than cloc's and may give a performance improvement when counting projects with large files. However, these cloc-specific features will not be available: <b>--diff</b>, <b>--count-and-diff</b>, <b>--strip-comments</b>, <b>--unicode</b>.</dd> 
<dt><b>--windows</b></dt> 
<dd>Over-ride the operating system detection logic and run in Microsoft Windows mode. See also <b>--unix</b>, <b>--show-os</b>.</dd>
</dl> <h3>Filter Options</h3>
<dl> 
<dt><b>--include-content=REGEX</b></dt> 
<dd>Only count files containing text that matches the given regular expression.</dd> 
<dt><b>--exclude-content=REGEX</b></dt> 
<dd>Exclude files containing text that matches the given regular expression.</dd> 
<dt><b>--exclude-dir=DIR1[,DIR2 ...]</b></dt> 
<dd>Exclude the given comma separated directories from being scanned. For example:  <pre>        --exclude-dir=.cache,test
    </pre> <p>will skip all files that match &quot;/.cache/&quot; or &quot;/test/&quot; as part of their path. Directories named &quot;.bzr&quot;, &quot;.cvs&quot;, &quot;.hg&quot;, &quot;.git&quot;, and &quot;.svn&quot; are always excluded. This option only works with individual directory names so including file path separators is not allowed. Use <b>--fullpath</b> and <b>--not-match-d=REGEX</b> to supply a regex matching multiple subdirectories.</p> </dd> 
<dt><b>--exclude-ext=EXT1[,EXT2 ...]</b></dt> 
<dd>Do not count files having the given file name extensions.</dd> 
<dt><b>--exclude-lang=L1[,L2[...]]</b></dt> 
<dd>Exclude the given comma separated languages from being counted.</dd> 
<dt><b>--exclude-list-file=FILE</b></dt> 
<dd>Ignore files and/or directories whose names appear in FILE. FILE should have one file name per line. Only exact matches are ignored; relative path names will be resolved starting from the directory where cloc is invoked. See also <b>--list-file</b>, <b>--config</b>.</dd> 
<dt><b>--fullpath</b></dt> 
<dd>Modifies the behavior of <b>--match-f</b> or <b>--not-match-f</b> to include the file's path in the regex, not just the file's basename. (This does not expand each file to include its absolute path, instead it uses as much of the path as is passed in to cloc.)</dd> 
<dt><b>--include-ext=&lt;ext1</b>[,ext2[...]]&gt;</dt> 
<dd>Count only languages having the given comma separated file extensions. Use <b>--show-ext</b> to see the recognized extensions.</dd> 
<dt><b>--include-lang=L1[,L2 ...]</b></dt> 
<dd>Count only the given comma separated, case-insensitive languages L1, L2, L3, et cetera.</dd> 
<dt><b>--match-d=REGEX</b></dt> 
<dd>Only count files in directories matching the Perl regex. For example  <pre>     --match-d='/(src|include)/'
    </pre> <p>only counts files in directory paths containing &quot;/src/&quot; or &quot;/include/&quot;.</p> </dd> 
<dt><b>--not-match-d=REGEX</b></dt> 
<dd>Count all files except in directories matching the Perl regex. Only the trailing directory name is compared, for example, when counting in &quot;/usr/local/lib&quot;, only &quot;lib&quot; is compared to the regex. Add <b>--fullpath</b> to compare parent directories to the regex. Do not include file path separators at the beginning or end of the regex. This switch may be repeated.</dd> 
<dt><b>--match-f=REGEX</b></dt> 
<dd>Only count files whose basenames match the Perl regex. For example this only counts files at start with Widget or widget:  <pre>     --match-f='^[Ww]idget'
    </pre> <p>Add <b>--fullpath</b> to include parent directories in the regex instead of just the basename.</p> </dd> 
<dt><b>--not-match-f=REGEX</b></dt> 
<dd>Count all files except those whose basenames match the Perl regex. Add <b>--fullpath</b> to include parent directories in the regex instead of just the basename. This switch may be repeated.</dd> 
<dt><b>--skip-archive=REGEX</b></dt> 
<dd>Ignore files that end with the given Perl regular expression. For example, if given  <pre>        --skip-archive='(zip|tar(\.(gz|Z|bz2|xz|7z))?)'
    </pre> <p>the code will skip files that end with .zip, .tar, .tar.gz, .tar.Z, .tar.bz2, .tar.xz, and .tar.7z.</p> </dd> 
<dt><b>--skip-win-hidden</b></dt> 
<dd>On Windows, ignore hidden files.</dd>
</dl> <h3>Debug Options</h3>
<dl> 
<dt><b>--categorized=FILE</b></dt> 
<dd>Save file sizes in bytes, identified languages and names of categorized files to FILE.</dd> 
<dt><b>--counted=FILE</b></dt> 
<dd>Save names of processed source files to FILE. See also <b>--found</b>, <b>--ignored</b>, <b>--unique</b>.</dd> 
<dt><b>--diff-alignment=FILE</b></dt> 
<dd>Write to FILE a list of files and file pairs showing which files were added, removed, and/or compared during a run with <b>--diff</b>. This switch forces the <b>--diff</b> mode on.</dd> 
<dt><b>--explain=LANG</b></dt> 
<dd>Print the filters used to remove comments for language LANG and exit. In some cases the filters refer to Perl subroutines rather than regular expressions. An examination of the source code may be needed for further explanation.</dd> 
<dt><b>--help</b></dt> 
<dd>Print cloc's internal usage information and exit.</dd> 
<dt><b>--found=FILE</b></dt> 
<dd>Save names of every file found to FILE. See also <b>--counted</b>, <b>--ignored</b>, <b>--unique</b>.</dd> 
<dt><b>--ignored=FILE</b></dt> 
<dd>Save names of ignored files and the reason they were ignored to FILE. See also <b>--counted</b>, <b>--found</b>, <b>--unique</b>.</dd> 
<dt><b>--print-filter-stages</b></dt> 
<dd>Print to <i>STDOUT</i> processed source code before and after each filter is applied.</dd> 
<dt><b>--show-ext[=EXT]</b></dt> 
<dd>Print information about all known (or just the given) file extensions and exit.</dd> 
<dt><b>--show-errors[=EXT]</b></dt> 
<dd>Used with <b>--quiet</b>, print error messages (if any).</dd> 
<dt><b>--show-lang[=LANG]</b></dt> 
<dd>Print information about all known (or just the given) languages and exit.</dd> 
<dt><b>--show-os</b></dt> 
<dd>Print the value of the operating system mode and exit. See also <b>--unix</b>, <b>--windows</b>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress all information messages except the final output. See also <b>--shwow-errors</b>.</dd> 
<dt><b>--unique=FILE</b></dt> 
<dd>Save names of ignored files and the reason they were ignored to FILE. See also <b>--counted</b>, <b>--found</b>, <b>--ignored</b>.</dd> 
<dt><b>-v[=N]</b></dt> 
<dd>Turn on verbose with optional numeric value.</dd> 
<dt><b>--verbose[=N]</b></dt> 
<dd>Long form of <b>-v</b>.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version of this program and exit.</dd> 
<dt><b>--write-lang-def=FILE</b></dt> 
<dd>Writes to FILE the language processing filters then exits. Useful as a first step to creating custom language definitions. Note: languages which map to the same file extension will be excluded. See also <b>--force-lang-def</b>, <b>--read-lang-def</b>.</dd> 
<dt><b>--write-lang-def-incl-dup=FILE</b></dt> 
<dd>Same as <b>--write-lang-def</b>, but includes duplicated extensions. This generates a problematic language definition file because cloc will refuse to use it until duplicates are removed.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--3</b></dt> 
<dd>Print third-generation language output. (This option can cause report summation to fail if some reports were produced with this option while others were produced without it.)</dd> 
<dt><b>--by-percent X</b></dt> 
<dd>Instead of comment and blank line counts, show these values as percentages based on the value of X in the denominator, where X is one of <br/> c meaning lines of code <br/> cm meaning lines of code + comments <br/> cb meaning lines of code + blanks <br/> cmb meaning lines of code + comments + blanks <p>For example, if using method 'c' and your code has twice as many lines of comments as lines of code, the value in the comment column will be 200%. The code column remains a line count.</p> </dd> 
<dt><b>--csv</b></dt> 
<dd>Write the results as comma separated values.</dd> 
<dt><b>--csv-delimiter=C</b></dt> 
<dd>Use the character C as the delimiter for comma separated files instead of ,. This switch forces <b>--csv</b> to be on.</dd> 
<dt><b>--file-encoding=E</b></dt> 
<dd>Write output files using the <b>E</b> encoding instead of the default ASCII (<b>E</b> = 'UTF-7'). Examples: 'UTF-16', 'euc-kr', 'iso-8859-16'. Known encodings can be printed with <br/> perl -MEncode -e 'print join(&quot;\n&quot;, Encode-&gt;encodings(&quot;:all&quot;)), &quot;\n&quot;'</dd> 
<dt><b>--fmt=N</b></dt> 
<dd>Alternate text output format where <b>N</b> is a number from 1 to 5, or -1 to -5. 'total lines' means the sum of code, comment, and blank lines. Negative values are the same as the positive values but retain, instead of deleting, the intermediate JSON file that is written. The JSON file name is randomly generated unless --out/--report-file is given. The formats are: <br/> 1: by language (same as cloc default output) <br/> 2: by language with an extra column for total lines <br/> 3: by file with language <br/> 4: by file with a total lines column <br/> 5: by file with language and a total lines column</dd> 
<dt><b>--hide-rate</b></dt> 
<dd>Do not show line and file processing rates in the output header. This makes output deterministic.</dd> 
<dt><b>--json</b></dt> 
<dd>Write the results in JavaScript Object Notation (JSON).</dd> 
<dt><b>--md</b></dt> 
<dd>Write the results as Markdown-formatted text.</dd> 
<dt><b>--out=FILE</b></dt> 
<dd>Synonym for <b>--report-file=FILE</b>.</dd> 
<dt><b>--progress-rate=N</b></dt> 
<dd>Show progress update after every N files are processed (default N=100). Set N to 0 to suppress progress output; useful when redirecting output to <i>STDOUT</i>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress all information messages except for the final report.</dd> 
<dt><b>--report-file=FILE</b></dt> 
<dd>Write the results to FILE instead of standard output.</dd> 
<dt><b>--summary-cutoff=X:N</b></dt> 
<dd>Aggregate to 'Other' results having X lines below N where X is one of <br/> c meaning lines of code <br/> f meaning files <br/> m meaning lines of comments <br/> cm meaning lines of code + comments Appending a percent sign to N changes the calculation from straight count to percentage. Ignored with --diff or --by-file.</dd> 
<dt><b>--sql=FILE</b></dt> 
<dd>Write results as SQL CREATE and INSERT statements which can be read by a database program such as SQLite. If FILE is <b>-</b>, output is sent to <i>STDOUT</i>.</dd> 
<dt><b>--sql-append</b></dt> 
<dd>Append SQL insert statements to the file specified by <b>--sql</b> and do not generate table creation option.</dd> 
<dt><b>--sql-project=NAME</b></dt> 
<dd>Use <b>name</b> as the project identifier for the current run. Only valid with the <b>--sql</b> option.</dd> 
<dt><b>--sql-style=STYLE</b></dt> 
<dd>Write SQL statements in the given style instead of the default SQLite format. Styles include <b>Oracle</b> and <b>Named_Columns</b>.</dd> 
<dt><b>--sum-one</b></dt> 
<dd>For plain text reports, show the SUM: output line even if only one input file is processed.</dd> 
<dt><b>--xml</b></dt> 
<dd>Write the results in XML.</dd> 
<dt><b>--xsl[=FILE]</b></dt> 
<dd>Reference FILE as an XSL stylesheet within the XML output. If FILE is not given, writes a default stylesheet, cloc.xsl. This switch forces <b>--xml</b> to be on.</dd> 
<dt><b>--yaml</b></dt> 
<dd>Write the results in YAML.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Count the lines of code in the Perl 5.10.0 compressed tar file on a UNIX-like operating system:</p>

<pre>  cloc perl-5.10.0.tar.gz
</pre>
<p>Count the changes in files, code, and comments between Python releases 2.6.6 and 2.7:</p>

<pre>  cloc --diff Python-2.6.6.tar.bz  Python-2.7.tar.bz2
</pre>
<p>To see how cloc aligns files for comparison between two code bases, use the <b>--diff-alignment=FILE</b> option. Here the alignment information is written to &quot;align.txt&quot;:</p>

<pre>  cloc --diff-alignment=align.txt gcc-4.4.0.tar.bz2  gcc-4.5.0.tar.bz2
</pre>
<p>Count file, code, and comment changes between two git commits:</p>

<pre>  cloc --git --diff b409850824 HEAD
</pre>
<p>Print the recognized languages:</p>

<pre>  cloc --show-lang
</pre>
<p>Remove comments from &quot;foo.c&quot; and save the result in &quot;foo.c.nc&quot; (&quot;nc&quot; is an arbitrary extension; used here to denote &quot;no comments&quot;):</p>

<pre>  cloc --strip-comments=nc foo.c
</pre>
<p>Additional examples can be found at &lt;https://github.com/AlDanial/cloc&gt;.</p> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>FILES</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sloccount/">sloccount</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The cloc program was written by Al Danial &lt;al.danial@gmail.com&gt; and is Copyright (C) 2006-2026 &lt;al.danial@gmail.com&gt;.</p>
<p>The manual page was originally written by Jari Aalto &lt;jari.aalto@cante.net&gt;.</p>
<p>Both the code and documentation is released under the GNU GPL version 2 or (at your option) any later version. For more information about license, visit &lt;http://www.gnu.org/copyleft/gpl.html&gt;.</p>
