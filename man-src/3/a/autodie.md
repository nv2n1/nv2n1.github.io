---
title: "autodie(3)"
name: "autodie"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodie/"
description: "autodie – Replace functions with ones that succeed or die with lexical scope"
---

<p>autodie – Replace functions with ones that succeed or die with lexical scope</p> <h2>SYNOPSIS</h2>
<pre><code>    use autodie;            # Recommended: implies 'use autodie qw(:default)'
    use autodie qw(:all);   # Recommended more: defaults and system/exec.
    use autodie qw(open close);   # open/close succeed or die
    open(my $fh, "&lt;", $filename); # No need to check!
    {
        no autodie qw(open);          # open failures won't die
        open(my $fh, "&lt;", $filename); # Could fail silently!
        no autodie;                   # disable all autodies
    }
    
    print "Hello World" or die $!;    # autodie DOESN'T check print!</code></pre><h2>DESCRIPTION</h2>
<pre>        bIlujDI' yIchegh()Qo'; yIHegh()!
        It is better to die() than to return() in failure.
                -- Klingon programming proverb.
</pre>
<p>The &quot;autodie&quot; pragma provides a convenient way to replace functions that normally return false on failure with equivalents that throw an exception on failure.</p>
<p>The &quot;autodie&quot; pragma has <i>lexical scope</i>, meaning that functions and subroutines altered with &quot;autodie&quot; will only change their behaviour until the end of the enclosing block, file, or &quot;eval&quot;.</p>
<p>If &quot;system&quot; is specified as an argument to &quot;autodie&quot;, then it uses IPC::System::Simple to do the heavy lifting. See the description of that module for more information.</p> <h2>EXCEPTIONS</h2>
<p>Exceptions produced by the &quot;autodie&quot; pragma are members of the autodie::exception class. The preferred way to work with these exceptions under Perl 5.10 is as follows:</p>

<pre>    eval {
        use autodie;
        open(my $fh, '&lt;', $some_file);
        my @records = &lt;$fh&gt;;
        # Do things with @records...
        close($fh);
    };
    if ($@ and $@-&gt;isa('autodie::exception')) {
        if ($@-&gt;matches('open')) { print &quot;Error from open\n&quot;;   }
        if ($@-&gt;matches(':io' )) { print &quot;Non-open, IO error.&quot;; }
    } elsif ($@) {
        # A non-autodie exception.
    }
</pre>
<p>See autodie::exception for further information on interrogating exceptions.</p> <h2>CATEGORIES</h2>
<p>Autodie uses a simple set of categories to group together similar built-ins. Requesting a category type (starting with a colon) will enable autodie for all built-ins beneath that category. For example, requesting &quot;:file&quot; will enable autodie for &quot;close&quot;, &quot;fcntl&quot;, &quot;open&quot; and &quot;sysopen&quot;.</p>
<p>The categories are currently:</p>

<pre>    :all
        :default
            :io
                read
                seek
                sysread
                sysseek
                syswrite
                :dbm
                    dbmclose
                    dbmopen
                :file
                    binmode
                    close
                    chmod
                    chown
                    fcntl
                    flock
                    ioctl
                    open
                    sysopen
                    truncate
                :filesys
                    chdir
                    closedir
                    opendir
                    link
                    mkdir
                    readlink
                    rename
                    rmdir
                    symlink
                    unlink
                :ipc
                    kill
                    pipe
                    :msg
                        msgctl
                        msgget
                        msgrcv
                        msgsnd
                    :semaphore
                        semctl
                        semget
                        semop
                    :shm
                        shmctl
                        shmget
                        shmread
                :socket
                    accept
                    bind
                    connect
                    getsockopt
                    listen
                    recv
                    send
                    setsockopt
                    shutdown
                    socketpair
            :threads
                fork
        :system
            system
            exec
</pre>
<p>Note that while the above category system is presently a strict hierarchy, this should not be assumed.</p>
<p>A plain &quot;use autodie&quot; implies &quot;use autodie qw(:default)&quot;. Note that &quot;system&quot; and &quot;exec&quot; are not enabled by default. &quot;system&quot; requires the optional IPC::System::Simple module to be installed, and enabling &quot;system&quot; or &quot;exec&quot; will invalidate their exotic forms. See &quot;BUGS&quot; below for more details.</p>
<p>The syntax:</p>

<pre>    use autodie qw(:1.994);
</pre>
<p>allows the &quot;:default&quot; list from a particular version to be used. This provides the convenience of using the default methods, but the surety that no behavioral changes will occur if the &quot;autodie&quot; module is upgraded.</p>
<p>&quot;autodie&quot; can be enabled for all of Perl's built-ins, including &quot;system&quot; and &quot;exec&quot; with:</p>

<pre>    use autodie qw(:all);
</pre> <h2>FUNCTION SPECIFIC NOTES</h2> <h3>print</h3>
<p>The autodie pragma <b>does not check calls to </b><b>&quot;print&quot;</b>.</p> <h3>flock</h3>
<p>It is not considered an error for &quot;flock&quot; to return false if it fails due to an &quot;EWOULDBLOCK&quot; (or equivalent) condition. This means one can still use the common convention of testing the return value of &quot;flock&quot; when called with the &quot;LOCK_NB&quot; option:</p>

<pre>    use autodie;
    if ( flock($fh, LOCK_EX | LOCK_NB) ) {
        # We have a lock
    }
</pre>
<p>Autodying &quot;flock&quot; will generate an exception if &quot;flock&quot; returns false with any other error.</p> <h3>system/exec</h3>
<p>The &quot;system&quot; built-in is considered to have failed in the following circumstances:</p>
<ul> <li>The command does not start.</li> <li>The command is killed by a signal.</li> <li>The command returns a non-zero exit value (but see below).</li>
</ul>
<p>On success, the autodying form of &quot;system&quot; returns the <i>exit value</i> rather than the contents of $?.</p>
<p>Additional allowable exit values can be supplied as an optional first argument to autodying &quot;system&quot;:</p>

