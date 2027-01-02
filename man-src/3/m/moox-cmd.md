---
title: "MooX::Cmd(3)"
name: "moox-cmd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-cmd/"
description: "MooX::Cmd – Giving an easy Moo style way to make command organized CLI apps"
---

<p>MooX::Cmd – Giving an easy Moo style way to make command organized CLI apps</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp;
  use Moo;
  use MooX::Cmd;
  sub execute {
    my ( $self, $args_ref, $chain_ref ) = @_;
    my @extra_argv = @{$args_ref};
    my @chain = @{$chain_ref} # in this case only ( $myapp )
                              # where $myapp == $self
  }
  1;
 
  package MyApp::Cmd::Command;
  # for "myapp command"
  use Moo;
  use MooX::Cmd;
  # gets executed on "myapp command" but not on "myapp command command"
  # there MyApp::Cmd::Command still gets instantiated and for the chain
  sub execute {
    my ( $self, $args_ref, $chain_ref ) = @_;
    my @chain = @{$chain_ref} # in this case ( $myapp, $myapp_cmd_command )
                              # where $myapp_cmd_command == $self
  }
  1;
  package MyApp::Cmd::Command::Cmd::Command;
  # for "myapp command command"
  use Moo;
  use MooX::Cmd;
  # gets executed on "myapp command command" and will not get instantiated
  # on "myapp command" cause it doesnt appear in the chain there
  sub execute {
    my ( $self, $args_ref, $chain_ref ) = @_;
    my @chain = @{$chain_ref} # in this case ( $myapp, $myapp_cmd_command,
                              # $myapp_cmd_command_cmd_command )
                              # where $myapp_cmd_command_cmd_command == $self
  }
  package MyZapp;
  use Moo;
  use MooX::Cmd execute_from_new =&gt; 0;
  sub execute {
    my ( $self ) = @_;
    my @extra_argv = @{$self-&gt;command_args};
    my @chain = @{$self-&gt;command_chain} # in this case only ( $myzapp )
                              # where $myzapp == $self
  }
  1;
 
  package MyZapp::Cmd::Command;
  # for "myapp command"
  use Moo;
  use MooX::Cmd execute_from_new =&gt; 0;
  # gets executed on "myapp command" but not on "myapp command command"
  # there MyApp::Cmd::Command still gets instantiated and for the chain
  sub execute {
    my ( $self ) = @_;
    my @extra_argv = @{$self-&gt;command_args};
    my @chain = @{$self-&gt;command_chain} # in this case ( $myzapp, $myzapp_cmd_command )
                              # where $myzapp_cmd_command == $self
  }
  1;
  package main;
  use MyApp;
  MyZapp-&gt;new_with_cmd-&gt;execute();
  MyApp-&gt;new_with_cmd;
  1;</code></pre><h2>DESCRIPTION</h2>
<p>Eases the writing of command line utilities, accepting commands and subcommands and so on. These commands can form a tree, which is mirrored in the package structure. On invocation each command along the path through the tree (starting from the toplevel command through to the most specific one) is instanciated.</p>
<p>Each command needs to have an &quot;execute&quot; function, accepting three parameters:</p>
<dl> 
<dt>&quot;self&quot;</dt> 
<dd>A reference to the specific MooX::Cmd object that is executing.</dd> 
<dt>&quot;args&quot;</dt> 
<dd>An ArrayRef of arguments passed to &quot;self&quot;. This only encompasses arguments of the most specific (read: right-most) command.</dd> 
<dt>&quot;chain&quot;</dt> 
<dd>An ArrayRef of &quot;MooX::Cmd&quot;s along the tree path, as specified on the command line.</dd>
</dl>
<p><b>Note that only the execute function of the most specific command is executed.</b></p>
<p><i>MooX::Cmd Attributes</i></p>
<p>Each command has some attributes set by MooX::Cmd during initialization:</p>
<dl> 
<dt>&quot;command_chain&quot;</dt> 
<dd>Same as &quot;chain&quot; argument to &quot;execute&quot;.</dd> 
<dt>&quot;command_name&quot;</dt> 
<dd>TODO</dd> 
<dt>&quot;command_commands&quot;</dt> 
<dd>TODO</dd> 
<dt>&quot;command_args&quot;</dt> 
<dd>TODO</dd> 
<dt>&quot;command_base&quot;</dt> 
<dd>TODO</dd>
</dl> <h3>Examples</h3>
<p><i>A Single Toplevel Command</i></p>

<pre>  #!/usr/bin/env perl
  package MyApp;
  use Moo;
  use MooX::Cmd;
  sub execute {
    my ($self,$args,$chain) = @_;
    printf(&quot;%s.execute(\$self,[%s],[%s])\n&quot;,
      ref($self),                       # which command is executing?
      join(&quot;, &quot;, @$args ),              # what where the arguments?
      join(&quot;, &quot;, map { ref } @$chain)   # what's in the command chain?
    );
  }
  package main;
  MyApp-&gt;new_with_cmd();
</pre>
<p>Some sample invocations:</p>

