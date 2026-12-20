---

title: "find(1)"
name: "find"
section: "1"
letter: "f"
url: "/docs/linux/man/1-find/"
description: "find – search for files in a directory hierarchy"
---

<p>find – search for files in a directory hierarchy</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>find</b></dt> 
<dd>[<b>-H</b>] [<b>-L</b>] [<b>-P</b>] [<b>-D </b><i>debugopts</i>] [<b>-O</b><i>level</i>] [<i>starting-point</i>...] [<i>expression</i>]</dd>
</dl><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>find</b>. GNU <b>find</b> searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right, according to the rules of precedence (see section OPERATORS), until the outcome is known (the left hand side is false for <i>and</i> operations, true for <i>or</i>), at which point <b>find</b> moves on to the next file name. If no starting-point is specified, `.' is assumed.</p>
<p>If you are using <b>find</b> in an environment where security is important (for example if you are using it to search directories that are writable by other users), you should read the `Security Considerations' chapter of the findutils documentation, which is called <b>Finding Files</b> and comes with findutils. That document also includes a lot more detail and discussion than this manual page, so you may find it a more useful source of information.</p> <h2>OPTIONS</h2>
<p>The <b>-H</b>, <b>-L</b> and <b>-P</b> options control the treatment of symbolic links. Command-line arguments following these are taken to be names of files or directories to be examined, up to the first argument that begins with `-', or the argument `(' or `!'. That argument and any following arguments are taken to be the expression describing what is to be searched for. If no paths are given, the current directory is used. If no expression is given, the expression <b>-print</b> is used (but you should probably consider using <b>-print0</b> instead, if the output is going to be read by another program).</p>
<p>This manual page talks about `options' within the expression list. These options control the behaviour of <b>find</b> but are specified immediately after the last path name. The five `real' options <b>-H</b>, <b>-L</b>, <b>-P</b>, <b>-D</b> and <b>-O</b> must appear before the first path name, if at all. A double dash <b>--</b> could theoretically be used to signal that any remaining arguments are not options, but this does not really work due to the way <b>find</b> determines the end of the following path arguments: it does that by reading until an expression argument comes (which also starts with a `-'). Now, if a path argument would start with a `-', then <b>find</b> would treat it as expression argument instead. Thus, to ensure that all start points are taken as such, and especially to prevent that wildcard patterns expanded by the calling shell are not mistakenly treated as expression arguments, it is generally safer to prefix wildcards or dubious path names with either `./' or to use absolute path names starting with '/'. Alternatively, it is generally safe though non-portable to use the GNU option <b>-files0-from</b> to pass arbitrary starting points to <b>find</b>.</p>
<dl> 
<dt>-P</dt> 
<dd>Never follow symbolic links. This is the default behaviour. When <b>find</b> examines or prints information about files, and the file is a symbolic link, the information used shall be taken from the properties of the symbolic link itself.</dd> 
<dt>-L</dt> 
<dd>Follow symbolic links. When <b>find</b> examines or prints information about files, the information used shall be taken from the properties of the file to which the link points, not from the link itself (unless it is a broken symbolic link or <b>find</b> is unable to examine the file to which the link points). Use of this option implies <b>-noleaf</b>. If you later use the <b>-P</b> option, <b>-noleaf</b> will still be in effect. If <b>-L</b> is in effect and <b>find</b> discovers a symbolic link to a subdirectory during its search, the subdirectory pointed to by the symbolic link will be searched.</dd> 
 
<dd>When the <b>-L</b> option is in effect, the <b>-type</b> predicate will always match against the type of the file that a symbolic link points to rather than the link itself (unless the symbolic link is broken). Actions that can cause symbolic links to become broken while <b>find</b> is executing (for example <b>-delete</b>) can give rise to confusing behaviour. Using <b>-L</b> causes the <b>-lname</b> and <b>-ilname</b> predicates always to return false.</dd> 
<dt>-H</dt> 
<dd>Do not follow symbolic links, except while processing the command line arguments. When <b>find</b> examines or prints information about files, the information used shall be taken from the properties of the symbolic link itself. The only exception to this behaviour is when a file specified on the command line is a symbolic link, and the link can be resolved. For that situation, the information used is taken from whatever the link points to (that is, the link is followed). The information about the link itself is used as a fallback if the file pointed to by the symbolic link cannot be examined. If <b>-H</b> is in effect and one of the paths specified on the command line is a symbolic link to a directory, the contents of that directory will be examined (though of course <b>-maxdepth 0</b> would prevent this).</dd>
</dl>
<p>If more than one of <b>-H</b>, <b>-L</b> and <b>-P</b> is specified, each overrides the others; the last one appearing on the command line takes effect. Since it is the default, the <b>-P</b> option should be considered to be in effect unless either <b>-H</b> or <b>-L</b> is specified.</p>
<p>GNU <b>find</b> frequently stats files during the processing of the command line itself, before any searching has begun. These options also affect how those arguments are processed. Specifically, there are a number of tests that compare files listed on the command line against a file we are currently considering. In each case, the file specified on the command line will have been examined and some of its properties will have been saved. If the named file is in fact a symbolic link, and the <b>-P</b> option is in effect (or if neither <b>-H</b> nor <b>-L</b> were specified), the information used for the comparison will be taken from the properties of the symbolic link. Otherwise, it will be taken from the properties of the file the link points to. If <b>find</b> cannot follow the link (for example because it has insufficient privileges or the link points to a nonexistent file) the properties of the link itself will be used.</p>
<p>When the <b>-H</b> or <b>-L</b> options are in effect, any symbolic links listed as the argument of <b>-newer</b> will be dereferenced, and the timestamp will be taken from the file to which the symbolic link points. The same consideration applies to <b>-newerXY</b>, <b>-anewer</b> and <b>-cnewer</b>.</p>
<p>The <b>-follow</b> option has a similar effect to <b>-L</b>, though it takes effect at the point where it appears (that is, if <b>-L</b> is not used but <b>-follow</b> is, any symbolic links appearing after <b>-follow</b> on the command line will be dereferenced, and those before it will not).</p>
<dl> 
<dt>-D debugopts</dt> 
<dd>Print diagnostic information; this can be helpful to diagnose problems with why <b>find</b> is not doing what you want. The list of debug options should be comma separated. Compatibility of the debug options is not guaranteed between releases of findutils. For a complete list of valid debug options, see the output of <b>find -D help</b>. Valid debug options include</dd>
</dl> <dl> 
<dt>exec</dt> 
<dd>Show diagnostic information relating to -exec, -execdir, -ok and -okdir</dd> 
<dt>opt</dt> 
<dd>Prints diagnostic information relating to the optimisation of the expression tree; see the -O option.</dd> 
<dt>rates</dt> 
<dd>Prints a summary indicating how often each predicate succeeded or failed.</dd> 
<dt>search</dt> 
<dd>Navigate the directory tree verbosely.</dd> 
<dt>stat</dt> 
<dd>Print messages as files are examined with the <b>stat</b> and <b>lstat</b> system calls. The <b>find</b> program tries to minimise such calls.</dd> 
<dt>tree</dt> 
<dd>Show the expression tree in its original and optimized form.</dd> 
<dt>all</dt> 
<dd>Enable all of the other debug options (but <b>help</b>).</dd> 
<dt>help</dt> 
<dd>Explain the debugging options.</dd>
</dl> <dl> 
<dt>-O<i>level</i> </dt> 
<dd>Enables query optimisation. The <b>find</b> program reorders tests to speed up execution while preserving the overall effect; that is, predicates with side effects are not reordered relative to each other. The optimisations performed at each optimisation level are as follows.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Equivalent to optimisation level 1.</dd> 
<dt>1</dt> 
<dd>This is the default optimisation level and corresponds to the traditional behaviour. Expressions are reordered so that tests based only on the names of files (for example <b>-name</b> and <b>-regex</b>) are performed first.</dd> 
<dt>2</dt> 
<dd>Any <b>-type</b> or <b>-xtype</b> tests are performed after any tests based only on the names of files, but before any tests that require information from the inode. On many modern versions of Unix, file types are returned by <b>readdir()</b> and so these predicates are faster to evaluate than predicates which need to stat the file first. If you use the <b>-fstype <i>FOO</i></b> predicate and specify a filesystem type <i>FOO</i> which is not known (that is, present in <i>/etc/mtab</i>) at the time <b>find</b> starts, that predicate is equivalent to <b>-false</b>.</dd> 
<dt>3</dt> 
<dd>At this optimisation level, the full cost-based query optimizer is enabled. The order of tests is modified so that cheap (i.e. fast) tests are performed first and more expensive ones are performed later, if necessary. Within each cost band, predicates are evaluated earlier or later according to whether they are likely to succeed or not. For <b>-o</b>, predicates which are likely to succeed are evaluated earlier, and for <b>-a</b>, predicates which are likely to fail are evaluated earlier.</dd>
</dl> <dl> 
 
<dd>The cost-based optimizer has a fixed idea of how likely any given test is to succeed. In some cases the probability takes account of the specific nature of the test (for example, <b>-type f</b> is assumed to be more likely to succeed than <b>-type c</b>). The cost-based optimizer is currently being evaluated. If it does not actually improve the performance of <b>find</b>, it will be removed again. Conversely, optimisations that prove to be reliable, robust and effective may be enabled at lower optimisation levels over time. However, the default behaviour (i.e. optimisation level 1) will not be changed in the 4.3.x release series. The findutils test suite runs all the tests on <b>find</b> at each optimisation level and ensures that the result is the same.</dd> 
 
