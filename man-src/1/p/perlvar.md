---

title: "perlvar(1)"
name: "perlvar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlvar/"
description: "perlvar – Perl predefined variables"
---

<p>perlvar – Perl predefined variables</p> <h2>DESCRIPTION</h2> <h3>The Syntax of Variable Names</h3>
<p>Variable names in Perl can have several formats. Usually, they must begin with a letter or underscore, in which case they can be arbitrarily long (up to an internal limit of 251 characters) and may contain letters, digits, underscores, or the special sequence &quot;::&quot; or &quot;'&quot;. In this case, the part before the last &quot;::&quot; or &quot;'&quot; is taken to be a <i>package qualifier</i>; see perlmod. A Unicode letter that is not ASCII is not considered to be a letter unless &quot;use utf8&quot; is in effect, and somewhat more complicated rules apply; see &quot;Identifier parsing&quot; in perldata for details.</p>
<p>Perl variable names may also be a sequence of digits, a single punctuation character, or the two-character sequence: &quot;^&quot; (caret or CIRCUMFLEX ACCENT) followed by any one of the characters &quot;[][A-Z^_?\]&quot;. These names are all reserved for special uses by Perl; for example, the all-digits names are used to hold data captured by backreferences after a regular expression match.</p>
<p>Since Perl v5.6.0, Perl variable names may also be alphanumeric strings preceded by a caret. These must all be written using the demarcated variable form using curly braces such as &quot;${^Foo}&quot;; the braces are <b>not</b> optional. &quot;${^Foo}&quot; denotes the scalar variable whose name is considered to be a control-&quot;F&quot; followed by two &quot;o&quot;'s. (See &quot;Demarcated variable names using braces&quot; in perldata for more information on this form of spelling a variable name or specifying access to an element of an array or a hash). These variables are reserved for future special uses by Perl, except for the ones that begin with &quot;^_&quot; (caret-underscore). No name that begins with &quot;^_&quot; will acquire a special meaning in any future version of Perl; such names may therefore be used safely in programs. $^_ itself, however, <i>is</i> reserved.</p>
<p>Note that you also <b>must</b> use the demarcated form to access subscripts of variables of this type when interpolating, for instance to access the first element of the &quot;@{^CAPTURE}&quot; variable inside of a double quoted string you would write &quot;${^CAPTURE[0]}&quot; and NOT &quot;${^CAPTURE}[0]&quot; which would mean to reference a scalar variable named &quot;${^CAPTURE}&quot; and not index 0 of the magic &quot;@{^CAPTURE}&quot; array which is populated by the regex engine.</p>
<p>Perl identifiers that begin with digits or punctuation characters are exempt from the effects of the &quot;package&quot; declaration and are always forced to be in package &quot;main&quot;; they are also exempt from &quot;strict 'vars'&quot; errors. A few other names are also exempt in these ways:</p>

<pre>    ENV      STDIN
    INC      STDOUT
    ARGV     STDERR
    ARGVOUT
    SIG
</pre>
<p>In particular, the special &quot;${^_XYZ}&quot; variables are always taken to be in package &quot;main&quot;, regardless of any &quot;package&quot; declarations presently in scope.</p> <h2>SPECIAL VARIABLES</h2>
<p>The following names have special meaning to Perl. Most punctuation names have reasonable mnemonics, or analogs in the shells. Nevertheless, if you wish to use long variable names, you need only say:</p>

<pre>    use English;
</pre>
<p>at the top of your program. This aliases all the short names to the long names in the current package. Some even have medium names, generally borrowed from <b>awk</b>. For more info, please see English.</p>
<p>Before you continue, note the sort order for variables. In general, we first list the variables in case-insensitive, almost-lexicographical order (ignoring the &quot;{&quot; or &quot;^&quot; preceding words, as in &quot;${^UNICODE}&quot; or $^T), although $_ and @_ move up to the top of the pile. For variables with the same identifier, we list it in order of scalar, array, hash, and bareword.</p> <h3>General Variables</h3>
<dl> 
<dt>$ARG</dt> 
 
<dt>$_</dt> 
<dd>The default input and pattern-searching space. The following pairs are equivalent:  <pre>    while (&lt;&gt;) {...}    # equivalent only in while!
    while (defined($_ = &lt;&gt;)) {...}
    /^Subject:/
    $_ =~ /^Subject:/
    tr/a-z/A-Z/
    $_ =~ tr/a-z/A-Z/
    chomp
    chomp($_)
    </pre> <p>Here are the places where Perl will assume $_ even if you don't use it:</p> </dd>
</dl> <ul> <li>The following functions use $_ as a default argument: <p>abs, alarm, chomp, chop, chr, chroot, cos, defined, eval, evalbytes, exp, fc, glob, hex, int, lc, lcfirst, length, log, lstat, mkdir, oct, ord, pos, print, printf, quotemeta, readlink, readpipe, ref, require, reverse (in scalar context only), rmdir, say, sin, split (for its second argument), sqrt, stat, study, uc, ucfirst, unlink, unpack.</p> </li> <li>All file tests (&quot;-f&quot;, &quot;-d&quot;) except for &quot;-t&quot;, which defaults to STDIN. See &quot;-X&quot; in perlfunc</li> <li>The pattern matching operations &quot;m//&quot;, &quot;s///&quot; and &quot;tr///&quot; (aka &quot;y///&quot;) when used without an &quot;=~&quot; operator.</li> <li>The default iterator variable in a &quot;foreach&quot; loop if no other variable is supplied.</li> <li>The implicit iterator variable in the grep() and map() functions.</li> <li>The implicit variable of given().</li> <li>The default place to put the next value or input record when a &quot;&lt;FH&gt;&quot;, &quot;readline&quot;, &quot;readdir&quot; or &quot;each&quot; operation's result is tested by itself as the sole criterion of a &quot;while&quot; test. Outside a &quot;while&quot; test, this will not happen.</li>
</ul> <p>$_ is a global variable.</p>
<p>However, between perl v5.10.0 and v5.24.0, it could be used lexically by writing &quot;my $_&quot;. Making $_ refer to the global $_ in the same scope was then possible with &quot;our $_&quot;. This experimental feature was removed and is now a fatal error, but you may encounter it in older code.</p>
<p>Mnemonic: underline is understood in certain operations.</p> <dl> 
<dt>@ARG</dt> 
 
<dt>@_</dt> 
<dd>Within a subroutine the array @_ contains the parameters passed to that subroutine. Inside a subroutine, @_ is the default array for the array operators &quot;pop&quot; and &quot;shift&quot;. <p>See perlsub.</p> </dd> 
<dt>$LIST_SEPARATOR</dt> 
 
<dt>$&quot;</dt> 
<dd>When an array or an array slice is interpolated into a double-quoted string or a similar context such as &quot;/.../&quot;, its elements are separated by this value. Default is a space. For example, this:  <pre>    print &quot;The array is: @array\n&quot;;
    </pre> <p>is equivalent to this:</p>  <pre>    print &quot;The array is: &quot; . join($&quot;, @array) . &quot;\n&quot;;
    </pre> <p>Mnemonic: works in double-quoted context.</p> </dd> 
<dt>$PROCESS_ID</dt> 
 
<dt>$PID</dt> 
 
<dt>$$</dt> 
<dd>The process number of the Perl running this script. Though you <i>can</i> set this variable, doing so is generally discouraged, although it can be invaluable for some testing purposes. It will be reset automatically across fork() calls. <p>Note for Linux and Debian GNU/kFreeBSD users: Before Perl v5.16.0 perl would emulate POSIX semantics on Linux systems using LinuxThreads, a partial implementation of POSIX Threads that has since been superseded by the Native POSIX Thread Library (NPTL).</p> <p>LinuxThreads is now obsolete on Linux, and caching getpid() like this made embedding perl unnecessarily complex (since you'd have to manually update the value of $$), so now $$ and getppid() will always return the same values as the underlying C library.</p> <p>Debian GNU/kFreeBSD systems also used LinuxThreads up until and including the 6.0 release, but after that moved to FreeBSD thread semantics, which are POSIX-like.</p> <p>To see if your system is affected by this discrepancy check if &quot;getconf GNU_LIBPTHREAD_VERSION | grep -q NPTL&quot; returns a false value. NTPL threads preserve the POSIX semantics.</p> <p>Mnemonic: same as shells.</p> </dd> 
<dt>$PROGRAM_NAME</dt> 
 
<dt>$0</dt> 
<dd>Contains the name of the program being executed. <p>On some (but not all) operating systems assigning to $0 modifies the argument area that the &quot;ps&quot; program sees. On some platforms you may have to use special &quot;ps&quot; options or a different &quot;ps&quot; to see the changes. Modifying the $0 is more useful as a way of indicating the current program state than it is for hiding the program you're running.</p> <p>Note that there are platform-specific limitations on the maximum length of $0. In the most extreme case it may be limited to the space occupied by the original $0.</p> <p>In some platforms there may be arbitrary amount of padding, for example space characters, after the modified name as shown by &quot;ps&quot;. In some platforms this padding may extend all the way to the original length of the argument area, no matter what you do (this is the case for example with Linux 2.2).</p> <p>Note for BSD users: setting $0 does not completely remove &quot;perl&quot; from the <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) output. For example, setting $0 to &quot;foobar&quot; may result in &quot;perl: foobar (perl)&quot; (whether both the &quot;perl: &quot; prefix and the &quot; (perl)&quot; suffix are shown depends on your exact BSD variant and version). This is an operating system feature, Perl cannot help it.</p> <p>In multithreaded scripts Perl coordinates the threads so that any thread may modify its copy of the $0 and the change becomes visible to <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) (assuming the operating system plays along). Note that the view of $0 the other threads have will not change since they have their own copies of it.</p> <p>If the program has been given to perl via the switches &quot;-e&quot; or &quot;-E&quot;, $0 will contain the string &quot;-e&quot;.</p> <p>On Linux as of perl v5.14.0 the legacy process name will be set with <a href="/docs/linux/man/2-prctl/">prctl</a>(2), in addition to altering the POSIX name via &quot;argv[0]&quot; as perl has done since version 4.000. Now system utilities that read the legacy process name such as ps, top and killall will recognize the name you set when assigning to $0. The string you supply will be cut off at 16 bytes, this is a limitation imposed by Linux.</p> <p>Wide characters are invalid in $0 values. For historical reasons, though, Perl accepts them and encodes them to UTF-8. When this happens a wide-character warning is triggered.</p> <p>Mnemonic: same as <b>sh</b> and <b>ksh</b>.</p> </dd> 
<dt>$REAL_GROUP_ID</dt> 
 
<dt>$GID</dt> 
 
<dt>$(</dt> 
<dd>The real gid of this process. If you are on a machine that supports membership in multiple groups simultaneously, gives a space separated list of groups you are in. The first number is the one returned by getgid(), and the subsequent ones by getgroups(), one of which may be the same as the first number. <p>However, a value assigned to $( must be a single number used to set the real gid. So the value given by $( should <i>not</i> be assigned back to $( without being forced numeric, such as by adding zero. Note that this is different to the effective gid ($)) which does take a list.</p> <p>You can change both the real gid and the effective gid at the same time by using POSIX::setgid(). Changes to $( require a check to $! to detect any possible errors after an attempted change.</p> <p>Mnemonic: parentheses are used to <i>group</i> things. The real gid is the group you <i>left</i>, if you're running setgid.</p> </dd> 
<dt>$EFFECTIVE_GROUP_ID</dt> 
 
<dt>$EGID</dt> 
 
<dt>$)</dt> 
<dd>The effective gid of this process. If you are on a machine that supports membership in multiple groups simultaneously, gives a space separated list of groups you are in. The first number is the one returned by getegid(), and the subsequent ones by getgroups(), one of which may be the same as the first number. <p>Similarly, a value assigned to $) must also be a space-separated list of numbers. The first number sets the effective gid, and the rest (if any) are passed to setgroups(). To get the effect of an empty list for setgroups(), just repeat the new effective gid; that is, to force an effective gid of 5 and an effectively empty setgroups() list, say &quot; $) = &quot;5 5&quot; &quot;.</p> <p>You can change both the effective gid and the real gid at the same time by using POSIX::setgid() (use only a single numeric argument). Changes to $) require a check to $! to detect any possible errors after an attempted change.</p> <p>$&lt;, $&gt;, $( and $) can be set only on machines that support the corresponding <i>set[re][ug]</i><b><i>id()</i></b> routine. $( and $) can be swapped only on machines supporting setregid().</p> <p>Mnemonic: parentheses are used to <i>group</i> things. The effective gid is the group that's <i>right</i> for you, if you're running setgid.</p> </dd> 
<dt>$REAL_USER_ID</dt> 
 
<dt>$UID</dt> 
 
<dt>$&lt;</dt> 
<dd>The real uid of this process. You can change both the real uid and the effective uid at the same time by using POSIX::setuid(). Since changes to $&lt; require a system call, check $! after a change attempt to detect any possible errors. <p>Mnemonic: it's the uid you came <i>from</i>, if you're running setuid.</p> </dd> 
<dt>$EFFECTIVE_USER_ID</dt> 
 
<dt>$EUID</dt> 
 
<dt>$&gt;</dt> 
<dd>The effective uid of this process. For example:  <pre>    $&lt; = $&gt;;            # set real to effective uid
    ($&lt;,$&gt;) = ($&gt;,$&lt;);  # swap real and effective uids
    </pre> <p>You can change both the effective uid and the real uid at the same time by using POSIX::setuid(). Changes to $&gt; require a check to $! to detect any possible errors after an attempted change.</p> <p>$&lt; and $&gt; can be swapped only on machines supporting setreuid().</p> <p>Mnemonic: it's the uid you went <i>to</i>, if you're running setuid.</p> </dd> 
<dt>$SUBSCRIPT_SEPARATOR</dt> 
 
<dt>$SUBSEP</dt> 
 
<dt>$;</dt> 
<dd>The subscript separator for multidimensional array emulation. If you refer to a hash element as  <pre>    $foo{$x,$y,$z}
    </pre> <p>it really means</p>  <pre>    $foo{join($;, $x, $y, $z)}
    </pre> <p>But don't put</p>  <pre>    @foo{$x,$y,$z}     # a slice--note the @
    </pre> <p>which means</p>  <pre>    ($foo{$x},$foo{$y},$foo{$z})
    </pre> <p>Default is &quot;\034&quot;, the same as SUBSEP in <b>awk</b>. If your keys contain binary data there might not be any safe value for $;.</p> <p>Consider using &quot;real&quot; multidimensional arrays as described in perllol.</p> <p>Mnemonic: comma (the syntactic subscript separator) is a semi-semicolon.</p> </dd> 
<dt>$a</dt> 
 
<dt>$b</dt> 
<dd>Special package variables when using sort(), see &quot;sort&quot; in perlfunc. Because of this specialness $a and $b don't need to be declared (using &quot;use vars&quot;, or our()) even when using the &quot;strict 'vars'&quot; pragma. Don't lexicalize them with &quot;my $a&quot; or &quot;my $b&quot; if you want to be able to use them in the sort() comparison block or function.</dd> 
<dt>%ENV</dt> 
<dd>The hash %ENV contains your current environment. Setting a value in &quot;ENV&quot; changes the environment for any child processes you subsequently fork() off. <p>As of v5.18.0, both keys and values stored in %ENV are stringified.</p>  <pre>    my $foo = 1;
    $ENV{'bar'} = \$foo;
    if( ref $ENV{'bar'} ) {
        say &quot;Pre 5.18.0 Behaviour&quot;;
    } else {
        say &quot;Post 5.18.0 Behaviour&quot;;
    }
    </pre> <p>Previously, only child processes received stringified values:</p>  <pre>    my $foo = 1;
    $ENV{'bar'} = \$foo;
    # Always printed 'non ref'
    system($^X, '-e',
           q/print ( ref $ENV{'bar'}  ? 'ref' : 'non ref' ) /);
    </pre> <p>This happens because you can't really share arbitrary data structures with foreign processes.</p> </dd> 
<dt>$OLD_PERL_VERSION</dt> 
 
<dt>$]</dt> 
<dd>The revision, version, and subversion of the Perl interpreter, represented as a decimal of the form 5.XXXYYY, where XXX is the version / 1e3 and YYY is the subversion / 1e6. For example, Perl v5.10.1 would be &quot;5.010001&quot;. <p>This variable can be used to determine whether the Perl interpreter executing a script is in the right range of versions:</p>  <pre>    warn &quot;No PerlIO!\n&quot; if &quot;$]&quot; &lt; 5.008;
    </pre> <p>When comparing $], numeric comparison operators should be used, but the variable should be stringified first to avoid issues where its original numeric value is inaccurate.</p> <p>See also the documentation of &quot;use VERSION&quot; and &quot;require VERSION&quot; for a convenient way to fail if the running Perl interpreter is too old.</p> <p>See &quot;$^V&quot; for a representation of the Perl version as a version object, which allows more flexible string comparisons.</p> <p>The main advantage of $] over $^V is that it works the same on any version of Perl. The disadvantages are that it can't easily be compared to versions in other formats (e.g. literal v-strings, &quot;v1.2.3&quot; or version objects) and numeric comparisons are subject to the binary floating point representation; it's good for numeric literal version checks and bad for comparing to a variable that hasn't been sanity-checked.</p> <p>The $OLD_PERL_VERSION form was added in Perl v5.20.0 for historical reasons but its use is discouraged. (If your reason to use $] is to run code on old perls then referring to it as $OLD_PERL_VERSION would be self-defeating.)</p> <p>Mnemonic: Is this version of perl in the right bracket?</p> </dd> 
