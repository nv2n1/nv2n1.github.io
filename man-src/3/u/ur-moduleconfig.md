---
title: "UR::ModuleConfig(3)"
name: "ur-moduleconfig"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-moduleconfig/"
description: "UR::ModuleConfig – manage dynamic configuration of modules."
---

<p>UR::ModuleConfig – manage dynamic configuration of modules.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyModule;
  use base qw(UR::ModuleConfig);
  MyModule-&gt;config(%conf);
  $val = MyModule-&gt;config('key');
  %conf = MyModule-&gt;config;</code></pre><h2>DESCRIPTION</h2>
<p>This module manages the configuration for modules. Configurations can be read from files or set dynamically. Modules wishing to use the configuration methods should inherit from the module.</p> <h3>METHODS</h3>
<p>The methods deal with managing configuration.</p>
<dl> 
<dt>config</dt> 
<dd> <pre>  MyModule-&gt;config(%config);
  $val = MyModule-&gt;config('key');
  %conf = MyModule-&gt;config;
  my $obj = MyModule-&gt;new;
  $obj-&gt;config(%config);
    </pre> <p>This method can be called three ways, as either a class or object method. The first method takes a hash as its argument and sets the configuration parameters given in the hash. The second method takes a single argument which should be one of the keys of the hash that set the config parameters and returns the value of that config hash key. The final method takes no arguments and returns the entire configuration hash.</p> <p>When called as an object method, the config for both the object and all classes in its inheritance hierarchy are referenced, with the object config taking precedence over class methods and class methods closer to the object (first in the @ISA array) taking precedence over those further away (later in the @ISA array). When called as a class method, the same procedure is used, except no object configuration is referenced.</p> <p>Do not use configuration keys that begin with an underscore (&quot;_&quot;). These are reserved for internal use.</p> </dd> 
<dt>check_config</dt> 
<dd> <pre>  $obj-&gt;check_config($key);
    </pre> <p>This method checks to see if a value is set. Unlike config, it does not issue a warning if the key is not set. If the key is not set, &quot;undef&quot; is returned. If the key has been set, the value of the key is returned (which may be &quot;undef&quot;).</p> </dd> 
<dt>default_config</dt> 
<dd> <pre>  $class-&gt;default_config(%defaults);
    </pre> <p>This method allows the developer to set configuration values, only if they are not already set.</p> </dd> 
<dt>config_file</dt> 
<dd> <pre>  $rv = $class-&gt;config_file(path =&gt; $path);
  $rv = $class-&gt;config_file(handle =&gt; $fh);
    </pre> <p>This method reads in the given file and expects key-value pairs, one per line. The key and value should be separated by an equal sign, &quot;=&quot;, with optional surrounding space. It currently only handles single value values.</p> <p>The method returns true upon success, &quot;undef&quot; on failure.</p> </dd>
</dl>
