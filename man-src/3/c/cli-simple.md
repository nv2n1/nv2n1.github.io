---
title: "CLI::Simple(3)"
name: "cli-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-simple/"
description: "CLI::Simple – a minimalist object oriented base class for CLI applications"
---

<p>CLI::Simple – a minimalist object oriented base class for CLI applications</p> <h2>SYNOPSIS</h2>
<pre><code> #!/usr/bin/env perl
 package MyScript;
 use strict;
 use warnings;
 use CLI::Simple::Constants qw(:booleans :chars);
 use CLI::Simple qw($AUTO_HELP $AUTO_DEFAULT);
 use parent qw(CLI::Simple);
 caller or __PACKAGE__-&gt;main();
 sub execute {
   my ($self) = @_;
   # retrieve a CLI option   
   my $file = $self-&gt;get_file;
   ...
 }
 sub list { 
   my ($self) = @_
   # retrieve a command argument
   my ($file) = $self-&gt;get_args();
   ...
 }
 sub main {
   # Disable auto-default for single commands, enable auto-help
   $AUTO_DEFAULT = 0;
   $AUTO_HELP = 1;
   my $cli = MyScript-&gt;new(
    option_specs    =&gt; [ qw( help format=s file=s) ],
    default_options =&gt; { format =&gt; 'json' }, # set some defaults
    extra_options   =&gt; [ qw( content ) ], # non-option, setter/getter
    commands        =&gt; { execute =&gt; \&amp;execute, list =&gt; \&amp;list,  }
    alias           =&gt; { options =&gt; { fmt =&gt; 'format' }, commands =&gt; { ls =&gt; 'list' } },
   );
   return $cli-&gt;run();
 }
 1;
