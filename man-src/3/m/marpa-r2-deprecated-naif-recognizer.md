---
title: "Marpa::R2::Deprecated::NAIF::Recognizer(3)"
name: "marpa-r2-deprecated-naif-recognizer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-recognizer/"
description: "Marpa::R2::Deprecated::NAIF::Recognizer – NAIF recognizers"
---

<p>Marpa::R2::Deprecated::NAIF::Recognizer – NAIF recognizers</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Synopsis</h2>
<pre><code>    my $recce = Marpa::R2::Recognizer-&gt;new( { grammar =&gt; $grammar } );
    $recce-&gt;read( 'Number', 42 );
    $recce-&gt;read('Multiply');
    $recce-&gt;read( 'Number', 1 );
    $recce-&gt;read('Add');
    $recce-&gt;read( 'Number', 7 );</code></pre><h2>Description</h2>
<p>This document describes recognizers for Marpa's named argument interface (NAIF). If you are a beginner, or are not sure which interface you are interested in, or do not know what the NAIF interfaces is, you probably are looking for the document on recognizers for the SLIF interface.</p>
<p>To create a recognizer object, use the &quot;new&quot; method.</p>
<p>To read input, use the &quot;read&quot; method.</p>
<p>To evaluate a parse tree, based on the input, use the &quot;value&quot; method.</p> <h3>Token streams</h3>
<p>By default, Marpa uses the token-stream model of input. The token-stream model is standard -- so standard the most documents about parsing do not bother to describe it. In the token-stream model, each read adds a token at the current location, then advances the current location by one. The location before any input is numbered 0 and if <i>N</i> tokens are parsed, they fill the locations from 1 to <i>N</i>.</p>
<p>This document will describe only the token-stream model of input. Marpa allows other models of the input, but their use requires special method calls, which are described in the document on alternative input models.</p> <h2>Constructor</h2> <h3><b>new()</b></h3>
<pre>    my $recce = Marpa::R2::Recognizer-&gt;new( { grammar =&gt; $grammar } );
</pre>
<p>The &quot;new&quot; method creates a recognizer object. The &quot;new&quot; method either returns a new recognizer object or throws an exception.</p>
<p>The arguments to the &quot;new&quot; method are references to hashes of named arguments. In each key/value pair of these hashes, the key is the argument name, and the hash value is the value of the argument. The named arguments are described below.</p> <h2>Accessors</h2> <h3><b>check_terminal()</b></h3>
<pre>    my $is_symbol_a_terminal = $recce-&gt;check_terminal('Document');
</pre>
<p>Returns a Perl true when its argument is the name of a terminal symbol. Otherwise, returns a Perl false. Not often needed.</p> <h3><b>events()</b></h3>
<pre>    my @expected_symbols =
        map { $_-&gt;[1]; }
        grep { $_-&gt;[0] eq 'SYMBOL_EXPECTED' } @{ $recce-&gt;events() };
</pre>
<p>Returns a reference to an array of the events from the last &quot;<b>read()</b>&quot; method call. Each element of the array is a subarray or 1 or 2 elements. The first element of the subarray is the name of an event type, as described in &quot;Recognizer events&quot;. The second element is the event value of the event, where that is applicable. For more detail, see &quot;Recognizer events&quot;.</p> <h3><b>exhausted()</b></h3>
<pre>        $recce-&gt;exhausted() and die 'Recognizer exhausted';
</pre>
<p>The &quot;exhausted&quot; method returns a Perl true if parsing in a recognizer is exhausted, and a Perl false otherwise. Parsing is exhausted when the recognizer will not accept any further input. By default, a recognizer event occurs if parsing is exhausted. An attempt to read input into an exhausted parser causes an exception to be thrown. The recognizer event and the exception are all that many applications require, but this method allows the recognizer's exhaustion status to be discovered directly.</p> <h3><b>latest_earley_set()</b></h3>
<pre>    my $latest_earley_set = $recce-&gt;latest_earley_set();
</pre>
<p>Return the location of the latest (in other words, the most recent) Earley set. In the places where it is most often needed, the latest Earley set is the default, and there is usually no need to request the explicit value of the latest Earley set.</p> <h3><b>progress()</b></h3>
<p>Given the location (Earley set ID) as its argument, returns an array that describes the parse progress at that location. Details on progress reports can be found in their own document.</p> <h3><b>terminals_expected()</b></h3>
<pre>    my $terminals_expected = $recce-&gt;terminals_expected();
</pre>
<p>Returns a reference to a list of strings, where the strings are the names of the terminals acceptable at the current location. In the default input model, the presence of a terminal in this list means that terminal will be acceptable in the next &quot;read&quot; method call. This is highly useful for Ruby Slippers parsing.</p> <h2>Mutators</h2> <h3><b>expected_symbol_event_set()</b></h3>
<pre>    $recce-&gt;expected_symbol_event_set( 'endmark', 1 );
</pre>
<p>Marpa can generate a recognizer event when a symbol is expected at the current earleme. This method takes a symbol name as its first argument, and turns the expected-symbol event for that symbol on or off, according to whether its second argument is 1 or 0. Always succeeds or throws an exception.</p>
<p>Events can occur at location 0 -- when the recognizer is first created. However, the event setting of expected_symbol_event_set() cannot have an effect until after the first token is read -- after location 0. In cases where this is an issue, the &quot;event_if_expected&quot; named argument of the &quot;<b>new()</b>&quot; method can be used to set an expected-symbol event.</p> <h3><b>read()</b></h3>
<pre>    $recce-&gt;read( 'Number', 42 );
    $recce-&gt;read('Multiply');
    $recce-&gt;read( 'Number', 1 );
    $recce-&gt;read('Add');
    $recce-&gt;read( 'Number', 7 );