<dt>$SYSTEM_FD_MAX</dt> 
 
<dt>$^F</dt> 
<dd>The maximum system file descriptor, ordinarily 2. System file descriptors are passed to exec()ed processes, while higher file descriptors are not. Also, during an open(), system file descriptors are preserved even if the open() fails (ordinary file descriptors are closed before the open() is attempted). The close-on-exec status of a file descriptor will be decided according to the value of $^F when the corresponding file, pipe, or socket was opened, not the time of the exec().</dd> 
<dt>@F</dt> 
<dd>The array @F contains the fields of each line read in when autosplit mode is turned on. See perlrun for the <b>-a</b> switch. This array is package-specific, and must be declared or given a full package name if not in package main when running under &quot;strict 'vars'&quot;.</dd> 
<dt>@INC</dt> 
<dd>The array @INC contains the list of places that the &quot;do EXPR&quot;, &quot;require&quot;, or &quot;use&quot; constructs look for their library files. It initially consists of the arguments to any <b>-I</b> command-line switches, followed by the default Perl library, probably <i>/usr/local/lib/perl</i>. Prior to Perl 5.26, &quot;.&quot; -which represents the current directory, was included in @INC; it has been removed. This change in behavior is documented in &quot;PERL_USE_UNSAFE_INC&quot; and it is not recommended that &quot;.&quot; be re-added to @INC. If you need to modify @INC at runtime, you should use the &quot;use lib&quot; pragma to get the machine-dependent library properly loaded as well:  <pre>    use lib '/mypath/libdir/';
    use SomeMod;
    </pre> <p>You can also insert hooks into the file inclusion system by putting Perl code directly into @INC. Those hooks may be subroutine references, array references or blessed objects. See &quot;require&quot; in perlfunc for details.</p> </dd> 
