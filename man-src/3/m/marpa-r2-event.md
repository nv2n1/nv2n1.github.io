---
title: "Marpa::R2::Event(3)"
name: "marpa-r2-event"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-event/"
description: "Marpa::R2::Event – SLIF parse events"
---

<p>Marpa::R2::Event – SLIF parse events</p> <h2>Synopsis</h2>
<pre><code>    my $input = q{a b c "insert d here" e e f h};
    my $length = length $input;
    my $pos    = $slr-&gt;read( \$input );
    my $actual_events = q{};
    READ: while (1) {
        my @actual_events = ();
        my $next_lexeme;
        EVENT:
        for my $event ( @{ $slr-&gt;events() } ) {
            my ($name) = @{$event};
            push @actual_events, $name;
        }
        if (@actual_events) {
            $actual_events .= join q{ }, "Events at position $pos:", @actual_events;
            $actual_events .= "\n";
        }
        if ($pos &lt; $length) {
            $pos = $slr-&gt;resume();
            next READ;
        }
        last READ;
    } ## end READ: while (1)</code></pre><p>The synopsis is extracted from an example given in full below.</p><h2>About this document</h2>
<p>This document is an overview of <b>SLIF parse events</b>. SLIF parse events <b>trigger</b> based on conditions declared in the DSL. Typical events are the prediction or recognition of a symbol.</p>
<p>SLIF parse events are often used to allow an application to switch over to its own custom procedural logic. Among other things, an application can do its own &quot;external&quot; scanning of lexemes. An application may ask Marpa to resume internal scanning at any point.</p>
<p>SLIF parse events may be named or unnamed. Use of unnamed events is discouraged, and should be reserved for legacy code. New applications should only use named events. When not otherwise specified, this document is talking about named events. Unnamed events are described below, in a section dedicated to them.</p> <h2>Terminology</h2>
<p>SLIF parse events are called <b>parse events</b> or simply <b>events</b>, in contexts where the meaning is clear.</p>
<p>SLIF parse events evolved over time from simpler mechanisms, and the term SLIF parse event was introduced late in the development of Marpa::R2. In previous versions of Marpa::R2, SLIF parse events and their precursors are called &quot;pauses&quot; or simply &quot;events&quot;. For historical reasons, some of the method names dealing with SLIF parse events still have the word &quot;pause&quot; as part of their name.</p>
<p>In this document, an <b>instance</b> of a symbol in a parse means an occurrence of the symbol in that parse with a specific start location and length. An instance of a symbol is also called a <b>symbol instance</b>. A consequence of this definition is that every symbol instance has exactly one end location.</p>
<p>For some string and grammar, we say that a parse is <b>valid</b> if the parse of the string is valid according to the grammar. In a parse, a nulled symbol instance, or <b>nulled symbol</b>, is a symbol instance with a length of zero. A non-nulled symbol instance, non-nulled instance, or <b>non-nulled symbol</b>, is a symbol instance which is not nulled. A symbol in a grammar is a <b>nullable symbol</b> if it has at least one nulled instance in at least one valid parse of at least one string. A symbol in a grammar is a <b>nulling symbol</b> if, for all strings, all of its instances in valid parses are nulled instances. A symbol is <b>non-nulling</b> if it is not nulling.</p>
<p>Intuitively, a string is actual to <i>L</i> if we know the actual input as far as <i>L</i>, and the string is consistent with the input. More formally, let &quot;A&quot; be the actual input to a parse. Let &quot;S&quot; be an arbitrary string in the same alphabet. Let &quot;prefix(A, L)&quot; be the prefix of length <i>L</i> that is of length &quot;L&quot;, and let &quot;prefix(S, L)&quot; be defined in the same way. If &quot;prefix(A, L) = prefix(S, L)&quot;, then we say that string &quot;S&quot; is <b>consistent with</b> <b>the actual input up to location L</b>. For brevity, we will often say that &quot;S&quot; is <b>actual to L</b>.</p>
<p>If an instance of symbol <i>S</i> that starts at location <i>L</i> is in a valid parse of some string actual to <i>L</i>, we say that a symbol <i>S</i> is <b>acceptable</b> at a location <i>L</i>. We say that a symbol is <b>acceptable</b> at a location <i>L</i> if it is the symbol of a symbol instance acceptable at location <i>L</i>.</p>
<p>If an instance of symbol <i>S</i> that ends at location <i>L</i> is in a valid parse of some string actual to <i>L</i>, we say that a symbol <i>S</i> is <b>recognized</b> at a location <i>L</i>. We say that a symbol is <b>recognized</b> at a location <i>L</i> if it is the symbol of a symbol instance recognized at location <i>L</i>.</p> <h2>The life cycle of events</h2>
<ul> <li>An SLIF parse event must be <b>declared</b>.</li> <li>A declared event may <b>trigger</b>.</li> <li>Once an event triggers, it may be <b>accessed</b>.</li>
</ul>
<p>Parse events are declared in the SLIF DSL. A parse event is either a lexeme event or a non-lexeme event. A lexeme event is declared using a &quot;:lexeme&quot; pseudo-rule. A non-lexeme event is declared using a named event statement. The various types of parse events are described in detail below. The description of each type of parse event will state whether it is a lexeme or a non-lexeme event.</p>
<p>Once declared, a parse event may trigger during any event-triggering SLIF recognizer method. The event-triggering SLIF recognizer methods are read(), resume(), lexeme_read() and lexeme_complete().</p>
<p>The location at which a parse event triggers is the <b>event location</b>. An event may trigger at any location, including location 0. When an event triggers, it causes the event-triggering method to return immediately, with the current location at the <b>trigger location</b>. The trigger location is the same as the event location, except in the case of pre-lexeme events.</p>
<p>A non-lexeme event may trigger during any of the event-triggering methods. A lexeme event will only trigger during calls of the &quot;$slr-&gt;read()&quot; and &quot;$slr-&gt;resume()&quot; methods.</p>
<p>The triggering of events may be controlled with the <b>activate()</b> method. An event will only trigger if activated. All events are automatically activated when declared.</p>
<p>Events may be accessed using the Scanless recognizer's <b>events()</b> method. The beginning and end of the lexeme triggering a lexeme event may be found using the Scanless recognizer's <b>pause_span()</b> method.</p> <h2>Types of parse event</h2> <h3>Completion events</h3>
<p>Completion events are declared in the SLIF DSL using the named event statement:</p>

