---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitLongChainsOfMethodCalls(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitlongchainsofmethodcalls"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitlongchainsofmethodcalls/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitLongChainsOfMethodCalls – Long chains of method calls indicate tightly coupled code."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitLongChainsOfMethodCalls – Long chains of method calls indicate tightly coupled code.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>A long chain of method calls usually indicates that the code knows too much about the interrelationships between objects. If the code is able to directly navigate far down a network of objects, then when the network changes structure in the future, the code will need to be modified to deal with the change. The code is too tightly coupled and is brittle.</p>

<pre>    $x = $y-&gt;a;           #ok
    $x = $y-&gt;a-&gt;b;        #ok
    $x = $y-&gt;a-&gt;b-&gt;c;     #questionable, but allowed by default
    $x = $y-&gt;a-&gt;b-&gt;c-&gt;d;  #not ok
</pre> <h2>CONFIGURATION</h2>
<p>This policy has one option: &quot;max_chain_length&quot; which controls how far the code is allowed to navigate. The default value is 3.</p> <h2>TO DO</h2>
<p>Add a &quot;class_method_exemptions&quot; option to allow for things like</p>

<pre>    File::Find::Rule
        -&gt;name('*.blah')
        -&gt;not_name('thingy')
        -&gt;readable()
        -&gt;directory()
        -&gt;in(@roots);
</pre> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
