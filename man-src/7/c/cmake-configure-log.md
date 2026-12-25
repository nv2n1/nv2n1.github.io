---
title: "cmake-configure-log(7)"
name: "cmake-configure-log"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-configure-log/"
description: "cmake-configure-log – CMake Configure Log"
---

<p>cmake-configure-log – CMake Configure Log</p>
<p>Added in version 3.26.</p>
 <h2>INTRODUCTION</h2>
<p>CMake writes a running log, known as the <i>configure log</i>, of certain events that occur during the Configure step. The configure log does <i>not</i> contain a log of all output, errors, or messages printed while configuring a project. It is a log of detailed information about specific events, such as toolchain inspection by <b>try_compile()</b> &lt;#command:try_compile&gt;, meant for use in debugging the configuration of a build tree.</p>
<p>For human use, this version of CMake writes the configure log to the file:</p> 
<pre>${CMAKE_BINARY_DIR}/CMakeFiles/CMakeConfigureLog.yaml
</pre>
<p>However, the <i>location and name of the log file may change</i> in future versions of CMake. Tools that read the configure log should get its location using a configureLog &lt;#file-api-configurelog&gt; query to the <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt;. See the Log Versioning section below for details.</p> <h2>LOG STRUCTURE</h2>
<p>The configure log is designed to be both machine- and human-readable.</p>
<p>The log file is a YAML document stream containing zero or more YAML documents separated by document markers. Each document begins with a <b>---</b> document marker line, contains a single YAML mapping that logs events from one CMake &quot;configure&quot; step, and, if the configure step finished normally, ends with a <b>...</b> document marker line:</p> 
<pre>---
events:
  -
    kind: &quot;try_compile-v1&quot;
    # (other fields omitted)
  -
    kind: &quot;try_compile-v1&quot;
    # (other fields omitted)
...
</pre>
<p>A new document is appended to the log every time CMake configures the build tree and logs new events.</p>
<p>The keys of each document root mapping are:</p> <dl> 
<dt><b><b>events</b></b></dt> 
<dd>A YAML block sequence of nodes corresponding to events logged during one CMake &quot;configure&quot; step. Each event is a YAML node containing one of the Event Kinds documented below.</dd>
</dl><h3>Log Versioning</h3>
<p>Each of the Event Kinds is versioned independently. The set of keys an event's log entry provides is specific to its major version. When an event is logged, the latest version of its event kind that is known to the running version of CMake is always written to the log.</p>
<p>Tools reading the configure log must ignore event kinds and versions they do not understand:</p> <ul> <li>A future version of CMake may introduce a new event kind or version.</li> <li>If an existing build tree is re-configured with a different version of CMake, the log may contain different versions of the same event kind.</li> <li>If <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; queries request one or more configureLog &lt;#file-api-configurelog&gt; object versions, the log may contain multiple entries for the same event, each with a different version of its event kind.</li>
</ul><p>IDEs should write a <b><a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt; query requesting a specific configureLog &lt;#file-api-configurelog&gt; object version, before running CMake, and then read the configure log only as described by the file-api reply.</p> <h3>Text Block Encoding</h3>
<p>In order to make the log human-readable, text blocks are always represented using YAML literal block scalars (<b>|</b>). Since literal block scalars do not support escaping, backslashes and non-printable characters are encoded at the application layer:</p> <ul> <li><b>\\</b> encodes a backslash.</li> <li><b>\xXX</b> encodes a byte using two hexadecimal digits, <b>XX</b>.</li>
</ul><h2>EVENT KINDS</h2>
<p>Every event kind is represented by a YAML mapping of the form:</p> 
<pre>kind: &quot;&lt;kind&gt;-v&lt;major&gt;&quot;
backtrace:
  - &quot;&lt;file&gt;:&lt;line&gt; (&lt;function&gt;)&quot;
checks:
  - &quot;Checking for something&quot;
