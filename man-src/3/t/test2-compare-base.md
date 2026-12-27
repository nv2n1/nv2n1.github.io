---
title: "Test2::Compare::Base(3)"
name: "test2-compare-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-base/"
description: "Test2::Compare::Base – Base class for comparison classes."
---

<p>Test2::Compare::Base – Base class for comparison classes.</p> <h2>DESCRIPTION</h2>
<p>All comparison classes for Test2::Compare should inherit from this base class.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Test2::Compare::MyCheck;
    use strict;
    use warnings;
    use base 'Test2::Compare::Base';
    use Test2::Util::HashBase qw/stuff/;
    sub name { 'STUFF' }
    sub operator {
        my $self = shift;
        my ($got) = @_;
        return 'eq';
    }
    sub verify {
        my $self = shift;
        my $params = @_;
        # Always check if $got exists! This method must return false if no
        # value at all was received.
        return 0 unless $params{exists};
        my $got = $params{got};
        # Returns true if both values match. This includes undef, 0, and other
        # false-y values!
        return $got eq $self-&gt;stuff;
    }</code></pre><h2>METHODS</h2>
<p>Some of these must be overridden, others can be.</p>
<dl> 
<dt>$dclass = $check-&gt;delta_class</dt> 
<dd>Returns the delta subclass that should be used. By default Test2::Compare::Delta is used.</dd> 
<dt>@deltas = $check-&gt;deltas(id =&gt; $id, exists =&gt; $bool, got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dt> 
<dd>Should return child deltas.</dd> 
<dt>@lines = $check-&gt;got_lines($got)</dt> 
<dd>This is your chance to provide line numbers for errors in the $got structure.</dd> 
<dt>$op = $check-&gt;<b>operator()</b></dt> 
 
<dt>$op = $check-&gt;operator($got)</dt> 
<dd>Returns the operator that was used to compare the check with the received data in $got. If there was no value for got then there will be no arguments, undef will only be an argument if undef was seen in $got. This is how you can tell the difference between a missing value and an undefined one.</dd> 
<dt>$bool = $check-&gt;verify(id =&gt; $id, exists =&gt; $bool, got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dt> 
<dd>Return true if there is a shallow match, that is both items are arrayrefs, both items are the same string or same number, etc. This should not recurse, as deep checks are done in &quot;$check-&gt;deltas()&quot;.</dd> 
<dt>$name = $check-&gt;name</dt> 
<dd>Get the name of the check.</dd> 
<dt>$display = $check-&gt;render</dt> 
<dd>What should be displayed in a table for this check, usually the name or value.</dd> 
<dt>$delta = $check-&gt;run(id =&gt; $id, exists =&gt; $bool, got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dt> 
<dd>This is where the checking is done, first a shallow check using &quot;$check-&gt;verify&quot;, then checking &quot;$check-&gt;deltas()&quot;. &quot;\%seen&quot; is used to prevent cycles.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
