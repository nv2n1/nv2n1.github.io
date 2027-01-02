---
title: "Catalyst::Plugin::StackTrace(3)"
name: "catalyst-plugin-stacktrace"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-stacktrace/"
description: "Catalyst::Plugin::StackTrace – Display a stack trace on the debug screen"
---

<p>Catalyst::Plugin::StackTrace – Display a stack trace on the debug screen</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/-Debug StackTrace/;</code></pre><h2>DESCRIPTION</h2>
<p>This plugin will enhance the standard Catalyst debug screen by including a stack trace of your appliation up to the point where the error occurred. Each stack frame is displayed along with the package name, line number, file name, and code context surrounding the line number.</p>
<p>This plugin is only active in -Debug mode by default, but can be enabled by setting the &quot;enable&quot; config option.</p> <h2>CONFIGURATION</h2>
<p>Configuration is optional and is specified in MyApp-&gt;config-&gt;{stacktrace}.</p> <h3>enable</h3>
<p>Allows you forcibly enable or disalbe this plugin, ignoring the current debug setting. If this option is defined, its value will be used.</p> <h3>context</h3>
<p>The number of context lines of code to display on either side of the stack frame line. Defaults to 3.</p> <h3>reverse</h3>
<p>By default, the stack frames are shown in from &quot;top&quot; to &quot;bottom&quot; (newest to oldest). Enabling this option reverses the stack frames so they will be displayed &quot;bottom&quot; to &quot;top&quot;, or from the callers perspective.</p> <h3>verbose</h3>
<p>This option sets the amount of stack frames you want to see in the stack trace. It defaults to 0, meaning only frames from your application's namespace are shown. You can use levels 1 and 2 for deeper debugging.</p>
<p>If set to 1, the stack trace will include frames from packages outside of your application's namespace, but not from most of the Catalyst internals. Packages ignored at this level include:</p>

<pre>    Catalyst
    Catalyst::Action
    Catalyst::Base
    Catalyst::Dispatcher
    Catalyst::Engine::*
    Catalyst::Plugin::StackTrace
    Catalyst::Plugin::Static::Simple
    NEXT
    main
</pre>
<p>If set to 2, the stack trace will include frames from everything except this module.</p> <h2>INTERNAL METHODS</h2>
<p>The following methods are extended by this plugin.</p>
<dl> 
<dt>execute</dt> 
<dd>In execute, we create a local die handler to generate the stack trace.</dd> 
<dt>finalize_error</dt> 
<dd>In finalize_error, we inject the stack trace HTML into the debug screen below the error message.</dd> 
<dt>setup</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catalyst</p> <h2>AUTHORS</h2>
<p>Andy Grundman, &lt;andy@hybridized.org&gt;</p>
<p>Matt S. Trout, &lt;mst@shadowcatsystems.co.uk&gt;</p> <h2>THANKS</h2>
<p>The authors of CGI::Application::Plugin::DebugScreen, from which a lot of code was used.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2009 the Catalyst::Plugin::StackTrace &quot;AUTHORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
