---
title: "Perl::Critic::Policy::Documentation::ProhibitDuplicateHeadings(3)"
name: "perl-critic-policy-documentation-prohibitduplicateheadings"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitduplicateheadings/"
description: "Perl::Critic::Policy::Documentation::ProhibitDuplicateHeadings – don't duplicate =head names"
---

<p>Perl::Critic::Policy::Documentation::ProhibitDuplicateHeadings – don't duplicate =head names</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to duplicate heading names in &quot;=head&quot; POD commands.</p>

<pre>    =head1 SOMETHING
    =head1 SOMETHING      # bad, duplicate
</pre>
<p>Duplication is usually a mistake, perhaps too much cut-and-paste, or a leftover from a template, or perhaps text in two places which ought to be together. On that basis this policy is medium severity and under the &quot;bugs&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p> <h3>Default Uniqueness</h3>
<p>The policy default is to demand that a given heading is unique to its ancestors, siblings, and to the immediately adjacent heading irrespective of level. This is designed to be how human readers perceive the scope of headings and subheadings, plus adjacency in case a mixture of heading levels would let a duplicate otherwise go undetected. For example</p>

<pre>    =head1 Top
    =head2 Subhead
    =head3 Top              # bad, duplicates its ancestor head1
</pre>
<p>Or siblings</p>

<pre>    =head1 Top
    =head2 Down
    =head2 Another
    =head2 Down             # bad, duplicates sibling head2
</pre>
<p>Or adjacent</p>

<pre>    =head2 Blah
    =head1 Blah             # bad, duplicates adjacent
</pre>
<p>A subheading can be repeated if it's under a different higher heading. For example the following two &quot;Details&quot; are cousins, so allowed.</p>

<pre>    =head1 One
    =head2 Details
    =head1 Two
    =head2 Details          # ok
</pre> <h3>All Unique</h3>
<p>Option &quot;uniqueness=all&quot; (see &quot;CONFIGURATION&quot; below) applies a stricter rule so that all &quot;=head&quot; names must be unique throughout the document, irrespective of levels and structure.</p>

<pre>    =head3 Foo
    =head1 Bar
    =head3 Foo             # bad
</pre>
<p>One use for this is to ensure all headings can be reached by an &quot;L&lt;&gt;&quot; link. An &quot;L&lt;&gt;&quot; only has the heading name, no level or path, so if there's any duplication among the names then only the first of each duplicate will be reachable. (The POD browsers usually go to the first among duplicates.)</p>
<p>This rule is often too strict. It can be good to have similar subheadings like &quot;Details&quot; as shown above, with no need to make such sub-parts reachable by a link.</p> <h3>Disabling</h3>
<p>If you don't care at all about this you can disable &quot;ProhibitDuplicateHeadings&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitDuplicateHeadings]
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;uniqueness&quot; (string, default &quot;default&quot;)</dt> 
<dd>The uniqueness to be enforced on each heading. The value is a comma-separated list of  <pre>    default     currently &quot;ancestor,sibling,adjacent&quot;
    ancestor    don't duplicate parent, grandparent, etc
    sibling     same level and parent
    adjacent    immediately preceding, irrespective of level
    all         all headings
    </pre> <p>The default is &quot;default&quot; and the intention is to have default mean a sensible set of restrictions, though precisely what it might be could change.</p> <p>For example in your <i>.perlcriticrc</i> file</p>  <pre>    [Documentation::ProhibitDuplicateHeadings]
    uniqueness=ancestor,adjacent
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Documentation::ProhibitDuplicateSeeAlso, Perl::Critic::Policy::Documentation::RequirePodSections</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
