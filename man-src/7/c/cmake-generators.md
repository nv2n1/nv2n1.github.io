---
title: "cmake-generators(7)"
name: "cmake-generators"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-generators/"
description: "cmake-generators – CMake Generators Reference"
---

<p>cmake-generators – CMake Generators Reference</p> <h2>INTRODUCTION</h2>
<p>A <i>CMake Generator</i> is responsible for writing the input files for a native build system. Exactly one of the CMake Generators must be selected for a build tree to determine what native build system is to be used. Optionally one of the Extra Generators may be selected as a variant of some of the Command-Line Build Tool Generators to produce project files for an auxiliary IDE.</p>
<p>CMake Generators are platform-specific so each may be available only on certain platforms. The <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command-line tool <b>--help</b> &lt;#cmdoption-cmake-h&gt; output lists available generators on the current platform. Use its <b>-G</b> &lt;#cmdoption-cmake-G&gt; option to specify the generator for a new build tree. The <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; offers interactive selection of a generator when creating a new build tree.</p> <h2>CMAKE GENERATORS</h2> <h3>Command-Line Build Tool Generators</h3>
<p>These generators support command-line build tools. In order to use them, one must launch CMake from a command-line prompt whose environment is already configured for the chosen compiler and build tool.</p> <h3>Makefile Generators</h3> <h3>Borland Makefiles</h3>
<p>Generates Borland makefiles.</p> <h3>MSYS Makefiles</h3>
<p>Generates makefiles for use with MSYS (Minimal SYStem) <b>make</b> under the MSYS shell.</p>
<p>Use this generator in a MSYS shell prompt and using <b>make</b> as the build tool. The generated makefiles use <b>/bin/sh</b> as the shell to launch build rules. They are not compatible with a Windows command prompt.</p>
<p>To build under a Windows command prompt, use the <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt; generator.</p> <h3>MinGW Makefiles</h3>
<p>Generates makefiles for use with <b>mingw32-make</b> under a Windows command prompt.</p>
<p>Use this generator under a Windows command prompt with MinGW (Minimalist GNU for Windows) in the <b>PATH</b> and using <b>mingw32-make</b> as the build tool. The generated makefiles use <b>cmd.exe</b> as the shell to launch build rules. They are not compatible with MSYS or a unix shell.</p>
<p>To build under the MSYS shell, use the <b>MSYS Makefiles</b> &lt;#generator:MSYS Makefiles&gt; generator.</p> <h3>NMake Makefiles</h3>
<p>Generates NMake makefiles.</p> <h3>NMake Makefiles JOM</h3>
<p>Generates JOM makefiles.</p>
<p>Added in version 3.8: <b>CodeBlocks</b> &lt;#generator:CodeBlocks&gt; generator can be used as an extra generator.</p>
 <h3>Unix Makefiles</h3>
<p>Generates standard UNIX makefiles.</p>
<p>A hierarchy of UNIX makefiles is generated into the build tree. Use any standard UNIX-style make program to build the project through the <b>all</b> target and install the project through the <b>install</b> (or <b>install/strip</b>) target.</p>
<p>For each subdirectory <b>sub/dir</b> of the project a UNIX makefile will be created, containing the following targets:</p> <dl> 
<dt><b><b>all</b></b></dt> 
<dd>Depends on all targets required by the subdirectory.</dd> 
<dt><b><b>install</b></b></dt> 
<dd>Runs the install step in the subdirectory, if any.</dd> 
<dt><b><b>install/strip</b></b></dt> 
<dd>Runs the install step in the subdirectory followed by a <b>CMAKE_STRIP</b> command, if any. <p>The <b>CMAKE_STRIP</b> variable will contain the platform's <b>strip</b> utility, which removes symbols information from generated binaries.</p> </dd> 
<dt><b><b>test</b></b></dt> 
<dd>Runs the test step in the subdirectory, if any.</dd> 
<dt><b><b>package</b></b></dt> 
<dd>Runs the package step in the subdirectory, if any.</dd>
</dl><h3>Watcom WMake</h3>
<p>Generates Watcom WMake makefiles.</p> <h3>Ninja Generators</h3> <h3>Ninja</h3>
<p>Generates a <b>build.ninja</b> file into the build tree.</p> <h3>Builtin Targets</h3>
<p><b>all</b></p> <p>Depends on all targets required by the project, except those with <b>EXCLUDE_FROM_ALL</b> &lt;#prop_tgt:EXCLUDE_FROM_ALL&gt; set to true.</p><p><b>install</b></p> <p>Runs the install step.</p><p><b>install/strip</b></p> <p>Added in version 3.7: Runs the install followed by a <b>CMAKE_STRIP</b> command, if any.</p><p>The <b>CMAKE_STRIP</b> variable will contain the platform's <b>strip</b> utility, which removes symbols information from generated binaries.</p>

<p><b>install/parallel</b></p> <p>Added in version 3.30: Created only if the <b>INSTALL_PARALLEL</b> &lt;#prop_gbl:INSTALL_PARALLEL&gt; global property is <b>ON</b>. Runs the install step for each subdirectory independently and in parallel.</p>
<p>For each subdirectory <b>sub/dir</b> of the project, additional targets are generated:</p>
<p><b>sub/dir/all</b></p> <p>Added in version 3.6: Depends on all targets required by the subdirectory.</p>
<p><b>sub/dir/install</b></p> <p>Added in version 3.7: Runs the install step in the subdirectory, if any.</p>
<p><b>sub/dir/install/strip</b></p> <p>Added in version 3.7: Runs the install step in the subdirectory followed by a <b>CMAKE_STRIP</b> command, if any.</p>
<p><b>sub/dir/test</b></p> <p>Added in version 3.7: Runs the test step in the subdirectory, if any.</p>
<p><b>sub/dir/package</b></p> <p>Added in version 3.7: Runs the package step in the subdirectory, if any.</p>
<h3>Fortran Support</h3>
<p>Added in version 3.7.</p>

<p>The <b>Ninja</b> generator conditionally supports Fortran when the <b>ninja</b> tool is at least version 1.10 (which has the required features).</p> <h3>Swift Support</h3>
<p>Added in version 3.15.</p>

<p>The Swift support is experimental, not considered stable, and may change in future releases of CMake.</p> <h3>See Also</h3>
<p>Added in version 3.17: The <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator is similar to the <b>Ninja</b> generator, but generates multiple configurations at once.</p>
 <h3>Ninja Multi-Config</h3>
<p>Added in version 3.17.</p>