<dd>The re-ordering of operations performed by the cost-based optimizer can result in user-visible behaviour change. For example, the <b>-readable</b> and <b>-empty</b> predicates are sensitive to re-ordering. If they are run in the order <b>-empty -readable</b>, an error message will be issued for unreadable directories. If they are run in the order <b>-readable -empty</b> no error message will be issued. This is the reason why such operation re-ordering is not performed at the default optimisation level.</dd>
</dl> <h2>EXPRESSION</h2>
<p>The part of the command line after the list of starting points is the <i>expression</i>. This is a kind of query specification describing how we match files and what we do with the files that were matched. An expression is composed of a sequence of things:</p>
<dl> 
<dt>Tests</dt> 
<dd>Tests return a true or false value, usually on the basis of some property of a file we are considering. The <b>-empty</b> test for example is true only when the current file is empty.</dd> 
<dt>Actions</dt> 
<dd>Actions have side effects (such as printing something on the standard output) and return either true or false, usually based on whether or not they are successful. The <b>-print</b> action for example prints the name of the current file on the standard output.</dd> 
<dt>Global options</dt> 
<dd>Global options affect the operation of tests and actions specified on any part of the command line. Global options always return true. The <b>-depth</b> option for example makes <b>find</b> traverse the file system in a depth-first order.</dd> 
<dt>Positional options</dt> 
<dd>Positional options affect only tests or actions which follow them. Positional options always return true. The <b>-regextype</b> option for example is positional, specifying the regular expression dialect for regular expressions occurring later on the command line.</dd> 
<dt>Operators</dt> 
<dd>Operators join together the other items within the expression. They include for example <b>-o</b> (meaning logical OR) and <b>-a</b> (meaning logical AND). Where an operator is missing, <b>-a</b> is assumed.</dd>
</dl>
<p>The <b>-print</b> action is performed on all files for which the whole expression is true, unless it contains an action other than <b>-prune</b> or <b>-quit</b>. Actions which inhibit the default <b>-print</b> are <b>-delete</b>, <b>-exec</b>, <b>-execdir</b>, <b>-fls</b>, <b>-fprint</b>, <b>-fprint0</b>, <b>-fprintf</b>, <b>-ls</b>, <b>-ok</b>, <b>-okdir</b>, <b>-print0</b>, <b>-printf</b> and <b>-print</b>.</p>
<p>The <b>-delete</b> action also acts like an option (since it implies <b>-depth</b>).</p> <h3>POSITIONAL OPTIONS</h3>
<p>Positional options always return true. They affect only tests occurring later on the command line.</p>
<dl> 
<dt>-daystart</dt> 
<dd>Measure times (for <b>-amin</b>, <b>-atime</b>, <b>-cmin</b>, <b>-ctime</b>, <b>-mmin</b>, and <b>-mtime</b>) from the beginning of today rather than from 24 hours ago. This option only affects tests which appear later on the command line.</dd> 
<dt>-follow </dt> 
<dd>Deprecated; use the <b>-L</b> option instead. Dereference symbolic links. Implies <b>-noleaf</b>. The <b>-follow</b> option affects only those tests which appear after it on the command line. Unless the <b>-H</b> or <b>-L</b> option has been specified, the position of the <b>-follow</b> option changes the behaviour of the <b>-newer</b> predicate; any files listed as the argument of <b>-newer</b> will be dereferenced if they are symbolic links. The same consideration applies to <b>-newerXY</b>, <b>-anewer</b> and <b>-cnewer</b>. Similarly, the <b>-type</b> predicate will always match against the type of the file that a symbolic link points to rather than the link itself. Using <b>-follow</b> causes the <b>-lname and</b> <b>-ilname</b> predicates always to return false.</dd> 
<dt>-regextype <i>type</i></dt> 
<dd>Changes the regular expression syntax understood by <b>-regex</b> and <b>-iregex</b> tests which occur later on the command line. To see which regular expression types are known, use <b>-regextype help</b>. The Texinfo documentation (see <b>SEE</b> <b>ALSO</b>) explains the meaning of and differences between the various types of regular expression. If you do not use this option, find behaves as if the regular expression type <b>emacs</b> had been specified.</dd> 
<dt>-warn, -nowarn</dt> 
<dd>Turn warning messages on or off. These warnings apply only to the command line usage, not to any conditions that <b>find</b> might encounter when it searches directories. The default behaviour corresponds to <b>-warn</b> if standard input is a tty, and to <b>-nowarn</b> otherwise. If a warning message relating to command-line usage is produced, the exit status of <b>find</b> is not affected. If the <b>POSIXLY_CORRECT</b> environment variable is set, and <b>-warn</b> is also used, it is not specified which, if any, warnings will be active.</dd>
</dl> <h3>GLOBAL OPTIONS</h3>
<p>Global options always return true. Global options take effect even for tests which occur earlier on the command line. To prevent confusion, global options should be specified on the command-line after the list of start points, just before the first test, positional option or action. If you specify a global option in some other place, <b>find</b> will issue a warning message explaining that this can be confusing.</p>
<p>The global options occur after the list of start points, and so are not the same kind of option as <b>-L</b>, for example.</p>
<dl> 
<dt>-d</dt> 
<dd>A synonym for -depth, for compatibility with FreeBSD, NetBSD, MacOS X and OpenBSD.</dd> 
<dt>-depth</dt> 
<dd>Process each directory's contents before the directory itself. The -delete action also implies <b>-depth</b>.</dd> 
<dt>-files0-from <i>file</i></dt> 
<dd>Read the starting points from <i>file</i> instead of getting them on the command line. In contrast to the known limitations of passing starting points via arguments on the command line, namely the limitation of the amount of file names, and the inherent ambiguity of file names clashing with option names, using this option allows to safely pass an arbitrary number of starting points to <b>find</b>.</dd> 
 
<dd>Using this option and passing starting points on the command line is mutually exclusive, and is therefore not allowed at the same time.</dd> 
 
<dd>The <i>file</i> argument is mandatory. One can use <b>-files0-from -</b> to read the list of starting points from the <i>standard input</i> stream, and e.g. from a pipe. In this case, the actions <b>-ok</b> and <b>-okdir</b> are not allowed, because they would obviously interfere with reading from <i>standard input</i> in order to get a user confirmation.</dd> 
 
<dd>The starting points in <i>file</i> have to be separated by ASCII NUL characters. Two consecutive NUL characters, i.e., a starting point with a Zero-length file name is not allowed and will lead to an error diagnostic followed by a non-Zero exit code later.</dd> 
 
<dd>In the case the given <i>file</i> is empty, <b>find</b> does not process any starting point and therefore will exit immediately after parsing the program arguments. This is unlike the standard invocation where <b>find</b> assumes the current directory as starting point if no path argument is passed.</dd> 
 
<dd>The processing of the starting points is otherwise as usual, e.g. <b>find</b> will recurse into subdirectories unless otherwise prevented. To process only the starting points, one can additionally pass <b>-maxdepth 0</b>.</dd> 
 
<dd>Further notes: if a file is listed more than once in the input file, it is unspecified whether it is visited more than once. If the <i>file</i> is mutated during the operation of <b>find</b>, the result is unspecified as well. Finally, the seek position within the named <i>file</i> at the time <b>find</b> exits, be it with <b>-quit</b> or in any other way, is also unspecified. By &quot;unspecified&quot; here is meant that it may or may not work or do any specific thing, and that the behavior may change from platform to platform, or from <b>findutils</b> release to release.</dd> 
<dt>-help, --help</dt> 
<dd>Print a summary of the command-line usage of <b>find</b> and exit.</dd> 
<dt>-ignore_readdir_race</dt> 
<dd>Normally, <b>find</b> will emit an error message when it fails to stat a file. If you give this option and a file is deleted between the time <b>find</b> reads the name of the file from the directory and the time it tries to stat the file, no error message will be issued. This also applies to files or directories whose names are given on the command line. This option takes effect at the time the command line is read, which means that you cannot search one part of the filesystem with this option on and part of it with this option off (if you need to do that, you will need to issue two <b>find</b> commands instead, one with the option and one without it).</dd> 
 
