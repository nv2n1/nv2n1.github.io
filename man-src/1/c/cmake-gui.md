---

title: "cmake-gui(1)"
name: "cmake-gui"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmake-gui/"
description: "cmake-gui – CMake GUI Command-Line Reference"
---

<p>cmake-gui – CMake GUI Command-Line Reference</p> <h2>SYNOPSIS</h2>
<pre><code>cmake-gui [&lt;options&gt;]
cmake-gui [&lt;options&gt;] -B &lt;path-to-build&gt; [-S &lt;path-to-source&gt;]
cmake-gui [&lt;options&gt;] &lt;path-to-source | path-to-existing-build&gt;
cmake-gui [&lt;options&gt;] --browse-manual [&lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmake-gui</b> executable is the CMake GUI. Project configuration settings may be specified interactively. Brief instructions are provided at the bottom of the window when the program is running.</p>
<p>CMake is a cross-platform build system generator. Projects specify their build process with platform-independent CMake listfiles included in each directory of a source tree with the name <b>CMakeLists.txt</b>. Users build a project by using CMake to generate a build system for a native tool on their platform.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-S &lt;path-to-source&gt;</b></dt> 
<dd>Path to root directory of the CMake project to build.</dd>
</dl><dl> 
<dt><b>-B &lt;path-to-build&gt;</b></dt> 
<dd>Path to directory which CMake will use as the root of build directory. <p>If the directory doesn't already exist CMake will make it.</p> </dd>
</dl><dl> 
<dt><b>--preset=&lt;preset-name&gt;</b></dt> 
<dd>Name of the preset to use from the project's <b>presets</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt; files, if it has them.</dd>
</dl><dl> 
<dt><b>--browse-manual [&lt;filename&gt;]</b></dt> 
<dd>Open the CMake reference manual in a browser and immediately exit. If <b>&lt;filename&gt;</b> is specified, open that file within the reference manual instead of <b>index.html</b>.</dd>
</dl><dl> 
<dt><b>-version[=json-v1] [&lt;file&gt;], --version[=json-v1] [&lt;file&gt;], /V[=json-v1] [&lt;file&gt;], /version[=json-v1] [&lt;file&gt;]</b></dt> 
<dd>Show program name/version banner and exit. If <b>json-v1</b> is specified, print extended version information in JSON format. The JSON output contains the versions for the CMake and its dependencies. The output is printed to a named <b>&lt;file&gt;</b> if given. <p>The JSON output format is described in machine-readable form by <b>this JSON schema</b>.</p> </dd>
</dl><dl> 
<dt><b>-h, -H, --help, -help, -usage, /?</b></dt> 
<dd>Print usage information and exit. <p>Usage describes the basic command line interface and its options.</p> </dd>
</dl><dl> 
<dt><b>--help &lt;keyword&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one CMake keyword. <p><b>&lt;keyword&gt;</b> can be a property, variable, command, policy, generator or module.</p> <p>The relevant manual entry for <b>&lt;keyword&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> <p>Changed in version 3.28: Prior to CMake 3.28, this option supported command names only.</p>  </dd>
</dl><dl> 
<dt><b>--help-full [&lt;file&gt;]</b></dt> 
<dd>Print all help manuals and exit. <p>All manuals are printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-manual &lt;man&gt; [&lt;file&gt;]</b></dt> 
<dd>Print one help manual and exit. <p>The specified manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-manual-list [&lt;file&gt;]</b></dt> 
<dd>List help manuals available and exit. <p>The list contains all manuals for which help may be obtained by using the <b>--help-manual</b> option followed by a manual name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-command &lt;cmd&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one command and exit. <p>The <b><a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)&gt; manual entry for <b>&lt;cmd&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-command-list [&lt;file&gt;]</b></dt> 
<dd>List commands with help available and exit. <p>The list contains all commands for which help may be obtained by using the <b>--help-command</b> option followed by a command name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-commands [&lt;file&gt;]</b></dt> 
<dd>Print cmake-commands manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-module &lt;mod&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one module and exit. <p>The <b><a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)&gt; manual entry for <b>&lt;mod&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-module-list [&lt;file&gt;]</b></dt> 
<dd>List modules with help available and exit. <p>The list contains all modules for which help may be obtained by using the <b>--help-module</b> option followed by a module name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-modules [&lt;file&gt;]</b></dt> 
<dd>Print cmake-modules manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-policy &lt;cmp&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one policy and exit. <p>The <b><a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)&gt; manual entry for <b>&lt;cmp&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-policy-list [&lt;file&gt;]</b></dt> 
<dd>List policies with help available and exit. <p>The list contains all policies for which help may be obtained by using the <b>--help-policy</b> option followed by a policy name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-policies [&lt;file&gt;]</b></dt> 
<dd>Print cmake-policies manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-property &lt;prop&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one property and exit. <p>The <b><a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)&gt; manual entries for <b>&lt;prop&gt;</b> are printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-property-list [&lt;file&gt;]</b></dt> 
<dd>List properties with help available and exit. <p>The list contains all properties for which help may be obtained by using the <b>--help-property</b> option followed by a property name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-properties [&lt;file&gt;]</b></dt> 
<dd>Print cmake-properties manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-variable &lt;var&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one variable and exit. <p>The <b><a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)&gt; manual entry for <b>&lt;var&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-variable-list [&lt;file&gt;]</b></dt> 
<dd>List variables with help available and exit. <p>The list contains all variables for which help may be obtained by using the <b>--help-variable</b> option followed by a variable name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-variables [&lt;file&gt;]</b></dt> 
<dd>Print cmake-variables manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><h2>SEE ALSO</h2>
<p>The following resources are available to get help using CMake:</p> <dl> 
<dt><b>Home Page</b></dt> 
<dd>&lt;https://cmake.org&gt; <p>The primary starting point for learning about CMake.</p> </dd> 
<dt><b>Online Documentation and Community Resources</b></dt> 
<dd>&lt;https://cmake.org/documentation&gt; <p>Links to available documentation and community resources may be found on this web page.</p> </dd> 
<dt><b>Discourse Forum</b></dt> 
<dd>&lt;https://discourse.cmake.org&gt; <p>The Discourse Forum hosts discussion and questions about CMake.</p> </dd>
</dl><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
