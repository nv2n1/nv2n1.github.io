---
title: "Marpa::R2::Deprecated::NAIF::Progress(3)"
name: "marpa-r2-deprecated-naif-progress"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-progress/"
description: "Marpa::R2::Deprecated::NAIF::Progress – Progress reports for the NAIF"
---

<p>Marpa::R2::Deprecated::NAIF::Progress – Progress reports for the NAIF</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>About this document</h2>
<p>This document describes Marpa's progress reports for its named argument interface (NAIF). If you are a beginner, or are not sure which interface you are interested in, or do not know what the NAIF interfaces is, you probably are looking for the document on progress reports for the SLIF interface.</p>
<p>Progress reports allow an application to know exactly where it is in the parse at any point. For parse locations of the user's choosing, progress reports list all the rules in play, and indicate the location at which the rule started, and how far into the rule parsing has progressed.</p>
<p>For those new to parsing, this &quot;situational awareness&quot; might seem to be a feature that they can expect from any servicable parser. In fact, situation awareness in most parsers is extremely limited, and it tends to be more limited in those parsers considered production quality. Marpa is not just unusual in the amount of feedback it offers the application, it breaks new ground.</p>
<p>Progress reports are extremely useful in debugging grammars. Because debugging creates a clear &quot;narrative&quot;, the detailed example in this document is a debugging situation. Readers specifically interested in debugging a grammar should read the document on tracing problems before reading this document.</p> <h2>Introduction to Earley parsing</h2>
<p>To read the &quot;show_progress&quot; output, it is important to have a basic idea of what Earley items are, and of what the information in them means. Everything that the user needs to know is explained in this section.</p> <h3>Dotted rules</h3>
<p>The idea behind Earley's algorithm is that you can parse by building a table of rules and where you are in those rules. &quot;Where&quot; means two things: location in the rule relative to the rule's symbols, and location relative to the parse's input stream.</p>
<p>Let's look at an example of a rule in a context-free grammar. Here's the rule for assignment from the Perl distribution's &quot;perly.y&quot;</p>
<p>&quot;    termbinop -&gt; term ASSIGNOP term&quot;</p>
<p>&quot;ASSIGNOP&quot; is &quot;perly.y&quot;'s internal name for the assignment operator. In plain Perl terms, this is the &quot;&quot;=&quot;&quot; character.</p>
<p>In parsing this rule, we can be at any of four possible locations. One location is at the beginning, before all of the symbols. The other three locations are immediately after each of the rule's three symbols.</p>
<p>Within a rule, position relative to the symbols of the rule is traditionally indicated with a dot. In fact, the symbol-relative rule position is very often called the <b>dot location</b>. Taken as a pair, a rule and a dot location are called a <b>dotted rule</b>.</p>
<p>Here's our rule with a dot location indicated:</p>
<p>&quot;    termbinop -&gt; · term ASSIGNOP term&quot;</p>
<p>The dot location in this dotted rule is at the beginning. A dot location at the beginning of a dotted rule means that we have not recognized any symbols in the rule yet. All we are doing is predicting that the rule will occur. A dotted rule with the dot before all of its symbols is called a <b>prediction</b> or a <b>predicted rule</b>.</p>
<p>Here's another dotted rule:</p>
<p>&quot;    termbinop -&gt; term · ASSIGNOP term&quot;</p>
<p>In this dotted rule, we are saying we have seen a &quot;term&quot;, but have not yet recognized an &quot;ASSIGNOP&quot;.</p>
<p>There's another special kind of dotted rule, a completion. A <b>completion</b> (also called a <b>completed rule</b>) is a dotted rule with the dot after all of the symbols. Here is the completion for the rule that we have been using as an example:</p>
<p>&quot;    termbinop -&gt; term ASSIGNOP term ·&quot;</p>
<p>A completion indicates that a rule has been fully recognized.</p> <h3>Earley items</h3>
<p>The dotted rules contain all but one piece of the information that Earley's algorithm needs to track. The missing piece is the second of the two &quot;wheres&quot;: where in the input stream. To associate input stream location and dotted rules, Earley's algorithm uses what are now called Earley items.</p>
<p>A convenient way to think of an <b>Earley item</b> is as a triple, or 3-tuple, consisting of dotted rule, origin and current location. The <b>origin</b> is the location in the input stream where the dotted rule starts. The <b>current location</b> (also called the <b>dot location</b>) is the location in the input stream which corresponds to the dot position.</p>
<p>Two noteworthy consequences follow from the way in which origin and current location are defined. First, if a dotted rule is a prediction, then origin and current location will always be the same. Second, the input stream location where a rule ends is not tracked unless the dotted rule is a completion. In other cases, an Earley item does not tell us if a rule will ever be completed, much less at which location.</p> <h2>The example</h2>
<p>For this example of debugging, I've taken a very common example of a grammar and deliberately introduced a problem. (All the code and the full trace outputs for this example are in the Appendix.) I've commented out the correct start rule:</p>

