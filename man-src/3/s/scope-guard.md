---
title: "Scope::Guard(3)"
name: "scope-guard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scope-guard/"
description: "Scope::Guard – lexically-scoped resource management"
---

<p>Scope::Guard – lexically-scoped resource management</p> <h2>SYNOPSIS</h2>
<pre><code>    my $guard = guard { ... };
      # or
    my $guard = scope_guard \&amp;handler;
      # or
    my $guard = Scope::Guard-&gt;new(sub { ... });
    $guard-&gt;dismiss(); # disable the handler</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a convenient way to perform cleanup or other forms of resource management at the end of a scope. It is particularly useful when dealing with exceptions: the &quot;Scope::Guard&quot; constructor takes a reference to a subroutine that is guaranteed to be called even if the thread of execution is aborted prematurely. This effectively allows lexically-scoped &quot;promises&quot; to be made that are automatically honoured by perl's garbage collector.</p>
<p>For more information, see: &lt;http://www.drdobbs.com/cpp/184403758&gt;</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $guard = Scope::Guard-&gt;new(sub { ... });
      # or
    my $guard = Scope::Guard-&gt;new(\&amp;handler);
</pre>
<p>The &quot;new&quot; method creates a new &quot;Scope::Guard&quot; object which calls the supplied handler when its &quot;DESTROY&quot; method is called, typically at the end of the scope.</p> <h3>dismiss</h3>
<pre>    $guard-&gt;dismiss();
      # or
    $guard-&gt;dismiss(1);
</pre>
<p>&quot;dismiss&quot; detaches the handler from the &quot;Scope::Guard&quot; object. This revokes the &quot;promise&quot; to call the handler when the object is destroyed.</p>
<p>The handler can be re-enabled by calling:</p>

<pre>    $guard-&gt;dismiss(0);
</pre> <h2>EXPORTS</h2> <h3>guard</h3>
<p>&quot;guard&quot; takes a block and returns a new &quot;Scope::Guard&quot; object. It can be used as a shorthand for:</p>

<pre>    Scope::Guard-&gt;new(...)
</pre>
<p>e.g.</p>

<pre>    my $guard = guard { ... };
</pre>
<p>Note: calling &quot;guard&quot; anonymously, i.e. in void context, will raise an exception. This is because anonymous guards are destroyed <b>immediately</b> (rather than at the end of the scope), which is unlikely to be the desired behaviour.</p> <h3>scope_guard</h3>
<p>&quot;scope_guard&quot; is the same as &quot;guard&quot;, but it takes a code ref rather than a block. e.g.</p>

<pre>    my $guard = scope_guard \&amp;handler;
</pre>
<p>or:</p>

<pre>    my $guard = scope_guard sub { ... };
</pre>
<p>or:</p>

<pre>    my $guard = scope_guard $handler;
</pre>
<p>As with &quot;guard&quot;, calling &quot;scope_guard&quot; in void context will raise an exception.</p> <h2>VERSION</h2>
<p>0.21</p> <h2>SEE ALSO</h2>
<ul> <li>B::Hooks::EndOfScope</li> <li>End</li> <li>Guard</li> <li>Hook::Scope</li> <li>Object::Destroyer</li> <li>Perl::AtEndOfScope</li> <li>ReleaseAction</li> <li>Scope::local_OnExit</li> <li>Scope::OnExit</li> <li>Sub::ScopeFinalizer</li> <li>Value::Canary</li>
</ul> <h2>AUTHOR</h2>
<p>chocolateboy &lt;chocolate@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2015, chocolateboy.</p>
<p>This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
