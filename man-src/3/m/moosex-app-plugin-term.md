---
title: "MooseX::App::Plugin::Term(3)"
name: "moosex-app-plugin-term"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-term/"
description: "MooseX::App::Plugin::Term – Allows one to specify options/parameters via terminal prompts"
---

<p>MooseX::App::Plugin::Term – Allows one to specify options/parameters via terminal prompts</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(Term);</code></pre><p>In your command class:</p><pre><code> package MyApp::SomeCommand;
 use MooseX::App::Command;
 
 option 'some_option' =&gt; (
     is             =&gt; 'rw',
     isa            =&gt; 'Int',
     documentation  =&gt; 'Something',
     cmd_term       =&gt; 1,
 );
 
 sub run {
     my ($self) = @_;
     say "Some option is ".$self-&gt;some_option;
 }</code></pre><p>In your shell</p><pre><code> bash$ myapp some_command
 Something (Required, an integer):
 test
 Value must be an integer (not 'test')
 1
 
 Some option is 1</code></pre><h2>DESCRIPTION</h2>
<p>This plugin can prompt the user for missing options/parameters on the terminal. The user will only be promted if the parameter were not provided by different means (parameter and option or config files and environment values if the respectice plugins have been loaded before this plugin) and if the script is connected to an interactive terminal.</p>
<p>Term input has basic editing capabilities (cursor, del, backspace and history)</p>
