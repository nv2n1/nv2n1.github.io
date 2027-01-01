---
title: "Perl::Critic::PolicyConfig(3)"
name: "perl-critic-policyconfig"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyconfig/"
description: "Perl::Critic::PolicyConfig – Configuration data for a Policy."
---

<p>Perl::Critic::PolicyConfig – Configuration data for a Policy.</p> <h2>DESCRIPTION</h2>
<p>A container for the configuration of a Policy.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>get_policy_short_name()</dt> 
<dd>The name of the policy this configuration is for. Primarily here for the sake of debugging.</dd> 
<dt> get_set_themes() </dt> 
<dd>The value of &quot;set_themes&quot; in the user's <i>.perlcriticrc</i>.</dd> 
<dt> get_add_themes() </dt> 
<dd>The value of &quot;add_themes&quot; in the user's <i>.perlcriticrc</i>.</dd> 
<dt> get_severity() </dt> 
<dd>The value of &quot;severity&quot; in the user's <i>.perlcriticrc</i>.</dd> 
<dt> is_maximum_violations_per_document_unlimited() </dt> 
<dd>Answer whether the value of &quot;maximum_violations_per_document&quot; should be considered to be unlimited.</dd> 
<dt> get_maximum_violations_per_document() </dt> 
<dd>The value of &quot;maximum_violations_per_document&quot; in the user's <i>.perlcriticrc</i>.</dd> 
<dt> get($parameter) </dt> 
<dd>Retrieve the value of the specified parameter in the user's <i>.perlcriticrc</i>.</dd> 
<dt> remove($parameter) </dt> 
<dd>Delete the value of the specified parameter.</dd> 
<dt> is_empty() </dt> 
<dd>Answer whether there is any non-standard configuration information left.</dd> 
<dt> get_parameter_names() </dt> 
<dd>Retrieve the names of the parameters in this object.</dd> 
<dt> set_profile_strictness($profile_strictness) </dt> 
<dd>Sets the profile strictness associated with the configuration.</dd> 
<dt>&quot; handle_extra_parameters($policy,$errors) &quot;</dt> 
<dd>Deals with any extra parameters according to the profile_strictness setting. To be called by Perl::Critic::Policy-&gt;<b>new()</b> once all valid policies have been processed and removed from the configuration. <p>If profile_strictness is $PROFILE_STRICTNESS_QUIET, extra policy parameters are ignored.</p> <p>If profile_strictness is $PROFILE_STRICTNESS_WARN, extra policy parameters generate a warning.</p> <p>If profile_strictness is $PROFILE_STRICTNESS_FATAL, extra policy parameters generate a fatal error.</p> <p>If no profile_strictness was set, the behavior is that specified by $PROFILE_STRICTNESS_DEFAULT.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;MAKING YOUR POLICY CONFIGURABLE&quot; in Perl::Critic::DEVELOPER</p> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2023 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
