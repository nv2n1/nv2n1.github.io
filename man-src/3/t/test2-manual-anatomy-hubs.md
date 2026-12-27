---
title: "Test2::Manual::Anatomy::Hubs(3)"
name: "test2-manual-anatomy-hubs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-anatomy-hubs/"
description: "Test2::Manual::Anatomy::Hubs – Internals documentation for the hub stack, and hubs."
---

<p>Test2::Manual::Anatomy::Hubs – Internals documentation for the hub stack, and hubs.</p> <h2>DESCRIPTION</h2>
<p>This document describes the hub stack, and the hubs it contains. It explains why we have a stack, and when to add/remove hubs from it.</p> <h2>WHAT IS A HUB?</h2>
<p>Test2 is an event system, tools generate events, those events are then processed to modify the testing state (number of tests, number of failures, etc). The hub is responsible for receiving and processing events to record the change in state. All events should eventually reach a destination hub.</p>
<p>The base hub is Test2::Hub. All hub classes should inherit from the base hub class. The base hub class provides several hooks that allow you to monitor or modify events. Hubs are also responsible for forwarding events to the output formatter.</p> <h2>WHY DO WE HAVE A HUB STACK?</h2>
<p>There are cases where it makes sense to have more than one hub:</p>
<dl> 
<dt>subtests</dt> 
<dd>In Test2 subtests are implemented using the hub stack. When you start a subtest a new Test2::Hub::Subtest instance is created and pushed to the stack. Once this is done all calls to &quot;Test2::API::context&quot; will find the new hub and send all events to it. When the subtest tool is complete it will remove the new hub, and send a final subtest event to the parent hub.</dd> 
<dt>testing your test tools</dt> 
<dd>Test2::API::intercept() is implemented using the hub stack. The Test2::API::intercept() function will add an Test2::Hub::Interceptor instance to the stack, any calls to <b>Test2::API::context()</b> will find the new hub, and send it all events. The intercept hub is special in that is has no connection to the parent hub, and usually does not have a formatter.</dd>
</dl> <h2>WHEN SHOULD I ADD A HUB TO THE STACK?</h2>
<p>Any time you want to intercept or block events from affecting the test state. Adding a new hub is essentially a way to create a sandbox where you have absolute control over what events do. Adding a new hub insures that the main test state will not be affected.</p> <h2>WHERE IS THE STACK?</h2>
<p>The stack is an instance of Test2::API::Stack. You can access the global hub stack using &quot;Test2::API::test2_stack&quot;.</p> <h2>WHAT ABOUT THE ROOT HUB?</h2>
<p>The root hub is created automatically as needed. A call to &quot;Test2::API::test2_stack-&gt;top()&quot; will create the root hub if it does not already exist.</p> <h2>HOW DO HUBS HANDLE IPC?</h2>
<p>If the IPC system (Test2::IPC) was not loaded, then IPC is not handled at all. Forking or creating new threads without the IPC system can cause unexpected problems.</p>
<p>All hubs track the PID and Thread ID that was current when they were created. If an event is sent to a hub in a new process/thread the hub will detect this and try to forward the event along to the correct process/thread. This is accomplished using the IPC system.</p> <h2>SEE ALSO</h2>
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
