---
title: "cmake-variables(7)"
name: "cmake-variables"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-variables/"
description: "cmake-variables – CMake Variables Reference"
---

<p>cmake-variables – CMake Variables Reference</p>
<p>This page documents variables that are provided by CMake or have meaning to CMake when set by project code.</p>
<p>For general information on variables, see the Variables &lt;#cmake-language-variables&gt; section in the cmake-language manual.</p>
<p><b>Note:</b></p> <p>CMake reserves identifiers that:</p>
<ul> <li>begin with <b>CMAKE_</b> (upper-, lower-, or mixed-case), or</li> <li>begin with <b>_CMAKE_</b> (upper-, lower-, or mixed-case), or</li> <li>begin with <b>_</b> followed by the name of any <b>CMake Command</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)&gt;.</li>
</ul>
<h2>VARIABLES THAT PROVIDE INFORMATION</h2> <h3>CMAKE_AR</h3>
<p>Name of archiving tool for static libraries.</p>
<p>This specifies the name of the program that creates archive or static libraries.</p> <h3>CMAKE_ARGC</h3>
<p>Number of command line arguments passed to CMake in script mode.</p>
<p>When run in -P &lt;#script-processing-mode&gt; script mode, CMake sets this variable to the number of command line arguments. See also <b>CMAKE_ARGV0</b> &lt;#variable:CMAKE_ARGV0&gt;, <b>1</b>, <b>2</b> ...</p> <h3>CMAKE_ARGV0</h3>
<p>Command line argument passed to CMake in script mode.</p>
<p>When run in -P &lt;#script-processing-mode&gt; script mode, CMake sets this variable to the first command line argument. It then also sets <b>CMAKE_ARGV1</b>, <b>CMAKE_ARGV2</b>, ... and so on, up to the number of command line arguments given. See also <b>CMAKE_ARGC</b> &lt;#variable:CMAKE_ARGC&gt;.</p> <h3>CMAKE_BINARY_DIR</h3>
<p>The path to the top level of the build tree.</p>
<p>This is the full path to the top level of the current CMake build tree. For an in-source build, this would be the same as <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;.</p>
<p>When run in <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script mode, CMake sets the variables <b>CMAKE_BINARY_DIR</b>, <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;, <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt; and <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt; to the current working directory.</p>
<p>Modifying <b>CMAKE_BINARY_DIR</b> has undefined behavior.</p> <h3>CMAKE_BUILD_TOOL</h3>
<p>This variable exists only for backwards compatibility. It contains the same value as <b>CMAKE_MAKE_PROGRAM</b> &lt;#variable:CMAKE_MAKE_PROGRAM&gt;. Use that variable instead.</p> <h3>CMAKE_CACHE_MAJOR_VERSION</h3>
<p>Major version of CMake used to create the <b>CMakeCache.txt</b> file</p>
<p>This stores the major version of CMake used to write a CMake cache file. It is only different when a different version of CMake is run on a previously created cache file.</p> <h3>CMAKE_CACHE_MINOR_VERSION</h3>
<p>Minor version of CMake used to create the <b>CMakeCache.txt</b> file</p>
<p>This stores the minor version of CMake used to write a CMake cache file. It is only different when a different version of CMake is run on a previously created cache file.</p> <h3>CMAKE_CACHE_PATCH_VERSION</h3>
<p>Patch version of CMake used to create the <b>CMakeCache.txt</b> file</p>
<p>This stores the patch version of CMake used to write a CMake cache file. It is only different when a different version of CMake is run on a previously created cache file.</p> <h3>CMAKE_CACHEFILE_DIR</h3>
<p>This variable is used internally by CMake, and may not be set during the first configuration of a build tree. When it is set, it has the same value as <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;. Use that variable instead.</p> <h3>CMAKE_COMMAND</h3>
<p>The full path to the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; executable.</p>
<p>This is the full path to the CMake executable <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; which is useful from custom commands that want to use the <b>cmake -E</b> &lt;#cmdoption-cmake-E&gt; option for portable system commands. (e.g. <b>/usr/local/bin/cmake</b>)</p> <h3>CMAKE_CPACK_COMMAND</h3>
<p>Added in version 3.13.</p>

<p>Full path to <b><a href="/docs/linux/man/1-cpack/">cpack</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt; command installed with CMake.</p>
<p>This is the full path to the CPack executable <b><a href="/docs/linux/man/1-cpack/">cpack</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt; that can be used for custom commands or tests to invoke CPack commands.</p> <h3>CMAKE_CROSSCOMPILING</h3>
<p>This variable is set by CMake to indicate whether it is cross compiling, but note limitations discussed below.</p>
<p>This variable will be set to true by CMake if the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable has been set manually (i.e. in a toolchain file or as a cache entry from the <b>cmake</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command line). In most cases, manually setting <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; will only be done when cross compiling since, if not manually set, it will be given the same value as <b>CMAKE_HOST_SYSTEM_NAME</b> &lt;#variable:CMAKE_HOST_SYSTEM_NAME&gt;, which is correct for the non-cross-compiling case. In the event that <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; is manually set to the same value as <b>CMAKE_HOST_SYSTEM_NAME</b> &lt;#variable:CMAKE_HOST_SYSTEM_NAME&gt;, then <b>CMAKE_CROSSCOMPILING</b> will still be set to true.</p>
<p>Another case to be aware of is that builds targeting Apple platforms other than macOS are handled differently to other cross compiling scenarios. Rather than relying on <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; to select the target platform, Apple device builds use <b>CMAKE_OSX_SYSROOT</b> &lt;#variable:CMAKE_OSX_SYSROOT&gt; to select the appropriate SDK, which indirectly determines the target platform. Furthermore, when using the <b>Xcode</b> &lt;#generator:Xcode&gt; generator, developers can switch between device and simulator builds at build time rather than having a single choice at configure time, so the concept of whether the build is cross compiling or not is more complex. Therefore, the use of <b>CMAKE_CROSSCOMPILING</b> is not recommended for projects targeting Apple devices.</p> <h3>CMAKE_CROSSCOMPILING_EMULATOR</h3>
<p>Added in version 3.3.</p>

<p>This variable is only used when <b>CMAKE_CROSSCOMPILING</b> &lt;#variable:CMAKE_CROSSCOMPILING&gt; is on. It should point to a command on the host system that can run executable built for the target system.</p>
<p>Added in version 3.15: If this variable contains a semicolon-separated list &lt;#cmake-language-lists&gt;, then the first value is the command and remaining values are its arguments.</p>

<p>Added in version 3.28: This variable can be initialized via an <b>CMAKE_CROSSCOMPILING_EMULATOR</b> &lt;#envvar:CMAKE_CROSSCOMPILING_EMULATOR&gt; environment variable.</p>

<p>The command will be used to run <b>try_run()</b> &lt;#command:try_run&gt; generated executables, which avoids manual population of the <b>TryRunResults.cmake</b> file.</p>
<p>This variable is also used as the default value for the <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; target property of executables. However, while <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; are supported by the target property (since CMake 3.29), they are <i>not</i> supported by this variable's <b>try_run()</b> &lt;#command:try_run&gt; functionality.</p> <h3>CMAKE_CTEST_COMMAND</h3>
<p>Full path to <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; command installed with CMake.</p>
<p>This is the full path to the CTest executable <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; that can be used for custom commands or tests to invoke CTest commands.</p> <h3>CMAKE_CURRENT_BINARY_DIR</h3>
<p>The path to the binary directory currently being processed.</p>
<p>This is the full path to the build directory that is currently being processed by cmake. Each directory added by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; will create a binary directory in the build tree, and as it is being processed this variable will be set. For in-source builds this is the current source directory being processed.</p>
<p>When run in <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script mode, CMake sets the variables <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;, <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;, <b>CMAKE_CURRENT_BINARY_DIR</b> and <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt; to the current working directory.</p>
<p>Modifying <b>CMAKE_CURRENT_BINARY_DIR</b> has undefined behavior.</p> <h3>CMAKE_CURRENT_FUNCTION</h3>
<p>Added in version 3.17.</p>

<p>When executing code inside a <b>function()</b> &lt;#command:function&gt;, this variable contains the name of the current function. It can be useful for diagnostic or debug messages.</p>
<p>See also <b>CMAKE_CURRENT_FUNCTION_LIST_DIR</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_DIR&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_FILE&gt; and <b>CMAKE_CURRENT_FUNCTION_LIST_LINE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_LINE&gt;.</p> <h3>CMAKE_CURRENT_FUNCTION_LIST_DIR</h3>
<p>Added in version 3.17.</p>

<p>When executing code inside a <b>function()</b> &lt;#command:function&gt;, this variable contains the full directory of the listfile that defined the current function.</p>
<p>It is quite common practice in CMake for modules to use some additional files, such as templates to be copied in after substituting CMake variables. In such cases, a function needs to know where to locate those files in a way that doesn't depend on where the function is called. Without <b>CMAKE_CURRENT_FUNCTION_LIST_DIR</b>, the code to do that would typically use the following pattern:</p> 
<pre>set(_THIS_MODULE_BASE_DIR &quot;${CMAKE_CURRENT_LIST_DIR}&quot;)
function(foo)
  configure_file(
    &quot;${_THIS_MODULE_BASE_DIR}/some.template.in&quot;
    some.output
  )
endfunction()
</pre>
<p>Using <b>CMAKE_CURRENT_FUNCTION_LIST_DIR</b> inside the function instead eliminates the need for the extra variable which would otherwise be visible outside the function's scope. The above example can be written in the more concise and more robust form:</p> 
<pre>function(foo)
  configure_file(
    &quot;${CMAKE_CURRENT_FUNCTION_LIST_DIR}/some.template.in&quot;
    some.output
  )
endfunction()
</pre>
<p>See also <b>CMAKE_CURRENT_FUNCTION</b> &lt;#variable:CMAKE_CURRENT_FUNCTION&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_FILE&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_LINE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_LINE&gt; and <b>CMAKE_CURRENT_LIST_DIR</b> &lt;#variable:CMAKE_CURRENT_LIST_DIR&gt;.</p> <h3>CMAKE_CURRENT_FUNCTION_LIST_FILE</h3>
<p>Added in version 3.17.</p>

<p>When executing code inside a <b>function()</b> &lt;#command:function&gt;, this variable contains the full path to the listfile that defined the current function.</p>
<p>See also <b>CMAKE_CURRENT_FUNCTION</b> &lt;#variable:CMAKE_CURRENT_FUNCTION&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_DIR</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_DIR&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_LINE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_LINE&gt; and <b>CMAKE_CURRENT_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_LIST_FILE&gt;.</p> <h3>CMAKE_CURRENT_FUNCTION_LIST_LINE</h3>
<p>Added in version 3.17.</p>

<p>When executing code inside a <b>function()</b> &lt;#command:function&gt;, this variable contains the line number in the listfile where the current function was defined.</p>
<p>See also <b>CMAKE_CURRENT_FUNCTION</b> &lt;#variable:CMAKE_CURRENT_FUNCTION&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_DIR</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_DIR&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_FILE&gt; and <b>CMAKE_CURRENT_LIST_LINE</b> &lt;#variable:CMAKE_CURRENT_LIST_LINE&gt;.</p> <h3>CMAKE_CURRENT_LIST_DIR</h3>
<p>Full directory of the listfile currently being processed.</p>
<p>As CMake processes the listfiles in your project this variable will always be set to the directory where the listfile which is currently being processed (<b>CMAKE_CURRENT_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_LIST_FILE&gt;) is located. The value has dynamic scope. When CMake starts processing commands in a source file it sets this variable to the directory where this file is located. When CMake finishes processing commands from the file it restores the previous value. Therefore the value of the variable inside a macro or function is the directory of the file invoking the bottom-most entry on the call stack, not the directory of the file containing the macro or function definition.</p>
<p>See also <b>CMAKE_CURRENT_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_LIST_FILE&gt; and <b>CMAKE_CURRENT_FUNCTION_LIST_DIR</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_DIR&gt;.</p> <h3>CMAKE_CURRENT_LIST_FILE</h3>
<p>Full path to the listfile currently being processed.</p>
<p>As CMake processes the listfiles in your project this variable will always be set to the one currently being processed. The value has dynamic scope. When CMake starts processing commands in a source file it sets this variable to the location of the file. When CMake finishes processing commands from the file it restores the previous value. Therefore the value of the variable inside a macro or function is the file invoking the bottom-most entry on the call stack, not the file containing the macro or function definition.</p>
<p>See also <b>CMAKE_PARENT_LIST_FILE</b> &lt;#variable:CMAKE_PARENT_LIST_FILE&gt; and <b>CMAKE_CURRENT_FUNCTION_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_FILE&gt;.</p> <h3>CMAKE_CURRENT_LIST_LINE</h3>
<p>The line number of the current file being processed.</p>
<p>This is the line number of the file currently being processed by cmake.</p>
<p>If CMake is currently processing deferred calls scheduled by the <b>cmake_language(DEFER)</b> &lt;#defer&gt; command, this variable evaluates to <b>DEFERRED</b> instead of a specific line number.</p>
<p>See also <b>CMAKE_CURRENT_FUNCTION_LIST_LINE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_LINE&gt;.</p> <h3>CMAKE_CURRENT_SOURCE_DIR</h3>
<p>The path to the source directory currently being processed.</p>
<p>This is the full path to the source directory that is currently being processed by cmake.</p>
<p>When run in <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script mode, CMake sets the variables <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;, <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;, <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt; and <b>CMAKE_CURRENT_SOURCE_DIR</b> to the current working directory.</p>
<p>Modifying <b>CMAKE_CURRENT_SOURCE_DIR</b> has undefined behavior.</p> <h3>CMAKE_CXX_STDLIB_MODULES_JSON</h3>
<p>Added in version 4.2.</p>

<p>This variable may be used to set the path to a metadata file for CMake to understand how the <b>import std</b> target for the active CXX compiler should be constructed.</p>
<p>This should only be used when the compiler does not know how to discover the relevant module metadata file without such assistance.</p> <h3>CMAKE_DEBUG_TARGET_PROPERTIES</h3>
<p>Enables tracing output for target properties.</p>
<p>This variable can be populated with a list of properties to generate debug output for when evaluating target properties. Currently it can only be used when evaluating:</p> <ul> <li><b>AUTOUIC_OPTIONS</b> &lt;#prop_tgt:AUTOUIC_OPTIONS&gt;</li> <li><b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt;</li> <li><b>COMPILE_FEATURES</b> &lt;#prop_tgt:COMPILE_FEATURES&gt;</li> <li><b>COMPILE_OPTIONS</b> &lt;#prop_tgt:COMPILE_OPTIONS&gt;</li> <li><b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt;</li> <li><b>LINK_DIRECTORIES</b> &lt;#prop_tgt:LINK_DIRECTORIES&gt;</li> <li><b>LINK_OPTIONS</b> &lt;#prop_tgt:LINK_OPTIONS&gt;</li> <li><b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt;</li> <li><b>SOURCES</b> &lt;#prop_tgt:SOURCES&gt;</li>
</ul><p>target properties and any other property listed in <b>COMPATIBLE_INTERFACE_STRING</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_STRING&gt; and other <b>COMPATIBLE_INTERFACE_</b> properties. It outputs an origin for each entry in the target property. Default is unset.</p> <h3>CMAKE_DIRECTORY_LABELS</h3>
<p>Added in version 3.10.</p>

<p>Specify labels for the current directory.</p>
<p>This is used to initialize the <b>LABELS</b> &lt;#prop_dir:LABELS&gt; directory property.</p> <h3>CMAKE_DL_LIBS</h3>
<p>This variable contains a name of the dynamic loading library, or a list of system libraries needed to use the <b>dlopen()</b> and <b>dlclose()</b> functions.</p>
<p>Few examples of the values this variable is set to:</p> <dl> 
<dt><b><b>dl</b></b></dt> 
<dd>On most Unix-like systems.</dd> 
<dt><b><b>-lld</b></b></dt> 
<dd>On AIX, prior to CMake 4.2.</dd> 
<dt><b><b>dld</b></b></dt> 
<dd>On HP-UX.</dd>
</dl><dl> 
<dt><b>&quot;&quot;</b></dt> 
<dd>Empty string value or not set on systems that have <b>dl*()</b> functions either in the default library that is implicitly linked (e.g., BSD-like systems, Haiku, macOS, SunOS, etc.), or on systems that don't provide these functions (e.g., Windows).</dd>
</dl><h3>Examples</h3> <h3>Example: Linking Dynamic Loading Library</h3>
<p>Using this variable in a project that uses dynamic loading functionality:</p> 
<pre>target_link_libraries(example PRIVATE ${CMAKE_DL_LIBS})
</pre>
<h3>Example: Checking Symbols</h3>
<p>Checking for symbols with the dynamic loading library linked during the check:</p> 
<pre>include(CheckSymbolExists)
include(CMakePushCheckState)
cmake_push_check_state(RESET)
  set(CMAKE_REQUIRED_LIBRARIES ${CMAKE_DL_LIBS})
  check_symbol_exists(dlopen &quot;dlfcn.h&quot; HAVE_DLOPEN)
cmake_pop_check_state()
</pre>
<h3>CMAKE_DOTNET_SDK</h3>
<p>Added in version 3.23.</p>

<p>Default value for <b>DOTNET_SDK</b> &lt;#prop_tgt:DOTNET_SDK&gt; property of targets.</p>
<p>This variable is used to initialize the <b>DOTNET_SDK</b> &lt;#prop_tgt:DOTNET_SDK&gt; property on all targets. See that target property for additional information.</p> <h3>CMAKE_DOTNET_TARGET_FRAMEWORK</h3>
<p>Added in version 3.17.</p>

<p>Default value for <b>DOTNET_TARGET_FRAMEWORK</b> &lt;#prop_tgt:DOTNET_TARGET_FRAMEWORK&gt; property of targets.</p>
<p>This variable is used to initialize the <b>DOTNET_TARGET_FRAMEWORK</b> &lt;#prop_tgt:DOTNET_TARGET_FRAMEWORK&gt; property on all targets. See that target property for additional information.</p>
<p>Setting <b>CMAKE_DOTNET_TARGET_FRAMEWORK</b> may be necessary when working with <b>C#</b> and newer .NET framework versions to avoid referencing errors with the <b>ALL_BUILD</b> CMake target.</p>
<p>This variable is only evaluated for Visual Studio Generators &lt;#visual-studio-generators&gt; VS 2010 and above.</p> <h3>CMAKE_DOTNET_TARGET_FRAMEWORK_VERSION</h3>
<p>Added in version 3.12.</p>

<p>Default value for <b>DOTNET_TARGET_FRAMEWORK_VERSION</b> &lt;#prop_tgt:DOTNET_TARGET_FRAMEWORK_VERSION&gt; property of targets.</p>
<p>This variable is used to initialize the <b>DOTNET_TARGET_FRAMEWORK_VERSION</b> &lt;#prop_tgt:DOTNET_TARGET_FRAMEWORK_VERSION&gt; property on all targets. See that target property for additional information. When set, <b>CMAKE_DOTNET_TARGET_FRAMEWORK</b> &lt;#variable:CMAKE_DOTNET_TARGET_FRAMEWORK&gt; takes precednece over this variable. See that variable or the associated target property <b>DOTNET_TARGET_FRAMEWORK</b> &lt;#prop_tgt:DOTNET_TARGET_FRAMEWORK&gt; for additional information.</p>
<p>Setting <b>CMAKE_DOTNET_TARGET_FRAMEWORK_VERSION</b> may be necessary when working with <b>C#</b> and newer .NET framework versions to avoid referencing errors with the <b>ALL_BUILD</b> CMake target.</p>
<p>This variable is only evaluated for Visual Studio Generators &lt;#visual-studio-generators&gt; VS 2010 and above.</p> <h3>CMAKE_EDIT_COMMAND</h3>
<p>Full path to <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; or <b><a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)&gt;. Defined only for Makefile Generators &lt;#makefile-generators&gt; and Ninja Generators &lt;#ninja-generators&gt; when not using any Extra Generators &lt;#extra-generators&gt;.</p>
<p>This is the full path to the CMake executable that can graphically edit the cache. For example, <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; or <b><a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)&gt;.</p> <h3>CMAKE_EXECUTABLE_SUFFIX</h3>
<p>The suffix for executables on the target platform.</p>
<p>The suffix to use for the end of an executable filename if any, <b>.exe</b> on Windows.</p>
<p><b>CMAKE_EXECUTABLE_SUFFIX_&lt;LANG&gt;</b> &lt;#variable:CMAKE_EXECUTABLE_SUFFIX_&lt;LANG&gt;&gt; overrides this for language <b>&lt;LANG&gt;</b>.</p>
<p>See the <b>CMAKE_HOST_EXECUTABLE_SUFFIX</b> &lt;#variable:CMAKE_HOST_EXECUTABLE_SUFFIX&gt; variable for the executable suffix on the host platform.</p> <h3>CMAKE_EXECUTABLE_SUFFIX_&lt;LANG&gt;</h3>
<p>The suffix to use for the end of an executable filename of <b>&lt;LANG&gt;</b> compiler target architecture, if any.</p>
<p>It overrides <b>CMAKE_EXECUTABLE_SUFFIX</b> &lt;#variable:CMAKE_EXECUTABLE_SUFFIX&gt; for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_EXTRA_SHARED_LIBRARY_SUFFIXES</h3>
<p>Additional suffixes for shared libraries.</p>
<p>Extensions for shared libraries other than that specified by <b>CMAKE_SHARED_LIBRARY_SUFFIX</b> &lt;#variable:CMAKE_SHARED_LIBRARY_SUFFIX&gt;, if any. CMake uses this to recognize external shared library files during analysis of libraries linked by a target.</p> <h3>CMAKE_FASTBUILD_ALLOW_RESPONSE_FILE</h3>
<p>Added in version 4.2.</p>

<p>Enables FASTBuild's <b>AllowResponseFile</b> option.</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_CACHE_PATH</h3>
<p>Added in version 4.2.</p>

<p>Specifies the directory for the FASTBuild artifact cache in the generated file.</p>
<p>If not set, FASTBuild will use the <b>FASTBUILD_CACHE_PATH</b> environment variable at build time.</p>
<p>See the FASTBuild caching documentation &lt;https://www.fastbuild.org/docs/features/caching.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_CAPTURE_SYSTEM_ENV</h3>
<p>Added in version 4.2.</p>

<p>Controls capturing of the system environment into <b>fbuild.bff</b>. Setting it to <b>OFF</b> makes the invocation of all tools (compilers and other external processes) hermetic.</p>
<p><b>Note:</b></p> <p>Setting this variable to <b>OFF</b> can break MSVC toolchains that rely on environment variables such as <b>INCLUDE</b> or <b>LIB</b> unless these are manually configured elsewhere.</p><p>Defaults to <b>ON</b>.</p> <h3>CMAKE_FASTBUILD_CLANG_GCC_UPDATE_XLANG_ARG</h3>
<p>Added in version 4.2.</p>

<p>Enables FASTBuild's <b>ClangGCCUpdateXLanguageArg</b> option.</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_CLANG_REWRITE_INCLUDES</h3>
<p>Added in version 4.2.</p>

<p>Enables FASTBuild's <b>ClangRewriteIncludes</b> option.</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_COMPILER_EXTRA_FILES</h3>
<p>Added in version 4.2.</p>

<p>Specifies a semicolon-separated list of additional files (usually DLLs) to include in the FASTBuild <b>Compiler()</b> node.</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_ENV_OVERRIDES</h3>
<p>Added in version 4.2.</p>

<p>Allows overriding environment variables in the captured environment written to <b>fbuild.bff</b>.</p>
<p>Specify a CMake-style list of key=value pairs. These values will override the corresponding variables in the environment block that FASTBuild uses during execution of tools (e.g., compilers, linkers, resource compilers, etc.).</p>
<p>This is especially useful for ensuring consistent behavior when tools depend on environment variables (e.g., overriding <b>PATH</b> to control tool resolution for <b>rc.exe</b> or <b>mt.exe</b>).</p>
<p>Example:</p> 
<pre>set(CMAKE_FASTBUILD_ENV_OVERRIDES
    &quot;PATH=C:/MyTools/bin&quot;
    &quot;TMP=C:/temp&quot;
    &quot;MY_CUSTOM_VAR=some_value&quot;
)
</pre>
<p><b>Note:</b></p> <p>This only affects the environment seen by FASTBuild-generated rules. It does <b>not</b> modify the environment in which CMake itself runs.</p><p>Defaults to empty (no overrides).</p> <h3>CMAKE_FASTBUILD_FORCE_RESPONSE_FILE</h3>
<p>Added in version 4.2.</p>

<p>Enables FASTBuild's <b>ForceResponseFile</b> option.</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_IDE_ARGS</h3>
<p>Added in version 4.2.</p>

<p>Specifies the command-line arguments used when invoking <b>fbuild</b> from IDE projects.</p>
<p>If not set, the following arguments are used:</p> 
<pre>-ide -cache -summary -dist
</pre>
<p>Example:</p> 
<pre>set(CMAKE_FASTBUILD_IDE_ARGS &quot;-ide -cache -summary -dist -clean&quot;)
</pre>
<h3>CMAKE_FASTBUILD_SOURCE_MAPPING</h3>
<p>Added in version 4.2.</p>

<p>Sets FASTBuild's <b>SourceMapping_Experimental</b> option.</p>
<p>Example:</p> 
<pre>set(CMAKE_FASTBUILD_SOURCE_MAPPING &quot;/another/root&quot;)
</pre>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_TRACK_BYPRODUCTS_AS_OUTPUT</h3>
<p>Added in version 4.2.</p>

<p>By default, custom commands declaring only <b>BYPRODUCTS</b> will always run unconditionally. You can use this variable to make FASTBuild rerun the command only when its inputs have changed or the byproduct file is missing.</p>
<p><b>Note:</b></p> <p>When this variable is <b>OFF</b> (the default), <b>BYPRODUCTS</b> are treated similarly to how Ninja handles them — as opaque side effects — and the generator emits <b>ExecAlways</b> nodes to ensure they always run.</p><p>Defaults to <b>OFF</b>.</p> <h3>CMAKE_FASTBUILD_USE_DETERMINISTIC_PATHS</h3>
<p>Added in version 4.2.</p>

<p>Enables FASTBuild's <b>UseDeterministicPaths_Experimental</b> option.</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_USE_LIGHTCACHE</h3>
<p>Added in version 4.2.</p>

<p>Enables FASTBuild’s <i>light caching</i> mode, which accelerates cache lookups by parsing source files directly (instead of invoking the compiler preprocessor).</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_USE_RELATIVE_PATHS</h3>
<p>Added in version 4.2.</p>

<p>Enables FASTBuild's <b>UseRelativePaths_Experimental</b> option.</p>
<p>See the FASTBuild Compiler() documentation &lt;https://www.fastbuild.org/docs/functions/compiler.html&gt; for more information.</p> <h3>CMAKE_FASTBUILD_VERBOSE_GENERATOR</h3>
<p>Added in version 4.2.</p>

<p>Enables verbose logging during FASTBuild file generation.</p>
<p>Initialized by the <b>CMAKE_FASTBUILD_VERBOSE_GENERATOR</b> &lt;#envvar:CMAKE_FASTBUILD_VERBOSE_GENERATOR&gt; environment variable.</p>
<p>Defaults to <b>OFF</b>.</p> <h3>CMAKE_FIND_DEBUG_MODE</h3>
<p>Added in version 3.17.</p>

<p>Print extra find call information for the following commands to standard error:</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>Output is designed for human consumption and not for parsing. Enabling this variable is equivalent to using <b>cmake --debug-find</b> &lt;#cmdoption-cmake-debug-find&gt; with the added ability to enable debugging for a subset of find calls.</p> 
<pre>set(CMAKE_FIND_DEBUG_MODE TRUE)
find_program(...)
set(CMAKE_FIND_DEBUG_MODE FALSE)
</pre>
<p>Default is unset.</p> <h3>CMAKE_FIND_DEBUG_MODE_NO_IMPLICIT_CONFIGURE_LOG</h3>
<p>Added in version 4.1.</p>

<p>The following commands will report configure log events when they experience a transition between found and not-found states or when the result is first defined:</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>The <b>CMAKE_FIND_DEBUG_MODE_NO_IMPLICIT_CONFIGURE_LOG</b> boolean variable suppresses these implicit events from the configure log when set to a true value.</p> 
<pre>set(CMAKE_FIND_DEBUG_MODE_NO_IMPLICIT_CONFIGURE_LOG TRUE)
find_program(...)
set(CMAKE_FIND_DEBUG_MODE_NO_IMPLICIT_CONFIGURE_LOG FALSE)
</pre>
<p>Default is unset.</p> <h3>CMAKE_FIND_PACKAGE_NAME</h3>
<p>Added in version 3.1.1.</p>

<p>Defined by the <b>find_package()</b> &lt;#command:find_package&gt; command while loading a find module to record the caller-specified package name. See command documentation for details.</p> <h3>CMAKE_FIND_PACKAGE_REDIRECTS_DIR</h3>
<p>Added in version 3.24.</p>

<p>This read-only variable specifies a directory that the <b>find_package()</b> &lt;#command:find_package&gt; command will check first before searching anywhere else for a module or config package file. A config package file in this directory will always be found in preference to any other Find module file or config package file.</p>
<p>The primary purpose of this variable is to facilitate integration between <b>find_package()</b> &lt;#command:find_package&gt; and <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt;. The latter command may create files in the <b>CMAKE_FIND_PACKAGE_REDIRECTS_DIR</b> directory when it populates a dependency. This allows subsequent calls to <b>find_package()</b> &lt;#command:find_package&gt; for the same dependency to reuse the populated contents instead of trying to satisfy the dependency from somewhere external to the build. Projects may also want to write files into this directory in some situations (see Integrating With find_package() &lt;#fetchcontent-find-package-integration-examples&gt; for examples).</p>
<p>The directory that <b>CMAKE_FIND_PACKAGE_REDIRECTS_DIR</b> points to will always be erased and recreated empty at the start of every CMake run. Any files written into this directory during the CMake run will be lost the next time CMake configures the project.</p>
<p><b>CMAKE_FIND_PACKAGE_REDIRECTS_DIR</b> is only set in CMake project mode. It is not set when CMake is run in script mode (i.e. <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt;).</p> <h3>CMAKE_FIND_PACKAGE_SORT_DIRECTION</h3>
<p>Added in version 3.7.</p>

<p>Changed in version 4.2: The default sort direction has changed from <b>DEC</b> to <b>ASC</b>.</p>

<p>The sorting direction used by <b>CMAKE_FIND_PACKAGE_SORT_ORDER</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_ORDER&gt;. It can assume one of the following values:</p> <dl> 
<dt><b><b>ASC</b></b></dt> 
<dd>Ordering is done in ascending mode. The lowest folder found will be tested first.</dd> 
<dt><b><b>DEC</b></b></dt> 
<dd>Default. Ordering is done in descending mode. The highest folder found will be tested first.</dd>
</dl><p>If <b>CMAKE_FIND_PACKAGE_SORT_ORDER</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_ORDER&gt; is set to <b>NONE</b> this variable has no effect.</p> <h3>CMAKE_FIND_PACKAGE_SORT_ORDER</h3>
<p>Added in version 3.7.</p>

<p>Changed in version 4.2: The default sort order has changed from <b>NONE</b> to <b>NATURAL</b>.</p>

<p>The default order for sorting directories which match a search path containing a glob expression found using <b>find_package()</b> &lt;#command:find_package&gt;. It can assume one of the following values:</p> <dl> 
<dt><b><b>NONE</b></b></dt> 
<dd>No attempt is done to sort directories. The first valid package found will be selected.</dd> 
<dt><b><b>NAME</b></b></dt> 
<dd>Sort directories lexicographically before searching.</dd> 
<dt><b><b>NATURAL</b></b></dt> 
<dd>Default. Sort directories using natural order (see <b><a href="/docs/linux/man/3-strverscmp/">strverscmp</a>(3)</b> manual), i.e. such that contiguous digits are compared as whole numbers.</dd>
</dl><p>Natural sorting is employed by default to return the highest version when multiple versions of the same library are available to be found by <b>find_package()</b> &lt;#command:find_package&gt;. For example suppose that the following libraries have package configuration files on disk, in a directory of the same name, with all such directories residing in the same parent directory:</p> <ul> <li><b>libX-1.1.0</b></li> <li><b>libX-1.2.9</b></li> <li><b>libX-1.2.10</b></li>
</ul><p>The default order of <b>NATURAL</b> will select the one with the highest version number, i.e. <b>libX-1.2.10</b>.</p>
<p>The sort direction can be controlled using the <b>CMAKE_FIND_PACKAGE_SORT_DIRECTION</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_DIRECTION&gt; variable (by default descending, i.e. <b>libX-1.2</b> will be tested before <b>libX-1.0</b> and <b>lib-B</b> will be tested before <b>lib-A</b>).</p> <h3>CMAKE_FIND_REQUIRED</h3>
<p>Added in version 4.1.</p>

<p>If enabled, the following commands are treated as having the <b>REQUIRED</b> keyword unless provided with the <b>OPTIONAL</b> keyword:</p> <ul> <li><b>find_package()</b> &lt;#command:find_package&gt;</li> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li>
</ul><p>When <b>find_package()</b> &lt;#command:find_package&gt; loads a <b>Find&lt;PackageName&gt;.cmake</b> or <b>&lt;PackageName&gt;Config.cmake</b> module, the <b>CMAKE_FIND_REQUIRED</b> variable is automatically unset within it to restore the default behavior for nested find operations. The module is free to set the <b>CMAKE_FIND_REQUIRED</b> variable itself to opt-in to the behavior.</p>
<p>Note that enabling this variable breaks some commonly used patterns. Multiple calls to <b>find_package()</b> &lt;#command:find_package&gt; are sometimes used to obtain a different search order to the default.</p>
<p>See also the <b>CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;&gt; variable for making a <b>find_package()</b> &lt;#command:find_package&gt; call <b>REQUIRED</b>, and for additional information on how enabling these variables can break commonly used patterns.</p> <h3>CMAKE_GENERATOR</h3>
<p>The generator used to build the project. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>The name of the generator that is being used to generate the build files. (e.g. <b>Unix Makefiles</b>, <b>Ninja</b>, etc.)</p>
<p>The value of this variable should never be modified by project code. A generator may be selected via the <b>cmake -G</b> &lt;#cmdoption-cmake-G&gt; option, interactively in <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt;, or via the <b>CMAKE_GENERATOR</b> &lt;#envvar:CMAKE_GENERATOR&gt; environment variable.</p> <h3>CMAKE_GENERATOR_INSTANCE</h3>
<p>Added in version 3.11.</p>

<p>Generator-specific instance specification provided by user.</p>
<p>Some CMake generators support selection of an instance of the native build system when multiple instances are available. If the user specifies an instance (e.g. by setting this cache entry or via the <b>CMAKE_GENERATOR_INSTANCE</b> &lt;#envvar:CMAKE_GENERATOR_INSTANCE&gt; environment variable), or after a default instance is chosen when a build tree is first configured, the value will be available in this variable.</p>
<p>The value of this variable should never be modified by project code. A toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable may initialize <b>CMAKE_GENERATOR_INSTANCE</b> as a cache entry. Once a given build tree has been initialized with a particular value for this variable, changing the value has undefined behavior.</p>
<p>Instance specification is supported only on specific generators.</p> <h3>Visual Studio Instance Selection</h3>
<p>Visual Studio Generators &lt;#visual-studio-generators&gt; support instance specification for Visual Studio 2017 and above. The <b>CMAKE_GENERATOR_INSTANCE</b> variable may be set as a cache entry selecting an instance of Visual Studio via one of the following forms:</p> <ul> <li><b>location</b></li> <li><b>location[,key=value]*</b></li> <li><b>key=value[,key=value]*</b></li>
</ul><p>The <b>location</b> specifies the absolute path to the top-level directory of the VS installation.</p>
<p>The <b>key=value</b> pairs form a comma-separated list of options to specify details of the instance selection. Supported pairs are:</p> <dl> 
<dt><b><b>version=&lt;major&gt;.&lt;minor&gt;.&lt;date&gt;.&lt;build&gt;</b></b></dt> 
<dd>Added in version 3.23.  <p>Specify the 4-component VS Build Version, a.k.a. Build Number.</p> <p>The components are:</p> <p><b>&lt;major&gt;.&lt;minor&gt;</b></p> </dd>
</dl> <p>The VS major and minor version numbers. These are the same as the release version numbers.</p><p><b>&lt;date&gt;</b></p> <p>A build date in the format <b>MMMDD</b>, where <b>MMM</b> is a month index since an epoch used by Microsoft, and <b>DD</b> is a day in that month.</p><p><b>&lt;build&gt;</b></p> <p>A build index on the day represented by <b>&lt;date&gt;</b>.</p><p>The build number is reported by <b>vswhere</b> as <b>installationVersion</b>. For example, VS 16.11.10 has build number <b>16.11.32126.315</b>.</p><p>Added in version 3.23: A portable VS instance, which is not known to the Visual Studio Installer, may be specified by providing both <b>location</b> and <b>version=</b>.</p>

<p>If the value of <b>CMAKE_GENERATOR_INSTANCE</b> is not specified explicitly by the user or a toolchain file, CMake queries the Visual Studio Installer to locate VS instances, chooses one, and sets the variable as a cache entry to hold the value persistently. If an environment variable of the form <b>VS##0COMNTOOLS</b>, where <b>##</b> the Visual Studio major version number, is set and points to the <b>Common7/Tools</b> directory within one of the VS instances, that instance will be used. Otherwise, if more than one VS instance is installed we do not define which one is chosen by default.</p>
<p>The VS version build number of the selected VS instance is provided in the <b>CMAKE_VS_VERSION_BUILD_NUMBER</b> &lt;#variable:CMAKE_VS_VERSION_BUILD_NUMBER&gt; variable.</p> <h3>CMAKE_GENERATOR_PLATFORM</h3>
<p>Added in version 3.1.</p>

<p>Generator-specific target platform specification provided by user.</p>
<p>Some CMake generators support a target platform name to be given to the native build system to choose a compiler toolchain. If the user specifies a platform name (e.g. via the <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option or via the <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#envvar:CMAKE_GENERATOR_PLATFORM&gt; environment variable) the value will be available in this variable.</p>
<p>The value of this variable should never be modified by project code. A toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable may initialize <b>CMAKE_GENERATOR_PLATFORM</b>. Once a given build tree has been initialized with a particular value for this variable, changing the value has undefined behavior.</p>
<p>Platform specification is supported only on specific generators:</p> <ul> <li>For Visual Studio Generators &lt;#visual-studio-generators&gt; with VS 2005 and above this specifies the target architecture.</li> <li>For <b>Green Hills MULTI</b> &lt;#generator:Green Hills MULTI&gt; this specifies the target architecture.</li>
</ul><p>See native build system documentation for allowed platform names.</p> <h3>Visual Studio Platform Selection</h3>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; support platform specification using one of these forms:</p> <ul> <li><b>platform</b></li> <li><b>platform[,key=value]*</b></li> <li><b>key=value[,key=value]*</b></li>
</ul><p>The <b>platform</b> specifies the target platform (VS target architecture), such as <b>x64</b>, <b>ARM64</b>, or <b>Win32</b>. The selected platform name is provided in the <b>CMAKE_VS_PLATFORM_NAME</b> &lt;#variable:CMAKE_VS_PLATFORM_NAME&gt; variable.</p>
<p>The <b>key=value</b> pairs form a comma-separated list of options to specify generator-specific details of the platform selection. Supported pairs are:</p> <dl> 
<dt><b><b>version=&lt;version&gt;</b></b></dt> 
<dd>Added in version 3.27.  <p>Specify the Windows SDK version to use. This is supported by VS 2015 and above when targeting Windows or Windows Store. CMake will set the <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION&gt; variable to the selected SDK version.</p> <p>The <b>&lt;version&gt;</b> may be one of:</p> </dd>
</dl> <dl> 
<dt><b><b>10.0</b></b></dt> 
<dd>Specify that any 10.0 SDK version may be used, and let Visual Studio pick one. This is supported by VS 2019 and above.</dd> 
<dt><b><b>10.0.&lt;build&gt;.&lt;increment&gt;</b></b></dt> 
<dd>Specify the exact 4-component SDK version, e.g., <b>10.0.19041.0</b>. The specified version of the SDK must be installed. It may not exceed the value of <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM&gt;, if that variable is set.</dd> 
<dt><b><b>8.1</b></b></dt> 
<dd>Specify the 8.1 SDK version. This is always supported by VS 2015. On VS 2017 and above the 8.1 SDK must be installed.</dd>
</dl>
<p>If the <b>version</b> field is not specified, CMake selects a version as described in the <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION&gt; variable documentation.</p><h3>CMAKE_GENERATOR_TOOLSET</h3>
<p>Native build system toolset specification provided by user.</p>
<p>Some CMake generators support a toolset specification to tell the native build system how to choose a compiler. If the user specifies a toolset (e.g. via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option or via the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#envvar:CMAKE_GENERATOR_TOOLSET&gt; environment variable) the value will be available in this variable.</p>
<p>The value of this variable should never be modified by project code. A toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable may initialize <b>CMAKE_GENERATOR_TOOLSET</b>. Once a given build tree has been initialized with a particular value for this variable, changing the value has undefined behavior.</p>
<p>Toolset specification is supported only on specific generators:</p> <ul> <li>Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2010 and above</li> <li>The <b>Xcode</b> &lt;#generator:Xcode&gt; generator for Xcode 3.0 and above</li> <li>The <b>Green Hills MULTI</b> &lt;#generator:Green Hills MULTI&gt; generator</li>
</ul><p>See native build system documentation for allowed toolset names.</p> <h3>Visual Studio Toolset Selection</h3>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; support toolset specification using one of these forms:</p> <ul> <li><b>toolset</b></li> <li><b>toolset[,key=value]*</b></li> <li><b>key=value[,key=value]*</b></li>
</ul><p>The <b>toolset</b> specifies the toolset name. The selected toolset name is provided in the <b>CMAKE_VS_PLATFORM_TOOLSET</b> &lt;#variable:CMAKE_VS_PLATFORM_TOOLSET&gt; variable.</p>
<p>The <b>key=value</b> pairs form a comma-separated list of options to specify generator-specific details of the toolset selection. Supported pairs are:</p> <dl> 
<dt><b><b>cuda=&lt;version&gt;|&lt;path&gt;</b></b></dt> 
<dd>Specify the CUDA toolkit version to use or the path to a standalone CUDA toolkit directory. Supported by VS 2010 and above. The version can only be used with the CUDA toolkit VS integration globally installed. See the <b>CMAKE_VS_PLATFORM_TOOLSET_CUDA</b> &lt;#variable:CMAKE_VS_PLATFORM_TOOLSET_CUDA&gt; and <b>CMAKE_VS_PLATFORM_TOOLSET_CUDA_CUSTOM_DIR</b> &lt;#variable:CMAKE_VS_PLATFORM_TOOLSET_CUDA_CUSTOM_DIR&gt; variables.</dd> 
<dt><b><b>fortran=&lt;compiler&gt;</b></b></dt> 
<dd>Added in version 3.29.  <p>Specify the Fortran compiler to use, among those that have the required Visual Studio Integration feature installed. The value may be one of:</p> </dd>
</dl> <dl> 
<dt><b><b>ifort</b></b></dt> 
<dd>Intel classic Fortran compiler.</dd> 
<dt><b><b>ifx</b></b></dt> 
<dd>Intel oneAPI Fortran compiler.</dd>
</dl>
<p>See the <b>CMAKE_VS_PLATFORM_TOOLSET_FORTRAN</b> &lt;#variable:CMAKE_VS_PLATFORM_TOOLSET_FORTRAN&gt; variable.</p>
<dl> 
<dt><b><b>host=&lt;arch&gt;</b></b></dt> 
<dd>Specify the host tools architecture as <b>x64</b> or <b>x86</b>. Supported by VS 2013 and above. See the <b>CMAKE_VS_PLATFORM_TOOLSET_HOST_ARCHITECTURE</b> &lt;#variable:CMAKE_VS_PLATFORM_TOOLSET_HOST_ARCHITECTURE&gt; variable.</dd> 
<dt><b><b>version=&lt;version&gt;</b></b></dt> 
<dd>Specify the toolset version to use. Supported by VS 2017 and above with the specified toolset installed. See the <b>CMAKE_VS_PLATFORM_TOOLSET_VERSION</b> &lt;#variable:CMAKE_VS_PLATFORM_TOOLSET_VERSION&gt; variable.</dd> 
<dt><b><b>VCTargetsPath=&lt;path&gt;</b></b></dt> 
<dd>Specify an alternative <b>VCTargetsPath</b> value for Visual Studio project files. This allows use of VS platform extension configuration files (<b>.props</b> and <b>.targets</b>) that are not installed with VS.</dd>
</dl><h3>Visual Studio Toolset Customization</h3>
<p><b>These are unstable interfaces with no compatibility guarantees</b> because they hook into undocumented internal CMake implementation details. Institutions may use these to internally maintain support for non-public Visual Studio platforms and toolsets, but must accept responsibility to make updates as changes are made to CMake.</p>
<p>Additional <b>key=value</b> pairs are available:</p> <dl> 
<dt><b><b>customFlagTableDir=&lt;path&gt;</b></b></dt> 
<dd>Added in version 3.21.  <p>Specify the absolute path to a directory from which to load custom flag tables stored as JSON documents with file names of the form <b>&lt;platform&gt;_&lt;toolset&gt;_&lt;tool&gt;.json</b> or <b>&lt;platform&gt;_&lt;tool&gt;.json</b>, where <b>&lt;platform&gt;</b> is the <b>CMAKE_VS_PLATFORM_NAME</b> &lt;#variable:CMAKE_VS_PLATFORM_NAME&gt;, <b>&lt;toolset&gt;</b> is the <b>CMAKE_VS_PLATFORM_TOOLSET</b> &lt;#variable:CMAKE_VS_PLATFORM_TOOLSET&gt;, and <b>&lt;tool&gt;</b> is the tool for which the flag table is meant. <b>This naming pattern is an internal CMake implementation detail.</b> The <b>&lt;tool&gt;</b> names are undocumented. The format of the <b>.json</b> flag table files is undocumented.</p> </dd>
</dl><h3>CMAKE_IMPORT_LIBRARY_PREFIX</h3>
<p>The prefix for import libraries that you link to.</p>
<p>The prefix to use for the name of an import library if used on this platform.</p>
<p><b>CMAKE_IMPORT_LIBRARY_PREFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_IMPORT_LIBRARY_SUFFIX</h3>
<p>The suffix for import libraries that you link to.</p>
<p>The suffix to use for the end of an import library filename if used on this platform.</p>
<p><b>CMAKE_IMPORT_LIBRARY_SUFFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_JOB_POOL_COMPILE</h3>
<p>This variable is used to initialize the <b>JOB_POOL_COMPILE</b> &lt;#prop_tgt:JOB_POOL_COMPILE&gt; property on all the targets. See <b>JOB_POOL_COMPILE</b> &lt;#prop_tgt:JOB_POOL_COMPILE&gt; for additional information.</p> <h3>CMAKE_JOB_POOL_LINK</h3>
<p>This variable is used to initialize the <b>JOB_POOL_LINK</b> &lt;#prop_tgt:JOB_POOL_LINK&gt; property on all the targets. See <b>JOB_POOL_LINK</b> &lt;#prop_tgt:JOB_POOL_LINK&gt; for additional information.</p> <h3>CMAKE_JOB_POOL_PRECOMPILE_HEADER</h3>
<p>Added in version 3.17.</p>

<p>This variable is used to initialize the <b>JOB_POOL_PRECOMPILE_HEADER</b> &lt;#prop_tgt:JOB_POOL_PRECOMPILE_HEADER&gt; property on all the targets. See <b>JOB_POOL_PRECOMPILE_HEADER</b> &lt;#prop_tgt:JOB_POOL_PRECOMPILE_HEADER&gt; for additional information.</p> <h3>CMAKE_JOB_POOLS</h3>
<p>Added in version 3.11.</p>

<p>If the <b>JOB_POOLS</b> &lt;#prop_gbl:JOB_POOLS&gt; global property is not set, the value of this variable is used in its place. See <b>JOB_POOLS</b> &lt;#prop_gbl:JOB_POOLS&gt; for additional information.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_AR</h3>
<p>Added in version 3.9.</p>

<p>A wrapper around <b>ar</b> adding the appropriate <b>--plugin</b> option for the compiler.</p>
<p>See also <b>CMAKE_AR</b> &lt;#variable:CMAKE_AR&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_ARCHITECTURE_ID</h3>
<p>Added in version 3.10.</p>

<p>List &lt;#cmake-language-lists&gt; of identifiers indicating the target architecture(s) of the compiler for language <b>&lt;LANG&gt;</b>.</p>
<p>Typically the list has one entry unless <b>CMAKE_OSX_ARCHITECTURES</b> &lt;#variable:CMAKE_OSX_ARCHITECTURES&gt; lists multiple architectures.</p>
<p>Possible values for each platform are documented in the following sections.</p> <h3>Apple Platforms</h3>
<p>Added in version 4.1.</p>

<p>These identifiers are used when the <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; targets an Apple platform (<b>__APPLE__</b> is defined).</p> <dl> 
<dt><b><b>arm64</b></b></dt> 
<dd>ARM 64-bit</dd> 
<dt><b><b>arm64e</b></b></dt> 
<dd>ARM 64-bit with Pointer Authentication (PACs)</dd> 
<dt><b><b>arm64_32</b></b></dt> 
<dd>ARM 64-bit with 32-bit pointers (watchOS)</dd> 
<dt><b><b>armv5</b>, <b>armv6</b>, <b>armv7</b>, <b>armv7k</b>, <b>armv7s</b></b></dt> 
<dd>ARM 32-bit</dd> 
<dt><b><b>i386</b>, <b>i486</b>, <b>i586</b>, <b>i686</b></b></dt> 
<dd>Intel 32-bit</dd> 
<dt><b><b>ppc</b></b></dt> 
<dd>PowerPC 32-bit</dd> 
<dt><b><b>x86_64</b></b></dt> 
<dd>Intel 64-bit</dd>
</dl><h3>UNIX Platforms</h3>
<p>Added in version 4.1.</p>

<p>These identifiers are used when the <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; targets a UNIX platform.</p> <dl> 
<dt><b><b>aarch64</b></b></dt> 
<dd>ARM 64-bit</dd> 
<dt><b><b>alpha</b></b></dt> 
<dd>DEC Alpha</dd> 
<dt><b><b>armv5</b>, <b>armv6</b>, <b>armv7</b></b></dt> 
<dd>ARM 32-bit</dd> 
<dt><b><b>i386</b>, <b>i486</b>, <b>i586</b>, <b>i686</b></b></dt> 
<dd>Intel 32-bit</dd> 
<dt><b><b>ia64</b></b></dt> 
<dd>Itanium 64-bit</dd> 
<dt><b><b>loongarch32</b></b></dt> 
<dd>LoongArch 32-bit</dd> 
<dt><b><b>loongarch64</b></b></dt> 
<dd>LoongArch 64-bit</dd> 
<dt><b><b>m68k</b></b></dt> 
<dd>Motorola 68000</dd> 
<dt><b><b>mips</b></b></dt> 
<dd>MIPS 32-bit big-endian</dd> 
<dt><b><b>mipsel</b></b></dt> 
<dd>MIPS 32-bit little-endian</dd> 
<dt><b><b>mips64</b></b></dt> 
<dd>MIPS 64-bit big-endian</dd> 
<dt><b><b>mips64el</b></b></dt> 
<dd>MIPS 64-bit little-endian</dd> 
<dt><b><b>parisc</b></b></dt> 
<dd>PA-RISC 32-bit</dd> 
<dt><b><b>parisc64</b></b></dt> 
<dd>PA-RISC 64-bit</dd> 
<dt><b><b>ppc</b></b></dt> 
<dd>PowerPC 32-bit big-endian</dd> 
<dt><b><b>ppcle</b></b></dt> 
<dd>PowerPC 32-bit little-endian</dd> 
<dt><b><b>ppc64</b></b></dt> 
<dd>PowerPC 64-bit big-endian</dd> 
<dt><b><b>ppc64le</b></b></dt> 
<dd>PowerPC 64-bit little-endian</dd> 
<dt><b><b>riscv32</b></b></dt> 
<dd>RISC-V 32-bit</dd> 
<dt><b><b>riscv64</b></b></dt> 
<dd>RISC-V 64-bit</dd> 
<dt><b><b>s390</b>, <b>s390x</b></b></dt> 
<dd>IBM Z</dd> 
<dt><b><b>sparc</b></b></dt> 
<dd>SPARC 32-bit</dd> 
<dt><b><b>sparcv9</b></b></dt> 
<dd>SPARC 64-bit</dd> 
<dt><b><b>sw_64</b></b></dt> 
<dd>Sunway</dd> 
<dt><b><b>wasm32</b></b></dt> 
<dd>WebAssembly (Emscripten) 32-bit</dd> 
<dt><b><b>wasm64</b></b></dt> 
<dd>WebAssembly (Emscripten) 64-bit</dd> 
<dt><b><b>x86_64</b></b></dt> 
<dd>Intel 64-bit</dd>
</dl><h3>Windows Platforms with GNU ABI (MinGW)</h3>
<p>Added in version 4.1.</p>

<p>These identifiers are used when the <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; targets Windows with a GNU ABI (<b>_WIN32</b> and <b>__MINGW32__</b> are defined).</p> <dl> 
<dt><b><b>aarch64</b></b></dt> 
<dd>ARM 64-bit</dd> 
<dt><b><b>armv7</b></b></dt> 
<dd>ARM 32-bit</dd> 
<dt><b><b>i386</b>, <b>i486</b>, <b>i586</b>, <b>i686</b></b></dt> 
<dd>Intel 32-bit</dd> 
<dt><b><b>x86_64</b></b></dt> 
<dd>Intel 64-bit</dd>
</dl><h3>Windows Platforms with MSVC ABI</h3>
<p>Added in version 3.10.</p>

<p>These identifiers are used when the <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; targets Windows with a MSVC ABI (<b>_WIN32</b> and <b>_MSC_VER</b> are defined).</p> <dl> 
<dt><b><b>ARM64</b></b></dt> 
<dd>ARM 64-bit</dd> 
<dt><b><b>ARM64EC</b></b></dt> 
<dd>ARM 64-bit Emulation-Compatible</dd> 
<dt><b><b>ARMV4I</b>, <b>ARMV5I</b>, <b>ARMV7</b></b></dt> 
<dd>ARM 32-bit</dd> 
<dt><b><b>IA64</b></b></dt> 
<dd>Itanium 64-bit</dd> 
<dt><b><b>MIPS</b></b></dt> 
<dd>MIPS</dd> 
<dt><b><b>SHx</b>, <b>SH3</b>, <b>SH3DSP</b>, <b>SH4</b>, <b>SH5</b></b></dt> 
<dd>SuperH</dd> 
<dt><b><b>x64</b></b></dt> 
<dd>Intel 64-bit</dd> 
<dt><b><b>X86</b></b></dt> 
<dd>Intel 32-bit</dd>
</dl><h3>Windows Platforms with Watcom ABI</h3>
<p>Added in version 3.10.</p>

<p>These identifiers are used when <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>OpenWatcom</b> or <b>Watcom</b>.</p> <dl> 
<dt><b><b>I86</b></b></dt> 
<dd>Intel 16-bit</dd> 
<dt><b><b>X86</b></b></dt> 
<dd>Intel 32-bit</dd>
</dl><h3>Green Hills MULTI Platforms</h3>
<p>Added in version 3.14.</p>

<p>These identifiers are used when <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>GHS</b>.</p> <dl> 
<dt><b><b>ARM</b></b></dt> 
<dd>ARM 32-bit</dd> 
<dt><b><b>PPC</b></b></dt> 
<dd>PowerPC 32-bit</dd> 
<dt><b><b>PPC64</b></b></dt> 
<dd>PowerPC 64-bit</dd> 
<dt><b><b>x64</b></b></dt> 
<dd>Intel 64-bit</dd> 
<dt><b><b>X86</b></b></dt> 
<dd>Intel 32-bit</dd>
</dl><h3>IAR Platforms</h3>
<p>Added in version 3.10.</p>

<p>These identifiers are used when <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>IAR</b>.</p> <dl> 
<dt><b><b>8051</b></b></dt> 
<dd>Intel 8051-compatible 8-bit</dd> 
<dt><b><b>ARM</b></b></dt> 
<dd>ARM 32-/64-bit</dd> 
<dt><b><b>AVR</b></b></dt> 
<dd>Microchip AVR 8-bit</dd> 
<dt><b><b>MSP430</b></b></dt> 
<dd>Texas Instruments MSP430 16-bit</dd> 
<dt><b><b>RH850</b></b></dt> 
<dd>Renesas Electronics RH850 32-bit</dd> 
<dt><b><b>RISCV</b></b></dt> 
<dd>RISC-V 32-/64-bit</dd> 
<dt><b><b>RL78</b></b></dt> 
<dd>Renesas Electronics RL78 16-bit</dd> 
<dt><b><b>RX</b></b></dt> 
<dd>Renesas Electronics RX 32-bit</dd> 
<dt><b><b>STM8</b></b></dt> 
<dd>STMicroelectronics STM8 8-bit</dd> 
<dt><b><b>V850</b></b></dt> 
<dd>Renesas Electronics V850 32-bit</dd>
</dl><h3>Renesas Compiler Platforms</h3>
<p>Added in version 4.1.</p>

<p>These identifiers are used when <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>Renesas</b>.</p> <dl> 
<dt><b><b>RH850</b></b></dt> 
<dd>Renesas Electronics RH850</dd> 
<dt><b><b>RL78</b></b></dt> 
<dd>Renesas Electronics RL78</dd> 
<dt><b><b>RX</b></b></dt> 
<dd>Renesas Electronics RX</dd>
</dl><h3>TASKING Platforms</h3>
<p>Added in version 3.25.</p>

<p>These identifiers are used when <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>Tasking</b>.</p> <dl> 
<dt><b><b>8051</b></b></dt> 
 
<dt><b><b>ARC</b></b></dt> 
 
<dt><b><b>ARM</b></b></dt> 
 
<dt><b><b>MCS</b></b></dt> 
 
<dt><b><b>PCP</b></b></dt> 
 
<dt><b><b>TriCore</b></b></dt> 

</dl><h3>Texas Instruments Platforms</h3>
<p>Added in version 3.19.</p>

<p>These identifiers are used when <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>TI</b>.</p> <dl> 
<dt><b><b>ARM</b></b></dt> 
 
<dt><b><b>Blackfin</b></b></dt> 
 
<dt><b><b>MSP430</b></b></dt> 
 
<dt><b><b>SHARC</b></b></dt> 
 
<dt><b><b>TMS320C28x</b></b></dt> 
 
<dt><b><b>TMS320C6x</b></b></dt> 

</dl><h3>CMAKE_&lt;LANG&gt;_COMPILER_FRONTEND_VARIANT</h3>
<p>Added in version 3.14.</p>

<p>Identification string of the compiler frontend variant.</p>
<p>Some compilers have multiple, different frontends for accepting command line options. (For example <b>Clang</b> originally only had a frontend compatible with the <b>GNU</b> compiler but since its port to Windows (<b>Clang-Cl</b>) it now also supports a frontend compatible with <b>MSVC</b>.) When CMake detects such a compiler it sets this variable to what would have been the <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; for the compiler whose frontend it resembles.</p>
<p><b>Note:</b></p> <p>In other words, this variable describes what command line options and language extensions the compiler frontend expects.</p><p>Changed in version 3.26: This variable is set for <b>GNU</b>, <b>MSVC</b>, and <b>AppleClang</b> compilers that have only one frontend variant.</p>
 <h3>CMAKE_&lt;LANG&gt;_COMPILER_LINKER</h3>
<p>Added in version 3.29.</p>

<p>The full path to the linker for <b>LANG</b>.</p>
<p>This is the command that will be used as the <b>&lt;LANG&gt;</b> linker.</p>
<p>This variable is not guaranteed to be defined for all linkers or languages.</p>
<p><b>Note:</b></p> <p>This variable is read-only. It must not be set by the user. To select a specific linker, use the <b>CMAKE_LINKER_TYPE</b> &lt;#variable:CMAKE_LINKER_TYPE&gt; variable or the <b>LINKER_TYPE</b> &lt;#prop_tgt:LINKER_TYPE&gt; target property.</p><h3>CMAKE_&lt;LANG&gt;_COMPILER_LINKER_FRONTEND_VARIANT</h3>
<p>Added in version 3.29.</p>

<p>Identification string of the linker frontend variant.</p>
<p>Some linkers have multiple, different frontends for accepting command line options. For example, <b>LLVM LLD</b> originally only had a frontend compatible with the <b>GNU</b> compiler, but since its port to Windows (<b>lld-link</b>), it now also supports a frontend compatible with <b>MSVC</b>. When CMake detects such a linker, it sets this variable to what would have been the <b>CMAKE_&lt;LANG&gt;_COMPILER_LINKER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_LINKER_ID&gt; for the linker whose frontend it resembles.</p>
<p><b>Note:</b></p> <p>In other words, this variable describes what command line options and language extensions the linker frontend expects.</p><h3>CMAKE_&lt;LANG&gt;_COMPILER_LINKER_ID</h3>
<p>Added in version 3.29.</p>

<p>Linker identification string.</p>
<p>A short string unique to the linker vendor. Possible values include:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Name</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>AppleClang</b></td> <td>Apple Clang</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LLD</b></td> <td>LLVM LLD &lt;https://lld.llvm.org&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>GNU</b></td> <td>GNU Binutils - ld linker &lt;https://sourceware.org/binutils&gt; (also known as <b>bfd</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>GNUgold</b></td> <td>GNU Binutils - gold linker &lt;https://sourceware.org/binutils&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MSVC</b></td> <td>Microsoft Visual Studio &lt;https://visualstudio.microsoft.com&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MOLD</b></td> <td>mold: A Modern Linker &lt;https://github.com/rui314/mold&gt;, or on Apple the sold &lt;https://github.com/bluewhalesystems/sold&gt; linker</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>AIX</b></td> <td>AIX system linker</td> </tr> <tr> <td style="border-right-style: solid;"><b>Solaris</b></td> <td>SunOS system linker</td> </tr>
</table>
<p>This variable is not guaranteed to be defined for all linkers or languages.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_LINKER_VERSION</h3>
<p>Added in version 3.29.</p>

<p>Linker version string.</p>
<p>Linker version in major[.minor[.patch[.tweak]]] format. This variable is not guaranteed to be defined for all linkers or languages.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_RANLIB</h3>
<p>Added in version 3.9.</p>

<p>A wrapper around <b>ranlib</b> adding the appropriate <b>--plugin</b> option for the compiler.</p>
<p>See also <b>CMAKE_RANLIB</b> &lt;#variable:CMAKE_RANLIB&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_DEVICE_LINK_MODE</h3>
<p>Added in version 4.0.</p>

<p>Defines how the device link step is done. The possible values are:</p> <dl> 
<dt><b><b>DRIVER</b></b></dt> 
<dd>The compiler is used as driver for the device link step.</dd> 
<dt><b><b>LINKER</b></b></dt> 
<dd>The linker is used directly for the device link step.</dd>
</dl><p>This variable is read-only. Setting it is undefined behavior.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_SUFFIX</h3>
<p>Added in version 3.16.</p>

<p>Language-specific suffix for libraries that you link to.</p>
<p>The suffix to use for the end of a library filename, <b>.lib</b> on Windows.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_MODE</h3>
<p>Added in version 4.0.</p>

<p>Defines how the link step is done. The possible values are:</p> <dl> 
<dt><b><b>DRIVER</b></b></dt> 
<dd>The compiler is used as driver for the link step.</dd> 
<dt><b><b>LINKER</b></b></dt> 
<dd>The linker is used directly for the link step.</dd>
</dl><p>This variable is read-only. Setting it is undefined behavior.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;&gt; variable.</dd>
</dl><h3>CMAKE_LINK_LIBRARY_SUFFIX</h3>
<p>The suffix for libraries that you link to.</p>
<p>The suffix to use for the end of a library filename, <b>.lib</b> on Windows.</p> <h3>CMAKE_LINK_SEARCH_END_STATIC</h3>
<p>Added in version 3.4.</p>

<p>End a link line such that static system libraries are used.</p>
<p>Some linkers support switches such as <b>-Bstatic</b> and <b>-Bdynamic</b> to determine whether to use static or shared libraries for <b>-lXXX</b> options. CMake uses these options to set the link type for libraries whose full paths are not known or (in some cases) are in implicit link directories for the platform. By default CMake adds an option at the end of the library list (if necessary) to set the linker search type back to its starting type. This property switches the final linker search type to <b>-Bstatic</b> regardless of how it started.</p>
<p>This variable is used to initialize the target property <b>LINK_SEARCH_END_STATIC</b> &lt;#prop_tgt:LINK_SEARCH_END_STATIC&gt; for all targets. If set, its value is also used by the <b>try_compile()</b> &lt;#command:try_compile&gt; command.</p>
<p>See also <b>CMAKE_LINK_SEARCH_START_STATIC</b> &lt;#variable:CMAKE_LINK_SEARCH_START_STATIC&gt;.</p> <h3>CMAKE_LINK_SEARCH_START_STATIC</h3>
<p>Added in version 3.4.</p>

<p>Assume the linker looks for static libraries by default.</p>
<p>Some linkers support switches such as <b>-Bstatic</b> and <b>-Bdynamic</b> to determine whether to use static or shared libraries for <b>-lXXX</b> options. CMake uses these options to set the link type for libraries whose full paths are not known or (in some cases) are in implicit link directories for the platform. By default the linker search type is assumed to be <b>-Bdynamic</b> at the beginning of the library list. This property switches the assumption to <b>-Bstatic</b>. It is intended for use when linking an executable statically (e.g. with the GNU <b>-static</b> option).</p>
<p>This variable is used to initialize the target property <b>LINK_SEARCH_START_STATIC</b> &lt;#prop_tgt:LINK_SEARCH_START_STATIC&gt; for all targets. If set, its value is also used by the <b>try_compile()</b> &lt;#command:try_compile&gt; command.</p>
<p>See also <b>CMAKE_LINK_SEARCH_END_STATIC</b> &lt;#variable:CMAKE_LINK_SEARCH_END_STATIC&gt;.</p> <h3>CMAKE_LIST_FILE_NAME</h3>
<p>Added in version 4.0.</p>

<p>The name of the CMake project files. This determines the top-level file processed when CMake is configured, and the file processed by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt;.</p>
<p>By default, this is <b>CMakeLists.txt</b>. If set to anything else, <b>CMakeLists.txt</b> will be used as a fallback whenever the specified file cannot be found within a project subdirectory.</p>
<p>This variable reports the value set via the <b>cmake --project-file</b> &lt;#cmdoption-cmake-project-file&gt; option. The value of this variable should never be set directly by projects or users.</p>
<p><b>Warning:</b></p> <p>The use of alternate project file names is intended for temporary use by developers during an incremental transition and not for publication of a final product. CMake will always emit a warning when the project file is anything other than <b>CMakeLists.txt</b>.</p><h3>CMAKE_MAJOR_VERSION</h3>
<p>First version number component of the <b>CMAKE_VERSION</b> &lt;#variable:CMAKE_VERSION&gt; variable.</p> <h3>CMAKE_MAKE_PROGRAM</h3>
<p>Tool that can launch the native build system. The value may be the full path to an executable or just the tool name if it is expected to be in the <b>PATH</b>.</p>
<p>The tool selected depends on the <b>CMAKE_GENERATOR</b> &lt;#variable:CMAKE_GENERATOR&gt; used to configure the project:</p> <ul> <li>The Makefile Generators &lt;#makefile-generators&gt; set this to <b>make</b>, <b>gmake</b>, or a generator-specific tool (e.g. <b>nmake</b> for <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt;). <p>These generators store <b>CMAKE_MAKE_PROGRAM</b> in the CMake cache so that it may be edited by the user.</p> </li> <li>The <b>Ninja</b> &lt;#generator:Ninja&gt; generator sets this to <b>ninja</b>. <p>This generator stores <b>CMAKE_MAKE_PROGRAM</b> in the CMake cache so that it may be edited by the user.</p> </li> <li>The <b>Xcode</b> &lt;#generator:Xcode&gt; generator sets this to <b>xcodebuild</b>. <p>This generator prefers to lookup the build tool at build time rather than to store <b>CMAKE_MAKE_PROGRAM</b> in the CMake cache ahead of time. This is because <b>xcodebuild</b> is easy to find.</p> <p>For compatibility with versions of CMake prior to 3.2, if a user or project explicitly adds <b>CMAKE_MAKE_PROGRAM</b> to the CMake cache then CMake will use the specified value.</p> </li> <li>The Visual Studio Generators &lt;#visual-studio-generators&gt; set this to the full path to <b>MSBuild.exe</b> or <b>devenv.com</b>. (See also variables <b>CMAKE_VS_MSBUILD_COMMAND</b> &lt;#variable:CMAKE_VS_MSBUILD_COMMAND&gt; and <b>CMAKE_VS_DEVENV_COMMAND</b> &lt;#variable:CMAKE_VS_DEVENV_COMMAND&gt;. <p>These generators prefer to lookup the build tool at build time rather than to store <b>CMAKE_MAKE_PROGRAM</b> in the CMake cache ahead of time. This is because the tools are version-specific and can be located using the Visual Studio Installer. It is also necessary because the proper build tool may depend on the project content (e.g. the Intel Fortran plugin to Visual Studio requires <b>devenv.com</b> to build its <b>.vfproj</b> project files even though <b>MSBuild.exe</b> is normally preferred to support the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt;).</p> <p>For compatibility with versions of CMake prior to 3.0, if a user or project explicitly adds <b>CMAKE_MAKE_PROGRAM</b> to the CMake cache then CMake will use the specified value if possible.</p> </li> <li>The <b>Green Hills MULTI</b> &lt;#generator:Green Hills MULTI&gt; generator sets this to the full path to <b>gbuild.exe(Windows)</b> or <b>gbuild(Linux)</b> based upon the toolset being used. <p>Once the generator has initialized a particular value for this variable, changing the value has undefined behavior.</p> </li>
</ul><p>The <b>CMAKE_MAKE_PROGRAM</b> variable is set for use by project code. The value is also used by the <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt; and <b>ctest --build-and-test</b> &lt;#cmdoption-ctest-build-and-test&gt; tools to launch the native build process.</p> <h3>CMAKE_MATCH_COUNT</h3>
<p>Added in version 3.2.</p>

<p>The number of matches with the last regular expression.</p>
<p>When a regular expression match is used, CMake fills in <b>CMAKE_MATCH_&lt;n&gt;</b> &lt;#variable:CMAKE_MATCH_&lt;n&gt;&gt; variables with the match contents. The <b>CMAKE_MATCH_COUNT</b> variable holds the number of match expressions when these are filled.</p> <h3>CMAKE_MATCH_&lt;n&gt;</h3>
<p>Capture group <b>&lt;n&gt;</b> matched by the last regular expression, for groups 0 through 9. Group 0 is the entire match. Groups 1 through 9 are the subexpressions captured by <b>()</b> syntax.</p>
<p>When a regular expression match is used, CMake fills in <b>CMAKE_MATCH_&lt;n&gt;</b> variables with the match contents. The <b>CMAKE_MATCH_COUNT</b> &lt;#variable:CMAKE_MATCH_COUNT&gt; variable holds the number of match expressions when these are filled.</p> <h3>CMAKE_MINIMUM_REQUIRED_VERSION</h3>
<p>The <b>&lt;min&gt;</b> version of CMake given to the most recent call to the <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; command in the current variable scope or any parent variable scope.</p> <h3>CMAKE_MINOR_VERSION</h3>
<p>Second version number component of the <b>CMAKE_VERSION</b> &lt;#variable:CMAKE_VERSION&gt; variable.</p> <h3>CMAKE_NETRC</h3>
<p>Added in version 3.11.</p>

<p>This variable is used to initialize the <b>NETRC</b> option for the <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>file(UPLOAD)</b> &lt;#upload&gt; commands. See those commands for additional information.</p>
<p>This variable is also used by the <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and <b>FetchContent</b> &lt;#module:FetchContent&gt; modules for internal calls to <b>file(DOWNLOAD)</b> &lt;#download&gt;.</p>
<p>The local option takes precedence over this variable.</p> <h3>CMAKE_NETRC_FILE</h3>
<p>Added in version 3.11.</p>

<p>This variable is used to initialize the <b>NETRC_FILE</b> option for the <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>file(UPLOAD)</b> &lt;#upload&gt; commands. See those commands for additional information.</p>
<p>This variable is also used by the <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and <b>FetchContent</b> &lt;#module:FetchContent&gt; modules for internal calls to <b>file(DOWNLOAD)</b> &lt;#download&gt;.</p>
<p>The local option takes precedence over this variable.</p> <h3>CMAKE_OBJDUMP</h3>
<p>Path to the <b>objdump</b> executable on the host system. This tool, typically part of the Binutils collection on Unix-like systems, provides information about compiled object files.</p>
<p>This cache variable may be populated by CMake when project languages are enabled using the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; commands.</p> <h3>See Also</h3> <ul> <li>The <b>file(GET_RUNTIME_DEPENDENCIES)</b> &lt;#get-runtime-dependencies&gt; command provides a more general way to get information from runtime binaries.</li> <li>The <b>CPACK_OBJDUMP_EXECUTABLE</b> &lt;#variable:CPACK_OBJDUMP_EXECUTABLE&gt; variable.</li>
</ul><h3>CMAKE_PARENT_LIST_FILE</h3>
<p>Full path to the CMake file that included the current one.</p>
<p>While processing a CMake file loaded by <b>include()</b> &lt;#command:include&gt; or <b>find_package()</b> &lt;#command:find_package&gt; this variable contains the full path to the file including it.</p>
<p>While processing a <b>CMakeLists.txt</b> file, even in subdirectories, this variable is not defined. See policy <b>CMP0198</b> &lt;#policy:CMP0198&gt;.</p>
<p>While processing a <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script, this variable is not defined in the outermost script.</p>
<p>See also <b>CMAKE_CURRENT_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_LIST_FILE&gt;.</p> <h3>CMAKE_PATCH_VERSION</h3>
<p>Third version number component of the <b>CMAKE_VERSION</b> &lt;#variable:CMAKE_VERSION&gt; variable.</p> <h3>CMAKE_PROJECT_COMPAT_VERSION</h3>
<p>Added in version 4.3.</p>

<p>The compatibility version of the top level project.</p>
<p>This variable holds the compatibility version of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. In the event that the top level CMakeLists.txt contains multiple <b>project()</b> &lt;#command:project&gt; calls, the most recently called one from that top level CMakeLists.txt will determine the value that <b>CMAKE_PROJECT_COMPAT_VERSION</b> contains. For example, consider the following top level CMakeLists.txt:</p> 
<pre>cmake_minimum_required(VERSION 4.3)
project(First VERSION 9.0 COMPAT_VERSION 1.2.3)
project(Second VERSION 9.0 COMPAT_VERSION 3.4.5)
add_subdirectory(sub)
project(Third VERSION 9.0 COMPAT_VERSION 6.7.8)
</pre>
<p>And <b>sub/CMakeLists.txt</b> with the following contents:</p> 
<pre>project(SubProj VERSION 2.0 COMPAT_VERSION 1.0)
message(&quot;CMAKE_PROJECT_COMPAT_VERSION = ${CMAKE_PROJECT_COMPAT_VERSION}&quot;)
</pre>
<p>The most recently seen <b>project()</b> &lt;#command:project&gt; command from the top level CMakeLists.txt would be <b>project(Second ...)</b>, so this will print:</p> 
<pre>CMAKE_PROJECT_COMPAT_VERSION = 3.4.5
</pre>
<p>To obtain the version from the most recent call to <b>project()</b> &lt;#command:project&gt; in the current directory scope or above, see the <b>PROJECT_COMPAT_VERSION</b> &lt;#variable:PROJECT_COMPAT_VERSION&gt; variable.</p> <h3>CMAKE_PROJECT_DESCRIPTION</h3>
<p>Added in version 3.9.</p>

<p>The description of the top level project.</p>
<p>This variable holds the description of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. In the event that the top level CMakeLists.txt contains multiple <b>project()</b> &lt;#command:project&gt; calls, the most recently called one from that top level CMakeLists.txt will determine the value that <b>CMAKE_PROJECT_DESCRIPTION</b> contains. For example, consider the following top level CMakeLists.txt:</p> 
<pre>cmake_minimum_required(VERSION 3.0)
project(First DESCRIPTION &quot;I am First&quot;)
project(Second DESCRIPTION &quot;I am Second&quot;)
add_subdirectory(sub)
project(Third DESCRIPTION &quot;I am Third&quot;)
</pre>
<p>And <b>sub/CMakeLists.txt</b> with the following contents:</p> 
<pre>project(SubProj DESCRIPTION &quot;I am SubProj&quot;)
message(&quot;CMAKE_PROJECT_DESCRIPTION = ${CMAKE_PROJECT_DESCRIPTION}&quot;)
</pre>
<p>The most recently seen <b>project()</b> &lt;#command:project&gt; command from the top level CMakeLists.txt would be <b>project(Second ...)</b>, so this will print:</p> 
<pre>CMAKE_PROJECT_DESCRIPTION = I am Second
</pre>
<p>To obtain the description from the most recent call to <b>project()</b> &lt;#command:project&gt; in the current directory scope or above, see the <b>PROJECT_DESCRIPTION</b> &lt;#variable:PROJECT_DESCRIPTION&gt; variable.</p> <h3>CMAKE_PROJECT_HOMEPAGE_URL</h3>
<p>Added in version 3.12.</p>

<p>The homepage URL of the top level project.</p>
<p>This variable holds the homepage URL of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. In the event that the top level CMakeLists.txt contains multiple <b>project()</b> &lt;#command:project&gt; calls, the most recently called one from that top level CMakeLists.txt will determine the value that <b>CMAKE_PROJECT_HOMEPAGE_URL</b> contains. For example, consider the following top level CMakeLists.txt:</p> 
<pre>cmake_minimum_required(VERSION 3.0)
project(First HOMEPAGE_URL &quot;https://first.example.com&quot;)
project(Second HOMEPAGE_URL &quot;https://second.example.com&quot;)
add_subdirectory(sub)
project(Third HOMEPAGE_URL &quot;https://third.example.com&quot;)
</pre>
<p>And <b>sub/CMakeLists.txt</b> with the following contents:</p> 
<pre>project(SubProj HOMEPAGE_URL &quot;https://subproj.example.com&quot;)
message(&quot;CMAKE_PROJECT_HOMEPAGE_URL = ${CMAKE_PROJECT_HOMEPAGE_URL}&quot;)
</pre>
<p>The most recently seen <b>project()</b> &lt;#command:project&gt; command from the top level CMakeLists.txt would be <b>project(Second ...)</b>, so this will print:</p> 
<pre>CMAKE_PROJECT_HOMEPAGE_URL = https://second.example.com
</pre>
<p>To obtain the homepage URL from the most recent call to <b>project()</b> &lt;#command:project&gt; in the current directory scope or above, see the <b>PROJECT_HOMEPAGE_URL</b> &lt;#variable:PROJECT_HOMEPAGE_URL&gt; variable.</p> <h3>CMAKE_PROJECT_NAME</h3>
<p>The name of the top level project.</p>
<p>This variable holds the name of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. In the event that the top level CMakeLists.txt contains multiple <b>project()</b> &lt;#command:project&gt; calls, the most recently called one from that top level CMakeLists.txt will determine the name that <b>CMAKE_PROJECT_NAME</b> contains. For example, consider the following top level CMakeLists.txt:</p> 
<pre>cmake_minimum_required(VERSION 3.0)
project(First)
project(Second)
add_subdirectory(sub)
project(Third)
</pre>
<p>And <b>sub/CMakeLists.txt</b> with the following contents:</p> 
<pre>project(SubProj)
message(&quot;CMAKE_PROJECT_NAME = ${CMAKE_PROJECT_NAME}&quot;)
</pre>
<p>The most recently seen <b>project()</b> &lt;#command:project&gt; command from the top level CMakeLists.txt would be <b>project(Second)</b>, so this will print:</p> 
<pre>CMAKE_PROJECT_NAME = Second
</pre>
<p>To obtain the name from the most recent call to <b>project()</b> &lt;#command:project&gt; in the current directory scope or above, see the <b>PROJECT_NAME</b> &lt;#variable:PROJECT_NAME&gt; variable.</p> <h3>CMAKE_PROJECT_SPDX_LICENSE</h3>
<p>Added in version 4.3.</p>

<p>The license(s) of the top level project.</p>
<p>This variable holds the license expression of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. In the event that the top level CMakeLists.txt contains multiple <b>project()</b> &lt;#command:project&gt; calls, the most recently called one from that top level CMakeLists.txt will determine the value that <b>CMAKE_PROJECT_SPDX_LICENSE</b> contains. For example, consider the following top level CMakeLists.txt:</p> 
<pre>cmake_minimum_required(VERSION 4.3)
project(First SPDX_LICENSE &quot;BSD-3-Clause&quot;)
project(Second SPDX_LICENSE &quot;BSD-3-Clause AND CC-BY-SA-4.0&quot;)
add_subdirectory(sub)
project(Third SPDX_LICENSE &quot;BSD-3-Clause AND CC0-1.0&quot;)
</pre>
<p>And <b>sub/CMakeLists.txt</b> with the following contents:</p> 
<pre>project(SubProj SPDX_LICENSE Apache-2.0)
message(&quot;CMAKE_PROJECT_SPDX_LICENSE = ${CMAKE_PROJECT_SPDX_LICENSE}&quot;)
</pre>
<p>The most recently seen <b>project()</b> &lt;#command:project&gt; command from the top level CMakeLists.txt would be <b>project(Second ...)</b>, so this will print:</p> 
<pre>CMAKE_PROJECT_SPDX_LICENSE = BSD-3-Clause AND CC-BY-SA-4.0
</pre>
<p>To obtain the version from the most recent call to <b>project()</b> &lt;#command:project&gt; in the current directory scope or above, see the <b>PROJECT_SPDX_LICENSE</b> &lt;#variable:PROJECT_SPDX_LICENSE&gt; variable.</p> <h3>CMAKE_PROJECT_VERSION</h3>
<p>Added in version 3.12.</p>

<p>The version of the top level project.</p>
<p>This variable holds the version of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. In the event that the top level CMakeLists.txt contains multiple <b>project()</b> &lt;#command:project&gt; calls, the most recently called one from that top level CMakeLists.txt will determine the value that <b>CMAKE_PROJECT_VERSION</b> contains. For example, consider the following top level CMakeLists.txt:</p> 
<pre>cmake_minimum_required(VERSION 3.0)
project(First VERSION 1.2.3)
project(Second VERSION 3.4.5)
add_subdirectory(sub)
project(Third VERSION 6.7.8)
</pre>
<p>And <b>sub/CMakeLists.txt</b> with the following contents:</p> 
<pre>project(SubProj VERSION 1)
message(&quot;CMAKE_PROJECT_VERSION = ${CMAKE_PROJECT_VERSION}&quot;)
</pre>
<p>The most recently seen <b>project()</b> &lt;#command:project&gt; command from the top level CMakeLists.txt would be <b>project(Second ...)</b>, so this will print:</p> 
<pre>CMAKE_PROJECT_VERSION = 3.4.5
</pre>
<p>To obtain the version from the most recent call to <b>project()</b> &lt;#command:project&gt; in the current directory scope or above, see the <b>PROJECT_VERSION</b> &lt;#variable:PROJECT_VERSION&gt; variable.</p> <h3>CMAKE_PROJECT_VERSION_MAJOR</h3>
<p>Added in version 3.12.</p>

<p>The major version of the top level project.</p>
<p>This variable holds the major version of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. Please see <b>CMAKE_PROJECT_VERSION</b> &lt;#variable:CMAKE_PROJECT_VERSION&gt; documentation for the behavior when multiple <b>project()</b> &lt;#command:project&gt; commands are used in the sources.</p> <h3>CMAKE_PROJECT_VERSION_MINOR</h3>
<p>Added in version 3.12.</p>

<p>The minor version of the top level project.</p>
<p>This variable holds the minor version of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. Please see <b>CMAKE_PROJECT_VERSION</b> &lt;#variable:CMAKE_PROJECT_VERSION&gt; documentation for the behavior when multiple <b>project()</b> &lt;#command:project&gt; commands are used in the sources.</p> <h3>CMAKE_PROJECT_VERSION_PATCH</h3>
<p>Added in version 3.12.</p>

<p>The patch version of the top level project.</p>
<p>This variable holds the patch version of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. Please see <b>CMAKE_PROJECT_VERSION</b> &lt;#variable:CMAKE_PROJECT_VERSION&gt; documentation for the behavior when multiple <b>project()</b> &lt;#command:project&gt; commands are used in the sources.</p> <h3>CMAKE_PROJECT_VERSION_TWEAK</h3>
<p>Added in version 3.12.</p>

<p>The tweak version of the top level project.</p>
<p>This variable holds the tweak version of the project as specified in the top level CMakeLists.txt file by a <b>project()</b> &lt;#command:project&gt; command. Please see <b>CMAKE_PROJECT_VERSION</b> &lt;#variable:CMAKE_PROJECT_VERSION&gt; documentation for the behavior when multiple <b>project()</b> &lt;#command:project&gt; commands are used in the sources.</p> <h3>CMAKE_RANLIB</h3>
<p>Name of randomizing tool for static libraries.</p>
<p>This specifies name of the program that randomizes libraries on UNIX, not used on Windows, but may be present.</p> <h3>CMAKE_ROOT</h3>
<p>Install directory for running cmake.</p>
<p>This is the install root for the running CMake and the <b>Modules</b> directory can be found here. This is commonly used in this format: <b>${CMAKE_ROOT}/Modules</b></p> <h3>CMAKE_RULE_MESSAGES</h3>
<p>Added in version 3.13.</p>

<p>Specify whether to report a message for each make rule.</p>
<p>If set in the cache it is used to initialize the value of the <b>RULE_MESSAGES</b> &lt;#prop_gbl:RULE_MESSAGES&gt; property. Users may disable the option in their local build tree to disable granular messages and report only as each target completes in Makefile builds.</p> <h3>CMAKE_SCRIPT_MODE_FILE</h3>
<p>Full path to the <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script file currently being processed.</p>
<p>When run in <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script mode, CMake sets this variable to the full path of the script file. When run to configure a <b>CMakeLists.txt</b> file, this variable is not set.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CMAKE_ROLE</b> &lt;#prop_gbl:CMAKE_ROLE&gt; global property provides the current running mode.</dd>
</dl><h3>CMAKE_SHARED_LIBRARY_ARCHIVE_SUFFIX</h3>
<p>Added in version 3.31.</p>

<p>The suffix for archived shared libraries that you link to.</p>
<p>The suffix to use for the end of a archive containing a shared library, <b>.a</b> on AIX.</p> <h3>CMAKE_SHARED_LIBRARY_PREFIX</h3>
<p>The prefix for shared libraries that you link to.</p>
<p>The prefix to use for the name of a shared library, <b>lib</b> on UNIX.</p>
<p><b>CMAKE_SHARED_LIBRARY_PREFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_SHARED_LIBRARY_SUFFIX</h3>
<p>The suffix for shared libraries that you link to.</p>
<p>The suffix to use for the end of a shared library filename, <b>.dll</b> on Windows.</p>
<p><b>CMAKE_SHARED_LIBRARY_SUFFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_SHARED_MODULE_PREFIX</h3>
<p>The prefix for loadable modules that you link to.</p>
<p>The prefix to use for the name of a loadable module on this platform.</p>
<p><b>CMAKE_SHARED_MODULE_PREFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_SHARED_MODULE_SUFFIX</h3>
<p>The suffix for shared libraries that you link to.</p>
<p>The suffix to use for the end of a loadable module filename on this platform</p>
<p><b>CMAKE_SHARED_MODULE_SUFFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_SIZEOF_VOID_P</h3>
<p>Size of a <b>void</b> pointer.</p>
<p>This is set to the size of a pointer on the target machine, and is determined when a compiled language is enabled. If a 64-bit size is found, then the library search path is modified to look for 64-bit libraries first.</p> <h3>CMAKE_SKIP_INSTALL_RULES</h3>
<p>Whether to disable generation of installation rules.</p>
<p>If <b>TRUE</b>, CMake will neither generate installation rules nor will it generate <b>cmake_install.cmake</b> files. This variable is <b>FALSE</b> by default.</p> <h3>CMAKE_SKIP_RPATH</h3>
<p>If true, do not add run time path information.</p>
<p>If this is set to <b>TRUE</b>, then the rpath information is not added to compiled executables. The default is to add rpath information if the platform supports it. This allows for easy running from the build tree. To omit RPATH in the install step, but not the build step, use <b>CMAKE_SKIP_INSTALL_RPATH</b> &lt;#variable:CMAKE_SKIP_INSTALL_RPATH&gt; instead. To omit RPATH in the build step, use <b>CMAKE_SKIP_BUILD_RPATH</b> &lt;#variable:CMAKE_SKIP_BUILD_RPATH&gt;.</p>
<p>For more information on RPATH handling see the <b>INSTALL_RPATH</b> &lt;#prop_tgt:INSTALL_RPATH&gt; and <b>BUILD_RPATH</b> &lt;#prop_tgt:BUILD_RPATH&gt; target properties.</p> <h3>CMAKE_SOURCE_DIR</h3>
<p>The path to the top level of the source tree.</p>
<p>This is the full path to the top level of the current CMake source tree. For an in-source build, this would be the same as <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;.</p>
<p>When run in <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script mode, CMake sets the variables <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;, <b>CMAKE_SOURCE_DIR</b>, <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt; and <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt; to the current working directory.</p>
<p>Modifying <b>CMAKE_SOURCE_DIR</b> has undefined behavior.</p> <h3>CMAKE_STATIC_LIBRARY_PREFIX</h3>
<p>The prefix for static libraries that you link to.</p>
<p>The prefix to use for the name of a static library, <b>lib</b> on UNIX.</p>
<p><b>CMAKE_STATIC_LIBRARY_PREFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_STATIC_LIBRARY_SUFFIX</h3>
<p>The suffix for static libraries that you link to.</p>
<p>The suffix to use for the end of a static library filename, <b>.lib</b> on Windows.</p>
<p><b>CMAKE_STATIC_LIBRARY_SUFFIX_&lt;LANG&gt;</b> overrides this for language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_Swift_COMPILATION_MODE</h3>
<p>Added in version 3.29.</p>

<p>Specify how Swift compiles a target. This variable is used to initialize the <b>Swift_COMPILATION_MODE</b> &lt;#prop_tgt:Swift_COMPILATION_MODE&gt; property on targets as they are created.</p>
<p>The allowed values are:</p> <dl> 
<dt><b><b>incremental</b></b></dt> 
<dd>Compiles each Swift source in the module separately, resulting in better parallelism in the build. The compiler emits additional information into the build directory improving rebuild performance when small changes are made to the source between rebuilds. This is the best option to use while iterating on changes in a project.</dd> 
<dt><b><b>wholemodule</b></b></dt> 
<dd>Whole-module optimizations are slowest to compile, but results in the most optimized library. The entire context is loaded into once instance of the compiler, so there is no parallelism across source files in the module.</dd> 
<dt><b><b>singlefile</b></b></dt> 
<dd>Compiles each source in a Swift modules separately, resulting in better parallelism. Unlike the <b>incremental</b> build mode, no additional information is emitted by the compiler during the build, so rebuilding after making small changes to the source file will not run faster. This option should be used sparingly, preferring <b>incremental</b> builds, unless working around a compiler bug.</dd>
</dl><p>Use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; to support per-configuration specification. For example, the code:</p> 
<pre>set(CMAKE_Swift_COMPILATION_MODE
  &quot;$&lt;IF:$&lt;CONFIG:Release&gt;,wholemodule,incremental&gt;&quot;)
</pre>
<p>sets the default Swift compilation mode to wholemodule mode when building a release configuration and to incremental mode in other configurations.</p>
<p>If this variable is not set then the <b>Swift_COMPILATION_MODE</b> &lt;#prop_tgt:Swift_COMPILATION_MODE&gt; target property will not be set automatically. If that property is unset then CMake uses the default value <b>incremental</b> to build the Swift source files.</p>
<p><b>Note:</b></p> <p>This property only has effect when policy <b>CMP0157</b> &lt;#policy:CMP0157&gt; is set to <b>NEW</b> prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command that enables the Swift language.</p><h3>CMAKE_Swift_MODULE_DIRECTORY</h3>
<p>Added in version 3.15.</p>

<p>Swift module output directory.</p>
<p>This variable is used to initialize the <b>Swift_MODULE_DIRECTORY</b> &lt;#prop_tgt:Swift_MODULE_DIRECTORY&gt; property on all the targets. See the target property for additional information.</p> <h3>CMAKE_Swift_NUM_THREADS</h3>
<p>Added in version 3.15.1.</p>

<p>Number of threads for parallel compilation for Swift targets.</p>
<p>This variable controls the number of parallel jobs that the swift driver creates for building targets. If not specified, it will default to the number of logical CPUs on the host.</p> <h3>CMAKE_TEST_LAUNCHER</h3>
<p>Added in version 3.29.</p>

<p>This variable is used to initialize the <b>TEST_LAUNCHER</b> &lt;#prop_tgt:TEST_LAUNCHER&gt; target property of executable targets as they are created. It is used to specify a launcher for running tests, added by the <b>add_test()</b> &lt;#command:add_test&gt; command, that run an executable target.</p>
<p>If this variable contains a semicolon-separated list &lt;#cmake-language-lists&gt;, then the first value is the command and remaining values are its arguments.</p>
<p>This variable can be initialized via an <b>CMAKE_TEST_LAUNCHER</b> &lt;#envvar:CMAKE_TEST_LAUNCHER&gt; environment variable.</p> <h3>CMAKE_TOOLCHAIN_FILE</h3>
<p>Path to toolchain file supplied to <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt;.</p>
<p>This variable is specified on the command line when cross-compiling with CMake. It is the path to a file which is read early in the CMake run and which specifies locations for compilers and toolchain utilities, and other target platform and compiler related information.</p>
<p>Relative paths are allowed and are interpreted first as relative to the build directory, and if not found, relative to the source directory.</p>
<p>This is initialized by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#envvar:CMAKE_TOOLCHAIN_FILE&gt; environment variable if it is set when a new build tree is first created.</p>
<p>See the <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; variable for setting other things not directly related to the toolchain.</p> <h3>CMAKE_TWEAK_VERSION</h3>
<p>Defined to <b>0</b> for compatibility with code written for older CMake versions that may have defined higher values.</p>
<p><b>Note:</b></p> <p>In CMake versions 2.8.2 through 2.8.12, this variable holds the fourth version number component of the <b>CMAKE_VERSION</b> &lt;#variable:CMAKE_VERSION&gt; variable.</p><h3>CMAKE_VERBOSE_MAKEFILE</h3>
<p>Enable verbose output from Makefile builds.</p>
<p>This variable is a cache entry initialized (to <b>FALSE</b>) by the <b>project()</b> &lt;#command:project&gt; command. Users may enable the option in their local build tree to get more verbose output from Makefile builds and show each command line as it is launched.</p> <h3>CMAKE_VERSION</h3>
<p>The CMake version string as three non-negative integer components separated by <b>.</b> and possibly followed by <b>-</b> and other information. The first two components represent the feature level and the third component represents either a bug-fix level or development date.</p>
<p>Release versions and release candidate versions of CMake use the format:</p> 
<pre>&lt;major&gt;.&lt;minor&gt;.&lt;patch&gt;[-rc&lt;n&gt;]
</pre>
<p>where the <b>&lt;patch&gt;</b> component is less than <b>20000000</b>. Development versions of CMake use the format:</p> 
<pre>&lt;major&gt;.&lt;minor&gt;.&lt;date&gt;[-&lt;id&gt;]
</pre>
<p>where the <b>&lt;date&gt;</b> component is of format <b>CCYYMMDD</b> and <b>&lt;id&gt;</b> may contain arbitrary text. This represents development as of a particular date following the <b>&lt;major&gt;.&lt;minor&gt;</b> feature release.</p>
<p>Individual component values are also available in variables:</p> <ul> <li><b>CMAKE_MAJOR_VERSION</b> &lt;#variable:CMAKE_MAJOR_VERSION&gt;</li> <li><b>CMAKE_MINOR_VERSION</b> &lt;#variable:CMAKE_MINOR_VERSION&gt;</li> <li><b>CMAKE_PATCH_VERSION</b> &lt;#variable:CMAKE_PATCH_VERSION&gt;</li> <li><b>CMAKE_TWEAK_VERSION</b> &lt;#variable:CMAKE_TWEAK_VERSION&gt;</li>
</ul><p>Use the <b>if()</b> &lt;#command:if&gt; command <b>VERSION_LESS</b>, <b>VERSION_GREATER</b>, <b>VERSION_EQUAL</b>, <b>VERSION_LESS_EQUAL</b>, or <b>VERSION_GREATER_EQUAL</b> operators to compare version string values against <b>CMAKE_VERSION</b> using a component-wise test. Version component values may be 10 or larger so do not attempt to compare version strings as floating-point numbers.</p>
<p><b>Note:</b></p> <p>CMake versions 2.8.2 through 2.8.12 used three components for the feature level. Release versions represented the bug-fix level in a fourth component, i.e. <b>&lt;major&gt;.&lt;minor&gt;.&lt;patch&gt;[.&lt;tweak&gt;][-rc&lt;n&gt;]</b>. Development versions represented the development date in the fourth component, i.e. <b>&lt;major&gt;.&lt;minor&gt;.&lt;patch&gt;.&lt;date&gt;[-&lt;id&gt;]</b>.</p><p>CMake versions prior to 2.8.2 used three components for the feature level and had no bug-fix component. Release versions used an even-valued second component, i.e. <b>&lt;major&gt;.&lt;even-minor&gt;.&lt;patch&gt;[-rc&lt;n&gt;]</b>. Development versions used an odd-valued second component with the development date as the third component, i.e. <b>&lt;major&gt;.&lt;odd-minor&gt;.&lt;date&gt;</b>.</p>
<p>The <b>CMAKE_VERSION</b> variable is defined by CMake 2.6.3 and higher. Earlier versions defined only the individual component variables.</p>
<h3>CMAKE_VS_DEVENV_COMMAND</h3>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; set this variable to the <b>devenv.com</b> command installed with the corresponding Visual Studio version.</p>
<p>This variable is not defined by other generators even if <b>devenv.com</b> is installed on the computer.</p>
<p>See also the <b>CMAKE_VS_MSBUILD_COMMAND</b> &lt;#variable:CMAKE_VS_MSBUILD_COMMAND&gt; and <b>CMAKE_MAKE_PROGRAM</b> &lt;#variable:CMAKE_MAKE_PROGRAM&gt; variables.</p> <h3>CMAKE_VS_MSBUILD_COMMAND</h3>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; set this variable to the <b>MSBuild.exe</b> command installed with the corresponding Visual Studio version.</p>
<p>This variable is not defined by other generators even if <b>MSBuild.exe</b> is installed on the computer.</p>
<p>See also the <b>CMAKE_VS_DEVENV_COMMAND</b> &lt;#variable:CMAKE_VS_DEVENV_COMMAND&gt; and <b>CMAKE_MAKE_PROGRAM</b> &lt;#variable:CMAKE_MAKE_PROGRAM&gt; variables.</p> <h3>CMAKE_VS_NsightTegra_VERSION</h3>
<p>Added in version 3.1.</p>

<p>When using Visual Studio Generators &lt;#visual-studio-generators&gt; with the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable set to <b>Android</b>, this variable contains the version number of the installed NVIDIA Nsight Tegra Visual Studio Edition.</p> <h3>CMAKE_VS_NUGET_PACKAGE_RESTORE</h3>
<p>Added in version 3.23.</p>

<p>When using Visual Studio Generators &lt;#visual-studio-generators&gt;, this cache variable controls if msbuild should automatically attempt to restore NuGet packages prior to a build. NuGet packages can be defined using the <b>VS_PACKAGE_REFERENCES</b> &lt;#prop_tgt:VS_PACKAGE_REFERENCES&gt; property on a target. If no package references are defined, this setting will do nothing.</p>
<p>The command line option <b>--resolve-package-references</b> &lt;#cmdoption-cmake-build-resolve-package-references&gt; can be used alternatively to control the resolve behavior globally. This option will take precedence over the cache variable.</p>
<p>Targets that use the <b>DOTNET_SDK</b> &lt;#prop_tgt:DOTNET_SDK&gt; are required to run a restore before building. Disabling this option may cause the build to fail in such projects.</p>
<p>This setting is stored as a cache entry. Default value is <b>ON</b>.</p>
<p>See also the <b>VS_PACKAGE_REFERENCES</b> &lt;#prop_tgt:VS_PACKAGE_REFERENCES&gt; property.</p> <h3>CMAKE_VS_PLATFORM_NAME</h3>
<p>Added in version 3.1.</p>

<p>Visual Studio target platform name used by the current generator.</p>
<p>VS 8 and above allow project files to specify a target platform. CMake provides the name of the chosen platform in this variable. See the <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable for details.</p>
<p>See also the <b>CMAKE_VS_PLATFORM_NAME_DEFAULT</b> &lt;#variable:CMAKE_VS_PLATFORM_NAME_DEFAULT&gt; variable.</p> <h3>CMAKE_VS_PLATFORM_NAME_DEFAULT</h3>
<p>Added in version 3.14.3.</p>

<p>Default for the Visual Studio target platform name for the current generator without considering the value of the <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable. For Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2017 and below this is always <b>Win32</b>. For VS 2019 and above this is based on the host platform.</p>
<p>See also the <b>CMAKE_VS_PLATFORM_NAME</b> &lt;#variable:CMAKE_VS_PLATFORM_NAME&gt; variable.</p> <h3>CMAKE_VS_PLATFORM_TOOLSET</h3>
<p>Visual Studio Platform Toolset name.</p>
<p>VS 10 and above use MSBuild under the hood and support multiple compiler toolchains. CMake may specify a toolset explicitly, such as <b>v110</b> for VS 11 or <b>Windows7.1SDK</b> for 64-bit support in VS 10 Express. CMake provides the name of the chosen toolset in this variable.</p>
<p>See the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; variable for details.</p> <h3>CMAKE_VS_PLATFORM_TOOLSET_CUDA</h3>
<p>Added in version 3.9.</p>

<p>NVIDIA CUDA Toolkit version whose Visual Studio toolset to use.</p>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2010 and above support using a CUDA toolset provided by a CUDA Toolkit. The toolset version number may be specified by a field in <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; of the form <b>cuda=8.0</b>. Or it is automatically detected if a path to a standalone CUDA directory is specified in the form <b>cuda=C:\path\to\cuda</b>. If none is specified CMake will choose a default version. CMake provides the selected CUDA toolset version in this variable. The value may be empty if no CUDA Toolkit with Visual Studio integration is installed.</p> <h3>CMAKE_VS_PLATFORM_TOOLSET_CUDA_CUSTOM_DIR</h3>
<p>Added in version 3.16.</p>

<p>Path to standalone NVIDIA CUDA Toolkit (eg. extracted from installer).</p>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2010 and above support using a standalone (non-installed) NVIDIA CUDA toolkit. The path may be specified by a field in <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; of the form <b>cuda=C:\path\to\cuda</b>. The given directory must at least contain the nvcc compiler in path <b>.\bin</b> and must provide Visual Studio integration files in path <b>.\extras\visual_studio_integration\</b> <b>MSBuildExtensions\</b>. One can create a standalone CUDA toolkit directory by either opening a installer with 7zip or copying the files that are extracted by the running installer. The value may be empty if no path to a standalone CUDA Toolkit was specified.</p> <h3>CMAKE_VS_PLATFORM_TOOLSET_FORTRAN</h3>
<p>Added in version 3.29.</p>

<p>Fortran compiler to be used by Visual Studio projects.</p>
<p>Visual Studio Generators &lt;#visual-studio-generators&gt; support selecting among Fortran compilers that have the required Visual Studio Integration feature installed. The compiler may be specified by a field in <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; of the form <b>fortran=...</b>. CMake provides the selected Fortran compiler in this variable.</p>
<p>If the field was not specified, the default depends on the generator:</p> <ul> <li>On <b>Visual Studio 18 2026</b> &lt;#generator:Visual Studio 18 2026&gt; and above, the default is <b>ifx</b>.</li> <li>On older Visual Studio Generators &lt;#visual-studio-generators&gt;, the default is empty, which the Intel Visual Studio Integration interprets as equivalent to <b>ifort</b>.</li>
</ul><h3>CMAKE_VS_PLATFORM_TOOLSET_HOST_ARCHITECTURE</h3>
<p>Added in version 3.8.</p>

<p>Visual Studio preferred tool architecture.</p>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2013 and above support using either the 32-bit or 64-bit host toolchains by specifying a <b>host=x86</b> or <b>host=x64</b> value in the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option. CMake provides the selected toolchain architecture preference in this variable (<b>x86</b>, <b>x64</b>, <b>ARM64</b> or empty).</p> <h3>CMAKE_VS_PLATFORM_TOOLSET_VERSION</h3>
<p>Added in version 3.12.</p>

<p>Visual Studio Platform Toolset version.</p>
<p>The Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2017 and above allow to select minor versions of the same toolset. The toolset version number may be specified by a field in <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; of the form <b>version=14.11</b>. If none is specified CMake will choose a default toolset. The value may be empty if no minor version was selected and the default is used.</p>
<p>If the value is not empty, it is the version number that MSBuild uses in its <b>Microsoft.VCToolsVersion.*.props</b> file names.</p>
<p>Added in version 3.19.7: VS 16.9's toolset may also be specified as <b>14.28.16.9</b> because VS 16.10 uses the file name <b>Microsoft.VCToolsVersion.14.28.16.9.props</b>.</p>
 <h3>Three-Component MSVC Toolset Versions</h3>
<p>Added in version 3.19.7.</p>

<p>The <b>version=</b> field may be given a three-component toolset version such as <b>14.28.29910</b>, and CMake will convert it to the name used by MSBuild <b>Microsoft.VCToolsVersion.*.props</b> files. This is useful to distinguish between VS 16.8's <b>14.28.29333</b> toolset and VS 16.9's <b>14.28.29910</b> toolset. It also matches <b>vcvarsall</b>'s <b>-vcvars_ver=</b> behavior.</p> <h3>CMAKE_VS_TARGET_FRAMEWORK_IDENTIFIER</h3>
<p>Added in version 3.22.</p>

<p>Visual Studio target framework identifier.</p>
<p>In some cases, the Visual Studio Generators &lt;#visual-studio-generators&gt; may use an explicit value for the MSBuild <b>TargetFrameworkIdentifier</b> setting in <b>.csproj</b> files. CMake provides the chosen value in this variable.</p>
<p>See also <b>CMAKE_VS_TARGET_FRAMEWORK_VERSION</b> &lt;#variable:CMAKE_VS_TARGET_FRAMEWORK_VERSION&gt; and <b>CMAKE_VS_TARGET_FRAMEWORK_TARGETS_VERSION</b> &lt;#variable:CMAKE_VS_TARGET_FRAMEWORK_TARGETS_VERSION&gt;.</p> <h3>CMAKE_VS_TARGET_FRAMEWORK_TARGETS_VERSION</h3>
<p>Added in version 3.22.</p>

<p>Visual Studio target framework targets version.</p>
<p>In some cases, the Visual Studio Generators &lt;#visual-studio-generators&gt; may use an explicit value for the MSBuild <b>TargetFrameworkTargetsVersion</b> setting in <b>.csproj</b> files. CMake provides the chosen value in this variable.</p>
<p>See also <b>CMAKE_VS_TARGET_FRAMEWORK_VERSION</b> &lt;#variable:CMAKE_VS_TARGET_FRAMEWORK_VERSION&gt; and <b>CMAKE_VS_TARGET_FRAMEWORK_IDENTIFIER</b> &lt;#variable:CMAKE_VS_TARGET_FRAMEWORK_IDENTIFIER&gt;.</p> <h3>CMAKE_VS_TARGET_FRAMEWORK_VERSION</h3>
<p>Added in version 3.22.</p>

<p>Visual Studio target framework version.</p>
<p>In some cases, the Visual Studio Generators &lt;#visual-studio-generators&gt; may use an explicit value for the MSBuild <b>TargetFrameworkVersion</b> setting in <b>.csproj</b> files. CMake provides the chosen value in this variable.</p>
<p>See the <b>CMAKE_DOTNET_TARGET_FRAMEWORK_VERSION</b> &lt;#variable:CMAKE_DOTNET_TARGET_FRAMEWORK_VERSION&gt; variable and <b>DOTNET_TARGET_FRAMEWORK_VERSION</b> &lt;#prop_tgt:DOTNET_TARGET_FRAMEWORK_VERSION&gt; target property to specify custom <b>TargetFrameworkVersion</b> values for project targets.</p>
<p>See also <b>CMAKE_VS_TARGET_FRAMEWORK_IDENTIFIER</b> &lt;#variable:CMAKE_VS_TARGET_FRAMEWORK_IDENTIFIER&gt; and <b>CMAKE_VS_TARGET_FRAMEWORK_TARGETS_VERSION</b> &lt;#variable:CMAKE_VS_TARGET_FRAMEWORK_TARGETS_VERSION&gt;.</p> <h3>CMAKE_VS_USE_DEBUG_LIBRARIES</h3>
<p>Added in version 3.30.</p>

<p>Indicate to Visual Studio Generators &lt;#visual-studio-generators&gt; what configurations are considered debug configurations. This controls the <b>UseDebugLibraries</b> setting in each configuration of a <b>.vcxproj</b> file.</p>
<p>The &quot;Use Debug Libraries&quot; setting in Visual Studio projects, despite its specific-sounding name, is a general-purpose indicator of what configurations are considered debug configurations. In standalone projects, this may affect MSBuild's default selection of MSVC runtime library, optimization flags, runtime checks, and similar settings. In CMake projects those settings are typically generated explicitly based on the project's specification, e.g., the MSVC runtime library is controlled by <b>CMAKE_MSVC_RUNTIME_LIBRARY</b> &lt;#variable:CMAKE_MSVC_RUNTIME_LIBRARY&gt;. However, the <b>UseDebugLibraries</b> indicator is useful for reference by both humans and tools, and may also affect the behavior of platform-specific SDKs.</p>
<p>Set <b>CMAKE_VS_USE_DEBUG_LIBRARIES</b> to a true or false value to indicate whether each configuration is considered a debug configuration. The value may also be the empty string (<b>&quot;&quot;</b>) in which case no <b>UseDebugLibraries</b> will be added explicitly by CMake, and MSBuild will use its default value, <b>false</b>.</p>
<p>Use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; for per-configuration specification. For example, the code:</p> 
<pre>set(CMAKE_VS_USE_DEBUG_LIBRARIES &quot;$&lt;CONFIG:Debug,Custom&gt;&quot;)
</pre>
<p>indicates that all following targets consider their &quot;Debug&quot; and &quot;Custom&quot; configurations to be debug configurations, and their other configurations to be non-debug configurations.</p>
<p>This variable is used to initialize the <b>VS_USE_DEBUG_LIBRARIES</b> &lt;#prop_tgt:VS_USE_DEBUG_LIBRARIES&gt; property on all targets as they are created. It is also propagated by calls to the <b>try_compile()</b> &lt;#command:try_compile&gt; command into its test project.</p>
<p>If this variable is not set then the <b>VS_USE_DEBUG_LIBRARIES</b> &lt;#prop_tgt:VS_USE_DEBUG_LIBRARIES&gt; property will not be set automatically. If that property is not set then CMake generates <b>UseDebugLibraries</b> using heuristics to determine which configurations are debug configurations. See policy <b>CMP0162</b> &lt;#policy:CMP0162&gt;.</p> <h3>CMAKE_VS_VERSION_BUILD_NUMBER</h3>
<p>Added in version 3.26.</p>

<p>Visual Studio version.</p>
<p>Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2017 and above set this variable to the Visual Studio version build number in the format <b>&lt;major&gt;.&lt;minor&gt;.&lt;date&gt;.&lt;build&gt;</b>.</p>
<p>The components are:</p>
<p><b>&lt;major&gt;.&lt;minor&gt;</b></p> <p>The VS major and minor version numbers. These are the same as the release version numbers.</p><p><b>&lt;date&gt;</b></p> <p>A build date in the format <b>MMMDD</b>, where <b>MMM</b> is a month index since an epoch used by Microsoft, and <b>DD</b> is a day in that month.</p><p><b>&lt;build&gt;</b></p> <p>A build index on the day represented by <b>&lt;date&gt;</b>.</p><p>The build number is reported by <b>vswhere</b> as <b>installationVersion</b>. For example, VS 16.11.10 has build number <b>16.11.32126.315</b>.</p>
<p>See also the <b>CMAKE_GENERATOR_INSTANCE</b> &lt;#variable:CMAKE_GENERATOR_INSTANCE&gt; variable.</p> <h3>CMAKE_VS_WINDOWS_TARGET_PLATFORM_MIN_VERSION</h3>
<p>Added in version 3.27.</p>

<p>Tell Visual Studio Generators &lt;#visual-studio-generators&gt; to use the given Windows Target Platform Minimum Version.</p>
<p>This variable is used to initialize the <b>VS_WINDOWS_TARGET_PLATFORM_MIN_VERSION</b> &lt;#prop_tgt:VS_WINDOWS_TARGET_PLATFORM_MIN_VERSION&gt; property on all targets when they are created. See that target property for additional information.</p> <h3>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION</h3>
<p>Added in version 3.4.</p>

<p>Visual Studio Windows Target Platform Version.</p>
<p>When targeting Windows 10 and above, Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2015 and above support specification of a Windows SDK version:</p> <ul> <li>If <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; specifies a <b>version=</b> field, as documented by Visual Studio Platform Selection &lt;#visual-studio-platform-selection&gt;, that SDK version is selected.</li> <li>Otherwise, if the <b>WindowsSDKVersion</b> environment variable is set to an available SDK version, that version is selected. This is intended for use in environments established by <b>vcvarsall.bat</b> or similar scripts. <p>Added in version 3.27: This is enabled by policy <b>CMP0149</b> &lt;#policy:CMP0149&gt;.</p>  </li> <li>Otherwise, if <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt; is set to an available SDK version, that version is selected. <p>Changed in version 3.27: This is disabled by policy <b>CMP0149</b> &lt;#policy:CMP0149&gt;.</p>  </li> <li>Otherwise, CMake uses the latest Windows SDK version available.</li>
</ul><p>The chosen Windows target version number is provided in <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION</b>. If no Windows 10 SDK is available this value will be empty.</p>
<p>One may set a <b>CMAKE_WINDOWS_KITS_10_DIR</b> <i>environment variable</i> to an absolute path to tell CMake to look for Windows 10 SDKs in a custom location. The specified directory is expected to contain <b>Include/10.0.*</b> directories.</p>
<p>See also <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM&gt;.</p> <h3>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM</h3>
<p>Added in version 3.19.</p>

<p>Override the Windows 10 SDK Maximum Version for VS 2015 &lt;#windows-10-sdk-maximum-version-for-vs-2015&gt; and beyond.</p>
<p>The <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM</b> variable may be set to a false value (e.g. <b>OFF</b>, <b>FALSE</b>, or <b>0</b>) or the SDK version to use as the maximum (e.g. <b>10.0.14393.0</b>). If unset, the default depends on which version of Visual Studio is targeted by the current generator.</p>
<p>This can be used to exclude Windows SDK versions from consideration for <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION&gt;.</p> <h3>CMAKE_WINDOWS_KMDF_VERSION</h3>
<p>Added in version 3.31.</p>

<p>Specify the Kernel-Mode Drive Framework &lt;https://learn.microsoft.com/en-us/windows-hardware/drivers/wdf/kmdf-version-history&gt; target version.</p>
<p>A <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; that sets <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; to <b>WindowsKernelModeDriver</b> must also set <b>CMAKE_WINDOWS_KMDF_VERSION</b> to specify the KMDF target version.</p> <h3>CMAKE_XCODE_BUILD_SYSTEM</h3>
<p>Added in version 3.19.</p>

<p>Xcode build system selection.</p>
<p>The <b>Xcode</b> &lt;#generator:Xcode&gt; generator defines this variable to indicate which variant of the Xcode build system will be used. The value is the version of Xcode in which the corresponding build system first became mature enough for use by CMake. The possible values are:</p> <dl> 
<dt><b><b>1</b></b></dt> 
<dd>The original Xcode build system. This is the default when using Xcode 11.x or below and supported up to Xcode 13.x.</dd> 
<dt><b><b>12</b></b></dt> 
<dd>The Xcode &quot;new build system&quot; introduced by Xcode 10. It became mature enough for use by CMake in Xcode 12. This is the default when using Xcode 12.x or above.</dd>
</dl><p>The <b>CMAKE_XCODE_BUILD_SYSTEM</b> variable is informational and should not be modified by project code. See the Toolset and Build System Selection &lt;#xcode-build-system-selection&gt; documentation section to select the Xcode build system.</p> <h3>CMAKE_XCODE_PLATFORM_TOOLSET</h3>
<p>Xcode compiler selection.</p>
<p><b>Xcode</b> &lt;#generator:Xcode&gt; supports selection of a compiler from one of the installed toolsets. CMake provides the name of the chosen toolset in this variable, if any is explicitly selected (e.g. via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option).</p> <h3>&lt;PROJECT-NAME&gt;_BINARY_DIR</h3>
<p>Top level binary directory for the named project.</p>
<p>A variable is created with the name used in the <b>project()</b> &lt;#command:project&gt; command, and is the binary directory for the project. This can be useful when <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; is used to connect several projects.</p> <h3>&lt;PROJECT-NAME&gt;_COMPAT_VERSION</h3>
<p>Added in version 4.3.</p>

<p>Value given to the <b>COMPAT_VERSION</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command with project name <b>&lt;PROJECT-NAME&gt;</b>, if any.</p> <h3>&lt;PROJECT-NAME&gt;_DESCRIPTION</h3>
<p>Added in version 3.12.</p>

<p>Value given to the <b>DESCRIPTION</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command with project name <b>&lt;PROJECT-NAME&gt;</b>, if any.</p> <h3>&lt;PROJECT-NAME&gt;_HOMEPAGE_URL</h3>
<p>Added in version 3.12.</p>

<p>Value given to the <b>HOMEPAGE_URL</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command with project name <b>&lt;PROJECT-NAME&gt;</b>, if any.</p> <h3>&lt;PROJECT-NAME&gt;_IS_TOP_LEVEL</h3>
<p>Added in version 3.21.</p>

<p>A boolean variable indicating whether the named project was called in a top level <b>CMakeLists.txt</b> file.</p>
<p>To obtain the value from the most recent call to <b>project()</b> &lt;#command:project&gt; in the current directory scope or above, see the <b>PROJECT_IS_TOP_LEVEL</b> &lt;#variable:PROJECT_IS_TOP_LEVEL&gt; variable.</p>
<p>The variable value will be true in:</p> <ul> <li>the top-level directory of the project</li> <li>the top-level directory of an external project added by <b>ExternalProject</b> &lt;#module:ExternalProject&gt;</li> <li>a directory added by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; that does not also contain a <b>project()</b> &lt;#command:project&gt; call</li> <li>a directory added by <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt;, if the fetched content does not contain a <b>project()</b> &lt;#command:project&gt; call</li>
</ul><p>The variable value will be false in:</p> <ul> <li>a directory added by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; that also contains a <b>project()</b> &lt;#command:project&gt; call</li> <li>a directory added by <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt;, if the fetched content contains a <b>project()</b> &lt;#command:project&gt; call</li>
</ul><h3>&lt;PROJECT-NAME&gt;_SOURCE_DIR</h3>
<p>Top level source directory for the named project.</p>
<p>A variable is created with the name used in the <b>project()</b> &lt;#command:project&gt; command, and is the source directory for the project. This can be useful when <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; is used to connect several projects.</p> <h3>&lt;PROJECT-NAME&gt;_SPDX_LICENSE</h3>
<p>Added in version 4.3.</p>

<p>Value given to the <b>SPDX_LICENSE</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command with project name <b>&lt;PROJECT-NAME&gt;</b>, if any.</p> <h3>&lt;PROJECT-NAME&gt;_VERSION</h3>
<p>Value given to the <b>VERSION</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command with project name <b>&lt;PROJECT-NAME&gt;</b>, if any.</p>
<p>See also the component-wise version variables <b>&lt;PROJECT-NAME&gt;_VERSION_MAJOR</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_MAJOR&gt;, <b>&lt;PROJECT-NAME&gt;_VERSION_MINOR</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_MINOR&gt;, <b>&lt;PROJECT-NAME&gt;_VERSION_PATCH</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_PATCH&gt;, and <b>&lt;PROJECT-NAME&gt;_VERSION_TWEAK</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_TWEAK&gt;.</p> <h3>&lt;PROJECT-NAME&gt;_VERSION_MAJOR</h3>
<p>First version number component of the <b>&lt;PROJECT-NAME&gt;_VERSION</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>&lt;PROJECT-NAME&gt;_VERSION_MINOR</h3>
<p>Second version number component of the <b>&lt;PROJECT-NAME&gt;_VERSION</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>&lt;PROJECT-NAME&gt;_VERSION_PATCH</h3>
<p>Third version number component of the <b>&lt;PROJECT-NAME&gt;_VERSION</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>&lt;PROJECT-NAME&gt;_VERSION_TWEAK</h3>
<p>Fourth version number component of the <b>&lt;PROJECT-NAME&gt;_VERSION</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>PROJECT_BINARY_DIR</h3>
<p>Full path to build directory for project.</p>
<p>This is the binary directory of the most recent <b>project()</b> &lt;#command:project&gt; command.</p> <h3>PROJECT_COMPAT_VERSION</h3>
<p>Added in version 4.3.</p>

<p>Value given to the <b>COMPAT_VERSION</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command, if any. To obtain the compatibility version of the top level project, see the <b>CMAKE_PROJECT_COMPAT_VERSION</b> &lt;#variable:CMAKE_PROJECT_COMPAT_VERSION&gt; variable.</p> <h3>PROJECT_DESCRIPTION</h3>
<p>Added in version 3.9.</p>

<p>Short project description given to the project command.</p>
<p>This is the description given to the most recently called <b>project()</b> &lt;#command:project&gt; command in the current directory scope or above. To obtain the description of the top level project, see the <b>CMAKE_PROJECT_DESCRIPTION</b> &lt;#variable:CMAKE_PROJECT_DESCRIPTION&gt; variable.</p> <h3>PROJECT_HOMEPAGE_URL</h3>
<p>Added in version 3.12.</p>

<p>The homepage URL of the project.</p>
<p>This is the homepage URL given to the most recently called <b>project()</b> &lt;#command:project&gt; command in the current directory scope or above. To obtain the homepage URL of the top level project, see the <b>CMAKE_PROJECT_HOMEPAGE_URL</b> &lt;#variable:CMAKE_PROJECT_HOMEPAGE_URL&gt; variable.</p> <h3>PROJECT_IS_TOP_LEVEL</h3>
<p>Added in version 3.21.</p>

<p>A boolean variable indicating whether the most recently called <b>project()</b> &lt;#command:project&gt; command in the current scope or above was in the top level <b>CMakeLists.txt</b> file.</p>
<p>Some modules should only be included as part of the top level <b>CMakeLists.txt</b> file to not cause unintended side effects in the build tree, and this variable can be used to conditionally execute such code. For example, consider the <b>CTest</b> &lt;#module:CTest&gt; module, which creates targets and options:</p> 
<pre>project(MyProject)
...
if(PROJECT_IS_TOP_LEVEL)
  include(CTest)
endif()
</pre>
<p>The variable value will be true in:</p> <ul> <li>the top-level directory of the project</li> <li>the top-level directory of an external project added by <b>ExternalProject</b> &lt;#module:ExternalProject&gt;</li> <li>a directory added by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; that does not also contain a <b>project()</b> &lt;#command:project&gt; call</li> <li>a directory added by <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt;, if the fetched content does not contain a <b>project()</b> &lt;#command:project&gt; call</li>
</ul><p>The variable value will be false in:</p> <ul> <li>a directory added by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; that also contains a <b>project()</b> &lt;#command:project&gt; call</li> <li>a directory added by <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt;, if the fetched content contains a <b>project()</b> &lt;#command:project&gt; call</li>
</ul><h3>PROJECT_NAME</h3>
<p>Name of the project given to the project command.</p>
<p>This is the name given to the most recently called <b>project()</b> &lt;#command:project&gt; command in the current directory scope or above. To obtain the name of the top level project, see the <b>CMAKE_PROJECT_NAME</b> &lt;#variable:CMAKE_PROJECT_NAME&gt; variable.</p> <h3>PROJECT_SOURCE_DIR</h3>
<p>This is the source directory of the last call to the <b>project()</b> &lt;#command:project&gt; command made in the current directory scope or one of its parents. Note, it is not affected by calls to <b>project()</b> &lt;#command:project&gt; made within a child directory scope (i.e. from within a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; from the current scope).</p> <h3>PROJECT_SPDX_LICENSE</h3>
<p>Added in version 4.3.</p>

<p>Value given to the <b>SPDX_LICENSE</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command, if any. To obtain the compatibility version of the top level project, see the <b>CMAKE_PROJECT_SPDX_LICENSE</b> &lt;#variable:CMAKE_PROJECT_SPDX_LICENSE&gt; variable.</p> <h3>PROJECT_VERSION</h3>
<p>Value given to the <b>VERSION</b> option of the most recent call to the <b>project()</b> &lt;#command:project&gt; command, if any.</p>
<p>See also the component-wise version variables <b>PROJECT_VERSION_MAJOR</b> &lt;#variable:PROJECT_VERSION_MAJOR&gt;, <b>PROJECT_VERSION_MINOR</b> &lt;#variable:PROJECT_VERSION_MINOR&gt;, <b>PROJECT_VERSION_PATCH</b> &lt;#variable:PROJECT_VERSION_PATCH&gt;, and <b>PROJECT_VERSION_TWEAK</b> &lt;#variable:PROJECT_VERSION_TWEAK&gt;.</p> <h3>PROJECT_VERSION_MAJOR</h3>
<p>First version number component of the <b>PROJECT_VERSION</b> &lt;#variable:PROJECT_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>PROJECT_VERSION_MINOR</h3>
<p>Second version number component of the <b>PROJECT_VERSION</b> &lt;#variable:PROJECT_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>PROJECT_VERSION_PATCH</h3>
<p>Third version number component of the <b>PROJECT_VERSION</b> &lt;#variable:PROJECT_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>PROJECT_VERSION_TWEAK</h3>
<p>Fourth version number component of the <b>PROJECT_VERSION</b> &lt;#variable:PROJECT_VERSION&gt; variable as set by the <b>project()</b> &lt;#command:project&gt; command.</p> <h2>VARIABLES THAT CHANGE BEHAVIOR</h2> <h3>BUILD_SHARED_LIBS</h3>
<p>Tell <b>add_library()</b> &lt;#command:add_library&gt; to default to <b>SHARED</b> libraries, instead of <b>STATIC</b> libraries, when called with no explicit library type.</p>
<p>Calls to <b>add_library()</b> &lt;#command:add_library&gt; without any explicit library type check the current <b>BUILD_SHARED_LIBS</b> variable value. If it is true, then the default library type is <b>SHARED</b>. Otherwise, the default is <b>STATIC</b>.</p>
<p>For example, the code:</p> 
<pre>add_library(example ${sources})
</pre>
<p>behaves as if written</p> 
<pre>if(BUILD_SHARED_LIBS)
  add_library(example SHARED ${sources})
else()
  add_library(example STATIC ${sources})
endif()
</pre>
<p>CMake does not define <b>BUILD_SHARED_LIBS</b> by default, but projects often create a cache entry for it using the <b>option()</b> &lt;#command:option&gt; command:</p> 
<pre>option(BUILD_SHARED_LIBS &quot;Build using shared libraries&quot; ON)
</pre>
<p>This provides a switch that users can control, e.g., with <b>cmake -D</b> &lt;#cmdoption-cmake-D&gt;. If adding such an option to the project, do so in the top level <b>CMakeLists.txt</b> file, before any <b>add_library()</b> &lt;#command:add_library&gt; calls. Note that if bringing external dependencies directly into the build, such as with <b>FetchContent</b> &lt;#module:FetchContent&gt; or a direct call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt;, and one of those dependencies has such a call to <b>option(BUILD_SHARED_LIBS ...)</b> &lt;#command:option&gt;, the top level project must also call <b>option(BUILD_SHARED_LIBS ...)</b> &lt;#command:option&gt; before bringing in its dependencies. Failure to do so can lead to different behavior between the first and subsequent CMake runs.</p> <h3>BUILD_TESTING</h3>
<p>Control whether the <b>CTest</b> &lt;#module:CTest&gt; module invokes <b>enable_testing()</b> &lt;#command:enable_testing&gt;.</p>
<p>The <b>CTest</b> &lt;#module:CTest&gt; module, when loaded by <b>include(CTest)</b>, runs code of the form:</p> 
<pre>option(BUILD_TESTING &quot;...&quot; ON)
if (BUILD_TESTING)
   # ...
   enable_testing()
   # ...
endif()
</pre>
<p>This creates a <b>BUILD_TESTING</b> option that controls whether the <b>enable_testing()</b> &lt;#command:enable_testing&gt; command is invoked to enable generation of tests to run using <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;. See the <b>add_test()</b> &lt;#command:add_test&gt; command to create tests.</p>
<p><b>Note:</b></p> <p>Call <b>include(CTest)</b> in the top-level source directory since <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; expects to find a test file in the top-level build directory.</p><h3>CMAKE_ABSOLUTE_DESTINATION_FILES</h3>
<p>List of files which have been installed using an <b>ABSOLUTE DESTINATION</b> path.</p>
<p>This variable is defined by CMake-generated <b>cmake_install.cmake</b> scripts. It can be used (read-only) by programs or scripts that source those install scripts. This is used by some CPack generators (e.g. RPM).</p> <h3>CMAKE_ADD_CUSTOM_COMMAND_DEPENDS_EXPLICIT_ONLY</h3>
<p>Added in version 3.27.</p>

<p>Whether to enable the <b>DEPENDS_EXPLICIT_ONLY</b> option by default in <b>add_custom_command()</b> &lt;#command:add_custom_command&gt;.</p>
<p>This variable affects the default behavior of the <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; command. Setting this variable to <b>ON</b> is equivalent to using the <b>DEPENDS_EXPLICIT_ONLY</b> option in all uses of that command.</p>
<p>See also <b>CMAKE_OPTIMIZE_DEPENDENCIES</b> &lt;#variable:CMAKE_OPTIMIZE_DEPENDENCIES&gt;.</p> <h3>CMAKE_APPBUNDLE_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for macOS application bundles used by the <b>find_program()</b> &lt;#command:find_program&gt;, and <b>find_package()</b> &lt;#command:find_package&gt; commands.</p>
<p>There is also an environment variable <b>CMAKE_APPBUNDLE_PATH</b> &lt;#envvar:CMAKE_APPBUNDLE_PATH&gt;, which is used as an additional list of search directories.</p> <h3>CMAKE_AUTOGEN_INTERMEDIATE_DIR_STRATEGY</h3>
<p>Added in version 4.2.</p>

<p><b>CMAKE_AUTOGEN_INTERMEDIATE_DIR_STRATEGY</b> is a string cache variable specifying the strategy to use for autogen target intermediate directories and their contents. The supported values are:</p> <ul> <li><b>FULL</b>: Intermediate directories are named based on a <b>&lt;TARGET_NAME&gt;_autogen.dir</b> and <b>&lt;TARGET_NAME&gt;_autogen</b> pattern (with some slight deviations and sanitizations applied in various places). Object file names are based on the filename of the source file being compiled.</li> <li><b>SHORT</b>: Intermediate directories are named from the hash of the target name and the build directory location and an <b>/autogen</b> subdirectory. This may help with projects that generate long paths in the build directory to support building in directories other than those near a root path.</li>
</ul><p>When unset or the named strategy is not supported, the <b>FULL</b> strategy is used.</p>
<p><b>Note:</b></p> <p>This only works as a cache variable, not a locally-scoped variable.</p><p>This is supported by the following generators:</p> <ul> <li>Ninja Generators &lt;#ninja-generators&gt;</li> <li>Makefile Generators &lt;#makefile-generators&gt;</li> <li>Visual Studio Generators &lt;#visual-studio-generators&gt;</li>
</ul><p><b>Note:</b></p> <p>Not all generators support all strategies and paths may differ between generators.</p><h3>CMAKE_BUILD_TYPE</h3>
<p>Specifies the build type on single-configuration generators (e.g. Makefile Generators &lt;#makefile-generators&gt; or <b>Ninja</b> &lt;#generator:Ninja&gt;). Typical values include <b>Debug</b>, <b>Release</b>, <b>RelWithDebInfo</b> and <b>MinSizeRel</b>, but custom build types can also be defined.</p>
<p>This variable is initialized by the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command called in a project when a new build tree is first created. If the <b>CMAKE_BUILD_TYPE</b> &lt;#envvar:CMAKE_BUILD_TYPE&gt; environment variable is set, its value is used. Otherwise, a toolchain-specific default is chosen when a language is enabled. The default value is often an empty string, but this is usually not desirable and one of the other standard build types is usually more appropriate.</p>
<p>Depending on the situation, the value of this variable may be treated case-sensitively or case-insensitively. See Build Configurations &lt;#build-configurations&gt; for discussion of this and other related topics.</p>
<p>For multi-config generators, see <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt;.</p> <h3>CMAKE_CLANG_VFS_OVERLAY</h3>
<p>Added in version 3.19.</p>

<p>When cross compiling for windows with clang-cl, this variable can be an absolute path pointing to a clang virtual file system yaml file, which will enable clang-cl to resolve windows header names on a case sensitive file system.</p> <h3>CMAKE_CODEBLOCKS_COMPILER_ID</h3>
<p>Added in version 3.11.</p>

<p>Change the compiler id in the generated CodeBlocks project files.</p>
<p>CodeBlocks uses its own compiler id string which differs from <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt;. If this variable is left empty, CMake tries to recognize the CodeBlocks compiler id automatically. Otherwise the specified string is used in the CodeBlocks project file. See the CodeBlocks documentation for valid compiler id strings.</p>
<p>Other IDEs like QtCreator that also use the CodeBlocks generator may ignore this setting.</p> <h3>CMAKE_CODEBLOCKS_EXCLUDE_EXTERNAL_FILES</h3>
<p>Added in version 3.10.</p>

<p>Change the way the CodeBlocks generator creates project files.</p>
<p>If this variable evaluates to <b>ON</b> the generator excludes from the project file any files that are located outside the project root.</p> <h3>CMAKE_CODELITE_USE_TARGETS</h3>
<p>Added in version 3.7.</p>

<p>Change the way the CodeLite generator creates projectfiles.</p>
<p>If this variable evaluates to <b>ON</b> at the end of the top-level <b>CMakeLists.txt</b> file, the generator creates projectfiles based on targets rather than projects.</p> <h3>CMAKE_COLOR_DIAGNOSTICS</h3>
<p>Added in version 3.24.</p>

<p>Enable color diagnostics throughout the generated build system.</p>
<p>This variable uses three states: <b>ON</b>, <b>OFF</b> and not defined.</p>
<p>When not defined:</p> <ul> <li>Makefile Generators &lt;#makefile-generators&gt; initialize the <b>CMAKE_COLOR_MAKEFILE</b> &lt;#variable:CMAKE_COLOR_MAKEFILE&gt; variable to <b>ON</b>. It controls color buildsystem messages.</li> <li>GNU/Clang compilers are not invoked with any color diagnostics flag.</li>
</ul><p>When <b>ON</b>:</p> <ul> <li>Makefile Generators &lt;#makefile-generators&gt; produce color buildsystem messages by default. <b>CMAKE_COLOR_MAKEFILE</b> &lt;#variable:CMAKE_COLOR_MAKEFILE&gt; is not initialized, but may be explicitly set to <b>OFF</b> to disable color buildsystem messages.</li> <li>GNU/Clang compilers are invoked with a flag enabling color diagnostics (<b>-fcolor-diagnostics</b>).</li>
</ul><p>When <b>OFF</b>:</p> <ul> <li>Makefile Generators &lt;#makefile-generators&gt; do not produce color buildsystem messages by default. <b>CMAKE_COLOR_MAKEFILE</b> &lt;#variable:CMAKE_COLOR_MAKEFILE&gt; is not initialized, but may be explicitly set to <b>ON</b> to enable color buildsystem messages.</li> <li>GNU/Clang compilers are invoked with a flag disabling color diagnostics (<b>-fno-color-diagnostics</b>).</li>
</ul><p>If the <b>CMAKE_COLOR_DIAGNOSTICS</b> &lt;#envvar:CMAKE_COLOR_DIAGNOSTICS&gt; environment variable is set, its value is used. Otherwise, <b>CMAKE_COLOR_DIAGNOSTICS</b> is not defined by default.</p>
<p>See the <b>CLICOLOR</b> &lt;#envvar:CLICOLOR&gt; and <b>CLICOLOR_FORCE</b> &lt;#envvar:CLICOLOR_FORCE&gt; environment variables to control color output from CMake command-line tools.</p> <h3>CMAKE_COLOR_MAKEFILE</h3>
<p>Enables color output when using the Makefile Generators &lt;#makefile-generators&gt;.</p>
<p>When enabled, the generated Makefiles will produce colored output. Default is <b>ON</b>.</p> <h3>CMAKE_CONFIGURATION_TYPES</h3>
<p>Specifies the available build types (configurations) on multi-config generators (e.g. Visual Studio &lt;#visual-studio-generators&gt;, <b>Xcode</b> &lt;#generator:Xcode&gt;, or <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt;) as a semicolon-separated list &lt;#cmake-language-lists&gt;. Typical entries include <b>Debug</b>, <b>Release</b>, <b>RelWithDebInfo</b> and <b>MinSizeRel</b>, but custom build types can also be defined.</p>
<p>This variable is initialized by the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command called in a project when a new build tree is first created. If the <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#envvar:CMAKE_CONFIGURATION_TYPES&gt; environment variable is set, its value is used. Otherwise, the default value is generator-specific.</p>
<p>Depending on the situation, the values in this variable may be treated case-sensitively or case-insensitively. See Build Configurations &lt;#build-configurations&gt; for discussion of this and other related topics.</p>
<p>For single-config generators, see <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt;.</p> <h3>CMAKE_DEPENDS_IN_PROJECT_ONLY</h3>
<p>Added in version 3.6.</p>

<p>When set to <b>TRUE</b> in a directory, the build system produced by the Makefile Generators &lt;#makefile-generators&gt; is set up to only consider dependencies on source files that appear either in the source or in the binary directories. Changes to source files outside of these directories will not cause rebuilds.</p>
<p>This should be used carefully in cases where some source files are picked up through external headers during the build.</p> <h3>CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;</h3>
<p>Variable for disabling <b>find_package()</b> &lt;#command:find_package&gt; calls.</p>
<p>Every non-<b>REQUIRED</b> <b>find_package()</b> &lt;#command:find_package&gt; call in a project can be disabled by setting the variable <b>CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;</b> to <b>TRUE</b>. This can be used to build a project without an optional package, although that package is installed.</p>
<p>This switch should be used during the initial CMake run. Otherwise if the package has already been found in a previous CMake run, the variables which have been stored in the cache will still be there. In that case it is recommended to remove the cache variables for this package from the cache using the cache editor or <b>cmake -U</b> &lt;#cmdoption-cmake-U&gt;.</p>
<p>Note that this variable can lead to inconsistent results within the project. Consider the case where a dependency is requested via <b>find_package()</b> &lt;#command:find_package&gt; from two different places within the project. If the first call does not have the <b>REQUIRED</b> keyword, it will not find the dependency when <b>CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;</b> is set to true for that dependency. The project will proceed under the assumption that the dependency isn't available. If the second call elsewhere in the project <i>does</i> have the <b>REQUIRED</b> keyword, it can succeed. Two different parts of the same project have then seen opposite results for the same dependency.</p>
<p>See also the <b>CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;&gt; variable.</p> <h3>CMAKE_ECLIPSE_GENERATE_LINKED_RESOURCES</h3>
<p>Added in version 3.6.</p>

<p>This cache variable is used by the Eclipse project generator. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>The Eclipse project generator generates so-called linked resources e.g. to the subproject root dirs in the source tree or to the source files of targets. This can be disabled by setting this variable to FALSE.</p> <h3>CMAKE_ECLIPSE_GENERATE_SOURCE_PROJECT</h3>
<p>Added in version 3.6.</p>

<p>This cache variable is used by the Eclipse project generator. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>If this variable is set to TRUE, the Eclipse project generator will generate an Eclipse project in <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt; . This project can then be used in Eclipse e.g. for the version control functionality. <b>CMAKE_ECLIPSE_GENERATE_SOURCE_PROJECT</b> defaults to <b>FALSE</b>; so nothing is written into the source directory.</p> <h3>CMAKE_ECLIPSE_MAKE_ARGUMENTS</h3>
<p>Added in version 3.6.</p>

<p>This cache variable is used by the Eclipse project generator. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>This variable holds arguments which are used when Eclipse invokes the make tool. By default it is initialized to hold flags to enable parallel builds (using -j typically).</p> <h3>CMAKE_ECLIPSE_RESOURCE_ENCODING</h3>
<p>Added in version 3.16.</p>

<p>This cache variable tells the <b>Eclipse CDT4</b> &lt;#generator:Eclipse CDT4&gt; project generator to set the resource encoding to the given value in generated project files. If no value is given, no encoding will be set.</p> <h3>CMAKE_ECLIPSE_VERSION</h3>
<p>Added in version 3.6.</p>

<p>This cache variable is used by the Eclipse project generator. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>When using the Eclipse project generator, CMake tries to find the Eclipse executable and detect the version of it. Depending on the version it finds, some features are enabled or disabled. If CMake doesn't find Eclipse, it assumes the oldest supported version, Eclipse Callisto (3.2).</p> <h3>CMAKE_ERROR_DEPRECATED</h3>
<p>Whether to issue errors for deprecated functionality.</p>
<p>If <b>TRUE</b>, use of deprecated functionality will issue fatal errors. If this variable is not set, CMake behaves as if it were set to <b>FALSE</b>.</p> <h3>CMAKE_ERROR_ON_ABSOLUTE_INSTALL_DESTINATION</h3>
<p>Ask <b>cmake_install.cmake</b> script to error out as soon as a file with absolute <b>INSTALL DESTINATION</b> is encountered.</p>
<p>The fatal error is emitted before the installation of the offending file takes place. This variable is used by CMake-generated <b>cmake_install.cmake</b> scripts. If one sets this variable to <b>ON</b> while running the script, it may get fatal error messages from the script.</p> <h3>CMAKE_EXECUTE_PROCESS_COMMAND_ECHO</h3>
<p>Added in version 3.15.</p>

<p>If this variable is set to <b>STDERR</b>, <b>STDOUT</b> or <b>NONE</b> then commands in <b>execute_process()</b> &lt;#command:execute_process&gt; calls will be printed to either stderr or stdout or not at all.</p> <h3>CMAKE_EXECUTE_PROCESS_COMMAND_ERROR_IS_FATAL</h3>
<p>Added in version 4.0.</p>

<p>Specify a default for the <b>execute_process()</b> &lt;#command:execute_process&gt; command's <b>COMMAND_ERROR_IS_FATAL</b> option. This variable is ignored when a <b>RESULTS_VARIABLE</b> or <b>RESULT_VARIABLE</b> keyword is supplied to the command.</p> <h3>CMAKE_EXPORT_BUILD_DATABASE</h3>
<p>Added in version 3.31.</p>

<p><b>Note:</b></p> <p>This variable is meaningful only when experimental support for build databases has been enabled by the <b>CMAKE_EXPERIMENTAL_EXPORT_BUILD_DATABASE</b> gate.</p><p>Enable/Disable output of module compile commands during the build.</p>
<p>If enabled, generates a <b>build_database.json</b> file containing the information necessary to compile a target's C++ module sources with any tooling. The format of the JSON file looks like:</p> 
<pre>{
  &quot;version&quot;: 1,
  &quot;revision&quot;: 0,
  &quot;sets&quot;: [
    {
      &quot;family-name&quot; : &quot;export_build_database&quot;,
      &quot;name&quot; : &quot;export_build_database@Debug&quot;,
      &quot;translation-units&quot; : [
        {
          &quot;arguments&quot;: [
            &quot;/path/to/compiler&quot;,
            &quot;...&quot;,
          ],
          &quot;baseline-arguments&quot; :
          [
            &quot;...&quot;,
          ],
          &quot;local-arguments&quot; :
          [
            &quot;...&quot;,
          ],
          &quot;object&quot;: &quot;CMakeFiles/target.dir/source.cxx.o&quot;,
          &quot;private&quot;: true,
          &quot;provides&quot;: {
            &quot;importable&quot;: &quot;path/to/bmi&quot;
          },
          &quot;requires&quot; : [],
          &quot;source&quot;: &quot;path/to/source.cxx&quot;,
          &quot;work-directory&quot;: &quot;/path/to/working/directory&quot;
        }
      ],
      &quot;visible-sets&quot; : []
    }
  ]
}
</pre>
<p>This is initialized by the <b>CMAKE_EXPORT_BUILD_DATABASE</b> &lt;#envvar:CMAKE_EXPORT_BUILD_DATABASE&gt; environment variable, and initializes the <b>EXPORT_BUILD_DATABASE</b> &lt;#prop_tgt:EXPORT_BUILD_DATABASE&gt; target property for all targets.</p>
<p><b>Note:</b></p> <p>This option is implemented only by the Ninja Generators &lt;#ninja-generators&gt;. It is ignored on other generators.</p><p>When supported and enabled, numerous targets are created in order to make it possible to build a file containing just the commands that are needed for the tool in question.</p> <dl> 
<dt><b><b>cmake_build_database-&lt;CONFIG&gt;</b></b></dt> 
<dd>Writes <b>build_database_&lt;CONFIG&gt;.json</b>. Writes a build database for the entire build for the given configuration and all languages. Not available if the configuration name is the empty string.</dd> 
<dt><b><b>cmake_build_database-&lt;LANG&gt;-&lt;CONFIG&gt;</b></b></dt> 
<dd>Writes <b>build_database_&lt;LANG&gt;_&lt;CONFIG&gt;.json</b>. Writes build database for the entire build for the given configuration and language. Not available if the configuration name is the empty string.</dd> 
<dt><b><b>cmake_build_database-&lt;LANG&gt;</b></b></dt> 
<dd>Writes <b>build_database_&lt;LANG&gt;.json</b>. Writes build database for the entire build for the given language and all configurations. In a multi-config generator, other build configuration database may be assumed to exist.</dd> 
<dt><b><b>cmake_build_database</b></b></dt> 
<dd>Writes to <b>build_database.json</b>. Writes build database for all languages and configurations. In a multi-config generator, other build configuration database may be assumed to exist.</dd>
</dl><h3>CMAKE_EXPORT_COMPILE_COMMANDS</h3>
<p>Added in version 3.5.</p>

<p>Enable/Disable output of compile commands during generation.</p>
<p>If enabled, generates a <b>compile_commands.json</b> file containing the exact compiler calls for all translation units of the project in machine-readable form. The format of the JSON file looks like:</p> 
<pre>[
  {
    &quot;directory&quot;: &quot;/home/user/development/project&quot;,
    &quot;command&quot;: &quot;/usr/bin/c++ ... -c ../foo/foo.cc&quot;,
    &quot;file&quot;: &quot;../foo/foo.cc&quot;,
    &quot;output&quot;: &quot;../foo.dir/foo.cc.o&quot;
  },
  ...
  {
    &quot;directory&quot;: &quot;/home/user/development/project&quot;,
    &quot;command&quot;: &quot;/usr/bin/c++ ... -c ../foo/bar.cc&quot;,
    &quot;file&quot;: &quot;../foo/bar.cc&quot;,
    &quot;output&quot;: &quot;../foo.dir/bar.cc.o&quot;
  }
]
</pre>
<p>This is initialized by the <b>CMAKE_EXPORT_COMPILE_COMMANDS</b> &lt;#envvar:CMAKE_EXPORT_COMPILE_COMMANDS&gt; environment variable, and initializes the <b>EXPORT_COMPILE_COMMANDS</b> &lt;#prop_tgt:EXPORT_COMPILE_COMMANDS&gt; target property for all targets.</p>
<p><b>Note:</b></p> <p>This option is implemented only by Makefile Generators &lt;#makefile-generators&gt; and Ninja Generators &lt;#ninja-generators&gt;. It is ignored on other generators.</p><p>This option currently does not work well in combination with the <b>UNITY_BUILD</b> &lt;#prop_tgt:UNITY_BUILD&gt; target property or the <b>CMAKE_UNITY_BUILD</b> &lt;#variable:CMAKE_UNITY_BUILD&gt; variable.</p>
<h3>CMAKE_EXPORT_NO_PACKAGE_REGISTRY</h3>
<p>Added in version 3.1.</p>

<p>Disable the <b>export(PACKAGE)</b> &lt;#package&gt; command when <b>CMP0090</b> &lt;#policy:CMP0090&gt; is not set to <b>NEW</b>.</p>
<p>In some cases, for example for packaging and for system wide installations, it is not desirable to write the user package registry. If the <b>CMAKE_EXPORT_NO_PACKAGE_REGISTRY</b> variable is enabled, the <b>export(PACKAGE)</b> &lt;#package&gt; command will do nothing.</p>
<p>If <b>CMP0090</b> &lt;#policy:CMP0090&gt; is set to <b>NEW</b> this variable does nothing, and the <b>CMAKE_EXPORT_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_EXPORT_PACKAGE_REGISTRY&gt; variable controls the behavior instead.</p>
<p>See also Disabling the Package Registry &lt;#disabling-the-package-registry&gt;.</p> <h3>CMAKE_EXPORT_PACKAGE_REGISTRY</h3>
<p>Added in version 3.15.</p>

<p>Enables the <b>export(PACKAGE)</b> &lt;#package&gt; command when <b>CMP0090</b> &lt;#policy:CMP0090&gt; is set to <b>NEW</b>.</p>
<p>The <b>export(PACKAGE)</b> &lt;#package&gt; command does nothing by default. In some cases it is desirable to write to the user package registry, so the <b>CMAKE_EXPORT_PACKAGE_REGISTRY</b> variable may be set to enable it.</p>
<p>If <b>CMP0090</b> &lt;#policy:CMP0090&gt; is <i>not</i> set to <b>NEW</b> this variable does nothing, and the <b>CMAKE_EXPORT_NO_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_EXPORT_NO_PACKAGE_REGISTRY&gt; variable controls the behavior instead.</p>
<p>See also Disabling the Package Registry &lt;#disabling-the-package-registry&gt;.</p> <h3>CMAKE_EXPORT_SARIF</h3>
<p>Added in version 4.0.</p>

<p>Enable or disable CMake diagnostics output in SARIF format for a project.</p>
<p>If enabled, CMake will generate a SARIF log file containing diagnostic messages output by CMake when running in a project. By default, the log file is written to <b>.cmake/sarif/cmake.sarif</b>, but the location can be changed by setting the command-line option <b>cmake --sarif-output</b> &lt;#cmdoption-cmake-sarif-output&gt; to the desired path.</p>
<p>The Static Analysis Results Interchange Format (SARIF) is a JSON-based standard format for static analysis tools (including build tools like CMake) to record and communicate diagnostic messages. CMake generates a SARIF log entry for warnings and errors produced while running CMake on a project (e.g. <b>message()</b> &lt;#command:message&gt; calls). Each log entry includes the message, severity, and location information if available.</p>
<p>An example of CMake's SARIF output is:</p> 
<pre>{
  &quot;version&quot; : &quot;2.1.0&quot;,
  &quot;$schema&quot; : &quot;https://schemastore.azurewebsites.net/schemas/json/sarif-2.1.0-rtm.4.json&quot;,
  &quot;runs&quot; :
  [
    {
      &quot;tool&quot; :
      {
        &quot;driver&quot; :
        {
          &quot;name&quot; : &quot;CMake&quot;,
          &quot;rules&quot; :
          [
            {
              &quot;id&quot; : &quot;CMake.Warning&quot;,
              &quot;messageStrings&quot; :
              {
                &quot;default&quot; :
                {
                  &quot;text&quot; : &quot;CMake Warning: {0}&quot;
                }
              },
              &quot;name&quot; : &quot;CMake Warning&quot;
            }
          ]
        }
      },
      &quot;results&quot; :
      [
        {
          &quot;level&quot; : &quot;warning&quot;,
          &quot;locations&quot; :
          [
            {
              &quot;physicalLocation&quot; :
              {
                &quot;artifactLocation&quot; :
                {
                  &quot;uri&quot; : &quot;/home/user/development/project/CMakeLists.txt&quot;
                },
                &quot;region&quot; :
                {
                  &quot;startLine&quot; : 5
                }
              }
            }
          ],
          &quot;message&quot; :
          {
            &quot;text&quot; : &quot;An example warning&quot;
          },
          &quot;ruleId&quot; : &quot;CMake.Warning&quot;,
          &quot;ruleIndex&quot; : 0
        }
      ]
    }
  ]
}
</pre>
<h3>CMAKE_FIND_APPBUNDLE</h3>
<p>Added in version 3.4.</p>

<p>This variable affects how <b>find_*</b> commands choose between macOS Application Bundles and unix-style package components.</p>
<p>On Darwin or systems supporting macOS Application Bundles, the <b>CMAKE_FIND_APPBUNDLE</b> variable can be set to empty or one of the following:</p> <dl> 
<dt><b><b>FIRST</b></b></dt> 
<dd>Try to find application bundles before standard programs. This is the default on Darwin.</dd> 
<dt><b><b>LAST</b></b></dt> 
<dd>Try to find application bundles after standard programs.</dd> 
<dt><b><b>ONLY</b></b></dt> 
<dd>Only try to find application bundles.</dd> 
<dt><b><b>NEVER</b></b></dt> 
<dd>Never try to find application bundles.</dd>
</dl><h3>CMAKE_FIND_FRAMEWORK</h3>
<p>Added in version 3.4.</p>

<p>This variable affects how <b>find_*</b> commands choose between macOS Frameworks and unix-style package components.</p>
<p>On Darwin or systems supporting macOS Frameworks, the <b>CMAKE_FIND_FRAMEWORK</b> variable can be set to empty or one of the following:</p> <dl> 
<dt><b><b>FIRST</b></b></dt> 
<dd>Try to find frameworks before standard libraries or headers. This is the default on Darwin.</dd> 
<dt><b><b>LAST</b></b></dt> 
<dd>Try to find frameworks after standard libraries or headers.</dd> 
<dt><b><b>ONLY</b></b></dt> 
<dd>Only try to find frameworks.</dd> 
<dt><b><b>NEVER</b></b></dt> 
<dd>Never try to find frameworks.</dd>
</dl><h3>CMAKE_FIND_LIBRARY_CUSTOM_LIB_SUFFIX</h3>
<p>Added in version 3.9.</p>

<p>Specify a <b>&lt;suffix&gt;</b> to tell the <b>find_library()</b> &lt;#command:find_library&gt; command to search in a <b>lib&lt;suffix&gt;</b> directory before each <b>lib</b> directory that would normally be searched.</p>
<p>This overrides the behavior of related global properties:</p> <ul> <li><b>FIND_LIBRARY_USE_LIB32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB32_PATHS&gt;</li> <li><b>FIND_LIBRARY_USE_LIB64_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB64_PATHS&gt;</li> <li><b>FIND_LIBRARY_USE_LIBX32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIBX32_PATHS&gt;</li>
</ul><h3>CMAKE_FIND_LIBRARY_PREFIXES</h3>
<p>Prefixes to prepend when looking for libraries.</p>
<p>This specifies what prefixes to add to library names when the <b>find_library()</b> &lt;#command:find_library&gt; command looks for libraries. On UNIX systems this is typically <b>lib</b>, meaning that when trying to find the <b>foo</b> library it will look for <b>libfoo</b>.</p>
<p>CMake sets this variable automatically during toolchain inspection by calls to the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; commands.</p> <h3>CMAKE_FIND_LIBRARY_SUFFIXES</h3>
<p>Suffixes to append when looking for libraries.</p>
<p>This specifies what suffixes to add to library names when the <b>find_library()</b> &lt;#command:find_library&gt; command looks for libraries. On Windows systems this is typically <b>.lib</b> and, depending on the compiler, <b>.dll.lib</b>, <b>.dll.a</b>, <b>.a</b> (e.g. rustc, GCC, or Clang), so when it tries to find the <b>foo</b> library, it will look for <b>[&lt;prefix&gt;]foo[.dll].lib</b> and/or <b>[&lt;prefix&gt;]foo[.dll].a</b>, depending on the compiler used and the <b>&lt;prefix&gt;</b> specified in the <b>CMAKE_FIND_LIBRARY_PREFIXES</b> &lt;#variable:CMAKE_FIND_LIBRARY_PREFIXES&gt;.</p>
<p>CMake sets this variable automatically during toolchain inspection by calls to the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; commands.</p> <h3>CMAKE_FIND_NO_INSTALL_PREFIX</h3>
<p>Exclude the values of the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; and <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; variables from <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;. CMake adds these project-destination prefixes to <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt; by default in order to support building a series of dependent packages and installing them into a common prefix. Set <b>CMAKE_FIND_NO_INSTALL_PREFIX</b> to <b>TRUE</b> to suppress this behavior.</p>
<p>The <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt; is initialized on the first call to a <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command. Therefore one must set <b>CMAKE_FIND_NO_INSTALL_PREFIX</b> before this in order to take effect. A user may set the variable as a cache entry on the command line to achieve this.</p>
<p>Note that the prefix(es) may still be searched for other reasons, such as being the same prefix as the CMake installation, or for being a built-in system prefix.</p> <h3>CMAKE_FIND_PACKAGE_PREFER_CONFIG</h3>
<p>Added in version 3.15.</p>

<p>Tell <b>find_package()</b> &lt;#command:find_package&gt; to try &quot;Config&quot; mode before &quot;Module&quot; mode if no mode was specified.</p>
<p>The command <b>find_package()</b> &lt;#command:find_package&gt; operates without an explicit mode when the reduced signature is used without the <b>MODULE</b> option. In this case, by default, CMake first tries Module mode by searching for a <b>Find&lt;pkg&gt;.cmake</b> module. If it fails, CMake then searches for the package using Config mode.</p>
<p>Set <b>CMAKE_FIND_PACKAGE_PREFER_CONFIG</b> to <b>TRUE</b> to tell <b>find_package()</b> &lt;#command:find_package&gt; to first search using Config mode before falling back to Module mode.</p>
<p>This variable may be useful when a developer has compiled a custom version of a common library and wishes to link it to a dependent project. If this variable is set to <b>TRUE</b>, it would prevent a dependent project's call to <b>find_package()</b> &lt;#command:find_package&gt; from selecting the default library located by the system's <b>Find&lt;pkg&gt;.cmake</b> module before finding the developer's custom built library.</p>
<p>Once this variable is set, it is the responsibility of the exported <b>&lt;pkg&gt;Config.cmake</b> files to provide the same result variables as the <b>Find&lt;pkg&gt;.cmake</b> modules so that dependent projects can use them interchangeably.</p> <h3>CMAKE_FIND_PACKAGE_RESOLVE_SYMLINKS</h3>
<p>Added in version 3.14.</p>

<p>Set to <b>TRUE</b> to tell <b>find_package()</b> &lt;#command:find_package&gt; calls to resolve symbolic links in the value of <b>&lt;PackageName&gt;_DIR</b>.</p>
<p>This is helpful in use cases where the package search path points at a proxy directory in which symlinks to the real package locations appear. This is not enabled by default because there are also common use cases in which the symlinks should be preserved.</p> <h3>CMAKE_FIND_PACKAGE_TARGETS_GLOBAL</h3>
<p>Added in version 3.24.</p>

<p>Setting to <b>TRUE</b> promotes all <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets discovered by <b>find_package()</b> &lt;#command:find_package&gt; to a <b>GLOBAL</b> scope.</p>
<p>Setting this to <b>TRUE</b> is akin to specifying <b>GLOBAL</b> as an argument to <b>find_package()</b> &lt;#command:find_package&gt;. Default value is <b>OFF</b>.</p> <h3>CMAKE_FIND_PACKAGE_WARN_NO_MODULE</h3>
<p>Tell <b>find_package()</b> &lt;#command:find_package&gt; to warn if called without an explicit mode.</p>
<p>If <b>find_package()</b> &lt;#command:find_package&gt; is called without an explicit mode option (<b>MODULE</b>, <b>CONFIG</b>, or <b>NO_MODULE</b>) and no <b>Find&lt;pkg&gt;.cmake</b> module is in <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; then CMake implicitly assumes that the caller intends to search for a package configuration file. If no package configuration file is found then the wording of the failure message must account for both the case that the package is really missing and the case that the project has a bug and failed to provide the intended Find module. If instead the caller specifies an explicit mode option then the failure message can be more specific.</p>
<p>Set <b>CMAKE_FIND_PACKAGE_WARN_NO_MODULE</b> to <b>TRUE</b> to tell <b>find_package()</b> &lt;#command:find_package&gt; to warn when it implicitly assumes Config mode. This helps developers enforce use of an explicit mode in all calls to <b>find_package()</b> &lt;#command:find_package&gt; within a project.</p>
<p>This variable has no effect if <b>CMAKE_FIND_PACKAGE_PREFER_CONFIG</b> &lt;#variable:CMAKE_FIND_PACKAGE_PREFER_CONFIG&gt; is set to <b>TRUE</b>.</p> <h3>CMAKE_FIND_ROOT_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of root paths to search on the filesystem.</p>
<p>This variable is most useful when cross-compiling. CMake uses the paths in this list as alternative roots to find filesystem items with <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_library()</b> &lt;#command:find_library&gt; etc.</p> <h3>CMAKE_FIND_ROOT_PATH_MODE_INCLUDE</h3>
<p>This variable controls whether the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; and <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; are used by <b>find_file()</b> &lt;#command:find_file&gt; and <b>find_path()</b> &lt;#command:find_path&gt;.</p>
<p>If set to <b>ONLY</b>, then only the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched. If set to <b>NEVER</b>, then the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be ignored and only the host system root will be used. If set to <b>BOTH</b>, then the host system paths and the paths in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched.</p> <h3>CMAKE_FIND_ROOT_PATH_MODE_LIBRARY</h3>
<p>This variable controls whether the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; and <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; are used by <b>find_library()</b> &lt;#command:find_library&gt;.</p>
<p>If set to <b>ONLY</b>, then only the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched. If set to <b>NEVER</b>, then the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be ignored and only the host system root will be used. If set to <b>BOTH</b>, then the host system paths and the paths in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched.</p> <h3>CMAKE_FIND_ROOT_PATH_MODE_PACKAGE</h3>
<p>This variable controls whether the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; and <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; are used by <b>find_package()</b> &lt;#command:find_package&gt;.</p>
<p>If set to <b>ONLY</b>, then only the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched. If set to <b>NEVER</b>, then the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be ignored and only the host system root will be used. If set to <b>BOTH</b>, then the host system paths and the paths in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched.</p> <h3>CMAKE_FIND_ROOT_PATH_MODE_PROGRAM</h3>
<p>This variable controls whether the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; and <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; are used by <b>find_program()</b> &lt;#command:find_program&gt;.</p>
<p>If set to <b>ONLY</b>, then only the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched. If set to <b>NEVER</b>, then the roots in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be ignored and only the host system root will be used. If set to <b>BOTH</b>, then the host system paths and the paths in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; will be searched.</p> <h3>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</h3>
<p>Added in version 3.16.</p>

<p>Controls the default behavior of the following commands for whether or not to search paths provided by cmake-specific environment variables:</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>This is useful in cross-compiling environments.</p>
<p>By default this variable is not set, which is equivalent to it having a value of <b>TRUE</b>. Explicit options given to the above commands take precedence over this variable.</p>
<p>See also the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;, <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;, <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt;, <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt;, and <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; variables.</p> <h3>CMAKE_FIND_USE_CMAKE_PATH</h3>
<p>Added in version 3.16.</p>

<p>Controls the default behavior of the following commands for whether or not to search paths provided by cmake-specific cache variables:</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>This is useful in cross-compiling environments.</p>
<p>By default this variable is not set, which is equivalent to it having a value of <b>TRUE</b>. Explicit options given to the above commands take precedence over this variable.</p>
<p>See also the <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt;, <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt;, and <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; variables.</p> <h3>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</h3>
<p>Added in version 3.16.</p>

<p>Controls the default behavior of the following commands for whether or not to search paths provided by platform-specific cmake variables:</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>This is useful in cross-compiling environments.</p>
<p>By default this variable is not set, which is equivalent to it having a value of <b>TRUE</b>. Explicit options given to the above commands take precedence over this variable.</p>
<p>See also the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;, <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt;, <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt;, and <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; variables.</p> <h3>CMAKE_FIND_USE_INSTALL_PREFIX</h3>
<p>Added in version 3.24.</p>

<p>Controls the default behavior of the following commands for whether or not to search the locations in the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; and <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; variables.</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>This is useful in cross-compiling environments.</p>
<p>Due to backwards compatibility with <b>CMAKE_FIND_NO_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_NO_INSTALL_PREFIX&gt;, the behavior of the find command change based on if this variable exists.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CMAKE_FIND_USE_INSTALL_PREFIX</td> <td style="border-right-style: solid;">CMAKE_FIND_NO_INSTALL_PREFIX</td> <td>Search</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Not Defined</td> <td style="border-right-style: solid;">On</td> <td>NO</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Not Defined</td> <td style="border-right-style: solid;">Off || Not Defined</td> <td>YES</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Off</td> <td style="border-right-style: solid;">On</td> <td>NO</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Off</td> <td style="border-right-style: solid;">Off || Not Defined</td> <td>NO</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">On</td> <td style="border-right-style: solid;">On</td> <td>YES</td> </tr> <tr> <td style="border-right-style: solid;">On</td> <td style="border-right-style: solid;">Off || Not Defined</td> <td>YES</td> </tr>
</table>
<p>By default this variable is not defined. Explicit options given to the above commands take precedence over this variable.</p>
<p>See also the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt;, <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt;, and <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; variables.</p> <h3>CMAKE_FIND_USE_PACKAGE_REGISTRY</h3>
<p>Added in version 3.16.</p>

<p>Controls the default behavior of the <b>find_package()</b> &lt;#command:find_package&gt; command for whether or not to search paths provided by the User Package Registry &lt;#user-package-registry&gt;.</p>
<p>By default this variable is not set and the behavior will fall back to that determined by the deprecated <b>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY&gt; variable. If that is also not set, then <b>find_package()</b> &lt;#command:find_package&gt; will use the User Package Registry &lt;#user-package-registry&gt; unless the <b>NO_CMAKE_PACKAGE_REGISTRY</b> option is provided.</p>
<p>This variable takes precedence over <b>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY&gt; when both are set.</p>
<p>In some cases, for example to locate only system wide installations, it is not desirable to use the User Package Registry &lt;#user-package-registry&gt; when searching for packages. If the <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> variable is <b>FALSE</b>, all the <b>find_package()</b> &lt;#command:find_package&gt; commands will skip the User Package Registry &lt;#user-package-registry&gt; as if they were called with the <b>NO_CMAKE_PACKAGE_REGISTRY</b> argument.</p>
<p>See also Disabling the Package Registry &lt;#disabling-the-package-registry&gt; and the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;, <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt;, and <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; variables.</p> <h3>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</h3>
<p>Added in version 3.16.</p>

<p>Controls the default behavior of the following commands for whether or not to search paths provided by <b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; variables:</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>By default this variable is not set, which is equivalent to it having a value of <b>TRUE</b>. Explicit options given to the above commands take precedence over this variable.</p>
<p>See also the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;, <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt;, and <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt; variables.</p> <h3>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</h3>
<p>Added in version 3.16.</p>

<p>Controls the default behavior of the following commands for whether or not to search paths provided by standard system environment variables:</p> <ul> <li><b>find_program()</b> &lt;#command:find_program&gt;</li> <li><b>find_library()</b> &lt;#command:find_library&gt;</li> <li><b>find_file()</b> &lt;#command:find_file&gt;</li> <li><b>find_path()</b> &lt;#command:find_path&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li>
</ul><p>This is useful in cross-compiling environments.</p>
<p>By default this variable is not set, which is equivalent to it having a value of <b>TRUE</b>. Explicit options given to the above commands take precedence over this variable.</p>
<p>See also the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;, <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;, <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt;, <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt;, and <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt; variables.</p> <h3>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</h3>
<p>Added in version 3.16.</p>

<p>Controls searching the System Package Registry &lt;#system-package-registry&gt; by the <b>find_package()</b> &lt;#command:find_package&gt; command.</p>
<p>By default this variable is not set and the behavior will fall back to that determined by the deprecated <b>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY&gt; variable. If that is also not set, then <b>find_package()</b> &lt;#command:find_package&gt; will use the System Package Registry &lt;#system-package-registry&gt; unless the <b>NO_CMAKE_SYSTEM_PACKAGE_REGISTRY</b> option is provided.</p>
<p>This variable takes precedence over <b>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY&gt; when both are set.</p>
<p>In some cases, for example to locate only user specific installations, it is not desirable to use the System Package Registry &lt;#system-package-registry&gt; when searching for packages. If the <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> variable is <b>FALSE</b>, all the <b>find_package()</b> &lt;#command:find_package&gt; commands will skip the System Package Registry &lt;#system-package-registry&gt; as if they were called with the <b>NO_CMAKE_SYSTEM_PACKAGE_REGISTRY</b> argument.</p>
<p>See also Disabling the Package Registry &lt;#disabling-the-package-registry&gt;.</p>
<p>See also the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;, <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;, <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;, <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;, <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt;, and <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; variables.</p> <h3>CMAKE_FRAMEWORK_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for macOS frameworks used by the <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_path()</b> &lt;#command:find_path&gt;, and <b>find_file()</b> &lt;#command:find_file&gt; commands.</p>
<p>There is also an environment variable <b>CMAKE_FRAMEWORK_PATH</b> &lt;#envvar:CMAKE_FRAMEWORK_PATH&gt;, which is used as an additional list of search directories.</p> <h3>CMAKE_IGNORE_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories to be ignored by the various <b>find...()</b> commands.</p>
<p>For <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_file()</b> &lt;#command:find_file&gt;, and <b>find_path()</b> &lt;#command:find_path&gt;, any file found in one of the listed directories will be ignored. The listed directories do not apply recursively, so any subdirectories to be ignored must also be explicitly listed. <b>CMAKE_IGNORE_PATH</b> does not affect the search <i>prefixes</i> used by these four commands. To ignore individual paths under a search prefix (e.g. <b>bin</b>, <b>include</b>, <b>lib</b>, etc.), each path must be listed in <b>CMAKE_IGNORE_PATH</b> as a full absolute path. <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt; provides a more appropriate way to ignore a whole search prefix.</p>
<p><b>find_package()</b> &lt;#command:find_package&gt; is also affected by <b>CMAKE_IGNORE_PATH</b>, but only for <i>Config mode</i> searches. Any <b>&lt;Name&gt;Config.cmake</b> or <b>&lt;name&gt;-config.cmake</b> file found in one of the specified directories will be ignored. In addition, any search <i>prefix</i> found in <b>CMAKE_IGNORE_PATH</b> will be skipped for backward compatibility reasons, but new code should prefer to use <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt; to ignore prefixes instead.</p>
<p>Ignoring search locations can be useful in cross-compiling environments where some system directories contain incompatible but possibly linkable libraries. For example, on cross-compiled cluster environments, this allows a user to ignore directories containing libraries meant for the front-end machine.</p>
<p>By default, <b>CMAKE_IGNORE_PATH</b> is empty. It is intended to be set by the project or the end user.</p>
<p>See also the following variables:</p> <ul> <li><b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt;</li> <li><b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_LIBRARY_PATH</b> &lt;#variable:CMAKE_LIBRARY_PATH&gt;</li> <li><b>CMAKE_INCLUDE_PATH</b> &lt;#variable:CMAKE_INCLUDE_PATH&gt;</li> <li><b>CMAKE_PROGRAM_PATH</b> &lt;#variable:CMAKE_PROGRAM_PATH&gt;</li>
</ul><h3>CMAKE_IGNORE_PREFIX_PATH</h3>
<p>Added in version 3.23.</p>

<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of search <i>prefixes</i> to be ignored by the <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_file()</b> &lt;#command:find_file&gt;, and <b>find_path()</b> &lt;#command:find_path&gt; commands. The prefixes are also ignored by the <i>Config mode</i> of the <b>find_package()</b> &lt;#command:find_package&gt; command (<i>Module mode</i> is unaffected). To ignore specific directories instead, see <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;.</p>
<p>Ignoring search locations can be useful in cross-compiling environments where some system directories contain incompatible but possibly linkable libraries. For example, on cross-compiled cluster environments, this allows a user to ignore directories containing libraries meant for the front-end machine.</p>
<p>By default, <b>CMAKE_IGNORE_PREFIX_PATH</b> is empty. It is intended to be set by the project or the end user.</p>
<p>See also the following variables:</p> <ul> <li><b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;</li> <li><b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt;</li> <li><b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_LIBRARY_PATH</b> &lt;#variable:CMAKE_LIBRARY_PATH&gt;</li> <li><b>CMAKE_INCLUDE_PATH</b> &lt;#variable:CMAKE_INCLUDE_PATH&gt;</li> <li><b>CMAKE_PROGRAM_PATH</b> &lt;#variable:CMAKE_PROGRAM_PATH&gt;</li>
</ul><h3>CMAKE_INCLUDE_DIRECTORIES_BEFORE</h3>
<p>Whether to append or prepend directories by default in <b>include_directories()</b> &lt;#command:include_directories&gt;.</p>
<p>This variable affects the default behavior of the <b>include_directories()</b> &lt;#command:include_directories&gt; command. Setting this variable to <b>ON</b> is equivalent to using the <b>BEFORE</b> option in all uses of that command.</p> <h3>CMAKE_INCLUDE_DIRECTORIES_PROJECT_BEFORE</h3>
<p>Whether to force prepending of project include directories.</p>
<p>This variable affects the order of include directories generated in compiler command lines. If set to <b>ON</b>, it causes the <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt; and the <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt; to appear first.</p> <h3>CMAKE_INCLUDE_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for the <b>find_file()</b> &lt;#command:find_file&gt; and <b>find_path()</b> &lt;#command:find_path&gt; commands. By default it is empty, it is intended to be set by the project.</p>
<p>There is also an environment variable <b>CMAKE_INCLUDE_PATH</b> &lt;#envvar:CMAKE_INCLUDE_PATH&gt;, which is used as an additional list of search directories.</p>
<p>See also <b>CMAKE_SYSTEM_INCLUDE_PATH</b> &lt;#variable:CMAKE_SYSTEM_INCLUDE_PATH&gt; and <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;.</p> <h3>CMAKE_INSTALL_DEFAULT_COMPONENT_NAME</h3>
<p>Default component used in <b>install()</b> &lt;#command:install&gt; commands.</p>
<p>If an <b>install()</b> &lt;#command:install&gt; command is used without the <b>COMPONENT</b> argument, these files will be grouped into a default component. The name of this default install component will be taken from this variable. It defaults to <b>Unspecified</b>.</p> <h3>CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS</h3>
<p>Added in version 3.11.</p>

<p>Default permissions for directories created implicitly during installation of files by <b>install()</b> &lt;#command:install&gt; and <b>file(INSTALL)</b> &lt;#install&gt;.</p>
<p>If <b>make install</b> is invoked and directories are implicitly created they get permissions set by <b>CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS</b> variable or platform specific default permissions if the variable is not set.</p>
<p>Implicitly created directories are created if they are not explicitly installed by <b>install()</b> &lt;#command:install&gt; command but are needed to install a file on a certain path. Example of such locations are directories created due to the setting of <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;.</p>
<p>Expected content of the <b>CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS</b> variable is a list of permissions that can be used by <b>install()</b> &lt;#command:install&gt; command <b>PERMISSIONS</b> section.</p>
<p>Example usage:</p> 
<pre>set(CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS
     OWNER_READ
     OWNER_WRITE
     OWNER_EXECUTE
     GROUP_READ
   )
</pre>
<h3>CMAKE_INSTALL_EXPORTS_AS_PACKAGE_INFO</h3>
<p>Added in version 4.3.</p>

<p><b>Note:</b></p> <p>This variable is meaningful only when experimental support has been enabled by the <b>CMAKE_EXPERIMENTAL_FIXME</b> gate.</p><p>A list of directives instructing CMake to install Common Package Specification package information when exported target information is installed via <b>install(EXPORT)</b> &lt;#export&gt;. The value is treated as a list, with each directive having the form:</p> 
<pre>&lt;export-name&gt;:&lt;package-name&gt;[/[l][a&lt;appendix-name&gt;][/&lt;destination&gt;]]
</pre>
<p>Slashes are used to separate different components of the directive.</p>
<p>Note that this feature is intended for package distributors, and should <b>only</b> be used when editing a project's CMake script is not feasible. Developers should use <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt; directly.</p>
<p>Additionally, because <b>CMAKE_INSTALL_EXPORTS_AS_PACKAGE_INFO</b> functions by emulating a call to <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt;, using it with a project that is already calling <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt; directly may result in conflicting installation directives, which will usually cause the project's configure step to fail.</p>
<p>The meaning of the values is as follows:</p> <dl> 
<dt><b><b>&lt;export-name&gt;</b></b></dt> 
<dd>Name of the export for which package information should be installed.</dd> 
<dt><b><b>&lt;package-name&gt;</b></b></dt> 
<dd>Name of the package for which to generate package information. This is also the name that users would use in a <b>find_package()</b> &lt;#command:find_package&gt; call.</dd> 
<dt><b><b>l</b></b></dt> 
<dd>Optional. Specifies that the name of the package information file on disk should be lower case. See the <b>LOWER_CASE_FILE</b> option of <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt;.</dd> 
<dt><b><b>a&lt;appendix-name&gt;</b></b></dt> 
<dd>Optional. Specifies that an appendix <b>&lt;appendix-name&gt;</b> should be created rather than a root package description. See the <b>APPENDIX</b> option of <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt;. Note that additional information (see below) cannot be added to appendices.</dd> 
<dt><b><b>&lt;destination&gt;</b></b></dt> 
<dd>Optional. Specifies the destination to which the package information file should be installed. See the <b>DESTINATION</b> option of <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt;. Note that the default is a platform-specific location that is appropriate for Common Package Specification files in most instances, <i>not</i> the <b>DESTINATION</b> of the <b>install(EXPORT)</b> &lt;#export&gt; which the directive matched.</dd>
</dl><p>For non-appendices, CMake will also infer additional information from several CMake variables of the form <b>&lt;export-name&gt;_EXPORT_PACKAGE_INFO_&lt;var&gt;</b>. The values of these are first processed as if by <b>string(CONFIGURE)</b> &lt;#configure&gt; with the <b>@ONLY</b> option. These are optional, and their effect is equivalent to passing their value to the <b>&lt;var&gt;</b> option of the <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt; command.</p>
<p>The additional variables are:</p> <ul> <li><b>&lt;export-name&gt;_EXPORT_PACKAGE_INFO_VERSION</b></li> <li><b>&lt;export-name&gt;_EXPORT_PACKAGE_INFO_COMPAT_VERSION</b></li> <li><b>&lt;export-name&gt;_EXPORT_PACKAGE_INFO_VERSION_SCHEMA</b></li> <li><b>&lt;export-name&gt;_EXPORT_PACKAGE_INFO_LICENSE</b></li> <li><b>&lt;export-name&gt;_EXPORT_PACKAGE_INFO_DEFAULT_LICENSE</b></li> <li><b>&lt;export-name&gt;_EXPORT_PACKAGE_INFO_DEFAULT_CONFIGURATIONS</b></li>
</ul>
<p>Ideally, the version should be set to <b>@PROJECT_VERSION@</b>. However, some projects may not use the <b>VERSION</b> option of the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>Example</h3>
<p>Consider the following (simplified) project:</p> 
<pre>project(Example VERSION 1.2.3 SPDX_LICENSE &quot;BSD-3-Clause&quot;)
add_library(foo ...)
add_library(bar ...)
install(TARGETS foo EXPORT required-targets)
install(TARGETS bar EXPORT optional-targets)
install(EXPORT required-targets FILE example-targets.cmake ...)
install(EXPORT optional-targets FILE example-optional-targets.cmake ...)
</pre>
<p>In this example, let <b>example-targets.cmake</b> be a file which is always installed, and <b>example-optional-targets.cmake</b> be a file which is optionally installed (e.g. is distributed as part of a separate package which depends on the 'base' package).</p>
<p>Now, imagine we are a distributor that wants to make Common Package Specification package information files available to our users, but we do not want to modify the project's build files. We can do this by passing the following arguments to CMake:</p> 
<pre>-DCMAKE_EXPERIMENTAL_FIXME=&lt;elided&gt;
-DCMAKE_INSTALL_EXPORTS_AS_PACKAGE_INFO=\
  required-targets:Example/l;\
  optional-targets:Example/laoptional
-Drequired-targets_EXPORT_PACKAGE_INFO_VERSION=@Example_VERSION@
-Drequired-targets_EXPORT_PACKAGE_INFO_LICENSE=@Example_SPDX_LICENSE@
</pre>
<p>(Whitespace and line continuation characters, added for readability, should be removed in real usage. Arguments may need to be quoted to prevent being reinterpreted by the command shell.)</p>
<p>This will cause CMake to also create and install the files <b>example.cps</b> and <b>example-optional.cps</b> which describe the <b>Example</b> package. We could also specify the version and license information using substitutions provided by the package build system (e.g. rpm, dpkg) if the project does not provide this information via the <b>project()</b> &lt;#command:project&gt; command.</p> <h3>CMAKE_INSTALL_MESSAGE</h3>
<p>Added in version 3.1.</p>

<p>Specify verbosity of installation script code generated by the <b>install()</b> &lt;#command:install&gt; command (using the <b>file(INSTALL)</b> &lt;#install&gt; command). For paths that are newly installed or updated, installation may print lines like:</p> 
<pre>-- Installing: /some/destination/path
</pre>
<p>For paths that are already up to date, installation may print lines like:</p> 
<pre>-- Up-to-date: /some/destination/path
</pre>
<p>The <b>CMAKE_INSTALL_MESSAGE</b> variable may be set to control which messages are printed:</p> <dl> 
<dt><b><b>ALWAYS</b></b></dt> 
<dd>Print both <b>Installing</b> and <b>Up-to-date</b> messages.</dd> 
<dt><b><b>LAZY</b></b></dt> 
<dd>Print <b>Installing</b> but not <b>Up-to-date</b> messages.</dd> 
<dt><b><b>NEVER</b></b></dt> 
<dd>Print neither <b>Installing</b> nor <b>Up-to-date</b> messages.</dd>
</dl><p>Other values have undefined behavior and may not be diagnosed.</p>
<p>If this variable is not set, the default behavior is <b>ALWAYS</b>.</p> <h3>CMAKE_INSTALL_PREFIX</h3>
<p>Install directory used by <b>install()</b> &lt;#command:install&gt;.</p>
<p>If <b>make install</b> is invoked or <b>INSTALL</b> is built, this directory is prepended onto all install directories.</p>
<p>This variable defaults as follows:</p> <ul> <li>Added in version 3.29: If the <b>CMAKE_INSTALL_PREFIX</b> &lt;#envvar:CMAKE_INSTALL_PREFIX&gt; environment variable is set, its value is used as default for this variable.  </li> <li><b>c:/Program Files/${PROJECT_NAME}</b> on Windows.</li> <li><b>/usr/local</b> on UNIX platforms.</li>
</ul><p>See <b>CMAKE_INSTALL_PREFIX_INITIALIZED_TO_DEFAULT</b> &lt;#variable:CMAKE_INSTALL_PREFIX_INITIALIZED_TO_DEFAULT&gt; for how a project might choose its own default.</p>
<p>On UNIX one can use the <b>DESTDIR</b> mechanism in order to relocate the whole installation to a staging area. See the <b>DESTDIR</b> &lt;#envvar:DESTDIR&gt; environment variable for more information.</p>
<p>The installation prefix is also added to <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt; so that <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_path()</b> &lt;#command:find_path&gt;, and <b>find_file()</b> &lt;#command:find_file&gt; will search the prefix for other software. This behavior can be disabled by setting the <b>CMAKE_FIND_NO_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_NO_INSTALL_PREFIX&gt; to <b>TRUE</b> before the first <b>project()</b> &lt;#command:project&gt; invocation.</p>
<p><b>Note:</b></p> <p>Use the <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt; module to provide GNU-style options for the layout of directories within the installation.</p><p>The <b>CMAKE_INSTALL_PREFIX</b> may be defined when configuring a build tree to set its installation prefix. Or, when using the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command-line tool's <b>--install</b> &lt;#cmdoption-cmake-install&gt; mode, one may specify a different prefix using the <b>--prefix</b> &lt;#cmdoption-cmake--install-0&gt; option:</p> 
<pre>cmake --install . --prefix /my/install/prefix
</pre>
<p><b>Note:</b></p> <p>When the project is using the <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt; module, there are some special cases &lt;#gnuinstalldirs-special-cases&gt; that are evaluated based on the value of the <b>CMAKE_INSTALL_PREFIX</b> variable during the configuration phase. The results persist even if an alternative <b>--prefix</b> &lt;#cmdoption-cmake--install-0&gt; option is used during installation.</p><h3>See Also</h3> <ul> <li>The <b>--install-prefix</b> &lt;#cmdoption-cmake-install-prefix&gt; option.</li> <li>The <b>$&lt;INSTALL_PREFIX&gt;</b> &lt;#genex:INSTALL_PREFIX&gt; generator expression.</li> <li>The installDir &lt;#cmakepresets-installdir&gt; field in CMake configure presets.</li> <li>The <b>CPACK_PACKAGING_INSTALL_PREFIX</b> &lt;#variable:CPACK_PACKAGING_INSTALL_PREFIX&gt; variable.</li>
</ul><h3>CMAKE_INSTALL_PREFIX_INITIALIZED_TO_DEFAULT</h3>
<p>Added in version 3.7.1.</p>

<p>CMake sets this variable to a <b>TRUE</b> value when the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; has just been initialized to its default value, typically on the first run of CMake within a new build tree and the <b>CMAKE_INSTALL_PREFIX</b> &lt;#envvar:CMAKE_INSTALL_PREFIX&gt; environment variable is not set on the first run of CMake. This can be used by project code to change the default without overriding a user-provided value:</p> 
<pre>if(CMAKE_INSTALL_PREFIX_INITIALIZED_TO_DEFAULT)
  set_property(CACHE CMAKE_INSTALL_PREFIX PROPERTY VALUE &quot;/my/default&quot;)
endif()
</pre>
<h3>CMAKE_INTERMEDIATE_DIR_STRATEGY</h3>
<p>Added in version 4.2.</p>

<p><b>CMAKE_INTERMEDIATE_DIR_STRATEGY</b> is a string cache variable specifying the strategy to use for target intermediate directories and their contents. The supported values are:</p> <ul> <li><b>FULL</b>: Intermediate directories are named based on a <b>&lt;TARGET_NAME&gt;.dir</b> pattern (with some slight deviations and sanitizations applied in various places). Object file names are based on the filename of the source file being compiled or, if set, its <b>OBJECT_NAME</b> &lt;#prop_sf:OBJECT_NAME&gt; property.</li> <li><b>SHORT</b>: Intermediate directories are named from the hash of the target name and the build directory location. Object file names are based on hashes of the source file name to reduce path lengths. This may help with projects that generate long paths in the build directory to support building in directories other than those near a root path.</li>
</ul><p>When unset or the named strategy is not supported, the <b>FULL</b> strategy is used.</p>
<p><b>Note:</b></p> <p>This only works as a cache variable, not a locally-scoped variable.</p><p>This is supported by the following generators:</p> <ul> <li>Ninja Generators &lt;#ninja-generators&gt;</li> <li>Makefile Generators &lt;#makefile-generators&gt;</li> <li>Visual Studio Generators &lt;#visual-studio-generators&gt;</li>
</ul><p><b>Note:</b></p> <p>Not all generators support all strategies and paths may differ between generators.</p><h3>CMAKE_KATE_FILES_MODE</h3>
<p>Added in version 3.27.</p>

<p>This cache variable is used by the Kate project generator and controls to what mode the <b>files</b> entry in the project file will be set. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>Possible values are <b>AUTO</b>, <b>SVN</b>, <b>GIT</b>, <b>HG</b>, <b>FOSSIL</b> and <b>LIST</b>.</p>
<p>When set to <b>LIST</b>, CMake will put the list of source files known to CMake in the project file. When set to <b>SVN</b>, <b>GIT</b>, <b>HG</b> or <b>FOSSIL</b>, CMake will set the generated project accordingly to Subversion, git, Mercurial or Fossil, and Kate will then use the respective command line tool to retrieve the list of files in the project. When unset or set to <b>AUTO</b>, CMake will try to detect whether the source directory is part of a git or svn checkout or not, and put the respective entry into the project file.</p> <h3>CMAKE_KATE_MAKE_ARGUMENTS</h3>
<p>Added in version 3.0.</p>

<p>This cache variable is used by the Kate project generator. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>This variable holds arguments which are used when Kate invokes the make tool. By default it is initialized to hold flags to enable parallel builds (using -j typically).</p> <h3>CMAKE_LIBRARY_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for the <b>find_library()</b> &lt;#command:find_library&gt; command. By default it is empty, it is intended to be set by the project.</p>
<p>There is also an environment variable <b>CMAKE_LIBRARY_PATH</b> &lt;#envvar:CMAKE_LIBRARY_PATH&gt;, which is used as an additional list of search directories.</p>
<p>See also <b>CMAKE_SYSTEM_LIBRARY_PATH</b> &lt;#variable:CMAKE_SYSTEM_LIBRARY_PATH&gt; and <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;.</p> <h3>CMAKE_LINK_DIRECTORIES_BEFORE</h3>
<p>Added in version 3.13.</p>

<p>Whether to append or prepend directories by default in <b>link_directories()</b> &lt;#command:link_directories&gt;.</p>
<p>This variable affects the default behavior of the <b>link_directories()</b> &lt;#command:link_directories&gt; command. Setting this variable to <b>ON</b> is equivalent to using the <b>BEFORE</b> option in all uses of that command.</p> <h3>CMAKE_LINK_LIBRARIES_ONLY_TARGETS</h3>
<p>Added in version 3.23.</p>

<p>Set this variable to initialize the <b>LINK_LIBRARIES_ONLY_TARGETS</b> &lt;#prop_tgt:LINK_LIBRARIES_ONLY_TARGETS&gt; property of non-imported targets when they are created. Setting it to true enables an additional check that all items named by <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; that can be target names are actually names of existing targets. See the target property documentation for details.</p> <h3>CMAKE_MAXIMUM_RECURSION_DEPTH</h3>
<p>Added in version 3.14.</p>

<p>Maximum recursion depth for CMake scripts. It is intended to be set on the command line with <b>-DCMAKE_MAXIMUM_RECURSION_DEPTH=&lt;x&gt;</b>, or within <b>CMakeLists.txt</b> by projects that require a large recursion depth. Projects that set this variable should provide the user with a way to override it. For example:</p> 
<pre># About to perform deeply recursive actions
if(NOT CMAKE_MAXIMUM_RECURSION_DEPTH)
  set(CMAKE_MAXIMUM_RECURSION_DEPTH 2000)
endif()
</pre>
<p>If it is not set, or is set to a non-integer value, a sensible default limit is used. If the recursion limit is reached, the script terminates immediately with a fatal error.</p>
<p>Calling any of the following commands increases the recursion depth:</p> <ul> <li><b>include()</b> &lt;#command:include&gt;</li> <li><b>find_package()</b> &lt;#command:find_package&gt;</li> <li><b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt;</li> <li><b>try_compile()</b> &lt;#command:try_compile&gt;</li> <li><b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt;</li> <li><b>ctest_run_script()</b> &lt;#command:ctest_run_script&gt; (unless <b>NEW_PROCESS</b> is specified)</li> <li>User-defined <b>function()</b> &lt;#command:function&gt;'s and <b>macro()</b> &lt;#command:macro&gt;'s (note that <b>function()</b> &lt;#command:function&gt; and <b>macro()</b> &lt;#command:macro&gt; themselves don't increase recursion depth)</li> <li>Reading or writing variables that are being watched by a <b>variable_watch()</b> &lt;#command:variable_watch&gt;</li>
</ul><p>See also the <b>CMAKE_MAXIMUM_RECURSION_DEPTH</b> &lt;#envvar:CMAKE_MAXIMUM_RECURSION_DEPTH&gt; environment variable.</p> <h3>CMAKE_MESSAGE_CONTEXT</h3>
<p>Added in version 3.17.</p>

<p>When enabled by the <b>cmake --log-context</b> &lt;#cmdoption-cmake-log-context&gt; command line option or the <b>CMAKE_MESSAGE_CONTEXT_SHOW</b> &lt;#variable:CMAKE_MESSAGE_CONTEXT_SHOW&gt; variable, the <b>message()</b> &lt;#command:message&gt; command converts the <b>CMAKE_MESSAGE_CONTEXT</b> list into a dot-separated string surrounded by square brackets and prepends it to each line for messages of log levels <b>NOTICE</b> and below.</p>
<p>For logging contexts to work effectively, projects should generally <b>APPEND</b> and <b>POP_BACK</b> an item to the current value of <b>CMAKE_MESSAGE_CONTEXT</b> rather than replace it. Projects should not assume the message context at the top of the source tree is empty, as there are scenarios where the context might have already been set (e.g. hierarchical projects).</p>
<p><b>Warning:</b></p> <p>Valid context names are restricted to anything that could be used as a CMake variable name. All names that begin with an underscore or the string <b>cmake_</b> are also reserved for use by CMake and should not be used by projects.</p><p>Example:</p> 
<pre>function(bar)
  list(APPEND CMAKE_MESSAGE_CONTEXT &quot;bar&quot;)
  message(VERBOSE &quot;bar VERBOSE message&quot;)
endfunction()
function(baz)
  list(APPEND CMAKE_MESSAGE_CONTEXT &quot;baz&quot;)
  message(DEBUG &quot;baz DEBUG message&quot;)
endfunction()
function(foo)
  list(APPEND CMAKE_MESSAGE_CONTEXT &quot;foo&quot;)
  bar()
  message(TRACE &quot;foo TRACE message&quot;)
  baz()
endfunction()
list(APPEND CMAKE_MESSAGE_CONTEXT &quot;top&quot;)
message(VERBOSE &quot;Before `foo`&quot;)
foo()
message(VERBOSE &quot;After `foo`&quot;)
list(POP_BACK CMAKE_MESSAGE_CONTEXT)
</pre>
<p>Which results in the following output:</p> 
<pre>-- [top] Before `foo`
-- [top.foo.bar] bar VERBOSE message
-- [top.foo] foo TRACE message
-- [top.foo.baz] baz DEBUG message
-- [top] After `foo`
</pre>
<h3>CMAKE_MESSAGE_CONTEXT_SHOW</h3>
<p>Added in version 3.17.</p>

<p>Setting this variable to true enables showing a context with each line logged by the <b>message()</b> &lt;#command:message&gt; command (see <b>CMAKE_MESSAGE_CONTEXT</b> &lt;#variable:CMAKE_MESSAGE_CONTEXT&gt; for how the context itself is specified).</p>
<p>This variable is an alternative to providing the <b>--log-context</b> option on the <b>cmake</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command line. Whereas the command line option will apply only to that one CMake run, setting <b>CMAKE_MESSAGE_CONTEXT_SHOW</b> to true as a cache variable will ensure that subsequent CMake runs will continue to show the message context.</p>
<p>Projects should not set <b>CMAKE_MESSAGE_CONTEXT_SHOW</b>. It is intended for users so that they may control whether or not to include context with messages.</p> <h3>CMAKE_MESSAGE_INDENT</h3>
<p>Added in version 3.16.</p>

<p>The <b>message()</b> &lt;#command:message&gt; command joins the strings from this list and for log levels of <b>NOTICE</b> and below, it prepends the resultant string to each line of the message.</p>
<p>Example:</p> 
<pre>list(APPEND listVar one two three)
message(VERBOSE [[Collected items in the &quot;listVar&quot;:]])
list(APPEND CMAKE_MESSAGE_INDENT &quot;  &quot;)
foreach(item IN LISTS listVar)
  message(VERBOSE ${item})
endforeach()
list(POP_BACK CMAKE_MESSAGE_INDENT)
message(VERBOSE &quot;No more indent&quot;)
</pre>
<p>Which results in the following output:</p> 
<pre>-- Collected items in the &quot;listVar&quot;:
--   one
--   two
--   three
-- No more indent
</pre>
<h3>CMAKE_MESSAGE_LOG_LEVEL</h3>
<p>Added in version 3.17.</p>

<p>When set, this variable specifies the logging level used by the <b>message()</b> &lt;#command:message&gt; command. Valid values are the same as those for the <b>--log-level</b> &lt;#cmdoption-cmake-log-level&gt; command line option of the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; program. If this variable is set and the <b>--log-level</b> &lt;#cmdoption-cmake-log-level&gt; command line option is given, the command line option takes precedence.</p>
<p>The main advantage to using this variable is to make a log level persist between CMake runs. Setting it as a cache variable will ensure that subsequent CMake runs will continue to use the chosen log level.</p>
<p>Projects should not set this variable, it is intended for users so that they may control the log level according to their own needs.</p>
<p>Added in version 3.25: See the <b>cmake_language()</b> &lt;#command:cmake_language&gt; cmake_language &lt;#query-message-log-level&gt; command for a way to query the current message logging level.</p>
 <h3>CMAKE_MFC_FLAG</h3>
<p>Use the MFC library for an executable or dll.</p>
<p>Enables the use of the Microsoft Foundation Classes (MFC). It should be set to <b>1</b> for the static MFC library, and <b>2</b> for the shared MFC library. This is used in Visual Studio project files.</p>
<p>Contents of <b>CMAKE_MFC_FLAG</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p> <h3>Examples</h3>
<p>Usage example:</p> 
<pre>set(CMAKE_MFC_FLAG 2)
add_executable(CMakeSetup WIN32 ${SRCS})
# Visual Studio generators add this flag automatically based on the
# CMAKE_MFC_FLAG value, but generators matching &quot;Make&quot; require it:
target_compile_definitions(CMakeSetup PRIVATE _AFXDLL)
</pre>
<h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>FindMFC</b> &lt;#module:FindMFC&gt; module to check whether MFC is installed and available.</dd>
</dl><h3>CMAKE_MODULE_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories, represented using forward slashes, specifying a search path for CMake modules to be loaded by the <b>include()</b> &lt;#command:include&gt; or <b>find_package()</b> &lt;#command:find_package&gt; commands before checking the default modules that come with CMake. By default it is empty. It is intended to be set by the project.</p>
<p>It's fairly common for a project to have a directory containing various <b>*.cmake</b> files to assist in development. Adding the directory to the <b>CMAKE_MODULE_PATH</b> simplifies loading them. For example, a project's top-level <b>CMakeLists.txt</b> file may contain:</p> 
<pre>list(APPEND CMAKE_MODULE_PATH &quot;${CMAKE_CURRENT_SOURCE_DIR}/cmake&quot;)
include(Foo) # Loads ${CMAKE_CURRENT_SOURCE_DIR}/cmake/Foo.cmake
find_package(Bar) # Loads ${CMAKE_CURRENT_SOURCE_DIR}/cmake/FindBar.cmake
</pre>
<h3>CMAKE_PKG_CONFIG_DISABLE_UNINSTALLED</h3>
<p>Added in version 4.0.</p>

<p>Enable / Disable the default &quot;uninstalled&quot; search behavior of the <b>cmake_pkg_config()</b> &lt;#command:cmake_pkg_config&gt; command. When this variable is false, package files with an &quot;-uninstalled&quot; suffix have higher priority than exact package name matches.</p> <h3>CMAKE_PKG_CONFIG_PC_LIB_DIRS</h3>
<p>Added in version 4.0.</p>

<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of primary paths which the <b>cmake_pkg_config()</b> &lt;#command:cmake_pkg_config&gt; command will search for package files by default. Also used to derive the <b>pc_path</b> package variable.</p> <h3>CMAKE_PKG_CONFIG_PC_PATH</h3>
<p>Added in version 4.0.</p>

<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of supplementary paths which the <b>cmake_pkg_config()</b> &lt;#command:cmake_pkg_config&gt; command will search for package files by default. Also used to derive the <b>pc_path</b> package variable.</p> <h3>CMAKE_PKG_CONFIG_SYSROOT_DIR</h3>
<p>Added in version 4.0.</p>

<p>Path prepended to <b>-I</b> include directories and <b>-L</b> library directories extracted by the <b>cmake_pkg_config()</b> &lt;#command:cmake_pkg_config&gt; command by default. Also used to derive the <b>pc_sysrootdir</b> package variable.</p> <h3>CMAKE_PKG_CONFIG_TOP_BUILD_DIR</h3>
<p>Added in version 4.0.</p>

<p>Path used to derive the <b>pc_top_builddir</b> package variable by the <b>cmake_pkg_config()</b> &lt;#command:cmake_pkg_config&gt; command by default.</p> <h3>CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;</h3>
<p>Default for CMake Policy <b>CMP&lt;NNNN&gt;</b> when it is otherwise left unset.</p>
<p>Commands <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; and <b>cmake_policy(VERSION)</b> &lt;#version&gt; by default leave policies introduced after the given version unset. Set <b>CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;</b> to <b>OLD</b> or <b>NEW</b> to specify the default for policy <b>CMP&lt;NNNN&gt;</b>, where <b>&lt;NNNN&gt;</b> is the policy number.</p>
<p>This variable should not be set by a project in CMake code as a way to set its own policies; use <b>cmake_policy(SET)</b> &lt;#set&gt; instead. This variable is meant to externally set policies for which a project has not itself been updated:</p> <ul> <li>Users running CMake may set this variable in the cache (e.g. <b>-DCMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;=&lt;OLD|NEW&gt;</b>). Set it to <b>OLD</b> to quiet a policy warning while using old behavior or to <b>NEW</b> to try building the project with new behavior.</li> <li>Projects may set this variable before a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; that adds a third-party project in order to set its policies without modifying third-party code.</li>
</ul><p>See <b>CMAKE_POLICY_VERSION_MINIMUM</b> &lt;#variable:CMAKE_POLICY_VERSION_MINIMUM&gt; set policies to <b>NEW</b> based on the version of CMake that introduced them.</p> <h3>CMAKE_POLICY_VERSION_MINIMUM</h3>
<p>Added in version 4.0.</p>

<p>Specify a minimum Policy Version &lt;#policy-version&gt; for a project without modifying its calls to <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; and <b>cmake_policy(VERSION)</b> &lt;#version&gt;.</p>
<p>This variable should not be set by a project in CMake code as a way to set its own policy version. Use <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; and/or <b>cmake_policy(VERSION)</b> &lt;#version&gt; for that. This variable is meant to externally set policies for which a project has not itself been updated:</p> <ul> <li>Users running CMake may set this variable in the cache, e.g., <b>-DCMAKE_POLICY_VERSION_MINIMUM=3.5</b>, to try configuring a project that has not been updated to set at least that policy version itself. <p>Alternatively, users may set the <b>CMAKE_POLICY_VERSION_MINIMUM</b> &lt;#envvar:CMAKE_POLICY_VERSION_MINIMUM&gt; environment variable to initialize the cache entry in new build trees automatically.</p> </li> <li>Projects may set this variable before a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; that adds a third-party project in order to set its policy version without modifying third-party code.</li>
</ul><p>See <b>CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;</b> &lt;#variable:CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;&gt; to set individual policies.</p> <h3>CMAKE_POLICY_WARNING_CMP&lt;NNNN&gt;</h3>
<p>Explicitly enable or disable the warning when CMake Policy <b>CMP&lt;NNNN&gt;</b> has not been set explicitly by <b>cmake_policy()</b> &lt;#command:cmake_policy&gt; or implicitly by <b>cmake_minimum_required()</b> &lt;#command:cmake_minimum_required&gt;. This is meaningful only for the policies that do not warn by default:</p> <ul> <li><b>CMAKE_POLICY_WARNING_CMP0025</b> controlled the warning for policy <b>CMP0025</b> &lt;#policy:CMP0025&gt; in CMake versions before 4.0.</li> <li><b>CMAKE_POLICY_WARNING_CMP0047</b> controlled the warning for policy <b>CMP0047</b> &lt;#policy:CMP0047&gt; in CMake versions before 4.0.</li> <li><b>CMAKE_POLICY_WARNING_CMP0056</b> controlled the warning for policy <b>CMP0056</b> &lt;#policy:CMP0056&gt; in CMake versions before 4.0.</li> <li><b>CMAKE_POLICY_WARNING_CMP0060</b> controlled the warning for policy <b>CMP0060</b> &lt;#policy:CMP0060&gt; in CMake versions before 4.0.</li> <li><b>CMAKE_POLICY_WARNING_CMP0065</b> controlled the warning for policy <b>CMP0065</b> &lt;#policy:CMP0065&gt; in CMake versions before 4.0.</li> <li><b>CMAKE_POLICY_WARNING_CMP0066</b> controls the warning for policy <b>CMP0066</b> &lt;#policy:CMP0066&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0067</b> controls the warning for policy <b>CMP0067</b> &lt;#policy:CMP0067&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0082</b> controls the warning for policy <b>CMP0082</b> &lt;#policy:CMP0082&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0089</b> controls the warning for policy <b>CMP0089</b> &lt;#policy:CMP0089&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0102</b> controls the warning for policy <b>CMP0102</b> &lt;#policy:CMP0102&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0112</b> controls the warning for policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0116</b> controls the warning for policy <b>CMP0116</b> &lt;#policy:CMP0116&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0126</b> controls the warning for policy <b>CMP0126</b> &lt;#policy:CMP0126&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0128</b> controls the warning for policy <b>CMP0128</b> &lt;#policy:CMP0128&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0129</b> controls the warning for policy <b>CMP0129</b> &lt;#policy:CMP0129&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0133</b> controls the warning for policy <b>CMP0133</b> &lt;#policy:CMP0133&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0172</b> controls the warning for policy <b>CMP0172</b> &lt;#policy:CMP0172&gt;.</li> <li><b>CMAKE_POLICY_WARNING_CMP0206</b> controls the warning for policy <b>CMP0206</b> &lt;#policy:CMP0206&gt;.</li>
</ul><p>This variable should not be set by a project in CMake code. Project developers running CMake may set this variable in their cache to enable the warning (e.g. <b>-DCMAKE_POLICY_WARNING_CMP&lt;NNNN&gt;=ON</b>). Alternatively, running <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; with the <b>--debug-output</b> &lt;#cmdoption-cmake-debug-output&gt;, <b>--trace</b> &lt;#cmdoption-cmake-trace&gt;, or <b>--trace-expand</b> &lt;#cmdoption-cmake-trace-expand&gt; option will also enable the warning.</p> <h3>CMAKE_PREFIX_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying installation <i>prefixes</i> to be searched by the <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_file()</b> &lt;#command:find_file&gt;, and <b>find_path()</b> &lt;#command:find_path&gt; commands. Each command will add appropriate subdirectories (like <b>bin</b>, <b>lib</b>, or <b>include</b>) as specified in its own documentation.</p>
<p>By default this is empty. It is intended to be set by the project.</p>
<p>There is also an environment variable <b>CMAKE_PREFIX_PATH</b> &lt;#envvar:CMAKE_PREFIX_PATH&gt;, which is used as an additional list of search prefixes.</p>
<p>See also <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;, <b>CMAKE_INCLUDE_PATH</b> &lt;#variable:CMAKE_INCLUDE_PATH&gt;, <b>CMAKE_LIBRARY_PATH</b> &lt;#variable:CMAKE_LIBRARY_PATH&gt;, <b>CMAKE_PROGRAM_PATH</b> &lt;#variable:CMAKE_PROGRAM_PATH&gt;, and <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;.</p> <h3>CMAKE_PROGRAM_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for the <b>find_program()</b> &lt;#command:find_program&gt; command. By default it is empty, it is intended to be set by the project.</p>
<p>There is also an environment variable <b>CMAKE_PROGRAM_PATH</b> &lt;#envvar:CMAKE_PROGRAM_PATH&gt;, which is used as an additional list of search directories.</p>
<p>See also <b>CMAKE_SYSTEM_PROGRAM_PATH</b> &lt;#variable:CMAKE_SYSTEM_PROGRAM_PATH&gt; and <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;.</p> <h3>CMAKE_PROJECT_INCLUDE</h3>
<p>Added in version 3.15.</p>

<p>A CMake language file to be included as the last step of all <b>project()</b> &lt;#command:project&gt; command calls. This is intended for injecting custom code into project builds without modifying their source. See Code Injection &lt;#code-injection&gt; for a more detailed discussion of files potentially included during a <b>project()</b> &lt;#command:project&gt; call.</p>
<p>Added in version 3.29: This variable can be a semicolon-separated list &lt;#cmake-language-lists&gt; of CMake language files to be included sequentially. It can also now refer to module names to be found in <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; or as a builtin CMake module.</p>

<p>See also the <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE&gt;, <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE&gt;, <b>CMAKE_PROJECT_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE_BEFORE&gt;, and <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; variables.</p> <h3>CMAKE_PROJECT_INCLUDE_BEFORE</h3>
<p>Added in version 3.15.</p>

<p>A CMake language file to be included as the first step of all <b>project()</b> &lt;#command:project&gt; command calls. This is intended for injecting custom code into project builds without modifying their source. See Code Injection &lt;#code-injection&gt; for a more detailed discussion of files potentially included during a <b>project()</b> &lt;#command:project&gt; call.</p>
<p>Added in version 3.29: This variable can be a semicolon-separated list &lt;#cmake-language-lists&gt; of CMake language files to be included sequentially. It can also now refer to module names to be found in <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; or as a builtin CMake module.</p>

<p>See also the <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE&gt;, <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE&gt;, <b>CMAKE_PROJECT_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE&gt;, and <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; variables.</p> <h3>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE</h3>
<p>A CMake language file to be included as the last step of any <b>project()</b> &lt;#command:project&gt; command calls that specify <b>&lt;PROJECT-NAME&gt;</b> as the project name. This is intended for injecting custom code into project builds without modifying their source. See Code Injection &lt;#code-injection&gt; for a more detailed discussion of files potentially included during a <b>project()</b> &lt;#command:project&gt; call.</p>
<p>Added in version 3.29: This variable can be a semicolon-separated list &lt;#cmake-language-lists&gt; of CMake language files to be included sequentially. It can also now refer to module names to be found in <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; or as a builtin CMake module.</p>

<p>See also the <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE&gt;, <b>CMAKE_PROJECT_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE&gt;, <b>CMAKE_PROJECT_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE_BEFORE&gt;, and <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; variables.</p> <h3>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE</h3>
<p>Added in version 3.17.</p>

<p>A CMake language file to be included as the first step of any <b>project()</b> &lt;#command:project&gt; command calls that specify <b>&lt;PROJECT-NAME&gt;</b> as the project name. This is intended for injecting custom code into project builds without modifying their source. See Code Injection &lt;#code-injection&gt; for a more detailed discussion of files potentially included during a <b>project()</b> &lt;#command:project&gt; call.</p>
<p>Added in version 3.29: This variable can be a semicolon-separated list &lt;#cmake-language-lists&gt; of CMake language files to be included sequentially. It can also now refer to module names to be found in <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; or as a builtin CMake module.</p>

<p>See also the <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE&gt;, <b>CMAKE_PROJECT_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE&gt;, <b>CMAKE_PROJECT_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE_BEFORE&gt;, and <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; variables.</p> <h3>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</h3>
<p>Added in version 3.24.</p>

<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of CMake language files to include as part of the very first <b>project()</b> &lt;#command:project&gt; call. The files will be included immediately after the toolchain file has been read (if one is specified) and platform variables have been set, but before any languages have been enabled. Therefore, language-specific variables, including things like <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;, might not be set. See Code Injection &lt;#code-injection&gt; for a more detailed discussion of files potentially included during a <b>project()</b> &lt;#command:project&gt; call.</p>
<p>Added in version 3.29: This variable can also now refer to module names to be found in <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; or builtin to CMake.</p>

<p>This variable is intended for specifying files that perform one-time setup for the build. It provides an injection point for things like configuring package managers, adding logic the user shares between projects (e.g. defining their own custom build types), and so on. It is primarily for users to add things specific to their environment, but not for specifying the toolchain details (use <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; for that).</p>
<p>By default, this variable is empty. It is intended to be set by the user.</p>
<p>See also:</p> <ul> <li><b>CMAKE_PROJECT_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE&gt;</li> <li><b>CMAKE_PROJECT_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE_BEFORE&gt;</li> <li><b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE&gt;</li> <li><b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE&gt;</li> <li><b>PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE</b> &lt;#prop_gbl:PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE&gt;</li>
</ul><h3>CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;</h3>
<p>Added in version 3.22.</p>

<p>Variable for making <b>find_package()</b> &lt;#command:find_package&gt; call <b>REQUIRED</b>.</p>
<p>Every non-<b>REQUIRED</b> <b>find_package()</b> &lt;#command:find_package&gt; call in a project can be turned into <b>REQUIRED</b> by setting the variable <b>CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;</b> to <b>TRUE</b>. This can be used to assert assumptions about build environment and to ensure the build will fail early if they do not hold.</p>
<p>Note that setting this variable to true breaks some commonly used patterns. Multiple calls to <b>find_package()</b> &lt;#command:find_package&gt; are sometimes used to obtain a different search order to the default. For example, projects can force checking a known path for a particular package first before searching any of the other default search paths:</p> 
<pre>find_package(something PATHS /some/local/path NO_DEFAULT_PATH)
find_package(something)
</pre>
<p>In the above, the first call looks for the <b>something</b> package in a specific directory. If <b>CMAKE_REQUIRE_FIND_PACKAGE_something</b> is set to true, then this first call must succeed, otherwise a fatal error occurs. The second call never gets a chance to provide a fall-back to using the default search locations.</p>
<p>A similar pattern is used even by some of CMake's own Find modules to search for a config package first:</p> 
<pre>find_package(something CONFIG QUIET)
if(NOT something_FOUND)
  # Fall back to searching using typical Find module logic...
endif()
</pre>
<p>Again, if <b>CMAKE_REQUIRE_FIND_PACKAGE_something</b> is true, the first call must succeed. It effectively means a config package must be found for the dependency, and the Find module logic is never used.</p>
<p>See also the <b>CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;&gt; variable.</p> <h3>CMAKE_SKIP_INSTALL_ALL_DEPENDENCY</h3>
<p>Don't make the <b>install</b> target depend on the <b>all</b> target.</p>
<p>By default, the <b>install</b> target depends on the <b>all</b> target. This has the effect, that when <b>make install</b> is invoked or <b>INSTALL</b> is built, first the <b>all</b> target is built, then the installation starts. If <b>CMAKE_SKIP_INSTALL_ALL_DEPENDENCY</b> is set to <b>TRUE</b>, this dependency is not created, so the installation process will start immediately, independent from whether the project has been completely built or not.</p>
<p>See also <b>CMAKE_SKIP_TEST_ALL_DEPENDENCY</b> &lt;#variable:CMAKE_SKIP_TEST_ALL_DEPENDENCY&gt;.</p> <h3>CMAKE_SKIP_TEST_ALL_DEPENDENCY</h3>
<p>Added in version 3.29.</p>

<p>Control whether the <b>test</b> target depends on the <b>all</b> target.</p>
<p>If this variable is not defined, or is set to <b>TRUE</b>, then the <b>test</b> (or <b>RUN_TESTS</b>) target does not depend on the <b>all</b> (or <b>ALL_BUILD</b>) target. When the <b>test</b> target is built, e.g., via <b>make test</b>, the test process will start immediately, regardless of whether the project has been completely built or not.</p>
<p>If <b>CMAKE_SKIP_TEST_ALL_DEPENDENCY</b> is explicitly set to <b>FALSE</b>, then the <b>test</b> target will depend on the <b>all</b> target. When the <b>test</b> target is built, e.g., via <b>make test</b>, the <b>all</b> target will be built first, and then the tests will run.</p>
<p>See also <b>CMAKE_SKIP_INSTALL_ALL_DEPENDENCY</b> &lt;#variable:CMAKE_SKIP_INSTALL_ALL_DEPENDENCY&gt;.</p> <h3>CMAKE_STAGING_PREFIX</h3>
<p>This variable may be set to a path to install to when cross-compiling. This can be useful if the path in <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; is read-only, or otherwise should remain pristine.</p>
<p>The <b>CMAKE_STAGING_PREFIX</b> location is also used as a search prefix by the <b>find_*</b> commands. This can be controlled by setting the <b>CMAKE_FIND_NO_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_NO_INSTALL_PREFIX&gt; variable.</p>
<p>If any <b>RPATH</b>/<b>RUNPATH</b> entries passed to the linker contain the <b>CMAKE_STAGING_PREFIX</b>, the matching path fragments are replaced with the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;.</p> <h3>CMAKE_SUBLIME_TEXT_2_ENV_SETTINGS</h3>
<p>Added in version 3.8.</p>

<p>This variable contains a list of env vars as a list of tokens with the syntax <b>var=value</b>.</p>
<p>Example:</p> 
<pre>set(CMAKE_SUBLIME_TEXT_2_ENV_SETTINGS
   &quot;FOO=FOO1\;FOO2\;FOON&quot;
   &quot;BAR=BAR1\;BAR2\;BARN&quot;
   &quot;BAZ=BAZ1\;BAZ2\;BAZN&quot;
   &quot;FOOBAR=FOOBAR1\;FOOBAR2\;FOOBARN&quot;
   &quot;VALID=&quot;
   )
</pre>
<p>In case of malformed variables CMake will fail:</p> 
<pre>set(CMAKE_SUBLIME_TEXT_2_ENV_SETTINGS
    &quot;THIS_IS_NOT_VALID&quot;
    )
</pre>
<h3>CMAKE_SUBLIME_TEXT_2_EXCLUDE_BUILD_TREE</h3>
<p>Added in version 3.8.</p>

<p>If this variable evaluates to <b>ON</b> at the end of the top-level <b>CMakeLists.txt</b> file, the <b>Sublime Text 2</b> &lt;#generator:Sublime Text 2&gt; extra generator excludes the build tree from the <b>.sublime-project</b> if it is inside the source tree.</p> <h3>CMAKE_SUPPRESS_REGENERATION</h3>
<p>Added in version 3.12.</p>

<p>If <b>CMAKE_SUPPRESS_REGENERATION</b> is <b>OFF</b>, which is default, then CMake adds a special target on which all other targets depend that checks the build system and optionally re-runs CMake to regenerate the build system when the target specification source changes.</p>
<p>If this variable evaluates to <b>ON</b> at the end of the top-level <b>CMakeLists.txt</b> file, CMake will not add the regeneration target to the build system or perform any build system checks.</p> <h3>CMAKE_SYSROOT</h3>
<p>Path to pass to the compiler in the <b>--sysroot</b> flag.</p>
<p>The <b>CMAKE_SYSROOT</b> content is passed to the compiler in the <b>--sysroot</b> flag, if supported. The path is also stripped from the <b>RPATH</b>/<b>RUNPATH</b> if necessary on installation. The <b>CMAKE_SYSROOT</b> is also used to prefix paths searched by the <b>find_*</b> commands.</p>
<p>This variable may only be set in a toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable.</p>
<p>See also the <b>CMAKE_SYSROOT_COMPILE</b> &lt;#variable:CMAKE_SYSROOT_COMPILE&gt; and <b>CMAKE_SYSROOT_LINK</b> &lt;#variable:CMAKE_SYSROOT_LINK&gt; variables.</p> <h3>CMAKE_SYSROOT_COMPILE</h3>
<p>Added in version 3.9.</p>

<p>Path to pass to the compiler in the <b>--sysroot</b> flag when compiling source files. This is the same as <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; but is used only for compiling sources and not linking.</p>
<p>This variable may only be set in a toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable.</p> <h3>CMAKE_SYSROOT_LINK</h3>
<p>Added in version 3.9.</p>

<p>Path to pass to the compiler in the <b>--sysroot</b> flag when linking. This is the same as <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; but is used only for linking and not compiling sources.</p>
<p>This variable may only be set in a toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable.</p> <h3>CMAKE_SYSTEM_APPBUNDLE_PATH</h3>
<p>Added in version 3.4.</p>

<p>Search path for macOS application bundles used by the <b>find_program()</b> &lt;#command:find_program&gt;, and <b>find_package()</b> &lt;#command:find_package&gt; commands. By default it contains the standard directories for the current system. It is <i>not</i> intended to be modified by the project, use <b>CMAKE_APPBUNDLE_PATH</b> &lt;#variable:CMAKE_APPBUNDLE_PATH&gt; for this.</p> <h3>CMAKE_SYSTEM_FRAMEWORK_PATH</h3>
<p>Added in version 3.4.</p>

<p>Search path for macOS frameworks used by the <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_path()</b> &lt;#command:find_path&gt;, and <b>find_file()</b> &lt;#command:find_file&gt; commands. By default it contains the standard directories for the current system. It is <i>not</i> intended to be modified by the project, use <b>CMAKE_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_FRAMEWORK_PATH&gt; for this.</p> <h3>CMAKE_SYSTEM_IGNORE_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories to be ignored by the various <b>find...()</b> commands.</p>
<p>For <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_file()</b> &lt;#command:find_file&gt;, and <b>find_path()</b> &lt;#command:find_path&gt;, any file found in one of the listed directories will be ignored. The listed directories do not apply recursively, so any subdirectories to be ignored must also be explicitly listed. <b>CMAKE_SYSTEM_IGNORE_PATH</b> does not affect the search <i>prefixes</i> used by these four commands. To ignore individual paths under a search prefix (e.g. <b>bin</b>, <b>include</b>, <b>lib</b>, etc.), each path must be listed in <b>CMAKE_SYSTEM_IGNORE_PATH</b> as a full absolute path. <b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt; provides a more appropriate way to ignore a whole search prefix.</p>
<p><b>find_package()</b> &lt;#command:find_package&gt; is also affected by <b>CMAKE_SYSTEM_IGNORE_PATH</b>, but only for <i>Config mode</i> searches. Any <b>&lt;Name&gt;Config.cmake</b> or <b>&lt;name&gt;-config.cmake</b> file found in one of the specified directories will be ignored. In addition, any search <i>prefix</i> found in <b>CMAKE_SYSTEM_IGNORE_PATH</b> will be skipped for backward compatibility reasons, but new code should prefer to use <b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt; to ignore prefixes instead.</p>
<p>Ignoring search locations can be useful in cross-compiling environments where some system directories contain incompatible but possibly linkable libraries. For example, on cross-compiled cluster environments, this allows a user to ignore directories containing libraries meant for the front-end machine.</p>
<p><b>CMAKE_SYSTEM_IGNORE_PATH</b> is populated by CMake as part of its platform and toolchain setup. Its purpose is to ignore locations containing incompatible binaries meant for the host rather than the target platform. The project or end user should not modify this variable, they should use <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt; instead.</p>
<p>See also the following variables:</p> <ul> <li><b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_LIBRARY_PATH</b> &lt;#variable:CMAKE_SYSTEM_LIBRARY_PATH&gt;</li> <li><b>CMAKE_SYSTEM_INCLUDE_PATH</b> &lt;#variable:CMAKE_SYSTEM_INCLUDE_PATH&gt;</li> <li><b>CMAKE_SYSTEM_PROGRAM_PATH</b> &lt;#variable:CMAKE_SYSTEM_PROGRAM_PATH&gt;</li>
</ul><h3>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</h3>
<p>Added in version 3.23.</p>

<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of search <i>prefixes</i> to be ignored by the <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_file()</b> &lt;#command:find_file&gt;, and <b>find_path()</b> &lt;#command:find_path&gt; commands. The prefixes are also ignored by the <i>Config mode</i> of the <b>find_package()</b> &lt;#command:find_package&gt; command (<i>Module mode</i> is unaffected). To ignore specific directories instead, see <b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt;.</p>
<p>Ignoring search locations can be useful in cross-compiling environments where some system directories contain incompatible but possibly linkable libraries. For example, on cross-compiled cluster environments, this allows a user to ignore directories containing libraries meant for the front-end machine.</p>
<p><b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> is populated by CMake as part of its platform and toolchain setup. Its purpose is to ignore locations containing incompatible binaries meant for the host rather than the target platform. The project or end user should not modify this variable, they should use <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt; instead.</p>
<p>See also the following variables:</p> <ul> <li><b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt;</li> <li><b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_LIBRARY_PATH</b> &lt;#variable:CMAKE_SYSTEM_LIBRARY_PATH&gt;</li> <li><b>CMAKE_SYSTEM_INCLUDE_PATH</b> &lt;#variable:CMAKE_SYSTEM_INCLUDE_PATH&gt;</li> <li><b>CMAKE_SYSTEM_PROGRAM_PATH</b> &lt;#variable:CMAKE_SYSTEM_PROGRAM_PATH&gt;</li>
</ul><h3>CMAKE_SYSTEM_INCLUDE_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for the <b>find_file()</b> &lt;#command:find_file&gt; and <b>find_path()</b> &lt;#command:find_path&gt; commands. By default this contains the standard directories for the current system. It is <i>not</i> intended to be modified by the project; use <b>CMAKE_INCLUDE_PATH</b> &lt;#variable:CMAKE_INCLUDE_PATH&gt; for this. See also <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;.</p> <h3>CMAKE_SYSTEM_LIBRARY_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for the <b>find_library()</b> &lt;#command:find_library&gt; command. By default this contains the standard directories for the current system. It is <i>not</i> intended to be modified by the project; use <b>CMAKE_LIBRARY_PATH</b> &lt;#variable:CMAKE_LIBRARY_PATH&gt; for this. See also <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;.</p> <h3>CMAKE_SYSTEM_PREFIX_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying installation <i>prefixes</i> to be searched by the <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_file()</b> &lt;#command:find_file&gt;, and <b>find_path()</b> &lt;#command:find_path&gt; commands. Each command will add appropriate subdirectories (like <b>bin</b>, <b>lib</b>, or <b>include</b>) as specified in its own documentation.</p>
<p>By default this contains the system directories for the current system, the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;, and the <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt;. The installation and staging prefixes may be excluded by setting the <b>CMAKE_FIND_NO_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_NO_INSTALL_PREFIX&gt; variable before the first <b>project()</b> &lt;#command:project&gt; invocation.</p>
<p>The system directories that are contained in <b>CMAKE_SYSTEM_PREFIX_PATH</b> are locations that typically include installed software. An example being <b>/usr/local</b> for UNIX based platforms. In addition to standard platform locations, CMake will also add values to <b>CMAKE_SYSTEM_PREFIX_PATH</b> based on environment variables. The environment variables and search locations that CMake uses may evolve over time, as platforms and their conventions also evolve. The following provides an indicative list of environment variables and locations that CMake searches, but they are subject to change:</p> <dl> 
<dt><b>CrayLinuxEnvironment:</b></dt> 

</dl> <ul> <li><b>ENV{SYSROOT_DIR}/</b></li> <li><b>ENV{SYSROOT_DIR}/usr</b></li> <li><b>ENV{SYSROOT_DIR}/usr/local</b></li>
</ul>
<dl> 
<dt><b>Darwin:</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>ENV{SDKROOT}/usr</b> When <b>CMAKE_OSX_SYSROOT</b> is not explicitly specified.</dd>
</dl>
<dl> 
<dt><b>OpenBSD:</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>ENV{LOCALBASE}</b></dd>
</dl>
<dl> 
<dt><b>Unix:</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>ENV{CONDA_PREFIX}</b> when using a conda compiler</dd>
</dl>
<dl> 
<dt><b>MSYSTEM environment with MinGW toolchain:</b></dt> 
<dd>Added in version 3.28.  </dd>
</dl> <ul> <li><b>ENV{MSYSTEM_PREFIX}/local</b></li> <li><b>ENV{MSYSTEM_PREFIX}</b></li>
</ul>
<dl> 
<dt><b>Windows:</b></dt> 

</dl> <ul> <li><b>ENV{ProgramW6432}</b></li> <li><b>ENV{ProgramFiles}</b></li> <li><b>ENV{ProgramFiles(x86)}</b></li> <li><b>ENV{SystemDrive}/Program Files</b></li> <li><b>ENV{SystemDrive}/Program Files (x86)</b></li>
</ul>
<p><b>CMAKE_SYSTEM_PREFIX_PATH</b> is <i>not</i> intended to be modified by the project; use <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt; for this.</p>
<p>See also <b>CMAKE_SYSTEM_INCLUDE_PATH</b> &lt;#variable:CMAKE_SYSTEM_INCLUDE_PATH&gt;, <b>CMAKE_SYSTEM_LIBRARY_PATH</b> &lt;#variable:CMAKE_SYSTEM_LIBRARY_PATH&gt;, <b>CMAKE_SYSTEM_PROGRAM_PATH</b> &lt;#variable:CMAKE_SYSTEM_PROGRAM_PATH&gt;, and <b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt;.</p> <h3>CMAKE_SYSTEM_PROGRAM_PATH</h3>
<p>Semicolon-separated list &lt;#cmake-language-lists&gt; of directories specifying a search path for the <b>find_program()</b> &lt;#command:find_program&gt; command. By default this contains the standard directories for the current system. It is <i>not</i> intended to be modified by the project; use <b>CMAKE_PROGRAM_PATH</b> &lt;#variable:CMAKE_PROGRAM_PATH&gt; for this. See also <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;.</p> <h3>CMAKE_TLS_CAINFO</h3>
<p>Specify the default value for the <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>file(UPLOAD)</b> &lt;#upload&gt; commands' <b>TLS_CAINFO</b> options. It is unset by default.</p>
<p>This variable is also used by the <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and <b>FetchContent</b> &lt;#module:FetchContent&gt; modules for internal calls to <b>file(DOWNLOAD)</b> &lt;#download&gt;.</p> <h3>CMAKE_TLS_VERIFY</h3>
<p>Specify the default value for the <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>file(UPLOAD)</b> &lt;#upload&gt; commands' <b>TLS_VERIFY</b> options. If this variable is not set, the commands check the <b>CMAKE_TLS_VERIFY</b> &lt;#envvar:CMAKE_TLS_VERIFY&gt; environment variable. If neither is set, the default is <i>on</i>.</p>
<p>Changed in version 3.31: The default is on. Previously, the default was off. Users may set the <b>CMAKE_TLS_VERIFY</b> &lt;#envvar:CMAKE_TLS_VERIFY&gt; environment variable to <b>0</b> to restore the old default.</p>

<p>This variable is also used by the <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and <b>FetchContent</b> &lt;#module:FetchContent&gt; modules for internal calls to <b>file(DOWNLOAD)</b> &lt;#download&gt;.</p>
<p>TLS verification can help provide confidence that one is connecting to the desired server. When downloading known content, one should also use file hashes to verify it.</p> 
<pre>set(CMAKE_TLS_VERIFY TRUE)
</pre>
<h3>CMAKE_TLS_VERSION</h3>
<p>Added in version 3.30.</p>

<p>Specify the default value for the <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>file(UPLOAD)</b> &lt;#upload&gt; commands' <b>TLS_VERSION</b> option. If this variable is not set, the commands check the <b>CMAKE_TLS_VERSION</b> &lt;#envvar:CMAKE_TLS_VERSION&gt; environment variable. If neither is set, the default is TLS 1.2.</p>
<p>Changed in version 3.31: The default is TLS 1.2. Previously, no minimum version was enforced by default.</p>

<p>The value may be one of:</p> <ul> <li><b>1.0</b></li> <li><b>1.1</b></li> <li><b>1.2</b></li> <li><b>1.3</b></li>
</ul><p>This variable is also used by the <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and <b>FetchContent</b> &lt;#module:FetchContent&gt; modules for internal calls to <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>git clone</b>.</p> <h3>CMAKE_USER_MAKE_RULES_OVERRIDE</h3>
<p>Specify a CMake file that overrides platform information.</p>
<p>CMake loads the specified file while enabling support for each language from either the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; commands. It is loaded after CMake's builtin compiler and platform information modules have been loaded but before the information is used. The file may set platform information variables to override CMake's defaults. See <b>CMAKE_USER_MAKE_RULES_OVERRIDE_&lt;LANG&gt;</b> &lt;#variable:CMAKE_USER_MAKE_RULES_OVERRIDE_&lt;LANG&gt;&gt; for the language-specific version of this variable.</p>
<p>This feature is intended for use only in overriding information variables that must be set before CMake builds its first test project to check that the compiler for a language works. It should not be used to load a file in cases that a normal <b>include()</b> &lt;#command:include&gt; will work. Use it only as a last resort for behavior that cannot be achieved any other way. For example, one may set the <b>CMAKE_C_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt; variable to change the default value used to initialize the <b>CMAKE_C_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable before it is cached. The override file should NOT be used to set anything that could be set after languages are enabled, such as variables like <b>CMAKE_RUNTIME_OUTPUT_DIRECTORY</b> &lt;#variable:CMAKE_RUNTIME_OUTPUT_DIRECTORY&gt; that affect the placement of binaries. Information set in the file will be used for <b>try_compile()</b> &lt;#command:try_compile&gt; and <b>try_run()</b> &lt;#command:try_run&gt; builds too.</p> <h3>CMAKE_WARN_DEPRECATED</h3>
<p>Whether to issue warnings for deprecated functionality.</p>
<p>If not <b>FALSE</b>, use of deprecated functionality will issue warnings. If this variable is not set, CMake behaves as if it were set to <b>TRUE</b>.</p>
<p>When running <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt;, this option can be enabled with the <b>-Wdeprecated</b> &lt;#cmdoption-cmake-Wdeprecated&gt; option, or disabled with the <b>-Wno-deprecated</b> &lt;#cmdoption-cmake-Wno-deprecated&gt; option.</p> <h3>CMAKE_WARN_ON_ABSOLUTE_INSTALL_DESTINATION</h3>
<p>Ask <b>cmake_install.cmake</b> script to warn each time a file with absolute <b>INSTALL DESTINATION</b> is encountered.</p>
<p>This variable is used by CMake-generated <b>cmake_install.cmake</b> scripts. If one sets this variable to <b>ON</b> while running the script, it may get warning messages from the script.</p> <h3>CMAKE_XCODE_GENERATE_SCHEME</h3>
<p>Added in version 3.9.</p>

<p>If enabled, the <b>Xcode</b> &lt;#generator:Xcode&gt; generator will generate schema files. These are useful to invoke analyze, archive, build-for-testing and test actions from the command line.</p>
<p>This variable initializes the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property on all targets.</p> <h3>CMAKE_XCODE_GENERATE_TOP_LEVEL_PROJECT_ONLY</h3>
<p>Added in version 3.11.</p>

<p>If enabled, the <b>Xcode</b> &lt;#generator:Xcode&gt; generator will generate only a single Xcode project file for the topmost <b>project()</b> &lt;#command:project&gt; command instead of generating one for every <b>project()</b> command.</p>
<p>This could be useful to speed up the CMake generation step for large projects and to work-around a bug in the <b>ZERO_CHECK</b> logic.</p> <h3>CMAKE_XCODE_LINK_BUILD_PHASE_MODE</h3>
<p>Added in version 3.19.</p>

<p>This variable is used to initialize the <b>XCODE_LINK_BUILD_PHASE_MODE</b> &lt;#prop_tgt:XCODE_LINK_BUILD_PHASE_MODE&gt; property on targets. It affects the methods that the <b>Xcode</b> &lt;#generator:Xcode&gt; generator uses to link different kinds of libraries. Its default value is <b>NONE</b>.</p> <h3>CMAKE_XCODE_SCHEME_ADDRESS_SANITIZER</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Address Sanitizer</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_ADDRESS_SANITIZER</b> &lt;#prop_tgt:XCODE_SCHEME_ADDRESS_SANITIZER&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_ADDRESS_SANITIZER_USE_AFTER_RETURN</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Detect use of stack after return</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_ADDRESS_SANITIZER_USE_AFTER_RETURN</b> &lt;#prop_tgt:XCODE_SCHEME_ADDRESS_SANITIZER_USE_AFTER_RETURN&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_DEBUG_DOCUMENT_VERSIONING</h3>
<p>Added in version 3.16.</p>

<p>Whether to enable <b>Allow debugging when using document Versions Browser</b> in the Options section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_DEBUG_DOCUMENT_VERSIONING</b> &lt;#prop_tgt:XCODE_SCHEME_DEBUG_DOCUMENT_VERSIONING&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_DISABLE_MAIN_THREAD_CHECKER</h3>
<p>Added in version 3.13.</p>

<p>Whether to disable the <b>Main Thread Checker</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_DISABLE_MAIN_THREAD_CHECKER</b> &lt;#prop_tgt:XCODE_SCHEME_DISABLE_MAIN_THREAD_CHECKER&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_DYNAMIC_LIBRARY_LOADS</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Dynamic Library Loads</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_DYNAMIC_LIBRARY_LOADS</b> &lt;#prop_tgt:XCODE_SCHEME_DYNAMIC_LIBRARY_LOADS&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_DYNAMIC_LINKER_API_USAGE</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Dynamic Linker API usage</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_DYNAMIC_LINKER_API_USAGE</b> &lt;#prop_tgt:XCODE_SCHEME_DYNAMIC_LINKER_API_USAGE&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_ENABLE_GPU_API_VALIDATION</h3>
<p>Added in version 3.25.</p>

<p>Populate <b>Metal: API Validation</b> in the Options section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_ENABLE_GPU_API_VALIDATION</b> &lt;#prop_tgt:XCODE_SCHEME_ENABLE_GPU_API_VALIDATION&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_ENABLE_GPU_FRAME_CAPTURE_MODE</h3>
<p>Added in version 3.23.</p>

<p>Populate <b>GPU Frame Capture</b> in the Options section of the generated Xcode scheme. Example values are <b>Metal</b> and <b>Disabled</b>.</p>
<p>This variable initializes the <b>XCODE_SCHEME_ENABLE_GPU_FRAME_CAPTURE_MODE</b> &lt;#prop_tgt:XCODE_SCHEME_ENABLE_GPU_FRAME_CAPTURE_MODE&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_ENABLE_GPU_SHADER_VALIDATION</h3>
<p>Added in version 3.25.</p>

<p>Populate <b>Metal: Shader Validation</b> in the Options section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_ENABLE_GPU_SHADER_VALIDATION</b> &lt;#prop_tgt:XCODE_SCHEME_ENABLE_GPU_SHADER_VALIDATION&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_ENVIRONMENT</h3>
<p>Added in version 3.17.</p>

<p>Specify environment variables that should be added to the Arguments section of the generated Xcode scheme.</p>
<p>If set to a list of environment variables and values of the form <b>MYVAR=value</b> those environment variables will be added to the scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_ENVIRONMENT</b> &lt;#prop_tgt:XCODE_SCHEME_ENVIRONMENT&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_GUARD_MALLOC</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Guard Malloc</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_GUARD_MALLOC</b> &lt;#prop_tgt:XCODE_SCHEME_GUARD_MALLOC&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_LAUNCH_CONFIGURATION</h3>
<p>Added in version 3.25.</p>

<p>Set the build configuration to run the target.</p>
<p>This variable initializes the <b>XCODE_SCHEME_LAUNCH_CONFIGURATION</b> &lt;#prop_tgt:XCODE_SCHEME_LAUNCH_CONFIGURATION&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_LAUNCH_MODE</h3>
<p>Added in version 3.25.</p>

<p>Populate <b>Launch</b> in the Info section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_LAUNCH_MODE</b> &lt;#prop_tgt:XCODE_SCHEME_LAUNCH_MODE&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_LLDB_INIT_FILE</h3>
<p>Added in version 4.0.</p>

<p>Populate <b>LLDB Init File</b> in the Info section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_LLDB_INIT_FILE</b> &lt;#prop_tgt:XCODE_SCHEME_LLDB_INIT_FILE&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_MAIN_THREAD_CHECKER_STOP</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable the <b>Main Thread Checker</b> option <b>Pause on issues</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_MAIN_THREAD_CHECKER_STOP</b> &lt;#prop_tgt:XCODE_SCHEME_MAIN_THREAD_CHECKER_STOP&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_MALLOC_GUARD_EDGES</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Malloc Guard Edges</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_MALLOC_GUARD_EDGES</b> &lt;#prop_tgt:XCODE_SCHEME_MALLOC_GUARD_EDGES&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_MALLOC_SCRIBBLE</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Malloc Scribble</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_MALLOC_SCRIBBLE</b> &lt;#prop_tgt:XCODE_SCHEME_MALLOC_SCRIBBLE&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_MALLOC_STACK</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Malloc Stack</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_MALLOC_STACK</b> &lt;#prop_tgt:XCODE_SCHEME_MALLOC_STACK&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_TEST_CONFIGURATION</h3>
<p>Added in version 4.0.</p>

<p>Set the build configuration for testing targets.</p>
<p>This variable initializes the <b>XCODE_SCHEME_TEST_CONFIGURATION</b> &lt;#prop_tgt:XCODE_SCHEME_TEST_CONFIGURATION&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_THREAD_SANITIZER</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Thread Sanitizer</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_THREAD_SANITIZER</b> &lt;#prop_tgt:XCODE_SCHEME_THREAD_SANITIZER&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_THREAD_SANITIZER_STOP</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Thread Sanitizer - Pause on issues</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_THREAD_SANITIZER_STOP</b> &lt;#prop_tgt:XCODE_SCHEME_THREAD_SANITIZER_STOP&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_UNDEFINED_BEHAVIOUR_SANITIZER</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Undefined Behavior Sanitizer</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_UNDEFINED_BEHAVIOUR_SANITIZER</b> &lt;#prop_tgt:XCODE_SCHEME_UNDEFINED_BEHAVIOUR_SANITIZER&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_UNDEFINED_BEHAVIOUR_SANITIZER_STOP</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Undefined Behavior Sanitizer</b> option <b>Pause on issues</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_UNDEFINED_BEHAVIOUR_SANITIZER_STOP</b> &lt;#prop_tgt:XCODE_SCHEME_UNDEFINED_BEHAVIOUR_SANITIZER_STOP&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_WORKING_DIRECTORY</h3>
<p>Added in version 3.17.</p>

<p>Specify the <b>Working Directory</b> of the <i>Run</i> and <i>Profile</i> actions in the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_WORKING_DIRECTORY</b> &lt;#prop_tgt:XCODE_SCHEME_WORKING_DIRECTORY&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_SCHEME_ZOMBIE_OBJECTS</h3>
<p>Added in version 3.13.</p>

<p>Whether to enable <b>Zombie Objects</b> in the Diagnostics section of the generated Xcode scheme.</p>
<p>This variable initializes the <b>XCODE_SCHEME_ZOMBIE_OBJECTS</b> &lt;#prop_tgt:XCODE_SCHEME_ZOMBIE_OBJECTS&gt; property on all targets.</p>
<p>Please refer to the <b>XCODE_GENERATE_SCHEME</b> &lt;#prop_tgt:XCODE_GENERATE_SCHEME&gt; target property documentation to see all Xcode schema related properties.</p> <h3>CMAKE_XCODE_XCCONFIG</h3>
<p>Added in version 3.24.</p>

<p>If set, the <b>Xcode</b> &lt;#generator:Xcode&gt; generator will register the specified file as a global XCConfig file. For target-level XCConfig files see the <b>XCODE_XCCONFIG</b> &lt;#prop_tgt:XCODE_XCCONFIG&gt; target property.</p>
<p>This feature is intended to ease migration from native Xcode projects to CMake projects.</p>
<p>Contents of <b>CMAKE_XCODE_XCCONFIG</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p> <h3>&lt;PackageName&gt;_ROOT</h3>
<p>Added in version 3.12.</p>

<p>Calls to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt; will search in prefixes specified by the <b>&lt;PackageName&gt;_ROOT</b> CMake variable, where <b>&lt;PackageName&gt;</b> is the (case-preserved) name given to the <b>find_package()</b> &lt;#command:find_package&gt; call and <b>_ROOT</b> is literal. For example, <b>find_package(Foo)</b> will search prefixes specified in the <b>Foo_ROOT</b> CMake variable (if set). See policy <b>CMP0074</b> &lt;#policy:CMP0074&gt;.</p>
<p>This variable may hold a single prefix or a semicolon-separated list &lt;#cmake-language-lists&gt; of multiple prefixes.</p>
<p>See also the <b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable.</p> <dl> 
<dt><b>&lt;PACKAGENAME&gt;_ROOT</b></dt> 
<dd>Added in version 3.27.  <p>Calls to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt; will also search in prefixes specified by the upper-case <b>&lt;PACKAGENAME&gt;_ROOT</b> CMake variable. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;.</p> </dd>
</dl><h2>VARIABLES THAT DESCRIBE THE SYSTEM</h2> <h3>AIX</h3>
<p>Added in version 4.0.</p>

<p>Set to true when the target system is AIX.</p> <h3>ANDROID</h3>
<p>Added in version 3.7.</p>

<p>Set to <b>1</b> when the target system (<b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;) is <b>Android</b>.</p> <h3>APPLE</h3>
<p>Set to <b>True</b> when the target system is an Apple platform (macOS, iOS, tvOS, visionOS or watchOS).</p> <h3>BORLAND</h3>
<p><b>True</b> if the Borland compiler is being used.</p>
<p>This is set to <b>true</b> if the Borland compiler is being used.</p> <h3>BSD</h3>
<p>Added in version 3.25.</p>

<p>Set to a string value when the target system is BSD. This value can be one of the following: DragonFlyBSD, FreeBSD, OpenBSD, or NetBSD.</p> <h3>CMAKE_ANDROID_NDK_VERSION</h3>
<p>Added in version 3.20.</p>

<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt; and using an Android NDK version 11 or higher, this variable is provided by CMake to report the NDK version number.</p> <h3>CMAKE_CL_64</h3>
<p>Discouraged. Use <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; instead.</p>
<p>Set to a true value when using a Microsoft Visual Studio <b>cl</b> compiler that <i>targets</i> a 64-bit architecture.</p> <h3>CMAKE_COMPILER_2005</h3>
<p>Using the Visual Studio 2005 compiler from Microsoft</p>
<p>Set to true when using the Visual Studio 2005 compiler from Microsoft.</p> <h3>CMAKE_HOST_AIX</h3>
<p>Added in version 4.0.</p>

<p>Set to true when the host system is AIX.</p> <h3>CMAKE_HOST_APPLE</h3>
<p><b>True</b> for Apple macOS operating systems.</p>
<p>Set to <b>true</b> when the host system is Apple macOS.</p> <h3>CMAKE_HOST_BSD</h3>
<p>Added in version 3.25.</p>

<p>Set to a string value when the host system is BSD. This value can be one of the following: DragonFlyBSD, FreeBSD, OpenBSD, or NetBSD.</p> <h3>CMAKE_HOST_EXECUTABLE_SUFFIX</h3>
<p>Added in version 3.31.</p>

<p>The suffix for executables on the host platform. This may differ from the suffix for the target platform, <b>CMAKE_EXECUTABLE_SUFFIX</b> &lt;#variable:CMAKE_EXECUTABLE_SUFFIX&gt;.</p>
<p>The suffix to use for the end of an executable filename if any, <b>.exe</b> on Windows.</p>
<p>See also <b>CMAKE_EXECUTABLE_SUFFIX</b> &lt;#variable:CMAKE_EXECUTABLE_SUFFIX&gt;.</p> <h3>CMAKE_HOST_LINUX</h3>
<p>Added in version 3.25.</p>

<p>Set to true when the host system is Linux.</p> <h3>CMAKE_HOST_SOLARIS</h3>
<p>Added in version 3.6.</p>

<p><b>True</b> for Oracle Solaris operating systems.</p>
<p>Set to <b>true</b> when the host system is Oracle Solaris.</p> <h3>CMAKE_HOST_SYSTEM</h3>
<p>Composite Name of OS CMake is being run on.</p>
<p>This variable is the composite of <b>CMAKE_HOST_SYSTEM_NAME</b> &lt;#variable:CMAKE_HOST_SYSTEM_NAME&gt; and <b>CMAKE_HOST_SYSTEM_VERSION</b> &lt;#variable:CMAKE_HOST_SYSTEM_VERSION&gt;, e.g. <b>${CMAKE_HOST_SYSTEM_NAME}-${CMAKE_HOST_SYSTEM_VERSION}</b>. If <b>CMAKE_HOST_SYSTEM_VERSION</b> &lt;#variable:CMAKE_HOST_SYSTEM_VERSION&gt; is not set, then this variable is the same as <b>CMAKE_HOST_SYSTEM_NAME</b> &lt;#variable:CMAKE_HOST_SYSTEM_NAME&gt;.</p> <h3>CMAKE_HOST_SYSTEM_NAME</h3>
<p>Name of the OS CMake is running on.</p>
<p>On systems that have the uname command, this variable is set to the output of <b>uname -s</b>. <b>Linux</b>, <b>Windows</b>, and <b>Darwin</b> for macOS are the values found on the big three operating systems.</p>
<p>For a list of possible values, see <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;.</p> <h3>CMAKE_HOST_SYSTEM_PROCESSOR</h3>
<p>The name of the CPU CMake is running on.</p> <h3>Windows Platforms</h3>
<p>On Windows, this variable is set to the value of the environment variable <b>PROCESSOR_ARCHITECTURE</b>.</p> <h3>Unix Platforms</h3>
<p>On systems that support <b>uname</b>, this variable is set to the output of:</p> <ul> <li><b>uname -m</b> on GNU, Linux, Cygwin, Android, or</li> <li><b>arch</b> on OpenBSD, or</li> <li>on other systems,</li>
</ul> <ul> <li><b>uname -p</b> if its exit code is nonzero, or</li> <li><b>uname -m</b> otherwise.</li>
</ul>
<h3>macOS Platforms</h3>
<p>The value of <b>uname -m</b> is used by default.</p>
<p>On Apple Silicon hosts, the architecture printed by <b>uname -m</b> may vary based on CMake's own architecture and that of the invoking process tree.</p>
<p>Added in version 3.19.2: On Apple Silicon hosts:</p> <ul> <li>The <b>CMAKE_APPLE_SILICON_PROCESSOR</b> &lt;#variable:CMAKE_APPLE_SILICON_PROCESSOR&gt; variable or the <b>CMAKE_APPLE_SILICON_PROCESSOR</b> &lt;#envvar:CMAKE_APPLE_SILICON_PROCESSOR&gt; environment variable may be set to specify the host architecture explicitly.</li> <li>If <b>CMAKE_OSX_ARCHITECTURES</b> &lt;#variable:CMAKE_OSX_ARCHITECTURES&gt; is not set, CMake adds explicit flags to tell the compiler to build for the host architecture so the toolchain does not have to guess based on the process tree's architecture.</li>
</ul> <h3>CMAKE_HOST_SYSTEM_VERSION</h3>
<p>The OS version CMake is running on.</p>
<p>A numeric version string for the system. On systems that support <b>uname</b>, this variable is set to the output of <b>uname -r</b>. On other systems this is set to major-minor version numbers.</p> <h3>CMAKE_HOST_UNIX</h3>
<p><b>True</b> for UNIX and UNIX like operating systems.</p>
<p>Set to <b>true</b> when the host system is UNIX or UNIX like (i.e. APPLE and CYGWIN).</p> <h3>CMAKE_HOST_WIN32</h3>
<p><b>True</b> if the host system is running Windows, including Windows 64-bit and MSYS.</p>
<p>Set to <b>false</b> on Cygwin.</p> <h3>CMAKE_LIBRARY_ARCHITECTURE</h3>
<p>Target architecture library directory name, if detected.</p>
<p>This is the value of <b>CMAKE_&lt;LANG&gt;_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LIBRARY_ARCHITECTURE&gt; as detected for one of the enabled languages.</p> <h3>CMAKE_LIBRARY_ARCHITECTURE_REGEX</h3>
<p>Regex matching possible target architecture library directory names.</p>
<p>This is used to detect <b>CMAKE_&lt;LANG&gt;_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LIBRARY_ARCHITECTURE&gt; from the implicit linker search path by matching the <b>&lt;arch&gt;</b> name.</p> <h3>CMAKE_OBJECT_PATH_MAX</h3>
<p>Maximum object file full-path length allowed by native build tools.</p>
<p>CMake computes for every source file an object file name that is unique to the source file and deterministic with respect to the full path to the source file. This allows multiple source files in a target to share the same name if they lie in different directories without rebuilding when one is added or removed. However, it can produce long full paths in a few cases, so CMake shortens the path using a hashing scheme when the full path to an object file exceeds a limit. CMake has a built-in limit for each platform that is sufficient for common tools, but some native tools may have a lower limit. This variable may be set to specify the limit explicitly. The value must be an integer no less than 128.</p> <h3>CMAKE_SYSTEM</h3>
<p>Composite name of operating system CMake is compiling for.</p>
<p>This variable is the composite of <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; and <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt;, e.g. <b>${CMAKE_SYSTEM_NAME}-${CMAKE_SYSTEM_VERSION}</b>. If <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt; is not set, then this variable is the same as <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;.</p> <h3>CMAKE_SYSTEM_NAME</h3>
<p>The name of the operating system for which CMake is to build. See the <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt; variable for the OS version.</p>
<p>Note that <b>CMAKE_SYSTEM_NAME</b> is not set to anything by default when running in script mode, since it's not building anything.</p> <h3>System Name for Host Builds</h3>
<p><b>CMAKE_SYSTEM_NAME</b> is by default set to the same value as the <b>CMAKE_HOST_SYSTEM_NAME</b> &lt;#variable:CMAKE_HOST_SYSTEM_NAME&gt; variable so that the build targets the host system.</p> <h3>System Name for Cross Compiling</h3>
<p><b>CMAKE_SYSTEM_NAME</b> may be set explicitly when first configuring a new build tree in order to enable cross compiling &lt;#cross-compiling-toolchain&gt;. In this case the <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt; variable must also be set explicitly.</p> <h3>System Names Known to CMake</h3>
<p>The following is a list of possible values, each associated with corresponding operating systems or environments.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Name</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ADSP</b></td> <td>Analog Devices Audio Digital Signal Processing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>AIX</b></td> <td>IBM Unix operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Android</b></td> <td>Android operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ARTOS</b></td> <td>Operating system for microcontrollers</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BeOS</b></td> <td>Operating system for personal computers (discontinued)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BlueGeneL</b></td> <td>Blue Gene/L static environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BlueGeneP-dynamic</b></td> <td>Blue Gene/P dynamic environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BlueGeneP-static</b></td> <td>Blue Gene/P static environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BlueGeneQ-dynamic</b></td> <td>Blue Gene/Q dynamic environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BlueGeneQ-static</b></td> <td>Blue Gene/Q static environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BSDOS</b></td> <td>BSD operating system (discontinued)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Catamount</b></td> <td>Operating system for Cray XT series</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CrayLinuxEnvironment</b></td> <td>Cray Linux Environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CYGWIN</b></td> <td>Cygwin environment for Windows</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Darwin</b></td> <td>Apple stationary operating systems (macOS, OS X, etc.)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DOS</b></td> <td>MS-DOS or compatible</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DragonFly</b></td> <td>BSD-derived operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>eCos</b></td> <td>Real-time embedded operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Emscripten</b></td> <td>Compiler toolchain to WebAssembly</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Euros</b></td> <td>Real-time operating system for embedded devices</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FreeBSD</b></td> <td>FreeBSD operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Fuchsia</b></td> <td>Operating system by Google based on the Zircon kernel</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Generic-ADSP</b></td> <td>Generic ADSP (Audio DSP) environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Generic-ELF</b></td> <td>Generic ELF (Executable and Linkable Format) environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Generic</b></td> <td>Some platforms, e.g. bare metal embedded devices</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>GHS-MULTI</b></td> <td>Green Hills Software MULTI environment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>GNU</b></td> <td>GNU/Hurd-based operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Haiku</b></td> <td>Unix operating system inspired by BeOS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HP-UX</b></td> <td>Hewlett Packard Unix</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>iOS</b></td> <td>Apple mobile phone operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Linux</b></td> <td>All Linux-based distributions</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Midipix</b></td> <td>POSIX-compatible layer for Windows</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MirBSD</b></td> <td>MirOS BSD operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MP-RAS</b></td> <td>MP-RAS UNIX operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MSYS</b></td> <td>MSYS environment (MSYSTEM=MSYS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>NetBSD</b></td> <td>NetBSD operating systems</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>OpenBSD</b></td> <td>OpenBSD operating systems</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>OpenVMS</b></td> <td>OpenVMS operating system by HP</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>OS2</b></td> <td>OS/2 operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>OSF1</b></td> <td>Compaq Tru64 UNIX (formerly DEC OSF/1, Digital Unix) (discontinued)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>QNX</b></td> <td>Unix-like operating system by BlackBerry</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>RISCos</b></td> <td>RISC OS operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SCO_SV</b></td> <td>SCO OpenServer 5</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SerenityOS</b></td> <td>Unix-like operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SINIX</b></td> <td>SINIX operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SunOS</b></td> <td>Oracle Solaris and all illumos operating systems</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>syllable</b></td> <td>Syllable operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Tru64</b></td> <td>Compaq Tru64 UNIX (formerly DEC OSF/1) operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>tvOS</b></td> <td>Apple TV operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ULTRIX</b></td> <td>Unix operating system (discontinued)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>UNIX_SV</b></td> <td>SCO UnixWare (pre release 7)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>UnixWare</b></td> <td>SCO UnixWare 7</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>visionOS</b></td> <td>Apple mixed reality operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>WASI</b></td> <td>WebAssembly System Interface</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>watchOS</b></td> <td>Apple watch operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Windows</b></td> <td>Windows stationary operating systems</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>WindowsCE</b></td> <td>Windows Embedded Compact</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>WindowsPhone</b></td> <td>Windows mobile phone operating system</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>WindowsStore</b></td> <td>Universal Windows Platform applications</td> </tr> <tr> <td style="border-right-style: solid;"><b>Xenix</b></td> <td>SCO Xenix Unix operating system (discontinued)</td> </tr>
</table>
<p>Platform-specific notes:</p> <ul> <li>MSYS2's <b>msys/cmake</b> package (<b>/usr/bin/cmake</b>) works only under <b>MSYSTEM=MSYS</b> environments, with system name <b>MSYS</b>. Under other environments like <b>MSYSTEM=MINGW64</b>, use another package such as <b>mingw64/mingw-w64-x86_64-cmake</b> (<b>/mingw64/bin/cmake</b>), which targets <b>MSYSTEM=MINGW64</b> with system name <b>Windows</b>.</li> <li>Cygwin's <b>cmake</b> package (<b>/usr/bin/cmake</b>) uses system name <b>CYGWIN</b>. A non-cygwin CMake on Windows (e.g. <b>$PROGRAMFILES/CMake/bin/cmake</b>) uses system name <b>Windows</b> even when it runs under a Cygwin environment.</li>
</ul><h3>Removed Platforms</h3>
<p>The following platforms were once supported by CMake and got removed either due to platform's EOL, or other incompatibilities:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Name</td> <td>Removed in CMake</td> </tr> <tr> <td style="border-right-style: solid;"><b>kFreeBSD</b></td> <td style="border-right-style: solid;">FreeBSD kernel with a GNU userland</td> <td>4.1</td> </tr>
</table> <h3>CMAKE_SYSTEM_PROCESSOR</h3>
<p>When not cross-compiling, this variable has the same value as the <b>CMAKE_HOST_SYSTEM_PROCESSOR</b> &lt;#variable:CMAKE_HOST_SYSTEM_PROCESSOR&gt; variable. In many cases, this will correspond to the target architecture for the build, but this is not guaranteed. (E.g. on Windows, the host may be <b>AMD64</b> even when using a MSVC <b>cl</b> compiler with a 32-bit target.)</p>
<p>When cross-compiling, a <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; should set the <b>CMAKE_SYSTEM_PROCESSOR</b> variable to match target architecture that it specifies (via <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; and perhaps <b>CMAKE_&lt;LANG&gt;_COMPILER_TARGET</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_TARGET&gt;).</p> <h3>CMAKE_SYSTEM_VERSION</h3>
<p>The version of the operating system for which CMake is to build. See the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable for the OS name.</p> <h3>System Version for Host Builds</h3>
<p>When the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable takes its default value then <b>CMAKE_SYSTEM_VERSION</b> is by default set to the same value as the <b>CMAKE_HOST_SYSTEM_VERSION</b> &lt;#variable:CMAKE_HOST_SYSTEM_VERSION&gt; variable so that the build targets the host system version.</p>
<p>In the case of a host build then <b>CMAKE_SYSTEM_VERSION</b> may be set explicitly when first configuring a new build tree in order to enable targeting the build for a different version of the host operating system than is actually running on the host. This is allowed and not considered cross compiling so long as the binaries built for the specified OS version can still run on the host.</p> <h3>System Version for Cross Compiling</h3>
<p>When the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable is set explicitly to enable cross compiling &lt;#cross-compiling-toolchain&gt; then the value of <b>CMAKE_SYSTEM_VERSION</b> must also be set explicitly to specify the target system version.</p> <h3>CYGWIN</h3>
<p><b>True</b> for Cygwin.</p>
<p>Set to <b>true</b> when using Cygwin.</p> <h3>GHSMULTI</h3>
<p>Added in version 3.3.</p>

<p><b>1</b> when using <b>Green Hills MULTI</b> &lt;#generator:Green Hills MULTI&gt; generator.</p>
<p>Also, Set to <b>1</b> when the target system is a Green Hills platform (i.e. When <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; is <b>GHS-MULTI</b>).</p> <h3>IOS</h3>
<p>Added in version 3.14.</p>

<p>Set to <b>1</b> when the target system (<b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;) is <b>iOS</b>.</p> <h3>LINUX</h3>
<p>Added in version 3.25.</p>

<p>Set to true when the target system is Linux.</p> <h3>MINGW</h3>
<p>Added in version 3.2.</p>

<p>Set to a true value when at least one language is enabled with a compiler targeting the GNU ABI on Windows (MinGW).</p>
<p>Otherwise, this variable is not set by CMake.</p> <h3>MSVC</h3>
<p>Set to <b>true</b> when the compiler is some version of Microsoft Visual C++ or another compiler simulating the Visual C++ <b>cl</b> command-line syntax.</p>
<p>See also the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable.</p> <h3>MSVC_IDE</h3>
<p><b>True</b> when using the Microsoft Visual C++ IDE.</p>
<p>Set to <b>true</b> when the target platform is the Microsoft Visual C++ IDE, as opposed to the command line compiler.</p>
<p><b>Note:</b></p> <p>This variable is only available after compiler detection has been performed, so it is not available to toolchain files or before the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; call which uses an MSVC-like compiler.</p><h3>MSVC_TOOLSET_VERSION</h3>
<p>Added in version 3.12.</p>

<p>The toolset version of Microsoft Visual C/C++ being used if any. If MSVC-like is being used, this variable is set based on the version of the compiler as given by the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable.</p>
<p>Known toolset version numbers are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Version</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">80</td> <td>VS 2005 (8.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">90</td> <td>VS 2008 (9.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">100</td> <td>VS 2010 (10.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">110</td> <td>VS 2012 (11.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">120</td> <td>VS 2013 (12.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">140</td> <td>VS 2015 (14.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">141</td> <td>VS 2017 (15.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">142</td> <td>VS 2019 (16.0)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">143</td> <td>VS 2022 (17.0)</td> </tr> <tr> <td style="border-right-style: solid;">145</td> <td>VS 2026 (18.0)</td> </tr>
</table>
<p>Compiler versions newer than those known to CMake will be reported as the latest known toolset version.</p>
<p>See also the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable.</p> <h3>MSVC_VERSION</h3>
<p>The version of Microsoft Visual C/C++ being used if any. If a compiler simulating Visual C++ is being used, this variable is set to the toolset version simulated as given by the <b>_MSC_VER</b> preprocessor definition.</p>
<p>Known version numbers are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Version</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1200</td> <td>VS 6.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1300</td> <td>VS 7.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1310</td> <td>VS 7.1</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1400</td> <td>VS 8.0 (v80 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1500</td> <td>VS 9.0 (v90 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1600</td> <td>VS 10.0 (v100 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1700</td> <td>VS 11.0 (v110 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1800</td> <td>VS 12.0 (v120 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1900</td> <td>VS 14.0 (v140 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1910-1919</td> <td>VS 15.0 (v141 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1920-1929</td> <td>VS 16.0 (v142 toolset)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1930-1949</td> <td>VS 17.0 (v143 toolset)</td> </tr> <tr> <td style="border-right-style: solid;">1950-1959</td> <td>VS 18.0 (v145 toolset)</td> </tr>
</table>
<p>See also the <b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt; and <b>MSVC_TOOLSET_VERSION</b> &lt;#variable:MSVC_TOOLSET_VERSION&gt; variable.</p> <h3>MSYS</h3>
<p>Added in version 3.14.</p>

<p><b>True</b> when using the <b>MSYS Makefiles</b> &lt;#generator:MSYS Makefiles&gt; generator.</p> <h3>UNIX</h3>
<p>Set to <b>True</b> when the target system is UNIX or UNIX-like (e.g. <b>APPLE</b> &lt;#variable:APPLE&gt; and <b>CYGWIN</b> &lt;#variable:CYGWIN&gt;). The <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable should be queried if a more specific understanding of the target system is required.</p> <h3>WASI</h3>
<p>Added in version 3.31.</p>

<p>Set to <b>1</b> when the target system is WebAssembly System Interface (<b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; is <b>WASI</b>).</p> <h3>WIN32</h3>
<p>Set to <b>True</b> when the target system is Windows, including Win64.</p> <h3>WINCE</h3>
<p>Added in version 3.1.</p>

<p>True when the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable is set to <b>WindowsCE</b>.</p> <h3>WINDOWS_PHONE</h3>
<p>Added in version 3.1.</p>

<p>True when the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable is set to <b>WindowsPhone</b>.</p> <h3>WINDOWS_STORE</h3>
<p>Added in version 3.1.</p>

<p>True when the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable is set to <b>WindowsStore</b>.</p> <h3>XCODE</h3>
<p>Added in version 3.7.</p>

<p><b>True</b> when using <b>Xcode</b> &lt;#generator:Xcode&gt; generator.</p> <h3>XCODE_VERSION</h3>
<p>Version of Xcode (<b>Xcode</b> &lt;#generator:Xcode&gt; generator only).</p>
<p>Under the <b>Xcode</b> &lt;#generator:Xcode&gt; generator, this is the version of Xcode as specified in <b>Xcode.app/Contents/version.plist</b> (such as <b>3.1.2</b>).</p> <h2>VARIABLES THAT CONTROL THE BUILD</h2> <h3>CMAKE_ADSP_ROOT</h3>
<p>Added in version 3.24.</p>

<p>When Cross Compiling for ADSP SHARC/Blackfin &lt;#cross-compiling-for-adsp-sharc-blackfin&gt;, this variable holds the absolute path to the latest CCES or VDSP++ install. The directory is expected to contain the <b>cc21k.exe</b> and <b>ccblkfn.exe</b> compilers. This will be set automatically if a default install of CCES or VDSP++ can be found.</p>
<p>See also the <b>ADSP_ROOT</b> &lt;#envvar:ADSP_ROOT&gt; environment variable.</p> <h3>CMAKE_AIX_EXPORT_ALL_SYMBOLS</h3>
<p>Added in version 3.17.</p>

<p>Default value for <b>AIX_EXPORT_ALL_SYMBOLS</b> &lt;#prop_tgt:AIX_EXPORT_ALL_SYMBOLS&gt; target property. This variable is used to initialize the property on each target as it is created.</p> <h3>CMAKE_AIX_SHARED_LIBRARY_ARCHIVE</h3>
<p>Added in version 3.31.</p>

<p>On AIX, enable or disable creation of shared library archives.</p>
<p>This variable initializes the <b>AIX_SHARED_LIBRARY_ARCHIVE</b> &lt;#prop_tgt:AIX_SHARED_LIBRARY_ARCHIVE&gt; target property on non-imported <b>SHARED</b> library targets as they are created by <b>add_library()</b> &lt;#command:add_library&gt;. See that target property for details.</p> <h3>CMAKE_ANDROID_ANT_ADDITIONAL_OPTIONS</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_ANT_ADDITIONAL_OPTIONS</b> &lt;#prop_tgt:ANDROID_ANT_ADDITIONAL_OPTIONS&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_API</h3>
<p>Added in version 3.1.</p>

<p>When Cross Compiling for Android with NVIDIA Nsight Tegra Visual Studio Edition &lt;#cross-compiling-for-android-with-nvidia-nsight-tegra-visual-studio-edition&gt;, this variable may be set to specify the default value for the <b>ANDROID_API</b> &lt;#prop_tgt:ANDROID_API&gt; target property. See that target property for additional information.</p>
<p>When Cross Compiling for Android &lt;#cross-compiling-for-android&gt;, the <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt; variable represents the Android API version number targeted. For historical reasons, if a toolchain file sets <b>CMAKE_ANDROID_API</b>, but not <b>CMAKE_SYSTEM_VERSION</b>, the latter will be initialized using the former.</p> <h3>CMAKE_ANDROID_API_MIN</h3>
<p>Added in version 3.2.</p>

<p>Default value for the <b>ANDROID_API_MIN</b> &lt;#prop_tgt:ANDROID_API_MIN&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_ARCH</h3>
<p>Added in version 3.4.</p>

<p>When Cross Compiling for Android with NVIDIA Nsight Tegra Visual Studio Edition &lt;#cross-compiling-for-android-with-nvidia-nsight-tegra-visual-studio-edition&gt;, this variable may be set to specify the default value for the <b>ANDROID_ARCH</b> &lt;#prop_tgt:ANDROID_ARCH&gt; target property. See that target property for additional information.</p>
<p>Otherwise, when Cross Compiling for Android &lt;#cross-compiling-for-android&gt;, this variable provides the name of the Android architecture corresponding to the value of the <b>CMAKE_ANDROID_ARCH_ABI</b> &lt;#variable:CMAKE_ANDROID_ARCH_ABI&gt; variable. The architecture name may be one of:</p> <ul> <li><b>arm</b></li> <li><b>arm64</b></li> <li><b>mips</b></li> <li><b>mips64</b></li> <li><b>x86</b></li> <li><b>x86_64</b></li>
</ul><h3>CMAKE_ANDROID_ARCH_ABI</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android &lt;#cross-compiling-for-android&gt;, this variable specifies the target architecture and ABI to be used. Valid values are:</p> <ul> <li><b>arm64-v8a</b></li> <li><b>armeabi-v7a</b></li> <li><b>armeabi-v6</b></li> <li><b>armeabi</b></li> <li><b>mips</b></li> <li><b>mips64</b></li> <li><b>x86</b></li> <li><b>x86_64</b></li>
</ul><p>See also the <b>CMAKE_ANDROID_ARM_MODE</b> &lt;#variable:CMAKE_ANDROID_ARM_MODE&gt; and <b>CMAKE_ANDROID_ARM_NEON</b> &lt;#variable:CMAKE_ANDROID_ARM_NEON&gt; variables.</p> <h3>CMAKE_ANDROID_ARM_MODE</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android &lt;#cross-compiling-for-android&gt; and <b>CMAKE_ANDROID_ARCH_ABI</b> &lt;#variable:CMAKE_ANDROID_ARCH_ABI&gt; is set to one of the <b>armeabi</b> architectures, set <b>CMAKE_ANDROID_ARM_MODE</b> to <b>ON</b> to target 32-bit ARM processors (<b>-marm</b>). Otherwise, the default is to target the 16-bit Thumb processors (<b>-mthumb</b>).</p> <h3>CMAKE_ANDROID_ARM_NEON</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android &lt;#cross-compiling-for-android&gt; and <b>CMAKE_ANDROID_ARCH_ABI</b> &lt;#variable:CMAKE_ANDROID_ARCH_ABI&gt; is set to <b>armeabi-v7a</b> set <b>CMAKE_ANDROID_ARM_NEON</b> to <b>ON</b> to target ARM NEON devices.</p> <h3>CMAKE_ANDROID_ASSETS_DIRECTORIES</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_ASSETS_DIRECTORIES</b> &lt;#prop_tgt:ANDROID_ASSETS_DIRECTORIES&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_EXCEPTIONS</h3>
<p>Added in version 3.20.</p>

<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt;, this variable may be set to specify whether exceptions are enabled.</p> <h3>CMAKE_ANDROID_GUI</h3>
<p>Added in version 3.1.</p>

<p>Default value for the <b>ANDROID_GUI</b> &lt;#prop_tgt:ANDROID_GUI&gt; target property of executables. See that target property for additional information.</p> <h3>CMAKE_ANDROID_JAR_DEPENDENCIES</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_JAR_DEPENDENCIES</b> &lt;#prop_tgt:ANDROID_JAR_DEPENDENCIES&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_JAR_DIRECTORIES</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_JAR_DIRECTORIES</b> &lt;#prop_tgt:ANDROID_JAR_DIRECTORIES&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_JAVA_SOURCE_DIR</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_JAVA_SOURCE_DIR</b> &lt;#prop_tgt:ANDROID_JAVA_SOURCE_DIR&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_NATIVE_LIB_DEPENDENCIES</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_NATIVE_LIB_DEPENDENCIES</b> &lt;#prop_tgt:ANDROID_NATIVE_LIB_DEPENDENCIES&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_NATIVE_LIB_DIRECTORIES</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_NATIVE_LIB_DIRECTORIES</b> &lt;#prop_tgt:ANDROID_NATIVE_LIB_DIRECTORIES&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_NDK</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt;, this variable holds the absolute path to the root directory of the NDK. The directory must contain a <b>platforms</b> subdirectory holding the <b>android-&lt;api&gt;</b> directories.</p> <h3>CMAKE_ANDROID_NDK_DEPRECATED_HEADERS</h3>
<p>Added in version 3.9.</p>

<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt;, this variable may be set to specify whether to use the deprecated per-api-level headers instead of the unified headers.</p>
<p>If not specified, the default will be <i>false</i> if using a NDK version that provides the unified headers and <i>true</i> otherwise.</p> <h3>CMAKE_ANDROID_NDK_TOOLCHAIN_HOST_TAG</h3>
<p>Added in version 3.7.1.</p>

<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt;, this variable provides the NDK's &quot;host tag&quot; used to construct the path to prebuilt toolchains that run on the host.</p> <h3>CMAKE_ANDROID_NDK_TOOLCHAIN_VERSION</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt;, this variable may be set to specify the version of the toolchain to be used as the compiler.</p>
<p>On NDK r19 or above, this variable must be unset or set to <b>clang</b>.</p>
<p>On NDK r18 or below, this variable must be set to one of these forms:</p> <ul> <li><b>&lt;major&gt;.&lt;minor&gt;</b>: GCC of specified version</li> <li><b>clang&lt;major&gt;.&lt;minor&gt;</b>: Clang of specified version</li> <li><b>clang</b>: Clang of most recent available version</li>
</ul><p>A toolchain of the requested version will be selected automatically to match the ABI named in the <b>CMAKE_ANDROID_ARCH_ABI</b> &lt;#variable:CMAKE_ANDROID_ARCH_ABI&gt; variable.</p>
<p>If not specified, the default will be a value that selects the latest available GCC toolchain.</p> <h3>CMAKE_ANDROID_PROCESS_MAX</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_PROCESS_MAX</b> &lt;#prop_tgt:ANDROID_PROCESS_MAX&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_PROGUARD</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_PROGUARD</b> &lt;#prop_tgt:ANDROID_PROGUARD&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_PROGUARD_CONFIG_PATH</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_PROGUARD_CONFIG_PATH</b> &lt;#prop_tgt:ANDROID_PROGUARD_CONFIG_PATH&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_RTTI</h3>
<p>Added in version 3.20.</p>

<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt;, this variable may be set to specify whether RTTI is enabled.</p> <h3>CMAKE_ANDROID_SECURE_PROPS_PATH</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_SECURE_PROPS_PATH</b> &lt;#prop_tgt:ANDROID_SECURE_PROPS_PATH&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_SKIP_ANT_STEP</h3>
<p>Added in version 3.4.</p>

<p>Default value for the <b>ANDROID_SKIP_ANT_STEP</b> &lt;#prop_tgt:ANDROID_SKIP_ANT_STEP&gt; target property. See that target property for additional information.</p> <h3>CMAKE_ANDROID_STANDALONE_TOOLCHAIN</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android with a Standalone Toolchain &lt;#cross-compiling-for-android-with-a-standalone-toolchain&gt;, this variable holds the absolute path to the root directory of the toolchain. The specified directory must contain a <b>sysroot</b> subdirectory.</p> <h3>CMAKE_ANDROID_STL_TYPE</h3>
<p>Added in version 3.4.</p>

<p>When Cross Compiling for Android with NVIDIA Nsight Tegra Visual Studio Edition &lt;#cross-compiling-for-android-with-nvidia-nsight-tegra-visual-studio-edition&gt;, this variable may be set to specify the default value for the <b>ANDROID_STL_TYPE</b> &lt;#prop_tgt:ANDROID_STL_TYPE&gt; target property. See that target property for additional information.</p>
<p>When Cross Compiling for Android with the NDK &lt;#cross-compiling-for-android-with-the-ndk&gt;, this variable may be set to specify the STL variant to be used. The value may be one of:</p> <dl> 
<dt><b><b>none</b></b></dt> 
<dd>No C++ Support</dd> 
<dt><b><b>system</b></b></dt> 
<dd>Minimal C++ without STL</dd> 
<dt><b><b>gabi++_static</b></b></dt> 
<dd>GAbi++ Static</dd> 
<dt><b><b>gabi++_shared</b></b></dt> 
<dd>GAbi++ Shared</dd> 
<dt><b><b>gnustl_static</b></b></dt> 
<dd>GNU libstdc++ Static</dd> 
<dt><b><b>gnustl_shared</b></b></dt> 
<dd>GNU libstdc++ Shared</dd> 
<dt><b><b>c++_static</b></b></dt> 
<dd>LLVM libc++ Static</dd> 
<dt><b><b>c++_shared</b></b></dt> 
<dd>LLVM libc++ Shared</dd> 
<dt><b><b>stlport_static</b></b></dt> 
<dd>STLport Static</dd> 
<dt><b><b>stlport_shared</b></b></dt> 
<dd>STLport Shared</dd>
</dl><p>The default value is <b>gnustl_static</b> on NDK versions that provide it and otherwise <b>c++_static</b>. Note that this default differs from the native NDK build system because CMake may be used to build projects for Android that are not natively implemented for it and use the C++ standard library.</p> <h3>CMAKE_APPLE_SILICON_PROCESSOR</h3>
<p>Added in version 3.19.2.</p>

<p>On Apple Silicon hosts running macOS, set this variable to tell CMake what architecture to use for <b>CMAKE_HOST_SYSTEM_PROCESSOR</b> &lt;#variable:CMAKE_HOST_SYSTEM_PROCESSOR&gt;. The value must be either <b>arm64</b> or <b>x86_64</b>.</p>
<p>The value of this variable should never be modified by project code. It is meant to be set as a cache entry provided by the user, e.g. via <b>-DCMAKE_APPLE_SILICON_PROCESSOR=...</b>.</p>
<p>See also the <b>CMAKE_APPLE_SILICON_PROCESSOR</b> &lt;#envvar:CMAKE_APPLE_SILICON_PROCESSOR&gt; environment variable.</p> <h3>CMAKE_ARCHIVE_OUTPUT_DIRECTORY</h3>
<p>Where to put all the ARCHIVE &lt;#archive-output-artifacts&gt; target files when built.</p>
<p>This variable is used to initialize the <b>ARCHIVE_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_DIRECTORY&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_ARCHIVE_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</h3>
<p>Added in version 3.3.</p>

<p>Where to put all the ARCHIVE &lt;#archive-output-artifacts&gt; target files when built for a specific configuration.</p>
<p>This variable is used to initialize the <b>ARCHIVE_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_DIRECTORY_&lt;CONFIG&gt;&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_AUTOGEN_BETTER_GRAPH_MULTI_CONFIG</h3>
<p>Added in version 3.29.</p>

<p>This variable is used to initialize the <b>AUTOGEN_BETTER_GRAPH_MULTI_CONFIG</b> &lt;#prop_tgt:AUTOGEN_BETTER_GRAPH_MULTI_CONFIG&gt; property on all targets as they are created. See that target property for additional information.</p>
<p>By default <b>CMAKE_AUTOGEN_BETTER_GRAPH_MULTI_CONFIG</b> is unset.</p> <h3>CMAKE_AUTOGEN_COMMAND_LINE_LENGTH_MAX</h3>
<p>Added in version 3.29.</p>

<p>Command line length limit for autogen targets, i.e. <b>moc</b> or <b>uic</b>, that triggers the use of response files on Windows instead of passing all arguments to the command line.</p>
<p>By default <b>CMAKE_AUTOGEN_COMMAND_LINE_LENGTH_MAX</b> is unset.</p> <h3>CMAKE_AUTOGEN_ORIGIN_DEPENDS</h3>
<p>Added in version 3.14.</p>

<p>Switch for forwarding origin target dependencies to the corresponding &lt;ORIGIN&gt;_autogen &lt;#origin-autogen&gt; targets.</p> <p><b>Note:</b></p> <p>If Qt 5.15 or later is used and the generator is either <b>Ninja</b> &lt;#generator:Ninja&gt; or Makefile Generators &lt;#makefile-generators&gt;, additional target dependencies are added to the &lt;ORIGIN&gt;_autogen_timestamp_deps &lt;#origin-autogen-timestamp-deps&gt; target instead of the &lt;ORIGIN&gt;_autogen &lt;#origin-autogen&gt; target.</p><p>This variable is used to initialize the <b>AUTOGEN_ORIGIN_DEPENDS</b> &lt;#prop_tgt:AUTOGEN_ORIGIN_DEPENDS&gt; property on all the targets. See that target property for additional information.</p>
<p>By default <b>CMAKE_AUTOGEN_ORIGIN_DEPENDS</b> is <b>ON</b>.</p> <h3>CMAKE_AUTOGEN_PARALLEL</h3>
<p>Added in version 3.11.</p>

<p>Number of parallel <b>moc</b> or <b>uic</b> processes to start when using <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; and <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt;.</p>
<p>This variable is used to initialize the <b>AUTOGEN_PARALLEL</b> &lt;#prop_tgt:AUTOGEN_PARALLEL&gt; property on all the targets. See that target property for additional information.</p>
<p>By default <b>CMAKE_AUTOGEN_PARALLEL</b> is unset.</p> <h3>CMAKE_AUTOGEN_USE_SYSTEM_INCLUDE</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>AUTOGEN_USE_SYSTEM_INCLUDE</b> &lt;#prop_tgt:AUTOGEN_USE_SYSTEM_INCLUDE&gt; property on all targets as they are created. See that target property for additional information.</p>
<p>By default <b>CMAKE_AUTOGEN_USE_SYSTEM_INCLUDE</b> is unset.</p> <h3>CMAKE_AUTOGEN_VERBOSE</h3>
<p>Added in version 3.13.</p>

<p>Sets the verbosity of <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt;, <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; and <b>AUTORCC</b> &lt;#prop_tgt:AUTORCC&gt;. A positive integer value or a true boolean value lets the <b>AUTO*</b> generators output additional processing information.</p>
<p>Setting <b>CMAKE_AUTOGEN_VERBOSE</b> has the same effect as setting the <b>VERBOSE</b> environment variable during generation (e.g. by calling <b>make VERBOSE=1</b>). The extra verbosity is limited to the <b>AUTO*</b> generators though.</p>
<p>By default <b>CMAKE_AUTOGEN_VERBOSE</b> is unset.</p> <h3>CMAKE_AUTOMOC</h3>
<p>Whether to handle <b>moc</b> automatically for Qt targets.</p>
<p>This variable is used to initialize the <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_AUTOMOC_COMPILER_PREDEFINES</h3>
<p>Added in version 3.10.</p>

<p>This variable is used to initialize the <b>AUTOMOC_COMPILER_PREDEFINES</b> &lt;#prop_tgt:AUTOMOC_COMPILER_PREDEFINES&gt; property on all the targets. See that target property for additional information.</p>
<p>By default it is ON.</p> <h3>CMAKE_AUTOMOC_DEPEND_FILTERS</h3>
<p>Added in version 3.9.</p>

<p>Filter definitions used by <b>CMAKE_AUTOMOC</b> &lt;#variable:CMAKE_AUTOMOC&gt; to extract file names from source code as additional dependencies for the <b>moc</b> file.</p>
<p>This variable is used to initialize the <b>AUTOMOC_DEPEND_FILTERS</b> &lt;#prop_tgt:AUTOMOC_DEPEND_FILTERS&gt; property on all the targets. See that target property for additional information.</p>
<p>By default it is empty.</p> <h3>CMAKE_AUTOMOC_EXECUTABLE</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>AUTOMOC_EXECUTABLE</b> &lt;#prop_tgt:AUTOMOC_EXECUTABLE&gt; property on all the targets. See that target property for additional information.</p>
<p>By default it is empty.</p> <h3>CMAKE_AUTOMOC_INCLUDE_DIRECTORIES</h3>
<p>Added in version 4.1.</p>

<p>Specifies zero or more include directories for AUTOMOC to pass explicitly to the Qt Meta‑Object Compiler (<b>moc</b>) instead of automatically discovering each target's include directories.</p>
<p>The directories listed here will replace any include paths discovered from target properties such as <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt;.</p>
<p>This variable is used to initialize the <b>AUTOMOC_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:AUTOMOC_INCLUDE_DIRECTORIES&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_AUTOMOC_MACRO_NAMES</h3>
<p>Added in version 3.10.</p>

<p>Semicolon-separated list &lt;#cmake-language-lists&gt; list of macro names used by <b>CMAKE_AUTOMOC</b> &lt;#variable:CMAKE_AUTOMOC&gt; to determine if a C++ file needs to be processed by <b>moc</b>.</p>
<p>This variable is used to initialize the <b>AUTOMOC_MACRO_NAMES</b> &lt;#prop_tgt:AUTOMOC_MACRO_NAMES&gt; property on all the targets. See that target property for additional information.</p>
<p>The default value is <b>Q_OBJECT;Q_GADGET;Q_NAMESPACE;Q_NAMESPACE_EXPORT</b>.</p> <h3>Example</h3>
<p>Let CMake know that source files that contain <b>CUSTOM_MACRO</b> must be <b>moc</b> processed as well:</p> 
<pre>set(CMAKE_AUTOMOC ON)
list(APPEND CMAKE_AUTOMOC_MACRO_NAMES &quot;CUSTOM_MACRO&quot;)
</pre>
<h3>CMAKE_AUTOMOC_MOC_OPTIONS</h3>
<p>Additional options for <b>moc</b> when using <b>CMAKE_AUTOMOC</b> &lt;#variable:CMAKE_AUTOMOC&gt;.</p>
<p>This variable is used to initialize the <b>AUTOMOC_MOC_OPTIONS</b> &lt;#prop_tgt:AUTOMOC_MOC_OPTIONS&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_AUTOMOC_PATH_PREFIX</h3>
<p>Added in version 3.16.</p>

<p>Whether to generate the <b>-p</b> path prefix option for <b>moc</b> on <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; enabled Qt targets.</p>
<p>This variable is used to initialize the <b>AUTOMOC_PATH_PREFIX</b> &lt;#prop_tgt:AUTOMOC_PATH_PREFIX&gt; property on all the targets. See that target property for additional information.</p>
<p>The default value is <b>OFF</b>.</p> <h3>CMAKE_AUTORCC</h3>
<p>Whether to handle <b>rcc</b> automatically for Qt targets.</p>
<p>This variable is used to initialize the <b>AUTORCC</b> &lt;#prop_tgt:AUTORCC&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_AUTORCC_EXECUTABLE</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>AUTORCC_EXECUTABLE</b> &lt;#prop_tgt:AUTORCC_EXECUTABLE&gt; property on all the targets. See that target property for additional information.</p>
<p>By default it is empty.</p> <h3>CMAKE_AUTORCC_OPTIONS</h3>
<p>Additional options for <b>rcc</b> when using <b>CMAKE_AUTORCC</b> &lt;#variable:CMAKE_AUTORCC&gt;.</p>
<p>This variable is used to initialize the <b>AUTORCC_OPTIONS</b> &lt;#prop_tgt:AUTORCC_OPTIONS&gt; property on all the targets. See that target property for additional information.</p> <h3>EXAMPLE</h3> 
<pre># ...
set(CMAKE_AUTORCC_OPTIONS &quot;--compress;9&quot;)
# ...
</pre>
<h3>CMAKE_AUTOUIC</h3>
<p>Whether to handle <b>uic</b> automatically for Qt targets.</p>
<p>This variable is used to initialize the <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_AUTOUIC_EXECUTABLE</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>AUTOUIC_EXECUTABLE</b> &lt;#prop_tgt:AUTOUIC_EXECUTABLE&gt; property on all the targets. See that target property for additional information.</p>
<p>By default it is empty.</p> <h3>CMAKE_AUTOUIC_OPTIONS</h3>
<p>Additional options for <b>uic</b> when using <b>CMAKE_AUTOUIC</b> &lt;#variable:CMAKE_AUTOUIC&gt;.</p>
<p>This variable is used to initialize the <b>AUTOUIC_OPTIONS</b> &lt;#prop_tgt:AUTOUIC_OPTIONS&gt; property on all the targets. See that target property for additional information.</p> <h3>EXAMPLE</h3> 
<pre># ...
set_property(CMAKE_AUTOUIC_OPTIONS &quot;--no-protection&quot;)
# ...
</pre>
<h3>CMAKE_AUTOUIC_SEARCH_PATHS</h3>
<p>Added in version 3.9.</p>

<p>Search path list used by <b>CMAKE_AUTOUIC</b> &lt;#variable:CMAKE_AUTOUIC&gt; to find included <b>.ui</b> files.</p>
<p>This variable is used to initialize the <b>AUTOUIC_SEARCH_PATHS</b> &lt;#prop_tgt:AUTOUIC_SEARCH_PATHS&gt; property on all the targets. See that target property for additional information.</p>
<p>By default it is empty.</p> <h3>CMAKE_BUILD_RPATH</h3>
<p>Added in version 3.8.</p>

<p>Semicolon-separated list &lt;#cmake-language-lists&gt; specifying runtime path (<b>RPATH</b>) entries to add to binaries linked in the build tree (for platforms that support it). The entries will <i>not</i> be used for binaries in the install tree. See also the <b>CMAKE_INSTALL_RPATH</b> &lt;#variable:CMAKE_INSTALL_RPATH&gt; variable.</p>
<p>This is used to initialize the <b>BUILD_RPATH</b> &lt;#prop_tgt:BUILD_RPATH&gt; target property for all targets.</p> <h3>CMAKE_BUILD_RPATH_USE_ORIGIN</h3>
<p>Added in version 3.14.</p>

<p>Whether to use relative paths for the build <b>RPATH</b>.</p>
<p>This is used to initialize the <b>BUILD_RPATH_USE_ORIGIN</b> &lt;#prop_tgt:BUILD_RPATH_USE_ORIGIN&gt; target property for all targets, see that property for more details.</p> <h3>CMAKE_BUILD_WITH_INSTALL_NAME_DIR</h3>
<p>Added in version 3.9.</p>

<p>Whether to use <b>INSTALL_NAME_DIR</b> &lt;#prop_tgt:INSTALL_NAME_DIR&gt; on targets in the build tree.</p>
<p>This variable is used to initialize the <b>BUILD_WITH_INSTALL_NAME_DIR</b> &lt;#prop_tgt:BUILD_WITH_INSTALL_NAME_DIR&gt; property on all targets.</p> <h3>CMAKE_BUILD_WITH_INSTALL_RPATH</h3>
<p>Use the install path for the <b>RPATH</b>.</p>
<p>Normally CMake uses the build tree for the <b>RPATH</b> when building executables etc on systems that use <b>RPATH</b>. When the software is installed the executables etc are relinked by CMake to have the install <b>RPATH</b>. If this variable is set to true then the software is always built with the install path for the <b>RPATH</b> and does not need to be relinked when installed.</p>
<p>This is used to initialize the <b>BUILD_WITH_INSTALL_RPATH</b> &lt;#prop_tgt:BUILD_WITH_INSTALL_RPATH&gt; target property for all targets.</p> <h3>CMAKE_COMPILE_PDB_OUTPUT_DIRECTORY</h3>
<p>Added in version 3.1.</p>

<p>Output directory for MS debug symbol <b>.pdb</b> files generated by the compiler while building source files.</p>
<p>This variable is used to initialize the <b>COMPILE_PDB_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:COMPILE_PDB_OUTPUT_DIRECTORY&gt; property on all the targets.</p> <h3>CMAKE_COMPILE_PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</h3>
<p>Added in version 3.1.</p>

<p>Per-configuration output directory for MS debug symbol <b>.pdb</b> files generated by the compiler while building source files.</p>
<p>This is a per-configuration version of <b>CMAKE_COMPILE_PDB_OUTPUT_DIRECTORY</b> &lt;#variable:CMAKE_COMPILE_PDB_OUTPUT_DIRECTORY&gt;. This variable is used to initialize the <b>COMPILE_PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</b> &lt;#prop_tgt:COMPILE_PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;&gt; property on all the targets.</p> <h3>CMAKE_COMPILE_WARNING_AS_ERROR</h3>
<p>Added in version 3.24.</p>

<p>Specify whether to treat warnings on compile as errors.</p>
<p>This variable is used to initialize the <b>COMPILE_WARNING_AS_ERROR</b> &lt;#prop_tgt:COMPILE_WARNING_AS_ERROR&gt; property on all the targets.</p> <h3>CMAKE_&lt;CONFIG&gt;_POSTFIX</h3>
<p>Default filename postfix for libraries under configuration <b>&lt;CONFIG&gt;</b>.</p>
<p>When a non-executable target is created its <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target property is initialized with the value of this variable if it is set.</p> <h3>CMAKE_CROSS_CONFIGS</h3>
<p>Added in version 3.17.</p>

<p>Specifies a semicolon-separated list &lt;#cmake-language-lists&gt; of configurations available from all <b>build-&lt;Config&gt;.ninja</b> files in the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator. This variable activates cross-config mode. Targets from each config specified in this variable can be built from any <b>build-&lt;Config&gt;.ninja</b> file. Custom commands will use the configuration native to <b>build-&lt;Config&gt;.ninja</b>. If it is set to <b>all</b>, all configurations from <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; are cross-configs. If it is not specified, or empty, each <b>build-&lt;Config&gt;.ninja</b> file will only contain build rules for its own configuration.</p>
<p>The value of this variable must be a subset of <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt;.</p> <h3>CMAKE_CTEST_ARGUMENTS</h3>
<p>Added in version 3.17.</p>

<p>Set this to a semicolon-separated list &lt;#cmake-language-lists&gt; of command-line arguments to pass to <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; when running tests through the <b>test</b> (or <b>RUN_TESTS</b>) target of the generated build system.</p> <h3>CMAKE_CUDA_RESOLVE_DEVICE_SYMBOLS</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>CUDA_RESOLVE_DEVICE_SYMBOLS</b> &lt;#prop_tgt:CUDA_RESOLVE_DEVICE_SYMBOLS&gt; target property when defined. By default this variable is not defined.</p>
<p>This variable is used to initialize the property on each target as it is created.</p> <h3>CMAKE_CUDA_RUNTIME_LIBRARY</h3>
<p>Added in version 3.17.</p>

<p>Select the CUDA runtime library for use when compiling and linking CUDA. This variable is used to initialize the <b>CUDA_RUNTIME_LIBRARY</b> &lt;#prop_tgt:CUDA_RUNTIME_LIBRARY&gt; property on all targets as they are created.</p>
<p>The allowed case insensitive values are:</p> <dl> 
<dt><b><b>None</b></b></dt> 
<dd>Link with <b>-cudart=none</b> or equivalent flag(s) to use no CUDA runtime library.</dd> 
<dt><b><b>Shared</b></b></dt> 
<dd>Link with <b>-cudart=shared</b> or equivalent flag(s) to use a dynamically-linked CUDA runtime library.</dd> 
<dt><b><b>Static</b></b></dt> 
<dd>Link with <b>-cudart=static</b> or equivalent flag(s) to use a statically-linked CUDA runtime library.</dd>
</dl><p>Contents of <b>CMAKE_CUDA_RUNTIME_LIBRARY</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>
<p>If this variable is not set then the <b>CUDA_RUNTIME_LIBRARY</b> &lt;#prop_tgt:CUDA_RUNTIME_LIBRARY&gt; target property will not be set automatically. If that property is not set then CMake uses an appropriate default value based on the compiler to select the CUDA runtime library.</p>
<p><b>Note:</b></p> <p>This property has effect only when the <b>CUDA</b> language is enabled. To control the CUDA runtime linking when only using the CUDA SDK with the <b>C</b> or <b>C++</b> language we recommend using the <b>FindCUDAToolkit</b> &lt;#module:FindCUDAToolkit&gt; module.</p><h3>CMAKE_CUDA_SEPARABLE_COMPILATION</h3>
<p>Added in version 3.11.</p>

<p>Default value for <b>CUDA_SEPARABLE_COMPILATION</b> &lt;#prop_tgt:CUDA_SEPARABLE_COMPILATION&gt; target property. This variable is used to initialize the property on each target as it is created.</p> <h3>CMAKE_CXX_MODULE_STD</h3>
<p>Added in version 3.30.</p>

<p>Whether to add utility targets as dependencies to targets with at least <b>cxx_std_23</b> or not.</p>
<p><b>Note:</b></p> <p>This setting is meaningful only when experimental support for <b>import</b> <b>std;</b> has been enabled by the <b>CMAKE_EXPERIMENTAL_CXX_IMPORT_STD</b> gate.</p><p>This variable is used to initialize the <b>CXX_MODULE_STD</b> &lt;#prop_tgt:CXX_MODULE_STD&gt; property on all targets. See that target property for additional information.</p> <h3>CMAKE_CXX_SCAN_FOR_MODULES</h3>
<p>Added in version 3.28.</p>

<p>Whether to scan C++ source files for module dependencies.</p>
<p>This variable is used to initialize the <b>CXX_SCAN_FOR_MODULES</b> &lt;#prop_tgt:CXX_SCAN_FOR_MODULES&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_DEBUG_POSTFIX</h3>
<p>See variable <b>CMAKE_&lt;CONFIG&gt;_POSTFIX</b> &lt;#variable:CMAKE_&lt;CONFIG&gt;_POSTFIX&gt;.</p>
<p>This variable is a special case of the more-general <b>CMAKE_&lt;CONFIG&gt;_POSTFIX</b> &lt;#variable:CMAKE_&lt;CONFIG&gt;_POSTFIX&gt; variable for the <b>DEBUG</b> configuration.</p> <h3>CMAKE_DEBUGGER_WORKING_DIRECTORY</h3>
<p>Added in version 4.0.</p>

<p>This variable is used to initialize the <b>DEBUGGER_WORKING_DIRECTORY</b> &lt;#prop_tgt:DEBUGGER_WORKING_DIRECTORY&gt; property on each target as it is created. See that target property for additional information.</p> <h3>CMAKE_DEFAULT_BUILD_TYPE</h3>
<p>Added in version 3.17.</p>

<p>Specifies the configuration to use by default in a <b>build.ninja</b> file in the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator. If this variable is specified, <b>build.ninja</b> uses build rules from <b>build-&lt;Config&gt;.ninja</b> by default. All custom commands are executed with this configuration. If the variable is not specified, the first item from <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; is used instead.</p>
<p>The value of this variable must be one of the items from <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt;.</p> <h3>CMAKE_DEFAULT_CONFIGS</h3>
<p>Added in version 3.17.</p>

<p>Specifies a semicolon-separated list &lt;#cmake-language-lists&gt; of configurations to build for a target in <b>build.ninja</b> if no <b>:&lt;Config&gt;</b> suffix is specified in the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator. If it is set to <b>all</b>, all configurations from <b>CMAKE_CROSS_CONFIGS</b> &lt;#variable:CMAKE_CROSS_CONFIGS&gt; are used. If it is not specified, it defaults to <b>CMAKE_DEFAULT_BUILD_TYPE</b> &lt;#variable:CMAKE_DEFAULT_BUILD_TYPE&gt;.</p>
<p>For example, if you set <b>CMAKE_DEFAULT_BUILD_TYPE</b> &lt;#variable:CMAKE_DEFAULT_BUILD_TYPE&gt; to <b>Release</b>, but set <b>CMAKE_DEFAULT_CONFIGS</b> to <b>Debug</b> or <b>all</b>, all <b>&lt;target&gt;</b> aliases in <b>build.ninja</b> will resolve to <b>&lt;target&gt;:Debug</b> or <b>&lt;target&gt;:all</b>, but custom commands will still use the <b>Release</b> configuration.</p>
<p>The value of this variable must be a subset of <b>CMAKE_CROSS_CONFIGS</b> &lt;#variable:CMAKE_CROSS_CONFIGS&gt; or be the same as <b>CMAKE_DEFAULT_BUILD_TYPE</b> &lt;#variable:CMAKE_DEFAULT_BUILD_TYPE&gt;. It must not be specified if <b>CMAKE_DEFAULT_BUILD_TYPE</b> &lt;#variable:CMAKE_DEFAULT_BUILD_TYPE&gt; or <b>CMAKE_CROSS_CONFIGS</b> &lt;#variable:CMAKE_CROSS_CONFIGS&gt; is not used.</p> <h3>CMAKE_DEPENDS_USE_COMPILER</h3>
<p>Added in version 3.20.</p>

<p>For the Makefile Generators &lt;#makefile-generators&gt;, source dependencies are now, for a selection of compilers, generated by the compiler itself. By defining this variable with value <b>FALSE</b>, you can restore the legacy behavior (i.e. using CMake for dependencies discovery).</p> <h3>CMAKE_DISABLE_PRECOMPILE_HEADERS</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>DISABLE_PRECOMPILE_HEADERS</b> &lt;#prop_tgt:DISABLE_PRECOMPILE_HEADERS&gt; of targets.</p>
<p>By default <b>CMAKE_DISABLE_PRECOMPILE_HEADERS</b> is <b>OFF</b>.</p> <h3>CMAKE_DLL_NAME_WITH_SOVERSION</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>DLL_NAME_WITH_SOVERSION</b> &lt;#prop_tgt:DLL_NAME_WITH_SOVERSION&gt; property on shared library targets for the Windows platform, which is selected when the <b>WIN32</b> &lt;#variable:WIN32&gt; variable is set.</p>
<p>See this target property for additional information.</p>
<p>Please note that setting this variable has no effect if versioned filenames are globally disabled with the <b>CMAKE_PLATFORM_NO_VERSIONED_SONAME</b> &lt;#variable:CMAKE_PLATFORM_NO_VERSIONED_SONAME&gt; variable.</p> <h3>CMAKE_EXECUTABLE_ENABLE_EXPORTS</h3>
<p>Added in version 3.27.</p>

<p>Specify whether executables export symbols for loadable modules.</p>
<p>This variable is used to initialize the <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; target property for executable targets when they are created by calls to the <b>add_executable()</b> &lt;#command:add_executable&gt; command. See the property documentation for details.</p>
<p>This variable supersedes the <b>CMAKE_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_ENABLE_EXPORTS&gt; variable.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CMAKE_SHARED_LIBRARY_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_SHARED_LIBRARY_ENABLE_EXPORTS&gt; variable.</dd>
</dl><h3>CMAKE_EXE_LINKER_FLAGS</h3>
<p>Linker flags to be used to create executables.</p>
<p>These flags will be used by the linker when creating an executable for all build configurations.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable. See policy <b>CMP0181</b> &lt;#policy:CMP0181&gt;.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;&gt;</dd>
</dl><h3>CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;</h3>
<p>Flags to be used when linking an executable.</p>
<p>These flags will be used by the linker when creating an executable for the <b>&lt;CONFIG&gt;</b> configuration.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable. See policy <b>CMP0181</b> &lt;#policy:CMP0181&gt;.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>CMAKE_EXE_LINKER_FLAGS</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS&gt;</dd>
</dl><h3>CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also <b>CMAKE_EXE_LINKER_FLAGS_INIT</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS_INIT&gt;.</p> <h3>CMAKE_EXE_LINKER_FLAGS_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_EXE_LINKER_FLAGS</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also the configuration-specific variable <b>CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;_INIT&gt;.</p> <h3>CMAKE_EXPORT_FIND_PACKAGE_NAME</h3>
<p><b>Note:</b></p> <p>Experimental. Gated by <b>CMAKE_EXPERIMENTAL_EXPORT_PACKAGE_DEPENDENCIES</b>.</p><p>Initializes the value of <b>EXPORT_FIND_PACKAGE_NAME</b> &lt;#prop_tgt:EXPORT_FIND_PACKAGE_NAME&gt;.</p> <h3>CMAKE_FOLDER</h3>
<p>Added in version 3.12.</p>

<p>Set the folder name. Use to organize targets in an IDE.</p>
<p>This variable is used to initialize the <b>FOLDER</b> &lt;#prop_tgt:FOLDER&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_Fortran_FORMAT</h3>
<p>Set to <b>FIXED</b> or <b>FREE</b> to indicate the Fortran source layout.</p>
<p>This variable is used to initialize the <b>Fortran_FORMAT</b> &lt;#prop_tgt:Fortran_FORMAT&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_Fortran_MODULE_DIRECTORY</h3>
<p>Fortran module output directory.</p>
<p>This variable is used to initialize the <b>Fortran_MODULE_DIRECTORY</b> &lt;#prop_tgt:Fortran_MODULE_DIRECTORY&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_Fortran_PREPROCESS</h3>
<p>Added in version 3.18.</p>

<p>Default value for <b>Fortran_PREPROCESS</b> &lt;#prop_tgt:Fortran_PREPROCESS&gt; of targets.</p>
<p>This variable is used to initialize the <b>Fortran_PREPROCESS</b> &lt;#prop_tgt:Fortran_PREPROCESS&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_FRAMEWORK</h3>
<p>Added in version 3.15.</p>

<p>Default value for <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; of targets.</p>
<p>This variable is used to initialize the <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;</h3>
<p>Added in version 3.18.</p>

<p>Default framework filename postfix under configuration <b>&lt;CONFIG&gt;</b> when using a multi-config generator.</p>
<p>When a framework target is created its <b>FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;</b> &lt;#prop_tgt:FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;&gt; target property is initialized with the value of this variable if it is set.</p> <h3>CMAKE_GHS_NO_SOURCE_GROUP_FILE</h3>
<p>Added in version 3.14.</p>

<p><b>ON</b> / <b>OFF</b> boolean to control if the project file for a target should be one single file or multiple files. Refer to <b>GHS_NO_SOURCE_GROUP_FILE</b> &lt;#prop_tgt:GHS_NO_SOURCE_GROUP_FILE&gt; for further details.</p> <h3>CMAKE_GLOBAL_AUTOGEN_TARGET</h3>
<p>Added in version 3.14.</p>

<p>Switch to enable generation of a global <b>autogen</b> target.</p>
<p>When <b>CMAKE_GLOBAL_AUTOGEN_TARGET</b> is enabled, a custom target <b>autogen</b> is generated. This target depends on all <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; and <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; generated &lt;ORIGIN&gt;_autogen &lt;#origin-autogen&gt; targets in the project. By building the global <b>autogen</b> target, all <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; and <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; files in the project will be generated.</p>
<p>The name of the global <b>autogen</b> target can be changed by setting <b>CMAKE_GLOBAL_AUTOGEN_TARGET_NAME</b> &lt;#variable:CMAKE_GLOBAL_AUTOGEN_TARGET_NAME&gt;.</p>
<p>By default <b>CMAKE_GLOBAL_AUTOGEN_TARGET</b> is unset.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)&gt; manual for more information on using CMake with Qt.</p>
<p><b>Note:</b></p> <p>&lt;ORIGIN&gt;_autogen &lt;#origin-autogen&gt; targets by default inherit their origin target's dependencies. This might result in unintended dependency target builds when only &lt;ORIGIN&gt;_autogen &lt;#origin-autogen&gt; targets are built. A solution is to disable <b>AUTOGEN_ORIGIN_DEPENDS</b> &lt;#prop_tgt:AUTOGEN_ORIGIN_DEPENDS&gt; on the respective origin targets.</p><h3>CMAKE_GLOBAL_AUTOGEN_TARGET_NAME</h3>
<p>Added in version 3.14.</p>

<p>Change the name of the global <b>autogen</b> target.</p>
<p>When <b>CMAKE_GLOBAL_AUTOGEN_TARGET</b> &lt;#variable:CMAKE_GLOBAL_AUTOGEN_TARGET&gt; is enabled, a global custom target named <b>autogen</b> is created. <b>CMAKE_GLOBAL_AUTOGEN_TARGET_NAME</b> allows to set a different name for that target.</p>
<p>By default <b>CMAKE_GLOBAL_AUTOGEN_TARGET_NAME</b> is unset.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)&gt; manual for more information on using CMake with Qt.</p> <h3>CMAKE_GLOBAL_AUTORCC_TARGET</h3>
<p>Added in version 3.14.</p>

<p>Switch to enable generation of a global <b>autorcc</b> target.</p>
<p>When <b>CMAKE_GLOBAL_AUTORCC_TARGET</b> is enabled, a custom target <b>autorcc</b> is generated. This target depends on all <b>AUTORCC</b> &lt;#prop_tgt:AUTORCC&gt; generated <b>&lt;ORIGIN&gt;_arcc_&lt;QRC&gt;</b> targets in the project. By building the global <b>autorcc</b> target, all <b>AUTORCC</b> &lt;#prop_tgt:AUTORCC&gt; files in the project will be generated.</p>
<p>The name of the global <b>autorcc</b> target can be changed by setting <b>CMAKE_GLOBAL_AUTORCC_TARGET_NAME</b> &lt;#variable:CMAKE_GLOBAL_AUTORCC_TARGET_NAME&gt;.</p>
<p>By default <b>CMAKE_GLOBAL_AUTORCC_TARGET</b> is unset.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)&gt; manual for more information on using CMake with Qt.</p> <h3>CMAKE_GLOBAL_AUTORCC_TARGET_NAME</h3>
<p>Added in version 3.14.</p>

<p>Change the name of the global <b>autorcc</b> target.</p>
<p>When <b>CMAKE_GLOBAL_AUTORCC_TARGET</b> &lt;#variable:CMAKE_GLOBAL_AUTORCC_TARGET&gt; is enabled, a global custom target named <b>autorcc</b> is created. <b>CMAKE_GLOBAL_AUTORCC_TARGET_NAME</b> allows to set a different name for that target.</p>
<p>By default <b>CMAKE_GLOBAL_AUTORCC_TARGET_NAME</b> is unset.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-qt/">cmake-qt</a>(7)&gt; manual for more information on using CMake with Qt.</p> <h3>CMAKE_GNUtoMS</h3>
<p>Convert GNU import libraries (<b>.dll.a</b>) to MS format (<b>.lib</b>).</p>
<p>This variable is used to initialize the <b>GNUtoMS</b> &lt;#prop_tgt:GNUtoMS&gt; property on targets when they are created. See that target property for additional information.</p> <h3>CMAKE_INCLUDE_CURRENT_DIR</h3>
<p>Automatically add the current source and build directories to the include path.</p>
<p>If this variable is enabled, CMake automatically adds <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt; and <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt; to the include path for each directory. These additional include directories do not propagate down to subdirectories. This is useful mainly for out-of-source builds, where files generated into the build tree are included by files located in the source tree.</p>
<p>By default <b>CMAKE_INCLUDE_CURRENT_DIR</b> is <b>OFF</b>.</p> <h3>CMAKE_INCLUDE_CURRENT_DIR_IN_INTERFACE</h3>
<p>Automatically add the current source and build directories to the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; target property.</p>
<p>If this variable is enabled, CMake automatically adds for each shared library target, static library target, module target and executable target, <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt; and <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt; to the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; target property. By default <b>CMAKE_INCLUDE_CURRENT_DIR_IN_INTERFACE</b> is <b>OFF</b>.</p> <h3>CMAKE_INSTALL_NAME_DIR</h3>
<p>Directory name for installed targets on Apple platforms.</p>
<p><b>CMAKE_INSTALL_NAME_DIR</b> is used to initialize the <b>INSTALL_NAME_DIR</b> &lt;#prop_tgt:INSTALL_NAME_DIR&gt; property on all targets. See that target property for more information.</p> <h3>CMAKE_INSTALL_OBJECT_NAME_STRATEGY</h3>
<p>Added in version 4.2.</p>

<p>Strategy to use for naming installed object files.</p>
<p><b>CMAKE_INSTALL_OBJECT_NAME_STRATEGY</b> is used to initialize the <b>INSTALL_OBJECT_NAME_STRATEGY</b> &lt;#prop_tgt:INSTALL_OBJECT_NAME_STRATEGY&gt; property on all targets. See that target property for more information.</p> <h3>CMAKE_INSTALL_OBJECT_ONLY_USE_DESTINATION</h3>
<p>Added in version 4.2.</p>

<p>Controls whether the <b>install(DESTINATION)</b> for object libraries is used as-is or supplemented with conflict-avoiding subdirectories.</p>
<p><b>CMAKE_INSTALL_OBJECT_ONLY_USE_DESTINATION</b> is used to initialize the <b>INSTALL_OBJECT_ONLY_USE_DESTINATION</b> &lt;#prop_tgt:INSTALL_OBJECT_ONLY_USE_DESTINATION&gt; property on all targets. See that target property for more information.</p> <h3>CMAKE_INSTALL_REMOVE_ENVIRONMENT_RPATH</h3>
<p>Added in version 3.16.</p>

<p>Sets the default for whether toolchain-defined rpaths should be removed during installation.</p>
<p><b>CMAKE_INSTALL_REMOVE_ENVIRONMENT_RPATH</b> is a boolean that provides the default value for the <b>INSTALL_REMOVE_ENVIRONMENT_RPATH</b> &lt;#prop_tgt:INSTALL_REMOVE_ENVIRONMENT_RPATH&gt; property of all subsequently created targets.</p> <h3>CMAKE_INSTALL_RPATH</h3>
<p>The rpath to use for installed targets.</p>
<p>A semicolon-separated list specifying the rpath to use in installed targets (for platforms that support it). This is used to initialize the target property <b>INSTALL_RPATH</b> &lt;#prop_tgt:INSTALL_RPATH&gt; for all targets.</p> <h3>CMAKE_INSTALL_RPATH_USE_LINK_PATH</h3>
<p>Add paths to linker search and installed rpath.</p>
<p><b>CMAKE_INSTALL_RPATH_USE_LINK_PATH</b> is a boolean that if set to <b>True</b> will append to the runtime search path (rpath) of installed binaries any directories outside the project that are in the linker search path or contain linked library files. The directories are appended after the value of the <b>INSTALL_RPATH</b> &lt;#prop_tgt:INSTALL_RPATH&gt; target property.</p>
<p>This variable is used to initialize the target property <b>INSTALL_RPATH_USE_LINK_PATH</b> &lt;#prop_tgt:INSTALL_RPATH_USE_LINK_PATH&gt; for all targets.</p> <h3>CMAKE_INTERPROCEDURAL_OPTIMIZATION</h3>
<p>Added in version 3.9.</p>

<p>Default value for <b>INTERPROCEDURAL_OPTIMIZATION</b> &lt;#prop_tgt:INTERPROCEDURAL_OPTIMIZATION&gt; of targets.</p>
<p>This variable is used to initialize the <b>INTERPROCEDURAL_OPTIMIZATION</b> &lt;#prop_tgt:INTERPROCEDURAL_OPTIMIZATION&gt; property on all the targets. See that target property for additional information.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CMAKE_INTERPROCEDURAL_OPTIMIZATION_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_INTERPROCEDURAL_OPTIMIZATION_&lt;CONFIG&gt;&gt; variable.</dd>
</dl><h3>CMAKE_INTERPROCEDURAL_OPTIMIZATION_&lt;CONFIG&gt;</h3>
<p>Added in version 3.9.</p>

<p>Default value for <b>INTERPROCEDURAL_OPTIMIZATION_&lt;CONFIG&gt;</b> &lt;#prop_tgt:INTERPROCEDURAL_OPTIMIZATION_&lt;CONFIG&gt;&gt; of targets.</p>
<p>This variable is used to initialize the <b>INTERPROCEDURAL_OPTIMIZATION_&lt;CONFIG&gt;</b> &lt;#prop_tgt:INTERPROCEDURAL_OPTIMIZATION_&lt;CONFIG&gt;&gt; property on all the targets. See that target property for additional information.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CMAKE_INTERPROCEDURAL_OPTIMIZATION</b> &lt;#variable:CMAKE_INTERPROCEDURAL_OPTIMIZATION&gt; variable.</dd>
</dl><h3>CMAKE_&lt;LANG&gt;_CLANG_TIDY</h3>
<p>Added in version 3.6.</p>

<p>Default value for <b>&lt;LANG&gt;_CLANG_TIDY</b> &lt;#prop_tgt:&lt;LANG&gt;_CLANG_TIDY&gt; target property when <b>&lt;LANG&gt;</b> is <b>C</b>, <b>CXX</b>, <b>OBJC</b> or <b>OBJCXX</b>.</p>
<p>This variable is used to initialize the property on each target as it is created. For example:</p> 
<pre>set(CMAKE_CXX_CLANG_TIDY clang-tidy -checks=-*,readability-*)
add_executable(foo foo.cxx)
</pre>
<h3>CMAKE_&lt;LANG&gt;_CLANG_TIDY_EXPORT_FIXES_DIR</h3>
<p>Added in version 3.26.</p>

<p>Default value for <b>&lt;LANG&gt;_CLANG_TIDY_EXPORT_FIXES_DIR</b> &lt;#prop_tgt:&lt;LANG&gt;_CLANG_TIDY_EXPORT_FIXES_DIR&gt; target property when <b>&lt;LANG&gt;</b> is <b>C</b>, <b>CXX</b>, <b>OBJC</b> or <b>OBJCXX</b>.</p>
<p>This variable is used to initialize the property on each target as it is created. For example:</p> 
<pre>set(CMAKE_CXX_CLANG_TIDY_EXPORT_FIXES_DIR clang-tidy-fixes)
add_executable(foo foo.cxx)
</pre>
<h3>CMAKE_&lt;LANG&gt;_COMPILER_LAUNCHER</h3>
<p>Added in version 3.4.</p>

<p>Default value for <b>&lt;LANG&gt;_COMPILER_LAUNCHER</b> &lt;#prop_tgt:&lt;LANG&gt;_COMPILER_LAUNCHER&gt; target property. This variable is used to initialize the property on each target as it is created. This is done only when <b>&lt;LANG&gt;</b> is <b>C</b>, <b>CXX</b>, <b>Fortran</b>, <b>HIP</b>, <b>ISPC</b>, <b>OBJC</b>, <b>OBJCXX</b>, or <b>CUDA</b>.</p>
<p>This variable is initialized to the <b>CMAKE_&lt;LANG&gt;_COMPILER_LAUNCHER</b> &lt;#envvar:CMAKE_&lt;LANG&gt;_COMPILER_LAUNCHER&gt; environment variable if it is set.</p> <h3>CMAKE_&lt;LANG&gt;_CPPCHECK</h3>
<p>Added in version 3.10.</p>

<p>Default value for <b>&lt;LANG&gt;_CPPCHECK</b> &lt;#prop_tgt:&lt;LANG&gt;_CPPCHECK&gt; target property. This variable is used to initialize the property on each target as it is created. This is done only when <b>&lt;LANG&gt;</b> is <b>C</b> or <b>CXX</b>.</p> <h3>CMAKE_&lt;LANG&gt;_CPPLINT</h3>
<p>Added in version 3.8.</p>

<p>Default value for <b>&lt;LANG&gt;_CPPLINT</b> &lt;#prop_tgt:&lt;LANG&gt;_CPPLINT&gt; target property. This variable is used to initialize the property on each target as it is created. This is done only when <b>&lt;LANG&gt;</b> is <b>C</b> or <b>CXX</b>.</p> <h3>CMAKE_&lt;LANG&gt;_ICSTAT</h3>
<p>Added in version 4.1.</p>

<p>Default value for <b>&lt;LANG&gt;_ICSTAT</b> &lt;#prop_tgt:&lt;LANG&gt;_ICSTAT&gt; target property. This variable is used to initialize the property on each target as it is created. This is done only when <b>&lt;LANG&gt;</b> is <b>C</b> or <b>CXX</b>.</p> <h3>CMAKE_&lt;LANG&gt;_INCLUDE_WHAT_YOU_USE</h3>
<p>Added in version 3.3.</p>

<p>Default value for <b>&lt;LANG&gt;_INCLUDE_WHAT_YOU_USE</b> &lt;#prop_tgt:&lt;LANG&gt;_INCLUDE_WHAT_YOU_USE&gt; target property. This variable is used to initialize the property on each target as it is created. This is done only when <b>&lt;LANG&gt;</b> is <b>C</b> or <b>CXX</b>.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_DEF_FILE_FLAG</h3>
<p>Added in version 4.1.</p>

<p>Linker flag to be used to specify a <b>.def</b> file for dll creation with the toolchain for language <b>&lt;LANG&gt;</b>.</p>
<p>CMake sets this variable automatically during toolchain inspection by calls to the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; commands.</p>
<p>If the <b>CMAKE_&lt;LANG&gt;_LINK_DEF_FILE_FLAG</b> variable is defined, it takes precedence over the language-agnostic <b>CMAKE_LINK_DEF_FILE_FLAG</b> &lt;#variable:CMAKE_LINK_DEF_FILE_FLAG&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;</h3>
<p>Added in version 3.24.</p>

<p>This variable defines how to link a group of libraries for the specified <b>&lt;FEATURE&gt;</b> when a <b>LINK_GROUP</b> &lt;#genex:LINK_GROUP&gt; generator expression is used and the link language for the target is <b>&lt;LANG&gt;</b>. For this variable to have any effect, the associated <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable must be set to true.</p>
<p>The <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;&gt; variable should be defined instead for features that are independent of the link language.</p>
<p>Feature names are case-sensitive and may only contain letters, numbers and underscores. Feature names defined in all uppercase are reserved for CMake's own built-in features (see Predefined Features further below).</p> <h3>Feature Definitions</h3>
<p>A group feature definition is a list that contains exactly two elements:</p> 
<pre>&lt;PREFIX&gt; &lt;SUFFIX&gt;
</pre>
<p>On the linker command line, <b>&lt;PREFIX&gt;</b> will precede the list of libraries in the group and <b>&lt;SUFFIX&gt;</b> will follow after.</p>
<p>For the elements of this variable, the <b>LINKER:</b> prefix can be used.</p>
<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix can be specified as part of a <b>SHELL:</b> prefix expression.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><h3>Examples</h3> <h3>Solving cross-references between two static libraries</h3>
<p>A project may define two or more static libraries which have circular dependencies between them. In order for the linker to resolve all symbols at link time, it may need to search repeatedly among the libraries until no new undefined references are created. Different linkers use different syntax for achieving this. The following example shows how this may be implemented for some linkers. Note that this is for illustration purposes only. Projects should use the built-in <b>RESCAN</b> group feature instead (see Predefined Features), which provides a more complete and more robust implementation of this functionality.</p> 
<pre>set(CMAKE_C_LINK_GROUP_USING_cross_refs_SUPPORTED TRUE)
if(CMAKE_C_COMPILER_ID STREQUAL &quot;GNU&quot; AND CMAKE_SYSTEM_NAME STREQUAL &quot;Linux&quot;)
  set(CMAKE_C_LINK_GROUP_USING_cross_refs
    &quot;LINKER:--start-group&quot;
    &quot;LINKER:--end-group&quot;
  )
elseif(CMAKE_C_COMPILER_ID STREQUAL &quot;SunPro&quot; AND CMAKE_SYSTEM_NAME STREQUAL &quot;SunOS&quot;)
  set(CMAKE_C_LINK_GROUP_USING_cross_refs
    &quot;LINKER:-z,rescan-start&quot;
    &quot;LINKER:-z,rescan-end&quot;
  )
else()
  # feature not yet supported for the other environments
  set(CMAKE_C_LINK_GROUP_USING_cross_refs_SUPPORTED FALSE)
endif()
add_library(lib1 STATIC ...)
add_library(lib2 SHARED ...)
if(CMAKE_C_LINK_GROUP_USING_cross_refs_SUPPORTED)
  target_link_libraries(lib2 PRIVATE &quot;$&lt;LINK_GROUP:cross_refs,lib1,external&gt;&quot;)
else()
  target_link_libraries(lib2 PRIVATE lib1 external)
endif()
</pre>
<p>CMake will generate the following linker command line fragments when linking <b>lib2</b>:</p> <ul> <li><b>GNU</b>: <b>-Wl,--start-group /path/to/lib1.a -lexternal -Wl,--end-group</b></li> <li><b>SunPro</b>: <b>-Wl,-z,rescan-start /path/to/lib1.a -lexternal -Wl,-z,rescan-end</b></li>
</ul><h3>Predefined Features</h3>
<p>The following built-in group features are pre-defined by CMake:</p> <dl> 
<dt><b><b>RESCAN</b></b></dt> 
<dd>Some linkers are single-pass only. For such linkers, circular references between libraries typically result in unresolved symbols. This feature instructs the linker to search the specified static libraries repeatedly until no new undefined references are created. <p>Normally, a static library is searched only once in the order that it is specified on the command line. If a symbol in that library is needed to resolve an undefined symbol referred to by an object in a library that appears later on the command line, the linker would not be able to resolve that reference. By grouping the static libraries with the <b>RESCAN</b> feature, they will all be searched repeatedly until all possible references are resolved. This will use linker options like <b>--start-group</b> and <b>--end-group</b>, or on SunOS, <b>-z rescan-start</b> and <b>-z rescan-end</b>.</p> <p>Using this feature has a significant performance cost. It is best to use it only when there are unavoidable circular references between two or more static libraries.</p> <p>This feature is available when using toolchains that target Linux, BSD, and SunOS. It can also be used when targeting Windows platforms if the GNU toolchain is used.</p> </dd>
</dl><h3>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</h3>
<p>Added in version 3.24.</p>

<p>This variable specifies whether the <b>&lt;FEATURE&gt;</b> is supported for the link language <b>&lt;LANG&gt;</b>. If this variable is true, then the <b>&lt;FEATURE&gt;</b> must be defined by <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;&gt;, and the more generic <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; and <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;&gt; variables are not used.</p>
<p>If <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> is false or is not set, then the <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable will determine whether <b>&lt;FEATURE&gt;</b> is deemed to be supported.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</h3>
<p>Added in version 3.30.</p>

<p>This variable defines the semantics of the specified link library <b>&lt;FEATURE&gt;</b> when linking with the link language <b>&lt;LANG&gt;</b>. It takes precedence over <b>CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; if that variable is also defined for the same <b>&lt;FEATURE&gt;</b>, but otherwise has similar effects. See <b>CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; for further details.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_FILE_FLAG</h3>
<p>Added in version 3.16.</p>

<p>Language-specific flag to be used to link a library specified by a path to its file.</p>
<p>The flag will be used before a library file path is given to the linker. This is needed only on very few platforms.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_FLAG</h3>
<p>Added in version 3.16.</p>

<p>Flag to be used to link a library into a shared library or executable.</p>
<p>This flag will be used to specify a library to link to a shared library or an executable for the specific language. On most compilers this is <b>-l</b>.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;</h3>
<p>Added in version 3.24.</p>

<p>This variable defines how to link a library or framework for the specified <b>&lt;FEATURE&gt;</b> when a <b>LINK_LIBRARY</b> &lt;#genex:LINK_LIBRARY&gt; generator expression is used and the link language for the target is <b>&lt;LANG&gt;</b>. For this variable to have any effect, the associated <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable must be set to true.</p>
<p>The <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt; variable should be defined instead for features that are independent of the link language.</p>
<p>Feature names are case-sensitive and may only contain letters, numbers and underscores. Feature names defined in all uppercase are reserved for CMake's own built-in features (see Predefined Features further below).</p>
<p>Some aspects of feature behavior can be defined by the <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; and <b>CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; variables.</p> <h3>Feature Definitions</h3>
<p>A library feature definition is a list that contains one or three elements:</p> 
<pre>[&lt;PREFIX&gt;] &lt;LIBRARY_EXPRESSION&gt; [&lt;SUFFIX&gt;]
</pre>
<p>When <b>&lt;PREFIX&gt;</b> and <b>&lt;SUFFIX&gt;</b> are specified, they precede and follow respectively the whole list of libraries specified in the <b>LINK_LIBRARY</b> &lt;#genex:LINK_LIBRARY&gt; expression, not each library item individually. There is no guarantee that the list of specified libraries will be kept grouped together though, so the <b>&lt;PREFIX&gt;</b> and <b>&lt;SUFFIX&gt;</b> may appear more than once if the library list is reorganized by CMake to satisfy other constraints. This means constructs like <b>--start-group</b> and <b>--end-group</b>, as supported by the GNU <b>ld</b> linker, cannot be used in this way. The <b>LINK_GROUP</b> &lt;#genex:LINK_GROUP&gt; generator expression should be used instead for such constructs.</p>
<p><b>&lt;LIBRARY_EXPRESSION&gt;</b> is used to specify the pattern for constructing the corresponding fragment on the linker command line for each library. The following placeholders can be used in the expression:</p> <ul> <li><b>&lt;LIBRARY&gt;</b> is expanded to the full path to the library for CMake targets, or to a platform-specific value based on the item otherwise (the same as <b>&lt;LINK_ITEM&gt;</b> on Windows, or the library base name for other platforms).</li> <li><b>&lt;LINK_ITEM&gt;</b> is expanded to how the library would normally be linked on the linker command line.</li> <li><b>&lt;LIB_ITEM&gt;</b> is expanded to the full path to the library for CMake targets, or the item itself exactly as specified in the <b>&lt;LIBRARY_EXPRESSION&gt;</b> otherwise.</li>
</ul><p>In addition to the above, it is possible to have one pattern for paths (CMake targets and external libraries specified with file paths) and another for other items specified by name only. The <b>PATH{}</b> and <b>NAME{}</b> wrappers can be used to provide the expansion for those two cases, respectively. When wrappers are used, both must be present. For example:</p> 
<pre>set(CMAKE_LINK_LIBRARY_USING_weak_library
    &quot;PATH{-weak_library &lt;LIBRARY&gt;}NAME{LINKER:-weak-l&lt;LIB_ITEM&gt;}&quot;
)
</pre>
<p>For all three elements of this variable (<b>&lt;PREFIX&gt;</b>, <b>&lt;LIBRARY_EXPRESSION&gt;</b>, and <b>&lt;SUFFIX&gt;</b>), the <b>LINKER:</b> prefix can be used.</p>
<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix can be specified as part of a <b>SHELL:</b> prefix expression.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><h3>Examples</h3> <h3>Loading a whole static library</h3>
<p>A common need is to prevent the linker from discarding any symbols from a static library. Different linkers use different syntax for achieving this. The following example shows how this may be implemented for some linkers. Note that this is for illustration purposes only. Projects should use the built-in <b>WHOLE_ARCHIVE</b> feature instead (see Predefined Features), which provides a more complete and more robust implementation of this functionality.</p> 
<pre>set(CMAKE_C_LINK_LIBRARY_USING_load_archive_SUPPORTED TRUE)
if(CMAKE_C_COMPILER_ID STREQUAL &quot;AppleClang&quot;)
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive &quot;-force_load &lt;LIB_ITEM&gt;&quot;)
elseif(CMAKE_C_COMPILER_ID STREQUAL &quot;GNU&quot; AND CMAKE_SYSTEM_NAME STREQUAL &quot;Linux&quot;)
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive
    &quot;LINKER:--push-state,--whole-archive&quot;
    &quot;&lt;LINK_ITEM&gt;&quot;
    &quot;LINKER:--pop-state&quot;
  )
elseif(CMAKE_C_COMPILER_ID STREQUAL &quot;MSVC&quot;)
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive &quot;/WHOLEARCHIVE:&lt;LIBRARY&gt;&quot;)
else()
  # feature not yet supported for the other environments
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive_SUPPORTED FALSE)
endif()
add_library(lib1 STATIC ...)
add_library(lib2 SHARED ...)
if(CMAKE_C_LINK_LIBRARY_USING_load_archive_SUPPORTED)
  # The -force_load Apple linker option requires a file name
  set(external_lib
    &quot;$&lt;IF:$&lt;LINK_LANG_AND_ID:C,AppleClang&gt;,libexternal.a,external&gt;&quot;
  )
  target_link_libraries(lib2 PRIVATE
    &quot;$&lt;LINK_LIBRARY:load_archive,lib1,${external_lib}&gt;&quot;
  )
else()
  target_link_libraries(lib2 PRIVATE lib1 external)
endif()
</pre>
<p>CMake will generate the following link expressions:</p> <ul> <li><b>AppleClang</b>: <b>-force_load /path/to/lib1.a -force_load libexternal.a</b></li> <li><b>GNU</b>: <b>-Wl,--push-state,--whole-archive /path/to/lib1.a -lexternal -Wl,--pop-state</b></li> <li><b>MSVC</b>: <b>/WHOLEARCHIVE:/path/to/lib1.lib /WHOLEARCHIVE:external.lib</b></li>
</ul><h3>Linking a library as weak</h3>
<p>On macOS, it is possible to link a library in weak mode (the library and all references are marked as weak imports). Different flags must be used for a library specified by file path compared to one specified by name. This constraint can be solved using <b>PATH{}</b> and <b>NAME{}</b> wrappers. Again, the following example shows how this may be implemented for some linkers, but it is for illustration purposes only. Projects should use the built-in <b>WEAK_FRAMEWORK</b> or <b>WEAK_LIBRARY</b> features instead (see Predefined Features), which provide more complete and more robust implementations of this functionality.</p> 
<pre>if (CMAKE_C_COMPILER_ID STREQUAL &quot;AppleClang&quot;)
  set(CMAKE_LINK_LIBRARY_USING_weak_library
      &quot;PATH{-weak_library &lt;LIBRARY&gt;}NAME{LINKER:-weak-l&lt;LIB_ITEM&gt;}&quot;
  )
  set(CMAKE_LINK_LIBRARY_USING_weak_library_SUPPORTED TRUE)
endif()
add_library(lib SHARED ...)
add_executable(main ...)
if(CMAKE_LINK_LIBRARY_USING_weak_library_SUPPORTED)
  target_link_libraries(main PRIVATE &quot;$&lt;LINK_LIBRARY:weak_library,lib,external&gt;&quot;)
else()
  target_link_libraries(main PRIVATE lib external)
endif()
</pre>
<p>CMake will generate the following linker command line fragment when linking <b>main</b> using the <b>AppleClang</b> toolchain:</p>
<p><b>-weak_library /path/to/lib -Xlinker -weak-lexternal</b>.</p> <h3>Predefined Features</h3>
<p>The following built-in library features are pre-defined by CMake:</p> <dl> 
<dt><b><b>DEFAULT</b></b></dt> 
<dd>This feature corresponds to standard linking, essentially equivalent to using no feature at all. It is typically only used with the <b>LINK_LIBRARY_OVERRIDE</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE&gt; and <b>LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;&gt; target properties.</dd> 
<dt><b><b>WHOLE_ARCHIVE</b></b></dt> 
<dd>Force inclusion of all members of a static library when linked as a dependency of consuming Executables &lt;#executables&gt;, Shared Libraries &lt;#shared-libraries&gt;, and Module Libraries &lt;#module-libraries&gt;. This feature is only supported for the following platforms, with limitations as noted:</dd>
</dl> <ul> <li>Linux.</li> <li>All BSD variants.</li> <li>SunOS.</li> <li>All Apple variants. The library must be specified as a CMake target name, a library file name (such as <b>libfoo.a</b>), or a library file path (such as <b>/path/to/libfoo.a</b>). Due to a limitation of the Apple linker, it cannot be specified as a plain library name like <b>foo</b>, where <b>foo</b> is not a CMake target.</li> <li>Windows. When using a MSVC or MSVC-like toolchain, the MSVC version must be greater than 1900.</li> <li>Cygwin.</li> <li>MSYS.</li>
</ul>
<p><b>Note:</b></p> <p>Since Static Libraries &lt;#static-libraries&gt; are archives and not linked binaries, CMake records their link dependencies for transitive use when linking consuming binaries. Therefore <b>WHOLE_ARCHIVE</b> does not cause a static library's objects to be included in other static libraries. Use Object Libraries &lt;#object-libraries&gt; for that.</p><dl> 
<dt><b><b>FRAMEWORK</b></b></dt> 
<dd>This option tells the linker to search for the specified framework using the <b>-framework</b> linker option. It can only be used on Apple platforms, and only with a linker that understands the option used (i.e. the linker provided with Xcode, or one compatible with it). <p>The framework can be specified as a CMake framework target, a bare framework name, or a file path. If a target is given, that target must have the <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; target property set to true. For a file path, if it contains a directory part, that directory will be added as a framework search path.</p> </dd>
</dl> 
<pre>add_library(lib SHARED ...)
target_link_libraries(lib PRIVATE &quot;$&lt;LINK_LIBRARY:FRAMEWORK,/path/to/my_framework&gt;&quot;)
# The constructed linker command line will contain:
#   -F/path/to -framework my_framework
</pre>
<p>File paths must conform to one of the following patterns (<b>*</b> is a wildcard, and optional parts are shown as <b>[...]</b>):</p> <ul> <li><b>[/path/to/]FwName[.framework]</b></li> <li><b>[/path/to/]FwName.framework/FwName[suffix]</b></li> <li><b>[/path/to/]FwName.framework/Versions/*/FwName[suffix]</b></li>
</ul>
<p>Note that CMake recognizes and automatically handles framework targets, even without using the <b>$&lt;LINK_LIBRARY:FRAMEWORK,...&gt;</b> &lt;#genex:LINK_LIBRARY&gt; expression. The generator expression can still be used with a CMake target if the project wants to be explicit about it, but it is not required to do so. The linker command line may have some differences between using the generator expression or not, but the final result should be the same. On the other hand, if a file path is given, CMake will recognize some paths automatically, but not all cases. The project may want to use <b>$&lt;LINK_LIBRARY:FRAMEWORK,...&gt;</b> &lt;#genex:LINK_LIBRARY&gt; for file paths so that the expected behavior is clear.</p>
<p>Added in version 3.25: The <b>FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;</b> &lt;#prop_tgt:FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;&gt; target property as well as the <b>suffix</b> of the framework library name are now supported by the <b>FRAMEWORK</b> features.</p>

<dl> 
<dt><b><b>NEEDED_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it forces the linker to link with the framework even if no symbols are used from it. It uses the <b>-needed_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>REEXPORT_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it tells the linker that the framework should be available to clients linking to the library being created. It uses the <b>-reexport_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>WEAK_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it forces the linker to mark the framework and all references to it as weak imports. It uses the <b>-weak_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>NEEDED_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>NEEDED_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-needed_library</b> or <b>-needed-l</b> option as appropriate, and has the same linker constraints as <b>NEEDED_FRAMEWORK</b>.</dd> 
<dt><b><b>REEXPORT_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>REEXPORT_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-reexport_library</b> or <b>-reexport-l</b> option as appropriate, and has the same linker constraints as <b>REEXPORT_FRAMEWORK</b>.</dd> 
<dt><b><b>WEAK_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>WEAK_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-weak_library</b> or <b>-weak-l</b> option as appropriate, and has the same linker constraints as <b>WEAK_FRAMEWORK</b>.</dd>
</dl><h3>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</h3>
<p>Added in version 3.24.</p>

<p>Set to <b>TRUE</b> if the <b>&lt;FEATURE&gt;</b>, as defined by variable <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt;, is supported for the linker language <b>&lt;LANG&gt;</b>.</p>
<p><b>Note:</b></p> <p>This variable is evaluated before the more generic variable <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt;.</p><h3>CMAKE_&lt;LANG&gt;_LINK_WHAT_YOU_USE_FLAG</h3>
<p>Added in version 3.22.</p>

<p>Linker flag used by <b>LINK_WHAT_YOU_USE</b> &lt;#prop_tgt:LINK_WHAT_YOU_USE&gt; to tell the linker to link all shared libraries specified on the command line even if none of their symbols is needed. This is an implementation detail used so that the command in <b>CMAKE_LINK_WHAT_YOU_USE_CHECK</b> &lt;#variable:CMAKE_LINK_WHAT_YOU_USE_CHECK&gt; can check the binary for unnecessarily-linked shared libraries.</p>
<p><b>Note:</b></p> <p>Do not rely on this abstraction to intentionally link to shared libraries whose symbols are not needed.</p><h3>CMAKE_&lt;LANG&gt;_LINKER_LAUNCHER</h3>
<p>Added in version 3.21.</p>

<p>Default value for <b>&lt;LANG&gt;_LINKER_LAUNCHER</b> &lt;#prop_tgt:&lt;LANG&gt;_LINKER_LAUNCHER&gt; target property. This variable is used to initialize the property on each target as it is created. This is done only when <b>&lt;LANG&gt;</b> is one of:</p> <ul> <li><b>C</b></li> <li><b>CXX</b></li> <li><b>CUDA</b> <p>Added in version 4.1.</p>  </li> <li><b>OBJC</b></li> <li><b>OBJCXX</b></li> <li><b>Fortran</b> <p>Added in version 4.1.</p>  </li> <li><b>HIP</b> <p>Added in version 4.1.</p>  </li>
</ul><p>This variable is initialized to the <b>CMAKE_&lt;LANG&gt;_LINKER_LAUNCHER</b> &lt;#envvar:CMAKE_&lt;LANG&gt;_LINKER_LAUNCHER&gt; environment variable if it is set.</p> <h3>CMAKE_&lt;LANG&gt;_PVS_STUDIO</h3>
<p>Added in version 4.3.</p>

<p>Default value for <b>&lt;LANG&gt;_PVS_STUDIO</b> &lt;#prop_tgt:&lt;LANG&gt;_PVS_STUDIO&gt; target property when <b>&lt;LANG&gt;</b> is <b>C</b> or <b>CXX</b>.</p>
<p>This variable is used to initialize the property on each target as it is created. For example:</p> 
<pre>set(CMAKE_CXX_PVS_STUDIO pvs-studio-analyzer analyze -a &quot;GA\;OP&quot;)
add_executable(foo foo.cxx)
</pre>
<h3>CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;</h3>
<p>Added in version 3.29.</p>

<p>This variable defines how to specify the <b>&lt;TYPE&gt;</b> linker for the link step, as controlled by the <b>CMAKE_LINKER_TYPE</b> &lt;#variable:CMAKE_LINKER_TYPE&gt; variable or the <b>LINKER_TYPE</b> &lt;#prop_tgt:LINKER_TYPE&gt; target property. Depending on the value of the <b>CMAKE_&lt;LANG&gt;_LINK_MODE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_MODE&gt; variable, <b>CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;</b> can hold compiler flags for the link step, or the path to the linker tool.</p>
<p>Changed in version 4.0.</p>

<p>The type of information stored in this variable is now determined by the <b>CMAKE_&lt;LANG&gt;_LINK_MODE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_MODE&gt; variable instead of the <b>CMAKE_&lt;LANG&gt;_USING_LINKER_MODE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_USING_LINKER_MODE&gt; variable.</p>
<p><b>Note:</b></p> <p>The specified linker tool is generally expected to be accessible through the <b>PATH</b> environment variable.</p><p>For example, the <b>LLD</b> linker for <b>GNU</b> compilers is defined like so:</p> 
<pre># CMAKE_C_LINK_MODE holds value &quot;DRIVER&quot;
set(CMAKE_C_USING_LINKER_LLD &quot;-fuse-ld=lld&quot;)
</pre>
<p>On the <b>Windows</b> platform with <b>Clang</b> compilers simulating <b>MSVC</b> with <b>GNU</b> front-end:</p> 
<pre># CMAKE_C_LINK_MODE holds value &quot;DRIVER&quot;
set(CMAKE_C_USING_LINKER_LLD &quot;-fuse-ld=lld-link&quot;)
</pre>
<p>And for the <b>MSVC</b> compiler or <b>Clang</b> compilers simulating <b>MSVC</b> with <b>MSVC</b> front-end, the linker is invoked directly, not via the compiler front-end:</p> 
<pre># CMAKE_C_LINK_MODE holds value &quot;LINKER&quot;
set(CMAKE_C_USING_LINKER_LLD &quot;/path/to/lld-link.exe&quot;)
</pre>
<p>A custom linker type can also be defined, usually in a toolchain file:</p> 
<pre>set(CMAKE_LINKER_TYPE lld_launcher)
set(CMAKE_C_USING_LINKER_lld_launcher &quot;-fuse-ld=/path/to/lld-launcher.sh&quot;)
</pre>
<h3>CMAKE_&lt;LANG&gt;_VISIBILITY_PRESET</h3>
<p>Default value for the <b>&lt;LANG&gt;_VISIBILITY_PRESET</b> &lt;#prop_tgt:&lt;LANG&gt;_VISIBILITY_PRESET&gt; target property when a target is created.</p> <h3>CMAKE_LIBRARY_OUTPUT_DIRECTORY</h3>
<p>Where to put all the LIBRARY &lt;#library-output-artifacts&gt; target files when built.</p>
<p>This variable is used to initialize the <b>LIBRARY_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:LIBRARY_OUTPUT_DIRECTORY&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_LIBRARY_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</h3>
<p>Added in version 3.3.</p>

<p>Where to put all the LIBRARY &lt;#library-output-artifacts&gt; target files when built for a specific configuration.</p>
<p>This variable is used to initialize the <b>LIBRARY_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</b> &lt;#prop_tgt:LIBRARY_OUTPUT_DIRECTORY_&lt;CONFIG&gt;&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_LIBRARY_PATH_FLAG</h3>
<p>The flag to be used to add a library search path to a compiler.</p>
<p>The flag will be used to specify a library directory to the compiler. On most compilers this is <b>-L</b>.</p> <h3>CMAKE_LINK_DEF_FILE_FLAG</h3>
<p>Linker flag to be used to specify a <b>.def</b> file for dll creation.</p>
<p>The flag will be used to add a <b>.def</b> file when creating a dll on Windows; this is only defined on Windows.</p>
<p>CMake sets this variable automatically during toolchain inspection by calls to the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; commands.</p>
<p>If the per-language <b>CMAKE_&lt;LANG&gt;_LINK_DEF_FILE_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_DEF_FILE_FLAG&gt; variable is defined, it takes precedence over <b>CMAKE_LINK_DEF_FILE_FLAG</b>.</p> <h3>CMAKE_LINK_DEPENDS_NO_SHARED</h3>
<p>Whether to skip link dependencies on shared library files.</p>
<p>This variable initializes the <b>LINK_DEPENDS_NO_SHARED</b> &lt;#prop_tgt:LINK_DEPENDS_NO_SHARED&gt; property on targets when they are created. See that target property for additional information.</p> <h3>CMAKE_LINK_DEPENDS_USE_LINKER</h3>
<p>Added in version 3.27.</p>

<p>For the Makefile &lt;#makefile-generators&gt; and Ninja &lt;#ninja-generators&gt; generators, link dependencies are now, for a selection of linkers, generated by the linker itself. By defining this variable with value <b>FALSE</b>, you can deactivate this feature.</p>
<p>This feature is also deactivated if the <b>LINK_DEPENDS_NO_SHARED</b> &lt;#prop_tgt:LINK_DEPENDS_NO_SHARED&gt; target property is true.</p>
<p><b>Note:</b></p> <p>CMake version 4.3.4 defaults this variable to <b>FALSE</b> if the linker is one from the GNU binutils linkers (<b>ld</b> and <b>ld.bfd</b> for version less than 2.41 or <b>ld.gold</b> for any version) because it generate spurious dependencies on temporary files when LTO is enabled. See GNU bug 30568 &lt;https://sourceware.org/bugzilla/show_bug.cgi?id=30568&gt;.</p><h3>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;</h3>
<p>Added in version 3.24.</p>

<p>This variable defines how to link a group of libraries for the specified <b>&lt;FEATURE&gt;</b> when a <b>LINK_GROUP</b> &lt;#genex:LINK_GROUP&gt; generator expression is used. Both of the following conditions must be met for this variable to have any effect:</p> <ul> <li>The associated <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable must be set to true.</li> <li>There is no language-specific definition for the same <b>&lt;FEATURE&gt;</b>. This means <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; cannot be true for the link language used by the target for which the <b>LINK_GROUP</b> &lt;#genex:LINK_GROUP&gt; generator expression is evaluated.</li>
</ul><p>The <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;&gt; variable should be defined instead for features that are dependent on the link language.</p>
<p>Feature names are case-sensitive and may only contain letters, numbers and underscores. Feature names defined in all uppercase are reserved for CMake's own built-in features (see Predefined Features further below).</p> <h3>Feature Definitions</h3>
<p>A group feature definition is a list that contains exactly two elements:</p> 
<pre>&lt;PREFIX&gt; &lt;SUFFIX&gt;
</pre>
<p>On the linker command line, <b>&lt;PREFIX&gt;</b> will precede the list of libraries in the group and <b>&lt;SUFFIX&gt;</b> will follow after.</p>
<p>For the elements of this variable, the <b>LINKER:</b> prefix can be used.</p>
<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix can be specified as part of a <b>SHELL:</b> prefix expression.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><h3>Examples</h3> <h3>Solving cross-references between two static libraries</h3>
<p>A project may define two or more static libraries which have circular dependencies between them. In order for the linker to resolve all symbols at link time, it may need to search repeatedly among the libraries until no new undefined references are created. Different linkers use different syntax for achieving this. The following example shows how this may be implemented for some linkers. Note that this is for illustration purposes only. Projects should use the built-in <b>RESCAN</b> group feature instead (see Predefined Features), which provides a more complete and more robust implementation of this functionality.</p> 
<pre>set(CMAKE_C_LINK_GROUP_USING_cross_refs_SUPPORTED TRUE)
if(CMAKE_C_COMPILER_ID STREQUAL &quot;GNU&quot; AND CMAKE_SYSTEM_NAME STREQUAL &quot;Linux&quot;)
  set(CMAKE_C_LINK_GROUP_USING_cross_refs
    &quot;LINKER:--start-group&quot;
    &quot;LINKER:--end-group&quot;
  )
elseif(CMAKE_C_COMPILER_ID STREQUAL &quot;SunPro&quot; AND CMAKE_SYSTEM_NAME STREQUAL &quot;SunOS&quot;)
  set(CMAKE_C_LINK_GROUP_USING_cross_refs
    &quot;LINKER:-z,rescan-start&quot;
    &quot;LINKER:-z,rescan-end&quot;
  )
else()
  # feature not yet supported for the other environments
  set(CMAKE_C_LINK_GROUP_USING_cross_refs_SUPPORTED FALSE)
endif()
add_library(lib1 STATIC ...)
add_library(lib2 SHARED ...)
if(CMAKE_C_LINK_GROUP_USING_cross_refs_SUPPORTED)
  target_link_libraries(lib2 PRIVATE &quot;$&lt;LINK_GROUP:cross_refs,lib1,external&gt;&quot;)
else()
  target_link_libraries(lib2 PRIVATE lib1 external)
endif()
</pre>
<p>CMake will generate the following linker command line fragments when linking <b>lib2</b>:</p> <ul> <li><b>GNU</b>: <b>-Wl,--start-group /path/to/lib1.a -lexternal -Wl,--end-group</b></li> <li><b>SunPro</b>: <b>-Wl,-z,rescan-start /path/to/lib1.a -lexternal -Wl,-z,rescan-end</b></li>
</ul><h3>Predefined Features</h3>
<p>The following built-in group features are pre-defined by CMake:</p> <dl> 
<dt><b><b>RESCAN</b></b></dt> 
<dd>Some linkers are single-pass only. For such linkers, circular references between libraries typically result in unresolved symbols. This feature instructs the linker to search the specified static libraries repeatedly until no new undefined references are created. <p>Normally, a static library is searched only once in the order that it is specified on the command line. If a symbol in that library is needed to resolve an undefined symbol referred to by an object in a library that appears later on the command line, the linker would not be able to resolve that reference. By grouping the static libraries with the <b>RESCAN</b> feature, they will all be searched repeatedly until all possible references are resolved. This will use linker options like <b>--start-group</b> and <b>--end-group</b>, or on SunOS, <b>-z rescan-start</b> and <b>-z rescan-end</b>.</p> <p>Using this feature has a significant performance cost. It is best to use it only when there are unavoidable circular references between two or more static libraries.</p> <p>This feature is available when using toolchains that target Linux, BSD, and SunOS. It can also be used when targeting Windows platforms if the GNU toolchain is used.</p> </dd>
</dl><h3>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</h3>
<p>Added in version 3.24.</p>

<p>This variable specifies whether the <b>&lt;FEATURE&gt;</b> is supported regardless of the link language. If this variable is true, then the <b>&lt;FEATURE&gt;</b> must be defined by <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;&gt;.</p>
<p>Note that this variable has no effect if <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; is true for the link language of the target.</p> <h3>CMAKE_LINK_INTERFACE_LIBRARIES</h3>
<p>Default value for <b>LINK_INTERFACE_LIBRARIES</b> &lt;#prop_tgt:LINK_INTERFACE_LIBRARIES&gt; of targets.</p>
<p>This variable is used to initialize the <b>LINK_INTERFACE_LIBRARIES</b> &lt;#prop_tgt:LINK_INTERFACE_LIBRARIES&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_LINK_LIBRARIES_STRATEGY</h3>
<p>Added in version 3.31.</p>

<p>Specify a strategy for ordering targets' direct link dependencies on linker command lines.</p>
<p>If set, this variable acts as the default value for the <b>LINK_LIBRARIES_STRATEGY</b> &lt;#prop_tgt:LINK_LIBRARIES_STRATEGY&gt; target property when a target is created. Set that property directly to specify a strategy for a single target.</p> <h3>CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</h3>
<p>Added in version 3.30.</p>

<p>This variable defines the behavior of the specified link library <b>&lt;FEATURE&gt;</b>. It specifies how the <b>&lt;FEATURE&gt;</b> interacts with other features, when the <b>&lt;FEATURE&gt;</b> should be applied, and aspects of how the <b>&lt;FEATURE&gt;</b> should be handled when CMake assembles the final linker command line (e.g. de-duplication).</p>
<p>The syntax of the linker flags for the <b>&lt;FEATURE&gt;</b> are controlled by the <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt; and <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt; variables. The <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; and <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variables control whether the <b>&lt;FEATURE&gt;</b> is available at all.</p>
<p>When linking for a particular language <b>&lt;LANG&gt;</b>, <b>CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> is ignored if the <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; variable is also defined for the same <b>&lt;FEATURE&gt;</b>.</p>
<p>The value of <b>CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> and <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; at the end of the directory scope in which a target is defined is what matters.</p> <h3>Feature Attributes Definition</h3>
<p>A feature attributes definition is a semicolon-separated list &lt;#cmake-language-lists&gt; of <b>attribute=value(s)</b> items. If an attribute has multiple values, those values must be comma-separated.</p>
<p>The following attributes are supported:</p> <dl> 
<dt><b><b>LIBRARY_TYPE=&lt;library-type-list&gt;</b></b></dt> 
<dd>Specify the library types supported by the feature. Supported values are: <b>STATIC</b>, <b>SHARED</b>, <b>MODULE</b>, and <b>EXECUTABLE</b>. <p>If this attribute is not specified, the default is <b>LIBRARY_TYPE=STATIC,SHARED,MODULE,EXECUTABLE</b>.</p> <p>If the feature is used with an unsupported library type, CMake will emit a developer warning and the feature will be ignored.</p> </dd> 
<dt><b><b>OVERRIDE=&lt;feature-list&gt;</b></b></dt> 
<dd>Specify which features this one replaces in the event of a conflict. This override mechanism is superseded by <b>LINK_LIBRARY_OVERRIDE</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE&gt; or <b>LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;&gt; target property definitions, if defined. <p>If this attribute is not specified, the default is an empty list.</p> </dd> 
<dt><b><b>DEDUPLICATION=YES|NO|DEFAULT</b></b></dt> 
<dd>Specify the de-duplication strategy for a library using this feature.</dd>
</dl> <dl> 
<dt><b><b>YES</b></b></dt> 
<dd>The library is always de-duplicated. The default strategy CMake would normally apply is ignored.</dd> 
<dt><b><b>NO</b></b></dt> 
<dd>The library is never de-duplicated. The default strategy CMake would normally apply is ignored.</dd> 
<dt><b><b>DEFAULT</b></b></dt> 
<dd>Let CMake determine a de-duplication strategy automatically.</dd>
</dl>
<p>If this attribute is not specified, <b>DEFAULT</b> will be used.</p><h3>Example</h3>
<p>A common need is the loading of a full archive as part of the creation of a shared library. The built-in <b>WHOLE_ARCHIVE</b> feature can be used for that purpose. The implementation of that built-in feature sets the following link library feature attributes:</p> 
<pre>set(CMAKE_LINK_LIBRARY_WHOLE_ARCHIVE_ATTRIBUTES
  LIBRARY_TYPE=STATIC
  OVERRIDE=DEFAULT
  DEDUPLICATION=YES
)
</pre>
<dl> 
<dt><b><b>LIBRARY_TYPE=STATIC</b></b></dt> 
<dd>This feature is only meaningful for static libraries.</dd> 
<dt><b><b>OVERRIDE=DEFAULT</b></b></dt> 
<dd>The <b>DEFAULT</b> feature will be overridden by the <b>WHOLE_ARCHIVE</b> feature because they are compatible and enhance the user's experience: standard library specification and <b>$&lt;LINK_LIBRARY:WHOLE_ARCHIVE&gt;</b> can be used freely.</dd> 
<dt><b><b>DEDUPLICATION=YES</b></b></dt> 
<dd>When this feature is used, the linker loads all symbols from the static library, so there is no need to repeat the library on the linker command line.</dd>
</dl><p>The <b>WHOLE_ARCHIVE</b> feature can be used like so:</p> 
<pre>add_library(A STATIC ...)
add_library(B STATIC ...)
target_link_libraries(B PUBLIC A)
target_link_libraries(A PUBLIC B)
add_library(global SHARED ...)
target_link_libraries(global PRIVATE $&lt;LINK_LIBRARY:WHOLE_ARCHIVE,A&gt;)
</pre>
<p>The resulting link command will only have one instance of the <b>A</b> library specified, and the linker flags will ensure that all symbols are loaded from the <b>A</b> library.</p> <h3>CMAKE_LINK_LIBRARY_FILE_FLAG</h3>
<p>Flag to be used to link a library specified by a path to its file.</p>
<p>The flag will be used before a library file path is given to the linker. This is needed only on very few platforms.</p> <h3>CMAKE_LINK_LIBRARY_FLAG</h3>
<p>Flag to be used to link a library into an executable.</p>
<p>The flag will be used to specify a library to link to an executable. On most compilers this is <b>-l</b>.</p> <h3>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;</h3>
<p>Added in version 3.24.</p>

<p>This variable defines how to link a library or framework for the specified <b>&lt;FEATURE&gt;</b> when a <b>LINK_LIBRARY</b> &lt;#genex:LINK_LIBRARY&gt; generator expression is used. Both of the following conditions must be met for this variable to have any effect:</p> <ul> <li>The associated <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable must be set to true.</li> <li>There is no language-specific definition for the same <b>&lt;FEATURE&gt;</b>. This means <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; cannot be true for the link language used by the target for which the <b>LINK_LIBRARY</b> &lt;#genex:LINK_LIBRARY&gt; generator expression is evaluated.</li>
</ul><p>Feature names are case-sensitive and may only contain letters, numbers and underscores. Feature names defined in all uppercase are reserved for CMake's own built-in features (see Predefined Features further below).</p>
<p>Some aspects of feature behavior can be defined by the <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; and <b>CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES</b> &lt;#variable:CMAKE_LINK_LIBRARY_&lt;FEATURE&gt;_ATTRIBUTES&gt; variables.</p> <h3>Feature Definitions</h3>
<p>A library feature definition is a list that contains one or three elements:</p> 
<pre>[&lt;PREFIX&gt;] &lt;LIBRARY_EXPRESSION&gt; [&lt;SUFFIX&gt;]
</pre>
<p>When <b>&lt;PREFIX&gt;</b> and <b>&lt;SUFFIX&gt;</b> are specified, they precede and follow respectively the whole list of libraries specified in the <b>LINK_LIBRARY</b> &lt;#genex:LINK_LIBRARY&gt; expression, not each library item individually. There is no guarantee that the list of specified libraries will be kept grouped together though, so the <b>&lt;PREFIX&gt;</b> and <b>&lt;SUFFIX&gt;</b> may appear more than once if the library list is reorganized by CMake to satisfy other constraints. This means constructs like <b>--start-group</b> and <b>--end-group</b>, as supported by the GNU <b>ld</b> linker, cannot be used in this way. The <b>LINK_GROUP</b> &lt;#genex:LINK_GROUP&gt; generator expression should be used instead for such constructs.</p>
<p><b>&lt;LIBRARY_EXPRESSION&gt;</b> is used to specify the pattern for constructing the corresponding fragment on the linker command line for each library. The following placeholders can be used in the expression:</p> <ul> <li><b>&lt;LIBRARY&gt;</b> is expanded to the full path to the library for CMake targets, or to a platform-specific value based on the item otherwise (the same as <b>&lt;LINK_ITEM&gt;</b> on Windows, or the library base name for other platforms).</li> <li><b>&lt;LINK_ITEM&gt;</b> is expanded to how the library would normally be linked on the linker command line.</li> <li><b>&lt;LIB_ITEM&gt;</b> is expanded to the full path to the library for CMake targets, or the item itself exactly as specified in the <b>&lt;LIBRARY_EXPRESSION&gt;</b> otherwise.</li>
</ul><p>In addition to the above, it is possible to have one pattern for paths (CMake targets and external libraries specified with file paths) and another for other items specified by name only. The <b>PATH{}</b> and <b>NAME{}</b> wrappers can be used to provide the expansion for those two cases, respectively. When wrappers are used, both must be present. For example:</p> 
<pre>set(CMAKE_LINK_LIBRARY_USING_weak_library
    &quot;PATH{-weak_library &lt;LIBRARY&gt;}NAME{LINKER:-weak-l&lt;LIB_ITEM&gt;}&quot;
)
</pre>
<p>For all three elements of this variable (<b>&lt;PREFIX&gt;</b>, <b>&lt;LIBRARY_EXPRESSION&gt;</b>, and <b>&lt;SUFFIX&gt;</b>), the <b>LINKER:</b> prefix can be used.</p>
<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix can be specified as part of a <b>SHELL:</b> prefix expression.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><h3>Examples</h3> <h3>Loading a whole static library</h3>
<p>A common need is to prevent the linker from discarding any symbols from a static library. Different linkers use different syntax for achieving this. The following example shows how this may be implemented for some linkers. Note that this is for illustration purposes only. Projects should use the built-in <b>WHOLE_ARCHIVE</b> feature instead (see Predefined Features), which provides a more complete and more robust implementation of this functionality.</p> 
<pre>set(CMAKE_C_LINK_LIBRARY_USING_load_archive_SUPPORTED TRUE)
if(CMAKE_C_COMPILER_ID STREQUAL &quot;AppleClang&quot;)
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive &quot;-force_load &lt;LIB_ITEM&gt;&quot;)
elseif(CMAKE_C_COMPILER_ID STREQUAL &quot;GNU&quot; AND CMAKE_SYSTEM_NAME STREQUAL &quot;Linux&quot;)
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive
    &quot;LINKER:--push-state,--whole-archive&quot;
    &quot;&lt;LINK_ITEM&gt;&quot;
    &quot;LINKER:--pop-state&quot;
  )
elseif(CMAKE_C_COMPILER_ID STREQUAL &quot;MSVC&quot;)
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive &quot;/WHOLEARCHIVE:&lt;LIBRARY&gt;&quot;)
else()
  # feature not yet supported for the other environments
  set(CMAKE_C_LINK_LIBRARY_USING_load_archive_SUPPORTED FALSE)
endif()
add_library(lib1 STATIC ...)
add_library(lib2 SHARED ...)
if(CMAKE_C_LINK_LIBRARY_USING_load_archive_SUPPORTED)
  # The -force_load Apple linker option requires a file name
  set(external_lib
    &quot;$&lt;IF:$&lt;LINK_LANG_AND_ID:C,AppleClang&gt;,libexternal.a,external&gt;&quot;
  )
  target_link_libraries(lib2 PRIVATE
    &quot;$&lt;LINK_LIBRARY:load_archive,lib1,${external_lib}&gt;&quot;
  )
else()
  target_link_libraries(lib2 PRIVATE lib1 external)
endif()
</pre>
<p>CMake will generate the following link expressions:</p> <ul> <li><b>AppleClang</b>: <b>-force_load /path/to/lib1.a -force_load libexternal.a</b></li> <li><b>GNU</b>: <b>-Wl,--push-state,--whole-archive /path/to/lib1.a -lexternal -Wl,--pop-state</b></li> <li><b>MSVC</b>: <b>/WHOLEARCHIVE:/path/to/lib1.lib /WHOLEARCHIVE:external.lib</b></li>
</ul><h3>Linking a library as weak</h3>
<p>On macOS, it is possible to link a library in weak mode (the library and all references are marked as weak imports). Different flags must be used for a library specified by file path compared to one specified by name. This constraint can be solved using <b>PATH{}</b> and <b>NAME{}</b> wrappers. Again, the following example shows how this may be implemented for some linkers, but it is for illustration purposes only. Projects should use the built-in <b>WEAK_FRAMEWORK</b> or <b>WEAK_LIBRARY</b> features instead (see Predefined Features), which provide more complete and more robust implementations of this functionality.</p> 
<pre>if (CMAKE_C_COMPILER_ID STREQUAL &quot;AppleClang&quot;)
  set(CMAKE_LINK_LIBRARY_USING_weak_library
      &quot;PATH{-weak_library &lt;LIBRARY&gt;}NAME{LINKER:-weak-l&lt;LIB_ITEM&gt;}&quot;
  )
  set(CMAKE_LINK_LIBRARY_USING_weak_library_SUPPORTED TRUE)
endif()
add_library(lib SHARED ...)
add_executable(main ...)
if(CMAKE_LINK_LIBRARY_USING_weak_library_SUPPORTED)
  target_link_libraries(main PRIVATE &quot;$&lt;LINK_LIBRARY:weak_library,lib,external&gt;&quot;)
else()
  target_link_libraries(main PRIVATE lib external)
endif()
</pre>
<p>CMake will generate the following linker command line fragment when linking <b>main</b> using the <b>AppleClang</b> toolchain:</p>
<p><b>-weak_library /path/to/lib -Xlinker -weak-lexternal</b>.</p> <h3>Predefined Features</h3>
<p>The following built-in library features are pre-defined by CMake:</p> <dl> 
<dt><b><b>DEFAULT</b></b></dt> 
<dd>This feature corresponds to standard linking, essentially equivalent to using no feature at all. It is typically only used with the <b>LINK_LIBRARY_OVERRIDE</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE&gt; and <b>LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;&gt; target properties.</dd> 
<dt><b><b>WHOLE_ARCHIVE</b></b></dt> 
<dd>Force inclusion of all members of a static library when linked as a dependency of consuming Executables &lt;#executables&gt;, Shared Libraries &lt;#shared-libraries&gt;, and Module Libraries &lt;#module-libraries&gt;. This feature is only supported for the following platforms, with limitations as noted:</dd>
</dl> <ul> <li>Linux.</li> <li>All BSD variants.</li> <li>SunOS.</li> <li>All Apple variants. The library must be specified as a CMake target name, a library file name (such as <b>libfoo.a</b>), or a library file path (such as <b>/path/to/libfoo.a</b>). Due to a limitation of the Apple linker, it cannot be specified as a plain library name like <b>foo</b>, where <b>foo</b> is not a CMake target.</li> <li>Windows. When using a MSVC or MSVC-like toolchain, the MSVC version must be greater than 1900.</li> <li>Cygwin.</li> <li>MSYS.</li>
</ul>
<p><b>Note:</b></p> <p>Since Static Libraries &lt;#static-libraries&gt; are archives and not linked binaries, CMake records their link dependencies for transitive use when linking consuming binaries. Therefore <b>WHOLE_ARCHIVE</b> does not cause a static library's objects to be included in other static libraries. Use Object Libraries &lt;#object-libraries&gt; for that.</p><dl> 
<dt><b><b>FRAMEWORK</b></b></dt> 
<dd>This option tells the linker to search for the specified framework using the <b>-framework</b> linker option. It can only be used on Apple platforms, and only with a linker that understands the option used (i.e. the linker provided with Xcode, or one compatible with it). <p>The framework can be specified as a CMake framework target, a bare framework name, or a file path. If a target is given, that target must have the <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; target property set to true. For a file path, if it contains a directory part, that directory will be added as a framework search path.</p> </dd>
</dl> 
<pre>add_library(lib SHARED ...)
target_link_libraries(lib PRIVATE &quot;$&lt;LINK_LIBRARY:FRAMEWORK,/path/to/my_framework&gt;&quot;)
# The constructed linker command line will contain:
#   -F/path/to -framework my_framework
</pre>
<p>File paths must conform to one of the following patterns (<b>*</b> is a wildcard, and optional parts are shown as <b>[...]</b>):</p> <ul> <li><b>[/path/to/]FwName[.framework]</b></li> <li><b>[/path/to/]FwName.framework/FwName[suffix]</b></li> <li><b>[/path/to/]FwName.framework/Versions/*/FwName[suffix]</b></li>
</ul>
<p>Note that CMake recognizes and automatically handles framework targets, even without using the <b>$&lt;LINK_LIBRARY:FRAMEWORK,...&gt;</b> &lt;#genex:LINK_LIBRARY&gt; expression. The generator expression can still be used with a CMake target if the project wants to be explicit about it, but it is not required to do so. The linker command line may have some differences between using the generator expression or not, but the final result should be the same. On the other hand, if a file path is given, CMake will recognize some paths automatically, but not all cases. The project may want to use <b>$&lt;LINK_LIBRARY:FRAMEWORK,...&gt;</b> &lt;#genex:LINK_LIBRARY&gt; for file paths so that the expected behavior is clear.</p>
<p>Added in version 3.25: The <b>FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;</b> &lt;#prop_tgt:FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;&gt; target property as well as the <b>suffix</b> of the framework library name are now supported by the <b>FRAMEWORK</b> features.</p>

<dl> 
<dt><b><b>NEEDED_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it forces the linker to link with the framework even if no symbols are used from it. It uses the <b>-needed_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>REEXPORT_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it tells the linker that the framework should be available to clients linking to the library being created. It uses the <b>-reexport_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>WEAK_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it forces the linker to mark the framework and all references to it as weak imports. It uses the <b>-weak_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>NEEDED_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>NEEDED_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-needed_library</b> or <b>-needed-l</b> option as appropriate, and has the same linker constraints as <b>NEEDED_FRAMEWORK</b>.</dd> 
<dt><b><b>REEXPORT_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>REEXPORT_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-reexport_library</b> or <b>-reexport-l</b> option as appropriate, and has the same linker constraints as <b>REEXPORT_FRAMEWORK</b>.</dd> 
<dt><b><b>WEAK_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>WEAK_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-weak_library</b> or <b>-weak-l</b> option as appropriate, and has the same linker constraints as <b>WEAK_FRAMEWORK</b>.</dd>
</dl><h3>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</h3>
<p>Added in version 3.24.</p>

<p>Set to <b>TRUE</b> if the <b>&lt;FEATURE&gt;</b>, as defined by variable <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt;, is supported regardless the linker language.</p>
<p><b>Note:</b></p> <p>This variable is evaluated if, and only if, the variable <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; is not defined.</p><h3>CMAKE_LINK_WARNING_AS_ERROR</h3>
<p>Added in version 4.0.</p>

<p>Specify whether to treat warnings on link as errors.</p>
<p>This variable is used to initialize the <b>LINK_WARNING_AS_ERROR</b> &lt;#prop_tgt:LINK_WARNING_AS_ERROR&gt; property on all the targets.</p> <h3>CMAKE_LINK_WHAT_YOU_USE</h3>
<p>Added in version 3.7.</p>

<p>Default value for <b>LINK_WHAT_YOU_USE</b> &lt;#prop_tgt:LINK_WHAT_YOU_USE&gt; target property. This variable is used to initialize the property on each target as it is created.</p> <h3>CMAKE_LINK_WHAT_YOU_USE_CHECK</h3>
<p>Added in version 3.22.</p>

<p>Command executed by <b>LINK_WHAT_YOU_USE</b> &lt;#prop_tgt:LINK_WHAT_YOU_USE&gt; after the linker to check for unnecessarily-linked shared libraries. This check is currently only defined on <b>ELF</b> platforms with value <b>ldd -u -r</b>.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_LINK_WHAT_YOU_USE_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_WHAT_YOU_USE_FLAG&gt; variables.</p> <h3>CMAKE_LINKER_TYPE</h3>
<p>Added in version 3.29.</p>

<p>Specify which linker will be used for the link step.</p>
<p>This variable is used to initialize the <b>LINKER_TYPE</b> &lt;#prop_tgt:LINKER_TYPE&gt; property on each target created by a call to <b>add_library()</b> &lt;#command:add_library&gt; or <b>add_executable()</b> &lt;#command:add_executable&gt;. It is meaningful only for targets having a link step. If set, its value is also used by the <b>try_compile()</b> &lt;#command:try_compile&gt; command.</p>
<p><b>Note:</b></p> <p>It is assumed that the linker specified is fully compatible with the default one the compiler would normally invoke. CMake will not do any option translation.</p><p>Linker types are case-sensitive and may only contain letters, numbers and underscores. Linker types defined in all uppercase are reserved for CMake's own built-in types. The pre-defined linker types are:</p> <dl> 
<dt><b><b>DEFAULT</b></b></dt> 
<dd>This type corresponds to standard linking, essentially equivalent to the <b>LINKER_TYPE</b> &lt;#prop_tgt:LINKER_TYPE&gt; target property not being set at all.</dd> 
<dt><b><b>SYSTEM</b></b></dt> 
<dd>Use the standard linker provided by the platform or toolchain. For example, this implies the Microsoft linker for all MSVC-compatible compilers. This type is supported for the following platform-compiler combinations:</dd>
</dl> <ul> <li>Linux: <b>GNU</b>, <b>Clang</b>, <b>LLVMFlang</b>, <b>NVIDIA</b>, and <b>Swift</b> compilers.</li> <li>Apple platforms: <b>AppleClang</b>, <b>Clang</b>, <b>GNU</b>, and <b>Swift</b> compilers.</li> <li>Windows: <b>MSVC</b>, <b>GNU</b>, <b>Clang</b>, <b>NVIDIA</b>, and <b>Swift</b> compilers.</li>
</ul>
<dl> 
<dt><b><b>LLD</b></b></dt> 
<dd>Use the <b>LLVM</b> linker. This type is supported for the following platform-compiler combinations:</dd>
</dl> <ul> <li>Linux: <b>GNU</b>, <b>Clang</b>, <b>LLVMFlang</b>, <b>NVIDIA</b>, and <b>Swift</b> compilers.</li> <li>Apple platforms: <b>Clang</b>, <b>AppleClang</b>, and <b>Swift</b> compilers.</li> <li>Windows: <b>GNU</b>, <b>Clang</b> with MSVC-like front-end, <b>Clang</b> with GNU-like front-end, <b>MSVC</b>, <b>NVIDIA</b> with MSVC-like front-end, and <b>Swift</b>.</li>
</ul>
<dl> 
<dt><b><b>BFD</b></b></dt> 
<dd>Use the <b>GNU</b> linker. This type is supported for the following platform-compiler combinations:</dd>
</dl> <ul> <li>Linux: <b>GNU</b>, <b>Clang</b>, <b>LLVMFlang</b>, and <b>NVIDIA</b> compilers.</li> <li>Windows: <b>GNU</b>, <b>Clang</b> with GNU-like front-end.</li>
</ul>
<dl> 
<dt><b><b>GOLD</b></b></dt> 
<dd>Supported on Linux platform with <b>GNU</b>, <b>Clang</b>, <b>LLVMFlang</b>, <b>NVIDIA</b>, and <b>Swift</b> compilers.</dd> 
<dt><b><b>MOLD</b></b></dt> 
<dd>Use the mold linker &lt;https://github.com/rui314/mold&gt;. This type is supported on the following platform-compiler combinations:</dd>
</dl> <ul> <li>Linux: <b>GNU</b>, <b>Clang</b>, <b>LLVMFlang</b>, and <b>NVIDIA</b> compilers.</li> <li>Apple platforms: <b>Clang</b> and <b>AppleClang</b> compilers (acts as an alias to the sold linker &lt;https://github.com/bluewhalesystems/sold&gt;).</li>
</ul>
<dl> 
<dt><b><b>SOLD</b></b></dt> 
<dd>Use the sold linker &lt;https://github.com/bluewhalesystems/sold&gt;. This type is only supported on Apple platforms with <b>Clang</b> and <b>AppleClang</b> compilers.</dd> 
<dt><b><b>APPLE_CLASSIC</b></b></dt> 
<dd>Use the Apple linker in the classic behavior (i.e. before <b>Xcode 15.0</b>). This type is only supported on Apple platforms with <b>GNU</b>, <b>Clang</b>, <b>AppleClang</b>, and <b>Swift</b> compilers.</dd> 
<dt><b><b>MSVC</b></b></dt> 
<dd>Use the Microsoft linker. This type is only supported on the Windows platform with <b>MSVC</b>, <b>Clang</b> with MSVC-like front-end, and <b>Swift</b> compilers.</dd>
</dl><h3>CMAKE_MACOSX_BUNDLE</h3>
<p>Default value for <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt; of targets.</p>
<p>This variable is used to initialize the <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt; property on all the targets. See that target property for additional information.</p>
<p>This variable is set to <b>ON</b> by default if <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; equals to iOS, tvOS, visionOS or watchOS &lt;#cross-compiling-for-ios-tvos-visionos-or-watchos&gt;.</p> <h3>CMAKE_MACOSX_RPATH</h3>
<p>Whether to use rpaths on macOS and iOS.</p>
<p>This variable is used to initialize the <b>MACOSX_RPATH</b> &lt;#prop_tgt:MACOSX_RPATH&gt; property on all targets.</p> <h3>CMAKE_MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</h3>
<p>Default value for <b>MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</b> &lt;#prop_tgt:MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt; of targets.</p>
<p>This variable is used to initialize the <b>MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</b> &lt;#prop_tgt:MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_MODULE_LINKER_FLAGS</h3>
<p>Linker flags to be used to create modules.</p>
<p>These flags will be used by the linker when creating a module for all build configurations.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable. See policy <b>CMP0181</b> &lt;#policy:CMP0181&gt;.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;&gt;</dd>
</dl><h3>CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;</h3>
<p>Flags to be used when linking a module.</p>
<p>These flags will be used by the linker when creating a module for the <b>&lt;CONFIG&gt;</b> configuration.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable. See policy <b>CMP0181</b> &lt;#policy:CMP0181&gt;.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>CMAKE_MODULE_LINKER_FLAGS</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS&gt;</dd>
</dl><h3>CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also <b>CMAKE_MODULE_LINKER_FLAGS_INIT</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS_INIT&gt;.</p> <h3>CMAKE_MODULE_LINKER_FLAGS_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_MODULE_LINKER_FLAGS</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also the configuration-specific variable <b>CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;_INIT&gt;.</p> <h3>CMAKE_MSVC_DEBUG_INFORMATION_FORMAT</h3>
<p>Added in version 3.25.</p>

<p>Select the MSVC debug information format targeting the MSVC ABI. This variable is used to initialize the <b>MSVC_DEBUG_INFORMATION_FORMAT</b> &lt;#prop_tgt:MSVC_DEBUG_INFORMATION_FORMAT&gt; property on all targets as they are created. It is also propagated by calls to the <b>try_compile()</b> &lt;#command:try_compile&gt; command into the test project.</p>
<p>The allowed values are:</p> <dl> 
<dt><b><b>Embedded</b></b></dt> 
<dd>Compile with <b>-Z7</b> or equivalent flag(s) to produce object files with full symbolic debugging information.</dd> 
<dt><b><b>ProgramDatabase</b></b></dt> 
<dd>Compile with <b>-Zi</b> or equivalent flag(s) to produce a program database that contains all the symbolic debugging information.</dd> 
<dt><b><b>EditAndContinue</b></b></dt> 
<dd>Compile with <b>-ZI</b> or equivalent flag(s) to produce a program database that supports the Edit and Continue feature.</dd>
</dl><p>The value is ignored on compilers not targeting the MSVC ABI, but an unsupported value will be rejected as an error when using a compiler targeting the MSVC ABI.</p>
<p>The value may also be the empty string (<b>&quot;&quot;</b>), in which case no debug information format flag will be added explicitly by CMake.</p>
<p>Use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; to support per-configuration specification. For example, the code:</p> 
<pre>set(CMAKE_MSVC_DEBUG_INFORMATION_FORMAT &quot;$&lt;$&lt;CONFIG:Debug,RelWithDebInfo&gt;:ProgramDatabase&gt;&quot;)
</pre>
<p>selects for all following targets the program database debug information format for the <b>Debug</b> and <b>RelWithDebInfo</b> configurations.</p>
<p>If this variable is not set, the <b>MSVC_DEBUG_INFORMATION_FORMAT</b> &lt;#prop_tgt:MSVC_DEBUG_INFORMATION_FORMAT&gt; target property will not be set automatically. If that property is not set, CMake selects a debug information format using the default value <b>$&lt;$&lt;CONFIG:Debug,RelWithDebInfo&gt;:ProgramDatabase&gt;</b>, if supported by the compiler, and otherwise <b>$&lt;$&lt;CONFIG:Debug,RelWithDebInfo&gt;:Embedded&gt;</b>.</p>
<p><b>Note:</b></p> <p>This variable has effect only when policy <b>CMP0141</b> &lt;#policy:CMP0141&gt; is set to <b>NEW</b> prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command that enables a language using a compiler targeting the MSVC ABI.</p><h3>CMAKE_MSVC_RUNTIME_CHECKS</h3>
<p>Added in version 4.0.</p>

<p>Select the list of enabled runtime checks when targeting the MSVC ABI. This variable is used to initialize the <b>MSVC_RUNTIME_CHECKS</b> &lt;#prop_tgt:MSVC_RUNTIME_CHECKS&gt; property on all targets as they are created. It is also propagated by calls to the <b>try_compile()</b> &lt;#command:try_compile&gt; command into the test project.</p>
<p>The allowed values are:</p> <dl> 
<dt><b><b>PossibleDataLoss</b></b></dt> 
<dd>Compile with <b>-RTCc</b> or equivalent flag(s) to enable possible data loss checks.</dd> 
<dt><b><b>StackFrameErrorCheck</b></b></dt> 
<dd>Compile with <b>-RTCs</b> or equivalent flag(s) to enable stack frame error checks.</dd> 
<dt><b><b>UninitializedVariable</b></b></dt> 
<dd>Compile with <b>-RTCu</b> or equivalent flag(s) to enable uninitialized variables checks.</dd>
</dl><p>The value is ignored on compilers not targeting the MSVC ABI, but an unsupported value will be rejected as an error when using a compiler targeting the MSVC ABI.</p>
<p>The value may also be the empty string (<b>&quot;&quot;</b>), in which case no runtime error check flags will be added explicitly by CMake.</p>
<p>Use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; to support per-configuration specification. For example, the code:</p> 
<pre>set(CMAKE_MSVC_RUNTIME_CHECKS &quot;$&lt;$&lt;CONFIG:Debug,RelWithDebInfo&gt;:PossibleDataLoss;UninitializedVariable&gt;&quot;)
</pre>
<p>enables for the target <b>foo</b> the possible data loss and uninitialized variables checks for the <b>Debug</b> and <b>RelWithDebInfo</b> configurations.</p>
<p>If this variable is not set, the <b>MSVC_RUNTIME_CHECKS</b> &lt;#prop_tgt:MSVC_RUNTIME_CHECKS&gt; target property will not be set automatically. If that property is not set, CMake selects runtime checks using the default value <b>$&lt;$&lt;CONFIG:Debug&gt;:StackFrameErrorCheck;UninitializedVariable&gt;</b>, if supported by the compiler, or empty value otherwise.</p>
<p><b>Note:</b></p> <p>This variable has effect only when policy <b>CMP0184</b> &lt;#policy:CMP0184&gt; is set to <b>NEW</b> prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command that enables a language using a compiler targeting the MSVC ABI.</p><h3>CMAKE_MSVC_RUNTIME_LIBRARY</h3>
<p>Added in version 3.15.</p>

<p>Select the MSVC runtime library for use by compilers targeting the MSVC ABI. This variable is used to initialize the <b>MSVC_RUNTIME_LIBRARY</b> &lt;#prop_tgt:MSVC_RUNTIME_LIBRARY&gt; property on all targets as they are created. It is also propagated by calls to the <b>try_compile()</b> &lt;#command:try_compile&gt; command into the test project.</p>
<p>The allowed values are:</p> <dl> 
<dt><b><b>MultiThreaded</b></b></dt> 
<dd>Compile with <b>-MT</b> or equivalent flag(s) to use a multi-threaded statically-linked runtime library.</dd> 
<dt><b><b>MultiThreadedDLL</b></b></dt> 
<dd>Compile with <b>-MD</b> or equivalent flag(s) to use a multi-threaded dynamically-linked runtime library.</dd> 
<dt><b><b>MultiThreadedDebug</b></b></dt> 
<dd>Compile with <b>-MTd</b> or equivalent flag(s) to use a multi-threaded statically-linked runtime library.</dd> 
<dt><b><b>MultiThreadedDebugDLL</b></b></dt> 
<dd>Compile with <b>-MDd</b> or equivalent flag(s) to use a multi-threaded dynamically-linked runtime library.</dd>
</dl><p>The value is ignored on compilers not targeting the MSVC ABI, but an unsupported value will be rejected as an error when using a compiler targeting the MSVC ABI.</p>
<p>The value may also be the empty string (<b>&quot;&quot;</b>) in which case no runtime library selection flag will be added explicitly by CMake. Note that with Visual Studio Generators &lt;#visual-studio-generators&gt; the native build system may choose to add its own default runtime library selection flag.</p>
<p>Use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; to support per-configuration specification. For example, the code:</p> 
<pre>set(CMAKE_MSVC_RUNTIME_LIBRARY &quot;MultiThreaded$&lt;$&lt;CONFIG:Debug&gt;:Debug&gt;&quot;)
</pre>
<p>selects for all following targets a multi-threaded statically-linked runtime library with or without debug information depending on the configuration.</p>
<p>If this variable is not set then the <b>MSVC_RUNTIME_LIBRARY</b> &lt;#prop_tgt:MSVC_RUNTIME_LIBRARY&gt; target property will not be set automatically. If that property is not set then CMake uses the default value <b>MultiThreaded$&lt;$&lt;CONFIG:Debug&gt;:Debug&gt;DLL</b> to select a MSVC runtime library.</p>
<p><b>Note:</b></p> <p>This variable has effect only when policy <b>CMP0091</b> &lt;#policy:CMP0091&gt; is set to <b>NEW</b> prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command that enables a language using a compiler targeting the MSVC ABI.</p><h3>CMAKE_MSVCIDE_RUN_PATH</h3>
<p>Added in version 3.10.</p>

<p>Extra PATH locations that should be used when executing <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; or <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; when using Visual Studio Generators &lt;#visual-studio-generators&gt;. This allows for running commands and using dll's that the IDE environment is not aware of.</p>
<p>If not set explicitly the value is initialized by the <b>CMAKE_MSVCIDE_RUN_PATH</b> environment variable, if set, and otherwise left empty.</p> <h3>CMAKE_NINJA_OUTPUT_PATH_PREFIX</h3>
<p>Added in version 3.6.</p>

<p>Tell the Ninja Generators &lt;#ninja-generators&gt; to add a prefix to every output path in <b>build.ninja</b>. A trailing slash is appended to the prefix, if missing.</p>
<p>This is useful when the generated ninja file is meant to be embedded as a <b>subninja</b> file into a <i>super</i> ninja project. For example, the command:</p> 
<pre>cd super-build-dir &amp;&amp;
cmake -G Ninja -S /path/to/src -B sub -DCMAKE_NINJA_OUTPUT_PATH_PREFIX=sub/
#                                 ^^^---------- these match -----------^^^
</pre>
<p>generates a build directory with its top-level (<b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;) in <b>super-build-dir/sub</b>. The path to the build directory ends in the output path prefix. This makes it suitable for use in a separately-written <b>super-build-dir/build.ninja</b> file with a directive like this:</p> 
<pre>subninja sub/build.ninja
</pre>
<p>The <b>auto-regeneration</b> rule in <b>super-build-dir/build.ninja</b> must have an order-only dependency on <b>sub/build.ninja</b>.</p>
<p>Added in version 3.27: The <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator supports this variable.</p>

<p><b>Note:</b></p> <p>When <b>CMAKE_NINJA_OUTPUT_PATH_PREFIX</b> is set, the project generated by CMake cannot be used as a standalone project. No default targets are specified.</p><p>The value of <b>CMAKE_NINJA_OUTPUT_PATH_PREFIX</b> must match one or more path components at the <i>end</i> of <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt;, or the behavior is undefined. However, this requirement is not checked automatically.</p>
<h3>CMAKE_NO_BUILTIN_CHRPATH</h3>
<p>Do not use the builtin binary editor to fix runtime library search paths on installation.</p>
<p>When an ELF or XCOFF binary needs to have a different runtime library search path after installation than it does in the build tree, CMake uses a builtin editor to change the runtime search path in the installed copy. If this variable is set to true then CMake will relink the binary before installation instead of using its builtin editor.</p>
<p>For more information on RPATH handling see the <b>INSTALL_RPATH</b> &lt;#prop_tgt:INSTALL_RPATH&gt; and <b>BUILD_RPATH</b> &lt;#prop_tgt:BUILD_RPATH&gt; target properties.</p>
<p>Added in version 3.20: This variable also applies to XCOFF binaries' LIBPATH. Prior to the addition of the XCOFF editor in CMake 3.20, this variable applied only to ELF binaries' RPATH/RUNPATH.</p>
 <h3>CMAKE_NO_SYSTEM_FROM_IMPORTED</h3>
<p>Default value for <b>NO_SYSTEM_FROM_IMPORTED</b> &lt;#prop_tgt:NO_SYSTEM_FROM_IMPORTED&gt; of targets.</p>
<p>This variable is used to initialize the <b>NO_SYSTEM_FROM_IMPORTED</b> &lt;#prop_tgt:NO_SYSTEM_FROM_IMPORTED&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_OPTIMIZE_DEPENDENCIES</h3>
<p>Added in version 3.19.</p>

<p>Initializes the <b>OPTIMIZE_DEPENDENCIES</b> &lt;#prop_tgt:OPTIMIZE_DEPENDENCIES&gt; target property.</p> <h3>CMAKE_OSX_ARCHITECTURES</h3>
<p>Target specific architectures for macOS and iOS.</p>
<p>This variable is used to initialize the <b>OSX_ARCHITECTURES</b> &lt;#prop_tgt:OSX_ARCHITECTURES&gt; property on each target as it is created. See that target property for additional information.</p>
<p>If <b>CMAKE_OSX_ARCHITECTURES</b> is not set, the compiler's default target architecture is used. For compilers provided by Xcode, this is the host machine's architecture.</p>
<p>The value of this variable should be set prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command invocation because it may influence configuration of the toolchain and flags. It is intended to be set locally by the user creating a build tree. This variable should be set as a <b>CACHE</b> entry (or else CMake may remove it while initializing a cache entry of the same name) unless policy <b>CMP0126</b> &lt;#policy:CMP0126&gt; is set to <b>NEW</b>.</p>
<p>Despite the <b>OSX</b> part in the variable name(s) they apply also to other SDKs than macOS like iOS, tvOS, visionOS, or watchOS.</p>
<p>This variable is ignored on platforms other than Apple.</p> <h3>CMAKE_OSX_DEPLOYMENT_TARGET</h3>
<p>Specify the minimum version of the target platform, e.g., macOS or iOS, on which the target binaries are to be deployed.</p>
<p>For builds targeting macOS (<b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; is <b>Darwin</b>), if <b>CMAKE_OSX_DEPLOYMENT_TARGET</b> is not explicitly set, a default is set:</p> <ul> <li>If the <b>MACOSX_DEPLOYMENT_TARGET</b> environment variable is non-empty, its value is the default.</li> <li>Otherwise, if using the <b>Xcode</b> &lt;#generator:Xcode&gt; generator, and the host's macOS version is older than the macOS SDK (<b>CMAKE_OSX_SYSROOT</b> &lt;#variable:CMAKE_OSX_SYSROOT&gt;, if set, or Xcode's default SDK), the host's macOS version is the default. <p>Changed in version 4.0: Previously this was done for all generators, not just Xcode.</p>  </li> <li>Otherwise, the default is empty.</li>
</ul><p>The effects of <b>CMAKE_OSX_DEPLOYMENT_TARGET</b> depend on the generator:</p>
<p><b>Xcode</b> &lt;#generator:Xcode&gt;</p> <p>If <b>CMAKE_OSX_DEPLOYMENT_TARGET</b> is set to a non-empty value, it is added to the generated Xcode project as the <b>MACOSX_DEPLOYMENT_TARGET</b> setting. Otherwise, no such setting is added, so Xcode's default deployed target is used, typically based on the SDK version.</p><p>Other Generators</p> <p>If <b>CMAKE_OSX_DEPLOYMENT_TARGET</b> is set to a non-empty value, it is passed to the compiler via the <b>-mmacosx-version-min</b> flag or equivalent. Otherwise, no such flag is added, so the compiler's default deployment target is used.</p><p>The value of this variable should be set prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command invocation because it may influence configuration of the toolchain and flags. It is intended to be set locally by the user creating a build tree. This variable should be set as a <b>CACHE</b> entry (or else CMake may remove it while initializing a cache entry of the same name) unless policy <b>CMP0126</b> &lt;#policy:CMP0126&gt; is set to <b>NEW</b>.</p>
<p>Despite the <b>OSX</b> part in the variable name(s) they apply also to other SDKs than macOS like iOS, tvOS, visionOS, or watchOS.</p>
<p>This variable is ignored on platforms other than Apple.</p> <h3>CMAKE_OSX_SYSROOT</h3>
<p>Specify the location or name of the macOS platform SDK to be used.</p>
<p>If not set explicitly, the value is initialized by the <b>SDKROOT</b> environment variable, if set. Otherwise, the value defaults to empty, and the compiler is expected to choose a default macOS SDK on its own.</p>
<p>Changed in version 4.0: The default is now empty. Previously a default was computed based on the <b>CMAKE_OSX_DEPLOYMENT_TARGET</b> &lt;#variable:CMAKE_OSX_DEPLOYMENT_TARGET&gt; or the host platform.</p>

<p>In order to pass an explicit macOS SDK via the compiler's <b>-isysroot</b> flag, users may configure their build tree with <b>-DCMAKE_OSX_SYSROOT=macosx</b>, or <b>export SDKROOT=&quot;$(xcrun --sdk macosx --show-sdk-path)&quot;</b> in their environment.</p>
<p>Notes:</p> <ul> <li>macOS compilers in <b>/usr/bin</b>, when not invoked with <b>-isysroot</b>, search for headers in <b>/usr/local/include</b> before system SDK paths, matching the convention on many platforms. Users on macOS-x86_64 hosts with Homebrew installed in <b>/usr/local</b> should pass an explicit SDK, as described above, when not building with Homebrew tools.</li> <li>Some Clang compilers have no default macOS SDK selection. For these, if <b>CMAKE_OSX_SYSROOT</b> is empty, CMake will automatically pass <b>-isysroot</b> with the macOS SDK printed by <b>xcrun --show-sdk-path</b>.</li>
</ul><p>The value of this variable should be set prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command invocation because it may influence configuration of the toolchain and flags. It is intended to be set locally by the user creating a build tree. This variable should be set as a <b>CACHE</b> entry (or else CMake may remove it while initializing a cache entry of the same name) unless policy <b>CMP0126</b> &lt;#policy:CMP0126&gt; is set to <b>NEW</b>.</p>
<p>Despite the <b>OSX</b> part in the variable name(s) they apply also to other SDKs than macOS like iOS, tvOS, visionOS, or watchOS.</p>
<p>This variable is ignored on platforms other than Apple.</p> <h3>CMAKE_PCH_INSTANTIATE_TEMPLATES</h3>
<p>Added in version 3.19.</p>

<p>This variable is used to initialize the <b>PCH_INSTANTIATE_TEMPLATES</b> &lt;#prop_tgt:PCH_INSTANTIATE_TEMPLATES&gt; property of targets when they are created.</p> <h3>CMAKE_PCH_WARN_INVALID</h3>
<p>Added in version 3.18.</p>

<p>This variable is used to initialize the <b>PCH_WARN_INVALID</b> &lt;#prop_tgt:PCH_WARN_INVALID&gt; property of targets when they are created.</p> <h3>CMAKE_PDB_OUTPUT_DIRECTORY</h3>
<p>Output directory for MS debug symbol <b>.pdb</b> files generated by the linker for executable and shared library targets.</p>
<p>This variable is used to initialize the <b>PDB_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:PDB_OUTPUT_DIRECTORY&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</h3>
<p>Per-configuration output directory for MS debug symbol <b>.pdb</b> files generated by the linker for executable and shared library targets.</p>
<p>This is a per-configuration version of <b>CMAKE_PDB_OUTPUT_DIRECTORY</b> &lt;#variable:CMAKE_PDB_OUTPUT_DIRECTORY&gt;. This variable is used to initialize the <b>PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</b> &lt;#prop_tgt:PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_PLATFORM_NO_VERSIONED_SONAME</h3>
<p>Added in version 3.1.</p>

<p>This variable is used to globally control whether the <b>VERSION</b> &lt;#prop_tgt:VERSION&gt; and <b>SOVERSION</b> &lt;#prop_tgt:SOVERSION&gt; target properties should be used for shared libraries. When set to true, adding version information to each shared library target is disabled.</p>
<p>By default this variable is set only on platforms where CMake knows it is needed. On other platforms, the specified properties will be used for shared libraries.</p> <h3>CMAKE_POSITION_INDEPENDENT_CODE</h3>
<p>Default value for the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; target property.</p>
<p>This variable is used to initialize the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; property on targets that are not <b>SHARED</b> or <b>MODULE</b> library targets. If set, its value is also used by the <b>try_compile()</b> &lt;#command:try_compile&gt; command.</p>
<p>The <b>SHARED</b> and <b>MODULE</b> library targets have by default position independent code enabled regardless of this variable. To disable PIC on these library types, only manually setting the target property disables it.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CheckPIESupported</b> &lt;#module:CheckPIESupported&gt; module to pass PIE-related options to the linker for executables.</dd>
</dl><h3>CMAKE_RUNTIME_OUTPUT_DIRECTORY</h3>
<p>Where to put all the RUNTIME &lt;#runtime-output-artifacts&gt; target files when built.</p>
<p>This variable is used to initialize the <b>RUNTIME_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:RUNTIME_OUTPUT_DIRECTORY&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_RUNTIME_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</h3>
<p>Added in version 3.3.</p>

<p>Where to put all the RUNTIME &lt;#runtime-output-artifacts&gt; target files when built for a specific configuration.</p>
<p>This variable is used to initialize the <b>RUNTIME_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</b> &lt;#prop_tgt:RUNTIME_OUTPUT_DIRECTORY_&lt;CONFIG&gt;&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_SHARED_LIBRARY_ENABLE_EXPORTS</h3>
<p>Added in version 3.27.</p>

<p>Specify whether shared library generates an import file.</p>
<p>This variable is used to initialize the <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; target property for shared library targets when they are created by calls to the <b>add_library()</b> &lt;#command:add_library&gt; command. See the property documentation for details.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CMAKE_EXECUTABLE_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_EXECUTABLE_ENABLE_EXPORTS&gt; variable.</dd>
</dl><h3>CMAKE_SHARED_LINKER_FLAGS</h3>
<p>Linker flags to be used to create shared libraries.</p>
<p>These flags will be used by the linker when creating a shared library for all build configurations.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable. See policy <b>CMP0181</b> &lt;#policy:CMP0181&gt;.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;&gt;</dd>
</dl><h3>CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;</h3>
<p>Flags to be used when linking a shared library.</p>
<p>These flags will be used by the linker when creating a shared library for the <b>&lt;CONFIG&gt;</b> configuration.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable. See policy <b>CMP0181</b> &lt;#policy:CMP0181&gt;.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>CMAKE_SHARED_LINKER_FLAGS</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS&gt;</dd>
</dl><h3>CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also <b>CMAKE_SHARED_LINKER_FLAGS_INIT</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS_INIT&gt;.</p> <h3>CMAKE_SHARED_LINKER_FLAGS_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_SHARED_LINKER_FLAGS</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also the configuration-specific variable <b>CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;_INIT&gt;.</p> <h3>CMAKE_SKIP_BUILD_RPATH</h3>
<p>Do not include RPATHs in the build tree.</p>
<p>Normally CMake uses the build tree for the RPATH when building executables etc on systems that use RPATH. When the software is installed the executables etc are relinked by CMake to have the install RPATH. If this variable is set to <b>TRUE</b> then the software is always built with no RPATH.</p>
<p>This is used to initialize the <b>SKIP_BUILD_RPATH</b> &lt;#prop_tgt:SKIP_BUILD_RPATH&gt; target property for all targets. For more information on RPATH handling see the <b>INSTALL_RPATH</b> &lt;#prop_tgt:INSTALL_RPATH&gt; and <b>BUILD_RPATH</b> &lt;#prop_tgt:BUILD_RPATH&gt; target properties.</p>
<p>See also the <b>CMAKE_SKIP_INSTALL_RPATH</b> &lt;#variable:CMAKE_SKIP_INSTALL_RPATH&gt; variable. To omit RPATH in both the build and install steps, use <b>CMAKE_SKIP_RPATH</b> &lt;#variable:CMAKE_SKIP_RPATH&gt; instead.</p> <h3>CMAKE_SKIP_INSTALL_RPATH</h3>
<p>Do not include RPATHs in the install tree.</p>
<p>Normally CMake uses the build tree for the RPATH when building executables etc on systems that use RPATH. When the software is installed the executables etc are relinked by CMake to have the install RPATH. If this variable is set to true then the software is always installed without RPATH, even if RPATH is enabled when building. This can be useful for example to allow running tests from the build directory with RPATH enabled before the installation step.</p>
<p>See also the <b>CMAKE_SKIP_BUILD_RPATH</b> &lt;#variable:CMAKE_SKIP_BUILD_RPATH&gt; variable. To omit RPATH in both the build and install steps, use <b>CMAKE_SKIP_RPATH</b> &lt;#variable:CMAKE_SKIP_RPATH&gt; instead.</p>
<p>For more information on RPATH handling see the <b>INSTALL_RPATH</b> &lt;#prop_tgt:INSTALL_RPATH&gt; and <b>BUILD_RPATH</b> &lt;#prop_tgt:BUILD_RPATH&gt; target properties.</p> <h3>CMAKE_SKIP_LINTING</h3>
<p>Added in version 4.2.</p>

<p>Default value for the <b>SKIP_LINTING</b> &lt;#prop_tgt:SKIP_LINTING&gt; target property.</p>
<p>This is used to initialize the <b>SKIP_LINTING</b> &lt;#prop_tgt:SKIP_LINTING&gt; target property for all targets created <i>afterward</i>.</p> <h3>CMAKE_STATIC_LINKER_FLAGS</h3>
<p>Flags to be used to create static libraries. These flags will be passed to the archiver when creating a static library.</p>
<p>See also <b>CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;&gt;.</p>
<p><b>Note:</b></p> <p>Static libraries do not actually link. They are essentially archives of object files. The use of the name &quot;linker&quot; in the name of this variable is kept for compatibility.</p><h3>CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;</h3>
<p>Flags to be used to create static libraries. These flags will be passed to the archiver when creating a static library in the <b>&lt;CONFIG&gt;</b> configuration.</p>
<p>See also <b>CMAKE_STATIC_LINKER_FLAGS</b> &lt;#variable:CMAKE_STATIC_LINKER_FLAGS&gt;.</p>
<p><b>Note:</b></p> <p>Static libraries do not actually link. They are essentially archives of object files. The use of the name &quot;linker&quot; in the name of this variable is kept for compatibility.</p><h3>CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also <b>CMAKE_STATIC_LINKER_FLAGS_INIT</b> &lt;#variable:CMAKE_STATIC_LINKER_FLAGS_INIT&gt;.</p> <h3>CMAKE_STATIC_LINKER_FLAGS_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_STATIC_LINKER_FLAGS</b> &lt;#variable:CMAKE_STATIC_LINKER_FLAGS&gt; cache entry the first time a build tree is configured. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also the configuration-specific variable <b>CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_STATIC_LINKER_FLAGS_&lt;CONFIG&gt;_INIT&gt;.</p> <h3>CMAKE_TASKING_TOOLSET</h3>
<p>Added in version 3.25.</p>

<p>Select the Tasking toolset which provides the compiler</p>
<p>Architecture compilers are provided by different toolchains with incompatible versioning schemes. Set this variable in a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; so CMake can detect the compiler features correctly. If no toolset is specified, <b>Standalone</b> is assumed.</p>
<p>Due to the different versioning schemes, the compiler version (<b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt;) depends on the toolset and architecture in use. If projects can be built with multiple toolsets or architectures, the specified <b>CMAKE_TASKING_TOOLSET</b> and the automatically determined <b>CMAKE_&lt;LANG&gt;_COMPILER_ARCHITECTURE_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ARCHITECTURE_ID&gt; must be taken into account when comparing against the <b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt;.</p> <dl> 
<dt><b><b>TriCore</b></b></dt> 
<dd>Compilers are provided by the TriCore toolset.</dd> 
<dt><b><b>SmartCode</b></b></dt> 
<dd>Compilers are provided by the SmartCode toolset.</dd> 
<dt><b><b>Standalone</b></b></dt> 
<dd>Compilers are provided by the standalone toolsets. <p><b>Note:</b></p> </dd>
</dl> <p>For the TriCore architecture, the compiler from the TriCore toolset is selected as standalone compiler.</p><h3>CMAKE_TRY_COMPILE_CONFIGURATION</h3>
<p>Build configuration used for <b>try_compile()</b> &lt;#command:try_compile&gt; and <b>try_run()</b> &lt;#command:try_run&gt; projects.</p>
<p>Projects built by <b>try_compile()</b> &lt;#command:try_compile&gt; and <b>try_run()</b> &lt;#command:try_run&gt; are built synchronously during the CMake configuration step. Therefore a specific build configuration must be chosen even if the generated build system supports multiple configurations.</p> <h3>CMAKE_TRY_COMPILE_NO_PLATFORM_VARIABLES</h3>
<p>Added in version 3.24.</p>

<p>Set to a true value to tell the <b>try_compile()</b> &lt;#command:try_compile&gt; command not to propagate any platform variables into the test project.</p>
<p>The <b>try_compile()</b> &lt;#command:try_compile&gt; command normally passes some CMake variables that configure the platform and toolchain behavior into test projects. See policy <b>CMP0137</b> &lt;#policy:CMP0137&gt;. This variable may be set to disable that behavior.</p> <h3>CMAKE_TRY_COMPILE_PLATFORM_VARIABLES</h3>
<p>Added in version 3.6.</p>

<p>List of variables that the <b>try_compile()</b> &lt;#command:try_compile&gt; command source file signature must propagate into the test project in order to target the same platform as the host project.</p>
<p>This variable should not be set by project code. It is meant to be set by CMake's platform information modules for the current toolchain, or by a toolchain file when used with <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;.</p>
<p>Variables meaningful to CMake, such as <b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt;, are propagated automatically. The <b>CMAKE_TRY_COMPILE_PLATFORM_VARIABLES</b> variable may be set to pass custom variables meaningful to a toolchain file. For example, a toolchain file may contain:</p> 
<pre>set(CMAKE_SYSTEM_NAME ...)
set(CMAKE_TRY_COMPILE_PLATFORM_VARIABLES MY_CUSTOM_VARIABLE)
# ... use MY_CUSTOM_VARIABLE ...
</pre>
<p>If a user passes <b>-DMY_CUSTOM_VARIABLE=SomeValue</b> to CMake then this setting will be made visible to the toolchain file both for the main project and for test projects generated by the <b>try_compile()</b> &lt;#command:try_compile&gt; command source file signature.</p>
<p>Changed in version 3.24: Listed variables are propagated to the <b>try_compile()</b> &lt;#command:try_compile&gt; whole-project &lt;#try-compiling-whole-projects&gt; signature too. See <b>CMP0137</b> &lt;#policy:CMP0137&gt;.</p>

<p>Added in version 3.24: The <b>CMAKE_TRY_COMPILE_NO_PLATFORM_VARIABLES</b> &lt;#variable:CMAKE_TRY_COMPILE_NO_PLATFORM_VARIABLES&gt; variable may be set to disable passing platform variables into the test project.</p>
 <h3>CMAKE_TRY_COMPILE_TARGET_TYPE</h3>
<p>Added in version 3.6.</p>

<p>Type of target generated for <b>try_compile()</b> &lt;#command:try_compile&gt; calls using the source file signature. Valid values are:</p> <dl> 
<dt><b><b>EXECUTABLE</b></b></dt> 
<dd>Use <b>add_executable()</b> &lt;#command:add_executable&gt; to name the source file in the generated project. This is the default if no value is given.</dd> 
<dt><b><b>STATIC_LIBRARY</b></b></dt> 
<dd>Use <b>add_library()</b> &lt;#command:add_library&gt; with the <b>STATIC</b> option to name the source file in the generated project. This avoids running the linker and is intended for use with cross-compiling toolchains that cannot link without custom flags or linker scripts.</dd>
</dl><h3>CMAKE_UNITY_BUILD</h3>
<p>Added in version 3.16.</p>

<p>This variable is used to initialize the <b>UNITY_BUILD</b> &lt;#prop_tgt:UNITY_BUILD&gt; property of targets when they are created. Setting it to true enables batch compilation of multiple sources within each target. This feature is known as a <i>Unity</i> or <i>Jumbo</i> build.</p>
<p>Projects should not set this variable, it is intended as a developer control to be set on the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command line or other equivalent methods. The developer must have the ability to enable or disable unity builds according to the capabilities of their own machine and compiler.</p>
<p>By default, this variable is not set, which will result in unity builds being disabled.</p>
<p><b>Note:</b></p> <p>This option currently does not work well in combination with the <b>CMAKE_EXPORT_COMPILE_COMMANDS</b> &lt;#variable:CMAKE_EXPORT_COMPILE_COMMANDS&gt; variable.</p><h3>CMAKE_UNITY_BUILD_BATCH_SIZE</h3>
<p>Added in version 3.16.</p>

<p>This variable is used to initialize the <b>UNITY_BUILD_BATCH_SIZE</b> &lt;#prop_tgt:UNITY_BUILD_BATCH_SIZE&gt; property of targets when they are created. It specifies the default upper limit on the number of source files that may be combined in any one unity source file when unity builds are enabled for a target.</p> <h3>CMAKE_UNITY_BUILD_RELOCATABLE</h3>
<p>Added in version 4.0.</p>

<p>This variable is used to initialize the <b>UNITY_BUILD_RELOCATABLE</b> &lt;#prop_tgt:UNITY_BUILD_RELOCATABLE&gt; property of targets when they are created. Setting it to true causes sources generated for <b>CMAKE_UNITY_BUILD</b> &lt;#variable:CMAKE_UNITY_BUILD&gt; to <b>#include</b> the original source files using relative paths where possible.</p> <h3>CMAKE_UNITY_BUILD_UNIQUE_ID</h3>
<p>Added in version 3.20.</p>

<p>This variable is used to initialize the <b>UNITY_BUILD_UNIQUE_ID</b> &lt;#prop_tgt:UNITY_BUILD_UNIQUE_ID&gt; property of targets when they are created. It specifies the name of the unique identifier generated per file in a unity build.</p> <h3>CMAKE_VERIFY_INTERFACE_HEADER_SETS</h3>
<p>Added in version 3.24.</p>

<p>This variable is used to initialize the <b>VERIFY_INTERFACE_HEADER_SETS</b> &lt;#prop_tgt:VERIFY_INTERFACE_HEADER_SETS&gt; property of targets when they are created. Setting it to true enables interface header set verification.</p>
<p>Projects should not normally set this variable, it is intended as a developer control to be set on the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command line or other equivalent methods. The developer must have the ability to enable or disable header set verification according to the capabilities of their own machine and compiler.</p>
<p>Verification of a dependency's header sets is not typically of interest to developers. Therefore, <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; explicitly sets <b>CMAKE_VERIFY_INTERFACE_HEADER_SETS</b> and <b>CMAKE_VERIFY_PRIVATE_HEADER_SETS</b> &lt;#variable:CMAKE_VERIFY_PRIVATE_HEADER_SETS&gt; to false for the duration of its call, but restores their original values before returning. If a project brings a dependency directly into the main build (e.g. calling <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; on a vendored project from a git submodule), it should also do likewise. For example:</p> 
<pre># Save original setting so we can restore it later
set(want_interface_header_set_verification ${CMAKE_VERIFY_INTERFACE_HEADER_SETS})
set(want_private_header_set_verification ${CMAKE_VERIFY_PRIVATE_HEADER_SETS})
# Include the vendored dependency with header set verification disabled
set(CMAKE_VERIFY_INTERFACE_HEADER_SETS OFF)
set(CMAKE_VERIFY_PRIVATE_HEADER_SETS OFF)
add_subdirectory(...)   # Vendored sources, e.g. from git submodules
# Add the project's own sources. Restore the developer's original choice
# for whether to enable header set verification.
set(CMAKE_VERIFY_INTERFACE_HEADER_SETS ${want_interface_header_set_verification})
set(CMAKE_VERIFY_PRIVATE_HEADER_SETS ${want_private_header_set_verification})
add_subdirectory(src)
</pre>
<p>By default, this variable is not set, which will result in interface header set verification being disabled.</p>
<p>See also <b>CMAKE_VERIFY_PRIVATE_HEADER_SETS</b> &lt;#variable:CMAKE_VERIFY_PRIVATE_HEADER_SETS&gt;.</p> <h3>CMAKE_VERIFY_PRIVATE_HEADER_SETS</h3>
<p>Added in version 4.3.</p>

<p>This variable is used to initialize the <b>VERIFY_PRIVATE_HEADER_SETS</b> &lt;#prop_tgt:VERIFY_PRIVATE_HEADER_SETS&gt; property of targets when they are created. Setting it to true enables private header set verification.</p>
<p>Projects should not normally set this variable, it is intended as a developer control to be set on the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command line or other equivalent methods. The developer must have the ability to enable or disable header set verification according to the capabilities of their own machine and compiler.</p>
<p>Verification of a dependency's header sets is not typically of interest to developers. Therefore, <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; explicitly sets <b>CMAKE_VERIFY_PRIVATE_HEADER_SETS</b> and <b>CMAKE_VERIFY_INTERFACE_HEADER_SETS</b> &lt;#variable:CMAKE_VERIFY_INTERFACE_HEADER_SETS&gt; to false for the duration of its call, but restores their original values before returning. If a project brings a dependency directly into the main build (e.g. calling <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; on a vendored project from a git submodule), it should also do likewise. For example:</p> 
<pre># Save original setting so we can restore it later
set(want_interface_header_set_verification ${CMAKE_VERIFY_INTERFACE_HEADER_SETS})
set(want_private_header_set_verification ${CMAKE_VERIFY_PRIVATE_HEADER_SETS})
# Include the vendored dependency with header set verification disabled
set(CMAKE_VERIFY_INTERFACE_HEADER_SETS OFF)
set(CMAKE_VERIFY_PRIVATE_HEADER_SETS OFF)
add_subdirectory(...)   # Vendored sources, e.g. from git submodules
# Add the project's own sources. Restore the developer's original choice
# for whether to enable header set verification.
set(CMAKE_VERIFY_INTERFACE_HEADER_SETS ${want_interface_header_set_verification})
set(CMAKE_VERIFY_PRIVATE_HEADER_SETS ${want_private_header_set_verification})
add_subdirectory(src)
</pre>
<p>By default, this variable is not set, which will result in private header set verification being disabled.</p>
<p>See also <b>CMAKE_VERIFY_INTERFACE_HEADER_SETS</b> &lt;#variable:CMAKE_VERIFY_INTERFACE_HEADER_SETS&gt;.</p> <h3>CMAKE_VISIBILITY_INLINES_HIDDEN</h3>
<p>Default value for the <b>VISIBILITY_INLINES_HIDDEN</b> &lt;#prop_tgt:VISIBILITY_INLINES_HIDDEN&gt; target property when a target is created.</p> <h3>CMAKE_VS_DEBUGGER_COMMAND</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>VS_DEBUGGER_COMMAND</b> &lt;#prop_tgt:VS_DEBUGGER_COMMAND&gt; property on each target as it is created. See that target property for additional information.</p> <h3>CMAKE_VS_DEBUGGER_COMMAND_ARGUMENTS</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>VS_DEBUGGER_COMMAND_ARGUMENTS</b> &lt;#prop_tgt:VS_DEBUGGER_COMMAND_ARGUMENTS&gt; property on each target as it is created. See that target property for additional information.</p> <h3>CMAKE_VS_DEBUGGER_ENVIRONMENT</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>VS_DEBUGGER_ENVIRONMENT</b> &lt;#prop_tgt:VS_DEBUGGER_ENVIRONMENT&gt; property on each target as it is created. See that target property for additional information.</p> <h3>CMAKE_VS_DEBUGGER_WORKING_DIRECTORY</h3>
<p>Added in version 3.27.</p>

<p>This variable is used to initialize the <b>VS_DEBUGGER_WORKING_DIRECTORY</b> &lt;#prop_tgt:VS_DEBUGGER_WORKING_DIRECTORY&gt; property on each target as it is created. See that target property for additional information.</p> <h3>CMAKE_VS_GLOBALS</h3>
<p>Added in version 3.13.</p>

<p>List of <b>Key=Value</b> records to be set per target as target properties <b>VS_GLOBAL_&lt;variable&gt;</b> &lt;#prop_tgt:VS_GLOBAL_&lt;variable&gt;&gt; with <b>variable=Key</b> and value <b>Value</b>.</p>
<p>For example:</p> 
<pre>set(CMAKE_VS_GLOBALS
  &quot;DefaultLanguage=en-US&quot;
  &quot;MinimumVisualStudioVersion=14.0&quot;
  )
</pre>
<p>will set properties <b>VS_GLOBAL_DefaultLanguage</b> to <b>en-US</b> and <b>VS_GLOBAL_MinimumVisualStudioVersion</b> to <b>14.0</b> for all targets (except for <b>INTERFACE</b> libraries).</p>
<p>This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;.</p> <h3>CMAKE_VS_INCLUDE_INSTALL_TO_DEFAULT_BUILD</h3>
<p>Added in version 3.3.</p>

<p>Include <b>INSTALL</b> target to default build.</p>
<p>In Visual Studio solution, by default the <b>INSTALL</b> target will not be part of the default build. Setting this variable will enable the <b>INSTALL</b> target to be part of the default build.</p> <h3>CMAKE_VS_INCLUDE_PACKAGE_TO_DEFAULT_BUILD</h3>
<p>Added in version 3.8.</p>

<p>Include <b>PACKAGE</b> target to default build.</p>
<p>In Visual Studio solution, by default the <b>PACKAGE</b> target will not be part of the default build. Setting this variable will enable the <b>PACKAGE</b> target to be part of the default build.</p> <h3>CMAKE_VS_JUST_MY_CODE_DEBUGGING</h3>
<p>Added in version 3.15.</p>

<p>Enable Just My Code with Visual Studio debugger.</p>
<p>This variable is used to initialize the <b>VS_JUST_MY_CODE_DEBUGGING</b> &lt;#prop_tgt:VS_JUST_MY_CODE_DEBUGGING&gt; property on all targets when they are created. See that target property for additional information.</p> <h3>CMAKE_VS_NO_COMPILE_BATCHING</h3>
<p>Added in version 3.24.</p>

<p>Turn off compile batching when using Visual Studio Generators &lt;#visual-studio-generators&gt;.</p>
<p>This variable is used to initialize the <b>VS_NO_COMPILE_BATCHING</b> &lt;#prop_tgt:VS_NO_COMPILE_BATCHING&gt; property on all targets when they are created. See that target property for additional information.</p> <h3>Example</h3>
<p>This shows setting the property for the target <b>foo</b> using the variable.</p> 
<pre>set(CMAKE_VS_NO_COMPILE_BATCHING ON)
add_library(foo SHARED foo.cpp)
</pre>
<h3>CMAKE_VS_SDK_EXCLUDE_DIRECTORIES</h3>
<p>Added in version 3.12.</p>

<p>This variable allows to override Visual Studio default Exclude Directories.</p> <h3>CMAKE_VS_SDK_EXECUTABLE_DIRECTORIES</h3>
<p>Added in version 3.12.</p>

<p>This variable allows to override Visual Studio default Executable Directories.</p> <h3>CMAKE_VS_SDK_INCLUDE_DIRECTORIES</h3>
<p>Added in version 3.12.</p>

<p>This variable allows to override Visual Studio default Include Directories.</p> <h3>CMAKE_VS_SDK_LIBRARY_DIRECTORIES</h3>
<p>Added in version 3.12.</p>

<p>This variable allows to override Visual Studio default Library Directories.</p> <h3>CMAKE_VS_SDK_LIBRARY_WINRT_DIRECTORIES</h3>
<p>Added in version 3.12.</p>

<p>This variable allows to override Visual Studio default Library WinRT Directories.</p> <h3>CMAKE_VS_SDK_REFERENCE_DIRECTORIES</h3>
<p>Added in version 3.12.</p>

<p>This variable allows to override Visual Studio default Reference Directories.</p> <h3>CMAKE_VS_SDK_SOURCE_DIRECTORIES</h3>
<p>Added in version 3.12.</p>

<p>This variable allows to override Visual Studio default Source Directories.</p> <h3>CMAKE_VS_WINRT_BY_DEFAULT</h3>
<p>Added in version 3.13.</p>

<p>Inform Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2010 and above that the target platform enables WinRT compilation by default and it needs to be explicitly disabled if <b>/ZW</b> or <b>VS_WINRT_COMPONENT</b> &lt;#prop_tgt:VS_WINRT_COMPONENT&gt; is omitted (as opposed to enabling it when either of those options is present)</p>
<p>This makes cmake configuration consistent in terms of WinRT among platforms - if you did not enable the WinRT compilation explicitly, it will be disabled (by either not enabling it or explicitly disabling it)</p>
<p>Note: WinRT compilation is always explicitly disabled for C language source files, even if it is expliclty enabled for a project</p>
<p>This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; for such platforms.</p> <h3>CMAKE_WATCOM_RUNTIME_LIBRARY</h3>
<p>Added in version 3.24.</p>

<p>Select the Watcom runtime library for use by compilers targeting the Watcom ABI. This variable is used to initialize the <b>WATCOM_RUNTIME_LIBRARY</b> &lt;#prop_tgt:WATCOM_RUNTIME_LIBRARY&gt; property on all targets as they are created. It is also propagated by calls to the <b>try_compile()</b> &lt;#command:try_compile&gt; command into the test project.</p>
<p>The allowed values are:</p> <dl> 
<dt><b><b>SingleThreaded</b></b></dt> 
<dd>Compile without additional flags to use a single-threaded statically-linked runtime library.</dd> 
<dt><b><b>SingleThreadedDLL</b></b></dt> 
<dd>Compile with <b>-br</b> or equivalent flag(s) to use a single-threaded dynamically-linked runtime library. This is not available for Linux targets.</dd> 
<dt><b><b>MultiThreaded</b></b></dt> 
<dd>Compile with <b>-bm</b> or equivalent flag(s) to use a multi-threaded statically-linked runtime library.</dd> 
<dt><b><b>MultiThreadedDLL</b></b></dt> 
<dd>Compile with <b>-bm -br</b> or equivalent flag(s) to use a multi-threaded dynamically-linked runtime library. This is not available for Linux targets.</dd>
</dl><p>The value is ignored on non-Watcom compilers but an unsupported value will be rejected as an error when using a compiler targeting the Watcom ABI.</p>
<p>The value may also be the empty string (<b>&quot;&quot;</b>) in which case no runtime library selection flag will be added explicitly by CMake.</p>
<p>Use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; to support per-configuration specification.</p>
<p>For example, the code:</p> 
<pre>set(CMAKE_WATCOM_RUNTIME_LIBRARY &quot;MultiThreaded&quot;)
</pre>
<p>selects for all following targets a multi-threaded statically-linked runtime library.</p>
<p>If this variable is not set then the <b>WATCOM_RUNTIME_LIBRARY</b> &lt;#prop_tgt:WATCOM_RUNTIME_LIBRARY&gt; target property will not be set automatically. If that property is not set then CMake uses the default value <b>MultiThreadedDLL</b> on Windows and <b>SingleThreaded</b> on other platforms to select a Watcom runtime library.</p>
<p><b>Note:</b></p> <p>This variable has effect only when policy <b>CMP0136</b> &lt;#policy:CMP0136&gt; is set to <b>NEW</b> prior to the first <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command that enables a language using a compiler targeting the Watcom ABI.</p><h3>CMAKE_WIN32_EXECUTABLE</h3>
<p>Default value for <b>WIN32_EXECUTABLE</b> &lt;#prop_tgt:WIN32_EXECUTABLE&gt; of targets.</p>
<p>This variable is used to initialize the <b>WIN32_EXECUTABLE</b> &lt;#prop_tgt:WIN32_EXECUTABLE&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_WINDOWS_EXPORT_ALL_SYMBOLS</h3>
<p>Added in version 3.4.</p>

<p>Default value for <b>WINDOWS_EXPORT_ALL_SYMBOLS</b> &lt;#prop_tgt:WINDOWS_EXPORT_ALL_SYMBOLS&gt; target property. This variable is used to initialize the property on each target as it is created.</p> <h3>CMAKE_XCODE_ATTRIBUTE_&lt;an-attribute&gt;</h3>
<p>Added in version 3.1.</p>

<p>Set Xcode target attributes directly.</p>
<p>Tell the <b>Xcode</b> &lt;#generator:Xcode&gt; generator to set <b>&lt;an-attribute&gt;</b> to a given value in the generated Xcode project. Ignored on other generators.</p>
<p>This offers low-level control over the generated Xcode project file. It is meant as a last resort for specifying settings that CMake does not otherwise have a way to control. Although this can override a setting CMake normally produces on its own, doing so bypasses CMake's model of the project and can break things.</p>
<p>See the <b>XCODE_ATTRIBUTE_&lt;an-attribute&gt;</b> &lt;#prop_tgt:XCODE_ATTRIBUTE_&lt;an-attribute&gt;&gt; target property to set attributes on a specific target.</p>
<p>Contents of <b>CMAKE_XCODE_ATTRIBUTE_&lt;an-attribute&gt;</b> may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>EXECUTABLE_OUTPUT_PATH</h3>
<p>Old executable location variable.</p>
<p>The target property <b>RUNTIME_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:RUNTIME_OUTPUT_DIRECTORY&gt; supersedes this variable for a target if it is set. Executable targets are otherwise placed in this directory.</p> <h3>LIBRARY_OUTPUT_PATH</h3>
<p>Old library location variable.</p>
<p>The target properties <b>ARCHIVE_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_DIRECTORY&gt;, <b>LIBRARY_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:LIBRARY_OUTPUT_DIRECTORY&gt;, and <b>RUNTIME_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:RUNTIME_OUTPUT_DIRECTORY&gt; supersede this variable for a target if they are set. Library targets are otherwise placed in this directory.</p> <h2>VARIABLES FOR LANGUAGES</h2> <h3>CMAKE_C_COMPILE_FEATURES</h3>
<p>Added in version 3.1.</p>

<p>List of features known to the C compiler</p>
<p>These features are known to be available for use with the C compiler. This list is a subset of the features listed in the <b>CMAKE_C_KNOWN_FEATURES</b> &lt;#prop_gbl:CMAKE_C_KNOWN_FEATURES&gt; global property.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_C_EXTENSIONS</h3>
<p>Added in version 3.1.</p>

<p>Default value for <b>C_EXTENSIONS</b> &lt;#prop_tgt:C_EXTENSIONS&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_C_STANDARD</h3>
<p>Added in version 3.1.</p>

<p>Default value for <b>C_STANDARD</b> &lt;#prop_tgt:C_STANDARD&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_C_STANDARD_REQUIRED</h3>
<p>Added in version 3.1.</p>

<p>Default value for <b>C_STANDARD_REQUIRED</b> &lt;#prop_tgt:C_STANDARD_REQUIRED&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CUDA_ARCHITECTURES</h3>
<p>Added in version 3.18.</p>

<p>Default value for <b>CUDA_ARCHITECTURES</b> &lt;#prop_tgt:CUDA_ARCHITECTURES&gt; property of targets.</p>
<p>Initialized by the <b>CUDAARCHS</b> &lt;#envvar:CUDAARCHS&gt; environment variable if set. Otherwise as follows depending on <b>CMAKE_CUDA_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt;:</p> <ul> <li>For <b>Clang</b>: the oldest architecture that works.</li> <li>For <b>NVIDIA</b>: the default architecture chosen by the compiler. See policy <b>CMP0104</b> &lt;#policy:CMP0104&gt;.</li>
</ul><p>Users are encouraged to override this, as the default varies across compilers and compiler versions.</p>
<p>This variable is used to initialize the <b>CUDA_ARCHITECTURES</b> &lt;#prop_tgt:CUDA_ARCHITECTURES&gt; property on all targets. See the target property for additional information.</p> <h3>Examples</h3> 
<pre>cmake_minimum_required(VERSION)
if(NOT DEFINED CMAKE_CUDA_ARCHITECTURES)
  set(CMAKE_CUDA_ARCHITECTURES 75)
endif()
project(example LANGUAGES CUDA)
</pre>
<p><b>CMAKE_CUDA_ARCHITECTURES</b> will default to <b>75</b> unless overridden by the user.</p> <h3>CMAKE_CUDA_COMPILE_FEATURES</h3>
<p>Added in version 3.17.</p>

<p>List of features known to the CUDA compiler</p>
<p>These features are known to be available for use with the CUDA compiler. This list is a subset of the features listed in the <b>CMAKE_CUDA_KNOWN_FEATURES</b> &lt;#prop_gbl:CMAKE_CUDA_KNOWN_FEATURES&gt; global property.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CUDA_EXTENSIONS</h3>
<p>Added in version 3.8.</p>

<p>Default value for <b>CUDA_EXTENSIONS</b> &lt;#prop_tgt:CUDA_EXTENSIONS&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CUDA_HOST_COMPILER</h3>
<p>Added in version 3.10.</p>

<p>This is the original CUDA-specific name for the more general <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER&gt; variable. See the latter for details.</p> <h3>CMAKE_CUDA_STANDARD</h3>
<p>Added in version 3.8.</p>

<p>Default value for <b>CUDA_STANDARD</b> &lt;#prop_tgt:CUDA_STANDARD&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CUDA_STANDARD_REQUIRED</h3>
<p>Added in version 3.8.</p>

<p>Default value for <b>CUDA_STANDARD_REQUIRED</b> &lt;#prop_tgt:CUDA_STANDARD_REQUIRED&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CUDA_TOOLKIT_INCLUDE_DIRECTORIES</h3>
<p>Added in version 3.8.</p>

<p>When the <b>CUDA</b> language has been enabled, this provides a semicolon-separated list &lt;#cmake-language-lists&gt; of include directories provided by the CUDA Toolkit. The value may be useful for C++ source files to include CUDA headers.</p> <h3>CMAKE_CXX_COMPILE_FEATURES</h3>
<p>Added in version 3.1.</p>

<p>List of features known to the C++ compiler</p>
<p>These features are known to be available for use with the C++ compiler. This list is a subset of the features listed in the <b>CMAKE_CXX_KNOWN_FEATURES</b> &lt;#prop_gbl:CMAKE_CXX_KNOWN_FEATURES&gt; global property.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CXX_COMPILER_IMPORT_STD</h3>
<p>Added in version 3.30.</p>

<p>A list of C++ standard levels for which <b>import std</b> support exists for the current C++ toolchain. Support for C++&lt;NN&gt; may be detected using a <b>&lt;NN&gt; IN_LIST CMAKE_CXX_COMPILER_IMPORT_STD</b> predicate with the <b>if()</b> &lt;#command:if&gt; command.</p>
<p><b>Note:</b></p> <p>This variable is meaningful only when experimental support for <b>import</b> <b>std;</b> has been enabled by the <b>CMAKE_EXPERIMENTAL_CXX_IMPORT_STD</b> gate.</p><h3>CMAKE_CXX_EXTENSIONS</h3>
<p>Added in version 3.1.</p>

<p>Default value for <b>CXX_EXTENSIONS</b> &lt;#prop_tgt:CXX_EXTENSIONS&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CXX_STANDARD</h3>
<p>Added in version 3.1.</p>

<p>Default value for <b>CXX_STANDARD</b> &lt;#prop_tgt:CXX_STANDARD&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_CXX_STANDARD_REQUIRED</h3>
<p>Added in version 3.1.</p>

<p>Default value for <b>CXX_STANDARD_REQUIRED</b> &lt;#prop_tgt:CXX_STANDARD_REQUIRED&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_Fortran_MODDIR_DEFAULT</h3>
<p>Fortran default module output directory.</p>
<p>Most Fortran compilers write <b>.mod</b> files to the current working directory. For those that do not, this is set to <b>.</b> and used when the <b>Fortran_MODULE_DIRECTORY</b> &lt;#prop_tgt:Fortran_MODULE_DIRECTORY&gt; target property is not set.</p> <h3>CMAKE_Fortran_MODDIR_FLAG</h3>
<p>Fortran flag for module output directory.</p>
<p>This stores the flag needed to pass the value of the <b>Fortran_MODULE_DIRECTORY</b> &lt;#prop_tgt:Fortran_MODULE_DIRECTORY&gt; target property to the compiler.</p> <h3>CMAKE_Fortran_MODOUT_FLAG</h3>
<p>Fortran flag to enable module output.</p>
<p>Most Fortran compilers write <b>.mod</b> files out by default. For others, this stores the flag needed to enable module output.</p> <h3>CMAKE_HIP_ARCHITECTURES</h3>
<p>Added in version 3.21.</p>

<p>List of GPU architectures to for which to generate device code. Architecture names are interpreted based on <b>CMAKE_HIP_PLATFORM</b> &lt;#variable:CMAKE_HIP_PLATFORM&gt;.</p>
<p>This is initialized based on the value of <b>CMAKE_HIP_PLATFORM</b> &lt;#variable:CMAKE_HIP_PLATFORM&gt;:</p> <dl> 
<dt><b><b>amd</b></b></dt> 
<dd>Uses architectures reported by <b>rocm_agent_enumerator</b>, if available, and otherwise to a default chosen by the compiler.</dd> 
<dt><b><b>spirv</b></b></dt> 
<dd>Defaults to <b>OFF</b>. The HIP package (e.g., chipStar) handles targeting via its own configuration.</dd>
</dl><p>This variable is used to initialize the <b>HIP_ARCHITECTURES</b> &lt;#prop_tgt:HIP_ARCHITECTURES&gt; property on all targets. See the target property for additional information.</p> <h3>CMAKE_HIP_COMPILE_FEATURES</h3>
<p>Added in version 3.21.</p>

<p>List of features known to the HIP compiler</p>
<p>These features are known to be available for use with the HIP compiler. This list is a subset of the features listed in the <b>CMAKE_HIP_KNOWN_FEATURES</b> &lt;#prop_gbl:CMAKE_HIP_KNOWN_FEATURES&gt; global property.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_HIP_EXTENSIONS</h3>
<p>Added in version 3.21.</p>

<p>Default value for <b>HIP_EXTENSIONS</b> &lt;#prop_tgt:HIP_EXTENSIONS&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_HIP_PLATFORM</h3>
<p>Added in version 3.28.</p>

<p>GPU platform for which HIP language sources are to be compiled.</p>
<p>The value must be one of:</p> <dl> 
<dt><b><b>amd</b></b></dt> 
<dd>AMD GPUs</dd> 
<dt><b><b>nvidia</b></b></dt> 
<dd>NVIDIA GPUs</dd> 
<dt><b><b>spirv</b></b></dt> 
<dd>Added in version 4.3.  <p>SPIR-V target (e.g., chipStar)</p> </dd>
</dl><p>If not specified, a default is computed via <b>hipconfig --platform</b>.</p>
<p><b>CMAKE_HIP_ARCHITECTURES</b> &lt;#variable:CMAKE_HIP_ARCHITECTURES&gt; entries are interpreted with as architectures of the GPU platform.</p>
<p><b>CMAKE_HIP_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; must target the same GPU platform.</p> <h3>CMAKE_HIP_STANDARD</h3>
<p>Added in version 3.21.</p>

<p>Default value for <b>HIP_STANDARD</b> &lt;#prop_tgt:HIP_STANDARD&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_HIP_STANDARD_REQUIRED</h3>
<p>Added in version 3.21.</p>

<p>Default value for <b>HIP_STANDARD_REQUIRED</b> &lt;#prop_tgt:HIP_STANDARD_REQUIRED&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_ISPC_HEADER_DIRECTORY</h3>
<p>Added in version 3.19.</p>

<p>ISPC generated header output directory.</p>
<p>This variable is used to initialize the <b>ISPC_HEADER_DIRECTORY</b> &lt;#prop_tgt:ISPC_HEADER_DIRECTORY&gt; property on all the targets. See the target property for additional information.</p> <h3>CMAKE_ISPC_HEADER_SUFFIX</h3>
<p>Added in version 3.19.2.</p>

<p>Output suffix to be used for ISPC generated headers.</p>
<p>This variable is used to initialize the <b>ISPC_HEADER_SUFFIX</b> &lt;#prop_tgt:ISPC_HEADER_SUFFIX&gt; property on all the targets. See the target property for additional information.</p> <h3>CMAKE_ISPC_INSTRUCTION_SETS</h3>
<p>Added in version 3.19.</p>

<p>Default value for <b>ISPC_INSTRUCTION_SETS</b> &lt;#prop_tgt:ISPC_INSTRUCTION_SETS&gt; property of targets.</p>
<p>This variable is used to initialize the <b>ISPC_INSTRUCTION_SETS</b> &lt;#prop_tgt:ISPC_INSTRUCTION_SETS&gt; property on all targets. See the target property for additional information.</p> <h3>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_MACHINE</h3>
<p>Added in version 3.7.1.</p>

<p>When Cross Compiling for Android &lt;#cross-compiling-for-android&gt; this variable contains the toolchain binutils machine name (e.g. <b>gcc -dumpmachine</b>). The binutils typically have a <b>&lt;machine&gt;-</b> prefix on their name.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX&gt; and <b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android &lt;#cross-compiling-for-android&gt; this variable contains the absolute path prefixing the toolchain GNU compiler and its binutils.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX&gt; and <b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_MACHINE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_MACHINE&gt;.</p>
<p>For example, the path to the linker is:</p> 
<pre>${CMAKE_CXX_ANDROID_TOOLCHAIN_PREFIX}ld${CMAKE_CXX_ANDROID_TOOLCHAIN_SUFFIX}
</pre>
<h3>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX</h3>
<p>Added in version 3.7.</p>

<p>When Cross Compiling for Android &lt;#cross-compiling-for-android&gt; this variable contains the host platform suffix of the toolchain GNU compiler and its binutils.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX&gt; and <b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_MACHINE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_MACHINE&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_ARCHIVE_APPEND</h3>
<p>Rule variable to append to a static archive.</p>
<p>This is a rule variable that tells CMake how to append to a static archive. It is used in place of <b>CMAKE_&lt;LANG&gt;_CREATE_STATIC_LIBRARY</b> &lt;#variable:CMAKE_&lt;LANG&gt;_CREATE_STATIC_LIBRARY&gt; on some platforms in order to support large object counts. See also <b>CMAKE_&lt;LANG&gt;_ARCHIVE_CREATE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVE_CREATE&gt; and <b>CMAKE_&lt;LANG&gt;_ARCHIVE_FINISH</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVE_FINISH&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_ARCHIVE_CREATE</h3>
<p>Rule variable to create a new static archive.</p>
<p>This is a rule variable that tells CMake how to create a static archive. It is used in place of <b>CMAKE_&lt;LANG&gt;_CREATE_STATIC_LIBRARY</b> &lt;#variable:CMAKE_&lt;LANG&gt;_CREATE_STATIC_LIBRARY&gt; on some platforms in order to support large object counts. See also <b>CMAKE_&lt;LANG&gt;_ARCHIVE_APPEND</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVE_APPEND&gt; and <b>CMAKE_&lt;LANG&gt;_ARCHIVE_FINISH</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVE_FINISH&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_ARCHIVE_FINISH</h3>
<p>Rule variable to finish an existing static archive.</p>
<p>This is a rule variable that tells CMake how to finish a static archive. It is used in place of <b>CMAKE_&lt;LANG&gt;_CREATE_STATIC_LIBRARY</b> &lt;#variable:CMAKE_&lt;LANG&gt;_CREATE_STATIC_LIBRARY&gt; on some platforms in order to support large object counts. See also <b>CMAKE_&lt;LANG&gt;_ARCHIVE_CREATE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVE_CREATE&gt; and <b>CMAKE_&lt;LANG&gt;_ARCHIVE_APPEND</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVE_APPEND&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_ARCHIVER_WRAPPER_FLAG</h3>
<p>Added in version 4.0.</p>

<p>Defines the syntax of compiler driver option to pass options to the archiver tool. It will be used to translate the <b>ARCHIVER:</b> prefix in the static library options (see <b>STATIC_LIBRARY_OPTIONS</b> &lt;#prop_tgt:STATIC_LIBRARY_OPTIONS&gt;).</p>
<p>This variable holds a semicolon-separated list &lt;#cmake-language-lists&gt; of tokens. If a space (i.e. &quot; &quot;) is specified as last token, flag and <b>ARCHIVER:</b> arguments will be specified as separate arguments to the compiler driver. The <b>CMAKE_&lt;LANG&gt;_ARCHIVER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVER_WRAPPER_FLAG_SEP&gt; variable can be specified to manage concatenation of arguments.</p>
<p>See <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; variable for examples of definitions because <b>CMAKE_&lt;LANG&gt;_ARCHIVER_WRAPPER_FLAG</b> use the same syntax.</p> <h3>CMAKE_&lt;LANG&gt;_ARCHIVER_WRAPPER_FLAG_SEP</h3>
<p>Added in version 4.0.</p>

<p>This variable is used with <b>CMAKE_&lt;LANG&gt;_ARCHIVER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ARCHIVER_WRAPPER_FLAG&gt; variable to format <b>ARCHIVER:</b> prefix in the static library options (see <b>STATIC_LIBRARY_OPTIONS</b> &lt;#prop_tgt:STATIC_LIBRARY_OPTIONS&gt;).</p>
<p>When specified, arguments of the <b>ARCHIVER:</b> prefix will be concatenated using this value as separator.</p> <h3>CMAKE_&lt;LANG&gt;_BYTE_ORDER</h3>
<p>Added in version 3.20.</p>

<p>Byte order of <b>&lt;LANG&gt;</b> compiler target architecture, if known. If defined and not empty, the value is one of:</p> <dl> 
<dt><b><b>BIG_ENDIAN</b></b></dt> 
<dd>The target architecture is Big Endian.</dd> 
<dt><b><b>LITTLE_ENDIAN</b></b></dt> 
<dd>The target architecture is Little Endian.</dd>
</dl><p>This is defined for languages <b>C</b>, <b>CXX</b>, <b>OBJC</b>, <b>OBJCXX</b>, and <b>CUDA</b>.</p>
<p>If <b>CMAKE_OSX_ARCHITECTURES</b> &lt;#variable:CMAKE_OSX_ARCHITECTURES&gt; specifies multiple architectures, the value of <b>CMAKE_&lt;LANG&gt;_BYTE_ORDER</b> is non-empty only if all architectures share the same byte order.</p> <h3>Examples</h3> <h3>Example: Checking Endianness</h3>
<p>Checking endianness (byte order) of the target architecture in a CMake project, where <b>C</b> language is one of the enabled languages, and storing the result in a variable <b>WORDS_BIGENDIAN</b>:</p> 
<pre>if(CMAKE_C_BYTE_ORDER STREQUAL &quot;BIG_ENDIAN&quot;)
  set(WORDS_BIGENDIAN TRUE)
elseif(CMAKE_C_BYTE_ORDER STREQUAL &quot;LITTLE_ENDIAN&quot;)
  set(WORDS_BIGENDIAN FALSE)
else()
  set(WORDS_BIGENDIAN FALSE)
  message(WARNING &quot;Endianness could not be determined.&quot;)
endif()
</pre>
<p>Or, if the project doesn't have <b>C</b> language enabled, it can be replaced with some other enabled language. For example, if <b>CXX</b> is enabled:</p> 
<pre>if(CMAKE_CXX_BYTE_ORDER STREQUAL &quot;BIG_ENDIAN&quot;)
  set(WORDS_BIGENDIAN TRUE)
elseif(CMAKE_CXX_BYTE_ORDER STREQUAL &quot;LITTLE_ENDIAN&quot;)
  set(WORDS_BIGENDIAN FALSE)
else()
  set(WORDS_BIGENDIAN FALSE)
  message(WARNING &quot;Endianness could not be determined.&quot;)
endif()
</pre>
<p>Note, that in most cases this can be simplified by only checking for a big-endian target:</p> 
<pre>if(CMAKE_C_BYTE_ORDER STREQUAL &quot;BIG_ENDIAN&quot;)
  set(WORDS_BIGENDIAN TRUE)
else()
  set(WORDS_BIGENDIAN FALSE)
endif()
</pre>
<h3>Example: Per-language Endianness Check</h3>
<p>Most of the time, architectures used today are consistent in endianness across compilers. But here's when per-language endianness check can matter:</p> <ul> <li>Cross-compilation to different architectures (e.g., big-endian embedded system).</li> <li>Heterogeneous toolchains where one target architecture is for C language and another target is for different language.</li> <li>Static libraries or binaries reused across platforms (e.g., distributing precompiled CUDA kernels).</li>
</ul>
<pre>if(CMAKE_C_BYTE_ORDER)
  message(STATUS &quot;C byte order: ${CMAKE_C_BYTE_ORDER}&quot;)
endif()
if(CMAKE_CXX_BYTE_ORDER)
  message(STATUS &quot;C++ byte order: ${CMAKE_CXX_BYTE_ORDER}&quot;)
endif()
if(CMAKE_CUDA_BYTE_ORDER)
  message(STATUS &quot;CUDA byte order: ${CMAKE_CUDA_BYTE_ORDER}&quot;)
endif()
</pre>
<h3>CMAKE_&lt;LANG&gt;_COMPILE_OBJECT</h3>
<p>Rule variable to compile a single object file.</p>
<p>This is a rule variable that tells CMake how to compile a single object file for the language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER</h3>
<p>The full path to the compiler for <b>LANG</b>.</p>
<p>This is the command that will be used as the <b>&lt;LANG&gt;</b> compiler. Once set, you can not change this variable.</p> <h3>Usage</h3>
<p>This variable can be set by the user during the first time a build tree is configured.</p>
<p>If a non-full path value is supplied then CMake will resolve the full path of the compiler.</p>
<p>The variable could be set in a user supplied toolchain file or via <b>-D</b> &lt;#cmdoption-cmake-D&gt; on the command line.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included as items in a list; they can not be changed.</p>
<pre>#set within user supplied toolchain file
set(CMAKE_C_COMPILER /full/path/to/qcc --arg1 --arg2)
</pre>
<p>or</p> 
<pre>$ cmake ... -DCMAKE_C_COMPILER='qcc;--arg1;--arg2'
</pre>
<h3>CMAKE_&lt;LANG&gt;_COMPILER_EXTERNAL_TOOLCHAIN</h3>
<p>The external toolchain for cross-compiling, if supported.</p>
<p>Some compiler toolchains do not ship their own auxiliary utilities such as archivers and linkers. The compiler driver may support a command-line argument to specify the location of such tools. <b>CMAKE_&lt;LANG&gt;_COMPILER_EXTERNAL_TOOLCHAIN</b> may be set to a path to the external toolchain and will be passed to the compiler driver if supported.</p>
<p>This variable may only be set in a toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_ID</h3>
<p>Compiler identification string.</p>
<p>A short string unique to the compiler vendor. Possible values include:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Name</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Absoft</b></td> <td>Absoft Fortran</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ADSP</b></td> <td>Analog VisualDSP++</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>AppleClang</b></td> <td>Apple Clang</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ARMCC</b></td> <td>ARM Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ARMClang</b></td> <td>ARM Compiler based on Clang</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Bruce</b></td> <td>Bruce C Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CCur</b></td> <td>Concurrent Fortran</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Clang</b></td> <td>LLVM Clang &lt;https://clang.llvm.org&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Cray</b></td> <td>Cray Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CrayClang</b></td> <td>Cray Clang-based Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Diab</b></td> <td>Wind River Systems Diab Compiler &lt;https://www.windriver.com/resource/wind-river-diab-compiler-product-overview&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Embarcadero</b>, <b>Borland</b></td> <td>Embarcadero &lt;https://www.embarcadero.com&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Flang</b></td> <td>Classic Flang Fortran Compiler &lt;https://github.com/flang-compiler/flang&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LLVMFlang</b></td> <td>LLVM Flang Fortran Compiler &lt;https://github.com/llvm/llvm-project/tree/main/flang&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Fujitsu</b></td> <td>Fujitsu HPC compiler (Trad mode)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FujitsuClang</b></td> <td>Fujitsu HPC compiler (Clang mode)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>G95</b></td> <td>G95 Fortran &lt;https://g95.sourceforge.net&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>GNU</b></td> <td>GNU Compiler Collection &lt;https://gcc.gnu.org&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>GHS</b></td> <td>Green Hills Software &lt;https://www.ghs.com/products/compiler.html&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HP</b></td> <td>Hewlett-Packard Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>IAR</b></td> <td>IAR Systems</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Intel</b></td> <td>Intel Classic Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>IntelLLVM</b></td> <td>Intel LLVM-Based Compiler &lt;https://www.intel.com/content/www/us/en/developer/tools/oneapi/overview.html&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LCC</b></td> <td>MCST Elbrus C/C++/Fortran Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LFortran</b></td> <td>LFortran Fortran Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MSVC</b></td> <td>Microsoft Visual Studio &lt;https://visualstudio.microsoft.com&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>NVHPC</b></td> <td>NVIDIA HPC Compiler &lt;https://developer.nvidia.com/hpc-compilers&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>NVIDIA</b></td> <td>NVIDIA CUDA Compiler &lt;https://developer.nvidia.com/cuda-llvm-compiler&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>OrangeC</b></td> <td>OrangeC Compiler &lt;https://github.com/LADSoft/OrangeC&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>OpenWatcom</b></td> <td>Open Watcom &lt;https://open-watcom.github.io&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>PGI</b></td> <td>The Portland Group</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>PathScale</b></td> <td>PathScale</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>QCC</b></td> <td>QNX C/C++ compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Renesas</b></td> <td>Renesas Compiler &lt;https://www.renesas.com&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SCO</b></td> <td>SCO OpenServer/UnixWare C/C++ Compiler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SDCC</b></td> <td>Small Device C Compiler &lt;https://sdcc.sourceforge.net&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SunPro</b></td> <td>Oracle Developer Studio</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Tasking</b></td> <td>Tasking Compiler Toolsets &lt;https://www.tasking.com&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TI</b></td> <td>Texas Instruments</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TIClang</b></td> <td>Texas Instruments Clang-based Compilers &lt;https://www.ti.com/tool/download/ARM-CGT-CLANG&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TinyCC</b></td> <td>Tiny C Compiler &lt;https://bellard.org/tcc&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>XL</b>, <b>VisualAge</b>, <b>zOS</b></td> <td>IBM XL</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>XLClang</b></td> <td>IBM Clang-based XL</td> </tr> <tr> <td style="border-right-style: solid;"><b>IBMClang</b></td> <td>IBM LLVM-based Compiler</td> </tr>
</table>
<p>This variable is not guaranteed to be defined for all compilers or languages.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_LOADED</h3>
<p>Defined to true if the language is enabled.</p>
<p>When language <b>&lt;LANG&gt;</b> is enabled by <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; this variable is defined to <b>1</b>.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_PREDEFINES_COMMAND</h3>
<p>Added in version 3.10.</p>

<p>Command that outputs the compiler pre definitions.</p>
<p>See <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; which uses <b>CMAKE_CXX_COMPILER_PREDEFINES_COMMAND</b> to generate the <b>AUTOMOC_COMPILER_PREDEFINES</b> &lt;#prop_tgt:AUTOMOC_COMPILER_PREDEFINES&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_TARGET</h3>
<p>The target for cross-compiling, if supported.</p>
<p>Some compiler drivers are inherently cross-compilers, such as clang and QNX qcc. These compiler drivers support a command-line argument to specify the target to cross-compile for.</p>
<p>This variable may only be set in a toolchain file specified by the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</h3>
<p>Compiler version string.</p>
<p>Compiler version in major[.minor[.patch[.tweak]]] format. This variable is not guaranteed to be defined for all compilers or languages.</p>
<p>For example <b>CMAKE_C_COMPILER_VERSION</b> and <b>CMAKE_CXX_COMPILER_VERSION</b> might indicate the respective C and C++ compiler version.</p> <h3>CMAKE_&lt;LANG&gt;_CREATE_SHARED_LIBRARY</h3>
<p>Rule variable to create a shared library.</p>
<p>This is a rule variable that tells CMake how to create a shared library for the language <b>&lt;LANG&gt;</b>. This rule variable is a <b>;</b> delimited list of commands to run to perform the linking step.</p> <h3>CMAKE_&lt;LANG&gt;_CREATE_SHARED_LIBRARY_ARCHIVE</h3>
<p>Added in version 3.31.</p>

<p>Rule variable to create a shared library with archive.</p>
<p>This is a rule variable that tells CMake how to create a shared library with an archive for the language &lt;LANG&gt;. This rule variable is a ; delimited list of commands to run to perform the linking step.</p> <h3>CMAKE_&lt;LANG&gt;_CREATE_SHARED_MODULE</h3>
<p>Rule variable to create a shared module.</p>
<p>This is a rule variable that tells CMake how to create a shared library for the language <b>&lt;LANG&gt;</b>. This rule variable is a <b>;</b> delimited list of commands to run.</p> <h3>CMAKE_&lt;LANG&gt;_CREATE_STATIC_LIBRARY</h3>
<p>Rule variable to create a static library.</p>
<p>This is a rule variable that tells CMake how to create a static library for the language <b>&lt;LANG&gt;</b>.</p> <h3>CMAKE_&lt;LANG&gt;_EXTENSIONS</h3>
<p>The variations are:</p> <ul> <li><b>CMAKE_C_EXTENSIONS</b> &lt;#variable:CMAKE_C_EXTENSIONS&gt;</li> <li><b>CMAKE_CXX_EXTENSIONS</b> &lt;#variable:CMAKE_CXX_EXTENSIONS&gt;</li> <li><b>CMAKE_CUDA_EXTENSIONS</b> &lt;#variable:CMAKE_CUDA_EXTENSIONS&gt;</li> <li><b>CMAKE_HIP_EXTENSIONS</b> &lt;#variable:CMAKE_HIP_EXTENSIONS&gt;</li> <li><b>CMAKE_OBJC_EXTENSIONS</b> &lt;#variable:CMAKE_OBJC_EXTENSIONS&gt;</li> <li><b>CMAKE_OBJCXX_EXTENSIONS</b> &lt;#variable:CMAKE_OBJCXX_EXTENSIONS&gt;</li>
</ul><p>Default values for <b>&lt;LANG&gt;_EXTENSIONS</b> &lt;#prop_tgt:&lt;LANG&gt;_EXTENSIONS&gt; target properties if set when a target is created. For the compiler's default setting see <b>CMAKE_&lt;LANG&gt;_EXTENSIONS_DEFAULT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_EXTENSIONS_DEFAULT&gt;.</p>
<p>For supported CMake versions see the respective pages.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_&lt;LANG&gt;_EXTENSIONS_DEFAULT</h3>
<p>Added in version 3.22.</p>

<p>Compiler's default extensions mode. Used as the default for the <b>&lt;LANG&gt;_EXTENSIONS</b> &lt;#prop_tgt:&lt;LANG&gt;_EXTENSIONS&gt; target property when <b>CMAKE_&lt;LANG&gt;_EXTENSIONS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_EXTENSIONS&gt; is not set (see <b>CMP0128</b> &lt;#policy:CMP0128&gt;).</p>
<p>This variable is read-only. Modifying it is undefined behavior.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS</h3>
<p>Language-wide flags for language <b>&lt;LANG&gt;</b> used when building for all configurations. These flags will be passed to all invocations of the compiler. This includes invocations that drive compiling and those that drive linking.</p>
<p>For each language, if this variable is not defined, it is initialized and stored in the cache using values from environment variables in combination with CMake's builtin defaults for the toolchain:</p> <ul> <li><b>CMAKE_C_FLAGS</b>: Initialized by the <b>CFLAGS</b> &lt;#envvar:CFLAGS&gt; environment variable.</li> <li><b>CMAKE_CXX_FLAGS</b>: Initialized by the <b>CXXFLAGS</b> &lt;#envvar:CXXFLAGS&gt; environment variable.</li> <li><b>CMAKE_CUDA_FLAGS</b>: Initialized by the <b>CUDAFLAGS</b> &lt;#envvar:CUDAFLAGS&gt; environment variable.</li> <li><b>CMAKE_Fortran_FLAGS</b>: Initialized by the <b>FFLAGS</b> &lt;#envvar:FFLAGS&gt; environment variable.</li> <li><b>CMAKE_CSharp_FLAGS</b>: Initialized by the <b>CSFLAGS</b> &lt;#envvar:CSFLAGS&gt; environment variable.</li> <li><b>CMAKE_HIP_FLAGS</b>: Initialized by the <b>HIPFLAGS</b> &lt;#envvar:HIPFLAGS&gt; environment variable.</li> <li><b>CMAKE_ISPC_FLAGS</b>: Initialized by the <b>ISPCFLAGS</b> &lt;#envvar:ISPCFLAGS&gt; environment variable.</li> <li><b>CMAKE_OBJC_FLAGS</b>: Initialized by the <b>OBJCFLAGS</b> &lt;#envvar:OBJCFLAGS&gt; environment variable.</li> <li><b>CMAKE_OBJCXX_FLAGS</b>: Initialized by the <b>OBJCXXFLAGS</b> &lt;#envvar:OBJCXXFLAGS&gt; environment variable.</li>
</ul><p>This value is a command-line string fragment. Therefore, multiple options should be separated by spaces, and options with spaces should be quoted.</p>
<p>The flags in this variable will be passed before those in the per-configuration <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; variable. On invocations driving compiling, flags from both variables will be passed before flags added by commands such as <b>add_compile_options()</b> &lt;#command:add_compile_options&gt; and <b>target_compile_options()</b> &lt;#command:target_compile_options&gt;. On invocations driving linking, they will be passed before flags added by commands such as <b>add_link_options()</b> &lt;#command:add_link_options&gt; and <b>target_link_options()</b> &lt;#command:target_link_options&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</h3>
<p>Language-wide flags for language <b>&lt;LANG&gt;</b> used when building for the <b>&lt;CONFIG&gt;</b> configuration. These flags will be passed to all invocations of the compiler in the corresponding configuration. This includes invocations that drive compiling and those that drive linking.</p>
<p>The flags in this variable will be passed after those in the <b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable. On invocations driving compiling, flags from both variables will be passed before flags added by commands such as <b>add_compile_options()</b> &lt;#command:add_compile_options&gt; and <b>target_compile_options()</b> &lt;#command:target_compile_options&gt;. On invocations driving linking, they will be passed before flags added by commands such as <b>add_link_options()</b> &lt;#command:add_link_options&gt; and <b>target_link_options()</b> &lt;#command:target_link_options&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT</h3>
<p>Added in version 3.11.</p>

<p>Value used to initialize the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; cache entry the first time a build tree is configured for language <b>&lt;LANG&gt;</b>. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_DEBUG</h3>
<p>This variable is the <b>Debug</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_DEBUG_INIT</h3>
<p>Added in version 3.7.</p>

<p>This variable is the <b>Debug</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_INIT</h3>
<p>Added in version 3.7.</p>

<p>Value used to initialize the <b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry the first time a build tree is configured for language <b>&lt;LANG&gt;</b>. This variable is meant to be set by a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;. CMake may prepend or append content to the value based on the environment and target platform. For example, the contents of a <b>xxxFLAGS</b> environment variable will be prepended, where <b>xxx</b> will be language-specific but not necessarily the same as <b>&lt;LANG&gt;</b> (e.g. <b>CXXFLAGS</b> &lt;#envvar:CXXFLAGS&gt; for <b>CXX</b>, <b>FFLAGS</b> &lt;#envvar:FFLAGS&gt; for <b>Fortran</b>, and so on). This value is a command-line string fragment. Therefore, multiple options should be separated by spaces, and options with spaces should be quoted.</p>
<p>See also the configuration-specific <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_MINSIZEREL</h3>
<p>This variable is the <b>MinSizeRel</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_MINSIZEREL_INIT</h3>
<p>Added in version 3.7.</p>

<p>This variable is the <b>MinSizeRel</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_RELEASE</h3>
<p>This variable is the <b>Release</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_RELEASE_INIT</h3>
<p>Added in version 3.7.</p>

<p>This variable is the <b>Release</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_RELWITHDEBINFO</h3>
<p>This variable is the <b>RelWithDebInfo</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_FLAGS_RELWITHDEBINFO_INIT</h3>
<p>Added in version 3.7.</p>

<p>This variable is the <b>RelWithDebInfo</b> variant of the <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;_INIT&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_HOST_COMPILER</h3>
<p>Added in version 3.10: <b>CMAKE_CUDA_HOST_COMPILER</b></p>

<p>Added in version 3.28: <b>CMAKE_HIP_HOST_COMPILER</b></p>

<p>This variable is available when <b>&lt;LANG&gt;</b> is <b>CUDA</b> or <b>HIP</b>.</p>
<p>When <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>NVIDIA</b>, <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> selects the compiler executable to use when compiling host code for <b>CUDA</b> or <b>HIP</b> language files. This maps to the <b>nvcc -ccbin</b> option.</p>
<p>The <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> variable may be set explicitly before CUDA or HIP is first enabled by a <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command. This can be done via <b>-DCMAKE_&lt;LANG&gt;_HOST_COMPILER=...</b> on the command line or in a toolchain file &lt;#cross-compiling-toolchain&gt;. Or, one may set the <b>CUDAHOSTCXX</b> &lt;#envvar:CUDAHOSTCXX&gt; or <b>HIPHOSTCXX</b> &lt;#envvar:HIPHOSTCXX&gt; environment variable to provide a default value.</p>
<p>Once the CUDA or HIP language is enabled, the <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> variable is read-only and changes to it are undefined behavior.</p>
<p><b>Note:</b></p> <p>Since <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> is meaningful only when the <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>NVIDIA</b>, it does not make sense to set <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> without also setting <b>CMAKE_&lt;LANG&gt;_COMPILER</b> to NVCC.</p><p><b>Note:</b></p> <p>Projects should not try to set <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> to match <b>CMAKE_CXX_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; themselves. It is the end-user's responsibility, not the project's, to ensure that NVCC targets the same ABI as the C++ compiler.</p><p><b>Note:</b></p> <p>Ignored when using Visual Studio Generators &lt;#visual-studio-generators&gt;.</p><p>See the <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER_ID&gt; and <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER_VERSION&gt; variables for information about the host compiler used by <b>nvcc</b>, whether by default or specified by <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b>.</p> <h3>CMAKE_&lt;LANG&gt;_HOST_COMPILER_ID</h3>
<p>Added in version 3.31.</p>

<p>This variable is available when <b>&lt;LANG&gt;</b> is <b>CUDA</b> or <b>HIP</b> and <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>NVIDIA</b>. It contains the identity of the host compiler invoked by <b>nvcc</b>, either by default or as specified by <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER&gt;, among possibilities documented by <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_HOST_COMPILER_VERSION</h3>
<p>Added in version 3.31.</p>

<p>This variable is available when <b>&lt;LANG&gt;</b> is <b>CUDA</b> or <b>HIP</b> and <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; is <b>NVIDIA</b>. It contains the version of the host compiler invoked by <b>nvcc</b>, either by default or as specified by <b>CMAKE_&lt;LANG&gt;_HOST_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER&gt;, in the same format as <b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_IGNORE_EXTENSIONS</h3>
<p>File extensions that should be ignored by the build.</p>
<p>This is a list of file extensions that may be part of a project for a given language but are not compiled.</p> <h3>CMAKE_&lt;LANG&gt;_IMPLICIT_INCLUDE_DIRECTORIES</h3>
<p>Directories implicitly searched by the compiler for header files.</p>
<p>CMake does not explicitly specify these directories on compiler command lines for language <b>&lt;LANG&gt;</b>. This prevents system include directories from being treated as user include directories on some compilers, which is important for <b>C</b>, <b>CXX</b>, and <b>CUDA</b> to avoid overriding standard library headers.</p>
<p>This value is not used for <b>Fortran</b> because it has no standard library headers and some compilers do not search their implicit include directories for module <b>.mod</b> files.</p> <h3>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES</h3>
<p>Implicit linker search path detected for language <b>&lt;LANG&gt;</b>.</p>
<p>Compilers typically pass directories containing language runtime libraries and default library search paths when they invoke a linker. These paths are implicit linker search directories for the compiler's language.</p>
<p>For each language enabled by the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command, CMake automatically detects these directories and reports the results in this variable. The <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES_EXCLUDE</b> &lt;#envvar:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES_EXCLUDE&gt; environment variable may be set to exclude specific directories from the automatically detected results.</p>
<p>When linking to a static library, CMake adds the implicit link directories from this variable for each language used in the static library (except the language whose compiler is used to drive linking). In the case of an imported static library, the <b>IMPORTED_LINK_INTERFACE_LANGUAGES</b> &lt;#prop_tgt:IMPORTED_LINK_INTERFACE_LANGUAGES&gt; target property lists the languages whose implicit link information is needed. If any of the languages is not enabled, its value for the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES</b> variable may instead be provided by the project. Or, a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; may set the variable to a value known for the specified toolchain. It will either be overridden when the language is enabled, or used as a fallback.</p>
<p>Some toolchains read implicit directories from an environment variable such as <b>LIBRARY_PATH</b>. If using such an environment variable, keep its value consistent when operating in a given build tree because CMake saves the value detected when first creating a build tree.</p>
<p>In CMake versions prior to 4.0, if policy <b>CMP0060</b> &lt;#policy:CMP0060&gt; is not set to <b>NEW</b>, then when a library in one of these directories is given by full path to <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; CMake will generate the <b>-l&lt;name&gt;</b> form on link lines for historical purposes.</p>
<p>See also the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_FRAMEWORK_DIRECTORIES</h3>
<p>Implicit linker framework search path detected for language <b>&lt;LANG&gt;</b>.</p>
<p>These paths are implicit linker framework search directories for the compiler's language. CMake automatically detects these directories for each language and reports the results in this variable.</p> <h3>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES</h3>
<p>Implicit link libraries and flags detected for language <b>&lt;LANG&gt;</b>.</p>
<p>Compilers typically pass language runtime library names and other flags when they invoke a linker. These flags are implicit link options for the compiler's language.</p>
<p>For each language enabled by the <b>project()</b> &lt;#command:project&gt; or <b>enable_language()</b> &lt;#command:enable_language&gt; command, CMake automatically detects these libraries and flags and reports the results in this variable. The <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES_EXCLUDE</b> &lt;#envvar:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES_EXCLUDE&gt; environment variable may be set to exclude specific libraries from the automatically detected results.</p>
<p>When linking to a static library, CMake adds the implicit link libraries and flags from this variable for each language used in the static library (except the language whose compiler is used to drive linking). In the case of an imported static library, the <b>IMPORTED_LINK_INTERFACE_LANGUAGES</b> &lt;#prop_tgt:IMPORTED_LINK_INTERFACE_LANGUAGES&gt; target property lists the languages whose implicit link information is needed. If any of the languages is not enabled, its value for the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES</b> variable may instead be provided by the project. Or, a <b>toolchain file</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; may set the variable to a value known for the specified toolchain. It will either be overridden when the language is enabled, or used as a fallback.</p>
<p>See also the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_LIBRARY_ARCHITECTURE</h3>
<p>Target architecture library directory name detected for <b>&lt;LANG&gt;</b>.</p>
<p>If the <b>&lt;LANG&gt;</b> compiler passes to the linker an architecture-specific system library search directory such as <b>&lt;prefix&gt;/lib/&lt;arch&gt;</b> this variable contains the <b>&lt;arch&gt;</b> name if/as detected by CMake.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_EXECUTABLE</h3>
<p>Rule variable to link an executable.</p>
<p>Rule variable to link an executable for the given language.</p> <h3>CMAKE_&lt;LANG&gt;_LINK_FLAGS</h3>
<p>Added in version 4.3.</p>

<p>Language-wide flags for language <b>&lt;LANG&gt;</b> used when linking for all configurations. These flags will be passed to all invocations of the compiler which drive linking.</p>
<p>The flags in this variable will obey the following behavior with respect to ordering of flags from other variables.</p> <ul> <li>They will be passed after those added by <b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt;.</li> <li>They will be passed after those added by <b>CMAKE_EXE_LINKER_FLAGS</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS&gt;, <b>CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS_&lt;CONFIG&gt;&gt;, <b>CMAKE_SHARED_LINKER_FLAGS</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS&gt;, <b>CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS_&lt;CONFIG&gt;&gt;, <b>CMAKE_MODULE_LINKER_FLAGS</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS&gt;, and <b>CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS_&lt;CONFIG&gt;&gt; depending on the given target type.</li> <li>They will be passed before those added by <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;&gt;.</li> <li>They will be passed before those added by commands such as <b>add_link_options()</b> &lt;#command:add_link_options&gt; and <b>target_link_options()</b> &lt;#command:target_link_options&gt;.</li>
</ul><p>Use of this variable is enabled when policy <b>CMP0210</b> &lt;#policy:CMP0210&gt; is <b>NEW</b>.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable.</p> <h3>See Also</h3> <ul> <li><b>CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;&gt;</li> <li><b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt;</li> <li><b>CMP0210</b> &lt;#policy:CMP0210&gt;</li>
</ul><h3>CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;</h3>
<p>Added in version 4.3.</p>

<p>Language-wide flags for language <b>&lt;LANG&gt;</b> used when linking for the <b>&lt;CONFIG&gt;</b> configuration. These flags will be passed to all invocations of the compiler which drive linking.</p>
<p>See <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt; for the ordering of these flags with respect to other variables. Notably, flags in <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;</b> are passed after those in <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt;.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><p>This support implies to parse and re-quote the content of the variable.</p> <h3>See Also</h3> <ul> <li><b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt;</li> <li><b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt;</li>
</ul><h3>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</h3>
<p>Added in version 3.13.</p>

<p>Defines the syntax of compiler driver option to pass options to the linker tool. It will be used to translate the <b>LINKER:</b> prefix in the link options (see <b>add_link_options()</b> &lt;#command:add_link_options&gt; and <b>target_link_options()</b> &lt;#command:target_link_options&gt;).</p>
<p>This variable holds a semicolon-separated list &lt;#cmake-language-lists&gt; of tokens. If a space (i.e. &quot; &quot;) is specified as last token, flag and <b>LINKER:</b> arguments will be specified as separate arguments to the compiler driver. The <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variable can be specified to manage concatenation of arguments.</p>
<p>For example, for <b>Clang</b> we have:</p> 
<pre>set (CMAKE_C_LINKER_WRAPPER_FLAG &quot;-Xlinker&quot; &quot; &quot;)
</pre>
<p>Specifying <b>&quot;LINKER:-z,defs&quot;</b> will be transformed in <b>-Xlinker -z -Xlinker defs</b>.</p>
<p>For <b>GNU GCC</b>:</p> 
<pre>set (CMAKE_C_LINKER_WRAPPER_FLAG &quot;-Wl,&quot;)
set (CMAKE_C_LINKER_WRAPPER_FLAG_SEP &quot;,&quot;)
</pre>
<p>Specifying <b>&quot;LINKER:-z,defs&quot;</b> will be transformed in <b>-Wl,-z,defs</b>.</p>
<p>And for <b>SunPro</b>:</p> 
<pre>set (CMAKE_C_LINKER_WRAPPER_FLAG &quot;-Qoption&quot; &quot;ld&quot; &quot; &quot;)
set (CMAKE_C_LINKER_WRAPPER_FLAG_SEP &quot;,&quot;)
</pre>
<p>Specifying <b>&quot;LINKER:-z,defs&quot;</b> will be transformed in <b>-Qoption ld -z,defs</b>.</p> <h3>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</h3>
<p>Added in version 3.13.</p>

<p>This variable is used with <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; variable to format <b>LINKER:</b> prefix in the link options (see <b>add_link_options()</b> &lt;#command:add_link_options&gt; and <b>target_link_options()</b> &lt;#command:target_link_options&gt;).</p>
<p>When specified, arguments of the <b>LINKER:</b> prefix will be concatenated using this value as separator.</p> <h3>CMAKE_&lt;LANG&gt;_OUTPUT_EXTENSION</h3>
<p>Extension for the output of a compile for a single file.</p>
<p>This is the extension for an object file for the given <b>&lt;LANG&gt;</b>. For example <b>.obj</b> for C on Windows.</p> <h3>CMAKE_&lt;LANG&gt;_SIMULATE_ID</h3>
<p>Identification string of the &quot;simulated&quot; compiler.</p>
<p>Some compilers simulate other compilers to serve as drop-in replacements. When CMake detects such a compiler it sets this variable to what would have been the <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; for the simulated compiler.</p>
<p><b>Note:</b></p> <p>In other words, this variable describes the ABI compatibility of the generated code.</p><h3>CMAKE_&lt;LANG&gt;_SIMULATE_VERSION</h3>
<p>Version string of &quot;simulated&quot; compiler.</p>
<p>Some compilers simulate other compilers to serve as drop-in replacements. When CMake detects such a compiler it sets this variable to what would have been the <b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt; for the simulated compiler.</p> <h3>CMAKE_&lt;LANG&gt;_SIZEOF_DATA_PTR</h3>
<p>Size of pointer-to-data types for language <b>&lt;LANG&gt;</b>.</p>
<p>This holds the size (in bytes) of pointer-to-data types in the target platform ABI. It is defined for languages <b>C</b> and <b>CXX</b> (C++).</p> <h3>CMAKE_&lt;LANG&gt;_SOURCE_FILE_EXTENSIONS</h3>
<p>Extensions of source files for the given language.</p>
<p>This is the list of extensions for a given language's source files.</p> <h3>CMAKE_&lt;LANG&gt;_STANDARD</h3>
<p>The variations are:</p> <ul> <li><b>CMAKE_C_STANDARD</b> &lt;#variable:CMAKE_C_STANDARD&gt;</li> <li><b>CMAKE_CXX_STANDARD</b> &lt;#variable:CMAKE_CXX_STANDARD&gt;</li> <li><b>CMAKE_CUDA_STANDARD</b> &lt;#variable:CMAKE_CUDA_STANDARD&gt;</li> <li><b>CMAKE_HIP_STANDARD</b> &lt;#variable:CMAKE_HIP_STANDARD&gt;</li> <li><b>CMAKE_OBJC_STANDARD</b> &lt;#variable:CMAKE_OBJC_STANDARD&gt;</li> <li><b>CMAKE_OBJCXX_STANDARD</b> &lt;#variable:CMAKE_OBJCXX_STANDARD&gt;</li>
</ul><p>Default values for <b>&lt;LANG&gt;_STANDARD</b> &lt;#prop_tgt:&lt;LANG&gt;_STANDARD&gt; target properties if set when a target is created.</p>
<p>For supported CMake versions see the respective pages.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_&lt;LANG&gt;_STANDARD_DEFAULT</h3>
<p>Added in version 3.9.</p>

<p>The compiler's default standard for the language <b>&lt;LANG&gt;</b>. Empty if the compiler has no conception of standard levels.</p> <h3>CMAKE_&lt;LANG&gt;_STANDARD_INCLUDE_DIRECTORIES</h3>
<p>Added in version 3.6.</p>

<p>Include directories to be used for every source file compiled with the <b>&lt;LANG&gt;</b> compiler. This is meant for specification of system include directories needed by the language for the current platform. The directories always appear at the end of the include path passed to the compiler.</p>
<p>This variable should not be set by project code. It is meant to be set by CMake's platform information modules for the current toolchain, or by a toolchain file when used with <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_STANDARD_LIBRARIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_STANDARD_LIBRARIES&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_STANDARD_LATEST</h3>
<p>Added in version 3.30.</p>

<p>This variable represents the minimum between the latest version of the standard for language <b>&lt;LANG&gt;</b> which is supported by the current compiler and the latest version which is supported by CMake. Its value will be set to one of the supported values of the corresponding <b>&lt;LANG&gt;_STANDARD</b> &lt;#prop_tgt:&lt;LANG&gt;_STANDARD&gt; target property; see the documentation of that property for a list of supported languages.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p>
<p><b>Note:</b></p> <p><b>CMAKE_&lt;LANG&gt;_STANDARD_LATEST</b> will never be set to a language standard which CMake recognizes but provides no support for. Unless explicitly stated otherwise, every value which is supported by the corresponding <b>&lt;LANG&gt;_STANDARD</b> &lt;#prop_tgt:&lt;LANG&gt;_STANDARD&gt; target property represents a standard of language <b>&lt;LANG&gt;</b> which is both recognized and supported by CMake.</p><h3>Checking for Language Standard Support</h3>
<p>It is possible to use the value of the <b>CMAKE_&lt;LANG&gt;_STANDARD_LATEST</b> variable to check for language standard support. This can be used to, e.g., conditionally enable optional features for a distributed library.</p>
<p>When doing so, one should be careful to <b>not</b> rely on integer value comparisons between standard levels. This is because some older standards of a given language which are supported by CMake (e.g., C++98, represented as <b>98</b>) will have a higher numerical value than newer standards of that same language.</p>
<p>The following code sample demonstrates how one might correctly check for C++17 support:</p> 
<pre># Careful! We cannot do direct integer comparisons with
# CMAKE_CXX_STANDARD_LATEST because some earlier C++ standards (e.g.,
# C++98) will have a higher numerical value than our requirement (C++17).
#
# Instead, we keep a list of unsupported C++ standards and check if
# CMAKE_CXX_STANDARD_LATEST appears in that list.
set(UNSUPPORTED_CXX_STANDARDS
  98
  11
  14
)
list(FIND UNSUPPORTED_CXX_STANDARDS ${CMAKE_CXX_STANDARD_LATEST} UNSUPPORTED_CXX_STANDARDS_INDEX)
if(UNSUPPORTED_CXX_STANDARDS_INDEX EQUAL -1)
  # We know that the current compiler supports at least C++17. Enabling
  # some optional feature...
else()
  message(STATUS
    &quot;Feature X is disabled because it requires C++17, but the current &quot;
    &quot;compiler only supports C++${CMAKE_CXX_STANDARD_LATEST}.&quot;
  )
endif()
</pre>
<h3>CMAKE_&lt;LANG&gt;_STANDARD_LIBRARIES</h3>
<p>Added in version 3.6.</p>

<p>Libraries linked into every executable and shared library linked for language <b>&lt;LANG&gt;</b>. This is meant for specification of system libraries needed by the language for the current platform.</p>
<p>This variable should not be set by project code. It is meant to be set by CMake's platform information modules for the current toolchain, or by a toolchain file when used with <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_STANDARD_INCLUDE_DIRECTORIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_STANDARD_INCLUDE_DIRECTORIES&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_STANDARD_LINK_DIRECTORIES</h3>
<p>Added in version 3.31.</p>

<p>Link directories specified for every executable and library linked for language <b>&lt;LANG&gt;</b>. This is meant for specification of system link directories needed by the language for the current platform.</p>
<p>This variable should not be set by project code. It is meant to be set by CMake's platform information modules for the current toolchain, or by a toolchain file when used with <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;.</p>
<p>See also <b>CMAKE_&lt;LANG&gt;_STANDARD_LIBRARIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_STANDARD_LIBRARIES&gt;.</p> <h3>CMAKE_&lt;LANG&gt;_STANDARD_REQUIRED</h3>
<p>The variations are:</p> <ul> <li><b>CMAKE_C_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_C_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_CXX_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_CXX_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_CUDA_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_CUDA_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_HIP_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_HIP_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_OBJC_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_OBJC_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_OBJCXX_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_OBJCXX_STANDARD_REQUIRED&gt;</li>
</ul><p>Default values for <b>&lt;LANG&gt;_STANDARD_REQUIRED</b> &lt;#prop_tgt:&lt;LANG&gt;_STANDARD_REQUIRED&gt; target properties if set when a target is created.</p>
<p>For supported CMake versions see the respective pages.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_OBJC_EXTENSIONS</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>OBJC_EXTENSIONS</b> &lt;#prop_tgt:OBJC_EXTENSIONS&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_OBJC_STANDARD</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>OBJC_STANDARD</b> &lt;#prop_tgt:OBJC_STANDARD&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_OBJC_STANDARD_REQUIRED</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>OBJC_STANDARD_REQUIRED</b> &lt;#prop_tgt:OBJC_STANDARD_REQUIRED&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_OBJCXX_EXTENSIONS</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>OBJCXX_EXTENSIONS</b> &lt;#prop_tgt:OBJCXX_EXTENSIONS&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_OBJCXX_STANDARD</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>OBJCXX_STANDARD</b> &lt;#prop_tgt:OBJCXX_STANDARD&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_OBJCXX_STANDARD_REQUIRED</h3>
<p>Added in version 3.16.</p>

<p>Default value for <b>OBJCXX_STANDARD_REQUIRED</b> &lt;#prop_tgt:OBJCXX_STANDARD_REQUIRED&gt; target property if set when a target is created.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>CMAKE_Swift_LANGUAGE_VERSION</h3>
<p>Added in version 3.7.</p>

<p>Set to the Swift language version number. If not set, the oldest legacy version known to be available in the host Xcode version is assumed:</p> <ul> <li>Swift <b>4.0</b> for Xcode 10.2 and above.</li> <li>Swift <b>3.0</b> for Xcode 8.3 and above.</li> <li>Swift <b>2.3</b> for Xcode 8.2 and below.</li>
</ul><h3>CMAKE_USER_MAKE_RULES_OVERRIDE_&lt;LANG&gt;</h3>
<p>Specify a CMake file that overrides platform information for <b>&lt;LANG&gt;</b>.</p>
<p>This is a language-specific version of <b>CMAKE_USER_MAKE_RULES_OVERRIDE</b> &lt;#variable:CMAKE_USER_MAKE_RULES_OVERRIDE&gt; loaded only when enabling language <b>&lt;LANG&gt;</b>.</p> <h2>VARIABLES FOR CTEST</h2> <h3>CTEST_BINARY_DIRECTORY</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>BuildDirectory</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_BUILD_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>MakeCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_BUILD_NAME</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>BuildName</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_BZR_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>BZRCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_BZR_UPDATE_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>BZRUpdateOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_CHANGE_ID</h3>
<p>Added in version 3.4.</p>

<p>Specify the CTest <b>ChangeId</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p>
<p>This setting allows CTest to pass arbitrary information about this build up to CDash. One use of this feature is to allow CDash to post comments on your pull request if anything goes wrong with your build.</p> <h3>CTEST_CHECKOUT_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Tell the <b>ctest_start()</b> &lt;#command:ctest_start&gt; command how to checkout or initialize the source directory in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_CONFIGURATION_TYPE</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>DefaultCTestConfigurationType</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p>
<p>If the configuration type is set via <b>-C &lt;cfg&gt;</b> &lt;#cmdoption-ctest-C&gt; from the command line then this variable is populated accordingly.</p> <h3>CTEST_CONFIGURE_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>ConfigureCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_COVERAGE_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>CoverageCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>Cobertura</h3>
<p>Using Cobertura &lt;https://cobertura.github.io/cobertura/&gt; as the coverage generation within your multi-module Java project can generate a series of XML files.</p>
<p>The Cobertura Coverage parser expects to read the coverage data from a single XML file which contains the coverage data for all modules. Cobertura has a program with the ability to merge given <b>cobertura.ser</b> files and then another program to generate a combined XML file from the previous merged file. For command line testing, this can be done by hand prior to CTest looking for the coverage files. For script builds, set the <b>CTEST_COVERAGE_COMMAND</b> variable to point to a file which will perform these same steps, such as a <b>.sh</b> or <b>.bat</b> file.</p> 
<pre>set(CTEST_COVERAGE_COMMAND .../run-coverage-and-consolidate.sh)
</pre>
<p>where the <b>run-coverage-and-consolidate.sh</b> script is perhaps created by the <b>configure_file()</b> &lt;#command:configure_file&gt; command and might contain the following code:</p> 
<pre>#!/usr/bin/env bash
CoberturaFiles=&quot;$(find &quot;/path/to/source&quot; -name &quot;cobertura.ser&quot;)&quot;
SourceDirs=&quot;$(find &quot;/path/to/source&quot; -name &quot;java&quot; -type d)&quot;
cobertura-merge --datafile coberturamerge.ser $CoberturaFiles
cobertura-report --datafile coberturamerge.ser --destination . \
                 --format xml $SourceDirs
</pre>
<p>The script uses <b>find</b> to capture the paths to all of the <b>cobertura.ser</b> files found below the project's source directory. It keeps the list of files and supplies it as an argument to the <b>cobertura-merge</b> program. The <b>--datafile</b> argument signifies where the result of the merge will be kept.</p>
<p>The combined <b>coberturamerge.ser</b> file is then used to generate the XML report using the <b>cobertura-report</b> program. The call to the cobertura-report program requires some named arguments.</p> <dl> 
<dt><b><b>--datafila</b></b></dt> 
<dd>path to the merged <b>.ser</b> file</dd> 
<dt><b><b>--destination</b></b></dt> 
<dd>path to put the output files(s)</dd> 
<dt><b><b>--format</b></b></dt> 
<dd>file format to write output in: xml or html</dd>
</dl><p>The rest of the supplied arguments consist of the full paths to the <b>/src/main/java</b> directories of each module within the source tree. These directories are needed and should not be forgotten.</p> <h3>CTEST_COVERAGE_EXTRA_FLAGS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>CoverageExtraFlags</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_CUSTOM_COVERAGE_EXCLUDE</h3>
<p>A list of regular expressions which will be used to exclude files by their path from coverage output by the <b>ctest_coverage()</b> &lt;#command:ctest_coverage&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_ERROR_EXCEPTION</h3>
<p>A list of regular expressions which will be used to exclude when detecting error messages in build outputs by the <b>ctest_build()</b> &lt;#command:ctest_build&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_ERROR_MATCH</h3>
<p>A list of regular expressions which will be used to detect error messages in build outputs by the <b>ctest_build()</b> &lt;#command:ctest_build&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_ERROR_POST_CONTEXT</h3>
<p>The number of lines to include as context which follow an error message by the <b>ctest_build()</b> &lt;#command:ctest_build&gt; command. The default is 10.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_ERROR_PRE_CONTEXT</h3>
<p>The number of lines to include as context which precede an error message by the <b>ctest_build()</b> &lt;#command:ctest_build&gt; command. The default is 10.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_MAXIMUM_FAILED_TEST_OUTPUT_SIZE</h3>
<p>When saving a failing test's output, this is the maximum size, in bytes, that will be collected by the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command. Defaults to 307200 (300 KiB). See <b>CTEST_CUSTOM_TEST_OUTPUT_TRUNCATION</b> &lt;#variable:CTEST_CUSTOM_TEST_OUTPUT_TRUNCATION&gt; for possible truncation modes.</p>
<p>If a test's output contains the literal string &quot;CTEST_FULL_OUTPUT&quot;, the output will not be truncated and may exceed the maximum size.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p>
<p>For controlling the output collection of passing tests, see <b>CTEST_CUSTOM_MAXIMUM_PASSED_TEST_OUTPUT_SIZE</b> &lt;#variable:CTEST_CUSTOM_MAXIMUM_PASSED_TEST_OUTPUT_SIZE&gt;.</p> <h3>CTEST_CUSTOM_MAXIMUM_NUMBER_OF_ERRORS</h3>
<p>The maximum number of errors in a single build step which will be detected. After this, the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command will truncate the output. Defaults to 50.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_MAXIMUM_NUMBER_OF_WARNINGS</h3>
<p>The maximum number of warnings in a single build step which will be detected. After this, the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command will truncate the output. Defaults to 50.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_MAXIMUM_PASSED_TEST_OUTPUT_SIZE</h3>
<p>When saving a passing test's output, this is the maximum size, in bytes, that will be collected by the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command. Defaults to 1024 (1 KiB). See <b>CTEST_CUSTOM_TEST_OUTPUT_TRUNCATION</b> &lt;#variable:CTEST_CUSTOM_TEST_OUTPUT_TRUNCATION&gt; for possible truncation modes.</p>
<p>If a test's output contains the literal string &quot;CTEST_FULL_OUTPUT&quot;, the output will not be truncated and may exceed the maximum size.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p>
<p>For controlling the output collection of failing tests, see <b>CTEST_CUSTOM_MAXIMUM_FAILED_TEST_OUTPUT_SIZE</b> &lt;#variable:CTEST_CUSTOM_MAXIMUM_FAILED_TEST_OUTPUT_SIZE&gt;.</p> <h3>CTEST_CUSTOM_MEMCHECK_IGNORE</h3>
<p>A list of regular expressions to use to exclude tests during the <b>ctest_memcheck()</b> &lt;#command:ctest_memcheck&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_POST_MEMCHECK</h3>
<p>A list of commands to run at the end of the <b>ctest_memcheck()</b> &lt;#command:ctest_memcheck&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_POST_TEST</h3>
<p>A list of commands to run at the end of the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_PRE_MEMCHECK</h3>
<p>A list of commands to run at the start of the <b>ctest_memcheck()</b> &lt;#command:ctest_memcheck&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_PRE_TEST</h3>
<p>A list of commands to run at the start of the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_TEST_OUTPUT_TRUNCATION</h3>
<p>Added in version 3.24.</p>

<p>Set the test output truncation mode in case a maximum size is configured via the <b>CTEST_CUSTOM_MAXIMUM_PASSED_TEST_OUTPUT_SIZE</b> &lt;#variable:CTEST_CUSTOM_MAXIMUM_PASSED_TEST_OUTPUT_SIZE&gt; or <b>CTEST_CUSTOM_MAXIMUM_FAILED_TEST_OUTPUT_SIZE</b> &lt;#variable:CTEST_CUSTOM_MAXIMUM_FAILED_TEST_OUTPUT_SIZE&gt; variables. By default the <b>tail</b> of the output will be truncated. Other possible values are <b>middle</b> and <b>head</b>.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_TESTS_IGNORE</h3>
<p>A list of test names to be excluded from the set of tests run by the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_WARNING_EXCEPTION</h3>
<p>A list of regular expressions which will be used to exclude when detecting warning messages in build outputs by the <b>ctest_build()</b> &lt;#command:ctest_build&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CUSTOM_WARNING_MATCH</h3>
<p>A list of regular expressions which will be used to detect warning messages in build outputs by the <b>ctest_build()</b> &lt;#command:ctest_build&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_CVS_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>CVSCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_CVS_UPDATE_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>CVSUpdateOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_DROP_LOCATION</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>DropLocation</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_DROP_METHOD</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>DropMethod</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_DROP_SITE</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>DropSite</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_DROP_SITE_CDASH</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>IsCDash</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_DROP_SITE_PASSWORD</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>DropSitePassword</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_DROP_SITE_USER</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>DropSiteUser</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_EXTRA_COVERAGE_GLOB</h3>
<p>Added in version 3.4.</p>

<p>A list of regular expressions which will be used to find files which should be covered by the <b>ctest_coverage()</b> &lt;#command:ctest_coverage&gt; command.</p>
<p>It is initialized by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;, but may be edited in a <b>CTestCustom</b> file. See <b>ctest_read_custom_files()</b> &lt;#command:ctest_read_custom_files&gt; documentation.</p> <h3>CTEST_EXTRA_SUBMIT_FILES</h3>
<p>Specify files for <b>ctest_submit(PARTS ExtraFiles)</b> &lt;#command:ctest_submit&gt; to submit in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_GIT_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>GITCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_GIT_INIT_SUBMODULES</h3>
<p>Added in version 3.6.</p>

<p>Specify the CTest <b>GITInitSubmodules</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_GIT_UPDATE_CUSTOM</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>GITUpdateCustom</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_GIT_UPDATE_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>GITUpdateOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_HG_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>HGCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_HG_UPDATE_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>HGUpdateOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_LABELS_FOR_SUBPROJECTS</h3>
<p>Added in version 3.10.</p>

<p>Specify the CTest <b>LabelsForSubprojects</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_MEMORYCHECK_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>MemoryCheckCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_MEMORYCHECK_COMMAND_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>MemoryCheckCommandOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_MEMORYCHECK_SANITIZER_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>MemoryCheckSanitizerOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p>
<p>CTest prepends correct sanitizer options <b>*_OPTIONS</b> environment variable to executed command. CTests adds its own <b>log_path</b> to sanitizer options, don't provide your own <b>log_path</b>.</p> <h3>CTEST_MEMORYCHECK_SUPPRESSIONS_FILE</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>MemoryCheckSuppressionFile</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_MEMORYCHECK_TYPE</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>MemoryCheckType</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script. Valid values are <b>Valgrind</b>, <b>Purify</b>, <b>BoundsChecker</b>, <b>DrMemory</b>, <b>CudaSanitizer</b>, <b>ThreadSanitizer</b>, <b>AddressSanitizer</b>, <b>LeakSanitizer</b>, <b>MemorySanitizer</b> and <b>UndefinedBehaviorSanitizer</b>.</p> <h3>CTEST_NIGHTLY_START_TIME</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>NightlyStartTime</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p>
<p>Note that this variable must always be set for a nightly build in a dashboard script. It is needed so that nightly builds can be properly grouped together in CDash.</p> <h3>CTEST_NOTES_FILES</h3>
<p>Specify files for <b>ctest_submit(PARTS Notes)</b> &lt;#command:ctest_submit&gt; to submit in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_P4_CLIENT</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>P4Client</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_P4_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>P4Command</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_P4_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>P4Options</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_P4_UPDATE_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>P4UpdateOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_RESOURCE_SPEC_FILE</h3>
<p>Added in version 3.18.</p>

<p>Specify the CTest <b>ResourceSpecFile</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p>
<p>This can also be used to specify the resource spec file from a CMake build. If no <b>RESOURCE_SPEC_FILE</b> is passed to <b>ctest_test()</b> &lt;#command:ctest_test&gt;, and <b>CTEST_RESOURCE_SPEC_FILE</b> is not specified in the dashboard script, the value of this variable from the build is used.</p> <h3>CTEST_RUN_CURRENT_SCRIPT</h3>
<p>Removed. This variable once supported an undocumented feature that has since been removed.</p> <h3>CTEST_SCRIPT_DIRECTORY</h3>
<p>The directory containing the top-level CTest script. The concept is similar to <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;.</p> <h3>CTEST_SITE</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>Site</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_SOURCE_DIRECTORY</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>SourceDirectory</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_SUBMIT_INACTIVITY_TIMEOUT</h3>
<p>Added in version 3.23.</p>

<p>Specify the CTest <b>SubmitInactivityTimeout</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_SUBMIT_URL</h3>
<p>Added in version 3.14.</p>

<p>Specify the CTest <b>SubmitURL</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_SVN_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>SVNCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_SVN_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>SVNOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_SVN_UPDATE_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>SVNUpdateOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_TEST_LOAD</h3>
<p>Added in version 3.4.</p>

<p>Specify the <b>TestLoad</b> setting in the CTest Test Step &lt;#ctest-test-step&gt; of a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script. This sets the default value for the <b>TEST_LOAD</b> option of the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command.</p> <h3>CTEST_TEST_TIMEOUT</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>TimeOut</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_TLS_VERIFY</h3>
<p>Added in version 3.30.</p>

<p>Specify the CTest <b>TLSVerify</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script or in project <b>CMakeLists.txt</b> code before including the <b>CTest</b> &lt;#module:CTest&gt; module. The value is a boolean indicating whether to verify the server certificate when submitting to a dashboard via <b>https://</b> URLs.</p>
<p>If <b>CTEST_TLS_VERIFY</b> is not set, the <b>CMAKE_TLS_VERIFY</b> &lt;#variable:CMAKE_TLS_VERIFY&gt; variable or <b>CMAKE_TLS_VERIFY</b> &lt;#envvar:CMAKE_TLS_VERIFY&gt; environment variable is used instead. If neither is set, the default is <i>on</i>.</p>
<p>Changed in version 3.31: The default is on. Previously, the default was off. Users may set the <b>CMAKE_TLS_VERIFY</b> &lt;#envvar:CMAKE_TLS_VERIFY&gt; environment variable to <b>0</b> to restore the old default.</p>
 <h3>CTEST_TLS_VERSION</h3>
<p>Added in version 3.30.</p>

<p>Specify the CTest <b>TLSVersion</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script or in project <b>CMakeLists.txt</b> code before including the <b>CTest</b> &lt;#module:CTest&gt; module. The value is a minimum TLS version allowed when submitting to a dashboard via <b>https://</b> URLs.</p>
<p>The value may be one of:</p> <ul> <li><b>1.0</b></li> <li><b>1.1</b></li> <li><b>1.2</b></li> <li><b>1.3</b></li>
</ul><p>If <b>CTEST_TLS_VERSION</b> is not set, the <b>CMAKE_TLS_VERSION</b> &lt;#variable:CMAKE_TLS_VERSION&gt; variable or <b>CMAKE_TLS_VERSION</b> &lt;#envvar:CMAKE_TLS_VERSION&gt; environment variable is used instead.</p> <h3>CTEST_UPDATE_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>UpdateCommand</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_UPDATE_OPTIONS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>UpdateOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_UPDATE_VERSION_ONLY</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest UpdateVersionOnly &lt;#updateversiononly&gt; setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_UPDATE_VERSION_OVERRIDE</h3>
<p>Added in version 3.15.</p>

<p>Specify the CTest UpdateVersionOverride &lt;#updateversionoverride&gt; setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_USE_LAUNCHERS</h3>
<p>Added in version 3.1.</p>

<p>Specify the CTest <b>UseLaunchers</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h2>VARIABLES FOR CPACK</h2> <h3>CPACK_ABSOLUTE_DESTINATION_FILES</h3>
<p>List of files which have been installed using an <b>ABSOLUTE DESTINATION</b> path.</p>
<p>This variable is a Read-Only variable which is set internally by CPack during installation and before packaging using <b>CMAKE_ABSOLUTE_DESTINATION_FILES</b> &lt;#variable:CMAKE_ABSOLUTE_DESTINATION_FILES&gt; defined in <b>cmake_install.cmake</b> scripts. The value can be used within CPack project configuration file and/or <b>CPack&lt;GEN&gt;.cmake</b> file of <b>&lt;GEN&gt;</b> generator.</p> <h3>CPACK_COMPONENT_INCLUDE_TOPLEVEL_DIRECTORY</h3>
<p>Boolean toggle to include/exclude top level directory (component case).</p>
<p>Similar usage as <b>CPACK_INCLUDE_TOPLEVEL_DIRECTORY</b> &lt;#variable:CPACK_INCLUDE_TOPLEVEL_DIRECTORY&gt; but for the component case. See <b>CPACK_INCLUDE_TOPLEVEL_DIRECTORY</b> &lt;#variable:CPACK_INCLUDE_TOPLEVEL_DIRECTORY&gt; documentation for the detail.</p> <h3>CPACK_CUSTOM_INSTALL_VARIABLES</h3>
<p>Added in version 3.21.</p>

<p>CPack variables (set via e.g. <b>cpack -D</b> &lt;#cmdoption-cpack-D&gt;, <b>CPackConfig.cmake</b> or <b>CPACK_PROJECT_CONFIG_FILE</b> &lt;#variable:CPACK_PROJECT_CONFIG_FILE&gt; scripts) are not directly visible in installation scripts. Instead, one can pass a list of <b>varName=value</b> pairs in the <b>CPACK_CUSTOM_INSTALL_VARIABLES</b> variable. At install time, each list item will result in a variable of the specified name (<b>varName</b>) being set to the given <b>value</b>. The <b>=</b> can be omitted for an empty <b>value</b>.</p>
<p><b>CPACK_CUSTOM_INSTALL_VARIABLES</b> allows the packaging installation to be influenced by the user or driving script at CPack runtime without having to regenerate the install scripts.</p> <h3>Example</h3> 
<pre>install(FILES large.txt DESTINATION data)
install(CODE [[
  if(ENABLE_COMPRESSION)
    # &quot;run-compressor&quot; is a fictional tool that produces
    # large.txt.xz from large.txt and then removes the input file
    execute_process(COMMAND run-compressor $ENV{DESTDIR}${CMAKE_INSTALL_PREFIX}/large.txt)
  endif()
]])
</pre>
<p>With the above example snippet, <b>cpack</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt; will by default run the installation script with <b>ENABLE_COMPRESSION</b> unset, resulting in a package containing the uncompressed <b>large.txt</b>. This can be overridden when invoking <b>cpack</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt; like so:</p> 
<pre>cpack -D &quot;CPACK_CUSTOM_INSTALL_VARIABLES=ENABLE_COMPRESSION=TRUE&quot;
</pre>
<p>The installation script will then run with <b>ENABLE_COMPRESSION</b> set to <b>TRUE</b>, resulting in a package containing the compressed <b>large.txt.xz</b> instead.</p> <h3>CPACK_ERROR_ON_ABSOLUTE_INSTALL_DESTINATION</h3>
<p>Ask CPack to error out as soon as a file with absolute <b>INSTALL DESTINATION</b> is encountered.</p>
<p>The fatal error is emitted before the installation of the offending file takes place. Some CPack generators, like <b>NSIS</b>, enforce this internally. This variable triggers the definition of <b>CMAKE_ERROR_ON_ABSOLUTE_INSTALL_DESTINATION</b> &lt;#variable:CMAKE_ERROR_ON_ABSOLUTE_INSTALL_DESTINATION&gt; when CPack runs.</p> <h3>CPACK_INCLUDE_TOPLEVEL_DIRECTORY</h3>
<p>Boolean toggle to include/exclude top level directory.</p>
<p>When preparing a package CPack installs the item under the so-called top level directory. The purpose of is to include (set to <b>1</b> or <b>ON</b> or <b>TRUE</b>) the top level directory in the package or not (set to <b>0</b> or <b>OFF</b> or <b>FALSE</b>).</p>
<p>Each CPack generator has a built-in default value for this variable. E.g. Archive generators (ZIP, TGZ, ...) includes the top level whereas RPM or DEB don't. The user may override the default value by setting this variable.</p>
<p>There is a similar variable <b>CPACK_COMPONENT_INCLUDE_TOPLEVEL_DIRECTORY</b> &lt;#variable:CPACK_COMPONENT_INCLUDE_TOPLEVEL_DIRECTORY&gt; which may be used to override the behavior for the component packaging case which may have different default value for historical (now backward compatibility) reason.</p> <h3>CPACK_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS</h3>
<p>Added in version 3.11.</p>

<p>Default permissions for implicitly created directories during packaging.</p>
<p>This variable serves the same purpose during packaging as the <b>CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS</b> &lt;#variable:CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS&gt; variable serves during installation (e.g. <b>make install</b>).</p>
<p>If <b>include(CPack)</b> is used then by default this variable is set to the content of <b>CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS</b> &lt;#variable:CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS&gt;.</p> <h3>CPACK_PACKAGING_INSTALL_PREFIX</h3>
<p>The prefix used in the built package.</p>
<p>Each CPack generator has a default value (like <b>/usr</b>). This default value may be overwritten from the <b>CMakeLists.txt</b> or the <b><a href="/docs/linux/man/1-cpack/">cpack</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt; command line by setting an alternative value. Example:</p> 
<pre>set(CPACK_PACKAGING_INSTALL_PREFIX &quot;/opt&quot;)
</pre>
<p>This is not the same purpose as <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; which is used when installing from the build tree without building a package.</p> <h3>CPACK_SET_DESTDIR</h3>
<p>Boolean toggle to make CPack use <b>DESTDIR</b> mechanism when packaging.</p>
<p><b>DESTDIR</b> means DESTination DIRectory. It is commonly used by makefile users in order to install software at non-default location. It is a basic relocation mechanism that should not be used on Windows (see <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; documentation). It is usually invoked like this:</p> 
<pre>make DESTDIR=/home/john install
</pre>
<p>which will install the concerned software using the installation prefix, e.g. <b>/usr/local</b> prepended with the <b>DESTDIR</b> value which finally gives <b>/home/john/usr/local</b>. When preparing a package, CPack first installs the items to be packaged in a local (to the build tree) directory by using the same <b>DESTDIR</b> mechanism. Nevertheless, if <b>CPACK_SET_DESTDIR</b> is set then CPack will set <b>DESTDIR</b> before doing the local install. The most noticeable difference is that without <b>CPACK_SET_DESTDIR</b>, CPack uses <b>CPACK_PACKAGING_INSTALL_PREFIX</b> &lt;#variable:CPACK_PACKAGING_INSTALL_PREFIX&gt; as a prefix whereas with <b>CPACK_SET_DESTDIR</b> set, CPack will use <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; as a prefix.</p>
<p>Manually setting <b>CPACK_SET_DESTDIR</b> may help (or simply be necessary) if some install rules uses absolute <b>DESTINATION</b> (see CMake <b>install()</b> &lt;#command:install&gt; command). However, starting with CPack/CMake 2.8.3 RPM and DEB installers tries to handle <b>DESTDIR</b> automatically so that it is seldom necessary for the user to set it.</p> <h3>CPACK_WARN_ON_ABSOLUTE_INSTALL_DESTINATION</h3>
<p>Ask CPack to warn each time a file with absolute <b>INSTALL DESTINATION</b> is encountered.</p>
<p>This variable triggers the definition of <b>CMAKE_WARN_ON_ABSOLUTE_INSTALL_DESTINATION</b> &lt;#variable:CMAKE_WARN_ON_ABSOLUTE_INSTALL_DESTINATION&gt; when CPack runs <b>cmake_install.cmake</b> scripts.</p> <h2>VARIABLE EXPANSION OPERATORS</h2> <h3>CACHE</h3>
<p>Added in version 3.13.</p>

<p>Operator to read cache variables.</p>
<p>Use the syntax <b>$CACHE{VAR}</b> to read cache entry <b>VAR</b>. See the <a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7) variables &lt;#cmake-language-variables&gt; documentation for more complete documentation of the interaction of normal variables and cache entries.</p>
<p>When evaluating Variable References &lt;#variable-references&gt; of the form <b>${VAR}</b>, CMake first searches for a normal variable with that name, and if not found CMake will search for a cache entry with that name. The <b>$CACHE{VAR}</b> syntax can be used to do direct cache lookup and ignore any existing normal variable.</p>
<p>See the <b>set()</b> &lt;#command:set&gt; and <b>unset()</b> &lt;#command:unset&gt; commands to see how to write or remove cache variables.</p> <h3>ENV</h3>
<p>Operator to read environment variables.</p>
<p>Use the syntax <b>$ENV{VAR}</b> to read environment variable <b>VAR</b>.</p>
<p>To test whether an environment variable is defined, use the signature <b>if(DEFINED ENV{&lt;name&gt;})</b> of the <b>if()</b> &lt;#command:if&gt; command.</p>
<p><b>Note:</b></p> <p>Environment variable names containing special characters like parentheses may need to be escaped. (Policy <b>CMP0053</b> &lt;#policy:CMP0053&gt; must also be enabled.) For example, to get the value of the Windows environment variable <b>ProgramFiles(x86)</b>, use:</p> 
<pre>set(ProgramFiles_x86 &quot;$ENV{ProgramFiles\(x86\)}&quot;)
</pre>
<p>For general information on environment variables, see the Environment Variables &lt;#cmake-language-environment-variables&gt; section in the <b><a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt; manual.</p> <h2>INTERNAL VARIABLES</h2>
<p>CMake has many internal variables. Most of them are undocumented. Some of them, however, were at some point described as normal variables, and therefore may be encountered in legacy code. They are subject to change, and not recommended for use in project code.</p> <h3>CMAKE_HOME_DIRECTORY</h3>
<p>Path to top of source tree. Same as <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;.</p>
<p>This is an internal cache entry used to locate the source directory when loading a <b>CMakeCache.txt</b> from a build tree. It should not be used in project code. The variable <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt; has the same value and should be preferred.</p> <h3>CMAKE_INTERNAL_PLATFORM_ABI</h3>
<p>An internal variable subject to change.</p>
<p>This is used in determining the compiler ABI and is subject to change.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_ABI</h3>
<p>An internal variable subject to change.</p>
<p>This is used in determining the compiler ABI and is subject to change.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_VERSION_INTERNAL</h3>
<p>Added in version 3.10.</p>

<p>An internal variable subject to change.</p>
<p>This is used to identify the variant of a compiler based on an internal version number. For some compilers this is needed to determine the correct usage.</p> <h3>CMAKE_&lt;LANG&gt;_LINKER_PREFERENCE</h3>
<p>An internal variable subject to change.</p>
<p>Preference value for linker language selection.</p>
<p>The &quot;linker language&quot; for executable, shared library, and module targets is the language whose compiler will invoke the linker. The <b>LINKER_LANGUAGE</b> &lt;#prop_tgt:LINKER_LANGUAGE&gt; target property sets the language explicitly. Otherwise, the linker language is that whose linker preference value is highest among languages compiled and linked into the target. See also the <b>CMAKE_&lt;LANG&gt;_LINKER_PREFERENCE_PROPAGATES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_PREFERENCE_PROPAGATES&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_LINKER_PREFERENCE_PROPAGATES</h3>
<p>An internal variable subject to change.</p>
<p>True if <b>CMAKE_&lt;LANG&gt;_LINKER_PREFERENCE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_PREFERENCE&gt; propagates across targets.</p>
<p>This is used when CMake selects a linker language for a target. Languages compiled directly into the target are always considered. A language compiled into static libraries linked by the target is considered if this variable is true.</p> <h3>CMAKE_&lt;LANG&gt;_PLATFORM_ID</h3>
<p>An internal variable subject to change.</p>
<p>This is used in determining the platform and is subject to change.</p> <h3>CMAKE_NOT_USING_CONFIG_FLAGS</h3>
<p>Skip <b>_BUILD_TYPE</b> flags if true.</p>
<p>This is an internal flag used by the generators in CMake to tell CMake to skip the <b>_BUILD_TYPE</b> flags.</p> <h3>CMAKE_VS_INTEL_Fortran_PROJECT_VERSION</h3>
<p>When generating for <b>Visual Studio 14 2015</b> &lt;#generator:Visual Studio 14 2015&gt; or greater with the Intel Fortran plugin installed, this specifies the <b>.vfproj</b> project file format version. This is intended for internal use by CMake and should not be used by project code.</p> <h2>DEPRECATED VARIABLES THAT PROVIDE INFORMATION</h2> <h3>CMAKE_CFG_INTDIR</h3>
<p>Deprecated since version 3.21: This variable has poor support on <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt;, and predates the existence of the <b>$&lt;CONFIG&gt;</b> &lt;#genex:CONFIG&gt; generator expression. Use <b>$&lt;CONFIG&gt;</b> instead.</p>

<p>Build-time reference to per-configuration output subdirectory.</p>
<p>For native build systems supporting multiple configurations in the build tree (such as Visual Studio Generators &lt;#visual-studio-generators&gt; and <b>Xcode</b> &lt;#generator:Xcode&gt;), the value is a reference to a build-time variable specifying the name of the per-configuration output subdirectory. On Makefile Generators &lt;#makefile-generators&gt; this evaluates to <b>.</b> because there is only one configuration in a build tree. Example values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>$(Configuration)</b></td> <td>Visual Studio</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>$(CONFIGURATION)</b></td> <td>Xcode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.</b></td> <td>Make-based tools</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.</b></td> <td>Ninja</td> </tr> <tr> <td style="border-right-style: solid;"><b>${CONFIGURATION}</b></td> <td>Ninja Multi-Config</td> </tr>
</table>
<p>Since these values are evaluated by the native build system, this variable is suitable only for use in command lines that will be evaluated at build time. Example of intended usage:</p> 
<pre>add_executable(mytool mytool.c)
add_custom_command(
  OUTPUT out.txt
  COMMAND ${CMAKE_CURRENT_BINARY_DIR}/${CMAKE_CFG_INTDIR}/mytool
          ${CMAKE_CURRENT_SOURCE_DIR}/in.txt out.txt
  DEPENDS mytool in.txt
  )
add_custom_target(drive ALL DEPENDS out.txt)
</pre>
<p>Note that <b>CMAKE_CFG_INTDIR</b> is no longer necessary for this purpose but has been left for compatibility with existing projects. Instead <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; recognizes executable target names in its <b>COMMAND</b> option, so <b>${CMAKE_CURRENT_BINARY_DIR}/${CMAKE_CFG_INTDIR}/mytool</b> can be replaced by just <b>mytool</b>.</p>
<p>This variable is read-only. Setting it is undefined behavior. In multi-configuration build systems the value of this variable is passed as the value of preprocessor symbol <b>CMAKE_INTDIR</b> to the compilation of all source files.</p> <h3>CMAKE_EXTRA_GENERATOR</h3>
<p>Deprecated since version 3.27: Support for Extra Generators &lt;#extra-generators&gt; is deprecated and will be removed from a future version of CMake. IDEs may use the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; to view CMake-generated project build trees.</p>

<p>The extra generator used to build the project. See <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;.</p>
<p>When using the Eclipse, CodeBlocks, CodeLite, Kate or Sublime generators, CMake generates Makefiles (<b>CMAKE_GENERATOR</b> &lt;#variable:CMAKE_GENERATOR&gt;) and additionally project files for the respective IDE. This IDE project file generator is stored in <b>CMAKE_EXTRA_GENERATOR</b> (e.g. <b>Eclipse CDT4</b>).</p> <h2>DEPRECATED VARIABLES THAT CHANGE BEHAVIOR</h2> <h3>CMAKE_AUTOMOC_RELAXED_MODE</h3>
<p>Deprecated since version 3.15.</p>

<p>Switch between strict and relaxed automoc mode.</p>
<p>By default, <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; behaves exactly as described in the documentation of the <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; target property. When set to <b>TRUE</b>, it accepts more input and tries to find the correct input file for <b>moc</b> even if it differs from the documented behavior. In this mode it e.g. also checks whether a header file is intended to be processed by moc when a <b>&quot;foo.moc&quot;</b> file has been included.</p>
<p>Relaxed mode has to be enabled for KDE4 compatibility.</p> <h3>CMAKE_BACKWARDS_COMPATIBILITY</h3>
<p>Removed. See policy <b>CMP0001</b> &lt;#policy:CMP0001&gt;.</p> <h3>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</h3>
<p>Added in version 3.1.</p>

<p>Deprecated since version 3.16: Use the <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt; variable instead.</p>

<p>By default this variable is not set. If neither <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt; nor <b>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</b> is set, then <b>find_package()</b> &lt;#command:find_package&gt; will use the User Package Registry &lt;#user-package-registry&gt; unless the <b>NO_CMAKE_PACKAGE_REGISTRY</b> option is provided.</p>
<p><b>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</b> is ignored if <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt; is set.</p>
<p>In some cases, for example to locate only system wide installations, it is not desirable to use the User Package Registry &lt;#user-package-registry&gt; when searching for packages. If the <b>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</b> variable is <b>TRUE</b>, all the <b>find_package()</b> &lt;#command:find_package&gt; commands will skip the User Package Registry &lt;#user-package-registry&gt; as if they were called with the <b>NO_CMAKE_PACKAGE_REGISTRY</b> argument.</p>
<p>See also Disabling the Package Registry &lt;#disabling-the-package-registry&gt;.</p> <h3>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</h3>
<p>Added in version 3.1.</p>

<p>Deprecated since version 3.16: Use the <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt; variable instead.</p>

<p>By default this variable is not set. If neither <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt; nor <b>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</b> is set, then <b>find_package()</b> &lt;#command:find_package&gt; will use the System Package Registry &lt;#system-package-registry&gt; unless the <b>NO_CMAKE_SYSTEM_PACKAGE_REGISTRY</b> option is provided.</p>
<p><b>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</b> is ignored if <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt; is set.</p>
<p>In some cases, it is not desirable to use the System Package Registry &lt;#system-package-registry&gt; when searching for packages. If the <b>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</b> variable is <b>TRUE</b>, all the <b>find_package()</b> &lt;#command:find_package&gt; commands will skip the System Package Registry &lt;#system-package-registry&gt; as if they were called with the <b>NO_CMAKE_SYSTEM_PACKAGE_REGISTRY</b> argument.</p>
<p>See also Disabling the Package Registry &lt;#disabling-the-package-registry&gt;.</p> <h2>DEPRECATED VARIABLES THAT DESCRIBE THE SYSTEM</h2> <h3>MSVC10</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using the Microsoft Visual Studio <b>v100</b> toolset (<b>cl</b> version 16) or another compiler that simulates it.</p> <h3>MSVC11</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using the Microsoft Visual Studio <b>v110</b> toolset (<b>cl</b> version 17) or another compiler that simulates it.</p> <h3>MSVC12</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using the Microsoft Visual Studio <b>v120</b> toolset (<b>cl</b> version 18) or another compiler that simulates it.</p> <h3>MSVC14</h3>
<p>Added in version 3.1.</p>

<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using the Microsoft Visual Studio <b>v140</b> or <b>v141</b> toolset (<b>cl</b> version 19) or another compiler that simulates it.</p> <h3>MSVC60</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using Microsoft Visual C++ 6.0.</p>
<p>Set to <b>true</b> when the compiler is version 6.0 of Microsoft Visual C++.</p> <h3>MSVC70</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using Microsoft Visual C++ 7.0.</p>
<p>Set to <b>true</b> when the compiler is version 7.0 of Microsoft Visual C++.</p> <h3>MSVC71</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using Microsoft Visual C++ 7.1.</p>
<p>Set to <b>true</b> when the compiler is version 7.1 of Microsoft Visual C++.</p> <h3>MSVC80</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using the Microsoft Visual Studio <b>v80</b> toolset (<b>cl</b> version 14) or another compiler that simulates it.</p> <h3>MSVC90</h3>
<p>Discouraged. Use the <b>MSVC_VERSION</b> &lt;#variable:MSVC_VERSION&gt; variable instead.</p>
<p><b>True</b> when using the Microsoft Visual Studio <b>v90</b> toolset (<b>cl</b> version 15) or another compiler that simulates it.</p> <h2>DEPRECATED VARIABLES THAT CONTROL THE BUILD</h2> <h3>CMAKE_ENABLE_EXPORTS</h3>
<p>Added in version 3.4.</p>

<p>Deprecated since version 4.3: This variable has been deprecated in favor of the <b>CMAKE_EXECUTABLE_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_EXECUTABLE_ENABLE_EXPORTS&gt; and <b>CMAKE_SHARED_LIBRARY_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_SHARED_LIBRARY_ENABLE_EXPORTS&gt; variables, which have been available since CMake 3.27. It is provided for backward compatibility with older CMake code, but should not be used in new projects.</p>

<p>Specify whether executables export symbols for loadable modules.</p>
<p>This variable is used to initialize the <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; target property for executable targets when they are created by calls to the <b>add_executable()</b> &lt;#command:add_executable&gt; command. See the property documentation for details.</p> <h3>CMAKE_IOS_INSTALL_COMBINED</h3>
<p>Added in version 3.5.</p>

<p>Deprecated since version 3.28: This is deprecated because <b>IOS_INSTALL_COMBINED</b> &lt;#prop_tgt:IOS_INSTALL_COMBINED&gt; is deprecated.</p>

<p>Default value for <b>IOS_INSTALL_COMBINED</b> &lt;#prop_tgt:IOS_INSTALL_COMBINED&gt; of targets.</p>
<p>This variable is used to initialize the <b>IOS_INSTALL_COMBINED</b> &lt;#prop_tgt:IOS_INSTALL_COMBINED&gt; property on all the targets. See that target property for additional information.</p> <h3>CMAKE_&lt;LANG&gt;_USING_LINKER_MODE</h3>
<p>Deprecated since version 4.0: This variable is no longer used. The type of information stored in the <b>CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;&gt; variable is determined by the <b>CMAKE_&lt;LANG&gt;_LINK_MODE</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_MODE&gt; variable.</p>

<p>Added in version 3.29.</p>

<p>This variable controls how the value of the <b>CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;&gt; variable should be interpreted. The supported linker mode values are:</p> <dl> 
<dt><b><b>FLAG</b></b></dt> 
<dd><b>CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;&gt; holds a semicolon-separated list &lt;#cmake-language-lists&gt; of flags to be passed to the compiler frontend. This is also the default behavior if <b>CMAKE_&lt;LANG&gt;_USING_LINKER_MODE</b> is not set.</dd> 
<dt><b><b>TOOL</b></b></dt> 
<dd><b>CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_USING_LINKER_&lt;TYPE&gt;&gt; holds the path to the linker tool.</dd>
</dl><p><b>Warning:</b></p> <p>The variable must be set accordingly to how CMake manage the link step:</p>
<ul> <li>value <b>TOOL</b> is expected and required when the linker is used directly for the link step.</li> <li>value <b>FLAG</b> is expected or the variable not set when the compiler is used as driver for the link step.</li>
</ul>
<h3>CMAKE_USE_RELATIVE_PATHS</h3>
<p>This variable has no effect. The partially implemented effect it had in previous releases was removed in CMake 3.4.</p> <h2>DEPRECATED VARIABLES FOR LANGUAGES</h2> <h3>CMAKE_COMPILER_IS_GNUCC</h3>
<p>Deprecated since version 3.24: Use the <b>CMAKE_C_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; variable instead.</p>
<p>The <b>CMAKE_COMPILER_IS_*</b> variables were used in early CMake versions before the introduction of <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; variables in CMake 2.6.</p>

<p>The <b>CMAKE_COMPILER_IS_GNUCC</b> variable is set to boolean true if the <b>C</b> compiler is GNU.</p> <h3>Examples</h3>
<p>In earlier versions of CMake, the <b>CMAKE_COMPILER_IS_GNUCC</b> variable was used to check if the <b>C</b> compiler was GNU:</p> 
<pre>if(CMAKE_COMPILER_IS_GNUCC)
  # GNU C compiler-specific logic.
endif()
</pre>
<p>Starting with CMake 2.6, the <b>CMAKE_C_COMPILER_ID</b> variable should be used instead:</p> 
<pre>if(CMAKE_C_COMPILER_ID STREQUAL &quot;GNU&quot;)
  # GNU C compiler-specific logic.
endif()
</pre>
<p>When upgrading code, consider whether additional <b>C</b> compilers should be targeted beyond just <b>GNU</b>. In the past, the <b>LCC</b> and <b>QCC</b> compilers also had this variable set (see <b>CMP0047</b> &lt;#policy:CMP0047&gt; and <b>CMP0129</b> &lt;#policy:CMP0129&gt; policies for details). To account for this, the following approach can be used:</p> 
<pre># Targeting GNU, LCC, and QCC compilers for C:
if(CMAKE_C_COMPILER_ID MATCHES &quot;^(GNU|LCC|QCC)$&quot;)
  # ...
endif()
</pre>
<h3>CMAKE_COMPILER_IS_GNUCXX</h3>
<p>Deprecated since version 3.24: Use the <b>CMAKE_CXX_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; variable instead.</p>
<p>The <b>CMAKE_COMPILER_IS_*</b> variables were used in early CMake versions before the introduction of <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; variables in CMake 2.6.</p>

<p>The <b>CMAKE_COMPILER_IS_GNUCXX</b> variable is set to boolean true if the C++ (<b>CXX</b>) compiler is GNU.</p> <h3>Examples</h3>
<p>In earlier versions of CMake, the <b>CMAKE_COMPILER_IS_GNUCXX</b> variable was used to check if the <b>CXX</b> compiler was GNU:</p> 
<pre>if(CMAKE_COMPILER_IS_GNUCXX)
  # GNU C++ compiler-specific logic.
endif()
</pre>
<p>Starting with CMake 2.6, the <b>CMAKE_CXX_COMPILER_ID</b> variable should be used instead:</p> 
<pre>if(CMAKE_CXX_COMPILER_ID STREQUAL &quot;GNU&quot;)
  # GNU C++ compiler-specific logic.
endif()
</pre>
<p>When upgrading code, consider whether additional <b>CXX</b> compilers should be targeted beyond just <b>GNU</b>. In the past, the <b>LCC</b> and <b>QCC</b> compilers also had this variable set (see <b>CMP0047</b> &lt;#policy:CMP0047&gt; and <b>CMP0129</b> &lt;#policy:CMP0129&gt; policies for details). To account for this, the following approach can be used:</p> 
<pre># Targeting GNU, LCC, and QCC compilers for CXX:
if(CMAKE_CXX_COMPILER_ID MATCHES &quot;^(GNU|LCC|QCC)$&quot;)
  # ...
endif()
</pre>
<h3>CMAKE_COMPILER_IS_GNUG77</h3>
<p>Deprecated since version 3.24: Use the <b>CMAKE_Fortran_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; variable instead.</p>
<p>The <b>CMAKE_COMPILER_IS_*</b> variables were used in early CMake versions before the introduction of <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; variables in CMake 2.6.</p>

<p>The <b>CMAKE_COMPILER_IS_GNUG77</b> variable is set to boolean true if the <b>Fortran</b> compiler is GNU.</p> <h3>Examples</h3>
<p>In earlier versions of CMake, the <b>CMAKE_COMPILER_IS_GNUG77</b> variable was used to check if the <b>Fortran</b> compiler was GNU:</p> 
<pre>if(CMAKE_COMPILER_IS_GNUG77)
  # GNU Fortran compiler-specific logic.
endif()
</pre>
<p>Starting with CMake 2.6, the <b>CMAKE_Fortran_COMPILER_ID</b> variable should be used instead:</p> 
<pre>if(CMAKE_Fortran_COMPILER_ID STREQUAL &quot;GNU&quot;)
  # GNU Fortran compiler-specific logic.
endif()
</pre>
<h2>DEPRECATED VARIABLES FOR CTEST</h2> <h3>CTEST_CURL_OPTIONS</h3>
<p>Deprecated since version 3.30: Use the <b>CTEST_TLS_VERIFY</b> &lt;#variable:CTEST_TLS_VERIFY&gt; variable instead.</p>

<p>Added in version 3.1.</p>

<p>Specify the CTest <b>CurlOptions</b> setting in a <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; Dashboard Client &lt;#dashboard-client&gt; script.</p> <h3>CTEST_CVS_CHECKOUT</h3>
<p>Deprecated since version 3.1: Use <b>CTEST_CHECKOUT_COMMAND</b> &lt;#variable:CTEST_CHECKOUT_COMMAND&gt; variable instead.</p>
 <h3>CTEST_SCP_COMMAND</h3>
<p>Added in version 3.1.</p>

<p>Legacy option. Not used.</p> <h3>CTEST_TRIGGER_SITE</h3>
<p>Added in version 3.1.</p>

<p>Legacy option. Not used.</p> <h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