<dt>%INC</dt> 
<dd>The hash %INC contains entries for each filename included via the &quot;do&quot;, &quot;require&quot;, or &quot;use&quot; operators. The key is the filename you specified (with module names converted to pathnames), and the value is the location of the file found. The &quot;require&quot; operator uses this hash to determine whether a particular file has already been included. <p>If the file was loaded via a hook (e.g. a subroutine reference, see &quot;require&quot; in perlfunc for a description of these hooks), this hook is by default inserted into %INC in place of a filename. Note, however, that the hook may have set the %INC entry by itself to provide some more specific info.</p> </dd> 
<dt>$INC</dt> 
<dd>As of 5.37.7 when an @INC hook is executed the index of the @INC array that holds the hook will be localized into the $INC variable. When the hook returns the integer successor of its value will be used to determine the next index in @INC that will be checked, thus if it is set to -1 (or &quot;undef&quot;) the traversal over the @INC array will be restarted from its beginning. <p>Normally traversal through the @INC array is from beginning to end (&quot;0 .. $#INC&quot;), and if the @INC array is modified by the hook the iterator may be left in a state where newly added entries are skipped. Changing this value allows an @INC hook to rewrite the @INC array and tell Perl where to continue afterwards. See &quot;require&quot; in perlfunc for details on @INC hooks.</p> </dd> 
<dt>$INPLACE_EDIT</dt> 
 
<dt>$^I</dt> 
<dd>The current value of the inplace-edit extension. Use &quot;undef&quot; to disable inplace editing. <p>Mnemonic: value of <b>-i</b> switch.</p> </dd> 
<dt>@ISA</dt> 
<dd>Each package contains a special array called @ISA which contains a list of that class's parent classes, if any. This array is simply a list of scalars, each of which is a string that corresponds to a package name. The array is examined when Perl does method resolution, which is covered in perlobj. <p>To load packages while adding them to @ISA, see the parent pragma. The discouraged base pragma does this as well, but should not be used except when compatibility with the discouraged fields pragma is required.</p> </dd> 
<dt>$^M</dt> 
<dd>By default, running out of memory is an untrappable, fatal error. However, if suitably built, Perl can use the contents of $^M as an emergency memory pool after die()ing. Suppose that your Perl were compiled with &quot;-DPERL_EMERGENCY_SBRK&quot; and used Perl's malloc. Then  <pre>    $^M = 'a' x (1 &lt;&lt; 16);
    </pre> <p>would allocate a 64K buffer for use in an emergency. See the <i>INSTALL</i> file in the Perl distribution for information on how to add custom C compilation flags when compiling perl. To discourage casual use of this advanced feature, there is no English long name for this variable.</p> <p>This variable was added in Perl 5.004.</p> </dd> 
<dt>${^MAX_NESTED_EVAL_BEGIN_BLOCKS}</dt> 
<dd>This variable determines the maximum number &quot;eval EXPR&quot;/&quot;BEGIN&quot; or &quot;require&quot;/&quot;BEGIN&quot; block nesting that is allowed. This means it also controls the maximum nesting of &quot;use&quot; statements as well. <p>The default of 1000 should be sufficiently large for normal working purposes, and if you must raise it then you should be conservative with your choice or you may encounter segfaults from exhaustion of the C stack. It seems unlikely that real code has a use depth above 1000, but we have left this configurable just in case.</p> <p>When set to 0 then &quot;BEGIN&quot; blocks inside of &quot;eval EXPR&quot; or &quot;require EXPR&quot; are forbidden entirely and will trigger an exception which will terminate the compilation and in the case of &quot;require&quot; will throw an exception, or in the case of &quot;eval&quot; return the error in $@ as usual.</p> <p>Consider the code</p>  <pre> perl -le'sub f { eval &quot;BEGIN { f() }&quot;; } f()'
    </pre> <p>each invocation of f() will consume considerable C stack, and this variable is used to cause code like this to die instead of exhausting the C stack and triggering a segfault. Needless to say code like this is unusual, it is unlikely you will actually need to raise the setting. However it may be useful to set it to 0 for a limited time period to prevent BEGIN{} blocks from being executed during an &quot;eval EXPR&quot;.</p> <p>Note that setting this to 1 would NOT affect code like this:</p>  <pre>    BEGIN { $n += 1; BEGIN { $n += 2; BEGIN { $n += 4 } } }
    </pre> <p>The reason is that BEGIN blocks are executed immediately after they are completed, thus the innermost will execute before the ones which contain it have even finished compiling, and the depth will not go above 1. In fact the above code is equivalent to</p>  <pre>    BEGIN { $n+=4 }
    BEGIN { $n+=2 }
    BEGIN { $n+=1 }
    </pre> <p>which makes it obvious why a ${^MAX_EVAL_BEGIN_DEPTH} of 1 would not block this code.</p> <p>Only &quot;BEGIN&quot;'s executed inside of an &quot;eval&quot; or &quot;require&quot; (possibly via &quot;use&quot;) are affected.</p> </dd> 
<dt>$OSNAME</dt> 
 
<dt>$^O</dt> 
<dd>The name of the operating system under which this copy of Perl was built, as determined during the configuration process. For examples see &quot;PLATFORMS&quot; in perlport. <p>The value is identical to $Config{'osname'}. See also Config and the <b>-V</b> command-line switch documented in perlrun.</p> <p>In Windows platforms, $^O is not very helpful: since it is always &quot;MSWin32&quot;, it doesn't tell the difference between 95/98/ME/NT/2000/XP/CE/.NET. Use Win32::GetOSName() or <b>Win32::GetOSVersion()</b> (see Win32 and perlport) to distinguish between the variants.</p> <p>This variable was added in Perl 5.003.</p> </dd> 
<dt>%SIG</dt> 
<dd>The hash %SIG contains signal handlers for signals. For example:  <pre>    sub handler {   # 1st argument is signal name
        my($sig) = @_;
        print &quot;Caught a SIG$sig--shutting down\n&quot;;
        close(LOG);
        exit(0);
    }
    $SIG{'INT'}  = \&amp;handler;
    $SIG{'QUIT'} = \&amp;handler;
    ...
    $SIG{'INT'}  = 'DEFAULT';   # restore default action
    $SIG{'QUIT'} = 'IGNORE';    # ignore SIGQUIT
    </pre> <p>Using a value of 'IGNORE' usually has the effect of ignoring the signal, except for the &quot;CHLD&quot; signal. See perlipc for more about this special case. Using an empty string or &quot;undef&quot; as the value has the same effect as 'DEFAULT'.</p> <p>Here are some other examples:</p>  <pre>    $SIG{&quot;PIPE&quot;} = &quot;Plumber&quot;;   # assumes main::Plumber (not
                                # recommended)
    $SIG{&quot;PIPE&quot;} = \&amp;Plumber;   # just fine; assume current
                                # Plumber
    $SIG{&quot;PIPE&quot;} = *Plumber;    # somewhat esoteric
    $SIG{&quot;PIPE&quot;} = Plumber();   # oops, what did Plumber()
                                # return??
    </pre> <p>Be sure not to use a bareword as the name of a signal handler, lest you inadvertently call it.</p> <p>Using a string that doesn't correspond to any existing function or a glob that doesn't contain a code slot is equivalent to 'IGNORE', but a warning is emitted when the handler is being called (the warning is not emitted for the internal hooks described below).</p> <p>If your system has the sigaction() function then signal handlers are installed using it. This means you get reliable signal handling.</p> <p>The default delivery policy of signals changed in Perl v5.8.0 from immediate (also known as &quot;unsafe&quot;) to deferred, also known as &quot;safe signals&quot;. See perlipc for more information.</p> <p>Certain internal hooks can be also set using the %SIG hash. The routine indicated by $SIG{__WARN__} is called when a warning message is about to be printed. The warning message is passed as the first argument. The presence of a &quot;__WARN__&quot; hook causes the ordinary printing of warnings to &quot;STDERR&quot; to be suppressed. You can use this to save warnings in a variable, or turn warnings into fatal errors, like this:</p>  <pre>    local $SIG{__WARN__} = sub { die $_[0] };
    eval $proggie;
    </pre> <p>As the 'IGNORE' hook is not supported by &quot;__WARN__&quot;, its effect is the same as using 'DEFAULT'. You can disable warnings using the empty subroutine:</p>  <pre>    local $SIG{__WARN__} = sub {};
    </pre> <p>The routine indicated by $SIG{__DIE__} is called when a fatal exception is about to be thrown. The error message is passed as the first argument. When a &quot;__DIE__&quot; hook routine returns, the exception processing continues as it would have in the absence of the hook, unless the hook routine itself throws an exception. The &quot;__DIE__&quot; handler is explicitly disabled during the call, so that you can die from a &quot;__DIE__&quot; handler. Similarly for &quot;__WARN__&quot;.</p> <p>The $SIG{__DIE__} hook is called even inside an eval(). It was never intended to happen this way, but an implementation glitch made this possible. This used to be deprecated, as it allowed strange action at a distance like rewriting a pending exception in $@. Plans to rectify this have been scrapped, as users found that rewriting a pending exception is actually a useful feature, and not a bug.</p> <p>The $SIG{__DIE__} hook doesn't support 'IGNORE'; it has the same effect as 'DEFAULT'.</p> <p>&quot;__DIE__&quot;/&quot;__WARN__&quot; handlers are very special in one respect: they may be called to report (probable) errors found by the parser. In such a case the parser may be in inconsistent state, so any attempt to evaluate Perl code from such a handler will probably result in a segfault. This means that warnings or errors that result from parsing Perl should be used with extreme caution, like this:</p>  <pre>    require Carp if defined $^S;
    Carp::confess(&quot;Something wrong&quot;) if defined &amp;Carp::confess;
    die &quot;Something wrong, but could not load Carp to give &quot;
      . &quot;backtrace...\n\t&quot;
      . &quot;To see backtrace try starting Perl with -MCarp switch&quot;;
    </pre> <p>Here the first line will load &quot;Carp&quot; <i>unless</i> it is the parser who called the handler. The second line will print backtrace and die if &quot;Carp&quot; was available. The third line will be executed only if &quot;Carp&quot; was not available.</p> <p>Having to even think about the $^S variable in your exception handlers is simply wrong. $SIG{__DIE__} as currently implemented invites grievous and difficult to track down errors. Avoid it and use an &quot;END{}&quot; or CORE::GLOBAL::die override instead.</p> <p>See &quot;die&quot; in perlfunc, &quot;warn&quot; in perlfunc, &quot;eval&quot; in perlfunc, and warnings for additional information.</p> </dd> 
<dt>%{^HOOK}</dt> 
<dd>This hash contains coderefs which are called when various perl keywords which are hard or impossible to wrap are called. The keys of this hash are named after the keyword that is being hooked, followed by two underbars and then a phase term; either &quot;before&quot; or &quot;after&quot;. <p>Perl will throw an error if you attempt to modify a key which is not documented to exist, or if you attempt to store anything other than a code reference or undef in the hash. If you wish to use an object to implement a hook you can use currying to embed the object into an anonymous code reference.</p> <p>Currently there is only one keyword which can be hooked, &quot;require&quot;, but it is expected that in future releases there will be additional keywords with hook support.</p> </dd>
</dl> <dl> 
<dt>require__before</dt> 
<dd>The routine indicated by &quot;${^HOOK}{require__before}&quot; is called by &quot;require&quot; <b>before</b> it checks %INC, looks up @INC, calls INC hooks, or compiles any code. It is called with a single argument, the filename for the item being required (package names are converted to paths). It may alter this filename to change what file is loaded. If the hook dies during execution then it will block the require from executing. <p>In order to make it easy to perform an action with shared state both before and after the require keyword was executed the &quot;require__before&quot; hook may return a &quot;post-action&quot; coderef which will in turn be executed when the &quot;require&quot; completes. This coderef will be executed regardless as to whether the require completed successfully or threw an exception. It will be called with the filename that was required. You can check %INC to determine if the require was successful. Any other return from the &quot;require__before&quot; hook will be silently ignored.</p> <p>&quot;require__before&quot; hooks are called in FIFO order, and if the hook returns a code reference those code references will be called in FILO order. In other words if A requires B requires C, then &quot;require__before&quot; will be called first for A, then B and then C, and the post-action code reference will be executed first for C, then B and then finally A.</p> <p>Well behaved code should ensure that when setting up a &quot;require__before&quot; hook that any prior installed hook will be called, and that their return value, if a code reference, will be called as well. See &quot;require&quot; in perlfunc for an example implementation.</p> </dd> 
<dt>require__after</dt> 
<dd>The routine indicated by &quot;${^HOOK}{require__after}&quot; is called by &quot;require&quot; <b>after</b> the require completes. It is called with a single argument, the filename for the item being required (package names are converted to paths). It is executed when the &quot;require&quot; completes, either via exception or via completion of the require statement, and you can check %INC to determine if the require was successful. <p>The &quot;require__after&quot; hook is called for each required file in FILO order. In other words if A requires B requires C, then &quot;require__after&quot; will be called first for C, then B and then A.</p> </dd>
</dl> 
<dl> 
<dt>$BASETIME</dt> 
 
<dt>$^T</dt> 
<dd>The time at which the program began running, in seconds since the epoch (beginning of 1970). The values returned by the <b>-M</b>, <b>-A</b>, and <b>-C</b> filetests are based on this value.</dd> 
<dt>$PERL_VERSION</dt> 
 
<dt>$^V</dt> 
<dd>The revision, version, and subversion of the Perl interpreter, represented as a version object. <p>This variable first appeared in perl v5.6.0; earlier versions of perl will see an undefined value. Before perl v5.10.0 $^V was represented as a v-string rather than a version object.</p> <p>$^V can be used to determine whether the Perl interpreter executing a script is in the right range of versions. For example:</p>  <pre>    warn &quot;Hashes not randomized!\n&quot; if !$^V or $^V lt v5.8.1
    </pre> <p>While version objects overload stringification, to portably convert $^V into its string representation, use sprintf()'s &quot;%vd&quot; conversion, which works for both v-strings or version objects:</p>  <pre>    printf &quot;version is v%vd\n&quot;, $^V;  # Perl's version
    </pre> <p>See the documentation of &quot;use VERSION&quot; and &quot;require VERSION&quot; for a convenient way to fail if the running Perl interpreter is too old.</p> <p>See also &quot;$]&quot; for a decimal representation of the Perl version.</p> <p>The main advantage of $^V over $] is that, for Perl v5.10.0 or later, it overloads operators, allowing easy comparison against other version representations (e.g. decimal, literal v-string, &quot;v1.2.3&quot;, or objects). The disadvantage is that prior to v5.10.0, it was only a literal v-string, which can't be easily printed or compared, whereas the behavior of $] is unchanged on all versions of Perl.</p> <p>Mnemonic: use ^V for a version object.</p> </dd> 
<dt>$EXECUTABLE_NAME</dt> 
 
<dt>$^X</dt> 
<dd>The name used to execute the current copy of Perl, from C's &quot;argv[0]&quot; or (where supported) <i>/proc/self/exe</i>. <p>Depending on the host operating system, the value of $^X may be a relative or absolute pathname of the perl program file, or may be the string used to invoke perl but not the pathname of the perl program file. Also, most operating systems permit invoking programs that are not in the PATH environment variable, so there is no guarantee that the value of $^X is in PATH. For VMS, the value may or may not include a version number.</p> <p>You usually can use the value of $^X to re-invoke an independent copy of the same perl that is currently running, e.g.,</p>  <pre>    @first_run = `$^X -le &quot;print int rand 100 for 1..100&quot;`;
    </pre> <p>But recall that not all operating systems support forking or capturing of the output of commands, so this complex statement may not be portable.</p> <p>It is not safe to use the value of $^X as a path name of a file, as some operating systems that have a mandatory suffix on executable files do not require use of the suffix when invoking a command. To convert the value of $^X to a path name, use the following statements:</p>  <pre>    # Build up a set of file names (not command names).
    use Config;
    my $this_perl = $^X;
    if ($^O ne 'VMS') {
        $this_perl .= $Config{_exe}
        unless $this_perl =~ m/$Config{_exe}$/i;
    }
    </pre> <p>Because many operating systems permit anyone with read access to the Perl program file to make a copy of it, patch the copy, and then execute the copy, the security-conscious Perl programmer should take care to invoke the installed copy of perl, not the copy referenced by $^X. The following statements accomplish this goal, and produce a pathname that can be invoked as a command or referenced as a file.</p>  <pre>    use Config;
    my $secure_perl_path = $Config{perlpath};
    if ($^O ne 'VMS') {
        $secure_perl_path .= $Config{_exe}
        unless $secure_perl_path =~ m/$Config{_exe}$/i;
    }
    </pre> </dd>
</dl> <h3>Variables related to regular expressions</h3>
<p>Most of the special variables related to regular expressions are side effects. Perl sets these variables when it has completed a match successfully, so you should check the match result before using them. For instance:</p>

<pre>    if( /P(A)TT(ER)N/ ) {
        print &quot;I found $1 and $2\n&quot;;
    }
