---
title: "Perl::Critic::Pulp(3)"
name: "perl-critic-pulp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-pulp/"
description: "Perl::Critic::Pulp – some add-on perlcritic policies"
---

<p>Perl::Critic::Pulp – some add-on perlcritic policies</p> <h2>DESCRIPTION</h2>
<p>This is a collection of add-on policies for &quot;Perl::Critic&quot;. They're under a &quot;pulp&quot; theme plus other themes according to their purpose (see &quot;POLICY THEMES&quot; in Perl::Critic).</p> <h3>Bugs</h3>
<dl> 
<dt>CodeLayout::ProhibitFatCommaNewline</dt> 
<dd>Avoid newline before &quot;=&gt;&quot; not quoting.</dd> 
<dt>CodeLayout::ProhibitIfIfSameLine</dt> 
<dd>Avoid &quot;} if () {&quot; perhaps meant to be &quot;elsif&quot;.</dd> 
<dt>Miscellanea::TextDomainPlaceholders</dt> 
<dd>Check keyword arguments to &quot;__x()&quot;, &quot;__nx()&quot;, etc.</dd> 
<dt>Modules::ProhibitUseQuotedVersion</dt> 
<dd>Don't quote a version requirement like &quot;use Foo '1.5'&quot;</dd> 
<dt>ValuesAndExpressions::RequireNumericVersion</dt> 
<dd>$VERSION plain number for comparisons and checking.</dd> 
<dt>ValuesAndExpressions::ConstantBeforeLt</dt> 
<dd>Avoid problems with &quot;FOO &lt; 123&quot;</dd> 
<dt>ValuesAndExpressions::NotWithCompare</dt> 
<dd>Avoid problems with &quot;! $x == $y&quot;</dd> 
<dt>ValuesAndExpressions::ProhibitArrayAssignAref</dt> 
<dd>Dubious &quot;@array=[1,2,3]&quot; array/arrayref assignments.</dd> 
<dt>ValuesAndExpressions::ProhibitDuplicateHashKeys</dt> 
<dd>Duplicate literal keys &quot;%h = (xyz=&gt;123, xyz=&gt;456)&quot;.</dd> 
<dt>ValuesAndExpressions::ProhibitFiletest_f</dt> 
<dd>Don't use &quot;-f&quot;.</dd> 
<dt>ValuesAndExpressions::UnexpandedSpecialLiteral</dt> 
<dd>&quot;__PACKAGE__&quot; etc special words not expanding.</dd>
</dl> <h3>Compatibility</h3>
<dl> 
<dt>Compatibility::ConstantPragmaHash</dt> 
<dd>Version requirement for hash style multi-constants.</dd> 
<dt>Compatibility::ConstantLeadingUnderscore</dt> 
<dd>Version requirement for constants with leading underscore.</dd> 
<dt>Compatibility::Gtk2Constants</dt> 
<dd>Gtk2 module version requirement for some constants.</dd> 
<dt>Compatibility::PerlMinimumVersionAndWhy</dt> 
<dd>Perl version declared against features used.</dd> 
<dt>Compatibility::PodMinimumVersion</dt> 
<dd>Perl version declared against POD features used.</dd> 
<dt>Compatibility::ProhibitUnixDevNull</dt> 
<dd>Prefer &quot;File::Spec-&gt;devnull&quot; over <i>/dev/null</i>.</dd>
</dl> <h3>Efficiency</h3>
<dl> 
<dt>Documentation::RequireEndBeforeLastPod</dt> 
<dd>Put &quot;__END__&quot; before POD at end of file.</dd> 
<dt>Miscellanea::TextDomainUnused</dt> 
<dd>&quot;Locale::TextDomain&quot; imported but not used.</dd> 
<dt>Modules::ProhibitPOSIXimport</dt> 
<dd>Don't import the whole of &quot;POSIX&quot;.</dd>
</dl> <h3>Cosmetic</h3>
<dl> 
<dt>CodeLayout::RequireTrailingCommaAtNewline</dt> 
<dd>Comma &quot;,&quot; at the end of list, if at a newline.</dd> 
<dt>CodeLayout::RequireFinalSemicolon</dt> 
<dd>Semicolon &quot;;&quot; on the last statement of a subroutine or block.</dd> 
<dt>ValuesAndExpressions::ProhibitEmptyCommas</dt> 
<dd>Stray consecutive commas &quot;,,&quot;</dd> 
<dt>ValuesAndExpressions::ProhibitNullStatements</dt> 
<dd>Stray semicolons &quot;;&quot;</dd> 
<dt>ValuesAndExpressions::ProhibitUnknownBackslash</dt> 
<dd>Unknown &quot;\z&quot; etc escapes in strings.</dd> 
<dt>ValuesAndExpressions::ProhibitBarewordDoubleColon</dt> 
<dd>Double-colon barewords &quot;Foo::Bar::&quot;</dd> 
<dt>Modules::ProhibitModuleShebang</dt> 
<dd>No &quot;#!&quot; interpreter line in <i>.pm</i> files.</dd>
</dl> <h3>Documentation</h3>
<dl> 
<dt>Documentation::ProhibitUnbalancedParens</dt> 
<dd>Unbalanced or mismatched ( ) parens, brackets and braces.</dd> 
<dt>Documentation::ProhibitAdjacentLinks</dt> 
<dd>Put commas or some text between adjacent &quot;L&lt;&gt;&quot; links.</dd> 
<dt>Documentation::ProhibitDuplicateHeadings</dt> 
<dd>Don't duplicate &quot;=head&quot; headings.</dd> 
<dt>Documentation::ProhibitDuplicateSeeAlso</dt> 
<dd>Don't duplicate &quot;L&lt;&gt;&quot; links in SEE ALSO sections.</dd> 
<dt>Documentation::ProhibitBadAproposMarkup</dt> 
<dd>Avoid &quot;C&lt;&gt;&quot; in NAME section, bad for man's &quot;apropos&quot; output.</dd> 
<dt>Documentation::RequireFilenameMarkup</dt> 
<dd>Markup /foo filenames.</dd> 
<dt>Documentation::ProhibitLinkToSelf</dt> 
<dd>Don't &quot;L&lt;&gt;&quot; link to the document itself.</dd> 
<dt>Documentation::ProhibitParagraphEndComma</dt> 
<dd>Don't end paragraph with &quot;,&quot; comma.</dd> 
<dt>Documentation::ProhibitParagraphTwoDots</dt> 
<dd>Don't end paragraph with &quot;..&quot; (stray extra dot).</dd> 
<dt>Documentation::ProhibitVerbatimMarkup</dt> 
<dd>Verbatim paragraphs not expanding &quot;C&lt;&gt;&quot; etc markup.</dd> 
<dt>Documentation::RequireFinalCut</dt> 
<dd>Have a &quot;=cut&quot; at end of file.</dd> 
<dt>Documentation::RequireLinkedURLs</dt> 
<dd>Use &quot;L&lt;&gt;&quot; markup on URLs.</dd>
</dl> <h3>Selecting</h3>
<p>You can always enable or disable the policies you do or don't want (see &quot;CONFIGURATION&quot; in Perl::Critic). You may have already realized that there's a wide range of builtin and add-on perlcritic policies ranging from buggy practice to deliberately restrictive or even quite bizarre. You're not meant to pass everything. Some policies may even be mutually contradictory.</p>
<p>The restrictive policies are meant as building blocks for a house style. For example &quot;ProhibitBarewordDoubleColon&quot; here, or something like &quot;ProhibitUnlessBlocks&quot;. They're usually a matter of personal preference, and &quot;non de gustibus disputandum&quot; as they say in the classics. Trying to follow all such policies would give away big parts of the language and quite likely result in very un-typical code.</p>
<p>Some of the restrictive policies are geared towards beginners. &quot;ProhibitUnknownBackslash&quot; here or &quot;RequireInitializationForLocalVars&quot; are along those lines. There might for instance be good backslashing which the prohibition doesn't recognise, or local variable initializers make no sense for output variables like $!, once you get to the level of knowing to use &quot;local&quot; to preserve such globals.</p>
<p>In general the POD of each policy is supposed to explain the motivation so you can see whether you want it or not. If you're not turning off or drastically customizing at least half of all policies then you're either not trying or you're much too easily lead!</p> <h2>OTHER NOTES</h2>
<p>In most of the perlcritic documentation, including the Pulp add-ons here, policy names appear without the full &quot;Perl::Critic::Policy::...&quot; class part. In Emacs try &quot;man-completion.el&quot; to make &quot;M-x man&quot; automatically expand a suffix part at point, or &quot;ffap-perl-module.el&quot; for the same to go to the source.</p>
<ul> <li>&lt;http://user42.tuxfamily.org/man-completion/index.html&gt;</li> <li>&lt;http://user42.tuxfamily.org/ffap-perl-module/index.html&gt;</li>
</ul>
<p>In perlcritic's output you can ask for %P to see the full policy package name to run &quot;perldoc&quot; or copy or follow etc. Here's a good output format you can put in your <i>.perlcriticrc</i>. The file:line:column: part is a style Emacs will recognise.</p>

<pre>    verbose=%f:%l:%c:\n %P\n %m\n
</pre>
<p>See Perl::Critic::Violation for all available &quot;%&quot; escapes. &quot;perlcritic.el&quot; which comes with perlcritic has regexp patterns for Emacs to recognise the builtin perlcritic formats, but it's easier to output &quot;file:line:column:&quot; in the first place.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
