---
title: "MooseX::App(3)"
name: "moosex-app"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app/"
description: "MooseX::App – Write user-friendly command line apps with even less suffering"
---

<p>MooseX::App – Write user-friendly command line apps with even less suffering</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code>  package MyApp;
  use MooseX::App qw(Color);
 
  option 'global_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Bool',
      documentation =&gt; q[Enable this to do fancy stuff],
  ); # Global option
  
  has 'private' =&gt; (
      is              =&gt; 'rw',
  ); # not exposed</code></pre><p>Write multiple command classes (If you have only a single command class you should use MooseX::App::Simple instead). Packackes in the namespace may be deeply nested.</p><pre><code>  package MyApp::SomeCommand;
  use MooseX::App::Command; # important (also imports Moose)
  extends qw(MyApp); # optional, only if you want to use global options from base class
  
  # Positional parameter
  parameter 'some_parameter' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Str',
      required      =&gt; 1,
      documentation =&gt; q[Some parameter that you need to supply],
  );
  
  option 'some_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Int',
      required      =&gt; 1,
      documentation =&gt; q[Very important option!],
  ); # Option
  
  sub run {
      my ($self) = @_;
      # Do something
  }</code></pre><p>And then you need a simple wrapper script (called eg. myapp):</p><pre><code> #!/usr/bin/env perl
 use MyApp;
 MyApp-&gt;new_with_command-&gt;run;</code></pre><p>On the command line:</p><pre><code> bash$ myapp help
 usage:
     myapp &lt;command&gt; [long options...]
     myapp help
 
 global options:
     --global_option    Enable this to do fancy stuff [Flag]
     --help --usage -?  Prints this usage information. [Flag]
 
 available commands:
     some_command    Description of some command
     another_command Description of another command
     help            Prints this usage information</code></pre><p>or</p><pre><code> bash$ myapp some_command --help
 usage:
     myapp some_command &lt;SOME_PARAMETER&gt; [long options...]
     myapp help
     myapp some_command --help
 
 parameters:
     some_parameter     Some parameter that you need to supply [Required]
 
 options:
     --global_option    Enable this to do fancy stuff [Flag]
     --some_option      Very important option! [Int,Required]
     --help --usage -?  Prints this usage information. [Flag]</code></pre><h2>DESCRIPTION</h2>
<p>MooseX-App is a highly customisable helper to write user-friendly command line applications without having to worry about most of the annoying things usually involved. Just take any existing Moose class, add a single line (&quot;use MooseX-App qw(PluginA PluginB ...);&quot;) and create one class for each command in an underlying namespace. Options and positional parameters can be defined as simple Moose accessors using the &quot;option&quot; and &quot;parameter&quot; keywords respectively.</p>
<p>MooseX-App will then</p>
<ul> <li>Find, load and initialise the command classes (see MooseX::App::Simple for single class/command applications)</li> <li>Create automated help and documentation from modules POD as well as attributes metadata and type constraints</li> <li>Read, encode and validate the command line options and positional parameters entered by the user from @ARGV and %ENV (and possibly prompt the user for additional parameters see MooseX::App::Plugin::Term)</li> <li>Provide helpful error messages if user input cannot be validated (either missing or wrong attributes or Moose type constraints not satisfied) or if the user requests help.</li>
</ul>
<p>Commandline options are defined using the 'option' keyword which accepts the same attributes as Moose' 'has' keyword.</p>

<pre>  option 'some_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Str',
  );
</pre>
<p>This is equivalent to</p>

<pre>  has 'some_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Str',
      traits        =&gt; ['AppOption'],   # Load extra metaclass
      cmd_type      =&gt; 'option',        # Set attribute type
  );
</pre>
<p>Single letter options are treated as flags and may be combined with each other. However such options must have a Boolean type constraint.</p>

<pre> option 'verbose' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Bool',
      cmd_flag      =&gt; 'v',
  );
</pre>
<p>Positional parameters are defined with the 'parameter' keyword</p>

<pre>  parameter 'some_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Str',
  );
</pre>
<p>This is equivalent to</p>

