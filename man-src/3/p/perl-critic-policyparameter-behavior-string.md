---
title: "Perl::Critic::PolicyParameter::Behavior::String(3)"
name: "perl-critic-policyparameter-behavior-string"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyparameter-behavior-string/"
description: "Perl::Critic::PolicyParameter::Behavior::String – Actions appropriate for a simple string parameter."
---

<p>Perl::Critic::PolicyParameter::Behavior::String – Actions appropriate for a simple string parameter.</p> <h2>DESCRIPTION</h2>
<p>Provides a standard set of functionality for a string Perl::Critic::PolicyParameter so that the developer of a policy does not have to provide it her/himself.</p>
<p>NOTE: Do not instantiate this class. Use the singleton instance held onto by Perl::Critic::PolicyParameter.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;initialize_parameter( $parameter, $specification )&quot;</dt> 
<dd>Plug in the functionality this behavior provides into the parameter. At present, this behavior isn't customizable by the specification.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
