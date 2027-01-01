---
title: "Perl::Critic::Config(3)"
name: "perl-critic-config"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-config/"
description: "Perl::Critic::Config – The final derived Perl::Critic configuration, combined from any profile file and command-line parameters."
---

<p>Perl::Critic::Config – The final derived Perl::Critic configuration, combined from any profile file and command-line parameters.</p> <h2>DESCRIPTION</h2>
<p>Perl::Critic::Config takes care of finding and processing user-preferences for Perl::Critic. The Config object defines which Policy modules will be loaded into the Perl::Critic engine and how they should be configured. You should never really need to instantiate Perl::Critic::Config directly because the Perl::Critic constructor will do it for you.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new(...)</dt> 
<dd>Not properly documented because you shouldn't be using this.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;add_policy( -policy =&gt; $policy_name, -params =&gt; \%param_hash )&quot;</dt> 
<dd>Creates a Policy object and loads it into this Config. If the object cannot be instantiated, it will throw a fatal exception. Otherwise, it returns a reference to this Critic. <p><b>-policy</b> is the name of a Perl::Critic::Policy subclass module. The 'Perl::Critic::Policy' portion of the name can be omitted for brevity. This argument is required.</p> <p><b>-params</b> is an optional reference to a hash of Policy parameters. The contents of this hash reference will be passed into to the constructor of the Policy module. See the documentation in the relevant Policy module for a description of the arguments it supports.</p> </dd> 
<dt> all_policies_enabled_or_not() </dt> 
<dd>Returns a list containing references to all the Policy objects that have been seen. Note that the state of these objects is not trustworthy. In particular, it is likely that some of them are not prepared to examine any documents.</dd> 
<dt> policies() </dt> 
<dd>Returns a list containing references to all the Policy objects that have been enabled and loaded into this Config.</dd> 
<dt> exclude() </dt> 
<dd>Returns the value of the &quot;-exclude&quot; attribute for this Config.</dd> 
<dt> include() </dt> 
<dd>Returns the value of the &quot;-include&quot; attribute for this Config.</dd> 
<dt> force() </dt> 
<dd>Returns the value of the &quot;-force&quot; attribute for this Config.</dd> 
<dt> only() </dt> 
<dd>Returns the value of the &quot;-only&quot; attribute for this Config.</dd> 
<dt> profile_strictness() </dt> 
<dd>Returns the value of the &quot;-profile-strictness&quot; attribute for this Config.</dd> 
<dt> severity() </dt> 
<dd>Returns the value of the &quot;-severity&quot; attribute for this Config.</dd> 
<dt> single_policy() </dt> 
<dd>Returns the value of the &quot;-single-policy&quot; attribute for this Config.</dd> 
<dt> theme() </dt> 
<dd>Returns the Perl::Critic::Theme object that was created for this Config.</dd> 
<dt> top() </dt> 
<dd>Returns the value of the &quot;-top&quot; attribute for this Config.</dd> 
<dt> verbose() </dt> 
<dd>Returns the value of the &quot;-verbose&quot; attribute for this Config.</dd> 
<dt> color() </dt> 
<dd>Returns the value of the &quot;-color&quot; attribute for this Config.</dd> 
<dt> pager() </dt> 
<dd>Returns the value of the &quot;-pager&quot; attribute for this Config.</dd> 
<dt> unsafe_allowed() </dt> 
<dd>Returns the value of the &quot;-allow-unsafe&quot; attribute for this Config.</dd> 
<dt> criticism_fatal() </dt> 
<dd>Returns the value of the &quot;-criticism-fatal&quot; attribute for this Config.</dd> 
<dt> color_severity_highest() </dt> 
<dd>Returns the value of the &quot;-color-severity-highest&quot; attribute for this Config.</dd> 
<dt> color_severity_high() </dt> 
<dd>Returns the value of the &quot;-color-severity-high&quot; attribute for this Config.</dd> 
<dt> color_severity_medium() </dt> 
<dd>Returns the value of the &quot;-color-severity-medium&quot; attribute for this Config.</dd> 
<dt> color_severity_low() </dt> 
<dd>Returns the value of the &quot;-color-severity-low&quot; attribute for this Config.</dd> 
<dt> color_severity_lowest() </dt> 
<dd>Returns the value of the &quot;-color-severity-lowest&quot; attribute for this Config.</dd> 
<dt> program_extensions() </dt> 
<dd>Returns the value of the &quot;-program_extensions&quot; attribute for this Config. This is an array of the file name extensions that represent program files.</dd> 
<dt> program_extensions_as_regexes() </dt> 
<dd>Returns the value of the &quot;-program_extensions&quot; attribute for this Config, as an array of case-sensitive regexes matching the ends of the file names that represent program files.</dd>
</dl> <h2>SUBROUTINES</h2>
<p>Perl::Critic::Config has a few static subroutines that are used internally, but may be useful to you in some way.</p>
<dl> 
<dt>site_policy_names()</dt> 
<dd>Returns a list of all the Policy modules that are currently installed in the Perl::Critic:Policy namespace. These will include modules that are distributed with Perl::Critic plus any third-party modules that have been installed.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Most of the settings for Perl::Critic and each of the Policy modules can be controlled by a configuration file. The default configuration file is called <i>.perlcriticrc</i>. Perl::Critic::Config will look for this file in the current directory first, and then in your home directory. Alternatively, you can set the &quot;PERLCRITIC&quot; environment variable to explicitly point to a different file in another location. If none of these files exist, and the &quot;-profile&quot; option is not given to the constructor, then all Policies will be loaded with their default configuration.</p>
<p>The format of the configuration file is a series of INI-style blocks that contain key-value pairs separated by '='. Comments should start with '#' and can be placed on a separate line or after the name-value pairs if you desire.</p>
<p>Default settings for Perl::Critic itself can be set <b>before the first</b> <b>named block.</b> For example, putting any or all of these at the top of your configuration file will set the default value for the corresponding Perl::Critic constructor argument.</p>

