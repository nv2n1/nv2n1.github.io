---
title: "cmake-env-variables(7)"
name: "cmake-env-variables"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-env-variables/"
description: "cmake-env-variables – CMake Environment Variables Reference"
---

<p>cmake-env-variables – CMake Environment Variables Reference</p>
<p>This page lists environment variables that have special meaning to CMake.</p>
<p>For general information on environment variables, see the Environment Variables &lt;#cmake-language-environment-variables&gt; section in the cmake-language manual.</p> <h2>ENVIRONMENT VARIABLES THAT CHANGE BEHAVIOR</h2> <h3>CLICOLOR</h3>
<p>Added in version 3.21.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Set to <b>0</b> to tell command-line tools not to print color messages even if connected to a terminal. This is a common convention &lt;https://web.archive.org/web/20250410160803/https://bixense.com/clicolors/&gt; among command-line tools in general.</p>
<p>See also the <b>NO_COLOR</b> &lt;#envvar:NO_COLOR&gt; and <b>CLICOLOR_FORCE</b> &lt;#envvar:CLICOLOR_FORCE&gt; environment variables. If either of them is activated, it takes precedence over <b>CLICOLOR</b>.</p>
<p>See the <b>CMAKE_COLOR_DIAGNOSTICS</b> &lt;#variable:CMAKE_COLOR_DIAGNOSTICS&gt; variable to control color in a generated build system.</p> <h3>CLICOLOR_FORCE</h3>
<p>Added in version 3.5.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Set to a non-empty value, other than <b>0</b>, to tell command-line tools to print color messages even if not connected to a terminal. This is a common convention &lt;https://web.archive.org/web/20250410160803/https://bixense.com/clicolors/&gt; among command-line tools in general.</p>
<p>See also the <b>NO_COLOR</b> &lt;#envvar:NO_COLOR&gt; and <b>CLICOLOR</b> &lt;#envvar:CLICOLOR&gt; environment variables. If <b>NO_COLOR</b> &lt;#envvar:NO_COLOR&gt; is activated, it takes precedence over <b>CLICOLOR_FORCE</b>. Otherwise, if <b>CLICOLOR_FORCE</b> is activated, it takes precedence over <b>CLICOLOR</b> &lt;#envvar:CLICOLOR&gt;.</p>
<p>See the <b>CMAKE_COLOR_DIAGNOSTICS</b> &lt;#variable:CMAKE_COLOR_DIAGNOSTICS&gt; variable to control color in a generated build system.</p> <h3>CMAKE_APPBUNDLE_PATH</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_APPBUNDLE_PATH</b> environment variable may be set to a list of directories to be searched for macOS application bundles by the <b>find_program()</b> &lt;#command:find_program&gt; and <b>find_package()</b> &lt;#command:find_package&gt; commands.</p>
<p>This variable may hold a single directory or a list of directories separated by <b>:</b> on UNIX or <b>;</b> on Windows (the same as the <b>PATH</b> environment variable convention on those platforms).</p>
<p>See also the <b>CMAKE_APPBUNDLE_PATH</b> &lt;#variable:CMAKE_APPBUNDLE_PATH&gt; CMake variable.</p> <h3>CMAKE_FRAMEWORK_PATH</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_FRAMEWORK_PATH</b> environment variable may be set to a list of directories to be searched for macOS frameworks by the <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_path()</b> &lt;#command:find_path&gt; and <b>find_file()</b> &lt;#command:find_file&gt; commands.</p>
<p>This variable may hold a single directory or a list of directories separated by <b>:</b> on UNIX or <b>;</b> on Windows (the same as the <b>PATH</b> environment variable convention on those platforms).</p>
<p>See also the <b>CMAKE_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_FRAMEWORK_PATH&gt; CMake variable.</p> <h3>CMAKE_INCLUDE_PATH</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_INCLUDE_PATH</b> environment variable may be set to a list of directories to be searched by the <b>find_file()</b> &lt;#command:find_file&gt; and <b>find_path()</b> &lt;#command:find_path&gt; commands.</p>
<p>This variable may hold a single directory or a list of directories separated by <b>:</b> on UNIX or <b>;</b> on Windows (the same as the <b>PATH</b> environment variable convention on those platforms).</p>
<p>See also the <b>CMAKE_INCLUDE_PATH</b> &lt;#variable:CMAKE_INCLUDE_PATH&gt; CMake variable.</p> <h3>CMAKE_LIBRARY_PATH</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_LIBRARY_PATH</b> environment variable may be set to a list of directories to be searched by the <b>find_library()</b> &lt;#command:find_library&gt; command.</p>
<p>This variable may hold a single directory or a list of directories separated by <b>:</b> on UNIX or <b>;</b> on Windows (the same as the <b>PATH</b> environment variable convention on those platforms).</p>
<p>See also the <b>CMAKE_LIBRARY_PATH</b> &lt;#variable:CMAKE_LIBRARY_PATH&gt; CMake variable.</p> <h3>CMAKE_MAXIMUM_RECURSION_DEPTH</h3>
<p>Added in version 3.27.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Maximum recursion depth for CMake scripts. This environment variable is used if the <b>CMAKE_MAXIMUM_RECURSION_DEPTH</b> &lt;#variable:CMAKE_MAXIMUM_RECURSION_DEPTH&gt; variable is not set. See that variable's documentation for details.</p> <h3>CMAKE_POLICY_VERSION_MINIMUM</h3>
<p>Added in version 4.0.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The default value for <b>CMAKE_POLICY_VERSION_MINIMUM</b> &lt;#variable:CMAKE_POLICY_VERSION_MINIMUM&gt; when there is no explicit configuration given on the first run while creating a new build tree. On later runs in an existing build tree the value persists in the cache as <b>CMAKE_POLICY_VERSION_MINIMUM</b> &lt;#variable:CMAKE_POLICY_VERSION_MINIMUM&gt;.</p> <h3>CMAKE_PREFIX_PATH</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_PREFIX_PATH</b> environment variable may be set to a list of directories specifying installation <i>prefixes</i> to be searched by the <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_program()</b> &lt;#command:find_program&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_file()</b> &lt;#command:find_file&gt;, and <b>find_path()</b> &lt;#command:find_path&gt; commands. Each command will add appropriate subdirectories (like <b>bin</b>, <b>lib</b>, or <b>include</b>) as specified in its own documentation.</p>
<p>This variable may hold a single prefix or a list of prefixes separated by <b>:</b> on UNIX or <b>;</b> on Windows (the same as the <b>PATH</b> environment variable convention on those platforms).</p>
<p>See also the <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt; CMake variable.</p> <h3>CMAKE_PROGRAM_PATH</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_PROGRAM_PATH</b> environment variable may be set to a list of directories to be searched by the <b>find_program()</b> &lt;#command:find_program&gt; command.</p>
<p>This variable may hold a single directory or a list of directories separated by <b>:</b> on UNIX or <b>;</b> on Windows (the same as the <b>PATH</b> environment variable convention on those platforms).</p>
<p>See also the <b>CMAKE_PROGRAM_PATH</b> &lt;#variable:CMAKE_PROGRAM_PATH&gt; CMake variable.</p> <h3>CMAKE_TLS_VERIFY</h3>
<p>Added in version 3.30.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specify the default value for the <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>file(UPLOAD)</b> &lt;#upload&gt; commands' <b>TLS_VERIFY</b> option. This environment variable is used if the option is not given and the <b>CMAKE_TLS_VERIFY</b> &lt;#variable:CMAKE_TLS_VERIFY&gt; cmake variable is not set.</p>
<p>This variable is also used by the <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and <b>FetchContent</b> &lt;#module:FetchContent&gt; modules for internal calls to <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>git clone</b>.</p> <h3>CMAKE_TLS_VERSION</h3>
<p>Added in version 3.30.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specify the default value for the <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>file(UPLOAD)</b> &lt;#upload&gt; commands' <b>TLS_VERSION</b> option. This environment variable is used if the option is not given and the <b>CMAKE_TLS_VERSION</b> &lt;#variable:CMAKE_TLS_VERSION&gt; cmake variable is not set. See that variable for allowed values.</p>
<p>This variable is also used by the <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and <b>FetchContent</b> &lt;#module:FetchContent&gt; modules for internal calls to <b>file(DOWNLOAD)</b> &lt;#download&gt; and <b>git clone</b>.</p> <h3>NO_COLOR</h3>
<p>Added in version 4.1.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Set to a non-empty value, other than <b>0</b>, to tell command-line tools not to print color messages even if connected to a terminal. This is a common convention &lt;https://web.archive.org/web/20250410160803/https://bixense.com/clicolors/&gt; among command-line tools in general.</p>
<p>See also the <b>CLICOLOR_FORCE</b> &lt;#envvar:CLICOLOR_FORCE&gt; and <b>CLICOLOR</b> &lt;#envvar:CLICOLOR&gt; environment variables. If <b>NO_COLOR</b> is activated, it takes precedence over both of them.</p>
<p>See the <b>CMAKE_COLOR_DIAGNOSTICS</b> &lt;#variable:CMAKE_COLOR_DIAGNOSTICS&gt; variable to control color in a generated build system.</p> <h3>SSL_CERT_DIR</h3>
<p>Added in version 3.25.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specify default directory containing CA certificates. It overrides the default CA directory used.</p> <h3>SSL_CERT_FILE</h3>
<p>Added in version 3.25.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specify the file name containing CA certificates. It overrides the default, os-specific CA file used.</p> <h2>ENVIRONMENT VARIABLES THAT CONTROL THE BUILD</h2> <h3>ADSP_ROOT</h3>
<p>Added in version 3.24.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>ADSP_ROOT</b> environment variable specifies a default value for the <b>CMAKE_ADSP_ROOT</b> &lt;#variable:CMAKE_ADSP_ROOT&gt; variable when there is no explicit configuration given on the first run while creating a new build tree.</p> <h3>CMAKE_APPLE_SILICON_PROCESSOR</h3>
<p>Added in version 3.19.2.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>On Apple Silicon hosts running macOS, set this environment variable to tell CMake what architecture to use for <b>CMAKE_HOST_SYSTEM_PROCESSOR</b> &lt;#variable:CMAKE_HOST_SYSTEM_PROCESSOR&gt;. The value must be either <b>arm64</b> or <b>x86_64</b>.</p>
<p>The <b>CMAKE_APPLE_SILICON_PROCESSOR</b> &lt;#variable:CMAKE_APPLE_SILICON_PROCESSOR&gt; normal variable, if set, overrides this environment variable.</p> <h3>CMAKE_AUTOGEN_INTERMEDIATE_DIR_STRATEGY</h3>
<p>Added in version 4.2.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p><b>CMAKE_AUTOGEN_INTERMEDIATE_DIR_STRATEGY</b> is a string specifying the strategy to use for autogen-related target intermediate directories. It initializes the <b>CMAKE_AUTOGEN_INTERMEDIATE_DIR_STRATEGY</b> &lt;#variable:CMAKE_AUTOGEN_INTERMEDIATE_DIR_STRATEGY&gt; variable.</p> <h3>CMAKE_BUILD_PARALLEL_LEVEL</h3>
<p>Added in version 3.12.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specifies the maximum number of concurrent processes to use when building using the <b>cmake --build</b> command line Build Tool Mode &lt;#build-tool-mode&gt;. For example, if <b>CMAKE_BUILD_PARALLEL_LEVEL</b> is set to 8, the underlying build tool will execute up to 8 jobs concurrently as if <b>cmake --build</b> were invoked with the <b>--parallel 8</b> &lt;#cmdoption-cmake-build-j&gt; option.</p>
<p>If this variable is defined empty the native build tool's default number is used.</p> <h3>CMAKE_BUILD_TYPE</h3>
<p>Added in version 3.22.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_BUILD_TYPE</b> environment variable specifies a default value for the <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; variable when there is no explicit configuration given on the first run while creating a new build tree.</p> <h3>CMAKE_COLOR_DIAGNOSTICS</h3>
<p>Added in version 3.24.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specifies a default value for the <b>CMAKE_COLOR_DIAGNOSTICS</b> &lt;#variable:CMAKE_COLOR_DIAGNOSTICS&gt; variable when there is no explicit value given on the first run.</p> <h3>CMAKE_CONFIG_DIR</h3>
<p>Added in version 3.31.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specify a CMake user-wide configuration directory for <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; and <b>cmake-instrumentation(7)</b> &lt;#manual:cmake-instrumentation(7)&gt; queries.</p>
<p>If this environment variable is not set, the default user-wide configuration directory is platform-specific:</p> <ul> <li>Windows: <b>%LOCALAPPDATA%\CMake</b></li> <li>macOS: <b>$XDG_CONFIG_HOME/CMake</b> if set, otherwise <b>$HOME/Library/Application Support/CMake</b></li> <li>Linux/Other: <b>$XDG_CONFIG_HOME/cmake</b> if set, otherwise <b>$HOME/.config/cmake</b></li>
</ul><h3>CMAKE_CONFIG_TYPE</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The default build configuration for Build a Project &lt;#build-tool-mode&gt; and <b>ctest</b> build handler when there is no explicit configuration given.</p> <h3>CMAKE_CONFIGURATION_TYPES</h3>
<p>Added in version 3.22.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_CONFIGURATION_TYPES</b> environment variable specifies a default value for the <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; variable when there is no explicit configuration given on the first run while creating a new build tree.</p> <h3>CMAKE_CROSSCOMPILING_EMULATOR</h3>
<p>Added in version 3.28.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The default value for <b>CMAKE_CROSSCOMPILING_EMULATOR</b> &lt;#variable:CMAKE_CROSSCOMPILING_EMULATOR&gt; when there is no explicit configuration given on the first run while creating a new build tree. On later runs in an existing build tree the value persists in the cache as <b>CMAKE_CROSSCOMPILING_EMULATOR</b> &lt;#variable:CMAKE_CROSSCOMPILING_EMULATOR&gt;.</p> <h3>CMAKE_EXPORT_BUILD_DATABASE</h3>
<p>Added in version 3.31.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The default value for <b>CMAKE_EXPORT_BUILD_DATABASE</b> &lt;#variable:CMAKE_EXPORT_BUILD_DATABASE&gt; when there is no explicit configuration given on the first run while creating a new build tree. On later runs in an existing build tree the value persists in the cache as <b>CMAKE_EXPORT_BUILD_DATABASE</b> &lt;#variable:CMAKE_EXPORT_BUILD_DATABASE&gt;.</p>
<p><b>Note:</b></p> <p>This variable is meaningful only when experimental support for build databases has been enabled by the <b>CMAKE_EXPERIMENTAL_EXPORT_BUILD_DATABASE</b> gate.</p><h3>CMAKE_EXPORT_COMPILE_COMMANDS</h3>
<p>Added in version 3.17.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The default value for <b>CMAKE_EXPORT_COMPILE_COMMANDS</b> &lt;#variable:CMAKE_EXPORT_COMPILE_COMMANDS&gt; when there is no explicit configuration given on the first run while creating a new build tree. On later runs in an existing build tree the value persists in the cache as <b>CMAKE_EXPORT_COMPILE_COMMANDS</b> &lt;#variable:CMAKE_EXPORT_COMPILE_COMMANDS&gt;.</p> <h3>CMAKE_FASTBUILD_VERBOSE_GENERATOR</h3>
<p>Added in version 4.2.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_FASTBUILD_VERBOSE_GENERATOR</b> environment variable specifies a custom default value for the <b>CMAKE_FASTBUILD_VERBOSE_GENERATOR</b> &lt;#variable:CMAKE_FASTBUILD_VERBOSE_GENERATOR&gt; variable in place of the default values specified by CMake itself.</p> <h3>CMAKE_GENERATOR</h3>
<p>Added in version 3.15.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specifies the CMake default generator to use when no generator is supplied with <b>-G</b> &lt;#cmdoption-cmake-G&gt;. If the provided value doesn't name a generator known by CMake, the internal default is used. Either way the resulting generator selection is stored in the <b>CMAKE_GENERATOR</b> &lt;#variable:CMAKE_GENERATOR&gt; variable.</p>
<p>Some generators may be additionally configured using the environment variables:</p> <ul> <li><b>CMAKE_GENERATOR_PLATFORM</b> &lt;#envvar:CMAKE_GENERATOR_PLATFORM&gt;</li> <li><b>CMAKE_GENERATOR_TOOLSET</b> &lt;#envvar:CMAKE_GENERATOR_TOOLSET&gt;</li> <li><b>CMAKE_GENERATOR_INSTANCE</b> &lt;#envvar:CMAKE_GENERATOR_INSTANCE&gt;</li>
</ul><h3>CMAKE_GENERATOR_INSTANCE</h3>
<p>Added in version 3.15.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Default value for <b>CMAKE_GENERATOR_INSTANCE</b> &lt;#variable:CMAKE_GENERATOR_INSTANCE&gt; if no Cache entry is present. This value is only applied if <b>CMAKE_GENERATOR</b> &lt;#envvar:CMAKE_GENERATOR&gt; is set.</p> <h3>CMAKE_GENERATOR_PLATFORM</h3>
<p>Added in version 3.15.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Default value for <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; if no Cache entry is present and no value is specified by <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option. This value is only applied if <b>CMAKE_GENERATOR</b> &lt;#envvar:CMAKE_GENERATOR&gt; is set.</p> <h3>CMAKE_GENERATOR_TOOLSET</h3>
<p>Added in version 3.15.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Default value for <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; if no Cache entry is present and no value is specified by <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; option. This value is only applied if <b>CMAKE_GENERATOR</b> &lt;#envvar:CMAKE_GENERATOR&gt; is set.</p> <h3>CMAKE_INSTALL_MODE</h3>
<p>Added in version 3.22.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_INSTALL_MODE</b> environment variable allows users to operate CMake in an alternate mode of <b>file(INSTALL)</b> &lt;#install&gt; and <b>install()</b> &lt;#command:install&gt;.</p>
<p>The default behavior for an installation is to copy a source file from a source directory into a destination directory. This environment variable however allows the user to override this behavior, causing CMake to create symbolic links instead.</p> <h3>Usage Scenarios</h3>
<p>Installing symbolic links rather than copying files can help in the following ways:</p> <ul> <li>Conserving storage space because files do not have to be duplicated on disk.</li> <li>Changes to the source of the symbolic link are seen at the install destination without having to re-run the install step.</li> <li>Editing through the link at the install destination will modify the source of the link. This may be useful when dealing with CMake project hierarchies, i.e. using <b>ExternalProject</b> &lt;#module:ExternalProject&gt; and consistent source navigation and refactoring is desired across projects.</li>
</ul><h3>Allowed Values</h3>
<p>The following values are allowed for <b>CMAKE_INSTALL_MODE</b>:</p> <dl> 
<dt><b><b>COPY</b>, empty or unset</b></dt> 
<dd>Duplicate the file at its destination. This is the default behavior.</dd> 
<dt><b><b>ABS_SYMLINK</b></b></dt> 
<dd>Create an <i>absolute</i> symbolic link to the source file at the destination. Halt with an error if the link cannot be created.</dd> 
<dt><b><b>ABS_SYMLINK_OR_COPY</b></b></dt> 
<dd>Like <b>ABS_SYMLINK</b> but fall back to silently copying if the symlink couldn't be created.</dd> 
<dt><b><b>REL_SYMLINK</b></b></dt> 
<dd>Create a <i>relative</i> symbolic link to the source file at the destination. Halt with an error if the link cannot be created.</dd> 
<dt><b><b>REL_SYMLINK_OR_COPY</b></b></dt> 
<dd>Like <b>REL_SYMLINK</b> but fall back to silently copying if the symlink couldn't be created.</dd> 
<dt><b><b>SYMLINK</b></b></dt> 
<dd>Try as if through <b>REL_SYMLINK</b> and fall back to <b>ABS_SYMLINK</b> if the referenced file cannot be expressed using a relative path. Halt with an error if the link cannot be created.</dd> 
<dt><b><b>SYMLINK_OR_COPY</b></b></dt> 
<dd>Like <b>SYMLINK</b> but fall back to silently copying if the symlink couldn't be created.</dd>
</dl><p><b>Note:</b></p> <p>A symbolic link consists of a reference file path rather than contents of its own, hence there are two ways to express the relation, either by a <i>relative</i> or an <i>absolute</i> path.</p><h3>When To Set The Environment Variable</h3>
<p>For the environment variable to take effect, it must be set during the correct build phase(s).</p> <ul> <li>If the project calls <b>file(INSTALL)</b> &lt;#install&gt; directly, the environment variable must be set during the configuration phase.</li> <li>In order to apply to <b>install()</b> &lt;#command:install&gt;, the environment variable must be set during installation. This could be during a build if using the <b>install</b> or <b>package</b> build targets, or separate from the build when invoking an install or running <b>cpack</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt; from the command line.</li> <li>When using <b>ExternalProject</b> &lt;#module:ExternalProject&gt;, it might be required during the build phase, since the external project's own configure, build and install steps will execute during the main project's build phase.</li>
</ul><p>Given the above, it is recommended to set the environment variable consistently across all phases (configure, build and install).</p> <h3>Caveats</h3>
<p>Use this environment variable with caution. The following highlights some points to be considered:</p> <ul> <li><b>CMAKE_INSTALL_MODE</b> only affects files, not directories.</li> <li>Symbolic links are not available on all platforms.</li> <li>The way this environment variable interacts with the install step of <b>ExternalProject</b> &lt;#module:ExternalProject&gt; is more complex. For further details, see that module's documentation.</li> <li>A symbolic link ties the destination to the source in a persistent way. Writing to either of the two affects both file system objects. This is in contrast to normal install behavior which only copies files as they were at the time the install was performed, with no enduring relationship between the source and destination of the install.</li> <li>Combining <b>CMAKE_INSTALL_MODE</b> with <b>IOS_INSTALL_COMBINED</b> &lt;#prop_tgt:IOS_INSTALL_COMBINED&gt; is not supported.</li> <li>Changing <b>CMAKE_INSTALL_MODE</b> from what it was on a previous run can lead to unexpected results. Moving from a non-symlinking mode to a symlinking mode will discard any previous file at the destination, but the reverse is not true. Once a symlink exists at the destination, even if you switch to a non-symlink mode, the symlink will continue to exist at the destination and will not be replaced by an actual file.</li>
</ul><h3>CMAKE_INSTALL_PARALLEL_LEVEL</h3>
<p>Added in version 3.31.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specifies the default maximum number of concurrent processes to use when installing using <b>cmake --install</b>.</p>
<p>This has no impact unless <b>INSTALL_PARALLEL</b> &lt;#prop_gbl:INSTALL_PARALLEL&gt; is enabled.</p> <h3>CMAKE_INSTALL_PREFIX</h3>
<p>Added in version 3.29.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_INSTALL_PREFIX</b> environment variable specifies a custom default value for the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable in place of the default values specified by CMake itself. The value specified must be an absolute path to a directory.</p> <h3>CMAKE_INTERMEDIATE_DIR_STRATEGY</h3>
<p>Added in version 4.2.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p><b>CMAKE_INTERMEDIATE_DIR_STRATEGY</b> is a string specifying the strategy to use for target intermediate directories. It initializes the <b>CMAKE_INTERMEDIATE_DIR_STRATEGY</b> &lt;#variable:CMAKE_INTERMEDIATE_DIR_STRATEGY&gt; variable.</p> <h3>CMAKE_&lt;LANG&gt;_COMPILER_LAUNCHER</h3>
<p>Added in version 3.17.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Default compiler launcher to use for the specified language. Will only be used by CMake to initialize the variable on the first configuration. Afterwards, it is available through the cache setting of the variable of the same name. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_&lt;LANG&gt;_COMPILER_LAUNCHER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_LAUNCHER&gt; variable is defined.</p> <h3>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES_EXCLUDE</h3>
<p>Added in version 3.27.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>A semicolon-separated list &lt;#cmake-language-lists&gt; of directories to exclude from the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES&gt; variable when it is automatically detected from the <b>&lt;LANG&gt;</b> compiler.</p>
<p>This may be used to work around misconfigured compiler drivers that pass extraneous implicit link directories to their linker.</p>
<p>See also the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES_EXCLUDE</b> &lt;#envvar:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES_EXCLUDE&gt; environment variable.</p> <h3>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES_EXCLUDE</h3>
<p>Added in version 4.1.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>A semicolon-separated list &lt;#cmake-language-lists&gt; of libraries to exclude from the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES&gt; variable when it is automatically detected from the <b>&lt;LANG&gt;</b> compiler.</p>
<p>This may be used to work around detection limitations that result in extraneous implicit link libraries, e.g., when using compiler driver flags that affect the set of implicitly linked libraries.</p>
<p>See also the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES_EXCLUDE</b> &lt;#envvar:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES_EXCLUDE&gt; environment variable.</p> <h3>CMAKE_&lt;LANG&gt;_LINKER_LAUNCHER</h3>
<p>Added in version 3.21.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Default launcher to use when linking a target of the specified language. Will only be used by CMake to initialize the variable on the first configuration. Afterwards, it is available through the cache setting of the variable of the same name. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_&lt;LANG&gt;_LINKER_LAUNCHER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_LAUNCHER&gt; variable is defined.</p> <h3>CMAKE_MSVCIDE_RUN_PATH</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Extra PATH locations for custom commands when using Visual Studio Generators &lt;#visual-studio-generators&gt;.</p>
<p>The <b>CMAKE_MSVCIDE_RUN_PATH</b> environment variable sets the default value for the <b>CMAKE_MSVCIDE_RUN_PATH</b> &lt;#variable:CMAKE_MSVCIDE_RUN_PATH&gt; variable if not already explicitly set.</p> <h3>CMAKE_NO_VERBOSE</h3>
<p>Added in version 3.14.</p>