<pre>    event 'a' = completed A
    event 'b'=off = completed B
    event 'c'=on = completed C
    event 'd' = completed D
</pre>
<p>A completion SLIF parse event can be specified for any symbol that is not a lexeme. Completion events are non-lexeme events. A completion event triggers whenever a non-nulled instance of its symbol is recognized at the current location.</p>
<p>When a completion event triggers, its trigger location and its event location are set to the current location, which will be the end location of the instance that triggered the event. The event is called a &quot;completion&quot; because, at the trigger location, the recognition of its symbol is &quot;complete&quot;.</p>
<p>In the SLIF parse event descriptor returned by the the &quot;$slr-&gt;events()&quot; method, the name of completed event is the only element.</p> <h3>Discard events</h3>
<pre>    :discard ~ ws event =&gt; ws
    ws ~ [\s]+
    :discard ~ [,] event =&gt; comma=off
    :discard ~ [;] event =&gt; 'semicolon'=on
    :discard ~ [.] event =&gt; period
</pre>
<p>Discard events are specified in discard pseudo-rules. They are non-lexeme events. This may seem counter-intuitive, but a lexeme must be a symbol visible to the G1 grammar and discarded symbols are discarded before the G1 grammar can see them.</p>
<p>When a discard event triggers, its trigger location and its event location are set to the current location. This will be the end location of the discarded text.</p>
<p>In the SLIF parse event descriptor returned by the the &quot;$slr-&gt;events()&quot; method, there will be 4 elements:</p>
<ul> <li>The name of the discard event.</li> <li>The start location of the discarded text, as an offset in the physical input stream.</li> <li>The end location of the discarded text, as an offset in the physical input stream.</li> <li>The G1 location of the last lexeme read.</li>
</ul>
<p>An intended purpose of the G1 location is to allow the synchronization of data taken from a series of discard events, with data taken from a parse tree. Physical input stream locations can often be used for this purpose, but an application is allowed to move around in the physical input stream. If an application does not move monotonically through the physical input stream, physical input stream locations will not necessarily indicate the order from the point of view of the parse tree, and of the virtual input stream. G1 locations are always in left-to-right order from the point of view of parse tree, and of the virtual input stream on which it is based.</p>
<p>Since discarded text is not seen by G1, it does not really have a G1 location, so the G1 location reported with the event is that of the last lexeme read. All lexemes have G1 locations. If the discarded text is at the beginning of the parse, before any lexemes have been read, the G1 location is reported as zero.</p> <h3>Nulling events</h3>
<p>A nulling event is declared in the SLIF DSL using the named event statement:</p>

<pre>    event '!a' = nulled A
    event '!b'=off = nulled B
    event '!c'=on = nulled C
    event '!d' = nulled D
