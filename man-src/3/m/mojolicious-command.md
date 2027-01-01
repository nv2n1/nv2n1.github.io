---
title: "Mojolicious::Command(3)"
name: "mojolicious-command"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command/"
description: "Mojolicious::Command – Command base class"
---

<p>Mojolicious::Command – Command base class</p> <h2>SYNOPSIS</h2>
<pre><code>  # Lowercase command name
  package Mojolicious::Command::mycommand;
  use Mojo::Base 'Mojolicious::Command', -signatures;
  # Short description
  has description =&gt; 'My first Mojo command';
  # Usage message from SYNOPSIS
  has usage =&gt; sub ($self) { $self-&gt;extract_usage };
  sub run ($self, @args) {
    # Magic here! :)
  }
  =head1 SYNOPSIS
    Usage: APPLICATION mycommand [OPTIONS]
    Options:
      -s, --something   Does something
  =cut</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command is an abstract base class for Mojolicious commands.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command implements the following attributes.</p> <h3>app</h3>
<pre>  my $app  = $command-&gt;app;
  $command = $command-&gt;app(Mojolicious-&gt;new);
</pre>
<p>Application for command, defaults to a Mojo::HelloWorld object. Note that this attribute is weakened.</p>

<pre>  # Introspect
  say &quot;Template path: $_&quot; for @{$command-&gt;app-&gt;renderer-&gt;paths};
</pre> <h3>description</h3>
<pre>  my $description = $command-&gt;description;
  $command        = $command-&gt;description('Foo');
</pre>
<p>Short description of command, used for the command list.</p> <h3>quiet</h3>
<pre>  my $bool = $command-&gt;quiet;
  $command = $command-&gt;quiet($bool);
</pre>
<p>Limited command output.</p> <h3>template</h3>
<pre>  my $template = $command-&gt;template;
  $command     = $command-&gt;template({vars =&gt; 1});
</pre>
<p>Attribute values passed to Mojo::Template objects used to render templates with &quot;render_data&quot;, defaults to activating &quot;vars&quot;.</p> <h3>usage</h3>
<pre>  my $usage = $command-&gt;usage;
  $command  = $command-&gt;usage('Foo');
</pre>
<p>Usage information for command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>chmod_file</h3>
<pre>  $command = $command-&gt;chmod_file('/home/sri/foo.txt', 0644);
</pre>
<p>Change mode of a file.</p> <h3>chmod_rel_file</h3>
<pre>  $command = $command-&gt;chmod_rel_file('foo/foo.txt', 0644);
</pre>
<p>Portably change mode of a file relative to the current working directory.</p> <h3>create_dir</h3>
<pre>  $command = $command-&gt;create_dir('/home/sri/foo/bar');
</pre>
<p>Create a directory if it does not exist already.</p> <h3>create_rel_dir</h3>
<pre>  $command = $command-&gt;create_rel_dir('foo/bar/baz');
</pre>
<p>Portably create a directory relative to the current working directory if it does not exist already.</p> <h3>extract_usage</h3>
<pre>  my $usage = $command-&gt;extract_usage;
</pre>
<p>Extract usage message from the SYNOPSIS section of the file this method was called from with &quot;extract_usage&quot; in Mojo::Util.</p> <h3>help</h3>
<pre>  $command-&gt;help;
</pre>
<p>Print usage information for command.</p> <h3>rel_file</h3>
<pre>  my $path = $command-&gt;rel_file('foo/bar.txt');
</pre>
<p>Return a Mojo::File object relative to the current working directory.</p> <h3>render_data</h3>
<pre>  my $data = $command-&gt;render_data('foo_bar');
  my $data = $command-&gt;render_data('foo_bar', @args);
  my $data = $command-&gt;render_data('foo_bar', {foo =&gt; 'bar'});
</pre>
<p>Render a template from the &quot;DATA&quot; section of the command class with Mojo::Loader and Mojo::Template. The template can be configured with &quot;template&quot;.</p> <h3>render_to_file</h3>
<pre>  $command = $command-&gt;render_to_file('foo_bar', '/home/sri/foo.txt');
  $command = $command-&gt;render_to_file('foo_bar', '/home/sri/foo.txt', @args);
  $command = $command-&gt;render_to_file(
    'foo_bar', '/home/sri/foo.txt', {foo =&gt; 'bar'});
</pre>
<p>Render a template with &quot;render_data&quot; to a file if it does not exist already, and create the directory if necessary.</p> <h3>render_to_rel_file</h3>
<pre>  $command = $command-&gt;render_to_rel_file('foo_bar', 'foo/bar.txt');
  $command = $command-&gt;render_to_rel_file('foo_bar', 'foo/bar.txt', @args);
  $command = $command-&gt;render_to_rel_file(
    'foo_bar', 'foo/bar.txt', {foo =&gt; 'bar'});
</pre>
<p>Portably render a template with &quot;render_data&quot; to a file relative to the current working directory if it does not exist already, and create the directory if necessary.</p> <h3>run</h3>
<pre>  $command-&gt;run;
  $command-&gt;run(@ARGV);
</pre>
<p>Run command. Meant to be overloaded in a subclass.</p> <h3>write_file</h3>
<pre>  $command = $command-&gt;write_file('/home/sri/foo.txt', 'Hello World!');
</pre>
<p>Write text to a file if it does not exist already, and create the directory if necessary.</p> <h3>write_rel_file</h3>
<pre>  $command = $command-&gt;write_rel_file('foo/bar.txt', 'Hello World!');
</pre>
<p>Portably write text to a file relative to the current working directory if it does not exist already, and create the directory if necessary.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
