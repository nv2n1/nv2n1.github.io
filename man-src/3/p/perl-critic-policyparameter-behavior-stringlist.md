---
title: "Perl::Critic::PolicyParameter::Behavior::StringList(3)"
name: "perl-critic-policyparameter-behavior-stringlist"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyparameter-behavior-stringlist/"
description: "Perl::Critic::PolicyParameter::Behavior::StringList – Actions appropriate for a parameter that is a list of strings."
---

<p>Perl::Critic::PolicyParameter::Behavior::StringList – Actions appropriate for a parameter that is a list of strings.</p> <h2>DESCRIPTION</h2>
<p>Provides a standard set of functionality for a string list Perl::Critic::PolicyParameter so that the developer of a policy does not have to provide it her/himself.</p>
<p>NOTE: Do not instantiate this class. Use the singleton instance held onto by Perl::Critic::PolicyParameter.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;initialize_parameter( $parameter, $specification )&quot;</dt> 
<dd>Plug in the functionality this behavior provides into the parameter, based upon the configuration provided by the specification. <p>This behavior looks for one configuration item:</p> </dd>
</dl> <dl> 
<dt>always_present_values</dt> 
<dd>Optional. Values that should always be included, regardless of what the configuration of the parameter specifies, as an array reference.</dd>
</dl> 
<dl> 
<dt>generate_parameter_description( $parameter )</dt> 
<dd>Create a description of the parameter, based upon the description on the parameter itself, but enhancing it with information from this behavior. <p>In this specific case, the always present values are added at the end.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2023 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
