---
title: "App::FatPacker::Trace(3)"
name: "app-fatpacker-trace"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-fatpacker-trace/"
description: "App::FatPacker::Trace – Tracing module usage using compilation checking"
---

<p>App::FatPacker::Trace – Tracing module usage using compilation checking</p> <h2>SYNOPSIS</h2>
<pre><code>    # open STDERR for writing
    # will be like: open my $fh, '&gt;', '&amp;STDERR'...
    perl -MApp::FatPacker::Trace=&gt;&amp;STDERR myscript.pl
    # open a file for writing
    # will be like: open my $fh, '&gt;&gt;', 'fatpacker.trace'
    perl -MApp::FatPacker::Trace=&gt;&gt;fatpacker.trace myscript.pl</code></pre><h2>DESCRIPTION</h2>
<p>This module allows tracing the modules being used by your code. It does that using clever trickery using the &quot;import&quot; method, the &quot;CHECK&quot; block and B's &quot;minus_c&quot; function.</p>
<p>When App::FatPacker::Trace is being used, the <b>import()</b> method will call &quot;B::minus_c&quot; in order to set up the global compilation-only flag perl (the interpreter) has. This will prevent any other code from being run.</p>
<p>Then in the &quot;CHECK&quot; block which is reached at the end of the compilation phase (see perlmod), it will gather all modules that have been loaded, using %INC, and will write it to a file or to STDERR, determined by parameters sent to the &quot;import&quot; method.</p> <h2>METHODS</h2> <h3>import</h3>
<p>This method gets run when you just load App::FatPacker::Trace. It will note the current %INC and will set up the output to be written to, and raise the compilation-only flag, which will prevent anything from being run past that point. This flag cannot be unset, so this is most easily run from the command line as such:</p>

<pre>    perl -MApp::FatPacker::Trace [...]
</pre>
<p>You can control the parameters to the import using an equal sign, as such:</p>

<pre>    # send the parameter &quot;hello&quot;
    perl -MApp::FatPacker::Trace=hello [...]
    # send the parameter &quot;&gt;&amp;STDERR&quot;
    perl -MApp::FatPacker::Trace=&gt;&amp;STDERR [...]
</pre>
<p>The import method accepts a first parameter telling it which output to open and how. These are both sent in a single parameter.</p>

<pre>    # append to mytrace.txt
    perl -MApp::FatPacker::Trace=&gt;&gt;mytrace.txt myscript.pl
    # write to STDERR
    perl -MApp::FatPacker::Trace=&gt;&amp;STDERR myscript.pl
</pre>
<p>The import method accepts additional parameters of extra modules to load. It will then add these modules to the trace. This is helpful if you want to explicitly indicate additional modules to trace, even if they aren't used in your script. Perhaps you're conditionally using them, perhaps they're for additional features, perhaps they're loaded lazily, whatever the reason.</p>

<pre>    # Add Moo to the trace, even if you don't trace it in myscript.pl
    perl -MApp::FatPacker::Trace=&gt;&amp;STDERR,Moo myscript.pl
</pre>