<pre>        ## { lhs =&gt; 'Expression', rhs =&gt; [qw/Term/] },
</pre>
<p>and replaced it with another start rule, one which will cause problems:</p>

<pre>        { lhs =&gt; 'Expression', rhs =&gt; [qw/Factor/] },
</pre>
<p>In what follows, we'll pretend we don't already know where the problem is, and use the Marpa diagnostics and tracing facilities to &quot;discover&quot; it.</p> <h2>First warning</h2>
<p>Right off the bat, we get two warning messages:</p>

<pre>    Inaccessible symbol: Add
    Inaccessible symbol: Term
</pre>
<p>If we were alert, these would be enough to tell us there is a serious problem. &quot;Inaccessible&quot; symbols are symbols which cannot be reached from the start symbol. This means that the grammar will never produce them, and that parses will never find them in the input.</p>
<p>Since &quot;Add&quot; and &quot;Term&quot; are both important symbols in our application, that should tell us our grammar has a serious problem. In fact, these warning messages would often be enough to point us to the error. But, in order to look at more of Marpa's tracing facilities, let's pretend we have not had our morning coffee, and that we miss the significance of these warning messages.</p> <h2>Output from <b>trace_terminals()</b></h2>
<p>Before looking at Marpa's progress reports, it is usually best to orient yourself by looking at the output from &quot;trace_terminals&quot;. Typically, you will be interested in the last tokens to be accepted, and perhaps also in the tokens the recognizer was looking for when it didn't find what it wanted. Sometimes that information alone is enough to make it clear where the problem is.</p>
<p>The full &quot;trace_terminals&quot; output for this example is in the Appendix. We see that the recognizer seems to accept &quot;&quot;42*1&quot;&quot; but it fails when it confronts the plus sign (&quot;&quot;+&quot;&quot;). The last two lines are:</p>

<pre>    Accepted &quot;Number&quot; at 2-3
    Expecting &quot;Multiply&quot; at 3
</pre>
<p>A note in passing: Marpa shows the location of the tokens it accepts as a range of locations. For &quot;Number&quot;, the range is &quot;&quot;2-3&quot;&quot;, indicating that the token starts at location 2 and ends at location 3. In its default input model, all tokens have length 1, so this is clearly information overkill. But Marpa allows other input models, and in those models the information about start and end location of the token is important.</p>
<p>Returning to the problem at hand: We notice that at location 3 we are expecting a &quot;Multiply&quot; operator, but not an &quot;Add&quot; operator. That should strike us as strange, and send us back to the grammar. But for the sake of our example we will assume that we are slow on the uptake today, and that this does not clue us in. We move on.</p> <h2>Output from <b>show_progress()</b></h2>
<p>Marpa's most powerful tool for debugging grammars is its progress report, which shows the Earley items being worked on. In the Appendix, progress reports for the entire parse are shown. Our example in this document is a very small one, so that producing progress reports for the entire parse is a reasonable thing to do in this case. If a parse is at all large, you will usually need to be selective.</p>
<p>The progress report that is usually of most interest is the one for the Earley set that you were working on when the error occurred. This is called the <b>current location</b>. In our example the current location is location 3. By default, &quot;show_progress&quot; prints out only the progress reports for the current location.</p>
<p>Here are the progress reports for the current location, location 3, from our example.</p>

