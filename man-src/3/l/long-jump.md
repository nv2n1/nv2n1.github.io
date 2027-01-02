---
title: "Long::Jump(3)"
name: "long-jump"
section: "3"
letter: "l"
url: "/docs/linux/man/3-long-jump/"
description: "Long::Jump – Mechanism for returning to a specific point from a deeply nested stack."
---

<p>Long::Jump – Mechanism for returning to a specific point from a deeply nested stack.</p> <h2>DESCRIPTION</h2>
<p>This module essentially provides a multi-level return. You can mark a spot with setjump() and then unwind the stack back to that point from any nested stack frame by name using longjump(). You can also provide a list of return values.</p>
<p>This is not quite a match for C's long jump, but it is &quot;close enough&quot;. It is safer than C's jump in that it only lets you escape frames by going up the stack, you cannot jump in other ways.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Long::Jump qw/setjump longjump/;
    my $out = setjump foo =&gt; sub {
        bar();
        ...; # Will never get here
    };
    is($out, [qw/x y z/], "Got results of the long jump");
    $out = setjump foo =&gt; sub {
        print "Not calling longjump";
    };
    is($out, undef, "longjump was not called so we got an undef response");
    sub bar {
        baz();
        return 'bar'; # Will never get here
    }
    sub baz {
        bat();
        return 'baz'; # Will never get here
    }
    sub bat {
        my @out = qw/x y z/;
        longjump foo =&gt; @out;
        return 'bat'; # Will never get here
    }</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$out = setjump($NAME, sub { ... })</dt> 
 
<dt>$out = setjump $NAME, sub { ... }</dt> 
 
<dt>$out = setjump($NAME =&gt; sub { ... })</dt> 
 
<dt>$out = setjump $NAME =&gt; sub { ... }</dt> 
<dd>Set a named point to which you will return when calling longjump(). $out will be &quot;undef&quot; if longjump() was not called. $out will be an arrayref if longjump() was called. The $out arrayref will be empty, but present if longjump() is called without any return values. <p>The return value will always be false if &quot;longjump&quot; was not called, and will always be true if it was called.</p> <p>You cannot nest multiple jump points with the same name, but you can nest multiple jump points if they have unqiue names. longjump() will always jump to the correct name.</p> </dd> 
<dt>longjump($NAME)</dt> 
 
<dt>longjump $NAME</dt> 
 
<dt>longjump($NAME, @RETURN_LIST)</dt> 
 
<dt>longjump($NAME =&gt; @RETURN_LIST)</dt> 
 
<dt>longjump $NAME =&gt; @RETURN_LIST</dt> 
<dd>Jump to the named point, optionally with values to return. This will throw exceptions if you use an invalid $NAME, which includes the case of calling it without a set jump point.</dd> 
<dt>$bool = havejump($NAME)</dt> 
 
<dt>$bool = havejump $NAME</dt> 
<dd>Check if a jump point with the given $NAME is currently set somewhere on the call stack. Returns a true value (1) if the named jump point is active and would be reachable via longjump($NAME), otherwise returns false (0). <p>This is useful for code that wants to conditionally call longjump() only when an enclosing setjump() is actually present, avoiding the exception that would be thrown for an unknown name.</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Long-Jump can be found at <i>https://github.com/exodist/Long-Jump/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2018 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
