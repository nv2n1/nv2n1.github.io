---
title: "Test2::Manual::Anatomy::EndToEnd(3)"
name: "test2-manual-anatomy-endtoend"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-anatomy-endtoend/"
description: "Test2::Manual::Anatomy::EndToEnd – Overview of Test2 from load to finish."
---

<p>Test2::Manual::Anatomy::EndToEnd – Overview of Test2 from load to finish.</p> <h2>DESCRIPTION</h2>
<p>This is a high level overview of everything from loading Test2 through the end of a test script.</p> <h2>WHAT HAPPENS WHEN I LOAD THE API?</h2>
<pre>    use Test2::API qw/context/;
</pre>
<dl> 
<dt>A singleton instance of Test2::API::Instance is created.</dt> 
<dd>You have no access to this, it is an implementation detail.</dd> 
<dt>Several API functions are defined that use the singleton instance.</dt> 
<dd>You can import these functions, or use them directly.</dd> 
<dt>Then what?</dt> 
<dd>It waits... <p>The API intentionally does as little as possible. At this point something can still change the formatter, load Test2::IPC, or have other global effects that need to be done before the first Test2::API::Context is created. Once the first Test2::API::Context is created the API will finish initialization.</p> <p>See &quot;WHAT HAPPENS WHEN I ACQUIRE A CONTEXT?&quot; for more information.</p> </dd>
</dl> <h2>WHAT HAPPENS WHEN I USE A TOOL?</h2>
<p>This section covers the basic workflow all tools such as ok() must follow.</p>

<pre>    sub ok($$) {
        my ($bool, $name) = @_;
        my $ctx = context();
        my $event = $ctx-&gt;send_event('Ok', pass =&gt; $bool, name =&gt; $name);
        ...
        $ctx-&gt;release;
        return $bool;
    }
    ok(1, &quot;1 is true&quot;);
</pre>
<dl> 
<dt>A tool function is run.</dt> 
<dd> <pre>    ok(1, &quot;1 is true&quot;);
    </pre> </dd> 
<dt>The tool acquires a context object.</dt> 
<dd> <pre>    my $ctx = context();
    </pre> <p>See &quot;WHAT HAPPENS WHEN I ACQUIRE A CONTEXT?&quot; for more information.</p> </dd> 
<dt>The tool uses the context object to create, send, and return events.</dt> 
<dd>See &quot;WHAT HAPPENS WHEN I SEND AN EVENT?&quot; for more information.  <pre>    my $event = $ctx-&gt;send_event('Ok', pass =&gt; $bool, name =&gt; $name);
    </pre> </dd> 
<dt>When done the tool MUST release the context.</dt> 
<dd>See &quot;WHAT HAPPENS WHEN I RELEASE A CONTEXT?&quot; for more information.  <pre>    $ctx-&gt;release();
    </pre> </dd> 
<dt>The tool returns.</dt> 
<dd> <pre>    return $bool;
    </pre> </dd>
</dl> <h2>WHAT HAPPENS WHEN I ACQUIRE A CONTEXT?</h2>
<pre>    my $ctx = context();
</pre>
<p>These actions may not happen exactly in this order, but that is an implementation detail. For the purposes of this document this order is used to help the reader understand the flow.</p>
<dl> 
<dt>$!, $@, $? and $^E are captured and preserved.</dt> 
<dd>Test2 makes a point to preserve the values of $!, $@, $? and $^E such that the test tools do not modify these variables unexpectedly. They are captured first thing so that they can be restored later.</dd> 
<dt>The API state is changed to 'loaded'.</dt> 
<dd>The 'loaded' state means that test tools have already started running. This is important as some plugins need to take effect before any tests are run. This state change only happens the first time a context is acquired, and may trigger some hooks defined by plugins to run.</dd> 
<dt>The current hub is found.</dt> 
<dd>A context attaches itself to the current Test2::Hub. If there is no current hub then the root hub will be initialized. This will also initialize the hub stack if necessary.</dd> 
<dt>Context acquire hooks fire.</dt> 
<dd>It is possible to create global, or hub-specific hooks that fire whenever a context is acquired, these hooks will fire now. These hooks fire even if there is an existing context.</dd> 
<dt>Any existing context is found.</dt> 
<dd>If the current hub already has a context then a clone of it will be used instead of a completely new context. This is important because it allows nested tools to inherit the context used by parent tools.</dd> 
<dt>Stack depth is measured.</dt> 
<dd>Test2 makes a point to catch mistakes in how the context is used. The stack depth is used to accomplish this. If there is an existing context the depth will be checked against the one found here. If the old context has the same stack depth, or a shallower one, it means a tool is misbehaving and did not clean up the context when it was done, in which case the old context will be cleaned up, and a warning issued.</dd> 
<dt>A new context is created (if no existing context was found)</dt> 
<dd>If there is no existing context, a new one will be created using the data collected so far.</dd> 
<dt>Context init hooks fire (if no existing context was found)</dt> 
<dd>If a new context was created, context-creation hooks will fire.</dd> 
<dt>$!, $@, $?, and $^E are restored.</dt> 
<dd>We make sure $!, $@, $?, and $^E are unchanged at this point so that changes we made will not affect anything else. This is done in case something inside the context construction accidentally changed these vars.</dd> 
<dt>The context is returned.</dt> 
<dd>You have a shiny new context object, or a clone of the existing context.</dd>
</dl> <h2>WHAT HAPPENS WHEN I SEND AN EVENT?</h2>
<pre>    my $event = $ctx-&gt;send_event('Ok', pass =&gt; $bool, name =&gt; $name);
</pre>
<dl> 
<dt>The Test2::Event::Ok module is loaded.</dt> 
<dd>The send_event() method will automatically load any Event package necessary. Normally send_event() will assume the first argument is an event class without the &quot;Test2::Event::&quot; prefix, which it will add for you. If you want to use an event class that is in a different namespace you can prefix the class name with a &quot;+&quot; to tell the tool that you are giving a fully qualified class name:  <pre>    my $event = $ctx-&gt;send_event('+Fully::Qualified::Event', pass =&gt; $bool, name =&gt; $name);
    </pre> </dd> 
