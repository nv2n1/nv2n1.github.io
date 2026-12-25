---
title: "cmake-presets(7)"
name: "cmake-presets"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-presets/"
description: "cmake-presets – CMakePresets.json"
---

<p>cmake-presets – CMakePresets.json</p> <h2>INTRODUCTION</h2>
<p>Added in version 3.19.</p>

<p>One problem that CMake users often face is sharing settings with other people for common ways to configure a project. This may be done to support CI builds, or for users who frequently use the same build. CMake supports two main files, <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b>, that allow users to specify common configure options and share them with others. CMake also supports files included with the <b>include</b> field.</p>
<p><b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> live in the project's root directory. They both have exactly the same format, and both are optional (though at least one must be present if <b>--preset</b> &lt;#cmdoption-cmake-preset&gt; is specified). <b>CMakePresets.json</b> is meant to specify project-wide build details, while <b>CMakeUserPresets.json</b> is meant for developers to specify their own local build details.</p>
<p><b>CMakePresets.json</b> may be checked into a version control system, and <b>CMakeUserPresets.json</b> should NOT be checked in. For example, if a project is using Git, <b>CMakePresets.json</b> may be tracked, and <b>CMakeUserPresets.json</b> should be added to the <b>.gitignore</b>.</p> <h2>FORMAT</h2>
<p>The files are a JSON document with an object as the root:</p> 
<pre>{
  &quot;version&quot;: 10,
  &quot;cmakeMinimumRequired&quot;: {
    &quot;major&quot;: 3,
    &quot;minor&quot;: 23,
    &quot;patch&quot;: 0
  },
  &quot;$comment&quot;: &quot;An example CMakePresets.json file&quot;,
  &quot;include&quot;: [
    &quot;otherThings.json&quot;,
    &quot;moreThings.json&quot;
  ],
  &quot;configurePresets&quot;: [
    {
      &quot;$comment&quot;: [
        &quot;This is a comment row.&quot;,
        &quot;This is another comment,&quot;,
        &quot;just because we can do it&quot;
      ],
      &quot;name&quot;: &quot;default&quot;,
      &quot;displayName&quot;: &quot;Default Config&quot;,
      &quot;description&quot;: &quot;Default build using Ninja generator&quot;,
      &quot;generator&quot;: &quot;Ninja&quot;,
      &quot;binaryDir&quot;: &quot;${sourceDir}/build/default&quot;,
      &quot;cacheVariables&quot;: {
        &quot;FIRST_CACHE_VARIABLE&quot;: {
          &quot;type&quot;: &quot;BOOL&quot;,
          &quot;value&quot;: &quot;OFF&quot;
        },
        &quot;SECOND_CACHE_VARIABLE&quot;: &quot;ON&quot;
      },
      &quot;environment&quot;: {
        &quot;MY_ENVIRONMENT_VARIABLE&quot;: &quot;Test&quot;,
        &quot;PATH&quot;: &quot;$env{HOME}/ninja/bin:$penv{PATH}&quot;
      },
      &quot;vendor&quot;: {
        &quot;example.com/ExampleIDE/1.0&quot;: {
          &quot;autoFormat&quot;: true
        }
      }
    },
    {
      &quot;name&quot;: &quot;ninja-multi&quot;,
      &quot;inherits&quot;: &quot;default&quot;,
      &quot;displayName&quot;: &quot;Ninja Multi-Config&quot;,
      &quot;description&quot;: &quot;Default build using Ninja Multi-Config generator&quot;,
      &quot;generator&quot;: &quot;Ninja Multi-Config&quot;
    },
    {
      &quot;name&quot;: &quot;windows-only&quot;,
      &quot;inherits&quot;: &quot;default&quot;,
      &quot;displayName&quot;: &quot;Windows-only configuration&quot;,
      &quot;description&quot;: &quot;This build is only available on Windows&quot;,
      &quot;condition&quot;: {
        &quot;type&quot;: &quot;equals&quot;,
        &quot;lhs&quot;: &quot;${hostSystemName}&quot;,
        &quot;rhs&quot;: &quot;Windows&quot;
      }
    }
  ],
  &quot;buildPresets&quot;: [
    {
      &quot;name&quot;: &quot;default&quot;,
      &quot;configurePreset&quot;: &quot;default&quot;
    }
  ],
  &quot;testPresets&quot;: [
    {
      &quot;name&quot;: &quot;default&quot;,
      &quot;configurePreset&quot;: &quot;default&quot;,
      &quot;output&quot;: {&quot;outputOnFailure&quot;: true},
      &quot;execution&quot;: {&quot;noTestsAction&quot;: &quot;error&quot;, &quot;stopOnFailure&quot;: true}
    }
  ],
  &quot;packagePresets&quot;: [
    {
      &quot;name&quot;: &quot;default&quot;,
      &quot;configurePreset&quot;: &quot;default&quot;,
      &quot;generators&quot;: [
        &quot;TGZ&quot;
      ]
    }
  ],
  &quot;workflowPresets&quot;: [
    {
      &quot;name&quot;: &quot;default&quot;,
      &quot;steps&quot;: [
        {
          &quot;type&quot;: &quot;configure&quot;,
          &quot;name&quot;: &quot;default&quot;
        },
        {
          &quot;type&quot;: &quot;build&quot;,
          &quot;name&quot;: &quot;default&quot;
        },
        {
          &quot;type&quot;: &quot;test&quot;,
          &quot;name&quot;: &quot;default&quot;
        },
        {
          &quot;type&quot;: &quot;package&quot;,
          &quot;name&quot;: &quot;default&quot;
        }
      ]
    }
  ],
  &quot;vendor&quot;: {
    &quot;example.com/ExampleIDE/1.0&quot;: {
      &quot;autoFormat&quot;: false
    }
  }
}
</pre>
<p>Preset files specifying version <b>10</b> or above may include comments using the key <b>$comment</b> at any level within the JSON object to provide documentation.</p>
<p>The root object recognizes the following fields:</p> <dl> 
<dt><b><b>$schema</b></b></dt> 
<dd>An optional string that provides a URI to the JSON schema that describes the structure of this JSON document. This field is used for validation and autocompletion in editors that support JSON schema. It doesn't affect the behavior of the document itself. If this field is not specified, the JSON document will still be valid, but tools that use JSON schema for validation and autocompletion may not function correctly.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>A required integer representing the version of the JSON schema. See Versions for discussion of the supported versions and the corresponding version of CMake in which they were added.</dd> 
<dt><b><b>cmakeMinimumRequired</b></b></dt> 
<dd>An optional object representing the minimum version of CMake needed to build this project. This object consists of the following fields:</dd>
</dl> <dl> 
<dt><b><b>major</b></b></dt> 
<dd>An optional integer representing the major version.</dd> 
<dt><b><b>minor</b></b></dt> 
<dd>An optional integer representing the minor version.</dd> 
<dt><b><b>patch</b></b></dt> 
<dd>An optional integer representing the patch version.</dd>
</dl>
<dl> 
<dt><b><b>include</b></b></dt> 
<dd>An optional array of strings representing files to include. If the filenames are not absolute, they are considered relative to the current file. This is allowed in preset files specifying version <b>4</b> or above. See Includes for discussion of the constraints on included files.</dd> 
<dt><b><b>vendor</b></b></dt> 
<dd>An optional map containing vendor-specific information. CMake does not interpret the contents of this field except to verify that it is a map if it does exist. However, the keys should be a vendor-specific domain name followed by a <b>/</b>-separated path. For example, the Example IDE 1.0 could use <b>example.com/ExampleIDE/1.0</b>. The value of each field can be anything desired by the vendor, though will typically be a map.</dd> 
<dt><b><b>configurePresets</b></b></dt> 
<dd>An optional array of Configure Preset objects. This is allowed in preset files specifying version <b>1</b> or above.</dd> 
<dt><b><b>buildPresets</b></b></dt> 
<dd>An optional array of Build Preset objects. This is allowed in preset files specifying version <b>2</b> or above.</dd> 
<dt><b><b>testPresets</b></b></dt> 
<dd>An optional array of Test Preset objects. This is allowed in preset files specifying version <b>2</b> or above.</dd> 
<dt><b><b>packagePresets</b></b></dt> 
<dd>An optional array of Package Preset objects. This is allowed in preset files specifying version <b>6</b> or above.</dd> 
<dt><b><b>workflowPresets</b></b></dt> 
<dd>An optional array of Workflow Preset objects. This is allowed in preset files specifying version <b>6</b> or above.</dd>
</dl><h3>Includes</h3>
<p><b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> can include other files with the <b>include</b> field in file version <b>4</b> and later. Files included by these files can also include other files. If <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> are both present, <b>CMakeUserPresets.json</b> implicitly includes <b>CMakePresets.json</b>, even with no <b>include</b> field, in all versions of the format.</p>
<p>If a preset file contains presets that inherit from presets in another file, the file must include the other file either directly or indirectly. Include cycles are not allowed among files. If <b>a.json</b> includes <b>b.json</b>, <b>b.json</b> cannot include <b>a.json</b>. However, a file may be included multiple times from the same file or from different files.</p>
<p>Files directly or indirectly included from <b>CMakePresets.json</b> should be guaranteed to be provided by the project. <b>CMakeUserPresets.json</b> may include files from anywhere.</p>
<p>Starting from version <b>7</b>, the <b>include</b> field supports macro expansion, but only <b>$penv{}</b> macro expansion. Starting from version <b>9</b>, other macro expansions are also available, except for <b>$env{}</b> and preset-specific macros, i.e., those derived from the fields inside a preset's definition like <b>presetName</b>.</p> <h3>Configure Preset</h3>
<p>Each entry of the <b>configurePresets</b> array is a JSON object that may contain the following fields:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A required string representing the machine-friendly name of the preset. This identifier is used in the <b>cmake --preset</b> &lt;#cmdoption-cmake-preset&gt; option. There must not be two configure presets in the union of <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> in the same directory with the same name. However, a configure preset may have the same name as a build, test, package, or workflow preset.</dd> 
<dt><b><b>hidden</b></b></dt> 
<dd>An optional boolean specifying whether or not a preset should be hidden. If a preset is hidden, it cannot be used in the <b>--preset</b> &lt;#cmdoption-cmake-preset&gt; argument, will not show up in the <b>CMake GUI</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt;, and does not have to have a valid <b>generator</b> or <b>binaryDir</b>, even from inheritance. <b>hidden</b> presets are intended to be used as a base for other presets to inherit via the <b>inherits</b> field.</dd> 
<dt><b><b>inherits</b></b></dt> 
<dd>An optional array of strings representing the names of presets to inherit from. This field can also be a string, which is equivalent to an array containing one string. <p>The preset will inherit all of the fields from the <b>inherits</b> presets by default (except <b>name</b>, <b>hidden</b>, <b>inherits</b>, <b>description</b>, and <b>displayName</b>), but can override them as desired. If multiple <b>inherits</b> presets provide conflicting values for the same field, the earlier preset in the <b>inherits</b> array will be preferred.</p> <p>A preset can only inherit from another preset that is defined in the same file or in one of the files it includes (directly or indirectly). Presets in <b>CMakePresets.json</b> may not inherit from presets in <b>CMakeUserPresets.json</b>.</p> </dd> 
<dt><b><b>condition</b></b></dt> 
<dd>An optional Condition object. This is allowed in preset files specifying version <b>3</b> or above.</dd> 
<dt><b><b>vendor</b></b></dt> 
<dd>An optional map containing vendor-specific information. CMake does not interpret the contents of this field except to verify that it is a map if it does exist. However, it should follow the same conventions as the root-level <b>vendor</b> field. If vendors use their own per-preset <b>vendor</b> field, they should implement inheritance in a sensible manner when appropriate.</dd> 
<dt><b><b>displayName</b></b></dt> 
<dd>An optional string with a human-friendly name of the preset.</dd> 
<dt><b><b>description</b></b></dt> 
<dd>An optional string with a human-friendly description of the preset.</dd>
</dl><dl> 
<dt><b><b>generator</b></b></dt> 
<dd>An optional string representing the <b>generator</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt; to use for the preset. If <b>generator</b> is not specified, it must be inherited from the <b>inherits</b> preset (unless this preset is <b>hidden</b>). In version <b>3</b> or above, this field may be omitted to fall back to regular generator discovery procedure. <p>Note that for Visual Studio Generators &lt;#visual-studio-generators&gt;, unlike in the command line <b>-G</b> &lt;#cmdoption-cmake-G&gt; argument, you cannot include the platform name in the generator name. Use the <b>architecture</b> field instead.</p> </dd> 
<dt><b><b>architecture</b>, <b>toolset</b></b></dt> 
<dd>Optional fields representing the platform and toolset, respectively, for <b>generators</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt; that support them. <p>See <b>cmake -A</b> &lt;#cmdoption-cmake-A&gt; option for possible values for <b>architecture</b> and <b>cmake -T</b> &lt;#cmdoption-cmake-T&gt; for <b>toolset</b>.</p> <p>Each may be either a string or an object with the following fields:</p> </dd>
</dl> <dl> 
<dt><b><b>value</b></b></dt> 
<dd>An optional string representing the value.</dd> 
<dt><b><b>strategy</b></b></dt> 
<dd>An optional string telling CMake how to handle the <b>architecture</b> or <b>toolset</b> field. Valid values are:</dd>
</dl> <dl> 
<dt><b><b>&quot;set&quot;</b></b></dt> 
<dd>Set the respective value. This will result in an error for generators that do not support the respective field.</dd> 
<dt><b><b>&quot;external&quot;</b></b></dt> 
<dd>Do not set the value, even if the generator supports it. This is useful if, for example, a preset uses the Ninja generator, and an IDE knows how to set up the Visual C++ environment from the <b>architecture</b> and <b>toolset</b> fields. In that case, CMake will ignore the field, but the IDE can use them to set up the environment before invoking CMake.</dd>
</dl>
<p>If no <b>strategy</b> field is given, or if the field uses the string form rather than the object form, the behavior is the same as <b>&quot;set&quot;</b>.</p>
<dl> 
<dt><b><b>toolchainFile</b></b></dt> 
<dd>An optional string representing the path to the toolchain file. This field supports macro expansion. If a relative path is specified, it is calculated relative to the build directory, and if not found, relative to the source directory. This field takes precedence over any <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; value. It is allowed in preset files specifying version <b>3</b> or above.</dd>
</dl><dl> 
<dt><b><b>graphviz</b></b></dt> 
<dd>An optional string representing the path to the graphviz input file, that will contain all the library and executable dependencies in the project. See the documentation for <b>cmake --graphviz</b> &lt;#cmdoption-cmake-graphviz&gt; for more details. <p>This field supports macro expansion. If a relative path is specified, it is calculated relative to the current working directory. It is allowed in preset files specifying version <b>10</b> or above.</p> </dd>
</dl><dl> 
<dt><b><b>binaryDir</b></b></dt> 
<dd>An optional string representing the path to the output binary directory. This field supports macro expansion. If a relative path is specified, it is calculated relative to the source directory. If <b>binaryDir</b> is not specified, it must be inherited from the <b>inherits</b> preset (unless this preset is <b>hidden</b>). In version <b>3</b> or above, this field may be omitted.</dd>
</dl><dl> 
<dt><b><b>installDir</b></b></dt> 
<dd>An optional string representing the path to the installation directory, which will be used as the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable. This field supports macro expansion. If a relative path is specified, it is calculated relative to the source directory. This is allowed in preset files specifying version <b>3</b> or above.</dd> 
<dt><b><b>cmakeExecutable</b></b></dt> 
<dd>An optional string representing the path to the CMake executable to use for this preset. This is reserved for use by IDEs, and is not used by CMake itself. IDEs that use this field should expand any macros in it.</dd> 
<dt><b><b>cacheVariables</b></b></dt> 
<dd>An optional map of cache variables. The key is the variable name (which may not be an empty string), and the value is either <b>null</b>, a boolean (which is equivalent to a value of <b>&quot;TRUE&quot;</b> or <b>&quot;FALSE&quot;</b> and a type of <b>BOOL</b>), a string representing the value of the variable (which supports macro expansion), or an object with the following fields:</dd>
</dl> <dl> 
<dt><b><b>type</b></b></dt> 
<dd>An optional string representing the type of the variable.</dd> 
<dt><b><b>value</b></b></dt> 
<dd>A required string or boolean representing the value of the variable. A boolean is equivalent to <b>&quot;TRUE&quot;</b> or <b>&quot;FALSE&quot;</b>. This field supports macro expansion.</dd>
</dl>
<p>Cache variables are inherited through the <b>inherits</b> field, and the preset's variables will be the union of its own <b>cacheVariables</b> and the <b>cacheVariables</b> from all its parents. If multiple presets in this union define the same variable, the standard rules of <b>inherits</b> are applied. Setting a variable to <b>null</b> causes it to not be set, even if a value was inherited from another preset.</p>
<dl> 
<dt><b><b>environment</b></b></dt> 
<dd>An optional map of environment variables. The key is the variable name (which may not be an empty string), and the value is either <b>null</b> or a string representing the value of the variable. Each variable is set regardless of whether or not a value was given to it by the process's environment. <p>This field supports macro expansion, and environment variables in this map may reference each other, and may be listed in any order, as long as such references do not cause a cycle (for example, if <b>ENV_1</b> is <b>$env{ENV_2}</b>, <b>ENV_2</b> may not be <b>$env{ENV_1}</b>). <b>$penv{NAME}</b> allows one to prepend or append values to existing environment variables by accessing only values from the parent environment.</p> <p>Environment variables are inherited through the <b>inherits</b> field, and the preset's environment will be the union of its own <b>environment</b> and the <b>environment</b> from all its parents. If multiple presets in this union define the same variable, the standard rules of <b>inherits</b> are applied. Setting a variable to <b>null</b> causes it to not be set, even if a value was inherited from another preset.</p> </dd> 
<dt><b><b>warnings</b></b></dt> 
<dd>An optional object specifying the warnings to enable. The object may contain the following fields:</dd>
</dl> <dl> 
<dt><b><b>dev</b></b></dt> 
<dd>An optional boolean. Equivalent to passing <b>-Wdev</b> &lt;#cmdoption-cmake-Wdev&gt; or <b>-Wno-dev</b> &lt;#cmdoption-cmake-Wno-dev&gt; on the command line. This may not be set to <b>false</b> if <b>errors.dev</b> is set to <b>true</b>.</dd> 
<dt><b><b>deprecated</b></b></dt> 
<dd>An optional boolean. Equivalent to passing <b>-Wdeprecated</b> &lt;#cmdoption-cmake-Wdeprecated&gt; or <b>-Wno-deprecated</b> &lt;#cmdoption-cmake-Wno-deprecated&gt; on the command line. This may not be set to <b>false</b> if <b>errors.deprecated</b> is set to <b>true</b>.</dd> 
<dt><b><b>uninitialized</b></b></dt> 
<dd>An optional boolean. Setting this to <b>true</b> is equivalent to passing <b>--warn-uninitialized</b> &lt;#cmdoption-cmake-warn-uninitialized&gt; on the command line.</dd> 
<dt><b><b>unusedCli</b></b></dt> 
<dd>An optional boolean. Setting this to <b>false</b> is equivalent to passing <b>--no-warn-unused-cli</b> &lt;#cmdoption-cmake-no-warn-unused-cli&gt; on the command line.</dd> 
<dt><b><b>systemVars</b></b></dt> 
<dd>An optional boolean. Setting this to <b>true</b> is equivalent to passing <b>--check-system-vars</b> &lt;#cmdoption-cmake-check-system-vars&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>errors</b></b></dt> 
<dd>An optional object specifying the errors to enable. The object may contain the following fields:</dd>
</dl> <dl> 
<dt><b><b>dev</b></b></dt> 
<dd>An optional boolean. Equivalent to passing <b>-Werror=dev</b> &lt;#cmdoption-cmake-Werror&gt; or <b>-Wno-error=dev</b> &lt;#cmdoption-cmake-Werror&gt; on the command line. This may not be set to <b>true</b> if <b>warnings.dev</b> is set to <b>false</b>.</dd> 
<dt><b><b>deprecated</b></b></dt> 
<dd>An optional boolean. Equivalent to passing <b>-Werror=deprecated</b> &lt;#cmdoption-cmake-Werror&gt; or <b>-Wno-error=deprecated</b> &lt;#cmdoption-cmake-Werror&gt; on the command line. This may not be set to <b>true</b> if <b>warnings.deprecated</b> is set to <b>false</b>.</dd>
</dl>
<dl> 
<dt><b><b>debug</b></b></dt> 
<dd>An optional object specifying debug options. The object may contain the following fields:</dd>
</dl> <dl> 
<dt><b><b>output</b></b></dt> 
<dd>An optional boolean. Setting this to <b>true</b> is equivalent to passing <b>--debug-output</b> &lt;#cmdoption-cmake-debug-output&gt; on the command line.</dd> 
<dt><b><b>tryCompile</b></b></dt> 
<dd>An optional boolean. Setting this to <b>true</b> is equivalent to passing <b>--debug-trycompile</b> &lt;#cmdoption-cmake-debug-trycompile&gt; on the command line.</dd> 
<dt><b><b>find</b></b></dt> 
<dd>An optional boolean. Setting this to <b>true</b> is equivalent to passing <b>--debug-find</b> &lt;#cmdoption-cmake-debug-find&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>trace</b></b></dt> 
<dd>An optional object specifying trace options. This is allowed in preset files specifying version <b>7</b>. The object may contain the following fields:</dd>
</dl> <dl> 
<dt><b><b>mode</b></b></dt> 
<dd>An optional string that specifies the trace mode. Valid values are:</dd>
</dl> <dl> 
<dt><b><b>on</b></b></dt> 
<dd>Causes a trace of all calls made and from where to be printed. Equivalent to passing <b>--trace</b> &lt;#cmdoption-cmake-trace&gt; on the command line.</dd> 
<dt><b><b>off</b></b></dt> 
<dd>A trace of all calls will not be printed.</dd> 
<dt><b><b>expand</b></b></dt> 
<dd>Causes a trace with variables expanded of all calls made and from where to be printed. Equivalent to passing <b>--trace-expand</b> &lt;#cmdoption-cmake-trace-expand&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>format</b></b></dt> 
<dd>An optional string that specifies the format output of the trace. Valid values are:</dd>
</dl> <dl> 
<dt><b><b>human</b></b></dt> 
<dd>Prints each trace line in a human-readable format. This is the default format. Equivalent to passing <b>--trace-format=human</b> &lt;#cmdoption-cmake-trace-format&gt; on the command line.</dd> 
<dt><b><b>json-v1</b></b></dt> 
<dd>Prints each line as a separate JSON document. Equivalent to passing <b>--trace-format=json-v1</b> &lt;#cmdoption-cmake-trace-format&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>source</b></b></dt> 
<dd>An optional array of strings representing the paths of source files to be traced. This field can also be a string, which is equivalent to an array containing one string. Equivalent to passing <b>--trace-source</b> &lt;#cmdoption-cmake-trace-source&gt; on the command line.</dd> 
<dt><b><b>redirect</b></b></dt> 
<dd>An optional string specifying a path to a trace output file. Equivalent to passing <b>--trace-redirect</b> &lt;#cmdoption-cmake-trace-redirect&gt; on the command line.</dd>
</dl>
<h3>Build Preset</h3>
<p>Each entry of the <b>buildPresets</b> array is a JSON object that may contain the following fields:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A required string representing the machine-friendly name of the preset. This identifier is used in the <b>cmake --build --preset</b> &lt;#cmdoption-cmake-build-preset&gt; option. There must not be two build presets in the union of <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> in the same directory with the same name. However, a build preset may have the same name as a configure, test, package, or workflow preset.</dd> 
<dt><b><b>hidden</b></b></dt> 
<dd>An optional boolean specifying whether or not a preset should be hidden. If a preset is hidden, it cannot be used in the <b>--preset</b> &lt;#cmdoption-cmake-build-preset&gt; argument and does not have to have a valid <b>configurePreset</b>, even from inheritance. <b>hidden</b> presets are intended to be used as a base for other presets to inherit via the <b>inherits</b> field.</dd> 
<dt><b><b>inherits</b></b></dt> 
<dd>An optional array of strings representing the names of presets to inherit from. This field can also be a string, which is equivalent to an array containing one string. <p>The preset will inherit all of the fields from the <b>inherits</b> presets by default (except <b>name</b>, <b>hidden</b>, <b>inherits</b>, <b>description</b>, and <b>displayName</b>), but can override them as desired. If multiple <b>inherits</b> presets provide conflicting values for the same field, the earlier preset in the <b>inherits</b> array will be preferred.</p> <p>A preset can only inherit from another preset that is defined in the same file or in one of the files it includes (directly or indirectly). Presets in <b>CMakePresets.json</b> may not inherit from presets in <b>CMakeUserPresets.json</b>.</p> </dd> 
<dt><b><b>condition</b></b></dt> 
<dd>An optional Condition object. This is allowed in preset files specifying version <b>3</b> or above.</dd> 
<dt><b><b>vendor</b></b></dt> 
<dd>An optional map containing vendor-specific information. CMake does not interpret the contents of this field except to verify that it is a map if it does exist. However, it should follow the same conventions as the root-level <b>vendor</b> field. If vendors use their own per-preset <b>vendor</b> field, they should implement inheritance in a sensible manner when appropriate.</dd> 
<dt><b><b>displayName</b></b></dt> 
<dd>An optional string with a human-friendly name of the preset.</dd> 
<dt><b><b>description</b></b></dt> 
<dd>An optional string with a human-friendly description of the preset.</dd>
</dl><dl> 
<dt><b><b>environment</b></b></dt> 
<dd>An optional map of environment variables. The key is the variable name (which may not be an empty string), and the value is either <b>null</b> or a string representing the value of the variable. Each variable is set regardless of whether or not a value was given to it by the process's environment. <p>This field supports macro expansion, and environment variables in this map may reference each other, and may be listed in any order, as long as such references do not cause a cycle (for example, if <b>ENV_1</b> is <b>$env{ENV_2}</b>, <b>ENV_2</b> may not be <b>$env{ENV_1}</b>). <b>$penv{NAME}</b> allows one to prepend or append values to existing environment variables by accessing only values from the parent environment.</p> <p>Environment variables are inherited through the <b>inherits</b> field, and the preset's environment will be the union of its own <b>environment</b> and the <b>environment</b> from all its parents. If multiple presets in this union define the same variable, the standard rules of <b>inherits</b> are applied. Setting a variable to <b>null</b> causes it to not be set, even if a value was inherited from another preset.</p> <p><b>Note:</b></p> </dd>
</dl> <p>For a CMake project using <b>ExternalProject</b> &lt;#module:ExternalProject&gt; with a configuration preset having environment variables needed in the ExternalProject, use a build preset that inherits that configuration preset or the ExternalProject will not have the environment variables set in the configuration preset. Example: suppose the host defaults to one compiler (say Clang) and the user wishes to use another compiler (say GCC). Set configuration preset environment variables <b>CC</b> &lt;#envvar:CC&gt; and <b>CXX</b> &lt;#envvar:CXX&gt; and use a build preset that inherits that configuration preset. Otherwise the ExternalProject may use a different (system default) compiler than the top-level CMake project.</p><dl> 
<dt><b><b>configurePreset</b></b></dt> 
<dd>An optional string specifying the name of a configure preset to associate with this build preset. If <b>configurePreset</b> is not specified, it must be inherited from the inherits preset (unless this preset is hidden). The build directory is inferred from the configure preset, so the build will take place in the same <b>binaryDir</b> that the configuration did.</dd> 
<dt><b><b>inheritConfigureEnvironment</b></b></dt> 
<dd>An optional boolean that defaults to true. If true, the environment variables from the associated configure preset are inherited after all inherited build preset environments, but before environment variables explicitly specified in this build preset.</dd>
</dl><dl> 
<dt><b><b>jobs</b></b></dt> 
<dd>An optional integer. Equivalent to passing <b>--parallel</b> &lt;#cmdoption-cmake-build-j&gt; or <b>-j</b> on the command line. If the value is <b>0</b>, it is equivalent to passing <b>--parallel</b> with <b>&lt;jobs&gt;</b> omitted; alternatively, one can define the environment variable <b>CMAKE_BUILD_PARALLEL_LEVEL</b> &lt;#envvar:CMAKE_BUILD_PARALLEL_LEVEL&gt; as an empty string using the <b>environment</b> field. <p>Changed in version 4.3: This field does not accept negative integer values, regardless of the version in the preset file.</p>  </dd> 
<dt><b><b>targets</b></b></dt> 
<dd>An optional string or array of strings. Equivalent to passing <b>--target</b> &lt;#cmdoption-cmake-build-t&gt; or <b>-t</b> on the command line. Vendors may ignore the targets property or hide build presets that explicitly specify targets. This field supports macro expansion.</dd> 
<dt><b><b>configuration</b></b></dt> 
<dd>An optional string. Equivalent to passing <b>--config</b> &lt;#cmdoption-cmake-build-config&gt; on the command line.</dd> 
<dt><b><b>cleanFirst</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--clean-first</b> &lt;#cmdoption-cmake-build-clean-first&gt; on the command line.</dd>
</dl><dl> 
<dt><b><b>resolvePackageReferences</b></b></dt> 
<dd>An optional string that specifies the package resolve mode. This is allowed in preset files specifying version <b>4</b> or above. <p>Package references are used to define dependencies to packages from external package managers. Currently only NuGet in combination with the Visual Studio Generators &lt;#visual-studio-generators&gt; is supported. If there are no targets that define package references, this option does nothing. Valid values are:</p> </dd>
</dl> <dl> 
<dt><b><b>on</b></b></dt> 
<dd>Causes package references to be resolved before attempting a build.</dd> 
<dt><b><b>off</b></b></dt> 
<dd>Package references will not be resolved. Note that this may cause errors in some build environments, such as .NET SDK style projects.</dd> 
<dt><b><b>only</b></b></dt> 
<dd>Only resolve package references, but do not perform a build.</dd>
</dl>
<p><b>Note:</b></p> <p>The command line parameter <b>--resolve-package-references</b> &lt;#cmdoption-cmake-build-resolve-package-references&gt; will take priority over this setting. If the command line parameter is not provided and this setting is not specified, an environment-specific cache variable will be evaluated to decide, if package restoration should be performed.</p><p>When using the Visual Studio Generators &lt;#visual-studio-generators&gt;, package references are defined using the <b>VS_PACKAGE_REFERENCES</b> &lt;#prop_tgt:VS_PACKAGE_REFERENCES&gt; property. Package references are restored using NuGet. It can be disabled by setting the <b>CMAKE_VS_NUGET_PACKAGE_RESTORE</b> &lt;#variable:CMAKE_VS_NUGET_PACKAGE_RESTORE&gt; variable to <b>OFF</b>. This can also be done from within a configure preset.</p>
<dl> 
<dt><b><b>verbose</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--verbose</b> &lt;#cmdoption-cmake-build-v&gt; on the command line.</dd> 
<dt><b><b>nativeToolOptions</b></b></dt> 
<dd>An optional array of strings. Equivalent to passing options after <b>--</b> on the command line. The array values support macro expansion.</dd>
</dl><h3>Test Preset</h3>
<p>Each entry of the <b>testPresets</b> array is a JSON object that may contain the following fields:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A required string representing the machine-friendly name of the preset. This identifier is used in the <b>ctest --preset</b> &lt;#cmdoption-ctest-preset&gt; option. There must not be two test presets in the union of <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> in the same directory with the same name. However, a test preset may have the same name as a configure, build, package, or workflow preset.</dd> 
<dt><b><b>hidden</b></b></dt> 
<dd>An optional boolean specifying whether or not a preset should be hidden. If a preset is hidden, it cannot be used in the <b>--preset</b> &lt;#cmdoption-ctest-preset&gt; argument and does not have to have a valid <b>configurePreset</b>, even from inheritance. <b>hidden</b> presets are intended to be used as a base for other presets to inherit via the <b>inherits</b> field.</dd> 
<dt><b><b>inherits</b></b></dt> 
<dd>An optional array of strings representing the names of presets to inherit from. This field can also be a string, which is equivalent to an array containing one string. <p>The preset will inherit all of the fields from the <b>inherits</b> presets by default (except <b>name</b>, <b>hidden</b>, <b>inherits</b>, <b>description</b>, and <b>displayName</b>), but can override them as desired. If multiple <b>inherits</b> presets provide conflicting values for the same field, the earlier preset in the <b>inherits</b> array will be preferred.</p> <p>A preset can only inherit from another preset that is defined in the same file or in one of the files it includes (directly or indirectly). Presets in <b>CMakePresets.json</b> may not inherit from presets in <b>CMakeUserPresets.json</b>.</p> </dd> 
<dt><b><b>condition</b></b></dt> 
<dd>An optional Condition object. This is allowed in preset files specifying version <b>3</b> or above.</dd> 
<dt><b><b>vendor</b></b></dt> 
<dd>An optional map containing vendor-specific information. CMake does not interpret the contents of this field except to verify that it is a map if it does exist. However, it should follow the same conventions as the root-level <b>vendor</b> field. If vendors use their own per-preset <b>vendor</b> field, they should implement inheritance in a sensible manner when appropriate.</dd> 
<dt><b><b>displayName</b></b></dt> 
<dd>An optional string with a human-friendly name of the preset.</dd> 
<dt><b><b>description</b></b></dt> 
<dd>An optional string with a human-friendly description of the preset.</dd> 
<dt><b><b>environment</b></b></dt> 
<dd>An optional map of environment variables. The key is the variable name (which may not be an empty string), and the value is either <b>null</b> or a string representing the value of the variable. Each variable is set regardless of whether or not a value was given to it by the process's environment. <p>This field supports macro expansion, and environment variables in this map may reference each other, and may be listed in any order, as long as such references do not cause a cycle (for example, if <b>ENV_1</b> is <b>$env{ENV_2}</b>, <b>ENV_2</b> may not be <b>$env{ENV_1}</b>). <b>$penv{NAME}</b> allows one to prepend or append values to existing environment variables by accessing only values from the parent environment.</p> <p>Environment variables are inherited through the <b>inherits</b> field, and the preset's environment will be the union of its own <b>environment</b> and the <b>environment</b> from all its parents. If multiple presets in this union define the same variable, the standard rules of <b>inherits</b> are applied. Setting a variable to <b>null</b> causes it to not be set, even if a value was inherited from another preset.</p> </dd> 
<dt><b><b>configurePreset</b></b></dt> 
<dd>An optional string specifying the name of a configure preset to associate with this test preset. If <b>configurePreset</b> is not specified, it must be inherited from the inherits preset (unless this preset is hidden). The build directory is inferred from the configure preset, so tests will run in the same <b>binaryDir</b> that the configuration did and build did.</dd> 
<dt><b><b>inheritConfigureEnvironment</b></b></dt> 
<dd>An optional boolean that defaults to true. If true, the environment variables from the associated configure preset are inherited after all inherited test preset environments, but before environment variables explicitly specified in this test preset.</dd> 
<dt><b><b>configuration</b></b></dt> 
<dd>An optional string. Equivalent to passing <b>--build-config</b> &lt;#cmdoption-ctest-C&gt; on the command line.</dd> 
<dt><b><b>overwriteConfigurationFile</b></b></dt> 
<dd>An optional array of configuration options to overwrite options specified in the CTest configuration file. Equivalent to passing <b>--overwrite</b> &lt;#cmdoption-ctest-overwrite&gt; for each value in the array. The array values support macro expansion.</dd>
</dl><dl> 
<dt><b><b>output</b></b></dt> 
<dd>An optional object specifying output options. The object may contain the following fields.</dd>
</dl> <dl> 
<dt><b><b>shortProgress</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--progress</b> &lt;#cmdoption-ctest-progress&gt; on the command line.</dd> 
<dt><b><b>verbosity</b></b></dt> 
<dd>An optional string specifying verbosity level. Must be one of the following:</dd>
</dl> <dl> 
<dt><b><b>default</b></b></dt> 
<dd>Equivalent to passing no verbosity flags on the command line.</dd> 
<dt><b><b>verbose</b></b></dt> 
<dd>Equivalent to passing <b>--verbose</b> &lt;#cmdoption-ctest-V&gt; on the command line.</dd> 
<dt><b><b>extra</b></b></dt> 
<dd>Equivalent to passing <b>--extra-verbose</b> &lt;#cmdoption-ctest-VV&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>debug</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--debug</b> &lt;#cmdoption-ctest-debug&gt; on the command line.</dd> 
<dt><b><b>outputOnFailure</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--output-on-failure</b> &lt;#cmdoption-ctest-output-on-failure&gt; on the command line.</dd> 
<dt><b><b>quiet</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--quiet</b> &lt;#cmdoption-ctest-Q&gt; on the command line.</dd> 
<dt><b><b>outputLogFile</b></b></dt> 
<dd>An optional string specifying a path to a log file. Equivalent to passing <b>--output-log</b> &lt;#cmdoption-ctest-O&gt; on the command line. This field supports macro expansion.</dd>
</dl>
<dl> 
<dt><b><b>outputJUnitFile</b></b></dt> 
<dd>An optional string specifying a path to a JUnit file. Equivalent to passing <b>--output-junit</b> &lt;#cmdoption-ctest-output-junit&gt; on the command line. This field supports macro expansion. This is allowed in preset files specifying version <b>6</b> or above.</dd> 
<dt><b><b>labelSummary</b></b></dt> 
<dd>An optional bool. If false, equivalent to passing <b>--no-label-summary</b> &lt;#cmdoption-ctest-no-label-summary&gt; on the command line.</dd> 
<dt><b><b>subprojectSummary</b></b></dt> 
<dd>An optional bool. If false, equivalent to passing <b>--no-subproject-summary</b> &lt;#cmdoption-ctest-no-subproject-summary&gt; on the command line.</dd> 
<dt><b><b>maxPassedTestOutputSize</b></b></dt> 
<dd>An optional integer specifying the maximum output for passed tests in bytes. Equivalent to passing <b>--test-output-size-passed</b> &lt;#cmdoption-ctest-test-output-size-passed&gt; on the command line.</dd> 
<dt><b><b>maxFailedTestOutputSize</b></b></dt> 
<dd>An optional integer specifying the maximum output for failed tests in bytes. Equivalent to passing <b>--test-output-size-failed</b> &lt;#cmdoption-ctest-test-output-size-failed&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>testOutputTruncation</b></b></dt> 
<dd>An optional string specifying the test output truncation mode. Equivalent to passing <b>--test-output-truncation</b> &lt;#cmdoption-ctest-test-output-truncation&gt; on the command line. This is allowed in preset files specifying version <b>5</b> or above.</dd> 
<dt><b><b>maxTestNameWidth</b></b></dt> 
<dd>An optional integer specifying the maximum width of a test name to output. Equivalent to passing <b>--max-width</b> &lt;#cmdoption-ctest-max-width&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>filter</b></b></dt> 
<dd>An optional object specifying how to filter the tests to run. The object may contain the following fields.</dd>
</dl> <dl> 
<dt><b><b>include</b></b></dt> 
<dd>An optional object specifying which tests to include. The object may contain the following fields.</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>An optional string specifying a regex for test names. Equivalent to passing <b>--tests-regex</b> &lt;#cmdoption-ctest-R&gt; on the command line. This field supports macro expansion. CMake regex syntax is described under string(REGEX) &lt;#regex-specification&gt;.</dd> 
<dt><b><b>label</b></b></dt> 
<dd>An optional string specifying a regex for test labels. Equivalent to passing <b>--label-regex</b> &lt;#cmdoption-ctest-L&gt; on the command line. This field supports macro expansion.</dd> 
<dt><b><b>useUnion</b></b></dt> 
<dd>An optional bool. Equivalent to passing <b>--union</b> &lt;#cmdoption-ctest-U&gt; on the command line.</dd> 
<dt><b><b>index</b></b></dt> 
<dd>An optional object specifying tests to include by test index. The object may contain the following fields. Can also be an optional string specifying a file with the command line syntax for <b>--tests-information</b> &lt;#cmdoption-ctest-I&gt;. If specified as a string, this field supports macro expansion.</dd>
</dl> <dl> 
<dt><b><b>start</b></b></dt> 
<dd>An optional integer specifying a test index to start testing at.</dd> 
<dt><b><b>end</b></b></dt> 
<dd>An optional integer specifying a test index to stop testing at.</dd> 
<dt><b><b>stride</b></b></dt> 
<dd>An optional integer specifying the increment.</dd> 
<dt><b><b>specificTests</b></b></dt> 
<dd>An optional array of integers specifying specific test indices to run.</dd>
</dl>
<dl> 
<dt><b><b>exclude</b></b></dt> 
<dd>An optional object specifying which tests to exclude. The object may contain the following fields.</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>An optional string specifying a regex for test names. Equivalent to passing <b>--exclude-regex</b> &lt;#cmdoption-ctest-E&gt; on the command line. This field supports macro expansion.</dd> 
<dt><b><b>label</b></b></dt> 
<dd>An optional string specifying a regex for test labels. Equivalent to passing <b>--label-exclude</b> &lt;#cmdoption-ctest-LE&gt; on the command line. This field supports macro expansion.</dd> 
<dt><b><b>fixtures</b></b></dt> 
<dd>An optional object specifying which fixtures to exclude from adding tests. The object may contain the following fields.</dd>
</dl> <dl> 
<dt><b><b>any</b></b></dt> 
<dd>An optional string specifying a regex for text fixtures to exclude from adding any tests. Equivalent to <b>--fixture-exclude-any</b> &lt;#cmdoption-ctest-FA&gt; on the command line. This field supports macro expansion.</dd> 
<dt><b><b>setup</b></b></dt> 
<dd>An optional string specifying a regex for text fixtures to exclude from adding setup tests. Equivalent to <b>--fixture-exclude-setup</b> &lt;#cmdoption-ctest-FS&gt; on the command line. This field supports macro expansion.</dd> 
<dt><b><b>cleanup</b></b></dt> 
<dd>An optional string specifying a regex for text fixtures to exclude from adding cleanup tests. Equivalent to <b>--fixture-exclude-cleanup</b> &lt;#cmdoption-ctest-FC&gt; on the command line. This field supports macro expansion.</dd>
</dl>
<dl> 
<dt><b><b>execution</b></b></dt> 
<dd>An optional object specifying options for test execution. The object may contain the following fields.</dd>
</dl> <dl> 
<dt><b><b>stopOnFailure</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--stop-on-failure</b> &lt;#cmdoption-ctest-stop-on-failure&gt; on the command line.</dd> 
<dt><b><b>enableFailover</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>-F</b> &lt;#cmdoption-ctest-F&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>jobs</b></b></dt> 
<dd>An optional integer. Equivalent to passing <b>--parallel</b> &lt;#cmdoption-ctest-j&gt; on the command line. If the value is <b>0</b>, it is equivalent to unbounded parallelism. <p>In preset files specifying version <b>11</b> or above, this field can also be a string, in which case it must be empty, and is equivalent to passing <b>--parallel</b> with <b>&lt;jobs&gt;</b> omitted.</p> <p>Changed in version 4.3: This field does not accept negative integer values, regardless of the version in the preset file.</p>  </dd> 
<dt><b><b>resourceSpecFile</b></b></dt> 
<dd>An optional string. Equivalent to passing <b>--resource-spec-file</b> &lt;#cmdoption-ctest-resource-spec-file&gt; on the command line. This field supports macro expansion.</dd> 
<dt><b><b>testLoad</b></b></dt> 
<dd>An optional integer. Equivalent to passing <b>--test-load</b> &lt;#cmdoption-ctest-test-load&gt; on the command line.</dd> 
<dt><b><b>showOnly</b></b></dt> 
<dd>An optional string. Equivalent to passing <b>--show-only</b> &lt;#cmdoption-ctest-N&gt; on the command line. The string must be one of the following values: <p><b>human</b></p> <p><b>json-v1</b></p> </dd> 
<dt><b><b>repeat</b></b></dt> 
<dd>An optional object specifying how to repeat tests. Equivalent to passing <b>--repeat</b> &lt;#cmdoption-ctest-repeat&gt; on the command line. The object must have the following fields.</dd>
</dl> <dl> 
<dt><b><b>mode</b></b></dt> 
<dd>A required string. Must be one of the following values: <p><b>until-fail</b></p> <p><b>until-pass</b></p> <p><b>after-timeout</b></p> </dd> 
<dt><b><b>count</b></b></dt> 
<dd>A required integer.</dd>
</dl>
<dl> 
<dt><b><b>interactiveDebugging</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--interactive-debug-mode 1</b> &lt;#cmdoption-ctest-interactive-debug-mode&gt; on the command line. If false, equivalent to passing <b>--interactive-debug-mode 0</b> &lt;#cmdoption-ctest-interactive-debug-mode&gt; on the command line.</dd> 
<dt><b><b>scheduleRandom</b></b></dt> 
<dd>An optional bool. If true, equivalent to passing <b>--schedule-random</b> &lt;#cmdoption-ctest-schedule-random&gt; on the command line.</dd> 
<dt><b><b>timeout</b></b></dt> 
<dd>An optional integer. Equivalent to passing <b>--timeout</b> &lt;#cmdoption-ctest-timeout&gt; on the command line.</dd> 
<dt><b><b>noTestsAction</b></b></dt> 
<dd>An optional string specifying the behavior if no tests are found. Must be one of the following values:</dd>
</dl> <dl> 
<dt><b><b>default</b></b></dt> 
<dd>Equivalent to not passing any value on the command line.</dd> 
<dt><b><b>error</b></b></dt> 
<dd>Equivalent to passing <b>--no-tests=error</b> &lt;#cmdoption-ctest-no-tests&gt; on the command line.</dd> 
<dt><b><b>ignore</b></b></dt> 
<dd>Equivalent to passing <b>--no-tests=ignore</b> &lt;#cmdoption-ctest-no-tests&gt; on the command line.</dd>
</dl>
<h3>Package Preset</h3>
<p>Package presets may be used in schema version <b>6</b> or above. Each entry of the <b>packagePresets</b> array is a JSON object that may contain the following fields:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A required string representing the machine-friendly name of the preset. This identifier is used in the <b>cpack --preset</b> &lt;#cmdoption-cpack-preset&gt; option. There must not be two package presets in the union of <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> in the same directory with the same name. However, a package preset may have the same name as a configure, build, test, or workflow preset.</dd> 
<dt><b><b>hidden</b></b></dt> 
<dd>An optional boolean specifying whether or not a preset should be hidden. If a preset is hidden, it cannot be used in the <b>--preset</b> &lt;#cmdoption-cpack-preset&gt; argument and does not have to have a valid <b>configurePreset</b>, even from inheritance. <b>hidden</b> presets are intended to be used as a base for other presets to inherit via the <b>inherits</b> field.</dd> 
<dt><b><b>inherits</b></b></dt> 
<dd>An optional array of strings representing the names of presets to inherit from. This field can also be a string, which is equivalent to an array containing one string. <p>The preset will inherit all of the fields from the <b>inherits</b> presets by default (except <b>name</b>, <b>hidden</b>, <b>inherits</b>, <b>description</b>, and <b>displayName</b>), but can override them as desired. If multiple <b>inherits</b> presets provide conflicting values for the same field, the earlier preset in the <b>inherits</b> array will be preferred.</p> <p>A preset can only inherit from another preset that is defined in the same file or in one of the files it includes (directly or indirectly). Presets in <b>CMakePresets.json</b> may not inherit from presets in <b>CMakeUserPresets.json</b>.</p> </dd> 
<dt><b><b>condition</b></b></dt> 
<dd>An optional Condition object.</dd> 
<dt><b><b>vendor</b></b></dt> 
<dd>An optional map containing vendor-specific information. CMake does not interpret the contents of this field except to verify that it is a map if it does exist. However, it should follow the same conventions as the root-level <b>vendor</b> field. If vendors use their own per-preset <b>vendor</b> field, they should implement inheritance in a sensible manner when appropriate.</dd> 
<dt><b><b>displayName</b></b></dt> 
<dd>An optional string with a human-friendly name of the preset.</dd> 
<dt><b><b>description</b></b></dt> 
<dd>An optional string with a human-friendly description of the preset.</dd> 
<dt><b><b>environment</b></b></dt> 
<dd>An optional map of environment variables. The key is the variable name (which may not be an empty string), and the value is either <b>null</b> or a string representing the value of the variable. Each variable is set regardless of whether or not a value was given to it by the process's environment. <p>This field supports macro expansion, and environment variables in this map may reference each other, and may be listed in any order, as long as such references do not cause a cycle (for example, if <b>ENV_1</b> is <b>$env{ENV_2}</b>, <b>ENV_2</b> may not be <b>$env{ENV_1}</b>). <b>$penv{NAME}</b> allows one to prepend or append values to existing environment variables by accessing only values from the parent environment.</p> <p>Environment variables are inherited through the <b>inherits</b> field, and the preset's environment will be the union of its own <b>environment</b> and the <b>environment</b> from all its parents. If multiple presets in this union define the same variable, the standard rules of <b>inherits</b> are applied. Setting a variable to <b>null</b> causes it to not be set, even if a value was inherited from another preset.</p> </dd> 
<dt><b><b>configurePreset</b></b></dt> 
<dd>An optional string specifying the name of a configure preset to associate with this package preset. If <b>configurePreset</b> is not specified, it must be inherited from the inherits preset (unless this preset is hidden). The build directory is inferred from the configure preset, so packaging will run in the same <b>binaryDir</b> that the configuration did and build did.</dd> 
<dt><b><b>inheritConfigureEnvironment</b></b></dt> 
<dd>An optional boolean that defaults to true. If true, the environment variables from the associated configure preset are inherited after all inherited package preset environments, but before environment variables explicitly specified in this package preset.</dd> 
<dt><b><b>generators</b></b></dt> 
<dd>An optional array of strings representing generators for CPack to use.</dd> 
<dt><b><b>configurations</b></b></dt> 
<dd>An optional array of strings representing build configurations for CPack to package.</dd> 
<dt><b><b>variables</b></b></dt> 
<dd>An optional map of variables to pass to CPack, equivalent to <b>-D</b> &lt;#cmdoption-cpack-D&gt; arguments. Each key is the name of a variable, and the value is the string to assign to that variable.</dd> 
<dt><b><b>configFile</b></b></dt> 
<dd>An optional string representing the config file for CPack to use.</dd> 
<dt><b><b>output</b></b></dt> 
<dd>An optional object specifying output options. Valid keys are:</dd>
</dl> <dl> 
<dt><b><b>debug</b></b></dt> 
<dd>An optional boolean specifying whether or not to print debug information. A value of <b>true</b> is equivalent to passing <b>--debug</b> &lt;#cmdoption-cpack-debug&gt; on the command line.</dd> 
<dt><b><b>verbose</b></b></dt> 
<dd>An optional boolean specifying whether or not to print verbosely. A value of <b>true</b> is equivalent to passing <b>--verbose</b> &lt;#cmdoption-cpack-V&gt; on the command line.</dd>
</dl>
<dl> 
<dt><b><b>packageName</b></b></dt> 
<dd>An optional string representing the package name. <p><b>Note:</b></p> </dd>
</dl> <p>Due to problems with the implementation, this field does not affect the name of the final package file produced. Other aspects of the package may use the value though, leading to inconsistencies. A future CMake release may address this problem, but until then, it is recommended that this field not be used.</p><dl> 
<dt><b><b>packageVersion</b></b></dt> 
<dd>An optional string representing the package version. <p><b>Note:</b></p> </dd>
</dl> <p>Due to problems with the implementation, this field does not affect the name of the final package file produced. Other aspects of the package may use the value though, leading to inconsistencies. A future CMake release may address this problem, but until then, it is recommended that this field not be used.</p><dl> 
<dt><b><b>packageDirectory</b></b></dt> 
<dd>An optional string representing the directory in which to place the package.</dd> 
<dt><b><b>vendorName</b></b></dt> 
<dd>An optional string representing the vendor name.</dd>
</dl><h3>Workflow Preset</h3>
<p>Workflow presets may be used in schema version <b>6</b> or above. Each entry of the <b>workflowPresets</b> array is a JSON object that may contain the following fields:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A required string representing the machine-friendly name of the preset. This identifier is used in the <b>cmake --workflow --preset</b> &lt;#cmdoption-cmake-workflow-preset&gt; option. There must not be two workflow presets in the union of <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> in the same directory with the same name. However, a workflow preset may have the same name as a configure, build, test, or package preset.</dd> 
<dt><b><b>vendor</b></b></dt> 
<dd>An optional map containing vendor-specific information. CMake does not interpret the contents of this field except to verify that it is a map if it does exist. However, it should follow the same conventions as the root-level <b>vendor</b> field.</dd> 
<dt><b><b>displayName</b></b></dt> 
<dd>An optional string with a human-friendly name of the preset.</dd> 
<dt><b><b>description</b></b></dt> 
<dd>An optional string with a human-friendly description of the preset.</dd> 
<dt><b><b>steps</b></b></dt> 
<dd>A required array of objects describing the steps of the workflow. The first step must be a configure preset, and all subsequent steps must be non-configure presets whose <b>configurePreset</b> field matches the starting configure preset. Each object may contain the following fields:</dd>
</dl> <dl> 
<dt><b><b>type</b></b></dt> 
<dd>A required string. The first step must be <b>configure</b>. Subsequent steps must be either <b>build</b>, <b>test</b>, or <b>package</b>.</dd> 
<dt><b><b>name</b></b></dt> 
<dd>A required string representing the name of the configure, build, test, or package preset to run as this workflow step.</dd>
</dl>
<h3>Condition</h3>
<p>The <b>condition</b> field of a preset, allowed in preset files specifying version <b>3</b> or above, is used to determine whether or not the preset is enabled. For example, this can be used to disable a preset on platforms other than Windows. <b>condition</b> may be either a boolean, <b>null</b>, or an object. If it is a boolean, the boolean indicates whether the preset is enabled or disabled. If it is <b>null</b>, the preset is enabled, but the <b>null</b> condition is not inherited by any presets that may inherit from the preset. Sub-conditions (for example in a <b>not</b>, <b>anyOf</b>, or <b>allOf</b> condition) may not be <b>null</b>. If it is an object, it has the following fields:</p> <dl> 
<dt><b><b>type</b></b></dt> 
<dd>A required string with one of the following values:</dd>
</dl> <dl> 
<dt><b><b>&quot;const&quot;</b></b></dt> 
<dd>Indicates that the condition is constant. This is equivalent to using a boolean in place of the object. The condition object will have the following additional fields:</dd>
</dl> <dl> 
<dt><b><b>value</b></b></dt> 
<dd>A required boolean which provides a constant value for the condition's evaluation.</dd>
</dl>
<p><b>&quot;equals&quot;</b></p> <dl> 
<dt><b><b>&quot;notEquals&quot;</b></b></dt> 
<dd>Indicates that the condition compares two strings to see if they are equal (or not equal). The condition object will have the following additional fields:</dd>
</dl> <dl> 
<dt><b><b>lhs</b></b></dt> 
<dd>First string to compare. This field supports macro expansion.</dd> 
<dt><b><b>rhs</b></b></dt> 
<dd>Second string to compare. This field supports macro expansion.</dd>
</dl>
<p><b>&quot;inList&quot;</b></p> <dl> 
<dt><b><b>&quot;notInList&quot;</b></b></dt> 
<dd>Indicates that the condition searches for a string in a list of strings. The condition object will have the following additional fields:</dd>
</dl> <dl> 
<dt><b><b>string</b></b></dt> 
<dd>A required string to search for. This field supports macro expansion.</dd> 
<dt><b><b>list</b></b></dt> 
<dd>A required array of strings to search. This field supports macro expansion, and uses short-circuit evaluation.</dd>
</dl>
<p><b>&quot;matches&quot;</b></p> <dl> 
<dt><b><b>&quot;notMatches&quot;</b></b></dt> 
<dd>Indicates that the condition searches for a regular expression in a string. The condition object will have the following additional fields:</dd>
</dl> <dl> 
<dt><b><b>string</b></b></dt> 
<dd>A required string to search. This field supports macro expansion.</dd> 
<dt><b><b>regex</b></b></dt> 
<dd>A required regular expression to search for. This field supports macro expansion.</dd>
</dl>
<p><b>&quot;anyOf&quot;</b></p>
<p><b>&quot;allOf&quot;</b></p> <p>Indicates that the condition is an aggregation of zero or more nested conditions. The condition object will have the following additional fields:</p>
<dl> 
<dt><b><b>conditions</b></b></dt> 
<dd>A required array of condition objects. These conditions use short-circuit evaluation.</dd>
</dl>

