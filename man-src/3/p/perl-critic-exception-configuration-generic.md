---
title: "Perl::Critic::Exception::Configuration::Generic(3)"
name: "perl-critic-exception-configuration-generic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception-configuration-generic/"
description: "Perl::Critic::Exception::Configuration::Generic – A problem with Perl::Critic configuration that doesn't involve an option."
---

<p>Perl::Critic::Exception::Configuration::Generic – A problem with Perl::Critic configuration that doesn't involve an option.</p> <h2>DESCRIPTION</h2>
<p>A representation of a problem found with the configuration of Perl::Critic, whether from a <i>.perlcriticrc</i>, another profile file, or command line.</p>
<p>This covers things like file reading and parsing errors.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>&quot;throw( message =&gt; $message, source =&gt; $source )&quot;</dt> 
<dd>See &quot;throw&quot; in Exception::Class.</dd> 
<dt>&quot;new( message =&gt; $message, source =&gt; $source )&quot;</dt> 
<dd>See &quot;new&quot; in Exception::Class.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