<pre>  has 'some_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Str',
      traits        =&gt; ['AppOption'],
      cmd_type      =&gt; 'parameter',
  );
</pre>
<p>All keywords are imported by Moosex::App (in the app base class) and MooseX::App::Command (in the command class) or MooseX::App::Simple (single class application).</p>
<p>Furthermore, all options and parameters can also be supplied via %ENV</p>

<pre>  option 'some_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Str',
      cmd_env       =&gt; 'SOME_OPTION', # sets the env key
  );
</pre>
<p>Moose type constraints help MooseX::App to construct helpful error messages and parse @ARGV in a meaningful way. The following type constraints are supported:</p>
<ul> <li>ArrayRef: Specify multiple values ('--opt value1 --opt value2', also see app_permute and cmd_split)</li> <li>HashRef: Specify multiple key value pairs ('--opt key=value --opt key2=value2', also see app_permute)</li> <li>Enum: Display all possibilities</li> <li>Bool: Flags that do not require values</li> <li>Int, Num: Used for proper error messages</li>
</ul>
<p>Read the Tutorial for getting started with a simple MooseX::App command line application.</p> <h2>METHODS</h2> <h3>new_with_command</h3>
<pre> my $myapp_command = MyApp-&gt;new_with_command();
</pre>
<p>This constructor reads the command line arguments and tries to create a command class instance. If it fails it returns a MooseX::App::Message::Envelope object holding an error message.</p>
<p>You can pass a hash of default/fallback params to new_with_command</p>

<pre> my $obj = MyApp-&gt;new_with_command(%default);
</pre>
<p>Optionally you can pass a custom ARGV to this constructor</p>

<pre> my $obj = MyApp-&gt;new_with_command( ARGV =&gt; \@myARGV );
</pre>
<p>However, if you do so you must take care of propper @ARGV encoding yourself.</p> <h3>initialize_command_class</h3>
<pre> my $obj = MyApp-&gt;initialize_command_class($command_name,%default);
</pre>
<p>Helper method to instantiate the command class for the given command.</p> <h2>GLOBAL OPTIONS</h2>
<p>These options may be used to alter the default behaviour of MooseX-App.</p> <h3>app_base</h3>
<pre> app_base 'my_script'; # Defaults to $0
</pre>
<p>Usually MooseX::App will take the name of the calling wrapper script to construct the program name in various help messages. This name can be changed via the app_base function.</p> <h3>app_fuzzy</h3>
<pre> app_fuzzy 1; # default
 OR
 app_fuzzy 0;
</pre>
<p>Enables fuzzy matching of commands and attributes. Is turned on by default.</p> <h3>app_strict</h3>
<pre> app_strict 0; # default
 OR
 app_strict 1;
</pre>
<p>If strict is enabled the program will terminate with an error message if superfluous/unknown positional parameters are supplied. If disabled all extra parameters will be copied to the extra_argv attribute. Unknown options (with leading dashes) will always yield an error message.</p>
<p>The command_strict config in the command classes allows one to set this option individually for each command in the respective command class.</p> <h3>app_prefer_commandline</h3>
<pre> app_prefer_commandline 0; # default
 or
 app_prefer_commandline 1;
</pre>
<p>Specifies if parameters/options supplied via @ARGV,%ENV should take precedence over arguments passed directly to new_with_command.</p> <h3>app_namespace</h3>
<pre> app_namespace 'MyApp::Commands', 'YourApp::MoreCommands';
 OR
 app_namespace();
</pre>
<p>Usually MooseX::App will take the package name of the base class as the namespace for commands. This namespace can be changed and you can add multiple extra namespaces.</p>
<p>If app_namespace is called with no arguments then autoloading of command classes will be disabled entirely.</p> <h3>app_exclude</h3>
<pre> app_exclude 'MyApp::Commands::Roles','MyApp::Commands::Utils';
</pre>
<p>A sub namespace included via app_namespace (or the default behaviour) can be excluded using app_exclude.</p> <h3>app_command_name</h3>
<pre> app_command_name {
     my ($package_short,$package_full) = @_;
     # munge package name;
     return $command_name;
 };
