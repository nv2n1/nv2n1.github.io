---
title: "Catalyst::ScriptRunner(3)"
name: "catalyst-scriptrunner"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-scriptrunner/"
description: "Catalyst::ScriptRunner – The Catalyst Framework script runner"
---

<p>Catalyst::ScriptRunner – The Catalyst Framework script runner</p> <h2>SYNOPSIS</h2>
<pre><code>    # Will run MyApp::Script::Server if it exists, otherwise
    # will run Catalyst::Script::Server.
    Catalyst::ScriptRunner-&gt;run('MyApp', 'Server');</code></pre><h2>DESCRIPTION</h2>
<p>This class is responsible for loading and running scripts, either in the application specific namespace (e.g. &quot;MyApp::Script::Server&quot;), or the Catalyst namespace (e.g. &quot;Catalyst::Script::Server&quot;).</p>
<p>If your application contains a custom script, then it will be used in preference to the generic script, and is expected to sub-class the standard script.</p> <h2>TRAIT LOADING</h2>
<p>Catalyst will automatically load and apply roles to the scripts in your application.</p>
<p>&quot;MyApp::TraitFor::Script&quot; will be loaded if present, and will be applied to <b>ALL</b> scripts.</p>
<p>&quot;MyApp::TraitFor::Script::XXXX&quot; will be loaded (if present) and for script individually.</p> <h2>METHODS</h2> <h3>run ($application_class, $scriptclass)</h3>
<p>Called with two parameters, the application class (e.g. MyApp) and the script class, (i.e. one of Server/FastCGI/CGI/Create/Test)</p> <h3>find_script_class ($appname, $script_name)</h3>
<p>Finds and loads the class for the script, trying the application specific script first, and falling back to the generic script. Returns the script which was loaded.</p> <h3>find_script_traits ($appname, @try)</h3>
<p>Finds and loads a set of traits. Returns the list of traits which were loaded.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
