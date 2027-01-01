---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitUselessTopic(3)"
name: "perl-critic-policy-builtinfunctions-prohibituselesstopic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibituselesstopic/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitUselessTopic – Don't pass $_ to built-in functions that assume it, or to most filetest operators."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitUselessTopic – Don't pass $_ to built-in functions that assume it, or to most filetest operators.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>There are a number of places where $_, or &quot;the topic&quot; variable, is unnecessary.</p> <h3>Topic unnecessary for certain Perl built-in functions</h3>
<p>Many Perl built-in functions will operate on $_ if no argument is passed. For example, the &quot;length&quot; function will operate on $_ by default. This snippet:</p>

<pre>    for ( @list ) {
        if ( length( $_ ) == 4 ) { ...
</pre>
<p>is more idiomatically written as:</p>

<pre>    for ( @list ) {
        if ( length == 4 ) { ...
</pre>
<p>In the case of the &quot;split&quot; function, the second argument is the one that defaults to $_. This snippet:</p>

<pre>    for ( @list ) {
        my @args = split /\t/, $_;
</pre>
<p>is better written as:</p>

<pre>    for ( @list ) {
        my @args = split /\t/;
</pre>
<p>There is one built-in that this policy does <b>not</b> check for: &quot;reverse&quot; called with $_.</p>
<p>The &quot;reverse&quot; function only operates on $_ if called in scalar context. Therefore:</p>

<pre>    for ( @list ) {
        my $backwards = reverse $_;
</pre>
<p>is better written as:</p>

<pre>    for ( @list ) {
        my $backwards = reverse;
</pre>
<p>However, the distinction for scalar vs. list context on &quot;reverse&quot; is not yet working. See KNOWN BUGS below.</p> <h3>Topic unnecessary for most filetest operators</h3>
<p>Another place that $_ is unnecessary is with a filetest operator.</p>

<pre>    # These are identical.
    my $size = -s $_;
    my $size = -s;
    # These are identical.
    if ( -r $_ ) { ...
    if ( -r ) { ...
</pre>
<p>The exception is after the &quot;-t&quot; filetest operator, which instead of defaulting to $_ defaults to &quot;STDIN&quot;.</p>

<pre>    # These are NOT identical.
    if ( -t $_ ) { ...
    if ( -t ) { ...  # Checks STDIN, not $_
</pre> <h2>KNOWN BUGS</h2>
<p>This policy flags a false positive on &quot;reverse&quot; called in list context, since &quot;reverse&quot; in list context does <i>not</i> assume $_.</p>

<pre>    my $s = reverse( $_ ); # $_ is useless.
    my @a = reverse( $_ ); # $_ is not useless here.
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy@petdance.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013-2022 Andy Lester &lt;andy@petdance.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