</pre>
<p>The &quot;read&quot; method reads one token at the current parse location. It then advances the current location by 1.</p>
<p>&quot;read&quot; takes two arguments: a <b>token name</b> and a <b>token value</b>. The token name is required. It must be the name of a valid terminal symbol. The token value is optional. It defaults to a Perl &quot;undef&quot;. For details about terminal symbols, see &quot;Terminal symbols&quot; in Marpa::R2::Deprecated::NAIF::Grammar.</p>
<p>The parser may accept or reject the token. If the parser accepted the token, the &quot;read&quot; method returns the number of recognizer events that occurred during the &quot;read&quot;. For more about events, see &quot;Recognizer events&quot;.</p>
<p>Marpa may reject a token because it is not one of those acceptable at the current location. When this happens, &quot;read&quot; returns a Perl &quot;undef&quot;. A rejected token need not end parsing -- it is perfectly possible to retry the &quot;read&quot; call with another token. This is, in fact, an important technique in Ruby Slippers parsing. For details, see the section on Ruby Slippers parsing.</p>
<p>For other failures, including an attempt to &quot;read&quot; a token into an exhausted parser, Marpa throws an exception.</p> <h3><b>set()</b></h3>
<pre>    $recce-&gt;set( { max_parses =&gt; 10, } );
</pre>
<p>The &quot;set&quot; method's arguments are references to hashes of named arguments. The &quot;set&quot; method can be used to set or change named arguments after the recognizer has been created. Details of the named arguments are below.</p> <h3><b>value()</b></h3>
<pre>    my $value_ref = $recce-&gt;value;
    my $value = $value_ref ? ${$value_ref} : 'No Parse';
</pre>
<p>Because Marpa parses ambiguous grammars, every parse is a series of zero or more parse trees. There are zero parse trees if there was no valid parse of the input according to the grammar.</p>
<p>The &quot;value&quot; method call evaluates the next parse tree in the parse series, and returns a reference to the parse result for that parse tree. If there are no more parse trees, the &quot;value&quot; method returns &quot;undef&quot;.</p> <h3><b>reset_evaluation()</b></h3>
<pre>        $recce-&gt;reset_evaluation();
        $recce-&gt;set( { end =&gt; $loc, max_parses =&gt; 999, } );
</pre>
<p>The reset_evaluation() method ends a parse series, and starts another. It can be used to &quot;restart&quot; the parse series. Restarting the parse series with the reset_evaluation() method allows the application to specify new values for the &quot;closures&quot;, &quot;end&quot; and &quot;ranking_method&quot; named arguments. Once a parse series is underway, these values cannot be changed.</p>
<p>The most common use for reset_evaluation() method is to parse a single input stream at different end points. This can also be done by creating a new recognizer and re-reading the input from the beginning, but it is much more efficient to evaluate a single recognizer run several times, using different parse end locations. After the parse is restarted using the reset_evaluation() method, the recognizer's set() method and its &quot;end&quot; named argument can be used to change the parse end location.</p> <h2>Trace accessors</h2> <h3><b>show_progress()</b></h3>
<pre>    print $recce-&gt;show_progress()
        or die &quot;print failed: $ERRNO&quot;;
