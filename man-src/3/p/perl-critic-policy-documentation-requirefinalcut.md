---
title: "Perl::Critic::Policy::Documentation::RequireFinalCut(3)"
name: "perl-critic-policy-documentation-requirefinalcut"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-requirefinalcut/"
description: "Perl::Critic::Policy::Documentation::RequireFinalCut – end POD with =cut directive"
---

<p>Perl::Critic::Policy::Documentation::RequireFinalCut – end POD with =cut directive</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you to end POD with a &quot;=cut&quot; directive at the end of a file.</p>

<pre>    =head1 DOCO
    Some text.
    =cut             # ok
</pre>
<p>The idea is to have a definite end indication for human readers. Perl and the POD processors don't require a final &quot;=cut&quot;. On that basis this policy is lowest severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>If there's no POD in the file then a &quot;=cut&quot; is not required. Or if the file ends with code rather than POD then a &quot;=cut&quot; after that code is not required.</p>

<pre>    =head2 About foo
    =cut
    sub foo {
    }              # ok, file ends with code not POD
</pre>
<p>If there's POD at end of file but consists only of &quot;=begin/=end&quot; blocks then a &quot;=cut&quot; is not required. It's reckoned the &quot;=end&quot; is enough in this case.</p>

<pre>    =begin wikidoc
    Entire document in wiki style.
    =end wikidoc          # ok, =cut not required
</pre>
<p>If the file ends with a mixture of ordinary POD and &quot;=begin&quot; blocks then a is still required. The special allowance is when only &quot;=begin&quot; blocks, presumably destined for some other markup system.</p> <h3>Blank Line</h3>
<p>Generally a &quot;=cut&quot; should have a blank line before it, the same as other POD commands. But Perl execution doesn't enforce that and the same looseness is permitted here,</p>

<pre>    =pod
    Blah blah blah
    =cut                  # ok without preceding newline
</pre>
<p>A check for blanks around POD commands is left to other policies. The &quot;podchecker&quot; program reports this (Pod::Checker).</p> <h3>Disabling</h3>
<p>If you don't care about a final &quot;=cut&quot; you can disable &quot;RequireFinalCut&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::RequireFinalCut]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Documentation::RequireEndBeforeLastPod, Perl::Critic::Policy::Documentation::RequirePodAtEnd</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