<p>Disables verbose output from CMake when <b>VERBOSE</b> &lt;#envvar:VERBOSE&gt; environment variable is set.</p>
<p>Only your build tool of choice will still print verbose output when you start to actually build your project.</p> <h3>CMAKE_OSX_ARCHITECTURES</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Target specific architectures for macOS.</p>
<p>The <b>CMAKE_OSX_ARCHITECTURES</b> environment variable sets the default value for the <b>CMAKE_OSX_ARCHITECTURES</b> &lt;#variable:CMAKE_OSX_ARCHITECTURES&gt; variable. See <b>OSX_ARCHITECTURES</b> &lt;#prop_tgt:OSX_ARCHITECTURES&gt; for more information.</p> <h3>CMAKE_TEST_LAUNCHER</h3>
<p>Added in version 3.29.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The default value for the <b>CMAKE_TEST_LAUNCHER</b> &lt;#variable:CMAKE_TEST_LAUNCHER&gt; variable when there is no explicit configuration given on the first run while creating a new build tree. On later runs in an existing build tree the value persists in the cache as <b>CMAKE_TEST_LAUNCHER</b> &lt;#variable:CMAKE_TEST_LAUNCHER&gt;.</p> <h3>CMAKE_TOOLCHAIN_FILE</h3>
<p>Added in version 3.21.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>The <b>CMAKE_TOOLCHAIN_FILE</b> environment variable specifies a default value for the <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; variable when there is no explicit configuration given on the first run while creating a new build tree. On later runs in an existing build tree the value persists in the cache as <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt;.</p> <h3>DESTDIR</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>On UNIX one can use the <b>DESTDIR</b> mechanism in order to relocate the whole installation. <b>DESTDIR</b> means DESTination DIRectory. It is commonly used by packagers to install software in a staging directory.</p>
<p>For example, running</p> 
<pre>make DESTDIR=/package/stage install
</pre>
<p>will install the software using the installation prefix, e.g. <b>/usr/local</b>, prepended with the <b>DESTDIR</b> value which gives <b>/package/stage/usr/local</b>. The packaging tool may then construct the package from the content of the <b>/package/stage</b> directory.</p>
<p>See the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable to control the installation prefix when configuring a build tree. Or, when using the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command-line tool's <b>--install</b> &lt;#cmdoption-cmake-install&gt; mode, one may specify a different prefix using the <b>--prefix</b> &lt;#cmdoption-cmake--install-0&gt; option.</p>
<p><b>Note:</b></p> <p><b>DESTDIR</b> may not be used on Windows because installation prefix usually contains a drive letter like in <b>C:/Program Files</b> which cannot be prepended with some other prefix.</p><h3>LDFLAGS</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Will only be used by CMake on the first configuration to determine the default linker flags, after which the value for <b>LDFLAGS</b> is stored in the cache as <b>CMAKE_EXE_LINKER_FLAGS_INIT</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS_INIT&gt;, <b>CMAKE_SHARED_LINKER_FLAGS_INIT</b> &lt;#variable:CMAKE_SHARED_LINKER_FLAGS_INIT&gt;, and <b>CMAKE_MODULE_LINKER_FLAGS_INIT</b> &lt;#variable:CMAKE_MODULE_LINKER_FLAGS_INIT&gt;. For any configuration run (including the first), the environment variable will be ignored if the equivalent <b>CMAKE_&lt;TYPE&gt;_LINKER_FLAGS_INIT</b> variable is defined.</p> <h3>MACOSX_DEPLOYMENT_TARGET</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specify the minimum version of macOS on which the target binaries are to be deployed.</p>
<p>The <b>MACOSX_DEPLOYMENT_TARGET</b> environment variable sets the default value for the <b>CMAKE_OSX_DEPLOYMENT_TARGET</b> &lt;#variable:CMAKE_OSX_DEPLOYMENT_TARGET&gt; variable.</p> <h3>&lt;PackageName&gt;_ROOT</h3>
<p>Added in version 3.12.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Calls to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt; will search in prefixes specified by the <b>&lt;PackageName&gt;_ROOT</b> environment variable, where <b>&lt;PackageName&gt;</b> is the (case-preserved) name given to the <b>find_package()</b> &lt;#command:find_package&gt; call and <b>_ROOT</b> is literal. For example, <b>find_package(Foo)</b> will search prefixes specified in the <b>Foo_ROOT</b> environment variable (if set). See policy <b>CMP0074</b> &lt;#policy:CMP0074&gt;.</p>
<p>This variable may hold a single prefix or a list of prefixes separated by <b>:</b> on UNIX or <b>;</b> on Windows (the same as the <b>PATH</b> environment variable convention on those platforms).</p>
<p>See also the <b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable.</p> <dl> 
<dt><b>&lt;PACKAGENAME&gt;_ROOT</b></dt> 
<dd>Added in version 3.27.  <p>Calls to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt; will also search in prefixes specified by the upper-case <b>&lt;PACKAGENAME&gt;_ROOT</b> environment variable. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;.</p> </dd>
</dl><p><b>Note:</b></p> <p>Note that the <b>&lt;PackageName&gt;_ROOT</b> and <b>&lt;PACKAGENAME&gt;_ROOT</b> environment variables are distinct only on platforms that have case-sensitive environments.</p><h3>VERBOSE</h3>
<p>Added in version 3.14.</p>

