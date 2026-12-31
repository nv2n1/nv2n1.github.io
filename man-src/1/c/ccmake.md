---

title: "ccmake(1)"
name: "ccmake"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccmake/"
description: "ccmake – CMake Curses Dialog Command-Line Reference"
---

<p>ccmake – CMake Curses Dialog Command-Line Reference</p> <h2>SYNOPSIS</h2>
<pre><code>ccmake [&lt;options&gt;] -B &lt;path-to-build&gt; [-S &lt;path-to-source&gt;]
ccmake [&lt;options&gt;] &lt;path-to-source | path-to-existing-build&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ccmake</b> executable is the CMake curses interface. Project configuration settings may be specified interactively through this GUI. Brief instructions are provided at the bottom of the terminal when the program is running.</p>
<p>CMake is a cross-platform build system generator. Projects specify their build process with platform-independent CMake listfiles included in each directory of a source tree with the name <b>CMakeLists.txt</b>. Users build a project by using CMake to generate a build system for a native tool on their platform.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-S &lt;path-to-source&gt;</b></dt> 
<dd>Path to root directory of the CMake project to build.</dd>
</dl><dl> 
<dt><b>-B &lt;path-to-build&gt;</b></dt> 
<dd>Path to directory which CMake will use as the root of build directory. <p>If the directory doesn't already exist CMake will make it.</p> </dd>
</dl><dl> 
<dt><b>-C &lt;initial-cache&gt;</b></dt> 
<dd>Pre-load a script to populate the cache. <p>When CMake is first run in an empty build tree, it creates a <b>CMakeCache.txt</b> file and populates it with customizable settings for the project. This option may be used to specify a file from which to load cache entries before the first pass through the project's CMake listfiles. The loaded entries take priority over the project's default values. The given file should be a CMake script containing <b>set()</b> &lt;#command:set&gt; commands that use the <b>CACHE</b> option, not a cache-format file.</p> <p>References to <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt; and <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt; within the script evaluate to the top-level source and build tree.</p> </dd>
</dl><dl> 
<dt><b>-D &lt;var&gt;:&lt;type&gt;=&lt;value&gt;, -D &lt;var&gt;=&lt;value&gt;</b></dt> 
<dd>Create or update a CMake <b>CACHE</b> entry. <p>When CMake is first run in an empty build tree, it creates a <b>CMakeCache.txt</b> file and populates it with customizable settings for the project. This option may be used to specify a setting that takes priority over the project's default value. The option may be repeated for as many <b>CACHE</b> entries as desired.</p> <p>If the <b>:&lt;type&gt;</b> portion is given it must be one of the types specified by the <b>set()</b> &lt;#command:set&gt; command documentation for its <b>CACHE</b> signature. If the <b>:&lt;type&gt;</b> portion is omitted the entry will be created with no type if it does not exist with a type already. If a command in the project sets the type to <b>PATH</b> or <b>FILEPATH</b> then the <b>&lt;value&gt;</b> will be converted to an absolute path.</p> <p>This option may also be given as a single argument: <b>-D&lt;var&gt;:&lt;type&gt;=&lt;value&gt;</b> or <b>-D&lt;var&gt;=&lt;value&gt;</b>.</p> <p>It's important to note that the order of <b>-C</b> and <b>-D</b> arguments is significant. They will be carried out in the order they are listed, with the last argument taking precedence over the previous ones. For example, if you specify <b>-DCMAKE_BUILD_TYPE=Debug</b>, followed by a <b>-C</b> argument with a file that calls:</p> </dd>
</dl> 
<pre>set(CMAKE_BUILD_TYPE &quot;Release&quot; CACHE STRING &quot;&quot; FORCE)
</pre>
<p>then the <b>-C</b> argument will take precedence, and <b>CMAKE_BUILD_TYPE</b> will be set to <b>Release</b>. However, if the <b>-D</b> argument comes after the <b>-C</b> argument, it will be set to <b>Debug</b>.</p>
<p>If a <b>set(... CACHE ...)</b> call in the <b>-C</b> file does not use <b>FORCE</b>, and a <b>-D</b> argument sets the same variable, the <b>-D</b> argument will take precedence regardless of order because of the nature of non-<b>FORCE</b> <b>set(... CACHE ...)</b> calls.</p><dl> 
<dt><b>-U &lt;globbing_expr&gt;</b></dt> 
<dd>Remove matching entries from CMake <b>CACHE</b>. <p>This option may be used to remove one or more variables from the <b>CMakeCache.txt</b> file, globbing expressions using <b>*</b> and <b>?</b> are supported. The option may be repeated for as many <b>CACHE</b> entries as desired.</p> <p>Use with care, you can make your <b>CMakeCache.txt</b> non-working.</p> </dd>
</dl><dl> 
<dt><b>-G &lt;generator-name&gt;</b></dt> 
<dd>Specify a build system generator. <p>CMake may support multiple native build systems on certain platforms. A generator is responsible for generating a particular build system. Possible generator names are specified in the <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt; manual.</p> <p>If not specified, CMake checks the <b>CMAKE_GENERATOR</b> &lt;#envvar:CMAKE_GENERATOR&gt; environment variable and otherwise falls back to a builtin default selection.</p> </dd>
</dl><dl> 
<dt><b>-T &lt;toolset-spec&gt;</b></dt> 
<dd>Toolset specification for the generator, if supported. <p>Some CMake generators support a toolset specification to tell the native build system how to choose a compiler. See the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; variable for details.</p> </dd>
</dl><dl> 
<dt><b>-A &lt;platform-name&gt;</b></dt> 
<dd>Specify platform name if supported by generator. <p>Some CMake generators support a platform name to be given to the native build system to choose a compiler or SDK. See the <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable for details.</p> </dd>
</dl><dl> 
<dt><b>--toolchain &lt;path-to-file&gt;</b></dt> 
<dd>Added in version 3.21.  <p>Specify the cross compiling toolchain file, equivalent to setting <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable. Relative paths are interpreted as relative to the build directory, and if not found, relative to the source directory.</p> </dd>
</dl><dl> 
<dt><b>--install-prefix &lt;directory&gt;</b></dt> 
<dd>Added in version 3.21.  <p>Specify the installation directory, used by the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable. Must be an absolute path.</p> </dd>
</dl><dl> 
<dt><b>--project-file &lt;project-file-name&gt;</b></dt> 
<dd>Added in version 4.0.  <p>Specify an alternate project file name.</p> <p>This determines the top-level file processed by CMake when configuring a project, and the file processed by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt;.</p> <p>By default, this is <b>CMakeLists.txt</b>. If set to anything else, <b>CMakeLists.txt</b> will be used as a fallback whenever the specified file cannot be found within a project subdirectory.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This feature is intended for temporary use by developers during an incremental transition and not for publication of a final product. CMake will always emit a warning when the project file is anything other than <b>CMakeLists.txt</b>.</p><dl> 
<dt><b>-Wno-dev</b></dt> 
<dd>Suppress developer warnings. <p>Suppress warnings that are meant for the author of the <b>CMakeLists.txt</b> files. By default this will also turn off deprecation warnings.</p> </dd>
</dl><dl> 
<dt><b>-Wdev</b></dt> 
<dd>Enable developer warnings. <p>Enable warnings that are meant for the author of the <b>CMakeLists.txt</b> files. By default this will also turn on deprecation warnings.</p> </dd>
</dl><dl> 
<dt><b>-Wdeprecated</b></dt> 
<dd>Enable deprecated functionality warnings. <p>Enable warnings for usage of deprecated functionality, that are meant for the author of the <b>CMakeLists.txt</b> files.</p> </dd>
</dl><dl> 
<dt><b>-Wno-deprecated</b></dt> 
<dd>Suppress deprecated functionality warnings. <p>Suppress warnings for usage of deprecated functionality, that are meant for the author of the <b>CMakeLists.txt</b> files.</p> </dd>
</dl><dl> 
<dt><b>-Werror=&lt;what&gt;</b></dt> 
<dd>Treat CMake warnings as errors. <b>&lt;what&gt;</b> must be one of the following:</dd>
</dl> <dl> 
<dt><b><b>dev</b></b></dt> 
<dd>Make developer warnings errors. <p>Make warnings that are meant for the author of the <b>CMakeLists.txt</b> files errors. By default this will also turn on deprecated warnings as errors.</p> </dd> 
<dt><b><b>deprecated</b></b></dt> 
<dd>Make deprecated macro and function warnings errors. <p>Make warnings for usage of deprecated macros and functions, that are meant for the author of the <b>CMakeLists.txt</b> files, errors.</p> </dd>
</dl>
<dl> 
<dt><b>-Wno-error=&lt;what&gt;</b></dt> 
<dd>Do not treat CMake warnings as errors. <b>&lt;what&gt;</b> must be one of the following:</dd>
</dl> <dl> 
<dt><b><b>dev</b></b></dt> 
<dd>Make warnings that are meant for the author of the <b>CMakeLists.txt</b> files not errors. By default this will also turn off deprecated warnings as errors.</dd> 
<dt><b><b>deprecated</b></b></dt> 
<dd>Make warnings for usage of deprecated macros and functions, that are meant for the author of the <b>CMakeLists.txt</b> files, not errors.</dd>
</dl>
<dl> 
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
