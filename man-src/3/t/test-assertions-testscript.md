---
title: "Test::Assertions::TestScript(3)"
name: "test-assertions-testscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-assertions-testscript/"
description: "Test::Assertions::TestScript – Base for test scripts"
---

<p>Test::Assertions::TestScript – Base for test scripts</p> <h2>SYNOPSIS</h2>
<pre><code>        use Test::Assertions::TestScript;
        use Module::To::Test qw( frobnicate );
        
        ASSERT(frobnicate(),"Frobnicate returns true");</code></pre><h2>DESCRIPTION</h2>
<p>Test::Assertions::TestScript provides a base for writing test scripts. It performs some common actions such as setting up the @INC path and parsing command-line options, specifically:</p>
<ul> <li>The lib and t/lib directories are added to @INC.</li> <li>The current directory is changed to the directory the script is in.</li> <li>Test script command-line options are parsed. (See &quot;COMMAND-LINE OPTIONS&quot;)</li> <li>The test set of functions from Test::Assertions are imported into your test script.</li>
</ul>
<p>Test::Assertions::TestScript makes certain assumptions about the filesystem layout of your project:</p>
<ul> <li>Modules that you are testing are in the lib directory of your project.</li> <li>Test scripts are in the t directory.</li> <li>There may also be a t/lib directory for any modules written for the test process.</li>
</ul>
<p>Test::Assertions::TestScript should be &quot;use&quot;d <b>before</b> any modules that you intend to test.</p> <h2>OPTIONS</h2>
<p>Options can be supplied to the import function. These should be placed after the &quot;use&quot; or &quot;import&quot;. For example</p>

<pre>        use Test::Assertions::TestScript( tests =&gt; 10, options =&gt; { 'b', \$opt_b })
</pre>
<p>The following options are defined:</p>
<dl> 
<dt>tests</dt> 
<dd>The number of tests to pass to &quot;plan tests&quot; from Test::Assertions. For example to tell Test::Assertions::TestScript that the script contains 42 tests:  <pre>  use Test::Assertions::TestScript tests =&gt; 42;
    </pre> </dd> 
<dt>options</dt> 
<dd>A hashref of additional options to capture via Getopt::Long. The &quot;options&quot; import parameter is passed verbatim to GetOptions, so something along the following lines is required in order to capture the &quot;-b&quot; command line option:  <pre>  use Test::Assertions::TestScript( options =&gt; { 'b' =&gt; \$opt_b } );
    </pre> </dd>
</dl> <h2>COMMAND-LINE OPTIONS</h2>
<p>A script based on Test::Assertions::TestScript will detect the following command line options.</p>
<dl> 
<dt>-t</dt> 
<dd>Shallow tracing. Traces are &quot;print&quot;ed and AutoImport is turned on.</dd> 
<dt>-T</dt> 
<dd>Deep tracing. Traces are &quot;print&quot;ed and AutoImport is turned on.</dd> 
<dt>--trace-module=MODULE</dt> 
<dd>Imports tracing into MODULE specifically. Can be specified multiple times.</dd> 
<dt>-s</dt> 
<dd>Save generated output. You will need to write the actual code to do this in your testscript, but you can inspect $Test::Assertions::TestScript::SAVE_OUTPUT to see whether this argument was given.</dd>
</dl>
<p>Be aware that all other command line options will be disregarded unless the &quot;options&quot; import parameter is used to capture them.</p> <h2>VERSION</h2>
<p>$Revision: 1.18 $</p> <h2>AUTHOR</h2>
<p>Colin Robertson &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005-6. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
