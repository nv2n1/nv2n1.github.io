---
title: "POSIX(3)"
name: "posix"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix/"
description: "POSIX – Perl interface to IEEE Std 1003.1"
---

<p>POSIX – Perl interface to IEEE Std 1003.1</p> <h2>SYNOPSIS</h2>
<pre><code>    use POSIX ();
    use POSIX qw(setsid);
    use POSIX qw(:errno_h :fcntl_h);
    printf "EINTR is %d\n", EINTR;
    my $sess_id = POSIX::setsid();
    my $fd = POSIX::open($path, O_CREAT|O_EXCL|O_WRONLY, 0644);
        # note: that's a filedescriptor, *NOT* a filehandle</code></pre><h2>DESCRIPTION</h2>
<p>The POSIX module permits you to access all (or nearly all) the standard POSIX 1003.1 identifiers. Many of these identifiers have been given Perl-ish interfaces.</p>
<p>This document gives a condensed list of the features available in the POSIX module. Consult your operating system's manpages for general information on most features. Consult perlfunc for functions which are noted as being identical or almost identical to Perl's builtin functions.</p>
<p>The first section describes POSIX functions from the 1003.1 specification. The second section describes some classes for signal objects, TTY objects, and other miscellaneous objects. The remaining sections list various constants and macros in an organization which roughly follows IEEE Std 1003.1b-1993.</p>
<p>The notation &quot;[C99]&quot; indicates functions that were added in the ISO/IEC 9899:1999 version of the C language standard. Some may not be available on your system if it adheres to an earlier standard. Attempts to use any missing one will result in a fatal runtime error message.</p> <h2>CAVEATS</h2>
<p><i>Everything is exported by default</i> (with a handful of exceptions). This is an unfortunate backwards compatibility feature and its use is <b>strongly discouraged</b>. You should either prevent the exporting (by saying &quot;use POSIX ();&quot;, as usual) and then use fully qualified names (e.g. &quot;POSIX::SEEK_END&quot;), or give an explicit import list. If you do neither and opt for the default (as in &quot;use POSIX;&quot;), you will import <i>hundreds and hundreds</i> of symbols into your namespace.</p>
<p>A few functions are not implemented because they are C specific. If you attempt to call these, they will print a message telling you that they aren't implemented, and suggest using the Perl equivalent, should one exist. For example, trying to access the setjmp() call will elicit the message &quot;&quot;setjmp() is C-specific: use eval {} instead&quot;&quot;.</p>
<p>Furthermore, some evil vendors will claim 1003.1 compliance, but in fact are not so: they will not pass the PCTS (POSIX Compliance Test Suites). For example, one vendor may not define &quot;EDEADLK&quot;, or the semantics of the errno values set by <a href="/docs/linux/man/2-open/">open</a>(2) might not be quite right. Perl does not attempt to verify POSIX compliance. That means you can currently successfully say &quot;use POSIX&quot;, and then later in your program you find that your vendor has been lax and there's no usable &quot;ICANON&quot; macro after all. This could be construed to be a bug.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;_exit&quot;</dt> 
<dd>This is identical to the C function _exit(). It exits the program immediately which means among other things buffered I/O is <b>not</b> flushed. <p>Note that when using threads and in Linux this is <b>not</b> a good way to exit a thread because in Linux processes and threads are kind of the same thing (Note: while this is the situation in early 2003 there are projects under way to have threads with more POSIXly semantics in Linux). If you want not to return from a thread, detach the thread.</p> </dd> 
<dt>&quot;abort&quot;</dt> 
<dd>This is identical to the C function abort(). It terminates the process with a &quot;SIGABRT&quot; signal unless caught by a signal handler or if the handler does not return normally (it e.g. does a &quot;longjmp&quot;).</dd> 
<dt>&quot;abs&quot;</dt> 
<dd>This is identical to Perl's builtin abs() function, returning the absolute value of its numerical argument (except that POSIX::abs() must be provided an explicit value (rather than relying on an implicit $_):  <pre>    $absolute_value = POSIX::abs(42);   # good
    $absolute_value = POSIX::abs();     # throws exception
    </pre> </dd> 
<dt>&quot;access&quot;</dt> 
<dd>Determines the accessibility of a file.  <pre>        if( POSIX::access( &quot;/&quot;, &amp;POSIX::R_OK ) ){
                print &quot;have read permission\n&quot;;
        }
    </pre> <p>Returns &quot;undef&quot; on failure. Note: do not use access() for security purposes. Between the access() call and the operation you are preparing for the permissions might change: a classic <i>race condition</i>.</p> </dd> 
<dt>&quot;acos&quot;</dt> 
<dd>This is identical to the C function acos(), returning the arcus cosine of its numerical argument. See also Math::Trig.</dd> 
<dt>&quot;acosh&quot;</dt> 
<dd>This is identical to the C function acosh(), returning the hyperbolic arcus cosine of its numerical argument [C99]. See also Math::Trig. Added in Perl v5.22.</dd> 
<dt>&quot;alarm&quot;</dt> 
<dd>This is identical to Perl's builtin alarm() function, either for arming or disarming the &quot;SIGARLM&quot; timer, except that POSIX::alarm() must be provided an explicit value (rather than relying on an implicit $_):  <pre>    POSIX::alarm(3)     # good
    POSIX::alarm()      # throws exception
    </pre> </dd> 
<dt>&quot;asctime&quot;</dt> 
<dd>This is identical to the C function asctime(). It returns a string of the form  <pre>        &quot;Fri Jun  2 18:22:13 2000\n\0&quot;
    </pre> <p>and it is called thusly</p>  <pre>        $asctime = asctime($sec, $min, $hour, $mday, $mon,
                           $year, $wday, $yday, $isdst);
    </pre> <p>The $mon is zero-based: January equals 0. The $year is 1900-based: 2001 equals 101. $wday and $yday default to zero (and are usually ignored anyway), and $isdst defaults to -1.</p> <p>Note the result is always in English. Use &quot;strftime&quot; instead to get a result suitable for the current locale. That function's %c format yields the locale's preferred representation.</p> </dd> 