#...event-specific keys...
</pre>
<p>The keys common to all events are:</p> <dl> 
<dt><b><b>kind</b></b></dt> 
<dd>A string identifying the event kind and major version.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>A YAML block sequence reporting the call stack of CMake source locations at which the event occurred, from most-recent to least-recent. Each node is a string specifying one location formatted as <b>&lt;file&gt;:&lt;line&gt; (&lt;function&gt;)</b>.</dd> 
<dt><b><b>checks</b></b></dt> 
<dd>An optional key that is present when the event occurred with at least one pending <b>message(CHECK_START)</b> &lt;#command:message&gt;. Its value is a YAML block sequence reporting the stack of pending checks, from most-recent to least-recent. Each node is a string containing a pending check message.</dd>
</dl><p>Additional mapping keys are specific to each (versioned) event kind, described below.</p> <h3>Event Kind <b>message</b></h3>
<p>The <b>message(CONFIGURE_LOG)</b> &lt;#command:message&gt; command logs <b>message</b> events.</p>
<p>There is only one <b>message</b> event major version, version 1.</p> <h3><b>message-v1</b> Event</h3>
<p>A <b>message-v1</b> event is a YAML mapping:</p> 
<pre>kind: &quot;message-v1&quot;
backtrace:
  - &quot;CMakeLists.txt:123 (message)&quot;
checks:
  - &quot;Checking for something&quot;
message: |
  # ...
</pre>
<p>The keys specific to <b>message-v1</b> mappings are:</p> <dl> 
<dt><b><b>message</b></b></dt> 
<dd>A YAML literal block scalar containing the message text, represented using our Text Block Encoding.</dd>
</dl><h3>Event Kind <b>try_compile</b></h3>
<p>The <b>try_compile()</b> &lt;#command:try_compile&gt; command logs <b>try_compile</b> events.</p>
<p>There is only one <b>try_compile</b> event major version, version 1.</p> <h3><b>try_compile-v1</b> Event</h3>
<p>A <b>try_compile-v1</b> event is a YAML mapping:</p> 
<pre>kind: &quot;try_compile-v1&quot;
backtrace:
  - &quot;CMakeLists.txt:123 (try_compile)&quot;
checks:
  - &quot;Checking for something&quot;
description: &quot;Explicit LOG_DESCRIPTION&quot;
directories:
  source: &quot;/path/to/.../TryCompile-01234&quot;
  binary: &quot;/path/to/.../TryCompile-01234&quot;
cmakeVariables:
  SOME_VARIABLE: &quot;Some Value&quot;
buildResult:
  variable: &quot;COMPILE_RESULT&quot;
  cached: true
  stdout: |
    # ...
  exitCode: 0
</pre>
<p>The keys specific to <b>try_compile-v1</b> mappings are:</p> <dl> 
<dt><b><b>description</b></b></dt> 
<dd>An optional key that is present when the <b>LOG_DESCRIPTION &lt;text&gt;</b> option was used. Its value is a string containing the description <b>&lt;text&gt;</b>.</dd> 
<dt><b><b>directories</b></b></dt> 
<dd>A mapping describing the directories associated with the compilation attempt. It has the following keys:</dd>
</dl> <dl> 
<dt><b><b>source</b></b></dt> 
<dd>String specifying the source directory of the <b>try_compile()</b> &lt;#command:try_compile&gt; project.</dd> 
<dt><b><b>binary</b></b></dt> 
<dd>String specifying the binary directory of the <b>try_compile()</b> &lt;#command:try_compile&gt; project. For non-project invocations, this is often the same as the source directory.</dd>
</dl>
<dl> 
<dt><b><b>cmakeVariables</b></b></dt> 
<dd>An optional key that is present when CMake propagates variables into the test project, either automatically or due to the <b>CMAKE_TRY_COMPILE_PLATFORM_VARIABLES</b> &lt;#variable:CMAKE_TRY_COMPILE_PLATFORM_VARIABLES&gt; variable. Its value is a mapping from variable names to their values.</dd> 
<dt><b><b>buildResult</b></b></dt> 
<dd>A mapping describing the result of compiling the test code. It has the following keys:</dd>
</dl> <dl> 
<dt><b><b>variable</b></b></dt> 
<dd>A string specifying the name of the CMake variable storing the result of trying to build the test project.</dd> 
<dt><b><b>cached</b></b></dt> 
<dd>A boolean indicating whether the above result <b>variable</b> is stored in the CMake cache.</dd> 
<dt><b><b>stdout</b></b></dt> 
<dd>A YAML literal block scalar containing the output from building the test project, represented using our Text Block Encoding. This contains build output from both stdout and stderr.</dd> 
<dt><b><b>exitCode</b></b></dt> 
<dd>An integer specifying the build tool exit code from trying to build the test project.</dd>
</dl>
<h3>Event Kind <b>try_run</b></h3>
<p>The <b>try_run()</b> &lt;#command:try_run&gt; command logs <b>try_run</b> events.</p>
<p>There is only one <b>try_run</b> event major version, version 1.</p> <h3><b>try_run-v1</b> Event</h3>
<p>A <b>try_run-v1</b> event is a YAML mapping:</p> 
<pre>kind: &quot;try_run-v1&quot;
backtrace:
  - &quot;CMakeLists.txt:456 (try_run)&quot;