</pre>
<p>Returns a string describing the progress of the parse. With no arguments, the string contains reports for the current location. With a single integer argument <i>N</i>, the string contains reports for location <i>N</i>. With two numeric arguments, <i>N</i> and <i>M</i>, the arguments are interpreted as a range of locations and the returned string contains reports for all locations in the range. (&quot;Location&quot; as referred to in this section, and elsewhere in this document, is what is also called the Earley set ID.)</p>
<p>If an argument is negative, <i>-N</i>, it indicates the <i>N</i>th location counting backward from the furthest location of the parse. For example, if 42 was the furthest location, -1 would be location 42 and -2 would be location 41. For example, the method call &quot;$recce-&gt;show_progress(-3, -1)&quot; returns reports for the last three locations of the parse. The method call &quot;$recce-&gt;show_progress(0, -1)&quot; will print progress reports for the entire parse.</p>
<p>&quot;show_progress&quot; is Marpa's most powerful tool for debugging application grammars. It can also be used to track the progress of a parse or to investigate how a parse works. A much fuller description, with an example, is in the document on debugging Marpa grammars.</p> <h2>Named arguments</h2>
<p>The recognizer's named arguments are accepted by its &quot;new&quot; and &quot;set&quot; methods.</p> <h3>closures</h3>
<p>The value of &quot;closures&quot; named argument must be a reference to a hash. In each key/value pair of this hash, the key must be an action name. The hash value must be a CODE ref. The &quot;closures&quot; named argument is not allowed once evaluation has begun.</p>
<p>When an action name is a key in the &quot;closures&quot; named argument, the usual action resolution mechanism of the semantics is bypassed. One common use of the &quot;closures&quot; named argument is to allow anonymous subroutines to be semantic actions. For more details, see the document on semantics.</p> <h3>end</h3>
<p>The &quot;end&quot; named argument specifies the parse end location. The default is for the parse to end where the input did, so that the parse returned is of the entire input. The &quot;end&quot; named argument is not allowed once evaluation has begun. &quot;Location&quot; as referred to here and elsewhere in this document is what is also called an Earley set ID.</p> <h3>event_if_expected</h3>
<p>The value of the &quot;event_if_expected&quot; named argument must be a reference to an array of symbol names. Expected-symbol events will be turned on for those symbol names. Expected-symbol events may be turned off (or back on) using the &quot;<b>expected_symbol_event_set()</b>&quot; method. The advantage of the &quot;event_if_expected&quot; named argument is that it takes effect as soon as the recognizer is created, while events set using the &quot;<b>expected_symbol_event_set()</b>&quot; method cannot occur until after the first token is read.</p> <h3>grammar</h3>
<p>The &quot;new&quot; method is required to have a &quot;grammar&quot; named argument. Its value must be a precomputed Marpa grammar object. The &quot;grammar&quot; named argument is not allowed anywhere else.</p> <h3>max_parses</h3>
<p>If non-zero, causes a fatal error when that number of parse results is exceeded. &quot;max_parses&quot; is useful to limit CPU usage and output length when testing and debugging. Stable and production applications may prefer to count the number of parses, and take a less Draconian response when the count is exceeded.</p>
<p>The value must be an integer. If it is zero, there will be no limit on the number of parse results returned. The default is for there to be no limit.</p> <h3>ranking_method</h3>
<p>The value must be a string: one of &quot;&quot;none&quot;&quot;, &quot;&quot;rule&quot;&quot;, or &quot;&quot;high_rule_only&quot;&quot;. When the value is &quot;&quot;none&quot;&quot;, Marpa returns the parse results in arbitrary order. This is the default. The &quot;ranking_method&quot; named argument is not allowed once evaluation has begun.</p>
<p>The &quot;&quot;rule&quot;&quot; and &quot;&quot;high_rule_only&quot;&quot; ranking methods allows the user to control the order in which parse results are returned by the &quot;value&quot; method, and to exclude some parse results from the parse series. For details, see the document on parse order.</p> <h3>too_many_earley_items</h3>
<p>The &quot;too_many_earley_items&quot; argument is optional. If specified, it sets the <b>Earley item warning threshold</b>. If an Earley set becomes larger than the Earley item warning threshold, a recognizer event is generated, and a warning is printed to the trace file handle.</p>
<p>Marpa parses from any BNF, and can handle grammars and inputs which produce large Earley sets. But parsing that involves large Earley sets can be slow. Large Earley sets are something most applications can, and will wish to, avoid.</p>
<p>By default, Marpa calculates an Earley item warning threshold based on the size of the grammar. The default threshold will never be less than 100. If the Earley item warning threshold is set to 0, no recognizer event is generated, and warnings about large Earley sets are turned off.</p> <h3>trace_actions</h3>
<p>The &quot;trace_actions&quot; named argument is a boolean. If the boolean value is true, Marpa prints tracing information as it resolves action names to Perl closures. A boolean value of false turns tracing off, which is the default. Traces are written to the trace file handle.</p> <h3>trace_file_handle</h3>
<p>The value is a file handle. Traces and warning messages go to the trace file handle. By default the trace file handle is inherited from the grammar used to create the recognizer.</p> <h3>trace_terminals</h3>
<p>Very handy in debugging, and often useful even when the problem is not in the lexing. The value is a trace level. When the trace level is 0, tracing of terminals is off. This is the default.</p>
<p>At a trace level of 1 or higher, Marpa produces a trace message for each terminal as it is accepted or rejected by the recognizer. At a trace level of 2 or higher, the trace messages include, for every location, a list of the terminals expected. In practical grammars, output from trace level 2 can be voluminous.</p> <h3>trace_values</h3>
<p>The &quot;trace_values&quot; named argument is a numeric trace level. If the numeric trace level is 1, Marpa prints tracing information as values are computed in the evaluation stack. A trace level of 0 turns value tracing off, which is the default. Traces are written to the trace file handle.</p> <h3>warnings</h3>
<p>The value is a boolean. Warnings are written to the trace file handle. By default, the recognizer's warnings are on. Usually, an application will want to leave them on.</p> <h2>Recognizer events</h2>
<p>The recognizer's read() method can generate events. To access events, use the recognizer's &quot;<b>events()</b>&quot; method.</p>
<p>The &quot;EARLEY_ITEM_THRESHOLD&quot; and The &quot;EXHAUSTED&quot; events are enabled by default. Events optionally have an &quot;event value&quot;, as specified in the description of each event. The following events are possible.</p> <h3>EARLEY_ITEM_THRESHOLD</h3>
<p>The Earley item threshold was exceeded. For more about the Earley item warning threshold, see &quot;too_many_earley_items&quot;. No event value is defined for this event. This event is enabled by default.</p> <h3>EXHAUSTED</h3>
<p>&quot;Exhaustion&quot; means that the next &quot;read&quot; call must fail, because there is no token that will be acceptable to it. More details on &quot;exhaustion&quot; are in a section below. No event value is defined for this event. This event is enabled by default.</p> <h3>SYMBOL_EXPECTED</h3>
<p>A &quot;symbol expected&quot; event means that a symbol is expected at that point. The event value of this event is the symbol whose expectation caused the event. This event is disabled by default. For details, see &quot;<b>expected_symbol_event_set()</b>&quot;.</p> <h2>Parse exhaustion</h2>
<p>A parse is <b>exhausted</b> when it will accept no more input. An <b>exhausted</b> parse is not necessarily a failed parse. Grammars are often written so that once they &quot;find what they are looking for&quot;, no further input is acceptable. Grammars of that kind become exhausted when they succeed.</p>
<p>By default, a recognizer event occurs whenever the parse is exhausted. An application can also check for exhaustion explicitly, using the recognizer's &quot;exhausted&quot; method.</p> <h2>Ruby Slippers parsing</h2>
<pre>    $recce = Marpa::R2::Recognizer-&gt;new( { grammar =&gt; $grammar } );
    my @tokens = (
        [ 'Number', 42 ],
        ['Multiply'], [ 'Number', 1 ],
        ['Add'],      [ 'Number', 7 ],
    );
    TOKEN: for ( my $token_ix = 0; $token_ix &lt;= $#tokens; $token_ix++ ) {
        defined $recce-&gt;read( @{ $tokens[$token_ix] } )
            or fix_things( $recce, $token_ix, \@tokens )
            or die q{Don't know how to fix things};
    }
</pre>
<p>Marpa is able to tell the application which symbols are acceptable as tokens at the next location in the parse. The &quot;terminals_expected&quot; method returns the list of tokens that <b>will</b> be accepted by the next &quot;read&quot;. The application can use this information to change the input &quot;on the fly&quot; so that it is acceptable to the parser.</p>
<p>An application can also take a &quot;try it and see&quot; approach. If an application is not sure whether a token is acceptable or not, the application can try to read the dubious token using the &quot;read&quot; method. If the token is rejected, the &quot;read&quot; method call will return a Perl &quot;undef&quot;. At that point, the application can retry the &quot;read&quot; with a different token.</p> <h3>An example</h3>
<p>Marpa's HTML parser, Marpa::HTML, is an example of how Ruby Slippers parsing can help with a non-trivial, real-life application. When a token is rejected in Marpa::HTML, it changes the input to match the parser's expectations by</p>
<ul> <li>Modifying existing tokens, and</li> <li>Creating new tokens.</li>
</ul>
<p>The second technique, the creation of new &quot;virtual&quot; tokens, is used by Marpa::HTML to deal with omitted start and end tags. The actual HTML grammar that Marpa::HTML uses takes an oversimplified view of the HTML -- it assumes, even when the HTML standards do not require it, that start and end tags are always present. For most HTML files of interest, this assumption will be contrary to fact.</p>
<p>Ruby Slippers parsing is used to make the grammar's over-simplistic view of the world come true for it. Whenever a token is rejected, Marpa::HTML looks at the expected tokens list. If it sees that a start or end tag is expected, Marpa::HTML creates a token for it -- a completely new &quot;virtual&quot; token that gives the parser exactly what it expects. Marpa::HTML then resumes input at the point in the original input stream where it left off.</p> <h2>Copyright and License</h2>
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