</pre>
<p>These variables are read-only and behave similarly to a dynamically scoped variable, with only a few exceptions which are explicitly documented as behaving otherwise. See the following section for more details.</p>
<p><i>Scoping Rules of Regex Variables</i></p>
<p>Regular expression variables allow the programmer to access the state of the most recent <i>successful</i> regex match in the current dynamic scope.</p>
<p>The variables themselves are global and unscoped, but the data they access is scoped similarly to dynamically scoped variables, in that every successful match behaves as though it localizes a global state object to the current block or file scope. (See &quot;Compound Statements&quot; in perlsyn for more details on dynamic scoping and the &quot;local&quot; keyword.)</p>
<p>A <i>successful match</i> includes any successful match performed by the search and replace operator &quot;s///&quot; as well as those performed by the &quot;m//&quot; operator.</p>
<p>Consider the following code:</p>

<pre>    my @state;
    sub matchit {
        push @state, $1;            # pushes &quot;baz&quot;
        my $str = shift;
        $str =~ /(zat)/;            # matches &quot;zat&quot;
        push @state, $1;            # pushes &quot;zat&quot;
    }
    {
        $str = &quot;foo bar baz blorp zat&quot;;
        $str =~ /(foo)/;            # matches &quot;foo&quot;
        push @state, $1;            # pushes &quot;foo&quot;
        {
            $str =~ /(pizza)/;      # does NOT match
            push @state, $1;        # pushes &quot;foo&quot;
            $str =~ /(bar)/;        # matches &quot;bar&quot;
            push @state, $1;        # pushes &quot;bar&quot;
            $str =~ /(baz)/;        # matches &quot;baz&quot;
            matchit($str);          # see above
            push @state, $1;        # pushes &quot;baz&quot;
        }
        $str =~ s/noodles/rice/;    # does NOT match
        push @state, $1;            # pushes &quot;foo&quot;
        $str =~ s/(blorp)/zwoop/;   # matches &quot;blorp&quot;
        push @state, $1;            # pushes &quot;blorp&quot;
    }
    # the following prints &quot;foo, foo, bar, baz, zat, baz, foo, blorp&quot;
    print join &quot;,&quot;, @state;
</pre>
<p>Notice that each successful match in the exact same scope overrides the match context of the previous successful match, but that unsuccessful matches do not. Also note that in an inner nested scope the previous state from an outer dynamic scope persists until it has been overridden by another successful match, but that when the inner nested scope exits whatever match context was in effect before the inner successful match is restored when the scope concludes.</p>
<p>It is a known issue that &quot;goto LABEL&quot; may interact poorly with the dynamically scoped match context. This may not be fixable, and is considered to be one of many good reasons to avoid &quot;goto LABEL&quot;.</p>
<p><i>Performance issues</i></p>
<p>Traditionally in Perl, any use of any of the three variables &quot;$`&quot;, $&amp; or &quot;$'&quot; (or their &quot;use English&quot; equivalents) anywhere in the code, caused all subsequent successful pattern matches to make a copy of the matched string, in case the code might subsequently access one of those variables. This imposed a considerable performance penalty across the whole program, so generally the use of these variables has been discouraged.</p>
<p>In Perl 5.6.0 the &quot;@-&quot; and &quot;@+&quot; dynamic arrays were introduced that supply the indices of successful matches. So you could for example do this:</p>

<pre>    $str =~ /pattern/;
    print $`, $&amp;, $'; # bad: performance hit
    print             # good: no performance hit
    substr($str, 0,     $-[0]),
    substr($str, $-[0], $+[0]-$-[0]),
    substr($str, $+[0]);
</pre>
<p>In Perl 5.10.0 the &quot;/p&quot; match operator flag and the &quot;${^PREMATCH}&quot;, &quot;${^MATCH}&quot;, and &quot;${^POSTMATCH}&quot; variables were introduced, that allowed you to suffer the penalties only on patterns marked with &quot;/p&quot;.</p>
<p>In Perl 5.18.0 onwards, perl started noting the presence of each of the three variables separately, and only copied that part of the string required; so in</p>

<pre>    $`; $&amp;; &quot;abcdefgh&quot; =~ /d/
</pre>
<p>perl would only copy the &quot;abcd&quot; part of the string. That could make a big difference in something like</p>

<pre>    $str = 'x' x 1_000_000;
    $&amp;; # whoops
    $str =~ /x/g # one char copied a million times, not a million chars
</pre>
<p>In Perl 5.20.0 a new copy-on-write system was enabled by default, which finally fixes most of the performance issues with these three variables, and makes them safe to use anywhere.</p>
<p>The &quot;Devel::NYTProf&quot; and &quot;Devel::FindAmpersand&quot; modules can help you find uses of these problematic match variables in your code.</p>
<dl> 
<dt>$&lt;<i>digits</i>&gt; ($1, $2, ...)</dt> 
<dd>Contains the subpattern from the corresponding set of capturing parentheses from the last successful pattern match in the current dynamic scope. (See &quot;Scoping Rules of Regex Variables&quot;.) <p>Note there is a distinction between a capture buffer which matches the empty string a capture buffer which is optional. Eg, &quot;(x?)&quot; and &quot;(x)?&quot; The latter may be undef, the former not.</p> <p>These variables are read-only.</p> <p>Mnemonic: like \digits.</p> </dd> 
<dt>@{^CAPTURE}</dt> 
<dd>An array which exposes the contents of the capture buffers, if any, of the last successful pattern match, not counting patterns matched in nested blocks that have been exited already. <p>Note that the 0 index of &quot;@{^CAPTURE}&quot; is equivalent to $1, the 1 index is equivalent to $2, etc.</p>  <pre>    if (&quot;foal&quot;=~/(.)(.)(.)(.)/) {
        print join &quot;-&quot;, @{^CAPTURE};
    }
    </pre> <p>should output &quot;f-o-a-l&quot;.</p> <p>See also &quot;$&lt;<i>digits</i>&gt; ($1, $2, ...)&quot;, &quot;%{^CAPTURE}&quot; and &quot;%{^CAPTURE_ALL}&quot;.</p> <p>Note that unlike most other regex magic variables there is no single letter equivalent to &quot;@{^CAPTURE}&quot;. Also be aware that when interpolating subscripts of this array you <b>must</b> use the demarcated variable form, for instance</p>  <pre>    print &quot;${^CAPTURE[0]}&quot;
    </pre> <p>see &quot;Demarcated variable names using braces&quot; in perldata for more information on this form and its uses.</p> <p>This variable was added in 5.25.7.</p> <p>If you need access to this functionality in older Perls you can use this function immediately after your regexp.</p>  <pre>    sub get_captures {
        no strict 'refs';
        my $last_idx = scalar(@-) - 1;
        my @arr      = 1 .. $last_idx;
        my @ret      = map { $$_; } @arr;
        return @ret;
    }
    </pre> </dd> 
<dt>$MATCH</dt> 
 
<dt>$&amp;</dt> 
<dd>The string matched by the last successful pattern match. (See &quot;Scoping Rules of Regex Variables&quot;.) <p>See &quot;Performance issues&quot; above for the serious performance implications of using this variable (even once) in your code.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> <p>Mnemonic: like &quot;&amp;&quot; in some editors.</p> </dd> 
<dt>${^MATCH}</dt> 
<dd>It is only guaranteed to return a defined value when the pattern was compiled or executed with the &quot;/p&quot; modifier. <p>This is similar to $&amp; ($MATCH) except that to use it you must use the &quot;/p&quot; modifier when executing the pattern, and it does not incur the performance penalty associated with that variable.</p> <p>See &quot;Performance issues&quot; above.</p> <p>This variable was added in Perl v5.10.0.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> </dd> 
<dt>$PREMATCH</dt> 
 
<dt>$`</dt> 
<dd>The string preceding whatever was matched by the last successful pattern match. (See &quot;Scoping Rules of Regex Variables&quot;). <p>See &quot;Performance issues&quot; above for the serious performance implications of using this variable (even once) in your code.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> <p>Mnemonic: &quot;`&quot; often precedes a quoted string.</p> </dd> 
<dt>${^PREMATCH}</dt> 
<dd>It is only guaranteed to return a defined value when the pattern was executed with the &quot;/p&quot; modifier. <p>This is similar to &quot;$`&quot; ($PREMATCH) except that to use it you must use the &quot;/p&quot; modifier when executing the pattern, and it does not incur the performance penalty associated with that variable.</p> <p>See &quot;Performance issues&quot; above.</p> <p>This variable was added in Perl v5.10.0.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> </dd> 
<dt>$POSTMATCH</dt> 
 
<dt>$'</dt> 
<dd>The string following whatever was matched by the last successful pattern match. (See &quot;Scoping Rules of Regex Variables&quot;). Example:  <pre>    local $_ = 'abcdefghi';
    /def/;
    print &quot;$`:$&amp;:$'\n&quot;;       # prints abc:def:ghi
    </pre> <p>See &quot;Performance issues&quot; above for the serious performance implications of using this variable (even once) in your code.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> <p>Mnemonic: &quot;'&quot; often follows a quoted string.</p> </dd> 
<dt>${^POSTMATCH}</dt> 
<dd>It is only guaranteed to return a defined value when the pattern was compiled or executed with the &quot;/p&quot; modifier. <p>This is similar to &quot;$'&quot; ($POSTMATCH) except that to use it you must use the &quot;/p&quot; modifier when executing the pattern, and it does not incur the performance penalty associated with that variable.</p> <p>See &quot;Performance issues&quot; above.</p> <p>This variable was added in Perl v5.10.0.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> </dd> 
<dt>$LAST_PAREN_MATCH</dt> 
 
<dt>$+</dt> 
<dd>The text matched by the highest used capture group of the last successful search pattern. (See &quot;Scoping Rules of Regex Variables&quot;). It is logically equivalent to the highest numbered capture variable ($1, $2, ...) which has a defined value. <p>This is useful if you don't know which one of a set of alternative patterns matched. For example:</p>  <pre>    /Version: (.*)|Revision: (.*)/ &amp;&amp; ($rev = $+);
    </pre> <p>This variable is read-only, and its value is dynamically scoped.</p> <p>Mnemonic: be positive and forward looking.</p> </dd> 
<dt>$LAST_SUBMATCH_RESULT</dt> 
 
<dt>$^N</dt> 
<dd>The text matched by the used group most-recently closed (i.e. the group with the rightmost closing parenthesis) of the last successful match. (See &quot;Scoping Rules of Regex Variables&quot;). <p>This is subtly different from $+. For example in</p>  <pre>    &quot;ab&quot; =~ /^((.)(.))$/
    </pre> <p>we have</p>  <pre>    $1,$^N   have the value &quot;ab&quot;
    $2       has  the value &quot;a&quot;
    $3,$+    have the value &quot;b&quot;
    </pre> <p>This is primarily used inside &quot;(?{...})&quot; blocks for examining text recently matched. For example, to effectively capture text to a variable (in addition to $1, $2, etc.), replace &quot;(...)&quot; with</p>  <pre>    (?:(...)(?{ $var = $^N }))
    </pre> <p>By setting and then using $var in this way relieves you from having to worry about exactly which numbered set of parentheses they are.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> <p>This variable was added in Perl v5.8.0.</p> <p>Mnemonic: the (possibly) Nested parenthesis that most recently closed.</p> </dd> 
<dt>@LAST_MATCH_END</dt> 
 
<dt>@+</dt> 
<dd>This array holds the offsets of the ends of the last successful match and any matching capture buffers that the pattern contains. (See &quot;Scoping Rules of Regex Variables&quot;) <p>The number of elements it contains will be one more than the number of capture buffers in the pattern, regardless of which capture buffers actually matched. You can use this to determine how many capture buffers there are in the pattern. (As opposed to &quot;@-&quot; which may have fewer elements.)</p> <p>$+[0] is the offset into the string of the end of the entire match. This is the same value as what the &quot;pos&quot; function returns when called on the variable that was matched against. The <i>n</i>th element of this array holds the offset of the <i>n</i>th submatch, so $+[1] is the offset past where $1 ends, $+[2] the offset past where $2 ends, and so on. You can use $#+ to determine how many subgroups were in the last successful match. See the examples given for the &quot;@-&quot; variable.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> <p>This variable was added in Perl v5.6.0.</p> </dd> 
<dt>%{^CAPTURE}</dt> 
 
<dt>%LAST_PAREN_MATCH</dt> 
 
<dt>%+</dt> 
<dd>Similar to &quot;@+&quot;, the &quot;%+&quot; hash allows access to the named capture buffers, should they exist, in the last successful match in the currently active dynamic scope. (See &quot;Scoping Rules of Regex Variables&quot;). <p>For example, $+{foo} is equivalent to $1 after the following match:</p>  <pre>    'foo' =~ /(?&lt;foo&gt;foo)/;
    </pre> <p>The keys of the &quot;%+&quot; hash list only the names of buffers that have captured (and that are thus associated to defined values).</p> <p>If multiple distinct capture groups have the same name, then $+{NAME} will refer to the leftmost defined group in the match.</p> <p>The underlying behaviour of &quot;%+&quot; is provided by the Tie::Hash::NamedCapture module.</p> <p><b>Note:</b> &quot;%-&quot; and &quot;%+&quot; are tied views into a common internal hash associated with the last successful regular expression. Therefore mixing iterative access to them via &quot;each&quot; may have unpredictable results. Likewise, if the last successful match changes, then the results may be surprising.</p> <p>This variable was added in Perl v5.10.0. The &quot;%{^CAPTURE}&quot; alias was added in 5.25.7.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> </dd> 
<dt>@LAST_MATCH_START</dt> 
 
<dt>@-</dt> 
<dd>This array holds the offsets of the beginnings of the last successful match and any capture buffers it contains. (See &quot;Scoping Rules of Regex Variables&quot;). <p>The number of elements it contains will be one more than the number of the highest capture buffers (also called a subgroup) that actually matched something. (As opposed to &quot;@+&quot; which may have more elements.)</p> <p>&quot;$-[0]&quot; is the offset of the start of the last successful match. &quot;$-[<i>n</i>]&quot; is the offset of the start of the substring matched by <i>n</i>-th subpattern, or undef if the subpattern did not match.</p> <p>Thus, after a match against $_, $&amp; coincides with &quot;substr $_, $-[0], $+[0] - $-[0]&quot;. Similarly, &quot;$<i>n</i>&quot; coincides with &quot;substr $_, $-[n], $+[n] - $-[n]&quot; if &quot;$-[n]&quot; is defined, and $+ coincides with &quot;substr $_, $-[$#-], $+[$#-] - $-[$#-]&quot;. One can use &quot;$#-&quot; to find the last matched subgroup in the last successful match. Contrast with $#+, the number of subgroups in the regular expression.</p> <p>&quot;$-[0]&quot; is the offset into the string of the beginning of the entire match. The <i>n</i>th element of this array holds the offset of the <i>n</i>th submatch, so &quot;$-[1]&quot; is the offset where $1 begins, &quot;$-[2]&quot; the offset where $2 begins, and so on.</p> <p>After a match against some variable $var:</p> </dd>
</dl> <dl> 
<dt>&quot;$`&quot; is the same as &quot;substr($var, 0, $-[0])&quot;</dt> 
 