<pre>    system( [ 0, 1, 2 ], $cmd, @args);  # 0,1,2 are good exit values
</pre>
<p>&quot;autodie&quot; uses the IPC::System::Simple module to change &quot;system&quot;. See its documentation for further information.</p>
<p>Applying &quot;autodie&quot; to &quot;system&quot; or &quot;exec&quot; causes the exotic forms &quot;system { $cmd } @args &quot; or &quot;exec { $cmd } @args&quot; to be considered a syntax error until the end of the lexical scope. If you really need to use the exotic form, you can call &quot;CORE::system&quot; or &quot;CORE::exec&quot; instead, or use &quot;no autodie qw(system exec)&quot; before calling the exotic form.</p> <h2>GOTCHAS</h2>
<p>Functions called in list context are assumed to have failed if they return an empty list, or a list consisting only of a single undef element.</p>
<p>Some builtins (e.g. &quot;chdir&quot; or &quot;truncate&quot;) has a call signature that cannot completely be represented with a Perl prototype. This means that some valid Perl code will be invalid under autodie. As an example:</p>

<pre>  chdir(BAREWORD);
</pre>
<p>Without autodie (and assuming BAREWORD is an open filehandle/dirhandle) this is a valid call to chdir. But under autodie, &quot;chdir&quot; will behave like it had the prototype &quot;;$&quot; and thus BAREWORD will be a syntax error (under &quot;use strict&quot;. Without strict, it will interpreted as a filename).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>:void cannot be used with lexical scope</dt> 
<dd>The &quot;:void&quot; option is supported in Fatal, but not &quot;autodie&quot;. To workaround this, &quot;autodie&quot; may be explicitly disabled until the end of the current block with &quot;no autodie&quot;. To disable autodie for only a single function (eg, open) use &quot;no autodie qw(open)&quot;. <p>&quot;autodie&quot; performs no checking of called context to determine whether to throw an exception; the explicitness of error handling with &quot;autodie&quot; is a deliberate feature.</p> </dd> 
<dt>No user hints defined for %s</dt> 
<dd>You've insisted on hints for user-subroutines, either by pre-pending a &quot;!&quot; to the subroutine name itself, or earlier in the list of arguments to &quot;autodie&quot;. However the subroutine in question does not have any hints available.</dd>
</dl>
<p>See also &quot;DIAGNOSTICS&quot; in Fatal.</p> <h2>Tips and Tricks</h2> <h3>Importing autodie into another namespace than &quot;caller&quot;</h3>
<p>It is possible to import autodie into a different namespace by using Import::Into. However, you have to pass a &quot;caller depth&quot; (rather than a package name) for this to work correctly.</p> <h2>BUGS</h2>
<p>&quot;Used only once&quot; warnings can be generated when &quot;autodie&quot; or &quot;Fatal&quot; is used with package filehandles (eg, &quot;FILE&quot;). Scalar filehandles are strongly recommended instead.</p>
<p>When using &quot;autodie&quot; or &quot;Fatal&quot; with user subroutines, the declaration of those subroutines must appear before the first use of &quot;Fatal&quot; or &quot;autodie&quot;, or have been exported from a module. Attempting to use &quot;Fatal&quot; or &quot;autodie&quot; on other user subroutines will result in a compile-time error.</p>
<p>Due to a bug in Perl, &quot;autodie&quot; may &quot;lose&quot; any format which has the same name as an autodying built-in or function.</p>
<p>&quot;autodie&quot; may not work correctly if used inside a file with a name that looks like a string eval, such as <i>eval (3)</i>.</p> <h3>autodie and string eval</h3>
<p>Due to the current implementation of &quot;autodie&quot;, unexpected results may be seen when used near or with the string version of eval. <i>None of these bugs exist when using block eval</i>.</p>
<p>Under Perl 5.8 only, &quot;autodie&quot; <i>does not</i> propagate into string &quot;eval&quot; statements, although it can be explicitly enabled inside a string &quot;eval&quot;.</p>
<p>Under Perl 5.10 only, using a string eval when &quot;autodie&quot; is in effect can cause the autodie behaviour to leak into the surrounding scope. This can be worked around by using a &quot;no autodie&quot; at the end of the scope to explicitly remove autodie's effects, or by avoiding the use of string eval.</p>
<p><i>None of these bugs exist when using block eval</i>. The use of &quot;autodie&quot; with block eval is considered good practice.</p> <h3>REPORTING BUGS</h3>
<p>Please report bugs via the GitHub Issue Tracker at &lt;https://github.com/pjf/autodie/issues&gt;.</p> <h2>FEEDBACK</h2>
<p>If you find this module useful, please consider rating it on metacpan at &lt;https://metacpan.org/pod/autodie&gt; .</p>
<p>The module author loves to hear how &quot;autodie&quot; has made your life better (or worse). Feedback can be sent to &lt;pjf@perltraining.com.au&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright 2008-2009, Paul Fenwick &lt;pjf@perltraining.com.au&gt;</p> <h2>LICENSE</h2>
<p>This module is free software. You may distribute it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Fatal, autodie::exception, autodie::hints, IPC::System::Simple</p>
<p><i>Perl tips, autodie</i> at &lt;http://perltraining.com.au/tips/2008-08-20.html&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Mark Reed and Roland Giersig -- Klingon translators.</p>
<p>See the <i>AUTHORS</i> file for full credits. The latest version of this file can be found at &lt;https://github.com/pjf/autodie/tree/master/AUTHORS&gt; .</p>