checks:
  - &quot;Checking for something&quot;
description: &quot;Explicit LOG_DESCRIPTION&quot;
directories:
  source: &quot;/path/to/.../TryCompile-56789&quot;
  binary: &quot;/path/to/.../TryCompile-56789&quot;
buildResult:
  variable: &quot;COMPILE_RESULT&quot;
  cached: true
  stdout: |
    # ...
  exitCode: 0
runResult:
  variable: &quot;RUN_RESULT&quot;
  cached: true
  stdout: |
    # ...
  stderr: |
    # ...
  exitCode: 0
</pre>
<p>The keys specific to <b>try_run-v1</b> mappings include those documented by the try_compile-v1 event, plus:</p> <dl> 
<dt><b><b>runResult</b></b></dt> 
<dd>A mapping describing the result of running the test code. It has the following keys:</dd>
</dl> <dl> 
<dt><b><b>variable</b></b></dt> 
<dd>A string specifying the name of the CMake variable storing the result of trying to run the test executable.</dd> 
<dt><b><b>cached</b></b></dt> 
<dd>A boolean indicating whether the above result <b>variable</b> is stored in the CMake cache.</dd> 
<dt><b><b>stdout</b></b></dt> 
<dd>An optional key that is present when the test project built successfully. Its value is a YAML literal block scalar containing output from running the test executable, represented using our Text Block Encoding. <p>If <b>RUN_OUTPUT_VARIABLE</b> was used, stdout and stderr are captured together, so this will contain both. Otherwise, this will contain only the stdout output.</p> </dd> 
<dt><b><b>stderr</b></b></dt> 
<dd>An optional key that is present when the test project built successfully and the <b>RUN_OUTPUT_VARIABLE</b> option was not used. Its value is a YAML literal block scalar containing output from running the test executable, represented using our Text Block Encoding. <p>If <b>RUN_OUTPUT_VARIABLE</b> was used, stdout and stderr are captured together in the <b>stdout</b> key, and this key will not be present. Otherwise, this will contain the stderr output.</p> </dd> 
<dt><b><b>exitCode</b></b></dt> 
<dd>An optional key that is present when the test project built successfully. Its value is an integer specifying the exit code, or a string containing an error message, from trying to run the test executable.</dd>
</dl>
<h3>Event Kind <b>find</b></h3>
<p>The <b>find_file()</b> &lt;#command:find_file&gt;, <b>find_path()</b> &lt;#command:find_path&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, and <b>find_program()</b> &lt;#command:find_program&gt; commands log <b>find</b> events.</p>
<p>There is only one <b>find</b> event major version, version 1.</p> <h3><b>find-v1</b> Event</h3>
<p>Added in version 4.1.</p>

<p>A <b>find-v1</b> event is a YAML mapping:</p> 
<pre>kind: &quot;find-v1&quot;
backtrace:
  - &quot;CMakeLists.txt:456 (find_program)&quot;
mode: &quot;program&quot;
variable: &quot;PROGRAM_PATH&quot;
description: &quot;Docstring for variable&quot;
settings:
  SearchFramework: &quot;NEVER&quot;
  SearchAppBundle: &quot;NEVER&quot;
  CMAKE_FIND_USE_CMAKE_PATH: true
  CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH: true
  CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH: true
  CMAKE_FIND_USE_CMAKE_SYSTEM_PATH: true
  CMAKE_FIND_USE_INSTALL_PREFIX: true
names:
  - &quot;name1&quot;
  - &quot;name2&quot;
candidate_directories:
  - &quot;/path/to/search&quot;
  - &quot;/other/path/to/search&quot;
  - &quot;/path/to/found&quot;
  - &quot;/further/path/to/search&quot;
searched_directories:
  - &quot;/path/to/search&quot;
  - &quot;/other/path/to/search&quot;
