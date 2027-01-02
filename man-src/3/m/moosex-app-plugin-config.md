---
title: "MooseX::App::Plugin::Config(3)"
name: "moosex-app-plugin-config"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-config/"
description: "MooseX::App::Plugin::Config – Config files your MooseX::App applications"
---

<p>MooseX::App::Plugin::Config – Config files your MooseX::App applications</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(Config);
 
 option 'global_option' =&gt; (
     is          =&gt; 'rw',
     isa         =&gt; 'Int',
 );</code></pre><p>In your command class:</p><pre><code> package MyApp::Some_Command;
 use MooseX::App::Command;
 extends qw(MyApp);
 
 option 'some_option' =&gt; (
     is          =&gt; 'rw',
     isa         =&gt; 'Str',
 );</code></pre><p>Now create a config file (see Config::Any) eg. a yaml file:</p><pre><code> ---
 global:
   global_option: 123
 some_command:
   global_option: 234
   some_option: "hello world"</code></pre><p>The user can now call the program with a config file:</p><pre><code> bash$ myapp some_command --config /path/to/config.yml</code></pre><h2>METHODS</h2> <h3>config</h3>
<p>Read the config filename</p> <h3>_config_data</h3>
<p>The full content of the loaded config file</p> <h2>SEE ALSO</h2>
<p>Config::Any</p>
