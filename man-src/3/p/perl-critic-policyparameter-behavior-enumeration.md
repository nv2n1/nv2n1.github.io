---
title: "Perl::Critic::PolicyParameter::Behavior::Enumeration(3)"
name: "perl-critic-policyparameter-behavior-enumeration"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyparameter-behavior-enumeration/"
description: "Perl::Critic::PolicyParameter::Behavior::Enumeration – Actions appropriate for an enumerated value."
---

<p>Perl::Critic::PolicyParameter::Behavior::Enumeration – Actions appropriate for an enumerated value.</p> <h2>DESCRIPTION</h2>
<p>Provides a standard set of functionality for an enumerated Perl::Critic::PolicyParameter so that the developer of a policy does not have to provide it her/himself.</p>
<p>NOTE: Do not instantiate this class. Use the singleton instance held onto by Perl::Critic::PolicyParameter.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;initialize_parameter( $parameter, $specification )&quot;</dt> 
<dd>Plug in the functionality this behavior provides into the parameter, based upon the configuration provided by the specification. <p>This behavior looks for two configuration items:</p> </dd>
</dl> <dl> 
<dt>enumeration_values</dt> 
<dd>Mandatory. The set of valid values for the parameter, as an array reference.</dd> 
<dt>enumeration_allow_multiple_values</dt> 
<dd>Optional, defaults to false. Should the parameter support a single value or accept multiple?</dd>
</dl> 
<dl> 
<dt>generate_parameter_description( $parameter )</dt> 
<dd>Create a description of the parameter, based upon the description on the parameter itself, but enhancing it with information from this behavior. <p>In this specific case, the universe of values is added at the end.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2023 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
