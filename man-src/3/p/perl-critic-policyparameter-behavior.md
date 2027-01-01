---
title: "Perl::Critic::PolicyParameter::Behavior(3)"
name: "perl-critic-policyparameter-behavior"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyparameter-behavior/"
description: "Perl::Critic::PolicyParameter::Behavior – Default type-specific actions for a parameter."
---

<p>Perl::Critic::PolicyParameter::Behavior – Default type-specific actions for a parameter.</p> <h2>DESCRIPTION</h2>
<p>Provides a standard set of functionality for a Perl::Critic::PolicyParameter so that the developer of a policy does not have to provide it her/himself. The developer can override most of the functionality in the subclasses; these are just defaults.</p>
<p>All subclasses have singleton instances held onto by Perl::Critic::PolicyParameter.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;initialize_parameter( $parameter, $specification )&quot;</dt> 
<dd>Plug in the functionality this behavior provides into the parameter, based upon the configuration provided by the specification. The configuration items looked for depends upon the specific behavior subclass.</dd> 
<dt>generate_parameter_description( $parameter )</dt> 
<dd>Create a description of the parameter, based upon the description on the parameter itself, but enhancing it with information from this behavior. <p>Note that this may return &quot;undef&quot; if the parameter itself doesn't have a description. Also, the returned value may include multiple lines.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