<pre>      F0 @0-3 Expression -&gt; Factor .
      F2 @2-3 Factor -&gt; Number .
      R4:1 x2 @0,2-3 Factor -&gt; Factor . Multiply Factor
      F4 @0-3 Factor -&gt; Factor Multiply Factor .
</pre> <h3>Progress report lines</h3>
<p>The last field of each Progress Report line shows, in fully expanded form, the dotted rule we were working on. Since that is the most important information, it may be tempting to skip the rest of this section, and move directly forward with the debugging.</p>
<p>In fact, you might want to do exactly that -- skip to the beginning of the next section. What follows talks about the details of the format of the first few fields in each progress report line. These first few fields, while helpful, are also usually one or more of obvious in their meaning, not relevant to our example, and repetitive of information which can be deduced from other fields.</p>

<pre>      F0 @0-3 Expression -&gt; Factor .
</pre>
<p>Prefixed to the dotted rule are two fields: &quot;&quot;F0 @0-3&quot;&quot;. The &quot;&quot;F0&quot;&quot; says that this is a completed or <b>final</b> rule, and that it is rule number 0. The rule number is used in other tracing and debugging output, when displaying the whole rule would take too much space. In what follows we won't need the rule number.</p>
<p>The &quot;&quot;@0-3&quot;&quot; describes the location of the dotted rule in the parse. In its simplest form, the location field is two location numbers, separated by a hyphen. The first location number is the origin, the place where Marpa first started recognizing the rule. The last location number is the dot location, the location location of the dot in a dotted rule. &quot;&quot;@0-3&quot;&quot; say that this rule began at location 0, and that the dot is at location 3.</p>
<p>The current location is location 3, and this is no coincidence. Whenever we are displaying the progress report for an location, all the progress report lines will have their dot location at that location.</p>
<p>As an aside, notice that the left hand side symbol is &quot;Expression&quot;. That is the start symbol. The presence of a completed start rule in our progress report indicates that if our input ended at location 3, it would be a valid sentence in the language of our grammar.</p>
<p>Let's look at another progress report line:</p>

<pre>      R4:1 x2 @0,2-3 Factor -&gt; Factor . Multiply Factor
</pre>
<p>Here the &quot;&quot;R4:1&quot;&quot; indicates that this is rule number 4 (the &quot;&quot;R&quot;&quot; stands for rule number) and that its dot position is after the first symbol on the right hand side. Symbol positions are numbered using the ordinal of the symbol just before the position. Symbols are numbered starting with 1, and symbol position 1 is the position immediately after symbol 1.</p>
<p>The next field (&quot;&quot;x2&quot;&quot;) is new. It is a count. A progress report can contain multiple instances of the same dotted rule, and when there is more than one, a count field is included in the progress report line. Here the &quot;&quot;x2&quot;&quot; indicates that there are two instances of &quot;Factor -&gt; Factor . Multiply Factor&quot; at this location.</p>
<p>Multiple instances of a dotted rule will differ in their origin, and where they do, this is shown in the location field of the progress report line. Here the location field is &quot;&quot;@0,2-3&quot;&quot;, which indicates that one instance of this dotted rule has its origin at location 0, and the other has its origin at location 2. All instances reported on a single progress report line will always have the same dot location, and in this case it is location 3.</p>
<p>Predicted rules also appear in progress reports:</p>