<dd>Furthermore, <b>find</b> with the <b>-ignore_readdir_race</b> option will ignore errors of the <b>-delete</b> action in the case the file has disappeared since the parent directory was read: it will not output an error diagnostic, and the return code of the <b>-delete</b> action will be true.</dd> 
<dt>-maxdepth <i>levels</i></dt> 
<dd>Descend at most <i>levels</i> (a non-negative integer) levels of directories below the starting-points. Using <b>-maxdepth 0</b> means only apply the tests and actions to the starting-points themselves.</dd> 
<dt>-mindepth <i>levels</i></dt> 
<dd>Do not apply any tests or actions at levels less than <i>levels</i> (a non-negative integer). Using <b>-mindepth 1</b> means process all files except the starting-points.</dd> 
<dt>-mount</dt> 
<dd>Ignore files on other devices.</dd> 
<dt>-noignore_readdir_race</dt> 
<dd>Turns off the effect of <b>-ignore_readdir_race</b>.</dd> 
<dt>-noleaf </dt> 
<dd>Do not optimize by assuming that directories contain 2 fewer subdirectories than their hard link count. This option is needed when searching filesystems that do not follow the Unix directory-link convention, such as CD-ROM or MS-DOS filesystems or AFS volume mount points. Each directory on a normal Unix filesystem has at least 2 hard links: its name and its `.' entry. Additionally, its subdirectories (if any) each have a `..' entry linked to that directory. When <b>find</b> is examining a directory, after it has statted 2 fewer subdirectories than the directory's link count, it knows that the rest of the entries in the directory are non-directories (`leaf' files in the directory tree). If only the files' names need to be examined, there is no need to stat them; this gives a significant increase in search speed.</dd> 
<dt>-version, --version</dt> 
<dd>Print the <b>find</b> version number and exit.</dd> 
<dt>-xdev</dt> 
<dd>Don't descend into directories on other devices.</dd>
</dl> <h3>TESTS</h3>
<p>Some tests, for example <b>-newerXY</b> and <b>-samefile</b>, allow comparison between the file currently being examined and some reference file specified on the command line. When these tests are used, the interpretation of the reference file is determined by the options <b>-H</b>, <b>-L</b> and <b>-P</b> and any previous <b>-follow</b>, but the reference file is only examined once, at the time the command line is parsed. If the reference file cannot be examined (for example, the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call fails for it), an error message is issued, and <b>find</b> exits with a nonzero status.</p>
<p>A numeric argument <i>n</i> can be specified to tests (like <b>-amin</b>, <b>-mtime</b>, <b>-gid</b>, <b>-inum</b>, <b>-links</b>, <b>-size</b>, <b>-uid</b> and <b>-used</b>) as</p>
<dl> 
<dt><i>+n</i></dt> 
<dd>for greater than <i>n</i>,</dd> 
<dt><i>-n</i></dt> 
<dd>for less than <i>n</i>,</dd> 
<dt><i>n</i></dt> 
<dd>for exactly <i>n</i>.</dd>
</dl>
<p>Supported tests:</p>
<dl> 
<dt>-amin <i>n</i> </dt> 
<dd>File was last accessed less than, more than or exactly <i>n</i> minutes ago.</dd> 
<dt>-anewer <i>reference</i></dt> 
<dd>Like <b>-newer</b>, but test if the time of the last access of the current file is more recent than that of the last data modification of the <i>reference</i> file. In other words, this test is equivalent to <b>-neweram</b>. Fails if the timestamps are <b>equal</b>. If <i>reference</i> is a symbolic link and the <b>-H</b> option or the <b>-L</b> option is in effect, then the time of the last data modification of the file it points to is always used.</dd> 
<dt>-atime <i>n</i></dt> 
<dd>File was last accessed less than, more than or exactly <i>n</i>*24 hours ago. When <b>find</b> figures out how many 24-hour periods ago the file was last accessed, any fractional part is ignored, so to match <b>-atime +1</b>, a file has to have been accessed at least <i>two</i> days ago.</dd> 
<dt>-cmin <i>n</i> </dt> 
<dd>File's status was last changed less than, more than or exactly <i>n</i> minutes ago.</dd> 
<dt>-cnewer <i>reference</i></dt> 
<dd>Like <b>-newer</b>, but test if the time of the last status change of the current file is more recent than that of the last data modification of the <i>reference</i> file. In other words, this test is equivalent to <b>-newercm</b>. Fails if the timestamps are <b>equal</b>. If <i>reference</i> is a symbolic link and the <b>-H</b> option or the <b>-L</b> option is in effect, then the time of the last data modification of the file it points to is always used.</dd> 
<dt>-ctime <i>n</i></dt> 
<dd>File's status was last changed less than, more than or exactly <i>n</i>*24 hours ago. See the comments for <b>-atime</b> to understand how rounding affects the interpretation of file status change times.</dd> 
<dt>-empty</dt> 
<dd>File is empty and is either a regular file or a directory.</dd> 
<dt>-executable</dt> 
<dd>Matches files which are executable and directories which are searchable (in a file name resolution sense) by the current user. This takes into account access control lists and other permissions artefacts which the <b>-perm</b> test ignores. This test makes use of the <b><a href="/docs/linux/man/2-access/">access</a></b>(2) system call, and so can be fooled by NFS servers which do UID mapping (or root-squashing), since many systems implement <b><a href="/docs/linux/man/2-access/">access</a></b>(2) in the client's kernel and so cannot make use of the UID mapping information held on the server. Because this test is based only on the result of the <b><a href="/docs/linux/man/2-access/">access</a></b>(2) system call, there is no guarantee that a file for which this test succeeds can actually be executed.</dd> 
<dt>-false</dt> 
<dd>Always false.</dd> 
<dt>-fstype <i>type</i></dt> 
<dd>File is on a filesystem of type <i>type</i>. The valid filesystem types vary among different versions of Unix; an incomplete list of filesystem types that are accepted on some version of Unix or another is: ufs, 4.2, 4.3, nfs, tmp, mfs, S51K, S52K. You can use <b>-printf</b> with the %F directive to see the types of your filesystems.</dd> 
<dt>-gid <i>n</i></dt> 
<dd>File's numeric group ID is less than, more than or exactly <i>n</i>.</dd> 
<dt>-group <i>gname</i></dt> 
<dd>File belongs to group <i>gname</i> (numeric group ID allowed).</dd> 
<dt>-ilname <i>pattern</i></dt> 
<dd>Like <b>-lname</b>, but the match is case insensitive. If the <b>-L</b> option or the <b>-follow</b> option is in effect, this test returns false unless the symbolic link is broken.</dd> 
<dt>-iname <i>pattern</i></dt> 
<dd>Like <b>-name</b>, but the match is case insensitive. For example, the patterns `fo*' and `F??' match the file names `Foo', `FOO', `foo', `fOo', etc. The pattern `*foo*` will also match a file called '.foobar'.</dd> 
<dt>-inum <i>n</i> </dt> 
<dd>File has inode number smaller than, greater than or exactly <i>n</i>. It is normally easier to use the <b>-samefile</b> test instead.</dd> 
<dt>-ipath <i>pattern</i></dt> 
<dd>Like <b>-path</b>. but the match is case insensitive.</dd> 
<dt>-iregex <i>pattern</i></dt> 
<dd>Like <b>-regex</b>, but the match is case insensitive.</dd> 
<dt>-iwholename <i>pattern</i></dt> 
<dd>See -ipath. This alternative is less portable than <b>-ipath</b>.</dd> 
<dt>-links <i>n</i></dt> 
<dd>File has less than, more than or exactly <i>n</i> hard links.</dd> 
<dt>-lname <i>pattern</i></dt> 
<dd>File is a symbolic link whose contents match shell pattern <i>pattern</i>. The metacharacters do not treat `/' or `.' specially. If the <b>-L</b> option or the <b>-follow</b> option is in effect, this test returns false unless the symbolic link is broken.</dd> 
<dt>-mmin <i>n</i> </dt> 
<dd>File's data was last modified less than, more than or exactly <i>n</i> minutes ago.</dd> 
<dt>-mtime <i>n</i></dt> 
<dd>File's data was last modified less than, more than or exactly <i>n</i>*24 hours ago. See the comments for <b>-atime</b> to understand how rounding affects the interpretation of file modification times.</dd> 
<dt>-name <i>pattern</i></dt> 
<dd>Base of file name (the path with the leading directories removed) matches shell pattern <i>pattern</i>. Because the leading directories of the file names are removed, the <i>pattern</i> should not include a slash, because `-name a/b' will never match anything (and you probably want to use <b>-path</b> instead). An exception to this is when using only a slash as <i>pattern</i> (`-name /'), because that is a valid string for matching the root directory &quot;/&quot; (because the base name of &quot;/&quot; is &quot;/&quot;). A warning is issued if a `-name` pattern can never match, unless the environment variable <b>POSIXLY_CORRECT</b> is set or the option <b>-nowarn</b> is used.</dd> 
 
<dd>To ignore a directory and the files under it, use <b>-prune</b> rather than checking every file in the tree; see an example in the description of that action. Braces are not recognised as being special, despite the fact that some shells including Bash imbue braces with a special meaning in shell patterns. The filename matching is performed with the use of the <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) library function. Don't forget to enclose the pattern in quotes in order to protect it from expansion by the shell.</dd> 
<dt>-newer <i>reference</i></dt> 
<dd>Succeeds if the time of the last data modification of the current file is more recent than that of the last data modification of the <i>reference</i> file. In other words, this test is equivalent to <b>-newermm</b>, though only <b>-newer</b> is in the POSIX standard. Fails if the timestamps are <b>equal</b>. If <i>reference</i> is a symbolic link and the <b>-H</b> option or the <b>-L</b> option is in effect, then the time of the last data modification of the file it points to is always used.</dd> 
<dt>-newerXY <i>reference</i></dt> 
<dd>Succeeds if timestamp <i>X</i> of the file being considered is newer than the timestamp <i>Y</i> of the file <i>reference</i>. Fails if the timestamps are <b>equal</b>. The letters <i>X</i> and <i>Y</i> can be any of the following letters:</dd> 
 
<dd> <table> <tr> <td>a</td> <td>The access time of the file <i>reference</i></td> </tr> <tr> <td>B</td> <td>The birth time of the file <i>reference</i></td> </tr> <tr> <td>c</td> <td>The inode status change time of <i>reference</i></td> </tr> <tr> <td>m</td> <td>The modification time of the file <i>reference</i></td> </tr> <tr> <td>t</td> <td><i>reference</i> is interpreted directly as a time</td> </tr> </table> </dd> 
 
<dd>Some combinations are invalid; for example, it is invalid for <i>X</i> to be <i>t</i>. Some combinations are not implemented on all systems; for example <i>B</i> is not supported on all systems. If an invalid or unsupported combination of <i>XY</i> is specified, a fatal error results. Time specifications are interpreted as for the argument to the <b>-d</b> option of GNU <b>date</b>. If you try to use the birth time of a reference file, and the birth time cannot be determined, a fatal error message results. If you specify a test which refers to the birth time of files being examined, this test will fail for any files where the birth time is unknown.</dd> 
<dt>-nogroup</dt> 
<dd>No group corresponds to file's numeric group ID.</dd> 
<dt>-nouser</dt> 
<dd>No user corresponds to file's numeric user ID.</dd> 
<dt>-path <i>pattern</i></dt> 
<dd>File name matches shell pattern <i>pattern</i>. The metacharacters do not treat `/' or `.' specially; so, for example, <br/> <pre>find . -path &quot;./sr*sc&quot;</pre> will print an entry for a directory called <i>./src/misc</i> (if one exists). To ignore a whole directory tree, use <b>-prune</b> rather than checking every file in the tree. Note that the pattern match test applies to the whole file name, starting from one of the start points named on the command line. It would only make sense to use an absolute path name here if the relevant start point is also an absolute path. This means that this command will never match anything: <br/> <br/> <pre>find bar -path /foo/bar/myfile -print</pre> Find compares the <b>-path</b> argument with the concatenation of a directory name and the base name of the file it's examining. Since the concatenation will never end with a slash, <b>-path</b> arguments ending in a slash will match nothing (except perhaps a start point specified on the command line). The predicate <b>-path</b> is also supported by HP-UX <b>find</b> and is part of the POSIX 2008 standard.</dd> 
<dt>-perm <i>mode</i></dt> 
<dd>File's permission bits are exactly <i>mode</i> (octal or symbolic). Since an exact match is required, if you want to use this form for symbolic modes, you may have to specify a rather complex mode string. For example `-perm g=w' will only match files which have mode 0020 (that is, ones for which group write permission is the only permission set). It is more likely that you will want to use the `/' or `-' forms, for example `-perm -g=w', which matches any file with group write permission. See the <b>EXAMPLES</b> section for some illustrative examples.</dd> 
<dt>-perm -<i>mode</i></dt> 
<dd>All of the permission bits <i>mode</i> are set for the file. Symbolic modes are accepted in this form, and this is usually the way in which you would want to use them. You must specify `u', `g' or `o' if you use a symbolic mode. See the <b>EXAMPLES</b> section for some illustrative examples.</dd> 
<dt>-perm /<i>mode</i></dt> 
<dd>Any of the permission bits <i>mode</i> are set for the file. Symbolic modes are accepted in this form. You must specify `u', `g' or `o' if you use a symbolic mode. See the <b>EXAMPLES</b> section for some illustrative examples. If no permission bits in <i>mode</i> are set, this test matches any file (the idea here is to be consistent with the behaviour of <b>-perm -000</b>).</dd> 
<dt>-perm +<i>mode</i></dt> 
<dd>This is no longer supported (and has been deprecated since 2005). Use <b>-perm /<i>mode</i></b> instead.</dd> 
<dt>-readable</dt> 
<dd>Matches files which are readable by the current user. This takes into account access control lists and other permissions artefacts which the <b>-perm</b> test ignores. This test makes use of the <b><a href="/docs/linux/man/2-access/">access</a></b>(2) system call, and so can be fooled by NFS servers which do UID mapping (or root-squashing), since many systems implement <b><a href="/docs/linux/man/2-access/">access</a></b>(2) in the client's kernel and so cannot make use of the UID mapping information held on the server.</dd> 
<dt>-regex <i>pattern</i></dt> 
<dd>File name matches regular expression <i>pattern</i>. This is a match on the whole path, not a search. For example, to match a file named <i>./fubar3</i>, you can use the regular expression `.*bar.' or `.*b.*3', but not `f.*r3'. The regular expressions understood by <b>find</b> are by default Emacs Regular Expressions, but this can be changed with the <b>-regextype</b> option.</dd> 
<dt>-samefile <i>name</i></dt> 
<dd>File refers to the same inode as <i>name</i>. When <b>-L</b> is in effect, this can include symbolic links.</dd> 
<dt>-size <i>n</i>[cwbkMG]</dt> 
<dd>File uses less than, more than or exactly <i>n</i> units of space, rounding up. The following suffixes can be used:</dd>
</dl> <dl> 
<dt>`b'</dt> 
<dd>for 512-byte blocks (this is the default if no suffix is used)</dd> 
<dt>`c'</dt> 
<dd>for bytes</dd> 
<dt>`w'</dt> 
<dd>for two-byte words</dd> 
<dt>`k'</dt> 
<dd>for kibibytes (KiB, units of 1024 bytes)</dd> 
<dt>`M'</dt> 
<dd>for mebibytes (MiB, units of 1024 * 1024 = 1048576 bytes)</dd> 
<dt>`G'</dt> 
<dd>for gibibytes (GiB, units of 1024 * 1024 * 1024 = 1073741824 bytes)</dd>
</dl> <dl> 
 
<dd>The size is simply the st_size member of the struct stat populated by the lstat (or stat) system call, rounded up as shown above. In other words, it's consistent with the result you get for <b>ls -l</b>. Bear in mind that the `%k' and `%b' format specifiers of <b>-printf</b> handle sparse files differently. The `b' suffix always denotes 512-byte blocks and never 1024-byte blocks, which is different to the behaviour of <b>-ls</b>.</dd> 
 
