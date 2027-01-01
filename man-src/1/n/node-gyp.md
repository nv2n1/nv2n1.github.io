---

title: "node-gyp(1)"
name: "node-gyp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-node-gyp/"
description: "node-gyp – native addon build tool for node"
---

<p><b>node-gyp</b> -- native addon build tool for node</p> <h2>SYNOPSIS</h2>
<pre><code>node-gyp &lt;command&gt; [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>node-gyp</b> is a cross-platform command-line tool for compiling native addon modules for Node.js, taking away the pain of dealing with the various differences in build platforms. It is the replacement to the <b>node-waf</b> program, which is removed since node 0.8. Native addons still using a <b>wscript</b> file should definitely add a <b>binding.gyp</b> file to support the latest versions of node.</p>
<p>Multiple target versions of node are supported (from node 0.6 to the next released version), regardless of what version of node is actually installed on your system; <b>node-gyp</b> downloads the necessary development files for the target version.</p> <h2>COMMANDS</h2>
<ul> <li><b>build</b> Invokes <b>make</b>/<b>msbuild.exe</b> and builds the native addon</li> <li><b>clean</b> Removes any the <b>build</b> dir if it exists</li> <li><b>configure</b> Generates project build files for the current platform</li> <li><b>rebuild</b> Runs <b>clean</b>, <b>configure</b> and <b>build</b> all in a row</li> <li><b>install</b> &lt;version&gt; Installs node development header files for the given version</li> <li><b>list</b> Lists the currently installed node development file versions</li> <li><b>remove</b> &lt;version&gt; Removes the node development header files for the given version</li>
</ul>
<dl> 
 

</dl> <h2>SEE ALSO</h2>
<p>README.md</p>
