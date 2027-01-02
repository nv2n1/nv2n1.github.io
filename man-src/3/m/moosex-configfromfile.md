---
title: "MooseX::ConfigFromFile(3)"
name: "moosex-configfromfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-configfromfile/"
description: "MooseX::ConfigFromFile – An abstract Moose role for setting attributes from a configfile"
---

<p>MooseX::ConfigFromFile – An abstract Moose role for setting attributes from a configfile</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  ########
  ## A real role based on this abstract role:
  ########
  package MooseX::SomeSpecificConfigRole;
  use Moose::Role;
  with 'MooseX::ConfigFromFile';
  use Some::ConfigFile::Loader ();
  sub get_config_from_file {
    my ($class, $file) = @_;
    my $options_hashref = Some::ConfigFile::Loader-&gt;load($file);
    return $options_hashref;
  }
  ########
  ## A class that uses it:
  ########
  package Foo;
  use Moose;
  with 'MooseX::SomeSpecificConfigRole';
  # optionally, default the configfile:
  sub _get_default_configfile { '/tmp/foo.yaml' }
  # ... insert your stuff here ...
  ########
  ## A script that uses the class with a configfile
  ########
  my $obj = Foo-&gt;new_with_config(configfile =&gt; '/etc/foo.yaml', other_opt =&gt; 'foo');</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract role which provides an alternate constructor for creating objects using parameters passed in from a configuration file. The actual implementation of reading the configuration file is left to concrete sub-roles.</p>
<p>It declares an attribute &quot;configfile&quot; and a class method &quot;new_with_config&quot;, and requires that concrete roles derived from it implement the class method &quot;get_config_from_file&quot;.</p>
<p>Attributes specified directly as arguments to &quot;new_with_config&quot; supersede those in the configfile.</p>
<p>MooseX::Getopt knows about this abstract role, and will use it if available to load attributes from the file specified by the command line flag &quot;--configfile&quot; during its normal &quot;new_with_options&quot;.</p> <h2>Attributes</h2> <h3>configfile</h3>
<p>This is a Path::Tiny object which can be coerced from a regular path string or any object that supports stringification. This is the file your attributes are loaded from. You can add a default configfile in the consuming class and it will be honored at the appropriate time; see below at &quot;_get_default_configfile&quot;.</p>
<p>If you have MooseX::Getopt installed, this attribute will also have the &quot;Getopt&quot; trait supplied, so you can also set the configfile from the command line.</p> <h2>Class Methods</h2> <h3>new_with_config</h3>
<p>This is an alternate constructor, which knows to look for the &quot;configfile&quot; option in its arguments and use that to set attributes. It is much like MooseX::Getopts's &quot;new_with_options&quot;. Example:</p>

<pre>  my $foo = SomeClass-&gt;new_with_config(configfile =&gt; '/etc/foo.yaml');
</pre>
<p>Explicit arguments will override anything set by the configfile.</p> <h3>get_config_from_file</h3>
<p>This class method is not implemented in this role, but it is required of all classes or roles that consume this role. Its two arguments are the class name and the configfile, and it is expected to return a hashref of arguments to pass to &quot;new()&quot; which are sourced from the configfile.</p> <h3>_get_default_configfile</h3>
<p>This class method is not implemented in this role, but can and should be defined in a consuming class or role to return the default value of the configfile (if not passed into the constructor explicitly).</p> <h2>AUTHOR</h2>
<p>Brandon L. Black &lt;blblack@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Zbigniew Lukasiak &lt;zby@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Brandon L. Black.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