<dd>The + and - prefixes signify greater than and less than, as usual; i.e., an exact size of <i>n</i> units does not match. <b>IMPORTANT:</b> bear in mind that <b>the size is rounded up to the next unit</b>. Therefore <b>-size -1M</b> is not equivalent to <b>-size -1048576c</b>. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes.</dd> 
<dt>-true</dt> 
<dd>Always true.</dd> 
<dt>-type <i>c</i> </dt> 
<dd>File is of type <i>c</i>:</dd>
</dl> <dl> 
<dt>b</dt> 
<dd>block (buffered) special</dd> 
<dt>c</dt> 
<dd>character (unbuffered) special</dd> 
<dt>d</dt> 
<dd>directory</dd> 
<dt>p</dt> 
<dd>named pipe (FIFO)</dd> 
<dt>f</dt> 
<dd>regular file</dd> 
<dt>l</dt> 
<dd>symbolic link; this is never true if the <b>-L</b> option or the <b>-follow</b> option is in effect, unless the symbolic link is broken. If you want to search for symbolic links when <b>-L</b> is in effect, use <b>-xtype</b>.</dd> 
<dt>s</dt> 
<dd>socket</dd> 
<dt>D</dt> 
<dd>door (Solaris)</dd>
</dl> <dl> 
 
<dd>To search for more than one type at once, you can supply the combined list of type letters separated by a comma `,' (GNU extension).</dd> 
<dt>-uid <i>n</i></dt> 
<dd>File's numeric user ID is less than, more than or exactly <i>n</i>.</dd> 
<dt>-used <i>n</i> </dt> 
<dd>File was last accessed less than, more than or exactly <i>n</i> days after its status was last changed.</dd> 
<dt>-user <i>uname</i></dt> 
<dd>File is owned by user <i>uname</i> (numeric user ID allowed).</dd> 
<dt>-wholename <i>pattern</i></dt> 
<dd>See -path. This alternative is less portable than <b>-path</b>.</dd> 
<dt>-writable</dt> 
<dd>Matches files which are writable by the current user. This takes into account access control lists and other permissions artefacts which the <b>-perm</b> test ignores. This test makes use of the <b><a href="/docs/linux/man/2-access/">access</a></b>(2) system call, and so can be fooled by NFS servers which do UID mapping (or root-squashing), since many systems implement <b><a href="/docs/linux/man/2-access/">access</a></b>(2) in the client's kernel and so cannot make use of the UID mapping information held on the server.</dd> 
<dt>-xtype <i>c</i></dt> 
<dd>The same as <b>-type</b> unless the file is a symbolic link. For symbolic links: if the <b>-H</b> or <b>-P</b> option was specified, true if the file is a link to a file of type <i>c</i>; if the <b>-L</b> option has been given, true if <i>c</i> is `l'. In other words, for symbolic links, <b>-xtype</b> checks the type of the file that <b>-type</b> does not check. If a symbolic link is broken (because the thing it points to does not exist or the link points to itself) then <b>-xtype</b> will behave the same as <b>-type</b>.</dd> 
<dt>-context <i>pattern</i></dt> 
<dd>(SELinux only) Security context of the file matches glob <i>pattern</i>.</dd>
</dl> <h3>ACTIONS</h3>
<dl> 
<dt>-delete </dt> 
<dd>Delete files or directories; true if removal succeeded. If the removal failed, an error message is issued and <b>find</b>'s exit status will be nonzero (when it eventually exits).</dd> 
 
<dd><b>Warning</b>: Don't forget that <b>find</b> evaluates the command line as an expression, so putting <b>-delete</b> first will make <b>find</b> try to delete everything below the starting points you specified.</dd> 
 
<dd>The use of the <b>-delete</b> action on the command line automatically turns on the <b>-depth</b> option. As in turn <b>-depth</b> makes <b>-prune</b> ineffective, the <b>-delete</b> action cannot usefully be combined with <b>-prune</b>. Often, the user might want to test a <b>find</b> command line with <b>-print</b> prior to adding <b>-delete</b> for the actual removal run. To avoid surprising results, it is usually best to remember to use <b>-depth</b> explicitly during those earlier test runs.</dd> 
 
<dd>The <b>-delete</b> action will fail to remove a directory unless it is empty.</dd> 
 
