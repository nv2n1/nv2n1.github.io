---
title: "Monkey::Patch(3)"
name: "monkey-patch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monkey-patch/"
description: "Monkey::Patch – Scoped monkeypatching (you can at least play nice)"
---

<p>Monkey::Patch – Scoped monkeypatching (you can at least play nice)</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>    use Monkey::Patch qw(:all);
    sub some_subroutine {
        my $pkg = patch_class 'Some::Class' =&gt; 'something' =&gt; sub {
            my $original = shift;
            say "Whee!";
            $original-&gt;(@_);
        };
        Some::Class-&gt;something(); # says Whee! and does whatever
        undef $pkg;
        Some::Class-&gt;something(); # no longer says Whee! 
        my $obj = Some::Class-&gt;new;
        my $obj2 = Some::Class-&gt;new;
        my $whoah = patch_object $obj, 'twiddle' =&gt; sub {
            my $original = shift;
            my $self     = shift;
            say "Whoah!";
            $self-&gt;$original(@_);
        };
        $obj-&gt;twiddle();  # says Whoah!
        $obj2-&gt;twiddle(); # doesn't
        $obj-&gt;twiddle()   # still does
        undef $whoah;
        $obj-&gt;twiddle();  # but not any more</code></pre><h2>SUBROUTINES</h2>
<p>The following subroutines are available (either individually or via :all)</p> <h3>patch_package (package, subname, code)</h3>
<p>Wraps &quot;package&quot;'s subroutine named &lt;subname&gt; with your &lt;code&gt;. Your code receives the original subroutine as its first argument, followed by any arguments the subroutine would have normally gotten. You can always call the subroutine ref your received; if there was no subroutine by that name, the coderef will simply do nothing.</p> <h3>patch_class (class, methodname, code)</h3>
<p>Just like &quot;patch_package&quot;, except that the @ISA chain is walked when you try to call the original subroutine if there wasn't any subroutine by that name in the package.</p> <h3>patch_object (object, methodname, code)</h3>
<p>Just like &quot;patch_class&quot;, except that your code will only get called on the object you pass, not the entire class.</p> <h2>HANDLES</h2>
<p>All the &quot;patch&quot; functions return a handle object. As soon as you lose the value of the handle (by calling in void context, assigning over the variable, undeffing the variable, letting it go out of scope, etc), the monkey patch is unwrapped. You can stack monkeypatches and let go of the handles in any order; they obey a stack discipline, and the most recent valid monkeypatch will always be called. Calling the &quot;original&quot; argument to your wrapper routine will always call the next-most-recent monkeypatched version (or, the original subroutine, of course).</p> <h2>BUGS</h2>
<p>This magic is only faintly black, but mucking around with the symbol table is not for the faint of heart. Help make this module better by reporting any strange behavior that you see!</p>
