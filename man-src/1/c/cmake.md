---

title: "cmake(1)"
name: "cmake"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmake/"
description: "cmake – CMake Command-Line Reference"
---

<p>cmake – CMake Command-Line Reference</p> <h2>SYNOPSIS</h2>
<pre><code>Generate a Project Buildsystem
 cmake [&lt;options&gt;] -B &lt;path-to-build&gt; [-S &lt;path-to-source&gt;]
 cmake [&lt;options&gt;] &lt;path-to-source | path-to-existing-build&gt;
Build a Project
 cmake --build &lt;dir&gt; [&lt;options&gt;] [-- &lt;build-tool-options&gt;]
Install a Project
 cmake --install &lt;dir&gt; [&lt;options&gt;]
Open a Project
 cmake --open &lt;dir&gt;
Run a Script
 cmake [-D &lt;var&gt;=&lt;value&gt;]... -P &lt;cmake-script-file&gt;
Run a Command-Line Tool
 cmake -E &lt;command&gt; [&lt;options&gt;]
Run the Find-Package Tool
 cmake --find-package [&lt;options&gt;]
Run a Workflow Preset
 cmake --workflow &lt;options&gt;
View Help
 cmake --help[-&lt;topic&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmake</b> executable is the command-line interface of the cross-platform buildsystem generator CMake. The above Synopsis lists various actions the tool can perform as described in sections below.</p>
<p>To build a software project with CMake, Generate a Project Buildsystem. Optionally use <b>cmake</b> to Build a Project, Install a Project or just run the corresponding build tool (e.g. <b>make</b>) directly. <b>cmake</b> can also be used to View Help.</p>
<p>The other actions are meant for use by software developers writing scripts in the <b>CMake language</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt; to support their builds.</p>
<p>For graphical user interfaces that may be used in place of <b>cmake</b>, see <b>ccmake</b> &lt;#manual:<a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)&gt; and <b>cmake-gui</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt;. For command-line interfaces to the CMake testing and packaging facilities, see <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; and <b>cpack</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt;.</p>
<p>For more information on CMake at large, see also the links at the end of this manual.</p> <h2>INTRODUCTION TO CMAKE BUILDSYSTEMS</h2>
<p>A <i>buildsystem</i> describes how to build a project's executables and libraries from its source code using a <i>build tool</i> to automate the process. For example, a buildsystem may be a <b>Makefile</b> for use with a command-line <b>make</b> tool or a project file for an Integrated Development Environment (IDE). In order to avoid maintaining multiple such buildsystems, a project may specify its buildsystem abstractly using files written in the <b>CMake language</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt;. From these files CMake generates a preferred buildsystem locally for each user through a backend called a <i>generator</i>.</p>
<p>To generate a buildsystem with CMake, the following must be selected:</p> <dl> 
<dt><b>Source Tree</b></dt> 
<dd>The top-level directory containing source files provided by the project. The project specifies its buildsystem using files as described in the <b><a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt; manual, starting with a top-level file named <b>CMakeLists.txt</b>. These files specify build targets and their dependencies as described in the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual.</dd> 
<dt><b>Build Tree</b></dt> 
<dd>The top-level directory in which buildsystem files and build output artifacts (e.g. executables and libraries) are to be stored. CMake will write a <b>CMakeCache.txt</b> file to identify the directory as a build tree and store persistent information such as buildsystem configuration options. <p>To maintain a pristine source tree, perform an <i>out-of-source</i> build by using a separate dedicated build tree. An <i>in-source</i> build in which the build tree is placed in the same directory as the source tree is also supported, but discouraged.</p> </dd> 
<dt><b>Generator</b></dt> 
<dd>This chooses the kind of buildsystem to generate. See the <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt; manual for documentation of all generators. Run <b>cmake --help</b> to see a list of generators available locally. Optionally use the <b>-G</b> option below to specify a generator, or simply accept the default CMake chooses for the current platform. <p>When using one of the Command-Line Build Tool Generators &lt;#command-line-build-tool-generators&gt; CMake expects that the environment needed by the compiler toolchain is already configured in the shell. When using one of the IDE Build Tool Generators &lt;#ide-build-tool-generators&gt;, no particular environment is needed.</p> </dd>
</dl><h2>GENERATE A PROJECT BUILDSYSTEM</h2>
<p>Run CMake with one of the following command signatures to specify the source and build trees and generate a buildsystem:</p>
<p><b>cmake [&lt;options&gt;] -B &lt;path-to-build&gt; [-S &lt;path-to-source&gt;]</b></p> <p>Added in version 3.13.</p>
<p>Uses <b>&lt;path-to-build&gt;</b> as the build tree and <b>&lt;path-to-source&gt;</b> as the source tree. The specified paths may be absolute or relative to the current working directory. The source tree must contain a <b>CMakeLists.txt</b> file. The build tree will be created automatically if it does not already exist. For example:</p> 
<pre>$ cmake -S src -B build
</pre>
<dl> 
<dt><b><b>cmake [&lt;options&gt;] &lt;path-to-source&gt;</b></b></dt> 
<dd>Uses the current working directory as the build tree, and <b>&lt;path-to-source&gt;</b> as the source tree. The specified path may be absolute or relative to the current working directory. The source tree must contain a <b>CMakeLists.txt</b> file and must <i>not</i> contain a <b>CMakeCache.txt</b> file because the latter identifies an existing build tree. For example:</dd>
</dl> 
<pre>$ mkdir build ; cd build
$ cmake ../src
</pre>
<dl> 
<dt><b><b>cmake [&lt;options&gt;] &lt;path-to-existing-build&gt;</b></b></dt> 
<dd>Uses <b>&lt;path-to-existing-build&gt;</b> as the build tree, and loads the path to the source tree from its <b>CMakeCache.txt</b> file, which must have already been generated by a previous run of CMake. The specified path may be absolute or relative to the current working directory. For example:</dd>
</dl> 
<pre>$ cd build
$ cmake .
</pre>
<p>In all cases the <b>&lt;options&gt;</b> may be zero or more of the Options below.</p>
<p>The above styles for specifying the source and build trees may be mixed. Paths specified with <b>-S</b> or <b>-B</b> are always classified as source or build trees, respectively. Paths specified with plain arguments are classified based on their content and the types of paths given earlier. If only one type of path is given, the current working directory (cwd) is used for the other. For example:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Command Line</td> <td style="border-right-style: solid;">Source Dir</td> <td>Build Dir</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmake -B build</b></td> <td style="border-right-style: solid;"><i>cwd</i></td> <td><b>build</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmake -B build src</b></td> <td style="border-right-style: solid;"><b>src</b></td> <td><b>build</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmake -B build -S src</b></td> <td style="border-right-style: solid;"><b>src</b></td> <td><b>build</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmake src</b></td> <td style="border-right-style: solid;"><b>src</b></td> <td><i>cwd</i></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmake build</b> (existing)</td> <td style="border-right-style: solid;"><i>loaded</i></td> <td><b>build</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmake -S src</b></td> <td style="border-right-style: solid;"><b>src</b></td> <td><i>cwd</i></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmake -S src build</b></td> <td style="border-right-style: solid;"><b>src</b></td> <td><b>build</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>cmake -S src -B build</b></td> <td style="border-right-style: solid;"><b>src</b></td> <td><b>build</b></td> </tr>
</table>
<p>Changed in version 3.23: CMake warns when multiple source paths are specified. This has never been officially documented or supported, but older versions accidentally accepted multiple source paths and used the last path specified. Avoid passing multiple source path arguments.</p>

<p>After generating a buildsystem one may use the corresponding native build tool to build the project. For example, after using the <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt; generator one may run <b>make</b> directly:</p> 
<pre>$ make
$ make install
</pre>
<p>Alternatively, one may use <b>cmake</b> to Build a Project by automatically choosing and invoking the appropriate native build tool.</p> <h3>Options</h3> <dl> 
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
<dt><b>--fresh</b></dt> 
<dd>Added in version 3.24.  <p>Perform a fresh configuration of the build tree. This removes any existing <b>CMakeCache.txt</b> file and associated <b>CMakeFiles/</b> directory, and recreates them from scratch.</p> <p>Changed in version 3.30: For dependencies previously populated by <b>FetchContent</b> &lt;#module:FetchContent&gt; with the <b>NEW</b> setting for policy <b>CMP0168</b> &lt;#policy:CMP0168&gt;, their stamp and script files from any previous run will be removed. The download, update, and patch steps will therefore be forced to re-execute.</p>  </dd>
</dl><dl> 
<dt><b>-L[A][H]</b></dt> 
<dd>List non-advanced cached variables. <p>List <b>CACHE</b> variables will run CMake and list all the variables from the CMake <b>CACHE</b> that are not marked as <b>INTERNAL</b> or <b>ADVANCED</b> &lt;#prop_cache:ADVANCED&gt;. This will effectively display current CMake settings, which can then be changed with <b>-D</b> option. Changing some of the variables may result in more variables being created. If <b>A</b> is specified, then it will display also advanced variables. If <b>H</b> is specified, it will also display help for each variable.</p> </dd>
</dl><dl> 
<dt><b>-LR[A][H] &lt;regex&gt;</b></dt> 
<dd>Added in version 3.31.  <p>Show specific non-advanced cached variables</p> <p>Show non-<b>INTERNAL</b> nor <b>ADVANCED</b> &lt;#prop_cache:ADVANCED&gt; variables from the CMake <b>CACHE</b> that match the given regex. If <b>A</b> is specified, then it will also show advanced variables. If <b>H</b> is specified, it will also display help for each variable.</p> </dd>
</dl><dl> 
<dt><b>-N</b></dt> 
<dd>View mode only. <p>Only load the cache. Do not actually run configure and generate steps.</p> </dd>
</dl><dl> 
<dt><b>--graphviz=&lt;file&gt;</b></dt> 
<dd>Generate Graphviz &lt;https://www.graphviz.org/&gt; of dependencies <p>This option generates a graphviz input file that will contain all the library and executable dependencies in the project showing the dependencies between the targets in a project, as well as external libraries which are linked against.</p> <p>When running CMake with the <b>--graphviz=foo.dot</b> option, it produces:</p> </dd>
</dl> <ul> <li>a <b>foo.dot</b> file, showing all dependencies in the project</li> <li>a <b>foo.dot.&lt;target&gt;</b> file for each target, showing on which other targets it depends</li> <li>a <b>foo.dot.&lt;target&gt;.dependers</b> file for each target, showing which other targets depend on it</li>
</ul>
<p>Those .dot files can be converted to images using the <i>dot</i> command from the Graphviz package:</p> 
<pre>dot -Tpng -o foo.png foo.dot
</pre>
<p>Added in version 3.10: The different dependency types <b>PUBLIC</b>, <b>INTERFACE</b> and <b>PRIVATE</b> are represented as solid, dashed and dotted edges.</p>

<p>Variables specific to the Graphviz support</p>
<p>The resulting graphs can be huge. The look and content of the generated graphs can be controlled using the file <b>CMakeGraphVizOptions.cmake</b>. This file is first searched in <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;, and then in <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;. If found, the variables set in it are used to adjust options for the generated Graphviz files.</p> <dl> 
<dt><b>GRAPHVIZ_GRAPH_NAME</b></dt> 
<dd>The graph name.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: value of <b>CMAKE_PROJECT_NAME</b> &lt;#variable:CMAKE_PROJECT_NAME&gt;</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_GRAPH_HEADER</b></dt> 
<dd>The header written at the top of the Graphviz files.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: &quot;node [ fontsize = &quot;12&quot; ];&quot;</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_NODE_PREFIX</b></dt> 
<dd>The prefix for each node in the Graphviz files.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: &quot;node&quot;</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_EXECUTABLES</b></dt> 
<dd>Set to FALSE to exclude executables from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_STATIC_LIBS</b></dt> 
<dd>Set to FALSE to exclude static libraries from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_SHARED_LIBS</b></dt> 
<dd>Set to FALSE to exclude shared libraries from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_MODULE_LIBS</b></dt> 
<dd>Set to FALSE to exclude module libraries from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_INTERFACE_LIBS</b></dt> 
<dd>Set to FALSE to exclude interface libraries from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_OBJECT_LIBS</b></dt> 
<dd>Set to FALSE to exclude object libraries from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_UNKNOWN_LIBS</b></dt> 
<dd>Set to FALSE to exclude unknown libraries from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_EXTERNAL_LIBS</b></dt> 
<dd>Set to FALSE to exclude external libraries from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_CUSTOM_TARGETS</b></dt> 
<dd>Set to TRUE to include custom targets in the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: FALSE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_IGNORE_TARGETS</b></dt> 
<dd>A list of regular expressions for names of targets to exclude from the generated graphs.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: empty</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_GENERATE_PER_TARGET</b></dt> 
<dd>Set to FALSE to not generate per-target graphs <b>foo.dot.&lt;target&gt;</b>.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>

<dl> 
<dt><b>GRAPHVIZ_GENERATE_DEPENDERS</b></dt> 
<dd>Set to FALSE to not generate depender graphs <b>foo.dot.&lt;target&gt;.dependers</b>.</dd>
</dl> <ul> <li>Mandatory: NO</li> <li>Default: TRUE</li>
</ul>
<dl> 
<dt><b>--system-information [file]</b></dt> 
<dd>Dump information about this system. <p>Dump a wide range of information about the current system. If run from the top of a binary tree for a CMake project it will dump additional information such as the cache, log files etc.</p> </dd>
</dl><dl> 
<dt><b>--print-config-dir</b></dt> 
<dd>Added in version 3.31.  <p>Print CMake config directory for user-wide FileAPI queries.</p> <p>See <b>CMAKE_CONFIG_DIR</b> &lt;#envvar:CMAKE_CONFIG_DIR&gt; for more details.</p> </dd>
</dl><dl> 
<dt><b>--log-level=&lt;level&gt;</b></dt> 
<dd>Added in version 3.16.  <p>Set the log <b>&lt;level&gt;</b>.</p> <p>The <b>message()</b> &lt;#command:message&gt; command will only output messages of the specified log level or higher. The valid log levels are <b>ERROR</b>, <b>WARNING</b>, <b>NOTICE</b>, <b>STATUS</b> (default), <b>VERBOSE</b>, <b>DEBUG</b>, or <b>TRACE</b>.</p> <p>To make a log level persist between CMake runs, set <b>CMAKE_MESSAGE_LOG_LEVEL</b> &lt;#variable:CMAKE_MESSAGE_LOG_LEVEL&gt; as a cache variable instead. If both the command line option and the variable are given, the command line option takes precedence.</p> <p>For backward compatibility reasons, <b>--loglevel</b> is also accepted as a synonym for this option.</p> <p>Added in version 3.25: See the <b>cmake_language()</b> &lt;#command:cmake_language&gt; command for a way to query the current message logging level &lt;#query-message-log-level&gt;.</p>  </dd>
</dl><dl> 
<dt><b>--log-context</b></dt> 
<dd>Enable the <b>message()</b> &lt;#command:message&gt; command outputting context attached to each message. <p>This option turns on showing context for the current CMake run only. To make showing the context persistent for all subsequent CMake runs, set <b>CMAKE_MESSAGE_CONTEXT_SHOW</b> &lt;#variable:CMAKE_MESSAGE_CONTEXT_SHOW&gt; as a cache variable instead. When this command line option is given, <b>CMAKE_MESSAGE_CONTEXT_SHOW</b> &lt;#variable:CMAKE_MESSAGE_CONTEXT_SHOW&gt; is ignored.</p> </dd>
</dl><dl> 
<dt><b>--sarif-output=&lt;path&gt;</b></dt> 
<dd>Added in version 4.0.  <p>Enable logging of diagnostic messages produced by CMake in the SARIF format.</p> <p>Write diagnostic messages to a SARIF file at the path specified. Projects can also set <b>CMAKE_EXPORT_SARIF</b> &lt;#variable:CMAKE_EXPORT_SARIF&gt; to <b>ON</b> to enable this feature for a build tree.</p> </dd>
</dl><dl> 
<dt><b>--debug-trycompile</b></dt> 
<dd>Do not delete the files and directories created for <b>try_compile()</b> &lt;#command:try_compile&gt; / <b>try_run()</b> &lt;#command:try_run&gt; calls. This is useful in debugging failed checks. <p>Note that some uses of <b>try_compile()</b> &lt;#command:try_compile&gt; may use the same build tree, which will limit the usefulness of this option if a project executes more than one <b>try_compile()</b> &lt;#command:try_compile&gt;. For example, such uses may change results as artifacts from a previous try-compile may cause a different test to either pass or fail incorrectly. This option is best used only when debugging.</p> <p>(With respect to the preceding, the <b>try_run()</b> &lt;#command:try_run&gt; command is effectively a <b>try_compile()</b> &lt;#command:try_compile&gt;. Any combination of the two is subject to the potential issues described.)</p> <p>Added in version 3.25: When this option is enabled, every try-compile check prints a log message reporting the directory in which the check is performed.</p>  </dd>
</dl><dl> 
<dt><b>--debug-output</b></dt> 
<dd>Put cmake in a debug mode. <p>Print extra information during the cmake run like stack traces with <b>message(SEND_ERROR)</b> &lt;#command:message&gt; calls.</p> </dd>
</dl><dl> 
<dt><b>--debug-find</b></dt> 
<dd>Added in version 3.17.  <p>Put cmake find commands in a debug mode.</p> <p>Print extra find call information during the cmake run to standard error. Output is designed for human consumption and not for parsing. See also the <b>CMAKE_FIND_DEBUG_MODE</b> &lt;#variable:CMAKE_FIND_DEBUG_MODE&gt; variable for debugging a more local part of the project.</p> </dd>
</dl><dl> 
<dt><b>--debug-find-pkg=&lt;pkg&gt;[,...]</b></dt> 
<dd>Added in version 3.23.  <p>Put cmake find commands in a debug mode when running under calls to <b>find_package(&lt;pkg&gt;)</b> &lt;#command:find_package&gt;, where <b>&lt;pkg&gt;</b> is an entry in the given comma-separated list of case-sensitive package names.</p> <p>Like <b>--debug-find</b>, but limiting scope to the specified packages.</p> </dd>
</dl><dl> 
<dt><b>--debug-find-var=&lt;var&gt;[,...]</b></dt> 
<dd>Added in version 3.23.  <p>Put cmake find commands in a debug mode when called with <b>&lt;var&gt;</b> as the result variable, where <b>&lt;var&gt;</b> is an entry in the given comma-separated list.</p> <p>Like <b>--debug-find</b>, but limiting scope to the specified variable names.</p> </dd>
</dl><dl> 
<dt><b>--trace</b></dt> 
<dd>Put cmake in trace mode. <p>Print a trace of all calls made and from where.</p> </dd>
</dl><dl> 
<dt><b>--trace-expand</b></dt> 
<dd>Put cmake in trace mode. <p>Like <b>--trace</b>, but with variables expanded.</p> </dd>
</dl><dl> 
<dt><b>--trace-format=&lt;format&gt;</b></dt> 
<dd>Added in version 3.17.  <p>Put cmake in trace mode and sets the trace output format.</p> <p><b>&lt;format&gt;</b> can be one of the following values.</p> </dd>
</dl> <dl> 
<dt><b><b>human</b></b></dt> 
<dd>Prints each trace line in a human-readable format. This is the default format.</dd> 
<dt><b><b>json-v1</b></b></dt> 
<dd>Prints each line as a separate JSON document. Each document is separated by a newline (<b>\n</b>). It is guaranteed that no newline characters will be present inside a JSON document. <p>JSON trace format</p> </dd>
</dl> 
<pre>{
  &quot;file&quot;: &quot;/full/path/to/the/CMake/file.txt&quot;,
  &quot;line&quot;: 0,
  &quot;cmd&quot;: &quot;add_executable&quot;,
  &quot;args&quot;: [&quot;foo&quot;, &quot;bar&quot;],
  &quot;time&quot;: 1579512535.9687231,
  &quot;frame&quot;: 2,
  &quot;global_frame&quot;: 4
}
</pre>
<p>The members are:</p> <dl> 
<dt><b><b>file</b></b></dt> 
<dd>The full path to the CMake source file where the function was called.</dd> 
<dt><b><b>line</b></b></dt> 
<dd>The line in <b>file</b> where the function call begins.</dd> 
<dt><b><b>line_end</b></b></dt> 
<dd>If the function call spans multiple lines, this field will be set to the line where the function call ends. If the function calls spans a single line, this field will be unset. This field was added in minor version 2 of the <b>json-v1</b> format.</dd> 
<dt><b><b>defer</b></b></dt> 
<dd>Optional member that is present when the function call was deferred by <b>cmake_language(DEFER)</b> &lt;#defer&gt;. If present, its value is a string containing the deferred call <b>&lt;id&gt;</b>.</dd> 
<dt><b><b>cmd</b></b></dt> 
<dd>The name of the function that was called.</dd> 
<dt><b><b>args</b></b></dt> 
<dd>A string list of all function parameters.</dd> 
<dt><b><b>time</b></b></dt> 
<dd>Timestamp (seconds since epoch) of the function call.</dd> 
<dt><b><b>frame</b></b></dt> 
<dd>Stack frame depth of the function that was called, within the context of the <b>CMakeLists.txt</b> being processed currently.</dd> 
<dt><b><b>global_frame</b></b></dt> 
<dd>Stack frame depth of the function that was called, tracked globally across all <b>CMakeLists.txt</b> files involved in the trace. This field was added in minor version 2 of the <b>json-v1</b> format.</dd>
</dl>
<p>Additionally, the first JSON document outputted contains the <b>version</b> key for the current major and minor version of the</p>
<p>JSON version format</p> 
<pre>{
  &quot;version&quot;: {
    &quot;major&quot;: 1,
    &quot;minor&quot;: 2
  }
}
</pre>
<p>The members are:</p> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>Indicates the version of the JSON format. The version has a major and minor components following semantic version conventions.</dd>
</dl>
<dl> 
<dt><b>--trace-source=&lt;file&gt;</b></dt> 
<dd>Put cmake in trace mode, but output only lines of a specified file. <p>Multiple options are allowed.</p> </dd>
</dl><dl> 
<dt><b>--trace-redirect=&lt;file&gt;</b></dt> 
<dd>Put cmake in trace mode and redirect trace output to a file instead of stderr.</dd>
</dl><dl> 
<dt><b>--warn-uninitialized</b></dt> 
<dd>Warn about uninitialized values. <p>Print a warning when an uninitialized variable is used.</p> </dd>
</dl><dl> 
<dt><b>--warn-unused-vars</b></dt> 
<dd>Does nothing. In CMake versions 3.2 and below this enabled warnings about unused variables. In CMake versions 3.3 through 3.18 the option was broken. In CMake 3.19 and above the option has been removed.</dd>
</dl><dl> 
<dt><b>--no-warn-unused-cli</b></dt> 
<dd>Don't warn about command line options. <p>Don't find variables that are declared on the command line, but not used.</p> </dd>
</dl><dl> 
<dt><b>--check-system-vars</b></dt> 
<dd>Find problems with variable usage in system files. <p>Normally, unused and uninitialized variables are searched for only in <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt; and <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;. This flag tells CMake to warn about other files as well.</p> </dd>
</dl><dl> 
<dt><b>--compile-no-warning-as-error</b></dt> 
<dd>Added in version 3.24.  <p>Ignore target property <b>COMPILE_WARNING_AS_ERROR</b> &lt;#prop_tgt:COMPILE_WARNING_AS_ERROR&gt; and variable <b>CMAKE_COMPILE_WARNING_AS_ERROR</b> &lt;#variable:CMAKE_COMPILE_WARNING_AS_ERROR&gt;, preventing warnings from being treated as errors on compile.</p> </dd>
</dl><dl> 
<dt><b>--link-no-warning-as-error</b></dt> 
<dd>Added in version 4.0.  <p>Ignore target property <b>LINK_WARNING_AS_ERROR</b> &lt;#prop_tgt:LINK_WARNING_AS_ERROR&gt; and variable <b>CMAKE_LINK_WARNING_AS_ERROR</b> &lt;#variable:CMAKE_LINK_WARNING_AS_ERROR&gt;, preventing warnings from being treated as errors on link.</p> </dd>
</dl><dl> 
<dt><b>--profiling-output=&lt;path&gt;</b></dt> 
<dd>Added in version 3.18.  <p>Used in conjunction with <b>--profiling-format</b> to output to a given path.</p> </dd>
</dl><dl> 
<dt><b>--profiling-format=&lt;file&gt;</b></dt> 
<dd>Enable the output of profiling data of CMake script in the given format. <p>This can aid performance analysis of CMake scripts executed. Third party applications should be used to process the output into human readable format.</p> <p>Currently supported values are: <b>google-trace</b> Outputs in Google Trace Format, which can be parsed by the &lt;about:tracing&gt; tab of Google Chrome or using a plugin for a tool like Trace Compass.</p> </dd>
</dl><dl> 
<dt><b>--preset &lt;preset&gt;, --preset=&lt;preset&gt;</b></dt> 
<dd>Reads a <b>preset</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt; from <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> files, which must be located in the same directory as the top level <b>CMakeLists.txt</b> file. The preset may specify the generator, the build directory, a list of variables, and other arguments to pass to CMake. At least one of <b>CMakePresets.json</b> or <b>CMakeUserPresets.json</b> must be present. The <b>CMake GUI</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; also recognizes and supports <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> files. For full details on these files, see <b><a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt;. <p>The presets are read before all other command line options, although the <b>-S</b> option can be used to specify the source directory containing the <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> files. If <b>-S</b> is not given, the current directory is assumed to be the top level source directory and must contain the presets files. The options specified by the chosen preset (variables, generator, etc.) can all be overridden by manually specifying them on the command line. For example, if the preset sets a variable called <b>MYVAR</b> to <b>1</b>, but the user sets it to <b>2</b> with a <b>-D</b> argument, the value <b>2</b> is preferred.</p> <p>Added in version 3.21: The <b>-B</b> option may optionally be specified with a different binary directory than the one specified by the <b>binaryDir</b> key of the configure preset.</p>  </dd>
</dl><dl> 
<dt><b>--list-presets[=&lt;type&gt;]</b></dt> 
<dd>Lists the available presets of the specified <b>&lt;type&gt;</b>. Valid values for <b>&lt;type&gt;</b> are <b>configure</b>, <b>build</b>, <b>test</b>, <b>package</b>, or <b>all</b>. If <b>&lt;type&gt;</b> is omitted, <b>configure</b> is assumed. The current working directory must contain CMake preset files unless the <b>-S</b> option is used to specify a different top level source directory.</dd>
</dl><dl> 
<dt><b>--debugger</b></dt> 
<dd>Enables interactive debugging of the CMake language. CMake exposes a debugging interface on the pipe named by <b>--debugger-pipe</b> that conforms to the Debug Adapter Protocol &lt;https://microsoft.github.io/debug-adapter-protocol/&gt; specification with the following modifications. <p>The <b>initialize</b> response includes an additional field named <b>cmakeVersion</b> which specifies the version of CMake being debugged.</p> <p>Debugger initialize response</p> </dd>
</dl> 
<pre>{
  &quot;cmakeVersion&quot;: {
    &quot;major&quot;: 3,
    &quot;minor&quot;: 27,
    &quot;patch&quot;: 0,
    &quot;full&quot;: &quot;3.27.0&quot;
  }
}
</pre>
<p>The members are:</p> <dl> 
<dt><b><b>major</b></b></dt> 
<dd>An integer specifying the major version number.</dd> 
<dt><b><b>minor</b></b></dt> 
<dd>An integer specifying the minor version number.</dd> 
<dt><b><b>patch</b></b></dt> 
<dd>An integer specifying the patch version number.</dd> 
<dt><b><b>full</b></b></dt> 
<dd>A string specifying the full CMake version.</dd>
</dl>
<dl> 
<dt><b>--debugger-pipe &lt;pipe name&gt;, --debugger-pipe=&lt;pipe name&gt;</b></dt> 
<dd>Name of the pipe (on Windows) or domain socket (on Unix) to use for debugger communication.</dd>
</dl><dl> 
<dt><b>--debugger-dap-log &lt;log path&gt;, --debugger-dap-log=&lt;log path&gt;</b></dt> 
<dd>Logs all debugger communication to the specified file.</dd>
</dl><h2>BUILD A PROJECT</h2>
<p>CMake provides a command-line signature to build an already-generated project binary tree:</p> 
<pre>cmake --build &lt;dir&gt;             [&lt;options&gt;] [-- &lt;build-tool-options&gt;]
cmake --build --preset &lt;preset&gt; [&lt;options&gt;] [-- &lt;build-tool-options&gt;]
</pre>
<p>This abstracts a native build tool's command-line interface with the following options:</p> <dl> 
<dt><b>--build &lt;dir&gt;</b></dt> 
<dd>Project binary directory to be built. This is required (unless a preset is specified) and must be first.</dd>
</dl><dl> 
<dt><b>--preset &lt;preset&gt;, --preset=&lt;preset&gt;</b></dt> 
<dd>Use a build preset to specify build options. The project binary directory is inferred from the <b>configurePreset</b> key unless a directory is specified after <b>--build</b>. The current working directory must contain CMake preset files. See <b>preset</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt; for more details. <p>Added in version 4.3: <b>cmake --build</b> now supports specifying a build directory and preset together.</p>  </dd>
</dl><dl> 
<dt><b>--list-presets</b></dt> 
<dd>Lists the available build presets. The current working directory must contain CMake preset files.</dd>
</dl><dl> 
<dt><b>-j [&lt;jobs&gt;], --parallel [&lt;jobs&gt;]</b></dt> 
<dd>Added in version 3.12.  <p>The maximum number of concurrent processes to use when building. If <b>&lt;jobs&gt;</b> is omitted the native build tool's default number is used.</p> <p>The <b>CMAKE_BUILD_PARALLEL_LEVEL</b> &lt;#envvar:CMAKE_BUILD_PARALLEL_LEVEL&gt; environment variable, if set, specifies a default parallel level when this option is not given.</p> <p>Some native build tools always build in parallel. The use of <b>&lt;jobs&gt;</b> value of <b>1</b> can be used to limit to a single job.</p> </dd>
</dl><dl> 
<dt><b>-t &lt;tgt&gt;..., --target &lt;tgt&gt;...</b></dt> 
<dd>Build <b>&lt;tgt&gt;</b> instead of the default target. Multiple targets may be given, separated by spaces.</dd>
</dl><dl> 
<dt><b>--config &lt;cfg&gt;</b></dt> 
<dd>For multi-configuration tools, choose configuration <b>&lt;cfg&gt;</b>.</dd>
</dl><dl> 
<dt><b>--clean-first</b></dt> 
<dd>Build target <b>clean</b> first, then build. (To clean only, use <b>--target clean</b>.)</dd>
</dl><dl> 
<dt><b>--resolve-package-references=&lt;value&gt;</b></dt> 
<dd>Added in version 3.23.  <p>Resolve remote package references from external package managers (e.g. NuGet) before build. When <b>&lt;value&gt;</b> is set to <b>on</b> (default), packages will be restored before building a target. When <b>&lt;value&gt;</b> is set to <b>only</b>, the packages will be restored, but no build will be performed. When <b>&lt;value&gt;</b> is set to <b>off</b>, no packages will be restored.</p> <p>If the target does not define any package references, this option does nothing.</p> <p>This setting can be specified in a build preset (using <b>resolvePackageReferences</b>). The preset setting will be ignored, if this command line option is specified.</p> <p>If no command line parameter or preset option are provided, an environment- specific cache variable will be evaluated to decide, if package restoration should be performed.</p> <p>When using Visual Studio Generators &lt;#visual-studio-generators&gt;, package references are defined using the <b>VS_PACKAGE_REFERENCES</b> &lt;#prop_tgt:VS_PACKAGE_REFERENCES&gt; property. Package references are restored using NuGet. It can be disabled by setting the <b>CMAKE_VS_NUGET_PACKAGE_RESTORE</b> variable to <b>OFF</b>.</p> </dd>
</dl><dl> 
<dt><b>--use-stderr</b></dt> 
<dd>Ignored. Behavior is default in CMake &gt;= 3.0.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output - if supported - including the build commands to be executed. <p>This option can be omitted if <b>VERBOSE</b> &lt;#envvar:VERBOSE&gt; environment variable or <b>CMAKE_VERBOSE_MAKEFILE</b> &lt;#variable:CMAKE_VERBOSE_MAKEFILE&gt; cached variable is set.</p> </dd>
</dl><dl> 
<dt><b>--</b></dt> 
<dd>Pass remaining options to the native tool.</dd>
</dl><p>Run <b>cmake --build</b> with no options for quick help.</p> <h3>Generator-Specific Build Tool Behavior</h3>
<p><b>cmake --build</b> has special behavior with some generators:</p>
<p><b>Xcode</b> &lt;#generator:Xcode&gt;</p> <p>Added in version 4.1: If a third-party tool has written a <b>.xcworkspace</b> next to the CMake-generated <b>.xcodeproj</b>, <b>cmake --build</b> drives the build through the workspace instead.</p>
<h2>INSTALL A PROJECT</h2>
<p>CMake provides a command-line signature to install an already-generated project binary tree:</p> 
<pre>cmake --install &lt;dir&gt; [&lt;options&gt;]
</pre>
<p>This may be used after building a project to run installation without using the generated build system or the native build tool. The options are:</p> <dl> 
<dt><b>--install &lt;dir&gt;</b></dt> 
<dd>Project binary directory to install. This is required and must be first.</dd>
</dl><dl> 
<dt><b>--config &lt;cfg&gt;</b></dt> 
<dd>For multi-configuration generators, choose configuration <b>&lt;cfg&gt;</b>.</dd>
</dl><dl> 
<dt><b>--component &lt;comp&gt;</b></dt> 
<dd>Component-based install. Only install component <b>&lt;comp&gt;</b>.</dd>
</dl><dl> 
<dt><b>--default-directory-permissions &lt;permissions&gt;</b></dt> 
<dd>Default directory install permissions. Permissions in format <b>&lt;u=rwx,g=rx,o=rx&gt;</b>.</dd>
</dl><dl> 
<dt><b>--prefix &lt;prefix&gt;</b></dt> 
<dd>Specifies an alternative installation prefix, temporarily replacing the value of the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable at the installation phase. <p>The main purpose of this option is to allow installation to occur in an arbitrary location. This is commonly used in certain installation and packaging workflows. It is analogous to selecting the installation directory during the installation phase. For example, on Windows, where a user may choose the destination folder for the project.</p> <p><b>Note:</b></p> </dd>
</dl> <p>When the project is using the <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt; module, there are some special cases &lt;#gnuinstalldirs-special-cases&gt; that are evaluated based on the value of the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable during the configuration phase. The results persist even if an alternative prefix is used during installation.</p><dl> 
<dt><b>--strip</b></dt> 
<dd>Strip before installing.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output. <p>This option can be omitted if <b>VERBOSE</b> &lt;#envvar:VERBOSE&gt; environment variable is set.</p> </dd>
</dl><dl> 
<dt><b>-j &lt;jobs&gt;, --parallel &lt;jobs&gt;</b></dt> 
<dd>Added in version 3.31.  <p>Install in parallel using the given number of jobs. Only available if <b>INSTALL_PARALLEL</b> &lt;#prop_gbl:INSTALL_PARALLEL&gt; is enabled. The <b>CMAKE_INSTALL_PARALLEL_LEVEL</b> &lt;#envvar:CMAKE_INSTALL_PARALLEL_LEVEL&gt; environment variable specifies a default parallel level when this option is not provided.</p> </dd>
</dl><p>Run <b>cmake --install</b> with no options for quick help.</p> <h2>OPEN A PROJECT</h2> 
<pre>cmake --open &lt;dir&gt;
</pre>
<p>Open the generated project in the associated application. This is only supported by some generators.</p> <h2>RUN A SCRIPT</h2> 
<pre>cmake [-D &lt;var&gt;=&lt;value&gt;]... -P &lt;cmake-script-file&gt; [-- &lt;unparsed-options&gt;...]
</pre>
<dl> 
<dt><b>-D &lt;var&gt;=&lt;value&gt;</b></dt> 
<dd>Define a variable for script mode.</dd>
</dl><dl> 
<dt><b>-P &lt;cmake-script-file&gt;</b></dt> 
<dd>Process the given cmake file as a script written in the CMake language. No configure or generate step is performed and the cache is not modified. If variables are defined using <b>-D</b>, this must be done before the <b>-P</b> argument.</dd>
</dl><p>Any options after <b>--</b> are not parsed by CMake, but they are still included in the set of <b>CMAKE_ARGV&lt;n&gt;</b> &lt;#variable:CMAKE_ARGV0&gt; variables passed to the script (including the <b>--</b> itself).</p> <h2>RUN A COMMAND-LINE TOOL</h2>
<p>CMake provides builtin command-line tools through the signature</p> 
<pre>cmake -E &lt;command&gt; [&lt;options&gt;]
</pre>
<dl> 
<dt><b>-E [help]</b></dt> 
<dd>Run <b>cmake -E</b> or <b>cmake -E help</b> for a summary of commands.</dd>
</dl><p>Available commands are:</p> <dl> 
<dt><b>bin2c [&lt;options&gt;...] [--] [&lt;input-file&gt; [&lt;output-file&gt;]]</b></dt> 
<dd>Added in version 4.3.  <p>Convert a binary file to a C array. If input file is unspecified or <b>-</b>, read from standard input instead of a file. If output file is unspecified or <b>-</b>, write to standard output instead of a file.</p> <p>By default, this prints only the bytes. Enclosing text can be added with the <b>--template-file</b> argument. You can also <b>#include</b> the bytes from another file, acting as a drop-in replacement for the <b>#embed</b> directive from C23 and C++26:</p> </dd>
</dl> 
<pre>unsigned char my_bytes[] = {
/* #embed &quot;bin2c_input.bin&quot; */
#include &quot;bin2c_output.c.txt&quot;
};
</pre>

<dl> 
<dt><b>--signed</b></dt> 
<dd>Print the bytes as signed integers rather than unsigned.</dd>
</dl>

<dl> 
<dt><b>--decimal</b></dt> 
<dd>Print the bytes as decimal rather than hexadecimal.</dd>
</dl>

<dl> 
<dt><b>--trailing-comma</b></dt> 
<dd>Append a trailing comma after the last byte (not included by default.)</dd>
</dl>

<dl> 
<dt><b>--template-file &lt;template-file&gt;</b></dt> 
<dd>Format from a template file. The template file contains placeholders for the array and optionally the length (which will be a non-negative decimal integer). Such placeholders are enclosed in <b>@</b> at the beginning and end of the placeholder. This functionality is similar to <b>configure_file()</b> &lt;#command:configure_file&gt; called with the <b>@ONLY</b> argument, but only the array and length placeholders will be replaced, and any other placeholders will be left as-is. <p>An example of a potential template file:</p> </dd>
</dl> 
<pre>unsigned char my_bytes[] = {@array@};
size_t length = @length@;
</pre>
<p>The array placeholder may occur at most once in the template file. The length placeholder may occur zero or more times after the array placeholder, but not before it.</p>
<p>Note that the length is the number of elements printed, and may not match the <b>sizeof</b> the resulting array if a type other than <b>unsigned char</b> is used.</p>

<dl> 
<dt><b>--template-array-placeholder &lt;placeholder-name&gt;</b></dt> 
<dd>Specify a name for the array placeholder in the template file. Set to <b>array</b> by default.</dd>
</dl>

<dl> 
<dt><b>--template-length-placeholder &lt;placeholder-name&gt;</b></dt> 
<dd>Specify a name for the length placeholder in the template file. Set to <b>length</b> by default.</dd>
</dl>
<dl> 
<dt><b>capabilities</b></dt> 
<dd>Added in version 3.7.  <p>Report cmake capabilities in JSON format. The output is a JSON object with the following keys:</p> </dd>
</dl> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>A JSON object with version information. Keys are:</dd>
</dl> <dl> 
<dt><b><b>string</b></b></dt> 
<dd>The full version string as displayed by cmake <b>--version</b>.</dd> 
<dt><b><b>major</b></b></dt> 
<dd>The major version number in integer form.</dd> 
<dt><b><b>minor</b></b></dt> 
<dd>The minor version number in integer form.</dd> 
<dt><b><b>patch</b></b></dt> 
<dd>The patch level in integer form.</dd> 
<dt><b><b>suffix</b></b></dt> 
<dd>The cmake version suffix string.</dd> 
<dt><b><b>isDirty</b></b></dt> 
<dd>A bool that is set if the cmake build is from a dirty tree.</dd>
</dl>
<dl> 
<dt><b><b>generators</b></b></dt> 
<dd>A list available generators. Each generator is a JSON object with the following keys:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string containing the name of the generator.</dd> 
<dt><b><b>toolsetSupport</b></b></dt> 
<dd><b>true</b> if the generator supports toolsets and <b>false</b> otherwise.</dd> 
<dt><b><b>platformSupport</b></b></dt> 
<dd><b>true</b> if the generator supports platforms and <b>false</b> otherwise.</dd> 
<dt><b><b>supportedPlatforms</b></b></dt> 
<dd>Added in version 3.21.  <p>Optional member that may be present when the generator supports platform specification via <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; (<b>-A ...</b>). The value is a list of platforms known to be supported.</p> </dd> 
<dt><b><b>extraGenerators</b></b></dt> 
<dd>A list of strings with all the Extra Generators &lt;#extra-generators&gt; compatible with the generator.</dd>
</dl>
<dl> 
<dt><b><b>fileApi</b></b></dt> 
<dd>Optional member that is present when the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; is available. The value is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>requests</b></b></dt> 
<dd>A JSON array containing zero or more supported file-api requests. Each request is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>kind</b></b></dt> 
<dd>Specifies one of the supported Object Kinds &lt;#file-api-object-kinds&gt;.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>A JSON array whose elements are each a JSON object containing <b>major</b> and <b>minor</b> members specifying non-negative integer version components.</dd>
</dl>
<dl> 
<dt><b><b>serverMode</b></b></dt> 
<dd><b>true</b> if cmake supports server-mode and <b>false</b> otherwise. Always false since CMake 3.20.</dd> 
<dt><b><b>tls</b></b></dt> 
<dd>Added in version 3.25.  <p><b>true</b> if TLS support is enabled and <b>false</b> otherwise.</p> </dd> 
<dt><b><b>debugger</b></b></dt> 
<dd>Added in version 3.27.  <p><b>true</b> if the <b>--debugger</b> mode is supported and <b>false</b> otherwise.</p> </dd>
</dl>
<dl> 
<dt><b>cat [--] &lt;files&gt;...</b></dt> 
<dd>Added in version 3.18.  <p>Concatenate files and print on the standard output.</p> </dd>
</dl> <dl> 
<dt><b>--</b></dt> 
<dd>Added in version 3.24.  <p>Added support for the double dash argument <b>--</b>. This basic implementation of <b>cat</b> does not support any options, so using a option starting with <b>-</b> will result in an error. Use <b>--</b> to indicate the end of options, in case a file starts with <b>-</b>.</p> </dd>
</dl>
<p>Added in version 3.29: <b>cat</b> can now print the standard input by passing the <b>-</b> argument.</p>
<dl> 
<dt><b>chdir &lt;dir&gt; &lt;cmd&gt; [&lt;arg&gt;...]</b></dt> 
<dd>Change the current working directory and run a command.</dd>
</dl><dl> 
<dt><b>compare_files [--ignore-eol] &lt;file1&gt; &lt;file2&gt;</b></dt> 
<dd>Check if <b>&lt;file1&gt;</b> is same as <b>&lt;file2&gt;</b>. If files are the same, then returns <b>0</b>, if not it returns <b>1</b>. In case of invalid arguments, it returns 2.</dd>
</dl> <dl> 
<dt><b>--ignore-eol</b></dt> 
<dd>Added in version 3.14.  <p>The option implies line-wise comparison and ignores LF/CRLF differences.</p> </dd>
</dl>
<dl> 
<dt><b>copy &lt;file&gt;... &lt;destination&gt;, copy -t &lt;destination&gt; &lt;file&gt;...</b></dt> 
<dd>Copy files to <b>&lt;destination&gt;</b> (either file or directory). If multiple files are specified, or if <b>-t</b> is specified, the <b>&lt;destination&gt;</b> must be directory and it must exist. If <b>-t</b> is not specified, the last argument is assumed to be the <b>&lt;destination&gt;</b>. Wildcards are not supported. <b>copy</b> does follow symlinks. That means it does not copy symlinks, but the files or directories it point to. <p>Added in version 3.5: Support for multiple input files.</p>  <p>Added in version 3.26: Support for <b>-t</b> argument.</p>  </dd>
</dl><dl> 
<dt><b>copy_directory &lt;dir&gt;... &lt;destination&gt;</b></dt> 
<dd>Copy content of <b>&lt;dir&gt;...</b> directories to <b>&lt;destination&gt;</b> directory. If <b>&lt;destination&gt;</b> directory does not exist it will be created. <b>copy_directory</b> does follow symlinks. <p>Added in version 3.5: Support for multiple input directories.</p>  <p>Added in version 3.15: The command now fails when the source directory does not exist. Previously it succeeded by creating an empty destination directory.</p>  </dd>
</dl><dl> 
<dt><b>copy_directory_if_different &lt;dir&gt;... &lt;destination&gt;</b></dt> 
<dd>Added in version 3.26.  <p>Copy changed content of <b>&lt;dir&gt;...</b> directories to <b>&lt;destination&gt;</b> directory. If <b>&lt;destination&gt;</b> directory does not exist it will be created.</p> <p><b>copy_directory_if_different</b> does follow symlinks. The command fails when the source directory does not exist.</p> </dd>
</dl><dl> 
<dt><b>copy_directory_if_newer &lt;dir&gt;... &lt;destination&gt;</b></dt> 
<dd>Added in version 4.2.  <p>Copy content of <b>&lt;dir&gt;...</b> directories to <b>&lt;destination&gt;</b> directory if source files are newer than destination files (based on file timestamps). If <b>&lt;destination&gt;</b> directory does not exist it will be created.</p> <p><b>copy_directory_if_newer</b> does follow symlinks. The command fails when the source directory does not exist. This is faster than <b>copy_directory_if_different</b> as it only compares file timestamps instead of file contents.</p> </dd>
</dl><dl> 
<dt><b>copy_if_different &lt;file&gt;... &lt;destination&gt;</b></dt> 
<dd>Copy files to <b>&lt;destination&gt;</b> (either file or directory) if they have changed. If multiple files are specified, the <b>&lt;destination&gt;</b> must be directory and it must exist. <b>copy_if_different</b> does follow symlinks. <p>Added in version 3.5: Support for multiple input files.</p>  </dd>
</dl><dl> 
<dt><b>copy_if_newer &lt;file&gt;... &lt;destination&gt;</b></dt> 
<dd>Added in version 4.2.  <p>Copy files to <b>&lt;destination&gt;</b> (either file or directory) if source files are newer than destination files (based on file timestamps). If multiple files are specified, the <b>&lt;destination&gt;</b> must be directory and it must exist. <b>copy_if_newer</b> does follow symlinks. This is faster than <b>copy_if_different</b> as it only compares file timestamps instead of file contents.</p> </dd>
</dl><dl> 
<dt><b>create_symlink &lt;old&gt; &lt;new&gt;</b></dt> 
<dd>Create a symbolic link <b>&lt;new&gt;</b> naming <b>&lt;old&gt;</b>. <p>Added in version 3.13: Support for creating symlinks on Windows.</p>  <p><b>Note:</b></p> </dd>
</dl> <p>Path to where <b>&lt;new&gt;</b> symbolic link will be created has to exist beforehand.</p><dl> 
<dt><b>create_hardlink &lt;old&gt; &lt;new&gt;</b></dt> 
<dd>Added in version 3.19.  <p>Create a hard link <b>&lt;new&gt;</b> naming <b>&lt;old&gt;</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Path to where <b>&lt;new&gt;</b> hard link will be created has to exist beforehand. <b>&lt;old&gt;</b> has to exist beforehand.</p><dl> 
<dt><b>echo [&lt;string&gt;...]</b></dt> 
<dd>Displays arguments as text.</dd>
</dl><dl> 
<dt><b>echo_append [&lt;string&gt;...]</b></dt> 
<dd>Displays arguments as text but no new line.</dd>
</dl><dl> 
<dt><b>env [&lt;options&gt;] [--] &lt;command&gt; [&lt;arg&gt;...]</b></dt> 
<dd>Added in version 3.1.  <p>Run command in a modified environment. Options are:</p> </dd>
</dl> <dl> 
<dt><b>NAME=VALUE</b></dt> 
<dd>Replaces the current value of <b>NAME</b> with <b>VALUE</b>.</dd>
</dl>

<dl> 
<dt><b>--unset=NAME</b></dt> 
<dd>Unsets the current value of <b>NAME</b>.</dd>
</dl>

<dl> 
<dt><b>--modify ENVIRONMENT_MODIFICATION</b></dt> 
<dd>Added in version 3.25.  <p>Apply a single <b>ENVIRONMENT_MODIFICATION</b> &lt;#prop_test:ENVIRONMENT_MODIFICATION&gt; operation to the modified environment.</p> <p>The <b>NAME=VALUE</b> and <b>--unset=NAME</b> options are equivalent to <b>--modify NAME=set:VALUE</b> and <b>--modify NAME=unset:</b>, respectively. Note that <b>--modify NAME=reset:</b> resets <b>NAME</b> to the value it had when <b>cmake</b> launched (or unsets it), not to the most recent <b>NAME=VALUE</b> option.</p> </dd>
</dl>

<dl> 
<dt><b>--</b></dt> 
<dd>Added in version 3.24.  <p>Added support for the double dash argument <b>--</b>. Use <b>--</b> to stop interpreting options/environment variables and treat the next argument as the command, even if it start with <b>-</b> or contains a <b>=</b>.</p> </dd>
</dl>
<dl> 
<dt><b>environment</b></dt> 
<dd>Display the current environment variables.</dd>
</dl><dl> 
<dt><b>false</b></dt> 
<dd>Added in version 3.16.  <p>Do nothing, with an exit code of 1.</p> </dd>
</dl><dl> 
<dt><b>make_directory &lt;dir&gt;...</b></dt> 
<dd>Create <b>&lt;dir&gt;</b> directories. If necessary, create parent directories too. If a directory already exists it will be silently ignored. <p>Added in version 3.5: Support for multiple input directories.</p>  </dd>
</dl><dl> 
<dt><b>md5sum &lt;file&gt;...</b></dt> 
<dd>Create MD5 checksum of files in <b>md5sum</b> compatible format:</dd>
</dl> 
<pre>351abe79cd3800b38cdfb25d45015a15  file1.txt
052f86c15bbde68af55c7f7b340ab639  file2.txt
</pre>
<p>Changed in version 4.3: Passing <b>-</b> reads from standard input.</p>
<dl> 
<dt><b>sha1sum &lt;file&gt;...</b></dt> 
<dd>Added in version 3.10.  <p>Create SHA1 checksum of files in <b>sha1sum</b> compatible format:</p> </dd>
</dl> 
<pre>4bb7932a29e6f73c97bb9272f2bdc393122f86e0  file1.txt
1df4c8f318665f9a5f2ed38f55adadb7ef9f559c  file2.txt
</pre>
<p>Changed in version 4.3: Passing <b>-</b> reads from standard input.</p>
<dl> 
<dt><b>sha224sum &lt;file&gt;...</b></dt> 
<dd>Added in version 3.10.  <p>Create SHA224 checksum of files in <b>sha224sum</b> compatible format:</p> </dd>
</dl> 
<pre>b9b9346bc8437bbda630b0b7ddfc5ea9ca157546dbbf4c613192f930  file1.txt
6dfbe55f4d2edc5fe5c9197bca51ceaaf824e48eba0cc453088aee24  file2.txt
</pre>
<p>Changed in version 4.3: Passing <b>-</b> reads from standard input.</p>
<dl> 
<dt><b>sha256sum &lt;file&gt;...</b></dt> 
<dd>Added in version 3.10.  <p>Create SHA256 checksum of files in <b>sha256sum</b> compatible format:</p> </dd>
</dl> 
<pre>76713b23615d31680afeb0e9efe94d47d3d4229191198bb46d7485f9cb191acc  file1.txt
15b682ead6c12dedb1baf91231e1e89cfc7974b3787c1e2e01b986bffadae0ea  file2.txt
</pre>
<p>Changed in version 4.3: Passing <b>-</b> reads from standard input.</p>
<dl> 
<dt><b>sha384sum &lt;file&gt;...</b></dt> 
<dd>Added in version 3.10.  <p>Create SHA384 checksum of files in <b>sha384sum</b> compatible format:</p> </dd>
</dl> 
<pre>acc049fedc091a22f5f2ce39a43b9057fd93c910e9afd76a6411a28a8f2b8a12c73d7129e292f94fc0329c309df49434  file1.txt
668ddeb108710d271ee21c0f3acbd6a7517e2b78f9181c6a2ff3b8943af92b0195dcb7cce48aa3e17893173c0a39e23d  file2.txt
</pre>
<p>Changed in version 4.3: Passing <b>-</b> reads from standard input.</p>
<dl> 
<dt><b>sha512sum &lt;file&gt;...</b></dt> 
<dd>Added in version 3.10.  <p>Create SHA512 checksum of files in <b>sha512sum</b> compatible format:</p> </dd>
</dl> 
<pre>2a78d7a6c5328cfb1467c63beac8ff21794213901eaadafd48e7800289afbc08e5fb3e86aa31116c945ee3d7bf2a6194489ec6101051083d1108defc8e1dba89  file1.txt
7a0b54896fe5e70cca6dd643ad6f672614b189bf26f8153061c4d219474b05dad08c4e729af9f4b009f1a1a280cb625454bf587c690f4617c27e3aebdf3b7a2d  file2.txt
</pre>
<p>Changed in version 4.3: Passing <b>-</b> reads from standard input.</p>
<dl> 
<dt><b>remove [-f] &lt;file&gt;...</b></dt> 
<dd>Deprecated since version 3.17.  <p>Remove the file(s). The planned behavior was that if any of the listed files already do not exist, the command returns a non-zero exit code, but no message is logged. The <b>-f</b> option changes the behavior to return a zero exit code (i.e. success) in such situations instead. <b>remove</b> does not follow symlinks. That means it remove only symlinks and not files it point to.</p> <p>The implementation was buggy and always returned 0. It cannot be fixed without breaking backwards compatibility. Use <b>rm</b> instead.</p> </dd>
</dl><dl> 
<dt><b>remove_directory &lt;dir&gt;...</b></dt> 
<dd>Deprecated since version 3.17.  <p>Remove <b>&lt;dir&gt;</b> directories and their contents. If a directory does not exist it will be silently ignored. Use <b>rm</b> instead.</p> <p>Added in version 3.15: Support for multiple directories.</p>  <p>Added in version 3.16: If <b>&lt;dir&gt;</b> is a symlink to a directory, just the symlink will be removed.</p>  </dd>
</dl><dl> 
<dt><b>rename &lt;oldname&gt; &lt;newname&gt;</b></dt> 
<dd>Rename a file or directory (on one volume). If file with the <b>&lt;newname&gt;</b> name already exists, then it will be silently replaced.</dd>
</dl><dl> 
<dt><b>rm [-rRf] [--] &lt;file|dir&gt;...</b></dt> 
<dd>Added in version 3.17.  <p>Remove the files <b>&lt;file&gt;</b> or directories <b>&lt;dir&gt;</b>. Use <b>-r</b> or <b>-R</b> to remove directories and their contents recursively. If any of the listed files/directories do not exist, the command returns a non-zero exit code, but no message is logged. The <b>-f</b> option changes the behavior to return a zero exit code (i.e. success) in such situations instead. Use <b>--</b> to stop interpreting options and treat all remaining arguments as paths, even if they start with <b>-</b>.</p> </dd>
</dl><dl> 
<dt><b>sleep &lt;number&gt;</b></dt> 
<dd>Added in version 3.0.  <p>Sleep for <b>&lt;number&gt;</b> seconds. <b>&lt;number&gt;</b> may be a floating point number. A practical minimum is about 0.1 seconds due to overhead in starting/stopping CMake executable. This can be useful in a CMake script to insert a delay:</p> </dd>
</dl> 
<pre># Sleep for about 0.5 seconds
execute_process(COMMAND ${CMAKE_COMMAND} -E sleep 0.5)
</pre>
<dl> 
<dt><b>tar [cxt][vf][zjJ] file.tar [&lt;options&gt;] [--] [&lt;pathname&gt;...]</b></dt> 
<dd>Create or extract a tar or zip archive. Options are:</dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>Create a new archive containing the specified files. If used, the <b>&lt;pathname&gt;...</b> argument is mandatory.</dd>
</dl>

<dl> 
<dt><b>x</b></dt> 
<dd>Extract to disk from the archive. <p>Added in version 3.15: The <b>&lt;pathname&gt;...</b> argument could be used to extract only selected files or directories. When extracting selected files or directories, you must provide their exact names including the path, as printed by list (<b>-t</b>).</p>  <p>Changed in version 4.3: Archive entries containing path traversal sequences (<b>..</b>), or absolute paths, are rejected for security.</p>  </dd>
</dl>

<dl> 
<dt><b>t</b></dt> 
<dd>List archive contents. <p>Added in version 3.15: The <b>&lt;pathname&gt;...</b> argument could be used to list only selected files or directories.</p>  </dd>
</dl>

<dl> 
<dt><b>v</b></dt> 
<dd>Produce verbose output.</dd>
</dl>

<dl> 
<dt><b>z</b></dt> 
<dd>Compress the resulting archive with gzip (Deflate).</dd>
</dl>

<dl> 
<dt><b>j</b></dt> 
<dd>Compress the resulting archive with bzip2.</dd>
</dl>

<dl> 
<dt><b>J</b></dt> 
<dd>Added in version 3.1.  <p>Compress the resulting archive with XZ (LZMA2).</p> </dd>
</dl>

<dl> 
<dt><b>--zstd</b></dt> 
<dd>Added in version 3.15.  <p>Compress the resulting archive with Zstandard.</p> </dd>
</dl>

<dl> 
<dt><b>--lzma</b></dt> 
<dd>Added in version 4.3.  <p>Compress the resulting archive with LZMA algorithm.</p> </dd>
</dl>

<dl> 
<dt><b>--files-from=&lt;file&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Read file names from the given file, one per line. Blank lines are ignored. Lines may not start in <b>-</b> except for <b>--add-file=&lt;name&gt;</b> to add files whose names start in <b>-</b>.</p> </dd>
</dl>

<dl> 
<dt><b>--format=&lt;format&gt;</b></dt> 
<dd>Added in version 3.3.  <p>Specify the format of the archive to be created. Supported formats are:</p> </dd>
</dl> <ul> <li><b>7zip</b></li> <li><b>gnutar</b></li> <li><b>pax</b></li> <li><b>paxr</b> (restricted pax, default)</li> <li><b>raw</b> <p>Added in version 4.3.</p>  <p>If this format is used, only one file will be compressed with the compression type specified by the <b>--cmake-tar-compression-method</b>.</p> </li> <li><b>zip</b></li>
</ul>
<p>If the compression method is not specified, the compression method depends on the format:</p> <ul> <li><b>7zip</b> uses <b>LZMA</b> compression</li> <li><b>zip</b> uses <b>Deflate</b> compression</li> <li>others uses no compression by default</li>
</ul>
<p>Added in version 4.3: The <b>7zip</b> and <b>zip</b> formats support changing the default compression method and compression level.</p>

<dl> 
<dt><b>--mtime=&lt;date&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Specify modification time recorded in tarball entries.</p> </dd>
</dl>

<dl> 
<dt><b>--cmake-tar-compression-method=&lt;compression-method&gt;</b></dt> 
<dd>Added in version 4.3.  <p>The <b>&lt;compression-method&gt;</b> must be one of the following:</p> </dd>
</dl> <ul> <li><b>none</b> or <b>store</b> - no compression is used</li> <li><b>deflate</b> or <b>gzip</b> - Deflate-based</li> <li><b>bzip2</b> - BZip2-based</li> <li><b>lzma</b> - LZMA-based</li> <li><b>lzma2</b> or <b>xz</b> - LZMA2-based</li> <li><b>ppmd</b> - PPMd-based <p>This compression method is only supported by the <b>7zip</b> archive format.</p> </li> <li><b>zstd</b> - Zstandard-based</li>
</ul>
<p>This is the second variant for the compression method selection. It provide more compression methods, that the classic <b>tar</b>-like interface. You can use any of them.</p>
<p>The default value depends on the <b>--format</b> option value and described in the corresponding section.</p>

<dl> 
<dt><b>--cmake-tar-compression-level=&lt;compression-level&gt;</b></dt> 
<dd>Added in version 4.3.  <p>The <b>&lt;compression-level&gt;</b> should be between <b>0</b> and <b>9</b>, with the default being <b>0</b>. The compression algorithm must be selected when the <b>--cmake-tar-compression-level</b> option is given.</p> <p>The <b>&lt;compression-level&gt;</b> of the <b>Zstd</b> algorithm can be set between <b>0</b> and <b>19</b>, except for the <b>zip</b> format.</p> <p>The value <b>0</b> is used to specify the default compression level. It is selected automatically by the archive library backend and not directly set by CMake itself. The default compression level may vary between archive formats, platforms, etc.</p> </dd>
</dl>

<dl> 
<dt><b>--cmake-tar-threads=&lt;number&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Use the <b>&lt;number&gt;</b> threads to operate on the archive. Currently only multi-threaded compression is supported.</p> <p>If set to <b>0</b>, the number of available cores on the machine will be used instead. Note that not all compression modes support threading in all environments.</p> </dd>
</dl>

<dl> 
<dt><b>--touch</b></dt> 
<dd>Added in version 3.24.  <p>Use current local timestamp instead of extracting file timestamps from the archive.</p> </dd>
</dl>

<dl> 
<dt><b>--</b></dt> 
<dd>Added in version 3.1.  <p>Stop interpreting options and treat all remaining arguments as file names, even if they start with <b>-</b>.</p> </dd>
</dl>
<p>Added in version 3.1: LZMA (7zip) support.</p>

<p>Added in version 3.15: The command now continues adding files to an archive even if some of the files are not readable. This behavior is more consistent with the classic <b>tar</b> tool. The command now also parses all flags, and if an invalid flag was provided, a warning is issued.</p>
<dl> 
<dt><b>time &lt;command&gt; [&lt;args&gt;...]</b></dt> 
<dd>Run <b>&lt;command&gt;</b> and display elapsed time (including overhead of CMake frontend). <p>Added in version 3.5: The command now properly passes arguments with spaces or special characters through to the child process. This may break scripts that worked around the bug with their own extra quoting or escaping.</p>  </dd>
</dl><dl> 
<dt><b>touch &lt;file&gt;...</b></dt> 
<dd>Creates <b>&lt;file&gt;</b> if file do not exist. If <b>&lt;file&gt;</b> exists, it is changing <b>&lt;file&gt;</b> access and modification times.</dd>
</dl><dl> 
<dt><b>touch_nocreate &lt;file&gt;...</b></dt> 
<dd>Touch a file if it exists but do not create it. If a file does not exist it will be silently ignored.</dd>
</dl><dl> 
<dt><b>true</b></dt> 
<dd>Added in version 3.16.  <p>Do nothing, with an exit code of 0.</p> </dd>
</dl><h3>Windows-specific Command-Line Tools</h3>
<p>The following <b>cmake -E</b> commands are available only on Windows:</p> <dl> 
<dt><b>delete_regv &lt;key&gt;</b></dt> 
<dd>Delete Windows registry value.</dd>
</dl><dl> 
<dt><b>env_vs8_wince &lt;sdkname&gt;</b></dt> 
<dd>Added in version 3.2.  <p>Displays a batch file which sets the environment for the provided Windows CE SDK installed in VS2005.</p> </dd>
</dl><dl> 
<dt><b>env_vs9_wince &lt;sdkname&gt;</b></dt> 
<dd>Added in version 3.2.  <p>Displays a batch file which sets the environment for the provided Windows CE SDK installed in VS2008.</p> </dd>
</dl><dl> 
<dt><b>write_regv &lt;key&gt; &lt;value&gt;</b></dt> 
<dd>Write Windows registry value.</dd>
</dl><h2>RUN THE FIND-PACKAGE TOOL</h2>
<p>CMake provides a pkg-config like helper for Makefile-based projects:</p> 
<pre>cmake --find-package [&lt;options&gt;]
</pre>
<p><b>Note:</b></p> <p>This mode is not well-supported due to some technical limitations. It is kept for compatibility but should not be used in new projects.</p><dl> 
<dt><b>--find-package</b></dt> 
<dd>It searches a package using the <b>find_package()</b> &lt;#command:find_package&gt; command and prints the resulting flags to stdout. This can be used instead of pkg-config to find installed libraries in plain Makefile-based projects or in Autoconf-based projects, using auxiliary macros installed in <b>share/aclocal/cmake.m4</b> on the system. <p>When using this option, the following variables are expected:</p> </dd>
</dl> <dl> 
<dt><b><b>NAME</b></b></dt> 
<dd>Name of the package as called in <b>find_package(&lt;PackageName&gt;)</b>.</dd> 
<dt><b><b>COMPILER_ID</b></b></dt> 
<dd><b>Compiler ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; used for searching the package, i.e. GNU/Intel/Clang/MSVC, etc.</dd> 
<dt><b><b>LANGUAGE</b></b></dt> 
<dd>Language used for searching the package, i.e. C/CXX/Fortran/ASM, etc.</dd> 
<dt><b><b>MODE</b></b></dt> 
<dd>The package search mode. Value can be one of:</dd>
</dl> <dl> 
<dt><b><b>EXIST</b></b></dt> 
<dd>Only checks for existence of the given package.</dd> 
<dt><b><b>COMPILE</b></b></dt> 
<dd>Prints the flags needed for compiling an object file which uses the given package.</dd> 
<dt><b><b>LINK</b></b></dt> 
<dd>Prints the flags needed for linking when using the given package.</dd>
</dl>
<dl> 
<dt><b><b>SILENT</b></b></dt> 
<dd>(Optional) If TRUE, find result message is not printed.</dd>
</dl>
<p>For example:</p> 
<pre>cmake --find-package -DNAME=CURL -DCOMPILER_ID=GNU -DLANGUAGE=C -DMODE=LINK
</pre>
<h2>RUN A WORKFLOW PRESET</h2>
<p>Added in version 3.25.</p>

<p><b>CMake Presets</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt; provides a way to execute multiple build steps in order:</p> 
<pre>cmake --workflow &lt;options&gt;
</pre>
<p>The options are:</p> <dl> 
<dt><b>--workflow</b></dt> 
<dd>Select a Workflow Preset &lt;#workflow-preset&gt; using one of the following options.</dd>
</dl><dl> 
<dt><b>--preset &lt;preset&gt;, --preset=&lt;preset&gt;</b></dt> 
<dd>Use a workflow preset to specify a workflow. The project binary directory is inferred from the initial configure preset. The current working directory must contain CMake preset files. See <b>preset</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt; for more details. <p>Changed in version 3.31: When following immediately after the <b>--workflow</b> option, the <b>--preset</b> argument can be omitted and just the <b>&lt;preset&gt;</b> name can be given. This means the following syntax is valid:</p> </dd>
</dl> 
<pre>$ cmake --workflow my-preset
</pre>
<dl> 
<dt><b>--list-presets</b></dt> 
<dd>Lists the available workflow presets. The current working directory must contain CMake preset files.</dd>
</dl><dl> 
<dt><b>--fresh</b></dt> 
<dd>Perform a fresh configuration of the build tree, which has the same effect as <b>cmake --fresh</b>.</dd>
</dl><h2>VIEW HELP</h2>
<p>To print selected pages from the CMake documentation, use</p> 
<pre>cmake --help[-&lt;topic&gt;]
</pre>
<p>with one of the following options:</p> <dl> 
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
</dl><p>To view the presets available for a project, use</p> 
<pre>cmake &lt;source-dir&gt; --list-presets
</pre>
<h2>RETURN VALUE (EXIT CODE)</h2>
<p>Upon regular termination, the <b>cmake</b> executable returns the exit code <b>0</b>.</p>
<p>If termination is caused by the command <b>message(FATAL_ERROR)</b> &lt;#command:message&gt;, or another error condition, then a non-zero exit code is returned.</p> <h2>SEE ALSO</h2>
<p>The following resources are available to get help using CMake:</p> <dl> 
<dt><b>Home Page</b></dt> 
<dd>&lt;https://cmake.org&gt; <p>The primary starting point for learning about CMake.</p> </dd> 
<dt><b>Online Documentation and Community Resources</b></dt> 
<dd>&lt;https://cmake.org/documentation&gt; <p>Links to available documentation and community resources may be found on this web page.</p> </dd> 
<dt><b>Discourse Forum</b></dt> 
<dd>&lt;https://discourse.cmake.org&gt; <p>The Discourse Forum hosts discussion and questions about CMake.</p> </dd>
</dl><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
