---
title: "Perl::Critic::Exception::Configuration(3)"
name: "perl-critic-exception-configuration"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception-configuration/"
description: "Perl::Critic::Exception::Configuration – A problem with Perl::Critic configuration."
---

<p>Perl::Critic::Exception::Configuration – A problem with Perl::Critic configuration.</p> <h2>DESCRIPTION</h2>
<p>A representation of a problem found with the configuration of Perl::Critic, whether from a <i>.perlcriticrc</i>, another profile file, or command line.</p>
<p>This is an abstract class. It should never be instantiated.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>source()</dt> 
<dd>Where the configuration information came from, if it could be determined.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Exception::Configuration::Generic, Perl::Critic::Exception::Configuration::Option</p> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