<pre>    severity  = 3                                     #Integer from 1 to 5
    only      = 1                                     #Zero or One
    force     = 0                                     #Zero or One
    verbose   = 4                                     #Integer or format spec
    top       = 50                                    #A positive integer
    theme     = risky + (pbp * security) - cosmetic   #A theme expression
    include   = NamingConventions ClassHierarchies    #Space-delimited list
    exclude   = Variables  Modules::RequirePackage    #Space-delimited list
    color     = 1                                     #Zero or One
    allow_unsafe = 1                                  #Zero or One
    color-severity-highest = bold red                 #Term::ANSIColor
    color-severity-high = magenta                     #Term::ANSIColor
    color-severity-medium =                           #no coloring
    color-severity-low =                              #no coloring
    color-severity-lowest =                           #no coloring
    program-extensions =                              #Space-delimited list
</pre>
<p>The remainder of the configuration file is a series of blocks like this:</p>

<pre>    [Perl::Critic::Policy::Category::PolicyName]
    severity = 1
    set_themes = foo bar
    add_themes = baz
    arg1 = value1
    arg2 = value2
</pre>
<p>&quot;Perl::Critic::Policy::Category::PolicyName&quot; is the full name of a module that implements the policy. The Policy modules distributed with Perl::Critic have been grouped into categories according to the table of contents in Damian Conway's book <b>Perl Best Practices</b>. For brevity, you can omit the 'Perl::Critic::Policy' part of the module name.</p>
<p>&quot;severity&quot; is the level of importance you wish to assign to the Policy. All Policy modules are defined with a default severity value ranging from 1 (least severe) to 5 (most severe). However, you may disagree with the default severity and choose to give it a higher or lower severity, based on your own coding philosophy.</p>
<p>The remaining key-value pairs are configuration parameters that will be passed into the constructor of that Policy. The constructors for most Policy modules do not support arguments, and those that do should have reasonable defaults. See the documentation on the appropriate Policy module for more details.</p>
<p>Instead of redefining the severity for a given Policy, you can completely disable a Policy by prepending a '-' to the name of the module in your configuration file. In this manner, the Policy will never be loaded, regardless of the &quot;-severity&quot; given to the Perl::Critic::Config constructor.</p>
<p>A simple configuration might look like this:</p>

