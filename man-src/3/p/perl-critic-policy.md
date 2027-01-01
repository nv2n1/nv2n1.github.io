---
title: "Perl::Critic::Policy(3)"
name: "perl-critic-policy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy/"
description: "Perl::Critic::Policy – Base class for all Policy modules."
---

<p>Perl::Critic::Policy – Base class for all Policy modules.</p> <h2>DESCRIPTION</h2>
<p>Perl::Critic::Policy is the abstract base class for all Policy objects. If you're developing your own Policies, your job is to implement and override its methods in a subclass. To work with the Perl::Critic engine, your implementation must behave as described below. For a detailed explanation on how to make new Policy modules, please see the Perl::Critic::DEVELOPER document included in this distribution.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>new( ... )</dt> 
<dd>Don't call this. As a Policy author, do not implement this. Use the initialize_if_enabled() method for your Policy setup. See the developer documentation for more.</dd> 
<dt>initialize_if_enabled( $config )</dt> 
<dd>This receives an instance of Perl::Critic::PolicyConfig as a parameter, and is only invoked if this Policy is enabled by the user. Thus, this is the preferred place for subclasses to do any initialization. <p>Implementations of this method should return a boolean value indicating whether the Policy should continue to be enabled. For most subclasses, this will always be $TRUE. Policies that depend upon external modules or other system facilities that may or may not be available should test for the availability of these dependencies and return $FALSE if they are not.</p> </dd> 
<dt>prepare_to_scan_document( $document )</dt> 
<dd>The parameter is about to be scanned by this Policy. Whatever this Policy wants to do in terms of preparation should happen here. Returns a boolean value indicating whether the document should be scanned at all; if this is a false value, this Policy won't be applied to the document. By default, does nothing but return $TRUE.</dd> 
<dt>&quot; violates( $element, $document ) &quot;</dt> 
<dd>Given a PPI::Element and a PPI::Document, returns one or more Perl::Critic::Violation objects if the $element violates this Policy. If there are no violations, then it returns an empty list. If the Policy encounters an exception, then it should &quot;croak&quot; with an error message and let the caller decide how to handle it. <p>violates() is an abstract method and it will abort if you attempt to invoke it directly. It is the heart of all Policy modules, and your subclass <b>must</b> override this method.</p> </dd> 
<dt>&quot; violation( $description, $explanation, $element ) &quot;</dt> 
<dd>Returns a reference to a new &quot;Perl::Critic::Violation&quot; object. The arguments are a description of the violation (as string), an explanation for the policy (as string) or a series of page numbers in PBP (as an ARRAY ref), a reference to the PPI element that caused the violation. <p>These are the same as the constructor to Perl::Critic::Violation, but without the severity. The Policy itself knows the severity.</p> </dd> 
<dt>&quot; new_parameter_value_exception( $option_name, $option_value, $source, $message_suffix ) &quot;</dt> 
<dd>Create a Perl::Critic::Exception::Configuration::Option::Policy::ParameterValue for this Policy.</dd> 
<dt>&quot; throw_parameter_value_exception( $option_name, $option_value, $source, $message_suffix ) &quot;</dt> 
<dd>Create and throw a Perl::Critic::Exception::Configuration::Option::Policy::ParameterValue. Useful in parameter parser implementations.</dd> 
<dt> get_long_name() </dt> 
<dd>Return the full package name of this policy.</dd> 
<dt> get_short_name() </dt> 
<dd>Return the name of this policy without the &quot;Perl::Critic::Policy::&quot; prefix.</dd> 
<dt> is_enabled() </dt> 
<dd>Answer whether this policy is really active or not. Returns a true value if it is, a false, yet defined, value if it isn't, and an undefined value if it hasn't yet been decided whether it will be.</dd> 
<dt> applies_to() </dt> 
<dd>Returns a list of the names of PPI classes that this Policy cares about. By default, the result is &quot;PPI::Element&quot;. Overriding this method in Policy subclasses should lead to significant performance increases.</dd> 
<dt> default_maximum_violations_per_document() </dt> 
<dd>Returns the default maximum number of violations for this policy to report per document. By default, this not defined, but subclasses may override this.</dd> 
<dt> get_maximum_violations_per_document() </dt> 
<dd>Returns the maximum number of violations this policy will report for a single document. If this is not defined, then there is no limit. If &quot;<b>set_maximum_violations_per_document()</b>&quot; has not been invoked, then &quot;<b>default_maximum_violations_per_document()</b>&quot; is returned.</dd> 
<dt> set_maximum_violations_per_document() </dt> 
<dd>Specify the maximum violations that this policy should report for a document.</dd> 
<dt> default_severity() </dt> 
<dd>Returns the default severity for violating this Policy. See the $SEVERITY constants in Perl::Critic::Utils for an enumeration of possible severity values. By default, this method returns $SEVERITY_LOWEST. Authors of Perl::Critic::Policy subclasses should override this method to return a value that they feel is appropriate for their Policy. In general, Polices that are widely accepted or tend to prevent bugs should have a higher severity than those that are more subjective or cosmetic in nature.</dd> 
<dt> get_severity() </dt> 
<dd>Returns the severity of violating this Policy. If the severity has not been explicitly defined by calling &quot;set_severity&quot;, then the &quot;default_severity&quot; is returned. See the $SEVERITY constants in Perl::Critic::Utils for an enumeration of possible severity values.</dd> 
<dt> set_severity( $N ) </dt> 
<dd>Sets the severity for violating this Policy. Clients of Perl::Critic::Policy objects can call this method to assign a different severity to the Policy if they don't agree with the &quot;default_severity&quot;. See the $SEVERITY constants in Perl::Critic::Utils for an enumeration of possible values.</dd> 
<dt> default_themes() </dt> 
<dd>Returns a sorted list of the default themes associated with this Policy. The default method returns an empty list. Policy authors should override this method to return a list of themes that are appropriate for their policy.</dd> 
<dt> get_themes() </dt> 
<dd>Returns a sorted list of the themes associated with this Policy. If you haven't added themes or set the themes explicitly, this method just returns the default themes.</dd> 
<dt> set_themes( @THEME_LIST ) </dt> 
<dd>Sets the themes associated with this Policy. Any existing themes are overwritten. Duplicate themes will be removed.</dd> 
<dt> add_themes( @THEME_LIST ) </dt> 
<dd>Appends additional themes to this Policy. Any existing themes are preserved. Duplicate themes will be removed.</dd> 
<dt> get_abstract() </dt> 
<dd>Retrieve the abstract for this policy (the part of the NAME section of the POD after the module name), if it is available.</dd> 
<dt> get_raw_abstract() </dt> 
<dd>Retrieve the abstract for this policy (the part of the NAME section of the POD after the module name), if it is available, in the unparsed form.</dd> 
<dt> parameter_metadata_available() </dt> 
<dd>Returns whether information about the parameters is available.</dd> 
<dt> get_parameters() </dt> 
<dd>Returns a reference to an array containing instances of Perl::Critic::PolicyParameter. <p>Note that this will return an empty list if the parameters for this policy are unknown. In order to differentiate between this circumstance and the one where this policy does not take any parameters, it is necessary to call parameter_metadata_available().</p> </dd> 
<dt>set_format( $format )</dt> 
<dd>Class method. Sets the format for all Policy objects when they are evaluated in string context. The default is &quot;%p\n&quot;. See &quot;OVERLOADS&quot; for formatting options.</dd> 
<dt>get_format()</dt> 
<dd>Class method. Returns the current format for all Policy objects when they are evaluated in string context.</dd> 
<dt>to_string()</dt> 
<dd>Returns a string representation of the policy. The content of the string depends on the current value returned by get_format(). See &quot;OVERLOADS&quot; for the details.</dd> 
<dt>is_safe()</dt> 
<dd>Answer whether this Policy can be used to analyze untrusted code, i.e. the Policy doesn't have any potential side effects. <p>This method returns a true value by default.</p> <p>An &quot;unsafe&quot; policy might attempt to compile the code, which, if you have &quot;BEGIN&quot; or &quot;CHECK&quot; blocks that affect files or connect to databases, is not a safe thing to do. If you are writing a such a Policy, then you should override this method to return false.</p> <p>By default Perl::Critic will not run unsafe policies.</p> </dd>
</dl> <h2>DOCUMENTATION</h2>
<p>When your Policy module first &quot;use&quot;s Perl::Critic::Violation, it will try and extract the DESCRIPTION section of your Policy module's POD. This information is displayed by Perl::Critic if the verbosity level is set accordingly. Therefore, please include a DESCRIPTION section in the POD for any Policy modules that you author. Thanks.</p> <h2>OVERLOADS</h2>
<p>Perl::Critic::Violation overloads the &quot;&quot; operator to produce neat little messages when evaluated in string context.</p>
<p>Formats are a combination of literal and escape characters similar to the way &quot;sprintf&quot; works. If you want to know the specific formatting capabilities, look at String::Format. Valid escape characters are:</p>
<dl> 
<dt>%P</dt> 
<dd>Name of the Policy module.</dd> 
<dt>%p</dt> 
<dd>Name of the Policy without the &quot;Perl::Critic::Policy::&quot; prefix.</dd> 
<dt>%a</dt> 
<dd>The policy abstract.</dd> 
<dt>%O</dt> 
<dd>List of supported policy parameters. Takes an option of a format string for &quot;to_formatted_string&quot; in Perl::Critic::PolicyParameter. For example, this can be used like &quot;%{%n - %d\n}O&quot; to get a list of parameter names followed by their descriptions.</dd> 
<dt>%U</dt> 
<dd>A message stating that the parameters for the policy are unknown if parameter_metadata_available() returns false. Takes an option of what the message should be, which defaults to &quot;Cannot programmatically discover what parameters this policy takes.&quot;. The value of this option is interpolated in order to expand the standard escape sequences (&quot;\n&quot;, &quot;\t&quot;, etc.).</dd> 
<dt>%S</dt> 
<dd>The default severity level of the policy.</dd> 
<dt>%s</dt> 
<dd>The current severity level of the policy.</dd> 
<dt>%T</dt> 
<dd>The default themes for the policy.</dd> 
<dt>%t</dt> 
<dd>The current themes for the policy.</dd> 
<dt>%V</dt> 
<dd>The default maximum number of violations per document of the policy.</dd> 
<dt>%v</dt> 
<dd>The current maximum number of violations per document of the policy.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
