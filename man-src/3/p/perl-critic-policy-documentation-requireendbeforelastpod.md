---
title: "Perl::Critic::Policy::Documentation::RequireEndBeforeLastPod(3)"
name: "perl-critic-policy-documentation-requireendbeforelastpod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-requireendbeforelastpod/"
description: "Perl::Critic::Policy::Documentation::RequireEndBeforeLastPod – require __END__ before POD at end of file"
---

<p>Perl::Critic::Policy::Documentation::RequireEndBeforeLastPod – require __END__ before POD at end of file</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It requires that you put an &quot;__END__&quot; before POD which is at the end of a file. For example,</p>

<pre>    program_code();
    1;
    __END__     # good
    =head1 NAME
    ...
</pre>
<p>and not merely</p>

<pre>    program_code();
    1;          # bad
    =head1 NAME
    ...
</pre>
<p>This is primarily a matter of personal preference, so the policy is low severity and only under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic). An &quot;__END__&quot; like this has no effect on execution, but it's a fairly common convention since it's a good human indication you mean the code to end there, and it stops Perl parsing through the POD which may save a few nanoseconds.</p>
<p>This policy is looser than &quot;Documentation::RequirePodAtEnd&quot;. This policy allows POD to be anywhere in among the code, the requirement is only that if the file ends with POD then you should have an &quot;__END__&quot; between the last code and last POD.</p>
<p>A file of all POD, or all code, or which ends with code, is ok. Ending with code is usual if you write your POD at the start of the file or in among the functions etc,</p>

<pre>    =pod
    And that's all.
    =cut
    cleanup ();
    exit 0;     # good
</pre>
<p>A file using &quot;__DATA__&quot; is always ok, since you can't have &quot;__END__&quot; followed by &quot;__DATA__&quot;, wherever you want your POD. If the &quot;__DATA__&quot; is in fact &quot;SelfLoader&quot; code then it can helpfully have an &quot;__END__&quot; within it, but as of &quot;perlcritic&quot; version 1.092 no checks at all are applied to SelfLoader sections.</p> <h3>Disabling</h3>
<p>As always if you don't care about &quot;__END__&quot; you can disable &quot;RequireEndBeforeLastPod&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::RequireEndBeforeLastPod]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Documentation::RequirePodAtEnd</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
