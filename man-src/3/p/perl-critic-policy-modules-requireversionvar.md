---
title: "Perl::Critic::Policy::Modules::RequireVersionVar(3)"
name: "perl-critic-policy-modules-requireversionvar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-requireversionvar/"
description: "Perl::Critic::Policy::Modules::RequireVersionVar – Give every module a \"$VERSION\" number."
---

<p>Perl::Critic::Policy::Modules::RequireVersionVar – Give every module a &quot;$VERSION&quot; number.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Every Perl file (modules, libraries, and programs) should have a package-scoped $VERSION variable. The $VERSION allows clients to insist on a particular revision of your file like this:</p>

<pre>    use SomeModule 2.4;  #Only loads version 2.4
</pre>
<p>This Policy scans your file for any package variable named $VERSION. I'm assuming that you are using &quot;strict&quot;, so you'll have to declare it like one of these:</p>

<pre>    our $VERSION = 1.0611;
    $MyPackage::VERSION = 1.061;
    use vars qw($VERSION);
    use version; our $VERSION = qv(1.0611);
</pre>
<p>Perl's version system does not recognize lexical variables such as</p>

<pre>    my $VERSION = 1.0611;
</pre>
<p>so they are not accepted by this policy.</p>
<p>A common practice is to use the &quot;$Revision$&quot; keyword to automatically define the $VERSION variable like this:</p>

<pre>    our ($VERSION) = '$Revision$' =~ m{ \$Revision: \s+ (\S+) }x;
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>Conway recommends using the &quot;version&quot; pragma instead of raw numbers or 'v-strings.' However, this Policy only insists that the $VERSION be defined somehow. I may try to extend this in the future.</p> <h2>TO DO</h2>
<p>Add check that $VERSION is independently evaluatable. In particular, prohibit this:</p>

<pre>    our $VERSION = $Other::Module::VERSION;
</pre>
<p>This doesn't work because PAUSE and other tools literally copy your version declaration out of your module and evaluates it in isolation, at which point there's nothing in &quot;Other::Module&quot;, and so the $VERSION is undefined.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
