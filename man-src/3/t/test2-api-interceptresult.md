---
title: "Test2::API::InterceptResult(3)"
name: "test2-api-interceptresult"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-api-interceptresult/"
description: "Test2::API::InterceptResult – Representation of a list of events."
---

<p>Test2::API::InterceptResult – Representation of a list of events.</p> <h2>DESCRIPTION</h2>
<p>This class represents a list of events, normally obtained using intercept() from Test2::API.</p>
<p>This class is intended for people who with to verify the results of test tools they write.</p>
<p>This class provides methods to normalize, summarize, or map the list of events. The output of these operations makes verifying your testing tools and the events they generate significantly easier. In most cases this spares you from needing a deep understanding of the event/facet model.</p> <h2>SYNOPSIS</h2>
<p>Usually you get an instance of this class when you use intercept() from Test2::API.</p><pre><code>    use Test2::V0;
    use Test2::API qw/intercept/;
    my $events = intercept {
        ok(1, "pass");
        ok(0, "fail");
        todo "broken" =&gt; sub { ok(0, "fixme") };
        plan 3;
    };
    # This is typically the most useful construct
    # squash_info() merges assertions and diagnostics that are associated
    #   (and returns a new instance with the modifications)
    # flatten() condenses the facet data into the key details for each event
    #   (and returns those structures in an arrayref)
    is(
        $events-&gt;squash_info-&gt;flatten(),
        [
            {
                causes_failure =&gt; 0,
                name =&gt; 'pass',
                pass =&gt; 1,
                trace_file =&gt; 'xxx.t',
                trace_line =&gt; 5,
            },
            {
                causes_failure =&gt; 1,
                name =&gt; 'fail',
                pass =&gt; 0,
                trace_file =&gt; 'xxx.t',
                trace_line =&gt; 6,
                # There can be more than one diagnostics message so this is
                # always an array when present.
                diag =&gt; ["Failed test 'fail'\nat xxx.t line 6."],
            },
            {
                causes_failure =&gt; 0,
                name =&gt; 'fixme',
                pass =&gt; 0,
                trace_file =&gt; 'xxx.t',
                trace_line =&gt; 7,
                # There can be more than one diagnostics message or todo
                # reason, so these are always an array when present.
                todo =&gt; ['broken'],
                # Diag message was turned into a note since the assertion was
                # TODO
                note =&gt; ["Failed test 'fixme'\nat xxx.t line 7."],
            },
            {
                causes_failure =&gt; 0,
                plan =&gt; 3,
                trace_file =&gt; 'xxx.t',
                trace_line =&gt; 8,
            },
        ],
        "Flattened events look like we expect"
    );</code></pre><p>See Test2::API::InterceptResult::Event for a full description of what flatten() provides for each event.</p><h2>METHODS</h2>
<p>Please note that no methods modify the original instance unless asked to do so.</p> <h3>CONSTRUCTION</h3>
<dl> 
<dt>$events = Test2::API::InterceptResult-&gt;new(@EVENTS)</dt> 
 
<dt>$events = Test2::API::InterceptResult-&gt;new_from_ref(\@EVENTS)</dt> 
<dd>These create a new instance of Test2::API::InterceptResult from the given events. <p>In the first form a new blessed arrayref is returned. In the 'new_from_ref' form the reference you pass in is directly blessed.</p> <p>Both of these will throw an exception if called in void context. This is mainly important for the 'filtering' methods listed below which normally return a new instance, they throw an exception in such cases as it probably means someone meant to filter the original in place.</p> </dd> 
<dt>$clone = $events-&gt;<b>clone()</b></dt> 
<dd>Make a clone of the original events. Note that this is a deep copy, the entire structure is duplicated. This uses &quot;dclone&quot; from Storable to achieve the deep clone.</dd>
</dl> <h3>NORMALIZATION</h3>
<dl> 
<dt>@events = $events-&gt;event_list</dt> 
<dd>This returns all the events in list-form.</dd> 
<dt>$hub = $events-&gt;hub</dt> 
<dd>This returns a new Test2::Hub instance that has processed all the events contained in the instance. This gives you a simple way to inspect the state changes your events cause.</dd> 
<dt>$state = $events-&gt;state</dt> 
<dd>This returns a summary of the state of a hub after processing all the events.  <pre>    {
        count        =&gt; 2,      # Number of assertions made
        failed       =&gt; 1,      # Number of test failures seen
        is_passing   =&gt; 0,      # Boolean, true if the test would be passing
                                # after the events are processed.
        plan         =&gt; 2,      # Plan, either a number, undef, 'SKIP', or 'NO PLAN'
        follows_plan =&gt; 1,      # True if there is a plan and it was followed.
                                # False if the plan and assertions did not
                                # match, undef if no plan was present in the
                                # event list.
        bailed_out   =&gt; undef,  # undef unless there was a bail-out in the
                                # events in which case this will be a string
                                # explaining why there was a bailout, if no
                                # reason was given this will simply be set to
                                # true (1).
        skip_reason  =&gt; undef,  # If there was a skip_all this will give the
                                # reason.
    }
    </pre> </dd> 
