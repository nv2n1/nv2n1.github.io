---
title: "Perl::Critic::Policy::Variables::ProhibitPackageVars(3)"
name: "perl-critic-policy-variables-prohibitpackagevars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitpackagevars/"
description: "Perl::Critic::Policy::Variables::ProhibitPackageVars – Eliminate globals declared with \"our\" or \"use vars\"."
---

<p>Perl::Critic::Policy::Variables::ProhibitPackageVars – Eliminate globals declared with &quot;our&quot; or &quot;use vars&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway suggests avoiding package variables completely, because they expose your internals to other packages. Never use a package variable when a lexical variable will suffice. If your package needs to keep some dynamic state, consider using an object or closures to keep the state private.</p>
<p>This policy assumes that you're using &quot;strict vars&quot; so that naked variable declarations are not package variables by default. Thus, it complains you declare a variable with &quot;our&quot; or &quot;use vars&quot;, or if you make reference to variable with a fully-qualified package name.</p>

<pre>    $Some::Package::foo = 1;    # not ok
    our $foo            = 1;    # not ok
    use vars '$foo';            # not ok
    $foo = 1;                   # not allowed by 'strict'
    local $foo = 1;             # bad taste, but technically ok.
    use vars '$FOO';            # ok, because it's ALL CAPS
    my $foo = 1;                # ok
</pre>
<p>In practice though, its not really practical to prohibit all package variables. Common variables like $VERSION and @EXPORT need to be global, as do any variables that you want to Export. To work around this, the Policy overlooks any variables that are in ALL_CAPS. This forces you to put all your exported variables in ALL_CAPS too, which seems to be the usual practice anyway.</p> <h2>CONFIGURATION</h2>
<p>There is room for exceptions. Some modules, like the core File::Find module, use package variables as their only interface, and others like Data::Dumper use package variables as their most common interface. These module can be specified from your <i>.perlcriticrc</i> file, and the policy will ignore them.</p>

<pre>    [Variables::ProhibitPackageVars]
    packages = Data::Dumper File::Find FindBin Log::Log4perl
</pre>
<p>This is the default setting. Using &quot;packages =&quot; will override these defaults.</p>
<p>You can also add packages to the defaults like so:</p>

<pre>    [Variables::ProhibitPackageVars]
    add_packages = My::Package
</pre>
<p>You can add package &quot;main&quot; to the list of packages, but that will only OK variables explicitly in the &quot;main&quot; package.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::Variables::ProhibitPunctuationVars</p>
<p>Perl::Critic::Policy::Variables::ProhibitLocalVars</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
