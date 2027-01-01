---
title: "Perl::Critic::Policy::ControlStructures::ProhibitPostfixControls(3)"
name: "perl-critic-policy-controlstructures-prohibitpostfixcontrols"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitpostfixcontrols/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitPostfixControls – Write \"if($condition){ do_something() }\" instead of \"do_something() if $condition\"."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitPostfixControls – Write &quot;if($condition){ do_something() }&quot; instead of &quot;do_something() if $condition&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway discourages using postfix control structures (&quot;if&quot;, &quot;for&quot;, &quot;unless&quot;, &quot;until&quot;, &quot;when&quot;, &quot;while&quot;) because they hide control flow. The &quot;unless&quot; and &quot;until&quot; controls are particularly evil because they lead to double-negatives that are hard to comprehend. The only tolerable usage of a postfix &quot;if&quot;/&quot;when&quot; is when it follows a loop break such as &quot;last&quot;, &quot;next&quot;, &quot;redo&quot;, or &quot;continue&quot;.</p>

<pre>    do_something() if $condition;           # not ok
    if ($condition) { do_something() }      # ok
    do_something() while $condition;        # not ok
    while ($condition) { do_something() }   # ok
    do_something() unless $condition;       # not ok
    do_something() unless ! $condition;     # really bad
    if (! $condition) { do_something() }    # ok
    do_something() until $condition;        # not ok
    do_something() until ! $condition;      # really bad
    while (! $condition) { do_something() } # ok
    do_something($_) for @list;             # not ok
    LOOP:
    for my $n (0..100) {
        next if $condition;                 # ok
        last LOOP if $other_condition;      # also ok
        next when m&lt; 0 \z &gt;xms;             # fine too
    }
</pre> <h2>CONFIGURATION</h2>
<p>A set of constructs to be ignored by this policy can specified by giving a value for 'allow' of a string of space-delimited keywords: &quot;if&quot;, &quot;for&quot;, &quot;unless&quot;, &quot;until&quot;, &quot;when&quot;, and/or &quot;while&quot;. An example of specifying allowed flow-control structures in a <i>.perlcriticrc</i> file:</p>

<pre>    [ControlStructures::ProhibitPostfixControls]
    allow = for if until
</pre>
<p>By default, all postfix control keywords are prohibited.</p>
<p>The set of flow-control functions that are exempt from the restriction can also be configured with the 'flowcontrol' directive in your <i>.perlcriticrc</i> file:</p>

<pre>    [ControlStructures::ProhibitPostfixControls]
    flowcontrol = warn die carp croak cluck confess goto exit
</pre>
<p>This is useful if you're using additional modules that add things like &quot;assert&quot; or &quot;throw&quot;.</p> <h2>NOTES</h2>
<p>The &quot;die&quot;, &quot;croak&quot;, and &quot;confess&quot; functions are frequently used as flow-controls just like &quot;next&quot; or &quot;last&quot;. So this Policy does permit you to use a postfix &quot;if&quot; when the statement begins with one of those functions. It is also pretty common to use &quot;warn&quot;, &quot;carp&quot;, and &quot;cluck&quot; with a postfix &quot;if&quot;, so those are allowed too.</p>
<p>The &quot;when&quot; keyword was added to the language after Perl Best Practices was written. This policy treats &quot;when&quot; the same way it does &quot;if&quot;, i.e. it's allowed after flow-control constructs. Thanks to brian d foy for the inspiration &lt;http://www.effectiveperlprogramming.com/blog/543&gt;.</p> <h2>BUGS</h2>
<p>Look for the &quot;do {} while&quot; case and change the explanation to point to page 123 when it is found. RT #37905.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