<dt>A new instance of Test2::Event::Ok is created.</dt> 
<dd>The event object is instantiated using the provided parameters.</dd> 
<dt>The event object is sent to the hub.</dt> 
<dd>The hub takes over from here.</dd> 
<dt>The hub runs the event through any filters.</dt> 
<dd>Filters are able to modify or remove events. Filters are run first, before the event can modify global test state.</dd> 
<dt>The global test state is updated to reflect the event.</dt> 
<dd>If the event affects test count then the count will be incremented. If the event causes failure then the failure count will be incremented. There are a few other ways the global state can be affected as well.</dd> 
<dt>The event is sent to the formatter</dt> 
<dd>After the state is changed the hub will send the event to the formatter for rendering. This is where TAP is normally produced.</dd> 
<dt>The event is sent to all listeners.</dt> 
<dd>There can be any number of listeners that take action when events are processed, this happens now.</dd>
</dl> <h2>WHAT HAPPENS WHEN I RELEASE A CONTEXT?</h2>
<pre>    $ctx-&gt;release;
</pre>
<dl> 
<dt>The current context clone is released.</dt> 
<dd>If your tool is nested inside another, then releasing will simply destroy the copy of the context, nothing else will happen.</dd> 
<dt>If this was the canonical context, it will actually release</dt> 
<dd>When a context is created it is considered 'canon'. Any context obtained by a nested tool will be considered a child context linked to the canonical one. Releasing child contexts does not do anything of note (but is still required).</dd> 
<dt>Release hooks are called</dt> 
<dd>Release hooks are the main motivation behind making the release() method, and making it a required action on the part of test tools. These are hooks that we can have called when a tool is complete. This is how plugins like Test2::Plugin::DieOnFail are implemented. If we simply had a destructor call the hooks then we would be unable to write this plugin as a &quot;die&quot; inside of a destructor is useless.</dd> 
<dt>The context is cleared</dt> 
<dd>The main context data is cleared allowing the next tool to create a new context. This is important as the next tool very likely has a new line number.</dd> 
<dt>$!, $@, $?, and $^E are restored</dt> 
<dd>When a Test2 tool is complete it will restore $@, $!, $? and $^E to avoid action at a distance.</dd>
</dl> <h2>WHAT HAPPENS WHEN I USE <b>done_testing()</b>?</h2>
<pre>    done_testing();
</pre>
<dl> 
<dt>Any pending IPC events will be culled.</dt> 
<dd>If IPC is turned on, a final culling will take place.</dd> 
<dt>Follow-up hooks are run</dt> 
<dd>The follow-up hooks are a way to run actions when a hub is complete. This is useful for adding cleanup tasks, or final tests to the end of a test.</dd> 
<dt>The final plan event is generated and processed.</dt> 
<dd>The final plan event will be produced using the current test count as the number of tests planned.</dd> 
<dt>The current hub is finalized.</dt> 
<dd>This will mark the hub is complete, and will not allow new events to be processed.</dd>
</dl> <h2>WHAT HAPPENS WHEN A TEST SCRIPT IS DONE?</h2>
<p>Test2 has some behaviors it runs in an &quot;END { ... }&quot; block after tests are done running. This end block does some final checks to warn you if something went wrong. This end block also sets the exit value of the script.</p>
<dl> 
<dt>API Versions are checked.</dt> 
<dd>A warning will be produced if Test::Builder is loaded, but has a different version compared to Test2::API. This situation can happen if you downgrade to an older Test-Simple distribution, and is a bad situation.</dd> 
<dt>Any remaining context objects are cleaned up.</dt> 
<dd>If there are leftover context objects they will need to be cleaned up. A leftover context is never a good thing, and usually requires a warning. A leftover context could also be the result of an exception being thrown which terminates the script, Test2 is fairly good at noticing this and not warning in these cases as the warning would simply be noise.</dd> 
<dt>Child processes are sent a 'waiting' event.</dt> 
<dd>If IPC is active, a waiting event is sent to all child processes.</dd> 
<dt>The script will wait for all child processes and/or threads to complete.</dt> 
<dd>This happens only when IPC is loaded, but Test::Builder is not. This behavior is useful, but would break compatibility for legacy tests.</dd> 
<dt>The hub stack is cleaned up.</dt> 
<dd>All hubs are finalized starting from the top. Leftover hubs are usually a bad thing, so a warning is produced if any are found.</dd> 
<dt>The root hub is finalized.</dt> 
<dd>This step is a no-op if done_testing() was used. If needed this will mark the root hub as finished.</dd> 
<dt>Exit callbacks are called.</dt> 
<dd>This is a chance for plugins to modify the final exit value of the script.</dd> 
<dt>The scripts exit value ($?) is set.</dt> 
<dd>If the test encountered any failures this will be set to a non-zero value. If possible this will be set to the number of failures, or 255 if the number is larger than 255 (the max value allowed).</dd> 
<dt>Broken module diagnostics</dt> 
<dd>Test2 is aware of many modules which were broken by Test2's release. At this point the script will check if any known-broken modules were loaded, and warn you if they were. <p><b>Note:</b> This only happens if there were test failures. No broken module warnings are produced on a success.</p> </dd>
</dl> <h2>SEE ALSO</h2>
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