found: &quot;/path/to/found/program&quot;
</pre>
<p>The keys specific to <b>find-v1</b> mappings are:</p> <dl> 
<dt><b><b>mode</b></b></dt> 
<dd>A string describing the command using the search performed. One of <b>file</b>, <b>path</b>, <b>program</b>, or <b>library</b>.</dd> 
<dt><b><b>variable</b></b></dt> 
<dd>The variable to which the search stored its result.</dd> 
<dt><b><b>description</b></b></dt> 
<dd>The documentation string of the variable.</dd> 
<dt><b><b>settings</b></b></dt> 
<dd>Search settings active for the search.</dd>
</dl> <dl> 
<dt><b><b>SearchFramework</b></b></dt> 
<dd>A string describing how framework search is performed. One of <b>FIRST</b>, <b>LAST</b>, <b>ONLY</b>, or <b>NEVER</b>. See <b>CMAKE_FIND_FRAMEWORK</b> &lt;#variable:CMAKE_FIND_FRAMEWORK&gt;.</dd> 
<dt><b><b>SearchAppBundle</b></b></dt> 
<dd>A string describing how application bundle search is performed. One of <b>FIRST</b>, <b>LAST</b>, <b>ONLY</b>, or <b>NEVER</b>. See <b>CMAKE_FIND_APPBUNDLE</b> &lt;#variable:CMAKE_FIND_APPBUNDLE&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_CMAKE_PATH</b></b></dt> 
<dd>A boolean indicating whether or not CMake-specific cache variables are used when searching. See <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b></b></dt> 
<dd>A boolean indicating whether or not CMake-specific environment variables are used when searching. See <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b></b></dt> 
<dd>A boolean indicating whether or not platform-specific environment variables are used when searching. See <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b></b></dt> 
<dd>A boolean indicating whether or not platform-specific CMake variables are used when searching. See <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_INSTALL_PREFIX</b></b></dt> 
<dd>A boolean indicating whether or not the install prefix is used when searching. See <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;.</dd>
</dl>
<dl> 
<dt><b><b>names</b></b></dt> 
<dd>The names to look for the queries.</dd> 
<dt><b><b>candidate_directories</b></b></dt> 
<dd>Candidate directories, in order, to look in during the search.</dd> 
<dt><b><b>searched_directories</b></b></dt> 
<dd>Directories, in order, looked at during the search process.</dd> 
<dt><b><b>found</b></b></dt> 
<dd>Either a string representing the found value or <b>false</b> if it was not found.</dd> 
<dt><b><b>search_context</b></b></dt> 
<dd>A mapping of variable names to search paths specified by them (either a string or an array of strings depending on the variable). Environment variables are wrapped with <b>ENV{</b> and <b>}</b>, otherwise CMake variables are used. Only variables with any paths specified are used.</dd>
</dl> <dl> 
<dt><b><b>package_stack</b></b></dt> 
<dd>An array of objects with paths which come from the stack of paths made available by <b>find_package()</b> &lt;#command:find_package&gt; calls.</dd>
</dl> <dl> 
<dt><b><b>package_paths</b></b></dt> 
<dd>The paths made available by <b>find_package()</b> &lt;#command:find_package&gt; commands in the call stack.</dd>
</dl>
<h3>Event Kind <b>find_package</b></h3>
<p>Added in version 4.1.</p>

<p>The <b>find_package()</b> &lt;#command:find_package&gt; command logs <b>find_package</b> events.</p>
<p>There is only one <b>find_package</b> event major version, version 1.</p> <h3><b>find_package-v1</b> Event</h3>
<p>A <b>find_package-v1</b> event is a YAML mapping:</p> 
<pre>kind: &quot;find_package-v1&quot;
backtrace:
  - &quot;CMakeLists.txt:456 (find_program)&quot;
name: &quot;PackageName&quot;
components:
  -
    name: &quot;Component&quot;
    required: true
    found: true
configs:
  -
    filename: PackageNameConfig.cmake
    kind: &quot;cmake&quot;
  -
    filename: packagename-config.cmake
    kind: &quot;cmake&quot;
version_request:
  version: &quot;1.0&quot;
  version_complete: &quot;1.0...1.5&quot;
  min: &quot;INCLUDE&quot;
  max: &quot;INCLUDE&quot;
  exact: false
