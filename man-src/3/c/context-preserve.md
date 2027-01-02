---
title: "Context::Preserve(3)"
name: "context-preserve"
section: "3"
letter: "c"
url: "/docs/linux/man/3-context-preserve/"
description: "Context::Preserve – Run code after a subroutine call, preserving the context the subroutine would have seen if it were the last statement in the caller"
---

<p>Context::Preserve – Run code after a subroutine call, preserving the context the subroutine would have seen if it were the last statement in the caller</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<p>Have you ever written this?</p><pre><code>    my ($result, @result);
    # run a sub in the correct context
    if(!defined wantarray){
        some::code();
    }
    elsif(wantarray){
        @result = some::code();
    }
    else {
        $result = some::code();
    }
  
    # do something after some::code
    $_ += 42 for (@result, $result);
  
    # finally return the correct value
    if(!defined wantarray){
        return;
    }
    elsif(wantarray){
        return @result;
    }
    else {
        return $result;
    }</code></pre><p>Now you can just write this instead:</p><pre><code>  use Context::Preserve;
  return preserve_context { some::code() }
             after =&gt; sub { $_ += 42 for @_ };</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes you need to call a function, get the results, act on the results, then return the result of the function. This is painful because of contexts; the original function can behave different if it's called in void, scalar, or list context. You can ignore the various cases and just pick one, but that's fragile. To do things right, you need to see which case you're being called in, and then call the function in that context. This results in 3 code paths, which is a pain to type in (and maintain).</p>
<p>This module automates the process. You provide a coderef that is the &quot;original function&quot;, and another coderef to run after the original runs. You can modify the return value (aliased to @_) here, and do whatever else you need to do. &quot;wantarray&quot; is correct inside both coderefs; in &quot;after&quot;, though, the return value is ignored and the value &quot;wantarray&quot; returns is related to the context that the original function was called in.</p> <h2>EXPORT</h2>
<p>&quot;preserve_context&quot;</p> <h2>FUNCTIONS</h2> <h3>preserve_context { original } [after|replace] =&gt; sub { after }</h3>
<p>Invokes &quot;original&quot; in the same context as &quot;preserve_context&quot; was called in, save the results, runs &quot;after&quot; in the same context, then returns the result of &quot;original&quot; (or &quot;after&quot; if &quot;replace&quot; is used).</p>
<p>If the second argument is &quot;after&quot;, then you can modify @_ to affect the return value. &quot;after&quot;'s return value is ignored.</p>
<p>If the second argument is &quot;replace&quot;, then modifying @_ doesn't do anything. The return value of &quot;after&quot; is returned from &quot;preserve_context&quot; instead.</p>
<p>Run &quot;preserve_context&quot; like this:</p>

<pre>  sub whatever {
      ...
      return preserve_context { orginal_function() }
                 after =&gt; sub { modify @_          };
  }
  or
  sub whatever {
      ...
      return preserve_context   { orginal_function() }
                 replace =&gt; sub { return @new_return };
  }
</pre>
<p>Note that there's no comma between the first block and the &quot;after =&gt;&quot; part. This is how perl parses functions with the &quot;(&amp;@)&quot; prototype. The alternative is to say:</p>

<pre>      preserve_context(sub { original }, after =&gt; sub { after });
</pre>
<p>You can pick the one you like, but I think the first version is much prettier.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Context-Preserve&gt; (or bug-Context-Preserve@rt.cpan.org &lt;mailto:bug-Context-Preserve@rt.cpan.org&gt;).</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &lt;jrockway@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
