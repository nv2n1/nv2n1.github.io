---
title: "Dancer::Plugin(3)"
name: "dancer-plugin"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin/"
description: "Dancer::Plugin – helper for writing Dancer plugins"
---

<p>Dancer::Plugin – helper for writing Dancer plugins</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>  package Dancer::Plugin::LinkBlocker;
  use Dancer ':syntax';
  use Dancer::Plugin;
  register block_links_from =&gt; sub {
    my $conf = plugin_setting();
    my $re = join ('|', @{$conf-&gt;{hosts}});
    before sub {
        if (request-&gt;referer &amp;&amp; request-&gt;referer =~ /$re/) {
            status 403 || $conf-&gt;{http_code};
        }
    };
  };
  register_plugin;
  1;</code></pre><p>And in your application:</p><pre><code>    package My::Webapp;
    
    use Dancer ':syntax';
    use Dancer::Plugin::LinkBlocker;
    block_links_from; # this is exported by the plugin</code></pre><h2>DESCRIPTION</h2>
<p>Create plugins for Dancer</p> <h2>PLUGINS</h2>
<p>You can extend Dancer by writing your own Plugin.</p>
<p>A plugin is a module that exports a bunch of symbols to the current namespace (the caller will see all the symbols defined via &quot;register&quot;).</p>
<p>Note that you have to &quot;use&quot; the plugin wherever you want to use its symbols. For instance, if you have Webapp::App1 and Webapp::App2, both loaded from your main application, they both need to &quot;use FooPlugin&quot; if they want to use the symbols exported by &quot;FooPlugin&quot;.</p> <h3>METHODS</h3>
<dl> 
<dt><b>register</b></dt> 
<dd>Lets you define a keyword that will be exported by the plugin.  <pre>    register my_symbol_to_export =&gt; sub {
        # ... some code 
    };
    </pre> </dd> 
<dt><b>register_plugin</b></dt> 
<dd>A Dancer plugin must end with this statement. This lets the plugin register all the symbols define with &quot;register&quot; as exported symbols (via the Exporter module). <p>A Dancer plugin inherits from Dancer::Plugin and Exporter transparently.</p> </dd> 
<dt><b>register_hook</b></dt> 
<dd>Allows a plugin to declare a list of supported hooks. Any hook declared like so can be executed by the plugin with &quot;execute_hooks&quot;.  <pre>    register_hook 'foo'; 
    register_hook 'foo', 'bar', 'baz';
    </pre> </dd> 
<dt><b>execute_hooks</b></dt> 
<dd>Allows a plugin to execute the hooks attached at the given position  <pre>    execute_hooks 'some_hook';
    </pre> <p>The hook must have been registered by the plugin first, with &quot;register_hook&quot;.</p> </dd> 
<dt><b>plugin_setting</b></dt> 
<dd>Configuration for plugin should be structured like this in the config.yml of the application:  <pre>  plugins:
    plugin_name:
      key: value
    </pre> <p>If &quot;plugin_setting&quot; is called inside a plugin, the appropriate configuration will be returned. The &quot;plugin_name&quot; should be the name of the package, or, if the plugin name is under the <b>Dancer::Plugin::</b> namespace (which is recommended), the remaining part of the plugin name.</p> <p>Enclose the remaining part in quotes if it contains ::, e.g. for <b>Dancer::Plugin::Foo::Bar</b>, use:</p>  <pre>  plugins:
    &quot;Foo::Bar&quot;:
      key: value
    </pre> </dd> 
<dt><b>plugin_args</b></dt> 
<dd>To easy migration and interoperability between Dancer 1 and Dancer 2 you can use this method to obtain the arguments or parameters passed to a plugin-defined keyword. Although not relevant for Dancer 1 only, or Dancer 2 only, plugins, it is useful for universal plugins.  <pre>  register foo =&gt; sub {
     my ($self, @args) = plugin_args(@_);
     ...
  }
    </pre> <p>Note that Dancer 1 will return undef as the object reference.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>This module has been written by Alexis Sukrieh and others.</p> <h2>LICENSE</h2>
<p>This module is free software and is published under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