settings:
  required: &quot;optional&quot;
  quiet: false
  global: false
  policy_scope: true
  bypass_provider: false
  hints:
    - &quot;/hint/path&quot;
  names:
    - &quot;name1&quot;
    - &quot;name2&quot;
  search_paths:
    - &quot;/search/path&quot;
  path_suffixes:
    - &quot;&quot;
    - &quot;suffix&quot;
  registry_view: &quot;HOST&quot;
  paths:
    CMAKE_FIND_USE_CMAKE_PATH: true
    CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH: true
    CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH: true
    CMAKE_FIND_USE_CMAKE_SYSTEM_PATH: true
    CMAKE_FIND_USE_INSTALL_PREFIX: true
    CMAKE_FIND_USE_PACKAGE_ROOT_PATH: true
    CMAKE_FIND_USE_CMAKE_PACKAGE_REGISTRY: true
    CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY: true
    CMAKE_FIND_ROOT_PATH_MODE: &quot;BOTH&quot;
  candidates:
    -
      path: &quot;/path/to/config/PackageName/PackageNameConfig.cmake&quot;
      mode: &quot;config&quot;
      reason: &quot;insufficient_version&quot;
    -
      path: &quot;/path/to/config/PackageName/packagename-config.cmake&quot;
      mode: &quot;config&quot;
      reason: &quot;no_exist&quot;
  found:
    path: &quot;/path/to/config/PackageName-2.5/PackageNameConfig.cmake&quot;
    mode: &quot;config&quot;
    version: &quot;2.5&quot;