<dt>$&amp; is the same as &quot;substr($var, $-[0], $+[0] - $-[0])&quot;</dt> 
 
<dt>&quot;$'&quot; is the same as &quot;substr($var, $+[0])&quot;</dt> 
 
<dt>$1 is the same as &quot;substr($var, $-[1], $+[1] - $-[1])&quot;</dt> 
 
<dt>$2 is the same as &quot;substr($var, $-[2], $+[2] - $-[2])&quot;</dt> 
 
<dt>$3 is the same as &quot;substr($var, $-[3], $+[3] - $-[3])&quot;</dt> 

</dl> <p>This variable is read-only, and its value is dynamically scoped.</p>
<p>This variable was added in Perl v5.6.0.</p> <dl> 
<dt>%{^CAPTURE_ALL}</dt> 
 
<dt>%-</dt> 
<dd>Similar to &quot;%+&quot;, this variable allows access to the named capture groups in the last successful match in the currently active dynamic scope. (See &quot;Scoping Rules of Regex Variables&quot;). To each capture group name found in the regular expression, it associates a reference to an array containing the list of values captured by all buffers with that name (should there be several of them), in the order where they appear. <p>Here's an example:</p>  <pre>    if ('1234' =~ /(?&lt;A&gt;1)(?&lt;B&gt;2)(?&lt;A&gt;3)(?&lt;B&gt;4)/) {
        foreach my $bufname (sort keys %-) {
            my $ary = $-{$bufname};
            foreach my $idx (0..$#$ary) {
                print &quot;\$-{$bufname}[$idx] : &quot;,
                      (defined($ary-&gt;[$idx])
                          ? &quot;'$ary-&gt;[$idx]'&quot;
                          : &quot;undef&quot;),
                      &quot;\n&quot;;
            }
        }
    }
    </pre> <p>would print out:</p>  <pre>    $-{A}[0] : '1'
    $-{A}[1] : '3'
    $-{B}[0] : '2'
    $-{B}[1] : '4'
    </pre> <p>The keys of the &quot;%-&quot; hash correspond to all buffer names found in the regular expression.</p> <p>The behaviour of &quot;%-&quot; is implemented via the Tie::Hash::NamedCapture module.</p> <p><b>Note:</b> &quot;%-&quot; and &quot;%+&quot; are tied views into a common internal hash associated with the last successful regular expression. Therefore mixing iterative access to them via &quot;each&quot; may have unpredictable results. Likewise, if the last successful match changes, then the results may be surprising. See &quot;Scoping Rules of Regex Variables&quot;.</p> <p>This variable was added in Perl v5.10.0. The &quot;%{^CAPTURE_ALL}&quot; alias was added in 5.25.7.</p> <p>This variable is read-only, and its value is dynamically scoped.</p> </dd> 
<dt>${^LAST_SUCCESSFUL_PATTERN}</dt> 
<dd>The last successful pattern that matched in the current scope. The empty pattern defaults to matching to this. For instance:  <pre>    if (m/foo/ || m/bar/) {
        s//BLAH/;
    }
    </pre> <p>and</p>  <pre>    if (m/foo/ || m/bar/) {
        s/${^LAST_SUCCESSFUL_PATTERN}/BLAH/;
    }
    </pre> <p>are equivalent.</p> <p>You can use this to debug which pattern matched last, or to match with it again.</p> <p>Added in Perl 5.37.10.</p> </dd> 
<dt>$LAST_REGEXP_CODE_RESULT</dt> 
 
<dt>$^R</dt> 
<dd>The result of evaluation of the last successful &quot;(?{ code })&quot; regular expression assertion (see perlre). <p>This variable may be written to, and its value is scoped normally, unlike most other regex variables.</p> <p>This variable was added in Perl 5.005.</p> </dd> 
<dt>${^RE_COMPILE_RECURSION_LIMIT}</dt> 
<dd>The current value giving the maximum number of open but unclosed parenthetical groups there may be at any point during a regular expression compilation. The default is currently 1000 nested groups. You may adjust it depending on your needs and the amount of memory available. <p>This variable was added in Perl v5.30.0.</p> </dd> 
<dt>${^RE_DEBUG_FLAGS}</dt> 
<dd>The current value of the regex debugging flags. Set to 0 for no debug output even when the &quot;re 'debug'&quot; module is loaded. See re for details. <p>This variable was added in Perl v5.10.0.</p> </dd> 
<dt>${^RE_TRIE_MAXBUF}</dt> 
<dd>Controls how certain regex optimisations are applied and how much memory they utilize. This value by default is 65536 which corresponds to a 512kB temporary cache. Set this to a higher value to trade memory for speed when matching large alternations. Set it to a lower value if you want the optimisations to be as conservative of memory as possible but still occur, and set it to a negative value to prevent the optimisation and conserve the most memory. Under normal situations this variable should be of no interest to you. <p>This variable was added in Perl v5.10.0.</p> </dd>
</dl> <h3>Variables related to filehandles</h3>
<p>Variables that depend on the currently selected filehandle may be set by calling an appropriate object method on the &quot;IO::Handle&quot; object, although this is slightly less efficient than using the regular built-in variables. (Summary lines below for this contain the word HANDLE.)</p>
<p>In Perl versions before v5.14.0, you had to say</p>

<pre>    use IO::Handle;
</pre>
<p>before using</p>

<pre>    HANDLE-&gt;method(EXPR)
</pre>
<p>Since Perl v5.14.0, you can use all filehandles as objects without manually loading any modules first.</p>
<p>Each method returns the old value of the &quot;IO::Handle&quot; attribute. The methods each take an optional EXPR, which, if supplied, specifies the new value for the &quot;IO::Handle&quot; attribute in question. If not supplied, most methods do nothing to the current value--except for autoflush(), which will assume a 1 for you, just to be different.</p>
<p>A few of these variables are considered &quot;read-only&quot;. This means that if you try to assign to this variable, either directly or indirectly through a reference, you'll raise a run-time exception.</p>
<p>You should be very careful when modifying the default values of most special variables described in this document. In most cases you want to localize these variables before changing them, since if you don't, the change may affect other modules which rely on the default values of the special variables that you have changed. This is one of the correct ways to read the whole file at once:</p>

<pre>    open my $fh, &quot;&lt;&quot;, &quot;foo&quot; or die $!;
    local $/; # enable localized slurp mode
    my $content = &lt;$fh&gt;;
    close $fh;
</pre>
<p>But the following code is quite bad:</p>

<pre>    open my $fh, &quot;&lt;&quot;, &quot;foo&quot; or die $!;
    undef $/; # enable slurp mode
    my $content = &lt;$fh&gt;;
    close $fh;
</pre>
<p>since some other module may want to read data from some file in the default &quot;line mode&quot;, so if the code we have just presented has been executed, the global value of $/ is now changed for any other code running inside the same Perl interpreter.</p>
<p>Usually when a variable is localized, you want to make sure that this change affects the shortest scope possible. So unless you are already inside some short &quot;{}&quot; block, you should create one yourself. For example:</p>

<pre>    my $content = '';
    open my $fh, &quot;&lt;&quot;, &quot;foo&quot; or die $!;
    {
        local $/;
        $content = &lt;$fh&gt;;
    }
    close $fh;
</pre>
<p>Here is an example of how your own code can go broken:</p>

<pre>    for ( 1..3 ){
        $\ = &quot;\r\n&quot;;
        nasty_break();
        print &quot;$_&quot;;
    }
    sub nasty_break {
        $\ = &quot;\f&quot;;
        # do something with $_
    }
</pre>
<p>You probably expect this code to print the equivalent of</p>

<pre>    &quot;1\r\n2\r\n3\r\n&quot;
</pre>
<p>but instead you get:</p>

<pre>    &quot;1\f2\f3\f&quot;
</pre>
<p>Why? Because nasty_break() modifies &quot;$\&quot; without localizing it first. The value you set in nasty_break() is still there when you return. The fix is to add local() so the value doesn't leak out of nasty_break():</p>

<pre>    local $\ = &quot;\f&quot;;
</pre>
<p>It's easy to notice the problem in such a short example, but in more complicated code you are looking for trouble if you don't localize changes to the special variables.</p>
<dl> 
<dt>$ARGV</dt> 
<dd>Contains the name of the current file when reading from &quot;&lt;&gt;&quot;.</dd> 
<dt>@ARGV</dt> 
<dd>The array @ARGV contains the command-line arguments intended for the script. $#ARGV is generally the number of arguments minus one, because $ARGV[0] is the first argument, <i>not</i> the program's command name itself. See &quot;$0&quot; for the command name.</dd> 
<dt>ARGV</dt> 
<dd>The special filehandle that iterates over command-line filenames in @ARGV. Usually written as the null filehandle in the diamond operator &quot;&lt;&gt;&quot;. Note that currently &quot;ARGV&quot; only has its magical effect within the &quot;&lt;&gt;&quot; operator; elsewhere it is just a plain filehandle corresponding to the last file opened by &quot;&lt;&gt;&quot;. In particular, passing &quot;\*ARGV&quot; as a parameter to a function that expects a filehandle may not cause your function to automatically read the contents of all the files in @ARGV.</dd> 
<dt>ARGVOUT</dt> 
<dd>The special filehandle that points to the currently open output file when doing edit-in-place processing with <b>-i</b>. Useful when you have to do a lot of inserting and don't want to keep modifying $_. See perlrun for the <b>-i</b> switch.</dd> 
<dt>IO::Handle-&gt;output_field_separator( EXPR )</dt> 
 
<dt>$OUTPUT_FIELD_SEPARATOR</dt> 
 
<dt>$OFS</dt> 
 