</pre>
<p>This coderef can be used to control how autoloaded package names should be translated to command names. If this command returns nothing the respective command class will be skipped and not loaded.</p> <h3>app_command_register</h3>
<pre> app_command_register
    do      =&gt; 'MyApp::Commands::DoSomething',
    undo    =&gt; 'MyApp::Commands::UndoSomething';
</pre>
<p>This keyword can be used to register additional commands. Especially useful in conjunction with app_namespace and disabled autoloading.</p> <h3>app_description</h3>
<pre> app_description qq[Description text];
</pre>
<p>Set the app description text. If not set this information will be taken from the Pod DESCRIPTION or OVERVIEW sections. (see command_description to set usage per command)</p> <h3>app_usage</h3>
<pre> app_usage qq[myapp --option ...];
</pre>
<p>Set a custom usage text. If not set this will be taken from the Pod SYNOPSIS or USAGE section. If both sections are not available, the usage information will be autogenerated. (see command_usage to set usage per command)</p> <h3>app_permute</h3>
<pre> app_permute 0; # default
 OR
 app_permute 1;
</pre>
<p>Allows one to specify multiple values with one key. So instead of writing &quot;--list element1 --list element2 --list element3&quot; one might write &quot;--list element1 element2 element3&quot; for ArrayRef elements. HashRef elements may be expressed as &quot;--hash key=value key2=value2&quot;.</p> <h2>GLOBAL ATTRIBUTES</h2>
<p>All MooseX::App classes will have two extra attributes</p> <h3>extra_argv</h3>
<p>Carries all parameters from @ARGV that were not consumed (only if app_strict is turned off, otherwise superfluous parameters will raise an exception).</p> <h3>help_flag</h3>
<p>Help flag that is set when help was requested.</p> <h2>ATTRIBUTE OPTIONS</h2>
<p>Options and parameters accept extra attributes for customisation:</p>
<ul> <li>cmd_tags - Extra tags (as used by the help)</li> <li>cmd_flag - Override option/parameter name</li> <li>cmd_aliases - Additional option/parameter name aliases</li> <li>cmd_split - Split values into ArrayRefs on this token or RegEx</li> <li>cmd_position - Specify option/parameter order in help</li> <li>cmd_env - Read options/parameters from %ENV</li> <li>cmd_count - Value of option equals to number of occurrences in @ARGV</li> <li>cmd_negate - Adds an option to negate boolean flags</li>
</ul>
<p>Refer to MooseX::App::Meta::Role::Attribute::Option for detailed documentation.</p> <h2>METADATA</h2>
<p>MooseX::App will use your class metadata and POD to construct the commands and helpful error- or usage-messages. These bits of information are utilised and should be provided if possible:</p>
<ul> <li>Package names</li> <li>required options for Moose attributes</li> <li>documentation options for Moose attributes</li> <li>Moose type constraints (Bool, ArrayRef, HashRef, Int, Num, and Enum)</li> <li>Documentation set via app_description, app_usage, command_short_description, command_long_description and command_usage</li> <li>POD (NAME, ABSTRACT, DESCRIPTION, USAGE, SYNOPSIS, OVERVIEW, COPYRIGHT, LICENSE, COPYRIGHT AND LICENSE, AUTHOR and AUTHORS sections)</li> <li>Dist::Zilla ABSTRACT tag if no POD is available yet</li>
</ul> <h2>PLUGINS</h2>
<p>The behaviour of MooseX-App can be customised with plugins. To load a plugin just pass a list of plugin names after the &quot;use MooseX-App&quot; statement. (Attention: order sometimes matters)</p>

