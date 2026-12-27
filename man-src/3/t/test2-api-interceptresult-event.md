---
title: "Test2::API::InterceptResult::Event(3)"
name: "test2-api-interceptresult-event"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-api-interceptresult-event/"
description: "Test2::API::InterceptResult::Event – Representation of an event for use in testing other test tools."
---

<p>Test2::API::InterceptResult::Event – Representation of an event for use in testing other test tools.</p> <h2>DESCRIPTION</h2>
<p>&quot;intercept { ... }&quot; from Test2::API returns an instance of Test2::API::InterceptResult which is a blessed arrayref of Test2::API::InterceptResult::Event objects.</p>
<p>This POD documents the methods of these events, which are mainly provided for you to use when testing your test tools.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::V0;
    use Test2::API qw/intercept/;
    my $events = intercept {
        ok(1, "A passing assertion");
        plan(1);
    };
    # This will convert all events into instances of
    # Test2::API::InterceptResult::Event. Until we do this they are the
    # original Test::Event::* instances
    $events-&gt;upgrade(in_place =&gt; 1);
    # Now we can get individual events in this form
    my $assert = $events-&gt;[0];
    my $plan   = $events-&gt;[1];
    # Or we can operate on all events at once:
    my $flattened = $events-&gt;flatten;
    is(
        $flattened,
        [
          {
            causes_failure =&gt; 0,
            name =&gt; 'A passing assertion',
            pass =&gt; 1,
            trace_file =&gt; 'xxx.t',
            trace_line =&gt; 5,
          },
          {
            causes_failure =&gt; 0,
            plan =&gt; 1,
            trace_file =&gt; 'xxx.t',
            trace_line =&gt; 6,
          },
        ],
        "Flattened both events and returned an arrayref of the results
    );</code></pre><h2>METHODS</h2> <h3>!!! IMPORTANT NOTES ON DESIGN !!!</h3>
<p>Please pay attention to what these return, many return a scalar when applicable or an empty list when not (as opposed to undef). Many also always return a list of 0 or more items. Some always return a scalar. Note that none of the methods care about context, their behavior is consistent regardless of scalar, list, or void context.</p>
<p>This was done because this class was specifically designed to be used in a list and generate more lists in bulk operations. Sometimes in a map you want nothing to show up for the event, and you do not want an undef in its place. In general single event instances are not going to be used alone, though that is allowed.</p>
<p>As a general rule any method prefixed with &quot;the_&quot; implies the event should have exactly 1 of the specified item, and and exception will be thrown if there are 0, or more than 1 of the item.</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>$hashref = $event-&gt;facet_data</dt> 
<dd>This will return the facet data hashref, which is all Test2 cares about for any given event.</dd> 
<dt>$class = $event-&gt;result_class</dt> 
<dd>This is normally Test2::API::InterceptResult. This is set at construction so that subtest results can be turned into instances of it on demand.</dd>
</dl> <h3>DUPLICATION</h3>
<dl> 
<dt>$copy = $event-&gt;clone</dt> 
<dd>Create a deep copy of the event. Modifying either event will not affect the other.</dd>
</dl> <h3>CONDENSED MULTI-FACET DATA</h3>
<dl> 
<dt>$bool = $event-&gt;causes_failure</dt> 
 
<dt>$bool = $event-&gt;causes_fail</dt> 
<dd>These are both aliases of the same functionality. <p>This will always return either a true value, or a false value. This never returns a list.</p> <p>This method may be relatively slow (still super fast) because it determines pass or fail by creating an instance of Test2::Hub and asking it to process the event, and then asks the hub for its pass/fail state. This is slower than building in logic to do the check, but it is more reliable as it will always tell you what the hub thinks, so the logic will never be out of date relative to the Test2 logic that actually cares.</p> </dd> 
<dt>STRING_OR_EMPTY_LIST = $event-&gt;brief</dt> 
<dd>Not all events have a brief, some events are not rendered by the formatter, others have no &quot;brief&quot; data worth seeing. When this is the case an empty list is returned. This is done intentionally so it can be used in a map operation without having &quot;undef&quot; being included in the result. <p>When a brief can be generated it is always a single 1-line string, and is returned as-is, not in a list.</p> <p>Possible briefs:</p>  <pre>    # From control facets
    &quot;BAILED OUT&quot;
    &quot;BAILED OUT: $why&quot;
    # From error facets
    &quot;ERROR&quot;
    &quot;ERROR: $message&quot;
    &quot;ERROR: $partial_message [...]&quot;
    &quot;ERRORS: $first_error_message [...]&quot;
    # From assert facets
    &quot;PASS&quot;
    &quot;FAIL&quot;
    &quot;PASS with amnesty&quot;
    &quot;FAIL with amnesty&quot;
    # From plan facets
    &quot;PLAN $count&quot;
    &quot;NO PLAN&quot;
    &quot;SKIP ALL&quot;
    &quot;SKIP ALL: $why&quot;
    </pre> <p>Note that only the first applicable brief is returned. This is essentially a poor-mans TAP that only includes facets that could (but not necessarily do) cause a failure.</p> </dd> 