<p>Activates verbose output from CMake and your build tools of choice when you start to actually build your project.</p>
<p>Note that any given value is ignored. It's just checked for existence.</p>
<p>See also Build Tool Mode &lt;#build-tool-mode&gt; and <b>CMAKE_NO_VERBOSE</b> &lt;#envvar:CMAKE_NO_VERBOSE&gt; environment variable</p> <h2>ENVIRONMENT VARIABLES FOR LANGUAGES</h2> <h3>ASM&lt;DIALECT&gt;</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling a specific dialect of assembly language files. <b>ASM&lt;DIALECT&gt;</b> can be one of:</p> <ul> <li><b>ASM</b></li> <li><b>ASM_NASM</b> (Netwide Assembler)</li> <li><b>ASM_MASM</b> (Microsoft Assembler)</li> <li><b>ASM_MARMASM</b> (Microsoft ARM Assembler)</li> <li><b>ASM-ATT</b> (Assembler AT&amp;T)</li>
</ul><p>Will only be used by CMake on the first configuration to determine <b>ASM&lt;DIALECT&gt;</b> compiler, after which the value for <b>ASM&lt;DIALECT&gt;</b> is stored in the cache as <b>CMAKE_ASM&lt;DIALECT&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For subsequent configuration runs, the environment variable will be ignored in favor of <b>CMAKE_ASM&lt;DIALECT&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included; they can not be changed.</p>
<pre>$ export ASM=&quot;custom-compiler --arg1 --arg2&quot;
</pre>
<h3>ASM&lt;DIALECT&gt;FLAGS</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling a specific dialect of an assembly language. <b>ASM&lt;DIALECT&gt;FLAGS</b> can be one of:</p> <ul> <li><b>ASMFLAGS</b></li> <li><b>ASM_NASMFLAGS</b></li> <li><b>ASM_MASMFLAGS</b></li> <li><b>ASM_MARMASMFLAGS</b></li> <li><b>ASM-ATTFLAGS</b></li>
</ul><p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_ASM&lt;DIALECT&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>ASM&lt;DIALECT&gt;</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_ASM&lt;DIALECT&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_ASM&lt;DIALECT&gt;_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>CC</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>C</b> language files. Will only be used by CMake on the first configuration to determine <b>C</b> compiler, after which the value for <b>CC</b> is stored in the cache as <b>CMAKE_C_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_C_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included; they can not be changed.</p>
<pre>$ export CC=&quot;custom-compiler --arg1 --arg2&quot;
</pre>
<h3>CFLAGS</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>C</b> files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_C_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>C</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_C_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_C_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>CSFLAGS</h3>
<p>Added in version 3.9.2.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>CSharp</b> files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_CSharp_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>CSharp</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_CSharp_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_CSharp_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>CUDAARCHS</h3>
<p>Added in version 3.20.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Value used to initialize <b>CMAKE_CUDA_ARCHITECTURES</b> &lt;#variable:CMAKE_CUDA_ARCHITECTURES&gt; on the first configuration. Subsequent runs will use the value stored in the cache.</p>
<p>This is a semicolon-separated list of architectures as described in <b>CUDA_ARCHITECTURES</b> &lt;#prop_tgt:CUDA_ARCHITECTURES&gt;.</p> <h3>CUDACXX</h3>
<p>Added in version 3.8.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>CUDA</b> language files. Will only be used by CMake on the first configuration to determine <b>CUDA</b> compiler, after which the value for <b>CUDA</b> is stored in the cache as <b>CMAKE_CUDA_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_CUDA_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included; they can not be changed.</p>
<pre>$ export CUDACXX=&quot;custom-compiler --arg1 --arg2&quot;
</pre>
<h3>CUDAFLAGS</h3>
<p>Added in version 3.8.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>CUDA</b> files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_CUDA_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>CUDA</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_CUDA_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_CUDA_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>CUDAHOSTCXX</h3>
<p>Added in version 3.8.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling host code when compiling <b>CUDA</b> language files. Will only be used by CMake on the first configuration to determine <b>CUDA</b> host compiler, after which the value for <b>CUDAHOSTCXX</b> is stored in the cache as <b>CMAKE_CUDA_HOST_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER&gt;. This environment variable is preferred over <b>CMAKE_CUDA_HOST_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER&gt;.</p>
<p>This environment variable is primarily meant for use with projects that enable <b>CUDA</b> as a first-class language.</p>
<p><b>Note:</b></p> <p>Ignored when using Visual Studio Generators &lt;#visual-studio-generators&gt;.</p><p>Added in version 3.13: The <b>FindCUDA</b> &lt;#module:FindCUDA&gt; module will use this variable to initialize its <b>CUDA_HOST_COMPILER</b> setting.</p>
 <h3>CXX</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>CXX</b> language files. Will only be used by CMake on the first configuration to determine <b>CXX</b> compiler, after which the value for <b>CXX</b> is stored in the cache as <b>CMAKE_CXX_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_CXX_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included; they can not be changed.</p>