<dt>$,</dt> 
<dd>The output field separator for the print operator. If defined, this value is printed between each of print's arguments. Default is &quot;undef&quot;. <p>You cannot call output_field_separator() on a handle, only as a static method. See IO::Handle.</p> <p>Mnemonic: what is printed when there is a &quot;,&quot; in your print statement.</p> </dd> 
<dt>HANDLE-&gt;input_line_number( EXPR )</dt> 
 
<dt>$INPUT_LINE_NUMBER</dt> 
 
<dt>$NR</dt> 
 
<dt>$.</dt> 
<dd>Current line number for the last filehandle accessed. <p>Each filehandle in Perl counts the number of lines that have been read from it. (Depending on the value of $/, Perl's idea of what constitutes a line may not match yours.) When a line is read from a filehandle (via readline() or &quot;&lt;&gt;&quot;), or when tell() or seek() is called on it, $. becomes an alias to the line counter for that filehandle.</p> <p>You can adjust the counter by assigning to $., but this will not actually move the seek pointer. <i>Localizing </i><i>$.</i><i> will not localize</i> <i>the filehandle's line count</i>. Instead, it will localize perl's notion of which filehandle $. is currently aliased to.</p> <p>$. is reset when the filehandle is closed, but <b>not</b> when an open filehandle is reopened without an intervening close(). For more details, see &quot;I/O Operators&quot; in perlop. Because &quot;&lt;&gt;&quot; never does an explicit close, line numbers increase across &quot;ARGV&quot; files (but see examples in &quot;eof&quot; in perlfunc).</p> <p>You can also use &quot;HANDLE-&gt;input_line_number(EXPR)&quot; to access the line counter for a given filehandle without having to worry about which handle you last accessed.</p> <p>Mnemonic: many programs use &quot;.&quot; to mean the current line number.</p> </dd> 
<dt>IO::Handle-&gt;input_record_separator( EXPR )</dt> 
 
<dt>$INPUT_RECORD_SEPARATOR</dt> 
 
<dt>$RS</dt> 
 
<dt>$/</dt> 
<dd>The input record separator, newline by default. This influences Perl's idea of what a &quot;line&quot; is. Works like <b>awk</b>'s RS variable, including treating empty lines as a terminator if set to the null string (an empty line cannot contain any spaces or tabs). You may set it to a multi-character string to match a multi-character terminator, or to &quot;undef&quot; to read through the end of file. Setting it to &quot;\n\n&quot; means something slightly different than setting to &quot;&quot;, if the file contains consecutive empty lines. Setting to &quot;&quot; will treat two or more consecutive empty lines as a single empty line. Setting to &quot;\n\n&quot; will blindly assume that the next input character belongs to the next paragraph, even if it's a newline.  <pre>    local $/;           # enable &quot;slurp&quot; mode
    local $_ = &lt;FH&gt;;    # whole file now here
    s/\n[ \t]+/ /g;
    </pre> <p>Remember: the value of $/ is a string, not a regex. <b>awk</b> has to be better for something. :-)</p> <p>Setting $/ to an empty string -- the so-called <i>paragraph mode</i> -- merits special attention. When $/ is set to &quot;&quot; and the entire file is read in with that setting, any sequence of one or more consecutive newlines at the beginning of the file is discarded. With the exception of the final record in the file, each sequence of characters ending in two or more newlines is treated as one record and is read in to end in exactly two newlines. If the last record in the file ends in zero or one consecutive newlines, that record is read in with that number of newlines. If the last record ends in two or more consecutive newlines, it is read in with two newlines like all preceding records.</p> <p>Suppose we wrote the following string to a file:</p>  <pre>    my $string = &quot;\n\n\n&quot;;
    $string .= &quot;alpha beta\ngamma delta\n\n\n&quot;;
    $string .= &quot;epsilon zeta eta\n\n&quot;;
    $string .= &quot;theta\n&quot;;
    my $file = 'simple_file.txt';
    open my $OUT, '&gt;', $file or die;
    print $OUT $string;
    close $OUT or die;
    </pre> <p>Now we read that file in paragraph mode:</p>  <pre>    local $/ = &quot;&quot;; # paragraph mode
    open my $IN, '&lt;', $file or die;
    my @records = &lt;$IN&gt;;
    close $IN or die;
    </pre> <p>@records will consist of these 3 strings:</p>  <pre>    (
      &quot;alpha beta\ngamma delta\n\n&quot;,
      &quot;epsilon zeta eta\n\n&quot;,
      &quot;theta\n&quot;,
    )
    </pre> <p>Setting $/ to a reference to an integer, scalar containing an integer, or scalar that's convertible to an integer will attempt to read records instead of lines, with the maximum record size being the referenced integer number of characters. So this:</p>  <pre>    local $/ = \32768; # or \&quot;32768&quot;, or \$var_containing_32768
    open my $fh, &quot;&lt;&quot;, $myfile or die $!;
    local $_ = &lt;$fh&gt;;
    </pre> <p>will read a record of no more than 32768 characters from $fh. If you're not reading from a record-oriented file (or your OS doesn't have record-oriented files), then you'll likely get a full chunk of data with every read. If a record is larger than the record size you've set, you'll get the record back in pieces. Trying to set the record size to zero or less is deprecated and will cause $/ to have the value of &quot;undef&quot;, which will cause reading in the (rest of the) whole file.</p> <p>As of 5.19.9 setting $/ to any other form of reference will throw a fatal exception. This is in preparation for supporting new ways to set $/ in the future.</p> <p>On VMS only, record reads bypass PerlIO layers and any associated buffering, so you must not mix record and non-record reads on the same filehandle. Record mode mixes with line mode only when the same buffering layer is in use for both modes.</p> <p>You cannot call input_record_separator() on a handle, only as a static method. See IO::Handle.</p> <p>See also &quot;Newlines&quot; in perlport. Also see &quot;$.&quot;.</p> <p>Mnemonic: / delimits line boundaries when quoting poetry.</p> </dd> 
<dt>IO::Handle-&gt;output_record_separator( EXPR )</dt> 
 
<dt>$OUTPUT_RECORD_SEPARATOR</dt> 
 
<dt>$ORS</dt> 
 
<dt>$\</dt> 
<dd>The output record separator for the print operator. If defined, this value is printed after the last of print's arguments. Default is &quot;undef&quot;. <p>You cannot call output_record_separator() on a handle, only as a static method. See IO::Handle.</p> <p>Mnemonic: you set &quot;$\&quot; instead of adding &quot;\n&quot; at the end of the print. Also, it's just like $/, but it's what you get &quot;back&quot; from Perl.</p> </dd> 
<dt>HANDLE-&gt;autoflush( EXPR )</dt> 
 
<dt>$OUTPUT_AUTOFLUSH</dt> 
 