<p>Generates multiple <b>build-&lt;Config&gt;.ninja</b> files.</p>
<p>This generator is very much like the <b>Ninja</b> &lt;#generator:Ninja&gt; generator, but with some key differences. Only these differences will be discussed in this document.</p>
<p>Unlike the <b>Ninja</b> &lt;#generator:Ninja&gt; generator, <b>Ninja Multi-Config</b> generates multiple configurations at once with <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; instead of only one configuration with <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt;. One <b>build-&lt;Config&gt;.ninja</b> file will be generated for each of these configurations (with <b>&lt;Config&gt;</b> being the configuration name.) These files are intended to be run with <b>ninja -f build-&lt;Config&gt;.ninja</b>. A <b>build.ninja</b> file is also generated, using the configuration from either <b>CMAKE_DEFAULT_BUILD_TYPE</b> &lt;#variable:CMAKE_DEFAULT_BUILD_TYPE&gt; or the first item from <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt;.</p>
<p><b>cmake --build . --config &lt;Config&gt;</b> will always use <b>build-&lt;Config&gt;.ninja</b> to build. If no <b>--config</b> &lt;#cmdoption-cmake-build-config&gt; argument is specified, <b>cmake --build .</b> &lt;#cmdoption-cmake-build&gt; will use <b>build.ninja</b>.</p>
<p>Each <b>build-&lt;Config&gt;.ninja</b> file contains <b>&lt;target&gt;</b> targets as well as <b>&lt;target&gt;:&lt;Config&gt;</b> targets, where <b>&lt;Config&gt;</b> is the same as the configuration specified in <b>build-&lt;Config&gt;.ninja</b> Additionally, if cross-config mode is enabled, <b>build-&lt;Config&gt;.ninja</b> may contain <b>&lt;target&gt;:&lt;OtherConfig&gt;</b> targets, where <b>&lt;OtherConfig&gt;</b> is a cross-config, as well as <b>&lt;target&gt;:all</b>, which builds the target in all cross-configs. See below for how to enable cross-config mode.</p>
<p>The <b>Ninja Multi-Config</b> generator recognizes the following variables:</p> <dl> 
<dt><b><b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt;</b></dt> 
<dd>Specifies the total set of configurations to build. Unlike with other multi-config generators, this variable has a value of <b>Debug;Release;RelWithDebInfo</b> by default.</dd> 
<dt><b><b>CMAKE_CROSS_CONFIGS</b> &lt;#variable:CMAKE_CROSS_CONFIGS&gt;</b></dt> 
<dd>Specifies a semicolon-separated list &lt;#cmake-language-lists&gt; of configurations available from all <b>build-&lt;Config&gt;.ninja</b> files.</dd> 
<dt><b><b>CMAKE_DEFAULT_BUILD_TYPE</b> &lt;#variable:CMAKE_DEFAULT_BUILD_TYPE&gt;</b></dt> 
<dd>Specifies the configuration to use by default in a <b>build.ninja</b> file.</dd> 
<dt><b><b>CMAKE_DEFAULT_CONFIGS</b> &lt;#variable:CMAKE_DEFAULT_CONFIGS&gt;</b></dt> 
<dd>Specifies a semicolon-separated list &lt;#cmake-language-lists&gt; of configurations to build for a target in <b>build.ninja</b> if no <b>:&lt;Config&gt;</b> suffix is specified.</dd>
</dl><p>Consider the following example:</p> 
<pre>cmake_minimum_required(VERSION 3.16)
project(MultiConfigNinja C)
add_executable(generator generator.c)
add_custom_command(OUTPUT generated.c COMMAND generator generated.c)
add_library(generated ${CMAKE_BINARY_DIR}/generated.c)
</pre>
<p>Now assume you configure the project with <b>Ninja Multi-Config</b> and run one of the following commands:</p> 
<pre>ninja -f build-Debug.ninja generated
# OR
cmake --build . --config Debug --target generated
</pre>
<p>This would build the <b>Debug</b> configuration of <b>generator</b>, which would be used to generate <b>generated.c</b>, which would be used to build the <b>Debug</b> configuration of <b>generated</b>.</p>
<p>But if <b>CMAKE_CROSS_CONFIGS</b> &lt;#variable:CMAKE_CROSS_CONFIGS&gt; is set to <b>all</b>, and you run the following instead:</p> 
<pre>ninja -f build-Release.ninja generated:Debug
# OR
cmake --build . --config Release --target generated:Debug
</pre>
<p>This would build the <b>Release</b> configuration of <b>generator</b>, which would be used to generate <b>generated.c</b>, which would be used to build the <b>Debug</b> configuration of <b>generated</b>. This is useful for running a release-optimized version of a generator utility while still building the debug version of the targets built with the generated code.</p> <h3>Custom Commands</h3>
<p>Added in version 3.20.</p>