<dd>Together with the <b>-ignore_readdir_race</b> option, <b>find</b> will ignore errors of the <b>-delete</b> action in the case the file has disappeared since the parent directory was read: it will not output an error diagnostic, not change the exit code to nonzero, and the return code of the <b>-delete</b> action will be true.</dd> 
<dt>-exec <i>command</i> ;</dt> 
<dd>Execute <i>command</i>; true if 0 status is returned. All following arguments to <b>find</b> are taken to be arguments to the command until an argument consisting of `;' is encountered. The string `{}' is replaced by the current file name being processed everywhere it occurs in the arguments to the command, not just in arguments where it is alone, as in some versions of <b>find</b>. Both of these constructions might need to be escaped (with a `\') or quoted to protect them from expansion by the shell. See the <b>EXAMPLES</b> section for examples of the use of the <b>-exec</b> option. The specified command is run once for each matched file. The command is executed in the starting directory. There are unavoidable security problems surrounding use of the <b>-exec</b> action; you should use the <b>-execdir</b> option instead.</dd> 
<dt>-exec <i>command</i> {} +</dt> 
<dd>This variant of the <b>-exec</b> action runs the specified command on the selected files, but the command line is built by appending each selected file name at the end; the total number of invocations of the command will be much less than the number of matched files. The command line is built in much the same way that <b>xargs</b> builds its command lines. Only one instance of `{}' is allowed within the command, and it must appear at the end, immediately before the `+'; it needs to be escaped (with a `\') or quoted to protect it from interpretation by the shell. The command is executed in the starting directory. If any invocation with the `+' form returns a non-zero value as exit status, then <b>find</b> returns a non-zero exit status. If <b>find</b> encounters an error, this can sometimes cause an immediate exit, so some pending commands may not be run at all. For this reason <b>-exec <i>my-command</i> ... {} + -quit</b> may not result in <i>my-command</i> actually being run. This variant of <b>-exec</b> always returns true.</dd> 
<dt>-execdir <i>command</i> ;</dt> 
<dd></dd> 
<dt>-execdir <i>command</i> {} +</dt> 
<dd>Like <b>-exec</b>, but the specified command is run from the subdirectory containing the matched file, which is not normally the directory in which you started <b>find</b>. Each selected file name except for the root directory <i>&quot;/&quot;</i> is prepended with <i>&quot;./&quot;</i>. As with -exec, the {} should be quoted if find is being invoked from a shell. This a much more secure method for invoking commands, as it avoids race conditions during resolution of the paths to the matched files. As with the <b>-exec</b> action, the `+' form of <b>-execdir</b> will build a command line to process more than one matched file, but any given invocation of <i>command</i> will only list files that exist in the same subdirectory. If you use this option, you must ensure that your <b>PATH</b> environment variable does not reference `.'; otherwise, an attacker can run any commands they like by leaving an appropriately-named file in a directory in which you will run <b>-execdir</b>. The same applies to having entries in <b>PATH</b> which are empty or which are not absolute directory names. If any invocation with the `+' form returns a non-zero value as exit status, then <b>find</b> returns a non-zero exit status. If <b>find</b> encounters an error, this can sometimes cause an immediate exit, so some pending commands may not be run at all. The result of the action depends on whether the <b>+</b> or the <b>;</b> variant is being used; <b>-execdir <i>command</i> {} +</b> always returns true (though failed commands will affect <b>find</b>'s eventual exit status), while <b>-execdir <i>command</i> {} ;</b> returns true only if <i>command</i> returns 0.</dd> 
<dt>-fls <i>file</i></dt> 
<dd>True; like <b>-ls</b> but write to <i>file</i> like <b>-fprint</b>. The output file is always created, even if the predicate is never matched. See the <b>UNUSUAL FILENAMES</b> section for information about how unusual characters in filenames are handled.</dd> 
<dt>-fprint <i>file</i></dt> 
<dd>True; print the full file name into file <i>file</i>. If <i>file</i> does not exist when <b>find</b> is run, it is created; if it does exist, it is truncated. The file names <i>/dev/stdout</i> and <i>/dev/stderr</i> are handled specially; they refer to the standard output and standard error output, respectively. The output file is always created, even if the predicate is never matched. See the <b>UNUSUAL FILENAMES</b> section for information about how unusual characters in filenames are handled.</dd> 
<dt>-fprint0 <i>file</i></dt> 
<dd>True; like <b>-print0</b> but write to <i>file</i> like <b>-fprint</b>. The output file is always created, even if the predicate is never matched. See the <b>UNUSUAL FILENAMES</b> section for information about how unusual characters in filenames are handled.</dd> 
<dt>-fprintf <i>file</i> <i>format</i></dt> 
<dd>True; like <b>-printf</b> but write to <i>file</i> like <b>-fprint</b>. The output file is always created, even if the predicate is never matched. See the <b>UNUSUAL FILENAMES</b> section for information about how unusual characters in filenames are handled.</dd> 
<dt>-ls</dt> 
<dd>True; list current file in <b>ls -dils</b> format on standard output. The block counts are of 1 KiB blocks, unless the environment variable <b>POSIXLY_CORRECT</b> is set, in which case 512-byte blocks are used. See the <b>UNUSUAL FILENAMES</b> section for information about how unusual characters in filenames are handled.</dd> 
<dt>-ok <i>command</i> ;</dt> 
<dd>Like <b>-exec</b> but ask the user first. If the user agrees, run the command. Otherwise just return false. If the command is run, its standard input is redirected from <i>/dev/null</i>. This action may not be specified together with the <b>-files0-from</b> option.</dd> 
 
<dd>The response to the prompt is matched against a pair of regular expressions to determine if it is an affirmative or negative response. This regular expression is obtained from the system if the <b>POSIXLY_CORRECT</b> environment variable is set, or otherwise from <b>find</b>'s message translations. If the system has no suitable definition, <b>find</b>'s own definition will be used. In either case, the interpretation of the regular expression itself will be affected by the environment variables <b>LC_CTYPE</b> (character classes) and <b>LC_COLLATE</b> (character ranges and equivalence classes).</dd> 
<dt>-okdir <i>command</i> ;</dt> 
<dd>Like <b>-execdir</b> but ask the user first in the same way as for <b>-ok</b>. If the user does not agree, just return false. If the command is run, its standard input is redirected from <i>/dev/null</i>. This action may not be specified together with the <b>-files0-from</b> option.</dd> 
<dt>-print</dt> 
<dd>True; print the full file name on the standard output, followed by a newline. If you are piping the output of <b>find</b> into another program and there is the faintest possibility that the files which you are searching for might contain a newline, then you should seriously consider using the <b>-print0</b> option instead of <b>-print</b>. See the <b>UNUSUAL FILENAMES</b> section for information about how unusual characters in filenames are handled.</dd> 
<dt>-print0 </dt> 
<dd>True; print the full file name on the standard output, followed by a null character (instead of the newline character that <b>-print</b> uses). This allows file names that contain newlines or other types of white space to be correctly interpreted by programs that process the <b>find</b> output. This option corresponds to the <b>-0</b> option of <b>xargs</b>.</dd> 
<dt>-printf <i>format</i></dt> 
<dd>True; print <i>format</i> on the standard output, interpreting `\' escapes and `%' directives. Field widths and precisions can be specified as with the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) C function. Please note that many of the fields are printed as %s rather than %d, and this may mean that flags don't work as you might expect. This also means that the `-' flag does work (it forces fields to be left-aligned). Unlike <b>-print</b>, <b>-printf</b> does not add a newline at the end of the string. The escapes and directives are:</dd>
</dl> <dl> 
<dt>\a</dt> 
<dd>Alarm bell.</dd> 
<dt>\b</dt> 
<dd>Backspace.</dd> 
<dt>\c</dt> 
<dd>Stop printing from this format immediately and flush the output.</dd> 
<dt>\f</dt> 
<dd>Form feed.</dd> 
<dt>\n</dt> 
<dd>Newline.</dd> 
<dt>\r</dt> 
<dd>Carriage return.</dd> 
<dt>\t</dt> 
<dd>Horizontal tab.</dd> 
<dt>\v</dt> 
<dd>Vertical tab.</dd> 
<dt>\0</dt> 
<dd>ASCII NUL.</dd> 
<dt>\\</dt> 
<dd>A literal backslash (`\').</dd> 
<dt>\NNN</dt> 
<dd>The character whose ASCII code is NNN (octal).</dd>
</dl>
<p>A `\' character followed by any other character is treated as an ordinary character, so they both are printed.</p>
<dl> 
<dt>%%</dt> 
<dd>A literal percent sign.</dd> 
<dt>%a</dt> 
<dd>File's last access time in the format returned by the C <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) function.</dd> 
<dt>%A<i>k</i></dt> 
<dd>File's last access time in the format specified by <i>k</i>, which is either `@' or a directive for the C <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) function. The following shows an incomplete list of possible values for <i>k</i>. Please refer to the documentation of <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for the full list. Some of the conversion specification characters might not be available on all systems, due to differences in the implementation of the <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) library function.</dd>
</dl> <dl> 
<dt>@</dt> 
<dd>seconds since Jan. 1, 1970, 00:00 GMT, with fractional part (see below).</dd>
</dl>
<p>Time fields:</p>
<dl> 
<dt>H</dt> 
<dd>hour (00..23)</dd> 
<dt>I</dt> 
<dd>hour (01..12)</dd> 
<dt>k</dt> 
<dd>hour ( 0..23)</dd> 
<dt>l</dt> 
<dd>hour ( 1..12)</dd> 
<dt>M</dt> 
<dd>minute (00..59)</dd> 
<dt>p</dt> 
<dd>locale's AM or PM</dd> 
<dt>r</dt> 
<dd>time, 12-hour (hh:mm:ss [AP]M)</dd> 
<dt>S</dt> 
<dd>Second (00.00 .. 61.00). There is a fractional part (see below).</dd> 
<dt>T</dt> 
<dd>time, 24-hour (hh:mm:ss.xxxxxxxxxx); see below for details of the fractional part of the seconds field.</dd> 
<dt>+</dt> 
<dd>Date and time, separated by `+', for example `2004-04-28+22:22:05.0'. This is a GNU extension. The time is given in the current timezone (which may be affected by setting the <b>TZ</b> environment variable). The seconds field includes a fractional part (see below).</dd> 
<dt>X</dt> 
<dd>locale's time representation (H:M:S). The seconds field includes a fractional part.</dd> 
<dt>Z</dt> 
<dd>time zone (e.g., EDT), or nothing if no time zone is determinable.</dd>
</dl>
<p>The length of the fractional part of seconds fields is of unspecified length and precision. Its length will in general vary between findutils releases and between systems. This means that it is unwise to assume that field has any specific length. The length of this field is not usually a guide to the precision of timestamps in the underlying file system.</p>
<p>Date fields:</p>
<dl> 
<dt>a</dt> 
<dd>locale's abbreviated weekday name (Sun..Sat)</dd> 
<dt>A</dt> 
<dd>locale's full weekday name, variable length (Sunday..Saturday)</dd> 
<dt>b</dt> 
<dd>locale's abbreviated month name (Jan..Dec)</dd> 
<dt>B</dt> 
<dd>locale's full month name, variable length (January..December)</dd> 
<dt>c</dt> 
<dd>locale's date and time (Sat Nov 04 12:02:33 EST 1989). The format is the same as for <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) and so to preserve compatibility with that format, there is no fractional part in the seconds field.</dd> 
<dt>d</dt> 
<dd>day of month (01..31)</dd> 
<dt>D</dt> 
<dd>date (mm/dd/yy)</dd> 
<dt>F</dt> 
<dd>date (yyyy-mm-dd)</dd> 
<dt>h</dt> 
<dd>same as b</dd> 
<dt>j</dt> 
<dd>day of year (001..366)</dd> 
<dt>m</dt> 
<dd>month (01..12)</dd> 
<dt>U</dt> 
<dd>week number of year with Sunday as first day of week (00..53)</dd> 
<dt>w</dt> 
<dd>day of week (0..6)</dd> 
<dt>W</dt> 
<dd>week number of year with Monday as first day of week (00..53)</dd> 
<dt>x</dt> 
<dd>locale's date representation (mm/dd/yy)</dd> 
<dt>y</dt> 
<dd>last two digits of year (00..99)</dd> 
<dt>Y</dt> 
<dd>year (1970...)</dd>
</dl> <dl> 
<dt>%b</dt> 
<dd>The amount of disk space used for this file in 512-byte blocks. Since disk space is allocated in multiples of the filesystem block size this is usually greater than %s/512, but it can also be smaller if the file is a sparse file.</dd> 
<dt>%B<i>k</i></dt> 
<dd>File's birth time, i.e., its creation time, in the format specified by <i>k</i>, which is the same as for %A. This directive produces an empty string if the underlying operating system or filesystem does not support birth times.</dd> 
<dt>%c</dt> 
<dd>File's last status change time in the format returned by the C <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) function.</dd> 
<dt>%C<i>k</i></dt> 
<dd>File's last status change time in the format specified by <i>k</i>, which is the same as for %A.</dd> 
<dt>%d</dt> 
<dd>File's depth in the directory tree; 0 means the file is a starting-point.</dd> 
<dt>%D</dt> 
<dd>The device number on which the file exists (the st_dev field of struct stat), in decimal.</dd> 
<dt>%f</dt> 
<dd>Print the basename; the file's name with any leading directories removed (only the last element). For <b>/</b>, the result is `/'. See the <b>EXAMPLES</b> section for an example.</dd> 
<dt>%F</dt> 
<dd>Type of the filesystem the file is on; this value can be used for -fstype.</dd> 
<dt>%g</dt> 
<dd>File's group name, or numeric group ID if the group has no name.</dd> 
<dt>%G</dt> 
<dd>File's numeric group ID.</dd> 
<dt>%h</dt> 
<dd>Dirname; the Leading directories of the file's name (all but the last element). If the file name contains no slashes (since it is in the current directory) the %h specifier expands to `.'. For files which are themselves directories and contain a slash (including <b>/</b>), %h expands to the empty string. See the <b>EXAMPLES</b> section for an example.</dd> 
<dt>%H</dt> 
<dd>Starting-point under which file was found.</dd> 
<dt>%i</dt> 
<dd>File's inode number (in decimal).</dd> 
<dt>%k</dt> 
<dd>The amount of disk space used for this file in 1 KiB blocks. Since disk space is allocated in multiples of the filesystem block size this is usually greater than %s/1024, but it can also be smaller if the file is a sparse file.</dd> 
<dt>%l</dt> 
<dd>Object of symbolic link (empty string if file is not a symbolic link).</dd> 
<dt>%m</dt> 
<dd>File's permission bits (in octal). This option uses the `traditional' numbers which most Unix implementations use, but if your particular implementation uses an unusual ordering of octal permissions bits, you will see a difference between the actual value of the file's mode and the output of %m. Normally you will want to have a leading zero on this number, and to do this, you should use the <b>#</b> flag (as in, for example, `%#m').</dd> 
<dt>%M</dt> 
<dd>File's permissions (in symbolic form, as for <b>ls</b>). This directive is supported in findutils 4.2.5 (2004) and later.</dd> 
<dt>%n</dt> 
<dd>Number of hard links to file.</dd> 
<dt>%p</dt> 
<dd>File's name.</dd> 
<dt>%P</dt> 
<dd>File's name with the name of the starting-point under which it was found removed.</dd> 
<dt>%s</dt> 
<dd>File's size in bytes.</dd> 
<dt>%S</dt> 
<dd>File's sparseness. This is calculated as (BLOCKSIZE*st_blocks / st_size). The exact value you will get for an ordinary file of a certain length is system-dependent. However, normally sparse files will have values less than 1.0, and files which use indirect blocks may have a value which is greater than 1.0. In general the number of blocks used by a file is file system dependent. The value used for BLOCKSIZE is system-dependent, but is usually 512 bytes. If the file size is zero, the value printed is undefined. On systems which lack support for st_blocks, a file's sparseness is assumed to be 1.0.</dd> 
<dt>%t</dt> 
<dd>File's last modification time in the format returned by the C <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) function.</dd> 
<dt>%T<i>k</i></dt> 
<dd>File's last modification time in the format specified by <i>k</i>, which is the same as for %A.</dd> 
<dt>%u</dt> 
<dd>File's user name, or numeric user ID if the user has no name.</dd> 
<dt>%U</dt> 
<dd>File's numeric user ID.</dd> 
<dt>%y</dt> 
<dd>File's type (like in <b>ls -l</b>), U=unknown type (shouldn't happen)</dd> 
<dt>%Y</dt> 
<dd>File's type (like %y), plus follow symbolic links: `L'=loop, `N'=nonexistent, `?' for any other error when determining the type of the target of a symbolic link.</dd> 
<dt>%Z</dt> 
<dd>(SELinux only) file's security context.</dd> 
<dt>%{ %[ %(</dt> 
<dd>Reserved for future use.</dd>
</dl>
<p>A `%' character followed by any other character is discarded, but the other character is printed (don't rely on this, as further format characters may be introduced). A `%' at the end of the format argument causes undefined behaviour since there is no following character. In some locales, it may hide your door keys, while in others it may remove the final page from the novel you are reading. The %m and %d directives support the <b>#</b>, <b>0</b> and <b>+</b> flags, but the other directives do not, even if they print numbers. Numeric directives that do not support these flags include <b>G</b>, <b>U</b>, <b>b</b>, <b>D</b>, <b>k</b> and <b>n</b>. The `-' format flag is supported and changes the alignment of a field from right-justified (which is the default) to left-justified.</p>
<p>See the <b>UNUSUAL FILENAMES</b> section for information about how unusual characters in filenames are handled.</p> <dl> 
<dt>-prune</dt> 
<dd>True; if the file is a directory, do not descend into it. If <b>-depth</b> is given, then <b>-prune</b> has no effect. Because <b>-delete</b> implies <b>-depth</b>, you cannot usefully use <b>-prune</b> and <b>-delete</b> together. For example, to skip the directory <i>src/emacs</i> and all files and directories under it, and print the names of the other files found, do something like this: <br/> <pre>find . -path ./src/emacs -prune -o -print</pre> </dd> 
<dt>-quit</dt> 
<dd>Exit immediately (with return value zero if no errors have occurred). This is different to <b>-prune</b> because <b>-prune</b> only applies to the contents of pruned directories, while <b>-quit</b> simply makes <b>find</b> stop immediately. No child processes will be left running. Any command lines which have been built by <b>-exec ... +</b> or <b>-execdir ... +</b> are invoked before the program is exited. After <b>-quit</b> is executed, no more files specified on the command line will be processed. For example, `<b>find <i>/tmp/foo</i> <i>/tmp/bar</i> -print -quit</b>` will print only `/tmp/foo`. <br/> One common use of <b>-quit</b> is to stop searching the file system once we have found what we want. For example, if we want to find just a single file we can do this: <br/> <pre>find / -name needle -print -quit</pre> </dd>
</dl> <h3>OPERATORS</h3>
<p>Listed in order of decreasing precedence:</p>
<dl> 
<dt>( <i>expr</i> )</dt> 
<dd>Force precedence. Since parentheses are special to the shell, you will normally need to quote them. Many of the examples in this manual page use backslashes for this purpose: `\(...\)' instead of `(...)'.</dd> 
<dt>! <i>expr</i></dt> 
<dd>True if <i>expr</i> is false. This character will also usually need protection from interpretation by the shell.</dd> 
<dt>-not <i>expr</i></dt> 
<dd>Same as ! <i>expr</i>, but not POSIX compliant.</dd> 
<dt><i>expr1 expr2</i></dt> 
<dd>Two expressions in a row are taken to be joined with an implied <b>-a</b>; <i>expr2</i> is not evaluated if <i>expr1</i> is false.</dd> 
<dt><i>expr1</i> -a <i>expr2</i></dt> 
<dd>Same as <i>expr1 expr2</i>.</dd> 
<dt><i>expr1</i> -and <i>expr2</i></dt> 
<dd>Same as <i>expr1 expr2</i>, but not POSIX compliant.</dd> 
<dt><i>expr1</i> -o <i>expr2</i></dt> 
<dd>Or; <i>expr2</i> is not evaluated if <i>expr1</i> is true.</dd> 
<dt><i>expr1</i> -or <i>expr2</i></dt> 
<dd>Same as <i>expr1</i> <b>-o</b> <i>expr2</i>, but not POSIX compliant.</dd> 
<dt><i>expr1</i> , <i>expr2</i></dt> 
<dd>List; both <i>expr1</i> and <i>expr2</i> are always evaluated. The value of <i>expr1</i> is discarded; the value of the list <i>expr1</i> <b>,</b> <i>expr2</i> is the value of <i>expr2</i>. The comma operator can be useful for searching for several different types of thing, but traversing the filesystem hierarchy only once. The <b>-fprintf</b> action can be used to list the various matched items into several different output files.</dd>
</dl>
<p>Please note that <b>-a</b> when specified implicitly (for example by two tests appearing without an explicit operator between them) or explicitly has higher precedence than <b>-o</b>. This means that <b>find afile bfile -name afile -o -name bfile -print</b> will never print <b>afile</b>.</p> <h2>UNUSUAL FILENAMES</h2>
<p>Many of the actions of <b>find</b> result in the printing of data which is under the control of other users. This includes file names, sizes, modification times and so forth. File names are a potential problem since they can contain any character except `\0' and `/'. Unusual characters in file names can do unexpected and often undesirable things to your terminal (for example, changing the settings of your function keys on some terminals). Unusual characters are handled differently by various actions, as described below.</p>
<dl> 
<dt>-print0, -fprint0</dt> 
<dd>Always print the exact filename, unchanged, even if the output is going to a terminal.</dd> 
<dt>-ls, -fls</dt> 
<dd>Unusual characters are always escaped. White space, backslash, and double quote characters are printed using C-style escaping (for example `\f', `\&quot;'). Other unusual characters are printed using an octal escape. Other printable characters (for <b>-ls</b> and <b>-fls</b> these are the characters between octal 041 and 0176) are printed as-is.</dd> 
<dt>-printf, -fprintf</dt> 
<dd>If the output is not going to a terminal, it is printed as-is. Otherwise, the result depends on which directive is in use. The directives %D, %F, %g, %G, %H, %Y, and %y expand to values which are not under control of files' owners, and so are printed as-is. The directives %a, %b, %c, %d, %i, %k, %m, %M, %n, %s, %t, %u and %U have values which are under the control of files' owners but which cannot be used to send arbitrary data to the terminal, and so these are printed as-is. The directives %f, %h, %l, %p and %P are quoted. This quoting is performed in the same way as for GNU <b>ls</b>. This is not the same quoting mechanism as the one used for <b>-ls</b> and <b>-fls</b>. If you are able to decide what format to use for the output of <b>find</b> then it is normally better to use `\0' as a terminator than to use newline, as file names can contain white space and newline characters. The setting of the <b>LC_CTYPE</b> environment variable is used to determine which characters need to be quoted.</dd> 
<dt>-print, -fprint</dt> 
<dd>Quoting is handled in the same way as for <b>-printf</b> and <b>-fprintf</b>. If you are using <b>find</b> in a script or in a situation where the matched files might have arbitrary names, you should consider using <b>-print0</b> instead of <b>-print</b>.</dd>
</dl>
<p>The <b>-ok</b> and <b>-okdir</b> actions print the current filename as-is. This may change in a future release.</p> <h2>STANDARDS CONFORMANCE</h2>
<p>For closest compliance to the POSIX standard, you should set the <b>POSIXLY_CORRECT</b> environment variable. The following options are specified in the POSIX standard (IEEE Std 1003.1-2024 Edition):</p>
<dl> 
<dt><b>-H</b></dt> 
<dd>This option is supported.</dd> 
<dt><b>-L</b></dt> 
<dd>This option is supported.</dd> 
<dt><b>-name</b></dt> 
<dd>This option is supported, but POSIX conformance depends on the POSIX conformance of the system's <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) library function. As of findutils-4.2.2 (2004), shell metacharacters (`*', `?' or `[]' for example) match a leading `.', because IEEE PASC interpretation 126 requires this. This is a change from previous versions of findutils.</dd> 
<dt><b>-type</b></dt> 
<dd>Supported. POSIX specifies `b', `c', `d', `l', `p', `f' and `s'. GNU find also supports `D', representing a Door, where the OS provides these. Furthermore, GNU find allows multiple types to be specified at once in a comma-separated list.</dd> 
<dt><b>-ok</b></dt> 
<dd>Supported. Interpretation of the response is according to the `yes' and `no' patterns selected by setting the <b>LC_MESSAGES</b> environment variable. When the <b>POSIXLY_CORRECT</b> environment variable is set, these patterns are taken system's definition of a positive (yes) or negative (no) response. See the system's documentation for <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3), in particular YESEXPR and NOEXPR. When <b>POSIXLY_CORRECT</b> is not set, the patterns are instead taken from <b>find</b>'s own message catalogue.</dd> 
<dt><b>-newer</b></dt> 
<dd>Supported. If the file specified is a symbolic link, it is always dereferenced. This is a change from previous behaviour, which used to take the relevant time from the symbolic link; see the HISTORY section below.</dd> 
<dt><b>-perm</b></dt> 
<dd>Supported. Unsetting the <b>POSIXLY_CORRECT</b> environment variable no longer allows the legacy <b>+mode</b> variant of <b>/mode</b> to be accepted.</dd> 
<dt>Other primaries</dt> 
<dd>The primaries <b>-atime</b>, <b>-ctime</b>, <b>-depth</b>, <b>-exec</b>, <b>-group</b>, <b>-links</b>, <b>-mount</b>, <b>-mtime</b>, <b>-nogroup</b>, <b>-nouser</b>, <b>-ok</b>, <b>-path</b>, <b>-print</b>, <b>-prune</b>, <b>-size</b>, <b>-user</b> and <b>-xdev</b> are all supported.</dd>
</dl>
<p>The POSIX standard specifies parentheses `(', `)', negation `!' and the logical AND/OR operators <b>-a</b> and <b>-o</b>.</p>
<p>All other options, predicates, expressions and so forth are extensions beyond the POSIX standard. Many of these extensions are not unique to GNU find, however.</p>
<p>The POSIX standard requires that <b>find</b> detects loops:</p>
<dl> 
 
<dd>The <b>find</b> utility shall detect infinite loops; that is, entering a previously visited directory that is an ancestor of the last file encountered. When it detects an infinite loop, <b>find</b> shall write a diagnostic message to standard error and shall either recover its position in the hierarchy or terminate.</dd>
</dl>
<p>GNU <b>find</b> complies with these requirements. The link count of directories which contain entries which are hard links to an ancestor will often be lower than they otherwise should be. This can mean that GNU find will sometimes optimize away the visiting of a subdirectory which is actually a link to an ancestor. Since <b>find</b> does not actually enter such a subdirectory, it is allowed to avoid emitting a diagnostic message. Although this behaviour may be somewhat confusing, it is unlikely that anybody actually depends on this behaviour. If the leaf optimisation has been turned off with <b>-noleaf</b>, the directory entry will always be examined and the diagnostic message will be issued where it is appropriate. Symbolic links cannot be used to create filesystem cycles as such, but if the <b>-L</b> option or the <b>-follow</b> option is in use, a diagnostic message is issued when <b>find</b> encounters a loop of symbolic links. As with loops containing hard links, the leaf optimisation will often mean that <b>find</b> knows that it doesn't need to call <i>stat()</i> or <i>chdir()</i> on the symbolic link, so this diagnostic is frequently not necessary.</p>
<p>The <b>-d</b> option is supported for compatibility with various BSD systems, but you should use the POSIX-compliant option <b>-depth</b> instead.</p>
<p>The <b>POSIXLY_CORRECT</b> environment variable does not affect the behaviour of the <b>-regex</b> or <b>-iregex</b> tests because those tests aren't specified in the POSIX standard.</p> <h2>ERRORS</h2>
<p>The <b>-ok</b> and <b>-okdir</b> actions check for user confirmation by writing a prompt to the standard error output. These prompts are not error messages. Most error messages produced by <b>find</b> are self-explanatory. Error messages sometimes include a filename. When this happens, the filename is quoted in order to prevent any unusual characters in the filename making unwanted changes in the state of the terminal. The error messages produced by <b>find</b> are intended to be largely self-explanatory. We provide short explanations here of some messages. This list is incomplete.</p> <h3>invalid predicate `-foo'</h3>
<p>This means that the <b>find</b> command line included something that started with a dash or other special character (in this case <b>-foo</b>). The <b>find</b> program tried to interpret this as a test, action or option, but didn't recognise it. If it was intended to be a test, check what was specified against the documentation. If, on the other hand, the string is the name of a file which has been expanded from a wildcard (for example because you have a <b>*</b> on the command line), consider using <b>./*</b> or just <b>.</b> instead.</p> <h3>unexpected extra predicate</h3>
<p>This usually happens if you have an extra parenthesis on the command line (for example <b>find . -print )</b>).</p> <h3>sanity check of the fnmatch() library function failed</h3>
<p>Please submit a bug report. You may well be asked questions about your system, and if you compiled the findutils code yourself, you should keep your copy of the build tree around. The likely explanation is that your system has a buggy implementation of <b>fnmatch</b> which looks enough like the GNU version to fool <b>configure</b>, but which doesn't work properly.</p> <h3>cannot fork</h3>
<p>This normally happens if you use the <b>-exec</b> action or something similar (<b>-ok</b> and so forth) but the system has run out of free process slots. This is either because the system is very busy and the system has reached its maximum process limit, or because you have a resource limit in place and you've reached it. Check the system for runaway processes (with <b>ps</b> or <b>pstree</b>, if possible). Some process slots are normally reserved for use by root.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>LANG</dt> 
<dd>Provides a default value for the internationalization variables that are unset or null.</dd> 
<dt>LC_ALL</dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt>LC_COLLATE</dt> 
<dd>The POSIX standard specifies that this variable affects the pattern matching to be used for the <b>-name</b> option. GNU find uses the <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) library function, and so support for <b>LC_COLLATE</b> depends on the system library. This variable also affects the interpretation of the response to <b>-ok</b>; while the <b>LC_MESSAGES</b> variable selects the actual pattern used to interpret the response to <b>-ok</b>, the interpretation of any bracket expressions in the pattern will be affected by <b>LC_COLLATE</b>.</dd> 
<dt>LC_CTYPE</dt> 
<dd>This variable affects the treatment of character classes used in regular expressions and also with the <b>-name</b> test, if the system's <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) library function supports this. This variable also affects the interpretation of any character classes in the regular expressions used to interpret the response to the prompt issued by <b>-ok</b>. The <b>LC_CTYPE</b> environment variable will also affect which characters are considered to be unprintable when filenames are printed; see the section UNUSUAL FILENAMES.</dd> 
<dt>LC_MESSAGES</dt> 
<dd>Determines the locale to be used for internationalised messages. If the <b>POSIXLY_CORRECT</b> environment variable is set, this also determines the interpretation of the response to the prompt made by the <b>-ok</b> action.</dd> 
<dt>NLSPATH </dt> 
<dd>Determines the location of the internationalisation message catalogues.</dd> 
<dt>PATH</dt> 
<dd>Affects the directories which are searched to find the executables invoked by <b>-exec</b>, <b>-execdir</b>, <b>-ok</b> and <b>-okdir</b>.</dd> 
<dt>POSIXLY_CORRECT</dt> 
<dd>Determines the block size used by <b>-ls</b> and <b>-fls</b>. If <b>POSIXLY_CORRECT</b> is set, blocks are units of 512 bytes. Otherwise they are units of 1024 bytes.</dd> 
 
<dd>Setting this variable also turns off warning messages (that is, implies <b>-nowarn</b>) by default, because POSIX requires that apart from the output for <b>-ok</b>, all messages printed on standard error are diagnostics and must result in a non-zero exit status.</dd> 
 
<dd>When <b>POSIXLY_CORRECT</b> is not set, <b>-perm <i>+zzz</i></b> is treated just like <b>-perm <i>/zzz</i></b> if <i>+zzz</i> is not a valid symbolic mode. When <b>POSIXLY_CORRECT</b> is set, such constructs are treated as an error.</dd> 
 
<dd>When <b>POSIXLY_CORRECT</b> is set, the response to the prompt made by the <b>-ok</b> action is interpreted according to the system's message catalogue, as opposed to according to <b>find</b>'s own message translations.</dd> 
<dt>TZ</dt> 
<dd>Affects the time zone used for some of the time-related format directives of <b>-printf</b> and <b>-fprintf</b>.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Simple `find|xargs` approach</h3>
<dl> 
<dt>•</dt> 
<dd>Find files named <i>core</i> in or below the directory <i>/tmp</i> and delete them. <pre><b>$ find /tmp -name core -type f -print | xargs /bin/rm -f</b>
    </pre> Note that this will work incorrectly if there are any filenames containing newlines, single or double quotes, or spaces.</dd>
</dl> <h3>Safer `find -print0 | xargs -0` approach</h3>
<dl> 
<dt>•</dt> 
<dd>Find files named <i>core</i> in or below the directory <i>/tmp</i> and delete them, processing filenames in such a way that file or directory names containing single or double quotes, spaces or newlines are correctly handled. <pre><b>$ find /tmp -name core -type f -print0 | xargs -0 /bin/rm -f</b>
    </pre> The <b>-name</b> test comes before the <b>-type</b> test in order to avoid having to call <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) on every file.</dd>
</dl>
<p>Note that there is still a race between the time <b>find</b> traverses the hierarchy printing the matching filenames, and the time the process executed by <b>xargs</b> works with that file.</p> <h3>Processing arbitrary starting points</h3>
<dl> 
<dt>•</dt> 
<dd>Given that another program <i>proggy</i> pre-filters and creates a huge NUL-separated list of files, process those as starting points, and find all regular, empty files among them: <pre><b>$ proggy | find -files0-from - -maxdepth 0 -type f -empty</b>
    </pre> The use of `<b>-files0-from -</b>' means to read the names of the starting points from <i>standard input</i>, i.e., from the pipe; and <b>-maxdepth 0</b> ensures that only explicitly those entries are examined without recursing into directories (in the case one of the starting points is one).</dd>
</dl> <h3>Executing a command for each file</h3>
<dl> 
<dt>•</dt> 
<dd>Run <i>file</i> on every file in or below the current directory. <pre><b>$ find . -type f -exec file '{}' \;</b>
    </pre> Notice that the braces are enclosed in single quote marks to protect them from interpretation as shell script punctuation. The semicolon is similarly protected by the use of a backslash, though single quotes could have been used in that case also.</dd>
</dl>
<p>In many cases, one might prefer the `<b>-exec ... +</b>' or better the `<b>-execdir ... +</b>' syntax for performance and security reasons.</p> <h3>Traversing the filesystem just once — for 2 different actions</h3>
<dl> 
<dt>•</dt> 
<dd>Traverse the filesystem just once, listing set-user-ID files and directories into <i>/root/suid.txt</i> and large files into <i>/root/big.txt</i>. <pre><b>$ find / \</b>
<b>\( -perm -4000 -fprintf /root/suid.txt '%#m %u %p\n' \) , \</b>
<b>\( -size +100M -fprintf /root/big.txt '%-10s %p\n' \)</b>

    </pre> This example uses the line-continuation character '\' on the first two lines to instruct the shell to continue reading the command on the next line.</dd>
</dl> <h3>Searching files by age</h3>
<dl> 
<dt>•</dt> 
<dd>Search for files in your home directory which have been modified in the last twenty-four hours. <pre><b>$ find $HOME -mtime 0</b>
    </pre> This command works this way because the time since each file was last modified is divided by 24 hours and any remainder is discarded. That means that to match <b>-mtime</b> <b>0</b>, a file will have to have a modification in the past which is less than 24 hours ago.</dd>
</dl> <h3>Searching files by permissions</h3>
<ul> <li>Search for files which are executable but not readable. <pre><b>$ find /sbin /usr/sbin -executable \! -readable -print</b>
    </pre> </li> <li>Search for files which have read and write permission for their owner, and group, but which other users can read but not write to. <pre><b>$ find . -perm 664</b>
    </pre> Files which meet these criteria but have other permissions bits set (for example if someone can execute the file) will not be matched.</li> <li>Search for files which have read and write permission for their owner and group, and which other users can read, without regard to the presence of any extra permission bits (for example the executable bit). <pre><b>$ find . -perm -664</b>
    </pre> This will match a file which has mode <i>0777</i>, for example.</li> <li>Search for files which are writable by somebody (their owner, or their group, or anybody else). <pre><b>$ find . -perm /222</b>
    </pre> </li> <li>Search for files which are writable by either their owner or their group. <pre><b>$ find . -perm /220</b>
<b>$ find . -perm /u+w,g+w</b>
<b>$ find . -perm /u=w,g=w</b>
    </pre> All three of these commands do the same thing, but the first one uses the octal representation of the file mode, and the other two use the symbolic form. The files don't have to be writable by both the owner and group to be matched; either will do.</li> <li>Search for files which are writable by both their owner and their group. <pre><b>$ find . -perm -220</b>
<b>$ find . -perm -g+w,u+w</b>
    </pre> Both these commands do the same thing.</li> <li>A more elaborate search on permissions. <pre><b>$ find . -perm -444 -perm /222 \! -perm /111</b>
<b>$ find . -perm -a+r -perm /a+w \! -perm /a+x</b>
    </pre> These two commands both search for files that are readable for everybody (<b>-perm -444</b> or <b>-perm -a+r</b>), have at least one write bit set (<b>-perm /222</b> or <b>-perm /a+w</b>) but are not executable for anybody (<b>! -perm /111</b> or <b>! -perm /a+x</b> respectively).</li>
</ul> <h3>Pruning — omitting files and subdirectories</h3>
<ul> <li>Copy the contents of <i>/source-dir</i> to <i>/dest-dir</i>, but omit files and directories named <i>.snapshot</i> (and anything in them). It also omits files or directories whose name ends in `~', but not their contents. <pre><b>$ cd /source-dir</b>
<b>$ find . -name .snapshot -prune -o \( \! -name '*~' -print0 \) \</b>

<b>| cpio -pmd0 /dest-dir</b>

    </pre> The construct <b>-prune -o \( ... -print0 \)</b> is quite common. The idea here is that the expression before <b>-prune</b> matches things which are to be pruned. However, the <b>-prune</b> action itself returns true, so the following <b>-o</b> ensures that the right hand side is evaluated only for those directories which didn't get pruned (the contents of the pruned directories are not even visited, so their contents are irrelevant). The expression on the right hand side of the <b>-o</b> is in parentheses only for clarity. It emphasises that the <b>-print0</b> action takes place only for things that didn't have <b>-prune</b> applied to them. Because the default `and' condition between tests binds more tightly than <b>-o</b>, this is the default anyway, but the parentheses help to show what is going on.</li> <li>Given the following directory of projects and their associated SCM administrative directories, perform an efficient search for the projects' roots: <pre><b>$ find repo/ \</b>
<b>\( -exec test -d '{}/.svn' \; \</b>
<b>-or -exec test -d '{}/.git' \; \</b>
<b>-or -exec test -d '{}/CVS' \; \</b>
<b>\) -print -prune</b>

    </pre> Sample directories: <pre><b>repo/project1/CVS</b>
<b>repo/gnu/project2/.svn</b>
<b>repo/gnu/project3/.svn</b>
<b>repo/gnu/project3/src/.svn</b>
<b>repo/project4/.git</b>
    </pre> Output: <pre><b>repo/project1</b>
<b>repo/gnu/project2</b>
<b>repo/gnu/project3</b>
<b>repo/project4</b>
    </pre> In this example, <b>-prune</b> prevents unnecessary descent into directories that have already been discovered (here we do not search <i>project3/src</i> because we already found <i>project3/.svn</i>), but ensures sibling directories (<i>project2</i> and <i>project3</i>) are found.</li>
</ul> <h3>The -xdev and -mount options</h3>
<p>Normally, <b>find</b> will search inside directories which happen to be mount points. In this example, <b>tree/bound1</b> is a mount point:</p>
<pre><b>$ find tree -printf 'device: %D path: %p\n'</b>
<b>device: 40 path: tree</b>
<b>device: 64770 path: tree/bound1</b>
<b>device: 64770 path: tree/bound1/on-another-fs</b>
</pre>
<p>The <b>-xdev</b> option causes <b>find</b> to visit the mount point, but not the items within that directory:</p>
<pre><b>$ find tree -xdev -printf 'device: %D path: %p\n'</b>
<b>device: 40 path: tree</b>
<b>device: 64770 path: tree/bound1</b>
</pre>
<p>If we specify <b>-mount</b> we will not visit the mount point at all:</p>
<pre><b>$ find tree -mount -printf 'device: %D path: %p\n'</b>
<b>device: 40 path: tree</b>
</pre> <h3>Other useful examples</h3>
<ul> <li>Search for several file types. <pre><b>$ find /tmp -type f,d,l</b>
    </pre> Search for files, directories, and symbolic links in the directory <i>/tmp</i> passing these types as a comma-separated list (GNU extension), which is otherwise equivalent to the longer, yet more portable: <pre><b>$ find /tmp \( -type f -o -type d -o -type l \)</b>
    </pre> </li> <li>Search for files with the particular name <i>needle</i> and stop immediately when we find the first one. <pre><b>$ find / -name needle -print -quit</b>
    </pre> </li> <li>Demonstrate the interpretation of the <b>%f</b> and <b>%h</b> format directives of the <b>-printf</b> action for some corner-cases. Here is an example including some output. <pre><b>$ find . .. / /tmp /tmp/TRACE compile compile/64/tests/find \</b>
<b>  -maxdepth 0 -printf '[%h][%f]\n'</b>
<b>[.][.]</b>
<b>[.][..]</b>
<b>[][/]</b>
<b>[][tmp]</b>
<b>[/tmp][TRACE]</b>
<b>[.][compile]</b>
<b>[compile/64/tests][find]</b>
    </pre> </li>
</ul> <h2>EXIT STATUS</h2>
<p><b>find</b> exits with status 0 if all files are processed successfully, greater than 0 if errors occur. This is deliberately a very broad description, but if the return value is non-zero, you should not rely on the correctness of the results of <b>find</b>.</p>
<p>When some error occurs, <b>find</b> may stop immediately, without completing all the actions specified. For example, some starting points may not have been examined or some pending program invocations for <b>-exec ... {} +</b> or <b>-execdir ... {} +</b> may not have been performed.</p> <h2>HISTORY</h2>
<p>A <b>find</b> program appeared in Version 5 Unix as part of the Programmer's Workbench project and was written by Dick Haight. Doug McIlroy's <i>A Research UNIX Reader: Annotated Excerpts from the Programmer's Manual, 1971–1986</i> provides some additional details; you can read it on-line at &lt;https://www.cs.dartmouth.edu/~doug/reader.pdf&gt;.</p>
<p>GNU <b>find</b> was originally written by Eric Decker, with enhancements by David MacKenzie, Jay Plett, and Tim Wood. The idea for <b>find -print0</b> and <b>xargs -0</b> came from Dan Bernstein.</p> <h2>CAVEATS</h2>
<p>Many of the features of GNU <b>find</b> are not implemented in other systems. See COMPATIBILITY for information about compatibility between this version of GNU <b>find</b> and older versions of GNU <b>find</b>, as well as other implementations of <b>find</b>. Please see the NON-BUGS section for an explanation of some possibly-surprising behaviours which are not in fact bugs.</p> <h3>Future Directions for File Name Printing</h3>
<p>The <b>-ls</b> action quotes non-printable characters in the file names using C-like backslash escapes. This may change in the future, if for example the treatment of unprintable characters is harmonised for <b>-ls</b>,<b>-fls</b>,<b>-print</b>,<b>-fprint</b>,<b>-printf</b> and <b>-fprintf</b>.</p>
<p>Issue 8 of the POSIX standard states that in the future, requirements for handling newlines in printed file names may change:</p>
<dl> 
 
<dd><i>If this utility is directed to display a pathname that contains any</i> <i>bytes that have the encoded value of a &lt;newline&gt; character when</i> <i>&lt;newline&gt; is a terminator or separator in the output format being</i> <i>used, implementations are encouraged to treat this as an error. A</i> <i>future version of this standard may require implementations to treat</i> <i>this as an error.</i></dd>
</dl>
<p>One way to prevent future problems around this would be to use <b>-print0</b> in situations where file names may contain newline characters.</p> <h2>COMPATIBILITY</h2> <h3>Feature Additions</h3>
<table> <tr> <td>Feature</td> <td>Added in</td> <td>Year</td> <td>Also occurs in</td> </tr> <tr> <td>-files0-from</td> <td>4.9.0</td> <td>2022</td> </tr> <tr> <td>-newerXY</td> <td>4.3.3</td> <td>2007</td> <td>BSD</td> </tr> <tr> <td>-D</td> <td>4.3.1</td> <td>2006</td> </tr> <tr> <td>-O</td> <td>4.3.1</td> <td>2006</td> </tr> <tr> <td>-readable</td> <td>4.3.0</td> <td>2005</td> </tr> <tr> <td>-writable</td> <td>4.3.0</td> <td>2005</td> </tr> <tr> <td>-executable</td> <td>4.3.0</td> <td>2005</td> </tr> <tr> <td>-regextype</td> <td>4.2.24</td> <td>2004</td> </tr> <tr> <td>-exec ... +</td> <td>4.2.12</td> <td>2005</td> <td>POSIX</td> </tr> <tr> <td>-execdir</td> <td>4.2.12</td> <td>2005</td> <td>BSD</td> </tr> <tr> <td>-okdir</td> <td>4.2.12</td> <td>2005</td> </tr> <tr> <td>-samefile</td> <td>4.2.11</td> <td>2004</td> </tr> <tr> <td>-H</td> <td>4.2.5</td> <td>2004</td> <td>POSIX</td> </tr> <tr> <td>-L</td> <td>4.2.5</td> <td>2004</td> <td>POSIX</td> </tr> <tr> <td>-P</td> <td>4.2.5</td> <td>2004</td> <td>BSD</td> </tr> <tr> <td>-delete</td> <td>4.2.3</td> <td>2004</td> </tr> <tr> <td>-quit</td> <td>4.2.3</td> <td>2004</td> </tr> <tr> <td>-d</td> <td>4.2.3</td> <td>2004</td> <td>BSD</td> </tr> <tr> <td>-wholename</td> <td>4.2.0</td> <td>2003</td> </tr> <tr> <td>-iwholename</td> <td>4.2.0</td> <td>2003</td> </tr> <tr> <td>-ignore_readdir_race</td> <td>4.2.0</td> <td>2003</td> </tr> <tr> <td>-fls</td> <td>4.0</td> <td>1994</td> </tr> <tr> <td>-ilname</td> <td>3.8</td> <td>1993</td> </tr> <tr> <td>-iname</td> <td>3.8</td> <td>1993</td> <td>POSIX (from Issue 8, IEEE Std 1003.1-2024)</td> </tr> <tr> <td>-ipath</td> <td>3.8</td> <td>1993</td> </tr> <tr> <td>-iregex</td> <td>3.8</td> <td>1993</td> </tr> <tr> <td>-print0</td> <td>2.0</td> <td>1990</td> <td>POSIX (from Issue 8, IEEE Std 1003.1-2024)</td> </tr>
</table> <h3>Functional Changes</h3>
<table> <tr> <td>Version</td> <td>Year</td> <td>Change</td> </tr> <tr> <td>4.11</td> <td>2026</td> <td>As required by newer POSIX (from Issue 8, IEEE Std 1003.1-2024), the test -mount is no longer a synonym for -xdev , and now skips the mount points themselves.</td> </tr> <tr> <td>4.5.12</td> <td>2013</td> <td>The syntax -perm +MODE is removed, in favour of -perm /MODE . The +MODE syntax had been deprecated since findutils-4.2.21 (2005).</td> </tr> <tr> <td>4.3.11</td> <td>2007</td> <td>The -delete action sets find 's exit status to a nonzero value when it fails. However, find will not exit immediately. Previously, find 's exit status was unaffected by the failure of -delete .</td> </tr> <tr> <td>4.3.3</td> <td>2007</td> <td>Nanosecond-resolution timestamps; seconds fields are no longer integers.</td> </tr> <tr> <td>4.3.3</td> <td>2007</td> <td>-perm /000 now matches all files instead of none.</td> </tr> <tr> <td>4.2.2</td> <td>2004</td> <td>Shell metacharacters (`*', `?' or `[]' for example) used in filename patterns match a leading `.', because IEEE POSIX interpretation 126 requires this.</td> </tr>
</table> <h2>NON-BUGS</h2> <h3>Operator precedence surprises</h3>
<p>The command <b>find . -name afile -o -name bfile -print</b> will never print <i>afile</i> because this is actually equivalent to <b>find . -name afile -o \( -name bfile -a -print \)</b>. Remember that the precedence of <b>-a</b> is higher than that of <b>-o</b> and when there is no operator specified between tests, <b>-a</b> is assumed.</p> <h3>“paths must precede expression” error message</h3>
<pre><b>$ find . -name *.c -print</b>
find: paths must precede expression
find: possible unquoted pattern after predicate `-name'?</pre>
<p>This happens when the shell could expand the pattern <i>*.c</i> to more than one file name existing in the current directory, and passing the resulting file names in the command line to <b>find</b> like this:</p>
<pre><b>find . -name frcode.c locate.c word_io.c -print</b></pre>
<p>That command is of course not going to work, because the <b>-name</b> predicate allows exactly only one pattern as argument. Instead of doing things this way, you should enclose the pattern in quotes or escape the wildcard, thus allowing <b>find</b> to use the pattern with the wildcard during the search for file name matching instead of file names expanded by the parent shell:</p>
<pre><b>$ find . -name '*.c' -print</b>
<b>$ find . -name \*.c -print</b></pre> <h2>BUGS</h2>
<p>There are security problems inherent in the behaviour that the POSIX standard specifies for <b>find</b>, which therefore cannot be fixed. For example, the <b>-exec</b> action is inherently insecure, and <b>-execdir</b> should be used instead.</p>
<p>The environment variable <b>LC_COLLATE</b> has no effect on the <b>-ok</b> action.</p> <h2>REPORTING BUGS</h2>
<p>GNU findutils online help: &lt;https://www.gnu.org/software/findutils/#get-help&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p>
<p>Report any other issue via the form at the GNU Savannah bug tracker:</p>
<p>&lt;https://savannah.gnu.org/bugs/?group=findutils&gt;</p><p>General topics about the GNU findutils package are discussed at the <i>bug-findutils</i> mailing list:</p><p>&lt;https://lists.gnu.org/mailman/listinfo/bug-findutils&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1990–2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1), <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b>updatedb</b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1), <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b>locatedb</b>(5), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p>
<p>Full documentation &lt;https://www.gnu.org/software/findutils/find&gt; <br/> or available locally via: <b>info find</b></p>