<pre>    P2 @2-2 Factor -&gt; . Number
</pre>
<p>Here the &quot;&quot;P&quot;&quot; in the summary field means &quot;predicted&quot;. As with much of the information in the summary field, this only repeats what is obvious from the full expansion of the dotted rule later in the line. But final (or completed) and predicted rules can be important and the initial &quot;F&quot; and &quot;P&quot; make these lines easy to spot.</p>
<p>Notice that in the predicted rule, the origin is the same as the dot location. This will always be the case with predicted rules.</p>
<p>For any given location, no predicted rule has more than one instance. For other dotted rules, there may be many instances of the dotted rule at a single location. In grammars with right recursion, the number of instances is limited only by the length of the recursion. The length of a recursion is limited primarily by the available memory.</p>
<p>When there are many instances of a dotted rule at a single location, it is inconvenient to show all the origins in a comma-separated list. In that case the origins in the location field are shown as a range, with the earliest separated from the most recent by a &quot;&quot;...&quot;&quot;. The example in this document contains no lines with a large number of instances, but here is an example from another grammar. This is the progress report line for the completed rule in a right recursion of length 20.</p>

<pre>    F1 x19 @0...18-20 Top_sequence -&gt; Top Top_sequence .
</pre> <h3>OK! Now to find the bug</h3>
<p>Here again are progress reports at the location where things went wrong:</p>

<pre>      F0 @0-3 Expression -&gt; Factor .
      F2 @2-3 Factor -&gt; Number .
      R4:1 x2 @0,2-3 Factor -&gt; Factor . Multiply Factor
      F4 @0-3 Factor -&gt; Factor Multiply Factor .
</pre>
<p>We see that we have completed rules for &quot;Expression&quot;, and &quot;Factor&quot;, as expected. We also see two Earley items that show that we are in the process of building another &quot;Factor&quot;, and that it is expecting a &quot;Multiply&quot; symbol. This is not the rule we want, but it explains why the &quot;trace_terminals&quot; output showed that the recognizer was expecting a &quot;Multiply&quot; symbol.</p>
<p>What we want to know is, why is the recognizer <b>not</b> expecting an &quot;Add&quot; symbol? Looking back at the grammar, we see that only one rule uses the &quot;Add&quot; symbol: the rule &quot;&quot;Term -&gt; Term Add Term&quot;&quot;. The next step is to look at the Earley items for this rule. But there is a problem. We don't find any.</p>
<p>Next, we ask ourselves, what is the earliest place the &quot;&quot;Term -&gt; Term Add Term&quot;&quot; rule should be appearing? The answer is that there should be a prediction of &quot;&quot;Term -&gt; Term Add Term&quot;&quot; at location 0. So we look at the predictions at location 0.</p>

<pre>      P0 @0-0 Expression -&gt; . Factor
      P2 @0-0 Factor -&gt; . Number
      P4 @0-0 Factor -&gt; . Factor Multiply Factor
</pre>
<p>No &quot;&quot;Term -&gt; Term Add Term&quot;&quot; rule. We are never even predicting a &quot;&quot;Term -&gt; Term Add Term&quot;&quot; rule. We look back at the grammar, and start from the beginning.</p>

<pre>    { lhs     =&gt; 'Expression', rhs =&gt; [qw/Factor/] },
    { lhs =&gt; 'Term',       rhs =&gt; [qw/Factor/] },
    { lhs =&gt; 'Factor',     rhs =&gt; [qw/Number/] },
    {   lhs    =&gt; 'Term',
        rhs    =&gt; [qw/Term Add Term/],
        action =&gt; 'do_add'
    },
    {   lhs    =&gt; 'Factor',
        rhs    =&gt; [qw/Factor Multiply Factor/],
        action =&gt; 'do_multiply'
    },
