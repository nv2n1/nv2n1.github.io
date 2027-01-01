---
title: "App::Cmd(3)"
name: "app-cmd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd/"
description: "App::Cmd – write command line apps with less suffering"
---

<p>App::Cmd – write command line apps with less suffering</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>SYNOPSIS</h2>
<p>in yourcmd:</p><pre><code>  use YourApp;
  YourApp-&gt;run;</code></pre><p>in YourApp.pm:</p><pre><code>  package YourApp;
  use App::Cmd::Setup -app;
  1;</code></pre><p>in YourApp/Command/blort.pm:</p><pre><code>  package YourApp::Command::blort;
  use YourApp -command;
  use strict; use warnings;
  sub abstract { "blortex algorithm" }
  sub description { "Long description on blortex algorithm" }
  sub opt_spec {
    return (
      [ "blortex|X",  "use the blortex algorithm" ],
      [ "recheck|r",  "recheck all results"       ],
    );
  }
  sub validate_args {
    my ($self, $opt, $args) = @_;
    # no args allowed but options!
    $self-&gt;usage_error("No args allowed") if @$args;
  }
  sub execute {
    my ($self, $opt, $args) = @_;
    my $result = $opt-&gt;{blortex} ? blortex() : blort();
    recheck($result) if $opt-&gt;{recheck};
    print $result;
  }</code></pre><p>and, finally, at the command line:</p><pre><code>  knight!rjbs$ yourcmd blort --recheck
  All blorts successful.</code></pre><h2>DESCRIPTION</h2>
<p>App::Cmd is intended to make it easy to write complex command-line applications without having to think about most of the annoying things usually involved.</p>
<p>For information on how to start using App::Cmd, see App::Cmd::Tutorial.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $cmd = App::Cmd-&gt;new(\%arg);
</pre>
<p>This method returns a new App::Cmd object. During initialization, command plugins will be loaded.</p>
<p>Valid arguments are:</p>

<pre>  no_commands_plugin - if true, the command list plugin is not added
  no_help_plugin     - if true, the help plugin is not added
  no_version_plugin  - if true, the version plugin is not added
  show_version_cmd -   if true, the version command will be shown in the
                       command list
  plugin_search_path - The path to search for commands in. Defaults to
                       results of plugin_search_path method
</pre>
<p>If &quot;no_commands_plugin&quot; is not given, App::Cmd::Command::commands will be required, and it will be registered to handle all of its command names not handled by other plugins.</p>
<p>If &quot;no_help_plugin&quot; is not given, App::Cmd::Command::help will be required, and it will be registered to handle all of its command names not handled by other plugins. <b>Note:</b> &quot;help&quot; is the default command, so if you do not load the default help plugin, you should provide your own or override the &quot;default_command&quot; method.</p>
<p>If &quot;no_version_plugin&quot; is not given, App::Cmd::Command::version will be required to show the application's version with command &quot;--version&quot;. By default, the version command is not included in the command list. Pass &quot;show_version_cmd&quot; to include the version command in the list.</p> <h3>run</h3>
<pre>  $cmd-&gt;run;
</pre>
<p>This method runs the application. If called the class, it will instantiate a new App::Cmd object to run.</p>
<p>It determines the requested command (generally by consuming the first command-line argument), finds the plugin to handle that command, parses the remaining arguments according to that plugin's rules, and runs the plugin.</p>
<p>It passes the contents of the global argument array (@ARGV) to &quot;&quot;prepare_command&quot;&quot;, but @ARGV is not altered by running an App::Cmd.</p> <h3>prepare_args</h3>
<p>Normally App::Cmd uses @ARGV for its commandline arguments. You can override this method to change that behavior for testing or otherwise.</p> <h3>default_args</h3>
<p>If &quot;prepare_args&quot; is not changed and there are no arguments in @ARGV, this method is called and should return an arrayref to be used as the arguments to the program. By default, it returns an empty arrayref.</p> <h3>abstract</h3>
<pre>   sub abstract { &quot;command description&quot; }
</pre>
<p>Defines the command abstract: a short description that will be printed in the main command options list.</p> <h3>description</h3>
<pre>   sub description { &quot;Long description&quot; }
</pre>
<p>Defines a longer command description that will be shown when the user asks for help on a specific command.</p> <h3>arg0</h3> <h3>full_arg0</h3>
<pre>  my $program_name = $app-&gt;arg0;
  my $full_program_name = $app-&gt;full_arg0;
</pre>
<p>These methods return the name of the program invoked to run this application. This is determined by inspecting $0 when the App::Cmd object is instantiated, so it's probably correct, but doing weird things with App::Cmd could lead to weird values from these methods.</p>
<p>If the program was run like this:</p>

<pre>  knight!rjbs$ ~/bin/rpg dice 3d6
</pre>
<p>Then the methods return:</p>

<pre>  arg0      - rpg
  full_arg0 - /Users/rjbs/bin/rpg
