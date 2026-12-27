---
title: "Test2::Hub(3)"
name: "test2-hub"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-hub/"
description: "Test2::Hub – The conduit through which all events flow."
---

<p>Test2::Hub – The conduit through which all events flow.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Hub;
    my $hub = Test2::Hub-&gt;new();
    $hub-&gt;send(...);</code></pre><h2>DESCRIPTION</h2>
<p>The hub is the place where all events get processed and handed off to the formatter. The hub also tracks test state, and provides several hooks into the event pipeline.</p> <h2>COMMON TASKS</h2> <h3>SENDING EVENTS</h3>
<pre>    $hub-&gt;send($event)
</pre>
<p>The send() method is used to issue an event to the hub. This method will handle thread/fork sync, filters, listeners, TAP output, etc.</p> <h3>ALTERING OR REMOVING EVENTS</h3>
<p>You can use either filter() or pre_filter(), depending on your needs. Both have identical syntax, so only filter() is shown here.</p>

<pre>    $hub-&gt;filter(sub {
        my ($hub, $event) = @_;
        my $action = get_action($event);
        # No action should be taken
        return $event if $action eq 'none';
        # You want your filter to remove the event
        return undef if $action eq 'delete';
        if ($action eq 'do_it') {
            my $new_event = copy_event($event);
            ... Change your copy of the event ...
            return $new_event;
        }
        die &quot;Should not happen&quot;;
    });
</pre>
<p>By default, filters are not inherited by child hubs. That means if you start a subtest, the subtest will not inherit the filter. You can change this behavior with the &quot;inherit&quot; parameter:</p>

<pre>    $hub-&gt;filter(sub { ... }, inherit =&gt; 1);
</pre> <h3>LISTENING FOR EVENTS</h3>
<pre>    $hub-&gt;listen(sub {
        my ($hub, $event, $number) = @_;
        ... do whatever you want with the event ...
        # return is ignored
    });
</pre>
<p>By default listeners are not inherited by child hubs. That means if you start a subtest, the subtest will not inherit the listener. You can change this behavior with the &quot;inherit&quot; parameter:</p>

<pre>    $hub-&gt;listen(sub { ... }, inherit =&gt; 1);
</pre> <h3>POST-TEST BEHAVIORS</h3>
<pre>    $hub-&gt;follow_up(sub {
        my ($trace, $hub) = @_;
        ... do whatever you need to ...
        # Return is ignored
    });
</pre>
<p>follow_up subs are called only once, either when done_testing is called, or in an END block.</p> <h3>SETTING THE FORMATTER</h3>
<p>By default an instance of Test2::Formatter::TAP is created and used.</p>

<pre>    my $old = $hub-&gt;format(My::Formatter-&gt;new);
</pre>
<p>Setting the formatter will REPLACE any existing formatter. You may set the formatter to undef to prevent output. The old formatter will be returned if one was already set. Only one formatter is allowed at a time.</p> <h2>METHODS</h2>
<dl> 
<dt>$hub-&gt;send($event)</dt> 
<dd>This is where all events enter the hub for processing.</dd> 
<dt>$hub-&gt;process($event)</dt> 
<dd>This is called by send after it does any IPC handling. You can use this to bypass the IPC process, but in general you should avoid using this.</dd> 
<dt>$old = $hub-&gt;format($formatter)</dt> 
<dd>Replace the existing formatter instance with a new one. Formatters must be objects that implement a &quot;$formatter-&gt;write($event)&quot; method.</dd> 
<dt>$sub = $hub-&gt;listen(sub { ... }, %optional_params)</dt> 
<dd>You can use this to record all events AFTER they have been sent to the formatter. No changes made here will be meaningful, except possibly to other listeners.  <pre>    $hub-&gt;listen(sub {
        my ($hub, $event, $number) = @_;
        ... do whatever you want with the event ...
        # return is ignored
    });
    </pre> <p>Normally listeners are not inherited by child hubs such as subtests. You can add the &quot;inherit =&gt; 1&quot; parameter to allow a listener to be inherited.</p> </dd> 
<dt>$hub-&gt;unlisten($sub)</dt> 
<dd>You can use this to remove a listen callback. You must pass in the coderef returned by the listen() method.</dd> 
<dt>$sub = $hub-&gt;filter(sub { ... }, %optional_params)</dt> 
 
<dt>$sub = $hub-&gt;pre_filter(sub { ... }, %optional_params)</dt> 
<dd>These can be used to add filters. Filters can modify, replace, or remove events before anything else can see them.  <pre>    $hub-&gt;filter(
        sub {
            my ($hub, $event) = @_;
            return $event;    # No Changes
            return;           # Remove the event
            # Or you can modify an event before returning it.
            $event-&gt;modify;
            return $event;
        }
    );
    </pre> <p>If you are not using threads, forking, or IPC then the only difference between a &quot;filter&quot; and a &quot;pre_filter&quot; is that &quot;pre_filter&quot; subs run first. When you are using threads, forking, or IPC, pre_filters happen to events before they are sent to their destination proc/thread, ordinary filters happen only in the destination hub/thread.</p> <p>You cannot add a regular filter to a hub if the hub was created in another process or thread. You can always add a pre_filter.</p> </dd> 
<dt>$hub-&gt;unfilter($sub)</dt> 
 
