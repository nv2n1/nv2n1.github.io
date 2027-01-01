---
title: "Perl::Critic::Policy::InputOutput::RequireCheckedOpen(3)"
name: "perl-critic-policy-inputoutput-requirecheckedopen"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-requirecheckedopen/"
description: "Perl::Critic::Policy::InputOutput::RequireCheckedOpen – Write \"my $error = open $fh, $mode, $filename;\" instead of \"open $fh, $mode, $filename;\"."
---

<p>Perl::Critic::Policy::InputOutput::RequireCheckedOpen – Write &quot;my $error = open $fh, $mode, $filename;&quot; instead of &quot;open $fh, $mode, $filename;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The perl builtin I/O function &quot;open&quot; returns a false value on failure. That value should always be checked to ensure that the open was successful.</p>

<pre>    my $error = open( $filehandle, $mode, $filename );                  # ok
    open( $filehandle, $mode, $filename ) or die &quot;unable to open: $!&quot;;  # ok
    open( $filehandle, $mode, $filename );                              # not ok
    use autodie;
    open $filehandle, $mode, $filename;                                 # ok
</pre>
<p>You can use autodie, Fatal, or Fatal::Exception to get around this. Currently, autodie is not properly treated as a pragma; its lexical effects aren't taken into account.</p> <h2>CONFIGURATION</h2>
<p>If you create a module that exports &quot;autodie&quot; you can tell this policy about it with the &quot;autodie_modules&quot; setting:</p>

<pre>    [InputOutput::RequireCheckedSyscalls]
    autodie_modules = My::Thing
</pre> <h2>AUTHOR</h2>
<p>Andrew Moore &lt;amoore@mooresystems.com&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<p>This policy module is based heavily on policies written by Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Andrew Moore. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
