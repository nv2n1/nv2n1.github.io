---
title: "SReview::Config(3)"
name: "sreview-config"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-config/"
description: "SReview::Config – Self-reproducing and self-documenting configuration file system"
---

<p>SReview::Config – Self-reproducing and self-documenting configuration file system</p> <h2>SYNOPSIS</h2>
<pre><code>  use SReview::Config;
  my $config = SReview::Config-&gt;new('/etc/sreview/config.pm');
  $config-&gt;define('name', 'The name of this element', 'default');
  ...
  print "You configured " . $config-&gt;get('name') . " as the name\n";
  print "Full configuration: \n" . $config-&gt;dump;</code></pre><h2>DESCRIPTION</h2>
<p>SReview::Config is a class to easily manage self-reproducing and self-documenting configuration. You create an SReview::Config object, populate it with possible configuration values, and then retrieve them.</p> <h2>METHODS</h2> <h3>SReview::Config-&gt;new('path/to/filename');</h3>
<p>Create a new SReview::Config object.</p> <h3>$config-&gt;define(name, doc, default)</h3>
<p>Define a new configuration value. Not legal after &quot;get&quot; has already been called.</p>
<p>Name should be the name of the configuration value. Apart from the fact that it should not have a sigil, it should be a valid name for a perl scalar variable.</p> <h3>$config-&gt;define_deprecated(oldname, newname, conversion_sub)</h3>
<p>Define a name as a deprecated way of configuring things. When this value is set, SReview::Config will issue a warning that this option is now deprecated, and that the user should use some other option instead.</p>
<p>The conversion subroutine is an optional argument that should mangle the value given to &quot;oldname&quot; into the value expected by &quot;newname&quot;. If it returns nonzero, then SReview::Config will croak. It will receive a reference to the &quot;config&quot; object, the value that is trying to be set, and the name of the new parameter.</p>
<p>The default conversion sub just sets the value of the newname configuration without any conversion.</p> <h3>$config-&gt;define_computed('name')</h3>
<p>Defines a default value for a particular configuration parameter through a subroutine.</p>
<p>If the subroutine returns &quot;undef&quot;, that value will be ignored (and the normal logic for defining a default will be used).</p>
<p>Should be used on a parameter that has already been defined through <br/> $config-&gt;define</p> <h3>$config-&gt;get('name')</h3>
<p>Return the value of the given configuration item. Also finalizes the definitions of this configuration file; that is, once this method has been called, the &quot;define&quot; method above will croak.</p>
<p>The returned value will either be the default value configured at &quot;define&quot; time, the value configured in the configuration file, or the value set (in JSON format) in the environment variable &quot;SREVIEW_<i>name</i> &quot;, where <i>name</i> is the upper-case version of the name of the configuration item.</p> <h3>$config-&gt;set('name', value);</h3>
<p>Change the current value of the given configuration item.</p>
<p>Note, this does not change the defaults, only the configured value.</p> <h3>$config-&gt;describe('name');</h3>
<p>Return the documentation string for the given name</p> <h3>$config-&gt;dump</h3>
<p>Return a string describing the whole configuration.</p>
<p>Each configuration item will produce one of the following two formats:</p>
<ul> <li>For an item that only has a default set:  <pre>  # Documentation value given to define
  #$name = &quot;default value&quot;;
    </pre> </li> <li>For an item that has a different value configured (either through the configuration file, or through &quot;set&quot;):  <pre>  # Documentation value given to define
  $name = &quot;current value&quot;;
    </pre> </li>
</ul> <h3>$config-&gt;dump_item(&quot;item&quot;)</h3>
<p>Print a JSON value for the given configuration item. Prints the default item if this item hasn't been set a value.</p> <h3>$config-&gt;is_default(&quot;item&quot;)</h3>
<p>Return a truthy value if the given configuration item is still at its default value.</p> <h3>$config-&gt;keys</h3>
<p>Returns a list (unsorted) of all the known configuration names.</p> <h2>BUGS</h2>
<p>It is currently not possible to load more than one configuration file in the same process space. This will be fixed at some point in the future.</p>
