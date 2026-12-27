---
title: "TAP::Harness::Env(3)"
name: "tap-harness-env"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-harness-env/"
description: "TAP::Harness::Env – Parsing harness related environmental variables where appropriate"
---

<p>TAP::Harness::Env – Parsing harness related environmental variables where appropriate</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code> my $harness = TAP::Harness::Env-&gt;create(\%extra_args)</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the environmental variables that Test::Harness uses with TAP::Harness, and instantiates the appropriate class with the appropriate arguments.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>create( \%args ) <p>This function reads the environment and generates an appropriate argument hash from it. If given any arguments in %extra_args, these will override the environmental defaults. In accepts &quot;harness_class&quot; (which defaults to &quot;TAP::Harness&quot;), and any argument the harness class accepts.</p> </dd>
</dl> <h2>ENVIRONMENTAL VARIABLES</h2>
<dl> 
<dt>&quot;HARNESS_PERL_SWITCHES&quot;</dt> 
<dd>Setting this adds perl command line switches to each test file run. <p>For example, &quot;HARNESS_PERL_SWITCHES=-T&quot; will turn on taint mode. &quot;HARNESS_PERL_SWITCHES=-MDevel::Cover&quot; will run &quot;Devel::Cover&quot; for each test.</p> </dd> 
<dt>&quot;HARNESS_VERBOSE&quot;</dt> 
<dd>If true, &quot;TAP::Harness&quot; will output the verbose results of running its tests.</dd> 
<dt>&quot;HARNESS_SUBCLASS&quot;</dt> 
<dd>Specifies a TAP::Harness subclass to be used in place of TAP::Harness.</dd> 
<dt>&quot;HARNESS_OPTIONS&quot;</dt> 
<dd>Provide additional options to the harness. Currently supported options are:</dd>
</dl> <dl> 
<dt>&quot;j&lt;n&gt;&quot;</dt> 
<dd>Run &lt;n&gt; (default 9) parallel jobs.</dd> 
<dt>&quot;c&quot;</dt> 
<dd>Try to color output. See &quot;new&quot; in TAP::Formatter::Base.</dd> 
<dt>&quot;a&lt;file.tgz&gt;&quot;</dt> 
<dd>Will use TAP::Harness::Archive as the harness class, and save the TAP to &quot;file.tgz&quot;</dd> 
<dt>&quot;fPackage-With-Dashes&quot;</dt> 
<dd>Set the formatter_class of the harness being run. Since the &quot;HARNESS_OPTIONS&quot; is separated by &quot;:&quot;, we use &quot;-&quot; instead.</dd>
</dl> <p>Multiple options may be separated by colons:</p>

<pre>    HARNESS_OPTIONS=j9:c make test
</pre> <dl> 
<dt>&quot;HARNESS_TIMER&quot;</dt> 
<dd>Setting this to true will make the harness display the number of milliseconds each test took. You can also use <i>prove</i>'s &quot;--timer&quot; switch.</dd> 
<dt>&quot;HARNESS_COLOR&quot;</dt> 
<dd>Attempt to produce color output.</dd> 
<dt>&quot;HARNESS_IGNORE_EXIT&quot;</dt> 
<dd>If set to a true value instruct &quot;TAP::Parser&quot; to ignore exit and wait status from test scripts.</dd>
</dl>