</pre>
<p>The keys specific to <b>find_package-v1</b> mappings are:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>The name of the requested package.</dd> 
<dt><b><b>components</b></b></dt> 
<dd>If present, an array of objects containing the fields:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>The name of the component.</dd> 
<dt><b><b>required</b></b></dt> 
<dd>A boolean indicating whether the component is required or optional.</dd> 
<dt><b><b>found</b></b></dt> 
<dd>A boolean indicating whether the component was found or not.</dd>
</dl>
<dl> 
<dt><b><b>configs</b></b></dt> 
<dd>If present, an array of objects indicating the configuration files to search for.</dd>
</dl> <dl> 
<dt><b><b>filename</b></b></dt> 
<dd>The filename of the configuration file.</dd> 
<dt><b><b>kind</b></b></dt> 
<dd>The kind of file. Either <b>cmake</b> or <b>cps</b>.</dd>
</dl>
<dl> 
<dt><b><b>version_request</b></b></dt> 
<dd>An object indicating the version constraints on the search.</dd>
</dl> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>The minimum version required.</dd> 
<dt><b><b>version_complete</b></b></dt> 
<dd>The user-provided version range.</dd> 
<dt><b><b>min</b></b></dt> 
<dd>Whether to <b>INCLUDE</b> or <b>EXCLUDE</b> the lower bound on the version range.</dd> 
<dt><b><b>max</b></b></dt> 
<dd>Whether to <b>INCLUDE</b> or <b>EXCLUDE</b> the upper bound on the version range.</dd> 
<dt><b><b>exact</b></b></dt> 
<dd>A boolean indicating whether an <b>EXACT</b> version match was requested.</dd>
</dl>
<dl> 
<dt><b><b>settings</b></b></dt> 
<dd>Search settings active for the search.</dd>
</dl> <dl> 
<dt><b><b>required</b></b></dt> 
<dd>The requirement request of the search. One of <b>optional</b>, <b>optional_explicit</b>, <b>required_explicit</b>, <b>required_from_package_variable</b>, or <b>required_from_find_variable</b>.</dd> 
<dt><b><b>quiet</b></b></dt> 
<dd>A boolean indicating whether the search is <b>QUIET</b> or not.</dd> 
<dt><b><b>global</b></b></dt> 
<dd>A boolean indicating whether the <b>GLOBAL</b> keyword has been provided or not.</dd> 
<dt><b><b>policy_scope</b></b></dt> 
<dd>A boolean indicating whether the <b>NO_POLICY_SCOPE</b> keyword has been provided or not.</dd> 
<dt><b><b>bypass_provider</b></b></dt> 
<dd>A boolean indicating whether the <b>BYPASS_PROVIDER</b> keyword has been provided or not.</dd> 
<dt><b><b>hints</b></b></dt> 
<dd>An array of paths provided as <b>HINTS</b>.</dd> 
<dt><b><b>names</b></b></dt> 
<dd>An array of package names to use when searching, provided by <b>NAMES</b>.</dd> 
<dt><b><b>search_paths</b></b></dt> 
<dd>An array of paths to search, provided by <b>PATHS</b>.</dd> 
<dt><b><b>path_suffixes</b></b></dt> 
<dd>An array of suffixes to use when searching, provided by <b>PATH_SUFFIXES</b>.</dd> 
<dt><b><b>registry_view</b></b></dt> 
<dd>The <b>REGISTRY_VIEW</b> requested for the search.</dd> 
<dt><b><b>paths</b></b></dt> 
<dd>Path settings active for the search.</dd>
</dl> <dl> 
<dt><b><b>CMAKE_FIND_USE_CMAKE_PATH</b></b></dt> 
<dd>A boolean indicating whether or not CMake-specific cache variables are used when searching. See <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b></b></dt> 
<dd>A boolean indicating whether or not CMake-specific environment variables are used when searching. See <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b></b></dt> 
<dd>A boolean indicating whether or not platform-specific environment variables are used when searching. See <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b></b></dt> 
<dd>A boolean indicating whether or not platform-specific CMake variables are used when searching. See <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_INSTALL_PREFIX</b></b></dt> 
<dd>A boolean indicating whether or not the install prefix is used when searching. See <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_CMAKE_PACKAGE_REGISTRY</b></b></dt> 
<dd>A boolean indicating whether or not to search the CMake package registry for the package. See <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt;.</dd> 
<dt><b><b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b></b></dt> 
<dd>A boolean indicating whether or not to search the system CMake package registry for the package. See <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt;.</dd> 
<dt><b><b>CMAKE_FIND_ROOT_PATH_MODE</b></b></dt> 
<dd>A string indicating the root path mode in effect as selected by the <b>CMAKE_FIND_ROOT_PATH_BOTH</b>, <b>ONLY_CMAKE_FIND_ROOT_PATH</b>, and <b>NO_CMAKE_FIND_ROOT_PATH</b> arguments.</dd>
</dl>
<dl> 
<dt><b><b>candidates</b></b></dt> 
<dd>An array of rejected candidate paths. Each element contains the following keys:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>The path to the considered file. In the case of a dependency provider, the value is in the form of <b>dependency_provider::&lt;COMMAND_NAME&gt;</b>.</dd> 
<dt><b><b>mode</b></b></dt> 
<dd>The mode which found the file. One of <b>module</b>, <b>cps</b>, <b>cmake</b>, or <b>provider</b>.</dd> 
<dt><b><b>reason</b></b></dt> 
<dd>The reason the path was rejected. One of <b>insufficient_version</b>, <b>no_exist</b>, <b>ignored</b>, <b>no_config_file</b>, or <b>not_found</b>.</dd> 
<dt><b><b>message</b></b></dt> 
<dd>If present, a string describing why the package is considered as not found.</dd>
</dl>
<dl> 
<dt><b><b>found</b></b></dt> 
<dd>If the package has been found, information on the found file. If it is not found, this is <b>null</b>. Keys available:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>The path to the module or configuration that found the package. In the case of a dependency provider, the value is in the form of <b>dependency_provider::&lt;COMMAND_NAME&gt;</b>.</dd> 
<dt><b><b>mode</b></b></dt> 
<dd>The mode that considered the path. One of <b>module</b>, <b>cps</b>, <b>cmake</b>, or <b>provider</b>.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>The reported version of the package.</dd>
</dl>
<dl> 
<dt><b><b>search_context</b></b></dt> 
<dd>A mapping of variable names to search paths specified by them (either a string or an array of strings depending on the variable). Environment variables are wrapped with <b>ENV{</b> and <b>}</b>, otherwise CMake variables are used. Only variables with any paths specified are used.</dd>
</dl> <dl> 
<dt><b><b>package_stack</b></b></dt> 
<dd>An array of objects with paths which come from the stack of paths made available by <b>find_package()</b> &lt;#command:find_package&gt; calls.</dd>
</dl> <dl> 
<dt><b><b>package_paths</b></b></dt> 
<dd>The paths made available by <b>find_package()</b> &lt;#command:find_package&gt; commands in the call stack.</dd>
</dl>
<h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