<pre>$ export CXX=&quot;custom-compiler --arg1 --arg2&quot;
</pre>
<h3>CXXFLAGS</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>CXX</b> (C++) files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_CXX_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>CXX</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_CXX_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_CXX_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>FC</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>Fortran</b> language files. Will only be used by CMake on the first configuration to determine <b>Fortran</b> compiler, after which the value for <b>Fortran</b> is stored in the cache as <b>CMAKE_Fortran_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_Fortran_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included; they can not be changed.</p>
<pre>$ export FC=&quot;custom-compiler --arg1 --arg2&quot;
</pre>
<h3>FFLAGS</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>Fortran</b> files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_Fortran_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>Fortran</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_Fortran_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_Fortran_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>HIPCXX</h3>
<p>Added in version 3.21.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>HIP</b> language files. Will only be used by CMake on the first configuration to determine <b>HIP</b> compiler, after which the value for <b>HIP</b> is stored in the cache as <b>CMAKE_HIP_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_HIP_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p> <h3>HIPFLAGS</h3>
<p>Added in version 3.21.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>HIP</b> files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_HIP_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>HIP</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_HIP_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_HIP_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>HIPHOSTCXX</h3>
<p>Added in version 3.28.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling host code when compiling <b>HIP</b> language files with the NVIDIA CUDA Compiler. Will only be used by CMake on the first configuration to determine <b>HIP</b> host compiler, after which the value for <b>HIPHOSTCXX</b> is stored in the cache as <b>CMAKE_HIP_HOST_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_HOST_COMPILER&gt;.</p>
<p>This environment variable is primarily meant for use with projects that enable <b>HIP</b> as a first-class language.</p>
<p><b>Note:</b></p> <p>Ignored when using Visual Studio Generators &lt;#visual-studio-generators&gt;.</p><h3>ISPC</h3>
<p>Added in version 3.19.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>ISPC</b> language files. Will only be used by CMake on the first configuration to determine <b>ISPC</b> compiler, after which the value for <b>ISPC</b> is stored in the cache as <b>CMAKE_ISPC_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_ISPC_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p> <h3>ISPCFLAGS</h3>
<p>Added in version 3.19.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>ISPC</b> files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_ISPC_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>ISPC</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_ISPC_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_ISPC_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>OBJC</h3>
<p>Added in version 3.16.7.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>OBJC</b> language files. Will only be used by CMake on the first configuration to determine <b>OBJC</b> compiler, after which the value for <b>OBJC</b> is stored in the cache as <b>CMAKE_OBJC_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_OBJC_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p>If <b>OBJC</b> is not defined, the <b>CC</b> &lt;#envvar:CC&gt; environment variable will be checked instead.</p> <h3>OBJCFLAGS</h3>
<p>Added in version 3.16.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>Objective C</b> files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_OBJC_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>OBJC</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_OBJC_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_OBJC_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>OBJCXX</h3>
<p>Added in version 3.16.7.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>OBJCXX</b> language files. Will only be used by CMake on the first configuration to determine <b>OBJCXX</b> compiler, after which the value for <b>OBJCXX</b> is stored in the cache as <b>CMAKE_OBJCXX_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_OBJCXX_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p>If <b>OBJCXX</b> is not defined, the <b>CXX</b> &lt;#envvar:CXX&gt; environment variable will be checked instead.</p> <h3>OBJCXXFLAGS</h3>
<p>Added in version 3.16.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>Objective C++</b> (.mm) files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_OBJCXX_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>OBJCXX</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_OBJCXX_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_OBJCXX_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>RC</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>resource</b> files. Will only be used by CMake on the first configuration to determine <b>resource</b> compiler, after which the value for <b>RC</b> is stored in the cache as <b>CMAKE_RC_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_RC_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included; they can not be changed.</p>
<pre>$ export RC=&quot;custom-compiler --arg1 --arg2&quot;
</pre>
<h3>RCFLAGS</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Add default compilation flags to be used when compiling <b>RC</b> (resource) files.</p>
<p>CMake uses this environment variable value, in combination with its own builtin default flags for the toolchain, to initialize and store the <b>CMAKE_RC_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; cache entry. This occurs the first time a build tree is configured for language <b>RC</b>. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_RC_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; variable is already defined.</p>
<p>See also <b>CMAKE_RC_FLAGS_INIT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_INIT&gt;.</p> <h3>SWIFTC</h3>
<p>Added in version 3.15.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Preferred executable for compiling <b>Swift</b> language files. Will only be used by CMake on the first configuration to determine <b>Swift</b> compiler, after which the value for <b>SWIFTC</b> is stored in the cache as <b>CMAKE_Swift_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;. For any configuration run (including the first), the environment variable will be ignored if the <b>CMAKE_Swift_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined.</p>
<p><b>Note:</b></p> <p>Options that are required to make the compiler work correctly can be included; they can not be changed.</p>
<pre>$ export SWIFTC=&quot;custom-compiler --arg1 --arg2&quot;
</pre>
<h2>ENVIRONMENT VARIABLES FOR CTEST</h2> <h3>CTEST_INTERACTIVE_DEBUG_MODE</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Environment variable that will exist and be set to <b>1</b> when a test executed by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; is run in interactive mode.</p> <h3>CTEST_NO_TESTS_ACTION</h3>
<p>Added in version 3.26.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Environment variable that controls how <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; handles cases when there are no tests to run. Possible values are: <b>error</b>, <b>ignore</b>, empty or unset.</p>
<p>The <b>--no-tests=&lt;action&gt;</b> &lt;#cmdoption-ctest-no-tests&gt; option to <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; overrides this environment variable if both are given.</p> <h3>CTEST_OUTPUT_ON_FAILURE</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Boolean environment variable that controls if the output should be logged for failed tests. Set the value to <b>1</b>, <b>True</b>, or <b>ON</b> to enable output on failure. See <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; for more information on controlling output of failed tests.</p> <h3>CTEST_PARALLEL_LEVEL</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Specify the number of tests for CTest to run in parallel. For example, if <b>CTEST_PARALLEL_LEVEL</b> is set to 8, CTest will run up to 8 tests concurrently as if <b>ctest</b> were invoked with the <b>--parallel 8</b> &lt;#cmdoption-ctest-j&gt; option.</p>
<p>Changed in version 3.29: The value may be empty, or <b>0</b>, to let ctest use a default level of parallelism, or unbounded parallelism, respectively, as documented by the <b>ctest --parallel</b> &lt;#cmdoption-ctest-j&gt; option.</p>
<p>CTest will interpret a whitespace-only string as empty.</p>
<p>In CMake 3.28 and earlier, an empty or <b>0</b> value was equivalent to <b>1</b>.</p>