<dt>$hub-&gt;pre_unfilter($sub)</dt> 
<dd>These can be used to remove filters and pre_filters. The $sub argument is the reference returned by filter() or pre_filter().</dd> 
<dt>$hub-&gt;follow_op(sub { ... })</dt> 
<dd>Use this to add behaviors that are called just before the hub is finalized. The only argument to your codeblock will be a Test2::EventFacet::Trace instance.  <pre>    $hub-&gt;follow_up(sub {
        my ($trace, $hub) = @_;
        ... do whatever you need to ...
        # Return is ignored
    });
    </pre> <p>follow_up subs are called only once, ether when done_testing is called, or in an END block.</p> </dd> 
<dt>$sub = $hub-&gt;add_context_acquire(sub { ... });</dt> 
<dd>Add a callback that will be called every time someone tries to acquire a context. It gets a single argument, a reference of the hash of parameters being used the construct the context. This is your chance to change the parameters by directly altering the hash.  <pre>    test2_add_callback_context_acquire(sub {
        my $params = shift;
        $params-&gt;{level}++;
    });
    </pre> <p>This is a very scary API function. Please do not use this unless you need to. This is here for Test::Builder and backwards compatibility. This has you directly manipulate the hash instead of returning a new one for performance reasons.</p> <p><b>Note</b> Using this hook could have a huge performance impact.</p> <p>The coderef you provide is returned and can be used to remove the hook later.</p> </dd> 
<dt>$hub-&gt;remove_context_acquire($sub);</dt> 
<dd>This can be used to remove a context acquire hook.</dd> 
<dt>$sub = $hub-&gt;add_context_init(sub { ... });</dt> 
<dd>This allows you to add callbacks that will trigger every time a new context is created for the hub. The only argument to the sub will be the Test2::API::Context instance that was created. <p><b>Note</b> Using this hook could have a huge performance impact.</p> <p>The coderef you provide is returned and can be used to remove the hook later.</p> </dd> 
<dt>$hub-&gt;remove_context_init($sub);</dt> 
<dd>This can be used to remove a context init hook.</dd> 
<dt>$sub = $hub-&gt;add_context_release(sub { ... });</dt> 
<dd>This allows you to add callbacks that will trigger every time a context for this hub is released. The only argument to the sub will be the Test2::API::Context instance that was released. These will run in reverse order. <p><b>Note</b> Using this hook could have a huge performance impact.</p> <p>The coderef you provide is returned and can be used to remove the hook later.</p> </dd> 
<dt>$hub-&gt;remove_context_release($sub);</dt> 
<dd>This can be used to remove a context release hook.</dd> 
<dt>$hub-&gt;<b>cull()</b></dt> 
<dd>Cull any IPC events (and process them).</dd> 
<dt>$pid = $hub-&gt;<b>pid()</b></dt> 
<dd>Get the process id under which the hub was created.</dd> 
<dt>$tid = $hub-&gt;<b>tid()</b></dt> 
<dd>Get the thread id under which the hub was created.</dd> 
<dt>$hud = $hub-&gt;<b>hid()</b></dt> 
<dd>Get the identifier string of the hub.</dd> 
<dt>$uuid = $hub-&gt;<b>uuid()</b></dt> 
<dd>If UUID tagging is enabled (see Test2::API) then the hub will have a UUID.</dd> 
<dt>$ipc = $hub-&gt;<b>ipc()</b></dt> 
<dd>Get the IPC object used by the hub.</dd> 
<dt>$hub-&gt;set_no_ending($bool)</dt> 
 
<dt>$bool = $hub-&gt;no_ending</dt> 
<dd>This can be used to disable auto-ending behavior for a hub. The auto-ending behavior is triggered by an end block and is used to cull IPC events, and output the final plan if the plan was 'NO PLAN'.</dd> 
<dt>$bool = $hub-&gt;active</dt> 
 
<dt>$hub-&gt;set_active($bool)</dt> 
<dd>These are used to get/set the 'active' attribute. When true this attribute will force &quot;hub-&gt;finalize()&quot; to take action even if there is no plan, and no tests have been run. This flag is useful for plugins that add follow-up behaviors that need to run even if no events are seen.</dd>
</dl> <h3>STATE METHODS</h3>
<dl> 
<dt>$hub-&gt;<b>reset_state()</b></dt> 
<dd>Reset all state to the start. This sets the test count to 0, clears the plan, removes the failures, etc.</dd> 
<dt>$num = $hub-&gt;count</dt> 
<dd>Get the number of tests that have been run.</dd> 
<dt>$num = $hub-&gt;failed</dt> 
<dd>Get the number of failures (Not all failures come from a test fail, so this number can be larger than the count).</dd> 
<dt>$bool = $hub-&gt;ended</dt> 
<dd>True if the testing has ended. This MAY return the stack frame of the tool that ended the test, but that is not guaranteed.</dd> 
<dt>$bool = $hub-&gt;is_passing</dt> 
 
<dt>$hub-&gt;is_passing($bool)</dt> 
<dd>Check if the overall test run is a failure. Can also be used to set the pass/fail status.</dd> 
<dt>$hub-&gt;plan($plan)</dt> 
 
<dt>$plan = $hub-&gt;plan</dt> 
<dd>Get or set the plan. The plan must be an integer larger than 0, the string 'NO PLAN', or the string 'SKIP'.</dd> 
<dt>$bool = $hub-&gt;check_plan</dt> 
<dd>Check if the plan and counts match, but only if the tests have ended. If tests have not ended this will return undef, otherwise it will be a true/false.</dd>
</dl> <h2>THIRD PARTY META-DATA</h2>
<p>This object consumes Test2::Util::ExternalMeta which provides a consistent way for you to attach meta-data to instances of this class. This is useful for tools, plugins, and other extensions.</p> <h2>SOURCE</h2>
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
