---
title: "Perl::Critic::Exception::Configuration::Option::Policy::ExtraParameter(3)"
name: "perl-critic-exception-configuration-option-policy-extraparameter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception-configuration-option-policy-extraparameter/"
description: "Perl::Critic::Exception::Configuration::Option::Policy::ExtraParameter – The configuration referred to a non-existent parameter for a policy."
---

<p>Perl::Critic::Exception::Configuration::Option::Policy::ExtraParameter – The configuration referred to a non-existent parameter for a policy.</p> <h2>DESCRIPTION</h2>
<p>A representation of the configuration attempting to specify a value for a parameter that a Perl::Critic::Policy doesn't have, whether from a <i>.perlcriticrc</i>, another profile file, or command line.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>&quot;throw( policy =&gt; $policy, option_name =&gt; $option_name, source =&gt; $source )&quot;</dt> 
<dd>See &quot;throw&quot; in Exception::Class.</dd> 
<dt>&quot;new( policy =&gt; $policy, option_name =&gt; $option_name, source =&gt; $source )&quot;</dt> 
<dd>See &quot;new&quot; in Exception::Class.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>full_message()</dt> 
<dd>Provide a standard message for values for non-existent parameters for policies. See &quot;full_message&quot; in Exception::Class.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
