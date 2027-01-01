---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitCaptureWithoutTest(3)"
name: "perl-critic-policy-regularexpressions-prohibitcapturewithouttest"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitcapturewithouttest/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitCaptureWithoutTest – Capture variable used outside conditional."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitCaptureWithoutTest – Capture variable used outside conditional.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>If a regexp match fails, then any capture variables ($1, $2, ...) will be unaffected. They will retain whatever old values they may have had. Therefore it's important to check the return value of a match before using those variables.</p>

<pre>    '12312123' =~ /(2)/;
    print $1;    # Prints 2
    '123123123' =~ /(X)/;
    print $1;    # Prints 2, because $1 has not changed.
</pre>
<p>Note that because the values of $1 etc will be unaffected, you cannot determine if a match succeeded by checking to see if the capture variables have values.</p>

<pre>    # WRONG
    $str =~ /foo(.+)/;
    if ( $1 ) {
        print &quot;I found $1 after 'foo'&quot;;
    }
</pre>
<p>This policy checks that the previous regexp for which the capture variable is in-scope is either in a conditional or causes an exception or other control transfer (i.e. &quot;next&quot;, &quot;last&quot;, &quot;redo&quot;, &quot;return&quot;, or sometimes &quot;goto&quot;) if the match fails.</p>
<p>A &quot;goto&quot; is only accepted by this policy if it is a co-routine call (i.e. &quot;goto &amp;foo&quot;) or a &quot;goto LABEL&quot; where the label does not fall between the &quot;goto&quot; and the capture variable in the scope of the &quot;goto&quot;. A computed &quot;goto&quot; (i.e. something like &quot;goto (qw{foo bar baz})[$i]&quot;) is not accepted by this policy because its target can not be statically determined.</p>
<p>This policy does not check whether that conditional is actually testing a regexp result, nor does it check whether a regexp actually has a capture in it. Those checks are too hard.</p>
<p>This policy also does not check arbitrarily complex conditionals guarding regexp results, for pretty much the same reason. Simple things like</p>

<pre> m/(foo)/ or die &quot;No foo!&quot;;
 die &quot;No foo!&quot; unless m/(foo)/;
</pre>
<p>will be handled, but something like</p>

<pre> m/(foo)/ or do {
   ... lots of complicated calculations here ...
   die &quot;No foo!&quot;;
 };
</pre>
<p>are beyond its scope.</p> <h2>CONFIGURATION</h2>
<p>By default, this policy considers &quot;die&quot;, &quot;croak&quot;, and &quot;confess&quot; to throw exceptions. If you have additional subroutines or methods that may be used in lieu of one of these, you can configure them in your perlcriticrc as follows:</p>

<pre> [RegularExpressions::ProhibitCaptureWithoutTest]
 exception_source = my_exception_generator
</pre> <h2>BUGS</h2>
<p>This policy does not recognize named capture variables. Yet.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2017 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
