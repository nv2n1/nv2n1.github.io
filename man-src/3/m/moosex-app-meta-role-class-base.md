---
title: "MooseX::App::Meta::Role::Class::Base(3)"
name: "moosex-app-meta-role-class-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-meta-role-class-base/"
description: "MooseX::App::Meta::Role::Class::Base – Meta class role for application base class"
---

<p>MooseX::App::Meta::Role::Class::Base – Meta class role for application base class</p> <h2>DESCRIPTION</h2>
<p>This meta class role will automatically be applied to the application base class. This documentation is only of interest if you intend to write plugins for MooseX-App.</p> <h2>ACCESSORS</h2> <h3>app_messageclass</h3>
<p>Message class for generating error messages. Defaults to MooseX::App::Message::Block. The default can be overwritten by altering the &quot;_build_app_messageclass&quot; method. Defaults to MooseX::App::Message::Block</p> <h3>app_namespace</h3>
<p>Usually MooseX::App will take the package name of the base class as the namespace for commands. This namespace can be changed.</p> <h3>app_exclude</h3>
<p>Exclude namespaces included in app_namespace</p> <h3>app_base</h3>
<p>Usually MooseX::App will take the name of the calling wrapper script to construct the program name in various help messages. This name can be changed via the app_base accessor. Defaults to the base name of $0</p> <h3>app_fuzzy</h3>
<p>Boolean flag that controls if command names and attributes should be matched exactly or fuzzy. Defaults to true.</p> <h3>app_command_name</h3>
<p>Coderef attribute that controls how package names are translated to command names and attributes. Defaults to &amp;MooseX::App::Utils::class_to_command</p> <h3>app_commands</h3>
<p>Hashref with command to command class map.</p> <h3>app_strict</h3>
<p>Boolean flag that controls if an application with superfluous/unknown positional parameters should terminate with an error message or not. If disabled all extra parameters will be copied to the extra_argv command class attribute.</p> <h3>app_prefer_commandline</h3>
<p>By default, arguments passed to new_with_command and new_with_options have a higher priority than the command line options. This boolean flag will give the command line an higher priority.</p> <h3>app_permute</h3>
<p>Boolean flag that controls if command line arguments that take multiple values (ie ArrayRef or HashRef type constraints) can be permuted.</p> <h2>METHODS</h2> <h3>command_check</h3>
<p>Runs sanity checks on options and parameters. Will usually only be executed if either HARNESS_ACTIVE or APP_DEVELOPER environment are set.</p> <h3>command_register</h3>
<pre> $self-&gt;command_register($command_moniker,$command_class);
</pre>
<p>Registers an additional command</p> <h3>command_get</h3>
<pre> my $command_class = $self-&gt;command_register($command_moniker);
</pre>
<p>Returns a command class for the given command moniker</p> <h3>command_class_to_command</h3>
<pre> my $command_moniker = $meta-&gt;command_class_to_command($command_class);
</pre>
<p>Returns the command moniker for the given command class.</p> <h3>command_message</h3>
<pre> my $message = $meta-&gt;command_message(
    header  =&gt; $header,
    type    =&gt; 'error',
    body    =&gt; $message
 );
</pre>
<p>Generates a message object (using the class from app_messageclass)</p> <h3>command_usage_attributes</h3>
<pre> my @attributes = $meta-&gt;command_usage_attributes($metaclass);
</pre>
<p>Returns a list of attributes/command options for the given meta class.</p> <h3>command_usage_command</h3>
<pre> my @messages = $meta-&gt;command_usage_command($command_metaclass);
</pre>
<p>Returns a list of messages containing the documentation for a given command meta class.</p> <h3>command_usage_description</h3>
<pre> my $message = $meta-&gt;command_usage_description($command_metaclass);
</pre>
<p>Returns a messages with the basic command description.</p> <h3>command_usage_global</h3>
<pre> my @messages = $meta-&gt;command_usage_global();
</pre>
<p>Returns a list of messages containing the documentation for the application.</p> <h3>command_usage_header</h3>
<pre> my $message = $meta-&gt;command_usage_header();
 my $message = $meta-&gt;command_usage_header($command_meta_class);
</pre>
<p>Returns a message containing the basic usage documentation</p> <h3>command_find</h3>
<pre> my @commands = $meta-&gt;command_find($commands_arrayref);
</pre>
<p>Returns a list of command names matching the user input</p> <h3>command_candidates</h3>
<pre> my $commands = $meta-&gt;command_candidates($user_command_input);
</pre>
<p>Returns either a single command or an arrayref of possibly matching commands.</p> <h3>command_proto</h3>
<pre> my ($result,$errors) = $meta-&gt;command_proto($command_meta_class);
</pre>
<p>Returns all parsed options (as hashref) and erros (as arrayref) for the proto command. Is a wrapper around command_parse_options.</p> <h3>command_args</h3>
<pre> my ($options,$errors) = $self-&gt;command_args($command_meta_class);
</pre>
<p>Returns all parsed options (as hashref) and erros (as arrayref) for the main command. Is a wrapper around command_parse_options.</p> <h3>command_parse_options</h3>
<pre> my ($options,$errors) = $self-&gt;command_parse_options(\@attribute_metaclasses);
</pre>
<p>Tries to parse the selected attributes from @ARGV.</p> <h3>command_scan_namespace</h3>
<pre> my %namespaces = $self-&gt;command_scan_namespace($namespace);
</pre>
<p>Scans a namespace for command classes. Returns a hash with command names as keys and package names as values.</p> <h3>command_process_attribute</h3>
<pre> my @attributes = $self-&gt;command_process_attribute($attribute_metaclass,$matches);
</pre>
<p>TODO ###Returns a list of all attributes with the given type</p> <h3>command_usage_options</h3>
<pre> my $usage = $self-&gt;command_usage_options($metaclass,$headline);
</pre>
<p>Returns the options usage as a message object</p> <h3>command_usage_parameters</h3>
<pre> my $usage = $self-&gt;command_usage_parameters($metaclass,$headline);
</pre>
<p>Returns the positional parameters usage as a message object</p> <h3>command_check_attributes</h3>
<pre> $errors = $self-&gt;command_check_attributes($command_metaclass,$errors,$params)
</pre>
<p>Checks all attributes. Returns/alters the $errors arrayref</p> <h3>command_parser_hints</h3>
<pre> $self-&gt;command_parser_hints($self,$metaclass)
</pre>
<p>Generates parser hints as required by MooseX::App::ParsedArgv</p>
