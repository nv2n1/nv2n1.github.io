---
title: "MooseX::App::Meta::Role::Attribute::Option(3)"
name: "moosex-app-meta-role-attribute-option"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-meta-role-attribute-option/"
description: "MooseX::App::Meta::Role::Attribute::Option – Meta attribute role for options"
---

<p>MooseX::App::Meta::Role::Attribute::Option – Meta attribute role for options</p> <h2>DESCRIPTION</h2>
<p>This meta attribute role will automatically be applied to all attributes that should be used as options.</p> <h2>ACCESSORS</h2>
<p>In your app and command classes you can use the following attributes in option or parameter definitions.</p>

<pre> option 'myoption' =&gt; (
     is                 =&gt; 'rw',
     isa                =&gt; 'ArrayRef[Str]',
     documentation      =&gt; 'My special option',
     cmd_flag           =&gt; 'myopt',
     cmd_aliases        =&gt; [qw(mopt localopt)],
     cmd_tags           =&gt; [qw(Important!)],
     cmd_env            =&gt; 'MY_OPTION',
     cmd_position       =&gt; 1,
     cmd_split          =&gt; qr/,/,
     cmd_negate         =&gt; 'notoption'
 );
</pre> <h3>cmd_flag</h3>
<p>Use this name instead of the attribute name as the option name</p> <h3>cmd_type</h3>
<p>Option to mark if this attribute should be used as an option or parameter value.</p>
<p>Allowed values are:</p>
<ul> <li>option - Command line option</li> <li>proto - Command line option that should be processed prior to other options (eg. a config-file option that sets other attribues) Usually only used for plugin developmemt</li> <li>parameter - Positional parameter command line value</li>
</ul> <h3>cmd_env</h3>
<p>Environment variable name (only uppercase letters, numeric and underscores allowed). If variable was not specified otherwise the value will be taken from %ENV.</p> <h3>cmd_aliases</h3>
<p>Arrayref of alternative option names</p> <h3>cmd_tags</h3>
<p>Extra option tags displayed in the usage information (in brackets)</p> <h3>cmd_position</h3>
<p>Override the order of the parameters in the usage message.</p> <h3>cmd_split</h3>
<p>Splits multiple values at the given separator string or regular expression. Only works in conjunction with an 'ArrayRef[*]' type constraint. ie. '--myattr value1,value2' with cmd_split set to ',' would produce an arrayref with to elements.</p> <h3>cmd_count</h3>
<p>Similar to the Getopt::Long '+' modifier, cmd_count turns the attribute into a counter. Every occurrence of the attribute in @ARGV (without any value) would increment the resulting value by one</p> <h3>cmd_negate</h3>
<p>Sets names for the negated variant of a boolean field. Only works in conjunction with a 'Bool' type constraint.</p> <h2>METHODS</h2>
<p>These methods are only of interest to plugin authors.</p> <h3>cmd_check</h3>
<p>Runs sanity checks on options and parameters. Will usually only be executed if either HARNESS_ACTIVE or APP_DEVELOPER environment are set.</p> <h3>cmd_name_possible</h3>
<pre> my @names = $attribute-&gt;cmd_name_possible();
</pre>
<p>Returns a list of all possible option names.</p> <h3>cmd_name_list</h3>
<pre> my @names = $attribute-&gt;cmd_name_list();
</pre>
<p>Similar to cmd_name_possible this method returns a list of option names, except for names set via cmd_negate.</p> <h3>cmd_name_primary</h3>
<pre> my $name = $attribute-&gt;cmd_name_primary();
</pre>
<p>Returns the primary option name</p> <h3>cmd_usage_name</h3>
<pre> my $name = $attribute-&gt;cmd_usage_name();
</pre>
<p>Returns the name as used by the usage text</p> <h3>cmd_usage_description</h3>
<pre> my $name = $attribute-&gt;cmd_usage_description();
</pre>
<p>Returns the description as used by the usage text</p> <h3>cmd_tags_list</h3>
<pre> my @tags = $attribute-&gt;cmd_tags_list();
</pre>
<p>Returns a list of tags</p> <h3>cmd_type_constraint_check</h3>
<pre> $attribute-&gt;cmd_type_constraint_check($value)
</pre>
<p>Checks the type constraint. Returns an error message if the check fails</p> <h3>cmd_type_constraint_description</h3>
<pre> $attribute-&gt;cmd_type_constraint_description($type_constraint,$singular)
</pre>
<p>Creates a description of the selected type constraint.</p>
