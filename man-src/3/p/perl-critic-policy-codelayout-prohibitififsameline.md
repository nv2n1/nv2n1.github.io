---
title: "Perl::Critic::Policy::CodeLayout::ProhibitIfIfSameLine(3)"
name: "perl-critic-policy-codelayout-prohibitififsameline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-prohibitififsameline/"
description: "Perl::Critic::Policy::CodeLayout::ProhibitIfIfSameLine – don't put if after if on same line"
---

<p>Perl::Critic::Policy::CodeLayout::ProhibitIfIfSameLine – don't put if after if on same line</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you to not to write an &quot;if&quot; statement on the same line as a preceding &quot;if&quot;.</p>

<pre>    if ($x) {
      ...
    } if ($y) {       # bad
      ...
    }
    if ($x) {
      ...
    } elsif ($y) {    # was &quot;elsif&quot; intended ?
      ...
    }
</pre>
<p>The idea is that an &quot;if&quot; in the layout of an &quot;elsif&quot; may be either a mistake or will be confusing to a human reader. On that basis this policy is under the &quot;bugs&quot; theme and medium severity (see &quot;POLICY THEMES&quot; in Perl::Critic).</p> <h3>Unless</h3>
<p>An &quot;unless...if&quot; is treated the same. Perl allows &quot;unless ... elsif&quot; and so the same potential confusion with an &quot;elsif&quot; layout arises.</p>

<pre>    unless ($x) {
      ...
    } if ($y) {       # bad
      ...
    }
    unless ($x) {
      ...
    } elsif ($y) {    # maybe meant to be &quot;elsif&quot; like this ?
      ...
    }
</pre>
<p>Whether &quot;unless ... elsif&quot; is a good idea at all is another matter. Sometimes it suits a combination of conditions.</p> <h3>Statement Modifiers</h3>
<p>This policy only applies to a statement followed by a statement. An &quot;if&quot; as a statement modifier is not affected. It's usual to put that on the same line as the statement it modifies.</p>

<pre>    do {
      ...
    } if ($x);        # ok, statement modifier
</pre> <h3>All One Line</h3>
<p>Two &quot;if&quot; statements written on the same line will trigger the policy.</p>

<pre>    if(1){one;}   if(2){two;}      # bad
</pre>
<p>Perhaps there could be an exception or option when both statements are entirely on the one line, or some such, for code which is trying to be compact.</p> <h3>Disabling</h3>
<p>As always if you don't care about this then you can disable &quot;ProhibitIfIfSameLine&quot; from your <i>.perlcriticrc</i> (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-CodeLayout::ProhibitIfIfSameLine]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::ControlStructures::ProhibitCascadingIfElse, Perl::Critic::Policy::ControlStructures::ProhibitUnlessBlocks</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