<pre>    #--------------------------------------------------------------
    # I think these are really important, so always load them
    [TestingAndDebugging::RequireUseStrict]
    severity = 5
    [TestingAndDebugging::RequireUseWarnings]
    severity = 5
    #--------------------------------------------------------------
    # I think these are less important, so only load when asked
    [Variables::ProhibitPackageVars]
    severity = 2
    [ControlStructures::ProhibitPostfixControls]
    allow = if unless  #My custom configuration
    severity = 2
    #--------------------------------------------------------------
    # Give these policies a custom theme.  I can activate just
    # these policies by saying (-theme =&gt; 'larry + curly')
    [Modules::RequireFilenameMatchesPackage]
    add_themes = larry
    [TestingAndDebugging::RequireTestLabels]
    add_themes = curly moe
    #--------------------------------------------------------------
    # I do not agree with these at all, so never load them
    [-NamingConventions::Capitalization]
    [-ValuesAndExpressions::ProhibitMagicNumbers]
    #--------------------------------------------------------------
    # For all other Policies, I accept the default severity, theme
    # and other parameters, so no additional configuration is
    # required for them.
</pre>
<p>For additional configuration examples, see the <i>perlcriticrc</i> file that is included in this <i>t/examples</i> directory of this distribution.</p> <h2>THE POLICIES</h2>
<p>A large number of Policy modules are distributed with Perl::Critic. They are described briefly in the companion document Perl::Critic::PolicySummary and in more detail in the individual modules themselves.</p> <h2>POLICY THEMES</h2>
<p>Each Policy is defined with one or more &quot;themes&quot;. Themes can be used to create arbitrary groups of Policies. They are intended to provide an alternative mechanism for selecting your preferred set of Policies. For example, you may wish disable a certain subset of Policies when analyzing test programs. Conversely, you may wish to enable only a specific subset of Policies when analyzing modules.</p>
<p>The Policies that ship with Perl::Critic are have been broken into the following themes. This is just our attempt to provide some basic logical groupings. You are free to invent new themes that suit your needs.</p>

<pre>    THEME             DESCRIPTION
    --------------------------------------------------------------------------
    core              All policies that ship with Perl::Critic
    pbp               Policies that come directly from &quot;Perl Best Practices&quot;
    bugs              Policies that prevent or reveal bugs
    maintenance       Policies that affect the long-term health of the code
    cosmetic          Policies that only have a superficial effect
    complexity        Policies that specifically relate to code complexity
    security          Policies that relate to security issues
    tests             Policies that are specific to test programs
</pre>
<p>Say `perlcritic -list` to get a listing of all available policies and the themes that are associated with each one. You can also change the theme for any Policy in your <i>.perlcriticrc</i> file. See the &quot;CONFIGURATION&quot; section for more information about that.</p>
<p>Using the &quot;-theme&quot; option, you can combine theme names with mathematical and boolean operators to create an arbitrarily complex expression that represents a custom &quot;set&quot; of Policies. The following operators are supported</p>

<pre>   Operator       Alternative         Meaning
   ----------------------------------------------------------------------------
   *              and                 Intersection
   -              not                 Difference
   +              or                  Union
</pre>
<p>Operator precedence is the same as that of normal mathematics. You can also use parenthesis to enforce precedence. Here are some examples:</p>

<pre>   Expression                  Meaning
   ----------------------------------------------------------------------------
   pbp * bugs                  All policies that are &quot;pbp&quot; AND &quot;bugs&quot;
   pbp and bugs                Ditto
   bugs + cosmetic             All policies that are &quot;bugs&quot; OR &quot;cosmetic&quot;
   bugs or cosmetic            Ditto
   pbp - cosmetic              All policies that are &quot;pbp&quot; BUT NOT &quot;cosmetic&quot;
   pbp not cosmetic            Ditto
   -maintenance                All policies that are NOT &quot;maintenance&quot;
   not maintenance             Ditto
   (pbp - bugs) * complexity     All policies that are &quot;pbp&quot; BUT NOT &quot;bugs&quot;,
                                    AND &quot;complexity&quot;
   (pbp not bugs) and complexity  Ditto
</pre>
<p>Theme names are case-insensitive. If &quot;-theme&quot; is set to an empty string, then it is equivalent to the set of all Policies. A theme name that doesn't exist is equivalent to an empty set. Please See &lt;http://en.wikipedia.org/wiki/Set&gt; for a discussion on set theory.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::OptionsProcessor, Perl::Critic::UserProfile</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
