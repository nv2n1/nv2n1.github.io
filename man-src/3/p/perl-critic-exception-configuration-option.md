---
title: "Perl::Critic::Exception::Configuration::Option(3)"
name: "perl-critic-exception-configuration-option"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception-configuration-option/"
description: "Perl::Critic::Exception::Configuration::Option – A problem with an option in the Perl::Critic configuration."
---

<p>Perl::Critic::Exception::Configuration::Option – A problem with an option in the Perl::Critic configuration.</p> <h2>DESCRIPTION</h2>
<p>A representation of a problem found with an option in the configuration of Perl::Critic, whether from a <i>.perlcriticrc</i>, another profile file, or command line.</p>
<p>This is an abstract class. It should never be instantiated.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>option_name()</dt> 
<dd>The name of the option that was found to be in error.</dd> 
<dt>option_value()</dt> 
<dd>The value of the option that was found to be in error.</dd> 
<dt>message_suffix()</dt> 
<dd>Any text that should be applied to end of the standard message for this kind of exception.</dd> 
<dt>message()</dt> 
 
<dt>error()</dt> 
<dd>Overridden to call full_message(). I.e. any message string in the superclass is ignored.</dd> 
<dt>full_message()</dt> 
<dd>Overridden to turn it into an abstract method to force subclasses to implement it.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Exception::Configuration::Option::Global, Perl::Critic::Exception::Configuration::Option::Policy</p> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