<dt>$hashref = $event-&gt;flatten</dt> 
 
<dt>$hashref = $event-&gt;flatten(include_subevents =&gt; 1)</dt> 
<dd>This ALWAYS returns a hashref. This puts all the most useful data for the most interesting facets into a single hashref for easy validation. <p>If there are no meaningful facets this will return an empty hashref.</p> <p>If given the 'include_subevents' parameter it will also include subtest data:</p> <p>Here is a list of EVERY possible field. If a field is not applicable it will not be present.</p> </dd>
</dl> <dl> 
<dt>always present</dt> 
<dd> <pre>        causes_failure =&gt; 1,    # Always present
    </pre> </dd> 
<dt>Present if the event has a trace facet</dt> 
<dd> <pre>        trace_line    =&gt; 42,
        trace_file    =&gt; 'Foo/Bar.pm',
        trace_details =&gt; 'Extra trace details',    # usually not present
    </pre> </dd> 
<dt>If an assertion is present</dt> 
<dd> <pre>        pass =&gt; 0,
        name =&gt; &quot;1 + 1 = 2, so math works&quot;,
    </pre> </dd> 
<dt>If a plan is present:</dt> 
<dd> <pre>        plan =&gt; $count_or_SKIP_ALL_or_NO_PLAN,
    </pre> </dd> 
<dt>If amnesty facets are present</dt> 
<dd>You get an array for each type that is present.  <pre>        todo =&gt; [    # Yes you could be under multiple todos, this will list them all.
            &quot;I will fix this later&quot;,
            &quot;I promise to fix these&quot;,
        ],
        skip =&gt; [&quot;This will format the main drive, do not run&quot;],
        ... =&gt; [&quot;Other amnesty&quot;]
    </pre> </dd> 
<dt>If Info (note/diag) facets are present</dt> 
<dd>You get an arrayref for any that are present, the key is not defined if they are not present.  <pre>        diag =&gt; [
            &quot;Test failed at Foo/Bar.pm line 42&quot;,
            &quot;You forgot to tie your boots&quot;,
        ],
        note =&gt; [&quot;Your boots are red&quot;],
        ...  =&gt; [&quot;Other info&quot;],
    </pre> </dd> 