<p>See <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; for more information on parallel test execution.</p> <h3>CTEST_PROGRESS_OUTPUT</h3>
<p>Added in version 3.13.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Boolean environment variable that affects how <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; command output reports overall progress. When set to <b>1</b>, <b>TRUE</b>, <b>ON</b> or anything else that evaluates to boolean true, progress is reported by repeatedly updating the same line. This greatly reduces the overall verbosity, but is only supported when output is sent directly to a terminal. If the environment variable is not set or has a value that evaluates to false, output is reported normally with each test having its own start and end lines logged to the output.</p>
<p>The <b>--progress</b> &lt;#cmdoption-ctest-progress&gt; option to <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; overrides this environment variable if both are given.</p> <h3>CTEST_USE_INSTRUMENTATION</h3>
<p>Added in version 4.3.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Setting this environment variable to <b>1</b>, <b>True</b>, or <b>ON</b> enables <b>instrumentation</b> &lt;#manual:cmake-instrumentation(7)&gt; for CTest in Dashboard Client &lt;#dashboard-client&gt; mode.</p> <h3>CTEST_USE_LAUNCHERS_DEFAULT</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Initializes the <b>CTEST_USE_LAUNCHERS</b> &lt;#variable:CTEST_USE_LAUNCHERS&gt; variable if not already defined.</p> <h3>CTEST_USE_VERBOSE_INSTRUMENTATION</h3>
<p>Added in version 4.3.</p>

