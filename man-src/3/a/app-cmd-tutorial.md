---
title: "App::Cmd::Tutorial(3)"
name: "app-cmd-tutorial"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-tutorial/"
description: "App::Cmd::Tutorial – getting started with App::Cmd"
---

<p>App::Cmd::Tutorial – getting started with App::Cmd</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>DESCRIPTION</h2>
<p>App::Cmd is a set of tools designed to make it simple to write sophisticated command line programs. It handles commands with multiple subcommands, generates usage text, validates options, and lets you write your program as easy-to-test classes.</p>
<p>An App::Cmd-based application is made up of three main parts: the script, the application class, and the command classes.</p> <h3>The Script</h3>
<p>The script is the actual executable file run at the command line. It can generally consist of just a few lines:</p>

<pre>  #!/usr/bin/perl
  use YourApp;
  YourApp-&gt;run;
</pre> <h3>The Application Class</h3>
<p>All the work of argument parsing, validation, and dispatch is taken care of by your application class. The application class can also be pretty simple, and might look like this:</p>

<pre>  package YourApp;
  use App::Cmd::Setup -app;
  1;
</pre>
<p>When a new application instance is created, it loads all of the command classes it can find, looking for modules under the Command namespace under its own name. In the above snippet, for example, YourApp will look for any module with a name starting with &quot;YourApp::Command::&quot;.</p> <h3>The Command Classes</h3>
<p>We can set up a simple command class like this:</p>

<pre>  # ABSTRACT: set up YourApp
  package YourApp::Command::initialize;
  use YourApp -command;
  1;
</pre>
<p>Now, a user can run this command, but he'll get an error:</p>

<pre>  $ yourcmd initialize
  YourApp::Command::initialize does not implement mandatory method 'execute'
</pre>
<p>Oops! This dies because we haven't told the command class what it should do when executed. This is easy, we just add some code:</p>

<pre>  sub execute {
    my ($self, $opt, $args) = @_;
    print &quot;Everything has been initialized.  (Not really.)\n&quot;;
  }
</pre>
<p>Now it works:</p>

<pre>  $ yourcmd initialize
  Everything has been initialized.  (Not really.)
</pre> <h3>Default Commands</h3>
<p>By default applications made with App::Cmd know two commands: &quot;commands&quot; and &quot;help&quot;.</p>
<dl> 
<dt>commands</dt> 
<dd>lists available commands.  <pre>  $yourcmd commands
  Available commands:
    commands: list the application's commands
        help: display a command's help screen
        init: set up YourApp
    </pre> <p>Note that by default the commands receive a description from the &quot;# ABSTRACT&quot; comment in the respective command's module, or from the &quot;=head1 NAME&quot; Pod section.</p> </dd> 
<dt>help</dt> 
<dd>allows one to query for details on command's specifics.  <pre>  $yourcmd help initialize
   yourcmd initialize [-z] [long options...]
          -z --zero        ignore zeros
    </pre> <p>Of course, it's possible to disable or change the default commands, see App::Cmd.</p> </dd>
</dl> <h3>Arguments and Options</h3>
<p>In this example</p>

<pre>  $ yourcmd reset -zB --new-seed xyzzy foo.db bar.db
</pre>
<p>&quot;-zB&quot; and &quot;--new-seed xyzzy&quot; are &quot;options&quot; and &quot;foo.db&quot; and &quot;bar.db&quot; are &quot;arguments.&quot;</p>
<p>With a properly configured command class, the above invocation results in nicely formatted data:</p>

<pre>  $opt = {
    zero      =&gt; 1,
    no_backup =&gt; 1, #default value
    new_seed  =&gt; 'xyzzy',
  };
  $args = [ qw(foo.db bar.db) ];
</pre>
<p>Arguments are processed by Getopt::Long::Descriptive (GLD). To customize its argument processing, a command class can implement a few methods: &quot;usage_desc&quot; provides the usage format string; &quot;opt_spec&quot; provides the option specification list; &quot;validate_args&quot; is run after Getopt::Long::Descriptive, and is meant to validate the $args, which GLD ignores. See Getopt::Long for format specifications.</p>
<p>The first two methods provide configuration passed to GLD's &quot;describe_options&quot; routine. To improve our command class, we might add the following code:</p>

<pre>  sub usage_desc { &quot;yourcmd %o [dbfile ...]&quot; }
  sub opt_spec {
    return (
      [ &quot;skip-refs|R&quot;,  &quot;skip reference checks during init&quot;, ],
      [ &quot;values|v=s@&quot;,  &quot;starting values&quot;, { default =&gt; [ 0, 1, 3 ] } ],
    );
  }
  sub validate_args {
    my ($self, $opt, $args) = @_;
    # we need at least one argument beyond the options; die with that message
    # and the complete &quot;usage&quot; text describing switches, etc
    $self-&gt;usage_error(&quot;too few arguments&quot;) unless @$args;
  }
</pre> <h3>Global Options</h3>
<p>There are several ways of making options available everywhere (globally). This recipe makes local options accessible in all commands.</p>
<p>To add a &quot;--help&quot; option to all your commands create a base class like:</p>