<p>The <b>Ninja Multi-Config</b> generator adds extra capabilities to <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; and <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; through its cross-config mode. The <b>COMMAND</b>, <b>DEPENDS</b>, and <b>WORKING_DIRECTORY</b> arguments can be evaluated in the context of either the &quot;command config&quot; (the &quot;native&quot; configuration of the <b>build-&lt;Config&gt;.ninja</b> file in use) or the &quot;output config&quot; (the configuration used to evaluate the <b>OUTPUT</b> and <b>BYPRODUCTS</b>).</p>
<p>If either <b>OUTPUT</b> or <b>BYPRODUCTS</b> names a path that is common to more than one configuration (e.g. it does not use any generator expressions), all arguments are evaluated in the command config by default. If all <b>OUTPUT</b> and <b>BYPRODUCTS</b> paths are unique to each configuration (e.g. by using the <b>$&lt;CONFIG&gt;</b> &lt;#genex:CONFIG&gt; generator expression), the first argument of <b>COMMAND</b> is still evaluated in the command config by default, while all subsequent arguments, as well as the arguments to <b>DEPENDS</b> and <b>WORKING_DIRECTORY</b>, are evaluated in the output config. These defaults can be overridden with the <b>$&lt;OUTPUT_CONFIG:...&gt;</b> &lt;#genex:OUTPUT_CONFIG&gt; and <b>$&lt;COMMAND_CONFIG:...&gt;</b> &lt;#genex:COMMAND_CONFIG&gt; generator-expressions. Note that if a target is specified by its name in <b>DEPENDS</b>, or as the first argument of <b>COMMAND</b>, it is always evaluated in the command config, even if it is wrapped in <b>$&lt;OUTPUT_CONFIG:...&gt;</b> &lt;#genex:OUTPUT_CONFIG&gt; (because its plain name is not a generator expression).</p>
<p>As an example, consider the following:</p> 
<pre>add_custom_command(
  OUTPUT &quot;$&lt;CONFIG&gt;.txt&quot;
  COMMAND
    generator &quot;$&lt;CONFIG&gt;.txt&quot;
              &quot;$&lt;OUTPUT_CONFIG:$&lt;CONFIG&gt;&gt;&quot;
              &quot;$&lt;COMMAND_CONFIG:$&lt;CONFIG&gt;&gt;&quot;
  DEPENDS
    tgt1
    &quot;$&lt;TARGET_FILE:tgt2&gt;&quot;
    &quot;$&lt;OUTPUT_CONFIG:$&lt;TARGET_FILE:tgt3&gt;&gt;&quot;
    &quot;$&lt;COMMAND_CONFIG:$&lt;TARGET_FILE:tgt4&gt;&gt;&quot;
  )
</pre>
<p>Assume that <b>generator</b>, <b>tgt1</b>, <b>tgt2</b>, <b>tgt3</b>, and <b>tgt4</b> are all executable targets, and assume that <b>$&lt;CONFIG&gt;.txt</b> is built in the <b>Debug</b> output config using the <b>Release</b> command config. The <b>Release</b> build of the <b>generator</b> target is called with <b>Debug.txt Debug Release</b> as arguments. The command depends on the <b>Release</b> builds of <b>tgt1</b> and <b>tgt4</b>, and the <b>Debug</b> builds of <b>tgt2</b> and <b>tgt3</b>.</p>
<p><b>PRE_BUILD</b>, <b>PRE_LINK</b>, and <b>POST_BUILD</b> custom commands for targets only get run in their &quot;native&quot; configuration (the <b>Release</b> configuration in the <b>build-Release.ninja</b> file) unless they have no <b>BYPRODUCTS</b> or their <b>BYPRODUCTS</b> are unique per config. Consider the following example:</p> 
<pre>add_executable(exe main.c)
add_custom_command(
  TARGET exe
  POST_BUILD
  COMMAND
    ${CMAKE_COMMAND} -E echo &quot;Running no-byproduct command&quot;
  )
add_custom_command(
  TARGET exe
  POST_BUILD
  COMMAND
    ${CMAKE_COMMAND} -E echo
    &quot;Running separate-byproduct command for $&lt;CONFIG&gt;&quot;
  BYPRODUCTS $&lt;CONFIG&gt;.txt
  )
add_custom_command(
  TARGET exe
  POST_BUILD
  COMMAND
    ${CMAKE_COMMAND} -E echo
    &quot;Running common-byproduct command for $&lt;CONFIG&gt;&quot;
  BYPRODUCTS exe.txt
  )
</pre>
<p>In this example, if you build <b>exe:Debug</b> in <b>build-Release.ninja</b>, the first and second custom commands get run, since their byproducts are unique per-config, but the last custom command does not. However, if you build <b>exe:Release</b> in <b>build-Release.ninja</b>, all three custom commands get run.</p> <h3>FASTBuild Generator</h3> <h3>FASTBuild</h3>
<p>Added in version 4.2.</p>

<p>Generates a <b>fbuild.bff</b> file, which can be used to build the project with FASTBuild &lt;https://www.fastbuild.org/docs/home.html&gt;.</p> <h3>Usage</h3>
<p>Specify the generator when invoking <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt;:</p> 
<pre>cmake [&lt;options&gt;] -G FASTBuild -B &lt;path-to-build&gt; [-S &lt;path-to-source&gt;]
</pre>
<p>This writes a FASTBuild configuration file named <b>fbuild.bff</b> into <b>&lt;path-to-build&gt;</b>.</p>
<p><b>Note:</b></p> <p>This generator also produces IDE project files for Visual Studio and Xcode, which are placed under:</p>
<ul> <li><b>&lt;path-to-build&gt;/VisualStudio</b> – Visual Studio solution and projects</li> <li><b>&lt;path-to-build&gt;/XCode</b> – Xcode workspace and projects</li>
</ul>
<p>These IDE files can be generated by building <b>xcode</b> or <b>solution</b> targets and will build using FASTBuild as the backend.</p>
<h3>Caching</h3>
<p>To enable FASTBuild caching, set the cache path using the <b>CMAKE_FASTBUILD_CACHE_PATH</b> &lt;#variable:CMAKE_FASTBUILD_CACHE_PATH&gt; variable or the <b>FASTBUILD_CACHE_PATH</b> environment variable.</p>
<p>Then build with the <b>-cache</b> flag:</p> 
<pre>cmake --build &lt;path-to-build&gt; -- -cache
</pre>
<h3>Compiler Behavior Variables</h3>
<p>The following variables control how compiler nodes are emitted in the generated <b>fbuild.bff</b>. These settings may affect build determinism, debug info paths, include handling, and compiler argument formatting:</p> <ul> <li><b>CMAKE_FASTBUILD_ALLOW_RESPONSE_FILE</b> &lt;#variable:CMAKE_FASTBUILD_ALLOW_RESPONSE_FILE&gt;</li> <li><b>CMAKE_FASTBUILD_CLANG_GCC_UPDATE_XLANG_ARG</b> &lt;#variable:CMAKE_FASTBUILD_CLANG_GCC_UPDATE_XLANG_ARG&gt;</li> <li><b>CMAKE_FASTBUILD_CLANG_REWRITE_INCLUDES</b> &lt;#variable:CMAKE_FASTBUILD_CLANG_REWRITE_INCLUDES&gt;</li> <li><b>CMAKE_FASTBUILD_COMPILER_EXTRA_FILES</b> &lt;#variable:CMAKE_FASTBUILD_COMPILER_EXTRA_FILES&gt;</li> <li><b>CMAKE_FASTBUILD_FORCE_RESPONSE_FILE</b> &lt;#variable:CMAKE_FASTBUILD_FORCE_RESPONSE_FILE&gt;</li> <li><b>CMAKE_FASTBUILD_SOURCE_MAPPING</b> &lt;#variable:CMAKE_FASTBUILD_SOURCE_MAPPING&gt;</li> <li><b>CMAKE_FASTBUILD_USE_DETERMINISTIC_PATHS</b> &lt;#variable:CMAKE_FASTBUILD_USE_DETERMINISTIC_PATHS&gt;</li> <li><b>CMAKE_FASTBUILD_USE_LIGHTCACHE</b> &lt;#variable:CMAKE_FASTBUILD_USE_LIGHTCACHE&gt;</li> <li><b>CMAKE_FASTBUILD_USE_RELATIVE_PATHS</b> &lt;#variable:CMAKE_FASTBUILD_USE_RELATIVE_PATHS&gt;</li>
</ul><h3>Configuration Variables</h3>
<p>The following variables can be used to configure this generator:</p> <ul> <li><b>CMAKE_FASTBUILD_CACHE_PATH</b> &lt;#variable:CMAKE_FASTBUILD_CACHE_PATH&gt;</li> <li><b>CMAKE_FASTBUILD_CAPTURE_SYSTEM_ENV</b> &lt;#variable:CMAKE_FASTBUILD_CAPTURE_SYSTEM_ENV&gt;</li> <li><b>CMAKE_FASTBUILD_ENV_OVERRIDES</b> &lt;#variable:CMAKE_FASTBUILD_ENV_OVERRIDES&gt;</li> <li><b>CMAKE_FASTBUILD_IDE_ARGS</b> &lt;#variable:CMAKE_FASTBUILD_IDE_ARGS&gt;</li> <li><b>CMAKE_FASTBUILD_TRACK_BYPRODUCTS_AS_OUTPUT</b> &lt;#variable:CMAKE_FASTBUILD_TRACK_BYPRODUCTS_AS_OUTPUT&gt;</li> <li><b>CMAKE_FASTBUILD_VERBOSE_GENERATOR</b> &lt;#variable:CMAKE_FASTBUILD_VERBOSE_GENERATOR&gt;</li>
</ul><h3>Target Properties</h3>
<p>The following target properties can be used to fine-tune behavior on a per-target basis:</p> <ul> <li><b>FASTBUILD_CACHING</b> &lt;#prop_tgt:FASTBUILD_CACHING&gt; – disables caching for a specific target.</li> <li><b>FASTBUILD_DISTRIBUTION</b> &lt;#prop_tgt:FASTBUILD_DISTRIBUTION&gt; – disables distributed compilation for a specific target.</li>
</ul><h3>Notes</h3> <ul> <li>This generator does not support directories as outputs of custom commands. If you do specify a directory as an output, it should be marked with the <b>SYMBOLIC</b> property to avoid incorrect behavior.</li> <li>It is highly advised to use custom commands with only one output. If multiple outputs are specified, the generator will emit an additional rule to check the outputs at build time. This adds overhead and is necessary because FASTBuild natively supports only a single output per custom step.</li>
</ul><h3>Example</h3> 
<pre>cmake [&lt;options&gt;] -G FASTBuild -B &lt;path-to-build&gt; -DCMAKE_BUILD_TYPE=Release
cmake --build &lt;path-to-build&gt; --target my_app
</pre>
<p>This generates <b>fbuild.bff</b> in <b>&lt;path-to-build&gt;</b> and uses FASTBuild to build the <b>my_app</b> target.</p> <h3>See Also</h3> <ul> <li><b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;</li> <li>FASTBuild Documentation &lt;https://www.fastbuild.org/docs/documentation.html&gt;</li>
</ul><h3>IDE Build Tool Generators</h3>
<p>These generators support Integrated Development Environment (IDE) project files. Since the IDEs configure their own environment one may launch CMake from any environment.</p> <h3>Visual Studio Generators</h3> <h3>Visual Studio 6</h3>
<p>Removed. This once generated Visual Studio 6 project files, but the generator has been removed since CMake 3.6. It is still possible to build with VS 6 tools using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 7</h3>
<p>Removed. This once generated Visual Studio .NET 2002 project files, but the generator has been removed since CMake 3.6. It is still possible to build with VS 7.0 tools using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 7 .NET 2003</h3>
<p>Removed. This once generated Visual Studio .NET 2003 project files, but the generator has been removed since CMake 3.9. It is still possible to build with VS 7.1 tools using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 8 2005</h3>
<p>Removed. This once generated Visual Studio 8 2005 project files, but the generator has been removed since CMake 3.12. It is still possible to build with VS 2005 tools using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 9 2008</h3>
<p>Removed. This once generated Visual Studio 9 2008 project files, but the generator has been removed since CMake 3.30. It is still possible to build with the VS 9 2008 toolset by also installing VS 10 2010 and VS 2017 (or above) and using the <b>Visual Studio 15 2017</b> &lt;#generator:Visual Studio 15 2017&gt; generator (or above) with <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; set to <b>v90</b>, or by using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 10 2010</h3>
<p>Removed. This once generated Visual Studio 10 2010 project files, but the generator has been removed since CMake 3.25. It is still possible to build with the VS 10 2010 toolset by also installing VS 2017 (or above) and using the <b>Visual Studio 15 2017</b> &lt;#generator:Visual Studio 15 2017&gt; (or above) generator with <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; set to <b>v100</b>, or by using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 11 2012</h3>
<p>Removed. This once generated Visual Studio 11 2012 project files, but the generator has been removed since CMake 3.28. It is still possible to build with the VS 11 2012 toolset by also installing VS 2017 (or above) and using the <b>Visual Studio 15 2017</b> &lt;#generator:Visual Studio 15 2017&gt; (or above) generator with <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; set to <b>v110</b>, or by using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 12 2013</h3>
<p>Removed. This once generated Visual Studio 12 2013 project files, but the generator has been removed since CMake 3.31. It is still possible to build with the VS 12 2013 toolset by also installing VS 2017 (or above) and using the <b>Visual Studio 15 2017</b> &lt;#generator:Visual Studio 15 2017&gt; (or above) generator with <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; set to <b>v120</b>, or by using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p> <h3>Visual Studio 14 2015</h3>
<p>Deprecated since version 4.2: This generator is deprecated and will be removed in a future version of CMake. It will still be possible to build with VS 14 2015 tools using the <b>Visual Studio 15 2017</b> &lt;#generator:Visual Studio 15 2017&gt; (or above) generator with <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; set to <b>v140</b>, or by using the <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt; generator.</p>

<p>Added in version 3.1.</p>

<p>Generates Visual Studio 14 (VS 2015) project files.</p> <h3>Project Types</h3>
<p>Only Visual C++ and C# projects may be generated (and Fortran with Intel compiler integration). Other types of projects (JavaScript, Powershell, Python, etc.) are not supported.</p> <h3>Platform Selection</h3>
<p>The default target platform name (architecture) is <b>Win32</b>.</p>
<p>The <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable may be set, perhaps via the <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option, to specify a target platform name (architecture). For example:</p> <ul> <li><b>cmake -G &quot;Visual Studio 14 2015&quot; -A Win32</b></li> <li><b>cmake -G &quot;Visual Studio 14 2015&quot; -A x64</b></li> <li><b>cmake -G &quot;Visual Studio 14 2015&quot; -A ARM</b></li>
</ul><p>Changed in version 4.0: Previously, for compatibility with CMake versions prior to 3.1, one could specify a target platform name optionally at the end of the generator name. This has been removed. This was supported only for:</p> <dl> 
<dt><b><b>Visual Studio 14 2015 Win64</b></b></dt> 
<dd>Specify target platform <b>x64</b>.</dd> 
<dt><b><b>Visual Studio 14 2015 ARM</b></b></dt> 
<dd>Specify target platform <b>ARM</b>.</dd>
</dl> <h3>Toolset Selection</h3>
<p>The <b>v140</b> toolset that comes with Visual Studio 14 2015 is selected by default. The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option may be set, perhaps via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option, to specify another toolset.</p>
<p>Added in version 3.8: For each toolset that comes with this version of Visual Studio, there are variants that are themselves compiled for 32-bit (<b>x86</b>) and 64-bit (<b>x64</b>) hosts (independent of the architecture they target). By default this generator uses the 32-bit variant even on a 64-bit host. One may explicitly request use of either the 32-bit or 64-bit host tools by adding either <b>host=x86</b> or <b>host=x64</b> to the toolset specification. See the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; variable for details.</p>

<p>Added in version 3.14: Added support for <b>host=x86</b> option.</p>
 <h3>Windows 10 SDK Maximum Version for VS 2015</h3>
<p>Added in version 3.19.</p>

<p>Microsoft stated in a &quot;Windows 10 October 2018 Update&quot; blog post that Windows 10 SDK versions (15063, 16299, 17134, 17763) are not supported by VS 2015 and are only supported by VS 2017 and later. Therefore by default CMake automatically ignores Windows 10 SDKs beyond <b>10.0.14393.0</b>.</p>
<p>However, there are other recommendations for certain driver/Win32 builds that indicate otherwise. A user can override this behavior by either setting the <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM&gt; to a false value or setting the <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION_MAXIMUM&gt; to the string value of the required maximum (e.g. <b>10.0.15063.0</b>).</p> <h3>Visual Studio 15 2017</h3>
<p>Added in version 3.7.1.</p>

<p>Generates Visual Studio 15 (VS 2017) project files.</p> <h3>Project Types</h3>
<p>Only Visual C++ and C# projects may be generated (and Fortran with Intel compiler integration). Other types of projects (JavaScript, Powershell, Python, etc.) are not supported.</p> <h3>Instance Selection</h3>
<p>Added in version 3.11.</p>

<p>VS 2017 supports multiple installations on the same machine. The <b>CMAKE_GENERATOR_INSTANCE</b> &lt;#variable:CMAKE_GENERATOR_INSTANCE&gt; variable may be used to select one.</p> <h3>Platform Selection</h3>
<p>The default target platform name (architecture) is <b>Win32</b>.</p>
<p>The <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable may be set, perhaps via the <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option, to specify a target platform name (architecture). For example:</p> <ul> <li><b>cmake -G &quot;Visual Studio 15 2017&quot; -A Win32</b></li> <li><b>cmake -G &quot;Visual Studio 15 2017&quot; -A x64</b></li> <li><b>cmake -G &quot;Visual Studio 15 2017&quot; -A ARM</b></li> <li><b>cmake -G &quot;Visual Studio 15 2017&quot; -A ARM64</b></li>
</ul><p>Changed in version 4.0: Previously, for compatibility with CMake versions prior to 3.1, one could specify a target platform name optionally at the end of the generator name. This has been removed. This was supported only for:</p> <dl> 
<dt><b><b>Visual Studio 15 2017 Win64</b></b></dt> 
<dd>Specify target platform <b>x64</b>.</dd> 
<dt><b><b>Visual Studio 15 2017 ARM</b></b></dt> 
<dd>Specify target platform <b>ARM</b>.</dd>
</dl> <h3>Toolset Selection</h3>
<p>The <b>v141</b> toolset that comes with Visual Studio 15 2017 is selected by default. The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option may be set, perhaps via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option, to specify another toolset.</p>
<p>Added in version 3.8: For each toolset that comes with this version of Visual Studio, there are variants that are themselves compiled for 32-bit (<b>x86</b>) and 64-bit (<b>x64</b>) hosts (independent of the architecture they target). By default this generator uses the 32-bit variant even on a 64-bit host. One may explicitly request use of either the 32-bit or 64-bit host tools by adding either <b>host=x86</b> or <b>host=x64</b> to the toolset specification. See the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; variable for details.</p>

<p>Added in version 3.14: Added support for <b>host=x86</b> option.</p>
 <h3>Visual Studio 16 2019</h3>
<p>Added in version 3.14.</p>

<p>Generates Visual Studio 16 (VS 2019) project files.</p> <h3>Project Types</h3>
<p>Only Visual C++ and C# projects may be generated (and Fortran with Intel compiler integration). Other types of projects (JavaScript, Powershell, Python, etc.) are not supported.</p> <h3>Instance Selection</h3>
<p>VS 2019 supports multiple installations on the same machine. The <b>CMAKE_GENERATOR_INSTANCE</b> &lt;#variable:CMAKE_GENERATOR_INSTANCE&gt; variable may be used to select one.</p> <h3>Platform Selection</h3>
<p>The default target platform name (architecture) is that of the host and is provided in the <b>CMAKE_VS_PLATFORM_NAME_DEFAULT</b> &lt;#variable:CMAKE_VS_PLATFORM_NAME_DEFAULT&gt; variable.</p>
<p>The <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable may be set, perhaps via the <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option, to specify a target platform name (architecture). For example:</p> <ul> <li><b>cmake -G &quot;Visual Studio 16 2019&quot; -A Win32</b></li> <li><b>cmake -G &quot;Visual Studio 16 2019&quot; -A x64</b></li> <li><b>cmake -G &quot;Visual Studio 16 2019&quot; -A ARM</b></li> <li><b>cmake -G &quot;Visual Studio 16 2019&quot; -A ARM64</b></li>
</ul><h3>Toolset Selection</h3>
<p>The <b>v142</b> toolset that comes with Visual Studio 16 2019 is selected by default. The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option may be set, perhaps via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option, to specify another toolset.</p>
<p>For each toolset that comes with this version of Visual Studio, there are variants that are themselves compiled for 32-bit (<b>x86</b>) and 64-bit (<b>x64</b>) hosts (independent of the architecture they target). By default this generator uses the 64-bit variant on x64 hosts and the 32-bit variant otherwise. One may explicitly request use of either the 32-bit or 64-bit host tools by adding either <b>host=x86</b> or <b>host=x64</b> to the toolset specification. See the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; variable for details.</p> <h3>Visual Studio 17 2022</h3>
<p>Added in version 3.21.</p>

<p>Generates Visual Studio 17 (VS 2022) project files.</p> <h3>Project Types</h3>
<p>Only Visual C++ and C# projects may be generated (and Fortran with Intel compiler integration). Other types of projects (JavaScript, Powershell, Python, etc.) are not supported.</p> <h3>Instance Selection</h3>
<p>VS 2022 supports multiple installations on the same machine. The <b>CMAKE_GENERATOR_INSTANCE</b> &lt;#variable:CMAKE_GENERATOR_INSTANCE&gt; variable may be used to select one.</p> <h3>Platform Selection</h3>
<p>The default target platform name (architecture) is that of the host and is provided in the <b>CMAKE_VS_PLATFORM_NAME_DEFAULT</b> &lt;#variable:CMAKE_VS_PLATFORM_NAME_DEFAULT&gt; variable.</p>
<p>The <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable may be set, perhaps via the <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option, to specify a target platform name (architecture). For example:</p> <ul> <li><b>cmake -G &quot;Visual Studio 17 2022&quot; -A Win32</b></li> <li><b>cmake -G &quot;Visual Studio 17 2022&quot; -A x64</b></li> <li><b>cmake -G &quot;Visual Studio 17 2022&quot; -A ARM</b></li> <li><b>cmake -G &quot;Visual Studio 17 2022&quot; -A ARM64</b></li>
</ul><h3>Toolset Selection</h3>
<p>The <b>v143</b> toolset that comes with VS 17 2022 is selected by default. The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option may be set, perhaps via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option, to specify another toolset.</p>
<p>For each toolset that comes with this version of Visual Studio, there are variants that are themselves compiled for 32-bit (<b>x86</b>) and 64-bit (<b>x64</b>) hosts (independent of the architecture they target). By default this generator uses the 64-bit variant on x64 hosts and the 32-bit variant otherwise. One may explicitly request use of either the 32-bit or 64-bit host tools by adding either <b>host=x86</b> or <b>host=x64</b> to the toolset specification. See the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; variable for details.</p> <h3>Visual Studio 18 2026</h3>
<p>Added in version 4.2.</p>

<p>Generates Visual Studio 18 (VS 2026) project files.</p> <h3>Project Types</h3>
<p>Only Visual C++ and C# projects may be generated (and Fortran with Intel compiler integration). Other types of projects (JavaScript, Powershell, Python, etc.) are not supported.</p> <h3>Instance Selection</h3>
<p>VS 2026 supports multiple installations on the same machine. The <b>CMAKE_GENERATOR_INSTANCE</b> &lt;#variable:CMAKE_GENERATOR_INSTANCE&gt; variable may be used to select one.</p> <h3>Platform Selection</h3>
<p>The default target platform name (architecture) is that of the host and is provided in the <b>CMAKE_VS_PLATFORM_NAME_DEFAULT</b> &lt;#variable:CMAKE_VS_PLATFORM_NAME_DEFAULT&gt; variable.</p>
<p>The <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable may be set, perhaps via the <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option, to specify a target platform name (architecture). For example:</p> <ul> <li><b>cmake -G &quot;Visual Studio 18 2026&quot; -A Win32</b></li> <li><b>cmake -G &quot;Visual Studio 18 2026&quot; -A x64</b></li> <li><b>cmake -G &quot;Visual Studio 18 2026&quot; -A ARM</b></li> <li><b>cmake -G &quot;Visual Studio 18 2026&quot; -A ARM64</b></li>
</ul><h3>Toolset Selection</h3>
<p>The <b>v145</b> toolset that comes with VS 18 2026 is selected by default. The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option may be set, perhaps via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option, to specify another toolset.</p>
<p>For each toolset that comes with this version of Visual Studio, there are variants that are themselves compiled for 32-bit (<b>x86</b>) and 64-bit (<b>x64</b>) hosts (independent of the architecture they target). By default this generator uses the 64-bit variant on x64 hosts and the 32-bit variant otherwise. One may explicitly request use of either the 32-bit or 64-bit host tools by adding either <b>host=x86</b> or <b>host=x64</b> to the toolset specification. See the <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; variable for details.</p> <h3>Other Generators</h3> <h3>Green Hills MULTI</h3>
<p>Added in version 3.3.</p>

<p>Added in version 3.15: Linux support.</p>

<p>Generates Green Hills MULTI project files (experimental, work-in-progress).</p> <p>The buildsystem has predetermined build-configuration settings that can be controlled via the <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; variable.</p><h3>Platform Selection</h3>
<p>Added in version 3.13.</p>

<p>The variable <b>GHS_PRIMARY_TARGET</b> can be used to select the target platform.</p> <pre>Sets <b>primaryTarget</b> entry in project file.</pre>

<p>For example:</p> <dl> 
<dt>•</dt> 
<dd><b>cmake -G &quot;Green Hills MULTI&quot; -D GHS_PRIMARY_TARGET=ppc_integrity.tgt</b></dd>
</dl><p>Otherwise the <b>primaryTarget</b> will be composed from the values of <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; and <b>GHS_TARGET_PLATFORM</b>. Defaulting to the value of <b>arm_integrity.tgt</b></p> <ul> <li>The <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; variable may be set, perhaps via the <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option. <pre>Typical values of <b>arm</b>, <b>ppc</b>, <b>86</b>, etcetera, are used.</pre>  </li> <li>The variable <b>GHS_TARGET_PLATFORM</b> may be set, perhaps via the <b>cmake -D</b> &lt;#cmdoption-cmake-D&gt; option. <pre>Defaults to <b>integrity</b>.
Usual values are <b>integrity</b>, <b>threadx</b>, <b>uvelosity</b>, <b>velosity</b>,
<b>vxworks</b>, <b>standalone</b>.</pre>  </li>
</ul><p>For example:</p> <ul> <li><b>cmake -G &quot;Green Hills MULTI&quot;</b> for <b>arm_integrity.tgt</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -A 86</b> for <b>86_integrity.tgt</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -D GHS_TARGET_PLATFORM=standalone</b> for <b>arm_standalone.tgt</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -A ppc -D GHS_TARGET_PLATFORM=standalone</b> for <b>ppc_standalone.tgt</b>.</li>
</ul><h3>Toolset Selection</h3>
<p>Added in version 3.13.</p>

<p>The generator searches for the latest compiler or can be given a location to use. <b>GHS_TOOLSET_ROOT</b> is the directory that is checked for the latest compiler.</p> <ul> <li>The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option may be set, perhaps via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option, to specify the location of the toolset. Both absolute and relative paths are valid. Paths are relative to <b>GHS_TOOLSET_ROOT</b>.</li> <li>The variable <b>GHS_TOOLSET_ROOT</b> may be set, perhaps via the <b>cmake -D</b> &lt;#cmdoption-cmake-D&gt; option. <pre>Root path for toolset searches and relative paths.
Defaults to <b>C:/ghs</b> in Windows or <b>/usr/ghs</b> in Linux.</pre>  </li>
</ul><p>For example, setting a specific compiler:</p> <ul> <li><b>cmake -G &quot;Green Hills MULTI&quot; -T comp_201754</b> for <b>/usr/ghs/comp_201754</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -T comp_201754 -D GHS_TOOLSET_ROOT=/opt/ghs</b> for <b>/opt/ghs/comp_201754</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -T /usr/ghs/comp_201554</b></li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -T C:/ghs/comp_201754</b></li>
</ul><p>For example, searching for latest compiler:</p> <ul> <li><b>cmake -G &quot;Green Hills MULTI&quot;</b> for searching <b>/usr/ghs</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI -D GHS_TOOLSET_ROOT=/opt/ghs&quot;</b> for searching <b>/opt/ghs</b>.</li>
</ul><p><b>Note:</b></p> <p>The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; should use CMake style paths.</p><h3>OS and BSP Selection</h3>
<p>Added in version 3.3.</p>

<p>Certain target platforms, like Integrity, require an OS. The RTOS directory path can be explicitly set using <b>GHS_OS_DIR</b>. Otherwise <b>GHS_OS_ROOT</b> will be searched for the latest Integrity RTOS.</p>
<p>If the target platform, like Integrity, requires a BSP name then it can be set via the <b>GHS_BSP_NAME</b> variable.</p> <dl> 
<dt>•</dt> 
<dd><b>GHS_OS_DIR</b> and <b>GHS_OS_DIR_OPTION</b> <pre>Sets <b>-os_dir</b> entry in project file.</pre>  <pre><b>GHS_OS_DIR_OPTION</b> default value is <b>-os_dir</b>.</pre>  <p>Added in version 3.15: The <b>GHS_OS_DIR_OPTION</b> variable.</p>  <p>For example:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>cmake -G &quot;Green Hills MULTI&quot; -D GHS_OS_DIR=/usr/ghs/int1144</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>GHS_OS_ROOT</b> <pre>Root path for RTOS searches.
Defaults to <b>C:/ghs</b> in Windows or <b>/usr/ghs</b> in Linux.</pre>  <p>For example:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>cmake -G &quot;Green Hills MULTI&quot; -D GHS_OS_ROOT=/opt/ghs</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>GHS_BSP_NAME</b> <pre>Sets <b>-bsp</b> entry in project file.
Defaults to <b>sim&lt;arch&gt;</b> for <b>integrity</b> platforms.</pre>  <p>For example:</p> </dd>
</dl> <ul> <li><b>cmake -G &quot;Green Hills MULTI&quot;</b> for <b>simarm</b> on <b>arm_integrity.tgt</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -A 86</b> for <b>sim86</b> on <b>86_integrity.tgt</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -A ppc -D GHS_BSP_NAME=sim800</b> for <b>sim800</b> on <b>ppc_integrity.tgt</b>.</li> <li><b>cmake -G &quot;Green Hills MULTI&quot; -D GHS_PRIMARY_TARGET=ppc_integrity.tgt -D GHS_BSP_NAME=fsl-t1040</b> for <b>fsl-t1040</b> on <b>ppc_integrity.tgt</b>.</li>
</ul>
<h3>Target Properties</h3>
<p>Added in version 3.14.</p>

<p>The following properties are available:</p> <ul> <li><b>GHS_INTEGRITY_APP</b> &lt;#prop_tgt:GHS_INTEGRITY_APP&gt;</li> <li><b>GHS_NO_SOURCE_GROUP_FILE</b> &lt;#prop_tgt:GHS_NO_SOURCE_GROUP_FILE&gt;</li>
</ul><h3>MULTI Project Variables</h3>
<p>Added in version 3.3.</p>

<p>Adding a Customization file and macros are available through the use of the following variables:</p> <ul> <li><b>GHS_CUSTOMIZATION</b> - CMake path name to Customization File.</li> <li><b>GHS_GPJ_MACROS</b> - CMake list of Macros.</li>
</ul><p><b>Note:</b></p> <p>This generator is deemed experimental as of CMake 4.3.4 and is still a work in progress. Future versions of CMake may make breaking changes as the generator matures.</p><h3>Xcode</h3>
<p>Generate Xcode project files.</p>
<p>Changed in version 3.15: This generator supports Xcode 5.0 and above.</p>
 <h3>Toolset and Build System Selection</h3>
<p>By default Xcode is allowed to select its own default toolchain. The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; option may be set, perhaps via the <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option, to specify another toolset.</p>
<p>Added in version 3.19: This generator supports toolset specification using one of these forms:</p>
 <ul> <li><b>toolset</b></li> <li><b>toolset[,key=value]*</b></li> <li><b>key=value[,key=value]*</b></li>
</ul><p>The <b>toolset</b> specifies the toolset name. The selected toolset name is provided in the <b>CMAKE_XCODE_PLATFORM_TOOLSET</b> &lt;#variable:CMAKE_XCODE_PLATFORM_TOOLSET&gt; variable.</p>
<p>The <b>key=value</b> pairs form a comma-separated list of options to specify generator-specific details of the toolset selection. Supported pairs are:</p> <dl> 
<dt><b><b>buildsystem=&lt;variant&gt;</b></b></dt> 
<dd>Specify the buildsystem variant to use. See the <b>CMAKE_XCODE_BUILD_SYSTEM</b> &lt;#variable:CMAKE_XCODE_BUILD_SYSTEM&gt; variable for allowed values. <p>For example, to select the original build system under Xcode 12, run <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; with the option <b>-T buildsystem=1</b> &lt;#cmdoption-cmake-T&gt;.</p> </dd>
</dl><h3>Swift Support</h3>
<p>Added in version 3.4.</p>

<p>When using the <b>Xcode</b> generator with Xcode 6.1 or higher, one may enable the <b>Swift</b> language with the <b>enable_language()</b> &lt;#command:enable_language&gt; command or the <b>project()</b> &lt;#command:project&gt;.</p> <h3>Limitations</h3>
<p>The Xcode generator does not support per-configuration sources. Code like the following will result in a generation error:</p> 
<pre>add_executable(MyApp mymain-$&lt;CONFIG&gt;.cpp)
</pre>
<h2>EXTRA GENERATORS</h2>
<p>Deprecated since version 3.27: Support for &quot;Extra Generators&quot; is deprecated and will be removed from a future version of CMake. IDEs may use the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; to view CMake-generated project build trees.</p>

<p>Some of the CMake Generators listed in the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command-line tool <b>--help</b> &lt;#cmdoption-cmake-h&gt; output may have variants that specify an extra generator for an auxiliary IDE tool. Such generator names have the form <b>&lt;extra-generator&gt; - &lt;main-generator&gt;</b>. The following extra generators are known to CMake.</p> <h3>CodeBlocks</h3>
<p>Deprecated since version 3.27: Support for Extra Generators &lt;#extra-generators&gt; is deprecated and will be removed from a future version of CMake. IDEs may use the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; to view CMake-generated project build trees.</p>

<p>Generates CodeBlocks project files.</p>
<p>Project files for CodeBlocks will be created in the top directory and in every subdirectory which features a <b>CMakeLists.txt</b> file containing a <b>project()</b> &lt;#command:project&gt; call. Additionally a hierarchy of makefiles is generated into the build tree. The appropriate make program can build the project through the default <b>all</b> target. An <b>install</b> target is also provided.</p>
<p>Added in version 3.10: The <b>CMAKE_CODEBLOCKS_EXCLUDE_EXTERNAL_FILES</b> &lt;#variable:CMAKE_CODEBLOCKS_EXCLUDE_EXTERNAL_FILES&gt; variable may be set to <b>ON</b> to exclude any files which are located outside of the project root directory.</p>

<p>This &quot;extra&quot; generator may be specified as:</p> <dl> 
<dt><b><b>CodeBlocks - MinGW Makefiles</b></b></dt> 
<dd>Generate with <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt;.</dd> 
<dt><b><b>CodeBlocks - NMake Makefiles</b></b></dt> 
<dd>Generate with <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt;.</dd> 
<dt><b><b>CodeBlocks - NMake Makefiles JOM</b></b></dt> 
<dd>Added in version 3.8: Generate with <b>NMake Makefiles JOM</b> &lt;#generator:NMake Makefiles JOM&gt;.  </dd> 
<dt><b><b>CodeBlocks - Ninja</b></b></dt> 
<dd>Generate with <b>Ninja</b> &lt;#generator:Ninja&gt;.</dd> 
<dt><b><b>CodeBlocks - Unix Makefiles</b></b></dt> 
<dd>Generate with <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt;.</dd>
</dl><h3>CodeLite</h3>
<p>Deprecated since version 3.27: Support for Extra Generators &lt;#extra-generators&gt; is deprecated and will be removed from a future version of CMake. IDEs may use the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; to view CMake-generated project build trees.</p>

<p>Generates CodeLite project files.</p>
<p>Project files for CodeLite will be created in the top directory and in every subdirectory which features a CMakeLists.txt file containing a <b>project()</b> &lt;#command:project&gt; call. The appropriate make program can build the project through the default <b>all</b> target. An <b>install</b> target is also provided.</p>
<p>Added in version 3.7: The <b>CMAKE_CODELITE_USE_TARGETS</b> &lt;#variable:CMAKE_CODELITE_USE_TARGETS&gt; variable may be set to <b>ON</b> to change the default behavior from projects to targets as the basis for project files.</p>

<p>This &quot;extra&quot; generator may be specified as:</p> <dl> 
<dt><b><b>CodeLite - MinGW Makefiles</b></b></dt> 
<dd>Generate with <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt;.</dd> 
<dt><b><b>CodeLite - NMake Makefiles</b></b></dt> 
<dd>Generate with <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt;.</dd> 
<dt><b><b>CodeLite - Ninja</b></b></dt> 
<dd>Generate with <b>Ninja</b> &lt;#generator:Ninja&gt;.</dd> 
<dt><b><b>CodeLite - Unix Makefiles</b></b></dt> 
<dd>Generate with <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt;.</dd>
</dl><h3>Eclipse CDT4</h3>
<p>Deprecated since version 3.27: Support for Extra Generators &lt;#extra-generators&gt; is deprecated and will be removed from a future version of CMake. IDEs may use the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; to view CMake-generated project build trees.</p>

<p>Generates Eclipse CDT 4.0 project files.</p>
<p>Project files for Eclipse will be created in the top directory. In out of source builds, a linked resource to the top level source directory will be created. Additionally a hierarchy of makefiles is generated into the build tree. The appropriate make program can build the project through the default <b>all</b> target. An <b>install</b> target is also provided.</p>
<p>This &quot;extra&quot; generator may be specified as:</p> <dl> 
<dt><b><b>Eclipse CDT4 - MinGW Makefiles</b></b></dt> 
<dd>Generate with <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt;.</dd> 
<dt><b><b>Eclipse CDT4 - NMake Makefiles</b></b></dt> 
<dd>Generate with <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt;.</dd> 
<dt><b><b>Eclipse CDT4 - Ninja</b></b></dt> 
<dd>Generate with <b>Ninja</b> &lt;#generator:Ninja&gt;.</dd> 
<dt><b><b>Eclipse CDT4 - Unix Makefiles</b></b></dt> 
<dd>Generate with <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt;.</dd>
</dl><h3>Kate</h3>
<p>Deprecated since version 3.27: Support for Extra Generators &lt;#extra-generators&gt; is deprecated and will be removed from a future version of CMake. IDEs may use the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; to view CMake-generated project build trees.</p>

<p>Generates Kate project files.</p>
<p>A project file for Kate will be created in the top directory in the top level build directory. To use it in Kate, the Project plugin must be enabled. The project file is loaded in Kate by opening the <b>ProjectName.kateproject</b> file in the editor. If the Kate Build-plugin is enabled, all targets generated by CMake are available for building.</p>
<p>This &quot;extra&quot; generator may be specified as:</p> <dl> 
<dt><b><b>Kate - MinGW Makefiles</b></b></dt> 
<dd>Generate with <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt;.</dd> 
<dt><b><b>Kate - NMake Makefiles</b></b></dt> 
<dd>Generate with <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt;.</dd> 
<dt><b><b>Kate - Ninja</b></b></dt> 
<dd>Generate with <b>Ninja</b> &lt;#generator:Ninja&gt;.</dd> 
<dt><b><b>Kate - Ninja Multi-Config</b></b></dt> 
<dd>Generate with <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt;.</dd> 
<dt><b><b>Kate - Unix Makefiles</b></b></dt> 
<dd>Generate with <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt;.</dd>
</dl><h3>Sublime Text 2</h3>
<p>Deprecated since version 3.27: Support for Extra Generators &lt;#extra-generators&gt; is deprecated and will be removed from a future version of CMake. IDEs may use the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; to view CMake-generated project build trees.</p>

<p>Generates Sublime Text 2 project files.</p>
<p>Project files for Sublime Text 2 will be created in the top directory and in every subdirectory which features a <b>CMakeLists.txt</b> file containing a <b>project()</b> &lt;#command:project&gt; call. Additionally <b>Makefiles</b> (or <b>build.ninja</b> files) are generated into the build tree. The appropriate make program can build the project through the default <b>all</b> target. An <b>install</b> target is also provided.</p>
<p>This &quot;extra&quot; generator may be specified as:</p> <dl> 
<dt><b><b>Sublime Text 2 - MinGW Makefiles</b></b></dt> 
<dd>Generate with <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt;.</dd> 
<dt><b><b>Sublime Text 2 - NMake Makefiles</b></b></dt> 
<dd>Generate with <b>NMake Makefiles</b> &lt;#generator:NMake Makefiles&gt;.</dd> 
<dt><b><b>Sublime Text 2 - Ninja</b></b></dt> 
<dd>Generate with <b>Ninja</b> &lt;#generator:Ninja&gt;.</dd> 
<dt><b><b>Sublime Text 2 - Unix Makefiles</b></b></dt> 
<dd>Generate with <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt;.</dd>
</dl><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
