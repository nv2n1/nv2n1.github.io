---
title: "Command::V2(3)"
name: "command-v2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-command-v2/"
description: "Command – base class for modules implementing the command pattern"
---

<p>Command – base class for modules implementing the command pattern</p> <h2>SYNOPSIS</h2>
<pre><code>  use TopLevelNamespace;
  class TopLevelNamespace::SomeObj::Command {
    is =&gt; 'Command',
    has =&gt; [
        someobj =&gt; { is =&gt; 'TopLevelNamespace::SomeObj', id_by =&gt; 'some_obj_id' },
        verbose =&gt; { is =&gt; 'Boolean', is_optional =&gt; 1 },
    ],
  };
  sub execute {
      my $self = shift;
      if ($self-&gt;verbose) {
          print "Working on id ",$self-&gt;some_obj_id,"\n";
      }
      my $result = $someobj-&gt;do_something();
      if ($self-&gt;verbose) {
          print "Result was $result\n";
      }
      return $result;
  }
  sub help_brief {
      return 'Call do_something on a SomeObj instance';
  }
  sub help_synopsis {
      return 'cmd --some_obj_id 123 --verbose';
  }
  sub help_detail {
      return 'This command performs a FooBarBaz transform on a SomObj object instance by calling its do_something method.';
  }
  # Another part of the code
 
  my $cmd = TopLevelNamespace::SomeObj::Command-&gt;create(some_obj_id =&gt; $some_obj-&gt;id);
  $cmd-&gt;execute();</code></pre><h2>DESCRIPTION</h2>
<p>The Command module is a base class for creating other command modules implementing the Command Pattern. These modules can be easily reused in applications or loaded and executed dynamicaly in a command-line program.</p>
<p>Each Command subclass represents a reusable work unit. The bulk of the module's code will likely be in the <b>execute()</b> method. <b>execute()</b> will usually take only a single argument, an instance of the Command subclass.</p> <h2>Command-line use</h2>
<p>Creating a top-level Command module called, say TopLevelNamespace::Command, and a script called tln_cmd that looks like:</p>

<pre>  #!/usr/bin/perl
  use TopLevelNamespace;
  TopLevelNamespace::Command-&gt;execute_with_shell_params_and_exit();
</pre>
<p>gives you an instant command-line tool as an interface to the hierarchy of command modules at TopLevelNamespace::Command.</p>
<p>For example:</p>

<pre>  &gt; tln_cmd foo bar --baz 1 --qux
</pre>
<p>will create an instance of TopLevelNamespace::Command::Foo::Bar (if that class exists) with params baz =&gt; 1 and qux =&gt; 1, assumming qux is a boolean property, call <b>execute()</b> on it, and translate the return value from <b>execute()</b> into the appropriate notion of a shell return value, meaning that if <b>execute()</b> returns true in the Perl sense, then the script returns 0 - true in the shell sense.</p>
<p>The infrastructure takes care of turning the command line parameters into parameters for <b>create()</b>. Params designated as is_optional are, of course, optional and non-optional parameters that are missing will generate an error.</p>
<p>--help is an implicit param applicable to all Command modules. It generates some hopefully useful text based on the documentation in the class definition (the 'doc' attributes you can attach to a class and properties), and the strings returned by <b>help_detail()</b>, <b>help_brief()</b> and <b>help_synopsis()</b>.</p> <h2>TODO</h2>
<p>This documentation needs to be fleshed out more. There's a lot of special things you can do with Command modules that isn't mentioned here yet.</p>
