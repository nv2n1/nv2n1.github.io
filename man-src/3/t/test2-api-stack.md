---
title: "Test2::API::Stack(3)"
name: "test2-api-stack"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-api-stack/"
description: "Test2::API::Stack – Object to manage a stack of Test2::Hub instances."
---

<p>Test2::API::Stack – Object to manage a stack of Test2::Hub instances.</p> <h2>***INTERNALS NOTE***</h2>
<p><b>The internals of this package are subject to change at any time!</b> The public methods provided will not change in backwards incompatible ways, but the underlying implementation details might. <b>Do not break encapsulation here!</b></p> <h2>DESCRIPTION</h2>
<p>This module is used to represent and manage a stack of Test2::Hub objects. Hubs are usually in a stack so that you can push a new hub into place that can intercept and handle events differently than the primary hub.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $stack = Test2::API::Stack-&gt;new;
    my $hub = $stack-&gt;top;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$stack = Test2::API::Stack-&gt;<b>new()</b></dt> 
<dd>This will create a new empty stack instance. All arguments are ignored.</dd> 
<dt>$hub = $stack-&gt;<b>new_hub()</b></dt> 
 
<dt>$hub = $stack-&gt;new_hub(%params)</dt> 
 
<dt>$hub = $stack-&gt;new_hub(%params, class =&gt; $class)</dt> 
<dd>This will generate a new hub and push it to the top of the stack. Optionally you can provide arguments that will be passed into the constructor for the Test2::Hub object. <p>If you specify the &quot;'class' =&gt; $class&quot; argument, the new hub will be an instance of the specified class.</p> <p>Unless your parameters specify 'formatter' or 'ipc' arguments, the formatter and IPC instance will be inherited from the current top hub. You can set the parameters to &quot;undef&quot; to avoid having a formatter or IPC instance.</p> <p>If there is no top hub, and you do not ask to leave IPC and formatter undef, then a new formatter will be created, and the IPC instance from Test2::API will be used.</p> </dd> 
<dt>$hub = $stack-&gt;<b>top()</b></dt> 
<dd>This will return the top hub from the stack. If there is no top hub yet this will create it.</dd> 
<dt>$hub = $stack-&gt;<b>peek()</b></dt> 
<dd>This will return the top hub from the stack. If there is no top hub yet this will return undef.</dd> 
<dt>$stack-&gt;cull</dt> 
<dd>This will call &quot;$hub-&gt;cull&quot; on all hubs in the stack.</dd> 
<dt>@hubs = $stack-&gt;all</dt> 
<dd>This will return all the hubs in the stack as a list.</dd> 
<dt>$stack-&gt;clear</dt> 
<dd>This will completely remove all hubs from the stack. Normally you do not want to do this, but there are a few valid reasons for it.</dd> 
<dt>$stack-&gt;push($hub)</dt> 
<dd>This will push the new hub onto the stack.</dd> 
<dt>$stack-&gt;pop($hub)</dt> 
<dd>This will pop a hub from the stack, if the hub at the top of the stack does not match the hub you expect (passed in as an argument) it will throw an exception.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