</pre>
<p>A nulling SLIF parse event occurs whenever a nulled instance of its symbol is recognized at the current location. When a completion event triggers, its trigger location and its event location are set to the current location, which will be the location where the triggering instance both begins and ends.</p>
<p>A nulling event is a non-lexeme event. A nulling SLIF parse event can be specifed for any symbol that is not a lexeme. A nulled symbol may derive other null symbols, producing one or more nulled trees; because a null derivation may be ambiguous, a nulled symbol may derive more than one nulled tree. A set of one or more nulled trees is called a nulled forest.</p>
<p>When a nulling event triggers for a symbol instance, all activated nulling events declared for symbols derived from the triggered symbol instance will also trigger. The triggering of nulling events is recursive, so that when a nulled symbol instance triggers an event, it triggers all the events in the nulled forest derived from the triggering symbol instance. Nulled forests are described in more detail in a separate section.</p>
<p>In the SLIF parse event descriptor returned by the the &quot;$slr-&gt;events()&quot; method, the name of nulling event is the only element.</p> <h3>Prediction events</h3>
<p>A prediction event is declared in the SLIF DSL using the named event statement:</p>

<pre>    event '^a' = predicted A
</pre>
<p>A prediction event triggers whenever a non-nulling symbol is acceptable at the current location. When a prediction event triggers, its trigger location and its event location are set to the current location. A prediction may not result in an actual instance of the symbol, but no actual symbol instance can start at the event location unless a prediction, if properly declared and activated, would trigger at that location.</p>
<p>Prediction SLIF parse events may be defined for any symbol, whether it is a lexeme or not. But prediction events are non-lexeme events, even when their symbol is a lexeme.</p>
<p>In the SLIF parse event descriptor returned by the the &quot;$slr-&gt;events()&quot; method, the name of prediction event is the only element.</p> <h3>Post-lexeme events</h3>
<pre>    :lexeme ~ &lt;a&gt; pause =&gt; after event =&gt; '&quot;a&quot;'
</pre>
<p>A post-lexeme event is a lexeme event. It triggers if the lexeme is scanned at the current location. The SLIF recognizer will have already read the lexeme when its post-lexeme event triggers.</p>
<p>When a post-lexeme event triggers, its trigger location and its event location are set to the current location, which will also be the location where the lexeme ends. A post-lexeme event also sets the &quot;pause span&quot; and &quot;pause lexeme&quot;. Post-lexeme events which trigger during &quot;$slr-&gt;lexeme_complete()&quot; and &quot;$slr-&gt;lexeme_read()&quot; calls are discarded.</p>
<p>In the SLIF parse event descriptor returned by the the &quot;$slr-&gt;events()&quot; method, the name of post-lexeme event is the only element.</p> <h3>Pre-lexeme events</h3>
<pre>    :lexeme ~ &lt;insert d&gt; pause =&gt; before event =&gt; 'insert d'
</pre>
<p>A pre-lexeme event is a lexeme event. It triggers if the lexeme is scanned at the current location. When a pre-lexeme event triggers, its event location is set to the current location. Its trigger location is set to the location where the lexeme starts, which will be before the event location. A pre-lexeme event also sets the &quot;pause span&quot; and &quot;pause lexeme&quot;.</p>
<p>The SLIF recognizer will <b>not</b> have read the lexeme when its pre-lexeme event triggers. In effect, it &quot;rewinds&quot; the scanning.</p>
<p>For most events, the trigger location is the current location, but pre-lexeme events are the exception. Its setting of the trigger location to the start of the lexeme is consistent with the pre-lexeme event's behavior as a &quot;rewind&quot;. An intended use of pre-lexeme events is catching a lexeme which is about to be read, and giving it special treatment. For more on this, see below. Pre-lexeme events which trigger during &quot;$slr-&gt;lexeme_complete()&quot; and &quot;$slr-&gt;lexeme_read()&quot; calls are discarded.</p>
<p>There is a lot of similarity between pre-lexeme events and predictions, but there are also very important differences.</p>
<ul> <li>A pre-lexeme event does not occur unless triggering lexeme is actually found in the input. On the other hand, a prediction event is, as the name suggests, only a prediction -- the triggering lexeme may never actually be found in the input.</li> <li>Even though they have the same trigger location, pre-lexeme and prediction events do not occur at the same time, because pre-lexeme events require a scan of the lexeme, while prediction events do not. If both are defined for a symbol, the prediction event will trigger first, <b>before</b> the lexeme is scanned. The pre-lexeme event will trigger next, <b>after</b> the lexeme is scanned.</li> <li>Pre-lexeme events can be defined only for lexemes. Prediction events can be defined for any symbol.</li> <li>Prediction events will occur together with the other events expected at the trigger location. Pre-lexeme events will not, because they do not happen at the trigger location -- the trigger location is moved back to the start of the lexeme as a convenience.</li>
</ul>
<p>In the SLIF parse event descriptor returned by the the &quot;$slr-&gt;events()&quot; method, the name of pre-lexeme event is the only element.</p> <h3>Exhaustion events</h3>
<pre>        my @shortest_span = ();
        my $recce         = Marpa::R2::Scanless::R-&gt;new(
            {   grammar    =&gt; $g,
                exhaustion =&gt; 'event',
            },
            $recce_debug_args
        );
        my $pos = $recce-&gt;read( \$string, $target_start );
        EVENT:
        for my $event ( @{ $recce-&gt;events() } ) {
            my ($name) = @{$event};
            if ( $name eq 'target' ) {
                @shortest_span = $recce-&gt;last_completed_span('target');
                diag(
                    &quot;Preliminary target at $pos: &quot;,
                    $recce-&gt;literal(@shortest_span)
                ) if $verbose;
                next EVENT;
            } ## end if ( $name eq 'target' )
                # Not all exhaustion has an exhaustion event,
                # so we look for exhaustion explicitly below.
            next EVENT if $name eq q('exhausted);
            die join q{ }, &quot;Spurious event at position $pos: '$name'&quot;;
        } ## end EVENT: for my $event ( @{ $recce-&gt;events() } )
</pre>
<p>An exhaustion parse event triggers on asynchronous parse exhaustion, if the recognizer's &quot;exhaustion&quot; setting is &quot;&quot;event&quot;&quot;. The name of the event is &quot;&quot;'exhausted&quot;&quot; (The initial single quote is part of the event's name, and indicates it is a reserved name, which will not conflict with the name of any user-named event.)</p>
<p>Intuitively, parse exhaustion events are created only when needed for control to return to the application. More precisely, a parse exhaustion event is called <b>synchronous</b> if it occurs at a G1 location where control would return to the application in any case, either due to end of string or another event. A parse exhaustion event is called <b>asynchronous</b> if it is not synchronous.</p>
<p>The event itself is often simply discarded, because an application typically does not care whether exhaustion is synchronous or asynchronous. The exhausted() method can be relied on to report both asynchronous and synchronous parse exhaustion, and it is usually used instead. Exhaustion is discussed further in a separate document.</p> <h3>Rejection events</h3>
<pre>    my $recce = Marpa::R2::Scanless::R-&gt;new(
        {   grammar   =&gt; $g,
            rejection =&gt; 'event',
        },
        $recce_debug_args
    );
    my $pos = $recce-&gt;read( \$suffixed_string, 0, $original_length );
    READ_LOOP: while (1) {
        my $rejection = 0;
        my $pos       = $recce-&gt;pos();
        EVENT:
        for my $event ( @{ $recce-&gt;events() } ) {
            my ($name) = @{$event};
            if ( $name eq q('rejected) ) {
                $rejection = 1;
                diag(&quot;You fool! you forget the semi-colon at location $pos!&quot;)
                    if $verbose;
                next EVENT;
            } ## end if ( $name eq q('rejected) )
            die join q{ }, &quot;Spurious event at position $pos: '$name'&quot;;
        } ## end EVENT: for my $event ( @{ $recce-&gt;events() } )
        last READ_LOOP if not $rejection;
        $recce-&gt;resume( $original_length, 1 );
        diag(&quot;I fixed it for you.  Now you owe me.&quot;) if $verbose;
        $recce-&gt;resume( $pos, $original_length - $pos );
    } ## end READ_LOOP: while (1)
</pre>
<p>A rejection event triggers if all lexemes at a G1 location are rejected, and the recognizer's &quot;rejection&quot; setting is &quot;&quot;event&quot;&quot;. The name of the event is &quot;&quot;'rejected&quot;&quot; (The initial single quote is part of the event's name, and indicates it is a reserved name, which will not conflict with the name of any user-named event.)</p> <h2>Lexeme events</h2>
<p>SLIF parse events are divided into lexeme and non-lexeme events, based on their type. The lexeme events are the pre-lexeme event and post-lexeme event.</p>
<p>A lexeme event will trigger at the current location if all of the following criteria, applied in order, are true:</p>
<ul> <li>It is declared in a &quot;:lexeme&quot; pseudo-rule.</li> <li>Its lexeme has been scanned by the L0 grammar at that location.</li> <li>The G1 grammar would accept its lexeme at that location.</li> <li>The lexeme is not scanned externally, that is, it is not scanned by a call of the &quot;$slr-&gt;lexeme_complete()&quot; method or of the &quot;$slr-&gt;lexeme_read()&quot; method method.</li> <li>The event is activated. An event is activated by default when it is declared. Deactivation and reactivation of events is done with the SLIF recognizer's <b>activate()</b> method.</li> <li>Its lexeme priority is higher than, or equal to, that of any other lexeme remaining after the previous criteria have been applied.</li> <li>If it is a post-lexeme event, none of other remaining events are pre-lexeme events. (In other words, a pre-lexeme event prevents post-lexeme events from triggering at the same location.)</li>
</ul>
<p>Marpa allows ambiguous lexemes and, even after all the above criteria have been applied, there may be more than one lexeme event at a G1 location.</p> <h3>Pause span and pause lexeme</h3>
<p>When a lexeme event triggers, it will set the <b>pause lexeme</b> to the lexeme symbol. It will also set the <b>pause span</b> to the start physical input stream location and length of the triggering lexeme. The pause span and pause lexeme are originally undefined. Every call to the read() or the resume() methods resets the pause lexeme and the pause span to undefined.</p>
<p>The pause span may be accessed directly with the &quot;$slr-&gt;pause_span()&quot; method. Accessing the pause lexeme directly is discouraged, because multiple lexeme events may occur at the same G1 location, but only one pause lexeme, arbitrarily chosen, is recorded. This is not a problem with the pause span, because all pause spans at a G1 location will be identical.</p> <h2>Non-lexeme events</h2>
<p>Prediction, completion and nulling events are non-lexeme events. The conditions for a non-lexeme event are simpler than those for a lexeme event, because they do not involve lexical processing.</p>
<p>A non-lexeme event will trigger at the current location if all of the following are true:</p>
<ul> <li>It is declared in a named event statement.</li> <li>Its <b>triggering condition</b> is true. Specifically,</li>
</ul> <ul> <li>It is a prediction and its symbol is acceptable at the current location; or</li> <li>it is a completion or a nulling event and its symbol is recognized at the current location; or</li> <li>it is an exhaustion event, and asynchronous parse exhaustion, as defined above, occurs at the current location; or</li> <li>it is an rejection event, and all lexeme alternatives are rejected at the current location.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>The event is activated. An event is activated by default when it is declared. Deactivation and reactivation of events is done with the SLIF recognizer's <b>activate()</b> method.</dd>
</dl> <h2>Techniques</h2> <h3>External scanning</h3>
<p>Switching to external scanning is an intended use case for all events, other than exhaustion events. In particular, the behavior of pre-lexeme events is most intuitive when thought about with external scanning in mind.</p>
<p>The example code for this document contains an artificially simple example of external scanning. The symbol &quot;&lt;insert d&gt;&quot; has a pre-lexeme event declared:</p>

<pre>    :lexeme ~ &lt;insert d&gt; pause =&gt; before event =&gt; 'insert d'
</pre>
<p>When this triggers, the code in the example switches to external scanning: It reads a &quot;&lt;d&gt;&quot; symbol externally, skips over the lexeme actually found in the physical input, and resumes internal scanning.</p> <h3>Markers</h3>
<p>It is quite reasonable to create &quot;markers&quot; -- nulling symbols whose primary (or sole) purpose is to have nulling events declared for them. Markers are the only way to declare events that trigger in the middle of a rule.</p> <h3>Rules</h3>
<p>There are no events explicitly defined in terms of rules, but every rule event that is wanted can be achieved in one or more ways. The most flexible of these, and the best for many purposes, is to use markers.</p>
<p>Another method is to use the LHS of a rule to track rule predictions and completions. This requires that the LHS symbol of the rule be unique to that rule.</p> <h2>Implications</h2>
<p>This section describes some implications of the SLIF parse events mechanism that may be unexpected at first. These implications are Marpa working as designed and, I hope the reader will agree, as is desirable.</p> <h3>Ambiguity</h3>
<p>If a parse is ambiguous, events trigger for <b>all</b> the possible symbols. A user thinking in terms of one of the parses, and unaware of the ambiguity, may find this unexpected. In the example, events for both the symbols &quot;&lt;ambig1&gt;&quot; and &quot;&lt;ambig2&gt;&quot;, as well as all their derived symbols, trigger.</p> <h3>Tentative events</h3>
<p>Marpa's events are left-eidetic but right-blind. Left of the event location, Marpa's events are 100% accurate. Right of the event location, they are totally unaware of what the actual input will be -- there is no &quot;lookahead&quot;. Because events trigger based on input action only up to the event location, events are <b>tentative</b>.</p>
<p>Once the parse is complete, and the actual input to the right of the event location is taken into account, it is quite possible that none of the parse trees will actually contain the symbol instance that triggered an event.</p>
<p>In the example, prediction and completion events are reported for the symbols &quot;&lt;start1&gt;&quot;, &quot;&lt;start2&gt;&quot;, &quot;&lt;mid1&gt;&quot; and &quot;&lt;mid2&gt;&quot;, but none of these symbols winds up in any of the parse tress. This is because they are derived from &quot;&lt;ambig1&gt;&quot; or &quot;&lt;ambig2&gt;&quot;, and &quot;&lt;ambig1&gt;&quot; or &quot;&lt;ambig2&gt;&quot; will never be fully recognized in any of the parse trees. The reason that &quot;&lt;ambig1&gt;&quot; and &quot;&lt;ambig2&gt;&quot; will not be fully recognized is that their full recognition requires that there be a &quot;&lt;z&gt;&quot; symbol in the input and the input stream in the example does not contain a &quot;&lt;z&gt;&quot; symbol.</p>
<p>Exhaustion events are not tentative. All other SLIF parse events are tentative.</p>
<p>In the example, the predictions for &quot;&lt;mid1&gt;&quot; and &quot;&lt;mid2&gt;&quot; do not match anything in the final parse tree, because the locations where &quot;&lt;mid1&gt;&quot; and &quot;&lt;mid2&gt;&quot; would be predicted are not reached in those trees. For similar reasons, nulling events are tentative.</p>
<p>Lexemes can be ambiguous and when they are ambiguous one or more of the lexeme alternatives may not be used in any final parse tree. Because of this, lexeme events are also tentative.</p>
<p>After rejection events, input can be, and typically is, retried at the same G1 location. This is what happens when the Ruby Slippers technique is used. Often, on the second or later attempt, one or more lexemes are found that are acceptable to the grammar. For this reason, rejection events are tentative.</p> <h3>Nulled forests</h3>
<p>When a symbol is nulled, any symbol which can be null-derived from it is also nulled. In the example, when the symbol &quot;&lt;g&gt;&quot; is nulled, derived symbols &quot;&lt;g1&gt;&quot;, &quot;&lt;g2&gt;&quot;, &quot;&lt;g3&gt;&quot;, &quot;&lt;g4&gt;&quot; are also nulled.</p>
<p>Note that what was said about ambiguity applies here. In the example, the symbols &quot;&lt;g1&gt;&quot; and &quot;&lt;g2&gt;&quot; are in one derivation, while &quot;&lt;g3&gt;&quot; and &quot;&lt;g4&gt;&quot; are in another, so that not just a parse tree, but an entire parse forest is nulled. (Pedantically, a nulled tree is a forest of a single tree.)</p>
<p>More precisely,</p>
<ul> <li>If the grammar allows any derivation of the symbol <i>Y</i> from <i>X</i> in which <i>X</i> and <i>Y</i> are both nulled; and</li> <li>a nulling SLIF parse event is declared for <i>Y</i> and activated; and</li> <li>a nulled instance of <i>X</i> is encountered in the parse at location <i>L</i>; then</li> <li>a nulling SLIF parse event for <i>Y</i> will trigger at location <i>L</i>.</li>
</ul> <h3>Events and instances</h3>
<p>As stated above, only nulling instances generate nulling events, and only non-nulled symbols generate prediction events and completion events. Since lexemes cannot be zero length, this means that, for a given symbol instance, nulling events and all other events, are mutually exclusive. In other words, if a nulling event occurs for an instance, no other event will trigger for that instance.</p>
<p>Some cases may seem to violate this rule. For example at position 23 in the parse in the code below, we have four events of four different types, all for the symbol &quot;&lt;e&gt;&quot;. In addition to a nulling event, there is a post-lexeme event, a prediction event and a completion event:</p>

<pre>    Events at position 23: &quot;e&quot; e$ e[] ^e ^f
</pre>
<p>The reason for this is that these events are for three different symbol instances, all of which share the same trigger location:</p>
<dl> 
<dt>1.</dt> 
<dd>A nulled instance at location 23.</dd> 
<dt>2.</dt> 
<dd>A potential non-nulled instance, which may begin at location 23.</dd> 
<dt>3.</dt> 
<dd>A non-nulled instance, which begins at location 22 and ends at location 23.</dd>
</dl>
<p>The prediction of the second instance is, in fact, fulfilled, as reported at location 25:</p>

<pre>    Events at position 25: &quot;e&quot; e$ ^f
</pre>
<p>The second instance is length 1 and predicted at location 23, but its completion is reported at location 25. This is because whitespace delayed its start by one position.</p>

<pre>    Events at position 21: d$ mid1$ mid2$ e[] ^e ^f
</pre>
<p>The third instance is reported as predicted at position 21, even though it actually begins at position 22. The delayed start is because of whitespace.</p>
<p>Prediction and completion events exclude nulled symbols, because there is no practical distinction between predicting a nulled symbol, and actually seeing one. This means that the prediction and completion of a nulled symbol would always occur together. This very special nature of nulled symbols motivates their treatment as a special case.</p> <h3>Hidden events</h3>
<p>An important aspect of the event mechanism is that it triggers a return from the event-triggering method at the trigger location. It may happen, however, that the method would return at that location in any case, and in this circumstance the triggering can be said to be <b>hidden</b>. A event which causes hidden triggering is called a <b>hidden event</b>.</p>
<p>As one example, the lexeme_complete() and lexeme_read() methods return at every lexeme at which a lexeme is read, so all triggering in those methods is hidden triggering. In the example code in this document, the events at this location were all caused by hidden triggering inside a call to &quot;$slr-&gt;lexeme_complete()&quot;:</p>

<pre>    Events at position 21: d$ mid1$ mid2$ e[] ^e ^f
</pre>
<p>As another example, the &quot;$slr-&gt;read()&quot; and &quot;$slr-&gt;resume()&quot; methods return at end of string, but events may also trigger at end of string. The events at this location were caused by hidden triggering inside &quot;$slr-&gt;resume()&quot; at end of string:</p>

<pre>    Events at position 29: &quot;h&quot; test$
</pre>
<p>The example code for this document is programmed with the possibility of hidden triggering in mind. To do this, it is careful to access events after its calls to the &quot;$slr-&gt;lexeme_read()&quot; as well as to make an additional pass through the event-accessing loop after an end of string is encountered.</p> <h3>Lexeme events and external scanning</h3>
<p>During external scanning, lexemes are read using the &quot;$slr-&gt;lexeme_complete()&quot; and &quot;$slr-&gt;lexeme_read()&quot; methods. Non-lexeme events may trigger during these methods, as was discussed in &quot;Hidden events&quot;. However, lexeme events that would occur during the &quot;$slr-&gt;lexeme_complete()&quot; and &quot;$slr-&gt;lexeme_read()&quot; methods are ignored, and will never trigger.</p>
<p>This behavior may seem non-orthogonal, but in fact it is the most consistent course of action. A pre-lexeme event occuring during a &quot;$slr-&gt;lexeme_complete()&quot; and &quot;$slr-&gt;lexeme_read()&quot; method call would reverse its effect, a behavior which is at best pointless. A post-lexeme event would be less dangerous, but it would be completely redundant -- its presence or absence would tell the application only what the application already knows from the return of success or failure by the &quot;$slr-&gt;lexeme_complete()&quot; or &quot;$slr-&gt;lexeme_read()&quot; methods.</p> <h2>An example</h2>
<p>The SLIF DSL in this example is designed to include the unusual and &quot;corner&quot; cases described in this document. It is not like any grammar that you are likely to encounter in normal practice.</p>

<pre>    sub forty_two { return 42; };
    use Marpa::R2;
    my $dsl = &lt;&lt;'END_OF_DSL';
    :default ::= action =&gt; [name,values]
    lexeme default = latm =&gt; 1
    test ::= a b c d e e f g h action =&gt; main::forty_two
        | a ambig1 | a ambig2
    e ::= &lt;real e&gt; | &lt;null e&gt;
    &lt;null e&gt; ::=
    g ::= g1 | g3
    g1 ::= g2
    g2 ::= 
    g3 ::= g4
    g4 ::= 
    d ::= &lt;real d&gt; | &lt;insert d&gt;
    ambig1 ::= start1 mid1 z
    ambig2 ::= start2 mid2 z
    start1 ::= b  mid1 ::= c d
    start2 ::= b c  mid2 ::= d
    a ~ 'a' b ~ 'b' c ~ 'c'
    &lt;real d&gt; ~ 'd'
    &lt;insert d&gt; ~ [&quot;] 'insert d here' [&quot;]
    &lt;real e&gt; ~ 'e'
    f ~ 'f'
    h ~ 'h'
    z ~ 'z'
    :lexeme ~ &lt;a&gt; pause =&gt; after event =&gt; '&quot;a&quot;'
    :lexeme ~ &lt;b&gt; pause =&gt; after event =&gt; '&quot;b&quot;'
    :lexeme ~ &lt;c&gt; pause =&gt; after event =&gt; '&quot;c&quot;'
    :lexeme ~ &lt;real d&gt; pause =&gt; after event =&gt; '&quot;d&quot;'
    :lexeme ~ &lt;insert d&gt; pause =&gt; before event =&gt; 'insert d'
    :lexeme ~ &lt;real e&gt; pause =&gt; after event =&gt; '&quot;e&quot;'
    :lexeme ~ &lt;f&gt; pause =&gt; after event =&gt; '&quot;f&quot;'
    :lexeme ~ &lt;h&gt; pause =&gt; after event =&gt; '&quot;h&quot;'
    event '^test' = predicted test
    event 'test$' = completed test
    event '^start1' = predicted start1
    event 'start1$' = completed start1
    event '^start2' = predicted start2
    event 'start2$' = completed start2
    event '^mid1' = predicted mid1
    event 'mid1$' = completed mid1
    event '^mid2' = predicted mid2
    event 'mid2$' = completed mid2
    event '^a' = predicted a
    event '^b' = predicted b
    event '^c' = predicted c
    event 'd[]' = nulled d
    event 'd$' = completed d
    event '^d' = predicted d
    event '^e' = predicted e
    event 'e[]' = nulled e
    event 'e$' = completed e
    event '^f' = predicted f
    event 'g[]' = nulled g
    event '^g' = predicted g
    event 'g$' = completed g
    event 'g1[]' = nulled g1
    event 'g2[]' = nulled g2
    event 'g3[]' = nulled g3
    event 'g4[]' = nulled g4
    event '^h' = predicted h
    :discard ~ whitespace
    whitespace ~ [\s]+
    END_OF_DSL
    my $grammar = Marpa::R2::Scanless::G-&gt;new( { source =&gt; \$dsl } );
    my $slr = Marpa::R2::Scanless::R-&gt;new(
        { grammar =&gt; $grammar, semantics_package =&gt; 'My_Actions' } );
    my $input = q{a b c &quot;insert d here&quot; e e f h};
    my $length = length $input;
    my $pos    = $slr-&gt;read( \$input );
    my $actual_events = q{};
    READ: while (1) {
        my @actual_events = ();
        my $next_lexeme;
        EVENT:
        for my $event ( @{ $slr-&gt;events() } ) {
            my ($name) = @{$event};
            if ($name eq 'insert d') {
               my (undef, $length) = $slr-&gt;pause_span();
               $next_lexeme = ['real d', undef, $length];
            }
            push @actual_events, $name;
        }
        if (@actual_events) {
            $actual_events .= join q{ }, &quot;Events at position $pos:&quot;, @actual_events;
            $actual_events .= &quot;\n&quot;;
        }
        if ($next_lexeme) {
            $slr-&gt;lexeme_read(@{$next_lexeme});
            $pos = $slr-&gt;pos();
            next READ;
        }
        if ($pos &lt; $length) {
            $pos = $slr-&gt;resume();
            next READ;
        }
        last READ;
    } ## end READ: while (1)
    my $expected_events = &lt;&lt;'=== EOS ===';
    Events at position 0: ^test ^a
    Events at position 1: &quot;a&quot; ^b ^start1 ^start2
    Events at position 3: &quot;b&quot; start1$ ^c ^mid1
    Events at position 5: &quot;c&quot; start2$ ^d ^mid2
    Events at position 6: insert d
    Events at position 21: d$ mid1$ mid2$ e[] ^e ^f
    Events at position 23: &quot;e&quot; e$ e[] ^e ^f
    Events at position 25: &quot;e&quot; e$ ^f
    Events at position 27: &quot;f&quot; g[] g1[] g3[] g2[] g4[] ^h
    Events at position 29: &quot;h&quot; test$
    === EOS ===
</pre> <h2>Unnamed events</h2>
<p>Use of unnamed events is strongly discouraged. However, to support legacy code, unnamed events are still supported.</p>
<p>Unnamed events are declared by &quot;:lexeme&quot; pseudo-rules, when the &quot;pause&quot; adverb is used without the &quot;event&quot; adverb. Since the the &quot;pause&quot; adverb creates a SLIF parse event, but the &quot;event&quot; adverb provides the event's name, this results in a SLIF parse event without a name -- an unnamed event.</p>
<p>Unnamed events cannot be accessed using the &quot;$slr-&gt;events()&quot; method. The only accessors for unnamed events are the &quot;$slr-&gt;pause_lexeme()&quot; method and the &quot;$slr-&gt;pause_span()&quot; method.</p> <h2>Copyright and License</h2>
<pre>  Copyright 2022 Jeffrey Kegler
  This file is part of Marpa::R2.  Marpa::R2 is free software: you can
  redistribute it and/or modify it under the terms of the GNU Lesser
  General Public License as published by the Free Software Foundation,
  either version 3 of the License, or (at your option) any later version.
  Marpa::R2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.
  You should have received a copy of the GNU Lesser
  General Public License along with Marpa::R2.  If not, see
  http://www.gnu.org/licenses/.
</pre>