<dt>$|</dt> 
<dd>If set to nonzero, forces a flush right away and after every write or print on the currently selected output channel. Default is 0 (regardless of whether the channel is really buffered by the system or not; $| tells you only whether you've asked Perl explicitly to flush after each write). STDOUT will typically be line buffered if output is to the terminal and block buffered otherwise. Setting this variable is useful primarily when you are outputting to a pipe or socket, such as when you are running a Perl program under <b>rsh</b> and want to see the output as it's happening. This has no effect on input buffering. See &quot;getc&quot; in perlfunc for that. See &quot;select&quot; in perlfunc on how to select the output channel. See also IO::Handle. <p>Mnemonic: when you want your pipes to be piping hot.</p> </dd> 
<dt>${^LAST_FH}</dt> 
<dd>This read-only variable contains a reference to the last-read filehandle. This is set by &quot;&lt;HANDLE&gt;&quot;, &quot;readline&quot;, &quot;tell&quot;, &quot;eof&quot; and &quot;seek&quot;. This is the same handle that $. and &quot;tell&quot; and &quot;eof&quot; without arguments use. It is also the handle used when Perl appends &quot;, &lt;STDIN&gt; line 1&quot; to an error or warning message. <p>This variable was added in Perl v5.18.0.</p> </dd>
</dl>
<p><i>Variables related to formats</i></p>
<p>The special variables for formats are a subset of those for filehandles. See perlform for more information about Perl's formats.</p>
<dl> 
<dt>$ACCUMULATOR</dt> 
 
<dt>$^A</dt> 
<dd>The current value of the write() accumulator for format() lines. A format contains formline() calls that put their result into $^A. After calling its format, write() prints out the contents of $^A and empties. So you never really see the contents of $^A unless you call formline() yourself and then look at it. See perlform and &quot;formline PICTURE,LIST&quot; in perlfunc.</dd> 
<dt>IO::Handle-&gt;format_formfeed(EXPR)</dt> 
 
<dt>$FORMAT_FORMFEED</dt> 
 
<dt>$^L</dt> 
<dd>What formats output as a form feed. The default is &quot;\f&quot;. <p>You cannot call format_formfeed() on a handle, only as a static method. See IO::Handle.</p> </dd> 
<dt>HANDLE-&gt;format_page_number(EXPR)</dt> 
 
<dt>$FORMAT_PAGE_NUMBER</dt> 
 
<dt>$%</dt> 
<dd>The current page number of the currently selected output channel. <p>Mnemonic: &quot;%&quot; is page number in <b>nroff</b>.</p> </dd> 
<dt>HANDLE-&gt;format_lines_left(EXPR)</dt> 
 
<dt>$FORMAT_LINES_LEFT</dt> 
 
<dt>$-</dt> 
<dd>The number of lines left on the page of the currently selected output channel. <p>Mnemonic: lines_on_page - lines_printed.</p> </dd> 
<dt>IO::Handle-&gt;format_line_break_characters EXPR</dt> 
 
<dt>$FORMAT_LINE_BREAK_CHARACTERS</dt> 
 
<dt>$:</dt> 
<dd>The current set of characters after which a string may be broken to fill continuation fields (starting with &quot;^&quot;) in a format. The default is &quot; \n-&quot;, to break on a space, newline, or a hyphen. <p>You cannot call format_line_break_characters() on a handle, only as a static method. See IO::Handle.</p> <p>Mnemonic: a &quot;colon&quot; in poetry is a part of a line.</p> </dd> 
<dt>HANDLE-&gt;format_lines_per_page(EXPR)</dt> 
 
<dt>$FORMAT_LINES_PER_PAGE</dt> 
 
<dt>$=</dt> 
<dd>The current page length (printable lines) of the currently selected output channel. The default is 60. <p>Mnemonic: = has horizontal lines.</p> </dd> 
<dt>HANDLE-&gt;format_top_name(EXPR)</dt> 
 
<dt>$FORMAT_TOP_NAME</dt> 
 
<dt>$^</dt> 
<dd>The name of the current top-of-page format for the currently selected output channel. The default is the name of the filehandle with &quot;_TOP&quot; appended. For example, the default format top name for the &quot;STDOUT&quot; filehandle is &quot;STDOUT_TOP&quot;. <p>Mnemonic: points to top of page.</p> </dd> 
<dt>HANDLE-&gt;format_name(EXPR)</dt> 
 
<dt>$FORMAT_NAME</dt> 
 
<dt>$~</dt> 
<dd>The name of the current report format for the currently selected output channel. The default format name is the same as the filehandle name. For example, the default format name for the &quot;STDOUT&quot; filehandle is just &quot;STDOUT&quot;. <p>Mnemonic: brother to $^.</p> </dd>
</dl> <h3>Error Variables</h3>
<p>The variables $@, $!, $^E, and $? contain information about different types of error conditions that may appear during execution of a Perl program. The variables are shown ordered by the &quot;distance&quot; between the subsystem which reported the error and the Perl process. They correspond to errors detected by the Perl interpreter, C library, operating system, or an external program, respectively.</p>
<p>To illustrate the differences between these variables, consider the following Perl expression, which uses a single-quoted string. After execution of this statement, perl may have set all four special error variables:</p>

<pre>    eval q{
        open my $pipe, &quot;/cdrom/install |&quot; or die $!;
        my @res = &lt;$pipe&gt;;
        close $pipe or die &quot;bad pipe: $?, $!&quot;;
    };
</pre>
<p>When perl executes the eval() expression, it translates the open(), &quot;&lt;PIPE&gt;&quot;, and &quot;close&quot; calls in the C run-time library and thence to the operating system kernel. perl sets $! to the C library's &quot;errno&quot; if one of these calls fails.</p>
<p>$@ is set if the string to be &quot;eval&quot;-ed did not compile (this may happen if &quot;open&quot; or &quot;close&quot; were imported with bad prototypes), or if Perl code executed during evaluation die()d. In these cases the value of $@ is the compile error, or the argument to &quot;die&quot; (which will interpolate $! and $?). (See also Fatal, though.)</p>
<p>Under a few operating systems, $^E may contain a more verbose error indicator, such as in this case, &quot;CDROM tray not closed.&quot; Systems that do not support extended error messages leave $^E the same as $!.</p>
<p>Finally, $? may be set to a non-0 value if the external program <i>/cdrom/install</i> fails. The upper eight bits reflect specific error conditions encountered by the program (the program's exit() value). The lower eight bits reflect mode of failure, like signal death and core dump information. See <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) for details. In contrast to $! and $^E, which are set only if an error condition is detected, the variable $? is set on each &quot;wait&quot; or pipe &quot;close&quot;, overwriting the old value. This is more like $@, which on every eval() is always set on failure and cleared on success.</p>
<p>For more details, see the individual descriptions at $@, $!, $^E, and $?.</p>
<dl> 
<dt>${^CHILD_ERROR_NATIVE}</dt> 
<dd>The native status returned by the last pipe close, backtick (``) command, successful call to wait() or waitpid(), or from the system() operator. On POSIX-like systems this value can be decoded with the WIFEXITED, WEXITSTATUS, WIFSIGNALED, WTERMSIG, WIFSTOPPED, and WSTOPSIG functions provided by the POSIX module. <p>Under VMS this reflects the actual VMS exit status; i.e. it is the same as $? when the pragma &quot;use vmsish 'status'&quot; is in effect.</p> <p>This variable was added in Perl v5.10.0.</p> </dd> 
<dt>$EXTENDED_OS_ERROR</dt> 
 
<dt>$^E</dt> 
<dd>Error information specific to the current operating system. At the moment, this differs from &quot;$!&quot; under only VMS, OS/2, and Win32 (and for MacPerl). On all other platforms, $^E is always just the same as $!. <p>Under VMS, $^E provides the VMS status value from the last system error. This is more specific information about the last system error than that provided by $!. This is particularly important when $! is set to <b>EVMSERR</b>.</p> <p>Under OS/2, $^E is set to the error code of the last call to OS/2 API either via CRT, or directly from perl.</p> <p>Under Win32, $^E always returns the last error information reported by the Win32 call GetLastError() which describes the last error from within the Win32 API. Most Win32-specific code will report errors via $^E. ANSI C and Unix-like calls set &quot;errno&quot; and so most portable Perl code will report errors via $!.</p> <p>Caveats mentioned in the description of &quot;$!&quot; generally apply to $^E, also.</p> <p>This variable was added in Perl 5.003.</p> <p>Mnemonic: Extra error explanation.</p> </dd> 
<dt>$EXCEPTIONS_BEING_CAUGHT</dt> 
 
<dt>$^S</dt> 
<dd>Current state of the interpreter.  <pre>    $^S         State
    ---------   -------------------------------------
    undef       Parsing module, eval, or main program
    true (1)    Executing an eval or try block
    false (0)   Otherwise
    </pre> <p>The first state may happen in $SIG{__DIE__} and $SIG{__WARN__} handlers.</p> <p>The English name $EXCEPTIONS_BEING_CAUGHT is slightly misleading, because the &quot;undef&quot; value does not indicate whether exceptions are being caught, since compilation of the main program does not catch exceptions.</p> <p>This variable was added in Perl 5.004.</p> </dd> 
<dt>$WARNING</dt> 
 
<dt>$^W</dt> 
<dd>The current value of the warning switch, initially true if <b>-w</b> was used, false otherwise, but directly modifiable. <p>See also warnings.</p> <p>Mnemonic: related to the <b>-w</b> switch.</p> </dd> 
<dt>${^WARNING_BITS}</dt> 
<dd>The current set of warning checks enabled by the &quot;use warnings&quot; pragma. It has the same scoping as the $^H and &quot;%^H&quot; variables. The exact values are considered internal to the warnings pragma and may change between versions of Perl. <p>Each time a statement completes being compiled, the current value of &quot;${^WARNING_BITS}&quot; is stored with that statement, and can later be retrieved via &quot;(caller($level))[9]&quot;.</p> <p>This variable was added in Perl v5.6.0.</p> </dd> 
<dt>$OS_ERROR</dt> 
 
<dt>$ERRNO</dt> 
 
<dt>$!</dt> 
<dd>When referenced, $! retrieves the current value of the C &quot;errno&quot; integer variable. If $! is assigned a numerical value, that value is stored in &quot;errno&quot;. When referenced as a string, $! yields the system error string corresponding to &quot;errno&quot;. <p>Many system or library calls set &quot;errno&quot; if they fail, to indicate the cause of failure. They usually do <b>not</b> set &quot;errno&quot; to zero if they succeed and may set &quot;errno&quot; to a non-zero value on success. This means &quot;errno&quot;, hence $!, is meaningful only <i>immediately</i> after a <b>failure</b>:</p>  <pre>    if (open my $fh, &quot;&lt;&quot;, $filename) {
        # Here $! is meaningless.
        ...
    }
    else {
        # ONLY here is $! meaningful.
        ...
        # Already here $! might be meaningless.
    }
    # Since here we might have either success or failure,
    # $! is meaningless.
    </pre> <p>Here, <i>meaningless</i> means that $! may be unrelated to the outcome of the open() operator. Assignment to $! is similarly ephemeral. It can be used immediately before invoking the die() operator, to set the exit value, or to inspect the system error string corresponding to error <i>n</i>, or to restore $! to a meaningful state.</p> <p>Perl itself may set &quot;errno&quot; to a non-zero on failure even if no system call is performed.</p> <p>Mnemonic: What just went bang?</p> </dd> 
<dt>%OS_ERROR</dt> 
 
<dt>%ERRNO</dt> 
 
<dt>%!</dt> 
<dd>Each element of &quot;%!&quot; has a true value only if $! is set to that value. For example, $!{ENOENT} is true if and only if the current value of $! is &quot;ENOENT&quot;; that is, if the most recent error was &quot;No such file or directory&quot; (or its moral equivalent: not all operating systems give that exact error, and certainly not all languages). The specific true value is not guaranteed, but in the past has generally been the numeric value of $!. To check if a particular key is meaningful on your system, use &quot;exists $!{the_key}&quot;; for a list of legal keys, use &quot;keys %!&quot;. See Errno for more information, and also see &quot;$!&quot;. <p>This variable was added in Perl 5.005.</p> </dd> 
<dt>$CHILD_ERROR</dt> 
 
<dt>$?</dt> 
<dd>The status returned by the last pipe close, backtick (``) command, successful call to wait() or waitpid(), or from the system() operator. This is just the 16-bit status word returned by the traditional Unix wait() system call (or else is made up to look like it). Thus, the exit value of the subprocess is really ($? &gt;&gt; 8), and &quot;$? &amp; 127&quot; gives which signal, if any, the process died from, and &quot;$? &amp; 128&quot; reports whether there was a core dump. <p>Additionally, if the &quot;h_errno&quot; variable is supported in C, its value is returned via $? if any &quot;gethost*()&quot; function fails.</p> <p>If you have installed a signal handler for &quot;SIGCHLD&quot;, the value of $? will usually be wrong outside that handler.</p> <p>Inside an &quot;END&quot; subroutine $? contains the value that is going to be given to exit(). You can modify $? in an &quot;END&quot; subroutine to change the exit status of your program. For example:</p>  <pre>    END {
        $? = 1 if $? == 255;  # die would make it 255
    }
    </pre> <p>Under VMS, the pragma &quot;use vmsish 'status'&quot; makes $? reflect the actual VMS exit status, instead of the default emulation of POSIX status; see &quot;$?&quot; in perlvms for details.</p> <p>Mnemonic: similar to <b>sh</b> and <b>ksh</b>.</p> </dd> 
<dt>$EVAL_ERROR</dt> 
 
<dt>$@</dt> 
<dd>The Perl error from the last &quot;eval&quot; operator, i.e. the last exception that was caught. For &quot;eval BLOCK&quot;, this is either a runtime error message or the string or reference &quot;die&quot; was called with. The &quot;eval STRING&quot; form also catches syntax errors and other compile time exceptions. <p>If no error occurs, &quot;eval&quot; sets $@ to the empty string.</p> <p>Warning messages are not collected in this variable. You can, however, set up a routine to process warnings by setting $SIG{__WARN__} as described in &quot;%SIG&quot;.</p> <p>Mnemonic: Where was the error &quot;at&quot;?</p> </dd>
</dl> <h3>Variables related to the interpreter state</h3>
<p>These variables provide information about the current interpreter state.</p>
<dl> 
<dt>$COMPILING</dt> 
 
<dt>$^C</dt> 
<dd>The current value of the flag associated with the <b>-c</b> switch. Mainly of use with <b>-MO=...</b> to allow code to alter its behavior when being compiled, such as for example to &quot;AUTOLOAD&quot; at compile time rather than normal, deferred loading. Setting &quot;$^C = 1&quot; is similar to calling &quot;B::minus_c&quot;. <p>This variable was added in Perl v5.6.0.</p> </dd> 
<dt>$DEBUGGING</dt> 
 
<dt>$^D</dt> 
<dd>The current value of the debugging flags. May be read or set. Like its command-line equivalent, you can use numeric or symbolic values, e.g. &quot;$^D = 10&quot; or &quot;$^D = &quot;st&quot;&quot;. See &quot;<b>-D</b><i>number</i>&quot; in perlrun. The contents of this variable also affects the debugger operation. See &quot;Debugger Internals&quot; in perldebguts. <p>Mnemonic: value of <b>-D</b> switch.</p> </dd> 
<dt>${^GLOBAL_PHASE}</dt> 
<dd>The current phase of the perl interpreter. <p>Possible values are:</p> </dd>
</dl> <dl> 
<dt>CONSTRUCT</dt> 
<dd>The &quot;PerlInterpreter*&quot; is being constructed via &quot;perl_construct&quot;. This value is mostly there for completeness and for use via the underlying C variable &quot;PL_phase&quot;. It's not really possible for Perl code to be executed unless construction of the interpreter is finished.</dd> 
<dt>START</dt> 
<dd>This is the global compile-time. That includes, basically, every &quot;BEGIN&quot; block executed directly or indirectly from during the compile-time of the top-level program. <p>This phase is not called &quot;BEGIN&quot; to avoid confusion with &quot;BEGIN&quot;-blocks, as those are executed during compile-time of any compilation unit, not just the top-level program. A new, localised compile-time entered at run-time, for example by constructs as &quot;eval &quot;use SomeModule&quot;&quot; are not global interpreter phases, and therefore aren't reflected by &quot;${^GLOBAL_PHASE}&quot;.</p> </dd> 
<dt>CHECK</dt> 
<dd>Execution of any &quot;CHECK&quot; blocks.</dd> 
<dt>INIT</dt> 
<dd>Similar to &quot;CHECK&quot;, but for &quot;INIT&quot;-blocks, not &quot;CHECK&quot; blocks.</dd> 
<dt>RUN</dt> 
<dd>The main run-time, i.e. the execution of &quot;PL_main_root&quot;.</dd> 
<dt>END</dt> 
<dd>Execution of any &quot;END&quot; blocks.</dd> 
<dt>DESTRUCT</dt> 
<dd>Global destruction.</dd>
</dl> <p>Also note that there's no value for UNITCHECK-blocks. That's because those are run for each compilation unit individually, and therefore is not a global interpreter phase.</p>
<p>Not every program has to go through each of the possible phases, but transition from one phase to another can only happen in the order described in the above list.</p>
<p>An example of all of the phases Perl code can see:</p>

<pre>    BEGIN { print &quot;compile-time: ${^GLOBAL_PHASE}\n&quot; }
    INIT  { print &quot;init-time: ${^GLOBAL_PHASE}\n&quot; }
    CHECK { print &quot;check-time: ${^GLOBAL_PHASE}\n&quot; }
    {
        package Print::Phase;
        sub new {
            my ($class, $time) = @_;
            return bless \$time, $class;
        }
        sub DESTROY {
            my $self = shift;
            print &quot;$$self: ${^GLOBAL_PHASE}\n&quot;;
        }
    }
    print &quot;run-time: ${^GLOBAL_PHASE}\n&quot;;
    my $runtime = Print::Phase-&gt;new(
        &quot;lexical variables are garbage collected before END&quot;
    );
    END   { print &quot;end-time: ${^GLOBAL_PHASE}\n&quot; }
    our $destruct = Print::Phase-&gt;new(
        &quot;package variables are garbage collected after END&quot;
    );
</pre>
<p>This will print out</p>

<pre>    compile-time: START
    check-time: CHECK
    init-time: INIT
    run-time: RUN
    lexical variables are garbage collected before END: RUN
    end-time: END
    package variables are garbage collected after END: DESTRUCT
</pre>
<p>This variable was added in Perl 5.14.0.</p> <dl> 
<dt>$^H</dt> 
<dd>WARNING: This variable is strictly for internal use only. Its availability, behavior, and contents are subject to change without notice. <p>This variable contains compile-time hints for the Perl interpreter. At the end of compilation of a BLOCK the value of this variable is restored to the value when the interpreter started to compile the BLOCK.</p> <p>Each time a statement completes being compiled, the current value of $^H is stored with that statement, and can later be retrieved via &quot;(caller($level))[8]&quot;. See &quot;caller EXPR&quot; in perlfunc.</p> <p>When perl begins to parse any block construct that provides a lexical scope (e.g., eval body, required file, subroutine body, loop body, or conditional block), the existing value of $^H is saved, but its value is left unchanged. When the compilation of the block is completed, it regains the saved value. Between the points where its value is saved and restored, code that executes within BEGIN blocks is free to change the value of $^H.</p> <p>This behavior provides the semantic of lexical scoping, and is used in, for instance, the &quot;use strict&quot; pragma.</p> <p>The contents should be an integer; different bits of it are used for different pragmatic flags. Here's an example:</p>  <pre>    sub add_100 { $^H |= 0x100 }
    sub foo {
        BEGIN { add_100() }
        bar-&gt;baz($boon);
    }
    </pre> <p>Consider what happens during execution of the BEGIN block. At this point the BEGIN block has already been compiled, but the body of foo() is still being compiled. The new value of $^H will therefore be visible only while the body of foo() is being compiled.</p> <p>Substitution of &quot;BEGIN { add_100() }&quot; block with:</p>  <pre>    BEGIN { require strict; strict-&gt;import('vars') }
    </pre> <p>demonstrates how &quot;use strict 'vars'&quot; is implemented. Here's a conditional version of the same lexical pragma:</p>  <pre>    BEGIN {
        require strict; strict-&gt;import('vars') if $condition
    }
    </pre> <p>This variable was added in Perl 5.003.</p> </dd> 
<dt>%^H</dt> 
<dd>The &quot;%^H&quot; hash provides the same scoping semantics as $^H. This makes it useful for implementing lexically scoped pragmas. See perlpragma. All the entries are stringified when accessed at runtime, so only simple values can be accommodated. This means no references to objects, for example. <p>Each time a statement completes being compiled, the current value of &quot;%^H&quot; is stored with that statement, and can later be retrieved via &quot;(caller($level))[10]&quot;. See &quot;caller EXPR&quot; in perlfunc.</p> <p>When putting items into &quot;%^H&quot;, in order to avoid conflicting with other users of the hash there is a convention regarding which keys to use. A module should use only keys that begin with the module's name (the name of its main package) and a &quot;/&quot; character. For example, a module &quot;Foo::Bar&quot; should use keys such as &quot;Foo::Bar/baz&quot;.</p> <p>This variable was added in Perl v5.6.0.</p> </dd> 
<dt>${^OPEN}</dt> 
<dd>An internal variable used by PerlIO. A string in two parts, separated by a &quot;\0&quot; byte, the first part describes the input layers, the second part describes the output layers. <p>This is the mechanism that applies the lexical effects of the open pragma, and the main program scope effects of the &quot;io&quot; or &quot;D&quot; options for the -C command-line switch and PERL_UNICODE environment variable.</p> <p>The functions accept(), open(), pipe(), readpipe() (as well as the related &quot;qx&quot; and `STRING` operators), socket(), socketpair(), and sysopen() are affected by the lexical value of this variable. The implicit &quot;ARGV&quot; handle opened by readline() (or the related &quot;&lt;&gt;&quot; (diamond) and &quot;&lt;&lt;&gt;&gt;&quot; (double diamond) operators) on passed filenames is also affected (but not if it opens &quot;STDIN&quot;). If this variable is not set, these functions will set the default layers as described in &quot;Defaults and how to override them&quot; in PerlIO.</p> <p>open() ignores this variable (and the default layers) when called with 3 arguments and explicit layers are specified. Indirect calls to these functions via modules like IO::Handle are not affected as they occur in a different lexical scope. Directory handles such as opened by opendir() are not currently affected.</p> <p>This variable was added in Perl v5.8.0.</p> </dd> 
<dt>$PERLDB</dt> 
 
<dt>$^P</dt> 
<dd>The internal variable for debugging support. The meanings of the various bits are subject to change, but currently indicate:</dd>
</dl> <dl> 
<dt>0x01</dt> 
<dd>Debug subroutine enter/exit.</dd> 
<dt>0x02</dt> 
<dd>Line-by-line debugging. Causes DB::DB() subroutine to be called for each statement executed. Also causes saving source code lines (like 0x400).</dd> 
<dt>0x04</dt> 
<dd>Switch off optimizations.</dd> 
<dt>0x08</dt> 
<dd>Preserve more data for future interactive inspections.</dd> 
<dt>0x10</dt> 
<dd>Keep info about source lines on which a subroutine is defined.</dd> 
<dt>0x20</dt> 
<dd>Start with single-step on.</dd> 
<dt>0x40</dt> 
<dd>Use subroutine address instead of name when reporting.</dd> 
<dt>0x80</dt> 
<dd>Report &quot;goto &amp;subroutine&quot; as well.</dd> 
<dt>0x100</dt> 
<dd>Provide informative &quot;file&quot; names for evals based on the place they were compiled.</dd> 
<dt>0x200</dt> 
<dd>Provide informative names to anonymous subroutines based on the place they were compiled.</dd> 
<dt>0x400</dt> 
<dd>Save source code lines into &quot;@{&quot;_&lt;$filename&quot;}&quot;.</dd> 
<dt>0x800</dt> 
<dd>When saving source, include evals that generate no subroutines.</dd> 
<dt>0x1000</dt> 
<dd>When saving source, include source that did not compile.</dd>
</dl> <p>Some bits may be relevant at compile-time only, some at run-time only. This is a new mechanism and the details may change. See also perldebguts.</p> <dl> 
<dt>${^TAINT}</dt> 
<dd>Reflects if taint mode is on or off. 1 for on (the program was run with <b>-T</b>), 0 for off, -1 when only taint warnings are enabled (i.e. with <b>-t</b> or <b>-TU</b>). <p>Note: if your perl was built without taint support (see perlsec), then &quot;${^TAINT}&quot; will always be 0, even if the program was run with <b>-T</b>).</p> <p>This variable is read-only.</p> <p>This variable was added in Perl v5.8.0.</p> </dd> 
<dt>${^SAFE_LOCALES}</dt> 
<dd>Reflects if safe locale operations are available to this perl (when the value is 1) or not (the value is 0). This variable is always 1 if the perl has been compiled without threads. It is also 1 if this perl is using thread-safe locale operations. Note that an individual thread may choose to use the global locale (generally unsafe) by calling &quot;switch_to_global_locale&quot; in perlapi. This variable currently is still set to 1 in such threads. <p>This variable is read-only.</p> <p>This variable was added in Perl v5.28.0.</p> </dd> 
<dt>${^UNICODE}</dt> 
<dd>Reflects certain Unicode settings of Perl. See perlrun documentation for the &quot;-C&quot; switch for more information about the possible values. <p>This variable is set during Perl startup and is thereafter read-only.</p> <p>This variable was added in Perl v5.8.2.</p> </dd> 
<dt>${^UTF8CACHE}</dt> 
<dd>This variable controls the state of the internal UTF-8 offset caching code. 1 for on (the default), 0 for off, -1 to debug the caching code by checking all its results against linear scans, and panicking on any discrepancy. <p>This variable was added in Perl v5.8.9. It is subject to change or removal without notice, but is currently used to avoid recalculating the boundaries of multi-byte UTF-8-encoded characters.</p> </dd> 
<dt>${^UTF8LOCALE}</dt> 
<dd>This variable indicates whether a UTF-8 locale was detected by perl at startup. This information is used by perl when it's in adjust-utf8ness-to-locale mode (as when run with the &quot;-CL&quot; command-line switch); see perlrun for more info on this. <p>This variable was added in Perl v5.8.8.</p> </dd>
</dl> <h3>Deprecated and removed variables</h3>
<p>Deprecating a variable announces the intent of the perl maintainers to eventually remove the variable from the language. It may still be available despite its status. Using a deprecated variable triggers a warning.</p>
<p>Once a variable is removed, its use triggers an error telling you the variable is unsupported.</p>
<p>See perldiag for details about error messages.</p>
<dl> 
<dt>$#</dt> 
<dd>$# was a variable that could be used to format printed numbers. After a deprecation cycle, its magic was removed in Perl v5.10.0 and using it now triggers a compilation error: &quot;$# is no longer supported&quot;. <p>This is not the sigil you use in front of an array name to get the last index, like $#array. That's still how you get the last index of an array in Perl. (See &quot;Arrays&quot; in perlintro.) The two have nothing to do with each other.</p> <p>Deprecated in Perl 5.</p> <p>Removed in Perl v5.10.0.</p> </dd> 
<dt>$*</dt> 
<dd>$* was a variable that you could use to enable multiline matching. After a deprecation cycle, its magic was removed in Perl v5.10.0. Using it now triggers a compilation error: &quot;$* is no longer supported&quot;. You should use the &quot;/s&quot; and &quot;/m&quot; regexp modifiers instead. <p>Deprecated in Perl 5.</p> <p>Removed in Perl v5.10.0.</p> </dd> 
<dt>$[</dt> 
<dd>This variable stores the index of the first element in an array, and of the first character in a substring. The default is 0, but you could theoretically set it to 1 to make Perl behave more like <b>awk</b> (or Fortran) when subscripting and when evaluating the <b>index()</b> and <b>substr()</b> functions. <p>As of release 5 of Perl, assignment to $[ is treated as a compiler directive, and cannot influence the behavior of any other file. (That's why you can only assign compile-time constants to it.) Its use is highly discouraged.</p> <p>Prior to Perl v5.10.0, assignment to $[ could be seen from outer lexical scopes in the same file, unlike other compile-time directives (such as strict). Using <b>local()</b> on it would bind its value strictly to a lexical block. Now it is always lexically scoped.</p> <p>As of Perl v5.16.0, it is implemented by the arybase module.</p> <p>As of Perl v5.30.0, or under &quot;use v5.16&quot;, or &quot;no feature &quot;array_base&quot;&quot;, $[ no longer has any effect, and always contains 0. Assigning 0 to it is permitted, but any other value will produce an error.</p> <p>Mnemonic: [ begins subscripts.</p> <p>Deprecated in Perl v5.12.0.</p> </dd> 
<dt>${^ENCODING}</dt> 
<dd>This variable is no longer supported. <p>It used to hold the <i>object reference</i> to the &quot;Encode&quot; object that was used to convert the source code to Unicode.</p> <p>Its purpose was to allow your non-ASCII Perl scripts not to have to be written in UTF-8; this was useful before editors that worked on UTF-8 encoded text were common, but that was long ago. It caused problems, such as affecting the operation of other modules that weren't expecting it, causing general mayhem.</p> <p>If you need something like this functionality, it is recommended that use you a simple source filter, such as Filter::Encoding.</p> <p>If you are coming here because code of yours is being adversely affected by someone's use of this variable, you can usually work around it by doing this:</p>  <pre> local ${^ENCODING};
    </pre> <p>near the beginning of the functions that are getting broken. This undefines the variable during the scope of execution of the including function.</p> <p>This variable was added in Perl 5.8.2 and removed in 5.26.0. Setting it to anything other than &quot;undef&quot; was made fatal in Perl 5.28.0.</p> </dd> 
<dt>${^WIN32_SLOPPY_STAT}</dt> 
<dd>This variable no longer has any function. <p>This variable was added in Perl v5.10.0 and removed in Perl v5.34.0.</p> </dd>
</dl>