<dt>$new = $events-&gt;upgrade</dt> 
 
<dt>$events-&gt;upgrade(in_place =&gt; $BOOL)</dt> 
<dd><b>Note:</b> This normally returns a new instance, leaving the original unchanged. If you call it in void context it will throw an exception. If you want to modify the original you must pass in the &quot;in_place =&gt; 1&quot; option. You may call this in void context when you ask to modify it in place. The in-place form returns the instance that was modified so you can chain methods. <p>This will create a clone of the list where all events have been converted into Test2::API::InterceptResult::Event instances. This is extremely helpful as Test2::API::InterceptResult::Event provide a much better interface for working with events. This allows you to avoid thinking about legacy event types.</p> <p>This also means your tests against the list are not fragile if the tool you are testing randomly changes what type of events it generates (IE Changing from Test2::Event::Ok to Test2::Event::Pass, both make assertions and both will normalize to identical (or close enough) Test2::API::InterceptResult::Event instances.</p> <p>Really you almost always want this, the only reason it is not done automatically is to make sure the intercept() tool is backwards compatible.</p> </dd> 
<dt>$new = $events-&gt;squash_info</dt> 
 
<dt>$events-&gt;squash_info(in_place =&gt; $BOOL)</dt> 
<dd><b>Note:</b> This normally returns a new instance, leaving the original unchanged. If you call it in void context it will throw an exception. If you want to modify the original you must pass in the &quot;in_place =&gt; 1&quot; option. You may call this in void context when you ask to modify it in place. The in-place form returns the instance that was modified so you can chain methods. <p><b>Note:</b> All events in the new or modified instance will be converted to Test2::API::InterceptResult::Event instances. There is no way to avoid this, the squash operation requires the upgraded event class.</p> <p>Test::More and many other legacy tools would send notes, diags, and assertions as separate events. A subtest in Test::More would send a note with the subtest name, the subtest assertion, and finally a diagnostics event if the subtest failed. This method will normalize things by squashing the note and diag into the same event as the subtest (This is different from putting them into the subtest, which is not what happens).</p> </dd>
</dl> <h3>FILTERING</h3>
<p><b>Note:</b> These normally return new instances, leaving the originals unchanged. If you call them in void context they will throw exceptions. If you want to modify the originals you must pass in the &quot;in_place =&gt; 1&quot; option. You may call these in void context when you ask to modify them in place. The in-place forms return the instance that was modified so you can chain methods.</p>
<p><i>%PARAMS</i><i></i></p>
<p>These all accept the same 2 optional parameters:</p>
<dl> 
<dt>in_place =&gt; $BOOL</dt> 
<dd>When true the method will modify the instance in place instead of returning a new instance.</dd> 
<dt>args =&gt; \@ARGS</dt> 
<dd>If you wish to pass parameters into the event method being used for filtering, you may do so here.</dd>
</dl>
<p><i>METHODS</i></p>
<dl> 
<dt>$events-&gt;grep($CALL, %PARAMS)</dt> 
<dd>This is essentially:  <pre>    Test2::API::InterceptResult-&gt;new(
        grep { $_-&gt;$CALL( @{$PARAMS{args}} ) } $self-&gt;event_list,
    );
    </pre> <p><b>Note:</b> that $CALL is called on an upgraded version of the event, though the events returned will be the original ones, not the upgraded ones.</p> <p>$CALL may be either the name of a method on Test2::API::InterceptResult::Event, or a coderef.</p> </dd> 
<dt>$events-&gt;asserts(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    $events-&gt;grep(has_assert =&gt; @{$PARAMS{args}})
    </pre> <p>It returns a new instance containing only the events that made assertions.</p> </dd> 
<dt>$events-&gt;subtests(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    $events-&gt;grep(has_subtest =&gt; @{$PARAMS{args}})
    </pre> <p>It returns a new instance containing only the events that have subtests.</p> </dd> 
<dt>$events-&gt;diags(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    $events-&gt;grep(has_diags =&gt; @{$PARAMS{args}})
    </pre> <p>It returns a new instance containing only the events that have diags.</p> </dd> 
<dt>$events-&gt;notes(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    $events-&gt;grep(has_notes =&gt; @{$PARAMS{args}})
    </pre> <p>It returns a new instance containing only the events that have notes.</p> </dd> 
<dt>$events-&gt;errors(%PARAMS)</dt> 
<dd><b>Note:</b> Errors are NOT failing assertions. Failing assertions are a different thing. <p>This is essentially:</p>  <pre>    $events-&gt;grep(has_errors =&gt; @{$PARAMS{args}})
    </pre> <p>It returns a new instance containing only the events that have errors.</p> </dd> 
<dt>$events-&gt;plans(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    $events-&gt;grep(has_plan =&gt; @{$PARAMS{args}})
    </pre> <p>It returns a new instance containing only the events that set the plan.</p> </dd> 
<dt>$events-&gt;causes_fail(%PARAMS)</dt> 
 
<dt>$events-&gt;causes_failure(%PARAMS)</dt> 
<dd>These are essentially:  <pre>    $events-&gt;grep(causes_fail    =&gt; @{$PARAMS{args}})
    $events-&gt;grep(causes_failure =&gt; @{$PARAMS{args}})
    </pre> <p><b>Note:</b> causes_fail() and causes_failure() are both aliases for eachother in events, so these methods are effectively aliases here as well.</p> <p>It returns a new instance containing only the events that cause failure.</p> </dd>
</dl> <h3>MAPPING</h3>
<p>These methods <b>ALWAYS</b> return an arrayref.</p>
<p><b>Note:</b> No methods on Test2::API::InterceptResult::Event alter the event in any way.</p>
<p><b>Important Notes about Events</b>:</p>
<p>Test2::API::InterceptResult::Event was tailor-made to be used in event-lists. Most methods that are not applicable to a given event will return an empty list, so you normally do not need to worry about unwanted &quot;undef&quot; values or exceptions being thrown. Mapping over event methods is an intended use, so it works well to produce lists.</p>
<p><b>Exceptions to the rule:</b></p>
<p>Some methods such as &quot;causes_fail&quot; always return a boolean true or false for all events. Any method prefixed with &quot;the_&quot; conveys the intent that the event should have exactly 1 of something, so those will throw an exception when that condition is not true.</p>
<dl> 
<dt>$arrayref = $events-&gt;map($CALL, %PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;$CALL(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>$CALL may be either the name of a method on Test2::API::InterceptResult::Event, or a coderef.</p> </dd> 
<dt>$arrayref = $events-&gt;flatten(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;flatten(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>It returns a new list of flattened structures.</p> <p>See Test2::API::InterceptResult::Event for details on what flatten() returns.</p> </dd> 
<dt>$arrayref = $events-&gt;briefs(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;briefs(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>It returns a new list of event briefs.</p> <p>See Test2::API::InterceptResult::Event for details on what brief() returns.</p> </dd> 
<dt>$arrayref = $events-&gt;summaries(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;summaries(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>It returns a new list of event summaries.</p> <p>See Test2::API::InterceptResult::Event for details on what summary() returns.</p> </dd> 
<dt>$arrayref = $events-&gt;subtest_results(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;subtest_result(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>It returns a new list of event summaries.</p> <p>See Test2::API::InterceptResult::Event for details on what subtest_result() returns.</p> </dd> 
<dt>$arrayref = $events-&gt;diag_messages(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;diag_messages(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>It returns a new list of diagnostic messages (strings).</p> <p>See Test2::API::InterceptResult::Event for details on what diag_messages() returns.</p> </dd> 
<dt>$arrayref = $events-&gt;note_messages(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;note_messages(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>It returns a new list of notification messages (strings).</p> <p>See Test2::API::InterceptResult::Event for details on what note_messages() returns.</p> </dd> 
<dt>$arrayref = $events-&gt;error_messages(%PARAMS)</dt> 
<dd>This is essentially:  <pre>    [ map { $_-&gt;error_messages(@{ $PARAMS{args} }) } $events-&gt;upgrade-&gt;event_list ];
    </pre> <p>It returns a new list of error messages (strings).</p> <p>See Test2::API::InterceptResult::Event for details on what error_messages() returns.</p> </dd>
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
