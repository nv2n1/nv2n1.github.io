---
title: "Test2::Manual::Testing::Todo(3)"
name: "test2-manual-testing-todo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-testing-todo/"
description: "Test2::Manual::Testing::Todo – Tutorial for marking tests as TODO."
---

<p>Test2::Manual::Testing::Todo – Tutorial for marking tests as TODO.</p> <h2>DESCRIPTION</h2>
<p>This tutorial covers the process of marking tests as TODO. It also describes how TODO works under the hood.</p> <h2>THE TOOL</h2>
<pre>    use Test2::Tools::Basic qw/todo/;
</pre> <h3>TODO BLOCK</h3>
<p>This form is low-magic. All tests inside the block are marked as todo, tests outside the block are not todo. You do not need to do any variable management. The flaw with this form is that it adds a couple levels to the stack, which can break some high-magic tests.</p>
<p>Overall this is the preferred form unless you have a special case that requires the variable form.</p>

<pre>    todo &quot;Reason for the todo&quot; =&gt; sub {
        ok(0, &quot;fail but todo&quot;);
        ...
    };
</pre> <h3>TODO VARIABLE</h3>
<p>This form maintains the todo scope for the life of the variable. This is useful for tests that are sensitive to scope changes. This closely emulates the Test::More style which localized the $TODO package variable. Once the variable is destroyed (set it to undef, scope end, etc) the TODO state ends.</p>

<pre>    my $todo = todo &quot;Reason for the todo&quot;;
    ok(0, &quot;fail but todo&quot;);
    ...
    $todo = undef;
</pre> <h2>MANUAL TODO EVENTS</h2>
<pre>    use Test2::API qw/context/;
    sub todo_ok {
        my ($bool, $name, $todo) = @_;
        my $ctx = context();
        $ctx-&gt;send_event('Ok', pass =&gt; $bool, effective_pass =&gt; 1, todo =&gt; $todo);
        $ctx-&gt;release;
        return $bool;
    }
</pre>
<p>The Test2::Event::Ok event has a &quot;todo&quot; field which should have the todo reason. The event also has the &quot;pass&quot; and &quot;effective_pass&quot; fields. The &quot;pass&quot; field is the actual pass/fail value. The &quot;effective_pass&quot; is used to determine if the event is an actual failure (should always be set tot true with todo).</p> <h2>HOW THE TODO TOOLS WORK UNDER THE HOOD</h2>
<p>The Test2::Todo library gets the current Test2::Hub instance and adds a filter. The filter that is added will set the &quot;todo&quot; and &quot;effective_pass&quot; fields on any Test2::Event::Ok events that pass through the hub. The filter also converts Test2::Event::Diag events into Test2::Event::Note events.</p> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