<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Setting this environment variable to <b>1</b>, <b>True</b>, or <b>ON</b> causes CTest to report the full command line (including arguments) to CDash for each instrumented command. By default, CTest truncates the command line at the first space.</p>
<p>See also <b>CTEST_USE_INSTRUMENTATION</b> &lt;#envvar:CTEST_USE_INSTRUMENTATION&gt;</p> <h3>DASHBOARD_TEST_FROM_CTEST</h3>
<p>This is a CMake Environment Variable &lt;#cmake-language-environment-variables&gt;. Its initial value is taken from the calling process environment.</p>
<p>Environment variable that will exist when a test executed by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; is run in non-interactive mode. The value will be equal to <b>CMAKE_VERSION</b> &lt;#variable:CMAKE_VERSION&gt;.</p> <h2>ENVIRONMENT VARIABLES FOR THE CMAKE CURSES INTERFACE</h2> <h3>CCMAKE_COLORS</h3>
<p>Added in version 3.18.</p>

<p>Determines what colors are used by the CMake curses interface, when run on a terminal that supports colors. The syntax follows the same conventions as <b>LS_COLORS</b>; that is, a list of key/value pairs separated by <b>:</b>.</p>
<p>Keys are a single letter corresponding to a CMake cache variable type:</p> <ul> <li><b>s</b>: A <b>STRING</b>.</li> <li><b>p</b>: A <b>FILEPATH</b>.</li> <li><b>c</b>: A value which has an associated list of choices.</li> <li><b>y</b>: A <b>BOOL</b> which has a true-like value (e.g. <b>ON</b>, <b>YES</b>).</li> <li><b>n</b>: A <b>BOOL</b> which has a false-like value (e.g. <b>OFF</b>, <b>NO</b>).</li>
</ul><p>Values are an integer number that specifies what color to use. <b>0</b> is black (you probably don't want to use that). Others are determined by your terminal's color support. Most (color) terminals will support at least 8 or 16 colors. Some will support up to 256 colors. The colors will likely match this chart &lt;https://upload.wikimedia.org/wikipedia/commons/1/15/Xterm_256color_chart.svg&gt;, although the first 16 colors may match the original CGA color palette &lt;https://en.wikipedia.org/wiki/Color_Graphics_Adapter#Color_palette&gt;. (Many modern terminal emulators also allow their color palette, at least for the first 16 colors, to be configured by the user.)</p>
<p>Note that fairly minimal checking is done for bad colors (although a value higher than what curses believes your terminal supports will be silently ignored) or bad syntax.</p>
<p>For example:</p> 
<pre>CCMAKE_COLORS='s=39:p=220:c=207:n=196:y=46'
</pre>
<h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
