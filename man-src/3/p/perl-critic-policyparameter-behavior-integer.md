---
title: "Perl::Critic::PolicyParameter::Behavior::Integer(3)"
name: "perl-critic-policyparameter-behavior-integer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyparameter-behavior-integer/"
description: "Perl::Critic::PolicyParameter::Behavior::Integer – Actions appropriate for an integer parameter."
---

<p>Perl::Critic::PolicyParameter::Behavior::Integer – Actions appropriate for an integer parameter.</p> <h2>DESCRIPTION</h2>
<p>Provides a standard set of functionality for an integer Perl::Critic::PolicyParameter so that the developer of a policy does not have to provide it her/himself.</p>
<p>The parser provided by this behavior allows underscores (&quot;_&quot;) in input values as in a Perl numeric literal.</p>
<p>NOTE: Do not instantiate this class. Use the singleton instance held onto by Perl::Critic::PolicyParameter.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;initialize_parameter( $parameter, $specification )&quot;</dt> 
<dd>Plug in the functionality this behavior provides into the parameter, based upon the configuration provided by the specification. <p>This behavior looks for two configuration items:</p> </dd>
</dl> <dl> 
<dt>integer_minimum</dt> 
<dd>Optional. The minimum acceptable value. Inclusive.</dd> 
<dt>integer_maximum</dt> 
<dd>Optional. The maximum acceptable value. Inclusive.</dd>
</dl> 
<dl> 
<dt>generate_parameter_description( $parameter )</dt> 
<dd>Create a description of the parameter, based upon the description on the parameter itself, but enhancing it with information from this behavior. <p>In this case, this means including the minimum and maximum values.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