<pre>  package MyApp::Command;
  use App::Cmd::Setup -command;
  sub opt_spec {
    my ( $class, $app ) = @_;
    return (
      [ 'help' =&gt; &quot;this usage screen&quot; ],
      $class-&gt;options($app),
    )
  }
  sub validate_args {
    my ( $self, $opt, $args ) = @_;
    if ( $opt-&gt;{help} ) {
      my ($command) = $self-&gt;command_names;
      $self-&gt;app-&gt;execute_command(
        $self-&gt;app-&gt;prepare_command(&quot;help&quot;, $command)
      );
      exit;
    }
    $self-&gt;validate( $opt, $args );
  }
</pre>
<p>Where &quot;options&quot; and &quot;validate&quot; are &quot;inner&quot; methods which your command subclasses implement to provide command-specific options and validation.</p>
<p>Note: this is a new file, previously not mentioned in this tutorial and this tip does not recommend the use of global_opt_spec which offers an alternative way of specifying global options.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>TIPS</h2>
<ul> <li>Delay using large modules using Class::Load, Module::Runtime or &quot;require&quot; in your commands to save memory and make startup faster. Since only one of these commands will be run anyway, there's no need to preload the requirements for all of them.</li> <li>Add a &quot;description&quot; method to your commands for more verbose output from the built-in help command.  <pre>  sub description {
    return &quot;The initialize command prepares ...&quot;;
  }
    </pre> </li> <li>To let your users configure default values for options, put a sub like  <pre>  sub config {
    my $app = shift;
    $app-&gt;{config} ||= TheLovelyConfigModule-&gt;load_config_file();
  }
    </pre> <p>in your main app file, and then do something like:</p>  <pre>  package YourApp;
  sub opt_spec {
    my ( $class, $app ) = @_;
    my ( $name ) = $class-&gt;command_names;
    return (
      [ 'blort=s' =&gt; &quot;That special option&quot;,
        { default =&gt; $app-&gt;config-&gt;{$name}{blort} || $fallback_default },
      ],
    );
  }
    </pre> <p>Or better yet, put this logic in a superclass and process the return value from an &quot;inner&quot; method:</p>  <pre>  package YourApp::Command;
  sub opt_spec {
    my ( $class, $app ) = @_;
    return (
      [ 'help' =&gt; &quot;this usage screen&quot; ],
      $class-&gt;options($app),
    )
  }
    </pre> </li> <li>You need to activate &quot;strict&quot; and &quot;warnings&quot; as usual if you want them. App::Cmd doesn't do that for you.</li>
</ul> <h2>IGNORING THINGS</h2>
<p>Some people find that for whatever reason, they wish to put Modules in their &quot;MyApp::Command::&quot; namespace which are not commands, or not commands intended for use by &quot;MyApp&quot;.</p>
<p>Good examples include, but are not limited to, things like &quot;MyApp::Command::frobrinate::Plugin::Quietly&quot;, where &quot;::Quietly&quot; is only useful for the &quot;frobrinate&quot; command.</p>
<p>The default behaviour is to treat such packages as errors, as for the majority of use cases, things in &quot;::Command&quot; are expected to <i>only</i> be commands, and thus, anything that, by our heuristics, is not a command, is highly likely to be a mistake.</p>
<p>And as all commands are loaded simultaneously, an error in any one of these commands will yield a fatal error.</p>
<p>There are a few ways to specify that you are sure you want to do this, with varying ranges of scope and complexity.</p> <h3>Ignoring a Single Module.</h3>
<p>This is the simplest approach, and most useful for one-offs.</p>

<pre>  package YourApp::Command::foo::NotACommand;
  use YourApp -ignore;
  &lt;whatever you want here&gt;
</pre>
<p>This will register this package's namespace with YourApp to be excluded from its plugin validation magic. It otherwise makes no changes to &quot;::NotACommand&quot;'s namespace, does nothing magical with @ISA, and doesn't bolt any hidden functions on.</p>
<p>Its also probably good to notice that it is ignored <i>only</i> by &quot;YourApp&quot;. If for whatever reason you have two different &quot;App::Cmd&quot; systems under which &quot;::NotACommand&quot; is visible, you'll need to set it ignored to both.</p>
<p>This is probably a big big warning <b>NOT</b> to do that.</p> <h3>Ignoring Multiple modules from the App level.</h3>
<p>If you really fancy it, you can override the &quot;should_ignore&quot; method provided by &quot;App::Cmd&quot; to tweak its ignore logic. The most useful example of this is as follows:</p>

<pre>  sub should_ignore {
    my ( $self, $command_class ) = @_;
    return 1 if not $command_class-&gt;isa( 'App::Cmd::Command' );
    return;
  }
</pre>
<p>This will prematurely mark for ignoring all packages that don't subclass &quot;App::Cmd::Command&quot;, which causes non-commands ( or perhaps commands that are coded wrongly / broken ) to be silently skipped.</p>
<p>Note that by overriding this method, you will lose the effect of any of the other ignore mechanisms completely. If you want to combine the original &quot;should_ignore&quot; method with your own logic, you'll want to steal &quot;Moose&quot;'s &quot;around&quot; method modifier.</p>

<pre>  use Moose::Util;
  Moose::Util::add_method_modifier( __PACKAGE__, 'around', [
    should_ignore =&gt; sub {
      my $orig = shift;
      my $self = shift;
      return 1 if not $command_class-&gt;isa( 'App::Cmd::Command' );
      return $self-&gt;$orig( @_ );
  }]);
</pre> <h2>SEE ALSO</h2>
<p>CPAN modules using App::Cmd &lt;http://deps.cpantesters.org/depended-on-by.pl?module=App%3A%3ACmd&gt;</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