</pre>
<p>These values are captured when the App::Cmd object is created, so it is safe to assign to $0 later.</p> <h3>prepare_command</h3>
<pre>  my ($cmd, $opt, @args) = $app-&gt;prepare_command(@ARGV);
</pre>
<p>This method will load the plugin for the requested command, use its options to parse the command line arguments, and eventually return everything necessary to actually execute the command.</p> <h3>default_command</h3>
<p>This method returns the name of the command to run if none is given on the command line. The default default is &quot;help&quot;</p> <h3>execute_command</h3>
<pre>  $app-&gt;execute_command($cmd, \%opt, @args);
</pre>
<p>This method will invoke &quot;validate_args&quot; and then &quot;run&quot; on $cmd.</p> <h3>plugin_search_path</h3>
<p>This method returns the plugin_search_path as set. The default implementation, if called on &quot;YourApp::Cmd&quot; will return &quot;YourApp::Cmd::Command&quot;</p>
<p>This is a method because it's fun to override it with, for example:</p>

<pre>  use constant plugin_search_path =&gt; __PACKAGE__;
</pre> <h3>allow_any_unambiguous_abbrev</h3>
<p>If this method returns true (which, by default, it does <i>not</i>), then any unambiguous abbreviation for a registered command name will be allowed as a means to use that command. For example, given the following commands:</p>

<pre>  reticulate
  reload
  rasterize
</pre>
<p>Then the user could use &quot;ret&quot; for &quot;reticulate&quot; or &quot;ra&quot; for &quot;rasterize&quot; and so on.</p> <h3>global_options</h3>
<pre>  if ($cmd-&gt;app-&gt;global_options-&gt;{verbose}) { ... }
</pre>
<p>This method returns the running application's global options as a hashref. If there are no options specified, an empty hashref is returned.</p> <h3>set_global_options</h3>
<pre>  $app-&gt;set_global_options(\%opt);
</pre>
<p>This method sets the global options.</p> <h3>command_names</h3>
<pre>  my @names = $cmd-&gt;command_names;
</pre>
<p>This returns the commands names which the App::Cmd object will handle.</p> <h3>command_groups</h3>
<pre>  my @groups = $cmd-&gt;commands_groups;
</pre>
<p>This method can be implemented to return a grouped list of command names with optional headers. Each group is given as arrayref and each header as string. If an empty list is returned, the commands plugin will show two groups without headers: the first group is for the &quot;help&quot; and &quot;commands&quot; commands, and all other commands are in the second group.</p> <h3>command_plugins</h3>
<pre>  my @plugins = $cmd-&gt;command_plugins;
</pre>
<p>This method returns the package names of the plugins that implement the App::Cmd object's commands.</p> <h3>plugin_for</h3>
<pre>  my $plugin = $cmd-&gt;plugin_for($command);
</pre>
<p>This method returns the plugin (module) for the given command. If no plugin implements the command, it returns false.</p> <h3>get_command</h3>
<pre>  my ($command_name, $opt, @args) = $app-&gt;get_command(@args);
</pre>
<p>Process arguments and into a command name and (optional) global options.</p> <h3>usage</h3>
<pre>  print $self-&gt;app-&gt;usage-&gt;text;
</pre>
<p>Returns the usage object for the global options.</p> <h3>usage_desc</h3>
<p>The top level usage line. Looks something like</p>

<pre>  &quot;yourapp &lt;command&gt; [options]&quot;
</pre> <h3>global_opt_spec</h3>
<p>Returns a list with help command unless &quot;no_help_plugin&quot; has been specified or an empty list. Can be overridden for pre-dispatch option processing. This is useful for flags like --verbose.</p> <h3>usage_error</h3>
<pre>  $self-&gt;usage_error(&quot;Something's wrong!&quot;);
</pre>
<p>Used to die with nice usage output, during &quot;validate_args&quot;.</p> <h2>TODO</h2>
<ul> <li>publish and bring in Log::Speak (simple quiet/verbose output)</li> <li>publish and use our internal enhanced describe_options</li> <li>publish and use our improved simple input routines</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Prime &lt;aprime@oanda.com&gt;</li> <li>ambs &lt;ambs@cpan.org&gt;</li> <li>Andreas Hernitscheck &lt;andreash@lxhe.(none)&gt;</li> <li>A. Sinan Unur &lt;nanis@cpan.org&gt;</li> <li>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</li> <li>Denis Ibaev &lt;dionys@gmail.com&gt;</li> <li>Diab Jerius &lt;djerius@cfa.harvard.edu&gt;</li> <li>Glenn Fowler &lt;cebjyre@cpan.org&gt;</li> <li>Ingy dot Net &lt;ingy@ingy.net&gt;</li> <li>Jakob Voss &lt;voss@gbv.de&gt;</li> <li>Jérôme Quelin &lt;jquelin@gmail.com&gt;</li> <li>John SJ Anderson &lt;genehack@genehack.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Lucas Theisen &lt;ltheisen@mitre.org&gt;</li> <li>Matthew Astley &lt;mca@sanger.ac.uk&gt;</li> <li>Michael McClimon &lt;michael@mcclimon.org&gt;</li> <li>mokko &lt;mauricemengel@gmail.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ryan C. Thompson &lt;rct@thompsonclan.org&gt;</li> <li>Salvatore Bonaccorso &lt;carnil@debian.org&gt;</li> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Sergey Romanov &lt;sromanov-dev@yandex.ru&gt;</li> <li>Stephan Loyd &lt;stephanloyd9@gmail.com&gt;</li> <li>Stephen Caldwell &lt;steve@campusexplorer.com&gt;</li> <li>Yuval Kogman &lt;nuffin@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
