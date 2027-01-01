---
title: "CPANPLUS::Shell::Default::Plugins::HOWTO(3)"
name: "cpanplus-shell-default-plugins-howto"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-shell-default-plugins-howto/"
description: "CPANPLUS::Shell::Default::Plugins::HOWTO – documentation on how to write your own plugins"
---

<p>CPANPLUS::Shell::Default::Plugins::HOWTO -- documentation on how to write your own plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    package CPANPLUS::Shell::Default::Plugins::MyPlugin;
    ### return command =&gt; method mapping
    sub plugins { ( myplugin1 =&gt; 'mp1', myplugin2 =&gt; 'mp2' ) }
    ### method called when the command '/myplugin1' is issued
    sub mp1 { .... }
    ### method called when the command '/? myplugin1' is issued
    sub mp1_help { return "Help Text" }</code></pre><h2>DESCRIPTION</h2>
<p>This pod text explains how to write your own plugins for &quot;CPANPLUS::Shell::Default&quot;.</p> <h2>HOWTO</h2> <h3>Registering Plugin Modules</h3>
<p>Plugins are detected by using &quot;Module::Pluggable&quot;. Every module in the &quot;CPANPLUS::Shell::Default::Plugins::*&quot; namespace is considered a plugin, and is attempted to be loaded.</p>
<p>Therefor, any plugin must be declared in that namespace, in a corresponding &quot;.pm&quot; file.</p> <h3>Registering Plugin Commands</h3>
<p>To register any plugin commands, a list of key value pairs must be returned by a &quot;plugins&quot; method in your package. The keys are the commands you wish to register, the values are the methods in the plugin package you wish to have called when the command is issued.</p>
<p>For example, a simple 'Hello, World!' plugin:</p>

<pre>    package CPANPLUS::Shell::Default::Plugins::HW;
    sub plugins { return ( helloworld =&gt; 'hw' ) };
    sub hw { print &quot;Hello, world!\n&quot; }
</pre>
<p>When the user in the default shell now issues the &quot;/helloworld&quot; command, this command will be dispatched to the plugin, and its &quot;hw&quot; method will be called</p> <h3>Registering Plugin Help</h3>
<p>To provide usage information for your plugin, the user of the default shell can type &quot;/? PLUGIN_COMMAND&quot;. In that case, the function &quot;PLUGIN_COMMAND_help&quot; will be called in your plugin package.</p>
<p>For example, extending the above example, when a user calls &quot;/? helloworld&quot;, the function &quot;hw_help&quot; will be called, which might look like this:</p>

<pre>    sub hw_help { &quot;    /helloworld      # prints &quot;Hello, world!\n&quot; }
</pre>
<p>If you don't provide a corresponding _help function to your commands, the default shell will handle it gracefully, but the user will be stuck without usage information on your commands, so it's considered undesirable to omit the help functions.</p> <h3>Arguments to Plugin Commands</h3>
<p>Any plugin function will receive the following arguments when called, which are all positional:</p>
<dl> 
<dt>Classname -- The name of your plugin class</dt> 
 
<dt>Shell -- The CPANPLUS::Shell::Default object</dt> 
 
<dt>Backend -- The CPANPLUS::Backend object</dt> 
 
<dt>Command -- The command issued by the user</dt> 
 
<dt>Input -- The input string from the user</dt> 
 
<dt>Options -- A hashref of options provided by the user</dt> 

</dl>
<p>For example, the following command:</p>

<pre>    /helloworld bob --nofoo --bar=2 joe
</pre>
<p>Would yield the following arguments:</p>

<pre>    sub hw {
        my $class   = shift;    # CPANPLUS::Shell::Default::Plugins::HW
        my $shell   = shift;    # CPANPLUS::Shell::Default object
        my $cb      = shift;    # CPANPLUS::Backend object
        my $cmd     = shift;    # 'helloworld'
        my $input   = shift;    # 'bob joe'
        my $opts    = shift;    # { foo =&gt; 0, bar =&gt; 2 }
        ....
    }
</pre> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Shell::Default, CPANPLUS::Shell, cpanp</p>