<dt>If error facets are present</dt> 
<dd>Always an arrayref  <pre>        error =&gt; [
            &quot;non fatal error (does not cause test failure, just an FYI&quot;,
            &quot;FATAL: This is a fatal error (causes failure)&quot;,
        ],
        # Errors can have alternative tags, but in practice are always 'error',
        # listing this for completeness.
        ... =&gt; [ ... ]
    </pre> </dd> 
<dt>Present if the event is a subtest</dt> 
<dd> <pre>        subtest =&gt; {
            count      =&gt; 2,    # Number of assertions made
            failed     =&gt; 1,    # Number of test failures seen
            is_passing =&gt; 0,    # Boolean, true if the test would be passing
                                # after the events are processed.
            plan         =&gt; 2,  # Plan, either a number, undef, 'SKIP', or 'NO PLAN'
            follows_plan =&gt; 1,  # True if there is a plan and it was followed.
                                # False if the plan and assertions did not
                                # match, undef if no plan was present in the
                                # event list.
            bailed_out =&gt; &quot;foo&quot;,    # if there was a bail-out in the
                                    # events in this will be a string explaining
                                    # why there was a bailout, if no reason was
                                    # given this will simply be set to true (1).
            skip_reason =&gt; &quot;foo&quot;,   # If there was a skip_all this will give the
                                    # reason.
        },
    </pre> <p>if &quot;(include_subtest =&gt; 1)&quot; was provided as a parameter then the following will be included. This is the result of turning all subtest child events into an Test2::API::InterceptResult instance and calling the &quot;flatten&quot; method on it.</p>  <pre>        subevents =&gt; Test2::API::InterceptResult-&gt;new(@child_events)-&gt;flatten(...),
    </pre> </dd> 
<dt>If a bail-out is being requested</dt> 
<dd>If no reason was given this will be set to 1.  <pre>        bailed_out =&gt; &quot;reason&quot;,
    </pre> </dd>
</dl> 
<dl> 
<dt>$hashref = $event-&gt;<b>summary()</b></dt> 
<dd>This returns a limited summary. See flatten(), which is usually a better option.  <pre>    {
        brief =&gt; $event-&gt;brief || '',
        causes_failure =&gt; $event-&gt;causes_failure,
        trace_line    =&gt; $event-&gt;trace_line,
        trace_file    =&gt; $event-&gt;trace_file,
        trace_tool    =&gt; $event-&gt;trace_subname,
        trace_details =&gt; $event-&gt;trace_details,
        facets =&gt; [ sort keys(%{$event-&gt;{+FACET_DATA}}) ],
    }
    </pre> </dd>
</dl> <h3>DIRECT ARBITRARY FACET ACCESS</h3>
<dl> 
<dt>@list_of_facets = $event-&gt;facet($name)</dt> 
<dd>This always returns a list of 0 or more items. This fetches the facet instances from the event. For facets like 'assert' this will always return 0 or 1 item. For events like 'info' (diags, notes) this will return 0 or more instances, once for each instance of the facet. <p>These will be blessed into the proper Test2::EventFacet subclass. If no subclass can be found it will be blessed as an Test2::API::InterceptResult::Facet generic facet class.</p> </dd> 
<dt>$undef_or_facet = $event-&gt;the_facet($name)</dt> 
<dd>If you know you will have exactly 1 instance of a facet you can call this. <p>If you are correct and there is exactly one instance of the facet it will always return the hashref.</p> <p>If there are 0 instances of the facet this will return undef, not an empty list.</p> <p>If there are more than 1 instance this will throw an exception because your assumption was incorrect.</p> </dd>
</dl> <h3>TRACE FACET</h3>
<dl> 
<dt>@list_of_facets = $event-&gt;trace</dt> 
<dd>TODO</dd> 
<dt>$undef_or_hashref = $event-&gt;the_trace</dt> 
<dd>This returns the trace hashref, or undef if it is not present.</dd> 
<dt>$undef_or_arrayref = $event-&gt;frame</dt> 
<dd>If a trace is present, and has a caller frame, this will be an arrayref:  <pre>    [$package, $file, $line, $subname]
    </pre> <p>If the trace is not present, or has no caller frame this will return undef.</p> </dd> 
<dt>$undef_or_string = $event-&gt;trace_details</dt> 
<dd>This is usually undef, but occasionally has a string that overrides the file/line number debugging a trace usually provides on test failure.</dd> 
<dt>$undef_or_string = $event-&gt;trace_package</dt> 
<dd>Same as &quot;(caller())[0]&quot;, the first element of the trace frame. <p>Will be undef if not present.</p> </dd> 
<dt>$undef_or_string = $event-&gt;trace_file</dt> 
<dd>Same as &quot;(caller())[1]&quot;, the second element of the trace frame. <p>Will be undef if not present.</p> </dd> 
<dt>$undef_or_integer = $event-&gt;trace_line</dt> 
<dd>Same as &quot;(caller())[2]&quot;, the third element of the trace frame. <p>Will be undef if not present.</p> </dd> 
<dt>$undef_or_string = $event-&gt;trace_subname</dt> 
 
<dt>$undef_or_string = $event-&gt;trace_tool</dt> 
<dd>Aliases for the same thing <p>Same as &quot;(caller($level))[4]&quot;, the fourth element of the trace frame.</p> <p>Will be undef if not present.</p> </dd> 
<dt>$undef_or_string = $event-&gt;trace_signature</dt> 
<dd>A string that is a unique signature for the trace. If a single context generates multiple events they will all have the same signature. This can be used to tie assertions and diagnostics sent as separate events together after the fact.</dd>
</dl> <h3>ASSERT FACET</h3>
<dl> 
<dt>$bool = $event-&gt;has_assert</dt> 
<dd>Returns true if the event has an assert facet, false if it does not.</dd> 
<dt>$undef_or_hashref = $event-&gt;the_assert</dt> 
<dd>Returns the assert facet if present, undef if it is not.</dd> 
<dt>@list_of_facets = $event-&gt;assert</dt> 
<dd>TODO</dd> 
<dt>EMPTY_LIST_OR_STRING = $event-&gt;assert_brief</dt> 
<dd>Returns a string giving a brief of the assertion if an assertion is present. Returns an empty list if no assertion is present.</dd>
</dl> <h3>SUBTESTS (PARENT FACET)</h3>
<dl> 
<dt>$bool = $event-&gt;has_subtest</dt> 
<dd>True if a subetest is present in this event.</dd> 
<dt>$undef_or_hashref = $event-&gt;the_subtest</dt> 
<dd>Get the one subtest if present, otherwise undef.</dd> 
<dt>@list_of_facets = $event-&gt;subtest</dt> 
<dd>TODO</dd> 
<dt>EMPTY_LIST_OR_OBJECT = $event-&gt;subtest_result</dt> 
<dd>Returns an empty list if there is no subtest. <p>Get an instance of Test2::API::InterceptResult representing the subtest.</p> </dd>
</dl> <h3>CONTROL FACET (BAILOUT, ENCODING)</h3>
<dl> 
<dt>$bool = $event-&gt;has_bailout</dt> 
<dd>True if there was a bailout</dd> 
<dt>$undef_hashref = $event-&gt;the_bailout</dt> 
<dd>Return the control facet if it requested a bailout.</dd> 
<dt>EMPTY_LIST_OR_HASHREF = $event-&gt;bailout</dt> 
<dd>Get a list of 0 or 1 hashrefs. The hashref will be the control facet if a bail-out was requested.</dd> 
<dt>EMPTY_LIST_OR_STRING = $event-&gt;bailout_brief</dt> 
<dd>Get the brief of the bailout if present.</dd> 
<dt>EMPTY_LIST_OR_STRING = $event-&gt;bailout_reason</dt> 
<dd>Get the reason for the bailout, an empty string if no reason was provided, or an empty list if there was no bailout.</dd>
</dl> <h3>PLAN FACET</h3>
<p>TODO</p>
<dl> 
<dt>$bool = $event-&gt;has_plan</dt> 
 
<dt>$undef_or_hashref = $event-&gt;the_plan</dt> 
 
<dt>@list_if_hashrefs = $event-&gt;plan</dt> 
 
<dt>EMPTY_LIST_OR_STRING $event-&gt;plan_brief</dt> 

</dl> <h3>AMNESTY FACET (TODO AND SKIP)</h3>
<p>TODO</p>
<dl> 
<dt>$event-&gt;has_amnesty</dt> 
 
<dt>$event-&gt;the_amnesty</dt> 
 
<dt>$event-&gt;amnesty</dt> 
 
<dt>$event-&gt;amnesty_reasons</dt> 
 
<dt>$event-&gt;has_todos</dt> 
 
<dt>$event-&gt;todos</dt> 
 
<dt>$event-&gt;todo_reasons</dt> 
 
<dt>$event-&gt;has_skips</dt> 
 
<dt>$event-&gt;skips</dt> 
 
<dt>$event-&gt;skip_reasons</dt> 
 
<dt>$event-&gt;has_other_amnesty</dt> 
 
<dt>$event-&gt;other_amnesty</dt> 
 
<dt>$event-&gt;other_amnesty_reasons</dt> 

</dl> <h3>ERROR FACET (CAPTURED EXCEPTIONS)</h3>
<p>TODO</p>
<dl> 
<dt>$event-&gt;has_errors</dt> 
 
<dt>$event-&gt;the_errors</dt> 
 
<dt>$event-&gt;errors</dt> 
 
<dt>$event-&gt;error_messages</dt> 
 
<dt>$event-&gt;error_brief</dt> 

</dl> <h3>INFO FACET (DIAG, NOTE)</h3>
<p>TODO</p>
<dl> 
<dt>$event-&gt;has_info</dt> 
 
<dt>$event-&gt;the_info</dt> 
 
<dt>$event-&gt;info</dt> 
 
<dt>$event-&gt;info_messages</dt> 
 
<dt>$event-&gt;has_diags</dt> 
 
<dt>$event-&gt;diags</dt> 
 
<dt>$event-&gt;diag_messages</dt> 
 
<dt>$event-&gt;has_notes</dt> 
 
<dt>$event-&gt;notes</dt> 
 
<dt>$event-&gt;note_messages</dt> 
 
<dt>$event-&gt;has_other_info</dt> 
 
<dt>$event-&gt;other_info</dt> 
 
<dt>$event-&gt;other_info_messages</dt> 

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