</pre>
<p>The start symbol is &quot;Expression&quot; and we do see a rule with &quot;Expression&quot; on the left hand side. &quot;Expression&quot; in turn produces a &quot;Factor&quot; symbol, and there are two rules with &quot;Factor&quot; on the left hand side.</p>
<p>But none of these rules ever produce a &quot;Term&quot;. In fact, however far we follow the productions, no rule ever produces a &quot;Term&quot;. At this point we see the problem: If we start at the start symbol, and follow the rules of our grammar, we will never get to a &quot;Term&quot; symbol. Which is exactly what that first warning message was saying.</p>
<p>Now that we know what is wrong, we can reread our grammar, and see that our &quot;Expression -&gt; Factor&quot; rule is wrong. It should be &quot;Expression -&gt; Term&quot;. Change that and the problem is fixed.</p> <h2>Empty rules</h2>
<p>When a symbol is nulled in your parse, &quot;show_progress&quot; does not show its expansion into rules. This reduces clutter, and seems to be the intuitive way to treat nulled rules.</p> <h2>Access to the &quot;raw&quot; progress report information</h2>
<p>This section deals with the progress() recognizer method, which allows access to the raw progress report information. This method is not needed for typical debugging and tracing situations. It is intended for applications which want to leverage Marpa's &quot;situational awareness&quot; in innovative ways.</p> <h3><b>progress()</b></h3>
<pre>    my $report0 = $recce-&gt;progress(0);
</pre>

<pre>    my $latest_report = $recce-&gt;progress();
</pre>
<p>Given the parse location (Earley set ID) as its argument, the progress() recognizer method returns a reference to an array of &quot;report items&quot;. The parse location may be negative. An argument of <i>-X</i> will be interpreted as location <i>N+X+1</i>, where <i>N</i> is the latest Earley set. This means that an argument of -1 indicates the latest Earley set, an argument of -2 indicates the Earley set just before the latest one, etc.</p>
<p>Each report item is a triple: an array of three elements. The three elements are, in order, rule ID, dot position, and origin. The data returned by the two displays above, as well as the data for the other parse locations in our example, are shown below.</p>
<p>The rule ID is the same number that Marpa uses to identify rules in tracing and debugging output. Given a rule ID, an application can find its LHS and RHS symbols using the grammar's rule() method.</p>
<p>Dot position is -1 for completions, and 0 for predictions. Where the report item is not for a completion or a prediction, dot position is <i>N</i>, where <i>N</i> is the number of RHS symbols successfully recognized at the parse location of the progress report.</p>
<p>Origin is parse location (Earley set ID) at which the rule application reported by the report item began. For a prediction, origin will always be the same as the location of the parse report.</p> <h3>Progress reports and efficiency</h3>
<p>When progress reports are used for production parsing, instead of just for debugging and tracing, efficiency considerations become significant. We will start with the good news. progress() is implemented in C, so that the application can usually expect calls to progress() to be extremely fast.</p>
<p>Now, as to the potential bad news: Applications planning frequent use of calls to progress() need to be aware that, where there is a right recursion at a parse location, progress() needs to follow the entire chain of recursions to create the progress report. That this is happening will always be evident from the parse report itself, which will contain one report item for every completion in the right-recursive chain of completions. If an application tries to produce progress reports for a large number of parse locations, and these parse locations have long right recursive chains, it can prove computationally expensive.</p>
<p>The efficiency consideration just mentioned for following right recursions is not an issue for left recursions. Left recursions only produce at most two report items per parse location and are extremely fast to process. It is also not an issue for Marpa's sequence rules, because sequence rules are implemented internally as left recursions.</p> <h2>Appendix: full code and output for the example</h2>
<p>Below are the code, the trace outputs and the progress report for the example used in this document.</p> <h3>Code</h3>
<pre>    my $grammar = Marpa::R2::Grammar-&gt;new(
        {   start          =&gt; 'Expression',
            actions        =&gt; 'My_Actions',
            default_action =&gt; 'first_arg',
            rules          =&gt; [
                ## This is a deliberate error in the grammar
                ## The next line should be:
                ## { lhs =&gt; 'Expression', rhs =&gt; [qw/Term/] },
                ## I have changed the Term to 'Factor' which
                ## will cause problems.
                { lhs =&gt; 'Expression', rhs =&gt; [qw/Factor/] },
                { lhs =&gt; 'Term',       rhs =&gt; [qw/Factor/] },
                { lhs =&gt; 'Factor',     rhs =&gt; [qw/Number/] },
                {   lhs    =&gt; 'Term',
                    rhs    =&gt; [qw/Term Add Term/],
                    action =&gt; 'do_add'
                },
                {   lhs    =&gt; 'Factor',
                    rhs    =&gt; [qw/Factor Multiply Factor/],
                    action =&gt; 'do_multiply'
                },
            ],
        }
    );
