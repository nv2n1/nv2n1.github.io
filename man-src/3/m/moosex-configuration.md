---
title: "MooseX::Configuration(3)"
name: "moosex-configuration"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-configuration/"
description: "MooseX::Configuration – Define attributes which come from configuration files"
---

<p>MooseX::Configuration – Define attributes which come from configuration files</p> <h2>VERSION</h2>
<p>version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Config;
  use Moose;
  use MooseX::Configuration;
  has database_name =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Str',
      default =&gt; 'MyApp',
      section =&gt; 'database',
      key     =&gt; 'name',
      documentation =&gt;
          'The name of the database.',
  );
  has database_username =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; Str,
      default =&gt; q{},
      section =&gt; 'database',
      key     =&gt; 'username',
      documentation =&gt;
          'The username to use when connecting to the database. By default, this is empty.',
  );
  my $config = MyApp::Config-&gt;new( config_file =&gt; '/path/to/config/myapp.ini' );
  $config-&gt;write_file( ... );</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you define attributes which can come from a configuration file. It also adds a role to your class which allows you to write a configuration file.</p>
<p>It is based on using a simple INI-style configuration file, which contains sections and keys:</p>

<pre>  key1 = value
  key2 = 42
  [section]
  key3 = 2
</pre> <h2>ATTRIBUTE API</h2>
<p>Simply using this module in your class changes your class's attribute metaclass to add support for defining attributes as configuration items.</p>
<p>There are two new parameters you can pass when defining an attribute, &quot;section&quot; and &quot;key&quot;. These tell the module how to find the attribute's value in the configuration file. The &quot;section&quot; parameter is optional. If you don't set it, but <i>do</i> provide a key, then the section defaults to &quot;_&quot;, which is the main section of the config file.</p>
<p>If you pass a &quot;section&quot; you must also pass a &quot;key&quot;.</p>
<p>Defining an attribute as a configuration item has several effects. First, it changes the default value for the attribute. Before looking at a &quot;default&quot; or &quot;builder&quot; you define, the attribute will first look in the config file for a corresponding value. If one exists, it will use that, otherwise it will fall back to using a default you supply.</p>
<p>If you do supply a default, it must be a string (or number), not a reference or undefined value.</p>
<p>All configuration attributes are lazy. This is necessary because the configuration file needs to be loaded and parsed before looking up values.</p>
<p>The &quot;documentation&quot; string is used when generating a configuration file. See below for details.</p> <h2>CLASS API</h2>
<p>Your config class will do the MooseX::Configuration::Trait::Object role. This adds several attributes and methods to your class.</p> <h3>config_file attribute</h3>
<p>The &quot;config_file&quot; attribute defines the location of the configuration file. The role supplies a builder method that you can replace, &quot;_build_config_file&quot;. It should return a string or Path::Class::File object pointing to the configuration file. It can also return &quot;undef&quot;.</p>
<p>If you <i>don't</i> provide your own builder, then the &quot;config_file&quot; will default to &quot;undef&quot;.</p> <h3>$config-&gt;<b>_raw_config()</b></h3>
<p>This returns the raw hash reference as read by Config::INI::Reader. If no config file was defined, then this simply returns an empty hash reference.</p> <h3>$config-&gt;write_config_file( ... )</h3>
<p>This method can be used to write a configuration file. It accepts several parameters:</p>
<ul> <li>file <p>This can be either a path or an open filehandle. The configuration text will be written to this file. This defaults to the value of &quot;$self-&gt;config_file()&quot;. If no file is provided or already set in the object, this method will die.</p> </li> <li>generated_by <p>If this parameter is passed, it will be included as a comment at the top of the generated file.</p> </li> <li>values <p>This should be a hash reference of attribute names and values to write to the config file. It is optional.</p> </li>
</ul>
<p>When writing the configuration file, any configuration item that was set in the configuration file originally will be set in the new file, as will any value passed in the &quot;values&quot; key. An attribute value set in the constructor or by a default will <i>not</i> be included in the generated file.</p>
<p>Keys without a value will still be included in the file as a comment.</p>
<p>If an attribute includes a documentation string, that string will appear as a comment above the key. If the attribute defines a simple scalar default, that will also be included in the comment, unless the default is the empty string. Finally, if the attribute is required, that is also mentioned in the comment.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time, which seems unlikely at best.</p>
<p>To donate, log into PayPal and send money to autarch@urth.org or use the button on this page: &lt;http://www.urth.org/~autarch/fs-donation.html&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moosex-configuration@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2010 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0
</pre>