<pre> $ ./MyApp.pl
 MyApp.execute($self,[],[MyApp])
 $./MyApp.pl --opt1
 MyApp.execute($self,[--opt1],[MyApp])
 $ ./MyApp.pl --opt1 arg
 MyApp.execute($self,[--opt1, arg],[MyApp])
</pre>
<p><i>Toplevel Command with Subcommand</i></p>

<pre>  #!/usr/bin/env perl
  # let's define a base class containing our generic execute
  # function to save some typing...
  package CmdBase;
  use Moo;
  sub execute {
    my ($self,$args,$chain) = @_;
    printf(&quot;%s.execute(\$self,[%s],[%s])\n&quot;,
      ref($self),
      join(&quot;, &quot;, @$args ),
      join(&quot;, &quot;, map { ref } @$chain)
    );
  }
  package MyApp;
  # toplevel command/app
  use Moo;
  use MooX::Cmd;
  extends 'CmdBase';
  package MyApp::Cmd::frobnicate;
  # can be called via ./MyApp.pl frobnicate
  use Moo;
  use MooX::Cmd;
  extends 'CmdBase';
  package main;
  MyApp-&gt;new_with_cmd();
</pre>
<p>And some sample invocations:</p>

<pre>  $ ./MyApp.pl frobnicate
  MyApp::Cmd::frobnicate.execute($self,[],[MyApp, MyApp::Cmd::frobnicate])
</pre>
<p>As you can see the chain contains our toplevel command object and then the specififc one.</p>

<pre>  $ ./MyApp.pl frobnicate arg1
  MyApp::Cmd::frobnicate.execute($self,[arg1],[MyApp, MyApp::Cmd::frobnicate])
</pre>
<p>Arguments are passed via the &quot;args&quot; parameter.</p>

<pre>  $ ./MyApp.pl some --stuff frobnicate arg1
  MyApp::Cmd::frobnicate.execute($self,[arg1],[MyApp, MyApp::Cmd::frobnicate])
</pre>
<p>Arguments to commands higher in the tree get ignored if they don't match a command.</p>
<p><i>Access Toplevel Attributes via Chain</i></p>

<pre>  #!/usr/bin/env perl
  package CmdBase;
  use Moo;
  sub execute {
    my ($self,$args,$chain) = @_;
    printf(&quot;%s.execute(\$self,[%s],[%s])\n&quot;,
      ref($self),
      join(&quot;, &quot;, @$args ),
      join(&quot;, &quot;, map { ref } @$chain)
    );
  }
  package MyApp;
  use Moo;
  use MooX::Cmd;
  extends 'CmdBase';
  has somevar =&gt; ( is =&gt; 'ro', default =&gt; 'someval' );
  package MyApp::Cmd::frobnicate;
  use Moo;
  use MooX::Cmd;
  extends 'CmdBase';
  around execute =&gt; sub {
    my ($orig,$self,$args,$chain) = @_;
    $self-&gt;$orig($args,$chain);
    # we can access toplevel attributes via the chain...
    printf(&quot;MyApp-&gt;somevar = '%s'\n&quot;, $chain-&gt;[0]-&gt;somevar);
  };
  package main;
  MyApp-&gt;new_with_cmd();
</pre>
<p>A sample invocation</p>

<pre>  $ ./MyApp.pl some --stuff frobnicate arg1
  MyApp::Cmd::frobnicate.execute($self,[arg1],[MyApp, MyApp::Cmd::frobnicate])
  MyApp-&gt;somevar = someval
</pre> <h3>MooX::Options integration</h3>
<p>You can integrate MooX::Options simply by using it and declaring some options, like so:</p>

<pre>  #!/usr/bin/env perl
  package MyApp;
  use Moo;
  use MooX::Cmd;
  use MooX::Options;
  option debug =&gt; ( is =&gt; 'ro' );
  sub execute {
    my ($self,$args,$chain) = @_;
    print &quot;debugging enabled!\n&quot; if $self-&gt;{debug};
  }
  package main;
  MyApp-&gt;new_with_cmd();
</pre>
<p>A sample invocation</p>

<pre>  $ ./MyApp-Options.pl --debug
  debugging enabled!
</pre>
<p><b>Note, that each command and subcommand has its own options.</b>, so options are parsed for the specific context and used for the instantiation:</p>

<pre>  $ ./MyApp.pl --argformyapp command --argformyappcmdcommand ...
</pre> <h2>SUPPORT</h2>
<p>Repository</p>

<pre>  http://github.com/Getty/p5-moox-cmd
  Pull request and additional contributors are welcome
</pre>
<p>Issue Tracker</p>

<pre>  http://github.com/Getty/p5-moox-cmd/issues
  http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooX-Cmd
  bug-moox-cmd at rt.cpan.org
</pre> <h2>THANKS</h2>
<dl> 
<dt>Lukas Mai (mauke), Toby Inkster (tobyink)</dt> 
<dd>Gave some helpful advice for solving difficult issues</dd> 
<dt>Celogeek San</dt> 
<dd>Integration into MooX::Options for better help messages and suit team play</dd> 
<dt>Torsten Raudssus (Getty)</dt> 
<dd>did the initial work and brought it to CPAN</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012-2013 Torsten Raudssus, Copyright 2013-2017 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
