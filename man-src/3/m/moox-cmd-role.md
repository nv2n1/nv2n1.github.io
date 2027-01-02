---
title: "MooX::Cmd::Role(3)"
name: "moox-cmd-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-cmd-role/"
description: "MooX::Cmd::Role – MooX cli app commands do this"
---

<p>MooX::Cmd::Role – MooX cli app commands do this</p> <h2>SYNOPSIS</h2>
<h3>using role and want behavior as MooX::Cmd</h3><pre><code>  package MyFoo;
  
  with MooX::Cmd::Role;
  
  sub _build_command_execute_from_new { 1 }
  package main;
  my $cmd = MyFoo-&gt;new_with_cmd;</code></pre><h3>using role and don't execute immediately</h3><pre><code>  package MyFoo;
  with MooX::Cmd::Role;
  use List::MoreUtils qw/ first_idx /;
  sub _build_command_base { "MyFoo::Command" }
  sub _build_command_execute_from_new { 0 }
  sub execute {
      my $self = shift;
      my $chain_idx = first_idx { $self == $_ } @{$self-&gt;command_chain};
      my $next_cmd = $self-&gt;command_chain-&gt;{$chain_idx+1};
      $next_cmd-&gt;owner($self);
      $next_cmd-&gt;execute;
  }
  package main;
  my $cmd = MyFoo-&gt;new_with_cmd;
  $cmd-&gt;command_chain-&gt;[-1]-&gt;run();</code></pre><h3>explicit expression of some implicit stuff</h3><pre><code>  package MyFoo;
  with MooX::Cmd::Role;
  sub _build_command_base { "MyFoo::Command" }
  sub _build_command_execute_method_name { "run" }
  sub _build_command_execute_from_new { 0 }
  package main;
  my $cmd = MyFoo-&gt;new_with_cmd;
  $cmd-&gt;command_chain-&gt;[-1]-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>MooX::Cmd::Role is made for modern, flexible Moo style to tailor cli commands.</p> <h2>ATTRIBUTES</h2> <h3>command_args</h3>
<p>ARRAY-REF of args on command line</p> <h3>command_chain</h3>
<p>ARRAY-REF of commands lead to this instance</p> <h3>command_chain_end</h3>
<p>COMMAND accesses the finally detected command in chain</p> <h3>command_name</h3>
<p>ARRAY-REF the name of the command lead to this command</p> <h3>command_commands</h3>
<p>HASH-REF names of other commands</p> <h3>command_base</h3>
<p>STRING base of command plugins</p> <h3>command_execute_method_name</h3>
<p>STRING name of the method to invoke to execute a command, default &quot;execute&quot;</p> <h3>command_execute_return_method_name</h3>
<p>STRING I have no clue what that is good for ...</p> <h3>command_creation_method_name</h3>
<p>STRING name of constructor</p> <h3>command_creation_chain_methods</h3>
<p>ARRAY-REF names of methods to chain for creating object (from &quot;command_creation_method_name&quot;)</p> <h3>command_execute_from_new</h3>
<p>BOOL true when constructor shall invoke &quot;command_execute_method_name&quot;, false otherwise</p> <h2>METHODS</h2> <h3>new_with_cmd</h3>
<p>initializes by searching command line args for commands and invoke them</p> <h3>execute_return</h3>
<p>returns the content of $self-&gt;{execute_return}</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012-2013 Torsten Raudssus, Copyright 2013-2017 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