<dl> 
<dt><b><b>&quot;not&quot;</b></b></dt> 
<dd>Indicates that the condition is an inversion of another condition. The condition object will have the following additional fields:</dd>
</dl> <dl> 
<dt><b><b>condition</b></b></dt> 
<dd>A required condition object.</dd>
</dl>
<h3>Macro Expansion</h3>
<p>As mentioned above, some fields support macro expansion. Macros are recognized in the form <b>$&lt;macro-namespace&gt;{&lt;macro-name&gt;}</b>. All macros are evaluated in the context of the preset being used, even if the macro is in a field that was inherited from another preset. For example, if the <b>Base</b> preset sets variable <b>PRESET_NAME</b> to <b>${presetName}</b>, and the <b>Derived</b> preset inherits from <b>Base</b>, <b>PRESET_NAME</b> will be set to <b>Derived</b>.</p>
<p>It is an error to not put a closing brace at the end of a macro name. For example, <b>${sourceDir</b> is invalid. A dollar sign (<b>$</b>) followed by anything other than a left curly brace (<b>{</b>) with a possible namespace is interpreted as a literal dollar sign.</p>
<p>Recognized macros include:</p> <dl> 
<dt><b><b>${sourceDir}</b></b></dt> 
<dd>Path to the project source directory (i.e. the same as <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;).</dd> 
<dt><b><b>${sourceParentDir}</b></b></dt> 
<dd>Path to the project source directory's parent directory.</dd> 
<dt><b><b>${sourceDirName}</b></b></dt> 
<dd>The last filename component of <b>${sourceDir}</b>. For example, if <b>${sourceDir}</b> is <b>/path/to/source</b>, this would be <b>source</b>.</dd> 
<dt><b><b>${presetName}</b></b></dt> 
<dd>Name specified in the preset's <b>name</b> field. <p>This is a preset-specific macro.</p> </dd> 
<dt><b><b>${generator}</b></b></dt> 
<dd>Generator specified in the preset's <b>generator</b> field. For build and test presets, this will evaluate to the generator specified by <b>configurePreset</b>. <p>This is a preset-specific macro.</p> </dd>
</dl><dl> 
<dt><b><b>${hostSystemName}</b></b></dt> 
<dd>The name of the host operating system. Contains the same value as <b>CMAKE_HOST_SYSTEM_NAME</b> &lt;#variable:CMAKE_HOST_SYSTEM_NAME&gt;. This is allowed in preset files specifying version <b>3</b> or above.</dd>
</dl><dl> 
<dt><b><b>${fileDir}</b></b></dt> 
<dd>Path to the directory containing the preset file which contains the macro. This is allowed in preset files specifying version <b>4</b> or above.</dd> 
<dt><b><b>${dollar}</b></b></dt> 
<dd>A literal dollar sign (<b>$</b>).</dd>
</dl><dl> 
<dt><b><b>${pathListSep}</b></b></dt> 
<dd>Native character for separating lists of paths, such as <b>:</b> or <b>;</b>. <p>For example, by setting <b>PATH</b> to <b>/path/to/ninja/bin${pathListSep}$env{PATH}</b>, <b>${pathListSep}</b> will expand to the underlying operating system's character used for concatenation in <b>PATH</b>.</p> <p>This is allowed in preset files specifying version <b>5</b> or above.</p> </dd> 
<dt><b><b>$env{&lt;variable-name&gt;}</b></b></dt> 
<dd>Environment variable with name <b>&lt;variable-name&gt;</b>. The variable name may not be an empty string. If the variable is defined in the <b>environment</b> field, that value is used instead of the value from the parent environment. If the environment variable is not defined, this evaluates as an empty string. <p>Note that while Windows environment variable names are case-insensitive, variable names within a preset are still case-sensitive. This may lead to unexpected results when using inconsistent casing. For best results, keep the casing of environment variable names consistent.</p> </dd> 
<dt><b><b>$penv{&lt;variable-name&gt;}</b></b></dt> 
<dd>Similar to <b>$env{&lt;variable-name&gt;}</b>, except that the value only comes from the parent environment, and never from the <b>environment</b> field. This allows one to prepend or append values to existing environment variables. For example, setting <b>PATH</b> to <b>/path/to/ninja/bin:$penv{PATH}</b> will prepend <b>/path/to/ninja/bin</b> to the <b>PATH</b> environment variable. This is needed because <b>$env{&lt;variable-name&gt;}</b> does not allow circular references.</dd> 
<dt><b><b>$vendor{&lt;macro-name&gt;}</b></b></dt> 
<dd>An extension point for vendors to insert their own macros. CMake will not be able to use presets which have a <b>$vendor{&lt;macro-name&gt;}</b> macro, and effectively ignores such presets. However, it will still be able to use other presets from the same file. <p>CMake does not make any attempt to interpret <b>$vendor{&lt;macro-name&gt;}</b> macros. However, to avoid name collisions, IDE vendors should prefix <b>&lt;macro-name&gt;</b> with a very short (preferably &lt;= 4 characters) vendor identifier prefix, followed by a <b>.</b>, followed by the macro name. For example, the Example IDE could have <b>$vendor{xide.ideInstallDir}</b>.</p> </dd>
</dl><h2>VERSIONS</h2>
<p>The JSON schema of <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b> follows a version scheme where new versions are added and allowed in newer versions of CMake.</p>
<p>A list of the supported versions along with the version of CMake in which they were added and a summary of the new features and changes is given below.</p> <dl> 
<dt><b><b>1</b></b></dt> 
<dd>Added in version 3.19.  <p>The initial version supports Configure Presets and Macro Expansion.</p> </dd> 
<dt><b><b>2</b></b></dt> 
<dd>Added in version 3.20.  </dd>
</dl> <ul> <li>Build Presets were added.</li> <li>Test Presets were added.</li>
</ul>
<dl> 
<dt><b><b>3</b></b></dt> 
<dd>Added in version 3.21.  </dd>
</dl> <ul> <li>The Condition object was added for Configure, Build, and Test Presets.</li> <li>Changes to Configure Presets</li>
</ul> <ul> <li>The installDir field was added.</li> <li>The toolchainFile field was added.</li> <li>The binaryDir field is now optional.</li> <li>The generator field is now optional.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes to Macro Expansion</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The ${hostSystemName} macro was added.</dd>
</dl>
<dl> 
<dt><b><b>4</b></b></dt> 
<dd>Added in version 3.23.  </dd>
</dl> <ul> <li>Includes were added to support including other JSON files in <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b>.</li> <li>Changes to Build Presets</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The resolvePackageReferences field was added.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes to Macro Expansion</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The ${fileDir} macro was added.</dd>
</dl>
<dl> 
<dt><b><b>5</b></b></dt> 
<dd>Added in version 3.24.  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Changes to Test Presets</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The testOutputTruncation field was added to the output object.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes to Macro Expansion</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The ${pathListSep} macro was added.</dd>
</dl>
<dl> 
<dt><b><b>6</b></b></dt> 
<dd>Added in version 3.25.  </dd>
</dl> <ul> <li>Package Presets were added.</li> <li>Workflow Presets were added.</li> <li>Changes to Test Presets</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The outputJUnitFile field was added to the output object.</dd>
</dl>
<dl> 
<dt><b><b>7</b></b></dt> 
<dd>Added in version 3.27.  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Changes to Configure Presets</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The trace field was added.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes to Includes</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The <b>include</b> field now supports <b>$penv{}</b> macro expansion.</dd>
</dl>
<dl> 
<dt><b><b>8</b></b></dt> 
<dd>Added in version 3.28.  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The $schema field was added to the root object.</dd>
</dl>
<dl> 
<dt><b><b>9</b></b></dt> 
<dd>Added in version 3.30.  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Changes to Includes</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The <b>include</b> field now supports other types of macro expansion.</dd>
</dl>
<dl> 
<dt><b><b>10</b></b></dt> 
<dd>Added in version 3.31.  </dd>
</dl> <ul> <li>The optional <b>$comment</b> field was added to support documentation throughout <b>CMakePresets.json</b> and <b>CMakeUserPresets.json</b>.</li> <li>Changes to Configure Presets:</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The graphviz field was added.</dd>
</dl>
<dl> 
<dt><b><b>11</b></b></dt> 
<dd>Added in version 4.3.  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Changes to Test Presets</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The jobs field now accepts an empty string representing <b>--parallel</b> &lt;#cmdoption-ctest-j&gt; with <b>&lt;jobs&gt;</b> omitted.</dd>
</dl>
<h2>SCHEMA</h2>
<p><b>This file</b> provides a machine-readable JSON schema for the <b>CMakePresets.json</b> format.</p> <h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