<dt>&quot;asin&quot;</dt> 
<dd>This is identical to the C function asin(), returning the arcus sine of its numerical argument. See also Math::Trig.</dd> 
<dt>&quot;asinh&quot;</dt> 
<dd>This is identical to the C function asinh(), returning the hyperbolic arcus sine of its numerical argument [C99]. See also Math::Trig. Added in Perl v5.22.</dd> 
<dt>&quot;assert&quot;</dt> 
<dd>Unimplemented, but you can use &quot;die&quot; in perlfunc and the Carp module to achieve similar things.</dd> 
<dt>&quot;atan&quot;</dt> 
<dd>This is identical to the C function atan(), returning the arcus tangent of its numerical argument. See also Math::Trig.</dd> 
<dt>&quot;atanh&quot;</dt> 
<dd>This is identical to the C function atanh(), returning the hyperbolic arcus tangent of its numerical argument [C99]. See also Math::Trig. Added in Perl v5.22.</dd> 
<dt>&quot;atan2&quot;</dt> 
<dd>This is identical to Perl's builtin atan2() function, returning the arcus tangent defined by its two numerical arguments, the <i>y</i> coordinate and the <i>x</i> coordinate. See also Math::Trig.</dd> 
<dt>&quot;atexit&quot;</dt> 
<dd>Not implemented. atexit() is C-specific: use &quot;END {}&quot; instead, see perlmod.</dd> 
<dt>&quot;atof&quot;</dt> 
<dd>Not implemented. atof() is C-specific. Perl converts strings to numbers transparently. If you need to force a scalar to a number, add a zero to it.</dd> 
<dt>&quot;atoi&quot;</dt> 
<dd>Not implemented. atoi() is C-specific. Perl converts strings to numbers transparently. If you need to force a scalar to a number, add a zero to it. If you need to have just the integer part, see &quot;int&quot; in perlfunc.</dd> 
<dt>&quot;atol&quot;</dt> 
<dd>Not implemented. atol() is C-specific. Perl converts strings to numbers transparently. If you need to force a scalar to a number, add a zero to it. If you need to have just the integer part, see &quot;int&quot; in perlfunc.</dd> 
<dt>&quot;bsearch&quot;</dt> 
<dd>bsearch() not supplied. For doing binary search on wordlists, see Search::Dict.</dd> 
<dt>&quot;calloc&quot;</dt> 
<dd>Not implemented. calloc() is C-specific. Perl does memory management transparently.</dd> 
<dt>&quot;cbrt&quot;</dt> 
<dd>The cube root [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;ceil&quot;</dt> 
<dd>This is identical to the C function ceil(), returning the smallest integer value greater than or equal to the given numerical argument.</dd> 
<dt>&quot;chdir&quot;</dt> 
<dd>This is identical to Perl's builtin chdir() function, allowing one to change the working (default) directory -- see &quot;chdir&quot; in perlfunc -- with the exception that POSIX::chdir() must be provided an explicit value (rather than relying on an implicit $_):  <pre>    $rv = POSIX::chdir('path/to/dir');      # good
    $rv = POSIX::chdir();                   # throws exception
    </pre> </dd> 
<dt>&quot;chmod&quot;</dt> 
<dd>This is identical to Perl's builtin chmod() function, allowing one to change file and directory permissions -- see &quot;chmod&quot; in perlfunc -- with the exception that POSIX::chmod() can only change one file at a time (rather than a list of files):  <pre>    $c = chmod 0664, $file1, $file2;          # good
    $c = POSIX::chmod 0664, $file1;           # throws exception
    $c = POSIX::chmod 0664, $file1, $file2;   # throws exception
    </pre> <p>As with the built-in chmod(), $file may be a filename or a file handle.</p> </dd> 
<dt>&quot;chown&quot;</dt> 
<dd>This is identical to Perl's builtin chown() function, allowing one to change file and directory owners and groups, see &quot;chown&quot; in perlfunc.</dd> 
<dt>&quot;clearerr&quot;</dt> 
<dd>Not implemented. Use the method IO::Handle::clearerr() instead, to reset the error state (if any) and EOF state (if any) of the given stream.</dd> 
<dt>&quot;clock&quot;</dt> 
<dd>This is identical to the C function clock(), returning the amount of spent processor time in microseconds.</dd> 
<dt>&quot;close&quot;</dt> 
<dd>Close the file. This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;.  <pre>        $fd = POSIX::open( &quot;foo&quot;, &amp;POSIX::O_RDONLY );
        POSIX::close( $fd );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> <p>See also &quot;close&quot; in perlfunc.</p> </dd> 
<dt>&quot;closedir&quot;</dt> 
<dd>This is identical to Perl's builtin closedir() function for closing a directory handle, see &quot;closedir&quot; in perlfunc.</dd> 
<dt>&quot;cos&quot;</dt> 
<dd>This is identical to Perl's builtin cos() function for returning the cosine of its numerical argument -- except that POSIX::cos() must be provided with an explicit value (rather than relying on an implicit $_):  <pre>    $cosine = POSIX::cos(3);    # good
    $cosine = POSIX::cos();     # throws exception
    </pre> <p>See &quot;cos&quot; in perlfunc; see also Math::Trig.</p> </dd> 
<dt>&quot;cosh&quot;</dt> 
<dd>This is identical to the C function cosh(), for returning the hyperbolic cosine of its numeric argument. See also Math::Trig.</dd> 
<dt>&quot;copysign&quot;</dt> 
<dd>Returns &quot;x&quot; but with the sign of &quot;y&quot; [C99]. Added in Perl v5.22.  <pre> $x_with_sign_of_y = POSIX::copysign($x, $y);
    </pre> <p>See also &quot;signbit&quot;.</p> </dd> 
<dt>&quot;creat&quot;</dt> 
<dd>Create a new file. This returns a file descriptor like the ones returned by &quot;POSIX::open&quot;. Use &quot;POSIX::close&quot; to close the file.  <pre>        $fd = POSIX::creat( &quot;foo&quot;, 0611 );
        POSIX::close( $fd );
    </pre> <p>See also &quot;sysopen&quot; in perlfunc and its &quot;O_CREAT&quot; flag.</p> </dd> 
<dt>&quot;ctermid&quot;</dt> 
<dd>Generates the path name for the controlling terminal.  <pre>        $path = POSIX::ctermid();
    </pre> </dd> 
<dt>&quot;ctime&quot;</dt> 
<dd>This is identical to the C function ctime() and equivalent to &quot;asctime(localtime(...))&quot;, see &quot;asctime&quot; and &quot;localtime&quot;.</dd> 
<dt>&quot;cuserid&quot; [POSIX.1-1988]</dt> 
<dd>Get the login name of the owner of the current process.  <pre>        $name = POSIX::cuserid();
    </pre> <p>Note: this function has not been specified by POSIX since 1990 and is included only for backwards compatibility. New code should use getlogin() instead.</p> </dd> 
<dt>&quot;difftime&quot;</dt> 
<dd>This is identical to the C function difftime(), for returning the time difference (in seconds) between two times (as returned by time()), see &quot;time&quot;.</dd> 
<dt>&quot;div&quot;</dt> 
<dd>Not implemented. div() is C-specific, use &quot;int&quot; in perlfunc on the usual &quot;/&quot; division and the modulus &quot;%&quot;.</dd> 
<dt>&quot;dup&quot;</dt> 
<dd>This is similar to the C function dup(), for duplicating a file descriptor. <p>This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;.</p> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;dup2&quot;</dt> 
<dd>This is similar to the C function dup2(), for duplicating a file descriptor to an another known file descriptor. <p>This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;.</p> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;erf&quot;</dt> 
<dd>The error function [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;erfc&quot;</dt> 
<dd>The complementary error function [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;errno&quot;</dt> 
<dd>Returns the value of errno.  <pre>        $errno = POSIX::errno();
    </pre> <p>This identical to the numerical values of the $!, see &quot;$ERRNO&quot; in perlvar.</p> </dd> 
<dt>&quot;execl&quot;</dt> 
<dd>Not implemented. execl() is C-specific, see &quot;exec&quot; in perlfunc.</dd> 
<dt>&quot;execle&quot;</dt> 
<dd>Not implemented. execle() is C-specific, see &quot;exec&quot; in perlfunc.</dd> 
<dt>&quot;execlp&quot;</dt> 
<dd>Not implemented. execlp() is C-specific, see &quot;exec&quot; in perlfunc.</dd> 
<dt>&quot;execv&quot;</dt> 
<dd>Not implemented. execv() is C-specific, see &quot;exec&quot; in perlfunc.</dd> 
<dt>&quot;execve&quot;</dt> 
<dd>Not implemented. execve() is C-specific, see &quot;exec&quot; in perlfunc.</dd> 
<dt>&quot;execvp&quot;</dt> 
<dd>Not implemented. execvp() is C-specific, see &quot;exec&quot; in perlfunc.</dd> 
<dt>&quot;exit&quot;</dt> 
<dd>This is identical to Perl's builtin exit() function for exiting the program, see &quot;exit&quot; in perlfunc.</dd> 
<dt>&quot;exp&quot;</dt> 
<dd>This is identical to Perl's builtin exp() function for returning the exponent (<i>e</i>-based) of the numerical argument -- except that POSIX::exp() must be provided with an explicit value (rather than relying on an implicit $_):  <pre>    $exp = POSIX::exp(3);    # good
    $exp = POSIX::exp();     # throws exception
    </pre> <p>See &quot;exp&quot; in perlfunc.</p> </dd> 
<dt>&quot;expm1&quot;</dt> 
<dd>Equivalent to &quot;exp(x) - 1&quot;, but more precise for small argument values [C99]. Added in Perl v5.22. <p>See also &quot;log1p&quot;.</p> </dd> 
<dt>&quot;fabs&quot;</dt> 
<dd>This is identical to Perl's builtin abs() function for returning the absolute value of the numerical argument -- except that POSIX::fabs() must be provided with an explicit value (rather than relying on an implicit $_):  <pre>    $absolute_value = POSIX::fabs(3);    # good
    $absolute_value = POSIX::fabs();     # throws exception
    </pre> <p>See &quot;abs&quot; in perlfunc.</p> <p>This is identical to Perl's builtin cos() function for returning the cosine =item &quot;fclose&quot;</p> <p>Not implemented. Use method IO::Handle::close() instead, or see &quot;close&quot; in perlfunc.</p> </dd> 
<dt>&quot;fcntl&quot;</dt> 
<dd>This is identical to Perl's builtin fcntl() function, see &quot;fcntl&quot; in perlfunc.</dd> 
<dt>&quot;fdopen&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::new_from_fd() instead, or see &quot;open&quot; in perlfunc.</dd> 
<dt>&quot;feof&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::eof() instead, or see &quot;eof&quot; in perlfunc.</dd> 
<dt>&quot;ferror&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::error() instead.</dd> 
<dt>&quot;fflush&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::flush() instead. See also &quot;&quot;$OUTPUT_AUTOFLUSH&quot; in perlvar&quot;.</dd> 
<dt>&quot;fgetc&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::getc() instead, or see &quot;read&quot; in perlfunc.</dd> 
<dt>&quot;fgetpos&quot;</dt> 
<dd>Not implemented. Use method IO::Seekable::getpos() instead, or see &quot;seek&quot; in perlfunc.</dd> 
<dt>&quot;fgets&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::gets() instead. Similar to &lt;&gt;, also known as &quot;readline&quot; in perlfunc.</dd> 
<dt>&quot;fileno&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::fileno() instead, or see &quot;fileno&quot; in perlfunc.</dd> 
<dt>&quot;floor&quot;</dt> 
<dd>This is identical to the C function floor(), returning the largest integer value less than or equal to the numerical argument.</dd> 
<dt>&quot;fdim&quot;</dt> 
<dd>&quot;Positive difference&quot;, &quot;x - y&quot; if &quot;x &gt; y&quot;, zero otherwise [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;fegetround&quot;</dt> 
<dd>Returns the current floating point rounding mode, one of  <pre>  FE_TONEAREST FE_TOWARDZERO FE_UPWARD FE_DOWNWARD
    </pre> <p>&quot;FE_TONEAREST&quot; is like &quot;round&quot;, &quot;FE_TOWARDZERO&quot; is like &quot;trunc&quot; [C99]. Added in Perl v5.22.</p> </dd> 
<dt>&quot;fesetround&quot;</dt> 
<dd>Sets the floating point rounding mode, see &quot;fegetround&quot; [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;fma&quot;</dt> 
<dd>&quot;Fused multiply-add&quot;, &quot;x * y + z&quot;, possibly faster (and less lossy) than the explicit two operations [C99]. Added in Perl v5.22.  <pre> my $fused = POSIX::fma($x, $y, $z);
    </pre> </dd> 
<dt>&quot;fmax&quot;</dt> 
<dd>Maximum of &quot;x&quot; and &quot;y&quot;, except when either is &quot;NaN&quot;, returns the other [C99]. Added in Perl v5.22.  <pre> my $max = POSIX::fmax($x, $y);
    </pre> </dd> 
<dt>&quot;fmin&quot;</dt> 
<dd>Minimum of &quot;x&quot; and &quot;y&quot;, except when either is &quot;NaN&quot;, returns the other [C99]. Added in Perl v5.22.  <pre> my $min = POSIX::fmin($x, $y);
    </pre> </dd> 
<dt>&quot;fmod&quot;</dt> 
<dd>This is identical to the C function fmod().  <pre>        $r = fmod($x, $y);
    </pre> <p>It returns the remainder &quot;$r = $x - $n*$y&quot;, where &quot;$n = trunc($x/$y)&quot;. The $r has the same sign as $x and magnitude (absolute value) less than the magnitude of $y.</p> </dd> 
<dt>&quot;fopen&quot;</dt> 
<dd>Not implemented. Use method IO::File::open() instead, or see &quot;open&quot; in perlfunc.</dd> 
<dt>&quot;fork&quot;</dt> 
<dd>This is identical to Perl's builtin fork() function for duplicating the current process, see &quot;fork&quot; in perlfunc and perlfork if you are in Windows.</dd> 
<dt>&quot;fpathconf&quot;</dt> 
<dd>Retrieves the value of a configurable limit on a file or directory. This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;. <p>The following will determine the maximum length of the longest allowable pathname on the filesystem which holds <i>/var/foo</i>.</p>  <pre>        $fd = POSIX::open( &quot;/var/foo&quot;, &amp;POSIX::O_RDONLY );
        $path_max = POSIX::fpathconf($fd, &amp;POSIX::_PC_PATH_MAX);
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;fpclassify&quot;</dt> 
<dd>Returns one of  <pre>  FP_NORMAL FP_ZERO FP_SUBNORMAL FP_INFINITE FP_NAN
    </pre> <p>telling the class of the argument [C99]. &quot;FP_INFINITE&quot; is positive or negative infinity, &quot;FP_NAN&quot; is not-a-number. &quot;FP_SUBNORMAL&quot; means subnormal numbers (also known as denormals), very small numbers with low precision. &quot;FP_ZERO&quot; is zero. &quot;FP_NORMAL&quot; is all the rest. Added in Perl v5.22.</p> </dd> 
<dt>&quot;fprintf&quot;</dt> 
<dd>Not implemented. fprintf() is C-specific, see &quot;printf&quot; in perlfunc instead.</dd> 
<dt>&quot;fputc&quot;</dt> 
<dd>Not implemented. fputc() is C-specific, see &quot;print&quot; in perlfunc instead.</dd> 
<dt>&quot;fputs&quot;</dt> 
<dd>Not implemented. fputs() is C-specific, see &quot;print&quot; in perlfunc instead.</dd> 
<dt>&quot;fread&quot;</dt> 
<dd>Not implemented. fread() is C-specific, see &quot;read&quot; in perlfunc instead.</dd> 
<dt>&quot;free&quot;</dt> 
<dd>Not implemented. free() is C-specific. Perl does memory management transparently.</dd> 
<dt>&quot;freopen&quot;</dt> 
<dd>Not implemented. freopen() is C-specific, see &quot;open&quot; in perlfunc instead.</dd> 
<dt>&quot;frexp&quot;</dt> 
<dd>Return the mantissa and exponent of a floating-point number.  <pre>        ($mantissa, $exponent) = POSIX::frexp( 1.234e56 );
    </pre> </dd> 
<dt>&quot;fscanf&quot;</dt> 
<dd>Not implemented. fscanf() is C-specific, use &lt;&gt; and regular expressions instead.</dd> 
<dt>&quot;fseek&quot;</dt> 
<dd>Not implemented. Use method IO::Seekable::seek() instead, or see &quot;seek&quot; in perlfunc.</dd> 
<dt>&quot;fsetpos&quot;</dt> 
<dd>Not implemented. Use method IO::Seekable::setpos() instead, or seek &quot;seek&quot; in perlfunc.</dd> 
<dt>&quot;fstat&quot;</dt> 
<dd>Get file status. This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;. The data returned is identical to the data from Perl's builtin &quot;stat&quot; function.  <pre>        $fd = POSIX::open( &quot;foo&quot;, &amp;POSIX::O_RDONLY );
        @stats = POSIX::fstat( $fd );
    </pre> </dd> 
<dt>&quot;fsync&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::sync() instead.</dd> 
<dt>&quot;ftell&quot;</dt> 
<dd>Not implemented. Use method IO::Seekable::tell() instead, or see &quot;tell&quot; in perlfunc.</dd> 
<dt>&quot;fwrite&quot;</dt> 
<dd>Not implemented. fwrite() is C-specific, see &quot;print&quot; in perlfunc instead.</dd> 
<dt>&quot;getc&quot;</dt> 
<dd>This is identical to Perl's builtin getc() function, see &quot;getc&quot; in perlfunc.</dd> 
<dt>&quot;getchar&quot;</dt> 
<dd>Returns one character from STDIN. Identical to Perl's getc(), see &quot;getc&quot; in perlfunc.</dd> 
<dt>&quot;getcwd&quot;</dt> 
<dd>Returns the name of the current working directory. See also Cwd.</dd> 
<dt>&quot;getegid&quot;</dt> 
<dd>Returns the effective group identifier. Similar to Perl' s builtin variable $(, see &quot;$EGID&quot; in perlvar.</dd> 
<dt>&quot;getenv&quot;</dt> 
<dd>Returns the value of the specified environment variable. The same information is available through the %ENV array.</dd> 
<dt>&quot;geteuid&quot;</dt> 
<dd>Returns the effective user identifier. Identical to Perl's builtin $&gt; variable, see &quot;$EUID&quot; in perlvar.</dd> 
<dt>&quot;getgid&quot;</dt> 
<dd>Returns the user's real group identifier. Similar to Perl's builtin variable $), see &quot;$GID&quot; in perlvar.</dd> 
<dt>&quot;getgrgid&quot;</dt> 
<dd>This is identical to Perl's builtin getgrgid() function for returning group entries by group identifiers, see &quot;getgrgid&quot; in perlfunc.</dd> 
<dt>&quot;getgrnam&quot;</dt> 
<dd>This is identical to Perl's builtin getgrnam() function for returning group entries by group names, see &quot;getgrnam&quot; in perlfunc.</dd> 
<dt>&quot;getgroups&quot;</dt> 
<dd>Returns the ids of the user's supplementary groups. Similar to Perl's builtin variable $), see &quot;$GID&quot; in perlvar.</dd> 
<dt>&quot;getlogin&quot;</dt> 
<dd>This is identical to Perl's builtin getlogin() function for returning the user name associated with the current session, see &quot;getlogin&quot; in perlfunc.</dd> 
<dt>&quot;getpayload&quot;</dt> 
<dd> <pre>        use POSIX ':nan_payload';
        getpayload($var)
    </pre> <p>Returns the &quot;NaN&quot; payload. Added in Perl v5.24.</p> <p>Note the API instability warning in &quot;setpayload&quot;.</p> <p>See &quot;nan&quot; for more discussion about &quot;NaN&quot;.</p> </dd> 
<dt>&quot;getpgrp&quot;</dt> 
<dd>This is identical to Perl's builtin getpgrp() function for returning the process group identifier of the current process, see &quot;getpgrp&quot; in perlfunc.</dd> 
<dt>&quot;getpid&quot;</dt> 
<dd>Returns the process identifier. Identical to Perl's builtin variable $$, see &quot;$PID&quot; in perlvar.</dd> 
<dt>&quot;getppid&quot;</dt> 
<dd>This is identical to Perl's builtin getppid() function for returning the process identifier of the parent process of the current process , see &quot;getppid&quot; in perlfunc.</dd> 
<dt>&quot;getpwnam&quot;</dt> 
<dd>This is identical to Perl's builtin getpwnam() function for returning user entries by user names, see &quot;getpwnam&quot; in perlfunc.</dd> 
<dt>&quot;getpwuid&quot;</dt> 
<dd>This is identical to Perl's builtin getpwuid() function for returning user entries by user identifiers, see &quot;getpwuid&quot; in perlfunc.</dd> 
<dt>&quot;gets&quot;</dt> 
<dd>Returns one line from &quot;STDIN&quot;, similar to &lt;&gt;, also known as the readline() function, see &quot;readline&quot; in perlfunc. <p><b>NOTE</b>: if you have C programs that still use gets(), be very afraid. The gets() function is a source of endless grief because it has no buffer overrun checks. It should <b>never</b> be used. The fgets() function should be preferred instead.</p> </dd> 
<dt>&quot;getuid&quot;</dt> 
<dd>Returns the user's identifier. Identical to Perl's builtin $&lt; variable, see &quot;$UID&quot; in perlvar.</dd> 
<dt>&quot;gmtime&quot;</dt> 
<dd>This is identical to Perl's builtin gmtime() function for converting seconds since the epoch to a date in Greenwich Mean Time, see &quot;gmtime&quot; in perlfunc.</dd> 
<dt>&quot;hypot&quot;</dt> 
<dd>Equivalent to &quot;sqrt(x * x + y * y)&quot; except more stable on very large or very small arguments [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;ilogb&quot;</dt> 
<dd>Integer binary logarithm [C99]. Added in Perl v5.22. <p>For example ilogb(20) is 4, as an integer.</p> <p>See also &quot;logb&quot;.</p> </dd> 
<dt>&quot;Inf&quot;</dt> 
<dd>The infinity as a constant:  <pre>   use POSIX qw(Inf);
   my $pos_inf = +Inf;  # Or just Inf.
   my $neg_inf = -Inf;
    </pre> <p>See also &quot;isinf&quot;, and &quot;fpclassify&quot;.</p> </dd> 
<dt>&quot;isalnum&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:alnum:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isalpha&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:alpha:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isatty&quot;</dt> 
<dd>Returns a boolean indicating whether the specified filehandle is connected to a tty. Similar to the &quot;-t&quot; operator, see &quot;-X&quot; in perlfunc.</dd> 
<dt>&quot;iscntrl&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:cntrl:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isdigit&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:digit:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isfinite&quot;</dt> 
<dd>Returns true if the argument is a finite number (that is, not an infinity, or the not-a-number) [C99]. Added in Perl v5.22. <p>See also &quot;isinf&quot;, &quot;isnan&quot;, and &quot;fpclassify&quot;.</p> </dd> 
<dt>&quot;isgraph&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:graph:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isgreater&quot;</dt> 
<dd>(Also &quot;isgreaterequal&quot;, &quot;isless&quot;, &quot;islessequal&quot;, &quot;islessgreater&quot;, &quot;isunordered&quot;) <p>Floating point comparisons which handle the &quot;NaN&quot; [C99]. Added in Perl v5.22.</p> </dd> 
<dt>&quot;isinf&quot;</dt> 
<dd>Returns true if the argument is an infinity (positive or negative) [C99]. Added in Perl v5.22. <p>See also &quot;Inf&quot;, &quot;isnan&quot;, &quot;isfinite&quot;, and &quot;fpclassify&quot;.</p> </dd> 
<dt>&quot;islower&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:lower:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isnan&quot;</dt> 
<dd>Returns true if the argument is &quot;NaN&quot; (not-a-number) [C99]. Added in Perl v5.22. <p>Note that you can also test for &quot;&quot;NaN&quot;-ness&quot; with equality operators (&quot;==&quot; or &quot;!=&quot;), as in</p>  <pre>    print &quot;x is not a NaN\n&quot; if $x == $x;
    </pre> <p>since the &quot;NaN&quot; is not equal to anything, <b>including itself</b>.</p> <p>See also &quot;nan&quot;, &quot;NaN&quot;, &quot;isinf&quot;, and &quot;fpclassify&quot;.</p> </dd> 
<dt>&quot;isnormal&quot;</dt> 
<dd>Returns true if the argument is normal (that is, not a subnormal/denormal, and not an infinity, or a not-a-number) [C99]. Added in Perl v5.22. <p>See also &quot;isfinite&quot;, and &quot;fpclassify&quot;.</p> </dd> 
<dt>&quot;isprint&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:print:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;ispunct&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:punct:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;issignaling&quot;</dt> 
<dd> <pre>        use POSIX ':nan_payload';
        issignaling($var, $payload)
    </pre> <p>Return true if the argument is a <i>signaling</i> NaN. Added in Perl v5.24.</p> <p>Note the API instability warning in &quot;setpayload&quot;.</p> <p>See &quot;nan&quot; for more discussion about &quot;NaN&quot;.</p> </dd> 
<dt>&quot;isspace&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:space:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isupper&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:upper:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;isxdigit&quot;</dt> 
<dd>This function has been removed as of Perl v5.24. It was very similar to matching against &quot;qr/ ^ [[:xdigit:]]+ $ /x&quot;, which you should convert to use instead. See &quot;POSIX Character Classes&quot; in perlrecharclass.</dd> 
<dt>&quot;j0&quot;</dt> 
 
<dt>&quot;j1&quot;</dt> 
 
<dt>&quot;jn&quot;</dt> 
 
<dt>&quot;y0&quot;</dt> 
 
<dt>&quot;y1&quot;</dt> 
 
<dt>&quot;yn&quot;</dt> 
<dd>The Bessel function of the first kind of the order zero.</dd> 
<dt>&quot;kill&quot;</dt> 
<dd>This is identical to Perl's builtin kill() function for sending signals to processes (often to terminate them), see &quot;kill&quot; in perlfunc.</dd> 
<dt>&quot;labs&quot;</dt> 
<dd>Not implemented. (For returning absolute values of long integers.) labs() is C-specific, see &quot;abs&quot; in perlfunc instead.</dd> 
<dt>&quot;lchown&quot;</dt> 
<dd>This is identical to the C function, except the order of arguments is consistent with Perl's builtin chown() with the added restriction of only one path, not a list of paths. Does the same thing as the chown() function but changes the owner of a symbolic link instead of the file the symbolic link points to.  <pre> POSIX::lchown($uid, $gid, $file_path);
    </pre> </dd> 
<dt>&quot;ldexp&quot;</dt> 
<dd>This is identical to the C function ldexp() for multiplying floating point numbers with powers of two.  <pre>        $x_quadrupled = POSIX::ldexp($x, 2);
    </pre> </dd> 
<dt>&quot;ldiv&quot;</dt> 
<dd>Not implemented. (For computing dividends of long integers.) ldiv() is C-specific, use &quot;/&quot; and int() instead.</dd> 
<dt>&quot;lgamma&quot;</dt> 
<dd>The logarithm of the Gamma function [C99]. Added in Perl v5.22. <p>See also &quot;tgamma&quot;.</p> </dd> 
<dt>&quot;log1p&quot;</dt> 
<dd>Equivalent to &quot;log(1 + x)&quot;, but more stable results for small argument values [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;log2&quot;</dt> 
<dd>Logarithm base two [C99]. Added in Perl v5.22. <p>See also &quot;expm1&quot;.</p> </dd> 
<dt>&quot;logb&quot;</dt> 
<dd>Integer binary logarithm [C99]. Added in Perl v5.22. <p>For example logb(20) is 4, as a floating point number.</p> <p>See also &quot;ilogb&quot;.</p> </dd> 
<dt>&quot;link&quot;</dt> 
<dd>This is identical to Perl's builtin link() function for creating hard links into files, see &quot;link&quot; in perlfunc.</dd> 
<dt>&quot;localeconv&quot;</dt> 
<dd>Get numeric formatting information. Returns a reference to a hash containing the formatting values of the locale that currently underlies the program, regardless of whether or not it is called from within the scope of a &quot;use locale&quot;. Users of this function should also read perllocale, which provides a comprehensive discussion of Perl locale handling, including a section devoted to this function. Prior to Perl 5.28, or when operating in a non thread-safe environment, it should not be used in a threaded application unless it's certain that the underlying locale is C or POSIX. This is because it otherwise changes the locale, which globally affects all threads simultaneously. Windows platforms starting with Visual Studio 2005 are mostly thread-safe, but use of this function in those prior to Visual Studio 2015 can have a race with a thread that has called &quot;switch_to_global_locale&quot; in perlapi. <p>Here is how to query the database for the <b>de</b> (Deutsch or German) locale.</p>  <pre>        my $loc = POSIX::setlocale( &amp;POSIX::LC_ALL, &quot;de&quot; );
        print &quot;Locale: \&quot;$loc\&quot;\n&quot;;
        my $lconv = POSIX::localeconv();
        foreach my $property (qw(
                decimal_point
                thousands_sep
                grouping
                int_curr_symbol
                currency_symbol
                mon_decimal_point
                mon_thousands_sep
                mon_grouping
                positive_sign
                negative_sign
                int_frac_digits
                frac_digits
                p_cs_precedes
                p_sep_by_space
                n_cs_precedes
                n_sep_by_space
                p_sign_posn
                n_sign_posn
                int_p_cs_precedes
                int_p_sep_by_space
                int_n_cs_precedes
                int_n_sep_by_space
                int_p_sign_posn
                int_n_sign_posn
        ))
        {
                printf qq(%s: &quot;%s&quot;,\n),
                        $property, $lconv-&gt;{$property};
        }
    </pre> <p>The members whose names begin with &quot;int_p_&quot; and &quot;int_n_&quot; were added by POSIX.1-2008 and are only available on systems that support them.</p> <p>A value of -1 returned for numeric entries indicates that the field is not applicable to the locale. This is rare except in the C and related locales, which don't have most monetary values defined. It can also happen, quirkily, in fields that are otherwise boolean to indicate that the value is kind of neither true nor false. This happens in &quot;p_cs_precedes&quot; and &quot;int_p_cs_precedes&quot; when the currency symbol neither precedes nor succeeds a positive value but is infixed, by replacing the radix character.</p> <p>Prior to Perl v5.37.7, empty string fields and numeric fields with value -1 were omitted from the returned hash.</p> </dd> 
<dt>&quot;localtime&quot;</dt> 
<dd>This is identical to Perl's builtin localtime() function for converting seconds since the epoch to a date see &quot;localtime&quot; in perlfunc except that POSIX::localtime() must be provided an explicit value (rather than relying on an implicit $_):  <pre>    @localtime = POSIX::localtime(time);    # good
    @localtime = localtime();               # good
    @localtime = POSIX::localtime();        # throws exception
    </pre> </dd> 
<dt>&quot;log&quot;</dt> 
<dd>This is identical to Perl's builtin log() function for returning the natural (<i>e</i>-based) logarithm of the numerical argument -- except that POSIX::log() must be provided with an explicit value (rather than relying on an implicit $_):  <pre>    $log = POSIX::log(3);    # good
    $log = POSIX::log();     # throws exception
    </pre> <p>See &quot;log&quot; in perlfunc.</p> </dd> 
<dt>&quot;log10&quot;</dt> 
<dd>This is identical to the C function log10(), returning the 10-base logarithm of the numerical argument. You can also use  <pre>    sub log10 { log($_[0]) / log(10) }
    </pre> <p>or</p>  <pre>    sub log10 { log($_[0]) / 2.30258509299405 }
    </pre> <p>or</p>  <pre>    sub log10 { log($_[0]) * 0.434294481903252 }
    </pre> </dd> 
<dt>&quot;longjmp&quot;</dt> 
<dd>Not implemented. longjmp() is C-specific: use &quot;die&quot; in perlfunc instead.</dd> 
<dt>&quot;lseek&quot;</dt> 
<dd>Move the file's read/write position. This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;.  <pre>        $fd = POSIX::open( &quot;foo&quot;, &amp;POSIX::O_RDONLY );
        $off_t = POSIX::lseek( $fd, 0, &amp;POSIX::SEEK_SET );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;lrint&quot;</dt> 
<dd>Depending on the current floating point rounding mode, rounds the argument either toward nearest (like &quot;round&quot;), toward zero (like &quot;trunc&quot;), downward (toward negative infinity), or upward (toward positive infinity) [C99]. Added in Perl v5.22. <p>For the rounding mode, see &quot;fegetround&quot;.</p> </dd> 
<dt>&quot;lround&quot;</dt> 
<dd>Like &quot;round&quot;, but as integer, as opposed to floating point [C99]. Added in Perl v5.22. <p>See also &quot;ceil&quot;, &quot;floor&quot;, &quot;trunc&quot;.</p> <p>Owing to an oversight, this is not currently exported by default, or as part of the &quot;:math_h_c99&quot; export tag; importing it must therefore be done by explicit name.</p> </dd> 
<dt>&quot;malloc&quot;</dt> 
<dd>Not implemented. malloc() is C-specific. Perl does memory management transparently.</dd> 
<dt>&quot;mblen&quot;</dt> 
<dd>This is the same as the C function mblen() on unthreaded perls. On threaded perls, it transparently (almost) substitutes the more thread-safe &quot;<b><a href="/docs/linux/man/3-mbrlen/">mbrlen</a></b>(3)&quot;, if available, instead of &quot;mblen&quot;. <p>Core Perl does not have any support for wide and multibyte locales, except Unicode UTF-8 locales. This function, in conjunction with &quot;mbtowc&quot; and &quot;wctomb&quot; may be used to roll your own decoding/encoding of other types of multi-byte locales.</p> <p>Use &quot;undef&quot; as the first parameter to this function to get the effect of passing NULL as the first parameter to &quot;mblen&quot;. This resets any shift state to its initial value. The return value is undefined if &quot;mbrlen&quot; was substituted, so you should never rely on it.</p> <p>When the first parameter is a scalar containing a value that either is a PV string or can be forced into one, the return value is the number of bytes occupied by the first character of that string; or 0 if that first character is the wide NUL character; or negative if there is an error. This is based on the locale that currently underlies the program, regardless of whether or not the function is called from Perl code that is within the scope of &quot;use locale&quot;. Perl makes no attempt at hiding from your code any differences in the &quot;errno&quot; setting between &quot;mblen&quot; and &quot;mbrlen&quot;. It does set &quot;errno&quot; to 0 before calling them.</p> <p>The optional second parameter is ignored if it is larger than the actual length of the first parameter string.</p> </dd> 
<dt>&quot;mbtowc&quot;</dt> 
<dd>This is the same as the C function mbtowc() on unthreaded perls. On threaded perls, it transparently (almost) substitutes the more thread-safe &quot;<b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3)&quot;, if available, instead of &quot;mbtowc&quot;. <p>Core Perl does not have any support for wide and multibyte locales, except Unicode UTF-8 locales. This function, in conjunction with &quot;mblen&quot; and &quot;wctomb&quot; may be used to roll your own decoding/encoding of other types of multi-byte locales.</p> <p>The first parameter is a scalar into which, upon success, the wide character represented by the multi-byte string contained in the second parameter is stored. The optional third parameter is ignored if it is larger than the actual length of the second parameter string.</p> <p>Use &quot;undef&quot; as the second parameter to this function to get the effect of passing NULL as the second parameter to &quot;mbtowc&quot;. This ignores the first parameter, and resets any shift state to its initial value. The return value is undefined if &quot;mbrtowc&quot; was substituted, so you should never rely on it.</p> <p>When the second parameter is a scalar containing a value that either is a PV string or can be forced into one, the return value is the number of bytes occupied by the first character of that string; or 0 if that first character is the wide NUL character; or negative if there is an error. This is based on the locale that currently underlies the program, regardless of whether or not the function is called from Perl code that is within the scope of &quot;use locale&quot;. Perl makes no attempt at hiding from your code any differences in the &quot;errno&quot; setting between &quot;mbtowc&quot; and &quot;mbrtowc&quot;. It does set &quot;errno&quot; to 0 before calling them.</p> </dd> 
<dt>&quot;memchr&quot;</dt> 
<dd>Not implemented. memchr() is C-specific, see &quot;index&quot; in perlfunc instead.</dd> 
<dt>&quot;memcmp&quot;</dt> 
<dd>Not implemented. memcmp() is C-specific, use &quot;eq&quot; instead, see perlop.</dd> 
<dt>&quot;memcpy&quot;</dt> 
<dd>Not implemented. memcpy() is C-specific, use &quot;=&quot;, see perlop, or see &quot;substr&quot; in perlfunc.</dd> 
<dt>&quot;memmove&quot;</dt> 
<dd>Not implemented. memmove() is C-specific, use &quot;=&quot;, see perlop, or see &quot;substr&quot; in perlfunc.</dd> 
<dt>&quot;memset&quot;</dt> 
<dd>Not implemented. memset() is C-specific, use &quot;x&quot; instead, see perlop.</dd> 
<dt>&quot;mkdir&quot;</dt> 
<dd>This is identical to Perl's builtin mkdir() function for creating directories, see &quot;mkdir&quot; in perlfunc.</dd> 
<dt>&quot;mkfifo&quot;</dt> 
<dd>This is similar to the C function mkfifo() for creating FIFO special files.  <pre>        if (mkfifo($path, $mode)) { ....
    </pre> <p>Returns &quot;undef&quot; on failure. The $mode is similar to the mode of mkdir(), see &quot;mkdir&quot; in perlfunc, though for &quot;mkfifo&quot; you <b>must</b> specify the $mode.</p> </dd> 
<dt>&quot;mktime&quot;</dt> 
<dd>Convert date/time info to a calendar time. <p>Synopsis:</p>  <pre>        mktime(sec, min, hour, mday, mon, year, wday = 0,
               yday = 0, isdst = -1)
    </pre> <p>The month (&quot;mon&quot;), weekday (&quot;wday&quot;), and yearday (&quot;yday&quot;) begin at zero, <i>i.e.</i>, January is 0, not 1; Sunday is 0, not 1; January 1st is 0, not 1. The year (&quot;year&quot;) is given in years since 1900; <i>i.e.</i>, the year 1995 is 95; the year 2001 is 101. Consult your system's mktime() manpage for details about these and the other arguments.</p> <p>Calendar time for December 12, 1995, at 10:30 am.</p>  <pre>        $time_t = POSIX::mktime( 0, 30, 10, 12, 11, 95 );
        print &quot;Date = &quot;, POSIX::ctime($time_t);
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;modf&quot;</dt> 
<dd>Return the integral and fractional parts of a floating-point number.  <pre>        ($fractional, $integral) = POSIX::modf( 3.14 );
    </pre> <p>See also &quot;round&quot;.</p> </dd> 
<dt>&quot;NaN&quot;</dt> 
<dd>The not-a-number as a constant:  <pre>   use POSIX qw(NaN);
   my $nan = NaN;
    </pre> <p>See also &quot;nan&quot;, &quot;/isnan&quot;, and &quot;fpclassify&quot;.</p> </dd> 
<dt>&quot;nan&quot;</dt> 
<dd> <pre>   my $nan = nan();
    </pre> <p>Returns &quot;NaN&quot;, not-a-number [C99]. Added in Perl v5.22.</p> <p>The returned NaN is always a <i>quiet</i> NaN, as opposed to <i>signaling</i>.</p> <p>With an argument, can be used to generate a NaN with <i>payload</i>. The argument is first interpreted as a floating point number, but then any fractional parts are truncated (towards zero), and the value is interpreted as an unsigned integer. The bits of this integer are stored in the unused bits of the NaN.</p> <p>The result has a dual nature: it is a NaN, but it also carries the integer inside it. The integer can be retrieved with &quot;getpayload&quot;. Note, though, that the payload is not propagated, not even on copies, and definitely not in arithmetic operations.</p> <p>How many bits fit in the NaN depends on what kind of floating points are being used, but on the most common platforms (64-bit IEEE 754, or the x86 80-bit long doubles) there are 51 and 61 bits available, respectively. (There would be 52 and 62, but the quiet/signaling bit of NaNs takes away one.) However, because of the floating-point-to- integer-and-back conversions, please test carefully whether you get back what you put in. If your integers are only 32 bits wide, you probably should not rely on more than 32 bits of payload.</p> <p>Whether a &quot;signaling&quot; NaN is in any way different from a &quot;quiet&quot; NaN, depends on the platform. Also note that the payload of the default NaN (no argument to <b>nan()</b>) is not necessarily zero, use &quot;setpayload&quot; to explicitly set the payload. On some platforms like the 32-bit x86, (unless using the 80-bit long doubles) the signaling bit is not supported at all.</p> <p>See also &quot;isnan&quot;, &quot;NaN&quot;, &quot;setpayload&quot; and &quot;issignaling&quot;.</p> </dd> 
<dt>&quot;nearbyint&quot;</dt> 
<dd>Returns the nearest integer to the argument, according to the current rounding mode (see &quot;fegetround&quot;) [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;nextafter&quot;</dt> 
<dd>Returns the next representable floating point number after &quot;x&quot; in the direction of &quot;y&quot; [C99]. Added in Perl v5.22.  <pre> my $nextafter = POSIX::nextafter($x, $y);
    </pre> <p>Like &quot;nexttoward&quot;, but potentially less accurate.</p> </dd> 
<dt>&quot;nexttoward&quot;</dt> 
<dd>Returns the next representable floating point number after &quot;x&quot; in the direction of &quot;y&quot; [C99]. Added in Perl v5.22.  <pre> my $nexttoward = POSIX::nexttoward($x, $y);
    </pre> <p>Like &quot;nextafter&quot;, but potentially more accurate.</p> </dd> 
<dt>&quot;nice&quot;</dt> 
<dd>This is similar to the C function nice(), for changing the scheduling preference of the current process. Positive arguments mean a more polite process, negative values a more needy process. Normal (non-root) user processes can only change towards being more polite. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;offsetof&quot;</dt> 
<dd>Not implemented. offsetof() is C-specific, you probably want to see &quot;pack&quot; in perlfunc instead.</dd> 
<dt>&quot;open&quot;</dt> 
<dd>Open a file for reading for writing. This returns file descriptors, not Perl filehandles. Use &quot;POSIX::close&quot; to close the file. <p>Open a file read-only with mode 0666.</p>  <pre>        $fd = POSIX::open( &quot;foo&quot; );
    </pre> <p>Open a file for read and write.</p>  <pre>        $fd = POSIX::open( &quot;foo&quot;, &amp;POSIX::O_RDWR );
    </pre> <p>Open a file for write, with truncation.</p>  <pre>        $fd = POSIX::open(
                &quot;foo&quot;, &amp;POSIX::O_WRONLY | &amp;POSIX::O_TRUNC
        );
    </pre> <p>Create a new file with mode 0640. Set up the file for writing.</p>  <pre>        $fd = POSIX::open(
                &quot;foo&quot;, &amp;POSIX::O_CREAT | &amp;POSIX::O_WRONLY, 0640
        );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> <p>See also &quot;sysopen&quot; in perlfunc.</p> </dd> 
<dt>&quot;opendir&quot;</dt> 
<dd>Open a directory for reading.  <pre>        $dir = POSIX::opendir( &quot;/var&quot; );
        @files = POSIX::readdir( $dir );
        POSIX::closedir( $dir );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;pathconf&quot;</dt> 
<dd>Retrieves the value of a configurable limit on a file or directory. <p>The following will determine the maximum length of the longest allowable pathname on the filesystem which holds &quot;/var&quot;.</p>  <pre>        $path_max = POSIX::pathconf( &quot;/var&quot;,
                                      &amp;POSIX::_PC_PATH_MAX );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;pause&quot;</dt> 
<dd>This is similar to the C function pause(), which suspends the execution of the current process until a signal is received. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;perror&quot;</dt> 
<dd>This is identical to the C function perror(), which outputs to the standard error stream the specified message followed by &quot;: &quot; and the current error string. Use the warn() function and the $! variable instead, see &quot;warn&quot; in perlfunc and &quot;$ERRNO&quot; in perlvar.</dd> 
<dt>&quot;pipe&quot;</dt> 
<dd>Create an interprocess channel. This returns file descriptors like those returned by &quot;POSIX::open&quot;.  <pre>        my ($read, $write) = POSIX::pipe();
        POSIX::write( $write, &quot;hello&quot;, 5 );
        POSIX::read( $read, $buf, 5 );
    </pre> <p>See also &quot;pipe&quot; in perlfunc.</p> </dd> 
<dt>&quot;pow&quot;</dt> 
<dd>Computes $x raised to the power $exponent.  <pre>        $ret = POSIX::pow( $x, $exponent );
    </pre> <p>You can also use the &quot;**&quot; operator, see perlop.</p> </dd> 
<dt>&quot;printf&quot;</dt> 
<dd>Formats and prints the specified arguments to &quot;STDOUT&quot;. See also &quot;printf&quot; in perlfunc.</dd> 
<dt>&quot;putc&quot;</dt> 
<dd>Not implemented. putc() is C-specific, see &quot;print&quot; in perlfunc instead.</dd> 
<dt>&quot;putchar&quot;</dt> 
<dd>Not implemented. putchar() is C-specific, see &quot;print&quot; in perlfunc instead.</dd> 
<dt>&quot;puts&quot;</dt> 
<dd>Not implemented. puts() is C-specific, see &quot;print&quot; in perlfunc instead.</dd> 
<dt>&quot;qsort&quot;</dt> 
<dd>Not implemented. qsort() is C-specific, see &quot;sort&quot; in perlfunc instead.</dd> 
<dt>&quot;raise&quot;</dt> 
<dd>Sends the specified signal to the current process. See also &quot;kill&quot; in perlfunc and the $$ in &quot;$PID&quot; in perlvar.</dd> 
<dt>&quot;rand&quot;</dt> 
<dd>Not implemented. rand() is non-portable, see &quot;rand&quot; in perlfunc instead.</dd> 
<dt>&quot;read&quot;</dt> 
<dd>Read from a file. This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;. If the buffer $buf is not large enough for the read then Perl will extend it to make room for the request.  <pre>        $fd = POSIX::open( &quot;foo&quot;, &amp;POSIX::O_RDONLY );
        $bytes = POSIX::read( $fd, $buf, 3 );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> <p>See also &quot;sysread&quot; in perlfunc.</p> </dd> 
<dt>&quot;readdir&quot;</dt> 
<dd>This is identical to Perl's builtin readdir() function for reading directory entries, see &quot;readdir&quot; in perlfunc.</dd> 
<dt>&quot;realloc&quot;</dt> 
<dd>Not implemented. realloc() is C-specific. Perl does memory management transparently.</dd> 
<dt>&quot;remainder&quot;</dt> 
<dd>Given &quot;x&quot; and &quot;y&quot;, returns the value &quot;x - n*y&quot;, where &quot;n&quot; is the integer closest to &quot;x&quot;/&quot;y&quot; [C99]. Added in Perl v5.22.  <pre> my $remainder = POSIX::remainder($x, $y)
    </pre> <p>See also &quot;remquo&quot;.</p> </dd> 
<dt>&quot;remove&quot;</dt> 
<dd>Deletes a name from the filesystem. Calls &quot;unlink&quot; in perlfunc for files and &quot;rmdir&quot; in perlfunc for directories.</dd> 
<dt>&quot;remquo&quot;</dt> 
<dd>Like &quot;remainder&quot; but also returns the low-order bits of the quotient (n) [C99]. Added in Perl v5.22. <p>(This is quite esoteric interface, mainly used to implement numerical algorithms.)</p> </dd> 
<dt>&quot;rename&quot;</dt> 
<dd>This is identical to Perl's builtin rename() function for renaming files, see &quot;rename&quot; in perlfunc.</dd> 
<dt>&quot;rewind&quot;</dt> 
<dd>Seeks to the beginning of the file.</dd> 
<dt>&quot;rewinddir&quot;</dt> 
<dd>This is identical to Perl's builtin rewinddir() function for rewinding directory entry streams, see &quot;rewinddir&quot; in perlfunc.</dd> 
<dt>&quot;rint&quot;</dt> 
<dd>Identical to &quot;lrint&quot;.</dd> 
<dt>&quot;rmdir&quot;</dt> 
<dd>This is identical to Perl's builtin rmdir() function for removing (empty) directories, see &quot;rmdir&quot; in perlfunc.</dd> 
<dt>&quot;round&quot;</dt> 
<dd>Returns the integer (but still as floating point) nearest to the argument [C99]. Added in Perl v5.22. <p>See also &quot;ceil&quot;, &quot;floor&quot;, &quot;lround&quot;, &quot;modf&quot;, and &quot;trunc&quot;.</p> </dd> 
<dt>&quot;scalbn&quot;</dt> 
<dd>Returns &quot;x * 2**y&quot; [C99]. Added in Perl v5.22. <p>See also &quot;frexp&quot; and &quot;ldexp&quot;.</p> </dd> 
<dt>&quot;scanf&quot;</dt> 
<dd>Not implemented. scanf() is C-specific, use &lt;&gt; and regular expressions instead, see perlre.</dd> 
<dt>&quot;setgid&quot;</dt> 
<dd>Sets the real group identifier and the effective group identifier for this process. Similar to assigning a value to the Perl's builtin $) variable, see &quot;$EGID&quot; in perlvar, except that the latter will change only the real user identifier, and that the <b>setgid()</b> uses only a single numeric argument, as opposed to a space-separated list of numbers.</dd> 
<dt>&quot;setjmp&quot;</dt> 
<dd>Not implemented. setjmp() is C-specific: use &quot;eval {}&quot; instead, see &quot;eval&quot; in perlfunc.</dd> 
<dt>&quot;setlocale&quot;</dt> 
<dd>WARNING! Prior to Perl 5.28 or on a system that does not support thread-safe locale operations, do NOT use this function in a thread. The locale will change in all other threads at the same time, and should your thread get paused by the operating system, and another started, that thread will not have the locale it is expecting. On some platforms, there can be a race leading to segfaults if two threads call this function nearly simultaneously. This warning does not apply on unthreaded builds, or on perls where &quot;${^SAFE_LOCALES}&quot; exists and is non-zero; namely Perl 5.28 and later compiled to be locale-thread-safe. <p>This function modifies and queries the program's underlying locale. Users of this function should read perllocale, whch provides a comprehensive discussion of Perl locale handling, knowledge of which is necessary to properly use this function. It contains a section devoted to this function. The discussion here is merely a summary reference for setlocale(). Note that Perl itself is almost entirely unaffected by the locale except within the scope of &quot;use locale&quot;. (Exceptions are listed in &quot;Not within the scope of &quot;use locale&quot;&quot; in perllocale, and locale-dependent functions within the POSIX module ARE always affected by the current locale.)</p> <p>The following examples assume</p>  <pre>        use POSIX qw(setlocale LC_ALL LC_CTYPE);
    </pre> <p>has been issued.</p> <p>The following will set the traditional UNIX system locale behavior (the second argument &quot;C&quot;).</p>  <pre>        $loc = setlocale( LC_ALL, &quot;C&quot; );
    </pre> <p>The following will query the current &quot;LC_CTYPE&quot; category. (No second argument means 'query'.)</p>  <pre>        $loc = setlocale( LC_CTYPE );
    </pre> <p>The following will set the &quot;LC_CTYPE&quot; behaviour according to the locale environment variables (the second argument &quot;&quot;). Please see your system's <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3) documentation for the locale environment variables' meaning or consult perllocale.</p>  <pre>        $loc = setlocale( LC_CTYPE, &quot;&quot; );
    </pre> <p>The following will set the &quot;LC_COLLATE&quot; behaviour to Argentinian Spanish. <b>NOTE</b>: The naming and availability of locales depends on your operating system. Please consult perllocale for how to find out which locales are available in your system.</p>  <pre>        $loc = setlocale( LC_COLLATE, &quot;es_AR.ISO8859-1&quot; );
    </pre> </dd> 
<dt>&quot;setpayload&quot;</dt> 
<dd> <pre>        use POSIX ':nan_payload';
        setpayload($var, $payload);
    </pre> <p>Sets the &quot;NaN&quot; payload of var. Added in Perl v5.24.</p> <p>NOTE: the NaN payload APIs are based on the latest (as of June 2015) proposed ISO C interfaces, but they are not yet a standard. Things may change.</p> <p>See &quot;nan&quot; for more discussion about &quot;NaN&quot;.</p> <p>See also &quot;setpayloadsig&quot;, &quot;isnan&quot;, &quot;getpayload&quot;, and &quot;issignaling&quot;.</p> </dd> 
<dt>&quot;setpayloadsig&quot;</dt> 
<dd> <pre>        use POSIX ':nan_payload';
        setpayloadsig($var, $payload);
    </pre> <p>Like &quot;setpayload&quot; but also makes the NaN <i>signaling</i>. Added in Perl v5.24.</p> <p>Depending on the platform the NaN may or may not behave differently.</p> <p>Note the API instability warning in &quot;setpayload&quot;.</p> <p>Note that because how the floating point formats work out, on the most common platforms signaling payload of zero is best avoided, since it might end up being identical to &quot;+Inf&quot;.</p> <p>See also &quot;nan&quot;, &quot;isnan&quot;, &quot;getpayload&quot;, and &quot;issignaling&quot;.</p> </dd> 
<dt>&quot;setpgid&quot;</dt> 
<dd>This is similar to the C function setpgid() for setting the process group identifier of the current process. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;setsid&quot;</dt> 
<dd>This is identical to the C function setsid() for setting the session identifier of the current process.</dd> 
<dt>&quot;setuid&quot;</dt> 
<dd>Sets the real user identifier and the effective user identifier for this process. Similar to assigning a value to the Perl's builtin $&lt; variable, see &quot;$UID&quot; in perlvar, except that the latter will change only the real user identifier.</dd> 
<dt>&quot;sigaction&quot;</dt> 
<dd>Detailed signal management. This uses &quot;POSIX::SigAction&quot; objects for the &quot;action&quot; and &quot;oldaction&quot; arguments (the oldaction can also be just a hash reference). Consult your system's &quot;sigaction&quot; manpage for details, see also &quot;POSIX::SigRt&quot;. <p>Synopsis:</p>  <pre>        sigaction(signal, action, oldaction = 0)
    </pre> <p>Returns &quot;undef&quot; on failure. The &quot;signal&quot; must be a number (like &quot;SIGHUP&quot;), not a string (like &quot;SIGHUP&quot;), though Perl does try hard to understand you.</p> <p>If you use the &quot;SA_SIGINFO&quot; flag, the signal handler will in addition to the first argument, the signal name, also receive a second argument, a hash reference, inside which are the following keys with the following semantics, as defined by POSIX/SUSv3:</p>  <pre>    signo       the signal number
    errno       the error number
    code        if this is zero or less, the signal was sent by
                a user process and the uid and pid make sense,
                otherwise the signal was sent by the kernel
    </pre> <p>The constants for specific &quot;code&quot; values can be imported individually or using the &quot;:signal_h_si_code&quot; tag, since Perl v5.24.</p> <p>The following are also defined by POSIX/SUSv3, but unfortunately not very widely implemented:</p>  <pre>    pid         the process id generating the signal
    uid         the uid of the process id generating the signal
    status      exit value or signal for SIGCHLD
    band        band event for SIGPOLL
    addr        address of faulting instruction or memory
                reference for SIGILL, SIGFPE, SIGSEGV or SIGBUS
    </pre> <p>A third argument is also passed to the handler, which contains a copy of the raw binary contents of the &quot;siginfo&quot; structure: if a system has some non-POSIX fields, this third argument is where to unpack() them from.</p> <p>Note that not all &quot;siginfo&quot; values make sense simultaneously (some are valid only for certain signals, for example), and not all values make sense from Perl perspective, you should to consult your system's &quot;sigaction&quot; and possibly also &quot;siginfo&quot; documentation.</p> </dd> 
<dt>&quot;siglongjmp&quot;</dt> 
<dd>Not implemented. siglongjmp() is C-specific: use &quot;die&quot; in perlfunc instead.</dd> 
<dt>&quot;signbit&quot;</dt> 
<dd>Returns zero for positive arguments, non-zero for negative arguments [C99]. Added in Perl v5.22.</dd> 
<dt>&quot;sigpending&quot;</dt> 
<dd>Examine signals that are blocked and pending. This uses &quot;POSIX::SigSet&quot; objects for the &quot;sigset&quot; argument. Consult your system's &quot;sigpending&quot; manpage for details. <p>Synopsis:</p>  <pre>        sigpending(sigset)
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;sigprocmask&quot;</dt> 
<dd>Change and/or examine calling process's signal mask. This uses &quot;POSIX::SigSet&quot; objects for the &quot;sigset&quot; and &quot;oldsigset&quot; arguments. Consult your system's &quot;sigprocmask&quot; manpage for details. <p>Synopsis:</p>  <pre>        sigprocmask(how, sigset, oldsigset = 0)
    </pre> <p>Returns &quot;undef&quot; on failure.</p> <p>Note that you can't reliably block or unblock a signal from its own signal handler if you're using safe signals. Other signals can be blocked or unblocked reliably.</p> </dd> 
<dt>&quot;sigsetjmp&quot;</dt> 
<dd>Not implemented. sigsetjmp() is C-specific: use &quot;eval {}&quot; instead, see &quot;eval&quot; in perlfunc.</dd> 
<dt>&quot;sigsuspend&quot;</dt> 
<dd>Install a signal mask and suspend process until signal arrives. This uses &quot;POSIX::SigSet&quot; objects for the &quot;signal_mask&quot; argument. Consult your system's &quot;sigsuspend&quot; manpage for details. <p>Synopsis:</p>  <pre>        sigsuspend(signal_mask)
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;sin&quot;</dt> 
<dd>This is identical to Perl's builtin sin() function, for returning the sine of its numerical argument -- except that POSIX::sin() must be provided with an explicit value (rather than relying on an implicit $_):  <pre>    $sine = POSIX::sin(3);    # good
    $sine = POSIX::sin();     # throws exception
    </pre> <p>See &quot;sin&quot; in perlfunc; see also Math::Trig.</p> </dd> 
<dt>&quot;sinh&quot;</dt> 
<dd>This is identical to the C function sinh() for returning the hyperbolic sine of the numerical argument. See also Math::Trig.</dd> 
<dt>&quot;sleep&quot;</dt> 
<dd>This is functionally identical to Perl's builtin sleep() function for suspending the execution of the current for process for certain number of seconds, see &quot;sleep&quot; in perlfunc. There is one significant difference, however: POSIX::sleep() returns the number of <b>unslept</b> seconds, while the CORE::sleep() returns the number of slept seconds.</dd> 
<dt>&quot;sprintf&quot;</dt> 
<dd>This is similar to Perl's builtin sprintf() function for returning a string that has the arguments formatted as requested, see &quot;sprintf&quot; in perlfunc.</dd> 
<dt>&quot;sqrt&quot;</dt> 
<dd>This is identical to Perl's builtin sqrt() function for returning the square root of the numerical argument -- except that POSIX::sqrt() must be provided with an explicit value (rather than relying on an implicit $_):  <pre>    $square_root = POSIX::sqrt(3);    # good
    $square_root = POSIX::sqrt();     # throws exception
    </pre> <p>See &quot;sqrt&quot; in perlfunc.</p> </dd> 
<dt>&quot;srand&quot;</dt> 
<dd>Give a seed the pseudorandom number generator, see &quot;srand&quot; in perlfunc.</dd> 
<dt>&quot;sscanf&quot;</dt> 
<dd>Not implemented. sscanf() is C-specific, use regular expressions instead, see perlre.</dd> 
<dt>&quot;stat&quot;</dt> 
<dd>This is identical to Perl's builtin stat() function for returning information about files and directories.</dd> 
<dt>&quot;strcat&quot;</dt> 
<dd>Not implemented. strcat() is C-specific, use &quot;.=&quot; instead, see perlop.</dd> 
<dt>&quot;strchr&quot;</dt> 
<dd>Not implemented. strchr() is C-specific, see &quot;index&quot; in perlfunc instead.</dd> 
<dt>&quot;strcmp&quot;</dt> 
<dd>Not implemented. strcmp() is C-specific, use &quot;eq&quot; or &quot;cmp&quot; instead, see perlop.</dd> 
<dt>&quot;strcoll&quot;</dt> 
<dd>This is identical to the C function strcoll() for collating (comparing) strings transformed using the strxfrm() function. Not really needed since Perl can do this transparently, see perllocale. <p>Beware that in a UTF-8 locale, anything you pass to this function must be in UTF-8; and when not in a UTF-8 locale, anything passed must not be UTF-8 encoded.</p> <p>Note also that it doesn't make sense for a string to be encoded in one locale (say, ISO-8859-6, Arabic) and to collate it based on another (like ISO-8859-7, Greek). The results will be essentially meaningless.</p> </dd> 
<dt>&quot;strcpy&quot;</dt> 
<dd>Not implemented. strcpy() is C-specific, use &quot;=&quot; instead, see perlop.</dd> 
<dt>&quot;strcspn&quot;</dt> 
<dd>Not implemented. strcspn() is C-specific, use regular expressions instead, see perlre.</dd> 
<dt>&quot;strerror&quot;</dt> 
<dd>Returns the error string for the specified errno. Identical to the string form of $!, see &quot;$ERRNO&quot; in perlvar.</dd> 
<dt>&quot;strftime&quot;</dt> 
<dd>Convert date and time information to string based on the current underlying locale of the program. Returns the string in a mortalized SV; set to an empty string on error.  <pre> my $sv = strftime(fmt, sec, min, hour, mday, mon, year,
                   wday = -1, yday = -1, isdst = -1)
    </pre> <p>The &quot;wday&quot; and &quot;yday&quot; parameters are both ignored. Their values are always determinable from the other parameters.</p> <p>More details on the behavior and the specification of the other parameters are described in &quot;sv_strftime_ints&quot; in perlapi.</p> </dd> 
<dt>&quot;strlen&quot;</dt> 
<dd>Not implemented. strlen() is C-specific, use length() instead, see &quot;length&quot; in perlfunc.</dd> 
<dt>&quot;strncat&quot;</dt> 
<dd>Not implemented. strncat() is C-specific, use &quot;.=&quot; instead, see perlop.</dd> 
<dt>&quot;strncmp&quot;</dt> 
<dd>Not implemented. strncmp() is C-specific, use &quot;eq&quot; instead, see perlop.</dd> 
<dt>&quot;strncpy&quot;</dt> 
<dd>Not implemented. strncpy() is C-specific, use &quot;=&quot; instead, see perlop.</dd> 
<dt>&quot;strpbrk&quot;</dt> 
<dd>Not implemented. strpbrk() is C-specific, use regular expressions instead, see perlre.</dd> 
<dt>&quot;strrchr&quot;</dt> 
<dd>Not implemented. strrchr() is C-specific, see &quot;rindex&quot; in perlfunc instead.</dd> 
<dt>&quot;strspn&quot;</dt> 
<dd>Not implemented. strspn() is C-specific, use regular expressions instead, see perlre.</dd> 
<dt>&quot;strstr&quot;</dt> 
<dd>This is identical to Perl's builtin index() function, see &quot;index&quot; in perlfunc.</dd> 
<dt>&quot;strtod&quot;</dt> 
<dd>String to double translation. Returns the parsed number and the number of characters in the unparsed portion of the string. Truly POSIX-compliant systems set $! ($ERRNO) to indicate a translation error, so clear $! before calling &quot;strtod&quot;. However, non-POSIX systems may not check for overflow, and therefore will never set $!. <p>&quot;strtod&quot; respects any POSIX setlocale() &quot;LC_NUMERIC&quot; settings, regardless of whether or not it is called from Perl code that is within the scope of &quot;use locale&quot;. Prior to Perl 5.28, or when operating in a non thread-safe environment, it should not be used in a threaded application unless it's certain that the underlying locale is C or POSIX. This is because it otherwise changes the locale, which globally affects all threads simultaneously.</p> <p>To parse a string $str as a floating point number use</p>  <pre>    $! = 0;
    ($num, $n_unparsed) = POSIX::strtod($str);
    </pre> <p>The second returned item and $! can be used to check for valid input:</p>  <pre>    if (($str eq '') || ($n_unparsed != 0) || $!) {
        die &quot;Non-numeric input $str&quot; . ($! ? &quot;: $!\n&quot; : &quot;\n&quot;);
    }
    </pre> <p>When called in a scalar context &quot;strtod&quot; returns the parsed number.</p> </dd> 
<dt>&quot;strtok&quot;</dt> 
<dd>Not implemented. strtok() is C-specific, use regular expressions instead, see perlre, or &quot;split&quot; in perlfunc.</dd> 
<dt>&quot;strtol&quot;</dt> 
<dd>String to (long) integer translation. Returns the parsed number and the number of characters in the unparsed portion of the string. Truly POSIX-compliant systems set $! ($ERRNO) to indicate a translation error, so clear $! before calling &quot;strtol&quot;. However, non-POSIX systems may not check for overflow, and therefore will never set $!. <p>&quot;strtol&quot; should respect any POSIX <b><i>setlocale()</i></b><i></i> settings.</p> <p>To parse a string $str as a number in some base $base use</p>  <pre>    $! = 0;
    ($num, $n_unparsed) = POSIX::strtol($str, $base);
    </pre> <p>The base should be zero or between 2 and 36, inclusive. When the base is zero or omitted &quot;strtol&quot; will use the string itself to determine the base: a leading &quot;0x&quot; or &quot;0X&quot; means hexadecimal; a leading &quot;0&quot; means octal; any other leading characters mean decimal. Thus, &quot;1234&quot; is parsed as a decimal number, &quot;01234&quot; as an octal number, and &quot;0x1234&quot; as a hexadecimal number.</p> <p>The second returned item and $! can be used to check for valid input:</p>  <pre>    if (($str eq '') || ($n_unparsed != 0) || !$!) {
        die &quot;Non-numeric input $str&quot; . $! ? &quot;: $!\n&quot; : &quot;\n&quot;;
    }
    </pre> <p>When called in a scalar context &quot;strtol&quot; returns the parsed number.</p> </dd> 
<dt>&quot;strtold&quot;</dt> 
<dd>Like &quot;strtod&quot; but for long doubles. Defined only if the system supports long doubles.</dd> 
<dt>&quot;strtoul&quot;</dt> 
<dd>String to unsigned (long) integer translation. strtoul() is identical to strtol() except that strtoul() only parses unsigned integers. See &quot;strtol&quot; for details. <p>Note: Some vendors supply strtod() and strtol() but not strtoul(). Other vendors that do supply strtoul() parse &quot;-1&quot; as a valid value.</p> </dd> 
<dt>&quot;strxfrm&quot;</dt> 
<dd>String transformation. Returns the transformed string.  <pre>        $dst = POSIX::strxfrm( $src );
    </pre> <p>Used with &quot;eq&quot; or &quot;cmp&quot; as an alternative to &quot;strcoll&quot;.</p> <p>Not really needed since Perl can do this transparently, see perllocale.</p> <p>Unlike the libc &quot;strxfrm&quot;, this allows NUL characters in the input $src.</p> <p>It doesn't make sense for a string to be encoded in one locale (say, ISO-8859-6, Arabic) and to collate it based on another (like ISO-8859-7, Greek). Perl assumes that the current &quot;LC_CTYPE&quot; locale correctly represents the encoding of $src, and ignores the value of &quot;LC_COLLATE&quot;.</p> </dd> 
<dt>&quot;sysconf&quot;</dt> 
<dd>Retrieves values of system configurable variables. <p>The following will get the machine's clock speed.</p>  <pre>        $clock_ticks = POSIX::sysconf( &amp;POSIX::_SC_CLK_TCK );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;system&quot;</dt> 
<dd>This is identical to Perl's builtin system() function, see &quot;system&quot; in perlfunc.</dd> 
<dt>&quot;tan&quot;</dt> 
<dd>This is identical to the C function tan(), returning the tangent of the numerical argument. See also Math::Trig.</dd> 
<dt>&quot;tanh&quot;</dt> 
<dd>This is identical to the C function tanh(), returning the hyperbolic tangent of the numerical argument. See also Math::Trig.</dd> 
<dt>&quot;tcdrain&quot;</dt> 
<dd>This is similar to the C function tcdrain() for draining the output queue of its argument stream. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;tcflow&quot;</dt> 
<dd>This is similar to the C function tcflow() for controlling the flow of its argument stream. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;tcflush&quot;</dt> 
<dd>This is similar to the C function tcflush() for flushing the I/O buffers of its argument stream. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;tcgetpgrp&quot;</dt> 
<dd>This is identical to the C function tcgetpgrp() for returning the process group identifier of the foreground process group of the controlling terminal.</dd> 
<dt>&quot;tcsendbreak&quot;</dt> 
<dd>This is similar to the C function tcsendbreak() for sending a break on its argument stream. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;tcsetpgrp&quot;</dt> 
<dd>This is similar to the C function tcsetpgrp() for setting the process group identifier of the foreground process group of the controlling terminal. <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;tgamma&quot;</dt> 
<dd>The Gamma function [C99]. Added in Perl v5.22. <p>See also &quot;lgamma&quot;.</p> </dd> 
<dt>&quot;time&quot;</dt> 
<dd>This is identical to Perl's builtin time() function for returning the number of seconds since the epoch (whatever it is for the system), see &quot;time&quot; in perlfunc.</dd> 
<dt>&quot;times&quot;</dt> 
<dd>The times() function returns elapsed realtime since some point in the past (such as system startup), user and system times for this process, and user and system times used by child processes. All times are returned in clock ticks.  <pre>    ($realtime, $user, $system, $cuser, $csystem)
        = POSIX::times();
    </pre> <p>Note: Perl's builtin times() function returns four values, measured in seconds.</p> </dd> 
<dt>&quot;tmpfile&quot;</dt> 
<dd>Not implemented. Use method IO::File::new_tmpfile() instead, or see File::Temp.</dd> 
<dt>&quot;tmpnam&quot;</dt> 
<dd>For security reasons, which are probably detailed in your system's documentation for the C library tmpnam() function, this interface is no longer available since Perl v5.26; instead use File::Temp.</dd> 
<dt>&quot;tolower&quot;</dt> 
<dd>This function has been removed as of Perl v5.26. This is identical to the C function, except that it can apply to a single character or to a whole string, and currently operates as if the locale always is &quot;C&quot;. Consider using the lc() function, see &quot;lc&quot; in perlfunc, see &quot;lc&quot; in perlfunc, or the equivalent &quot;\L&quot; operator inside doublequotish strings.</dd> 
<dt>&quot;toupper&quot;</dt> 
<dd>This function has been removed as of Perl v5.26. This is similar to the C function, except that it can apply to a single character or to a whole string, and currently operates as if the locale always is &quot;C&quot;. Consider using the uc() function, see &quot;uc&quot; in perlfunc, or the equivalent &quot;\U&quot; operator inside doublequotish strings.</dd> 
<dt>&quot;trunc&quot;</dt> 
<dd>Returns the integer toward zero from the argument [C99]. Added in Perl v5.22. <p>See also &quot;ceil&quot;, &quot;floor&quot;, and &quot;round&quot;.</p> </dd> 
<dt>&quot;ttyname&quot;</dt> 
<dd>This is identical to the C function ttyname() for returning the name of the current terminal.</dd> 
<dt>&quot;tzname&quot;</dt> 
<dd>Retrieves the time conversion information from the &quot;tzname&quot; variable.  <pre>        POSIX::tzset();
        ($std, $dst) = POSIX::tzname();
    </pre> </dd> 
<dt>&quot;tzset&quot;</dt> 
<dd>This is identical to the C function tzset() for setting the current timezone based on the environment variable &quot;TZ&quot;, to be used by ctime(), localtime(), mktime(), and strftime() functions.</dd> 
<dt>&quot;umask&quot;</dt> 
<dd>This is identical to Perl's builtin umask() function for setting (and querying) the file creation permission mask -- except that POSIX::umask() must be provided with an explicit value (rather than relying on an implicit $_):  <pre>    $current = umask();                 # good
    $now  = POSIX::umask($current);     # good
    $now  = POSIX::umask();             # throws exception
    </pre> <p>See &quot;umask&quot; in perlfunc.</p> </dd> 
<dt>&quot;uname&quot;</dt> 
<dd>Get name of current operating system.  <pre>        ($sysname, $nodename, $release, $version, $machine)
                = POSIX::uname();
    </pre> <p>Note that the actual meanings of the various fields are not that well standardized, do not expect any great portability. The $sysname might be the name of the operating system, the $nodename might be the name of the host, the $release might be the (major) release number of the operating system, the $version might be the (minor) release number of the operating system, and the $machine might be a hardware identifier. Maybe.</p> </dd> 
<dt>&quot;ungetc&quot;</dt> 
<dd>Not implemented. Use method IO::Handle::ungetc() instead.</dd> 
<dt>&quot;unlink&quot;</dt> 
<dd>This is identical to Perl's builtin unlink() function for removing files, see &quot;unlink&quot; in perlfunc.</dd> 
<dt>&quot;utime&quot;</dt> 
<dd>This is identical to Perl's builtin utime() function for changing the time stamps of files and directories, see &quot;utime&quot; in perlfunc.</dd> 
<dt>&quot;vfprintf&quot;</dt> 
<dd>Not implemented. vfprintf() is C-specific, see &quot;printf&quot; in perlfunc instead.</dd> 
<dt>&quot;vprintf&quot;</dt> 
<dd>Not implemented. vprintf() is C-specific, see &quot;printf&quot; in perlfunc instead.</dd> 
<dt>&quot;vsprintf&quot;</dt> 
<dd>Not implemented. vsprintf() is C-specific, see &quot;sprintf&quot; in perlfunc instead.</dd> 
<dt>&quot;wait&quot;</dt> 
<dd>This is identical to Perl's builtin wait() function, see &quot;wait&quot; in perlfunc.</dd> 
<dt>&quot;waitpid&quot;</dt> 
<dd>Wait for a child process to change state. This is identical to Perl's builtin waitpid() function, see &quot;waitpid&quot; in perlfunc.  <pre>        $pid = POSIX::waitpid( -1, POSIX::WNOHANG );
        print &quot;status = &quot;, ($? / 256), &quot;\n&quot;;
    </pre> <p>See &quot;mblen&quot;.</p> </dd> 
<dt>&quot;wctomb&quot;</dt> 
<dd>This is the same as the C function wctomb() on unthreaded perls. On threaded perls, it transparently (almost) substitutes the more thread-safe &quot;<b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3)&quot;, if available, instead of &quot;wctomb&quot;. <p>Core Perl does not have any support for wide and multibyte locales, except Unicode UTF-8 locales. This function, in conjunction with &quot;mblen&quot; and &quot;mbtowc&quot; may be used to roll your own decoding/encoding of other types of multi-byte locales.</p> <p>Use &quot;undef&quot; as the first parameter to this function to get the effect of passing NULL as the first parameter to &quot;wctomb&quot;. This ignores the second parameter, and resets any shift state to its initial value. The return value is undefined if &quot;wcrtomb&quot; was substituted, so you should never rely on it.</p> <p>When the first parameter is a scalar, the code point contained in the scalar second parameter is converted into a multi-byte string and stored into the first parameter scalar. This is based on the locale that currently underlies the program, regardless of whether or not the function is called from Perl code that is within the scope of &quot;use locale&quot;. The return value is the number of bytes stored; or negative if the code point isn't representable in the current locale. Perl makes no attempt at hiding from your code any differences in the &quot;errno&quot; setting between &quot;wctomb&quot; and &quot;wcrtomb&quot;. It does set &quot;errno&quot; to 0 before calling them.</p> </dd> 
<dt>&quot;write&quot;</dt> 
<dd>Write to a file. This uses file descriptors such as those obtained by calling &quot;POSIX::open&quot;.  <pre>        $fd = POSIX::open( &quot;foo&quot;, &amp;POSIX::O_WRONLY );
        $buf = &quot;hello&quot;;
        $bytes = POSIX::write( $fd, $buf, 5 );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> <p>See also &quot;syswrite&quot; in perlfunc.</p> </dd>
</dl> <h2>CLASSES</h2> <h3>&quot;POSIX::SigAction&quot;</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new &quot;POSIX::SigAction&quot; object which corresponds to the C &quot;struct sigaction&quot;. This object will be destroyed automatically when it is no longer needed. The first parameter is the handler, a sub reference. The second parameter is a &quot;POSIX::SigSet&quot; object, it defaults to the empty set. The third parameter contains the &quot;sa_flags&quot;, it defaults to 0.  <pre>        $sigset = POSIX::SigSet-&gt;new(SIGINT, SIGQUIT);
        $sigaction = POSIX::SigAction-&gt;new(
                        \&amp;handler, $sigset, &amp;POSIX::SA_NOCLDSTOP
                     );
    </pre> <p>This &quot;POSIX::SigAction&quot; object is intended for use with the POSIX::sigaction() function.</p> </dd> 
<dt>&quot;handler&quot;</dt> 
 
<dt>&quot;mask&quot;</dt> 
 
<dt>&quot;flags&quot;</dt> 
<dd>accessor functions to get/set the values of a SigAction object.  <pre>        $sigset = $sigaction-&gt;mask;
        $sigaction-&gt;flags(&amp;POSIX::SA_RESTART);
    </pre> </dd> 
<dt>&quot;safe&quot;</dt> 
<dd>accessor function for the &quot;safe signals&quot; flag of a SigAction object; see perlipc for general information on safe (a.k.a. &quot;deferred&quot;) signals. If you wish to handle a signal safely, use this accessor to set the &quot;safe&quot; flag in the &quot;POSIX::SigAction&quot; object:  <pre>        $sigaction-&gt;safe(1);
    </pre> <p>You may also examine the &quot;safe&quot; flag on the output action object which is filled in when given as the third parameter to POSIX::sigaction():</p>  <pre>        sigaction(SIGINT, $new_action, $old_action);
        if ($old_action-&gt;safe) {
            # previous SIGINT handler used safe signals
        }
    </pre> </dd>
</dl> <h3>&quot;POSIX::SigRt&quot;</h3>
<dl> 
<dt>%SIGRT</dt> 
<dd>A hash of the POSIX realtime signal handlers. It is an extension of the standard %SIG, the $POSIX::SIGRT{SIGRTMIN} is roughly equivalent to $SIG{SIGRTMIN}, but the right POSIX moves (see below) are made with the &quot;POSIX::SigSet&quot; and &quot;POSIX::sigaction&quot; instead of accessing the %SIG. <p>You can set the %POSIX::SIGRT elements to set the POSIX realtime signal handlers, use &quot;delete&quot; and &quot;exists&quot; on the elements, and use &quot;scalar&quot; on the %POSIX::SIGRT to find out how many POSIX realtime signals there are available &quot;(SIGRTMAX - SIGRTMIN + 1&quot;, the &quot;SIGRTMAX&quot; is a valid POSIX realtime signal).</p> <p>Setting the %SIGRT elements is equivalent to calling this:</p>  <pre>  sub new {
    my ($rtsig, $handler, $flags) = @_;
    my $sigset = POSIX::SigSet($rtsig);
    my $sigact = POSIX::SigAction-&gt;new($handler,$sigset,$flags);
    sigaction($rtsig, $sigact);
  }
    </pre> <p>The flags default to zero, if you want something different you can either use &quot;local&quot; on $POSIX::SigRt::SIGACTION_FLAGS, or you can derive from POSIX::SigRt and define your own new() (the tied hash STORE method of the %SIGRT calls &quot;new($rtsig, $handler, $SIGACTION_FLAGS)&quot;, where the $rtsig ranges from zero to &quot;SIGRTMAX - SIGRTMIN + 1)&quot;.</p> <p>Just as with any signal, you can use &quot;sigaction($rtsig, undef, $oa)&quot; to retrieve the installed signal handler (or, rather, the signal action).</p> <p><b>NOTE:</b> whether POSIX realtime signals really work in your system, or whether Perl has been compiled so that it works with them, is outside of this discussion.</p> </dd> 
<dt>&quot;SIGRTMIN&quot;</dt> 
<dd>Return the minimum POSIX realtime signal number available, or &quot;undef&quot; if no POSIX realtime signals are available.</dd> 
<dt>&quot;SIGRTMAX&quot;</dt> 
<dd>Return the maximum POSIX realtime signal number available, or &quot;undef&quot; if no POSIX realtime signals are available.</dd>
</dl> <h3>&quot;POSIX::SigSet&quot;</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Create a new SigSet object. This object will be destroyed automatically when it is no longer needed. Arguments may be supplied to initialize the set. <p>Create an empty set.</p>  <pre>        $sigset = POSIX::SigSet-&gt;new;
    </pre> <p>Create a set with &quot;SIGUSR1&quot;.</p>  <pre>        $sigset = POSIX::SigSet-&gt;new( &amp;POSIX::SIGUSR1 );
    </pre> <p>Throws an error if any of the signals supplied cannot be added to the set.</p> </dd> 
<dt>&quot;addset&quot;</dt> 
<dd>Add a signal to a SigSet object.  <pre>        $sigset-&gt;addset( &amp;POSIX::SIGUSR2 );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;delset&quot;</dt> 
<dd>Remove a signal from the SigSet object.  <pre>        $sigset-&gt;delset( &amp;POSIX::SIGUSR2 );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;emptyset&quot;</dt> 
<dd>Initialize the SigSet object to be empty.  <pre>        $sigset-&gt;emptyset();
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;fillset&quot;</dt> 
<dd>Initialize the SigSet object to include all signals.  <pre>        $sigset-&gt;fillset();
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;ismember&quot;</dt> 
<dd>Tests the SigSet object to see if it contains a specific signal.  <pre>        if( $sigset-&gt;ismember( &amp;POSIX::SIGUSR1 ) ){
                print &quot;contains SIGUSR1\n&quot;;
        }
    </pre> </dd>
</dl> <h3>&quot;POSIX::Termios&quot;</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Create a new Termios object. This object will be destroyed automatically when it is no longer needed. A Termios object corresponds to the &quot;termios&quot; C struct. new() mallocs a new one, getattr() fills it from a file descriptor, and setattr() sets a file descriptor's parameters to match Termios' contents.  <pre>        $termios = POSIX::Termios-&gt;new;
    </pre> </dd> 
<dt>&quot;getattr&quot;</dt> 
<dd>Get terminal control attributes. <p>Obtain the attributes for &quot;stdin&quot;.</p>  <pre>        $termios-&gt;getattr( 0 ) # Recommended for clarity.
        $termios-&gt;getattr()
    </pre> <p>Obtain the attributes for stdout.</p>  <pre>        $termios-&gt;getattr( 1 )
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;getcc&quot;</dt> 
<dd>Retrieve a value from the &quot;c_cc&quot; field of a &quot;termios&quot; object. The &quot;c_cc&quot; field is an array so an index must be specified.  <pre>        $c_cc[1] = $termios-&gt;getcc(1);
    </pre> </dd> 
<dt>&quot;getcflag&quot;</dt> 
<dd>Retrieve the &quot;c_cflag&quot; field of a &quot;termios&quot; object.  <pre>        $c_cflag = $termios-&gt;getcflag;
    </pre> </dd> 
<dt>&quot;getiflag&quot;</dt> 
<dd>Retrieve the &quot;c_iflag&quot; field of a &quot;termios&quot; object.  <pre>        $c_iflag = $termios-&gt;getiflag;
    </pre> </dd> 
<dt>&quot;getispeed&quot;</dt> 
<dd>Retrieve the input baud rate.  <pre>        $ispeed = $termios-&gt;getispeed;
    </pre> </dd> 
<dt>&quot;getlflag&quot;</dt> 
<dd>Retrieve the &quot;c_lflag&quot; field of a &quot;termios&quot; object.  <pre>        $c_lflag = $termios-&gt;getlflag;
    </pre> </dd> 
<dt>&quot;getoflag&quot;</dt> 
<dd>Retrieve the &quot;c_oflag&quot; field of a &quot;termios&quot; object.  <pre>        $c_oflag = $termios-&gt;getoflag;
    </pre> </dd> 
<dt>&quot;getospeed&quot;</dt> 
<dd>Retrieve the output baud rate.  <pre>        $ospeed = $termios-&gt;getospeed;
    </pre> </dd> 
<dt>&quot;setattr&quot;</dt> 
<dd>Set terminal control attributes. <p>Set attributes immediately for stdout.</p>  <pre>        $termios-&gt;setattr( 1, &amp;POSIX::TCSANOW );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;setcc&quot;</dt> 
<dd>Set a value in the &quot;c_cc&quot; field of a &quot;termios&quot; object. The &quot;c_cc&quot; field is an array so an index must be specified.  <pre>        $termios-&gt;setcc( &amp;POSIX::VEOF, 1 );
    </pre> </dd> 
<dt>&quot;setcflag&quot;</dt> 
<dd>Set the &quot;c_cflag&quot; field of a &quot;termios&quot; object.  <pre>        $termios-&gt;setcflag( $c_cflag | &amp;POSIX::CLOCAL );
    </pre> </dd> 
<dt>&quot;setiflag&quot;</dt> 
<dd>Set the &quot;c_iflag&quot; field of a &quot;termios&quot; object.  <pre>        $termios-&gt;setiflag( $c_iflag | &amp;POSIX::BRKINT );
    </pre> </dd> 
<dt>&quot;setispeed&quot;</dt> 
<dd>Set the input baud rate.  <pre>        $termios-&gt;setispeed( &amp;POSIX::B9600 );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>&quot;setlflag&quot;</dt> 
<dd>Set the &quot;c_lflag&quot; field of a &quot;termios&quot; object.  <pre>        $termios-&gt;setlflag( $c_lflag | &amp;POSIX::ECHO );
    </pre> </dd> 
<dt>&quot;setoflag&quot;</dt> 
<dd>Set the &quot;c_oflag&quot; field of a &quot;termios&quot; object.  <pre>        $termios-&gt;setoflag( $c_oflag | &amp;POSIX::OPOST );
    </pre> </dd> 
<dt>&quot;setospeed&quot;</dt> 
<dd>Set the output baud rate.  <pre>        $termios-&gt;setospeed( &amp;POSIX::B9600 );
    </pre> <p>Returns &quot;undef&quot; on failure.</p> </dd> 
<dt>Baud rate values</dt> 
<dd>&quot;B38400&quot; &quot;B75&quot; &quot;B200&quot; &quot;B134&quot; &quot;B300&quot; &quot;B1800&quot; &quot;B150&quot; &quot;B0&quot; &quot;B19200&quot; &quot;B1200&quot; &quot;B9600&quot; &quot;B600&quot; &quot;B4800&quot; &quot;B50&quot; &quot;B2400&quot; &quot;B110&quot;</dd> 
<dt>Terminal interface values</dt> 
<dd>&quot;TCSADRAIN&quot; &quot;TCSANOW&quot; &quot;TCOON&quot; &quot;TCIOFLUSH&quot; &quot;TCOFLUSH&quot; &quot;TCION&quot; &quot;TCIFLUSH&quot; &quot;TCSAFLUSH&quot; &quot;TCIOFF&quot; &quot;TCOOFF&quot;</dd> 
<dt>&quot;c_cc&quot; field values</dt> 
<dd>&quot;VEOF&quot; &quot;VEOL&quot; &quot;VERASE&quot; &quot;VINTR&quot; &quot;VKILL&quot; &quot;VQUIT&quot; &quot;VSUSP&quot; &quot;VSTART&quot; &quot;VSTOP&quot; &quot;VMIN&quot; &quot;VTIME&quot; &quot;NCCS&quot;</dd> 
<dt>&quot;c_cflag&quot; field values</dt> 
<dd>&quot;CLOCAL&quot; &quot;CREAD&quot; &quot;CSIZE&quot; &quot;CS5&quot; &quot;CS6&quot; &quot;CS7&quot; &quot;CS8&quot; &quot;CSTOPB&quot; &quot;HUPCL&quot; &quot;PARENB&quot; &quot;PARODD&quot;</dd> 
<dt>&quot;c_iflag&quot; field values</dt> 
<dd>&quot;BRKINT&quot; &quot;ICRNL&quot; &quot;IGNBRK&quot; &quot;IGNCR&quot; &quot;IGNPAR&quot; &quot;INLCR&quot; &quot;INPCK&quot; &quot;ISTRIP&quot; &quot;IXOFF&quot; &quot;IXON&quot; &quot;PARMRK&quot;</dd> 
<dt>&quot;c_lflag&quot; field values</dt> 
<dd>&quot;ECHO&quot; &quot;ECHOE&quot; &quot;ECHOK&quot; &quot;ECHONL&quot; &quot;ICANON&quot; &quot;IEXTEN&quot; &quot;ISIG&quot; &quot;NOFLSH&quot; &quot;TOSTOP&quot;</dd> 
<dt>&quot;c_oflag&quot; field values</dt> 
<dd>&quot;OPOST&quot;</dd>
</dl> <h2>PATHNAME CONSTANTS</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;_PC_CHOWN_RESTRICTED&quot; &quot;_PC_LINK_MAX&quot; &quot;_PC_MAX_CANON&quot; &quot;_PC_MAX_INPUT&quot; &quot;_PC_NAME_MAX&quot; &quot;_PC_NO_TRUNC&quot; &quot;_PC_PATH_MAX&quot; &quot;_PC_PIPE_BUF&quot; &quot;_PC_VDISABLE&quot;</dd>
</dl> <h2>POSIX CONSTANTS</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;_POSIX_ARG_MAX&quot; &quot;_POSIX_CHILD_MAX&quot; &quot;_POSIX_CHOWN_RESTRICTED&quot; &quot;_POSIX_JOB_CONTROL&quot; &quot;_POSIX_LINK_MAX&quot; &quot;_POSIX_MAX_CANON&quot; &quot;_POSIX_MAX_INPUT&quot; &quot;_POSIX_NAME_MAX&quot; &quot;_POSIX_NGROUPS_MAX&quot; &quot;_POSIX_NO_TRUNC&quot; &quot;_POSIX_OPEN_MAX&quot; &quot;_POSIX_PATH_MAX&quot; &quot;_POSIX_PIPE_BUF&quot; &quot;_POSIX_SAVED_IDS&quot; &quot;_POSIX_SSIZE_MAX&quot; &quot;_POSIX_STREAM_MAX&quot; &quot;_POSIX_TZNAME_MAX&quot; &quot;_POSIX_VDISABLE&quot; &quot;_POSIX_VERSION&quot;</dd>
</dl> <h2>RESOURCE CONSTANTS</h2>
<p>Imported with the &quot;:sys_resource_h&quot; tag.</p>
<dl> 
<dt>Constants</dt> 
<dd>Added in Perl v5.28: <p>&quot;PRIO_PROCESS&quot; &quot;PRIO_PGRP&quot; &quot;PRIO_USER&quot;</p> </dd>
</dl> <h2>SYSTEM CONFIGURATION</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;_SC_ARG_MAX&quot; &quot;_SC_CHILD_MAX&quot; &quot;_SC_CLK_TCK&quot; &quot;_SC_JOB_CONTROL&quot; &quot;_SC_NGROUPS_MAX&quot; &quot;_SC_OPEN_MAX&quot; &quot;_SC_PAGESIZE&quot; &quot;_SC_SAVED_IDS&quot; &quot;_SC_STREAM_MAX&quot; &quot;_SC_TZNAME_MAX&quot; &quot;_SC_VERSION&quot;</dd>
</dl> <h2>ERRNO</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;E2BIG&quot; &quot;EACCES&quot; &quot;EADDRINUSE&quot; &quot;EADDRNOTAVAIL&quot; &quot;EAFNOSUPPORT&quot; &quot;EAGAIN&quot; &quot;EALREADY&quot; &quot;EBADF&quot; &quot;EBADMSG&quot; &quot;EBUSY&quot; &quot;ECANCELED&quot; &quot;ECHILD&quot; &quot;ECONNABORTED&quot; &quot;ECONNREFUSED&quot; &quot;ECONNRESET&quot; &quot;EDEADLK&quot; &quot;EDESTADDRREQ&quot; &quot;EDOM&quot; &quot;EDQUOT&quot; &quot;EEXIST&quot; &quot;EFAULT&quot; &quot;EFBIG&quot; &quot;EHOSTDOWN&quot; &quot;EHOSTUNREACH&quot; &quot;EIDRM&quot; &quot;EILSEQ&quot; &quot;EINPROGRESS&quot; &quot;EINTR&quot; &quot;EINVAL&quot; &quot;EIO&quot; &quot;EISCONN&quot; &quot;EISDIR&quot; &quot;ELOOP&quot; &quot;EMFILE&quot; &quot;EMLINK&quot; &quot;EMSGSIZE&quot; &quot;ENAMETOOLONG&quot; &quot;ENETDOWN&quot; &quot;ENETRESET&quot; &quot;ENETUNREACH&quot; &quot;ENFILE&quot; &quot;ENOBUFS&quot; &quot;ENODATA&quot; &quot;ENODEV&quot; &quot;ENOENT&quot; &quot;ENOEXEC&quot; &quot;ENOLCK&quot; &quot;ENOLINK&quot; &quot;ENOMEM&quot; &quot;ENOMSG&quot; &quot;ENOPROTOOPT&quot; &quot;ENOSPC&quot; &quot;ENOSR&quot; &quot;ENOSTR&quot; &quot;ENOSYS&quot; &quot;ENOTBLK&quot; &quot;ENOTCONN&quot; &quot;ENOTDIR&quot; &quot;ENOTEMPTY&quot; &quot;ENOTRECOVERABLE&quot; &quot;ENOTSOCK&quot; &quot;ENOTSUP&quot; &quot;ENOTTY&quot; &quot;ENXIO&quot; &quot;EOPNOTSUPP&quot; &quot;EOTHER&quot; &quot;EOVERFLOW&quot; &quot;EOWNERDEAD&quot; &quot;EPERM&quot; &quot;EPFNOSUPPORT&quot; &quot;EPIPE&quot; &quot;EPROCLIM&quot; &quot;EPROTO&quot; &quot;EPROTONOSUPPORT&quot; &quot;EPROTOTYPE&quot; &quot;ERANGE&quot; &quot;EREMOTE&quot; &quot;ERESTART&quot; &quot;EROFS&quot; &quot;ESHUTDOWN&quot; &quot;ESOCKTNOSUPPORT&quot; &quot;ESPIPE&quot; &quot;ESRCH&quot; &quot;ESTALE&quot; &quot;ETIME&quot; &quot;ETIMEDOUT&quot; &quot;ETOOMANYREFS&quot; &quot;ETXTBSY&quot; &quot;EUSERS&quot; &quot;EWOULDBLOCK&quot; &quot;EXDEV&quot;</dd>
</dl> <h2>FCNTL</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;FD_CLOEXEC&quot; &quot;F_DUPFD&quot; &quot;F_GETFD&quot; &quot;F_GETFL&quot; &quot;F_GETLK&quot; &quot;F_OK&quot; &quot;F_RDLCK&quot; &quot;F_SETFD&quot; &quot;F_SETFL&quot; &quot;F_SETLK&quot; &quot;F_SETLKW&quot; &quot;F_UNLCK&quot; &quot;F_WRLCK&quot; &quot;O_ACCMODE&quot; &quot;O_APPEND&quot; &quot;O_CREAT&quot; &quot;O_EXCL&quot; &quot;O_NOCTTY&quot; &quot;O_NONBLOCK&quot; &quot;O_RDONLY&quot; &quot;O_RDWR&quot; &quot;O_TRUNC&quot; &quot;O_WRONLY&quot;</dd>
</dl> <h2>FLOAT</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;DBL_DIG&quot; &quot;DBL_EPSILON&quot; &quot;DBL_MANT_DIG&quot; &quot;DBL_MAX&quot; &quot;DBL_MAX_10_EXP&quot; &quot;DBL_MAX_EXP&quot; &quot;DBL_MIN&quot; &quot;DBL_MIN_10_EXP&quot; &quot;DBL_MIN_EXP&quot; &quot;FLT_DIG&quot; &quot;FLT_EPSILON&quot; &quot;FLT_MANT_DIG&quot; &quot;FLT_MAX&quot; &quot;FLT_MAX_10_EXP&quot; &quot;FLT_MAX_EXP&quot; &quot;FLT_MIN&quot; &quot;FLT_MIN_10_EXP&quot; &quot;FLT_MIN_EXP&quot; &quot;FLT_RADIX&quot; &quot;FLT_ROUNDS&quot; &quot;LDBL_DIG&quot; &quot;LDBL_EPSILON&quot; &quot;LDBL_MANT_DIG&quot; &quot;LDBL_MAX&quot; &quot;LDBL_MAX_10_EXP&quot; &quot;LDBL_MAX_EXP&quot; &quot;LDBL_MIN&quot; &quot;LDBL_MIN_10_EXP&quot; &quot;LDBL_MIN_EXP&quot;</dd>
</dl> <h2>FLOATING-POINT ENVIRONMENT</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;FE_DOWNWARD&quot; &quot;FE_TONEAREST&quot; &quot;FE_TOWARDZERO&quot; &quot;FE_UPWARD&quot; on systems that support them.</dd>
</dl> <h2>LIMITS</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;ARG_MAX&quot; &quot;CHAR_BIT&quot; &quot;CHAR_MAX&quot; &quot;CHAR_MIN&quot; &quot;CHILD_MAX&quot; &quot;INT_MAX&quot; &quot;INT_MIN&quot; &quot;LINK_MAX&quot; &quot;LONG_MAX&quot; &quot;LONG_MIN&quot; &quot;MAX_CANON&quot; &quot;MAX_INPUT&quot; &quot;MB_LEN_MAX&quot; &quot;NAME_MAX&quot; &quot;NGROUPS_MAX&quot; &quot;OPEN_MAX&quot; &quot;PATH_MAX&quot; &quot;PIPE_BUF&quot; &quot;SCHAR_MAX&quot; &quot;SCHAR_MIN&quot; &quot;SHRT_MAX&quot; &quot;SHRT_MIN&quot; &quot;SSIZE_MAX&quot; &quot;STREAM_MAX&quot; &quot;TZNAME_MAX&quot; &quot;UCHAR_MAX&quot; &quot;UINT_MAX&quot; &quot;ULONG_MAX&quot; &quot;USHRT_MAX&quot;</dd>
</dl> <h2>LOCALE</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;LC_ALL&quot; &quot;LC_COLLATE&quot; &quot;LC_CTYPE&quot; &quot;LC_MONETARY&quot; &quot;LC_NUMERIC&quot; &quot;LC_TIME&quot; &quot;LC_MESSAGES&quot; on systems that support them.</dd>
</dl> <h2>MATH</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;HUGE_VAL&quot; <p>Added in Perl v5.22:</p> <p>&quot;FP_ILOGB0&quot; &quot;FP_ILOGBNAN&quot; &quot;FP_INFINITE&quot; &quot;FP_NAN&quot; &quot;FP_NORMAL&quot; &quot;FP_SUBNORMAL&quot; &quot;FP_ZERO&quot; &quot;INFINITY&quot; &quot;NAN&quot; &quot;Inf&quot; &quot;NaN&quot; &quot;M_1_PI&quot; &quot;M_2_PI&quot; &quot;M_2_SQRTPI&quot; &quot;M_E&quot; &quot;M_LN10&quot; &quot;M_LN2&quot; &quot;M_LOG10E&quot; &quot;M_LOG2E&quot; &quot;M_PI&quot; &quot;M_PI_2&quot; &quot;M_PI_4&quot; &quot;M_SQRT1_2&quot; &quot;M_SQRT2&quot; on systems with C99 support.</p> </dd>
</dl> <h2>SIGNAL</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;SA_NOCLDSTOP&quot; &quot;SA_NOCLDWAIT&quot; &quot;SA_NODEFER&quot; &quot;SA_ONSTACK&quot; &quot;SA_RESETHAND&quot; &quot;SA_RESTART&quot; &quot;SA_SIGINFO&quot; &quot;SIGABRT&quot; &quot;SIGALRM&quot; &quot;SIGCHLD&quot; &quot;SIGCONT&quot; &quot;SIGFPE&quot; &quot;SIGHUP&quot; &quot;SIGILL&quot; &quot;SIGINT&quot; &quot;SIGKILL&quot; &quot;SIGPIPE&quot; &quot;SIGQUIT&quot; &quot;SIGSEGV&quot; &quot;SIGSTOP&quot; &quot;SIGTERM&quot; &quot;SIGTSTP&quot; &quot;SIGTTIN&quot; &quot;SIGTTOU&quot; &quot;SIGUSR1&quot; &quot;SIGUSR2&quot; &quot;SIG_BLOCK&quot; &quot;SIG_DFL&quot; &quot;SIG_ERR&quot; &quot;SIG_IGN&quot; &quot;SIG_SETMASK&quot; &quot;SIG_UNBLOCK&quot; <p>Added in Perl v5.24:</p> <p>&quot;ILL_ILLOPC&quot; &quot;ILL_ILLOPN&quot; &quot;ILL_ILLADR&quot; &quot;ILL_ILLTRP&quot; &quot;ILL_PRVOPC&quot; &quot;ILL_PRVREG&quot; &quot;ILL_COPROC&quot; &quot;ILL_BADSTK&quot; &quot;FPE_INTDIV&quot; &quot;FPE_INTOVF&quot; &quot;FPE_FLTDIV&quot; &quot;FPE_FLTOVF&quot; &quot;FPE_FLTUND&quot; &quot;FPE_FLTRES&quot; &quot;FPE_FLTINV&quot; &quot;FPE_FLTSUB&quot; &quot;SEGV_MAPERR&quot; &quot;SEGV_ACCERR&quot; &quot;BUS_ADRALN&quot; &quot;BUS_ADRERR&quot; &quot;BUS_OBJERR&quot; &quot;TRAP_BRKPT&quot; &quot;TRAP_TRACE&quot; &quot;CLD_EXITED&quot; &quot;CLD_KILLED&quot; &quot;CLD_DUMPED&quot; &quot;CLD_TRAPPED&quot; &quot;CLD_STOPPED&quot; &quot;CLD_CONTINUED&quot; &quot;POLL_IN&quot; &quot;POLL_OUT&quot; &quot;POLL_MSG&quot; &quot;POLL_ERR&quot; &quot;POLL_PRI&quot; &quot;POLL_HUP&quot; &quot;SI_USER&quot; &quot;SI_QUEUE&quot; &quot;SI_TIMER&quot; &quot;SI_ASYNCIO&quot; &quot;SI_MESGQ&quot;</p> </dd>
</dl> <h2>STAT</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;S_IRGRP&quot; &quot;S_IROTH&quot; &quot;S_IRUSR&quot; &quot;S_IRWXG&quot; &quot;S_IRWXO&quot; &quot;S_IRWXU&quot; &quot;S_ISGID&quot; &quot;S_ISUID&quot; &quot;S_IWGRP&quot; &quot;S_IWOTH&quot; &quot;S_IWUSR&quot; &quot;S_IXGRP&quot; &quot;S_IXOTH&quot; &quot;S_IXUSR&quot;</dd> 
<dt>Macros</dt> 
<dd>&quot;S_ISBLK&quot; &quot;S_ISCHR&quot; &quot;S_ISDIR&quot; &quot;S_ISFIFO&quot; &quot;S_ISLNK&quot; &quot;S_ISREG&quot; &quot;S_ISSOCK&quot;</dd>
</dl> <h2>STDLIB</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;EXIT_FAILURE&quot; &quot;EXIT_SUCCESS&quot; &quot;MB_CUR_MAX&quot; &quot;RAND_MAX&quot;</dd>
</dl> <h2>STDIO</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;BUFSIZ&quot; &quot;EOF&quot; &quot;FILENAME_MAX&quot; &quot;L_ctermid&quot; &quot;L_cuserid&quot; &quot;TMP_MAX&quot;</dd>
</dl> <h2>TIME</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;CLK_TCK&quot; &quot;CLOCKS_PER_SEC&quot;</dd>
</dl> <h2>UNISTD</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;R_OK&quot; &quot;SEEK_CUR&quot; &quot;SEEK_END&quot; &quot;SEEK_SET&quot; &quot;STDIN_FILENO&quot; &quot;STDOUT_FILENO&quot; &quot;STDERR_FILENO&quot; &quot;W_OK&quot; &quot;X_OK&quot;</dd>
</dl> <h2>WAIT</h2>
<dl> 
<dt>Constants</dt> 
<dd>&quot;WNOHANG&quot; &quot;WUNTRACED&quot;</dd>
</dl> <dl> 
<dt>&quot;WNOHANG&quot;</dt> 
<dd>Do not suspend the calling process until a child process changes state but instead return immediately.</dd> 
<dt>&quot;WUNTRACED&quot;</dt> 
<dd>Catch stopped child processes.</dd>
</dl> 
<dl> 
<dt>Macros</dt> 
<dd>&quot;WIFEXITED&quot; &quot;WEXITSTATUS&quot; &quot;WIFSIGNALED&quot; &quot;WTERMSIG&quot; &quot;WIFSTOPPED&quot; &quot;WSTOPSIG&quot;</dd>
</dl> <dl> 
<dt>&quot;WIFEXITED&quot;</dt> 
<dd>WIFEXITED(${^CHILD_ERROR_NATIVE}) returns true if the child process exited normally (exit() or by falling off the end of main())</dd> 
<dt>&quot;WEXITSTATUS&quot;</dt> 
<dd>WEXITSTATUS(${^CHILD_ERROR_NATIVE}) returns the normal exit status of the child process (only meaningful if WIFEXITED(${^CHILD_ERROR_NATIVE}) is true)</dd> 
<dt>&quot;WIFSIGNALED&quot;</dt> 
<dd>WIFSIGNALED(${^CHILD_ERROR_NATIVE}) returns true if the child process terminated because of a signal</dd> 
<dt>&quot;WTERMSIG&quot;</dt> 
<dd>WTERMSIG(${^CHILD_ERROR_NATIVE}) returns the signal the child process terminated for (only meaningful if WIFSIGNALED(${^CHILD_ERROR_NATIVE}) is true)</dd> 
<dt>&quot;WIFSTOPPED&quot;</dt> 
<dd>WIFSTOPPED(${^CHILD_ERROR_NATIVE}) returns true if the child process is currently stopped (can happen only if you specified the WUNTRACED flag to waitpid())</dd> 
<dt>&quot;WSTOPSIG&quot;</dt> 
<dd>WSTOPSIG(${^CHILD_ERROR_NATIVE}) returns the signal the child process was stopped for (only meaningful if WIFSTOPPED(${^CHILD_ERROR_NATIVE}) is true)</dd>
</dl>  <h2>WINSOCK</h2>
<p>(Windows only.)</p>
<dl> 
<dt>Constants</dt> 
<dd>Added in Perl v5.24: <p>&quot;WSAEINTR&quot; &quot;WSAEBADF&quot; &quot;WSAEACCES&quot; &quot;WSAEFAULT&quot; &quot;WSAEINVAL&quot; &quot;WSAEMFILE&quot; &quot;WSAEWOULDBLOCK&quot; &quot;WSAEINPROGRESS&quot; &quot;WSAEALREADY&quot; &quot;WSAENOTSOCK&quot; &quot;WSAEDESTADDRREQ&quot; &quot;WSAEMSGSIZE&quot; &quot;WSAEPROTOTYPE&quot; &quot;WSAENOPROTOOPT&quot; &quot;WSAEPROTONOSUPPORT&quot; &quot;WSAESOCKTNOSUPPORT&quot; &quot;WSAEOPNOTSUPP&quot; &quot;WSAEPFNOSUPPORT&quot; &quot;WSAEAFNOSUPPORT&quot; &quot;WSAEADDRINUSE&quot; &quot;WSAEADDRNOTAVAIL&quot; &quot;WSAENETDOWN&quot; &quot;WSAENETUNREACH&quot; &quot;WSAENETRESET&quot; &quot;WSAECONNABORTED&quot; &quot;WSAECONNRESET&quot; &quot;WSAENOBUFS&quot; &quot;WSAEISCONN&quot; &quot;WSAENOTCONN&quot; &quot;WSAESHUTDOWN&quot; &quot;WSAETOOMANYREFS&quot; &quot;WSAETIMEDOUT&quot; &quot;WSAECONNREFUSED&quot; &quot;WSAELOOP&quot; &quot;WSAENAMETOOLONG&quot; &quot;WSAEHOSTDOWN&quot; &quot;WSAEHOSTUNREACH&quot; &quot;WSAENOTEMPTY&quot; &quot;WSAEPROCLIM&quot; &quot;WSAEUSERS&quot; &quot;WSAEDQUOT&quot; &quot;WSAESTALE&quot; &quot;WSAEREMOTE&quot; &quot;WSAEDISCON&quot; &quot;WSAENOMORE&quot; &quot;WSAECANCELLED&quot; &quot;WSAEINVALIDPROCTABLE&quot; &quot;WSAEINVALIDPROVIDER&quot; &quot;WSAEPROVIDERFAILEDINIT&quot; &quot;WSAEREFUSED&quot;</p> </dd>
</dl>
