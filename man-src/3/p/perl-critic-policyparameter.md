---
title: "Perl::Critic::PolicyParameter(3)"
name: "perl-critic-policyparameter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyparameter/"
description: "Perl::Critic::PolicyParameter – Metadata about a parameter for a Policy."
---

<p>Perl::Critic::PolicyParameter – Metadata about a parameter for a Policy.</p> <h2>DESCRIPTION</h2>
<p>A provider of validation and parsing of parameter values and metadata about the parameter.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>get_name()</dt> 
<dd>Return the name of the parameter. This is the key that will be looked for in the <i>.perlcriticrc</i>.</dd> 
<dt>get_description()</dt> 
<dd>Return an explanation of the significance of the parameter, as provided by the developer of the policy.</dd> 
<dt>get_default_string()</dt> 
<dd>Return a representation of the default value of this parameter as it would appear if it was specified in a <i>.perlcriticrc</i> file.</dd> 
<dt>&quot;parse_and_validate_config_value( $parser, $config )&quot;</dt> 
<dd>Extract the configuration value for this parameter from the overall configuration and initialize the policy based upon it.</dd> 
<dt>generate_full_description()</dt> 
<dd>Produce a more complete explanation of the significance of this parameter than the value returned by get_description(). <p>If no description can be derived, returns the empty string.</p> <p>Note that the result may contain multiple lines.</p> </dd> 
<dt>to_formatted_string( $format )</dt> 
<dd>Generate a string representation of this parameter, based upon the format. <p>The format is a combination of literal and escape characters similar to the way &quot;sprintf&quot; works. If you want to know the specific formatting capabilities, look at String::Format. Valid escape characters are:</p> </dd>
</dl> <dl> 
<dt>%n</dt> 
<dd>The name of the parameter.</dd> 
<dt>%d</dt> 
<dd>The description, as supplied by the programmer.</dd> 
<dt>%D</dt> 
<dd>The default value, in a parsable form.</dd> 
<dt>%f</dt> 
<dd>The full description, which is an extension of the value returned by %d. Takes a parameter of a prefix for the beginning of each line.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>&quot;MAKING YOUR POLICY CONFIGURABLE&quot; in Perl::Critic::DEVELOPER</p> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2023 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