# role-based CLI Application (2.0.0)</code></pre><p># create a YAML manifest "my-script.yml" in your project root:</p><pre><code>  ---
  commands:
    frobnicate: My::Script::Role::Frobnicate
    list:       My::Script::Role::List
  options:
    - help|h
    - verbose|v
    - output|o=s</code></pre><p># create a main module</p><pre><code>  package My::Script;
  use CLI::Simple qw(:roles);
  use parent qw(CLI::Simple);
  our $VERSION = '1.0.0';
  caller or exit __PACKAGE__-&gt;main;
  1;</code></pre><p># create implementation roles</p><pre><code>  package My::Script::Role::Frobnicate;
  use Role::Tiny;
  use CLI::Simple::Constants qw(:booleans);
  sub cmd_frobnicate {
    my ($self) = @_;
    ...
    return $SUCCESS;
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>Tired of writing the same 'ol boilerplate code for command line scripts? Want a standard, simple way to create a Perl script that takes options and commands? &quot;CLI::Simple&quot; makes it easy to create scripts that take <i>options</i>, <i>commands</i> and <i>arguments</i>.</p>
<p>&quot;CLI::Simple&quot; is designed around the <i>modulino</i> pattern - Perl modules that can be executed directly as scripts. See &quot;MODULINOS&quot;.</p>
<p>For common constant values (like $TRUE, $DASH, or $SUCCESS), see CLI::Simple::Constants, which pairs naturally with this module.</p>
<p>Version 2.0.0 introduces optional role-based architecture for applications that have outgrown a single module. Declare your commands and options in a YAML manifest, implement each command in a dedicated Role::Tiny role, and &quot;CLI::Simple&quot; handles composition, dispatch, and lifecycle automatically. Your main module shrinks to a single line:</p>

<pre>  caller or exit __PACKAGE__-&gt;main;
</pre>
<p>Not ready for a full refactor? Start smaller. The built-in &quot;-dump-spec&quot; command introspects your existing module and writes a YAML manifest that makes your configuration data-driven without moving a single line of implementation code. Adopt roles incrementally, one command at a time.</p>
<p>When you are ready to scaffold a full role-based project, &quot;-scaffold&quot; generates role stubs, a slimmed main module, and inter-module dependencies from your manifest. Feed the resulting tarball to CPAN::Maker::Bootstrapper and you have a complete, buildable CPAN distribution in one step.</p> <h2>VERSION</h2>
<p>This documentation refers to version 2.0.9.</p> <h2>FEATURES</h2>
<ul> <li>accept command line arguments ala Getopt::Long</li> <li>supports commands and command arguments</li> <li>automatically add a logger</li> <li>global or custom log levels per command</li> <li>easily add usage notes</li> <li>automatically create setter/getters for your script</li> <li>low dependency profile</li> <li>optional role-based architecture via YAML manifest</li> <li>built-in scaffolding tools for migrating legacy scripts to roles</li> <li>bash completion script generation for modulino wrappers</li> <li>optional pager support for help output via IO::Pager</li> <li>customizable help sections via &quot;help_sections&quot;</li>
</ul> <h2>MODULINOS</h2>
<p>A <i>modulino</i> is a Perl module that can also be run directly as a script. The term was coined by Brian D. Foy and the pattern is simple:</p>

<pre>  caller or __PACKAGE__-&gt;main();
</pre>
<p>When the file is &quot;require&quot;d or &quot;use&quot;d by another module, &quot;caller&quot; returns the calling package and the expression short-circuits - main() is never called. When the file is executed directly by Perl, &quot;caller&quot; returns false and main() runs. The same file serves as both a reusable module and an executable script.</p>
<p>&quot;CLI::Simple&quot; is designed around this pattern. Every &quot;CLI::Simple&quot; application is expected to be a modulino. The framework's lifecycle, internal commands, bash completion, and scaffolding tools all assume this dual-use design.</p> <h3>Why Modulinos?</h3>
<p>The modulino pattern offers several advantages over a traditional script:</p>
<ul> <li><b>Testable</b> - your script logic lives in a proper Perl module that can be &quot;use&quot;d in test files without executing main()</li> <li><b>Reusable</b> - other scripts and modules can &quot;use&quot; your modulino and call its methods directly</li> <li><b>Introspectable</b> - tools like &quot;-dump-spec&quot; and &quot;-generate-completion&quot; can load your modulino and inspect its live state without running it as a script</li> <li><b>Installable</b> - modulinos distribute cleanly as CPAN modules with full man page support via CPAN::Maker::Bootstrapper</li>
</ul> <h3>The Bash Wrapper</h3>
<p>Perl modulinos are invoked via a thin bash wrapper script that locates the installed module file and passes all arguments through to Perl:</p>

<pre>  #!/usr/bin/env bash
  #-*- mode: sh; -*-
  MODULINO_WRAPPER=my-script
  MODULE_NAME=My::Script
  MODULE_PATH=$(MODULE_PATH=&quot;${MODULE_NAME//:://}.pm&quot; \
    perl -M$MODULE_NAME -e 'print $INC{$ENV{MODULE_PATH}};')
  MODULINO_WRAPPER=$MODULINO_WRAPPER perl $MODULE_PATH &quot;$@&quot;
</pre>
<p>The wrapper locates the installed &quot;.pm&quot; file via %INC and sets &quot;MODULINO_WRAPPER&quot; in the environment so &quot;CLI::Simple&quot; knows the name of the script the user actually typed. This is used by &quot;-generate-completion&quot; to name the bash completion function correctly and by CPAN::Maker::Bootstrapper to create man page symlinks.</p> <h3>create-modulino</h3>
<p>&quot;CLI::Simple&quot; ships with a &quot;create-modulino&quot; tool that generates the bash wrapper for any &quot;CLI::Simple&quot; modulino:</p>

<pre>  # create wrapper using module name convention (My::Script -&gt; my-script)
  create-modulino -m My::Script
  # install to a specific directory
  create-modulino -m My::Script -i /usr/local/bin
  # use a custom wrapper name
  create-modulino -m My::Script -a my-alias -i /usr/local/bin
</pre>
<p>&quot;create-modulino&quot; is itself a modulino - an example of the pattern it creates. The bash wrapper template lives in its &quot;__DATA__&quot; section, keeping the tool entirely self-contained.</p>
<p>If you are building a CPAN distribution, CPAN::Maker::Bootstrapper integrates &quot;create-modulino&quot; into the &quot;make modulino&quot; target, generating and installing the wrapper as part of the build process.</p> <h3>MODULINO_WRAPPER</h3>
<p>The &quot;MODULINO_WRAPPER&quot; environment variable tells &quot;CLI::Simple&quot; the name of the wrapper script that invoked the modulino. It is set by the wrapper and used by:</p>
<ul> <li>&quot;-generate-completion&quot; - to name the bash completion function and &quot;complete&quot; target correctly</li> <li>Man page symlinks via CPAN::Maker::Bootstrapper - so &quot;man my-script&quot; resolves to the module's man page</li>
</ul>
<p>If &quot;MODULINO_WRAPPER&quot; is not set, &quot;CLI::Simple&quot; infers the script name from the module name by convention - &quot;My::Script&quot; becomes &quot;my-script&quot;. Set it explicitly when the wrapper name does not follow this convention.</p> <h2>QUICK START</h2> <h3>Single-Module Application</h3>
<p>The simplest way to use &quot;CLI::Simple&quot; is to subclass it and define your commands as methods in the same module:</p>

<pre>  package My::Script;
  use strict;
  use warnings;
  use CLI::Simple::Constants qw(:booleans);
  use parent qw(CLI::Simple);
  caller or __PACKAGE__-&gt;main;
  sub cmd_frobnicate {
    my ($self) = @_;
    my $output = $self-&gt;get_output;
    ...
    return $SUCCESS;
  }
  sub main {
    __PACKAGE__-&gt;new(
      option_specs =&gt; [ qw( help|h verbose|v output|o=s ) ],
      commands     =&gt; { frobnicate =&gt; \&amp;cmd_frobnicate },
    )-&gt;run;
  }
  1;
</pre> <h3>Role-Based Application</h3>
<p>For larger applications, declare your commands and options in a YAML manifest and implement each command in a dedicated Role::Tiny role. Your main module becomes a single declaration:</p>

<pre>  package My::Script;
  use strict;
  use warnings;
  use CLI::Simple qw(:roles);
  use parent qw(CLI::Simple);
  our $VERSION = '1.0.0';
  caller or exit __PACKAGE__-&gt;main;
  1;
</pre>
<p><b>Naming convention:</b> The YAML manifest filename is derived from your module name - &quot;My::Script&quot; looks for &quot;my-script.yml&quot; in the distribution share directory. You must package the spec file with your distribution.</p>
<p>The manifest maps commands to roles:</p>

<pre>  ---
  commands:
    frobnicate: My::Script::Role::Frobnicate
    list:       My::Script::Role::List
  options:
    - help|h
    - verbose|v
    - output|o=s
</pre>
<p>Each role implements one or more commands:</p>

<pre>  package My::Script::Role::Frobnicate;
  use Role::Tiny;
  use CLI::Simple::Constants qw(:booleans);
  sub cmd_frobnicate {
    my ($self) = @_;
    ...
    return $SUCCESS;
  }
  1;
</pre>
<p>To scaffold role stubs from an existing modulino, run the built-in &quot;-scaffold&quot; command:</p>

<pre>  my-script -scaffold
</pre>
<p>To scaffold from an existing manifest - including a new one written by hand or generated by &quot;-dump-spec&quot; - pass the spec file path:</p>

<pre>  cli-simple -scaffold my-script.yml
</pre>
<p>Or let &quot;CLI::Simple&quot; generate the manifest and scaffold from an existing modulino in one step:</p>

<pre>  my-script -migrate
</pre>
<p>See &quot;ROLE-BASED ARCHITECTURE&quot; for the complete workflow including the baby-step migration path.</p> <h2>ROLE-BASED ARCHITECTURE</h2>
<p>&quot;CLI::Simple&quot; 2.0.0 introduces an optional role-based architecture for applications that have grown beyond a single module. Commands are implemented in dedicated Role::Tiny roles and declared in a YAML manifest. &quot;CLI::Simple&quot; composes the roles, builds the dispatch table, and provides an inherited main() - potentially reducing your main module to a single declaration.</p> <h3>The YAML Manifest</h3>
<p>The manifest is a YAML file that declares your commands, options, and defaults. By convention the filename is derived from your module name:</p>

<pre>  My::Script        -&gt;  my-script.yml
  CPAN::Maker::Bootstrapper  -&gt;  cpan-maker-bootstrapper.yml
</pre>
<p>&quot;CLI::Simple&quot; locates the manifest via File::ShareDir using the distribution name derived from the module name. The manifest must be installed as part of the distribution - it cannot be loaded from an arbitrary location.</p>
<p><i>Security note: The manifest is loaded exclusively from the</i> <i>distribution share directory via File::ShareDir. A manifest that</i> <i>was not installed as part of the distribution cannot be loaded. This</i> <i>provides the same security model as Perl module loading itself.</i></p>
<p>A minimal manifest:</p>

<pre>  ---
  commands:
    frobnicate: My::Script::Role::Frobnicate
    list:       My::Script::Role::List
  options:
    - help|h
    - verbose|v
    - output|o=s
</pre>
<p>A complete manifest with all supported keys:</p>

<pre>  ---
  commands:
    frobnicate: My::Script::Role::Frobnicate
    list:       My::Script::Role::List
    default:    cmd_frobnicate
  options:
    - help|h
    - verbose|v
    - output|o=s
  default_options:
    verbose: 0
  extra_options:
    - dbh
    - config_data
</pre> <h3>Command Values</h3>
<p>Each command in the manifest maps to either a role class name or a sub name:</p>
<ul> <li><b>Role class name</b> (contains &quot;::&quot;) - the role is composed into your main module and the method &quot;cmd_<i>command</i>&quot; is resolved from the role. &quot;code-review&quot; resolves to &quot;cmd_code_review&quot;.</li> <li><b>Sub name</b> - resolved directly via can() on your class. Use this for alias commands that point to an existing method:  <pre>  default: cmd_frobnicate
    </pre> </li>
</ul> <h3>Roles With No Commands</h3>
<p>Some roles provide framework behavior rather than commands - for example an init() method for startup validation. Since these roles have no command entry in the manifest they must be composed manually in your main module:</p>

<pre>  package My::Script;
  use CLI::Simple qw(:roles);
  use Role::Tiny::With;
  use parent qw(CLI::Simple);
  with 'My::Script::Role::Init';
  caller or exit __PACKAGE__-&gt;main;
  1;
</pre>
<p><i>Note: A future version of </i><i>&quot;CLI::Simple&quot;</i><i> will support an</i> <i></i><i>&quot;extra_roles&quot;</i><i> key in the manifest to handle this automatically.</i></p> <h3>Activating Role-Based Architecture</h3>
<p>Add &quot;:roles&quot; to your &quot;use CLI::Simple&quot; statement:</p>

<pre>  use CLI::Simple qw(:roles);
</pre>
<p>This triggers manifest loading at compile time. The manifest is located using the fallback chain described above. Roles are composed into your class and the dispatch table is built before new() is called.</p> <h3>The Inherited <b>main()</b></h3>
<p>When using &quot;:roles&quot;, your class inherits main() from &quot;CLI::Simple&quot;. It reads the manifest, constructs the object with the manifest's options and dispatch table, and calls run():</p>

<pre>  caller or exit __PACKAGE__-&gt;main;
</pre>
<p>Override main() in your subclass only if you need to add behaviour that cannot be expressed in the manifest or init().</p> <h3>Distributing the Manifest</h3>
<p>Add the manifest to your distribution's share directory. &quot;CPAN::Maker&quot; users can add it &quot;extra-files&quot; in &quot;buildspec.yml&quot; so it is installed into the share directory:</p>

<pre>  extra-files:
    - share:
      - my-script.yml
</pre>
<p>During development the manifest is found via %INC. After installation it is found via File::ShareDir. No code changes required between the two environments. =head1 PHILOSOPHY AND DESIGN PRINCIPLES</p>
<p>&quot;CLI::Simple&quot; is intentionally minimalist. It provides just enough structure to build command-line tools with subcommands, option parsing, and help handling -- but without enforcing any particular framework or lifecycle.</p> <h3>Not a Framework</h3>
<p>This module is not App::Cmd, MooseX::Getopt, or a full application toolkit. Instead, it offers:</p>
<ul> <li>An object-oriented base class with a clean run() dispatcher</li> <li>Command-line parsing via &quot;Getopt::Long&quot;</li> <li>Built-in logging via &quot;Log::Log4perl&quot;</li> <li>Subclass hooks like init() for setup and validation</li> <li>Optional role-based architecture via YAML manifest for larger applications</li>
</ul>
<p>The philosophy is: provide just enough infrastructure, then get out of your way.</p> <h3>Validation, Defaults, and Configuration</h3>
<p>&quot;CLI::Simple&quot; does not impose a validation model. You may:</p>
<ul> <li>Use &quot;Getopt::Long&quot; features (e.g., type constraints, default values)</li> <li>Write your own validation logic in init()</li> <li>Throw exceptions, emit usage, or exit early at any point</li>
</ul>
<p>The lifecycle is explicit and under your control. You decide how much structure you want to add on top of it.</p> <h3>When to Use</h3>
<p>&quot;CLI::Simple&quot; is ideal for:</p>
<ul> <li>Internal tools and admin scripts</li> <li>Bootstrapped CLIs where you don't want a framework</li> <li>Users who want to subclass a clean, minimal interface</li> <li>Applications that have grown beyond a single module and benefit from role-based command composition</li>
</ul>
<p>For interactive CLI handling or complex command trees, consider App::Cmd or CLI::Framework.</p> <h3>The init-run Lifecycle</h3>
<ul> <li><b>Phase 0: Internal Commands</b> <p>Before anything else, &quot;CLI::Simple&quot; checks @ARGV for internal commands prefixed with &quot;-&quot;. If one is found it executes immediately and exits. See &quot;INTERNAL COMMANDS&quot;.</p> </li> <li><b>Phase 1: Manifest Loading</b> <p>For role-based applications using &quot;use CLI::Simple qw(:roles)&quot;, the YAML manifest is loaded at compile time during &quot;import&quot;. Roles are composed into the calling class and the dispatch table is built before new() is ever called. Single-module applications skip this phase entirely.</p> </li> <li><b>Phase 2: Initialization (</b><b>&quot;new&quot;</b><b> =</b> &quot;init&quot;)&gt; <p>The constructor parses command-line arguments via &quot;Getopt::Long&quot;, creates accessors for all options, and calls your init() method. Inside init(), your application has full access to the parsed options and arguments. This phase is the ideal hook for all final setup tasks, such as:</p> </li>
</ul> <ul> <li>Validating command-line arguments.</li> <li>Loading configuration files based on a &quot;--config&quot; option.</li> <li>Dynamically overriding the command (e..g, &quot;$self-&gt;command('new_default')&quot;).</li> <li>Performing any setup required <b>before</b> a command is run.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>Phase 3: Execution (</b><b>&quot;run&quot;</b><b>)</b> <p>Dispatches to the command method determined during initialization.</p> </dd>
</dl> <h3>&quot;opt-in&quot; Default Command</h3>
<p>By design, &quot;CLI::Simple&quot; <b>does not impose a default command</b>. This provides total flexibility for the application author:</p>
<ul> <li><b>You Can Set a Default:</b> If your application needs a default command (e.g., to run &quot;help&quot; when no command is given), you can set $AUTO_HELP, explicitly set the &quot;default&quot; command in the &quot;command&quot; hash you pass to the constructor or use command() to set one inside the init() method.</li> <li><b>You Can Have No Default:</b> If you do <b>not</b> set a default, run() will simply do nothing and return cleanly if no command is provided on the command line.</li>
</ul>
<p>This &quot;no default by default&quot; behavior is what enables a powerful &quot;setup-only&quot; execution mode. A user can run your script <i>without</i> specifying a command. This will:</p>
<dl> 
<dt>1. Run the entire new() / init() phase, performing all setup.</dt> 
 
<dt>2. Call run(), which will find no command and exit cleanly.</dt> 

</dl>
<p>This provides an ideal hook for applications that need to perform &quot;on-demand initialization&quot; (e.g., seeding a database, authenticating) by checking for a specific flag inside init(), without also triggering an unwanted command.</p>
<p>In role-based applications using a YAML manifest, a &quot;default&quot; command that aliases another command should map to the sub name directly rather than a role class:</p>

<pre>  commands:
    default: cmd_install
    install: My::Module::Role::Installer
</pre> <h3>$AUTO_HELP and $AUTO_DEFAULT</h3>
<p>Two package variables can be used to further control the lifecycle. By default, the framework provides no default command as explained in the sections above. Some scripters may want default behaviors that assume a command or provide usage if no command is provided.</p>
<dl> 
<dt>$AUTO_HELP</dt> 
<dd>Set the package variable $AUTO_HELP to a true value if you want &quot;CLI::Simple&quot; to provide help when no command is provided. <p>default: false</p> </dd> 
<dt>$AUTO_DEFAULT</dt> 
<dd>Set the package variable $AUTO_DEFAULT to a true value if you want &quot;CLI::Simple&quot; to automatically select a command if you have only 1 command defined and no command is provided on the command line. When true, it will prepend the single command name to the argument list, allowing any subsequent arguments to be correctly parsed as args for that command. <p>default: false</p> </dd> 
<dt>$PAGER</dt> 
<dd>Set the package variable $PAGER to a true value to route help output through IO::Pager when &quot;--help&quot; is invoked. When enabled, &quot;IO::Pager&quot; selects an appropriate pager (&quot;less&quot;, &quot;more&quot;, etc.) based on the &quot;PAGER&quot; environment variable, falling back to a sensible default. Set to false to suppress pager use and write help directly to STDOUT.  <pre>  use CLI::Simple qw($PAGER);
  $PAGER = 0;  # disable pager
    </pre> <p>default: true</p> <p>Note: IO::Pager must be installed for pager support. If it is not available, help output is written directly to STDOUT regardless of the value of $PAGER.</p> </dd>
</dl> <h2>CONSTANTS</h2>
<p>&quot;CLI::Simple&quot; does not define its own constants directly, but it is often used in conjunction with CLI::Simple::Constants, which provides a collection of exportable values commonly needed in command-line scripts.</p>
<p>These include:</p>
<ul> <li>Boolean flags like $TRUE, $FALSE, $SUCCESS, and $FAILURE</li> <li>Common character tokens such as $COLON, $DASH, $EQUALS_SIGN, etc.</li> <li>Log level names compatible with Log::Log4perl</li>
</ul>
<p>To use them in your script:</p>

<pre>  use CLI::Simple::Constants qw(:all);
</pre> <h2>ADDITIONAL NOTES</h2>
<ul> <li>All options are case insensitive</li> <li>See CLI::Simple::Utils to learn about additional utilities useful when writing scripts, including &quot;choose&quot;, &quot;slurp&quot;, and &quot;dmp&quot;.</li> <li>%INTERNAL_COMMANDS is a package variable - subclasses can add their own internal commands by pushing entries into the hash before calling new().</li>
</ul> <h2>CUSTOMIZING HELP OUTPUT</h2> <h3>&quot;help_sections&quot;</h3>
<p>By default &quot;CLI::Simple&quot; passes a standard set of POD section names to Pod::Usage when rendering help output:</p>

<pre>  SYNOPSIS DESCRIPTION/Commands DESCRIPTION/Options OPTIONS USAGE
</pre>
<p>You can override this by setting &quot;help_sections&quot; on the object before or after construction:</p>

<pre>  my $cli = MyApp-&gt;new( ... );
  $cli-&gt;set_help_sections( [qw( SYNOPSIS OPTIONS )] );
</pre>
<p>Or by overriding in &quot;init&quot;:</p>

<pre>  sub init {
    my ($self) = @_;
    $self-&gt;set_help_sections( [qw( SYNOPSIS OPTIONS EXAMPLES )] );
    return $self-&gt;SUPER::init;
  }
</pre>
<p>Section names follow Pod::Usage conventions. Subsections are specified with a &quot;/&quot; separator, e.g. &quot;DESCRIPTION/Commands&quot; renders only the &quot;Commands&quot; subsection under &quot;=head1 DESCRIPTION&quot;.</p> <h2>INTERNAL COMMANDS</h2>
<p>&quot;CLI::Simple&quot; reserves command names beginning with &quot;-&quot; for its own use. These commands are intercepted before option parsing begins and execute immediately, bypassing the normal lifecycle entirely. See &quot;The init-run Lifecycle&quot;.</p>
<p>Internal commands are dispatched via the %INTERNAL_COMMANDS package variable:</p>

<pre>  our %INTERNAL_COMMANDS = (
    '-generate-completion' =&gt; \&amp;_cmd_generate_completion,
    '-dump-spec'           =&gt; \&amp;_cmd_dump_spec,
    '-scaffold'            =&gt; \&amp;_cmd_scaffold,
    '-migrate'             =&gt; \&amp;_cmd_migrate,
  );
</pre>
<p>Subclasses can add their own internal commands by extending the hash before new() is called:</p>

<pre>  our %INTERNAL_COMMANDS = (
    %CLI::Simple::INTERNAL_COMMANDS,
    '-my-command' =&gt; \&amp;_cmd_my_command,
  );
</pre> <h3>-generate-completion</h3>
<p>Generates a bash completion script for the script's commands and options, derived from the live object state. Bash completions are a feature that allows the shell to automatically finish commands, file paths, and options when you press the Tab key.</p>

<pre>  my-script -generate-completion &gt; \
    ~/.local/share/bash-completion/completions/my-script
</pre>
<p>After generating the bash completion script, source it in your current shell to test:</p>

<pre>  source ~/.local/share/bash-completion/completions/my-script
</pre>
<p>Test by typing your script name followed by a space and pressing Tab. You should see the available commands. To verify option completion, type &quot;--&quot; and press Tab.</p>
<p>To make completions permanent, most systems automatically source files placed in &quot;~/.local/share/bash-completion/completions/&quot; when &quot;bash-completion&quot; 2.x is installed. If your system does not pick them up automatically, add the following to your &quot;~/.bashrc&quot;:</p>

<pre>  source ~/.local/share/bash-completion/completions/my-script
</pre>
<p>Alternatively, place the generated file in the system-wide completion directory (requires root):</p>

<pre>  my-script -generate-completion &gt; \
    /etc/bash_completion.d/my-script
</pre>
<p>The script name is taken from the first argument if provided, then &quot;MODULINO_WRAPPER&quot; if set, then inferred from the module name. If the inferred name cannot be found in &quot;PATH&quot;, a warning is issued but the completion script is still generated.</p>
<p><i>Note: If you created the modulino with the supplied</i> <i></i><i>&quot;create-modulino&quot;</i><i> tool </i><i>&quot;MODULINO_WRAPPER&quot;</i><i> is already set inside the</i> <i>bash script that invokes the modulino.</i></p>
<dl> 
<dt>Case 1: Your modulino wrapper and module name are aligned</dt> 
<dd>The modulino script &quot;my-modulino&quot; refers to My::Modulino  <pre>  my-modulino -generate-completion
    </pre> </dd> 
<dt>Case 2: Your modulino wrapper was created using &quot;create-modulino&quot;</dt> 
<dd>The modulino script &quot;my-alias&quot; refers to My::Modulino. They are not aligned however &quot;MODULINO_WRAPPER&quot; is set by the bash wrapper.  <pre> my-alias -generate-completion
    </pre> </dd> 
<dt>Case 3: Your modulino is an alias not created by &quot;create-modulino&quot;</dt> 
<dd>The script name &quot;my-alias&quot; is not aligned with your module name &quot;My::Module&quot; and your modulino wrapper does not set &quot;MODULINO_WRAPPER&quot;. The &quot;-generate-completion&quot; script called by your custom wrapper most likely only resolves the program name as the path to your Perl module:  <pre> path-to-modules/My/Module.pm
    </pre> <p>...in this case you need to supply the alias name or set &quot;MODULINO_WRAPPER&quot; in the environment.</p>  <pre> my-alias -generate-completion my-alias
    </pre> </dd>
</dl> <h3>-dump-spec</h3>
<p>Introspects the running modulino and writes a YAML manifest to the current directory. The filename is derived from the module name by convention.</p>

<pre>  my-script -dump-spec           # sub names - baby step toward roles
  my-script -dump-spec roles     # role class names - full commitment
</pre>
<p>Without the &quot;roles&quot; argument, commands map to their existing sub names so the manifest can be used immediately without moving any code. With &quot;roles&quot;, commands map to derived role class names suitable for use with &quot;-scaffold&quot;.</p>
<p>Alias commands - those whose coderef resolves to a sub name that does not match the command key - are always written as sub names regardless of mode.</p> <h3>-scaffold</h3>
<p>Generates a role-based project tarball from the running modulino or from an explicit spec file. The tarball contains role stubs, a slimmed main module with extracted POD, a &quot;project.mk&quot; with inter-module dependencies, and the YAML manifest.</p>

<pre>  my-script -scaffold                        # introspect live module
  cli-simple -scaffold my-script.yml         # scaffold from spec file
</pre>
<p>The tarball is named &quot;my-script-roles.tar.gz&quot; by convention (the lower case snake cased version of the class name). The name is used to infer the class name. If your filename is different than the classes you want to scaffold, you will need to edit the files.</p>
<p>Feed the tarball to CPAN::Maker::Bootstrapper via the &quot;import-scaffold&quot; command to produce a complete buildable CPAN distribution.</p> <h3>-migrate</h3>
<p>Combines &quot;-dump-spec roles&quot; and &quot;-scaffold&quot; in a single step.</p>

<pre>  my-script -migrate
</pre>
<p>Writes the YAML manifest then generates the role-based tarball. Use this when you are ready for a full migration and do not need to inspect or edit the manifest first. If you want to review or adjust the manifest before scaffolding, run &quot;-dump-spec&quot; and &quot;-scaffold&quot; separately.</p> <h2>METHODS AND SUBROUTINES</h2> <h3>new</h3>
<pre>  new( args )
</pre>
<p>Instantiates a new &quot;CLI::Simple&quot; instance, parses options, optionally initializes logging, and makes options available via dynamically generated accessors.</p>
<p><i>Note: The </i><i>new()</i><i> constructor uses Getopt::Long's </i><i>&quot;GetOptions&quot;</i><i>,</i> <i>which directly modifies </i><i>@ARGV</i><i> by removing any recognized</i> <i>options. The remaining elements of </i><i>@ARGV</i><i> are treated as the command</i> <i>name and its arguments.</i></p>
<p>&quot;args&quot; is a hash or hash reference containing the following keys:</p>
<ul> <li>abbreviations <p>A boolean that determines whether abbreviated command names are allowed.</p> <p>When true, the run() method will treat the provided command as a prefix and compare it to the keys in the command hash. If exactly one match is found, it will be used. If more than one match is found, or if no match is found, run() will throw an exception.</p> <p>This allows for convenient shorthand like:</p>  <pre>  mytool disable-sched    # expands to 'disable-scheduled-task'
    </pre> <p>default: false</p> </li> <li>commands (required) <p>A hash mapping command names to either a subroutine reference or an array reference.</p> <p>If an array reference is used, the first element must be a subroutine reference and the second should be a valid log level. (See &quot;Per Command Log Levels&quot;.)</p> <p>Example:</p>  <pre>  {
    send          =&gt; \&amp;send_message,
    receive       =&gt; \&amp;receive_message,
    list_messages =&gt; [ \&amp;list_messages, 'error' ],
  }
    </pre> <p>If your script does not use command names, you may set a &quot;default&quot; key to the subroutine or method to run:</p>  <pre>  { default =&gt; \&amp;main }
    </pre> <p>If no default is provided, the behavior is controlled by the $AUTO_DEFAULT and $AUTO_HELP package variables.</p> <p>Setting $AUTO_DEFAULT to true when your &quot;commands&quot; hash contains only a single command, will cause that command to be run automatically when no command name is given on the command line. This allows you to treat the program like a single-command tool, where arguments can be passed directly without explicitly naming the command.</p> </li> <li>default_options (optional) <p>A hash reference providing default values for options. These values apply if the corresponding option is not given on the command line.</p> </li> <li>extra_options (optional) <p>An array reference of names for additional accessors you want to create, even if they are not part of &quot;option_specs&quot;.</p> <p>Example:</p>  <pre>  extra_options =&gt; [ qw(foo bar baz) ]
    </pre> </li> <li>option_specs (optional) <p>An array reference of option specifications, as accepted by Getopt::Long. These define the command-line options your program recognizes.</p> </li> <li>validate_command <p>Normally, &quot;CLI::Simple&quot; will validate the command and throw an exception if the command has not been registered. You can prevent this behavior by setting this attribute to a non-true value.</p> <p>Typically you might use this to allow a script to assume a default command and allow arguments. For example suppose you have a script &quot;foo&quot; with a command &quot;get&quot; with arguments:</p>  <pre>  foo get something
    </pre> <p>...but want to allow users to also do:</p>  <pre>  foo something
    </pre> <p>To do this you should follow this recipe:</p>  <pre>  sub init {
    my ($self) = @__;
    my @args = $self-&gt;get_args;
    if ( ! @args ) {
      $self-&gt;command_args($self-&gt;command()); # set the args to the command
      $self-&gt;command('get'); # set the command to your default
    }
    else {
      die &quot;ERROR: unknown command\n&quot;
        if !$self-&gt;commands-&gt;{$self-&gt;command}; # validate the command
    }
    ...
    return;
  }
    </pre> <p><i>NOTE: This only works if your commands have a deterministic number</i> <i>of arguments. For example you might always require at least 1</i> <i>argument. If you have no arguments as in the above recipe you would</i> <i>assume command is the argument to your default command.</i></p> </li>
</ul> <h3>command</h3>
<pre> command
 command(command)
</pre>
<p>Get or sets the command to execute. Usually this is the first argument on the command line after all options have been parsed. There are times when you might want to override the argument. You can pass a new command that will be executed when you call the run() method.</p> <h3>command_args</h3>
<pre> my $args = $self-&gt;command_args();
</pre>
<p>Get or sets the argument list. Similar to &quot;get_args&quot; when no arguments are passed except it returns an array reference.</p>
<p>To replace or add to the argument list, pass an array or list.</p>

<pre>  my $args = $self-&gt;command_args;
  $self-&gt;command_args(@{$args}, 'foo');
</pre> <h3>commands (required)</h3>
<pre> commands
 commands(command, handler)
</pre>
<p>Returns the hash you passed in the constructor as &quot;commands&quot; or can be used to insert a new command into the &quot;commands&quot; hash. &quot;handler&quot; should be a code reference.</p>

<pre> commands(foo =&gt; sub { return 'foo' });
</pre> <h3>main</h3>
<pre>  __PACKAGE__-&gt;main;
</pre>
<p>For role-based applications, &quot;main&quot; is inherited from &quot;CLI::Simple&quot; and reads the YAML manifest loaded during &quot;import&quot;. It constructs the object with the manifest's options, default options, extra options, and dispatch table, then calls run().</p>
<p>In a role-based modulino the entire &quot;main&quot; sub reduces to:</p>

<pre>  caller or exit __PACKAGE__-&gt;main;
</pre>
<p>For single-module applications, override &quot;main&quot; in your subclass as usual.</p> <h3>run</h3>
<p>Execute the script with the given options, commands and arguments. The &quot;run&quot; method interprets the command line and passes control to your command subroutines. Your subroutines should return a 0 for success and a non-zero value for failure. This error code is passed to the shell as the script return code.</p> <h3>get_args</h3>
<p>Return the arguments that follow the command.</p>

<pre>  get_args(NAME, ... )     # with names
  get_args()               # raw positional args
</pre>
<p><i>With names</i></p>
<dl> 
<dt>In scalar context, returns a hash reference mapping each NAME to the corresponding positional argument.</dt> 
 
<dt>In list context, returns a flat list of &quot;(name =&quot; value)&gt; pairs.</dt> 

</dl>
<p>Example:</p>

<pre>  sub send_message {
    my ($self) = @_;
    my %args = $self-&gt;get_args(qw(message email));
    _send_message($args{message}, $args{email});
  }
</pre>
<p>When you call &quot;get_args&quot; with a list of names, values are assigned in order: the first name gets the first argument, the second name gets the second argument, and so on. If you only want specific positions, you may use &quot;undef&quot; as a placeholder:</p>

<pre>  my %args = $self-&gt;get_args('message', undef, 'cc');  # args 1 and 3
</pre>
<p>If there are fewer positional arguments than names, the remaining names are set to &quot;undef&quot;. Extra positional arguments (beyond the provided names) are ignored.</p>
<p><i>With no names</i></p>
<dl> 
<dt>In scalar context returns an array reference containing the command's positional arguments.</dt> 
 
<dt>In list context returns a list containing the command's positional arguments.</dt> 

</dl> <h3>init</h3>
<p>If you define your own init() method, it will be called by the constructor. Use this method to perform any actions you require before you execute the run() method.</p> <h2>USING PACKAGE VARIABLES</h2>
<p>You can pass the necessary parameter required to implement your command line scripts in the constructor or some people prefer to see them clearly defined in the code. Accordingly, you can use package variables with the same name as the constructor arguments (in upper case).</p>

<pre> our $OPTION_SPECS = [
   qw(
     help|h
     log-level=s|L
     debug|d
   )
 ];
 our $COMMANDS = {
   foo =&gt; \&amp;foo,
   bar =&gt; \&amp;bar,
 };
</pre>
<p>Subclasses can also extend the built-in internal commands by adding entries to %INTERNAL_COMMANDS:</p>

<pre>  our %INTERNAL_COMMANDS = (
    %CLI::Simple::INTERNAL_COMMANDS,
    '-my-command' =&gt; \&amp;_cmd_my_command,
  );
</pre> <h2>COMMAND LINE OPTIONS</h2>
<p>Command-line options are defined using Getopt::Long-style specifications. You pass these into the constructor via the &quot;option_specs&quot; parameter:</p>

<pre>  my $cli = CLI::Simple-&gt;new(
    option_specs =&gt; [ qw( help|h foo-bar=s log-level=s ) ]
  );
</pre>
<p>In your command subroutines, you can access these values using automatically generated getter methods:</p>

<pre>  $cli-&gt;get_foo();
  $cli-&gt;get_log_level();
</pre>
<p>Option names that contain dashes (&quot;-&quot;) are automatically converted to snake_case for the accessor methods. For example:</p>

<pre>  option_specs =&gt; [ 'foo-bar=s' ]
</pre>
<p>...results in:</p>

<pre>  $cli-&gt;get_foo_bar();
</pre> <h3>set_args</h3>
<p>Resets the positional arguments.</p>

<pre> $self-&gt;set_args(qw(foo 1));
</pre>
<p>This method overrides the positional arguments originally passed to the script. You can achieve the same behavior by calling the &quot;get_args&quot; in scalar context and modifying the reference.</p>

<pre> my $args = $self-&gt;get_args;
 $args-&gt;[1] = '2';
</pre>
<p>Use this technique when you want don't want to alter the entire set of arguments.</p> <h2>COMMAND ARGUMENTS</h2>
<p>If your commands accept positional arguments, you can retrieve them using the &quot;get_args&quot; method.</p>
<p>You may optionally provide a list of argument names, in which case the arguments will be returned as a hash (or hashref in scalar context) with named values.</p>
<p>Example:</p>

<pre>  sub send_message {
    my ($self) = @_;
    my %args = $self-&gt;get_args(qw(phone_number message));
    send_sms_message($args{phone_number}, $args{message});
  }
</pre>
<p>If you call get_args() without any argument names, it simply returns all remaining arguments as a list:</p>

<pre>  my ($phone_number, $message) = $self-&gt;get_args;
</pre>
<p><i>Note: When called with names, </i><i>&quot;get_args&quot;</i><i> returns a hash in list</i> <i>context and a hash reference in scalar context.</i></p> <h2>CUSTOM ERROR HANDLER</h2>
<p>By default, &quot;CLI::Simple&quot; will exit if &quot;GetOptions&quot; returns a false value, indicating an error while parsing options. You can override this behavior in one of two ways:</p>
<ul> <li>Set $CLI::Simple::GETOPT_EXIT_ON_ERROR to a false value. <p>This disables automatic exiting and lets your program decide what to do after an option-parsing failure.</p> </li> <li>Provide an &quot;error_handler&quot; callback in the constructor.  <pre>  my $cli = CLI::Simple-&gt;new(
    commands        =&gt; \%commands,
    default_options =&gt; \%default_options,
    extra_options   =&gt; \@extra_options,
    option_specs    =&gt; \@option_specs,
    abbreviations   =&gt; $TRUE,
    error_handler   =&gt; sub {
      my ($msg) = @_;
      print {*STDERR} $msg;
      return $TRUE;   # continue processing
    },
  );
    </pre> <p>The error handler is called with the error message from &quot;GetOptions&quot;. It must return a boolean: a true value allows processing to continue, while a false value causes &quot;CLI::Simple&quot; to exit immediately.</p> </li>
</ul> <h2>SETTING DEFAULT VALUES FOR OPTIONS</h2>
<p>To assign default values to your options, pass a hash reference as the &quot;default_options&quot; argument to the constructor. These values will be used unless explicitly overridden by the user on the command line.</p>
<p>Example:</p>

<pre>  my $cli = CLI::Simple-&gt;new(
    default_options =&gt; { foo =&gt; 'bar' },
    option_specs    =&gt; [ qw(foo=s bar=s) ],
    commands        =&gt; {
      foo =&gt; \&amp;foo,
      bar =&gt; \&amp;bar,
    },
  );
</pre>
<p>Defaulted options are accessible through their corresponding getter methods, just like options set via the command line.</p> <h2>ADDING USAGE TO YOUR SCRIPTS</h2>
<p>To provide built-in usage/help output, include a &quot;=head1 USAGE&quot; section in your script's POD:</p>

<pre>  =head1 USAGE
    usage: myscript [options] command args
    Options
    -------
    --help, -h      Display help
    ...
</pre>
<p>If the user supplies the command &quot;help&quot;, or the &quot;--help&quot; option, &quot;CLI::Simple&quot; will display this section automatically:</p>

<pre>  perl myscript.pm --help
  perl myscript.pm help
</pre> <h3>Custom <b>help()</b> Method</h3>
<p>If you need full control over the help output, you can define a custom &quot;help&quot; method and assign it as a command:</p>

<pre>  commands =&gt; {
    help =&gt; \&amp;help,
    ...
  }
</pre>
<p>This is useful if your module follows the modulino pattern and you want to present usage information that differs from the embedded POD. Without a custom handler, &quot;CLI::Simple&quot; defaults to displaying the &quot;USAGE&quot; POD section.</p> <h2>ADDING ADDITIONAL SETTERS</h2>
<p>All command-line options are automatically available through getter methods named &quot;get_*&quot;.</p>
<p>If you need to create additional accessors (getters and setters) for values that are not derived from the command line, use the &quot;extra_options&quot; parameter.</p>
<p>This is useful for passing runtime configuration or computed values throughout your application.</p>
<p>Example:</p>

<pre>  my $cli = CLI::Simple-&gt;new(
    default_options =&gt; { foo =&gt; 'bar' },
    option_specs    =&gt; [ qw(foo=s bar=s) ],
    extra_options   =&gt; [ qw(biz buz baz) ],
    commands        =&gt; {
      foo =&gt; \&amp;foo,
      bar =&gt; \&amp;bar,
    },
  );
</pre>
<p>This will generate &quot;get_biz&quot;, &quot;set_biz&quot;, &quot;get_buz&quot;, etc., for internal use.</p> <h2>LOGGING</h2>
<p>&quot;CLI::Simple&quot; integrates with Log::Log4perl to provide structured logging for your scripts.</p>
<p>To enable logging, call the class method use_log4perl() in your module or script:</p>

<pre>  __PACKAGE__-&gt;use_log4perl(
    level  =&gt; 'info',
    config =&gt; $log4perl_config_string
  );
</pre>
<p>If you do not explicitly include a &quot;log-level&quot; option in your &quot;option_specs&quot;, CLI::Simple will automatically add one for you.</p>
<p>Once enabled, you can access the logger instance via:</p>

<pre>  my $logger = $self-&gt;get_logger;
</pre>
<p>This logger supports the standard Log4perl methods like &quot;info&quot;, &quot;debug&quot;, &quot;warn&quot;, etc.</p> <h3>Per Command Log Levels</h3>
<p>Some commands may require more verbose logging than others. For example, certain commands might perform complex actions that benefit from detailed logs, while others are designed solely to produce clean, structured output.</p>
<p>To assign a custom log level to a command, use an array reference as the value for that command in the commands hash passed to the constructor.</p>
<p>The array reference should contain at least two elements:</p>
<dl> 
<dt>A code reference to the command subroutine</dt> 
 
<dt>A log level string: one of 'trace', 'debug', 'info', 'warn', 'error', or 'fatal'</dt> 

</dl>
<p>Example:</p>

<pre>  CLI::Simple-&gt;new(
    option_specs    =&gt; [qw( help format=s )],
    default_options =&gt; { format =&gt; 'json' },  # set some defaults
    extra_options   =&gt; [qw( content )],       # non-option, setter/getter
    commands        =&gt; {
      execute =&gt; \&amp;execute,
      list    =&gt; [ \&amp;list, 'error' ],
    }
  )-&gt;run;
</pre>
<p><i>TIP: add other elements to the array for your command to process.</i></p>
<p><i>Note: Per-command log levels are not currently supported in the YAML</i> <i>manifest. Define them programmatically by overriding </i><i>main()</i><i> if needed.</i></p> <h2>FAQ</h2>
<ul> <li>How do I execute startup code before my command runs? <p>Implement an init() method in your class. The new() constructor will invoke this method before returning and before run() is executed.</p> <p>Your init() method will have access to all options and arguments. Logging will also be initialized, so you can use get_logger() to emit messages.</p> </li> <li>Do I need to implement commands? <p>No. If your script doesn't support multiple commands, you can specify a &quot;default&quot; key instead:</p>  <pre>  commands =&gt; { default =&gt; \&amp;main }
    </pre> </li> <li>Must I subclass &quot;CLI::Simple&quot;? <p>No. You can use it procedurally or functionally.</p> </li> <li>How do I turn my class into a script? <p>Use the modulino pattern: create a class that checks whether it is being invoked directly:</p>  <pre>  package MyScript;
  caller or __PACKAGE__-&gt;main();
  sub main {
    ...
  }
    </pre> <p>This lets the file be used as both a module and an executable script.</p> </li> <li>How do I migrate an existing script to role-based architecture? <p>Run the built-in &quot;-dump-spec&quot; command to generate a YAML manifest from your existing script, then &quot;-scaffold&quot; to generate role stubs:</p>  <pre>  my-script -dump-spec        # generates my-script.yml
  my-script -scaffold         # generates my-script-roles.tar.gz
    </pre> <p>See &quot;ROLE-BASED ARCHITECTURE&quot; for the full migration workflow.</p> </li> <li>How do I start a new role-based project from scratch? <p>Write a YAML manifest and use the &quot;cli-simple&quot; wrapper to scaffold it:</p>  <pre>  cli-simple -scaffold my-script.yml
    </pre> <p>See &quot;ROLE-BASED ARCHITECTURE&quot; for the manifest format.</p> </li> <li>How do I enable bash completion for my script? <p>Your script must be invoked via a bash modulino wrapper with &quot;MODULINO_WRAPPER&quot; set. Then run:</p>  <pre>  my-script -generate-completion &gt; \
    ~/.local/share/bash-completion/completions/my-script
    </pre> <p>Wrappers generated by CPAN::Maker::Bootstrapper set &quot;MODULINO_WRAPPER&quot; automatically.</p> </li> <li>How do I add my own internal commands? <p>Add entries to %INTERNAL_COMMANDS before calling new():</p>  <pre>  our %INTERNAL_COMMANDS = (
    %CLI::Simple::INTERNAL_COMMANDS,
    '-my-command' =&gt; \&amp;_cmd_my_command,
  );
    </pre> </li>
</ul> <h2>ALIASING OPTIONS AND COMMANDS</h2>
<p>&quot;CLI::Simple&quot; lets you define short, human-friendly aliases for both option names and command names. Use the &quot;alias&quot; parameter to &quot;new():&quot;</p>

<pre>  my $app = CLI::Simple-&gt;new(
    option_specs    =&gt; [ qw(config=s verbose!) ],
    commands        =&gt; { list =&gt; \&amp;list, execute =&gt; \&amp;execute },
    alias =&gt; {
      options  =&gt; { cfg =&gt; 'config', v =&gt; 'verbose' },
      commands =&gt; { ls  =&gt; 'list'   }
    },
  );
</pre> <h3>How option aliases work</h3>
<ul> <li>Spec tail is copied automatically <p>You only name the canonical option in &quot;option_specs&quot;. For each alias, &quot;CLI::Simple&quot; finds the canonical option's spec tail (for example &quot;=s&quot;, &quot;:i&quot;, &quot;!&quot;, &quot;+&quot;) and appends it to the alias. In the example above, &quot;cfg&quot; behaves as if you had written &quot;cfg=s&quot;, and &quot;v&quot; behaves as if you had written &quot;v!&quot;.</p> <p><i>Note: If your option includes a one-letter short-cut and the alias</i> <i>does not start with the same letter it will not be automatically</i> <i>enabled as a short-cut.</i></p> </li> <li>Accessors are created for both names <p>Accessors are generated from all option names (canonical and aliases), with '-' normalized to '_'. In the example, both get_config() and get_cfg() are available.</p> </li> <li>Values are mirrored after parsing <p>After option parsing and normalization, values are mirrored so either name can be used consistently. If both the canonical name and its alias are provided on the command line, the alias wins and becomes the final value for both names.</p> </li> <li>No duplicate injection <p>If the alias already exists in &quot;option_specs&quot;, it will not be injected again; value mirroring still occurs.</p> </li> <li>Errors are explicit <p>If an alias points at a canonical option that does not exist, &quot;CLI::Simple&quot; croaks with a clear error.</p> </li> <li>Case sensitivity <p>&quot;Getopt::Long&quot; is used with &quot;:config no_ignore_case&quot;, so option names (and therefore aliases) are case sensitive by default.</p> </li>
</ul> <h3>How command aliases work</h3>
<ul> <li>Simple mapping <p>Provide &quot;alias =&quot; { commands =&gt; { alias =&gt; canonical } }&gt; to map an alias to an existing command. In the example, &quot;ls&quot; dispatches to the &quot;list&quot; command.</p> </li> <li>Applied before abbreviations <p>Aliases are installed before command abbreviation resolution. If you enable abbreviations, they apply to the full set of command names, including any aliases.</p> </li> <li>Errors are explicit <p>If an alias points at a command that does not exist, &quot;CLI::Simple&quot; croaks with a clear error.</p> </li>
</ul> <h3>Usage examples</h3>
<pre>  # Using an option alias
  script.pl --cfg app.json execute
  # Using a command alias
  script.pl ls
</pre>
<p>After parsing, both get_config() and get_cfg() will return the same value. If the user passes both &quot;--config&quot; and &quot;--cfg&quot;, the value from &quot;--cfg&quot; (the alias) is used.</p>
<p><i>Note: In role-based applications using a YAML manifest, command</i> <i>aliases are expressed by mapping the alias command directly to the</i> <i>target sub name rather than a role class. See &quot;ROLE-BASED ARCHITECTURE&quot;.</i></p> <h3>Recommendations</h3>
<ul> <li>Keep the canonical spec single-named <p>Define a single canonical name in &quot;option_specs&quot; and add other spellings via &quot;alias&quot;. Avoid multi-name specs like &quot;config|cfg=s&quot;; use &quot;alias&quot; instead.</p> </li> <li>Document your precedence <p>If you prefer the alias name to win when both are supplied, enforce that in your application or adjust the mirroring order. By default, the canonical name wins.</p> </li>
</ul> <h2>ERRORS/EXIT CODES</h2>
<p>When you execute the run() method it passes control to the method that implements the command specified on the command line. Your method is expected to return 0 for success or an error code that you can pass to the shell on exit.</p>

<pre>  exit CLI::Simple-&gt;new(commands =&gt; { foo =&gt; \&amp;cmd_foo })-&gt;run();
</pre> <h3>Exit Codes</h3>
<p>&quot;CLI::Simple&quot; uses conventional exit codes so that calling scripts can distinguish between normal completion and error conditions.</p>
<ul> <li>'0' <p>Successful completion of a command (&quot;SUCCESS&quot;).</p> </li> <li>'1' <p>General usage error, such as &quot;--help&quot; display via &quot;pod2usage&quot;, or an invalid command line (&quot;FAILURE&quot;).</p> </li> <li>'2' <p>Option parsing failure, such as an unrecognized option or invalid argument (also reported as &quot;FAILURE&quot;).</p> </li> <li>Any other code <p>If a user-supplied command callback explicitly calls exit() or returns a numeric value other than 0 - 2, that code is passed through unchanged to the shell. This allows application-specific exit codes.</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See &lt;https://dev.perl.org/licenses/&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>Getopt::Long, CLI::Simple::Constants, CLI::Simple::Utils, Pod::Usage, App::Cmd, CLI::Framework, Role::Tiny, CPAN::Maker::Bootstrapper</p> <h2>AUTHOR</h2>
<p>Rob Lauer - &lt;rlauer@treasurersbriefcase.com&gt;</p>
