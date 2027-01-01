---
title: "Perl::Critic::Policy::Modules::ProhibitAutomaticExportation(3)"
name: "perl-critic-policy-modules-prohibitautomaticexportation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-prohibitautomaticexportation/"
description: "Perl::Critic::Policy::Modules::ProhibitAutomaticExportation – Export symbols via \"@EXPORT_OK\" or \"%EXPORT_TAGS\" instead of \"@EXPORT\"."
---

<p>Perl::Critic::Policy::Modules::ProhibitAutomaticExportation – Export symbols via &quot;@EXPORT_OK&quot; or &quot;%EXPORT_TAGS&quot; instead of &quot;@EXPORT&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>When using Exporter, symbols placed in the @EXPORT variable are automatically exported into the caller's namespace. Although convenient, this practice is not polite, and may cause serious problems if the caller declares the same symbols. The best practice is to place your symbols in @EXPORT_OK or %EXPORT_TAGS and let the caller choose exactly which symbols to export.</p>

<pre>    package Foo;
    use Exporter 'import';
    our @EXPORT      = qw(foo $bar @baz);                  # not ok
    our @EXPORT_OK   = qw(foo $bar @baz);                  # ok
    our %EXPORT_TAGS = ( all =&gt; [ qw(foo $bar @baz) ] );   # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
