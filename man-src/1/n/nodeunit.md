---

title: "nodeunit(1)"
name: "nodeunit"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nodeunit/"
description: "nodeunit – simple node.js unit testing tool"
---

<p><b>nodeunit</b> -- simple node.js unit testing tool</p> <h2>SYNOPSIS</h2>
<pre><code>nodeunit [options] &lt;file-or-directory&gt; [&lt;file-or-directory&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>Nodeunit is a simple unit testing tool based on the node.js assert module.</p>
<ul> <li>Simple to use</li> <li>Just export the tests from a module</li> <li>Helps you avoid common pitfalls when testing asynchronous code</li> <li>Easy to add test cases with setUp and tearDown functions if you wish</li> <li>Allows the use of mocks and stubs</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2><p> <b>--config FILE</b>: <br/> Load config options from a JSON file, allows the customisation <br/> of color schemes for the default test reporter etc. <br/> See bin/nodeunit.json for current available options.</p>
<p> <br/> <b>--reporter FILE</b>: <br/> You can set the test reporter to a custom module or on of the modules <br/> in nodeunit/lib/reporters, when omitted, the default test runner is used.</p>
<p> <br/> <b>--list-reporters</b>: <br/> List available build-in reporters.</p>
<p> <br/> <b>-h</b>, <b>--help</b>: <br/> Display the help and exit.</p>
<p> <br/> <b>-v</b>, <b>--version</b>: <br/> Output version information and exit.</p>
<p> <br/> <b>&lt;file-or-directory&gt;</b>: <br/> You can run nodeunit on specific files or on all <i>*.js</i> files inside <br/> a directory.</p> <h2>AUTHORS</h2>
<p>Written by Caolan McMahon and other nodeunit contributors. <br/> Contributors list: <i>http://github.com/caolan/nodeunit/contributors</i>.</p> <h2>REPORTING BUGS</h2>
<p>Report nodeunit bugs to <i>http://github.com/caolan/nodeunit/issues</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Caolan McMahon. <br/> Nodeunit has been released under the MIT license: <br/> <i>http://github.com/caolan/nodeunit/raw/master/LICENSE</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-node/">node</a>(1)</p>
