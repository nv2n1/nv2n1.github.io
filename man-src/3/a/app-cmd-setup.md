---
title: "App::Cmd::Setup(3)"
name: "app-cmd-setup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-setup/"
description: "App::Cmd::Setup – helper for setting up App::Cmd classes"
---

<p>App::Cmd::Setup – helper for setting up App::Cmd classes</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>OVERVIEW</h2>
<p>App::Cmd::Setup is a helper library, used to set up base classes that will be used as part of an App::Cmd program. For the most part you should refer to the tutorial for how you should use this library.</p>
<p>This class is useful in three scenarios:</p>
<dl> 
<dt>when writing your App::Cmd subclass</dt> 
<dd>Instead of writing:  <pre>  package MyApp;
  use parent 'App::Cmd';
    </pre> <p>...you can write:</p>  <pre>  package MyApp;
  use App::Cmd::Setup -app;
    </pre> <p>The benefits of doing this are mostly minor, and relate to sanity-checking your class. The significant benefit is that this form allows you to specify plugins, as in:</p>  <pre>  package MyApp;
  use App::Cmd::Setup -app =&gt; { plugins =&gt; [ 'Prompt' ] };
    </pre> <p>Plugins are described in App::Cmd::Tutorial.</p> <p>Doing this also allows you to override the default configuration passed to Getopt::Long. By default, this configuration includes &quot;pass_through&quot;, which allows subdispatch to work correctly. If you are not using subdispatch, and want your command to exit on unknown options, you can say:</p>  <pre>  package MyApp;
  use App::Cmd::Setup -app =&gt; { getopt_conf =&gt; [] };
    </pre> </dd> 
<dt>when writing abstract base classes for commands</dt> 
<dd>That is: when you write a subclass of App::Cmd::Command that is intended for other commands to use as their base class, you should use App::Cmd::Setup. For example, if you want all the commands in MyApp to inherit from MyApp::Command, you may want to write that package like this:  <pre>  package MyApp::Command;
  use App::Cmd::Setup -command;
    </pre> <p>Do not confuse this with the way you will write specific commands:</p>  <pre>  package MyApp::Command::mycmd;
  use MyApp -command;
    </pre> <p>Again, this form mostly performs some validation and setup behind the scenes for you. You can use &quot;base&quot; if you prefer.</p> </dd> 
<dt>when writing App::Cmd plugins</dt> 
<dd>App::Cmd::Plugin is a mechanism that allows an App::Cmd class to inject code into all its command classes, providing them with utility routines. <p>To write a plugin, you must use App::Cmd::Setup. As seen above, you must also use App::Cmd::Setup to set up your App::Cmd subclass if you wish to consume plugins.</p> <p>For more information on writing plugins, see App::Cmd::Manual and App::Cmd::Plugin.</p> </dd>
</dl> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
