---
title: "Test2::Todo(3)"
name: "test2-todo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-todo/"
description: "Test2::Todo – TODO extension for Test2."
---

<p>Test2::Todo – TODO extension for Test2.</p> <h2>DESCRIPTION</h2>
<p>This is an object that lets you create and manage TODO states for tests. This is an extension, not a plugin or a tool. This library can be used by plugins and tools to manage todo states.</p>
<p>If you simply want to write a todo test then you should look at the &quot;todo&quot; function provided by Test2::Tools::Basic.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Todo;
    # Start the todo
    my $todo = Test2::Todo-&gt;new(reason =&gt; 'Fix later');
    # Will be considered todo, so suite still passes
    ok(0, "oops");
    # End the todo
    $todo-&gt;end;
    # TODO has ended, this test will actually fail.
    ok(0, "oops");</code></pre><h2>CONSTRUCTION OPTIONS</h2>
<dl> 
<dt>reason (required)</dt> 
<dd>The reason for the todo, this can be any defined value.</dd> 
<dt>hub (optional)</dt> 
<dd>The hub to which the TODO state should be applied. If none is provided then the current global hub is used.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>$todo-&gt;end</dt> 
<dd>End the todo state.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>$count = Test2::Todo-&gt;hub_in_todo($hub)</dt> 
<dd>If the hub has any todo objects this will return the total number of them. If the hub has no todo objects it will return 0.</dd>
</dl> <h2>OTHER NOTES</h2> <h3>How it works</h3>
<p>When an instance is created a filter sub is added to the Test2::Hub. This filter will set the &quot;todo&quot; and &quot;diag_todo&quot; attributes on all events as they come in. When the instance is destroyed, or end() is called, the filter is removed.</p>
<p>When a new hub is pushed (such as when a subtest is started) the new hub will inherit the filter, but it will only set &quot;diag_todo&quot;, it will not set &quot;todo&quot; on events in child hubs.</p> <h3>$todo-&gt;end is called at destruction</h3>
<p>If your $todo object falls out of scope and gets garbage collected, the todo will end.</p> <h3>Can I use multiple instances?</h3>
<p>Yes. The most recently created one that is still active will win.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
