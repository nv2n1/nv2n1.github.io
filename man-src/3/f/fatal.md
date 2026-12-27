---
title: "Fatal(3)"
name: "fatal"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fatal/"
description: "Fatal – Replace functions with equivalents which succeed or die"
---

<p>Fatal – Replace functions with equivalents which succeed or die</p> <h2>SYNOPSIS</h2>
<pre><code>    use Fatal qw(open close);
    open(my $fh, "&lt;", $filename);  # No need to check errors!
    use File::Copy qw(move);
    use Fatal qw(move);
    move($file1, $file2); # No need to check errors!
    sub juggle { . . . }
    Fatal-&gt;import('juggle');</code></pre><h2>BEST PRACTICE</h2>
<p><b>Fatal has been obsoleted by the new autodie pragma.</b> Please use autodie in preference to &quot;Fatal&quot;. autodie supports lexical scoping, throws real exception objects, and provides much nicer error messages.</p>
<p>The use of &quot;:void&quot; with Fatal is discouraged.</p> <h2>DESCRIPTION</h2>
<p>&quot;Fatal&quot; provides a way to conveniently replace functions which normally return a false value when they fail with equivalents which raise exceptions if they are not successful. This lets you use these functions without having to test their return values explicitly on each call. Exceptions can be caught using &quot;eval{}&quot;. See perlfunc and perlvar for details.</p>
<p>The do-or-die equivalents are set up simply by calling Fatal's &quot;import&quot; routine, passing it the names of the functions to be replaced. You may wrap both user-defined functions and overridable CORE operators (except &quot;exec&quot;, &quot;system&quot;, &quot;print&quot;, or any other built-in that cannot be expressed via prototypes) in this way.</p>
<p>If the symbol &quot;:void&quot; appears in the import list, then functions named later in that import list raise an exception only when these are called in void context--that is, when their return values are ignored. For example</p>

<pre>    use Fatal qw/:void open close/;
    # properly checked, so no exception raised on error
    if (not open(my $fh, '&lt;', '/bogotic') {
        warn &quot;Can't open /bogotic: $!&quot;;
    }
    # not checked, so error raises an exception
    close FH;
</pre>
<p>The use of &quot;:void&quot; is discouraged, as it can result in exceptions not being thrown if you <i>accidentally</i> call a method without void context. Use autodie instead if you need to be able to disable autodying/Fatal behaviour for a small block of code.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Bad subroutine name for Fatal: %s</dt> 
<dd>You've called &quot;Fatal&quot; with an argument that doesn't look like a subroutine name, nor a switch that this version of Fatal understands.</dd> 
<dt>%s is not a Perl subroutine</dt> 
<dd>You've asked &quot;Fatal&quot; to try and replace a subroutine which does not exist, or has not yet been defined.</dd> 
<dt>%s is neither a builtin, nor a Perl subroutine</dt> 
<dd>You've asked &quot;Fatal&quot; to replace a subroutine, but it's not a Perl built-in, and &quot;Fatal&quot; couldn't find it as a regular subroutine. It either doesn't exist or has not yet been defined.</dd> 
<dt>Cannot make the non-overridable %s fatal</dt> 
<dd>You've tried to use &quot;Fatal&quot; on a Perl built-in that can't be overridden, such as &quot;print&quot; or &quot;system&quot;, which means that &quot;Fatal&quot; can't help you, although some other modules might. See the &quot;SEE ALSO&quot; section of this documentation.</dd> 
<dt>Internal error: %s</dt> 
<dd>You've found a bug in &quot;Fatal&quot;. Please report it using the &quot;perlbug&quot; command.</dd>
</dl> <h2>BUGS</h2>
<p>&quot;Fatal&quot; clobbers the context in which a function is called and always makes it a scalar context, except when the &quot;:void&quot; tag is used. This problem does not exist in autodie.</p>
<p>&quot;Used only once&quot; warnings can be generated when &quot;autodie&quot; or &quot;Fatal&quot; is used with package filehandles (eg, &quot;FILE&quot;). It's strongly recommended you use scalar filehandles instead.</p> <h2>AUTHOR</h2>
<p>Original module by Lionel Cons (CERN).</p>
<p>Prototype updates by Ilya Zakharevich &lt;ilya@math.ohio-state.edu&gt;.</p>
<p>autodie support, bugfixes, extended diagnostics, &quot;system&quot; support, and major overhauling by Paul Fenwick &lt;pjf@perltraining.com.au&gt;</p> <h2>LICENSE</h2>
<p>This module is free software, you may distribute it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>autodie for a nicer way to use lexical Fatal.</p>
<p>IPC::System::Simple for a similar idea for calls to system() and backticks.</p>