</pre>

<pre>    $grammar-&gt;precompute();
    my @tokens = (
        [ 'Number',   42 ],
        [ 'Multiply', q{*} ],
        [ 'Number',   1 ],
        [ 'Add',      q{+} ],
        [ 'Number',   7 ],
    );
    sub My_Actions::do_add {
        my ( undef, $t1, undef, $t2 ) = @_;
        return $t1 + $t2;
    }
    sub My_Actions::do_multiply {
        my ( undef, $t1, undef, $t2 ) = @_;
        return $t1 * $t2;
    }
    sub My_Actions::first_arg { shift; return shift; }
    my $recce = Marpa::R2::Recognizer-&gt;new(
        { grammar =&gt; $grammar, trace_terminals =&gt; 2 } );
    my $token_ix = 0;
    TOKEN: for my $token_and_value (@tokens) {
        last TOKEN if not defined $recce-&gt;read( @{$token_and_value} );
    }
    $progress_report = $recce-&gt;show_progress( 0, -1 );
</pre> <h3>Trace output</h3>
<pre>    Inaccessible symbol: Add
    Inaccessible symbol: Term
    Setting trace_terminals option
    Expecting &quot;Number&quot; at earleme 0
    Accepted &quot;Number&quot; at 0-1
    Expecting &quot;Multiply&quot; at 1
    Accepted &quot;Multiply&quot; at 1-2
    Expecting &quot;Number&quot; at 2
    Accepted &quot;Number&quot; at 2-3
    Expecting &quot;Multiply&quot; at 3
    Rejected &quot;Add&quot; at 3-4
</pre>
<p>Note the use of the term &quot;earleme&quot;. If you are using the default input model, you can assume that earleme means &quot;location&quot;: the earleme and the location will always be exactly the same. Advanced users, using alternative input models, may set it up so that earleme and location are two different things, and in that case the distinction will matter.</p> <h3><b>show_progress()</b> output</h3>
<pre>    P0 @0-0 Expression -&gt; . Factor
    P2 @0-0 Factor -&gt; . Number
    P4 @0-0 Factor -&gt; . Factor Multiply Factor
    F0 @0-1 Expression -&gt; Factor .
    F2 @0-1 Factor -&gt; Number .
    R4:1 @0-1 Factor -&gt; Factor . Multiply Factor
    P2 @2-2 Factor -&gt; . Number
    P4 @2-2 Factor -&gt; . Factor Multiply Factor
    R4:2 @0-2 Factor -&gt; Factor Multiply . Factor
    F0 @0-3 Expression -&gt; Factor .
    F2 @2-3 Factor -&gt; Number .
    R4:1 x2 @0,2-3 Factor -&gt; Factor . Multiply Factor
    F4 @0-3 Factor -&gt; Factor Multiply Factor .
</pre> <h3><b>progress()</b> outputs</h3>
<p>These section contains the output of the progress() method -- the progress reports in their &quot;raw&quot; format. The output is shown in Data::Dumper format, with &quot;Data::Dumper::Indent&quot; set to 0 and &quot;Data::Dumper::Terse&quot; set to 1.</p>
<p>The &quot;Data::Dumper&quot; output from progress() at location 0:</p>

<pre>    [[0,0,0],[2,0,0],[4,0,0]]
</pre>
<p>The &quot;Data::Dumper&quot; output from progress() at location 1:</p>

<pre>    [[0,-1,0],[2,-1,0],[4,1,0]]
</pre>
<p>The &quot;Data::Dumper&quot; output from progress() at location 2:</p>

<pre>    [[2,0,2],[4,0,2],[4,2,0]]
</pre>
<p>The default progress() output is for the latest Earley set, which is location 3 in our example. Here is the progress() output for location 3.</p>

<pre>    [[0,-1,0],[2,-1,2],[4,-1,0],[4,1,0],[4,1,2]]
</pre> <h2>Copyright and License</h2>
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