<pre> use MooseX::App qw(PluginA PluginB);
</pre>
<p>Currently the following plugins are shipped with MooseX::App</p>
<ul> <li>MooseX::App::Plugin::BashCompletion <p>Adds a command that generates a bash completion script for your application. See third party MooseX::App::Plugin::ZshCompletion for Z shell completion.</p> </li> <li>MooseX::App::Plugin::Color <p>Colorful output for your MooseX::App applications.</p> </li> <li>MooseX::App::Plugin::Config <p>Config files for MooseX::App applications.</p> </li> <li>MooseX::App::Plugin::ConfigHome <p>Try to find config files in users home directory.</p> </li> <li>MooseX::App::Plugin::Term <p>Prompt user for options and parameters that were not provided via options or params. Prompt offers basic editing capabilities and non-persistent history.</p> </li> <li>MooseX::App::Plugin::Typo <p>Handle typos in command names and provide suggestions.</p> </li> <li>MooseX::App::Plugin::Version <p>Adds a command to display the version and license of your application.</p> </li> <li>MooseX::App::Plugin::Man <p>Display full manpage of application and commands.</p> </li> <li>MooseX::App::Plugin::MutexGroup <p>Allow for mutally exclusive options.</p> </li> <li>MooseX::App::Plugin::Depends <p>Adds dependent options.</p> </li>
</ul>
<p>Refer to Writing MooseX-App Plugins for documentation on how to create your own plugins.</p> <h2>DEVELOPMENT</h2>
<p>Make sure to invoke your script with APP_DEVELOPER=1 ser during development. This will come with a starup penalty but perform additional checks for detecting wrong attribute/type constraint combinations, name clashes, ...</p> <h2>CAVEATS &amp; KNOWN BUGS</h2>
<p>Startup time may be an issue - escpecially if you load many plugins. If you do not require the functionality of plugins and ability for fine grained customisation (or Moose for that matter) then you should probably use MooX::Options or MooX::Cmd.</p>
<p>In some cases - especially when using non-standard class inheritance - you may end up with command classes lacking the help attribute. In this case you need to include the following line in your base class or command classes.</p>

<pre> with qw(MooseX::App::Role::Common);
</pre>
<p>When manually registering command classes (eg. via app_command_register) in multiple base classes with different sets of plugins (why would you ever want to do that?), then meta attributes may lack some attribute metaclasses. In this case you need to load the missing attribute traits explicitly:</p>

<pre> option 'argument' =&gt; (
    depends =&gt; 'otherargument',
    trait   =&gt; ['MooseX::App::Plugin::Depends::Meta::Attribute'], # load trait
 );
</pre> <h2>SEE ALSO</h2>
<p>Read the Tutorial for getting started with a simple MooseX::App command line application.</p>
<p>For alternatives you can check out</p>
<p>MooseX::App::Cmd, MooseX::Getopt, MooX::Options, MooX::Cmd and App::Cmd</p> <h2>SUPPORT</h2>
<p>Please report any bugs or feature requests via &lt;https://github.com/maros/MooseX-App/issues/new&gt;. I will be notified, and then you'll automatically be notified of progress on your report as I make changes.</p> <h2>AUTHOR</h2>
<pre>    Maroš Kollár
    CPAN ID: MAROS
    maros [at] k-1.com
    
    http://www.k-1.com
</pre> <h2>CONTRIBUTORS</h2>
<p>Special thanks to all contributors.</p>
<p>In no particular order: Andrew Jones, George Hartzell, Steve Nolte, Michael G, Thomas Klausner, Yanick Champoux, Edward Baudrez, David Golden, J.R. Mash, Thilo Fester, Gregor Herrmann, Sergey Romanov, Sawyer X, Roman F., Hunter McMillen, Maik Hentsche, Alexander Stoddard, Marc Logghe, Tina Müller, Lisa Hare, Jose Luis Martinez, Frank Schreiner, Bernhard M. Wiedemann, Petr Pisar, William Barker</p>
<p>You are more than welcome to contribute to MooseX-App. Please have a look at the &lt;https://github.com/maros/MooseX-App/issues?q=is%3Aissue+is%3Aopen+label%3AWishlist&gt; list of open wishlist issues for ideas.</p> <h2>COPYRIGHT</h2>
<p>MooseX::App is Copyright (c) 2012-23 Maroš Kollár.</p>
<p>This library is free software and may be distributed under the same terms as perl itself. The full text of the licence can be found in the LICENCE file included with this module.</p>
