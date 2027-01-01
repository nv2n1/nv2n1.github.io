---
title: "Perl::Critic::OptionsProcessor(3)"
name: "perl-critic-optionsprocessor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-optionsprocessor/"
description: "Perl::Critic::OptionsProcessor – The global configuration default values, combined with command-line values."
---

<p>Perl::Critic::OptionsProcessor – The global configuration default values, combined with command-line values.</p> <h2>DESCRIPTION</h2>
<p>This is a helper class that encapsulates the default parameters for constructing a Perl::Critic::Config object. There are no user-serviceable parts here.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt> new( %DEFAULT_PARAMS ) </dt> 
<dd>Returns a reference to a new &quot;Perl::Critic::OptionsProcessor&quot; object. You can override the coded defaults by passing in name-value pairs that correspond to the methods listed below. <p>This is usually only invoked by Perl::Critic::UserProfile, which passes in the global values from a <i>.perlcriticrc</i> file. This object contains no information for individual Policies.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt> exclude() </dt> 
<dd>Returns a reference to a list of the default exclusion patterns. If onto by Perl::Critic::PolicyParameter. there are no default exclusion patterns, then the list will be empty.</dd> 
<dt> force() </dt> 
<dd>Returns the default value of the &quot;force&quot; flag (Either 1 or 0).</dd> 
<dt> include() </dt> 
<dd>Returns a reference to a list of the default inclusion patterns. If there are no default exclusion patterns, then the list will be empty.</dd> 
<dt> only() </dt> 
<dd>Returns the default value of the &quot;only&quot; flag (Either 1 or 0).</dd> 
<dt> profile_strictness() </dt> 
<dd>Returns the default value of &quot;profile_strictness&quot; as an unvalidated string.</dd> 
<dt> single_policy() </dt> 
<dd>Returns the default &quot;single-policy&quot; pattern. (As a string.)</dd> 
<dt> severity() </dt> 
<dd>Returns the default &quot;severity&quot; setting. (1..5).</dd> 
<dt> theme() </dt> 
<dd>Returns the default &quot;theme&quot; setting. (As a string).</dd> 
<dt> top() </dt> 
<dd>Returns the default &quot;top&quot; setting. (Either 0 or a positive integer).</dd> 
<dt> verbose() </dt> 
<dd>Returns the default &quot;verbose&quot; setting. (Either a number or format string).</dd> 
<dt> color() </dt> 
<dd>Returns the default &quot;color&quot; setting. (Either 1 or 0).</dd> 
<dt> pager() </dt> 
<dd>Returns the default &quot;pager&quot; setting. (Either empty string or the pager command string).</dd> 
<dt> allow_unsafe() </dt> 
<dd>Returns the default &quot;allow-unsafe&quot; setting. (Either 1 or 0).</dd> 
<dt> criticism_fatal() </dt> 
<dd>Returns the default &quot;criticism-fatal&quot; setting (Either 1 or 0).</dd> 
<dt> color_severity_highest() </dt> 
<dd>Returns the color to be used for coloring highest severity violations.</dd> 
<dt> color_severity_high() </dt> 
<dd>Returns the color to be used for coloring high severity violations.</dd> 
<dt> color_severity_medium() </dt> 
<dd>Returns the color to be used for coloring medium severity violations.</dd> 
<dt> color_severity_low() </dt> 
<dd>Returns the color to be used for coloring low severity violations.</dd> 
<dt> color_severity_lowest() </dt> 
<dd>Returns the color to be used for coloring lowest severity violations.</dd> 
<dt> program_extensions() </dt> 
<dd>Returns a reference to the array of file name extensions to be interpreted as representing Perl programs.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Config, Perl::Critic::UserProfile</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
