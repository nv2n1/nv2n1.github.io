---

title: "perlfunc(1)"
name: "perlfunc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlfunc/"
description: "perlfunc – Perl builtin functions"
---

<p>perlfunc – Perl builtin functions</p> <h2>DESCRIPTION</h2>
<p>The functions in this section can serve as terms in an expression. They fall into two major categories: list operators and named unary operators. These differ in their precedence relationship with a following comma. (See the precedence table in perlop.) List operators take more than one argument, while unary operators can never take more than one argument. Thus, a comma terminates the argument of a unary operator, but merely separates the arguments of a list operator. A unary operator generally provides scalar context to its argument, while a list operator may provide either scalar or list contexts for its arguments. If it does both, scalar arguments come first and list argument follow, and there can only ever be one such list argument. For instance, &quot;splice&quot; has three scalar arguments followed by a list, whereas &quot;gethostbyname&quot; has four scalar arguments.</p>
<p>In the syntax descriptions that follow, list operators that expect a list (and provide list context for elements of the list) are shown with LIST as an argument. Such a list may consist of any combination of scalar arguments or list values; the list values will be included in the list as if each individual element were interpolated at that point in the list, forming a longer single-dimensional list value. Commas should separate literal elements of the LIST.</p>
<p>Any function in the list below may be used either with or without parentheses around its arguments. (The syntax descriptions omit the parentheses.) If you use parentheses, the simple but occasionally surprising rule is this: It <i>looks</i> like a function, therefore it <i>is</i> a function, and precedence doesn't matter. Otherwise it's a list operator or unary operator, and precedence does matter. Whitespace between the function and left parenthesis doesn't count, so sometimes you need to be careful:</p>

<pre>    print 1+2+4;      # Prints 7.
    print(1+2) + 4;   # Prints 3.
    print (1+2)+4;    # Also prints 3!
    print +(1+2)+4;   # Prints 7.
    print ((1+2)+4);  # Prints 7.
</pre>
<p>If you run Perl with the &quot;use warnings&quot; pragma, it can warn you about this. For example, the third line above produces:</p>

<pre>    print (...) interpreted as function at - line 1.
    Useless use of integer addition in void context at - line 1.
</pre>
<p>A few functions take no arguments at all, and therefore work as neither unary nor list operators. These include such functions as &quot;time&quot; and &quot;endpwent&quot;. For example, &quot;time+86_400&quot; always means &quot;time() + 86_400&quot;.</p>
<p>For functions that can be used in either a scalar or list context, nonabortive failure is generally indicated in scalar context by returning the undefined value, and in list context by returning the empty list.</p>
<p>Remember the following important rule: There is <b>no rule</b> that relates the behavior of an expression in list context to its behavior in scalar context, or vice versa. It might do two totally different things. Each operator and function decides which sort of value would be most appropriate to return in scalar context. Some operators return the length of the list that would have been returned in list context. Some operators return the first value in the list. Some operators return the last value in the list. Some operators return a count of successful operations. In general, they do what you want, unless you want consistency.</p>
<p>A named array in scalar context is quite different from what would at first glance appear to be a list in scalar context. You can't get a list like &quot;(1,2,3)&quot; into being in scalar context, because the compiler knows the context at compile time. It would generate the scalar comma operator there, not the list concatenation version of the comma. That means it was never a list to start with.</p>
<p>In general, functions in Perl that serve as wrappers for system calls (&quot;syscalls&quot;) of the same name (like <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b>closedir</b>(2), etc.) return true when they succeed and &quot;undef&quot; otherwise, as is usually mentioned in the descriptions below. This is different from the C interfaces, which return -1 on failure. Exceptions to this rule include &quot;wait&quot;, &quot;waitpid&quot;, and &quot;syscall&quot;. System calls also set the special $! variable on failure. Other functions do not, except accidentally.</p>
<p>Extension modules can also hook into the Perl parser to define new kinds of keyword-headed expression. These may look like functions, but may also look completely different. The syntax following the keyword is defined entirely by the extension. If you are an implementor, see &quot;PL_keyword_plugin&quot; in perlapi for the mechanism. If you are using such a module, see the module's documentation for details of the syntax that it defines.</p> <h3>Perl Functions by Category</h3>
<p>Here are Perl's functions (including things that look like functions, like some keywords and named operators) arranged by category. Some functions appear in more than one place. Any warnings, including those produced by keywords, are described in perldiag and warnings.</p>
<dl> 
<dt>Functions for SCALARs or strings</dt> 
<dd>&quot;chomp&quot;, &quot;chop&quot;, &quot;chr&quot;, &quot;crypt&quot;, &quot;fc&quot;, &quot;hex&quot;, &quot;index&quot;, &quot;lc&quot;, &quot;lcfirst&quot;, &quot;length&quot;, &quot;oct&quot;, &quot;ord&quot;, &quot;pack&quot;, &quot;q//&quot;, &quot;qq//&quot;, &quot;reverse&quot;, &quot;rindex&quot;, &quot;sprintf&quot;, &quot;substr&quot;, &quot;tr///&quot;, &quot;uc&quot;, &quot;ucfirst&quot;, &quot;y///&quot; <p>&quot;fc&quot; is available only if the &quot;fc&quot; feature is enabled or if it is prefixed with &quot;CORE::&quot;. The &quot;fc&quot; feature is enabled automatically with a &quot;use v5.16&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>Regular expressions and pattern matching</dt> 
<dd>&quot;m//&quot;, &quot;pos&quot;, &quot;qr//&quot;, &quot;quotemeta&quot;, &quot;s///&quot;, &quot;split&quot;, &quot;study&quot;</dd> 
<dt>Numeric functions</dt> 
<dd>&quot;abs&quot;, &quot;atan2&quot;, &quot;cos&quot;, &quot;exp&quot;, &quot;hex&quot;, &quot;int&quot;, &quot;log&quot;, &quot;oct&quot;, &quot;rand&quot;, &quot;sin&quot;, &quot;sqrt&quot;, &quot;srand&quot;</dd> 
<dt>Functions for real @ARRAYs</dt> 
<dd>&quot;each&quot;, &quot;keys&quot;, &quot;pop&quot;, &quot;push&quot;, &quot;shift&quot;, &quot;splice&quot;, &quot;unshift&quot;, &quot;values&quot;</dd> 
<dt>Functions for list data</dt> 
<dd>&quot;all&quot;, &quot;any&quot;, &quot;grep&quot;, &quot;join&quot;, &quot;map&quot;, &quot;qw//&quot;, &quot;reverse&quot;, &quot;sort&quot;, &quot;unpack&quot;</dd> 
<dt>Functions for real %HASHes</dt> 
<dd>&quot;delete&quot;, &quot;each&quot;, &quot;exists&quot;, &quot;keys&quot;, &quot;values&quot;</dd> 
<dt>Input and output functions</dt> 
<dd>&quot;binmode&quot;, &quot;close&quot;, &quot;closedir&quot;, &quot;dbmclose&quot;, &quot;dbmopen&quot;, &quot;die&quot;, &quot;eof&quot;, &quot;fileno&quot;, &quot;flock&quot;, &quot;format&quot;, &quot;getc&quot;, &quot;print&quot;, &quot;printf&quot;, &quot;read&quot;, &quot;readdir&quot;, &quot;readline&quot;, &quot;rewinddir&quot;, &quot;say&quot;, &quot;seek&quot;, &quot;seekdir&quot;, &quot;select&quot;, &quot;syscall&quot;, &quot;sysread&quot;, &quot;sysseek&quot;, &quot;syswrite&quot;, &quot;tell&quot;, &quot;telldir&quot;, &quot;truncate&quot;, &quot;warn&quot;, &quot;write&quot; <p>&quot;say&quot; is available only if the &quot;say&quot; feature is enabled or if it is prefixed with &quot;CORE::&quot;. The &quot;say&quot; feature is enabled automatically with a &quot;use v5.10&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>Functions for fixed-length data or records</dt> 
<dd>&quot;pack&quot;, &quot;read&quot;, &quot;syscall&quot;, &quot;sysread&quot;, &quot;sysseek&quot;, &quot;syswrite&quot;, &quot;unpack&quot;, &quot;vec&quot;</dd> 
<dt>Functions for filehandles, files, or directories</dt> 
<dd>&quot;-<i>X</i>&quot;, &quot;chdir&quot;, &quot;chmod&quot;, &quot;chown&quot;, &quot;chroot&quot;, &quot;fcntl&quot;, &quot;glob&quot;, &quot;ioctl&quot;, &quot;link&quot;, &quot;lstat&quot;, &quot;mkdir&quot;, &quot;open&quot;, &quot;opendir&quot;, &quot;readlink&quot;, &quot;rename&quot;, &quot;rmdir&quot;, &quot;select&quot;, &quot;stat&quot;, &quot;symlink&quot;, &quot;sysopen&quot;, &quot;umask&quot;, &quot;unlink&quot;, &quot;utime&quot;</dd> 
<dt>Keywords related to the control flow of your Perl program</dt> 
<dd>&quot;break&quot;, &quot;caller&quot;, &quot;continue&quot;, &quot;die&quot;, &quot;do&quot;, &quot;dump&quot;, &quot;eval&quot;, &quot;evalbytes&quot;, &quot;exit&quot;, &quot;__FILE__&quot;, &quot;goto&quot;, &quot;last&quot;, &quot;__LINE__&quot;, &quot;method&quot;, &quot;next&quot;, &quot;__PACKAGE__&quot;, &quot;redo&quot;, &quot;return&quot;, &quot;sub&quot;, &quot;__SUB__&quot;, &quot;wantarray&quot; <p>&quot;break&quot; is available only if you enable the experimental &quot;switch&quot; feature or use the &quot;CORE::&quot; prefix. The &quot;switch&quot; feature also enables the &quot;default&quot;, &quot;given&quot; and &quot;when&quot; statements, which are documented in &quot;Switch Statements&quot; in perlsyn. The &quot;switch&quot; feature is enabled automatically with a &quot;use v5.10&quot; (or higher) declaration in the current scope. In Perl v5.14 and earlier, &quot;continue&quot; required the &quot;switch&quot; feature, like the other keywords.</p> <p>&quot;evalbytes&quot; is only available with the &quot;evalbytes&quot; feature (see feature) or if prefixed with &quot;CORE::&quot;. &quot;__SUB__&quot; is only available with the &quot;current_sub&quot; feature or if prefixed with &quot;CORE::&quot;. Both the &quot;evalbytes&quot; and &quot;current_sub&quot; features are enabled automatically with a &quot;use v5.16&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>Keywords related to scoping</dt> 
<dd>&quot;caller&quot;, &quot;class&quot;, &quot;field&quot;, &quot;import&quot;, &quot;local&quot;, &quot;my&quot;, &quot;our&quot;, &quot;package&quot;, &quot;state&quot;, &quot;use&quot; <p>&quot;state&quot; is available only if the &quot;state&quot; feature is enabled or if it is prefixed with &quot;CORE::&quot;. The &quot;state&quot; feature is enabled automatically with a &quot;use v5.10&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>Miscellaneous functions</dt> 
<dd>&quot;defined&quot;, &quot;formline&quot;, &quot;lock&quot;, &quot;prototype&quot;, &quot;reset&quot;, &quot;scalar&quot;, &quot;undef&quot;</dd> 
<dt>Functions for processes and process groups</dt> 
<dd>&quot;alarm&quot;, &quot;exec&quot;, &quot;fork&quot;, &quot;getpgrp&quot;, &quot;getppid&quot;, &quot;getpriority&quot;, &quot;kill&quot;, &quot;pipe&quot;, &quot;qx//&quot;, &quot;readpipe&quot;, &quot;setpgrp&quot;, &quot;setpriority&quot;, &quot;sleep&quot;, &quot;system&quot;, &quot;times&quot;, &quot;wait&quot;, &quot;waitpid&quot;</dd> 
<dt>Keywords related to Perl modules</dt> 
<dd>&quot;do&quot;, &quot;import&quot;, &quot;no&quot;, &quot;package&quot;, &quot;require&quot;, &quot;use&quot;</dd> 
<dt>Keywords related to classes and object-orientation</dt> 
<dd>&quot;bless&quot;, &quot;class&quot;, &quot;__CLASS__&quot;, &quot;dbmclose&quot;, &quot;dbmopen&quot;, &quot;field&quot;, &quot;method&quot;, &quot;package&quot;, &quot;ref&quot;, &quot;tie&quot;, &quot;tied&quot;, &quot;untie&quot;, &quot;use&quot;</dd> 
<dt>Low-level socket functions</dt> 
<dd>&quot;accept&quot;, &quot;bind&quot;, &quot;connect&quot;, &quot;getpeername&quot;, &quot;getsockname&quot;, &quot;getsockopt&quot;, &quot;listen&quot;, &quot;recv&quot;, &quot;send&quot;, &quot;setsockopt&quot;, &quot;shutdown&quot;, &quot;socket&quot;, &quot;socketpair&quot;</dd> 
<dt>System V interprocess communication functions</dt> 
<dd>&quot;msgctl&quot;, &quot;msgget&quot;, &quot;msgrcv&quot;, &quot;msgsnd&quot;, &quot;semctl&quot;, &quot;semget&quot;, &quot;semop&quot;, &quot;shmctl&quot;, &quot;shmget&quot;, &quot;shmread&quot;, &quot;shmwrite&quot;</dd> 
<dt>Fetching user and group info</dt> 
<dd>&quot;endgrent&quot;, &quot;endhostent&quot;, &quot;endnetent&quot;, &quot;endpwent&quot;, &quot;getgrent&quot;, &quot;getgrgid&quot;, &quot;getgrnam&quot;, &quot;getlogin&quot;, &quot;getpwent&quot;, &quot;getpwnam&quot;, &quot;getpwuid&quot;, &quot;setgrent&quot;, &quot;setpwent&quot;</dd> 
<dt>Fetching network info</dt> 
<dd>&quot;endprotoent&quot;, &quot;endservent&quot;, &quot;gethostbyaddr&quot;, &quot;gethostbyname&quot;, &quot;gethostent&quot;, &quot;getnetbyaddr&quot;, &quot;getnetbyname&quot;, &quot;getnetent&quot;, &quot;getprotobyname&quot;, &quot;getprotobynumber&quot;, &quot;getprotoent&quot;, &quot;getservbyname&quot;, &quot;getservbyport&quot;, &quot;getservent&quot;, &quot;sethostent&quot;, &quot;setnetent&quot;, &quot;setprotoent&quot;, &quot;setservent&quot;</dd> 
<dt>Time-related functions</dt> 
<dd>&quot;gmtime&quot;, &quot;localtime&quot;, &quot;time&quot;, &quot;times&quot;</dd> 
<dt>Non-function keywords</dt> 
<dd>&quot;ADJUST&quot;, &quot;and&quot;, &quot;AUTOLOAD&quot;, &quot;BEGIN&quot;, &quot;catch&quot;, &quot;CHECK&quot;, &quot;cmp&quot;, &quot;CORE&quot;, &quot;__DATA__&quot;, &quot;default&quot;, &quot;defer&quot;, &quot;DESTROY&quot;, &quot;else&quot;, &quot;elseif&quot;, &quot;elsif&quot;, &quot;END&quot;, &quot;__END__&quot;, &quot;eq&quot;, &quot;finally&quot;, &quot;for&quot;, &quot;foreach&quot;, &quot;ge&quot;, &quot;given&quot;, &quot;gt&quot;, &quot;if&quot;, &quot;INIT&quot;, &quot;isa&quot;, &quot;le&quot;, &quot;lt&quot;, &quot;ne&quot;, &quot;not&quot;, &quot;or&quot;, &quot;try&quot;, &quot;UNITCHECK&quot;, &quot;unless&quot;, &quot;until&quot;, &quot;when&quot;, &quot;while&quot;, &quot;x&quot;, &quot;xor&quot;</dd>
</dl> <h3>Portability</h3>
<p>Perl was born in Unix and can therefore access all common Unix system calls. In non-Unix environments, the functionality of some Unix system calls may not be available or details of the available functionality may differ slightly. The Perl functions affected by this are:</p>
<p>&quot;-<i>X</i>&quot;, &quot;binmode&quot;, &quot;chmod&quot;, &quot;chown&quot;, &quot;chroot&quot;, &quot;crypt&quot;, &quot;dbmclose&quot;, &quot;dbmopen&quot;, &quot;dump&quot;, &quot;endgrent&quot;, &quot;endhostent&quot;, &quot;endnetent&quot;, &quot;endprotoent&quot;, &quot;endpwent&quot;, &quot;endservent&quot;, &quot;exec&quot;, &quot;fcntl&quot;, &quot;flock&quot;, &quot;fork&quot;, &quot;getgrent&quot;, &quot;getgrgid&quot;, &quot;gethostbyname&quot;, &quot;gethostent&quot;, &quot;getlogin&quot;, &quot;getnetbyaddr&quot;, &quot;getnetbyname&quot;, &quot;getnetent&quot;, &quot;getppid&quot;, &quot;getpgrp&quot;, &quot;getpriority&quot;, &quot;getprotobynumber&quot;, &quot;getprotoent&quot;, &quot;getpwent&quot;, &quot;getpwnam&quot;, &quot;getpwuid&quot;, &quot;getservbyport&quot;, &quot;getservent&quot;, &quot;getsockopt&quot;, &quot;glob&quot;, &quot;ioctl&quot;, &quot;kill&quot;, &quot;link&quot;, &quot;lstat&quot;, &quot;msgctl&quot;, &quot;msgget&quot;, &quot;msgrcv&quot;, &quot;msgsnd&quot;, &quot;open&quot;, &quot;pipe&quot;, &quot;readlink&quot;, &quot;rename&quot;, &quot;select&quot;, &quot;semctl&quot;, &quot;semget&quot;, &quot;semop&quot;, &quot;setgrent&quot;, &quot;sethostent&quot;, &quot;setnetent&quot;, &quot;setpgrp&quot;, &quot;setpriority&quot;, &quot;setprotoent&quot;, &quot;setpwent&quot;, &quot;setservent&quot;, &quot;setsockopt&quot;, &quot;shmctl&quot;, &quot;shmget&quot;, &quot;shmread&quot;, &quot;shmwrite&quot;, &quot;socket&quot;, &quot;socketpair&quot;, &quot;stat&quot;, &quot;symlink&quot;, &quot;syscall&quot;, &quot;sysopen&quot;, &quot;system&quot;, &quot;times&quot;, &quot;truncate&quot;, &quot;umask&quot;, &quot;unlink&quot;, &quot;utime&quot;, &quot;wait&quot;, &quot;waitpid&quot;</p>
<p>For more information about the portability of these functions, see perlport and other available platform-specific documentation.</p> <h3>Alphabetical Listing of Perl Functions</h3>
<dl> 
<dt>-X FILEHANDLE</dt> 
 
<dt>-X EXPR</dt> 
 
<dt>-X DIRHANDLE</dt> 
 
<dt>-X</dt> 
<dd>A file test, where X is one of the letters listed below. This unary operator takes one argument, either a filename, a filehandle, or a dirhandle, and tests the associated file to see if something is true about it. If the argument is omitted, tests $_, except for &quot;-t&quot;, which tests STDIN. Unless otherwise documented, it returns 1 for true and '' for false. If the file doesn't exist or can't be examined, it returns &quot;undef&quot; and sets $! (errno). With the exception of the &quot;-l&quot; test they all follow symbolic links because they use stat() and not lstat() (so dangling symlinks can't be examined and will therefore report failure). <p>Despite the funny names, precedence is the same as any other named unary operator. The operator may be any of:</p>  <pre>    -r  File is readable by effective uid/gid.
    -w  File is writable by effective uid/gid.
    -x  File is executable by effective uid/gid.
    -o  File is owned by effective uid.
    -R  File is readable by real uid/gid.
    -W  File is writable by real uid/gid.
    -X  File is executable by real uid/gid.
    -O  File is owned by real uid.
    -e  File exists.
    -z  File has zero size (is empty).
    -s  File has nonzero size (returns size in bytes).
    -f  File is a plain file.
    -d  File is a directory.
    -l  File is a symbolic link (false if symlinks aren't
        supported by the file system).
    -p  File is a named pipe (FIFO), or Filehandle is a pipe.
    -S  File is a socket.
    -b  File is a block special file.
    -c  File is a character special file.
    -t  Filehandle is opened to a tty.
    -u  File has setuid bit set.
    -g  File has setgid bit set.
    -k  File has sticky bit set.
    -T  File is an ASCII or UTF-8 text file (heuristic guess).
    -B  File is a &quot;binary&quot; file (opposite of -T).
    -M  Script start time minus file modification time, in days.
    -A  Same for access time.
    -C  Same for inode change time (Unix, may differ for other
        platforms)
    </pre> <p>Example:</p>  <pre>    while (&lt;&gt;) {
        chomp;
        next unless -f $_;  # ignore specials
        #...
    }
    </pre> <p>Note that &quot;-s/a/b/&quot; does not do a negated substitution. Saying &quot;-exp($foo)&quot; still works as expected, however: only single letters following a minus are interpreted as file tests.</p> <p>These operators are exempt from the &quot;looks like a function rule&quot; described above. That is, an opening parenthesis after the operator does not affect how much of the following code constitutes the argument. Put the opening parentheses before the operator to separate it from code that follows (this applies only to operators with higher precedence than unary operators, of course):</p>  <pre>    -s($file) + 1024   # probably wrong; same as -s($file + 1024)
    (-s $file) + 1024  # correct
    </pre> <p>The interpretation of the file permission operators &quot;-r&quot;, &quot;-R&quot;, &quot;-w&quot;, &quot;-W&quot;, &quot;-x&quot;, and &quot;-X&quot; is by default based solely on the mode of the file and the uids and gids of the user. There may be other reasons you can't actually read, write, or execute the file: for example network filesystem access controls, ACLs (access control lists), read-only filesystems, and unrecognized executable formats. Note that the use of these six specific operators to verify if some operation is possible is usually a mistake, because it may be open to race conditions.</p> <p>Also note that, for the superuser on the local filesystems, the &quot;-r&quot;, &quot;-R&quot;, &quot;-w&quot;, and &quot;-W&quot; tests always return 1, and &quot;-x&quot; and &quot;-X&quot; return 1 if any execute bit is set in the mode. Scripts run by the superuser may thus need to do a &quot;stat&quot; to determine the actual mode of the file, or temporarily set their effective uid to something else.</p> <p>If you are using ACLs, there is a pragma called &quot;filetest&quot; that may produce more accurate results than the bare &quot;stat&quot; mode bits. When under &quot;use filetest 'access'&quot;, the above-mentioned filetests test whether the permission can(not) be granted using the <b><a href="/docs/linux/man/2-access/">access</a></b>(2) family of system calls. Also note that the &quot;-x&quot; and &quot;-X&quot; tests may under this pragma return true even if there are no execute permission bits set (nor any extra execute permission ACLs). This strangeness is due to the underlying system calls' definitions. Note also that, due to the implementation of &quot;use filetest 'access'&quot;, the &quot;_&quot; special filehandle won't cache the results of the file tests when this pragma is in effect. Read the documentation for the &quot;filetest&quot; pragma for more information.</p> <p>The &quot;-T&quot; and &quot;-B&quot; tests work as follows. The first block or so of the file is examined to see if it is valid UTF-8 that includes non-ASCII characters. If so, it's a &quot;-T&quot; file. Otherwise, that same portion of the file is examined for odd characters such as strange control codes or characters with the high bit set. If more than a third of the characters are strange, it's a &quot;-B&quot; file; otherwise it's a &quot;-T&quot; file. Also, any file containing a zero byte in the examined portion is considered a binary file. (If executed within the scope of a use locale which includes &quot;LC_CTYPE&quot;, odd characters are anything that isn't a printable nor space in the current locale.) If &quot;-T&quot; or &quot;-B&quot; is used on a filehandle, the current IO buffer is examined rather than the first block. Both &quot;-T&quot; and &quot;-B&quot; return true on an empty file, or a file at EOF when testing a filehandle. Because you have to read a file to do the &quot;-T&quot; test, on most occasions you want to use a &quot;-f&quot; against the file first, as in &quot;next unless -f $file &amp;&amp; -T $file&quot;.</p> <p>If any of the file tests (or either the &quot;stat&quot; or &quot;lstat&quot; operator) is given the special filehandle consisting of a solitary underline, then the stat structure of the previous file test (or &quot;stat&quot; operator) is used, saving a system call. (This doesn't work with &quot;-t&quot;, and you need to remember that &quot;lstat&quot; and &quot;-l&quot; leave values in the stat structure for the symbolic link, not the real file.) (Also, if the stat buffer was filled by an &quot;lstat&quot; call, &quot;-T&quot; and &quot;-B&quot; will reset it with the results of &quot;stat _&quot;). Example:</p>  <pre>    print &quot;Can do.\n&quot; if -r $x || -w _ || -x _;
    stat($filename);
    print &quot;Readable\n&quot; if -r _;
    print &quot;Writable\n&quot; if -w _;
    print &quot;Executable\n&quot; if -x _;
    print &quot;Setuid\n&quot; if -u _;
    print &quot;Setgid\n&quot; if -g _;
    print &quot;Sticky\n&quot; if -k _;
    print &quot;Text\n&quot; if -T _;
    print &quot;Binary\n&quot; if -B _;
    </pre> <p>As of Perl 5.10.0, as a form of purely syntactic sugar, you can stack file test operators, in a way that &quot;-f -w -x $file&quot; is equivalent to &quot;-x $file &amp;&amp; -w _ &amp;&amp; -f _&quot;. (This is only fancy syntax: if you use the return value of &quot;-f $file&quot; as an argument to another filetest operator, no special magic will happen.)</p> <p>Portability issues: &quot;-X&quot; in perlport.</p> <p>To avoid confusing would-be users of your code with mysterious syntax errors, put something like this at the top of your script:</p>  <pre>    use v5.10;  # so filetest ops can stack
    </pre> </dd> 
<dt>abs VALUE</dt> 
 
<dt>abs</dt> 
<dd>Returns the absolute value of its argument. If VALUE is omitted, uses $_.</dd> 
<dt>accept NEWSOCKET,GENERICSOCKET</dt> 
<dd>Accepts an incoming socket connect, just as <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) does. Returns the packed address if it succeeded, false otherwise. See the example in &quot;Sockets: Client/Server Communication&quot; in perlipc. <p>On systems that support a close-on-exec flag on files, the flag will be set for the newly opened file descriptor, as determined by the value of $^F. See &quot;$^F&quot; in perlvar.</p> </dd> 
<dt>alarm SECONDS</dt> 
 
<dt>alarm</dt> 
<dd>Arranges to have a SIGALRM delivered to this process after the specified number of wallclock seconds has elapsed. If SECONDS is not specified, the value stored in $_ is used. (On some machines, unfortunately, the elapsed time may be up to one second less or more than you specified because of how seconds are counted, and process scheduling may delay the delivery of the signal even further.) <p>Only one timer may be counting at once. Each call disables the previous timer, and an argument of 0 may be supplied to cancel the previous timer without starting a new one. The returned value is the amount of time remaining on the previous timer.</p> <p>For delays of finer granularity than one second, the Time::HiRes module (from CPAN, and starting from Perl 5.8 part of the standard distribution) provides &quot;ualarm&quot;. You may also use Perl's four-argument version of &quot;select&quot; leaving the first three arguments undefined, or you might be able to use the &quot;syscall&quot; interface to access <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) if your system supports it. See perlfaq8 for details.</p> <p>It is usually a mistake to intermix &quot;alarm&quot; and &quot;sleep&quot; calls, because &quot;sleep&quot; may be internally implemented on your system with &quot;alarm&quot;.</p> <p>If you want to use &quot;alarm&quot; to time out a system call you need to use an &quot;eval&quot;/&quot;die&quot; pair. You can't rely on the alarm causing the system call to fail with $! set to &quot;EINTR&quot; because Perl sets up signal handlers to restart system calls on some systems. Using &quot;eval&quot;/&quot;die&quot; always works, modulo the caveats given in &quot;Signals&quot; in perlipc.</p>  <pre>    eval {
        local $SIG{ALRM} = sub { die &quot;alarm\n&quot; }; # NB: \n required
        alarm $timeout;
        my $nread = sysread $socket, $buffer, $size;
        alarm 0;
    };
    if ($@) {
        die unless $@ eq &quot;alarm\n&quot;;   # propagate unexpected errors
        # timed out
    }
    else {
        # didn't
    }
    </pre> <p>For more information see perlipc.</p> <p>Portability issues: &quot;alarm&quot; in perlport.</p> </dd> 
<dt>all BLOCK LIST</dt> 
<dd>Evaluates the BLOCK for each element of the LIST (locally setting $_ to each element) and checks the truth of the result of that block. Returns true if every element makes the block yield true, or returns false if at least one element makes the block false. <p>As soon as any element makes the block yield false, then the result of this operator is determined. It will short-circuit in that case and not consider any further elements.</p> <p>When used as a condition, this is similar to using &quot;grep&quot; to count that every value satisfies the condition, except for this short-circuit behaviour.</p>  <pre>    if( all { length $_ } @strings ) {
        say &quot;Every string is non-empty&quot;;
    }
    </pre> <p>is roughly equivalent to</p>  <pre>    if( @strings == grep { length $_ } @strings ) ...
    </pre> <p>This operator is only available if the &quot;keyword_all&quot; feature is enabled.</p> <p>It is currently considered <b>experimental</b>, and will issue a compile-time warning in the category &quot;experimental::all&quot; unless that category is silenced.</p> </dd> 
<dt>any BLOCK LIST</dt> 
<dd>Evaluates the BLOCK for each element of the LIST (locally setting $_ to each element) and checks the truth of the result of that block. Returns true if at least one element makes the block yield true, or returns false if no element is found to make it true. <p>As soon as any element makes the block yield true, then the result of this operator is determined. It will short-circuit in that case and not consider any further elements.</p> <p>When used as a condition, this is similar to &quot;grep&quot;, except for this short-circuit behaviour.</p>  <pre>    if( any { length $_ } @strings ) {
        say &quot;At least one string is non-empty&quot;;
    }
    </pre> <p>is roughly equivalent to</p>  <pre>    if( grep { length $_ } @strings ) ...
    </pre> <p>This operator is only available if the &quot;keyword_any&quot; feature is enabled.</p> <p>It is currently considered <b>experimental</b>, and will issue a compile-time warning in the category &quot;experimental::any&quot; unless that category is silenced.</p> </dd> 
<dt>atan2 Y,X</dt> 
<dd>Returns the arctangent of Y/X in the range -PI to PI. <p>For the tangent operation, you may use the &quot;Math::Trig::tan&quot; function, or use the familiar relation:</p>  <pre>    sub tan { sin($_[0]) / cos($_[0])  }
    </pre> <p>The return value for &quot;atan2(0,0)&quot; is implementation-defined; consult your <b><a href="/docs/linux/man/3-atan2/">atan2</a></b>(3) manpage for more information.</p> <p>Portability issues: &quot;atan2&quot; in perlport.</p> </dd> 
<dt>bind SOCKET,NAME</dt> 
<dd>Binds a network address to a socket, just as <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) does. Returns true if it succeeded, false otherwise. NAME should be a packed address of the appropriate type for the socket. See the examples in &quot;Sockets: Client/Server Communication&quot; in perlipc.</dd> 
<dt>binmode FILEHANDLE, LAYER</dt> 
 
<dt>binmode FILEHANDLE</dt> 
<dd>Arranges for FILEHANDLE to be read or written in &quot;binary&quot; or &quot;text&quot; mode on systems where the run-time libraries distinguish between binary and text files. If FILEHANDLE is an expression, the value is taken as the name of the filehandle. Returns true on success, otherwise it returns &quot;undef&quot; and sets $! (errno). <p>On some systems (in general, DOS- and Windows-based systems) &quot;binmode&quot; is necessary when you're not working with a text file. For the sake of portability it is a good idea always to use it when appropriate, and never to use it when it isn't appropriate. Also, people can set their I/O to be by default UTF8-encoded Unicode, not bytes.</p> <p>In other words: regardless of platform, use &quot;binmode&quot; on binary data, like images, for example.</p> <p>If LAYER is present it is a single string, but may contain multiple directives. The directives alter the behaviour of the filehandle. When LAYER is present, using binmode on a text file makes sense.</p> <p>If LAYER is omitted or specified as &quot;:raw&quot; the filehandle is made suitable for passing binary data. This includes turning off possible CRLF translation and marking it as bytes (as opposed to Unicode characters). Note that, despite what may be implied in <i>&quot;Programming Perl&quot;</i> (the Camel, 3rd edition) or elsewhere, &quot;:raw&quot; is <i>not</i> simply the inverse of &quot;:crlf&quot;. Other layers that would affect the binary nature of the stream are <i>also</i> disabled. See PerlIO, and the discussion about the PERLIO environment variable in perlrun.</p> <p>The &quot;:bytes&quot;, &quot;:crlf&quot;, &quot;:utf8&quot;, and any other directives of the form &quot;:...&quot;, are called I/O <i>layers</i>. The open pragma can be used to establish default I/O layers.</p> <p><i>The LAYER parameter of the </i><i>&quot;binmode&quot;</i><i></i> <i>function is described as &quot;DISCIPLINE&quot; in &quot;Programming Perl, 3rd</i> <i>Edition&quot;. However, since the publishing of this book, by many known as</i> <i>&quot;Camel III&quot;, the consensus of the naming of this functionality has moved</i> <i>from &quot;discipline&quot; to &quot;layer&quot;. All documentation of this version of Perl</i> <i>therefore refers to &quot;layers&quot; rather than to &quot;disciplines&quot;. Now back to</i> <i>the regularly scheduled documentation...</i></p> <p>To mark FILEHANDLE as UTF-8, use &quot;:utf8&quot; or :encoding(UTF-8). &quot;:utf8&quot; just marks the data as UTF-8 without further checking, while :encoding(UTF-8) checks the data for actually being valid UTF-8. More details can be found in PerlIO::encoding.</p> <p>In general, &quot;binmode&quot; should be called after &quot;open&quot; but before any I/O is done on the filehandle. Calling &quot;binmode&quot; normally flushes any pending buffered output data (and perhaps pending input data) on the handle. An exception to this is the &quot;:encoding&quot; layer that changes the default character encoding of the handle. The &quot;:encoding&quot; layer sometimes needs to be called in mid-stream, and it doesn't flush the stream. &quot;:encoding&quot; also implicitly pushes on top of itself the &quot;:utf8&quot; layer because internally Perl operates on UTF8-encoded Unicode characters.</p> <p>The operating system, device drivers, C libraries, and Perl run-time system all conspire to let the programmer treat a single character (&quot;\n&quot;) as the line terminator, irrespective of external representation. On many operating systems, the native text file representation matches the internal representation, but on some platforms the external representation of &quot;\n&quot; is made up of more than one character.</p> <p>All variants of Unix, Mac OS (old and new), and Stream_LF files on VMS use a single character to end each line in the external representation of text (even though that single character is CARRIAGE RETURN on old, pre-Darwin flavors of Mac OS, and is LINE FEED on Unix and most VMS files). In other systems like OS/2, DOS, and the various flavors of MS-Windows, your program sees a &quot;\n&quot; as a simple &quot;\cJ&quot;, but what's stored in text files are the two characters &quot;\cM\cJ&quot;. That means that if you don't use &quot;binmode&quot; on these systems, &quot;\cM\cJ&quot; sequences on disk will be converted to &quot;\n&quot; on input, and any &quot;\n&quot; in your program will be converted back to &quot;\cM\cJ&quot; on output. This is what you want for text files, but it can be disastrous for binary files.</p> <p>Another consequence of using &quot;binmode&quot; (on some systems) is that special end-of-file markers will be seen as part of the data stream. For systems from the Microsoft family this means that, if your binary data contain &quot;\cZ&quot;, the I/O subsystem will regard it as the end of the file, unless you use &quot;binmode&quot;.</p> <p>&quot;binmode&quot; is important not only for &quot;readline&quot; and &quot;print&quot; operations, but also when using &quot;read&quot;, &quot;seek&quot;, &quot;sysread&quot;, &quot;syswrite&quot; and &quot;tell&quot; (see perlport for more details). See the $/ and &quot;$\&quot; variables in perlvar for how to manually set your input and output line-termination sequences.</p> <p>Portability issues: &quot;binmode&quot; in perlport.</p> </dd> 
<dt>bless REF,CLASSNAME</dt> 
 
<dt>bless REF</dt> 
<dd>&quot;bless&quot; tells Perl to mark the item referred to by &quot;REF&quot; as an object in a package. The two-argument version of &quot;bless&quot; is always preferable unless there is a specific reason to <i>not</i> use it.</dd>
</dl> <ul> <li>Bless the referred-to item into a specific package (recommended form):  <pre>    bless $ref, $package;
    </pre> <p>The two-argument form adds the object to the package specified as the second argument.</p> </li> <li>Bless the referred-to item into package &quot;main&quot;:  <pre>    bless $ref, &quot;&quot;;
    </pre> <p>If the second argument is an empty string, &quot;bless&quot; adds the object to package &quot;main&quot;.</p> </li> <li>Bless the referred-to item into the current package (not inheritable):  <pre>    bless $ref;
    </pre> <p>If &quot;bless&quot; is used without its second argument, the object is created in the current package. The second argument should always be supplied if a derived class might inherit a method executing &quot;bless&quot;. Because it is a potential source of bugs, one-argument &quot;bless&quot; is discouraged.</p> </li>
</ul> <p>See perlobj for more about the blessing (and blessings) of objects.</p>
<p>&quot;bless&quot; returns its first argument, the supplied reference, as the value of the function; since &quot;bless&quot; is commonly the last thing executed in constructors, this means that the reference to the object is returned as the constructor's value and allows the caller to immediately use this returned object in method calls.</p>
<p>&quot;CLASSNAME&quot; should always be a mixed-case name, as all-uppercase and all-lowercase names are meant to be used only for Perl builtin types and pragmas, respectively. Avoid creating all-uppercase or all-lowercase package names to prevent confusion.</p>
<p>Also avoid &quot;bless&quot;ing things into the class name 0; this will cause code which (erroneously) checks the result of &quot;ref&quot; to see if a reference is &quot;bless&quot;ed to fail, as &quot;0&quot;, a false value, is returned.</p>
<p>See &quot;Perl Modules&quot; in perlmod for more details.</p> <dl> 
<dt>break</dt> 
<dd>Break out of a &quot;given&quot; block. <p>&quot;break&quot; is available only if the &quot;switch&quot; feature is enabled or if it is prefixed with &quot;CORE::&quot;. The &quot;switch&quot; feature is enabled automatically with a &quot;use v5.10&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>caller EXPR</dt> 
 
<dt>caller</dt> 
<dd>Returns the context of the current pure perl subroutine call. In scalar context, returns the caller's package name if there <i>is</i> a caller (that is, if we're in a subroutine or &quot;eval&quot; or &quot;require&quot;) and the undefined value otherwise. &quot;caller&quot; never returns XS subs and they are skipped. The next pure perl sub will appear instead of the XS sub in caller's return values. In list context, caller returns  <pre>       # 0         1          2
    my ($package, $filename, $line) = caller;
    </pre> <p>Like &quot;__FILE__&quot; and &quot;__LINE__&quot;, the filename and line number returned here may be altered by the mechanism described at &quot;Plain Old Comments (Not!)&quot; in perlsyn.</p> <p>With EXPR, it returns some extra information that the debugger uses to print a stack trace. The value of EXPR indicates how many call frames to go back before the current one.</p>  <pre>    #  0         1          2      3            4
 my ($package, $filename, $line, $subroutine, $hasargs,
    #  5          6          7            8       9         10
    $wantarray, $evaltext, $is_require, $hints, $bitmask, $hinthash)
  = caller($i);
    </pre> <p>Here, $subroutine is the function that the caller called (rather than the function containing the caller). Note that $subroutine may be &quot;(eval)&quot; if the frame is not a subroutine call, but an &quot;eval&quot;. In such a case additional elements $evaltext and $is_require are set: $is_require is true if the frame is created by a &quot;require&quot; or &quot;use&quot; statement, $evaltext contains the text of the &quot;eval EXPR&quot; statement. In particular, for an &quot;eval BLOCK&quot; statement, $subroutine is &quot;(eval)&quot;, but $evaltext is undefined. (Note also that each &quot;use&quot; statement creates a &quot;require&quot; frame inside an &quot;eval EXPR&quot; frame.) $subroutine may also be &quot;(unknown)&quot; if this particular subroutine happens to have been deleted from the symbol table. $hasargs is true if a new instance of @_ was set up for the frame. $hints and $bitmask contain pragmatic hints that the caller was compiled with. $hints corresponds to $^H, and $bitmask corresponds to &quot;${^WARNING_BITS}&quot;. The $hints and $bitmask values are subject to change between versions of Perl, and are not meant for external use.</p> <p>$hinthash is a reference to a hash containing the value of &quot;%^H&quot; when the caller was compiled, or &quot;undef&quot; if &quot;%^H&quot; was empty. Do not modify the values of this hash, as they are the actual values stored in the optree.</p> <p>Note that the only types of call frames that are visible are subroutine calls and &quot;eval&quot;. Other forms of context, such as &quot;while&quot; or &quot;foreach&quot; loops or &quot;try&quot; blocks are not considered interesting to &quot;caller&quot;, as they do not alter the behaviour of the &quot;return&quot; expression.</p> <p>Furthermore, when called from within the DB package in list context, and with an argument, caller returns more detailed information: it sets the list variable @DB::args to be the arguments with which the subroutine was invoked.</p> <p>Be aware that the optimizer might have optimized call frames away before &quot;caller&quot; had a chance to get the information. That means that caller(N) might not return information about the call frame you expect it to, for &quot;N &gt; 1&quot;. In particular, @DB::args might have information from the previous time &quot;caller&quot; was called.</p> <p>Be aware that setting @DB::args is <i>best effort</i>, intended for debugging or generating backtraces, and should not be relied upon. In particular, as @_ contains aliases to the caller's arguments, Perl does not take a copy of @_, so @DB::args will contain modifications the subroutine makes to @_ or its contents, not the original values at call time. @DB::args, like @_, does not hold explicit references to its elements, so under certain cases its elements may have become freed and reallocated for other variables or temporary values. Finally, a side effect of the current implementation is that the effects of &quot;shift @_&quot; can <i>normally</i> be undone (but not &quot;pop @_&quot; or other splicing, <i>and</i> not if a reference to @_ has been taken, <i>and</i> subject to the caveat about reallocated elements), so @DB::args is actually a hybrid of the current state and initial state of @_. Buyer beware.</p> </dd> 
<dt>chdir EXPR</dt> 
 
<dt>chdir FILEHANDLE</dt> 
 
<dt>chdir DIRHANDLE</dt> 
 
<dt>chdir</dt> 
<dd>Changes the working directory to EXPR, if possible. If EXPR is omitted, changes to the directory specified by $ENV{HOME}, if set; if not, changes to the directory specified by $ENV{LOGDIR}. (Under VMS, the variable $ENV{'SYS$LOGIN'} is also checked, and used if it is set.) If neither is set, &quot;chdir&quot; does nothing and fails. It returns true on success, false otherwise. See the example under &quot;die&quot;. <p>On systems that support <b><a href="/docs/linux/man/2-fchdir/">fchdir</a></b>(2), you may pass a filehandle or directory handle as the argument. On systems that don't support <b><a href="/docs/linux/man/2-fchdir/">fchdir</a></b>(2), passing handles raises an exception.</p> </dd> 
<dt>chmod LIST</dt> 
<dd>Changes the permissions of a list of files. The first element of the list must be the numeric mode, which should probably be an octal number, and which definitely should <i>not</i> be a string of octal digits: 0644 is okay, but &quot;0644&quot; is not. Returns the number of files successfully changed. See also &quot;oct&quot; if all you have is a string.  <pre>    my $cnt = chmod 0755, &quot;foo&quot;, &quot;bar&quot;;
    chmod 0755, @executables;
    my $mode = &quot;0644&quot;; chmod $mode, &quot;foo&quot;;      # !!! sets mode to
                                                # --w----r-T
    my $mode = &quot;0644&quot;; chmod oct($mode), &quot;foo&quot;; # this is better
    my $mode = 0644;   chmod $mode, &quot;foo&quot;;      # this is best
    </pre> <p>On systems that support <b><a href="/docs/linux/man/2-fchmod/">fchmod</a></b>(2), you may pass filehandles among the files. On systems that don't support <b><a href="/docs/linux/man/2-fchmod/">fchmod</a></b>(2), passing filehandles raises an exception. Filehandles must be passed as globs or glob references to be recognized; barewords are considered filenames.</p>  <pre>    open(my $fh, &quot;&lt;&quot;, &quot;foo&quot;);
    my $perm = (stat $fh)[2] &amp; 07777;
    chmod($perm | 0600, $fh);
    </pre> <p>You can also import the symbolic &quot;S_I*&quot; constants from the &quot;Fcntl&quot; module:</p>  <pre>    use Fcntl qw( :mode );
    chmod S_IRWXU|S_IRGRP|S_IXGRP|S_IROTH|S_IXOTH, @executables;
    # Identical to the chmod 0755 of the example above.
    </pre> <p>Portability issues: &quot;chmod&quot; in perlport.</p> </dd> 
<dt>chomp VARIABLE</dt> 
 
<dt>chomp( LIST )</dt> 
 
<dt>chomp</dt> 
<dd>This safer version of &quot;chop&quot; removes any trailing string that corresponds to the current value of $/ (also known as $INPUT_RECORD_SEPARATOR in the &quot;English&quot; module). It returns the total number of characters removed from all its arguments. It's often used to remove the newline from the end of an input record when you're worried that the final record may be missing its newline. When in paragraph mode (&quot;$/ = ''&quot;), it removes all trailing newlines from the string. When in slurp mode (&quot;$/ = undef&quot;) or fixed-length record mode ($/ is a reference to an integer or the like; see perlvar), &quot;chomp&quot; won't remove anything. If VARIABLE is omitted, it chomps $_. Example:  <pre>    while (&lt;&gt;) {
        chomp;  # avoid \n on last field
        my @array = split(/:/);
        # ...
    }
    </pre> <p>If VARIABLE is a hash, it chomps the hash's values, but not its keys, resetting the &quot;each&quot; iterator in the process.</p> <p>You can actually chomp anything that's an lvalue, including an assignment:</p>  <pre>    chomp(my $cwd = `pwd`);
    chomp(my $answer = &lt;STDIN&gt;);
    </pre> <p>If you chomp a list, each element is chomped, and the total number of characters removed is returned.</p> <p>Note that parentheses are necessary when you're chomping anything that is not a simple variable. This is because &quot;chomp $cwd = `pwd`;&quot; is interpreted as &quot;(chomp $cwd) = `pwd`;&quot;, rather than as &quot;chomp( $cwd = `pwd` )&quot; which you might expect. Similarly, &quot;chomp $x, $y&quot; is interpreted as &quot;chomp($x), $y&quot; rather than as &quot;chomp($x, $y)&quot;.</p> </dd> 
<dt>chop VARIABLE</dt> 
 
<dt>chop( LIST )</dt> 
 
<dt>chop</dt> 
<dd>Chops off the last character of a string and returns the character chopped. It is much more efficient than &quot;s/.$//s&quot; because it neither scans nor copies the string. If VARIABLE is omitted, chops $_. If VARIABLE is a hash, it chops the hash's values, but not its keys, resetting the &quot;each&quot; iterator in the process. <p>You can actually chop anything that's an lvalue, including an assignment.</p> <p>If you chop a list, each element is chopped. Only the value of the last &quot;chop&quot; is returned.</p> <p>Note that &quot;chop&quot; returns the last character. To return all but the last character, use &quot;substr($string, 0, -1)&quot;.</p> <p>See also &quot;chomp&quot;.</p> </dd> 
<dt>chown LIST</dt> 
<dd>Changes the owner (and group) of a list of files. The first two elements of the list must be the <i>numeric</i> uid and gid, in that order. A value of -1 in either position is interpreted by most systems to leave that value unchanged. Returns the number of files successfully changed.  <pre>    my $cnt = chown $uid, $gid, 'foo', 'bar';
    chown $uid, $gid, @filenames;
    </pre> <p>On systems that support <b><a href="/docs/linux/man/2-fchown/">fchown</a></b>(2), you may pass filehandles among the files. On systems that don't support <b><a href="/docs/linux/man/2-fchown/">fchown</a></b>(2), passing filehandles raises an exception. Filehandles must be passed as globs or glob references to be recognized; barewords are considered filenames.</p> <p>Here's an example that looks up nonnumeric uids in the passwd file:</p>  <pre>    print &quot;User: &quot;;
    chomp(my $user = &lt;STDIN&gt;);
    print &quot;Files: &quot;;
    chomp(my $pattern = &lt;STDIN&gt;);
    my ($login,$pass,$uid,$gid) = getpwnam($user)
        or die &quot;$user not in passwd file&quot;;
    my @ary = glob($pattern);  # expand filenames
    chown $uid, $gid, @ary;
    </pre> <p>On most systems, you are not allowed to change the ownership of the file unless you're the superuser, although you should be able to change the group to any of your secondary groups. On insecure systems, these restrictions may be relaxed, but this is not a portable assumption. On POSIX systems, you can detect this condition this way:</p>  <pre>    use POSIX qw(pathconf _PC_CHOWN_RESTRICTED);
    my $can_chown_giveaway =
        ! pathconf($path_of_interest, _PC_CHOWN_RESTRICTED);
    </pre> <p>Portability issues: &quot;chown&quot; in perlport.</p> </dd> 
<dt>chr NUMBER</dt> 
 
<dt>chr</dt> 
<dd>Returns the character represented by that NUMBER in the character set. For example, chr(65) is &quot;A&quot; in either ASCII or Unicode, and chr(0x263a) is a Unicode smiley face. <p>Negative values give the Unicode replacement character (chr(0xfffd)), except under the bytes pragma, where the low eight bits of the value (truncated to an integer) are used.</p> <p>If NUMBER is omitted, uses $_.</p> <p>For the reverse, use &quot;ord&quot;.</p> <p>Note that characters from 128 to 255 (inclusive) are by default internally not encoded as UTF-8 for backward compatibility reasons.</p> <p>See perlunicode for more about Unicode.</p> </dd> 
<dt>chroot FILENAME</dt> 
 
<dt>chroot</dt> 
<dd>This function works like the system call by the same name: it makes the named directory the new root directory for all further pathnames that begin with a &quot;/&quot; by your process and all its children. (It doesn't change your current working directory, which is unaffected.) For security reasons, this call is restricted to the superuser. If FILENAME is omitted, does a &quot;chroot&quot; to $_. <p><b>NOTE:</b> It is mandatory for security to chdir(&quot;/&quot;) (&quot;chdir&quot; to the root directory) immediately after a &quot;chroot&quot;, otherwise the current working directory may be outside of the new root.</p> <p>Portability issues: &quot;chroot&quot; in perlport.</p> </dd> 
<dt>class NAMESPACE</dt> 
 
<dt>class NAMESPACE VERSION</dt> 
 
<dt>class NAMESPACE BLOCK</dt> 
 
<dt>class NAMESPACE VERSION BLOCK</dt> 
<dd>Declares the BLOCK or the rest of the compilation unit as being in the given namespace, which implements an object class (see perlclass). This behaves similarly to &quot;package&quot;, except that the newly-created package behaves as a class.</dd> 
<dt>close FILEHANDLE</dt> 
 
<dt>close</dt> 
<dd>Closes the file or pipe associated with the filehandle, flushes the IO buffers, and closes the system file descriptor. Returns true if those operations succeed, and if no error was reported by any PerlIO layer, and there was no existing error on the filehandle. <p>If there was an existing error on the filehandle, close will return false and $! will be set to the error from the failing operation, so you can safely use its value when reporting the error.</p> <p>Closes the currently selected filehandle if the argument is omitted.</p> <p>You don't have to close FILEHANDLE if you are immediately going to do another &quot;open&quot; on it, because &quot;open&quot; closes it for you. (See &quot;open&quot;.) However, an explicit &quot;close&quot; on an input file resets the line counter ($.), while the implicit close done by &quot;open&quot; does not.</p> <p>If the filehandle came from a piped open, &quot;close&quot; returns false if one of the other syscalls involved fails or if its program exits with non-zero status. If the only problem was that the program exited non-zero, $! will be set to 0. Closing a pipe also waits for the process executing on the pipe to exit--in case you wish to look at the output of the pipe afterwards--and implicitly puts the exit status value of that command into $? and &quot;${^CHILD_ERROR_NATIVE}&quot;.</p> <p>If there are multiple threads running, &quot;close&quot; on a filehandle from a piped open returns true without waiting for the child process to terminate, if the filehandle is still open in another thread.</p> <p>Closing the read end of a pipe before the process writing to it at the other end is done writing results in the writer receiving a SIGPIPE. If the other end can't handle that, be sure to read all the data before closing the pipe.</p> <p>Example:</p>  <pre>    open(OUTPUT, '|sort &gt;foo')  # pipe to sort
        or die &quot;Can't start sort: $!&quot;;
    #...                        # print stuff to output
    close OUTPUT                # wait for sort to finish
        or warn $! ? &quot;Error closing sort pipe: $!&quot;
                   : &quot;Exit status $? from sort&quot;;
    open(INPUT, 'foo')          # get sort's results
        or die &quot;Can't open 'foo' for input: $!&quot;;
    </pre> <p>FILEHANDLE may be an expression whose value can be used as an indirect filehandle, usually the real filehandle name or an autovivified handle.</p> <p>If an error occurs when perl implicitly closes a handle, perl will produce a warning. Explicitly calling close on the handle prevents that warning.</p> </dd> 
<dt>closedir DIRHANDLE</dt> 
<dd>Closes a directory opened by &quot;opendir&quot; and returns the success of that system call.</dd> 
<dt>connect SOCKET,NAME</dt> 
<dd>Attempts to connect to a remote socket, just like <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2). Returns true if it succeeded, false otherwise. NAME should be a packed address of the appropriate type for the socket. See the examples in &quot;Sockets: Client/Server Communication&quot; in perlipc.</dd> 
<dt>continue BLOCK</dt> 
 
<dt>continue</dt> 
<dd>When followed by a BLOCK, &quot;continue&quot; is actually a flow control statement rather than a function. If there is a &quot;continue&quot; BLOCK attached to a BLOCK (typically in a &quot;while&quot; or &quot;foreach&quot;), it is always executed just before the conditional is about to be evaluated again, just like the third part of a &quot;for&quot; loop in C. Thus it can be used to increment a loop variable, even when the loop has been continued via the &quot;next&quot; statement (which is similar to the C &quot;continue&quot; statement). <p>&quot;last&quot;, &quot;next&quot;, or &quot;redo&quot; may appear within a &quot;continue&quot; block; &quot;last&quot; and &quot;redo&quot; behave as if they had been executed within the main block. So will &quot;next&quot;, but since it will execute a &quot;continue&quot; block, it may be more entertaining.</p>  <pre>    while (EXPR) {
        ### redo always comes here
        do_something;
    } continue {
        ### next always comes here
        do_something_else;
        # then back to the top to re-check EXPR
    }
    ### last always comes here
    </pre> <p>Omitting the &quot;continue&quot; section is equivalent to using an empty one, logically enough, so &quot;next&quot; goes directly back to check the condition at the top of the loop.</p> <p>When there is no BLOCK, &quot;continue&quot; is a function that falls through the current &quot;when&quot; or &quot;default&quot; block instead of iterating a dynamically enclosing &quot;foreach&quot; or exiting a lexically enclosing &quot;given&quot;. In Perl 5.14 and earlier, this form of &quot;continue&quot; was only available when the &quot;switch&quot; feature was enabled. See feature and &quot;Switch Statements&quot; in perlsyn for more information.</p> </dd> 
<dt>cos EXPR</dt> 
 
<dt>cos</dt> 
<dd>Returns the cosine of EXPR (expressed in radians). If EXPR is omitted, takes the cosine of $_. <p>For the inverse cosine operation, you may use the &quot;Math::Trig::acos&quot; function, or use this relation:</p>  <pre>    sub acos { atan2( sqrt(1 - $_[0] * $_[0]), $_[0] ) }
    </pre> </dd> 
<dt>crypt PLAINTEXT,SALT</dt> 
<dd>Creates a digest string exactly like the <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) function in the C library (assuming that you actually have a version there that has not been extirpated as a potential munition). <p>&quot;crypt&quot; is a one-way hash function. The PLAINTEXT and SALT are turned into a short string, called a digest, which is returned. The same PLAINTEXT and SALT will always return the same string, but there is no (known) way to get the original PLAINTEXT from the hash. Small changes in the PLAINTEXT or SALT will result in large changes in the digest.</p> <p>There is no decrypt function. This function isn't all that useful for cryptography (for that, look for <i>Crypt</i> modules on your nearby CPAN mirror) and the name &quot;crypt&quot; is a bit of a misnomer. Instead it is primarily used to check if two pieces of text are the same without having to transmit or store the text itself. An example is checking if a correct password is given. The digest of the password is stored, not the password itself. The user types in a password that is &quot;crypt&quot;'d with the same salt as the stored digest. If the two digests match, the password is correct.</p> <p>When verifying an existing digest string you should use the digest as the salt (like &quot;crypt($plain, $digest) eq $digest&quot;). The SALT used to create the digest is visible as part of the digest. This ensures &quot;crypt&quot; will hash the new string with the same salt as the digest. This allows your code to work with the standard &quot;crypt&quot; and with more exotic implementations. In other words, assume nothing about the returned string itself nor about how many bytes of SALT may matter.</p> <p>Traditionally the result is a string of 13 bytes: two first bytes of the salt, followed by 11 bytes from the set &quot;[./0-9A-Za-z]&quot;, and only the first eight bytes of PLAINTEXT mattered. But alternative hashing schemes (like MD5), higher level security schemes (like C2), and implementations on non-Unix platforms may produce different strings.</p> <p>When choosing a new salt create a random two character string whose characters come from the set &quot;[./0-9A-Za-z]&quot; (like &quot;join '', ('.', '/', 0..9, 'A'..'Z', 'a'..'z')[rand 64, rand 64]&quot;). This set of characters is just a recommendation; the characters allowed in the salt depend solely on your system's crypt library, and Perl can't restrict what salts &quot;crypt&quot; accepts.</p> <p>Here's an example that makes sure that whoever runs this program knows their password:</p>  <pre>    my $pwd = (getpwuid($&lt;))[1];
    system &quot;stty -echo&quot;;
    print &quot;Password: &quot;;
    chomp(my $word = &lt;STDIN&gt;);
    print &quot;\n&quot;;
    system &quot;stty echo&quot;;
    if (crypt($word, $pwd) ne $pwd) {
        die &quot;Sorry...\n&quot;;
    } else {
        print &quot;ok\n&quot;;
    }
    </pre> <p>Of course, typing in your own password to whoever asks you for it is unwise.</p> <p>The &quot;crypt&quot; function is unsuitable for hashing large quantities of data, not least of all because you can't get the information back. Look at the Digest module for more robust algorithms.</p> <p>If using &quot;crypt&quot; on a Unicode string (which <i>potentially</i> has characters with codepoints above 255), Perl tries to make sense of the situation by trying to downgrade (a copy of) the string back to an eight-bit byte string before calling &quot;crypt&quot; (on that copy). If that works, good. If not, &quot;crypt&quot; dies with &quot;Wide character in crypt&quot;.</p> <p>Portability issues: &quot;crypt&quot; in perlport.</p> </dd> 
<dt>dbmclose HASH</dt> 
<dd>[This function has been largely superseded by the &quot;untie&quot; function.] <p>Breaks the binding between a DBM file and a hash.</p> <p>Portability issues: &quot;dbmclose&quot; in perlport.</p> </dd> 
<dt>dbmopen HASH,DBNAME,MASK</dt> 
<dd>[This function has been largely superseded by the &quot;tie&quot; function.] <p>This binds a <b>dbm</b>(3), <b>ndbm</b>(3), <b>sdbm</b>(3), <b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), or Berkeley DB file to a hash. HASH is the name of the hash. (Unlike normal &quot;open&quot;, the first argument is <i>not</i> a filehandle, even though it looks like one). DBNAME is the name of the database (without the <i>.dir</i> or <i>.pag</i> extension if any). If the database does not exist, it is created with protection specified by MASK (as modified by the &quot;umask&quot;). To prevent creation of the database if it doesn't exist, you may specify a MASK of 0, and the function will return a false value if it can't find an existing database. If your system supports only the older DBM functions, you may make only one &quot;dbmopen&quot; call in your program. In older versions of Perl, if your system had neither DBM nor ndbm, calling &quot;dbmopen&quot; produced a fatal error; it now falls back to <b>sdbm</b>(3).</p> <p>If you don't have write access to the DBM file, you can only read hash variables, not set them. If you want to test whether you can write, either use file tests or try setting a dummy hash entry inside an &quot;eval&quot; to trap the error.</p> <p>Note that functions such as &quot;keys&quot; and &quot;values&quot; may return huge lists when used on large DBM files. You may prefer to use the &quot;each&quot; function to iterate over large DBM files. Example:</p>  <pre>    # print out history file offsets
    dbmopen(%HIST,'/usr/lib/news/history',0666);
    while (($key,$val) = each %HIST) {
        print $key, ' = ', unpack('L',$val), &quot;\n&quot;;
    }
    dbmclose(%HIST);
    </pre> <p>See also AnyDBM_File for a more general description of the pros and cons of the various dbm approaches, as well as DB_File for a particularly rich implementation.</p> <p>You can control which DBM library you use by loading that library before you call &quot;dbmopen&quot;:</p>  <pre>    use DB_File;
    dbmopen(%NS_Hist, &quot;$ENV{HOME}/.netscape/history.db&quot;)
        or die &quot;Can't open netscape history file: $!&quot;;
    </pre> <p>Portability issues: &quot;dbmopen&quot; in perlport.</p> </dd> 
<dt>defined EXPR</dt> 
 
<dt>defined</dt> 
<dd>Returns a Boolean value telling whether EXPR has a value other than the undefined value &quot;undef&quot;. If EXPR is not present, $_ is checked. <p>Many operations return &quot;undef&quot; to indicate failure, end of file, system error, uninitialized variable, and other exceptional conditions. This function allows you to distinguish &quot;undef&quot; from other values. (A simple Boolean test will not distinguish among &quot;undef&quot;, zero, the empty string, and &quot;0&quot;, which are all equally false.) Note that since &quot;undef&quot; is a valid scalar, its presence doesn't <i>necessarily</i> indicate an exceptional condition: &quot;pop&quot; returns &quot;undef&quot; when its argument is an empty array, <i>or</i> when the element to return happens to be &quot;undef&quot;.</p> <p>You may also use defined(&amp;func) to check whether subroutine &quot;func&quot; has ever been defined. The return value is unaffected by any forward declarations of &quot;func&quot;. A subroutine that is not defined may still be callable: its package may have an &quot;AUTOLOAD&quot; method that makes it spring into existence the first time that it is called; see perlsub.</p> <p>Use of &quot;defined&quot; on aggregates (hashes and arrays) is no longer supported. It used to report whether memory for that aggregate had ever been allocated. You should instead use a simple test for size:</p>  <pre>    if (@an_array) { print &quot;has array elements\n&quot; }
    if (%a_hash)   { print &quot;has hash members\n&quot;   }
    </pre> <p>When used on a hash element, it tells you whether the value is defined, not whether the key exists in the hash. Use &quot;exists&quot; for the latter purpose.</p> <p>Examples:</p>  <pre>    print if defined $switch{D};
    print &quot;$val\n&quot; while defined($val = pop(@ary));
    die &quot;Can't readlink $sym: $!&quot;
        unless defined($value = readlink $sym);
    sub foo { defined &amp;$bar ? $bar-&gt;(@_) : die &quot;No bar&quot;; }
    $debugging = 0 unless defined $debugging;
    </pre> <p>Note: Many folks tend to overuse &quot;defined&quot; and are then surprised to discover that the number 0 and &quot;&quot; (the zero-length string) are, in fact, defined values. For example, if you say</p>  <pre>    &quot;ab&quot; =~ /a(.*)b/;
    </pre> <p>The pattern match succeeds and $1 is defined, although it matched &quot;nothing&quot;. It didn't really fail to match anything. Rather, it matched something that happened to be zero characters long. This is all very above-board and honest. When a function returns an undefined value, it's an admission that it couldn't give you an honest answer. So you should use &quot;defined&quot; only when questioning the integrity of what you're trying to do. At other times, a simple comparison to 0 or &quot;&quot; is what you want.</p> <p>See also &quot;undef&quot;, &quot;exists&quot;, &quot;ref&quot;.</p> </dd> 
<dt>delete EXPR</dt> 
<dd>Given an expression that specifies an element or slice of a hash, &quot;delete&quot; deletes the specified elements from that hash so that &quot;exists&quot; on that element no longer returns true. Setting a hash element to the undefined value does not remove its key, but deleting it does; see &quot;exists&quot;. <p>In list context, usually returns the value or values deleted, or the last such element in scalar context. The return list's length corresponds to that of the argument list: deleting non-existent elements returns the undefined value in their corresponding positions. Since Perl 5.28, a key/value hash slice can be passed to &quot;delete&quot;, and the return value is a list of key/value pairs (two elements for each item deleted from the hash).</p> <p>&quot;delete&quot; may also be used on arrays and array slices, but its behavior is less straightforward. Although &quot;exists&quot; will return false for deleted entries, deleting array elements never changes indices of existing values; use &quot;shift&quot; or &quot;splice&quot; for that. However, if any deleted elements fall at the end of an array, the array's size shrinks to the position of the highest element that still tests true for &quot;exists&quot;, or to 0 if none do. In other words, an array won't have trailing nonexistent elements after a delete.</p> <p><b>WARNING:</b> Calling &quot;delete&quot; on array values is strongly discouraged. The notion of deleting or checking the existence of Perl array elements is not conceptually coherent, and can lead to surprising behavior.</p> <p>Deleting from %ENV modifies the environment. Deleting from a hash tied to a DBM file deletes the entry from the DBM file. Deleting from a &quot;tied&quot; hash or array may not necessarily return anything; it depends on the implementation of the &quot;tied&quot; package's DELETE method, which may do whatever it pleases.</p> <p>The &quot;delete local EXPR&quot; construct localizes the deletion to the current block at run time. Until the block exits, elements locally deleted temporarily no longer exist. See &quot;Localized deletion of elements of composite types&quot; in perlsub.</p>  <pre>    my %hash = (foo =&gt; 11, bar =&gt; 22, baz =&gt; 33);
    my $scalar = delete $hash{foo};         # $scalar is 11
    $scalar = delete @hash{qw(foo bar)}; # $scalar is 22
    my @array  = delete @hash{qw(foo baz)}; # @array  is (undef,33)
    </pre> <p>The following (inefficiently) deletes all the values of %HASH and @ARRAY:</p>  <pre>    foreach my $key (keys %HASH) {
        delete $HASH{$key};
    }
    foreach my $index (0 .. $#ARRAY) {
        delete $ARRAY[$index];
    }
    </pre> <p>And so do these:</p>  <pre>    delete @HASH{keys %HASH};
    delete @ARRAY[0 .. $#ARRAY];
    </pre> <p>But both are slower than assigning the empty list or undefining %HASH or @ARRAY, which is the customary way to empty out an aggregate:</p>  <pre>    %HASH = ();     # completely empty %HASH
    undef %HASH;    # forget %HASH ever existed
    @ARRAY = ();    # completely empty @ARRAY
    undef @ARRAY;   # forget @ARRAY ever existed
    </pre> <p>The EXPR can be arbitrarily complicated provided its final operation is an element or slice of an aggregate:</p>  <pre>    delete $ref-&gt;[$x][$y]{$key};
    delete $ref-&gt;[$x][$y]-&gt;@{$key1, $key2, @morekeys};
    delete $ref-&gt;[$x][$y][$index];
    delete $ref-&gt;[$x][$y]-&gt;@[$index1, $index2, @moreindices];
    </pre> </dd> 
<dt>die LIST</dt> 
<dd>&quot;die&quot; raises an exception. Inside an &quot;eval&quot; the exception is stuffed into $@ and the &quot;eval&quot; is terminated with the undefined value. If the exception is outside of all enclosing &quot;eval&quot;s, then the uncaught exception is printed to &quot;STDERR&quot; and perl exits with an exit code indicating failure. If you need to exit the process with a specific exit code, see &quot;exit&quot;. <p>Equivalent examples:</p>  <pre>    die &quot;Can't cd to spool: $!\n&quot; unless chdir '/usr/spool/news';
    chdir '/usr/spool/news' or die &quot;Can't cd to spool: $!\n&quot;
    </pre> <p>Most of the time, &quot;die&quot; is called with a string to use as the exception. You may either give a single non-reference operand to serve as the exception, or a list of two or more items, which will be stringified and concatenated to make the exception.</p> <p>If the string exception does not end in a newline, the current script line number and input line number (if any) and a newline are appended to it. Note that the &quot;input line number&quot; (also known as &quot;chunk&quot;) is subject to whatever notion of &quot;line&quot; happens to be currently in effect, and is also available as the special variable $.. See &quot;$/&quot; in perlvar and &quot;$.&quot; in perlvar.</p> <p>Hint: sometimes appending &quot;, stopped&quot; to your message will cause it to make better sense when the string &quot;at foo line 123&quot; is appended. Suppose you are running script &quot;canasta&quot;.</p>  <pre>    die &quot;/etc/games is no good&quot;;
    die &quot;/etc/games is no good, stopped&quot;;
    </pre> <p>produce, respectively</p>  <pre>    /etc/games is no good at canasta line 123.
    /etc/games is no good, stopped at canasta line 123.
    </pre> <p>If LIST was empty or made an empty string, and $@ already contains an exception value (typically from a previous &quot;eval&quot;), then that value is reused after appending &quot;\t...propagated&quot;. This is useful for propagating exceptions:</p>  <pre>    eval { ... };
    die unless $@ =~ /Expected exception/;
    </pre> <p>If LIST was empty or made an empty string, and $@ contains an object reference that has a &quot;PROPAGATE&quot; method, that method will be called with additional file and line number parameters. The return value replaces the value in $@; i.e., as if &quot;$@ = eval { $@-&gt;PROPAGATE(__FILE__, __LINE__) };&quot; were called.</p> <p>If LIST was empty or made an empty string, and $@ is also empty, then the string &quot;Died&quot; is used.</p> <p>You can also call &quot;die&quot; with a reference argument, and if this is trapped within an &quot;eval&quot;, $@ contains that reference. This permits more elaborate exception handling using objects that maintain arbitrary state about the exception. Such a scheme is sometimes preferable to matching particular string values of $@ with regular expressions.</p> <p>Because Perl stringifies uncaught exception messages before display, you'll probably want to overload stringification operations on exception objects. See overload for details about that. The stringified message should be non-empty, and should end in a newline, in order to fit in with the treatment of string exceptions. Also, because an exception object reference cannot be stringified without destroying it, Perl doesn't attempt to append location or other information to a reference exception. If you want location information with a complex exception object, you'll have to arrange to put the location information into the object yourself.</p> <p>Because $@ is a global variable, be careful that analyzing an exception caught by &quot;eval&quot; doesn't replace the reference in the global variable. It's easiest to make a local copy of the reference before any manipulations. Here's an example:</p>  <pre>    use Scalar::Util &quot;blessed&quot;;
    eval { ... ; die Some::Module::Exception-&gt;new( FOO =&gt; &quot;bar&quot; ) };
    if (my $ev_err = $@) {
        if (blessed($ev_err)
            &amp;&amp; $ev_err-&gt;isa(&quot;Some::Module::Exception&quot;)) {
            # handle Some::Module::Exception
        }
        else {
            # handle all other possible exceptions
        }
    }
    </pre> <p>If an uncaught exception results in interpreter exit, the exit code is determined from the values of $! and $? with this pseudocode:</p>  <pre>    exit $! if $!;              # errno
    exit $? &gt;&gt; 8 if $? &gt;&gt; 8;    # child exit status
    exit 255;                   # last resort
    </pre> <p>As with &quot;exit&quot;, $? is set prior to unwinding the call stack; any &quot;DESTROY&quot; or &quot;END&quot; handlers can then alter this value, and thus Perl's exit code.</p> <p>The intent is to squeeze as much possible information about the likely cause into the limited space of the system exit code. However, as $! is the value of C's &quot;errno&quot;, which can be set by any system call, this means that the value of the exit code used by &quot;die&quot; can be non-predictable, so should not be relied upon, other than to be non-zero.</p> <p>You can arrange for a callback to be run just before the &quot;die&quot; does its deed, by setting the $SIG{__DIE__} hook. The associated handler is called with the exception as an argument, and can change the exception, if it sees fit, by calling &quot;die&quot; again. See &quot;%SIG&quot; in perlvar for details on setting %SIG entries, and &quot;eval&quot; for some examples. Although this feature was to be run only right before your program was to exit, this is not currently so: the $SIG{__DIE__} hook is currently called even inside &quot;eval&quot;ed blocks/strings! If one wants the hook to do nothing in such situations, put</p>  <pre>    die @_ if $^S;
    </pre> <p>as the first line of the handler (see &quot;$^S&quot; in perlvar). Because this promotes strange action at a distance, this counterintuitive behavior may be fixed in a future release.</p> <p>See also &quot;exit&quot;, &quot;warn&quot;, and the Carp module.</p> </dd> 
<dt>do BLOCK</dt> 
<dd>Not really a function. Returns the value of the last command in the sequence of commands indicated by BLOCK. When modified by the &quot;while&quot; or &quot;until&quot; loop modifier, executes the BLOCK once before testing the loop condition. (On other statements the loop modifiers test the conditional first.) <p>&quot;do BLOCK&quot; does <i>not</i> count as a loop, so the loop control statements &quot;next&quot;, &quot;last&quot;, or &quot;redo&quot; cannot be used to leave or restart the block. See perlsyn for alternative strategies.</p> </dd> 
<dt>do EXPR</dt> 
<dd>Uses the value of EXPR as a filename and executes the contents of the file as a Perl script:  <pre>    # load the exact specified file (./ and ../ special-cased)
    do '/foo/stat.pl';
    do './stat.pl';
    do '../foo/stat.pl';
    # search for the named file within @INC
    do 'stat.pl';
    do 'foo/stat.pl';
    </pre> <p>&quot;do './stat.pl'&quot; is largely like</p>  <pre>    eval `cat stat.pl`;
    </pre> <p>except that it's more concise, runs no external processes, and keeps track of the current filename for error messages. It also differs in that code evaluated with &quot;do FILE&quot; cannot see lexicals in the enclosing scope; &quot;eval STRING&quot; does. It's the same, however, in that it does reparse the file every time you call it, so you probably don't want to do this inside a loop.</p> <p>Using &quot;do&quot; with a relative path (except for <i>./</i> and <i>../</i>), like</p>  <pre>    do 'foo/stat.pl';
    </pre> <p>will search the @INC directories, and update %INC if the file is found. See &quot;@INC&quot; in perlvar and &quot;%INC&quot; in perlvar for these variables. In particular, note that whilst historically @INC contained '.' (the current directory) making these two cases equivalent, that is no longer necessarily the case, as '.' is not included in @INC by default in perl versions 5.26.0 onwards. Instead, perl will now warn:</p>  <pre>    do &quot;stat.pl&quot; failed, '.' is no longer in @INC;
    did you mean do &quot;./stat.pl&quot;?
    </pre> <p>If &quot;do&quot; can read the file but cannot compile it, it returns &quot;undef&quot; and sets an error message in $@. If &quot;do&quot; cannot read the file, it returns undef and sets $! to the error. Always check $@ first, as compilation could fail in a way that also sets $!. If the file is successfully compiled, &quot;do&quot; returns the value of the last expression evaluated.</p> <p>Inclusion of library modules is better done with the &quot;use&quot; and &quot;require&quot; operators, which also do automatic error checking and raise an exception if there's a problem.</p> <p>You might like to use &quot;do&quot; to read in a program configuration file. Manual error checking can be done this way:</p>  <pre>    # Read in config files: system first, then user.
    # Beware of using relative pathnames here.
    for $file (&quot;/share/prog/defaults.rc&quot;,
               &quot;$ENV{HOME}/.someprogrc&quot;)
    {
        unless ($return = do $file) {
            warn &quot;couldn't parse $file: $@&quot; if $@;
            warn &quot;couldn't do $file: $!&quot;    unless defined $return;
            warn &quot;couldn't run $file&quot;       unless $return;
        }
    }
    </pre> </dd> 
<dt>dump LABEL</dt> 
 
<dt>dump EXPR</dt> 
 
<dt>dump</dt> 
<dd>This function causes an immediate core dump. See also the <b>-u</b> command-line switch in perlrun, which does the same thing. Primarily this is so that you can use the <b>undump</b> program (not supplied) to turn your core dump into an executable binary after having initialized all your variables at the beginning of the program. When the new binary is executed it will begin by executing a &quot;goto LABEL&quot; (with all the restrictions that &quot;goto&quot; suffers). Think of it as a goto with an intervening core dump and reincarnation. If &quot;LABEL&quot; is omitted, restarts the program from the top. The &quot;dump EXPR&quot; form, available starting in Perl 5.18.0, allows a name to be computed at run time, being otherwise identical to &quot;dump LABEL&quot;. <p><b>WARNING</b>: Any files opened at the time of the dump will <i>not</i> be open any more when the program is reincarnated, with possible resulting confusion by Perl.</p> <p>This function is now largely obsolete, mostly because it's very hard to convert a core file into an executable. As of Perl 5.30, it must be invoked as CORE::dump().</p> <p>Unlike most named operators, this has the same precedence as assignment. It is also exempt from the looks-like-a-function rule, so &quot;dump (&quot;foo&quot;).&quot;bar&quot;&quot; will cause &quot;bar&quot; to be part of the argument to &quot;dump&quot;.</p> <p>Portability issues: &quot;dump&quot; in perlport.</p> </dd> 
<dt>each HASH</dt> 
 
<dt>each ARRAY</dt> 
<dd>When called on a hash in list context, returns a 2-element list consisting of the key and value for the next element of a hash. When called in scalar context, returns only the key (not the value). <p>When called on an array in list context, in Perl 5.12 and later, it returns a 2-element list consisting of the index and value for the next element of the array so that you can iterate over it; older Perls consider this a syntax error. When called in scalar context, returns only the index in the array.</p> <p>Hash entries are returned in an apparently random order. The actual random order is specific to a given hash; the exact same series of operations on two hashes may result in a different order for each hash. Any insertion into the hash may change the order, as will any deletion, with the exception that the most recent key returned by &quot;each&quot; or &quot;keys&quot; may be deleted without changing the order. So long as a given hash is unmodified you may rely on &quot;keys&quot;, &quot;values&quot; and &quot;each&quot; to repeatedly return the same order as each other. See &quot;Algorithmic Complexity Attacks&quot; in perlsec for details on why hash order is randomized. Aside from the guarantees provided here, the exact details of Perl's hash algorithm and the hash traversal order are subject to change in any release of Perl.</p> <p>Array entries are returned lowest index first.</p>  <pre> my @colors = (qw(red, green, blue));
 while (my ($index, $value) = each @colors) {
     print &quot;[$index] = $value\n&quot;;
 }
 [0] = red
 [1] = green
 [2] = blue
    </pre> <p>After &quot;each&quot; has returned all entries from the hash or array, the next call to &quot;each&quot; returns the empty list in list context and &quot;undef&quot; in scalar context; the next call following <i>that</i> one restarts iteration. Each hash or array has its own internal iterator, accessed by &quot;each&quot;, &quot;keys&quot;, and &quot;values&quot;. The iterator is implicitly reset when &quot;each&quot; has reached the end as just described; it can be explicitly reset by calling &quot;keys&quot; or &quot;values&quot; on the hash or array, or by referencing the hash (but not array) in list context. If you add or delete a hash's elements while iterating over it, the effect on the iterator is unspecified; for example, entries may be skipped or duplicated--so don't do that. Exception: It is always safe to delete the item most recently returned by &quot;each&quot;, so the following code works properly:</p>  <pre>    while (my ($key, $value) = each %hash) {
        print $key, &quot;\n&quot;;
        delete $hash{$key};   # This is safe
    }
    </pre> <p>Tied hashes may have a different ordering behaviour to perl's hash implementation.</p> <p>The iterator used by &quot;each&quot; is attached to the hash or array, and is shared between all iteration operations applied to the same hash or array. Thus all uses of &quot;each&quot; on a particular hash or array advance the same iterator location. All uses of &quot;each&quot; are also subject to having the iterator reset by any use of &quot;keys&quot; or &quot;values&quot; on the same hash or array, or by the hash (but not array) being referenced in list context. This makes &quot;each&quot;-based loops quite fragile: it is easy to arrive at such a loop with the iterator already part way through the object, or to accidentally clobber the iterator state during execution of the loop body. It's easy enough to explicitly reset the iterator before starting a loop, but there is no way to insulate the iterator state used by a loop from the iterator state used by anything else that might execute during the loop body.</p> <p>This extends to using &quot;each&quot; on the result of an anonymous hash or array constructor. A new underlying array or hash is created each time so each will always start iterating from scratch, eg:</p>  <pre>  # loops forever
  while (my ($key, $value) = each %{ +{ a =&gt; 1 } }) {
      print &quot;$key=$value\n&quot;;
  }
    </pre> <p>To avoid these problems resulting from the hash-embedded iterator, use a &quot;foreach&quot; loop rather than &quot;while&quot;-&quot;each&quot;. As of Perl 5.36, you can iterate over both keys and values directly with a multiple-value &quot;foreach&quot; loop.</p>  <pre>  # retrieves the keys one time for iteration
  # iteration is unaffected by any operations on %hash within
  foreach my $key (keys %hash) {
      my $value = $hash{$key};
      $hash{$key} = {keys =&gt; scalar keys %hash, outer =&gt; [%hash]};
      some_function_that_may_mess_with(\%hash, $key, $value);
      $hash{&quot;new$key&quot;} = delete $hash{$key};
  }
  # Perl 5.36+
  foreach my ($key, $value) (%{ +{ a =&gt; 1 } }) {
      print &quot;$key=$value\n&quot;;
  }
    </pre> <p>This prints out your environment like the <b><a href="/docs/linux/man/1-printenv/">printenv</a></b>(1) program, but in a different order:</p>  <pre>    while (my ($key,$value) = each %ENV) {
        print &quot;$key=$value\n&quot;;
    }
    </pre> <p>Starting with Perl 5.14, an experimental feature allowed &quot;each&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> <p>As of Perl 5.18 you can use a bare &quot;each&quot; in a &quot;while&quot; loop, which will set $_ on every iteration. If either an &quot;each&quot; expression or an explicit assignment of an &quot;each&quot; expression to a scalar is used as a &quot;while&quot;/&quot;for&quot; condition, then the condition actually tests for definedness of the expression's value, not for its regular truth value.</p>  <pre>    while (each %ENV) {
        print &quot;$_=$ENV{$_}\n&quot;;
    }
    </pre> <p>To avoid confusing would-be users of your code who are running earlier versions of Perl with mysterious syntax errors, put this sort of thing at the top of your file to signal that your code will work <i>only</i> on Perls of a recent vintage:</p>  <pre>    use v5.12;  # so keys/values/each work on arrays
    use v5.18;  # so each assigns to $_ in a lone while test
    </pre> <p>See also &quot;keys&quot;, &quot;values&quot;, and &quot;sort&quot;.</p> </dd> 
<dt>eof FILEHANDLE</dt> 
 
<dt>eof ()</dt> 
 
<dt>eof</dt> 
<dd>Returns 1 if the next read on FILEHANDLE will return end of file <i>or</i> if FILEHANDLE is not open. FILEHANDLE may be an expression whose value gives the real filehandle. (Note that this function actually reads a character and then &quot;ungetc&quot;s it, so isn't useful in an interactive context.) Do not read from a terminal file (or call eof(FILEHANDLE) on it) after end-of-file is reached. File types such as terminals may lose the end-of-file condition if you do. <p>An &quot;eof&quot; without an argument uses the last file read. Using eof() with empty parentheses is different. It refers to the pseudo file formed from the files listed on the command line and accessed via the &quot;&lt;&gt;&quot; operator. Since &quot;&lt;&gt;&quot; isn't explicitly opened, as a normal filehandle is, an eof() before &quot;&lt;&gt;&quot; has been used will cause @ARGV to be examined to determine if input is available. Similarly, an eof() after &quot;&lt;&gt;&quot; has returned end-of-file will assume you are processing another @ARGV list, and if you haven't set @ARGV, will read input from &quot;STDIN&quot;; see &quot;I/O Operators&quot; in perlop.</p> <p>In a &quot;while (&lt;&gt;)&quot; loop, &quot;eof&quot; or eof(ARGV) can be used to detect the end of each file, whereas eof() will detect the end of the very last file only. Examples:</p>  <pre>    # reset line numbering on each input file
    while (&lt;&gt;) {
        next if /^\s*#/;  # skip comments
        print &quot;$.\t$_&quot;;
    } continue {
        close ARGV if eof;  # Not eof()!
    }
    # insert dashes just before last line of last file
    while (&lt;&gt;) {
        if (eof()) {  # check for end of last file
            print &quot;--------------\n&quot;;
        }
        print;
        last if eof();     # needed if we're reading from a terminal
    }
    </pre> <p>Practical hint: you almost never need to use &quot;eof&quot; in Perl, because the input operators typically return &quot;undef&quot; when they run out of data or encounter an error.</p> </dd> 
<dt>eval EXPR</dt> 
 
<dt>eval BLOCK</dt> 
 
<dt>eval</dt> 
<dd>&quot;eval&quot; in all its forms is used to execute a little Perl program, trapping any errors encountered so they don't crash the calling program. <p>Plain &quot;eval&quot; with no argument is just &quot;eval EXPR&quot;, where the expression is understood to be contained in $_. Thus there are only two real &quot;eval&quot; forms; the one with an EXPR is often called &quot;string eval&quot;. In a string eval, the value of the expression (which is itself determined within scalar context) is first parsed, and if there were no errors, executed as a block within the lexical context of the current Perl program. This form is typically used to delay parsing and subsequent execution of the text of EXPR until run time. Note that the value is parsed every time the &quot;eval&quot; executes.</p> <p>The other form is called &quot;block eval&quot;. It is less general than string eval, but the code within the BLOCK is parsed only once (at the same time the code surrounding the &quot;eval&quot; itself was parsed) and executed within the context of the current Perl program. This form is typically used to trap exceptions more efficiently than the first, while also providing the benefit of checking the code within BLOCK at compile time. BLOCK is parsed and compiled just once. Since errors are trapped, it often is used to check if a given feature is available.</p> <p>In both forms, the value returned is the value of the last expression evaluated inside the mini-program; a return statement may also be used, just as with subroutines. The expression providing the return value is evaluated in void, scalar, or list context, depending on the context of the &quot;eval&quot; itself. See &quot;wantarray&quot; for more on how the evaluation context can be determined.</p> <p>If there is a syntax error or runtime error, or a &quot;die&quot; statement is executed, &quot;eval&quot; returns &quot;undef&quot; in scalar context, or an empty list in list context, and $@ is set to the error message. (Prior to 5.16, a bug caused &quot;undef&quot; to be returned in list context for syntax errors, but not for runtime errors.) If there was no error, $@ is set to the empty string. A control flow operator like &quot;last&quot; or &quot;goto&quot; can bypass the setting of $@. Beware that using &quot;eval&quot; neither silences Perl from printing warnings to STDERR, nor does it stuff the text of warning messages into $@. To do either of those, you have to use the $SIG{__WARN__} facility, or turn off warnings inside the BLOCK or EXPR using &quot;no warnings 'all'&quot;. See &quot;warn&quot;, perlvar, and warnings.</p> <p>Note that, because &quot;eval&quot; traps otherwise-fatal errors, it is useful for determining whether a particular feature (such as &quot;socket&quot; or &quot;symlink&quot;) is implemented. It is also Perl's exception-trapping mechanism, where the &quot;die&quot; operator is used to raise exceptions.</p> <p>Before Perl 5.14, the assignment to $@ occurred before restoration of localized variables, which means that for your code to run on older versions, a temporary is required if you want to mask some, but not all errors:</p>  <pre> # alter $@ on nefarious repugnancy only
 {
    my $e;
    {
      local $@; # protect existing $@
      eval { test_repugnancy() };
      # $@ =~ /nefarious/ and die $@; # Perl 5.14 and higher only
      $@ =~ /nefarious/ and $e = $@;
    }
    die $e if defined $e
 }
    </pre> <p>There are some different considerations for each form:</p> </dd>
</dl> <dl> 
<dt>String eval</dt> 
<dd>Since the return value of EXPR is executed as a block within the lexical context of the current Perl program, any outer lexical variables are visible to it, and any package variable settings or subroutine and format definitions remain afterwards. <p>Note that when &quot;BEGIN {}&quot; blocks are embedded inside of an eval block the contents of the block will be executed immediately and before the rest of the eval code is executed. You can disable this entirely by</p>  <pre>   local ${^MAX_NESTED_EVAL_BEGIN_BLOCKS} = 0;
   eval $string;
    </pre> <p>which will cause any embedded &quot;BEGIN&quot; blocks in $string to throw an exception.</p> </dd>
</dl> <dl> 
<dt>Under the &quot;unicode_eval&quot; feature</dt> 
<dd>If this feature is enabled (which is the default under a &quot;use 5.16&quot; or higher declaration), Perl assumes that EXPR is a character string. Any &quot;use utf8&quot; or &quot;no utf8&quot; declarations within the string thus have no effect. Source filters are forbidden as well. (&quot;unicode_strings&quot;, however, can appear within the string.) <p>See also the &quot;evalbytes&quot; operator, which works properly with source filters.</p> </dd> 
<dt>Outside the &quot;unicode_eval&quot; feature</dt> 
<dd>In this case, the behavior is problematic and is not so easily described. Here are two bugs that cannot easily be fixed without breaking existing programs:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Perl's internal storage of EXPR affects the behavior of the executed code. For example:  <pre>    my $v = eval &quot;use utf8; '$expr'&quot;;
    </pre> <p>If $expr is &quot;\xc4\x80&quot; (U+0100 in UTF-8), then the value stored in $v will depend on whether Perl stores $expr &quot;upgraded&quot; (cf. utf8) or not:</p> </dd>
</dl> <ul> <li>If upgraded, $v will be &quot;\xc4\x80&quot; (i.e., the &quot;use utf8&quot; has no effect.)</li> <li>If non-upgraded, $v will be &quot;\x{100}&quot;.</li>
</ul> <p>This is undesirable since being upgraded or not should not affect a string's behavior.</p> <dl> 
<dt>•</dt> 
<dd>Source filters activated within &quot;eval&quot; leak out into whichever file scope is currently being compiled. To give an example with the CPAN module Semi::Semicolons:  <pre> BEGIN { eval &quot;use Semi::Semicolons; # not filtered&quot; }
 # filtered here!
    </pre> <p>&quot;evalbytes&quot; fixes that to work the way one would expect:</p>  <pre> use feature &quot;evalbytes&quot;;
 BEGIN { evalbytes &quot;use Semi::Semicolons; # filtered&quot; }
 # not filtered
    </pre> </dd>
</dl>  <p>Problems can arise if the string expands a scalar containing a floating point number. That scalar can expand to letters, such as &quot;NaN&quot; or &quot;Infinity&quot;; or, within the scope of a &quot;use locale&quot;, the decimal point character may be something other than a dot (such as a comma). None of these are likely to parse as you are likely expecting.</p>
<p>You should be especially careful to remember what's being looked at when:</p>

<pre>    eval $x;        # CASE 1
    eval &quot;$x&quot;;      # CASE 2
    eval '$x';      # CASE 3
    eval { $x };    # CASE 4
    eval &quot;\$$x++&quot;;  # CASE 5
    $$x++;          # CASE 6
</pre>
<p>Cases 1 and 2 above behave identically: they run the code contained in the variable $x. (Although case 2 has misleading double quotes making the reader wonder what else might be happening (nothing is).) Cases 3 and 4 likewise behave in the same way: they run the code '$x', which does nothing but return the value of $x. (Case 4 is preferred for purely visual reasons, but it also has the advantage of compiling at compile-time instead of at run-time.) Case 5 is a place where normally you <i>would</i> like to use double quotes, except that in this particular situation, you can just use symbolic references instead, as in case 6.</p>
<p>An &quot;eval ''&quot; executed within a subroutine defined in the &quot;DB&quot; package doesn't see the usual surrounding lexical scope, but rather the scope of the first non-DB piece of code that called it. You don't normally need to worry about this unless you are writing a Perl debugger.</p>
<p>The final semicolon, if any, may be omitted from the value of EXPR.</p> <dl> 
<dt>Block eval</dt> 
<dd>If the code to be executed doesn't vary, you may use the eval-BLOCK form to trap run-time errors without incurring the penalty of recompiling each time. The error, if any, is still returned in $@. Examples:  <pre>    # make divide-by-zero nonfatal
    eval { $answer = $x / $y; }; warn $@ if $@;
    # same thing, but less efficient
    eval '$answer = $x / $y'; warn $@ if $@;
    # a compile-time error
    eval { $answer = }; # WRONG
    # a run-time error
    eval '$answer =';   # sets $@
    </pre> <p>If you want to trap errors when loading an XS module, some problems with the binary interface (such as Perl version skew) may be fatal even with &quot;eval&quot; unless $ENV{PERL_DL_NONLAZY} is set. See perlrun.</p> <p>Using the &quot;eval {}&quot; form as an exception trap in libraries does have some issues. Due to the current arguably broken state of &quot;__DIE__&quot; hooks, you may wish not to trigger any &quot;__DIE__&quot; hooks that user code may have installed. You can use the &quot;local $SIG{__DIE__}&quot; construct for this purpose, as this example shows:</p>  <pre>    # a private exception trap for divide-by-zero
    eval { local $SIG{'__DIE__'}; $answer = $x / $y; };
    warn $@ if $@;
    </pre> <p>This is especially significant, given that &quot;__DIE__&quot; hooks can call &quot;die&quot; again, which has the effect of changing their error messages:</p>  <pre>    # __DIE__ hooks may modify error messages
    {
       local $SIG{'__DIE__'} =
              sub { (my $x = $_[0]) =~ s/foo/bar/g; die $x };
       eval { die &quot;foo lives here&quot; };
       print $@ if $@;                # prints &quot;bar lives here&quot;
    }
    </pre> <p>Because this promotes action at a distance, this counterintuitive behavior may be fixed in a future release.</p> <p>&quot;eval BLOCK&quot; does <i>not</i> count as a loop, so the loop control statements &quot;next&quot;, &quot;last&quot;, or &quot;redo&quot; cannot be used to leave or restart the block.</p> <p>The final semicolon, if any, may be omitted from within the BLOCK.</p> </dd>
</dl> 
<dl> 
<dt>evalbytes EXPR</dt> 
 
<dt>evalbytes</dt> 
<dd>This function is similar to a string eval, except it always parses its argument (or $_ if EXPR is omitted) as a byte string. If the string contains any code points above 255, then it cannot be a byte string, and the &quot;evalbytes&quot; will fail with the error stored in $@. <p>&quot;use utf8&quot; and &quot;no utf8&quot; within the string have their usual effect.</p> <p>Source filters activated within the evaluated code apply to the code itself.</p> <p>&quot;evalbytes&quot; is available starting in Perl v5.16. To access it, you must say &quot;CORE::evalbytes&quot;, but you can omit the &quot;CORE::&quot; if the &quot;evalbytes&quot; feature is enabled. This is enabled automatically with a &quot;use v5.16&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>exec LIST</dt> 
 
<dt>exec PROGRAM LIST</dt> 
<dd>The &quot;exec&quot; function executes a system command <i>and never</i> <i>returns</i>; use &quot;system&quot; instead of &quot;exec&quot; if you want it to return. It fails and returns false only if the command does not exist <i>and</i> it is executed directly instead of via your system's command shell (see below). <p>Since it's a common mistake to use &quot;exec&quot; instead of &quot;system&quot;, Perl warns you if &quot;exec&quot; is called in void context and if there is a following statement that isn't &quot;die&quot;, &quot;warn&quot;, or &quot;exit&quot; (if warnings are enabled--but you always do that, right?). If you <i>really</i> want to follow an &quot;exec&quot; with some other statement, you can use one of these styles to avoid the warning:</p>  <pre>    exec ('foo')   or print STDERR &quot;couldn't exec foo: $!&quot;;
    { exec ('foo') }; print STDERR &quot;couldn't exec foo: $!&quot;;
    </pre> <p>If there is more than one argument in LIST, this calls <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3) with the arguments in LIST. If there is only one element in LIST, the argument is checked for shell metacharacters, and if there are any, the entire argument is passed to the system's command shell for parsing (this is &quot;/bin/sh -c&quot; on Unix platforms, but varies on other platforms). If there are no shell metacharacters in the argument, it is split into words and passed directly to &quot;execvp&quot;, which is more efficient. Examples:</p>  <pre>    exec '/bin/echo', 'Your arguments are: ', @ARGV;
    exec &quot;sort $outfile | uniq&quot;;
    </pre> <p>If you don't really want to execute the first argument, but want to lie to the program you are executing about its own name, you can specify the program you actually want to run as an &quot;indirect object&quot; (without a comma) in front of the LIST, as in &quot;exec PROGRAM LIST&quot;. (This always forces interpretation of the LIST as a multivalued list, even if there is only a single scalar in the list.) Example:</p>  <pre>    my $shell = '/bin/csh';
    exec $shell '-sh';    # pretend it's a login shell
    </pre> <p>or, more directly,</p>  <pre>    exec {'/bin/csh'} '-sh';  # pretend it's a login shell
    </pre> <p>When the arguments get executed via the system shell, results are subject to its quirks and capabilities. See &quot;`STRING`&quot; in perlop for details.</p> <p>Using an indirect object with &quot;exec&quot; or &quot;system&quot; is also more secure. This usage (which also works fine with &quot;system&quot;) forces interpretation of the arguments as a multivalued list, even if the list had just one argument. That way you're safe from the shell expanding wildcards or splitting up words with whitespace in them.</p>  <pre>    my @args = ( &quot;echo surprise&quot; );
    exec @args;               # subject to shell escapes
                                # if @args == 1
    exec { $args[0] } @args;  # safe even with one-arg list
    </pre> <p>The first version, the one without the indirect object, ran the <i>echo</i> program, passing it &quot;surprise&quot; as an argument. The second version didn't; it tried to run a program named <i>&quot;echo surprise&quot;</i>, didn't find it, and set $? to a non-zero value indicating failure.</p> <p>On Windows, only the &quot;exec PROGRAM LIST&quot; indirect object syntax will reliably avoid using the shell; &quot;exec LIST&quot;, even with more than one element, will fall back to the shell if the first spawn fails.</p> <p>Perl attempts to flush all files opened for output before the exec, but this may not be supported on some platforms (see perlport). To be safe, you may need to set $| ($AUTOFLUSH in English) or call the &quot;autoflush&quot; method of &quot;IO::Handle&quot; on any open handles to avoid lost output.</p> <p>Note that &quot;exec&quot; will not call your &quot;END&quot; blocks, nor will it invoke &quot;DESTROY&quot; methods on your objects.</p> <p>Portability issues: &quot;exec&quot; in perlport.</p> </dd> 
<dt>exists EXPR</dt> 
<dd>Given an expression that specifies an element of a hash, returns true if the specified element in the hash has ever been initialized, even if the corresponding value is undefined.  <pre>    print &quot;Exists\n&quot;    if exists $hash{$key};
    print &quot;Defined\n&quot;   if defined $hash{$key};
    print &quot;True\n&quot;      if $hash{$key};
    </pre> <p>exists may also be called on array elements, but its behavior is much less obvious and is strongly tied to the use of &quot;delete&quot; on arrays.</p> <p><b>WARNING:</b> Calling &quot;exists&quot; on array values is strongly discouraged. The notion of deleting or checking the existence of Perl array elements is not conceptually coherent, and can lead to surprising behavior.</p>  <pre>    print &quot;Exists\n&quot;    if exists $array[$index];
    print &quot;Defined\n&quot;   if defined $array[$index];
    print &quot;True\n&quot;      if $array[$index];
    </pre> <p>A hash or array element can be true only if it's defined and defined only if it exists, but the reverse doesn't necessarily hold true.</p> <p>Given an expression that specifies the name of a subroutine, returns true if the specified subroutine has ever been declared, even if it is undefined. Mentioning a subroutine name for exists or defined does not count as declaring it. Note that a subroutine that does not exist may still be callable: its package may have an &quot;AUTOLOAD&quot; method that makes it spring into existence the first time that it is called; see perlsub.</p>  <pre>    print &quot;Exists\n&quot;  if exists &amp;subroutine;
    print &quot;Defined\n&quot; if defined &amp;subroutine;
    </pre> <p>Note that the EXPR can be arbitrarily complicated as long as the final operation is a hash or array key lookup or subroutine name:</p>  <pre>    if (exists $ref-&gt;{A}-&gt;{B}-&gt;{$key})  { }
    if (exists $hash{A}{B}{$key})       { }
    if (exists $ref-&gt;{A}-&gt;{B}-&gt;[$ix])   { }
    if (exists $hash{A}{B}[$ix])        { }
    if (exists &amp;{$ref-&gt;{A}{B}{$key}})   { }
    </pre> <p>Although the most deeply nested array or hash element will not spring into existence just because its existence was tested, any intervening ones will. Thus &quot;$ref-&gt;{&quot;A&quot;}&quot; and &quot;$ref-&gt;{&quot;A&quot;}-&gt;{&quot;B&quot;}&quot; will spring into existence due to the existence test for the $key element above. This happens anywhere the arrow operator is used, including even here:</p>  <pre>    undef $ref;
    if (exists $ref-&gt;{&quot;Some key&quot;})    { }
    print $ref;  # prints HASH(0x80d3d5c)
    </pre> <p>Use of a subroutine call, rather than a subroutine name, as an argument to &quot;exists&quot; is an error.</p>  <pre>    exists &amp;sub;    # OK
    exists &amp;sub();  # Error
    </pre> </dd> 
<dt>exit EXPR</dt> 
 
<dt>exit</dt> 
<dd>Evaluates EXPR and exits immediately with that value. Example:  <pre>    my $ans = &lt;STDIN&gt;;
    exit 0 if $ans =~ /^[Xx]/;
    </pre> <p>See also &quot;die&quot;. If EXPR is omitted, exits with 0 status. The only universally recognized values for EXPR are 0 for success and 1 for error; other values are subject to interpretation depending on the environment in which the Perl program is running. For example, exiting 69 (EX_UNAVAILABLE) from a <i>sendmail</i> incoming-mail filter will cause the mailer to return the item undelivered, but that's not true everywhere.</p> <p>Don't use &quot;exit&quot; to abort a subroutine if there's any chance that someone might want to trap whatever error happened. Use &quot;die&quot; instead, which can be trapped by an &quot;eval&quot;.</p> <p>The &quot;exit&quot; function does not always exit immediately. It calls any defined &quot;END&quot; routines first, but these &quot;END&quot; routines may not themselves abort the exit. Likewise any object destructors that need to be called are called before the real exit. &quot;END&quot; routines and destructors can change the exit status by modifying $?. If this is a problem, you can call POSIX::_exit($status) to avoid &quot;END&quot; and destructor processing. See perlmod for details.</p> <p>Portability issues: &quot;exit&quot; in perlport.</p> </dd> 
<dt>exp EXPR</dt> 
 
<dt>exp</dt> 
<dd>Returns <i>e</i> (the natural logarithm base) to the power of EXPR. If EXPR is omitted, gives exp($_).</dd> 
<dt>fc EXPR</dt> 
 
<dt>fc</dt> 
<dd>Returns the casefolded version of EXPR. This is the internal function implementing the &quot;\F&quot; escape in double-quoted strings. <p>Casefolding is the process of mapping strings to a form where case differences are erased; comparing two strings in their casefolded form is effectively a way of asking if two strings are equal, regardless of case.</p> <p>Roughly, if you ever found yourself writing this</p>  <pre>    lc($this) eq lc($that)    # Wrong!
        # or
    uc($this) eq uc($that)    # Also wrong!
        # or
    $this =~ /^\Q$that\E\z/i  # Right!
    </pre> <p>Now you can write</p>  <pre>    fc($this) eq fc($that)
    </pre> <p>And get the correct results.</p> <p>Perl only implements the full form of casefolding, but you can access the simple folds using &quot;<b>casefold()</b>&quot; in Unicode::UCD and &quot;<b>prop_invmap()</b>&quot; in Unicode::UCD. For further information on casefolding, refer to the Unicode Standard, specifically sections 3.13 &quot;Default Case Operations&quot;, 4.2 &quot;Case-Normative&quot;, and 5.18 &quot;Case Mappings&quot;, available at &lt;https://www.unicode.org/versions/latest/&gt;, as well as the Case Charts available at &lt;https://www.unicode.org/charts/case/&gt;.</p> <p>If EXPR is omitted, uses $_.</p> <p>This function behaves the same way under various pragmas, such as within &quot;use feature 'unicode_strings&quot;, as &quot;lc&quot; does, with the single exception of &quot;fc&quot; of <i>LATIN CAPITAL LETTER SHARP S</i> (U+1E9E) within the scope of &quot;use locale&quot;. The foldcase of this character would normally be &quot;ss&quot;, but as explained in the &quot;lc&quot; section, case changes that cross the 255/256 boundary are problematic under locales, and are hence prohibited. Therefore, this function under locale returns instead the string &quot;\x{17F}\x{17F}&quot;, which is the <i>LATIN SMALL LETTER</i> <i>LONG S</i>. Since that character itself folds to &quot;s&quot;, the string of two of them together should be equivalent to a single U+1E9E when foldcased.</p> <p>While the Unicode Standard defines two additional forms of casefolding, one for Turkic languages and one that never maps one character into multiple characters, these are not provided by the Perl core. However, the CPAN module &quot;Unicode::Casing&quot; may be used to provide an implementation.</p> <p>&quot;fc&quot; is available only if the &quot;fc&quot; feature is enabled or if it is prefixed with &quot;CORE::&quot;. The &quot;fc&quot; feature is enabled automatically with a &quot;use v5.16&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>fcntl FILEHANDLE,FUNCTION,SCALAR</dt> 
<dd>Implements the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) function. You'll probably have to say  <pre>    use Fcntl;
    </pre> <p>first to get the correct constant definitions. Argument processing and value returned work just like &quot;ioctl&quot; below. For example:</p>  <pre>    use Fcntl;
    my $flags = fcntl($filehandle, F_GETFL, 0)
        or die &quot;Can't fcntl F_GETFL: $!&quot;;
    </pre> <p>You don't have to check for &quot;defined&quot; on the return from &quot;fcntl&quot;. Like &quot;ioctl&quot;, it maps a 0 return from the system call into &quot;0 but true&quot; in Perl. This string is true in boolean context and 0 in numeric context. It is also exempt from the normal &quot;Argument &quot;...&quot; isn't numeric&quot; warnings on improper numeric conversions.</p> <p>Note that &quot;fcntl&quot; raises an exception if used on a machine that doesn't implement <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). See the Fcntl module or your <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) manpage to learn what functions are available on your system.</p> <p>Here's an example of setting a filehandle named $REMOTE to be non-blocking at the system level. You'll have to negotiate $| on your own, though.</p>  <pre>    use Fcntl qw(F_GETFL F_SETFL O_NONBLOCK);
    my $flags = fcntl($REMOTE, F_GETFL, 0)
        or die &quot;Can't get flags for the socket: $!\n&quot;;
    fcntl($REMOTE, F_SETFL, $flags | O_NONBLOCK)
        or die &quot;Can't set flags for the socket: $!\n&quot;;
    </pre> <p>Portability issues: &quot;fcntl&quot; in perlport.</p> </dd> 
<dt>__FILE__</dt> 
<dd>A special token that returns the name of the file in which it occurs. It can be altered by the mechanism described at &quot;Plain Old Comments (Not!)&quot; in perlsyn.</dd> 
<dt>field VARNAME</dt> 
<dd>Declares a new field variable within the current class. Methods and &quot;ADJUST&quot; blocks of the class will have access to this variable as if it was a lexical in scope at that point.</dd> 
<dt>fileno FILEHANDLE</dt> 
 
<dt>fileno DIRHANDLE</dt> 
<dd>Returns the file descriptor for a filehandle or directory handle, or undefined if the filehandle is not open. If there is no real file descriptor at the OS level, as can happen with filehandles connected to memory objects via &quot;open&quot; with a reference for the third argument, -1 is returned. <p>This is mainly useful for constructing bitmaps for &quot;select&quot; and low-level POSIX tty-handling operations. If FILEHANDLE is an expression, the value is taken as an indirect filehandle, generally its name.</p> <p>You can use this to find out whether two handles refer to the same underlying descriptor:</p>  <pre>    if (fileno($this) != -1 &amp;&amp; fileno($this) == fileno($that)) {
        print &quot;\$this and \$that are dups\n&quot;;
    } elsif (fileno($this) != -1 &amp;&amp; fileno($that) != -1) {
        print &quot;\$this and \$that have different &quot; .
            &quot;underlying file descriptors\n&quot;;
    } else {
        print &quot;At least one of \$this and \$that does &quot; .
            &quot;not have a real file descriptor\n&quot;;
    }
    </pre> <p>The behavior of &quot;fileno&quot; on a directory handle depends on the operating system. On a system with <b><a href="/docs/linux/man/3-dirfd/">dirfd</a></b>(3) or similar, &quot;fileno&quot; on a directory handle returns the underlying file descriptor associated with the handle; on systems with no such support, it returns the undefined value, and sets $! (errno).</p> </dd> 
<dt>flock FILEHANDLE,OPERATION</dt> 
<dd>Calls <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), or an emulation of it, on FILEHANDLE. Returns true for success, false on failure. Produces a fatal error if used on a machine that doesn't implement <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locking, or <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3). &quot;flock&quot; is Perl's portable file-locking interface, although it locks entire files only, not records. <p>Two potentially non-obvious but traditional &quot;flock&quot; semantics are that it waits indefinitely until the lock is granted, and that its locks are <b>merely advisory</b>. Such discretionary locks are more flexible, but offer fewer guarantees. This means that programs that do not also use &quot;flock&quot; may modify files locked with &quot;flock&quot;. See perlport, your port's specific documentation, and your system-specific local manpages for details. It's best to assume traditional behavior if you're writing portable programs. (But if you're not, you should as always feel perfectly free to write for your own system's idiosyncrasies (sometimes called &quot;features&quot;). Slavish adherence to portability concerns shouldn't get in the way of your getting your job done.)</p> <p>OPERATION is one of LOCK_SH, LOCK_EX, or LOCK_UN, possibly combined with LOCK_NB. These constants are traditionally valued 1, 2, 8 and 4, but you can use the symbolic names if you import them from the Fcntl module, either individually, or as a group using the &quot;:flock&quot; tag. LOCK_SH requests a shared lock, LOCK_EX requests an exclusive lock, and LOCK_UN releases a previously requested lock. If LOCK_NB is bitwise-or'ed with LOCK_SH or LOCK_EX, then &quot;flock&quot; returns immediately rather than blocking waiting for the lock; check the return status to see if you got it.</p> <p>To avoid the possibility of miscoordination, Perl now flushes FILEHANDLE before locking or unlocking it.</p> <p>Note that the emulation built with <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3) doesn't provide shared locks, and it requires that FILEHANDLE be open with write intent. These are the semantics that <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3) implements. Most if not all systems implement <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3) in terms of <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locking, though, so the differing semantics shouldn't bite too many people.</p> <p>Note that the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) emulation of <b><a href="/docs/linux/man/3-flock/">flock</a></b>(3) requires that FILEHANDLE be open with read intent to use LOCK_SH and requires that it be open with write intent to use LOCK_EX.</p> <p>Note also that some versions of &quot;flock&quot; cannot lock things over the network; you would need to use the more system-specific &quot;fcntl&quot; for that. If you like you can force Perl to ignore your system's <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) function, and so provide its own <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)-based emulation, by passing the switch &quot;-Ud_flock&quot; to the <i>Configure</i> program when you configure and build a new Perl.</p> <p>Here's a mailbox appender for BSD systems.</p>  <pre>    # import LOCK_* and SEEK_END constants
    use Fcntl qw(:flock SEEK_END);
    sub lock {
        my ($fh) = @_;
        flock($fh, LOCK_EX) or die &quot;Cannot lock mailbox - $!\n&quot;;
        # and, in case we're running on a very old UNIX
        # variant without the modern O_APPEND semantics...
        seek($fh, 0, SEEK_END) or die &quot;Cannot seek - $!\n&quot;;
    }
    sub unlock {
        my ($fh) = @_;
        flock($fh, LOCK_UN) or die &quot;Cannot unlock mailbox - $!\n&quot;;
    }
    open(my $mbox, &quot;&gt;&gt;&quot;, &quot;/usr/spool/mail/$ENV{'USER'}&quot;)
        or die &quot;Can't open mailbox: $!&quot;;
    lock($mbox);
    print $mbox $msg,&quot;\n\n&quot;;
    unlock($mbox);
    </pre> <p>On systems that support a real <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), locks are inherited across &quot;fork&quot; calls, whereas those that must resort to the more capricious <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) function lose their locks, making it seriously harder to write servers.</p> <p>See also DB_File for other &quot;flock&quot; examples.</p> <p>Portability issues: &quot;flock&quot; in perlport.</p> </dd> 
<dt>fork</dt> 
<dd>Does a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) system call to create a new process running the same program at the same point. It returns the child pid to the parent process, 0 to the child process, or &quot;undef&quot; if the fork is unsuccessful. File descriptors (and sometimes locks on those descriptors) are shared, while everything else is copied. On most systems supporting <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), great care has gone into making it extremely efficient (for example, using copy-on-write technology on data pages), making it the dominant paradigm for multitasking over the last few decades. <p>Perl attempts to flush all files opened for output before forking the child process, but this may not be supported on some platforms (see perlport). To be safe, you may need to set $| ($AUTOFLUSH in English) or call the &quot;autoflush&quot; method of &quot;IO::Handle&quot; on any open handles to avoid duplicate output.</p> <p>If you &quot;fork&quot; without ever waiting on your children, you will accumulate zombies. On some systems, you can avoid this by setting $SIG{CHLD} to &quot;IGNORE&quot;. See also perlipc for more examples of forking and reaping moribund children.</p> <p>Note that if your forked child inherits system file descriptors like STDIN and STDOUT that are actually connected by a pipe or socket, even if you exit, then the remote server (such as, say, a CGI script or a backgrounded job launched from a remote shell) won't think you're done. You should reopen those to <i>/dev/null</i> if it's any issue.</p> <p>On some platforms such as Windows, where the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) system call is not available, Perl can be built to emulate &quot;fork&quot; in the Perl interpreter. The emulation is designed, at the level of the Perl program, to be as compatible as possible with the &quot;Unix&quot; <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2). However it has limitations that have to be considered in code intended to be portable. See perlfork for more details.</p> <p>Portability issues: &quot;fork&quot; in perlport.</p> </dd> 
<dt>format</dt> 
<dd>Declare a picture format for use by the &quot;write&quot; function. For example:  <pre>    format Something =
        Test: @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt; @||||| @&gt;&gt;&gt;&gt;&gt;
              $str,     $%,    '$' . int($num)
    .
    $str = &quot;widget&quot;;
    $num = $cost/$quantity;
    $~ = 'Something';
    write;
    </pre> <p>See perlform for many details and examples.</p> </dd> 
<dt>formline PICTURE,LIST</dt> 
<dd>This is an internal function used by &quot;format&quot;s, though you may call it, too. It formats (see perlform) a list of values according to the contents of PICTURE, placing the output into the format output accumulator, $^A (or $ACCUMULATOR in English). Eventually, when a &quot;write&quot; is done, the contents of $^A are written to some filehandle. You could also read $^A and then set $^A back to &quot;&quot;. Note that a format typically does one &quot;formline&quot; per line of form, but the &quot;formline&quot; function itself doesn't care how many newlines are embedded in the PICTURE. This means that the &quot;~&quot; and &quot;~~&quot; tokens treat the entire PICTURE as a single line. You may therefore need to use multiple formlines to implement a single record format, just like the &quot;format&quot; compiler. <p>Be careful if you put double quotes around the picture, because an &quot;@&quot; character may be taken to mean the beginning of an array name. &quot;formline&quot; always returns true. See perlform for other examples.</p> <p>If you are trying to use this instead of &quot;write&quot; to capture the output, you may find it easier to open a filehandle to a scalar (&quot;open my $fh, &quot;&gt;&quot;, \$output&quot;) and write to that instead.</p> </dd> 
<dt>getc FILEHANDLE</dt> 
 
<dt>getc</dt> 
<dd>Returns the next character from the input file attached to FILEHANDLE, or the undefined value at end of file or if there was an error (in the latter case $! is set). If FILEHANDLE is omitted, reads from STDIN. This is not particularly efficient. However, it cannot be used by itself to fetch single characters without waiting for the user to hit enter. For that, try something more like:  <pre>    if ($BSD_STYLE) {
        system &quot;stty cbreak &lt;/dev/tty &gt;/dev/tty 2&gt;&amp;1&quot;;
    }
    else {
        system &quot;stty&quot;, '-icanon', 'eol', &quot;\001&quot;;
    }
    my $key = getc(STDIN);
    if ($BSD_STYLE) {
        system &quot;stty -cbreak &lt;/dev/tty &gt;/dev/tty 2&gt;&amp;1&quot;;
    }
    else {
        system 'stty', 'icanon', 'eol', '^@'; # ASCII NUL
    }
    print &quot;\n&quot;;
    </pre> <p>Determination of whether $BSD_STYLE should be set is left as an exercise to the reader.</p> <p>The &quot;POSIX::getattr&quot; function can do this more portably on systems purporting POSIX compliance. See also the &quot;Term::ReadKey&quot; module on CPAN.</p> </dd> 
<dt>getlogin</dt> 
<dd>This implements the C library function of the same name, which on most systems returns the current login from <i>/etc/utmp</i>, if any. If it returns the empty string, use &quot;getpwuid&quot;.  <pre>    my $login = getlogin || getpwuid($&lt;) || &quot;Kilroy&quot;;
    </pre> <p>Do not consider &quot;getlogin&quot; for authentication: it is not as secure as &quot;getpwuid&quot;.</p> <p>Portability issues: &quot;getlogin&quot; in perlport.</p> </dd> 
<dt>getpeername SOCKET</dt> 
<dd>Returns the packed sockaddr address of the other end of the SOCKET connection.  <pre>    use Socket;
    my $hersockaddr    = getpeername($sock);
    my ($port, $iaddr) = sockaddr_in($hersockaddr);
    my $herhostname    = gethostbyaddr($iaddr, AF_INET);
    my $herstraddr     = inet_ntoa($iaddr);
    </pre> </dd> 
<dt>getpgrp PID</dt> 
<dd>Returns the current process group for the specified PID. Use a PID of 0 to get the current process group for the current process. Will raise an exception if used on a machine that doesn't implement <b><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></b>(2). If PID is omitted, returns the process group of the current process. <p>Some very old machines may not support &quot;PID != 0&quot; and will throw an exception if &quot;PID != 0&quot;.</p> <p>Portability issues: &quot;getpgrp&quot; in perlport.</p> </dd> 
<dt>getppid</dt> 
<dd>Returns the process id of the parent process. <p>Note for Linux users: Between v5.8.1 and v5.16.0 Perl would work around non-POSIX thread semantics the minority of Linux systems (and Debian GNU/kFreeBSD systems) that used LinuxThreads, this emulation has since been removed. See the documentation for $$ for details.</p> <p>Portability issues: &quot;getppid&quot; in perlport.</p> </dd> 
<dt>getpriority WHICH,WHO</dt> 
<dd>Returns the current priority for a process, a process group, or a user. (See <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2).) Will raise a fatal exception if used on a machine that doesn't implement <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2). <p>&quot;WHICH&quot; can be any of &quot;PRIO_PROCESS&quot;, &quot;PRIO_PGRP&quot; or &quot;PRIO_USER&quot; imported from &quot;RESOURCE CONSTANTS&quot; in POSIX.</p> <p>Portability issues: &quot;getpriority&quot; in perlport.</p> </dd> 
<dt>getpwnam NAME</dt> 
 
<dt>getgrnam NAME</dt> 
 
<dt>gethostbyname NAME</dt> 
 
<dt>getnetbyname NAME</dt> 
 
<dt>getprotobyname NAME</dt> 
 
<dt>getpwuid UID</dt> 
 
<dt>getgrgid GID</dt> 
 
<dt>getservbyname NAME,PROTO</dt> 
 
<dt>gethostbyaddr ADDR,ADDRTYPE</dt> 
 
<dt>getnetbyaddr ADDR,ADDRTYPE</dt> 
 
<dt>getprotobynumber NUMBER</dt> 
 
<dt>getservbyport PORT,PROTO</dt> 
 
<dt>getpwent</dt> 
 
<dt>getgrent</dt> 
 
<dt>gethostent</dt> 
 
<dt>getnetent</dt> 
 
<dt>getprotoent</dt> 
 
<dt>getservent</dt> 
 
<dt>setpwent</dt> 
 
<dt>setgrent</dt> 
 
<dt>sethostent STAYOPEN</dt> 
 
<dt>setnetent STAYOPEN</dt> 
 
<dt>setprotoent STAYOPEN</dt> 
 
<dt>setservent STAYOPEN</dt> 
 
<dt>endpwent</dt> 
 
<dt>endgrent</dt> 
 
<dt>endhostent</dt> 
 
<dt>endnetent</dt> 
 
<dt>endprotoent</dt> 
 
<dt>endservent</dt> 
<dd>These routines are the same as their counterparts in the system C library. In list context, the return values from the various get routines are as follows:  <pre> #    0        1          2           3         4
 my ( $name,   $passwd,   $gid,       $members  ) = getgr*
 my ( $name,   $aliases,  $addrtype,  $net      ) = getnet*
 my ( $name,   $aliases,  $port,      $proto    ) = getserv*
 my ( $name,   $aliases,  $proto                ) = getproto*
 my ( $name,   $aliases,  $addrtype,  $length,  @addrs ) = gethost*
 my ( $name,   $passwd,   $uid,       $gid,     $quota,
    $comment,  $gcos,     $dir,       $shell,   $expire ) = getpw*
 #    5        6          7           8         9
    </pre> <p>(If the entry doesn't exist, the return value is a single meaningless true value.)</p> <p>The exact meaning of the $gcos field varies but it usually contains the real name of the user (as opposed to the login name) and other information pertaining to the user. Beware, however, that in many system users are able to change this information and therefore it cannot be trusted and therefore the $gcos is tainted (see perlsec). The $passwd and $shell, user's encrypted password and login shell, are also tainted, for the same reason.</p> <p>In scalar context, you get the name, unless the function was a lookup by name, in which case you get the other thing, whatever it is. (If the entry doesn't exist you get the undefined value.) For example:</p>  <pre>    my $uid   = getpwnam($name);
    my $name  = getpwuid($num);
    my $name  = getpwent();
    my $gid   = getgrnam($name);
    my $name  = getgrgid($num);
    my $name  = getgrent();
    # etc.
    </pre> <p>In <i>getpw*()</i> the fields $quota, $comment, and $expire are special in that they are unsupported on many systems. If the $quota is unsupported, it is an empty scalar. If it is supported, it usually encodes the disk quota. If the $comment field is unsupported, it is an empty scalar. If it is supported it usually encodes some administrative comment about the user. In some systems the $quota field may be $change or $age, fields that have to do with password aging. In some systems the $comment field may be $class. The $expire field, if present, encodes the expiration period of the account or the password. For the availability and the exact meaning of these fields in your system, please consult <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) and your system's <i>pwd.h</i> file. You can also find out from within Perl what your $quota and $comment fields mean and whether you have the $expire field by using the &quot;Config&quot; module and the values &quot;d_pwquota&quot;, &quot;d_pwage&quot;, &quot;d_pwchange&quot;, &quot;d_pwcomment&quot;, and &quot;d_pwexpire&quot;. Shadow password files are supported only if your vendor has implemented them in the intuitive fashion that calling the regular C library routines gets the shadow versions if you're running under privilege or if there exists the <b><a href="/docs/linux/man/3-shadow/">shadow</a></b>(3) functions as found in System V (this includes Solaris and Linux). Those systems that implement a proprietary shadow password facility are unlikely to be supported.</p> <p>The $members value returned by <i>getgr*()</i> is a space-separated list of the login names of the members of the group.</p> <p>For the <i>gethost*()</i> functions, if the &quot;h_errno&quot; variable is supported in C, it will be returned to you via $? if the function call fails. The @addrs value returned by a successful call is a list of raw addresses returned by the corresponding library call. In the Internet domain, each address is four bytes long; you can unpack it by saying something like:</p>  <pre>    my ($w,$x,$y,$z) = unpack('W4',$addr[0]);
    </pre> <p>The Socket library makes this slightly easier:</p>  <pre>    use Socket;
    my $iaddr = inet_aton(&quot;127.1&quot;); # or whatever address
    my $name  = gethostbyaddr($iaddr, AF_INET);
    # or going the other way
    my $straddr = inet_ntoa($iaddr);
    </pre> <p>In the opposite way, to resolve a hostname to the IP address you can write this:</p>  <pre>    use Socket;
    my $packed_ip = gethostbyname(&quot;www.perl.org&quot;);
    my $ip_address;
    if (defined $packed_ip) {
        $ip_address = inet_ntoa($packed_ip);
    }
    </pre> <p>Make sure &quot;gethostbyname&quot; is called in SCALAR context and that its return value is checked for definedness.</p> <p>The &quot;getprotobynumber&quot; function, even though it only takes one argument, has the precedence of a list operator, so beware:</p>  <pre>    getprotobynumber $number eq 'icmp'   # WRONG
    getprotobynumber($number eq 'icmp')  # actually means this
    getprotobynumber($number) eq 'icmp'  # better this way
    </pre> <p>If you get tired of remembering which element of the return list contains which return value, by-name interfaces are provided in standard modules: &quot;File::stat&quot;, &quot;Net::hostent&quot;, &quot;Net::netent&quot;, &quot;Net::protoent&quot;, &quot;Net::servent&quot;, &quot;Time::gmtime&quot;, &quot;Time::localtime&quot;, and &quot;User::grent&quot;. These override the normal built-ins, supplying versions that return objects with the appropriate names for each field. For example:</p>  <pre>   use File::stat;
   use User::pwent;
   my $is_theirs = (stat($filename)-&gt;uid == getpwnam($whoever)-&gt;uid);
    </pre> <p>Even though it looks as though they're the same method calls (uid), they aren't, because a &quot;File::stat&quot; object is different from a &quot;User::pwent&quot; object.</p> <p>Many of these functions are not safe in a multi-threaded environment where more than one thread can be using them. In particular, functions like getpwent() iterate per-process and not per-thread, so if two threads are simultaneously iterating, neither will get all the records.</p> <p>Some systems have thread-safe versions of some of the functions, such as getpwnam_r() instead of getpwnam(). There, Perl automatically and invisibly substitutes the thread-safe version, without notice. This means that code that safely runs on some systems can fail on others that lack the thread-safe versions.</p> <p>Portability issues: &quot;getpwnam&quot; in perlport to &quot;endservent&quot; in perlport.</p> </dd> 
<dt>getsockname SOCKET</dt> 
<dd>Returns the packed sockaddr address of this end of the SOCKET connection, in case you don't know the address because you have several different IPs that the connection might have come in on.  <pre>    use Socket;
    my $mysockaddr = getsockname($sock);
    my ($port, $myaddr) = sockaddr_in($mysockaddr);
    printf &quot;Connect to %s [%s]\n&quot;,
       scalar gethostbyaddr($myaddr, AF_INET),
       inet_ntoa($myaddr);
    </pre> </dd> 
<dt>getsockopt SOCKET,LEVEL,OPTNAME</dt> 
<dd>Queries the option named OPTNAME associated with SOCKET at a given LEVEL. Options may exist at multiple protocol levels depending on the socket type, but at least the uppermost socket level SOL_SOCKET (defined in the &quot;Socket&quot; module) will exist. To query options at another level the protocol number of the appropriate protocol controlling the option should be supplied. For example, to indicate that an option is to be interpreted by the TCP protocol, LEVEL should be set to the protocol number of TCP, which you can get using &quot;getprotobyname&quot;. <p>The function returns a packed string representing the requested socket option, or &quot;undef&quot; on error, with the reason for the error placed in $!. Just what is in the packed string depends on LEVEL and OPTNAME; consult <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) for details. A common case is that the option is an integer, in which case the result is a packed integer, which you can decode using &quot;unpack&quot; with the &quot;i&quot; (or &quot;I&quot;) format.</p> <p>Here's an example to test whether Nagle's algorithm is enabled on a socket:</p>  <pre>    use Socket qw(:all);
    defined(my $tcp = getprotobyname(&quot;tcp&quot;))
        or die &quot;Could not determine the protocol number for tcp&quot;;
    # my $tcp = IPPROTO_TCP; # Alternative
    my $packed = getsockopt($socket, $tcp, TCP_NODELAY)
        or die &quot;getsockopt TCP_NODELAY: $!&quot;;
    my $nodelay = unpack(&quot;I&quot;, $packed);
    print &quot;Nagle's algorithm is turned &quot;,
           $nodelay ? &quot;off\n&quot; : &quot;on\n&quot;;
    </pre> <p>Portability issues: &quot;getsockopt&quot; in perlport.</p> </dd> 
<dt>glob EXPR</dt> 
 
<dt>glob</dt> 
<dd>In list context, returns a (possibly empty) list of filename expansions on the value of EXPR such as the Unix shell Bash would do. In scalar context, glob iterates through such filename expansions, returning &quot;undef&quot; when the list is exhausted. If EXPR is omitted, $_ is used.  <pre>    # List context
    my @txt_files  = glob(&quot;*.txt&quot;);
    my @perl_files = glob(&quot;*.pl *.pm&quot;);
    # Scalar context
    while (my $file = glob(&quot;*.mp3&quot;)) {
        # Do stuff
    }
    </pre> <p>Glob also supports an alternate syntax using &quot;&lt;&quot; &quot;&gt;&quot; as delimiters. While this syntax is supported, it is recommended that you use &quot;glob&quot; instead as it is more readable and searchable.</p>  <pre>    my @txt_files  = &lt;&quot;*.txt&quot;&gt;;
    </pre> <p>If you need case insensitive file globbing that can be achieved using the &quot;:nocase&quot; parameter of the &quot;bsd_glob&quot; module.</p>  <pre>    use File::Glob qw(:globally :nocase);
        my @txt = glob(&quot;readme*&quot;); # README readme.txt Readme.md
    </pre> <p>Note that &quot;glob&quot; splits its arguments on whitespace and treats each segment as separate pattern. As such, &quot;glob(&quot;*.c *.h&quot;)&quot; matches all files with a <i>.c</i> or <i>.h</i> extension. The expression &quot;glob(&quot;.* *&quot;)&quot; matches all files in the current working directory. If you want to glob filenames that might contain whitespace, you'll have to use extra quotes around the spacey filename to protect it. For example, to glob filenames that have an &quot;e&quot; followed by a space followed by an &quot;f&quot;, use one of:</p>  <pre>    my @spacies = &lt;&quot;*e f*&quot;&gt;;
    my @spacies = glob('&quot;*e f*&quot;');
    my @spacies = glob(q(&quot;*e f*&quot;));
    </pre> <p>If you had to get a variable through, you could do this:</p>  <pre>    my @spacies = glob(&quot;'*${var}e f*'&quot;);
    my @spacies = glob(qq(&quot;*${var}e f*&quot;));
    </pre> <p>If non-empty braces are the only wildcard characters used in the &quot;glob&quot;, no filenames are matched, but potentially many strings are returned. For example, this produces nine strings, one for each pairing of fruits and colors:</p>  <pre>    my @many = glob(&quot;{apple,tomato,cherry}={green,yellow,red}&quot;);
    </pre> <p>This operator is implemented using the standard &quot;File::Glob&quot; extension. See &quot;bsd_glob&quot; for details, including &quot;bsd_glob&quot;, which does not treat whitespace as a pattern separator.</p> <p>If a &quot;glob&quot; expression is used as the condition of a &quot;while&quot; or &quot;for&quot; loop, then it will be implicitly assigned to $_. If either a &quot;glob&quot; expression or an explicit assignment of a &quot;glob&quot; expression to a scalar is used as a &quot;while&quot;/&quot;for&quot; condition, then the condition actually tests for definedness of the expression's value, not for its regular truth value.</p> <p>Internal implementation details:</p> <p>This is the internal function implementing the &quot;&lt;*.c&gt;&quot; operator, but you can use it directly. The &quot;&lt;*.c&gt;&quot; operator is discussed in more detail in &quot;I/O Operators&quot; in perlop.</p> <p>Portability issues: &quot;glob&quot; in perlport.</p> </dd> 
<dt>gmtime EXPR</dt> 
 
<dt>gmtime</dt> 
<dd>Works just like &quot;localtime&quot;, but the returned values are localized for the standard Greenwich time zone. <p>Note: When called in list context, $isdst, the last value returned by gmtime, is always 0. There is no Daylight Saving Time in GMT.</p> <p>Portability issues: &quot;gmtime&quot; in perlport.</p> </dd> 
<dt>goto LABEL</dt> 
 
<dt>goto EXPR</dt> 
 
<dt>goto &amp;NAME</dt> 
<dd>&quot;goto&quot; transfers execution to a specified point in the program. Unlike a function call, execution does not return to &quot;goto&quot;. <p>The &quot;goto LABEL&quot; form finds the statement labeled with LABEL and resumes execution there. It can't be used to get out of a block or subroutine given to &quot;sort&quot;. It can be used to go almost anywhere else within the dynamic scope, including out of subroutines, but it's usually better to use some other construct such as &quot;last&quot; or &quot;die&quot;. The author of Perl has never felt the need to use this form of &quot;goto&quot; (in Perl, that is; C is another matter). (The difference is that C does not offer named loops combined with loop control. Perl does, and this replaces most structured uses of &quot;goto&quot; in other languages.)</p> <p>The &quot;goto EXPR&quot; form expects to evaluate &quot;EXPR&quot; to a code reference or a label name. If it evaluates to a code reference, it will be handled like &quot;goto &amp;NAME&quot;, below. This is especially useful for implementing tail recursion via &quot;goto __SUB__&quot;.</p> <p>If the expression evaluates to a label name, its scope will be resolved dynamically. This allows for computed &quot;goto&quot;s per FORTRAN, but isn't necessarily recommended if you're optimizing for maintainability:</p>  <pre>    goto (&quot;FOO&quot;, &quot;BAR&quot;, &quot;GLARCH&quot;)[$i];
    </pre> <p>As shown in this example, &quot;goto EXPR&quot; is exempt from the &quot;looks like a function&quot; rule. A pair of parentheses following it does not (necessarily) delimit its argument. &quot;goto(&quot;NE&quot;).&quot;XT&quot;&quot; is equivalent to &quot;goto NEXT&quot;. Also, unlike most named operators, this has the same precedence as assignment.</p> <p>Use of &quot;goto LABEL&quot; or &quot;goto EXPR&quot; to jump into a construct is deprecated and will issue a warning; it will become a fatal error in Perl 5.42. While still available, it may not be used to go into any construct that requires initialization, such as a subroutine, a &quot;foreach&quot; loop, or a &quot;given&quot; block. In general, it may not be used to jump into the parameter of a binary or list operator, but it may be used to jump into the <i>first</i> parameter of a binary operator. (The &quot;=&quot; assignment operator's &quot;first&quot; operand is its right-hand operand.) It also can't be used to go into a construct that is optimized away.</p> <p>The &quot;goto &amp;NAME&quot; form is quite different from the other forms of &quot;goto&quot;. In fact, it isn't a goto in the normal sense at all, and doesn't have the stigma associated with other gotos. Instead, it exits the current subroutine (losing any changes set by &quot;local&quot;) and immediately calls in its place the named subroutine using the current value of @_. This is used by &quot;AUTOLOAD&quot; subroutines that wish to load another subroutine and then pretend that the other subroutine had been called in the first place (except that any modifications to @_ in the current subroutine are propagated to the other subroutine.) After the &quot;goto&quot;, not even &quot;caller&quot; will be able to tell that this routine was called first.</p> <p>NAME needn't be the name of a subroutine; it can be a scalar variable containing a code reference or a block that evaluates to a code reference.</p> </dd> 
<dt>grep BLOCK LIST</dt> 
 
<dt>grep EXPR,LIST</dt> 
<dd>This is similar in spirit to, but not the same as, <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) and its relatives. In particular, it is not limited to using regular expressions. <p>Evaluates the BLOCK or EXPR for each element of LIST (locally setting $_ to each element) and returns the list value consisting of those elements for which the expression evaluated to true. In scalar context, returns the number of times the expression was true.</p>  <pre>    my @foo = grep(!/^#/, @bar);    # weed out comments
    </pre> <p>or equivalently,</p>  <pre>    my @foo = grep {!/^#/} @bar;    # weed out comments
    </pre> <p>Note that $_ is an alias to the list value, so it can be used to modify the elements of the LIST. While this is useful and supported, it can cause bizarre results if the elements of LIST are not variables. Similarly, grep returns aliases into the original list, much as a for loop's index variable aliases the list elements. That is, modifying an element of a list returned by grep (for example, in a &quot;foreach&quot;, &quot;map&quot; or another &quot;grep&quot;) actually modifies the element in the original list. This is usually something to be avoided when writing clear code.</p> <p>See also &quot;map&quot; for a list composed of the results of the BLOCK or EXPR.</p> </dd> 
<dt>hex EXPR</dt> 
 
<dt>hex</dt> 
<dd>Interprets EXPR as a hex string and returns the corresponding numeric value. If EXPR is omitted, uses $_.  <pre>    print hex '0xAf'; # prints '175'
    print hex 'aF';   # same
    $valid_input =~ /\A(?:0?[xX])?(?:_?[0-9a-fA-F])*\z/
    </pre> <p>A hex string consists of hex digits and an optional &quot;0x&quot; or &quot;x&quot; prefix. Each hex digit may be preceded by a single underscore, which will be ignored. Any other character triggers a warning and causes the rest of the string to be ignored (even leading whitespace, unlike &quot;oct&quot;). Only integers can be represented, and integer overflow triggers a warning.</p> <p>To convert strings that might start with any of 0, &quot;0x&quot;, or &quot;0b&quot;, see &quot;oct&quot;. To present something as hex, look into &quot;printf&quot;, &quot;sprintf&quot;, and &quot;unpack&quot;.</p> </dd> 
<dt>import LIST</dt> 
<dd>There is no builtin &quot;import&quot; function. It is just an ordinary method (subroutine) defined (or inherited) by modules that wish to export names to another module. The &quot;use&quot; function calls the &quot;import&quot; method for the package used. See also &quot;use&quot;, perlmod, and Exporter.</dd> 
<dt>index STR,SUBSTR,POSITION</dt> 
 
<dt>index STR,SUBSTR</dt> 
<dd>The index function searches for one string within another, but without the wildcard-like behavior of a full regular-expression pattern match. It returns the position of the first occurrence of SUBSTR in STR at or after POSITION. If POSITION is omitted, starts searching from the beginning of the string. POSITION before the beginning of the string or after its end is treated as if it were the beginning or the end, respectively. POSITION and the return value are based at zero. If the substring is not found, &quot;index&quot; returns -1. <p>Find characters or strings:</p>  <pre>    index(&quot;Perl is great&quot;, &quot;P&quot;);     # Returns 0
    index(&quot;Perl is great&quot;, &quot;g&quot;);     # Returns 8
    index(&quot;Perl is great&quot;, &quot;great&quot;); # Also returns 8
    </pre> <p>Attempting to find something not there:</p>  <pre>    index(&quot;Perl is great&quot;, &quot;Z&quot;);     # Returns -1 (not found)
    </pre> <p>Using an offset to find the <i>second</i> occurrence:</p>  <pre>    index(&quot;Perl is great&quot;, &quot;e&quot;, 5);  # Returns 10
    </pre> </dd> 
<dt>int EXPR</dt> 
 
<dt>int</dt> 
<dd>Returns the integer portion of EXPR. If EXPR is omitted, uses $_. You should not use this function for rounding: one because it truncates towards 0, and two because machine representations of floating-point numbers can sometimes produce counterintuitive results. For example, int(-6.725/0.025) produces -268 rather than the correct -269; that's because it's really more like -268.99999999999994315658 instead. Usually, the &quot;sprintf&quot;, &quot;printf&quot;, or the &quot;POSIX::floor&quot; and &quot;POSIX::ceil&quot; functions will serve you better than will &quot;int&quot;. Moreover, &quot;int 'Inf'&quot; produces Inf (see &quot;Special floating point: infinity (Inf) and not-a-number (NaN)&quot; in perldata for explanation), but so do all the alternative methods mentioned above.</dd> 
<dt>ioctl FILEHANDLE,FUNCTION,SCALAR</dt> 
<dd>Implements the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) function. You'll probably first have to say  <pre>    require &quot;sys/ioctl.ph&quot;;  # probably in
                             # $Config{archlib}/sys/ioctl.ph
    </pre> <p>to get the correct function definitions. If <i>sys/ioctl.ph</i> doesn't exist or doesn't have the correct definitions you'll have to roll your own, based on your C header files such as <i>&lt;sys/ioctl.h&gt;</i>. (There is a Perl script called <b>h2ph</b> that comes with the Perl kit that may help you in this, but it's nontrivial.) SCALAR will be read and/or written depending on the FUNCTION; a C pointer to the string value of SCALAR will be passed as the third argument of the actual &quot;ioctl&quot; call. (If SCALAR has no string value but does have a numeric value, that value will be passed rather than a pointer to the string value. To guarantee this to be true, add a 0 to the scalar before using it.) The &quot;pack&quot; and &quot;unpack&quot; functions may be needed to manipulate the values of structures used by &quot;ioctl&quot;.</p> <p>The return value of &quot;ioctl&quot; (and &quot;fcntl&quot;) is as follows:</p>  <pre>    if OS returns:      then Perl returns:
        -1               undefined value
         0              string &quot;0 but true&quot;
    anything else           that number
    </pre> <p>Thus Perl returns true on success and false on failure, yet you can still easily determine the actual value returned by the operating system:</p>  <pre>    my $retval = ioctl(...) || -1;
    printf &quot;System returned %d\n&quot;, $retval;
    </pre> <p>The special string &quot;0 but true&quot; is exempt from &quot;Argument &quot;...&quot; isn't numeric&quot; warnings on improper numeric conversions.</p> <p>Portability issues: &quot;ioctl&quot; in perlport.</p> </dd> 
<dt>join EXPR,LIST</dt> 
<dd>Joins the separate strings of LIST into a single string with fields separated by the value of EXPR, and returns that new string. Example:  <pre>   my $rec = join(':', $login,$passwd,$uid,$gid,$gcos,$home,$shell);
    </pre> <p>Beware that unlike &quot;split&quot;, &quot;join&quot; doesn't take a pattern as its first argument. Compare &quot;split&quot;.</p> </dd> 
<dt>keys HASH</dt> 
 
<dt>keys ARRAY</dt> 
<dd>Called in list context, returns a list consisting of all the keys of the named hash, or in Perl 5.12 or later, the indices of an array. Perl releases prior to 5.12 will produce a syntax error if you try to use an array argument. In scalar context, returns the number of keys or indices. <p>Array entries are returned lowest index first.</p> <p>Hash entries are returned in an apparently random order. The actual random order is specific to a given hash; the exact same series of operations on two hashes may result in a different order for each hash. Any insertion into the hash may change the order, as will any deletion, with the exception that the most recent key returned by &quot;each&quot; or &quot;keys&quot; may be deleted without changing the order. So long as a given hash is unmodified you may rely on &quot;keys&quot;, &quot;values&quot; and &quot;each&quot; to repeatedly return the same order as each other. See &quot;Algorithmic Complexity Attacks&quot; in perlsec for details on why hash order is randomized. Aside from the guarantees provided here, the exact details of Perl's hash algorithm and the hash traversal order are subject to change in any release of Perl. Tied hashes may behave differently to Perl's hashes with respect to changes in order on insertion and deletion of items.</p> <p>As a side effect, calling &quot;keys&quot; resets the internal iterator of the HASH or ARRAY (see &quot;each&quot;) before yielding the keys. In particular, calling &quot;keys&quot; in void context resets the iterator with no other overhead.</p> <p>Here is yet another way to print your environment:</p>  <pre>    my @keys = keys %ENV;
    my @values = values %ENV;
    while (@keys) {
        print pop(@keys), '=', pop(@values), &quot;\n&quot;;
    }
    </pre> <p>or how about sorted by key:</p>  <pre>    foreach my $key (sort(keys %ENV)) {
        print $key, '=', $ENV{$key}, &quot;\n&quot;;
    }
    </pre> <p>The returned values are copies of the original keys in the hash, so modifying them will not affect the original hash. Compare &quot;values&quot;.</p> <p>To sort a hash by value, you'll need to use a &quot;sort&quot; function. Here's a descending numeric sort of a hash by its values:</p>  <pre>    foreach my $key (sort { $hash{$b} &lt;=&gt; $hash{$a} } keys %hash) {
        printf &quot;%4d %s\n&quot;, $hash{$key}, $key;
    }
    </pre> <p>Used as an lvalue on a hash, &quot;keys&quot; allows you to increase the number of hash buckets allocated for the given hash. This can gain you a measure of efficiency if you know the hash is going to get big. (This is similar to pre-extending an array by assigning a larger number to $#array.) If you say</p>  <pre>    keys %hash = 200;
    </pre> <p>then %hash will have at least 200 buckets allocated for it--256 of them, in fact, since it rounds up to the next power of two. These buckets will be retained even if you do &quot;%hash = ()&quot;, use undef %hash if you want to free the storage while %hash is still in scope. You can't shrink the number of buckets allocated for the hash using &quot;keys&quot; in this way (but you needn't worry about doing this by accident, as trying has no effect).</p> <p>&quot;keys @array&quot; in an lvalue context is a syntax error.</p> <p>Starting with Perl 5.14, an experimental feature allowed &quot;keys&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> <p>To avoid confusing would-be users of your code who are running earlier versions of Perl with mysterious syntax errors, put this sort of thing at the top of your file to signal that your code will work <i>only</i> on Perls of a recent vintage:</p>  <pre>    use v5.12;  # so keys/values/each work on arrays
    </pre> <p>See also &quot;each&quot;, &quot;values&quot;, and &quot;sort&quot;.</p> </dd> 
<dt>kill SIGNAL, LIST</dt> 
 
<dt>kill SIGNAL</dt> 
<dd>Sends a signal to a list of processes. Returns the number of arguments that were successfully used to signal (which is not necessarily the same as the number of processes actually killed, e.g. where a process group is killed).  <pre>    my $cnt = kill 'HUP', $child1, $child2;
    kill 'KILL', @goners;
    </pre> <p>SIGNAL may be either a signal name (a string) or a signal number. A signal name may start with a &quot;SIG&quot; prefix, thus &quot;FOO&quot; and &quot;SIGFOO&quot; refer to the same signal. The string form of SIGNAL is recommended for portability because the same signal may have different numbers in different operating systems.</p> <p>A list of signal names supported by the current platform can be found in $Config{sig_name}, which is provided by the &quot;Config&quot; module. See Config for more details.</p> <p>A negative signal name is the same as a negative signal number, killing process groups instead of processes. For example, &quot;kill '-KILL', $pgrp&quot; and &quot;kill -9, $pgrp&quot; will send &quot;SIGKILL&quot; to the entire process group specified. That means you usually want to use positive not negative signals.</p> <p>If SIGNAL is either the number 0 or the string &quot;ZERO&quot; (or &quot;SIGZERO&quot;), no signal is sent to the process, but &quot;kill&quot; checks whether it's <i>possible</i> to send a signal to it (that means, to be brief, that the process is owned by the same user, or we are the super-user). This is useful to check that a child process is still alive (even if only as a zombie) and hasn't changed its UID. See perlport for notes on the portability of this construct.</p> <p>The behavior of kill when a <i>PROCESS</i> number is zero or negative depends on the operating system. For example, on POSIX-conforming systems, zero will signal the current process group, -1 will signal all processes, and any other negative PROCESS number will act as a negative signal number and kill the entire process group specified.</p> <p>If both the SIGNAL and the PROCESS are negative, the results are undefined. A warning may be produced in a future version.</p> <p>See &quot;Signals&quot; in perlipc for more details.</p> <p>On some platforms such as Windows where the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) system call is not available, Perl can be built to emulate &quot;fork&quot; at the interpreter level. This emulation has limitations related to kill that have to be considered, for code running on Windows and in code intended to be portable.</p> <p>See perlfork for more details.</p> <p>If there is no <i>LIST</i> of processes, no signal is sent, and the return value is 0. This form is sometimes used, however, because it causes tainting checks to be run, if your perl support taint checks. But see &quot;Laundering and Detecting Tainted Data&quot; in perlsec.</p> <p>Portability issues: &quot;kill&quot; in perlport.</p> </dd> 
<dt>last LABEL</dt> 
 
<dt>last EXPR</dt> 
 
<dt>last</dt> 
<dd>The &quot;last&quot; command is like the &quot;break&quot; statement in C (as used in loops); it immediately exits the loop in question. If the LABEL is omitted, the command refers to the innermost enclosing loop. The &quot;last EXPR&quot; form, available starting in Perl 5.18.0, allows a label name to be computed at run time, and is otherwise identical to &quot;last LABEL&quot;. The &quot;continue&quot; block, if any, is not executed:  <pre>    LINE: while (&lt;STDIN&gt;) {
        last LINE if /^$/;  # exit when done with header
        #...
    }
    </pre> <p>&quot;last&quot; cannot return a value from a block that typically returns a value, such as &quot;eval {}&quot;, &quot;sub {}&quot;, or &quot;do {}&quot;. It will perform its flow control behavior, which precludes any return value. It should not be used to exit a &quot;grep&quot; or &quot;map&quot; operation.</p> <p>Note that a block by itself is semantically identical to a loop that executes once. Thus &quot;last&quot; can be used to effect an early exit out of such a block.</p> <p>See also &quot;continue&quot; for an illustration of how &quot;last&quot;, &quot;next&quot;, and &quot;redo&quot; work.</p> <p>Unlike most named operators, this has the same precedence as assignment. It is also exempt from the looks-like-a-function rule, so &quot;last (&quot;foo&quot;).&quot;bar&quot;&quot; will cause &quot;bar&quot; to be part of the argument to &quot;last&quot;.</p> </dd> 
<dt>lc EXPR</dt> 
 
<dt>lc</dt> 
<dd>Returns a lowercased version of EXPR. If EXPR is omitted, uses $_.  <pre>    my $str = lc(&quot;Perl is GREAT&quot;); # &quot;perl is great&quot;
    </pre> <p>What gets returned depends on several factors:</p> </dd>
</dl> <dl> 
<dt>If &quot;use bytes&quot; is in effect:</dt> 
<dd>The results follow ASCII rules. Only the characters &quot;A-Z&quot; change, to &quot;a-z&quot; respectively.</dd> 
<dt>Otherwise, if &quot;use locale&quot; for &quot;LC_CTYPE&quot; is in effect:</dt> 
<dd>Respects current &quot;LC_CTYPE&quot; locale for code points &lt; 256; and uses Unicode rules for the remaining code points (this last can only happen if the UTF8 flag is also set). See perllocale. <p>Starting in v5.20, Perl uses full Unicode rules if the locale is UTF-8. Otherwise, there is a deficiency in this scheme, which is that case changes that cross the 255/256 boundary are not well-defined. For example, the lower case of LATIN CAPITAL LETTER SHARP S (U+1E9E) in Unicode rules is U+00DF (on ASCII platforms). But under &quot;use locale&quot; (prior to v5.20 or not a UTF-8 locale), the lower case of U+1E9E is itself, because 0xDF may not be LATIN SMALL LETTER SHARP S in the current locale, and Perl has no way of knowing if that character even exists in the locale, much less what code point it is. Perl returns a result that is above 255 (almost always the input character unchanged), for all instances (and there aren't many) where the 255/256 boundary would otherwise be crossed; and starting in v5.22, it raises a locale warning.</p> </dd> 
<dt>Otherwise, If EXPR has the UTF8 flag set:</dt> 
<dd>Unicode rules are used for the case change.</dd> 
<dt>Otherwise, if &quot;use feature 'unicode_strings'&quot; or &quot;use locale ':not_characters'&quot; is in effect:</dt> 
<dd>Unicode rules are used for the case change.</dd> 
<dt>Otherwise:</dt> 
<dd>ASCII rules are used for the case change. The lowercase of any character outside the ASCII range is the character itself.</dd>
</dl> <p><b>Note:</b> This is the internal function implementing the &quot;\L&quot; escape in double-quoted strings.</p>

<pre>    my $str = &quot;Perl is \LGREAT\E&quot;; # &quot;Perl is great&quot;
</pre> <dl> 
<dt>lcfirst EXPR</dt> 
 
<dt>lcfirst</dt> 
<dd>Returns the value of EXPR with the first character lowercased. This is the internal function implementing the &quot;\l&quot; escape in double-quoted strings. <p>If EXPR is omitted, uses $_.</p> <p>This function behaves the same way under various pragmas, such as in a locale, as &quot;lc&quot; does.</p> </dd> 
<dt>length EXPR</dt> 
 
<dt>length</dt> 
<dd>Returns the length in <i>characters</i> of the value of EXPR. If EXPR is omitted, returns the length of $_. If EXPR is undefined, returns &quot;undef&quot;. <p>This function cannot be used on an entire array or hash to find out how many elements these have. For that, use &quot;scalar @array&quot; and scalar keys %hash, respectively.</p> <p>Like all Perl character operations, &quot;length&quot; normally deals in logical characters, not physical bytes. For how many bytes a string encoded as UTF-8 would take up, use &quot;length(Encode::encode('UTF-8', EXPR))&quot; (you'll have to &quot;use Encode&quot; first). See Encode and perlunicode.</p> </dd> 
<dt>__LINE__</dt> 
<dd>A special token that compiles to the current line number. It can be altered by the mechanism described at &quot;Plain Old Comments (Not!)&quot; in perlsyn.</dd> 
<dt>link OLDFILE,NEWFILE</dt> 
<dd>Creates a new filename linked to the old filename. Returns true for success, false otherwise. <p>Portability issues: &quot;link&quot; in perlport.</p> </dd> 
<dt>listen SOCKET,QUEUESIZE</dt> 
<dd>Does the same thing that the <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) system call does. Returns true if it succeeded, false otherwise. See the example in &quot;Sockets: Client/Server Communication&quot; in perlipc.</dd> 
<dt>local EXPR</dt> 
<dd>You really probably want to be using &quot;my&quot; instead, because &quot;local&quot; isn't what most people think of as &quot;local&quot;. See &quot;Private Variables via <b>my()</b>&quot; in perlsub for details. <p>A local modifies the listed variables to be local to the enclosing block, file, or eval. If more than one value is listed, the list must be placed in parentheses. See &quot;Temporary Values via <b>local()</b>&quot; in perlsub for details, including issues with tied arrays and hashes.</p> <p>Like &quot;my&quot;, &quot;state&quot;, and &quot;our&quot;, &quot;local&quot; can operate on a variable anywhere it appears in an expression (aside from interpolation in strings). Unlike the other declarations, the effect of &quot;local&quot; happens at runtime, and so it will apply to additional uses of the same variable executed after the declaration, even within the same statement. Note that this does not include uses within an expression assigned to the variable when it is localized, because the assigned expression is evaluated before the localization.</p>  <pre>    package main;
    our $x = 2;
    {
      foo($x, local $x = $x + 1, $x); # foo() receives (2, 3, 3)
      # $main::x is 3 within the call to foo()
    }
    foo($x); # foo() receives (2) and $main::x is 2
    </pre> <p>The &quot;delete local EXPR&quot; construct can also be used to localize the deletion of array/hash elements to the current block. See &quot;Localized deletion of elements of composite types&quot; in perlsub.</p> </dd> 
<dt>localtime EXPR</dt> 
 
<dt>localtime</dt> 
<dd>Converts a time as returned by the time function to a 9-element list with the time analyzed for the local time zone. If EXPR is omitted, &quot;localtime&quot; uses the current time (as returned by &quot;time&quot;). <p>Typically used as follows:</p>  <pre>    #     0    1    2     3     4    5     6     7     8
    my ($sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst) =
                                                localtime(time);
    </pre> <p>All list elements are numeric and come straight out of the C &quot;struct tm&quot;. $sec, $min, and $hour are the seconds, minutes, and hours of the specified time.</p> <p>$mday is the day of the month in the range 1..31 (i.e. 1-based). $mon is the month in the range 0..11 (i.e. 0-based), with 0 indicating January and 11 indicating December. This makes it easy to get a month name from a list:</p>  <pre>    my @abbr = qw(Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec);
    print &quot;$abbr[$mon] $mday&quot;;
    # $mon=9, $mday=18 gives &quot;Oct 18&quot;
    </pre> <p>$year contains the number of years since 1900 (e.g. 129 for 2029).</p> <p>$wday is the day of the week, with 0 indicating Sunday and 3 indicating Wednesday. $yday is the day of the year, in the range 0..364 (or 0..365 in leap years.)</p> <p>$isdst is true if the specified time occurs when Daylight Saving Time is in effect, false otherwise.</p> <p>To get a human-readable date/time string, use &quot;&quot;strftime&quot;&quot; in POSIX:</p>  <pre>    use POSIX qw(strftime);
    my @now = localtime;
    my $now_string = strftime &quot;%Y-%m-%d %H:%M:%S&quot;, @now;
    # e.g. &quot;2025-11-29 15:19:02&quot;
    </pre> <p>To get just the year, you can use either &quot;&quot;strftime&quot;&quot; in POSIX:</p>  <pre>    use POSIX qw(strftime);
    # full year:
    my $year = strftime &quot;%Y&quot;, localtime;
    # just the last two digits of the year:
    my $ar = strftime &quot;%y&quot;, localtime;
    </pre> <p>... or manual arithmetic:</p>  <pre>    my ($sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst) =
                                                            localtime;
    # full year:
    $year += 1900;
    # just the last two digits of the year:
    my $ar = sprintf(&quot;%02d&quot;, $year % 100);
    </pre> <p>In scalar context, &quot;localtime&quot; returns the <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) value:</p>  <pre>    my $now_string = localtime;  # e.g., &quot;Thu Oct 13 04:54:34 1994&quot;
    </pre> <p>This scalar value is always in English, and is <b>not</b> locale-dependent. To get similar but locale-dependent date strings, try for example:</p>  <pre>    use POSIX qw(strftime);
    my $now_string = strftime &quot;%a %b %e %H:%M:%S %Y&quot;, localtime;
    # or for GMT formatted appropriately for your locale:
    my $now_string = strftime &quot;%a %b %e %H:%M:%S %Y&quot;, gmtime;
    </pre> <p>$now_string will be formatted according to the current LC_TIME locale the program or thread is running in. See perllocale for how to set up and change that locale. Note that %a and %b, the short forms of the day of the week and the month of the year, may not necessarily be three characters wide.</p> <p>The Time::gmtime and Time::localtime modules provide a convenient, by-name access mechanism to the &quot;gmtime&quot; and &quot;localtime&quot; functions, respectively.</p> <p>For a comprehensive date and time representation look at the DateTime module on CPAN.</p> <p>For GMT instead of local time use the &quot;gmtime&quot; builtin.</p> <p>See also the &quot;Time::Local&quot; module (for converting seconds, minutes, hours, and such back to the integer value returned by &quot;time&quot;), and the POSIX module's &quot;mktime&quot; function.</p> <p>Portability issues: &quot;localtime&quot; in perlport.</p> </dd> 
<dt>lock THING</dt> 
<dd>This function places an advisory lock on a shared variable or referenced object contained in <i>THING</i> until the lock goes out of scope. <p>The value returned is the scalar itself, if the argument is a scalar, or a reference, if the argument is a hash, array or subroutine.</p> <p>&quot;lock&quot; is a &quot;weak keyword&quot;; this means that if you've defined a function by this name (before any calls to it), that function will be called instead. If you are not under &quot;use threads::shared&quot; this does nothing. See threads::shared.</p> </dd> 
<dt>log EXPR</dt> 
 
<dt>log</dt> 
<dd>Returns the natural logarithm (base <i>e</i>) of EXPR. If EXPR is omitted, returns the log of $_. To get the log of another base, use basic algebra: The base-N log of a number is equal to the natural log of that number divided by the natural log of N. For example:  <pre>    sub log10 {
        my $n = shift;
        return log($n)/log(10);
    }
    </pre> <p>See also &quot;exp&quot; for the inverse operation.</p> </dd> 
<dt>lstat FILEHANDLE</dt> 
 
<dt>lstat EXPR</dt> 
 
<dt>lstat DIRHANDLE</dt> 
 
<dt>lstat</dt> 
<dd>Does the same thing as the &quot;stat&quot; function (including setting the special &quot;_&quot; filehandle) but stats a symbolic link instead of the file the symbolic link points to. If symbolic links are unimplemented on your system, a normal &quot;stat&quot; is done. For much more detailed information, please see the documentation for &quot;stat&quot;. <p>If EXPR is omitted, stats $_.</p> <p>Portability issues: &quot;lstat&quot; in perlport.</p> </dd> 
<dt>m//</dt> 
<dd>The match operator. See &quot;Regexp Quote-Like Operators&quot; in perlop.</dd> 
<dt>map BLOCK LIST</dt> 
 
<dt>map EXPR,LIST</dt> 
<dd>Evaluates the BLOCK or EXPR for each element of LIST (locally setting $_ to each element) and composes a list of the results of each such evaluation. Each element of LIST may produce zero, one, or more elements in the generated list, so the number of elements in the generated list may differ from that in LIST. In scalar context, returns the total number of elements so generated. In list context, returns the generated list.  <pre>    my @chars = map(chr, @numbers);
    </pre> <p>translates a list of numbers to the corresponding characters.</p>  <pre>    my @squares = map { $_ * $_ } @numbers;
    </pre> <p>translates a list of numbers to their squared values.</p>  <pre>    my @squares = map { $_ &gt; 5 ? ($_ * $_) : () } @numbers;
    </pre> <p>shows that number of returned elements can differ from the number of input elements. To omit an element, return an empty list (). This could also be achieved by writing</p>  <pre>    my @squares = map { $_ * $_ } grep { $_ &gt; 5 } @numbers;
    </pre> <p>which makes the intention more clear.</p> <p>Map always returns a list, which can be assigned to a hash such that the elements become key/value pairs. See perldata for more details.</p>  <pre>    my %hash = map { get_a_key_for($_) =&gt; $_ } @array;
    </pre> <p>is just a funny way to write</p>  <pre>    my %hash;
    foreach (@array) {
        $hash{get_a_key_for($_)} = $_;
    }
    </pre> <p>Note that $_ is an alias to the list value, so it can be used to modify the elements of the LIST. While this is useful and supported, it can cause bizarre results if the elements of LIST are not variables. Using a regular &quot;foreach&quot; loop for this purpose would be clearer in most cases. See also &quot;grep&quot; for a list composed of those items of the original list for which the BLOCK or EXPR evaluates to true.</p> <p>&quot;{&quot; starts both hash references and blocks, so &quot;map { ...&quot; could be either the start of map BLOCK LIST or map EXPR, LIST. Because Perl doesn't look ahead for the closing &quot;}&quot; it has to take a guess at which it's dealing with based on what it finds just after the &quot;{&quot;. Usually it gets it right, but if it doesn't it won't realize something is wrong until it gets to the &quot;}&quot; and encounters the missing (or unexpected) comma. The syntax error will be reported close to the &quot;}&quot;, but you'll need to change something near the &quot;{&quot; such as using a unary &quot;+&quot; or semicolon to give Perl some help:</p>  <pre> my %hash = map {  &quot;\L$_&quot; =&gt; 1  } @array # perl guesses EXPR. wrong
 my %hash = map { +&quot;\L$_&quot; =&gt; 1  } @array # perl guesses BLOCK. right
 my %hash = map {; &quot;\L$_&quot; =&gt; 1  } @array # this also works
 my %hash = map { (&quot;\L$_&quot; =&gt; 1) } @array # as does this
 my %hash = map {  lc($_) =&gt; 1  } @array # and this.
 my %hash = map +( lc($_) =&gt; 1 ), @array # this is EXPR and works!
 my %hash = map  ( lc($_), 1 ),   @array # evaluates to (1, @array)
    </pre> <p>or to force an anon hash constructor use &quot;+{&quot;:</p>  <pre>    my @hashes = map +{ lc($_) =&gt; 1 }, @array # EXPR, so needs
                                              # comma at end
    </pre> <p>to get a list of anonymous hashes each with only one entry apiece.</p> </dd> 
<dt>method NAME BLOCK</dt> 
 
<dt>method NAME : ATTRS BLOCK</dt> 
<dd>Creates a new named method in the scope of the class that it appears within. This is only valid inside a &quot;class&quot; declaration.</dd> 
<dt>mkdir FILENAME,MODE</dt> 
 
<dt>mkdir FILENAME</dt> 
 
<dt>mkdir</dt> 
<dd>Creates the directory specified by FILENAME, with permissions specified by MODE (as modified by &quot;umask&quot;). If it succeeds it returns true; otherwise it returns false and sets $! (errno). MODE defaults to 0777 if omitted, and FILENAME defaults to $_ if omitted. <p>In general, it is better to create directories with a permissive MODE and let the user modify that with their &quot;umask&quot; than it is to supply a restrictive MODE and give the user no way to be more permissive. The exceptions to this rule are when the file or directory should be kept private (mail files, for instance). The documentation for &quot;umask&quot; discusses the choice of MODE in more detail. If bits in MODE other than the permission bits are set, the result may be implementation defined, per POSIX 1003.1-2008.</p> <p>Note that according to the POSIX 1003.1-1996 the FILENAME may have any number of trailing slashes. Some operating and filesystems do not get this right, so Perl automatically removes all trailing slashes to keep everyone happy.</p> <p>To recursively create a directory structure, look at the &quot;make_path&quot; function of the File::Path module.</p> </dd> 
<dt>msgctl ID,CMD,ARG</dt> 
<dd>Calls the System V IPC function <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2). You'll probably have to say  <pre>    use IPC::SysV;
    </pre> <p>first to get the correct constant definitions. If CMD is &quot;IPC_STAT&quot;, then ARG must be a variable that will hold the returned &quot;msqid_ds&quot; structure. Returns like &quot;ioctl&quot;: the undefined value for error, &quot;0 but true&quot; for zero, or the actual return value otherwise. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and &quot;IPC::Semaphore&quot;.</p> <p>Portability issues: &quot;msgctl&quot; in perlport.</p> </dd> 
<dt>msgget KEY,FLAGS</dt> 
<dd>Calls the System V IPC function <b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2). Returns the message queue id, or &quot;undef&quot; on error. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and &quot;IPC::Msg&quot;. <p>Portability issues: &quot;msgget&quot; in perlport.</p> </dd> 
<dt>msgrcv ID,VAR,SIZE,TYPE,FLAGS</dt> 
<dd>Calls the System V IPC function msgrcv to receive a message from message queue ID into variable VAR with a maximum message size of SIZE. Note that when a message is received, the message type as a native long integer will be the first thing in VAR, followed by the actual message. This packing may be opened with &quot;unpack(&quot;l! a*&quot;)&quot;. Taints the variable. Returns true if successful, false on error. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and &quot;IPC::Msg&quot;. <p>Portability issues: &quot;msgrcv&quot; in perlport.</p> </dd> 
<dt>msgsnd ID,MSG,FLAGS</dt> 
<dd>Calls the System V IPC function msgsnd to send the message MSG to the message queue ID. MSG must begin with the native long integer message type, followed by the message itself. This kind of packing can be achieved with &quot;pack(&quot;l! a*&quot;, $type, $message)&quot;. Returns true if successful, false on error. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and &quot;IPC::Msg&quot;. <p>Portability issues: &quot;msgsnd&quot; in perlport.</p> </dd> 
<dt>my VARLIST</dt> 
 
<dt>my TYPE VARLIST</dt> 
 
<dt>my VARLIST : ATTRS</dt> 
 
<dt>my TYPE VARLIST : ATTRS</dt> 
<dd>A &quot;my&quot; declares the listed variables to be local (lexically) to the enclosing block, file, or &quot;eval&quot;. If more than one variable is listed, the list must be placed in parentheses. <p>Note that with a parenthesised list, &quot;undef&quot; can be used as a dummy placeholder, for example to skip assignment of initial values:</p>  <pre>    my ( undef, $min, $hour ) = localtime;
    </pre> <p>Like &quot;state&quot;, &quot;local&quot;, and &quot;our&quot;, &quot;my&quot; can operate on a variable anywhere it appears in an expression (aside from interpolation in strings). The declaration will not apply to additional uses of the same variable until the next statement. This means additional uses of that variable within the same statement will act as they would have before that declaration occurred, or result in a strict 'vars' error, as appropriate.</p>  <pre>    package main;
    our $x = 2;
    foo($x, my $x = $x + 1, $x); # foo() receives (2, 3, 2)
    foo($x, $main::x);           # foo() receives (3, 2)
    </pre> <p>Redeclaring a variable in the same scope or statement will &quot;shadow&quot; the previous declaration, creating a new instance and preventing access to the previous one. This is usually undesired and, if warnings are enabled, will result in a warning in the &quot;shadow&quot; category.</p> <p>The exact semantics and interface of TYPE and ATTRS are still evolving. TYPE may be a bareword, a constant declared with &quot;use constant&quot;, or &quot;__PACKAGE__&quot;. It is currently bound to the use of the fields pragma, and attributes are handled using the attributes pragma, or starting from Perl 5.8.0 also via the Attribute::Handlers module. See &quot;Private Variables via <b>my()</b>&quot; in perlsub for details.</p> </dd> 
<dt>next LABEL</dt> 
 
<dt>next EXPR</dt> 
 
<dt>next</dt> 
<dd>The &quot;next&quot; command is like the &quot;continue&quot; statement in C; it starts the next iteration of the loop:  <pre>    LINE: while (&lt;STDIN&gt;) {
        next LINE if /^#/;  # discard comments
        #...
    }
    </pre> <p>Note that if there were a &quot;continue&quot; block on the above, it would get executed even on discarded lines. If LABEL is omitted, the command refers to the innermost enclosing loop. The &quot;next EXPR&quot; form, available as of Perl 5.18.0, allows a label name to be computed at run time, being otherwise identical to &quot;next LABEL&quot;.</p> <p>&quot;next&quot; cannot return a value from a block that typically returns a value, such as &quot;eval {}&quot;, &quot;sub {}&quot;, or &quot;do {}&quot;. It will perform its flow control behavior, which precludes any return value. It should not be used to exit a &quot;grep&quot; or &quot;map&quot; operation.</p> <p>Note that a block by itself is semantically identical to a loop that executes once. Thus &quot;next&quot; will exit such a block early.</p> <p>See also &quot;continue&quot; for an illustration of how &quot;last&quot;, &quot;next&quot;, and &quot;redo&quot; work.</p> <p>Unlike most named operators, this has the same precedence as assignment. It is also exempt from the looks-like-a-function rule, so &quot;next (&quot;foo&quot;).&quot;bar&quot;&quot; will cause &quot;bar&quot; to be part of the argument to &quot;next&quot;.</p> </dd> 
<dt>no MODULE VERSION LIST</dt> 
 
<dt>no MODULE VERSION</dt> 
 
<dt>no MODULE LIST</dt> 
 
<dt>no MODULE</dt> 
 
<dt>no VERSION</dt> 
<dd>See the &quot;use&quot; function, of which &quot;no&quot; is the opposite.</dd> 
<dt>oct EXPR</dt> 
 
<dt>oct</dt> 
<dd>Interprets EXPR as an octal string and returns the corresponding value. An octal string consists of octal digits and, as of Perl 5.33.5, an optional &quot;0o&quot; or &quot;o&quot; prefix. Each octal digit may be preceded by a single underscore, which will be ignored. (If EXPR happens to start off with &quot;0x&quot; or &quot;x&quot;, interprets it as a hex string. If EXPR starts off with &quot;0b&quot; or &quot;b&quot;, it is interpreted as a binary string. Leading whitespace is ignored in all three cases.) The following will handle decimal, binary, octal, and hex in standard Perl notation:  <pre>    $val = oct($val) if $val =~ /^0/;
    </pre> <p>If EXPR is omitted, uses $_. To go the other way (produce a number in octal), use &quot;sprintf&quot; or &quot;printf&quot;:</p>  <pre>    my $dec_perms = (stat(&quot;filename&quot;))[2] &amp; 07777;
    my $oct_perm_str = sprintf &quot;%o&quot;, $perms;
    </pre> <p>The &quot;oct&quot; function is commonly used when a string such as 644 needs to be converted into a file mode, for example. Although Perl automatically converts strings into numbers as needed, this automatic conversion assumes base 10.</p> <p>Leading white space is ignored without warning, as too are any trailing non-digits, such as a decimal point (&quot;oct&quot; only handles non-negative integers, not negative integers or floating point).</p> </dd> 
<dt>open FILEHANDLE,MODE,EXPR</dt> 
 
<dt>open FILEHANDLE,MODE,EXPR,LIST</dt> 
 
<dt>open FILEHANDLE,MODE,REFERENCE</dt> 
 
<dt>open FILEHANDLE,EXPR</dt> 
 
<dt>open FILEHANDLE</dt> 
<dd>Associates an internal FILEHANDLE with the external file specified by EXPR. That filehandle will subsequently allow you to perform I/O operations on that file, such as reading from it or writing to it. <p>Instead of a filename, you may specify an external command (plus an optional argument list) or a scalar reference, in order to open filehandles on commands or in-memory scalars, respectively.</p> <p>A thorough reference to &quot;open&quot; follows. For a gentler introduction to the basics of &quot;open&quot;, see also the perlopentut manual page.</p> </dd>
</dl> <dl> 
<dt>Working with files</dt> 
<dd>Most often, &quot;open&quot; gets invoked with three arguments: the required FILEHANDLE (usually an empty scalar variable), followed by MODE (usually a literal describing the I/O mode the filehandle will use), and then the filename that the new filehandle will refer to.</dd>
</dl> <dl> 
<dt>Simple examples</dt> 
<dd>Reading from a file:  <pre>    open(my $fh, &quot;&lt;&quot;, &quot;input.txt&quot;)
        or die &quot;Can't open &lt; input.txt: $!&quot;;
    # Process every line in input.txt
    while (my $line = readline($fh)) {
        #
        # ... do something interesting with $line here ...
        #
    }
    </pre> <p>or writing to one:</p>  <pre>    open(my $fh, &quot;&gt;&quot;, &quot;output.txt&quot;)
        or die &quot;Can't open &gt; output.txt: $!&quot;;
    print $fh &quot;This line gets printed into output.txt.\n&quot;;
    </pre> <p>For a summary of common filehandle operations such as these, see &quot;Files and I/O&quot; in perlintro.</p> </dd> 
<dt>About filehandles</dt> 
<dd>The first argument to &quot;open&quot;, labeled FILEHANDLE in this reference, is usually a scalar variable. (Exceptions exist, described in &quot;Other considerations&quot;, below.) If the call to &quot;open&quot; succeeds, then the expression provided as FILEHANDLE will get assigned an open <i>filehandle</i>. That filehandle provides an internal reference to the specified external file, conveniently stored in a Perl variable, and ready for I/O operations such as reading and writing.</dd> 
<dt>About modes</dt> 
<dd>When calling &quot;open&quot; with three or more arguments, the second argument -- labeled MODE here -- defines the <i>open mode</i>. MODE is usually a literal string comprising special characters that define the intended I/O role of the filehandle being created: whether it's read-only, or read-and-write, and so on. <p>If MODE is &quot;&lt;&quot;, the file is opened for input (read-only). If MODE is &quot;&gt;&quot;, the file is opened for output, with existing files first being truncated (&quot;clobbered&quot;) and nonexisting files newly created. If MODE is &quot;&gt;&gt;&quot;, the file is opened for appending, again being created if necessary.</p> <p>You can put a &quot;+&quot; in front of the &quot;&gt;&quot; or &quot;&lt;&quot; to indicate that you want both read and write access to the file; thus &quot;+&lt;&quot; is almost always preferred for read/write updates--the &quot;+&gt;&quot; mode would clobber the file first. You can't usually use either read-write mode for updating textfiles, since they have variable-length records. See the <b>-i</b> switch in perlrun for a better approach. The file is created with permissions of 0666 modified by the process's &quot;umask&quot; value.</p> <p>These various prefixes correspond to the <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) modes of &quot;r&quot;, &quot;r+&quot;, &quot;w&quot;, &quot;w+&quot;, &quot;a&quot;, and &quot;a+&quot;.</p> <p>More examples of different modes in action:</p>  <pre> # Open a file for concatenation
 open(my $log, &quot;&gt;&gt;&quot;, &quot;/usr/spool/news/twitlog&quot;)
     or warn &quot;Couldn't open log file; discarding input&quot;;
 # Open a file for reading and writing
 open(my $dbase, &quot;+&lt;&quot;, &quot;dbase.mine&quot;)
     or die &quot;Can't open 'dbase.mine' for update: $!&quot;;
    </pre> </dd> 
<dt>Checking the return value</dt> 
<dd>Open returns nonzero on success, the undefined value otherwise. If the &quot;open&quot; involved a pipe, the return value happens to be the pid of the subprocess. <p>When opening a file, it's seldom a good idea to continue if the request failed, so &quot;open&quot; is frequently used with &quot;die&quot;. Even if you want your code to do something other than &quot;die&quot; on a failed open, you should still always check the return value from opening a file.</p> </dd>
</dl> 
<dl> 
<dt>Specifying I/O layers in MODE</dt> 
<dd>You can use the three-argument form of open to specify I/O layers (sometimes referred to as &quot;disciplines&quot;) to apply to the new filehandle. These affect how the input and output are processed (see open and PerlIO for more details). For example:  <pre>    # loads PerlIO::encoding automatically
    open(my $fh, &quot;&lt;:encoding(UTF-8)&quot;, $filename)
        || die &quot;Can't open UTF-8 encoded $filename: $!&quot;;
    </pre> <p>This opens the UTF8-encoded file containing Unicode characters; see perluniintro. Note that if layers are specified in the three-argument form, then default layers stored in &quot;${^OPEN}&quot; (usually set by the open pragma or the switch &quot;-CioD&quot;) are ignored. Those layers will also be ignored if you specify a colon with no name following it. In that case the default layer for the operating system (:raw on Unix, :crlf on Windows) is used.</p> <p>On some systems (in general, DOS- and Windows-based systems) &quot;binmode&quot; is necessary when you're not working with a text file. For the sake of portability it is a good idea always to use it when appropriate, and never to use it when it isn't appropriate. Also, people can set their I/O to be by default UTF8-encoded Unicode, not bytes.</p> </dd> 
<dt>Using &quot;undef&quot; for temporary files</dt> 
<dd>As a special case the three-argument form with a read/write mode and the third argument being &quot;undef&quot;:  <pre>    open(my $tmp, &quot;+&gt;&quot;, undef) or die ...
    </pre> <p>opens a filehandle to a newly created empty anonymous temporary file. (This happens under any mode, which makes &quot;+&gt;&quot; the only useful and sensible mode to use.) You will need to &quot;seek&quot; to do the reading.</p> </dd> 
<dt>Opening a filehandle into an in-memory scalar</dt> 
<dd>You can open filehandles directly to Perl scalars instead of a file or other resource external to the program. To do so, provide a reference to that scalar as the third argument to &quot;open&quot;, like so:  <pre> open(my $memory, &quot;&gt;&quot;, \$var)
     or die &quot;Can't open memory file: $!&quot;;
 print $memory &quot;foo!\n&quot;;    # output will appear in $var
    </pre> <p>To (re)open &quot;STDOUT&quot; or &quot;STDERR&quot; as an in-memory file, close it first:</p>  <pre>    close STDOUT;
    open(STDOUT, &quot;&gt;&quot;, \$variable)
        or die &quot;Can't open STDOUT: $!&quot;;
    </pre> <p>The scalars for in-memory files are treated as octet strings: unless the file is being opened with truncation the scalar may not contain any code points over 0xFF.</p> <p>Opening in-memory files <i>can</i> fail for a variety of reasons. As with any other &quot;open&quot;, check the return value for success.</p> <p><i>Technical note</i>: This feature works only when Perl is built with PerlIO -- the default, except with older (pre-5.16) Perl installations that were configured to not include it (e.g. via &quot;Configure -Uuseperlio&quot;). You can see whether your Perl was built with PerlIO by running &quot;perl -V:useperlio&quot;. If it says 'define', you have PerlIO; otherwise you don't.</p> <p>See perliol for detailed info on PerlIO.</p> </dd> 
<dt>Opening a filehandle into a command</dt> 
<dd>If MODE is &quot;|-&quot;, then the filename is interpreted as a command to which output is to be piped, and if MODE is &quot;-|&quot;, the filename is interpreted as a command that pipes output to us. In the two-argument (and one-argument) form, one should replace dash (&quot;-&quot;) with the command. See &quot;Using <b>open()</b> for IPC&quot; in perlipc for more examples of this. (You are not allowed to &quot;open&quot; to a command that pipes both in <i>and</i> out, but see IPC::Open2, IPC::Open3, and &quot;Bidirectional Communication with Another Process&quot; in perlipc for alternatives.)  <pre> open(my $article_fh, &quot;-|&quot;, &quot;caesar &lt;$article&quot;)  # decrypt
                                                 # article
     or die &quot;Can't start caesar: $!&quot;;
 open(my $article_fh, &quot;caesar &lt;$article |&quot;)      # ditto
     or die &quot;Can't start caesar: $!&quot;;
 open(my $out_fh, &quot;|-&quot;, &quot;sort &gt;Tmp$$&quot;)    # $$ is our process id
     or die &quot;Can't start sort: $!&quot;;
    </pre> <p>In the form of pipe opens taking three or more arguments, if LIST is specified (extra arguments after the command name) then LIST becomes arguments to the command invoked if the platform supports it. The meaning of &quot;open&quot; with more than three arguments for non-pipe modes is not yet defined, but experimental &quot;layers&quot; may give extra LIST arguments meaning.</p> <p>If you open a pipe on the command &quot;-&quot; (that is, specify either &quot;|-&quot; or &quot;-|&quot; with the one- or two-argument forms of &quot;open&quot;), an implicit &quot;fork&quot; is done, so &quot;open&quot; returns twice: in the parent process it returns the pid of the child process, and in the child process it returns (a defined) 0. Use defined($pid) or &quot;//&quot; to determine whether the open was successful.</p> <p>For example, use either</p>  <pre>   my $child_pid = open(my $from_kid, &quot;-|&quot;)
        // die &quot;Can't fork: $!&quot;;
    </pre> <p>or</p>  <pre>   my $child_pid = open(my $to_kid,   &quot;|-&quot;)
        // die &quot;Can't fork: $!&quot;;
    </pre> <p>followed by</p>  <pre>    if ($child_pid) {
        # am the parent:
        # either write $to_kid or else read $from_kid
        ...
       waitpid $child_pid, 0;
    } else {
        # am the child; use STDIN/STDOUT normally
        ...
        exit;
    }
    </pre> <p>The filehandle behaves normally for the parent, but I/O to that filehandle is piped from/to the STDOUT/STDIN of the child process. In the child process, the filehandle isn't opened--I/O happens from/to the new STDOUT/STDIN. Typically this is used like the normal piped open when you want to exercise more control over just how the pipe command gets executed, such as when running setuid and you don't want to have to scan shell commands for metacharacters.</p> <p>The following blocks are more or less equivalent:</p>  <pre>    open(my $fh, &quot;|tr '[a-z]' '[A-Z]'&quot;);
    open(my $fh, &quot;|-&quot;, &quot;tr '[a-z]' '[A-Z]'&quot;);
    open(my $fh, &quot;|-&quot;) || exec 'tr', '[a-z]', '[A-Z]';
    open(my $fh, &quot;|-&quot;, &quot;tr&quot;, '[a-z]', '[A-Z]');
    open(my $fh, &quot;cat -n '$file'|&quot;);
    open(my $fh, &quot;-|&quot;, &quot;cat -n '$file'&quot;);
    open(my $fh, &quot;-|&quot;) || exec &quot;cat&quot;, &quot;-n&quot;, $file;
    open(my $fh, &quot;-|&quot;, &quot;cat&quot;, &quot;-n&quot;, $file);
    </pre> <p>The last two examples in each block show the pipe as &quot;list form&quot;, which is not yet supported on all platforms. (If your platform has a real &quot;fork&quot;, such as Linux and macOS, you can use the list form; it also works on Windows with Perl 5.22 or later.) You would want to use the list form of the pipe so you can pass literal arguments to the command without risk of the shell interpreting any shell metacharacters in them. However, this also bars you from opening pipes to commands that intentionally contain shell metacharacters, such as:</p>  <pre>    open(my $fh, &quot;|cat -n | expand -4 | lpr&quot;)
        || die &quot;Can't open pipeline to lpr: $!&quot;;
    </pre> <p>See &quot;Safe Pipe Opens&quot; in perlipc for more examples of this.</p> </dd> 
<dt>Duping filehandles</dt> 
<dd>You may also, in the Bourne shell tradition, specify an EXPR beginning with &quot;&gt;&amp;&quot;, in which case the rest of the string is interpreted as the name of a filehandle (or file descriptor, if numeric) to be duped (as in <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2)) and opened. You may use &quot;&amp;&quot; after &quot;&gt;&quot;, &quot;&gt;&gt;&quot;, &quot;&lt;&quot;, &quot;+&gt;&quot;, &quot;+&gt;&gt;&quot;, and &quot;+&lt;&quot;. The mode you specify should match the mode of the original filehandle. (Duping a filehandle does not take into account any existing contents of IO buffers.) If you use the three-argument form, then you can pass either a number, the name of a filehandle, or the normal &quot;reference to a glob&quot;. <p>Here is a script that saves, redirects, and restores &quot;STDOUT&quot; and &quot;STDERR&quot; using various methods:</p>  <pre>    #!/usr/bin/perl
    open(my $oldout, &quot;&gt;&amp;STDOUT&quot;)
        or die &quot;Can't dup STDOUT: $!&quot;;
    open(OLDERR,     &quot;&gt;&amp;&quot;, \*STDERR)
        or die &quot;Can't dup STDERR: $!&quot;;
    open(STDOUT, '&gt;', &quot;foo.out&quot;)
        or die &quot;Can't redirect STDOUT: $!&quot;;
    open(STDERR, &quot;&gt;&amp;STDOUT&quot;)
        or die &quot;Can't dup STDOUT: $!&quot;;
    select STDERR; $| = 1;  # make unbuffered
    select STDOUT; $| = 1;  # make unbuffered
    print STDOUT &quot;stdout 1\n&quot;;  # this works for
    print STDERR &quot;stderr 1\n&quot;;  # subprocesses too
    open(STDOUT, &quot;&gt;&amp;&quot;, $oldout)
        or die &quot;Can't dup \$oldout: $!&quot;;
    open(STDERR, &quot;&gt;&amp;OLDERR&quot;)
        or die &quot;Can't dup OLDERR: $!&quot;;
    print STDOUT &quot;stdout 2\n&quot;;
    print STDERR &quot;stderr 2\n&quot;;
    </pre> <p>If you specify '&lt;&amp;=X', where &quot;X&quot; is a file descriptor number or a filehandle, then Perl will do an equivalent of C's <b><a href="/docs/linux/man/3-fdopen/">fdopen</a></b>(3) of that file descriptor (and not call <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2)); this is more parsimonious of file descriptors. For example:</p>  <pre>    # open for input, reusing the fileno of $fd
    open(my $fh, &quot;&lt;&amp;=&quot;, $fd)
    </pre> <p>or</p>  <pre>    open(my $fh, &quot;&lt;&amp;=$fd&quot;)
    </pre> <p>or</p>  <pre>    # open for append, using the fileno of $oldfh
    open(my $fh, &quot;&gt;&gt;&amp;=&quot;, $oldfh)
    </pre> <p>Being parsimonious on filehandles is also useful (besides being parsimonious) for example when something is dependent on file descriptors, like for example locking using &quot;flock&quot;. If you do just &quot;open(my $A, &quot;&gt;&gt;&amp;&quot;, $B)&quot;, the filehandle $A will not have the same file descriptor as $B, and therefore flock($A) will not flock($B) nor vice versa. But with &quot;open(my $A, &quot;&gt;&gt;&amp;=&quot;, $B)&quot;, the filehandles will share the same underlying system file descriptor.</p> <p>Note that under Perls older than 5.8.0, Perl uses the standard C library's' <b><a href="/docs/linux/man/3-fdopen/">fdopen</a></b>(3) to implement the &quot;=&quot; functionality. On many Unix systems, <b><a href="/docs/linux/man/3-fdopen/">fdopen</a></b>(3) fails when file descriptors exceed a certain value, typically 255. For Perls 5.8.0 and later, PerlIO is (most often) the default.</p> </dd> 
<dt>Legacy usage</dt> 
<dd>This section describes ways to call &quot;open&quot; outside of best practices; you may encounter these uses in older code. Perl does not consider their use deprecated, exactly, but neither is it recommended in new code, for the sake of clarity and readability.</dd>
</dl> <dl> 
<dt>Specifying mode and filename as a single argument</dt> 
<dd>In the one- and two-argument forms of the call, the mode and filename should be concatenated (in that order), preferably separated by white space. You can--but shouldn't--omit the mode in these forms when that mode is &quot;&lt;&quot;. It is safe to use the two-argument form of &quot;open&quot; if the filename argument is a known literal.  <pre> open(my $dbase, &quot;+&lt;dbase.mine&quot;)          # ditto
     or die &quot;Can't open 'dbase.mine' for update: $!&quot;;
    </pre> <p>In the two-argument (and one-argument) form, opening &quot;&lt;-&quot; or &quot;-&quot; opens STDIN and opening &quot;&gt;-&quot; opens STDOUT.</p> <p>New code should favor the three-argument form of &quot;open&quot; over this older form. Declaring the mode and the filename as two distinct arguments avoids any confusion between the two.</p> </dd> 
<dt>Assigning a filehandle to a bareword</dt> 
<dd>An older style is to use a bareword as the filehandle, as  <pre>    open(FH, &quot;&lt;&quot;, &quot;input.txt&quot;)
       or die &quot;Can't open &lt; input.txt: $!&quot;;
    </pre> <p>Then you can use &quot;FH&quot; as the filehandle, in &quot;close FH&quot; and &quot;&lt;FH&gt;&quot; and so on. Note that it's a global variable, so this form is not recommended when dealing with filehandles other than Perl's built-in ones (e.g. STDOUT and STDIN). In fact, using a bareword for the filehandle is an error when the &quot;bareword_filehandles&quot; feature has been disabled. This feature is disabled automatically when in the scope of &quot;use v5.36.0&quot; or later.</p> </dd> 
<dt>Calling &quot;open&quot; with one argument via global variables</dt> 
<dd>As a shortcut, a one-argument call takes the filename from the global scalar variable of the same name as the bareword filehandle:  <pre>    $ARTICLE = 100;
    open(ARTICLE)
        or die &quot;Can't find article $ARTICLE: $!\n&quot;;
    </pre> <p>Here $ARTICLE must be a global scalar variable in the same package as the filehandle - not one declared with &quot;my&quot; or &quot;state&quot;.</p> </dd>
</dl> 
<dl> 
<dt>Other considerations</dt> 

</dl> <dl> 
<dt>Automatic filehandle closure</dt> 
<dd>The filehandle will be closed when its reference count reaches zero. If it is a lexically scoped variable declared with &quot;my&quot;, that usually means the end of the enclosing scope. However, this automatic close does not check for errors, so it is better to explicitly close filehandles, especially those used for writing:  <pre>    close($handle)
       || warn &quot;close failed: $!&quot;;
    </pre> </dd> 
<dt>Automatic pipe flushing</dt> 
<dd>Perl will attempt to flush all files opened for output before any operation that may do a fork, but this may not be supported on some platforms (see perlport). To be safe, you may need to set $| ($AUTOFLUSH in English) or call the &quot;autoflush&quot; method of &quot;IO::Handle&quot; on any open handles. <p>On systems that support a close-on-exec flag on files, the flag will be set for the newly opened file descriptor as determined by the value of $^F. See &quot;$^F&quot; in perlvar.</p> <p>Closing any piped filehandle causes the parent process to wait for the child to finish, then returns the status value in $? and &quot;${^CHILD_ERROR_NATIVE}&quot;.</p> </dd> 
<dt>Direct versus by-reference assignment of filehandles</dt> 
<dd>If FILEHANDLE -- the first argument in a call to &quot;open&quot; -- is an undefined scalar variable (or array or hash element), a new filehandle is autovivified, meaning that the variable is assigned a reference to a newly allocated anonymous filehandle. Otherwise if FILEHANDLE is an expression, its value is the real filehandle. (This is considered a symbolic reference, so &quot;use strict &quot;refs&quot;&quot; should <i>not</i> be in effect.)</dd> 
<dt>Whitespace and special characters in the filename argument</dt> 
<dd>The filename passed to the one- and two-argument forms of &quot;open&quot; will have leading and trailing whitespace deleted and normal redirection characters honored. This property, known as &quot;magic open&quot;, can often be used to good effect. A user could specify a filename of <i>&quot;rsh cat file |&quot;</i>, or you could change certain filenames as needed:  <pre>    $filename =~ s/(.*\.gz)\s*$/gzip -dc &lt; $1|/;
    open(my $fh, $filename)
        or die &quot;Can't open $filename: $!&quot;;
    </pre> <p>Use the three-argument form to open a file with arbitrary weird characters in it,</p>  <pre>    open(my $fh, &quot;&lt;&quot;, $file)
        || die &quot;Can't open $file: $!&quot;;
    </pre> <p>otherwise it's necessary to protect any leading and trailing whitespace:</p>  <pre>    $file =~ s#^(\s)#./$1#;
    open(my $fh, &quot;&lt; $file\0&quot;)
        || die &quot;Can't open $file: $!&quot;;
    </pre> <p>(this may not work on some bizarre filesystems). One should conscientiously choose between the <i>magic</i> and <i>three-argument</i> form of &quot;open&quot;:</p>  <pre>    open(my $in, $ARGV[0]) || die &quot;Can't open $ARGV[0]: $!&quot;;
    </pre> <p>will allow the user to specify an argument of the form &quot;rsh cat file |&quot;, but will not work on a filename that happens to have a trailing space, while</p>  <pre>    open(my $in, &quot;&lt;&quot;, $ARGV[0])
        || die &quot;Can't open $ARGV[0]: $!&quot;;
    </pre> <p>will have exactly the opposite restrictions. (However, some shells support the syntax &quot;perl your_program.pl &lt;( rsh cat file )&quot;, which produces a filename that can be opened normally.)</p> </dd> 
<dt>Invoking C-style &quot;open&quot;</dt> 
<dd>If you want a &quot;real&quot; C <b><a href="/docs/linux/man/2-open/">open</a></b>(2), then you should use the &quot;sysopen&quot; function, which involves no such magic (but uses different filemodes than Perl &quot;open&quot;, which corresponds to C <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3)). This is another way to protect your filenames from interpretation. For example:  <pre>    use IO::Handle;
    sysopen(my $fh, $path, O_RDWR|O_CREAT|O_EXCL)
        or die &quot;Can't open $path: $!&quot;;
    $fh-&gt;autoflush(1);
    print $fh &quot;stuff $$\n&quot;;
    seek($fh, 0, 0);
    print &quot;File contains: &quot;, readline($fh);
    </pre> <p>See &quot;seek&quot; for some details about mixing reading and writing.</p> </dd> 
<dt>Portability issues</dt> 
<dd>See &quot;open&quot; in perlport.</dd>
</dl>  
<dl> 
<dt>opendir DIRHANDLE,EXPR</dt> 
<dd>Opens a directory named EXPR for processing by &quot;readdir&quot;, &quot;telldir&quot;, &quot;seekdir&quot;, &quot;rewinddir&quot;, and &quot;closedir&quot;. Returns true if successful. DIRHANDLE may be an expression whose value can be used as an indirect dirhandle, usually the real dirhandle name. If DIRHANDLE is an undefined scalar variable (or array or hash element), the variable is assigned a reference to a new anonymous dirhandle; that is, it's autovivified. Dirhandles are the same objects as filehandles; an I/O object can only be open as one of these handle types at once. <p>See the example at &quot;readdir&quot;.</p> </dd> 
<dt>ord EXPR</dt> 
 
<dt>ord</dt> 
<dd>Returns the code point of the first character of EXPR. If EXPR is an empty string, returns 0. If EXPR is omitted, uses $_. (Note <i>character</i>, not byte.) <p>For the reverse, see &quot;chr&quot;. See perlunicode for more about Unicode.</p> </dd> 
<dt>our VARLIST</dt> 
 
<dt>our TYPE VARLIST</dt> 
 
<dt>our VARLIST : ATTRS</dt> 
 
<dt>our TYPE VARLIST : ATTRS</dt> 
<dd>&quot;our&quot; makes a lexical alias to a package (i.e. global) variable of the same name in the current package for use within the current lexical scope. <p>&quot;our&quot; has the same scoping rules as &quot;my&quot; or &quot;state&quot;, meaning that it is only valid within a lexical scope. Unlike &quot;my&quot; and &quot;state&quot;, which both declare new (lexical) variables, &quot;our&quot; only creates an alias to an existing variable: a package variable of the same name.</p> <p>This means that when &quot;use strict 'vars'&quot; is in effect, &quot;our&quot; lets you use a package variable without qualifying it with the package name, but only within the lexical scope of the &quot;our&quot; declaration. This applies immediately--even within the same statement.</p>  <pre>    package Foo;
    use v5.36;  # which implies &quot;use strict;&quot;
    $Foo::foo = 23;
    {
        our $foo;   # alias to $Foo::foo
        print $foo; # prints 23
    }
    print $Foo::foo; # prints 23
    print $foo; # ERROR: requires explicit package name
    </pre> <p>This works even if the package variable has not been used before, as package variables spring into existence when first used.</p>  <pre>    package Foo;
    use v5.36;
    our $foo = 23;   # just like $Foo::foo = 23
    print $Foo::foo; # prints 23
    </pre> <p>Because the variable becomes legal immediately under &quot;use strict 'vars'&quot;, so long as there is no variable with that name already in scope, you can then reference the package variable again even within the same statement.</p>  <pre>    package Foo;
    use v5.36;
    my  $foo = $foo; # error, undeclared $foo on right-hand side
    our $foo = $foo; # no errors
    </pre> <p>If more than one variable is listed, the list must be placed in parentheses.</p>  <pre>    our($bar, $baz);
    </pre> <p>Like &quot;my&quot;, &quot;state&quot;, and &quot;local&quot;, &quot;our&quot; can operate on a variable anywhere it appears in an expression (aside from interpolation in strings). The declaration will not apply to additional uses of the same variable until the next statement. This means additional uses of that variable within the same statement will act as they would have before that declaration occurred, with the exception that it will still satisfy strict 'vars' and interpret that variable as the newly aliased package variable if it was not yet declared in that scope.</p>  <pre>    package main;
    my $x = 2;
    foo($x, our $x = $x + 1, $x); # foo() receives (2, 3, 2)
    foo($x, our $z = 5, $z);      # foo() receives (3, 5, 5)
    </pre> <p>An &quot;our&quot; declaration declares an alias for a package variable that will be visible across its entire lexical scope, even across package boundaries. The package in which the variable is entered is determined at the point of the declaration, not at the point of use. This means the following behavior holds:</p>  <pre>    package Foo;
    our $bar;      # declares $Foo::bar for rest of lexical scope
    $bar = 20;
    package Bar;
    print $bar;    # prints 20, as it refers to $Foo::bar
    </pre> <p>Multiple &quot;our&quot; declarations with the same name in the same lexical scope are allowed if they are in different packages. If they happen to be in the same package, Perl will emit warnings if you have asked for them, just like multiple &quot;my&quot; declarations. Unlike a second &quot;my&quot; declaration, which will bind the name to a fresh variable, a second &quot;our&quot; declaration in the same package, in the same scope, is merely redundant.</p>  <pre>    use warnings;
    package Foo;
    our $bar;      # declares $Foo::bar for rest of lexical scope
    $bar = 20;
    package Bar;
    our $bar = 30; # declares $Bar::bar for rest of lexical scope
    print $bar;    # prints 30
    our $bar;      # emits warning but has no other effect
    print $bar;    # still prints 30
    </pre> <p>An &quot;our&quot; declaration may also have a list of attributes associated with it.</p> <p>The exact semantics and interface of TYPE and ATTRS are still evolving. TYPE is currently bound to the use of the fields pragma, and attributes are handled using the attributes pragma, or, starting from Perl 5.8.0, also via the Attribute::Handlers module. See &quot;Private Variables via <b>my()</b>&quot; in perlsub for details.</p> <p>Note that with a parenthesised list, &quot;undef&quot; can be used as a dummy placeholder, for example to skip assignment of initial values:</p>  <pre>    our ( undef, $min, $hour ) = localtime;
    </pre> <p>&quot;our&quot; creates a lexically scoped alias to the package variable of the same name, and as such differs from &quot;use vars&quot;, which allows use of an unqualified name <i>only</i> within the affected package, without consideration for scopes.</p> </dd> 
<dt>pack TEMPLATE,LIST</dt> 
<dd>Takes a LIST of values and converts it into a string using the rules given by the TEMPLATE. The resulting string is the concatenation of the converted values. Typically, each converted value looks like its machine-level representation. For example, on 32-bit machines an integer may be represented by a sequence of 4 bytes, which will in Perl be presented as a string that's 4 characters long. <p>See perlpacktut for an introduction to this function.</p> <p>The TEMPLATE is a sequence of characters that give the order and type of values, as follows:</p>  <pre>    a  A string with arbitrary binary data, will be null padded.
    A  A text (ASCII) string, will be space padded.
    Z  A null-terminated (ASCIZ) string, will be null padded.
    b  A bit string (ascending bit order inside each byte,
       like vec()).
    B  A bit string (descending bit order inside each byte).
    h  A hex string (low nybble first).
    H  A hex string (high nybble first).
    c  A signed char (8-bit) value.
    C  An unsigned char (octet) value.
    W  An unsigned char value (can be greater than 255).
    s  A signed short (16-bit) value.
    S  An unsigned short value.
    l  A signed long (32-bit) value.
    L  An unsigned long value.
    q  A signed quad (64-bit) value.
    Q  An unsigned quad value.
         (Quads are available only if your system supports 64-bit
          integer values _and_ if Perl has been compiled to support
          those.  Raises an exception otherwise.)
    i  A signed integer value.
    I  An unsigned integer value.
         (This 'integer' is _at_least_ 32 bits wide.  Its exact
          size depends on what a local C compiler calls 'int'.)
    n  An unsigned short (16-bit) in &quot;network&quot; (big-endian) order.
    N  An unsigned long (32-bit) in &quot;network&quot; (big-endian) order.
    v  An unsigned short (16-bit) in &quot;VAX&quot; (little-endian) order.
    V  An unsigned long (32-bit) in &quot;VAX&quot; (little-endian) order.
    j  A Perl internal signed integer value (IV).
    J  A Perl internal unsigned integer value (UV).
    f  A single-precision float in native format.
    d  A double-precision float in native format.
    F  A Perl internal floating-point value (NV) in native format
    D  A float of long-double precision in native format.
         (Long doubles are available only if your system supports
          long double values. Raises an exception otherwise.
          Note that there are different long double formats.)
    p  A pointer to a null-terminated string.
    P  A pointer to a structure (fixed-length string).
    u  A uuencoded string.
    U  A Unicode character number.  Encodes to a character in char-
       acter mode and UTF-8 (or UTF-EBCDIC in EBCDIC platforms) in
       byte mode.  Also on EBCDIC platforms, the character number will
       be the native EBCDIC value for character numbers below 256.
       This allows most programs using this feature to not have to
       care which type of platform they are running on.
    w  A BER compressed integer (not an ASN.1 BER, see perlpacktut
       for details).  Its bytes represent an unsigned integer in
       base 128, most significant digit first, with as few digits
       as possible.  Bit eight (the high bit) is set on each byte
       except the last.
    x  A null byte (a.k.a. ASCII NUL, &quot;\000&quot;, chr(0))
    X  Back up a byte.
    @  Null-fill or truncate to absolute position, counted from the
       start of the innermost ()-group.
    .  Null-fill or truncate to absolute position specified by
       the value.
    (  Start of a ()-group.
    </pre> <p>One or more modifiers below may optionally follow certain letters in the TEMPLATE (the second column lists letters for which the modifier is valid):</p>  <pre>    !   sSlLiI     Forces native (short, long, int) sizes instead
                   of fixed (16-/32-bit) sizes.
    !   xX         Make x and X act as alignment commands.
    !   nNvV       Treat integers as signed instead of unsigned.
    !   @.         Specify position as byte offset in the internal
                   representation of the packed string.  Efficient
                   but dangerous.
    &gt;   sSiIlLqQ   Force big-endian byte-order on the type.
        jJfFdDpP   (The &quot;big end&quot; touches the construct.)
    &lt;   sSiIlLqQ   Force little-endian byte-order on the type.
        jJfFdDpP   (The &quot;little end&quot; touches the construct.)
    </pre> <p>The &quot;&gt;&quot; and &quot;&lt;&quot; modifiers can also be used on &quot;()&quot; groups to force a particular byte-order on all components in that group, including all its subgroups.</p> <p>The following rules apply:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Each letter may optionally be followed by a number indicating the repeat count. A numeric repeat count may optionally be enclosed in brackets, as in &quot;pack(&quot;C[80]&quot;, @arr)&quot;. The repeat count gobbles that many values from the LIST when used with all format types other than &quot;a&quot;, &quot;A&quot;, &quot;Z&quot;, &quot;b&quot;, &quot;B&quot;, &quot;h&quot;, &quot;H&quot;, &quot;@&quot;, &quot;.&quot;, &quot;x&quot;, &quot;X&quot;, and &quot;P&quot;, where it means something else, described below. Supplying a &quot;*&quot; for the repeat count instead of a number means to use however many items are left, except for:</dd>
</dl> <ul> <li>&quot;@&quot;, &quot;x&quot;, and &quot;X&quot;, where it is equivalent to 0.</li> <li>&lt;.&gt;, where it means relative to the start of the string.</li> <li>&quot;u&quot;, where it is equivalent to 1 (or 45, which here is equivalent).</li>
</ul> <p>One can replace a numeric repeat count with a template letter enclosed in brackets to use the packed byte length of the bracketed template for the repeat count.</p>
<p>For example, the template &quot;x[L]&quot; skips as many bytes as in a packed long, and the template &quot;$t X[$t] $t&quot; unpacks twice whatever $t (when variable-expanded) unpacks. If the template in brackets contains alignment commands (such as &quot;x![d]&quot;), its packed length is calculated as if the start of the template had the maximal possible alignment.</p>
<p>When used with &quot;Z&quot;, a &quot;*&quot; as the repeat count is guaranteed to add a trailing null byte, so the resulting string is always one byte longer than the byte length of the item itself.</p>
<p>When used with &quot;@&quot;, the repeat count represents an offset from the start of the innermost &quot;()&quot; group.</p>
<p>When used with &quot;.&quot;, the repeat count determines the starting position to calculate the value offset as follows:</p>
<ul> <li>If the repeat count is 0, it's relative to the current position.</li> <li>If the repeat count is &quot;*&quot;, the offset is relative to the start of the packed string.</li> <li>And if it's an integer <i>n</i>, the offset is relative to the start of the <i>n</i>th innermost &quot;( )&quot; group, or to the start of the string if <i>n</i> is bigger then the group level.</li>
</ul> <p>The repeat count for &quot;u&quot; is interpreted as the maximal number of bytes to encode per line of output, with 0, 1 and 2 replaced by 45. The repeat count should not be more than 65.</p> <ul> <li>The &quot;a&quot;, &quot;A&quot;, and &quot;Z&quot; types gobble just one value, but pack it as a string of length count, padding with nulls or spaces as needed. When unpacking, &quot;A&quot; strips trailing whitespace and nulls, &quot;Z&quot; strips everything after the first null, and &quot;a&quot; returns data with no stripping at all. <p>If the value to pack is too long, the result is truncated. If it's too long and an explicit count is provided, &quot;Z&quot; packs only &quot;$count-1&quot; bytes, followed by a null byte. Thus &quot;Z&quot; always packs a trailing null, except when the count is 0.</p> </li> <li>Likewise, the &quot;b&quot; and &quot;B&quot; formats pack a string that's that many bits long. Each such format generates 1 bit of the result. These are typically followed by a repeat count like &quot;B8&quot; or &quot;B64&quot;. <p>Each result bit is based on the least-significant bit of the corresponding input character, i.e., on &quot;ord($char)%2&quot;. In particular, characters &quot;0&quot; and &quot;1&quot; generate bits 0 and 1, as do characters &quot;\000&quot; and &quot;\001&quot;.</p> <p>Starting from the beginning of the input string, each 8-tuple of characters is converted to 1 character of output. With format &quot;b&quot;, the first character of the 8-tuple determines the least-significant bit of a character; with format &quot;B&quot;, it determines the most-significant bit of a character.</p> <p>If the length of the input string is not evenly divisible by 8, the remainder is packed as if the input string were padded by null characters at the end. Similarly during unpacking, &quot;extra&quot; bits are ignored.</p> <p>If the input string is longer than needed, remaining characters are ignored.</p> <p>A &quot;*&quot; for the repeat count uses all characters of the input field. On unpacking, bits are converted to a string of 0s and 1s.</p> </li> <li>The &quot;h&quot; and &quot;H&quot; formats pack a string that many nybbles (4-bit groups, representable as hexadecimal digits, &quot;0&quot;..&quot;9&quot; &quot;a&quot;..&quot;f&quot;) long. <p>For each such format, &quot;pack&quot; generates 4 bits of result. With non-alphabetical characters, the result is based on the 4 least-significant bits of the input character, i.e., on &quot;ord($char)%16&quot;. In particular, characters &quot;0&quot; and &quot;1&quot; generate nybbles 0 and 1, as do bytes &quot;\000&quot; and &quot;\001&quot;. For characters &quot;a&quot;..&quot;f&quot; and &quot;A&quot;..&quot;F&quot;, the result is compatible with the usual hexadecimal digits, so that &quot;a&quot; and &quot;A&quot; both generate the nybble &quot;0xA==10&quot;. Use only these specific hex characters with this format.</p> <p>Starting from the beginning of the template to &quot;pack&quot;, each pair of characters is converted to 1 character of output. With format &quot;h&quot;, the first character of the pair determines the least-significant nybble of the output character; with format &quot;H&quot;, it determines the most-significant nybble.</p> <p>If the length of the input string is not even, it behaves as if padded by a null character at the end. Similarly, &quot;extra&quot; nybbles are ignored during unpacking.</p> <p>If the input string is longer than needed, extra characters are ignored.</p> <p>A &quot;*&quot; for the repeat count uses all characters of the input field. For &quot;unpack&quot;, nybbles are converted to a string of hexadecimal digits.</p> </li> <li>The &quot;p&quot; format packs a pointer to a null-terminated string. You are responsible for ensuring that the string is not a temporary value, as that could potentially get deallocated before you got around to using the packed result. The &quot;P&quot; format packs a pointer to a structure of the size indicated by the length. A null pointer is created if the corresponding value for &quot;p&quot; or &quot;P&quot; is &quot;undef&quot;; similarly with &quot;unpack&quot;, where a null pointer unpacks into &quot;undef&quot;. <p>If your system has a strange pointer size--meaning a pointer is neither as big as an int nor as big as a long--it may not be possible to pack or unpack pointers in big- or little-endian byte order. Attempting to do so raises an exception.</p> </li> <li>The &quot;/&quot; template character allows packing and unpacking of a sequence of items where the packed structure contains a packed item count followed by the packed items themselves. This is useful when the structure you're unpacking has encoded the sizes or repeat counts for some of its fields within the structure itself as separate fields. <p>For &quot;pack&quot;, you write <i>length-item</i>&quot;/&quot;<i>sequence-item</i>, and the <i>length-item</i> describes how the length value is packed. Formats likely to be of most use are integer-packing ones like &quot;n&quot; for Java strings, &quot;w&quot; for ASN.1 or SNMP, and &quot;N&quot; for Sun XDR.</p> <p>For &quot;pack&quot;, <i>sequence-item</i> may have a repeat count, in which case the minimum of that and the number of available items is used as the argument for <i>length-item</i>. If it has no repeat count or uses a '*', the number of available items is used.</p> <p>For &quot;unpack&quot;, an internal stack of integer arguments unpacked so far is used. You write &quot;/&quot;<i>sequence-item</i> and the repeat count is obtained by popping off the last element from the stack. The <i>sequence-item</i> must not have a repeat count.</p> <p>If <i>sequence-item</i> refers to a string type (&quot;A&quot;, &quot;a&quot;, or &quot;Z&quot;), the <i>length-item</i> is the string length, not the number of strings. With an explicit repeat count for pack, the packed string is adjusted to that length. For example:</p>  <pre>    This code:                              gives this result:
    unpack(&quot;W/a&quot;, &quot;\004Gurusamy&quot;)           (&quot;Guru&quot;)
    unpack(&quot;a3/A A*&quot;, &quot;007 Bond  J &quot;)       (&quot; Bond&quot;, &quot;J&quot;)
    unpack(&quot;a3 x2 /A A*&quot;, &quot;007: Bond, J.&quot;)  (&quot;Bond, J&quot;, &quot;.&quot;)
    pack(&quot;n/a* w/a&quot;, &quot;hi,&quot;, &quot;world&quot;)        &quot;\000\003hi,\005world&quot;
    pack(&quot;a/W2&quot;, ord(&quot;a&quot;) .. ord(&quot;z&quot;))      &quot;2ab&quot;
    </pre> <p>The <i>length-item</i> is not returned explicitly from &quot;unpack&quot;.</p> <p>Supplying a count to the <i>length-item</i> format letter is only useful with &quot;A&quot;, &quot;a&quot;, or &quot;Z&quot;. Packing with a <i>length-item</i> of &quot;a&quot; or &quot;Z&quot; may introduce &quot;\000&quot; characters, which Perl does not regard as legal in numeric strings.</p> </li> <li>The integer types &quot;s&quot;, &quot;S&quot;, &quot;l&quot;, and &quot;L&quot; may be followed by a &quot;!&quot; modifier to specify native shorts or longs. As shown in the example above, a bare &quot;l&quot; means exactly 32 bits, although the native &quot;long&quot; as seen by the local C compiler may be larger. This is mainly an issue on 64-bit platforms. You can see whether using &quot;!&quot; makes any difference this way:  <pre>    printf &quot;format s is %d, s! is %d\n&quot;,
        length pack(&quot;s&quot;), length pack(&quot;s!&quot;);
    printf &quot;format l is %d, l! is %d\n&quot;,
        length pack(&quot;l&quot;), length pack(&quot;l!&quot;);
    </pre> <p>&quot;i!&quot; and &quot;I!&quot; are also allowed, but only for completeness' sake: they are identical to &quot;i&quot; and &quot;I&quot;.</p> <p>The actual sizes (in bytes) of native shorts, ints, longs, and long longs on the platform where Perl was built are also available from the command line:</p>  <pre>    $ perl -V:{short,int,long{,long}}size
    shortsize='2';
    intsize='4';
    longsize='4';
    longlongsize='8';
    </pre> <p>or programmatically via the &quot;Config&quot; module:</p>  <pre>    use Config;
    print $Config{shortsize},    &quot;\n&quot;;
    print $Config{intsize},      &quot;\n&quot;;
    print $Config{longsize},     &quot;\n&quot;;
    print $Config{longlongsize}, &quot;\n&quot;;
    </pre> <p>$Config{longlongsize} is undefined on systems without long long support.</p> </li> <li>The integer formats &quot;s&quot;, &quot;S&quot;, &quot;i&quot;, &quot;I&quot;, &quot;l&quot;, &quot;L&quot;, &quot;j&quot;, and &quot;J&quot; are inherently non-portable between processors and operating systems because they obey native byteorder and endianness. For example, a 4-byte integer 0x12345678 (305419896 decimal) would be ordered natively (arranged in and handled by the CPU registers) into bytes as  <pre>    0x12 0x34 0x56 0x78  # big-endian
    0x78 0x56 0x34 0x12  # little-endian
    </pre> <p>Basically, Intel and VAX CPUs are little-endian, while everybody else, including Motorola m68k/88k, PPC, Sparc, HP PA, Power, and Cray, are big-endian. Alpha and MIPS can be either: Digital/Compaq uses (well, used) them in little-endian mode, but SGI/Cray uses them in big-endian mode.</p> <p>The names <i>big-endian</i> and <i>little-endian</i> are comic references to the egg-eating habits of the little-endian Lilliputians and the big-endian Blefuscudians from the classic Jonathan Swift satire, <i>Gulliver's Travels</i>. This entered computer lingo via the paper &quot;On Holy Wars and a Plea for Peace&quot; by Danny Cohen, USC/ISI IEN 137, April 1, 1980.</p> <p>Some systems may have even weirder byte orders such as</p>  <pre>    0x56 0x78 0x12 0x34
    0x34 0x12 0x78 0x56
    </pre> <p>These are called mid-endian, middle-endian, mixed-endian, or just weird.</p> <p>You can determine your system endianness with this incantation:</p>  <pre>    printf(&quot;%#02x &quot;, $_) for unpack(&quot;W*&quot;, pack(&quot;L&quot;, 0x12345678));
    </pre> <p>The byteorder on the platform where Perl was built is also available via Config:</p>  <pre>    use Config;
    print &quot;$Config{byteorder}\n&quot;;
    </pre> <p>or from the command line:</p>  <pre>    $ perl -V:byteorder
    </pre> <p>Byteorders &quot;1234&quot; and &quot;12345678&quot; are little-endian; &quot;4321&quot; and &quot;87654321&quot; are big-endian. Systems with multiarchitecture binaries will have &quot;ffff&quot;, signifying that static information doesn't work, one must use runtime probing.</p> <p>For portably packed integers, either use the formats &quot;n&quot;, &quot;N&quot;, &quot;v&quot;, and &quot;V&quot; or else use the &quot;&gt;&quot; and &quot;&lt;&quot; modifiers described immediately below. See also perlport.</p> </li> <li>Also floating point numbers have endianness. Usually (but not always) this agrees with the integer endianness. Even though most platforms these days use the IEEE 754 binary format, there are differences, especially if the long doubles are involved. You can see the &quot;Config&quot; variables &quot;doublekind&quot; and &quot;longdblkind&quot; (also &quot;doublesize&quot;, &quot;longdblsize&quot;): the &quot;kind&quot; values are enums, unlike &quot;byteorder&quot;. <p>Portability-wise the best option is probably to keep to the IEEE 754 64-bit doubles, and of agreed-upon endianness. Another possibility is the &quot;%a&quot;) format of &quot;printf&quot;.</p> </li> <li>Starting with Perl 5.10.0, integer and floating-point formats, along with the &quot;p&quot; and &quot;P&quot; formats and &quot;()&quot; groups, may all be followed by the &quot;&gt;&quot; or &quot;&lt;&quot; endianness modifiers to respectively enforce big- or little-endian byte-order. These modifiers are especially useful given how &quot;n&quot;, &quot;N&quot;, &quot;v&quot;, and &quot;V&quot; don't cover signed integers, 64-bit integers, or floating-point values. <p>Here are some concerns to keep in mind when using an endianness modifier:</p> </li>
</ul> <ul> <li>Exchanging signed integers between different platforms works only when all platforms store them in the same format. Most platforms store signed integers in two's-complement notation, so usually this is not an issue.</li> <li>The &quot;&gt;&quot; or &quot;&lt;&quot; modifiers can only be used on floating-point formats on big- or little-endian machines. Otherwise, attempting to use them raises an exception.</li> <li>Forcing big- or little-endian byte-order on floating-point values for data exchange can work only if all platforms use the same binary representation such as IEEE floating-point. Even if all platforms are using IEEE, there may still be subtle differences. Being able to use &quot;&gt;&quot; or &quot;&lt;&quot; on floating-point values can be useful, but also dangerous if you don't know exactly what you're doing. It is not a general way to portably store floating-point values.</li> <li>When using &quot;&gt;&quot; or &quot;&lt;&quot; on a &quot;()&quot; group, this affects all types inside the group that accept byte-order modifiers, including all subgroups. It is silently ignored for all other types. You are not allowed to override the byte-order within a group that already has a byte-order modifier suffix.</li>
</ul> 
<ul> <li>Real numbers (floats and doubles) are in native machine format only. Due to the multiplicity of floating-point formats and the lack of a standard &quot;network&quot; representation for them, no facility for interchange has been made. This means that packed floating-point data written on one machine may not be readable on another, even if both use IEEE floating-point arithmetic (because the endianness of the memory representation is not part of the IEEE spec). See also perlport. <p>If you know <i>exactly</i> what you're doing, you can use the &quot;&gt;&quot; or &quot;&lt;&quot; modifiers to force big- or little-endian byte-order on floating-point values.</p> <p>Because Perl uses doubles (or long doubles, if configured) internally for all numeric calculation, converting from double into float and thence to double again loses precision, so &quot;unpack(&quot;f&quot;, pack(&quot;f&quot;, $foo)&quot;) will not in general equal $foo.</p> </li> <li>Pack and unpack can operate in two modes: character mode (&quot;C0&quot; mode) where the packed string is processed per character, and UTF-8 byte mode (&quot;U0&quot; mode) where the packed string is processed in its UTF-8-encoded Unicode form on a byte-by-byte basis. Character mode is the default unless the format string starts with &quot;U&quot;. You can always switch mode mid-format with an explicit &quot;C0&quot; or &quot;U0&quot; in the format. This mode remains in effect until the next mode change, or until the end of the &quot;()&quot; group it (directly) applies to. <p>Using &quot;C0&quot; to get Unicode characters while using &quot;U0&quot; to get <i>non</i>-Unicode bytes is not necessarily obvious. Probably only the first of these is what you want:</p>  <pre>    $ perl -CS -E 'say &quot;\x{3B1}\x{3C9}&quot;' |
      perl -CS -ne 'printf &quot;%v04X\n&quot;, $_ for unpack(&quot;C0A*&quot;, $_)'
    03B1.03C9
    $ perl -CS -E 'say &quot;\x{3B1}\x{3C9}&quot;' |
      perl -CS -ne 'printf &quot;%v02X\n&quot;, $_ for unpack(&quot;U0A*&quot;, $_)'
    CE.B1.CF.89
    $ perl -CS -E 'say &quot;\x{3B1}\x{3C9}&quot;' |
      perl -C0 -ne 'printf &quot;%v02X\n&quot;, $_ for unpack(&quot;C0A*&quot;, $_)'
    CE.B1.CF.89
    $ perl -CS -E 'say &quot;\x{3B1}\x{3C9}&quot;' |
      perl -C0 -ne 'printf &quot;%v02X\n&quot;, $_ for unpack(&quot;U0A*&quot;, $_)'
    C3.8E.C2.B1.C3.8F.C2.89
    </pre> <p>Those examples also illustrate that you should not try to use &quot;pack&quot;/&quot;unpack&quot; as a substitute for the Encode module.</p> </li> <li>You must yourself do any alignment or padding by inserting, for example, enough &quot;x&quot;es while packing. There is no way for &quot;pack&quot; and &quot;unpack&quot; to know where characters are going to or coming from, so they handle their output and input as flat sequences of characters.</li> <li>A &quot;()&quot; group is a sub-TEMPLATE enclosed in parentheses. A group may take a repeat count either as postfix, or for &quot;unpack&quot;, also via the &quot;/&quot; template character. Within each repetition of a group, positioning with &quot;@&quot; starts over at 0. Therefore, the result of  <pre>    # note: single quotes around the template string to prevent
    # array interpolation of @1, @2, @3
    pack('@1A((@2A)@3A)', qw[X Y Z])
    </pre> <p>is the string &quot;\0X\0\0YZ&quot;.</p> </li> <li>&quot;x&quot; and &quot;X&quot; accept the &quot;!&quot; modifier to act as alignment commands: they jump forward or back to the closest position aligned at a multiple of &quot;count&quot; characters. For example, to &quot;pack&quot; or &quot;unpack&quot; a C structure like  <pre>    struct {
        char   c;    /* one signed, 8-bit character */
        double d;
        char   cc[2];
    }
    </pre> <p>one may need to use the template &quot;c x![d] d c[2]&quot;. This assumes that doubles must be aligned to the size of double.</p> <p>For alignment commands, a &quot;count&quot; of 0 is equivalent to a &quot;count&quot; of 1; both are no-ops.</p> </li> <li>&quot;n&quot;, &quot;N&quot;, &quot;v&quot; and &quot;V&quot; accept the &quot;!&quot; modifier to represent signed 16-/32-bit integers in big-/little-endian order. This is portable only when all platforms sharing packed data use the same binary representation for signed integers; for example, when all platforms use two's-complement representation.</li> <li>Comments can be embedded in a TEMPLATE using &quot;#&quot; through the end of line. White space can separate pack codes from each other, but modifiers and repeat counts must follow immediately. Breaking complex templates into individual line-by-line components, suitably annotated, can do as much to improve legibility and maintainability of pack/unpack formats as &quot;/x&quot; can for complicated pattern matches.</li> <li>If TEMPLATE requires more arguments than &quot;pack&quot; is given, &quot;pack&quot; assumes additional &quot;&quot; arguments. If TEMPLATE requires fewer arguments than given, extra arguments are ignored.</li> <li>Attempting to pack the special floating point values &quot;Inf&quot; and &quot;NaN&quot; (infinity, also in negative, and not-a-number) into packed integer values (like &quot;L&quot;) is a fatal error. The reason for this is that there simply isn't any sensible mapping for these special values into integers.</li>
</ul> <p>Examples:</p>

<pre>    $foo = pack(&quot;WWWW&quot;,65,66,67,68);
    # foo eq &quot;ABCD&quot;
    $foo = pack(&quot;W4&quot;,65,66,67,68);
    # same thing
    $foo = pack(&quot;W4&quot;,0x24b6,0x24b7,0x24b8,0x24b9);
    # same thing with Unicode circled letters.
    $foo = pack(&quot;U4&quot;,0x24b6,0x24b7,0x24b8,0x24b9);
    # same thing with Unicode circled letters.  You don't get the
    # UTF-8 bytes because the U at the start of the format caused
    # a switch to U0-mode, so the UTF-8 bytes get joined into
    # characters
    $foo = pack(&quot;C0U4&quot;,0x24b6,0x24b7,0x24b8,0x24b9);
    # foo eq &quot;\xe2\x92\xb6\xe2\x92\xb7\xe2\x92\xb8\xe2\x92\xb9&quot;
    # This is the UTF-8 encoding of the string in the
    # previous example
    $foo = pack(&quot;ccxxcc&quot;,65,66,67,68);
    # foo eq &quot;AB\0\0CD&quot;
    # NOTE: The examples above featuring &quot;W&quot; and &quot;c&quot; are true
    # only on ASCII and ASCII-derived systems such as ISO Latin 1
    # and UTF-8.  On EBCDIC systems, the first example would be
    #      $foo = pack(&quot;WWWW&quot;,193,194,195,196);
    $foo = pack(&quot;s2&quot;,1,2);
    # &quot;\001\000\002\000&quot; on little-endian
    # &quot;\000\001\000\002&quot; on big-endian
    $foo = pack(&quot;a4&quot;,&quot;abcd&quot;,&quot;x&quot;,&quot;y&quot;,&quot;z&quot;);
    # &quot;abcd&quot;
    $foo = pack(&quot;aaaa&quot;,&quot;abcd&quot;,&quot;x&quot;,&quot;y&quot;,&quot;z&quot;);
    # &quot;axyz&quot;
    $foo = pack(&quot;a14&quot;,&quot;abcdefg&quot;);
    # &quot;abcdefg\0\0\0\0\0\0\0&quot;
    $foo = pack(&quot;i9pl&quot;, gmtime);
    # a real struct tm (on my system anyway)
    $utmp_template = &quot;Z8 Z8 Z16 L&quot;;
    $utmp = pack($utmp_template, @utmp1);
    # a struct utmp (BSDish)
    @utmp2 = unpack($utmp_template, $utmp);
    # &quot;@utmp1&quot; eq &quot;@utmp2&quot;
    sub bintodec {
        unpack(&quot;N&quot;, pack(&quot;B32&quot;, substr(&quot;0&quot; x 32 . shift, -32)));
    }
    $foo = pack('sx2l', 12, 34);
    # short 12, two zero bytes padding, long 34
    $bar = pack('s@4l', 12, 34);
    # short 12, zero fill to position 4, long 34
    # $foo eq $bar
    $baz = pack('s.l', 12, 4, 34);
    # short 12, zero fill to position 4, long 34
    $foo = pack('nN', 42, 4711);
    # pack big-endian 16- and 32-bit unsigned integers
    $foo = pack('S&gt;L&gt;', 42, 4711);
    # exactly the same
    $foo = pack('s&lt;l&lt;', -42, 4711);
    # pack little-endian 16- and 32-bit signed integers
    $foo = pack('(sl)&lt;', -42, 4711);
    # exactly the same
</pre>
<p>The same template may generally also be used in &quot;unpack&quot;.</p> <dl> 
<dt>package NAMESPACE</dt> 
 
<dt>package NAMESPACE VERSION</dt> 
 
<dt>package NAMESPACE BLOCK</dt> 
 
<dt>package NAMESPACE VERSION BLOCK</dt> 
<dd>Declares the BLOCK or the rest of the compilation unit as being in the given namespace. The scope of the package declaration is either the supplied code BLOCK or, in the absence of a BLOCK, from the declaration itself through the end of current scope (the enclosing block, file, or &quot;eval&quot;). That is, the forms without a BLOCK are operative through the end of the current scope, just like the &quot;my&quot;, &quot;state&quot;, and &quot;our&quot; operators. All unqualified dynamic identifiers in this scope will be in the given namespace, except where overridden by another &quot;package&quot; declaration or when they're one of the special identifiers that qualify into &quot;main::&quot;, like &quot;STDOUT&quot;, &quot;ARGV&quot;, &quot;ENV&quot;, and the punctuation variables. <p>A package statement affects dynamic variables only, including those you've used &quot;local&quot; on, but <i>not</i> lexically-scoped variables, which are created with &quot;my&quot;, &quot;state&quot;, or &quot;our&quot;. Typically it would be the first declaration in a file included by &quot;require&quot; or &quot;use&quot;. You can switch into a package in more than one place, since this only determines which default symbol table the compiler uses for the rest of that block. You can refer to identifiers in other packages than the current one by prefixing the identifier with the package name and a double colon, as in $SomePack::var or &quot;ThatPack::INPUT_HANDLE&quot;. If package name is omitted, the &quot;main&quot; package is assumed. That is, $::sail is equivalent to $main::sail (as well as to &quot;$main'sail&quot;, still seen in ancient code, mostly from Perl 4).</p> <p>If VERSION is provided, &quot;package&quot; sets the $VERSION variable in the given namespace to a version object with the VERSION provided. VERSION must be a &quot;strict&quot; style version number as defined by the version module: a positive decimal number (integer or decimal-fraction) without exponentiation or else a dotted-decimal v-string with a leading 'v' character and at least three components. You should set $VERSION only once per package.</p> <p>See &quot;Packages&quot; in perlmod for more information about packages, modules, and classes. See perlsub for other scoping issues.</p> </dd> 
<dt>__PACKAGE__</dt> 
<dd>A special token that returns the name of the package in which it occurs.</dd> 
<dt>__CLASS__</dt> 
<dd>Invoked within a &quot;method&quot;, or similar location, such as a field initializer expression, this token returns the name of the class of the invoking instance. Essentially it is equivalent to ref($self) except that it can additionally be used in a field initializer to gain access to class methods, before the instance is fully constructed.  <pre>    use feature 'class';
    class Example1 {
        field $f = __CLASS__-&gt;default_f;
        sub default_f { 10 }
    }
    </pre> <p>In a basic class, this value will be the same as &quot;__PACKAGE__&quot;. The distinction can be seen when a subclass is constructed; it will give the class name of the instance being constructed, rather than just the package name that the actual code belongs to.</p>  <pre>    class Example2 :isa(Example1) {
        sub default_f { 20 }
    }
    my $obj = Example2-&gt;new;
    # The $f field now has the value 20
    </pre> </dd> 
<dt>pipe READHANDLE,WRITEHANDLE</dt> 
<dd>Opens a pair of connected pipes like the corresponding system call. Note that if you set up a loop of piped processes, deadlock can occur unless you are very careful. In addition, note that Perl's pipes use IO buffering, so you may need to set $| to flush your WRITEHANDLE after each command, depending on the application. <p>Returns true on success.</p> <p>See IPC::Open2, IPC::Open3, and &quot;Bidirectional Communication with Another Process&quot; in perlipc for examples of such things.</p> <p>On systems that support a close-on-exec flag on files, that flag is set on all newly opened file descriptors whose &quot;fileno&quot;s are <i>higher</i> than the current value of $^F (by default 2 for &quot;STDERR&quot;). See &quot;$^F&quot; in perlvar.</p> </dd> 
<dt>pop ARRAY</dt> 
 
<dt>pop</dt> 
<dd>Removes and returns the <b>last</b> element of the array, shortening the array by one element.  <pre>    my @arr  = ('cat', 'dog', 'mouse');
    my $item = pop(@arr); # 'mouse'
    # @arr is now ('cat', 'dog')
    </pre> <p>Returns &quot;undef&quot; if the array is empty.</p> <p><b>Note:</b> &quot;pop&quot; may also return &quot;undef&quot; if the last element in the array is &quot;undef&quot;.</p>  <pre>    my @arr  = ('one', 'two', undef);
    my $item = pop(@arr); # undef
    </pre> <p>If ARRAY is omitted, &quot;pop&quot; operates on the @ARGV array in the main program, but the @_ array in subroutines. &quot;pop&quot; will operate on the @ARGV array in &quot;eval STRING&quot;, &quot;BEGIN {}&quot;, &quot;INIT {}&quot;, &quot;CHECK {}&quot; blocks.</p> <p>Starting with Perl 5.14, an experimental feature allowed &quot;pop&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> </dd> 
<dt>pos SCALAR</dt> 
 
<dt>pos</dt> 
<dd>Returns the offset of where the last &quot;m//g&quot; search left off for the variable in question ($_ is used when the variable is not specified). This offset is in characters unless the (no-longer-recommended) &quot;use bytes&quot; pragma is in effect, in which case the offset is in bytes. Note that 0 is a valid match offset. &quot;undef&quot; indicates that the search position is reset (usually due to match failure, but can also be because no match has yet been run on the scalar). <p>&quot;pos&quot; directly accesses the location used by the regexp engine to store the offset, so assigning to &quot;pos&quot; will change that offset, and so will also influence the &quot;\G&quot; zero-width assertion in regular expressions. Both of these effects take place for the next match, so you can't affect the position with &quot;pos&quot; during the current match, such as in &quot;(?{pos() = 5})&quot; or &quot;s//pos() = 5/e&quot;.</p> <p>Setting &quot;pos&quot; also resets the <i>matched with</i> <i>zero-length</i> flag, described under &quot;Repeated Patterns Matching a Zero-length Substring&quot; in perlre.</p> <p>Because a failed &quot;m//gc&quot; match doesn't reset the offset, the return from &quot;pos&quot; won't change either in this case. See perlre and perlop.</p> </dd> 
<dt>print FILEHANDLE LIST</dt> 
 
<dt>print FILEHANDLE</dt> 
 
<dt>print LIST</dt> 
 
<dt>print</dt> 
<dd>Prints a string or a list of strings. Returns true if successful. FILEHANDLE may be a scalar variable containing the name of or a reference to the filehandle, thus introducing one level of indirection. (NOTE: If FILEHANDLE is a variable and the next token is a term, it may be misinterpreted as an operator unless you interpose a &quot;+&quot; or put parentheses around the arguments.) If FILEHANDLE is omitted, prints to the last selected (see &quot;select&quot;) output handle. If LIST is omitted, prints $_ to the currently selected output handle. To use FILEHANDLE alone to print the content of $_ to it, you must use a bareword filehandle like &quot;FH&quot;, not an indirect one like $fh. To set the default output handle to something other than STDOUT, use the select operation. <p>The current value of $, (if any) is printed between each LIST item. The current value of &quot;$\&quot; (if any) is printed after the entire LIST has been printed. Because print takes a LIST, anything in the LIST is evaluated in list context, including any subroutines whose return lists you pass to &quot;print&quot;. Be careful not to follow the print keyword with a left parenthesis unless you want the corresponding right parenthesis to terminate the arguments to the print; put parentheses around all arguments (or interpose a &quot;+&quot;, but that doesn't look as good).</p> <p>If you're storing handles in an array or hash, or in general whenever you're using any expression more complex than a bareword handle or a plain, unsubscripted scalar variable to retrieve it, you will have to use a block returning the filehandle value instead, in which case the LIST may not be omitted:</p>  <pre>    print { $files[$i] } &quot;stuff\n&quot;;
    print { $OK ? *STDOUT : *STDERR } &quot;stuff\n&quot;;
    </pre> <p>Printing to a closed pipe or socket will generate a SIGPIPE signal. See perlipc for more on signal handling.</p> </dd> 
<dt>printf FILEHANDLE FORMAT, LIST</dt> 
 
<dt>printf FILEHANDLE</dt> 
 
<dt>printf FORMAT, LIST</dt> 
 
<dt>printf</dt> 
<dd>Equivalent to &quot;print FILEHANDLE sprintf(FORMAT, LIST)&quot;, except that &quot;$\&quot; (the output record separator) is not appended. The FORMAT and the LIST are actually parsed as a single list. The first argument of the list will be interpreted as the &quot;printf&quot; format. This means that printf(@_) will use $_[0] as the format. See sprintf for an explanation of the format argument. If &quot;use locale&quot; (including &quot;use locale ':not_characters'&quot;) is in effect and &quot;POSIX::setlocale&quot; has been called, the character used for the decimal separator in formatted floating-point numbers is affected by the &quot;LC_NUMERIC&quot; locale setting. See perllocale and POSIX. <p>For historical reasons, if you omit the list, $_ is used as the format; to use FILEHANDLE without a list, you must use a bareword filehandle like &quot;FH&quot;, not an indirect one like $fh. However, this will rarely do what you want; if $_ contains formatting codes, they will be replaced with the empty string and a warning will be emitted if warnings are enabled. Just use &quot;print&quot; if you want to print the contents of $_.</p> <p>Don't fall into the trap of using a &quot;printf&quot; when a simple &quot;print&quot; would do. The &quot;print&quot; is more efficient and less error prone.</p> </dd> 
<dt>prototype FUNCTION</dt> 
 
<dt>prototype</dt> 
<dd>Returns the prototype of a function as a string (or &quot;undef&quot; if the function has no prototype). FUNCTION is a reference to, or the name of, the function whose prototype you want to retrieve. If FUNCTION is omitted, $_ is used. <p>If FUNCTION is a string starting with &quot;CORE::&quot;, the rest is taken as a name for a Perl builtin. If the builtin's arguments cannot be adequately expressed by a prototype (such as &quot;system&quot;), &quot;prototype&quot; returns &quot;undef&quot;, because the builtin does not really behave like a Perl function. Otherwise, the string describing the equivalent prototype is returned.</p> </dd> 
<dt>push ARRAY,LIST</dt> 
<dd>Adds one or more items to the <b>end</b> of an array.  <pre>        my @animals = (&quot;cat&quot;);
        push(@animals, &quot;mouse&quot;); # (&quot;cat&quot;, &quot;mouse&quot;)
        my @colors = (&quot;red&quot;);
        push(@colors, (&quot;blue&quot;, &quot;green&quot;)); # (&quot;red&quot;, &quot;blue&quot;, &quot;green&quot;)
    </pre> <p>Returns the number of elements in the array following the completed &quot;push&quot;.</p>  <pre>        my $color_count = push(@colors, (&quot;yellow&quot;, &quot;purple&quot;));
        say &quot;There are $color_count colors in the updated array&quot;;
    </pre> <p>Starting with Perl 5.14, an experimental feature allowed &quot;push&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> </dd> 
<dt>q/STRING/</dt> 
 
<dt>qq/STRING/</dt> 
 
<dt>qw/STRING/</dt> 
 
<dt>qx/STRING/</dt> 
<dd>Generalized quotes. See &quot;Quote-Like Operators&quot; in perlop.</dd> 
<dt>qr/STRING/</dt> 
<dd>Regexp-like quote. See &quot;Regexp Quote-Like Operators&quot; in perlop.</dd> 
<dt>quotemeta EXPR</dt> 
 
<dt>quotemeta</dt> 
<dd>Returns the value of EXPR with all the ASCII non-&quot;word&quot; characters backslashed. (That is, all ASCII characters not matching &quot;/[A-Za-z_0-9]/&quot; will be preceded by a backslash in the returned string, regardless of any locale settings.) This is the internal function implementing the &quot;\Q&quot; escape in double-quoted strings. (See below for the behavior on non-ASCII code points.) <p>If EXPR is omitted, uses $_.</p> <p>The motivation behind this is to make all characters in EXPR match their literal selves. Otherwise any metacharacters in it could trigger their &quot;magic&quot; matching behaviors. The characters this function has been applied to are said to be &quot;quoted&quot; or &quot;escaped&quot;.</p> <p>quotemeta (and &quot;\Q&quot; ... &quot;\E&quot;) are useful when interpolating strings into regular expressions, because by default an interpolated variable will be considered a mini-regular expression. For example:</p>  <pre>    my $sentence = 'The quick brown fox jumped over the lazy dog';
    my $substring = 'quick.*?fox';
    $sentence =~ s{$substring}{big bad wolf};
    </pre> <p>Will cause $sentence to become 'The big bad wolf jumped over...'.</p> <p>On the other hand:</p>  <pre>    my $sentence = 'The quick brown fox jumped over the lazy dog';
    my $substring = 'quick.*?fox';
    $sentence =~ s{\Q$substring\E}{big bad wolf};
    </pre> <p>Or:</p>  <pre>    my $sentence = 'The quick brown fox jumped over the lazy dog';
    my $substring = 'quick.*?fox';
    my $quoted_substring = quotemeta($substring);
    $sentence =~ s{$quoted_substring}{big bad wolf};
    </pre> <p>Will both leave the sentence as is. Normally, when accepting literal string input from the user, &quot;quotemeta&quot; or &quot;\Q&quot; must be used.</p> <p>Beware that if you put literal backslashes (those not inside interpolated variables) between &quot;\Q&quot; and &quot;\E&quot;, double-quotish backslash interpolation may lead to confusing results. If you <i>need</i> to use literal backslashes within &quot;\Q...\E&quot;, consult &quot;Gory details of parsing quoted constructs&quot; in perlop.</p> <p>Because the result of &quot;\Q <i>STRING</i> \E&quot; has all metacharacters quoted, there is no way to insert a literal &quot;$&quot; or &quot;@&quot; inside a &quot;\Q\E&quot; pair. If protected by &quot;\&quot;, &quot;$&quot; will be quoted to become &quot;\\\$&quot;; if not, it is interpreted as the start of an interpolated scalar.</p> <p>In Perl v5.14, all non-ASCII characters are quoted in non-UTF-8-encoded strings, but not quoted in UTF-8 strings.</p> <p>Starting in Perl v5.16, Perl adopted a Unicode-defined strategy for quoting non-ASCII characters; the quoting of ASCII characters is unchanged.</p> <p>Also unchanged is the quoting of non-UTF-8 strings when outside the scope of a &quot;use feature 'unicode_strings'&quot;, which is to quote all characters in the upper Latin1 range. This provides complete backwards compatibility for old programs which do not use Unicode. (Note that &quot;unicode_strings&quot; is automatically enabled within the scope of a &quot;use v5.12&quot; or greater.)</p> <p>Within the scope of &quot;use locale&quot;, all non-ASCII Latin1 code points are quoted whether the string is encoded as UTF-8 or not. As mentioned above, locale does not affect the quoting of ASCII-range characters. This protects against those locales where characters such as &quot;|&quot; are considered to be word characters.</p> <p>Otherwise, Perl quotes non-ASCII characters using an adaptation from Unicode (see &lt;https://www.unicode.org/reports/tr31/&gt;). The only code points that are quoted are those that have any of the Unicode properties: Pattern_Syntax, Pattern_White_Space, White_Space, Default_Ignorable_Code_Point, or General_Category=Control.</p> <p>Of these properties, the two important ones are Pattern_Syntax and Pattern_White_Space. They have been set up by Unicode for exactly this purpose of deciding which characters in a regular expression pattern should be quoted. No character that can be in an identifier has these properties.</p> <p>Perl promises, that if we ever add regular expression pattern metacharacters to the dozen already defined (&quot;\ | ( ) [ { ^ $ * + ? .&quot;), that we will only use ones that have the Pattern_Syntax property. Perl also promises, that if we ever add characters that are considered to be white space in regular expressions (currently mostly affected by &quot;/x&quot;), they will all have the Pattern_White_Space property.</p> <p>Unicode promises that the set of code points that have these two properties will never change, so something that is not quoted in v5.16 will never need to be quoted in any future Perl release. (Not all the code points that match Pattern_Syntax have actually had characters assigned to them; so there is room to grow, but they are quoted whether assigned or not. Perl, of course, would never use an unassigned code point as an actual metacharacter.)</p> <p>Quoting characters that have the other 3 properties is done to enhance the readability of the regular expression and not because they actually need to be quoted for regular expression purposes (characters with the White_Space property are likely to be indistinguishable on the page or screen from those with the Pattern_White_Space property; and the other two properties contain non-printing characters).</p> </dd> 
<dt>rand EXPR</dt> 
 
<dt>rand</dt> 
<dd>Returns a random fractional number greater than or equal to 0 and <b>less</b> than the value of EXPR. (EXPR should be positive.) If EXPR is omitted, the value 1 is used.  <pre>    my $num1 = rand();        # Random float at least 0 and below 1
    my $num2 = rand(7);       # Random float at least 0 and below 7
    my $num3 = int(rand(10)); # Random integer at least 0 and below 10
    </pre> <p><b>Notes:</b></p> </dd>
</dl> <ul> <li>Calling &quot;rand&quot; automatically calls &quot;srand&quot; unless srand has already been called.</li> <li>Currently EXPR with the value 0 is special-cased as 1. This was undocumented before Perl 5.8.0 and is subject to change in future versions of Perl.</li> <li>As of Perl v5.20.0 rand() uses the &quot;drand48&quot; pseudorandom number generator to generate random numbers. As a PRNG &quot;drand48&quot; should be sufficient for most non-cryptographic needs. If you need cryptographic random numbers check CPAN for crypto safe alternatives.</li>
</ul> <dl> 
<dt><b>Security:</b></dt> 
<dd><b>&quot;rand&quot;</b><b> is not cryptographically secure. You should not rely</b> <b>on it in security-sensitive situations.</b> As of this writing, a number of third-party CPAN modules offer random number generators intended by their authors to be cryptographically secure, including:</dd>
</dl> <ul> <li>Crypt::URandom</li> <li>Crypt::PRNG</li>
</ul> 
<dl> 
<dt>read FILEHANDLE,SCALAR,LENGTH,OFFSET</dt> 
 
<dt>read FILEHANDLE,SCALAR,LENGTH</dt> 
<dd>Attempts to read LENGTH <i>characters</i> of data into variable SCALAR from the specified FILEHANDLE. Returns the number of characters actually read, 0 at end of file, or undef if there was an error (in the latter case $! is also set). SCALAR will be grown or shrunk so that the last character actually read is the last character of the scalar after the read. <p>An OFFSET may be specified to place the read data at some place in the string other than the beginning. A negative OFFSET specifies placement at that many characters counting backwards from the end of the string. A positive OFFSET greater than the length of SCALAR results in the string being padded to the required size with &quot;\0&quot; bytes before the result of the read is appended.</p>  <pre>    open(my $FH, &quot;&lt;&quot;, &quot;input.txt&quot;) or die(&quot;Cannot open file: $!&quot;);
    my $buf = &quot;&quot;;
    my $num = 0;
    # Read 32 bytes
    $num = read($FH, $buf, 32);
    # Read 16 bytes into position 1024 of $buf
    $num = read($FH, $buf, 16, 1024);
    </pre> <p>The call is implemented in terms of either Perl's or your system's native <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3) library function, via the PerlIO layers applied to the handle. To get a true <b><a href="/docs/linux/man/2-read/">read</a></b>(2) system call, see sysread.</p> <p>Note the <i>characters</i>: depending on the status of the filehandle, either (8-bit) bytes or characters are read. By default, all filehandles operate on bytes, but for example if the filehandle has been opened with the &quot;:utf8&quot; I/O layer (see &quot;open&quot;, and the open pragma), the I/O will operate on UTF8-encoded Unicode characters, not bytes. Similarly for the &quot;:encoding&quot; layer: in that case pretty much any characters can be read.</p> </dd> 
<dt>readdir DIRHANDLE</dt> 
<dd>Returns the next directory entry for a directory opened by &quot;opendir&quot;. If used in list context, returns all the rest of the entries in the directory. If there are no more entries, returns the undefined value in scalar context and the empty list in list context. <p>If you're planning to filetest the return values out of a &quot;readdir&quot;, you'd better prepend the directory in question. Otherwise, because we didn't &quot;chdir&quot; there, it would have been testing the wrong file.</p>  <pre>    opendir(my $dh, $some_dir) || die &quot;Can't opendir $some_dir: $!&quot;;
    my @dots = grep { /^\./ &amp;&amp; -f &quot;$some_dir/$_&quot; } readdir($dh);
    closedir $dh;
    </pre> <p>As of Perl 5.12 you can use a bare &quot;readdir&quot; in a &quot;while&quot; loop, which will set $_ on every iteration. If either a &quot;readdir&quot; expression or an explicit assignment of a &quot;readdir&quot; expression to a scalar is used as a &quot;while&quot;/&quot;for&quot; condition, then the condition actually tests for definedness of the expression's value, not for its regular truth value.</p>  <pre>    opendir(my $dh, $some_dir) || die &quot;Can't open $some_dir: $!&quot;;
    while (readdir $dh) {
        print &quot;$some_dir/$_\n&quot;;
    }
    closedir $dh;
    </pre> <p>To avoid confusing would-be users of your code who are running earlier versions of Perl with mysterious failures, put this sort of thing at the top of your file to signal that your code will work <i>only</i> on Perls of a recent vintage:</p>  <pre>    use v5.12; # so readdir assigns to $_ in a lone while test
    </pre> </dd> 
<dt>readline EXPR</dt> 
 
<dt>readline</dt> 
<dd>Reads from the filehandle whose typeglob is contained in EXPR (or from *ARGV if EXPR is not provided). In scalar context, each call reads and returns the next line until end-of-file is reached, whereupon the subsequent call returns &quot;undef&quot;. In list context, reads until end-of-file is reached and returns a list of lines. Note that the notion of &quot;line&quot; used here is whatever you may have defined with $/ (or $INPUT_RECORD_SEPARATOR in English). See &quot;$/&quot; in perlvar. <p>When $/ is set to &quot;undef&quot;, when &quot;readline&quot; is in scalar context (i.e., file slurp mode), and when an empty file is read, it returns '' the first time, followed by &quot;undef&quot; subsequently.</p> <p>This is the internal function implementing the &quot;&lt;EXPR&gt;&quot; operator, but you can use it directly. The &quot;&lt;EXPR&gt;&quot; operator is discussed in more detail in &quot;I/O Operators&quot; in perlop.</p>  <pre>    my $line = &lt;STDIN&gt;;
    my $line = readline(STDIN);    # same thing
    </pre> <p>If &quot;readline&quot; encounters an operating system error, $! will be set with the corresponding error message. It can be helpful to check $! when you are reading from filehandles you don't trust, such as a tty or a socket. The following example uses the operator form of &quot;readline&quot; and dies if the result is not defined.</p>  <pre>    while ( ! eof($fh) ) {
        defined( $_ = readline $fh ) or die &quot;readline failed: $!&quot;;
        ...
    }
    </pre> <p>Note that you can't handle &quot;readline&quot; errors that way with the &quot;ARGV&quot; filehandle. In that case, you have to open each element of @ARGV yourself since &quot;eof&quot; handles &quot;ARGV&quot; differently.</p>  <pre>    foreach my $arg (@ARGV) {
        open(my $fh, $arg) or warn &quot;Can't open $arg: $!&quot;;
        while ( ! eof($fh) ) {
            defined( $_ = readline $fh )
                or die &quot;readline failed for $arg: $!&quot;;
            ...
        }
    }
    </pre> <p>Like the &quot;&lt;EXPR&gt;&quot; operator, if a &quot;readline&quot; expression is used as the condition of a &quot;while&quot; or &quot;for&quot; loop, then it will be implicitly assigned to $_. If either a &quot;readline&quot; expression or an explicit assignment of a &quot;readline&quot; expression to a scalar is used as a &quot;while&quot;/&quot;for&quot; condition, then the condition actually tests for definedness of the expression's value, not for its regular truth value.</p> </dd> 
<dt>readlink EXPR</dt> 
 
<dt>readlink</dt> 
<dd>Returns the value of a symbolic link, if symbolic links are implemented. If not, raises an exception. If there is a system error, returns the undefined value and sets $! (errno). If EXPR is omitted, uses $_. <p>Portability issues: &quot;readlink&quot; in perlport.</p> </dd> 
<dt>readpipe EXPR</dt> 
 
<dt>readpipe</dt> 
<dd>EXPR is executed as a system command. The collected standard output of the command is returned. In scalar context, it comes back as a single (potentially multi-line) string. In list context, returns a list of lines (however you've defined lines with $/ (or $INPUT_RECORD_SEPARATOR in English)). This is the internal function implementing the &quot;qx/EXPR/&quot; operator, but you can use it directly. The &quot;qx/EXPR/&quot; operator is discussed in more detail in &quot;&quot;qx/<i>STRING</i>/&quot;&quot; in perlop. If EXPR is omitted, uses $_.</dd> 
<dt>recv SOCKET,SCALAR,LENGTH,FLAGS</dt> 
<dd>Receives a message on a socket. Attempts to receive LENGTH characters of data into variable SCALAR from the specified SOCKET filehandle. SCALAR will be grown or shrunk to the length actually read. Takes the same flags as the system call of the same name. Returns the address of the sender if SOCKET's protocol supports this; returns an empty string otherwise. If there's an error, returns the undefined value. This call is actually implemented in terms of the <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2) system call. See &quot;UDP: Message Passing&quot; in perlipc for examples. <p>Note that if the socket has been marked as &quot;:utf8&quot;, &quot;recv&quot; will throw an exception. The :encoding(...) layer implicitly introduces the &quot;:utf8&quot; layer. See &quot;binmode&quot;.</p> </dd> 
<dt>redo LABEL</dt> 
 
<dt>redo EXPR</dt> 
 
<dt>redo</dt> 
<dd>The &quot;redo&quot; command restarts the loop block without evaluating the conditional again. The &quot;continue&quot; block, if any, is not executed. If the LABEL is omitted, the command refers to the innermost enclosing loop. The &quot;redo EXPR&quot; form, available starting in Perl 5.18.0, allows a label name to be computed at run time, and is otherwise identical to &quot;redo LABEL&quot;. Programs that want to lie to themselves about what was just input normally use this command:  <pre>    # a simpleminded Pascal comment stripper
    # (warning: assumes no { or } in strings)
    LINE: while (&lt;STDIN&gt;) {
        while (s|({.*}.*){.*}|$1 |) {}
        s|{.*}| |;
        if (s|{.*| |) {
            my $front = $_;
            while (&lt;STDIN&gt;) {
                if (/}/) {  # end of comment?
                    s|^|$front\{|;
                    redo LINE;
                }
            }
        }
        print;
    }
    </pre> <p>&quot;redo&quot; cannot return a value from a block that typically returns a value, such as &quot;eval {}&quot;, &quot;sub {}&quot;, or &quot;do {}&quot;. It will perform its flow control behavior, which precludes any return value. It should not be used to exit a &quot;grep&quot; or &quot;map&quot; operation.</p> <p>Note that a block by itself is semantically identical to a loop that executes once. Thus &quot;redo&quot; inside such a block will effectively turn it into a looping construct.</p> <p>See also &quot;continue&quot; for an illustration of how &quot;last&quot;, &quot;next&quot;, and &quot;redo&quot; work.</p> <p>Unlike most named operators, this has the same precedence as assignment. It is also exempt from the looks-like-a-function rule, so &quot;redo (&quot;foo&quot;).&quot;bar&quot;&quot; will cause &quot;bar&quot; to be part of the argument to &quot;redo&quot;.</p> </dd> 
<dt>ref EXPR</dt> 
 
<dt>ref</dt> 
<dd>Examines the value of EXPR, expecting it to be a reference, and returns a string giving information about the reference and the type of referent. If EXPR is not specified, $_ will be used. <p>If the operand is not a reference, then the empty string will be returned. An empty string will only be returned in this situation. &quot;ref&quot; is often useful to just test whether a value is a reference, which can be done by comparing the result to the empty string. It is a common mistake to use the result of &quot;ref&quot; directly as a truth value: this goes wrong because 0 (which is false) can be returned for a reference.</p> <p>If the operand is a reference to a blessed object, then the name of the class into which the referent is blessed will be returned. &quot;ref&quot; doesn't care what the physical type of the referent is; blessing takes precedence over such concerns. Beware that exact comparison of &quot;ref&quot; results against a class name doesn't perform a class membership test: a class's members also include objects blessed into subclasses, for which &quot;ref&quot; will return the name of the subclass. Also beware that class names can clash with the built-in type names (described below). Use the &quot;isa&quot; method to test class membership of a class name or blessed object, after ensuring it is one of these things. Alternatively, the &quot;isa&quot; operator can test class membership without checking blessedness first.</p> <p>If the operand is a reference to an unblessed object, then the return value indicates the type of object. If the unblessed referent is not a scalar, then the return value will be one of the strings &quot;ARRAY&quot;, &quot;HASH&quot;, &quot;CODE&quot;, &quot;FORMAT&quot;, or &quot;IO&quot;, indicating only which kind of object it is. If the unblessed referent is a scalar, then the return value will be one of the strings &quot;SCALAR&quot;, &quot;VSTRING&quot;, &quot;REF&quot;, &quot;GLOB&quot;, &quot;LVALUE&quot;, or &quot;REGEXP&quot;, depending on the kind of value the scalar currently has. But note that &quot;qr//&quot; scalars are created already blessed, so &quot;ref qr/.../&quot; will likely return &quot;Regexp&quot;. Beware that these built-in type names can also be used as class names, so &quot;ref&quot; returning one of these names doesn't unambiguously indicate that the referent is of the kind to which the name refers.</p> <p>The ambiguity between built-in type names and class names may limit the utility of &quot;ref&quot;, but in practice, such clashes rarely occur unless intentionally engineered. For unambiguous information, use &quot;blessed&quot; in builtin for information about blessing, and &quot;reftype&quot; in builtin for information about physical types. But beware that the physical type returned by &quot;reftype&quot; does not indicate how a blessed object is meant to be used, and the appropriate dereference operations for an object (whether to access the blessed structure directly, or via an overload) will be described by the documentation for the object class.</p> <p>See also perlref and perlobj.</p> </dd> 
<dt>rename OLDNAME,NEWNAME</dt> 
<dd>Changes the name of a file; an existing file NEWNAME will be clobbered. Returns true for success; on failure returns false and sets $!. <p>Behavior of this function varies wildly depending on your system implementation. For example, it will usually not work across file system boundaries, even though the system <i>mv</i> command sometimes compensates for this. Other restrictions include whether it works on directories, open files, or pre-existing files. Check perlport and either the <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) manpage or equivalent system documentation for details.</p> <p>For a platform independent &quot;move&quot; function look at the File::Copy module.</p> <p>Portability issues: &quot;rename&quot; in perlport.</p> </dd> 
<dt>require VERSION</dt> 
 
<dt>require EXPR</dt> 
 
<dt>require</dt> 
<dd>Demands a version of Perl specified by VERSION, or demands some semantics specified by EXPR or by $_ if EXPR is not supplied. <p>VERSION may be either a literal such as v5.24.1, which will be compared to $^V (or $PERL_VERSION in English), or a numeric argument of the form 5.024001, which will be compared to $]. An exception is raised if VERSION is greater than the version of the current Perl interpreter. Compare with &quot;use&quot;, which can do a similar check at compile time.</p> <p>Specifying VERSION as a numeric argument of the form 5.024001 should generally be avoided as older less readable syntax compared to v5.24.1. Before perl 5.8.0 (released in 2002), the more verbose numeric form was the only supported syntax, which is why you might see it in older code.</p>  <pre>    require v5.24.1;    # run time version check
    require 5.24.1;     # ditto
    require 5.024_001;  # ditto; older syntax compatible
                          with perl 5.6
    </pre> <p>Otherwise, &quot;require&quot; demands that a library file be included if it hasn't already been included. The file is included via the do-FILE mechanism, which is essentially just a variety of &quot;eval&quot; with the caveat that lexical variables in the invoking script will be invisible to the included code. If it were implemented in pure Perl, it would have semantics similar to the following:</p>  <pre>    use Carp 'croak';
    use version;
    sub require {
        my ($filename) = @_;
        if ( my $version = eval { version-&gt;parse($filename) } ) {
            if ( $version &gt; $^V ) {
               my $vn = $version-&gt;normal;
               croak &quot;Perl $vn required--this is only $^V, stopped&quot;;
            }
            return 1;
        }
        if (exists $INC{$filename}) {
            return 1 if $INC{$filename};
            croak &quot;Compilation failed in require&quot;;
        }
        local $INC;
        # this type of loop lets a hook overwrite $INC if they wish
        for($INC = 0; $INC &lt; @INC; $INC++) {
            my $prefix = $INC[$INC];
            if (!defined $prefix) {
                next;
            }
            if (ref $prefix) {
                #... do other stuff - see text below ....
            }
            # (see text below about possible appending of .pmc
            # suffix to $filename)
            my $realfilename = &quot;$prefix/$filename&quot;;
            next if ! -e $realfilename || -d _ || -b _;
            $INC{$filename} = $realfilename;
            my $result = do($realfilename);
                         # but run in caller's namespace
            if (!defined $result) {
                $INC{$filename} = undef;
                croak $@ ? &quot;$@Compilation failed in require&quot;
                         : &quot;Can't locate $filename: $!\n&quot;;
            }
            if (!$result) {
                delete $INC{$filename};
                croak &quot;$filename did not return true value&quot;;
            }
            $! = 0;
            return $result;
        }
        croak &quot;Can't locate $filename in \@INC ...&quot;;
    }
    </pre> <p>Note that the file will not be included twice under the same specified name.</p> <p>Historically the file must return true as the last statement to indicate successful execution of any initialization code, so it's customary to end such a file with &quot;1;&quot; unless you're sure it'll return true otherwise. But it's better just to put the &quot;1;&quot;, in case you add more statements. As of 5.37.6 this requirement may be avoided by enabling the 'module_true' feature, which is enabled by default in modern version bundles. Thus code with &quot;use v5.37;&quot; no longer needs to concern itself with this issue. See feature for more details. Note that this affects the compilation unit within which the feature is used, and using it before requiring a module will not change the behavior of existing modules that do not themselves also use it.</p> <p>If EXPR is a bareword, &quot;require&quot; assumes a <i>.pm</i> extension and replaces &quot;::&quot; with &quot;/&quot; in the filename for you, to make it easy to load standard modules. This form of loading of modules does not risk altering your namespace, however it will autovivify the stash for the required module.</p> <p>In other words, if you try this:</p>  <pre>        require Foo::Bar;     # a splendid bareword
    </pre> <p>The require function will actually look for the <i>Foo/Bar.pm</i> file in the directories specified in the @INC array, and it will autovivify the &quot;Foo::Bar::&quot; stash at compile time.</p> <p>But if you try this:</p>  <pre>        my $class = 'Foo::Bar';
        require $class;       # $class is not a bareword
    #or
        require &quot;Foo::Bar&quot;;   # not a bareword because of the &quot;&quot;
    </pre> <p>The require function will look for the <i>Foo::Bar</i> file in the @INC array and will complain about not finding <i>Foo::Bar</i> there. In this case you can do:</p>  <pre>        eval &quot;require $class&quot;;
    </pre> <p>or you could do</p>  <pre>        require &quot;Foo/Bar.pm&quot;;
    </pre> <p>Neither of these forms will autovivify any stashes at compile time and only have run time effects.</p> <p>Now that you understand how &quot;require&quot; looks for files with a bareword argument, there is a little extra functionality going on behind the scenes. Before &quot;require&quot; looks for a <i>.pm</i> extension, it will first look for a similar filename with a <i>.pmc</i> extension. If this file is found, it will be loaded in place of any file ending in a <i>.pm</i> extension. This applies to both the explicit &quot;require &quot;Foo/Bar.pm&quot;;&quot; form and the &quot;require Foo::Bar;&quot; form.</p> <p>You can also insert hooks into the import facility by putting Perl coderefs or objects directly into the @INC array. There are two types of hooks, INC filters, and INCDIR hooks, and there are three forms of representing a hook: subroutine references, array references, and blessed objects.</p> <p>Subroutine references are the simplest case. When the inclusion system walks through @INC and encounters a subroutine, unless this subroutine is blessed and supports an INCDIR hook this subroutine will be assumed to be an INC hook will be called with two parameters, the first a reference to itself, and the second the name of the file to be included (e.g., <i>Foo/Bar.pm</i>). The subroutine should return either nothing or else a list of up to four values in the following order:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A reference to a scalar, containing any initial source code to prepend to the file or generator output.</dd> 
<dt>2.</dt> 
<dd>A filehandle, from which the file will be read.</dd> 
<dt>3.</dt> 
<dd>A reference to a subroutine. If there is no filehandle (previous item), then this subroutine is expected to generate one line of source code per call, writing the line into $_ and returning 1, then finally at end of file returning 0. If there is a filehandle, then the subroutine will be called to act as a simple source filter, with the line as read in $_. Again, return 1 for each valid line, and 0 after all lines have been returned. For historical reasons the subroutine will receive a meaningless argument (in fact always the numeric value zero) as $_[0].</dd> 
<dt>4.</dt> 
<dd>Optional state for the subroutine. The state is passed in as $_[1].</dd>
</dl> <p>&quot;AUTOLOAD&quot; cannot be used to resolve the &quot;INCDIR&quot; method, &quot;INC&quot; is checked first, and &quot;AUTOLOAD&quot; would resolve that.</p>
<p>If an empty list, &quot;undef&quot;, or nothing that matches the first 3 values above is returned, then &quot;require&quot; looks at the remaining elements of @INC. Note that this filehandle must be a real filehandle (strictly a typeglob or reference to a typeglob, whether blessed or unblessed); tied filehandles will be ignored and processing will stop there.</p>
<p>If the hook is an object, it should provide an &quot;INC&quot; or &quot;INCDIR&quot; method that will be called as above, the first parameter being the object itself. If it does not provide either method, and the object is not CODE ref then an exception will be thrown, otherwise it will simply be executed like an unblessed CODE ref would. Note that you must fully qualify the method name when you declare an &quot;INC&quot; sub (unlike the &quot;INCDIR&quot; sub), as the unqualified symbol &quot;INC&quot; is always forced into package &quot;main&quot;. Here is a typical code layout for an &quot;INC&quot; hook:</p>

<pre>    # In Foo.pm
    package Foo;
    sub new { ... }
    sub Foo::INC {
        my ($self, $filename) = @_;
        ...
    }
    # In the main program
    push @INC, Foo-&gt;new(...);
</pre>
<p>If the hook is an array reference, its first element must be a subroutine reference or an object as described above. When the first element is an object that supports an &quot;INC&quot; or &quot;INCDIR&quot; method then the method will be called with the object as the first argument, the filename requested as the second, and the hook array reference as the third. When the first element is a subroutine then it will be called with the array as the first argument, and the filename as the second, no third parameter will be passed in. In both forms you can modify the contents of the array to provide state between calls, or whatever you like.</p>
<p>In other words, you can write:</p>

<pre>    push @INC, \&amp;my_sub;
    sub my_sub {
        my ($coderef, $filename) = @_;  # $coderef is \&amp;my_sub
        ...
    }
</pre>
<p>or:</p>

<pre>    push @INC, [ \&amp;my_sub, $x, $y, ... ];
    sub my_sub {
        my ($arrayref, $filename) = @_;
        # Retrieve $x, $y, ...
        my (undef, @parameters) = @$arrayref;
        ...
    }
</pre>
<p>or:</p>

<pre>    push @INC, [ HookObj-&gt;new(), $x, $y, ... ];
    sub HookObj::INC {
        my ($self, $filename, $arrayref)= @_;
        my (undef, @parameters) = @$arrayref;
        ...
    }
</pre>
<p>These hooks are also permitted to set the %INC entry corresponding to the files they have loaded. See &quot;%INC&quot; in perlvar. Should an &quot;INC&quot; hook not do this then perl will set the %INC entry to be the hook reference itself.</p>
<p>A hook may also be used to rewrite the @INC array. While this might sound strange, there are situations where it can be very useful to do this. Such hooks usually just return undef and do not mix filtering and @INC modifications. While in older versions of perl having a hook modify @INC was fraught with issues and could even result in segfaults or assert failures, as of 5.37.7 the logic has been made much more robust and the hook now has control over the loop iteration if it wishes to do so.</p>
<p>There is a now a facility to control the iterator for the @INC array traversal that is performed during require. The $INC variable will be initialized with the index of the currently executing hook. Once the hook returns the next slot in @INC that will be checked will be the integer successor of value in $INC (or -1 if it is undef). For example the following code</p>

<pre>    push @INC, sub {
        splice @INC, $INC, 1; # remove this hook from @INC
        unshift @INC, sub { warn &quot;A&quot; };
        undef $INC; # reset the $INC iterator so we
                    # execute the newly installed sub
                    # immediately.
    };
</pre>
<p>would install a sub into @INC that when executed as a hook (by for instance a require of a file that does not exist), the hook will splice itself out of @INC, and add a new sub to the front that will warn whenever someone does a require operation that requires an @INC search, and then immediately execute that hook.</p>
<p>Prior to 5.37.7, there was no way to cause perl to use the newly installed hook immediately, or to inspect any changed items in @INC to the left of the iterator, and so the warning would only be generated on the second call to require. In more recent perl the presence of the last statement which undefines $INC will cause perl to restart the traversal of the @INC array at the beginning and execute the newly installed sub immediately.</p>
<p>Whatever value $INC held, if any, will be restored at the end of the require. Any changes made to $INC during the lifetime of the hook will be unrolled after the hook exits, and its value only has meaning immediately after execution of the hook, thus setting $INC to some value prior to executing a &quot;require&quot; will have no effect on how the require executes at all.</p>
<p>As of 5.37.7 @INC values of undef will be silently ignored.</p>
<p>The function require() is difficult to wrap properly. Many modules consult the stack to find information about their caller, and injecting a new stack frame by wrapping require() often breaks things. Nevertheless it can be very helpful to have the ability to perform actions before and after a &quot;require&quot;, for instance for trace utilities like &quot;Devel::TraceUse&quot; or to measure time to load and the memory consumption of the require graph. Because of the difficulties in safely creating a require() wrapper in 5.37.10 we introduced a new mechanism.</p>
<p>As of 5.37.10, prior to any other actions it performs, &quot;require&quot; will check if &quot;${^HOOK}{require__before}&quot; contains a coderef, and if it does it will be called with the filename form of the item being loaded. The hook may modify $_[0] to load a different filename, or it may throw a fatal exception to cause the require to fail, which will be treated as though the required code itself had thrown an exception.</p>
<p>The &quot;${^HOOK}{require__before}&quot; hook may return a code reference, in which case the code reference will be executed (in an eval with the filename as a parameter) after the require completes. It will be executed regardless of how the compilation completed, and even if the require throws a fatal exception. The function may consult %INC to determine if the require failed or not. For instance the following code will print some diagnostics before and after every &quot;require&quot; statement. The example also includes logic to chain the signal, so that multiple signals can cooperate. Well behaved &quot;${^HOOK}{require__before}&quot; handlers should always take this into account.</p>

<pre>    {
        use Scalar::Util qw(reftype);
        my $old_hook = ${^HOOK}{require__before};
        local ${^HOOK}{require__before} = sub {
            my ($name) = @_;
            my $old_hook_ret;
            $old_hook_ret = $old_hook-&gt;($name) if $old_hook;
            warn &quot;Requiring: $name\n&quot;;
            return sub {
                $old_hook_ret-&gt;() if ref($old_hook_ret)
                                  &amp;&amp; reftype($old_hook_ret) eq &quot;CODE&quot;;
                warn sprintf &quot;Finished requiring %s: %s\n&quot;,
                        $name, $INC{$name} ? &quot;loaded&quot; :&quot;failed&quot;;
            };
        };
        require Whatever;
    }
</pre>
<p>This hook executes for ALL &quot;require&quot; statements, unlike &quot;INC&quot; and &quot;INCDIR&quot; hooks, which are only executed for relative file names, and it executes first before any other special behaviour inside of require. Note that the initial hook in &quot;${^HOOK}{require__before}&quot; is *not* executed inside of an eval, and throwing an exception will stop further processing, but the after hook it may return is executed inside of an eval, and any exceptions it throws will be silently ignored. This is because it executes inside of the scope cleanup logic that is triggered after the require completes, and an exception at this time would not stop the module from being loaded, etc.</p>
<p>There is a similar hook that fires after require completes, &quot;${^HOOK}{require__after}&quot;, which will be called after each require statement completes, either via an exception or successfully. It will be called with the filename of the most recently executed require statement. It is executed in an eval, and will not in any way affect execution.</p>
<p>For a yet-more-powerful import facility built around &quot;require&quot;, see &quot;use&quot; and perlmod.</p> <dl> 
<dt>reset EXPR</dt> 
 
<dt>reset</dt> 
<dd>Generally used in a &quot;continue&quot; block at the end of a loop to clear variables and reset &quot;m?pattern?&quot; searches so that they work again. The expression is interpreted as a list of single characters (hyphens allowed for ranges). All variables (scalars, arrays, and hashes) in the current package beginning with one of those letters are reset to their pristine state. If the expression is omitted, one-match searches (&quot;m?pattern?&quot;) are reset to match again. Only resets variables or searches in the current package. Always returns 1. Examples:  <pre>    reset 'X';      # reset all X variables
    reset 'a-z';    # reset lower case variables
    reset;          # just reset m?one-time? searches
    </pre> <p>Resetting &quot;A-Z&quot; is not recommended because you'll wipe out your @ARGV and @INC arrays and your %ENV hash.</p> <p>Resets only package variables; lexical variables are unaffected, but they clean themselves up on scope exit anyway, so you'll probably want to use them instead. See &quot;my&quot;.</p> </dd> 
<dt>return EXPR</dt> 
 
<dt>return</dt> 
<dd>Returns from a subroutine, &quot;eval&quot;, &quot;do FILE&quot;, &quot;sort&quot; block or regex eval block (but not a &quot;grep&quot;, &quot;map&quot;, or &quot;do BLOCK&quot; block) with the value given in EXPR. Evaluation of EXPR may be in list, scalar, or void context, depending on how the return value will be used, and the context may vary from one execution to the next (see &quot;wantarray&quot;). If no EXPR is given, returns an empty list in list context, the undefined value in scalar context, and (of course) nothing at all in void context. <p>(In the absence of an explicit &quot;return&quot;, a subroutine, &quot;eval&quot;, or &quot;do FILE&quot; automatically returns the value of the last expression evaluated.)</p> <p>Unlike most named operators, this is also exempt from the looks-like-a-function rule, so &quot;return (&quot;foo&quot;).&quot;bar&quot;&quot; will cause &quot;bar&quot; to be part of the argument to &quot;return&quot;.</p> </dd> 
<dt>reverse LIST</dt> 
<dd>In list context, returns a list value consisting of the elements of LIST in the opposite order. In scalar context, concatenates the elements of LIST and returns a string value with all characters in the opposite order.  <pre>    print join(&quot;, &quot;, reverse &quot;world&quot;, &quot;Hello&quot;); # Hello, world
    print scalar reverse &quot;dlrow ,&quot;, &quot;olleH&quot;;    # Hello, world
    </pre> <p>Used without arguments in scalar context, &quot;reverse&quot; reverses $_.</p>  <pre>    $_ = &quot;dlrow ,olleH&quot;;
    print reverse;                         # No output, list context
    print scalar reverse;                  # Hello, world
    </pre> <p>Note that reversing an array to itself (as in &quot;@a = reverse @a&quot;) will preserve non-existent elements whenever possible; i.e., for non-magical arrays or for tied arrays with &quot;EXISTS&quot; and &quot;DELETE&quot; methods.</p> <p>This operator is also handy for inverting a hash, although there are some caveats. If a value is duplicated in the original hash, only one of those can be represented as a key in the inverted hash. Also, this has to unwind one hash and build a whole new one, which may take some time on a large hash, such as from a DBM file.</p>  <pre>    my %by_name = reverse %by_address;  # Invert the hash
    </pre> </dd> 
<dt>rewinddir DIRHANDLE</dt> 
<dd>Sets the current position to the beginning of the directory for the &quot;readdir&quot; routine on DIRHANDLE. <p>Portability issues: &quot;rewinddir&quot; in perlport.</p> </dd> 
<dt>rindex STR,SUBSTR,POSITION</dt> 
 
<dt>rindex STR,SUBSTR</dt> 
<dd>Works just like &quot;index&quot; except that it returns the position of the <i>last</i> occurrence of SUBSTR in STR. If POSITION is specified, returns the last occurrence beginning at or before that position.</dd> 
<dt>rmdir FILENAME</dt> 
 
<dt>rmdir</dt> 
<dd>Deletes the directory specified by FILENAME if that directory is empty. If it succeeds it returns true; otherwise it returns false and sets $! (errno). If FILENAME is omitted, uses $_. <p>To remove a directory tree recursively (&quot;rm -rf&quot; on Unix) look at the &quot;rmtree&quot; function of the File::Path module.</p> </dd> 
<dt>s///</dt> 
<dd>The substitution operator. See &quot;Regexp Quote-Like Operators&quot; in perlop.</dd> 
<dt>say FILEHANDLE LIST</dt> 
 
<dt>say FILEHANDLE</dt> 
 
<dt>say LIST</dt> 
 
<dt>say</dt> 
<dd>Just like &quot;print&quot;, but implicitly appends a newline at the end of the LIST instead of any value &quot;$\&quot; might have. To use FILEHANDLE without a LIST to print the contents of $_ to it, you must use a bareword filehandle like &quot;FH&quot;, not an indirect one like $fh. <p>&quot;say&quot; is available only if the &quot;say&quot; feature is enabled or if it is prefixed with &quot;CORE::&quot;. The &quot;say&quot; feature is enabled automatically with a &quot;use v5.10&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>scalar EXPR</dt> 
<dd>Forces EXPR to be interpreted in scalar context and returns the value of EXPR.  <pre>    my @counts = ( scalar @a, scalar @b, scalar @c );
    </pre> <p>There is no equivalent operator to force an expression to be interpolated in list context because in practice, this is never needed. If you really wanted to do so, however, you could use the construction &quot;@{[ (some expression) ]}&quot;, but usually a simple &quot;(some expression)&quot; suffices.</p> <p>Because &quot;scalar&quot; is a unary operator, if you accidentally use a parenthesized list for the EXPR, this behaves as a scalar comma expression, evaluating all but the last element in void context and returning the final element evaluated in scalar context. This is seldom what you want.</p> <p>The following single statement:</p>  <pre>    print uc(scalar(foo(), $bar)), $baz;
    </pre> <p>is the moral equivalent of these two:</p>  <pre>    foo();
    print(uc($bar), $baz);
    </pre> <p>See perlop for more details on unary operators and the comma operator, and perldata for details on evaluating a hash in scalar context.</p> </dd> 
<dt>seek FILEHANDLE,POSITION,WHENCE</dt> 
<dd>Sets FILEHANDLE's position, just like the <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3) call of C &quot;stdio&quot;. FILEHANDLE may be an expression whose value gives the name of the filehandle. The values for WHENCE are 0 to set the new position <i>in bytes</i> to POSITION; 1 to set it to the current position plus POSITION; and 2 to set it to EOF plus POSITION, typically negative. For WHENCE you may use the constants &quot;SEEK_SET&quot;, &quot;SEEK_CUR&quot;, and &quot;SEEK_END&quot; (start of the file, current position, end of the file) from the Fcntl module. Returns 1 on success, false otherwise. <p>Note the emphasis on bytes: even if the filehandle has been set to operate on characters (for example using the :encoding(UTF-8) I/O layer), the &quot;seek&quot;, &quot;tell&quot;, and &quot;sysseek&quot; family of functions use byte offsets, not character offsets, because seeking to a character offset would be very slow in a UTF-8 file.</p> <p>If you want to position the file for &quot;sysread&quot; or &quot;syswrite&quot;, don't use &quot;seek&quot;, because buffering makes its effect on the file's read-write position unpredictable and non-portable. Use &quot;sysseek&quot; instead.</p> <p>Due to the rules and rigors of ANSI C, on some systems you have to do a seek whenever you switch between reading and writing. Amongst other things, this may have the effect of calling stdio's <b><a href="/docs/linux/man/3-clearerr/">clearerr</a></b>(3). A WHENCE of 1 (&quot;SEEK_CUR&quot;) is useful for not moving the file position:</p>  <pre>    seek($fh, 0, 1);
    </pre> <p>This is also useful for applications emulating &quot;tail -f&quot;. Once you hit EOF on your read and then sleep for a while, you (probably) have to stick in a dummy &quot;seek&quot; to reset things. The &quot;seek&quot; doesn't change the position, but it <i>does</i> clear the end-of-file condition on the handle, so that the next &quot;readline FILE&quot; makes Perl try again to read something. (We hope.)</p> <p>If that doesn't work (some I/O implementations are particularly cantankerous), you might need something like this:</p>  <pre>    for (;;) {
        for ($curpos = tell($fh); $_ = readline($fh);
             $curpos = tell($fh)) {
            # search for some stuff and put it into files
        }
        sleep($for_a_while);
        seek($fh, $curpos, 0);
    }
    </pre> </dd> 
<dt>seekdir DIRHANDLE,POS</dt> 
<dd>Sets the current position for the &quot;readdir&quot; routine on DIRHANDLE. POS must be a value returned by &quot;telldir&quot;. &quot;seekdir&quot; also has the same caveats about possible directory compaction as the corresponding system library routine.</dd> 
<dt>select FILEHANDLE</dt> 
 
<dt>select</dt> 
<dd>Returns the currently selected filehandle. If FILEHANDLE is supplied, sets the new current default filehandle for output. This has two effects: first, a &quot;write&quot;, &quot;print&quot;, or &quot;say&quot; without a filehandle will default to this FILEHANDLE. Second, references to variables related to output will refer to this output channel. <p>For example, to set the top-of-form format for more than one output channel, you might do the following:</p>  <pre>    select(REPORT1);
    $^ = 'report1_top';
    select(REPORT2);
    $^ = 'report2_top';
    </pre> <p>FILEHANDLE may be an expression whose value gives the name of the actual filehandle. Thus:</p>  <pre>    my $oldfh = select(STDERR); $| = 1; select($oldfh);
    </pre> <p>Some programmers may prefer to think of filehandles as objects with methods, preferring to write the last example as:</p>  <pre>    STDERR-&gt;autoflush(1);
    </pre> <p>(Prior to Perl version 5.14, you have to &quot;use IO::Handle;&quot; explicitly first.)</p> <p>Whilst you can use &quot;select&quot; to temporarily &quot;capture&quot; the output of &quot;print&quot; like this:</p>  <pre>    {
        my $old_handle = select $new_handle;
        # This goes to $new_handle:
        print &quot;ok 1\n&quot;;
        ...
        select $old_handle;
    }
    </pre> <p>you might find it easier to localize the typeglob instead:</p>  <pre>    {
        local *STDOUT = $new_handle;
        print &quot;ok 1\n&quot;;
        ...
    }
    </pre> <p>The two are not exactly equivalent, but the latter might be clearer and will restore STDOUT if the wrapped code dies. The difference is that in the former, the original STDOUT can still be accessed by explicitly using it in a &quot;print&quot; statement (as &quot;print STDOUT ...&quot;), whereas in the latter the meaning of the STDOUT handle itself has temporarily been changed.</p> <p>Portability issues: &quot;select&quot; in perlport.</p> </dd> 
<dt>select RBITS,WBITS,EBITS,TIMEOUT</dt> 
<dd>This calls the <b><a href="/docs/linux/man/2-select/">select</a></b>(2) syscall with the bit masks specified, which can be constructed using &quot;fileno&quot; and &quot;vec&quot;, along these lines:  <pre>    my $rin = my $win = my $ein = '';
    vec($rin, fileno(STDIN),  1) = 1;
    vec($win, fileno(STDOUT), 1) = 1;
    $ein = $rin | $win;
    </pre> <p>If you want to select on many filehandles, you may wish to write a subroutine like this:</p>  <pre>    sub fhbits {
        my @fhlist = @_;
        my $bits = &quot;&quot;;
        for my $fh (@fhlist) {
            vec($bits, fileno($fh), 1) = 1;
        }
        return $bits;
    }
    my $rin = fhbits(\*STDIN, $tty, $mysock);
    </pre> <p>The usual idiom is:</p>  <pre> my ($nfound, $timeleft) =
   select(my $rout = $rin, my $wout = $win, my $eout = $ein,
                                                          $timeout);
    </pre> <p>or to block until something becomes ready just do this</p>  <pre> my $nfound =
   select(my $rout = $rin, my $wout = $win, my $eout = $ein, undef);
    </pre> <p>Most systems do not bother to return anything useful in $timeleft, so calling &quot;select&quot; in scalar context just returns $nfound.</p> <p>Any of the bit masks can also be &quot;undef&quot;. The timeout, if specified, is in seconds, which may be fractional. Note: not all implementations are capable of returning the $timeleft. If not, they always return $timeleft equal to the supplied $timeout.</p> <p>You can effect a sleep of 250 milliseconds this way:</p>  <pre>    select(undef, undef, undef, 0.25);
    </pre> <p>Note that whether &quot;select&quot; gets restarted after signals (say, SIGALRM) is implementation-dependent. See also perlport for notes on the portability of &quot;select&quot;.</p> <p>On error, &quot;select&quot; behaves just like <b><a href="/docs/linux/man/2-select/">select</a></b>(2): it returns -1 and sets $!.</p> <p>On some Unixes, <b><a href="/docs/linux/man/2-select/">select</a></b>(2) may report a socket file descriptor as &quot;ready for reading&quot; even when no data is available, and thus any subsequent &quot;read&quot; would block. This can be avoided if you always use &quot;O_NONBLOCK&quot; on the socket. See <b><a href="/docs/linux/man/2-select/">select</a></b>(2) and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) for further details.</p> <p>The standard &quot;IO::Select&quot; module provides a user-friendlier interface to &quot;select&quot;, mostly because it does all the bit-mask work for you.</p> <p><b>WARNING</b>: One should not attempt to mix buffered I/O (like &quot;read&quot; or &quot;readline&quot;) with &quot;select&quot;, except as permitted by POSIX, and even then only on POSIX systems. You have to use &quot;sysread&quot; instead.</p> <p>Portability issues: &quot;select&quot; in perlport.</p> </dd> 
<dt>semctl ID,SEMNUM,CMD,ARG</dt> 
<dd>Calls the System V IPC function <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2). You'll probably have to say  <pre>    use IPC::SysV;
    </pre> <p>first to get the correct constant definitions. If CMD is IPC_STAT or GETALL, then ARG must be a variable that will hold the returned semid_ds structure or semaphore value array. Returns like &quot;ioctl&quot;: the undefined value for error, &quot;&quot;0 but true&quot;&quot; for zero, or the actual return value otherwise. The ARG must consist of a vector of native short integers, which may be created with &quot;pack(&quot;s!&quot;,(0)x$nsem)&quot;. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and &quot;IPC::Semaphore&quot;.</p> <p>Portability issues: &quot;semctl&quot; in perlport.</p> </dd> 
<dt>semget KEY,NSEMS,FLAGS</dt> 
<dd>Calls the System V IPC function <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2). Returns the semaphore id, or the undefined value on error. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and &quot;IPC::Semaphore&quot;. <p>Portability issues: &quot;semget&quot; in perlport.</p> </dd> 
<dt>semop KEY,OPSTRING</dt> 
<dd>Calls the System V IPC function <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) for semaphore operations such as signalling and waiting. OPSTRING must be a packed array of semop structures. Each semop structure can be generated with &quot;pack(&quot;s!3&quot;, $semnum, $semop, $semflag)&quot;. The length of OPSTRING implies the number of semaphore operations. Returns true if successful, false on error. As an example, the following code waits on semaphore $semnum of semaphore id $semid:  <pre>    my $semop = pack(&quot;s!3&quot;, $semnum, -1, 0);
    die &quot;Semaphore trouble: $!\n&quot; unless semop($semid, $semop);
    </pre> <p>To signal the semaphore, replace -1 with 1. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and &quot;IPC::Semaphore&quot;.</p> <p>Portability issues: &quot;semop&quot; in perlport.</p> </dd> 
<dt>send SOCKET,MSG,FLAGS,TO</dt> 
 
<dt>send SOCKET,MSG,FLAGS</dt> 
<dd>Sends a message on a socket. Attempts to send the scalar MSG to the SOCKET filehandle. Takes the same flags as the system call of the same name. On unconnected sockets, you must specify a destination to <i>send to</i>, in which case it does a <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) syscall. Returns the number of characters sent, or the undefined value on error. The <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) syscall is currently unimplemented. See &quot;UDP: Message Passing&quot; in perlipc for examples. <p>Note that if the socket has been marked as &quot;:utf8&quot;, &quot;send&quot; will throw an exception. The :encoding(...) layer implicitly introduces the &quot;:utf8&quot; layer. See &quot;binmode&quot;.</p> </dd> 
<dt>setpgrp PID,PGRP</dt> 
<dd>Sets the current process group for the specified PID, 0 for the current process. Raises an exception when used on a machine that doesn't implement POSIX <b><a href="/docs/linux/man/2-setpgid/">setpgid</a></b>(2) or BSD <b><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></b>(2). If the arguments are omitted, it defaults to &quot;0,0&quot;. Note that the BSD 4.2 version of &quot;setpgrp&quot; does not accept any arguments, so only &quot;setpgrp(0,0)&quot; is portable. See also POSIX::setsid(). <p>Portability issues: &quot;setpgrp&quot; in perlport.</p> </dd> 
<dt>setpriority WHICH,WHO,PRIORITY</dt> 
<dd>Sets the current priority for a process, a process group, or a user. (See <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2).) Raises an exception when used on a machine that doesn't implement <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2). <p>&quot;WHICH&quot; can be any of &quot;PRIO_PROCESS&quot;, &quot;PRIO_PGRP&quot; or &quot;PRIO_USER&quot; imported from &quot;RESOURCE CONSTANTS&quot; in POSIX.</p> <p>Portability issues: &quot;setpriority&quot; in perlport.</p> </dd> 
<dt>setsockopt SOCKET,LEVEL,OPTNAME,OPTVAL</dt> 
<dd>Sets the socket option requested. Returns &quot;undef&quot; on error. Use integer constants provided by the &quot;Socket&quot; module for LEVEL and OPNAME. Values for LEVEL can also be obtained from getprotobyname. OPTVAL might either be a packed string or an integer. An integer OPTVAL is shorthand for pack(&quot;i&quot;, OPTVAL). <p>An example disabling Nagle's algorithm on a socket:</p>  <pre>    use Socket qw(IPPROTO_TCP TCP_NODELAY);
    setsockopt($socket, IPPROTO_TCP, TCP_NODELAY, 1);
    </pre> <p>Portability issues: &quot;setsockopt&quot; in perlport.</p> </dd> 
<dt>shift ARRAY</dt> 
 
<dt>shift</dt> 
<dd>Removes and returns the <b>first</b> element of an array. This shortens the array by one and moves everything down.  <pre>    my @arr  = ('cat', 'dog');
    my $item = shift(@arr); # 'cat'
    # @arr is now ('dog');
    </pre> <p>Returns &quot;undef&quot; if the array is empty.</p> <p><b>Note:</b> &quot;shift&quot; may also return &quot;undef&quot; if the first element in the array is &quot;undef&quot;.</p>  <pre>    my @arr  = (undef, 'two', 'three');
    my $item = shift(@arr); # undef
    </pre> <p>If ARRAY is omitted, &quot;shift&quot; operates on the @ARGV array in the main program, and the @_ array in subroutines. &quot;shift&quot; will operate on the @ARGV array in &quot;eval STRING&quot;, &quot;BEGIN {}&quot;, &quot;INIT {}&quot;, &quot;CHECK {}&quot; blocks.</p> <p>Starting with Perl 5.14, an experimental feature allowed &quot;shift&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> <p>See also &quot;unshift&quot;, &quot;push&quot;, and &quot;pop&quot;. &quot;shift&quot; and &quot;unshift&quot; do the same thing to the left end of an array that &quot;pop&quot; and &quot;push&quot; do to the right end.</p> </dd> 
<dt>shmctl ID,CMD,ARG</dt> 
<dd>Calls the System V IPC function shmctl. You'll probably have to say  <pre>    use IPC::SysV;
    </pre> <p>first to get the correct constant definitions. If CMD is &quot;IPC_STAT&quot;, then ARG must be a variable that will hold the returned &quot;shmid_ds&quot; structure. Returns like ioctl: &quot;undef&quot; for error; &quot;0 but true&quot; for zero; and the actual return value otherwise. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot;.</p> <p>Portability issues: &quot;shmctl&quot; in perlport.</p> </dd> 
<dt>shmget KEY,SIZE,FLAGS</dt> 
<dd>Calls the System V IPC function shmget. Returns the shared memory segment id, or &quot;undef&quot; on error. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot;. <p>Portability issues: &quot;shmget&quot; in perlport.</p> </dd> 
<dt>shmread ID,VAR,POS,SIZE</dt> 
 
<dt>shmwrite ID,STRING,POS,SIZE</dt> 
<dd>Reads or writes the System V shared memory segment ID starting at position POS for size SIZE by attaching to it, copying in/out, and detaching from it. When reading, VAR must be a variable that will hold the data read. When writing, if STRING is too long, only SIZE bytes are used; if STRING is too short, nulls are written to fill out SIZE bytes. Return true if successful, false on error. &quot;shmread&quot; taints the variable. See also &quot;SysV IPC&quot; in perlipc and the documentation for &quot;IPC::SysV&quot; and the &quot;IPC::Shareable&quot; module from CPAN. <p>Portability issues: &quot;shmread&quot; in perlport and &quot;shmwrite&quot; in perlport.</p> </dd> 
<dt>shutdown SOCKET,HOW</dt> 
<dd>Shuts down a socket connection in the manner indicated by HOW, which has the same interpretation as in the syscall of the same name.  <pre>    shutdown($socket, 0);    # I/we have stopped reading data
    shutdown($socket, 1);    # I/we have stopped writing data
    shutdown($socket, 2);    # I/we have stopped using this socket
    </pre> <p>This is useful with sockets when you want to tell the other side you're done writing but not done reading, or vice versa. It's also a more insistent form of close because it also disables the file descriptor in any forked copies in other processes.</p> <p>Returns 1 for success; on error, returns &quot;undef&quot; if the first argument is not a valid filehandle, or returns 0 and sets $! for any other failure.</p> </dd> 
<dt>sin EXPR</dt> 
 
<dt>sin</dt> 
<dd>Returns the sine of EXPR (expressed in radians). If EXPR is omitted, returns sine of $_. <p>For the inverse sine operation, you may use the &quot;Math::Trig::asin&quot; function, or use this relation:</p>  <pre>    sub asin { atan2($_[0], sqrt(1 - $_[0] * $_[0])) }
    </pre> </dd> 
<dt>sleep EXPR</dt> 
 
<dt>sleep</dt> 
<dd>Causes the script to sleep for (integer) EXPR seconds, or forever if no argument is given. Returns the integer number of seconds actually slept. <p>EXPR should be a positive integer. If called with a negative integer, &quot;sleep&quot; does not sleep but instead emits a warning, sets $! (&quot;errno&quot;), and returns zero.</p> <p>If called with a non-integer, the fractional part is ignored.</p> <p>&quot;sleep 0&quot; is permitted, but a function call to the underlying platform implementation still occurs, with any side effects that may have. &quot;sleep 0&quot; is therefore not exactly identical to not sleeping at all.</p> <p>May be interrupted if the process receives a signal such as &quot;SIGALRM&quot;.</p>  <pre>    eval {
        local $SIG{ALRM} = sub { die &quot;Alarm!\n&quot; };
        sleep;
    };
    die $@ unless $@ eq &quot;Alarm!\n&quot;;
    </pre> <p>You probably cannot mix &quot;alarm&quot; and &quot;sleep&quot; calls, because &quot;sleep&quot; is often implemented using &quot;alarm&quot;.</p> <p>On some older systems, it may sleep up to a full second less than what you requested, depending on how it counts seconds. Most modern systems always sleep the full amount. They may appear to sleep longer than that, however, because your process might not be scheduled right away in a busy multitasking system.</p> <p>For delays of finer granularity than one second, the Time::HiRes module (from CPAN, and starting from Perl 5.8 part of the standard distribution) provides &quot;usleep&quot;. You may also use Perl's four-argument version of &quot;select&quot; leaving the first three arguments undefined, or you might be able to use the &quot;syscall&quot; interface to access <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) if your system supports it. See perlfaq8 for details.</p> <p>See also the POSIX module's &quot;pause&quot; function.</p> </dd> 
<dt>socket SOCKET,DOMAIN,TYPE,PROTOCOL</dt> 
<dd>Opens a socket of the specified kind and attaches it to filehandle SOCKET. DOMAIN, TYPE, and PROTOCOL are specified the same as for the syscall of the same name. You should &quot;use Socket&quot; first to get the proper definitions imported. See the examples in &quot;Sockets: Client/Server Communication&quot; in perlipc. <p>On systems that support a close-on-exec flag on files, the flag will be set for the newly opened file descriptor, as determined by the value of $^F. See &quot;$^F&quot; in perlvar.</p> </dd> 
<dt>socketpair SOCKET1,SOCKET2,DOMAIN,TYPE,PROTOCOL</dt> 
<dd>Creates an unnamed pair of sockets in the specified domain, of the specified type. DOMAIN, TYPE, and PROTOCOL are specified the same as for the syscall of the same name. If unimplemented, raises an exception. Returns true if successful. <p>On systems that support a close-on-exec flag on files, the flag will be set for the newly opened file descriptors, as determined by the value of $^F. See &quot;$^F&quot; in perlvar.</p> <p>Some systems define &quot;pipe&quot; in terms of &quot;socketpair&quot;, in which a call to &quot;pipe($rdr, $wtr)&quot; is essentially:</p>  <pre>    use Socket;
    socketpair(my $rdr, my $wtr, AF_UNIX, SOCK_STREAM, PF_UNSPEC);
    shutdown($rdr, 1);        # no more writing for reader
    shutdown($wtr, 0);        # no more reading for writer
    </pre> <p>See perlipc for an example of socketpair use. Perl 5.8 and later will emulate socketpair using IP sockets to localhost if your system implements sockets but not socketpair.</p> <p>Portability issues: &quot;socketpair&quot; in perlport.</p> </dd> 
<dt>sort SUBNAME LIST</dt> 
 
<dt>sort BLOCK LIST</dt> 
 
<dt>sort LIST</dt> 
<dd>In list context, this sorts the LIST and returns the sorted list value. In scalar context, the behaviour of &quot;sort&quot; is undefined. <p>If SUBNAME or BLOCK is omitted, &quot;sort&quot;s in standard string comparison order. If SUBNAME is specified, it gives the name of a subroutine that returns a numeric value less than, equal to, or greater than 0, depending on how the elements of the list are to be ordered. (The &quot;&lt;=&gt;&quot; and &quot;cmp&quot; operators are extremely useful in such routines.) SUBNAME may be a scalar variable name (unsubscripted), in which case the value provides the name of (or a reference to) the actual subroutine to use. In place of a SUBNAME, you can provide a BLOCK as an anonymous, in-line sort subroutine.</p> <p>If the subroutine's prototype is &quot;($$)&quot;, the elements to be compared are passed by reference in @_, as for a normal subroutine. This is slower than unprototyped subroutines, where the elements to be compared are passed into the subroutine as the package global variables $a and $b (see example below).</p> <p>If the subroutine is an XSUB, the elements to be compared are pushed on to the stack, the way arguments are usually passed to XSUBs. $a and $b are not set.</p> <p>If two or more elements of LIST compare the same (i.e. the comparison operation returns 0 for them), they retain the relative order they had in LIST. In other words, sorting is stable (and has been since v5.8.0).</p> <p>The values to be compared are always passed by reference and should not be modified.</p> <p>You also cannot exit out of the sort block or subroutine using any of the loop control operators described in perlsyn or with &quot;goto&quot;.</p> <p>When &quot;use locale&quot; (but not &quot;use locale ':not_characters'&quot;) is in effect, &quot;sort LIST&quot; sorts LIST according to the current collation locale. See perllocale.</p> <p>&quot;sort&quot; returns aliases into the original list, much as a for loop's index variable aliases the list elements. That is, modifying an element of a list returned by &quot;sort&quot; (for example, in a &quot;foreach&quot;, &quot;map&quot; or &quot;grep&quot;) actually modifies the element in the original list. This is usually something to be avoided when writing clear code.</p> <p>Examples:</p>  <pre>    # sort lexically
    my @articles = sort @files;
    # same thing, but with explicit sort routine
    my @articles = sort {$a cmp $b} @files;
    # now case-insensitively
    my @articles = sort {fc($a) cmp fc($b)} @files;
    # same thing in reversed order
    my @articles = sort {$b cmp $a} @files;
    # sort numerically ascending
    my @articles = sort {$a &lt;=&gt; $b} @files;
    # sort numerically descending
    my @articles = sort {$b &lt;=&gt; $a} @files;
    # this sorts the %age hash by value instead of key
    # using an in-line function
    my @eldest = sort { $age{$b} &lt;=&gt; $age{$a} } keys %age;
    # sort using explicit subroutine name
    sub byage {
        $age{$a} &lt;=&gt; $age{$b};  # presuming numeric
    }
    my @sortedclass = sort byage @class;
    sub backwards { $b cmp $a }
    my @harry  = qw(dog cat x Cain Abel);
    my @george = qw(gone chased yz Punished Axed);
    print sort @harry;
        # prints AbelCaincatdogx
    print sort backwards @harry;
        # prints xdogcatCainAbel
    print sort @george, 'to', @harry;
        # prints AbelAxedCainPunishedcatchaseddoggonetoxyz
    # inefficiently sort by descending numeric compare using
    # the first integer after the first = sign, or the
    # whole record case-insensitively otherwise
    my @new = sort {
        ($b =~ /=(\d+)/)[0] &lt;=&gt; ($a =~ /=(\d+)/)[0]
                            ||
                    fc($a)  cmp  fc($b)
    } @old;
    # same thing, but much more efficiently;
    # we'll build auxiliary indices instead
    # for speed
    my (@nums, @caps);
    for (@old) {
        push @nums, ( /=(\d+)/ ? $1 : undef );
        push @caps, fc($_);
    }
    my @new = @old[ sort {
                           $nums[$b] &lt;=&gt; $nums[$a]
                                    ||
                           $caps[$a] cmp $caps[$b]
                         } 0..$#old
                  ];
    # same thing, but without any temps
    my @new = map { $_-&gt;[0] }
           sort { $b-&gt;[1] &lt;=&gt; $a-&gt;[1]
                           ||
                  $a-&gt;[2] cmp $b-&gt;[2]
           } map { [$_, /=(\d+)/, fc($_)] } @old;
    # using a prototype allows you to use any comparison subroutine
    # as a sort subroutine (including other package's subroutines)
    package Other;
    sub backwards ($$) { $_[1] cmp $_[0]; }  # $a and $b are
                                             # not set here
    package main;
    my @new = sort Other::backwards @old;
    ## using a prototype with function signature
    use feature 'signatures';
    sub function_with_signature :prototype($$) ($one, $two) {
        return $one &lt;=&gt; $two
    }
    my @new = sort function_with_signature @old;
    </pre> <p>Warning: syntactical care is required when sorting the list returned from a function. If you want to sort the list returned by the function call find_records(@key), you can use:</p>  <pre>    my @contact = sort { $a cmp $b } find_records @key;
    my @contact = sort +find_records(@key);
    my @contact = sort &amp;find_records(@key);
    my @contact = sort(find_records(@key));
    </pre> <p>If instead you want to sort the array @key with the comparison routine find_records() then you can use:</p>  <pre>    my @contact = sort { find_records() } @key;
    my @contact = sort find_records(@key);
    my @contact = sort(find_records @key);
    my @contact = sort(find_records (@key));
    </pre> <p>$a and $b are set as package globals in the package the <b>sort()</b> is called from. That means $main::a and $main::b (or $::a and $::b) in the &quot;main&quot; package, $FooPack::a and $FooPack::b in the &quot;FooPack&quot; package, etc. If the sort block is in scope of a &quot;my&quot; or &quot;state&quot; declaration of $a and/or $b, you <i>must</i> spell out the full name of the variables in the sort block :</p>  <pre>   package main;
   my $a = &quot;C&quot;; # DANGER, Will Robinson, DANGER !!!
   print sort { $a cmp $b }               qw(A C E G B D F H);
                                          # WRONG
   sub badlexi { $a cmp $b }
   print sort badlexi                     qw(A C E G B D F H);
                                          # WRONG
   # the above prints BACFEDGH or some other incorrect ordering
   print sort { $::a cmp $::b }           qw(A C E G B D F H);
                                          # OK
   print sort { our $a cmp our $b }       qw(A C E G B D F H);
                                          # also OK
   print sort { our ($a, $b); $a cmp $b } qw(A C E G B D F H);
                                          # also OK
   sub lexi { our $a cmp our $b }
   print sort lexi                        qw(A C E G B D F H);
                                          # also OK
   # the above print ABCDEFGH
    </pre> <p>With proper care you may mix package and my (or state) $a and/or $b:</p>  <pre>   my $a = {
      tiny   =&gt; -2,
      small  =&gt; -1,
      normal =&gt; 0,
      big    =&gt; 1,
      huge   =&gt; 2
   };
   say sort { $a-&gt;{our $a} &lt;=&gt; $a-&gt;{our $b} }
       qw{ huge normal tiny small big};
   # prints tinysmallnormalbighuge
    </pre> <p>$a and $b are implicitly local to the <b>sort()</b> execution and regain their former values upon completing the sort.</p> <p>Sort subroutines written using $a and $b are bound to their calling package. It is possible, but of limited interest, to define them in a different package, since the subroutine must still refer to the calling package's $a and $b :</p>  <pre>   package Foo;
   sub lexi { $Bar::a cmp $Bar::b }
   package Bar;
   ... sort Foo::lexi ...
    </pre> <p>Use the prototyped versions (see above) for a more generic alternative.</p> <p>The comparison function is required to behave. If it returns inconsistent results (sometimes saying $x[1] is less than $x[2] and sometimes saying the opposite, for example) the results are not well-defined.</p> <p>Because &quot;&lt;=&gt;&quot; returns &quot;undef&quot; when either operand is &quot;NaN&quot; (not-a-number), be careful when sorting with a comparison function like &quot;$a &lt;=&gt; $b&quot; any lists that might contain a &quot;NaN&quot;. The following example takes advantage that &quot;NaN != NaN&quot; to eliminate any &quot;NaN&quot;s from the input list.</p>  <pre>    my @result = sort { $a &lt;=&gt; $b } grep { $_ == $_ } @input;
    </pre> <p>In the current version of Perl, the &quot;sort&quot; function is implemented via the mergesort algorithm.</p> </dd> 
<dt>splice ARRAY,OFFSET,LENGTH,LIST</dt> 
 
<dt>splice ARRAY,OFFSET,LENGTH</dt> 
 
<dt>splice ARRAY,OFFSET</dt> 
 
<dt>splice ARRAY</dt> 
<dd>Removes the elements designated by OFFSET and LENGTH from an array, and replaces them with the elements of LIST, if any. In list context, returns the elements removed from the array. In scalar context, returns the last element removed, or &quot;undef&quot; if no elements are removed. The array grows or shrinks as necessary. If OFFSET is negative then it starts that far from the end of the array. If LENGTH is omitted, removes everything from OFFSET onward. If LENGTH is negative, removes the elements from OFFSET onward except for -LENGTH elements at the end of the array. If both OFFSET and LENGTH are omitted, removes everything. If OFFSET is past the end of the array and a LENGTH was provided, Perl issues a warning, and splices at the end of the array. <p>The following equivalences hold (assuming &quot;$#a &gt;= $i&quot; )</p>  <pre>    push(@a,$x,$y)      splice(@a,@a,0,$x,$y)
    pop(@a)             splice(@a,-1)
    shift(@a)           splice(@a,0,1)
    unshift(@a,$x,$y)   splice(@a,0,0,$x,$y)
    $a[$i] = $y         splice(@a,$i,1,$y)
    </pre> <p>&quot;splice&quot; can be used, for example, to implement n-ary queue processing:</p>  <pre>    sub nary_print {
      my $n = shift;
      while (my @next_n = splice @_, 0, $n) {
        say join q{ -- }, @next_n;
      }
    }
    nary_print(3, qw(a b c d e f g h));
    # prints:
    #   a -- b -- c
    #   d -- e -- f
    #   g -- h
    </pre> <p>Starting with Perl 5.14, an experimental feature allowed &quot;splice&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> </dd> 
<dt>split /PATTERN/,EXPR,LIMIT</dt> 
 
<dt>split /PATTERN/,EXPR</dt> 
 
<dt>split /PATTERN/</dt> 
 
<dt>split</dt> 
<dd>Splits the string EXPR into a list of strings and returns the list in list context, or the size of the list in scalar context. (Prior to Perl 5.11, it also overwrote @_ with the list in void and scalar context. If you target old perls, beware.) <p>If only PATTERN is given, EXPR defaults to $_.</p> <p>Anything in EXPR that matches PATTERN is taken to be a separator that separates the EXPR into substrings (called &quot;<i>fields</i>&quot;) that do <b>not</b> include the separator. Note that a separator may be longer than one character or even have no characters at all (the empty string, which is a zero-width match).</p> <p>The PATTERN need not be constant; an expression may be used to specify a pattern that varies at runtime.</p> <p>If PATTERN matches the empty string, the EXPR is split at the match position (between characters). As an example, the following:</p>  <pre>    my @x = split(/b/, &quot;abc&quot;); # (&quot;a&quot;, &quot;c&quot;)
    </pre> <p>uses the &quot;b&quot; in 'abc' as a separator to produce the list (&quot;a&quot;, &quot;c&quot;). However, this:</p>  <pre>    my @x = split(//, &quot;abc&quot;); # (&quot;a&quot;, &quot;b&quot;, &quot;c&quot;)
    </pre> <p>uses empty string matches as separators; thus, the empty string may be used to split EXPR into a list of its component characters.</p> <p>As a special case for &quot;split&quot;PATTERN/,EXPR,LIMIT&gt;, the empty pattern given in match operator syntax (&quot;//&quot;) specifically matches the empty string, which is contrary to its usual interpretation as the last successful match.</p> <p>If PATTERN is &quot;/^/&quot;, then it is treated as if it used the multiline modifier (&quot;/^/m&quot;), since it isn't much use otherwise.</p> <p>&quot;/m&quot; and any of the other pattern modifiers valid for &quot;qr&quot; (summarized in &quot;qr/STRING/msixpodualn&quot; in perlop) may be specified explicitly.</p> <p>As another special case, &quot;split&quot;PATTERN/,EXPR,LIMIT&gt; emulates the default behavior of the command line tool <b>awk</b> when the PATTERN is either omitted or a string composed of a single space character (such as ' ' or &quot;\x20&quot;, but not e.g. &quot;/ /&quot;). In this case, any leading whitespace in EXPR is removed before splitting occurs, and the PATTERN is instead treated as if it were &quot;/\s+/&quot;; in particular, this means that <i>any</i> contiguous whitespace (not just a single space character) is used as a separator.</p>  <pre>    my @x = split(&quot; &quot;, &quot;  Quick brown fox\n&quot;);
    # (&quot;Quick&quot;, &quot;brown&quot;, &quot;fox&quot;)
    my @x = split(&quot; &quot;, &quot;RED\tGREEN\tBLUE&quot;);
    # (&quot;RED&quot;, &quot;GREEN&quot;, &quot;BLUE&quot;)
    </pre> <p>Using split in this fashion is very similar to how &quot;qw//&quot; works.</p> <p>However, this special treatment can be avoided by specifying the pattern &quot;/ /&quot; instead of the string &quot; &quot;, thereby allowing only a single space character to be a separator. In earlier Perls this special case was restricted to the use of a plain &quot; &quot; as the pattern argument to split; in Perl 5.18.0 and later this special case is triggered by any expression which evaluates to the simple string &quot; &quot;.</p> <p>As of Perl 5.28, this special-cased whitespace splitting works as expected in the scope of &quot;use feature 'unicode_strings'&quot;. In previous versions, and outside the scope of that feature, it exhibits &quot;The &quot;Unicode Bug&quot;&quot; in perlunicode: characters that are whitespace according to Unicode rules but not according to ASCII rules can be treated as part of fields rather than as field separators, depending on the string's internal encoding.</p> <p>As of Perl 5.39.9 the &quot;/x&quot; default modifier does NOT affect &quot;split STRING&quot; but does affect &quot;split PATTERN&quot;, this means that &quot;split &quot; &quot;&quot; will produce the expected <i>awk</i> emulation regardless as to whether it is used in the scope of a &quot;use re &quot;/x&quot;&quot; statement. If you want to split by spaces under &quot;use re &quot;/x&quot;&quot; you must do something like &quot;split /(?-x: )/&quot; or &quot;split /\x{20}/&quot; instead of &quot;split / /&quot;.</p> <p>If omitted, PATTERN defaults to a single space, &quot; &quot;, triggering the previously described <i>awk</i> emulation.</p> <p>If LIMIT is specified and positive, it represents the maximum number of fields into which the EXPR may be split; in other words, LIMIT is one greater than the maximum number of times EXPR may be split. Thus, the LIMIT value 1 means that EXPR may be split a maximum of zero times, producing a maximum of one field (namely, the entire value of EXPR). For instance:</p>  <pre>    my @x = split(/,/, &quot;a,b,c&quot;, 1); # (&quot;a,b,c&quot;)
    my @x = split(/,/, &quot;a,b,c&quot;, 2); # (&quot;a&quot;, &quot;b,c&quot;)
    my @x = split(/,/, &quot;a,b,c&quot;, 3); # (&quot;a&quot;, &quot;b&quot;, &quot;c&quot;)
    my @x = split(/,/, &quot;a,b,c&quot;, 4); # (&quot;a&quot;, &quot;b&quot;, &quot;c&quot;)
    </pre> <p>If LIMIT is negative, it is treated as if it were instead arbitrarily large; as many fields as possible are produced.</p> <p>If LIMIT is omitted (or, equivalently, zero), then it is usually treated as if it were instead negative but with the exception that trailing empty fields are stripped (empty leading fields are always preserved); if all fields are empty, then all fields are considered to be trailing (and are thus stripped in this case). Thus, the following:</p>  <pre>    my @x = split(/,/, &quot;a,b,c,,,&quot;); # (&quot;a&quot;, &quot;b&quot;, &quot;c&quot;)
    </pre> <p>produces only a three element list.</p>  <pre>    my @x = split(/,/, &quot;a,b,c,,,&quot;, -1); # (&quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;&quot;, &quot;&quot;, &quot;&quot;)
    </pre> <p>produces a six element list.</p> <p>In time-critical applications, it is worthwhile to avoid splitting into more fields than necessary. Thus, when assigning to a list, if LIMIT is omitted (or zero), then LIMIT is treated as though it were one larger than the number of variables in the list; for the following, LIMIT is implicitly 3:</p>  <pre>    my ($login, $passwd) = split(/:/);
    </pre> <p>Note that splitting an EXPR that evaluates to the empty string always produces zero fields, regardless of the LIMIT specified.</p> <p>An empty leading field is produced when there is a positive-width match at the beginning of EXPR. For instance:</p>  <pre>    my @x = split(/ /, &quot; abc&quot;); # (&quot;&quot;, &quot;abc&quot;)
    </pre> <p>splits into two elements. However, a zero-width match at the beginning of EXPR never produces an empty field, so that:</p>  <pre>    my @x = split(//, &quot; abc&quot;); # (&quot; &quot;, &quot;a&quot;, &quot;b&quot;, &quot;c&quot;)
    </pre> <p>splits into four elements instead of five.</p> <p>An empty trailing field, on the other hand, is produced when there is a match at the end of EXPR, regardless of the length of the match (of course, unless a non-zero LIMIT is given explicitly, such fields are removed, as in the last example). Thus:</p>  <pre>    my @x = split(//, &quot; abc&quot;, -1); # (&quot; &quot;, &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;&quot;)
    </pre> <p>If the PATTERN contains capturing groups, then for each separator, an additional field is produced for each substring captured by a group (in the order in which the groups are specified, as per backreferences); if any group does not match, then it captures the &quot;undef&quot; value instead of a substring. Also, note that any such additional field is produced whenever there is a separator (that is, whenever a split occurs), and such an additional field does <b>not</b> count towards the LIMIT. Consider the following expressions evaluated in list context (each returned list is provided in the associated comment):</p>  <pre>    my @x = split(/-|,/    , &quot;1-10,20&quot;, 3);
    # (&quot;1&quot;, &quot;10&quot;, &quot;20&quot;)
    my @x = split(/(-|,)/  , &quot;1-10,20&quot;, 3);
    # (&quot;1&quot;, &quot;-&quot;, &quot;10&quot;, &quot;,&quot;, &quot;20&quot;)
    my @x = split(/-|(,)/  , &quot;1-10,20&quot;, 3);
    # (&quot;1&quot;, undef, &quot;10&quot;, &quot;,&quot;, &quot;20&quot;)
    my @x = split(/(-)|,/  , &quot;1-10,20&quot;, 3);
    # (&quot;1&quot;, &quot;-&quot;, &quot;10&quot;, undef, &quot;20&quot;)
    my @x = split(/(-)|(,)/, &quot;1-10,20&quot;, 3);
    # (&quot;1&quot;, &quot;-&quot;, undef, &quot;10&quot;, undef, &quot;,&quot;, &quot;20&quot;)
    </pre> </dd> 
<dt>sprintf FORMAT, LIST</dt> 
<dd>Returns a string formatted by the usual &quot;printf&quot; conventions of the C library function &quot;sprintf&quot;. See below for more details and see <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) or <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) on your system for an explanation of the general principles. <p>For example:</p>  <pre>        # Format number with up to 8 leading zeroes
        my $result = sprintf(&quot;%08d&quot;, $number);
        # Round number to 3 digits after decimal point
        my $rounded = sprintf(&quot;%.3f&quot;, $number);
    </pre> <p>Perl does its own &quot;sprintf&quot; formatting: it emulates the C function <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3), but doesn't use it except for floating-point numbers, and even then only standard modifiers are allowed. Non-standard extensions in your local <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) are therefore unavailable from Perl.</p> <p>Unlike &quot;printf&quot;, &quot;sprintf&quot; does not do what you probably mean when you pass it an array as your first argument. The array is given scalar context, and instead of using the 0th element of the array as the format, Perl will use the count of elements in the array as the format, which is almost never useful.</p> <p>Perl's &quot;sprintf&quot; permits the following universally-known conversions:</p>  <pre>   %%    a percent sign
   %c    a character with the given number
   %s    a string
   %d    a signed integer, in decimal
   %u    an unsigned integer, in decimal
   %o    an unsigned integer, in octal
   %x    an unsigned integer, in hexadecimal
   %e    a floating-point number, in scientific notation
   %f    a floating-point number, in fixed decimal notation
   %g    a floating-point number, in %e or %f notation
    </pre> <p>In addition, Perl permits the following widely-supported conversions:</p>  <pre>   %X    like %x, but using upper-case letters
   %E    like %e, but using an upper-case &quot;E&quot;
   %G    like %g, but with an upper-case &quot;E&quot; (if applicable)
   %b    an unsigned integer, in binary
   %B    like %b, but using an upper-case &quot;B&quot; with the # flag
   %p    a pointer (outputs the Perl value's address in hexadecimal)
   %n    special: *stores* the number of characters output so far
         into the next argument in the parameter list
   %a    hexadecimal floating point
   %A    like %a, but using upper-case letters
   %i    a synonym for %d
   %D    a synonym for %ld
   %U    a synonym for %lu
   %O    a synonym for %lo
   %F    a synonym for %f
    </pre> <p>Note that the number of exponent digits in the scientific notation produced by %e, %E, %g and %G for numbers with the modulus of the exponent less than 100 is system-dependent: it may be three or less (zero-padded as necessary). In other words, 1.23 times ten to the 99th may be either &quot;1.23e99&quot; or &quot;1.23e099&quot;. Similarly for %a and %A: the exponent or the hexadecimal digits may float: especially the &quot;long doubles&quot; Perl configuration option may cause surprises.</p> <p>Between the &quot;%&quot; and the format letter, you may specify several additional attributes controlling the interpretation of the format. In order, these are:</p> </dd>
</dl> <dl> 
<dt>format parameter index</dt> 
<dd>An explicit format parameter index, such as &quot;2$&quot;. By default sprintf will format the next unused argument in the list, but this allows you to take the arguments out of order:  <pre>  printf '%2$d %1$d', 12, 34;      # prints &quot;34 12&quot;
  printf '%3$d %d %1$d', 1, 2, 3;  # prints &quot;3 1 1&quot;
    </pre> </dd> 
<dt>flags</dt> 
<dd>one or more of:  <pre>   space   prefix non-negative number with a space
   +       prefix non-negative number with a plus sign
   -       left-justify within the field
   0       use zeros, not spaces, to right-justify
   #       ensure the leading &quot;0&quot; for any octal,
           prefix non-zero hexadecimal with &quot;0x&quot; or &quot;0X&quot;,
           prefix non-zero binary with &quot;0b&quot; or &quot;0B&quot;
    </pre> <p>For example:</p>  <pre>  printf '&lt;% d&gt;',  12;   # prints &quot;&lt; 12&gt;&quot;
  printf '&lt;% d&gt;',   0;   # prints &quot;&lt; 0&gt;&quot;
  printf '&lt;% d&gt;', -12;   # prints &quot;&lt;-12&gt;&quot;
  printf '&lt;%+d&gt;',  12;   # prints &quot;&lt;+12&gt;&quot;
  printf '&lt;%+d&gt;',   0;   # prints &quot;&lt;+0&gt;&quot;
  printf '&lt;%+d&gt;', -12;   # prints &quot;&lt;-12&gt;&quot;
  printf '&lt;%6s&gt;',  12;   # prints &quot;&lt;    12&gt;&quot;
  printf '&lt;%-6s&gt;', 12;   # prints &quot;&lt;12    &gt;&quot;
  printf '&lt;%06s&gt;', 12;   # prints &quot;&lt;000012&gt;&quot;
  printf '&lt;%#o&gt;',  12;   # prints &quot;&lt;014&gt;&quot;
  printf '&lt;%#x&gt;',  12;   # prints &quot;&lt;0xc&gt;&quot;
  printf '&lt;%#X&gt;',  12;   # prints &quot;&lt;0XC&gt;&quot;
  printf '&lt;%#b&gt;',  12;   # prints &quot;&lt;0b1100&gt;&quot;
  printf '&lt;%#B&gt;',  12;   # prints &quot;&lt;0B1100&gt;&quot;
    </pre> <p>When a space and a plus sign are given as the flags at once, the space is ignored.</p>  <pre>  printf '&lt;%+ d&gt;', 12;   # prints &quot;&lt;+12&gt;&quot;
  printf '&lt;% +d&gt;', 12;   # prints &quot;&lt;+12&gt;&quot;
    </pre> <p>When the # flag and a precision are given in the %o conversion, the precision is incremented if it's necessary for the leading &quot;0&quot;.</p>  <pre>  printf '&lt;%#.5o&gt;', 012;      # prints &quot;&lt;00012&gt;&quot;
  printf '&lt;%#.5o&gt;', 012345;   # prints &quot;&lt;012345&gt;&quot;
  printf '&lt;%#.0o&gt;', 0;        # prints &quot;&lt;0&gt;&quot;
    </pre> </dd> 
<dt>vector flag</dt> 
<dd>This flag tells Perl to interpret the supplied string as a vector of integers, one for each character in the string. Perl applies the format to each integer in turn, then joins the resulting strings with a separator (a dot &quot;.&quot; by default). This can be useful for displaying ordinal values of characters in arbitrary strings:  <pre>  printf &quot;%vd&quot;, &quot;AB\x{100}&quot;;           # prints &quot;65.66.256&quot;
  printf &quot;version is v%vd\n&quot;, $^V;     # Perl's version
    </pre> <p>Put an asterisk &quot;*&quot; before the &quot;v&quot; to override the string to use to separate the numbers:</p>  <pre>  printf &quot;address is %*vX\n&quot;, &quot;:&quot;, $addr;   # IPv6 address
  printf &quot;bits are %0*v8b\n&quot;, &quot; &quot;, $bits;   # random bitstring
    </pre> <p>You can also explicitly specify the argument number to use for the join string using something like &quot;*2$v&quot;; for example:</p>  <pre>  printf '%*4$vX %*4$vX %*4$vX',       # 3 IPv6 addresses
          @addr[1..3], &quot;:&quot;;
    </pre> </dd> 
<dt>(minimum) width</dt> 
<dd>Arguments are usually formatted to be only as wide as required to display the given value. You can override the width by putting a number here, or get the width from the next argument (with &quot;*&quot;) or from a specified argument (e.g., with &quot;*2$&quot;):  <pre> printf &quot;&lt;%s&gt;&quot;, &quot;a&quot;;       # prints &quot;&lt;a&gt;&quot;
 printf &quot;&lt;%6s&gt;&quot;, &quot;a&quot;;      # prints &quot;&lt;     a&gt;&quot;
 printf &quot;&lt;%*s&gt;&quot;, 6, &quot;a&quot;;   # prints &quot;&lt;     a&gt;&quot;
 printf '&lt;%*2$s&gt;', &quot;a&quot;, 6; # prints &quot;&lt;     a&gt;&quot;
 printf &quot;&lt;%2s&gt;&quot;, &quot;long&quot;;   # prints &quot;&lt;long&gt;&quot; (does not truncate)
    </pre> <p>If a field width obtained through &quot;*&quot; is negative, it has the same effect as the &quot;-&quot; flag: left-justification.</p> </dd> 
<dt>precision, or maximum width</dt> 
<dd>You can specify a precision (for numeric conversions) or a maximum width (for string conversions) by specifying a &quot;.&quot; followed by a number. For floating-point formats except &quot;g&quot; and &quot;G&quot;, this specifies how many places right of the decimal point to show (the default being 6). For example:  <pre>  # these examples are subject to system-specific variation
  printf '&lt;%f&gt;', 1;       # prints &quot;&lt;1.000000&gt;&quot;
  printf '&lt;%.1f&gt;', 1;     # prints &quot;&lt;1.0&gt;&quot;
  printf '&lt;%.0f&gt;', 1;     # prints &quot;&lt;1&gt;&quot;
  printf '&lt;%07.2f&gt;', 1.3; # prints &quot;&lt;0001.30&gt;&quot;
  printf '&lt;%e&gt;', 10;      # prints &quot;&lt;1.000000e+01&gt;&quot;
  printf '&lt;%.1e&gt;', 10;    # prints &quot;&lt;1.0e+01&gt;&quot;
    </pre> <p>For &quot;g&quot; and &quot;G&quot;, this specifies the maximum number of significant digits to show; for example:</p>  <pre>  # These examples are subject to system-specific variation.
  printf '&lt;%g&gt;', 1;        # prints &quot;&lt;1&gt;&quot;
  printf '&lt;%.10g&gt;', 1;     # prints &quot;&lt;1&gt;&quot;
  printf '&lt;%g&gt;', 100;      # prints &quot;&lt;100&gt;&quot;
  printf '&lt;%.1g&gt;', 100;    # prints &quot;&lt;1e+02&gt;&quot;
  printf '&lt;%.2g&gt;', 100.01; # prints &quot;&lt;1e+02&gt;&quot;
  printf '&lt;%.5g&gt;', 100.01; # prints &quot;&lt;100.01&gt;&quot;
  printf '&lt;%.4g&gt;', 100.01; # prints &quot;&lt;100&gt;&quot;
  printf '&lt;%.1g&gt;', 0.0111; # prints &quot;&lt;0.01&gt;&quot;
  printf '&lt;%.2g&gt;', 0.0111; # prints &quot;&lt;0.011&gt;&quot;
  printf '&lt;%.3g&gt;', 0.0111; # prints &quot;&lt;0.0111&gt;&quot;
    </pre> <p>For integer conversions, specifying a precision implies that the output of the number itself should be zero-padded to this width, where the 0 flag is ignored:</p>  <pre>  printf '&lt;%.6d&gt;', 1;      # prints &quot;&lt;000001&gt;&quot;
  printf '&lt;%+.6d&gt;', 1;     # prints &quot;&lt;+000001&gt;&quot;
  printf '&lt;%-10.6d&gt;', 1;   # prints &quot;&lt;000001    &gt;&quot;
  printf '&lt;%10.6d&gt;', 1;    # prints &quot;&lt;    000001&gt;&quot;
  printf '&lt;%010.6d&gt;', 1;   # prints &quot;&lt;    000001&gt;&quot;
  printf '&lt;%+10.6d&gt;', 1;   # prints &quot;&lt;   +000001&gt;&quot;
  printf '&lt;%.6x&gt;', 1;      # prints &quot;&lt;000001&gt;&quot;
  printf '&lt;%#.6x&gt;', 1;     # prints &quot;&lt;0x000001&gt;&quot;
  printf '&lt;%-10.6x&gt;', 1;   # prints &quot;&lt;000001    &gt;&quot;
  printf '&lt;%10.6x&gt;', 1;    # prints &quot;&lt;    000001&gt;&quot;
  printf '&lt;%010.6x&gt;', 1;   # prints &quot;&lt;    000001&gt;&quot;
  printf '&lt;%#10.6x&gt;', 1;   # prints &quot;&lt;  0x000001&gt;&quot;
    </pre> <p>For string conversions, specifying a precision truncates the string to fit the specified width:</p>  <pre>  printf '&lt;%.5s&gt;', &quot;truncated&quot;;   # prints &quot;&lt;trunc&gt;&quot;
  printf '&lt;%10.5s&gt;', &quot;truncated&quot;; # prints &quot;&lt;     trunc&gt;&quot;
    </pre> <p>You can also get the precision from the next argument using &quot;.*&quot;, or from a specified argument (e.g., with &quot;.*2$&quot;):</p>  <pre>  printf '&lt;%.6x&gt;', 1;       # prints &quot;&lt;000001&gt;&quot;
  printf '&lt;%.*x&gt;', 6, 1;    # prints &quot;&lt;000001&gt;&quot;
  printf '&lt;%.*2$x&gt;', 1, 6;  # prints &quot;&lt;000001&gt;&quot;
  printf '&lt;%6.*2$x&gt;', 1, 4; # prints &quot;&lt;  0001&gt;&quot;
    </pre> <p>If a precision obtained through &quot;*&quot; is negative, it counts as having no precision at all.</p>  <pre>  printf '&lt;%.*s&gt;',  7, &quot;string&quot;;   # prints &quot;&lt;string&gt;&quot;
  printf '&lt;%.*s&gt;',  3, &quot;string&quot;;   # prints &quot;&lt;str&gt;&quot;
  printf '&lt;%.*s&gt;',  0, &quot;string&quot;;   # prints &quot;&lt;&gt;&quot;
  printf '&lt;%.*s&gt;', -1, &quot;string&quot;;   # prints &quot;&lt;string&gt;&quot;
  printf '&lt;%.*d&gt;',  1, 0;   # prints &quot;&lt;0&gt;&quot;
  printf '&lt;%.*d&gt;',  0, 0;   # prints &quot;&lt;&gt;&quot;
  printf '&lt;%.*d&gt;', -1, 0;   # prints &quot;&lt;0&gt;&quot;
    </pre> </dd> 
<dt>size</dt> 
<dd>For numeric conversions, you can specify the size to interpret the number as using &quot;l&quot;, &quot;h&quot;, &quot;V&quot;, &quot;q&quot;, &quot;L&quot;, or &quot;ll&quot;. For integer conversions (&quot;d u o x X b i D U O&quot;), numbers are usually assumed to be whatever the default integer size is on your platform (usually 32 or 64 bits), but you can override this to use instead one of the standard C types, as supported by the compiler used to build Perl:  <pre>   hh          interpret integer as C type &quot;char&quot; or &quot;unsigned
               char&quot; on Perl 5.14 or later
   h           interpret integer as C type &quot;short&quot; or
               &quot;unsigned short&quot;
   j           interpret integer as C type &quot;intmax_t&quot; on Perl
               5.14 or later.  Prior to Perl 5.30 this worked only
               with a C99 compiler, hence was unportable before
               that release.
   l           interpret integer as C type &quot;long&quot; or
               &quot;unsigned long&quot;
   q, L, or ll interpret integer as C type &quot;long long&quot;,
               &quot;unsigned long long&quot;, or &quot;quad&quot; (typically
               64-bit integers)
   t           interpret integer as C type &quot;ptrdiff_t&quot; on Perl
               5.14 or later
   z           interpret integer as C types &quot;size_t&quot; or
               &quot;ssize_t&quot; on Perl 5.14 or later
    </pre> <p>Note that, in general, using the &quot;l&quot; modifier (for example, when writing &quot;%ld&quot; or &quot;%lu&quot; instead of &quot;%d&quot; and &quot;%u&quot;) is unnecessary when used from Perl code. Moreover, it may be harmful, for example on Windows 64-bit where a long is 32-bits.</p> <p>As of 5.14, none of these raises an exception if they are not supported on your platform. However, if warnings are enabled, a warning of the &quot;printf&quot; warning class is issued on an unsupported conversion flag. Should you instead prefer an exception, do this:</p>  <pre>    use warnings FATAL =&gt; &quot;printf&quot;;
    </pre> <p>If you would like to know about a version dependency before you start running the program, put something like this at its top:</p>  <pre>    use v5.14;  # for hh/j/t/z/ printf modifiers
    </pre> <p>You can find out whether your Perl supports quads via Config:</p>  <pre>    use Config;
    if ($Config{use64bitint} eq &quot;define&quot;
        || $Config{longsize} &gt;= 8) {
        print &quot;Nice quads!\n&quot;;
    }
    </pre> <p>For floating-point conversions (&quot;e f g E F G&quot;), numbers are usually assumed to be the default floating-point size on your platform (double or long double), but you can force &quot;long double&quot; with &quot;q&quot;, &quot;L&quot;, or &quot;ll&quot; if your platform supports them. You can find out whether your Perl supports long doubles via Config:</p>  <pre>    use Config;
    print &quot;long doubles\n&quot; if $Config{d_longdbl} eq &quot;define&quot;;
    </pre> <p>You can find out whether Perl considers &quot;long double&quot; to be the default floating-point size to use on your platform via Config:</p>  <pre>    use Config;
    if ($Config{uselongdouble} eq &quot;define&quot;) {
        print &quot;long doubles by default\n&quot;;
    }
    </pre> <p>It can also be that long doubles and doubles are the same thing:</p>  <pre>        use Config;
        ($Config{doublesize} == $Config{longdblsize}) &amp;&amp;
                print &quot;doubles are long doubles\n&quot;;
    </pre> <p>The size specifier &quot;V&quot; has no effect for Perl code, but is supported for compatibility with XS code. It means &quot;use the standard size for a Perl integer or floating-point number&quot;, which is the default.</p> </dd> 
<dt>order of arguments</dt> 
<dd>Normally, &quot;sprintf&quot; takes the next unused argument as the value to format for each format specification. If the format specification uses &quot;*&quot; to require additional arguments, these are consumed from the argument list in the order they appear in the format specification <i>before</i> the value to format. Where an argument is specified by an explicit index, this does not affect the normal order for the arguments, even when the explicitly specified index would have been the next argument. <p>So:</p>  <pre>    printf &quot;&lt;%*.*s&gt;&quot;, $x, $y, $z;
    </pre> <p>uses $x for the width, $y for the precision, and $z as the value to format; while:</p>  <pre>  printf '&lt;%*1$.*s&gt;', $x, $y;
    </pre> <p>would use $x for the width and precision, and $y as the value to format.</p> <p>Here are some more examples; be aware that when using an explicit index, the &quot;$&quot; may need escaping:</p>  <pre> printf &quot;%2\$d %d\n&quot;,      12, 34;     # will print &quot;34 12\n&quot;
 printf &quot;%2\$d %d %d\n&quot;,   12, 34;     # will print &quot;34 12 34\n&quot;
 printf &quot;%3\$d %d %d\n&quot;,   12, 34, 56; # will print &quot;56 12 34\n&quot;
 printf &quot;%2\$*3\$d %d\n&quot;,  12, 34,  3; # will print &quot; 34 12\n&quot;
 printf &quot;%*1\$.*f\n&quot;,       4,  5, 10; # will print &quot;5.0000\n&quot;
    </pre> </dd>
</dl> <p>If &quot;use locale&quot; (including &quot;use locale ':not_characters'&quot;) is in effect and &quot;POSIX::setlocale&quot; has been called, the character used for the decimal separator in formatted floating-point numbers is affected by the &quot;LC_NUMERIC&quot; locale. See perllocale and POSIX.</p> <dl> 
<dt>sqrt EXPR</dt> 
 
<dt>sqrt</dt> 
<dd>Return the positive square root of EXPR. If EXPR is omitted, uses $_. Works only for non-negative operands unless you've loaded the &quot;Math::Complex&quot; module.  <pre>    use Math::Complex;
    print sqrt(-4);    # prints 2i
    </pre> </dd> 
<dt>srand EXPR</dt> 
 
<dt>srand</dt> 
<dd>Sets and returns the random number seed for the &quot;rand&quot; operator. <p>The point of the function is to &quot;seed&quot; the &quot;rand&quot; function so that &quot;rand&quot; can produce a different sequence each time you run your program. When called with a parameter, &quot;srand&quot; uses that for the seed; otherwise it (semi-)randomly chooses a seed (see below). In either case, starting with Perl 5.14, it returns the seed. To signal that your code will work <i>only</i> on Perls of a recent vintage:</p>  <pre>    use v5.14;  # so srand returns the seed
    </pre> <p>If &quot;srand&quot; is not called explicitly, it is called implicitly without a parameter at the first use of the &quot;rand&quot; operator. However, there are a few situations where programs are likely to want to call &quot;srand&quot;. One is for generating predictable results, generally for testing or debugging. There, you use srand($seed), with the same $seed each time. Another case is that you may want to call &quot;srand&quot; after a &quot;fork&quot; to avoid child processes sharing the same seed value as the parent (and consequently each other).</p> <p>Do <b>not</b> call srand() (i.e., without an argument) more than once per process. The internal state of the random number generator should contain more entropy than can be provided by any seed, so calling &quot;srand&quot; again actually <i>loses</i> randomness.</p> <p>Most implementations of &quot;srand&quot; take an integer and will silently truncate decimal numbers. This means srand(42) will usually produce the same results as srand(42.1). To be safe, always pass &quot;srand&quot; an integer.</p> <p>A typical use of the returned seed is for a test program which has too many combinations to test comprehensively in the time available to it each run. It can test a random subset each time, and should there be a failure, log the seed used for that run so that it can later be used to reproduce the same results.</p> <p>If the &quot;PERL_RAND_SEED&quot; environment variable is set to a non-negative integer during process startup then calls to srand() with no arguments will initialize the perl random number generator with a consistent seed each time it is called, whether called explicitly with no arguments or implicitly via use of rand(). The exact seeding that a given &quot;PERL_RAND_SEED&quot; will produce is deliberately unspecified, but using different values for &quot;PERL_RAND_SEED&quot; should produce different results. This is intended for debugging and performance analysis and is only guaranteed to produce consistent results between invocations of the same perl executable running the same code when all other factors are equal. The environment variable is read only once during process startup, and changing it during the program flow will not affect the currently running process. See perlrun for more details.</p> <p><b>&quot;rand&quot;</b><b> is not cryptographically secure. You should not rely</b> <b>on it in security-sensitive situations.</b> See documentation of &quot;rand&quot; for a list of suitable alternatives.</p> </dd> 
<dt>stat FILEHANDLE</dt> 
 
<dt>stat EXPR</dt> 
 
<dt>stat DIRHANDLE</dt> 
 
<dt>stat</dt> 
<dd>Returns a 13-element list giving the status info for a file, either the file opened via FILEHANDLE or DIRHANDLE, or named by EXPR. If EXPR is omitted, it stats $_ (not &quot;_&quot;!). Returns the empty list if &quot;stat&quot; fails. Typically used as follows:  <pre>    my ($dev,$ino,$mode,$nlink,$uid,$gid,$rdev,$size,
        $atime,$mtime,$ctime,$blksize,$blocks)
           = stat($filename);
    </pre> <p>Not all fields are supported on all filesystem types. Here are the meanings of the fields:</p>  <pre>  0 dev      device number of filesystem
  1 ino      inode number
  2 mode     file mode  (type and permissions)
  3 nlink    number of (hard) links to the file
  4 uid      numeric user ID of file's owner
  5 gid      numeric group ID of file's owner
  6 rdev     the device identifier (special files only)
  7 size     total size of file, in bytes
  8 atime    last access time in seconds since the epoch
  9 mtime    last modify time in seconds since the epoch
 10 ctime    inode change time in seconds since the epoch (*)
 11 blksize  preferred I/O size in bytes for interacting with the
             file (may vary from file to file)
 12 blocks   actual number of system-specific blocks allocated
             on disk (often, but not always, 512 bytes each)
    </pre> <p>(The epoch was at 00:00 January 1, 1970 GMT.)</p> <p>(*) Not all fields are supported on all filesystem types. Notably, the ctime field is non-portable. In particular, you cannot expect it to be a &quot;creation time&quot;; see &quot;Files and Filesystems&quot; in perlport for details.</p> <p>If &quot;stat&quot; is passed the special filehandle consisting of an underline, no stat is done, but the current contents of the stat structure from the last &quot;stat&quot;, &quot;lstat&quot;, or filetest are returned. Example:</p>  <pre>    if (-x $file &amp;&amp; (($d) = stat(_)) &amp;&amp; $d &lt; 0) {
        print &quot;$file is executable NFS file\n&quot;;
    }
    </pre> <p>(This works on machines only for which the device number is negative under NFS.)</p> <p>On some platforms inode numbers are of a type larger than perl knows how to handle as integer numerical values. If necessary, an inode number will be returned as a decimal string in order to preserve the entire value. If used in a numeric context, this will be converted to a floating-point numerical value, with rounding, a fate that is best avoided. Therefore, you should prefer to compare inode numbers using &quot;eq&quot; rather than &quot;==&quot;. &quot;eq&quot; will work fine on inode numbers that are represented numerically, as well as those represented as strings.</p> <p>Because the mode contains both the file type and its permissions, you should mask off the file type portion and (s)printf using a &quot;%o&quot; if you want to see the real permissions.</p>  <pre>    my $mode = (stat($filename))[2];
    printf &quot;Permissions are %04o\n&quot;, $mode &amp; 07777;
    </pre> <p>In scalar context, &quot;stat&quot; returns a boolean value indicating success or failure, and, if successful, sets the information associated with the special filehandle &quot;_&quot;.</p> <p>The File::stat module provides a convenient, by-name access mechanism:</p>  <pre>    use File::stat;
    my $sb = stat($filename);
    printf &quot;File is %s, size is %s, perm %04o, mtime %s\n&quot;,
           $filename, $sb-&gt;size, $sb-&gt;mode &amp; 07777,
           scalar localtime $sb-&gt;mtime;
    </pre> <p>You can import symbolic mode constants and functions (&quot;S_I*&quot;) from the Fcntl module:</p>  <pre>    use Fcntl ':mode';
    my $mode = (stat($filename))[2];
    my $user_rwx      = ($mode &amp; S_IRWXU) &gt;&gt; 6;
    my $group_read    = ($mode &amp; S_IRGRP) &gt;&gt; 3;
    my $other_execute =  $mode &amp; S_IXOTH;
    printf &quot;Permissions are %04o\n&quot;, S_IMODE($mode), &quot;\n&quot;;
    my $is_setuid     =  $mode &amp; S_ISUID;
    my $is_directory  =  S_ISDIR($mode);
    </pre> <p>You could write the last two using the &quot;-u&quot; and &quot;-d&quot; operators. Commonly available &quot;S_I*&quot; constants are:</p>  <pre>    # Permissions: read, write, execute, for user, group, others.
    S_IRWXU S_IRUSR S_IWUSR S_IXUSR
    S_IRWXG S_IRGRP S_IWGRP S_IXGRP
    S_IRWXO S_IROTH S_IWOTH S_IXOTH
    # Setuid/Setgid/Stickiness/SaveText/EnforcedLocks.
    # Note that the exact meaning of these is system-dependent.
    S_ISUID S_ISGID S_ISVTX S_ISTXT S_ENFMT
    # File types.  Not all are necessarily available on
    # your system.
    S_IFREG S_IFDIR S_IFLNK S_IFBLK S_IFCHR
    S_IFIFO S_IFSOCK S_IFWHT
    # The following are compatibility aliases for S_IRUSR,
    # S_IWUSR, and S_IXUSR.
    S_IREAD S_IWRITE S_IEXEC
    </pre> <p>and the &quot;S_I*&quot; functions are</p>  <pre>    S_IMODE($mode)    the part of $mode containing the permission
                      bits and the setuid/setgid/sticky bits
    S_IFMT($mode)     the part of $mode containing the file type,
                      which will match one of the S_IF* constants
                      (e.g. S_IFMT($mode) == S_IFDIR for directories),
                      but see the following helper functions
    # The operators -f, -d, -l, -b, -c, -p, and -S.
    S_ISREG($mode) S_ISDIR($mode) S_ISLNK($mode)
    S_ISBLK($mode) S_ISCHR($mode) S_ISFIFO($mode) S_ISSOCK($mode)
    # No direct -X operator counterpart.
    S_ISWHT($mode)
    </pre> <p>See your native <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2) and <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) documentation for more details about the &quot;S_I*&quot; constants. To get status info for a symbolic link instead of the target file behind the link, use the &quot;lstat&quot; function.</p> <p>Portability issues: &quot;stat&quot; in perlport.</p> </dd> 
<dt>state VARLIST</dt> 
 
<dt>state TYPE VARLIST</dt> 
 
<dt>state VARLIST : ATTRS</dt> 
 
<dt>state TYPE VARLIST : ATTRS</dt> 
<dd>&quot;state&quot; declares a lexically scoped variable, just like &quot;my&quot;. However, those variables will never be reinitialized, contrary to lexical variables that are reinitialized each time their enclosing block is entered. See &quot;Persistent Private Variables&quot; in perlsub for details. <p>If more than one variable is listed, the list must be placed in parentheses. With a parenthesised list, &quot;undef&quot; can be used as a dummy placeholder. However, since initialization of state variables in such lists is currently not possible this would serve no purpose.</p> <p>Like &quot;my&quot;, &quot;local&quot;, and &quot;our&quot;, &quot;state&quot; can operate on a variable anywhere it appears in an expression (aside from interpolation in strings). The declaration will not apply to additional uses of the same variable until the next statement. This means additional uses of that variable within the same statement will act as they would have before that declaration occurred, or result in a strict 'vars' error, as appropriate.</p>  <pre>    package main;
    use feature 'state';
    our $x = 2;
    foo($x, state $x = $x + 1, $x); # foo() receives (2, 3, 2)
    foo($x, $main::x);              # foo() receives (3, 2)
    </pre> <p>Redeclaring a variable in the same scope or statement will &quot;shadow&quot; the previous declaration, creating a new instance and preventing access to the previous one. This is usually undesired and, if warnings are enabled, will result in a warning in the &quot;shadow&quot; category.</p> <p>&quot;state&quot; is available only if the &quot;state&quot; feature is enabled or if it is prefixed with &quot;CORE::&quot;. The &quot;state&quot; feature is enabled automatically with a &quot;use v5.10&quot; (or higher) declaration in the current scope.</p> </dd> 
<dt>study SCALAR</dt> 
 
<dt>study</dt> 
<dd>At this time, &quot;study&quot; does nothing. This may change in the future. <p>Prior to Perl version 5.16, it would create an inverted index of all characters that occurred in the given SCALAR (or $_ if unspecified). When matching a pattern, the rarest character from the pattern would be looked up in this index. Rarity was based on some static frequency tables constructed from some C programs and English text.</p> </dd> 
<dt>sub NAME BLOCK</dt> 
 
<dt>sub NAME (PROTO) BLOCK</dt> 
 
<dt>sub NAME : ATTRS BLOCK</dt> 
 
<dt>sub NAME (PROTO) : ATTRS BLOCK</dt> 
<dd>This is subroutine definition, not a real function <i>per se</i>. Without a BLOCK it's just a forward declaration. Without a NAME, it's an anonymous function declaration, so does return a value: the CODE ref of the closure just created. <p>See perlsub and perlref for details about subroutines and references; see attributes and Attribute::Handlers for more information about attributes.</p> </dd> 
<dt>__SUB__</dt> 
<dd>A special token that returns a reference to the current subroutine, or &quot;undef&quot; outside of a subroutine. <p>The behaviour of &quot;__SUB__&quot; within a regex code block (such as &quot;/(?{...})/&quot;) is subject to change.</p> <p>This token is only available under &quot;use v5.16&quot; or the &quot;current_sub&quot; feature. See feature.</p> </dd> 
<dt>substr EXPR,OFFSET,LENGTH,REPLACEMENT</dt> 
 
<dt>substr EXPR,OFFSET,LENGTH</dt> 
 
<dt>substr EXPR,OFFSET</dt> 
<dd>Extracts a substring out of EXPR and returns it. First character is at offset zero. If OFFSET is negative, starts that far back from the end of the string. If LENGTH is omitted, returns everything through the end of the string. If LENGTH is negative, leaves that many characters off the end of the string.  <pre>    my $s = &quot;The black cat climbed the green tree&quot;;
    my $color  = substr $s, 4, 5;      # black
    my $middle = substr $s, 4, -11;    # black cat climbed the
    my $end    = substr $s, 14;        # climbed the green tree
    my $tail   = substr $s, -4;        # tree
    my $z      = substr $s, -4, 2;     # tr
    </pre> <p>You can use the &quot;substr&quot; function as an lvalue, in which case EXPR must itself be an lvalue. If you assign something shorter than LENGTH, the string will shrink, and if you assign something longer than LENGTH, the string will grow to accommodate it. To keep the string the same length, you may need to pad or chop your value using &quot;sprintf&quot;.</p> <p>If OFFSET and LENGTH specify a substring that is partly outside the string, only the part within the string is returned. If the substring is beyond either end of the string, &quot;substr&quot; returns the undefined value and produces a warning. When used as an lvalue, specifying a substring that is entirely outside the string raises an exception. Here's an example showing the behavior for boundary cases:</p>  <pre>    my $name = 'fred';
    substr($name, 4) = 'dy';         # $name is now 'freddy'
    my $null = substr $name, 6, 2;   # returns &quot;&quot; (no warning)
    my $oops = substr $name, 7;      # returns undef, with warning
    substr($name, 7) = 'gap';        # raises an exception
    </pre> <p>An alternative to using &quot;substr&quot; as an lvalue is to specify the REPLACEMENT string as the 4th argument. This allows you to replace parts of the EXPR and return what was there before in one operation, just as you can with &quot;splice&quot;.</p>  <pre>    my $s = &quot;The black cat climbed the green tree&quot;;
    my $z = substr $s, 14, 7, &quot;jumped from&quot;;    # climbed
    # $s is now &quot;The black cat jumped from the green tree&quot;
    </pre> <p>Note that the lvalue returned by the three-argument version of &quot;substr&quot; acts as a 'magic bullet'; each time it is assigned to, it remembers which part of the original string is being modified; for example:</p>  <pre>    my $x = '1234';
    for (substr($x,1,2)) {
        $_ = 'a';   print $x,&quot;\n&quot;;    # prints 1a4
        $_ = 'xyz'; print $x,&quot;\n&quot;;    # prints 1xyz4
        $x = '56789';
        $_ = 'pq';  print $x,&quot;\n&quot;;    # prints 5pq9
    }
    </pre> <p>With negative offsets, it remembers its position from the end of the string when the target string is modified:</p>  <pre>    my $x = '1234';
    for (substr($x, -3, 2)) {
        $_ = 'a';   print $x,&quot;\n&quot;;    # prints 1a4, as above
        $x = 'abcdefg';
        print $_,&quot;\n&quot;;                # prints f
    }
    </pre> <p>Prior to Perl version 5.10, the result of using an lvalue multiple times was unspecified. Prior to 5.16, the result with negative offsets was unspecified.</p> </dd> 
<dt>symlink OLDFILE,NEWFILE</dt> 
<dd>Creates a new filename symbolically linked to the old filename. Returns 1 for success, 0 otherwise. On systems that don't support symbolic links, raises an exception. To check for that, use eval:  <pre>    my $symlink_exists = eval { symlink(&quot;&quot;,&quot;&quot;); 1 };
    </pre> <p>Portability issues: &quot;symlink&quot; in perlport.</p> </dd> 
<dt>syscall NUMBER, LIST</dt> 
<dd>Calls the system call specified as the first element of the list, passing the remaining elements as arguments to the system call. If unimplemented, raises an exception. The arguments are interpreted as follows: if a given argument is numeric, the argument is passed as an int. If not, the pointer to the string value is passed. You are responsible to make sure a string is pre-extended long enough to receive any result that might be written into a string. You can't use a string literal (or other read-only string) as an argument to &quot;syscall&quot; because Perl has to assume that any string pointer might be written through. If your integer arguments are not literals and have never been interpreted in a numeric context, you may need to add 0 to them to force them to look like numbers. This emulates the &quot;syswrite&quot; function (or vice versa):  <pre>    require 'syscall.ph';        # may need to run h2ph
    my $s = &quot;hi there\n&quot;;
    syscall(SYS_write(), fileno(STDOUT), $s, length $s);
    </pre> <p>Note that Perl supports passing of up to only 14 arguments to your syscall, which in practice should (usually) suffice.</p> <p>Syscall returns whatever value returned by the system call it calls. If the system call fails, &quot;syscall&quot; returns -1 and sets $! (errno). Note that some system calls <i>can</i> legitimately return -1. The proper way to handle such calls is to assign &quot;$! = 0&quot; before the call, then check the value of $! if &quot;syscall&quot; returns -1.</p> <p>There's a problem with &quot;syscall(SYS_pipe())&quot;: it returns the file number of the read end of the pipe it creates, but there is no way to retrieve the file number of the other end. You can avoid this problem by using &quot;pipe&quot; instead.</p> <p>Portability issues: &quot;syscall&quot; in perlport.</p> </dd> 
<dt>sysopen FILEHANDLE,FILENAME,MODE</dt> 
 
<dt>sysopen FILEHANDLE,FILENAME,MODE,PERMS</dt> 
<dd>Opens the file whose filename is given by FILENAME, and associates it with FILEHANDLE. If FILEHANDLE is an expression, its value is used as the real filehandle wanted; an undefined scalar will be suitably autovivified. This function calls the underlying operating system's <b><a href="/docs/linux/man/2-open/">open</a></b>(2) function with the parameters FILENAME, MODE, and PERMS. <p>Returns true on success and &quot;undef&quot; otherwise.</p> <p>PerlIO layers will be applied to the handle the same way they would in an &quot;open&quot; call that does not specify layers. That is, the current value of &quot;${^OPEN}&quot; as set by the open pragma in a lexical scope, or the &quot;-C&quot; command-line option or &quot;PERL_UNICODE&quot; environment variable in the main program scope, falling back to the platform defaults as described in &quot;Defaults and how to override them&quot; in PerlIO. If you want to remove any layers that may transform the byte stream, use &quot;binmode&quot; after opening it.</p> <p>The possible values and flag bits of the MODE parameter are system-dependent; they are available via the standard module &quot;Fcntl&quot;. See the documentation of your operating system's <b><a href="/docs/linux/man/2-open/">open</a></b>(2) syscall to see which values and flag bits are available. You may combine several flags using the &quot;|&quot;-operator.</p> <p>Some of the most common values are &quot;O_RDONLY&quot; for opening the file in read-only mode, &quot;O_WRONLY&quot; for opening the file in write-only mode, and &quot;O_RDWR&quot; for opening the file in read-write mode.</p> <p>For historical reasons, some values work on almost every system supported by Perl: 0 means read-only, 1 means write-only, and 2 means read/write. We know that these values do <i>not</i> work under OS/390; you probably don't want to use them in new code.</p> <p>If the file named by FILENAME does not exist and the &quot;open&quot; call creates it (typically because MODE includes the &quot;O_CREAT&quot; flag), then the value of PERMS specifies the permissions of the newly created file. If you omit the PERMS argument to &quot;sysopen&quot;, Perl uses the octal value 0666. These permission values need to be in octal, and are modified by your process's current &quot;umask&quot;.</p> <p>In many systems the &quot;O_EXCL&quot; flag is available for opening files in exclusive mode. This is <b>not</b> locking: exclusiveness means here that if the file already exists, &quot;sysopen&quot; fails. &quot;O_EXCL&quot; may not work on network filesystems, and has no effect unless the &quot;O_CREAT&quot; flag is set as well. Setting &quot;O_CREAT|O_EXCL&quot; prevents the file from being opened if it is a symbolic link. It does not protect against symbolic links in the file's path.</p> <p>Sometimes you may want to truncate an already-existing file. This can be done using the &quot;O_TRUNC&quot; flag. The behavior of &quot;O_TRUNC&quot; with &quot;O_RDONLY&quot; is undefined.</p> <p>You should seldom if ever use 0644 as argument to &quot;sysopen&quot;, because that takes away the user's option to have a more permissive umask. Better to omit it. See &quot;umask&quot; for more on this.</p> <p>This function has no direct relation to the usage of &quot;sysread&quot;, &quot;syswrite&quot;, or &quot;sysseek&quot;. A handle opened with this function can be used with buffered IO just as one opened with &quot;open&quot; can be used with unbuffered IO.</p> <p>Note that under Perls older than 5.8.0, &quot;sysopen&quot; depends on the <b><a href="/docs/linux/man/3-fdopen/">fdopen</a></b>(3) C library function. On many Unix systems, <b><a href="/docs/linux/man/3-fdopen/">fdopen</a></b>(3) is known to fail when file descriptors exceed a certain value, typically 255. If you need more file descriptors than that, consider using the &quot;POSIX::open&quot; function. For Perls 5.8.0 and later, PerlIO is (most often) the default.</p> <p>See perlopentut for a kinder, gentler explanation of opening files.</p> <p>Portability issues: &quot;sysopen&quot; in perlport.</p> </dd> 
<dt>sysread FILEHANDLE,SCALAR,LENGTH,OFFSET</dt> 
 
<dt>sysread FILEHANDLE,SCALAR,LENGTH</dt> 
<dd>Attempts to read LENGTH bytes of data into variable SCALAR from the specified FILEHANDLE, using <b><a href="/docs/linux/man/2-read/">read</a></b>(2). It bypasses any PerlIO layers including buffered IO (but is affected by the presence of the &quot;:utf8&quot; layer as described later), so mixing this with other kinds of reads, &quot;print&quot;, &quot;write&quot;, &quot;seek&quot;, &quot;tell&quot;, or &quot;eof&quot; can cause confusion because the &quot;:perlio&quot; or &quot;:crlf&quot; layers usually buffer data. Returns the number of bytes actually read, 0 at end of file, or undef if there was an error (in the latter case $! is also set). SCALAR will be grown or shrunk so that the last byte actually read is the last byte of the scalar after the read. <p>An OFFSET may be specified to place the read data at some place in the string other than the beginning. A negative OFFSET specifies placement at that many characters counting backwards from the end of the string. A positive OFFSET greater than the length of SCALAR results in the string being padded to the required size with &quot;\0&quot; bytes before the result of the read is appended.</p>  <pre>    open(my $FH, &quot;&lt;&quot;, &quot;input.txt&quot;) or die(&quot;Cannot open file: $!&quot;);
    my $buf = &quot;&quot;;
    my $num = 0;
    # Read up to 64 bytes
    $num = sysread($FH, $buf, 64);
    # Read up to 32 bytes into position 512 of $buf
    $num = sysread($FH, $buf, 32, 512);
    </pre> <p>There is no <b>syseof()</b> function, which is ok, since &quot;eof&quot; doesn't work well on device files (like ttys) anyway. Use &quot;sysread&quot; and check for a return value of 0 to decide whether you're done.</p> <p>Note that if the filehandle has been marked as &quot;:utf8&quot;, &quot;sysread&quot; will throw an exception. The :encoding(...) layer implicitly introduces the &quot;:utf8&quot; layer. See &quot;binmode&quot;, &quot;open&quot;, and the open pragma.</p> </dd> 
<dt>sysseek FILEHANDLE,POSITION,WHENCE</dt> 
<dd>Sets FILEHANDLE's system position <i>in bytes</i> using <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2). FILEHANDLE may be an expression whose value gives the name of the filehandle. The values for WHENCE are 0 to set the new position to POSITION; 1 to set it to the current position plus POSITION; and 2 to set it to EOF plus POSITION, typically negative. <p>Note the emphasis on bytes: even if the filehandle has been set to operate on characters (for example using the :encoding(UTF-8) I/O layer), the &quot;seek&quot;, &quot;tell&quot;, and &quot;sysseek&quot; family of functions use byte offsets, not character offsets, because seeking to a character offset would be very slow in a UTF-8 file.</p> <p>&quot;sysseek&quot; bypasses normal buffered IO, so mixing it with reads other than &quot;sysread&quot; (for example &quot;readline&quot; or &quot;read&quot;), &quot;print&quot;, &quot;write&quot;, &quot;seek&quot;, &quot;tell&quot;, or &quot;eof&quot; may cause confusion.</p> <p>For WHENCE, you may also use the constants &quot;SEEK_SET&quot;, &quot;SEEK_CUR&quot;, and &quot;SEEK_END&quot; (start of the file, current position, end of the file) from the Fcntl module. Use of the constants is also more portable than relying on 0, 1, and 2. For example to define a &quot;systell&quot; function:</p>  <pre>    use Fcntl 'SEEK_CUR';
    sub systell { sysseek($_[0], 0, SEEK_CUR) }
    </pre> <p>Returns the new position, or the undefined value on failure. A position of zero is returned as the string &quot;0 but true&quot;; thus &quot;sysseek&quot; returns true on success and false on failure, yet you can still easily determine the new position.</p> </dd> 
<dt>system LIST</dt> 
 
<dt>system PROGRAM LIST</dt> 
<dd>Does exactly the same thing as &quot;exec&quot;, except that a fork is done first and the parent process waits for the child process to exit. Note that argument processing varies depending on the number of arguments. If there is more than one argument in LIST, or if LIST is an array with more than one value, starts the program given by the first element of the list with arguments given by the rest of the list. If there is only one scalar argument, the argument is checked for shell metacharacters, and if there are any, the entire argument is passed to the system's command shell for parsing (this is &quot;/bin/sh -c&quot; on Unix platforms, but varies on other platforms). If there are no shell metacharacters in the argument, it is split into words and passed directly to &quot;execvp&quot;, which is more efficient. On Windows, only the &quot;system PROGRAM LIST&quot; syntax will reliably avoid using the shell; &quot;system LIST&quot;, even with more than one element, will fall back to the shell if the first spawn fails. <p>Perl will attempt to flush all files opened for output before any operation that may do a fork, but this may not be supported on some platforms (see perlport). To be safe, you may need to set $| ($AUTOFLUSH in English) or call the &quot;autoflush&quot; method of &quot;IO::Handle&quot; on any open handles.</p> <p>The return value is the exit status of the program as returned by the &quot;wait&quot; call. To get the actual exit value, shift right by eight (see below). See also &quot;exec&quot;. This is <i>not</i> what you want to use to capture the output from a command; for that you should use merely backticks or &quot;qx//&quot;, as described in &quot;`STRING`&quot; in perlop. Return value of -1 indicates a failure to start the program or an error of the <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) system call (inspect $! for the reason).</p> <p>If you'd like to make &quot;system&quot; (and many other bits of Perl) die on error, have a look at the autodie pragma.</p> <p>Like &quot;exec&quot;, &quot;system&quot; allows you to lie to a program about its name if you use the &quot;system PROGRAM LIST&quot; syntax. Again, see &quot;exec&quot;.</p> <p>Since &quot;SIGINT&quot; and &quot;SIGQUIT&quot; are ignored during the execution of &quot;system&quot;, if you expect your program to terminate on receipt of these signals you will need to arrange to do so yourself based on the return value.</p>  <pre>    my @args = (&quot;command&quot;, &quot;arg1&quot;, &quot;arg2&quot;);
    system(@args) == 0
        or die &quot;system @args failed: $?&quot;;
    </pre> <p>If you'd like to manually inspect &quot;system&quot;'s failure, you can check all possible failure modes by inspecting $? like this:</p>  <pre>    if ($? == -1) {
        print &quot;failed to execute: $!\n&quot;;
    }
    elsif ($? &amp; 127) {
        printf &quot;child died with signal %d, %s coredump\n&quot;,
            ($? &amp; 127),  ($? &amp; 128) ? 'with' : 'without';
    }
    else {
        printf &quot;child exited with value %d\n&quot;, $? &gt;&gt; 8;
    }
    </pre> <p>Alternatively, you may inspect the value of &quot;${^CHILD_ERROR_NATIVE}&quot; with the &quot;W*()&quot; calls from the POSIX module.</p> <p>When &quot;system&quot;'s arguments are executed indirectly by the shell, results and return codes are subject to its quirks. See &quot;`STRING`&quot; in perlop and &quot;exec&quot; for details.</p> <p>Since &quot;system&quot; does a &quot;fork&quot; and &quot;wait&quot; it may affect a &quot;SIGCHLD&quot; handler. See perlipc for details.</p> <p>Portability issues: &quot;system&quot; in perlport.</p> </dd> 
<dt>syswrite FILEHANDLE,SCALAR,LENGTH,OFFSET</dt> 
 
<dt>syswrite FILEHANDLE,SCALAR,LENGTH</dt> 
 
<dt>syswrite FILEHANDLE,SCALAR</dt> 
<dd>Attempts to write LENGTH bytes of data from variable SCALAR to the specified FILEHANDLE, using <b><a href="/docs/linux/man/2-write/">write</a></b>(2). If LENGTH is not specified, writes whole SCALAR. It bypasses any PerlIO layers including buffered IO (but is affected by the presence of the &quot;:utf8&quot; layer as described later), so mixing this with reads (other than &quot;sysread)&quot;), &quot;print&quot;, &quot;write&quot;, &quot;seek&quot;, &quot;tell&quot;, or &quot;eof&quot; may cause confusion because the &quot;:perlio&quot; and &quot;:crlf&quot; layers usually buffer data. Returns the number of bytes actually written, or &quot;undef&quot; if there was an error (in this case the errno variable $! is also set). If the LENGTH is greater than the data available in the SCALAR after the OFFSET, only as much data as is available will be written. <p>An OFFSET may be specified to write the data from some part of the string other than the beginning. A negative OFFSET specifies writing that many characters counting backwards from the end of the string. If SCALAR is of length zero, you can only use an OFFSET of 0.</p> <p><b>WARNING</b>: If the filehandle is marked &quot;:utf8&quot;, &quot;syswrite&quot; will raise an exception. The :encoding(...) layer implicitly introduces the &quot;:utf8&quot; layer. Alternately, if the handle is not marked with an encoding but you attempt to write characters with code points over 255, raises an exception. See &quot;binmode&quot;, &quot;open&quot;, and the open pragma.</p> </dd> 
<dt>tell FILEHANDLE</dt> 
 
<dt>tell</dt> 
<dd>Returns the current position <i>in bytes</i> for FILEHANDLE, or -1 on error. FILEHANDLE may be an expression whose value gives the name of the actual filehandle. If FILEHANDLE is omitted, assumes the file last read. <p>Note the emphasis on bytes: even if the filehandle has been set to operate on characters (for example using the :encoding(UTF-8) I/O layer), the &quot;seek&quot;, &quot;tell&quot;, and &quot;sysseek&quot; family of functions use byte offsets, not character offsets, because seeking to a character offset would be very slow in a UTF-8 file.</p> <p>The return value of &quot;tell&quot; for the standard streams like the STDIN depends on the operating system: it may return -1 or something else. &quot;tell&quot; on pipes, fifos, and sockets usually returns -1.</p> <p>There is no &quot;systell&quot; function. Use &quot;sysseek($fh, 0, 1)&quot; for that.</p> <p>Do not use &quot;tell&quot; (or other buffered I/O operations) on a filehandle that has been manipulated by &quot;sysread&quot;, &quot;syswrite&quot;, or &quot;sysseek&quot;. Those functions ignore the buffering, while &quot;tell&quot; does not.</p> </dd> 
<dt>telldir DIRHANDLE</dt> 
<dd>Returns the current position of the &quot;readdir&quot; routines on DIRHANDLE. Value may be given to &quot;seekdir&quot; to access a particular location in a directory. &quot;telldir&quot; has the same caveats about possible directory compaction as the corresponding system library routine.</dd> 
<dt>tie VARIABLE,CLASSNAME,LIST</dt> 
<dd>This function binds a variable to a package class that will provide the implementation for the variable. VARIABLE is the name of the variable to be enchanted. CLASSNAME is the name of a class implementing objects of correct type. Any additional arguments are passed to the appropriate constructor method of the class (meaning &quot;TIESCALAR&quot;, &quot;TIEHANDLE&quot;, &quot;TIEARRAY&quot;, or &quot;TIEHASH&quot;). Typically these are arguments such as might be passed to the <b>dbm_open</b>(3) function of C. The object returned by the constructor is also returned by the &quot;tie&quot; function, which would be useful if you want to access other methods in CLASSNAME. <p>Note that functions such as &quot;keys&quot; and &quot;values&quot; may return huge lists when used on large objects, like DBM files. You may prefer to use the &quot;each&quot; function to iterate over such. Example:</p>  <pre>    # print out history file offsets
    use NDBM_File;
    tie(my %HIST, 'NDBM_File', '/usr/lib/news/history', 1, 0);
    while (my ($key,$val) = each %HIST) {
        print $key, ' = ', unpack('L', $val), &quot;\n&quot;;
    }
    </pre> <p>A class implementing a hash should have the following methods:</p>  <pre>    TIEHASH classname, LIST
    FETCH this, key
    STORE this, key, value
    DELETE this, key
    CLEAR this
    EXISTS this, key
    FIRSTKEY this
    NEXTKEY this, lastkey
    SCALAR this
    DESTROY this
    UNTIE this
    </pre> <p>A class implementing an ordinary array should have the following methods:</p>  <pre>    TIEARRAY classname, LIST
    FETCH this, key
    STORE this, key, value
    FETCHSIZE this
    STORESIZE this, count
    CLEAR this
    PUSH this, LIST
    POP this
    SHIFT this
    UNSHIFT this, LIST
    SPLICE this, offset, length, LIST
    EXTEND this, count
    DELETE this, key
    EXISTS this, key
    DESTROY this
    UNTIE this
    </pre> <p>A class implementing a filehandle should have the following methods:</p>  <pre>    TIEHANDLE classname, LIST
    READ this, scalar, length, offset
    READLINE this
    GETC this
    WRITE this, scalar, length, offset
    PRINT this, LIST
    PRINTF this, format, LIST
    BINMODE this
    EOF this
    FILENO this
    SEEK this, position, whence
    TELL this
    OPEN this, mode, LIST
    CLOSE this
    DESTROY this
    UNTIE this
    </pre> <p>A class implementing a scalar should have the following methods:</p>  <pre>    TIESCALAR classname, LIST
    FETCH this,
    STORE this, value
    DESTROY this
    UNTIE this
    </pre> <p>Not all methods indicated above need be implemented. See perltie, Tie::Hash, Tie::Array, Tie::Scalar, and Tie::Handle.</p> <p>Unlike &quot;dbmopen&quot;, the &quot;tie&quot; function will not &quot;use&quot; or &quot;require&quot; a module for you; you need to do that explicitly yourself. See DB_File or the Config module for interesting &quot;tie&quot; implementations.</p> <p>For further details see perltie, &quot;tied&quot;.</p> </dd> 
<dt>tied VARIABLE</dt> 
<dd>Returns a reference to the object underlying VARIABLE (the same value that was originally returned by the &quot;tie&quot; call that bound the variable to a package.) Returns the undefined value if VARIABLE isn't tied to a package.</dd> 
<dt>time</dt> 
<dd>Returns the number of non-leap seconds since whatever time the system considers to be the epoch, suitable for feeding to &quot;gmtime&quot; and &quot;localtime&quot;. On most systems the epoch is 00:00:00 UTC, January 1, 1970; a prominent exception being Mac OS Classic which uses 00:00:00, January 1, 1904 in the current local time zone for its epoch. <p>For measuring time in better granularity than one second, use the Time::HiRes module from Perl 5.8 onwards (or from CPAN before then), or, if you have <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), you may be able to use the &quot;syscall&quot; interface of Perl. See perlfaq8 for details.</p> <p>For date and time processing look at the many related modules on CPAN. For a comprehensive date and time representation look at the DateTime module.</p> </dd> 
<dt>times</dt> 
<dd>Returns a four-element list giving the user and system times in seconds for this process and any exited children of this process.  <pre>    my ($user,$system,$cuser,$csystem) = times;
    </pre> <p>In scalar context, &quot;times&quot; returns $user.</p> <p>Children's times are only included for terminated children.</p> <p>Portability issues: &quot;times&quot; in perlport.</p> </dd> 
<dt>tr///</dt> 
<dd>The transliteration operator. Same as &quot;y///&quot;. See &quot;Quote-Like Operators&quot; in perlop.</dd> 
<dt>truncate FILEHANDLE,LENGTH</dt> 
 
<dt>truncate EXPR,LENGTH</dt> 
<dd>Truncates the file opened on FILEHANDLE, or named by EXPR, to the specified length. Raises an exception if truncate isn't implemented on your system. Returns true if successful, &quot;undef&quot; on error. <p>The behavior is undefined if LENGTH is greater than the length of the file.</p> <p>The position in the file of FILEHANDLE is left unchanged. You may want to call seek before writing to the file.</p> <p>Portability issues: &quot;truncate&quot; in perlport.</p> </dd> 
<dt>uc EXPR</dt> 
 
<dt>uc</dt> 
<dd>Returns an uppercased version of EXPR. If EXPR is omitted, uses $_.  <pre>    my $str = uc(&quot;Perl is GREAT&quot;); # &quot;PERL IS GREAT&quot;
    </pre> <p>This function behaves the same way under various pragmas, such as in a locale, as &quot;lc&quot; does.</p> <p>If you want titlecase mapping on initial letters see &quot;ucfirst&quot; instead.</p> <p><b>Note:</b> This is the internal function implementing the &quot;\U&quot; escape in double-quoted strings.</p>  <pre>    my $str = &quot;Perl is \Ugreat\E&quot;; # &quot;Perl is GREAT&quot;
    </pre> </dd> 
<dt>ucfirst EXPR</dt> 
 
<dt>ucfirst</dt> 
<dd>Returns the value of EXPR with the <b>first</b> character in uppercase (Unicode calls this titlecase). If EXPR is omitted, &quot;ucfirst&quot; uses $_.  <pre>    my $str = ucfirst(&quot;hello world!&quot;); # &quot;Hello world!&quot;
    </pre> <p>This function behaves the same way under various pragmas, such as in a locale, as &quot;lc&quot; does.</p> <p><b>Note:</b> This is the internal function implementing the &quot;\u&quot; escape in double-quoted strings.</p>  <pre>    my $str = &quot;\uperl\E is great&quot;; # &quot;Perl is great&quot;
    </pre> </dd> 
<dt>umask EXPR</dt> 
 
<dt>umask</dt> 
<dd>Sets the umask for the process to EXPR and returns the previous value. If EXPR is omitted, merely returns the current umask. <p>The Unix permission &quot;rwxr-x---&quot; is represented as three sets of three bits, or three octal digits: 0750 (the leading 0 indicates octal and isn't one of the digits). The &quot;umask&quot; value is such a number representing disabled permissions bits. The permission (or &quot;mode&quot;) values you pass &quot;mkdir&quot; or &quot;sysopen&quot; are modified by your umask, so even if you tell &quot;sysopen&quot; to create a file with permissions 0777, if your umask is 0022, then the file will actually be created with permissions 0755. If your &quot;umask&quot; were 0027 (group can't write; others can't read, write, or execute), then passing &quot;sysopen&quot; 0666 would create a file with mode 0640 (because &quot;0666 &amp;~ 027&quot; is 0640).</p> <p>Here's some advice: supply a creation mode of 0666 for regular files (in &quot;sysopen&quot;) and one of 0777 for directories (in &quot;mkdir&quot;) and executable files. This gives users the freedom of choice: if they want protected files, they might choose process umasks of 022, 027, or even the particularly antisocial mask of 077. Programs should rarely if ever make policy decisions better left to the user. The exception to this is when writing files that should be kept private: mail files, web browser cookies, <i>.rhosts</i> files, and so on.</p> <p>If <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2) is not implemented on your system and you are trying to restrict access for <i>yourself</i> (i.e., &quot;(EXPR &amp; 0700) &gt; 0&quot;), raises an exception. If <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2) is not implemented and you are not trying to restrict access for yourself, returns &quot;undef&quot;.</p> <p>Remember that a umask is a number, usually given in octal; it is <i>not</i> a string of octal digits. See also &quot;oct&quot;, if all you have is a string.</p> <p>Portability issues: &quot;umask&quot; in perlport.</p> </dd> 
<dt>undef EXPR</dt> 
 
<dt>undef</dt> 
<dd>Undefines the value of EXPR, which must be an lvalue. Use only on a scalar value, an array (using &quot;@&quot;), a hash (using &quot;%&quot;), a subroutine (using &quot;&amp;&quot;), or a typeglob (using &quot;*&quot;). Saying &quot;undef $hash{$key}&quot; will probably not do what you expect on most predefined variables or DBM list values, so don't do that; see &quot;delete&quot;. Always returns the undefined value. You can omit the EXPR, in which case nothing is undefined, but you still get an undefined value that you could, for instance, return from a subroutine, assign to a variable, or pass as a parameter. Examples:  <pre>    undef $foo;
    undef $bar{'blurfl'};      # Compare to: delete $bar{'blurfl'};
    undef @ary;
    undef %hash;
    undef &amp;mysub;
    undef *xyz;       # destroys $xyz, @xyz, %xyz, &amp;xyz, etc.
    return (wantarray ? (undef, $errmsg) : undef) if $they_blew_it;
    select undef, undef, undef, 0.25;
    my ($x, $y, undef, $z) = foo();    # Ignore third value returned
    </pre> <p>Note that this is a unary operator, not a list operator.</p> </dd> 
<dt>unlink LIST</dt> 
 
<dt>unlink</dt> 
<dd>Deletes a list of files. On success, it returns the number of files it successfully deleted. On failure, it returns false and sets $! (errno):  <pre>    my $unlinked = unlink 'a', 'b', 'c';
    unlink @goners;
    unlink glob &quot;*.bak&quot;;
    </pre> <p>On error, &quot;unlink&quot; will not tell you which files it could not remove. If you want to know which files you could not remove, try them one at a time:</p>  <pre>     foreach my $file ( @goners ) {
         unlink $file or warn &quot;Could not unlink $file: $!&quot;;
     }
    </pre> <p>Note: &quot;unlink&quot; will not attempt to delete directories unless you are superuser and the <b>-U</b> flag is supplied to Perl. Even if these conditions are met, be warned that unlinking a directory can inflict damage on your filesystem. Finally, using &quot;unlink&quot; on directories is not supported on many operating systems. Use &quot;rmdir&quot; instead.</p> <p>If LIST is omitted, &quot;unlink&quot; uses $_.</p> </dd> 
<dt>unpack TEMPLATE,EXPR</dt> 
 
<dt>unpack TEMPLATE</dt> 
<dd>&quot;unpack&quot; does the reverse of &quot;pack&quot;: it takes a string and expands it out into a list of values. (In scalar context, it returns merely the first value produced.) <p>If EXPR is omitted, unpacks the $_ string. See perlpacktut for an introduction to this function.</p> <p>The string is broken into chunks described by the TEMPLATE. Each chunk is converted separately to a value. Typically, either the string is a result of &quot;pack&quot;, or the characters of the string represent a C structure of some kind.</p> <p>The TEMPLATE has the same format as in the &quot;pack&quot; function. Here's a subroutine that does substring:</p>  <pre>    sub substr {
        my ($what, $where, $howmuch) = @_;
        unpack(&quot;x$where a$howmuch&quot;, $what);
    }
    </pre> <p>and then there's</p>  <pre>    sub ordinal { unpack(&quot;W&quot;,$_[0]); } # same as ord()
    </pre> <p>In addition to fields allowed in &quot;pack&quot;, you may prefix a field with a %&lt;number&gt; to indicate that you want a &lt;number&gt;-bit checksum of the items instead of the items themselves. Default is a 16-bit checksum. The checksum is calculated by summing numeric values of expanded values (for string fields the sum of ord($char) is taken; for bit fields the sum of zeroes and ones).</p> <p>For example, the following computes the same number as the System V sum program:</p>  <pre>    my $checksum = do {
        local $/;  # slurp!
        unpack(&quot;%32W*&quot;, readline) % 65535;
    };
    </pre> <p>The following efficiently counts the number of set bits in a bit vector:</p>  <pre>    my $setbits = unpack(&quot;%32b*&quot;, $selectmask);
    </pre> <p>The &quot;p&quot; and &quot;P&quot; formats should be used with care. Since Perl has no way of checking whether the value passed to &quot;unpack&quot; corresponds to a valid memory location, passing a pointer value that's not known to be valid is likely to have disastrous consequences.</p> <p>If there are more pack codes or if the repeat count of a field or a group is larger than what the remainder of the input string allows, the result is not well defined: the repeat count may be decreased, or &quot;unpack&quot; may produce empty strings or zeros, or it may raise an exception. If the input string is longer than one described by the TEMPLATE, the remainder of that input string is ignored.</p> <p>See &quot;pack&quot; for more examples and notes.</p> </dd> 
<dt>unshift ARRAY,LIST</dt> 
<dd>Add one or more elements to the <b>beginning</b> of an array. This is the opposite of a &quot;shift&quot;.  <pre>    my @animals = (&quot;cat&quot;);
    unshift(@animals, &quot;mouse&quot;); # (&quot;mouse&quot;, &quot;cat&quot;)
    my @colors = (&quot;red&quot;);
    unshift(@colors, (&quot;blue&quot;, &quot;green&quot;)); # (&quot;blue&quot;, &quot;green&quot;, &quot;red&quot;)
    </pre> <p>Returns the new number of elements in the updated array.</p>  <pre>    # Return value is the number of items in the updated array
    my $color_count = unshift(@colors, (&quot;yellow&quot;, &quot;purple&quot;));
    say &quot;There are $color_count colors in the updated array&quot;;
    </pre> <p>Note the LIST is prepended whole, not one element at a time, so the prepended elements stay in the same order. Use &quot;reverse&quot; to do the reverse.</p> <p>Starting with Perl 5.14, an experimental feature allowed &quot;unshift&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> </dd> 
<dt>untie VARIABLE</dt> 
<dd>Breaks the binding between a variable and a package. (See tie.) Has no effect if the variable is not tied.</dd> 
<dt>use Module VERSION LIST</dt> 
 
<dt>use Module VERSION</dt> 
 
<dt>use Module LIST</dt> 
 
<dt>use Module</dt> 
<dd>Imports some semantics into the current package from the named module, generally by aliasing certain subroutine or variable names into your package. It is exactly equivalent to  <pre>    BEGIN { require Module; Module-&gt;import( LIST ); }
    </pre> <p>except that Module <i>must</i> be a bareword. The importation can be made conditional by using the if module.</p> <p>The &quot;BEGIN&quot; forces the &quot;require&quot; and &quot;import&quot; to happen at compile time. The &quot;require&quot; makes sure the module is loaded into memory if it hasn't been yet. The &quot;import&quot; is not a builtin; it's just an ordinary static method call into the &quot;Module&quot; package to tell the module to import the list of features back into the current package. The module can implement its &quot;import&quot; method any way it likes, though most modules just choose to derive their &quot;import&quot; method via inheritance from the &quot;Exporter&quot; class that is defined in the &quot;Exporter&quot; module. See Exporter. If no &quot;import&quot; method can be found, then the call is skipped, even if there is an AUTOLOAD method.</p> <p>If you do not want to call the package's &quot;import&quot; method (for instance, to stop your namespace from being altered), explicitly supply the empty list:</p>  <pre>    use Module ();
    </pre> <p>That is exactly equivalent to</p>  <pre>    BEGIN { require Module }
    </pre> <p>If the VERSION argument is present between Module and LIST, then the &quot;use&quot; will call the &quot;VERSION&quot; method in class Module with the given version as an argument:</p>  <pre>    use Module 12.34;
    </pre> <p>is equivalent to:</p>  <pre>    BEGIN { require Module; Module-&gt;VERSION(12.34) }
    </pre> <p>The default &quot;VERSION&quot; method, inherited from the &quot;UNIVERSAL&quot; class, croaks if the given version is larger than the value of the variable $Module::VERSION.</p> <p>The VERSION argument cannot be an arbitrary expression. It only counts as a VERSION argument if it is a version number literal, starting with either a digit or &quot;v&quot; followed by a digit. Anything that doesn't look like a version literal will be parsed as the start of the LIST. Nevertheless, many attempts to use an arbitrary expression as a VERSION argument will appear to work, because Exporter's &quot;import&quot; method handles numeric arguments specially, performing version checks rather than treating them as things to export.</p> <p>Again, there is a distinction between omitting LIST (&quot;import&quot; called with no arguments) and an explicit empty LIST &quot;()&quot; (&quot;import&quot; not called). Note that there is no comma after VERSION!</p> <p>Because this is a wide-open interface, pragmas (compiler directives) are also implemented this way. Some of the currently implemented pragmas are:</p>  <pre>    use constant;
    use diagnostics;
    use integer;
    use feature  qw(say signatures bitwise);
    use sigtrap  qw(SEGV BUS);
    use strict   qw(subs vars refs);
    use subs     qw(afunc blurfl);
    use warnings qw(all);
    </pre> <p>Some of these pseudo-modules import semantics into the current block scope (like &quot;strict&quot; or &quot;integer&quot;, unlike ordinary modules, which import symbols into the current package (which are effective through the end of the file).</p> <p>Because &quot;use&quot; takes effect at compile time, it doesn't respect the ordinary flow control of the code being compiled. In particular, putting a &quot;use&quot; inside the false branch of a conditional doesn't prevent it from being processed. If a module or pragma only needs to be loaded conditionally, this can be done using the if pragma:</p>  <pre>    use if $] &lt; 5.008, &quot;utf8&quot;;
    use if WANT_WARNINGS, warnings =&gt; qw(all);
    </pre> <p>There's a corresponding &quot;no&quot; declaration that unimports meanings imported by &quot;use&quot;, i.e., it calls &quot;Module-&gt;unimport(LIST)&quot; instead of &quot;import&quot;. It behaves just as &quot;import&quot; does with VERSION, an omitted or empty LIST, or no unimport method being found.</p>  <pre>    no integer;
    no strict 'refs';
    no warnings;
    </pre> <p>See perlmodlib for a list of standard modules and pragmas. See perlrun for the &quot;-M&quot; and &quot;-m&quot; command-line options to Perl that give &quot;use&quot; functionality from the command-line.</p> </dd> 
<dt>use VERSION</dt> 
<dd>Lexically enables all features available in the requested version as defined by the feature pragma, disabling any features not in the requested version's feature bundle. See feature. <p>VERSION may be either a v-string such as v5.24.1, which will be compared to $^V (aka $PERL_VERSION), or a numeric argument of the form 5.024001, which will be compared to $]. An exception is raised if VERSION is greater than the version of the current Perl interpreter; Perl will not attempt to parse the rest of the file. Compare with &quot;require&quot;, which can do a similar check at run time.</p> <p>If the specified Perl version is 5.12 or higher, strictures are enabled lexically as with &quot;use strict&quot;.</p> <p>If the specified Perl version is 5.35.0 or higher, warnings are enabled.</p> <p>If the specified Perl version is 5.39.0 or higher, builtin functions are imported lexically as with &quot;use builtin&quot; with a corresponding version bundle.</p> <p>Use of &quot;use VERSION&quot; while another is in effect is not allowed with a &quot;use v5.39;&quot; or greater version. For lower versions, &quot;use VERSION&quot; will override most behavior of a previous &quot;use VERSION&quot;, possibly removing &quot;warnings&quot; and &quot;feature&quot; effects added by it. This behavior is deprecated, and a future release of perl will disallow changing the version once one has been declared. Additionally, a &quot;use VERSION&quot; with a version less than 5.11 is not allowed after a &quot;use VERSION&quot; with a version greater than 5.11.</p> <p>&quot;use VERSION&quot; does not load the <i>feature.pm</i>, <i>strict.pm</i>, <i>warnings.pm</i> or <i>builtin.pm</i> files, but instead implements the equivalent functionality directly.</p> <p>In the current implementation, any explicit use of &quot;no strict&quot; overrides &quot;use VERSION&quot;, even if it comes before it. However, this may be subject to change in a future release of Perl, so new code should not rely on this fact. It is recommended that a &quot;use VERSION&quot; declaration be the first significant statement within a file (possibly after a &quot;package&quot; statement or any amount of whitespace or comment), so that its effects happen first, and other pragmata are applied after it.</p> <p>Specifying VERSION as a numeric argument of the form 5.024001 should generally be avoided as older less readable syntax compared to v5.24.1. Before perl 5.8.0 released in 2002 the more verbose numeric form was the only supported syntax, which is why you might see it in older code.</p>  <pre>    use v5.24.1;    # compile time version check
    use 5.24.1;     # ditto
    use 5.024_001;  # ditto; older syntax compatible with perl 5.6
    </pre> <p>This is often useful if you need to check the current Perl version before &quot;use&quot;ing library modules that won't work with older versions of Perl. (We try not to do this more than we have to.)</p> <p>Symmetrically, &quot;no VERSION&quot; allows you to specify that you want a version of Perl older than the specified one. Historically this was added during early designs of the Raku language (formerly &quot;Perl 6&quot;), so that a Perl 5 program could begin</p>  <pre>    no 6;
    </pre> <p>to declare that it is not a Perl 6 program. As the two languages have different implementations, file naming conventions, and other infrastructure, this feature is now little used in practice and should be avoided in newly-written code.</p> <p>Care should be taken when using the &quot;no VERSION&quot; form, as it is <i>only</i> meant to be used to assert that the running Perl is of an earlier version than its argument and <i>not</i> to undo the feature-enabling side effects of &quot;use VERSION&quot;.</p> </dd> 
<dt>utime LIST</dt> 
<dd>Changes the access and modification times on each file of a list of files. The first two elements of the list must be the NUMERIC access and modification times, in that order. Returns the number of files successfully changed. The inode change time of each file is set to the current time. For example, this code has the same effect as the Unix <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) command when the files <i>already exist</i> and belong to the user running the program:  <pre>    #!/usr/bin/perl
    my $atime = my $mtime = time;
    utime $atime, $mtime, @ARGV;
    </pre> <p>Since Perl 5.8.0, if the first two elements of the list are &quot;undef&quot;, the <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2) syscall from your C library is called with a null second argument. On most systems, this will set the file's access and modification times to the current time (i.e., equivalent to the example above) and will work even on files you don't own provided you have write permission:</p>  <pre>    for my $file (@ARGV) {
        utime(undef, undef, $file)
            || warn &quot;Couldn't touch $file: $!&quot;;
    }
    </pre> <p>Under NFS this will use the time of the NFS server, not the time of the local machine. If there is a time synchronization problem, the NFS server and local machine will have different times. The Unix <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) command will in fact normally use this form instead of the one shown in the first example.</p> <p>Passing only one of the first two elements as &quot;undef&quot; is equivalent to passing a 0 and will not have the effect described when both are &quot;undef&quot;. This also triggers an uninitialized warning.</p> <p>On systems that support <b>futimes</b>(2), you may pass filehandles among the files. On systems that don't support <b>futimes</b>(2), passing filehandles raises an exception. Filehandles must be passed as globs or glob references to be recognized; barewords are considered filenames.</p> <p>Portability issues: &quot;utime&quot; in perlport.</p> </dd> 
<dt>values HASH</dt> 
 
<dt>values ARRAY</dt> 
<dd>Called in list context, returns a list consisting of all the value of the named hash, or in Perl 5.12 or later, the values of an array. Perl releases prior to 5.12 will produce a syntax error if you try to use an array argument. In scalar context, returns the number of keys or indices. <p>Array entries are returned in the order of lowest index first.</p> <p>Hash entries are returned in an apparently random order. The actual random order is specific to a given hash; the exact same series of operations on two hashes may result in a different order for each hash. Any insertion into the hash may change the order, as will any deletion, with the exception that the most recent key returned by &quot;each&quot; or &quot;keys&quot; may be deleted without changing the order. So long as a given hash is unmodified you may rely on &quot;keys&quot;, &quot;values&quot; and &quot;each&quot; to repeatedly return the same order as each other. See &quot;Algorithmic Complexity Attacks&quot; in perlsec for details on why hash order is randomized. Aside from the guarantees provided here, the exact details of Perl's hash algorithm and the hash traversal order are subject to change in any release of Perl. Tied hashes may behave differently to Perl's hashes with respect to changes in order on insertion and deletion of items.</p> <p>As a side effect, calling &quot;values&quot; resets the HASH or ARRAY's internal iterator (see &quot;each&quot;) before yielding the values. In particular, calling &quot;values&quot; in void context resets the iterator with no other overhead.</p> <p>Apart from resetting the iterator, &quot;values @array&quot; in list context is the same as plain @array. (We recommend that you use void context &quot;keys @array&quot; for this, but reasoned that taking &quot;values @array&quot; out would require more documentation than leaving it in.)</p> <p>Note that the values are not copied, which means modifying them will modify the contents of the hash:</p>  <pre>    for (values %hash)      { s/foo/bar/g }  # modifies %hash values
    for (@hash{keys %hash}) { s/foo/bar/g }  # same
    </pre> <p>Starting with Perl 5.14, an experimental feature allowed &quot;values&quot; to take a scalar expression. This experiment has been deemed unsuccessful, and was removed as of Perl 5.24.</p> <p>To avoid confusing would-be users of your code who are running earlier versions of Perl with mysterious syntax errors, put this sort of thing at the top of your file to signal that your code will work <i>only</i> on Perls of a recent vintage:</p>  <pre>    use v5.12;  # so keys/values/each work on arrays
    </pre> <p>See also &quot;keys&quot;, &quot;each&quot;, and &quot;sort&quot;.</p> </dd> 
<dt>vec EXPR,OFFSET,BITS</dt> 
<dd>Treats the string in EXPR as a bit vector made up of elements of width BITS and returns the value of the element specified by OFFSET as an unsigned integer. BITS therefore specifies the number of bits that are reserved for each element in the bit vector. This must be a power of two from 1 to 32 (or 64, if your platform supports that). <p>If BITS is 8, &quot;elements&quot; coincide with bytes of the input string.</p> <p>If BITS is 16 or more, bytes of the input string are grouped into chunks of size BITS/8, and each group is converted to a number as with &quot;pack&quot;/&quot;unpack&quot; with big-endian formats &quot;n&quot;/&quot;N&quot; (and analogously for BITS==64). See &quot;pack&quot; for details.</p> <p>If bits is 4 or less, the string is broken into bytes, then the bits of each byte are broken into 8/BITS groups. Bits of a byte are numbered in a little-endian-ish way, as in 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80. For example, breaking the single input byte chr(0x36) into two groups gives a list &quot;(0x6, 0x3)&quot;; breaking it into 4 groups gives &quot;(0x2, 0x1, 0x3, 0x0)&quot;.</p> <p>&quot;vec&quot; may also be assigned to, in which case parentheses are needed to give the expression the correct precedence as in</p>  <pre>    vec($image, $max_x * $x + $y, 8) = 3;
    </pre> <p>If the selected element is outside the string, the value 0 is returned. If an element off the end of the string is written to, Perl will first extend the string with sufficiently many zero bytes. It is an error to try to write off the beginning of the string (i.e., negative OFFSET).</p> <p>If the string happens to be encoded as UTF-8 internally (and thus has the UTF8 flag set), &quot;vec&quot; tries to convert it to use a one-byte-per-character internal representation. However, if the string contains characters with values of 256 or higher, a fatal error will occur.</p> <p>Strings created with &quot;vec&quot; can also be manipulated with the logical operators &quot;|&quot;, &quot;&amp;&quot;, &quot;^&quot;, and &quot;~&quot;. These operators will assume a bit vector operation is desired when both operands are strings. See &quot;Bitwise String Operators&quot; in perlop.</p> <p>The following code will build up an ASCII string saying 'PerlPerlPerl'. The comments show the string after each step. Note that this code works in the same way on big-endian or little-endian machines.</p>  <pre>    my $foo = '';
    vec($foo,  0, 32) = 0x5065726C; # 'Perl'
    # $foo eq &quot;Perl&quot; eq &quot;\x50\x65\x72\x6C&quot;, 32 bits
    print vec($foo, 0, 8);  # prints 80 == 0x50 == ord('P')
    vec($foo,  2, 16) = 0x5065; # 'PerlPe'
    vec($foo,  3, 16) = 0x726C; # 'PerlPerl'
    vec($foo,  8,  8) = 0x50;   # 'PerlPerlP'
    vec($foo,  9,  8) = 0x65;   # 'PerlPerlPe'
    vec($foo, 20,  4) = 2;      # 'PerlPerlPe'   . &quot;\x02&quot;
    vec($foo, 21,  4) = 7;      # 'PerlPerlPer'
                                   # 'r' is &quot;\x72&quot;
    vec($foo, 45,  2) = 3;      # 'PerlPerlPer'  . &quot;\x0c&quot;
    vec($foo, 93,  1) = 1;      # 'PerlPerlPer'  . &quot;\x2c&quot;
    vec($foo, 94,  1) = 1;      # 'PerlPerlPerl'
                                   # 'l' is &quot;\x6c&quot;
    </pre> <p>To transform a bit vector into a string or list of 0's and 1's, use these:</p>  <pre>    my $bits = unpack(&quot;b*&quot;, $vector);
    my @bits = split(//, unpack(&quot;b*&quot;, $vector));
    </pre> <p>If you know the exact length in bits, it can be used in place of the &quot;*&quot;.</p> <p>Here is an example to illustrate how the bits actually fall in place:</p>  <pre>  #!/usr/bin/perl -wl
  print &lt;&lt;'EOT';
                                    0         1         2         3
                     unpack(&quot;V&quot;,$_) 01234567890123456789012345678901
  ------------------------------------------------------------------
  EOT
  for $w (0..3) {
      $width = 2**$w;
      for ($shift=0; $shift &lt; $width; ++$shift) {
          for ($off=0; $off &lt; 32/$width; ++$off) {
              $str = pack(&quot;B*&quot;, &quot;0&quot;x32);
              $bits = (1&lt;&lt;$shift);
              vec($str, $off, $width) = $bits;
              $res = unpack(&quot;b*&quot;,$str);
              $val = unpack(&quot;V&quot;, $str);
              write;
          }
      }
  }
  format STDOUT =
  vec($_,@#,@#) = @&lt;&lt; == @######### @&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;
  $off, $width, $bits, $val, $res
  .
  __END__
    </pre> <p>Regardless of the machine architecture on which it runs, the example above should print the following table:</p>  <pre>                                    0         1         2         3
                     unpack(&quot;V&quot;,$_) 01234567890123456789012345678901
  ------------------------------------------------------------------
  vec($_, 0, 1) = 1   ==          1 10000000000000000000000000000000
  vec($_, 1, 1) = 1   ==          2 01000000000000000000000000000000
  vec($_, 2, 1) = 1   ==          4 00100000000000000000000000000000
  vec($_, 3, 1) = 1   ==          8 00010000000000000000000000000000
  vec($_, 4, 1) = 1   ==         16 00001000000000000000000000000000
  vec($_, 5, 1) = 1   ==         32 00000100000000000000000000000000
  vec($_, 6, 1) = 1   ==         64 00000010000000000000000000000000
  vec($_, 7, 1) = 1   ==        128 00000001000000000000000000000000
  vec($_, 8, 1) = 1   ==        256 00000000100000000000000000000000
  vec($_, 9, 1) = 1   ==        512 00000000010000000000000000000000
  vec($_,10, 1) = 1   ==       1024 00000000001000000000000000000000
  vec($_,11, 1) = 1   ==       2048 00000000000100000000000000000000
  vec($_,12, 1) = 1   ==       4096 00000000000010000000000000000000
  vec($_,13, 1) = 1   ==       8192 00000000000001000000000000000000
  vec($_,14, 1) = 1   ==      16384 00000000000000100000000000000000
  vec($_,15, 1) = 1   ==      32768 00000000000000010000000000000000
  vec($_,16, 1) = 1   ==      65536 00000000000000001000000000000000
  vec($_,17, 1) = 1   ==     131072 00000000000000000100000000000000
  vec($_,18, 1) = 1   ==     262144 00000000000000000010000000000000
  vec($_,19, 1) = 1   ==     524288 00000000000000000001000000000000
  vec($_,20, 1) = 1   ==    1048576 00000000000000000000100000000000
  vec($_,21, 1) = 1   ==    2097152 00000000000000000000010000000000
  vec($_,22, 1) = 1   ==    4194304 00000000000000000000001000000000
  vec($_,23, 1) = 1   ==    8388608 00000000000000000000000100000000
  vec($_,24, 1) = 1   ==   16777216 00000000000000000000000010000000
  vec($_,25, 1) = 1   ==   33554432 00000000000000000000000001000000
  vec($_,26, 1) = 1   ==   67108864 00000000000000000000000000100000
  vec($_,27, 1) = 1   ==  134217728 00000000000000000000000000010000
  vec($_,28, 1) = 1   ==  268435456 00000000000000000000000000001000
  vec($_,29, 1) = 1   ==  536870912 00000000000000000000000000000100
  vec($_,30, 1) = 1   == 1073741824 00000000000000000000000000000010
  vec($_,31, 1) = 1   == 2147483648 00000000000000000000000000000001
  vec($_, 0, 2) = 1   ==          1 10000000000000000000000000000000
  vec($_, 1, 2) = 1   ==          4 00100000000000000000000000000000
  vec($_, 2, 2) = 1   ==         16 00001000000000000000000000000000
  vec($_, 3, 2) = 1   ==         64 00000010000000000000000000000000
  vec($_, 4, 2) = 1   ==        256 00000000100000000000000000000000
  vec($_, 5, 2) = 1   ==       1024 00000000001000000000000000000000
  vec($_, 6, 2) = 1   ==       4096 00000000000010000000000000000000
  vec($_, 7, 2) = 1   ==      16384 00000000000000100000000000000000
  vec($_, 8, 2) = 1   ==      65536 00000000000000001000000000000000
  vec($_, 9, 2) = 1   ==     262144 00000000000000000010000000000000
  vec($_,10, 2) = 1   ==    1048576 00000000000000000000100000000000
  vec($_,11, 2) = 1   ==    4194304 00000000000000000000001000000000
  vec($_,12, 2) = 1   ==   16777216 00000000000000000000000010000000
  vec($_,13, 2) = 1   ==   67108864 00000000000000000000000000100000
  vec($_,14, 2) = 1   ==  268435456 00000000000000000000000000001000
  vec($_,15, 2) = 1   == 1073741824 00000000000000000000000000000010
  vec($_, 0, 2) = 2   ==          2 01000000000000000000000000000000
  vec($_, 1, 2) = 2   ==          8 00010000000000000000000000000000
  vec($_, 2, 2) = 2   ==         32 00000100000000000000000000000000
  vec($_, 3, 2) = 2   ==        128 00000001000000000000000000000000
  vec($_, 4, 2) = 2   ==        512 00000000010000000000000000000000
  vec($_, 5, 2) = 2   ==       2048 00000000000100000000000000000000
  vec($_, 6, 2) = 2   ==       8192 00000000000001000000000000000000
  vec($_, 7, 2) = 2   ==      32768 00000000000000010000000000000000
  vec($_, 8, 2) = 2   ==     131072 00000000000000000100000000000000
  vec($_, 9, 2) = 2   ==     524288 00000000000000000001000000000000
  vec($_,10, 2) = 2   ==    2097152 00000000000000000000010000000000
  vec($_,11, 2) = 2   ==    8388608 00000000000000000000000100000000
  vec($_,12, 2) = 2   ==   33554432 00000000000000000000000001000000
  vec($_,13, 2) = 2   ==  134217728 00000000000000000000000000010000
  vec($_,14, 2) = 2   ==  536870912 00000000000000000000000000000100
  vec($_,15, 2) = 2   == 2147483648 00000000000000000000000000000001
  vec($_, 0, 4) = 1   ==          1 10000000000000000000000000000000
  vec($_, 1, 4) = 1   ==         16 00001000000000000000000000000000
  vec($_, 2, 4) = 1   ==        256 00000000100000000000000000000000
  vec($_, 3, 4) = 1   ==       4096 00000000000010000000000000000000
  vec($_, 4, 4) = 1   ==      65536 00000000000000001000000000000000
  vec($_, 5, 4) = 1   ==    1048576 00000000000000000000100000000000
  vec($_, 6, 4) = 1   ==   16777216 00000000000000000000000010000000
  vec($_, 7, 4) = 1   ==  268435456 00000000000000000000000000001000
  vec($_, 0, 4) = 2   ==          2 01000000000000000000000000000000
  vec($_, 1, 4) = 2   ==         32 00000100000000000000000000000000
  vec($_, 2, 4) = 2   ==        512 00000000010000000000000000000000
  vec($_, 3, 4) = 2   ==       8192 00000000000001000000000000000000
  vec($_, 4, 4) = 2   ==     131072 00000000000000000100000000000000
  vec($_, 5, 4) = 2   ==    2097152 00000000000000000000010000000000
  vec($_, 6, 4) = 2   ==   33554432 00000000000000000000000001000000
  vec($_, 7, 4) = 2   ==  536870912 00000000000000000000000000000100
  vec($_, 0, 4) = 4   ==          4 00100000000000000000000000000000
  vec($_, 1, 4) = 4   ==         64 00000010000000000000000000000000
  vec($_, 2, 4) = 4   ==       1024 00000000001000000000000000000000
  vec($_, 3, 4) = 4   ==      16384 00000000000000100000000000000000
  vec($_, 4, 4) = 4   ==     262144 00000000000000000010000000000000
  vec($_, 5, 4) = 4   ==    4194304 00000000000000000000001000000000
  vec($_, 6, 4) = 4   ==   67108864 00000000000000000000000000100000
  vec($_, 7, 4) = 4   == 1073741824 00000000000000000000000000000010
  vec($_, 0, 4) = 8   ==          8 00010000000000000000000000000000
  vec($_, 1, 4) = 8   ==        128 00000001000000000000000000000000
  vec($_, 2, 4) = 8   ==       2048 00000000000100000000000000000000
  vec($_, 3, 4) = 8   ==      32768 00000000000000010000000000000000
  vec($_, 4, 4) = 8   ==     524288 00000000000000000001000000000000
  vec($_, 5, 4) = 8   ==    8388608 00000000000000000000000100000000
  vec($_, 6, 4) = 8   ==  134217728 00000000000000000000000000010000
  vec($_, 7, 4) = 8   == 2147483648 00000000000000000000000000000001
  vec($_, 0, 8) = 1   ==          1 10000000000000000000000000000000
  vec($_, 1, 8) = 1   ==        256 00000000100000000000000000000000
  vec($_, 2, 8) = 1   ==      65536 00000000000000001000000000000000
  vec($_, 3, 8) = 1   ==   16777216 00000000000000000000000010000000
  vec($_, 0, 8) = 2   ==          2 01000000000000000000000000000000
  vec($_, 1, 8) = 2   ==        512 00000000010000000000000000000000
  vec($_, 2, 8) = 2   ==     131072 00000000000000000100000000000000
  vec($_, 3, 8) = 2   ==   33554432 00000000000000000000000001000000
  vec($_, 0, 8) = 4   ==          4 00100000000000000000000000000000
  vec($_, 1, 8) = 4   ==       1024 00000000001000000000000000000000
  vec($_, 2, 8) = 4   ==     262144 00000000000000000010000000000000
  vec($_, 3, 8) = 4   ==   67108864 00000000000000000000000000100000
  vec($_, 0, 8) = 8   ==          8 00010000000000000000000000000000
  vec($_, 1, 8) = 8   ==       2048 00000000000100000000000000000000
  vec($_, 2, 8) = 8   ==     524288 00000000000000000001000000000000
  vec($_, 3, 8) = 8   ==  134217728 00000000000000000000000000010000
  vec($_, 0, 8) = 16  ==         16 00001000000000000000000000000000
  vec($_, 1, 8) = 16  ==       4096 00000000000010000000000000000000
  vec($_, 2, 8) = 16  ==    1048576 00000000000000000000100000000000
  vec($_, 3, 8) = 16  ==  268435456 00000000000000000000000000001000
  vec($_, 0, 8) = 32  ==         32 00000100000000000000000000000000
  vec($_, 1, 8) = 32  ==       8192 00000000000001000000000000000000
  vec($_, 2, 8) = 32  ==    2097152 00000000000000000000010000000000
  vec($_, 3, 8) = 32  ==  536870912 00000000000000000000000000000100
  vec($_, 0, 8) = 64  ==         64 00000010000000000000000000000000
  vec($_, 1, 8) = 64  ==      16384 00000000000000100000000000000000
  vec($_, 2, 8) = 64  ==    4194304 00000000000000000000001000000000
  vec($_, 3, 8) = 64  == 1073741824 00000000000000000000000000000010
  vec($_, 0, 8) = 128 ==        128 00000001000000000000000000000000
  vec($_, 1, 8) = 128 ==      32768 00000000000000010000000000000000
  vec($_, 2, 8) = 128 ==    8388608 00000000000000000000000100000000
  vec($_, 3, 8) = 128 == 2147483648 00000000000000000000000000000001
    </pre> </dd> 
<dt>wait</dt> 
<dd>Behaves like <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) on your system: it waits for a child process to terminate and returns the pid of the deceased process, or -1 if there are no child processes. The status is returned in $? and &quot;${^CHILD_ERROR_NATIVE}&quot;. Note that a return value of -1 could mean that child processes are being automatically reaped, as described in perlipc. <p>If you use &quot;wait&quot; in your handler for $SIG{CHLD}, it may accidentally wait for the child created by &quot;qx&quot; or &quot;system&quot;. See perlipc for details.</p> <p>Equivalent to &quot;waitpid(-1, 0)&quot;.</p> <p>Portability issues: &quot;wait&quot; in perlport.</p> </dd> 
<dt>waitpid PID,FLAGS</dt> 
<dd>Waits for a particular child process to terminate and returns the pid of the deceased process, or -1 if there is no such child process. A non-blocking wait (with WNOHANG in FLAGS) can return 0 if there are child processes matching PID but none have terminated yet. The status is returned in $? and &quot;${^CHILD_ERROR_NATIVE}&quot;. <p>A PID of 0 indicates to wait for any child process whose process group ID is equal to that of the current process. A PID of less than -1 indicates to wait for any child process whose process group ID is equal to -PID. A PID of -1 indicates to wait for any child process.</p> <p>If you say</p>  <pre>    use POSIX &quot;:sys_wait_h&quot;;
    my $kid;
    do {
        $kid = waitpid(-1, WNOHANG);
    } while $kid &gt; 0;
    </pre> <p>or</p>  <pre>    1 while waitpid(-1, WNOHANG) &gt; 0;
    </pre> <p>then you can do a non-blocking wait for all pending zombie processes (see &quot;WAIT&quot; in POSIX). Non-blocking wait is available on machines supporting either the <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) or <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2) syscalls. However, waiting for a particular pid with FLAGS of 0 is implemented everywhere. (Perl emulates the system call by remembering the status values of processes that have exited but have not been harvested by the Perl script yet.)</p> <p>Note that on some systems, a return value of -1 could mean that child processes are being automatically reaped. See perlipc for details, and for other examples.</p> <p>Portability issues: &quot;waitpid&quot; in perlport.</p> </dd> 
<dt>wantarray</dt> 
<dd>Returns true if the context of the currently executing subroutine or &quot;eval&quot; is looking for a list value. Returns false if the context is looking for a scalar. Returns the undefined value if the context is looking for no value (void context).  <pre>    return unless defined wantarray; # don't bother doing more
    my @a = complex_calculation();
    return wantarray ? @a : &quot;@a&quot;;
    </pre> <p>&quot;wantarray&quot;'s result is unspecified in the top level of a file, in a &quot;BEGIN&quot;, &quot;UNITCHECK&quot;, &quot;CHECK&quot;, &quot;INIT&quot; or &quot;END&quot; block, or in a &quot;DESTROY&quot; method.</p> <p>This function should have been named <b>wantlist()</b> instead.</p> </dd> 
<dt>warn LIST</dt> 
<dd>Emits a warning, usually by printing it to &quot;STDERR&quot;. &quot;warn&quot; interprets its operand LIST in the same way as &quot;die&quot;, but is slightly different in what it defaults to when LIST is empty or makes an empty string. If it is empty and $@ already contains an exception value then that value is used after appending &quot;\t...caught&quot;. If it is empty and $@ is also empty then the string &quot;Warning: Something's wrong&quot; is used. <p>By default, the exception derived from the operand LIST is stringified and printed to &quot;STDERR&quot;. This behaviour can be altered by installing a $SIG{__WARN__} handler. If there is such a handler then no message is automatically printed; it is the handler's responsibility to deal with the exception as it sees fit (like, for instance, converting it into a &quot;die&quot;). Most handlers must therefore arrange to actually display the warnings that they are not prepared to deal with, by calling &quot;warn&quot; again in the handler. Note that this is quite safe and will not produce an endless loop, since &quot;__WARN__&quot; hooks are not called from inside one.</p> <p>You will find this behavior is slightly different from that of $SIG{__DIE__} handlers (which don't suppress the error text, but can instead call &quot;die&quot; again to change it).</p> <p>Using a &quot;__WARN__&quot; handler provides a powerful way to silence all warnings (even the so-called mandatory ones). An example:</p>  <pre>    # wipe out *all* compile-time warnings
    BEGIN { $SIG{'__WARN__'} = sub { warn $_[0] if $DOWARN } }
    my $foo = 10;
    my $foo = 20;          # no warning about duplicate my $foo,
                           # but hey, you asked for it!
    # no compile-time or run-time warnings before here
    $DOWARN = 1;
    # run-time warnings enabled after here
    warn &quot;\$foo is alive and $foo!&quot;;     # does show up
    </pre> <p>See perlvar for details on setting %SIG entries and for more examples. See the Carp module for other kinds of warnings using its &quot;carp&quot; and &quot;cluck&quot; functions.</p> </dd> 
<dt>write FILEHANDLE</dt> 
 
<dt>write EXPR</dt> 
 
<dt>write</dt> 
<dd>Writes a formatted record (possibly multi-line) to the specified FILEHANDLE, using the format associated with that file. By default the format for a file is the one having the same name as the filehandle, but the format for the current output channel (see the &quot;select&quot; function) may be set explicitly by assigning the name of the format to the $~ variable. <p>Top of form processing is handled automatically: if there is insufficient room on the current page for the formatted record, the page is advanced by writing a form feed and a special top-of-page format is used to format the new page header before the record is written. By default, the top-of-page format is the name of the filehandle with &quot;_TOP&quot; appended, or &quot;top&quot; in the current package if the former does not exist. This would be a problem with autovivified filehandles, but it may be dynamically set to the format of your choice by assigning the name to the $^ variable while that filehandle is selected. The number of lines remaining on the current page is in variable &quot;$-&quot;, which can be set to 0 to force a new page.</p> <p>If FILEHANDLE is unspecified, output goes to the current default output channel, which starts out as STDOUT but may be changed by the &quot;select&quot; operator. If the FILEHANDLE is an EXPR, then the expression is evaluated and the resulting string is used to look up the name of the FILEHANDLE at run time. For more on formats, see perlform.</p> <p>Note that write is <i>not</i> the opposite of &quot;read&quot;. Unfortunately.</p> </dd> 
<dt>y///</dt> 
<dd>The transliteration operator. Same as &quot;tr///&quot;. See &quot;Quote-Like Operators&quot; in perlop.</dd>
</dl> <h3>Non-function Keywords by Cross-reference</h3>
<p><i>perldata</i></p>
<dl> 
<dt>__DATA__</dt> 
 
<dt>__END__</dt> 
<dd>These keywords are documented in &quot;Special Literals&quot; in perldata.</dd>
</dl>
<p><i>perlmod</i></p>
<dl> 
<dt>BEGIN</dt> 
 
<dt>CHECK</dt> 
 
<dt>END</dt> 
 
<dt>INIT</dt> 
 
<dt>UNITCHECK</dt> 
<dd>These compile phase keywords are documented in &quot;BEGIN, UNITCHECK, CHECK, INIT and END&quot; in perlmod.</dd>
</dl>
<p><i>perlobj</i></p>
<dl> 
<dt>DESTROY</dt> 
<dd>This method keyword is documented in &quot;Destructors&quot; in perlobj.</dd>
</dl>
<p><i>perlop</i></p>
<dl> 
<dt>and</dt> 
 
<dt>cmp</dt> 
 
<dt>eq</dt> 
 
<dt>ge</dt> 
 
<dt>gt</dt> 
 
<dt>isa</dt> 
 
<dt>le</dt> 
 
<dt>lt</dt> 
 
<dt>ne</dt> 
 
<dt>not</dt> 
 
<dt>or</dt> 
 
<dt>x</dt> 
 
<dt>xor</dt> 
<dd>These operators are documented in perlop.</dd>
</dl>
<p><i>perlsub</i></p>
<dl> 
<dt>AUTOLOAD</dt> 
<dd>This keyword is documented in &quot;Autoloading&quot; in perlsub.</dd>
</dl>
<p><i>perlsyn</i></p>
<dl> 
<dt>else</dt> 
 
<dt>elsif</dt> 
 
<dt>for</dt> 
 
<dt>foreach</dt> 
 
<dt>if</dt> 
 
<dt>unless</dt> 
 
<dt>until</dt> 
 
<dt>while</dt> 
<dd>These flow-control keywords are documented in &quot;Compound Statements&quot; in perlsyn.</dd> 
<dt>elseif</dt> 
<dd>The &quot;else if&quot; keyword is spelled &quot;elsif&quot; in Perl. There's no &quot;elif&quot; or &quot;else if&quot; either. It does parse &quot;elseif&quot;, but only to warn you about not using it. <p>See the documentation for flow-control keywords in &quot;Compound Statements&quot; in perlsyn.</p> </dd> 
<dt>default</dt> 
 
<dt>given</dt> 
 
<dt>when</dt> 
<dd>These flow-control keywords related to the experimental switch feature are documented in &quot;Switch Statements&quot; in perlsyn.</dd> 
<dt>try</dt> 
 
<dt>catch</dt> 
 
<dt>finally</dt> 
<dd>These flow-control keywords related to the experimental &quot;try&quot; feature are documented in &quot;Try Catch Exception Handling&quot; in perlsyn.</dd> 
<dt>defer</dt> 
<dd>This flow-control keyword related to the experimental &quot;defer&quot; feature is documented in &quot;defer blocks&quot; in perlsyn.</dd> 
<dt>ADJUST</dt> 
<dd>This class-related phaser block is documented in perlclass.</dd>
</dl>
