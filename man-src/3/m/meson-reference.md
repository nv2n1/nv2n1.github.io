---
title: "meson-reference(3)"
name: "meson-reference"
section: "3"
letter: "m"
url: "/docs/linux/man/3-meson-reference/"
description: "meson-reference v1.7.0 – a reference for meson functions and objects"
---

<p>meson-reference v1.7.0 – a reference for meson functions and objects</p> <h2>DESCRIPTION</h2>
<p>This manual is divided into two sections, <b>FUNCTIONS</b> and <b>OBJECTS</b>. <b>FUNCTIONS</b> contains a reference for all meson functions and methods. Methods are denoted by <i>object_name</i>.<i>method_name</i>(). <b>OBJECTS</b> contains additional information about each object.</p> <h2>FUNCTIONS</h2> <h3>add_global_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> add_global_arguments(
</p><p>Compiler argument...,
<br/>
language:,
<br/>
native: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Adds global arguments to the compiler command line.</p>
<p><b>VARARGS</b></p>
<p><b>Compiler argument</b> <i>str</i>, 0...N times
</p><p>The compiler arguments to add</p>

<p><b>KWARGS</b></p><p><b>language</b> <i>list[str]</i>, <b>required</b>
</p><p>Specifies the language(s) that the arguments should be applied to. If a list of languages is given, the arguments are added to each of the corresponding compiler command lines. Note that there is no way to remove an argument set in this way. If you have an argument that is only used in a subset of targets, you have to specify it in per-target flags.</p>
<p><b>native</b> <i>bool</i>, default: false, since 0.48.0 <br/>
</p>
<p>A boolean specifying whether the arguments should be applied to the native or cross compilation. If `true` the arguments will only be used for native compilations. If `false` the arguments will only be used in cross compilations. If omitted, the flags are added to native compilations if compiling natively and cross compilations (only) when cross compiling.</p>

<p><b>NOTES</b></p><p>Usually you should use <i>add_project_arguments</i> instead, because that works even when you project is used as a subproject. You must pass always arguments individually `arg1, arg2, ...` rather than as a string `'arg1 arg2', ...`</p> <h3>add_global_link_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> add_global_link_arguments(
</p><p>Linker argument...,
<br/>
language:,
<br/>
native: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Adds global arguments to the linker command line.</p><p>Like <i>add_global_arguments</i> but the arguments are passed to the linker.</p> <p><b>VARARGS</b></p>
<p><b>Linker argument</b> <i>str</i>, 0...N times
</p><p>The linker arguments to add</p>

<p><b>KWARGS</b></p><p><b>language</b> <i>list[str]</i>, <b>required</b>
</p><p>Specifies the language(s) that the arguments should be applied to. If a list of languages is given, the arguments are added to each of the corresponding compiler command lines. Note that there is no way to remove an argument set in this way. If you have an argument that is only used in a subset of targets, you have to specify it in per-target flags.</p>
<p><b>native</b> <i>bool</i>, default: false, since 0.48.0 <br/>
</p>
<p>A boolean specifying whether the arguments should be applied to the native or cross compilation. If `true` the arguments will only be used for native compilations. If `false` the arguments will only be used in cross compilations. If omitted, the flags are added to native compilations if compiling natively and cross compilations (only) when cross compiling.</p>

<p><b>NOTES</b></p><p>Usually you should use <i>add_project_link_arguments</i> instead, because that works even when you project is used as a subproject. You must pass always arguments individually `arg1, arg2, ...` rather than as a string `'arg1 arg2', ...`</p> <h3>add_languages()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> add_languages(Language..., native:, required: <b>true</b>)</p>
<p><b>DESCRIPTION</b></p>
<p>Add programming languages used by the project.</p><p>This is equivalent to having them in the `project` declaration. This function is usually used to add languages that are only used under some conditions.</p>
<p>Returns `true` if all languages specified were found and `false` otherwise.</p>
<p>If `native` is omitted, the languages may be used for either build or host machine, but are never required for the build machine. (i.e. it is equivalent to `add_languages(<b>langs</b>, native: false, required: <b>required</b>) and add_languages(<b>langs</b>, native: true, required: false)`. This default behaviour may change to `native: false` in a future Meson version.</p> <p><b>VARARGS</b></p>
<p><b>Language</b> <i>str</i>, 0...N times
</p><p>The languages to add</p>

<p><b>KWARGS</b></p><p><b>native</b> <i>bool</i>, since 0.54.0
</p><p>If set to `true`, the language will be used to compile for the build machine, if `false`, for the host machine.</p>
<p><b>required</b> <i>bool | feature</i>, default: true <br/>
</p>
<p>If set to `true`, Meson will halt if any of the languages specified are not found. <b>(since 0.47.0)</b> The value of a <i>`feature`</i>[1] option can also be passed.</p>

<p><b>EXAMPLE</b></p>

<p>project('foobar', 'c')</p><p>if compiling_for_osx <br/> add_languages('objc') <br/> endif <br/> if add_languages('cpp', required : false) <br/> executable('cpp-app', 'main.cpp') <br/> endif</p>
<p># More code... <br/>
</p>  <h3>add_project_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> add_project_arguments(
</p><p>Compiler argument...,
<br/>
language:,
<br/>
native: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Adds project specific arguments to the compiler command line.</p><p>This function behaves in the same way as <i>add_global_arguments</i> except that the arguments are only used for the current project, they won't be used in any other subproject.</p> <p><b>VARARGS</b></p>
<p><b>Compiler argument</b> <i>str</i>, 0...N times
</p><p>The compiler arguments to add</p>

<p><b>KWARGS</b></p><p><b>language</b> <i>list[str]</i>, <b>required</b>
</p><p>Specifies the language(s) that the arguments should be applied to. If a list of languages is given, the arguments are added to each of the corresponding compiler command lines. Note that there is no way to remove an argument set in this way. If you have an argument that is only used in a subset of targets, you have to specify it in per-target flags.</p>
<p><b>native</b> <i>bool</i>, default: false, since 0.48.0 <br/>
</p>
<p>A boolean specifying whether the arguments should be applied to the native or cross compilation. If `true` the arguments will only be used for native compilations. If `false` the arguments will only be used in cross compilations. If omitted, the flags are added to native compilations if compiling natively and cross compilations (only) when cross compiling.</p>

<p><b>NOTES</b></p><p>You must pass always arguments individually `arg1, arg2, ...` rather than as a string `'arg1 arg2', ...`</p> <h3>add_project_dependencies()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> add_project_dependencies(
</p><p>dependencies...,
<br/>
language:,
<br/>
native: <b>false</b>,
</p><p>)</p><p>since 0.63.0</p> <p><b>DESCRIPTION</b></p>
<p>Adds arguments to the compiler and linker command line, so that the given set of dependencies is included in all build products for this project.</p>
<p><b>VARARGS</b></p>
<p><b>dependencies</b> <i>dep</i>, 0...N times
</p><p>The dependencies to add; if internal dependencies are included, they must not include any built object.</p>

<p><b>KWARGS</b></p><p><b>language</b> <i>list[str]</i>, <b>required</b>
</p><p>Specifies the language(s) that the arguments should be applied to. If a list of languages is given, the arguments are added to each of the corresponding compiler command lines. Note that there is no way to remove an argument set in this way. If you have an argument that is only used in a subset of targets, you have to specify it in per-target flags.</p>
<p><b>native</b> <i>bool</i>, default: false, since 0.48.0 <br/>
</p>
<p>A boolean specifying whether the arguments should be applied to the native or cross compilation. If `true` the arguments will only be used for native compilations. If `false` the arguments will only be used in cross compilations. If omitted, the flags are added to native compilations if compiling natively and cross compilations (only) when cross compiling.</p>
 <h3>add_project_link_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> add_project_link_arguments(
</p><p>Linker argument...,
<br/>
language:,
<br/>
native: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Adds project specific arguments to the linker command line.</p><p>Like <i>add_project_arguments</i> but the arguments are passed to the linker.</p> <p><b>VARARGS</b></p>
<p><b>Linker argument</b> <i>str</i>, 0...N times
</p><p>The linker arguments to add</p>

<p><b>KWARGS</b></p><p><b>language</b> <i>list[str]</i>, <b>required</b>
</p><p>Specifies the language(s) that the arguments should be applied to. If a list of languages is given, the arguments are added to each of the corresponding compiler command lines. Note that there is no way to remove an argument set in this way. If you have an argument that is only used in a subset of targets, you have to specify it in per-target flags.</p>
<p><b>native</b> <i>bool</i>, default: false, since 0.48.0 <br/>
</p>
<p>A boolean specifying whether the arguments should be applied to the native or cross compilation. If `true` the arguments will only be used for native compilations. If `false` the arguments will only be used in cross compilations. If omitted, the flags are added to native compilations if compiling natively and cross compilations (only) when cross compiling.</p>

<p><b>NOTES</b></p><p>You must pass always arguments individually `arg1, arg2, ...` rather than as a string `'arg1 arg2', ...`</p> <h3>add_test_setup()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> add_test_setup(
</p><p>name,
<br/>
env:,
<br/>
exclude_suites:,
<br/>
exe_wrapper:,
<br/>
gdb: <b>false</b>,
<br/>
is_default: <b>false</b>,
<br/>
timeout_multiplier: <b>1</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Add a custom test setup. This setup can be used to run the tests with a custom setup, for example under Valgrind.</p><p>To use the test setup, run `meson test --setup=<b>name</b>` inside the build dir.</p>
<p>Note that all these options are also available while running the `meson test` script for running tests instead of `ninja test` or `msbuild RUN_TESTS.vcxproj`, etc depending on the backend.</p> <p><b>POSARGS</b></p>
<p><b>name</b> <i>str</i>, <b>required</b>
</p><p>The name of the test setup</p>

<p><b>KWARGS</b></p><p><b>env</b> <i>env | list[str] | dict[str]</i>
</p><p>environment variables to set , such as `['NAME1=value1', 'NAME2=value2']`, or an <i>env</i> object which allows more sophisticated environment juggling. <b>(Since 0.52.0)</b> A dictionary is also accepted.</p>
<p><b>exclude_suites</b> <i>list[str]</i>, since 0.57.0 <br/>
</p>
<p>A list of test suites that should be excluded when using this setup. Suites specified in the `--suite` option to `meson test` will always run, overriding `add_test_setup` if necessary.</p>
<p><b>exe_wrapper</b> <i>list[str | external_program]</i> <br/>
</p>
<p>The command or script followed by the arguments to it</p>
<p><b>gdb</b> <i>bool</i>, default: false <br/>
</p>
<p>If `true`, the tests are also run under `gdb`</p>
<p><b>is_default</b> <i>bool</i>, default: false, since 0.49.0 <br/>
</p>
<p>Set whether this is the default test setup. If `true`, the setup will be used whenever `meson test` is run without the `--setup` option.</p>
<p><b>timeout_multiplier</b> <i>int</i>, default: 1 <br/>
</p>
<p>A number to multiply the test timeout with. <b>Since 0.57</b> if timeout_multiplier is `&lt;= 0` the test has infinite duration, in previous versions of Meson the test would fail with a timeout immediately.</p>
 <h3>alias_target()</h3>
<p><b>SYNOPSIS</b></p><p><i>alias_tgt</i> alias_target(target_name, Dep...)</p><p>since 0.52.0</p> <p><b>DESCRIPTION</b></p>
<p>This function creates a new top-level target. Like all top-level targets, this integrates with the selected backend. For instance, with you can run it as `meson compile target_name`. This is a dummy target that does not execute any command, but ensures that all dependencies are built. Dependencies can be any build target. Since 0.60.0, this includes <i>run_tgt</i>.</p><p><b>Since 1.6.0</b> passing a <i>both_libs</i> object builds both shared and static libraries.</p> <p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The name of the alias target</p>

<p><b>VARARGS</b></p><p><b>Dep</b> <i>tgt</i>, 1...N times
</p><p>The targets to depend on</p>
 <h3>assert()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> assert(condition, [message])</p>
<p><b>DESCRIPTION</b></p>
<p>Abort with an error message if `condition` evaluates to `false`.</p>
<p><b>POSARGS</b></p>
<p><b>condition</b> <i>bool</i>, <b>required</b>
</p><p>Abort if this evaluates to `false`</p>

<p><b>OPTARGS</b></p><p><b>message</b> <i>str</i>
</p><p>The error message to print.</p>

<p><b>NOTES</b></p><p>The `message` argument is optional since 0.53.0 and defaults to print the condition statement.</p> <h3>benchmark()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> benchmark(
</p><p>name,
<br/>
executable,
<br/>
args:,
<br/>
depends:,
<br/>
env:,
<br/>
priority: <b>0</b>,
<br/>
protocol: <b>'exitcode'</b>,
<br/>
should_fail: <b>false</b>,
<br/>
suite:,
<br/>
timeout: <b>30</b>,
<br/>
verbose: <b>false</b>,
<br/>
workdir:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Creates a benchmark item that will be run when the benchmark target is run. The behavior of this function is identical to <i>test</i> except for:</p><p>* benchmark() has no `is_parallel` keyword because benchmarks are not run in parallel <br/> * benchmark() does not automatically add the `MALLOC_PERTURB_` environment variable</p>
<p>Defined benchmarks can be run in a backend-agnostic way by calling `meson test --benchmark` inside the build dir, or by using backend-specific commands, such as `ninja benchmark` or `msbuild RUN_TESTS.vcxproj`.</p> <p><b>POSARGS</b></p>
<p><b>name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> test id</p>
<p><b>executable</b> <i>exe | jar | external_program | file | custom_tgt | custom_idx</i>, <b>required</b> <br/>
</p>
<p>The program to execute. <b>(Since 1.4.0)</b> A CustomTarget is also accepted.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str | file | build_tgt | custom_tgt | custom_idx | external_program]</i>
</p><p>Arguments to pass to the executable</p>
<p><b>depends</b> <i>list[build_tgt | custom_tgt]</i>, since 0.46.0 <br/>
</p>
<p>specifies that this test depends on the specified target(s), even though it does not take any of them as a command line argument. This is meant for cases where test finds those targets internally, e.g. plugins or globbing. Those targets are built before test is executed even if they have `build_by_default : false`.</p>
<p><b>env</b> <i>env | list[str] | dict[str]</i> <br/>
</p>
<p>environment variables to set, such as `['NAME1=value1', ´NAME2=value2']`, or an <i>env</i> object which allows more sophisticated environment juggling. <b>(Since 0.52.0)</b> A dictionary is also accepted.</p>
<p><b>priority</b> <i>int</i>, default: 0, since 0.52.0 <br/>
</p>
<p>specifies the priority of a test. Tests with a higher priority are <b>started</b> before tests with a lower priority. The starting order of tests with identical priorities is implementation-defined. The default priority is 0, negative numbers are permitted.</p>
<p><b>protocol</b> <i>str</i>, default: 'exitcode', since 0.50.0 <br/>
</p>
<p>specifies how the test results are parsed and can be one of `exitcode`, `tap`, or `gtest`. For more information about test harness protocol read <i>Unit Tests</i>[2]. The following values are accepted:</p><p>- `exitcode`: the executable's exit code is used by the test harness to record the outcome of the test). <br/> - `tap`: <i>Test Anything Protocol</i>[3]. <br/> - `gtest` <b>(since 0.55.0)</b>: for Google Tests. <br/> - `rust` <b>(since 0.56.0)</b>: for native rust tests</p> <p><b>should_fail</b> <i>bool</i>, default: false <br/>
</p>
<p>when true the test is considered passed if the executable returns a non-zero return value (i.e. reports an error)</p>
<p><b>suite</b> <i>str | list[str]</i> <br/>
</p>
<p>`'label'` (or list of labels `['label1', 'label2']`) attached to this test. The suite name is qualified by a (sub)project name resulting in `(sub)project_name:label`. In the case of a list of strings, the suite names will be `(sub)project_name:label1`, `(sub)project_name:label2`, etc.</p>
<p><b>timeout</b> <i>int</i>, default: 30 <br/>
</p>
<p>the amount of seconds the test is allowed to run, a test that exceeds its time limit is always considered failed, defaults to 30 seconds. <b>Since 0.57</b> if timeout is `&lt;= 0` the test has infinite duration, in previous versions of Meson the test would fail with a timeout immediately.</p>
<p><b>verbose</b> <i>bool</i>, default: false, since 0.62.0 <br/>
</p>
<p>if true, forces the test results to be logged as if `--verbose` was passed to `meson test`.</p>
<p><b>workdir</b> <i>str</i> <br/>
</p>
<p>absolute path that will be used as the working directory for the test</p>

<p><b>NOTES</b></p><p>Prior to 0.52.0 benchmark would warn that `depends` and `priority` were unsupported, this is incorrect.</p> <h3>both_libraries()</h3>
<p><b>SYNOPSIS</b></p><p><i>both_libs</i> both_libraries(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
&lt;lang&gt;_shared_args:,
<br/>
&lt;lang&gt;_static_args:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
darwin_versions:,
<br/>
dependencies:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
pic:,
<br/>
prelink:,
<br/>
rust_abi:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
soversion:,
<br/>
vala_args:,
<br/>
vala_shared_args:,
<br/>
vala_static_args:,
<br/>
version:,
<br/>
vs_module_defs:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>Builds both a static and shared library with the given sources. Positional and keyword arguments are otherwise the same as for <i>library</i>. Source files will be compiled only once and object files will be reused to build both shared and static libraries, unless `b_staticpic` user option or `pic` argument are set to false in which case sources will be compiled twice.</p>
<p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[4] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[5] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>&lt;lang&gt;_shared_args</b> <i>list[str]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a shared library</p>
<p><b>&lt;lang&gt;_static_args</b> <i>list[str]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a static library</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[6] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>darwin_versions</b> <i>str | int | list[str]</i>, since 0.48.0 <br/>
</p>
<p>Defines the `compatibility version` and `current version` for the dylib on macOS. If a list is specified, it must be either zero, one, or two elements. If only one element is specified or if it's not a list, the specified value will be used for setting both compatibility version and current version. If unspecified, the `soversion` will be used as per the aforementioned rules.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[7] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>pic</b> <i>bool</i>, since 0.36.0 <br/>
</p>
<p>Builds the library as positional independent code (so it can be linked into a shared library). This option has no effect on Windows and OS X since it doesn't make sense on Windows and PIC cannot be disabled on OS X.</p>
<p><b>prelink</b> <i>bool</i>, since 0.57.0 <br/>
</p>
<p>If `true` the object files in the target will be prelinked, meaning that it will contain only one prelinked object file rather than the individual object files.</p>
<p><b>rust_abi</b> <i>str</i>, since 1.3.0 <br/>
</p>
<p>Set the specific ABI to compile (when compiling rust). - 'rust' (default): Create a &quot;rlib&quot; or &quot;dylib&quot; crate depending on the library type being build.
<br/>
- 'c': Create a &quot;cdylib&quot; or &quot;staticlib&quot; crate depending on the library type being build.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[8] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>soversion</b> <i>str | int</i> <br/>
</p>
<p>A string or integer specifying the soversion of this shared library, such as `0`. On Linux and Windows this is used to set the soversion (or equivalent) in the filename. For example, if `soversion` is `4`, a Windows DLL will be called `foo-4.dll` and one of the aliases of the Linux shared library would be `libfoo.so.4`. If this is not specified, the first part of `version` is used instead (see below). For example, if `version` is `3.6.0` and `soversion` is not defined, it is set to `3`.</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>vala_shared_args</b> <i>list[str | file]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a shared library Like `vala_args`, <i>files</i> is allowed in addition to string</p>
<p><b>vala_static_args</b> <i>list[str | file]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a static library Like `vala_args`, <i>files</i> is allowed in addition to string</p>
<p><b>version</b> <i>str</i> <br/>
</p>
<p>A string specifying the version of this shared library, such as `1.1.0`. On Linux and OS X, this is used to set the shared library version in the filename, such as `libfoo.so.1.1.0` and `libfoo.1.1.0.dylib`. If this is not specified, `soversion` is used instead (see above).</p>
<p><b>vs_module_defs</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Specify a Microsoft module definition file for controlling symbol exports, etc., on platforms where that is possible (e.g. Windows).</p><p><b>(Since 1.3.0)</b> <i>custom_idx</i> are supported</p> <p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[9] for the full list.</p>
 <h3>build_target()</h3>
<p><b>SYNOPSIS</b></p><p><i>build_tgt</i> build_target(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
&lt;lang&gt;_shared_args:,
<br/>
&lt;lang&gt;_static_args:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
darwin_versions:,
<br/>
dependencies:,
<br/>
export_dynamic:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implib:,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
java_resources:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
main_class:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
pic:,
<br/>
pie:,
<br/>
prelink:,
<br/>
rust_abi:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
soversion:,
<br/>
target_type:,
<br/>
vala_args:,
<br/>
vala_shared_args:,
<br/>
vala_static_args:,
<br/>
version:,
<br/>
vs_module_defs:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Creates a build target whose type can be set dynamically with the `target_type` keyword argument.</p><p>`target_type` may be set to one of:</p>
<p>- `executable` (see <i>executable</i>) <br/> - `shared_library` (see <i>shared_library</i>) <br/> - `shared_module` (see <i>shared_module</i>) <br/> - `static_library` (see <i>static_library</i>) <br/> - `both_libraries` (see <i>both_libraries</i>) <br/> - `library` (see <i>library</i>) <br/> - `jar` (see <i>jar</i>)*</p>
<p>This declaration:</p>
<p>executable(&lt;arguments and keyword arguments&gt;)
</p><p>is equivalent to this:</p><p>build_target(&lt;arguments and keyword arguments&gt;, target_type : 'executable')
</p><p>The lists for the kwargs (such as `sources`, `objects`, and `dependencies`) are always flattened, which means you can freely nest and add lists while creating the final list.</p><p>The returned object also has methods that are documented in <i>build_tgt</i>.</p>
<p>*&quot;jar&quot; is deprecated because it is fundamentally a different thing than the other build_target types.</p> <p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[3] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[4] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>&lt;lang&gt;_shared_args</b> <i>list[str]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a shared library</p>
<p><b>&lt;lang&gt;_static_args</b> <i>list[str]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a static library</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>darwin_versions</b> <i>str | int | list[str]</i>, since 0.48.0 <br/>
</p>
<p>Defines the `compatibility version` and `current version` for the dylib on macOS. If a list is specified, it must be either zero, one, or two elements. If only one element is specified or if it's not a list, the specified value will be used for setting both compatibility version and current version. If unspecified, the `soversion` will be used as per the aforementioned rules.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>export_dynamic</b> <i>bool</i>, since 0.45.0 <br/>
</p>
<p>when set to true causes the target's symbols to be
<br/> dynamically exported, allowing modules built using the
<br/> <i>shared_module</i> function to refer to functions,
<br/> variables and other symbols defined in the executable itself. Implies
<br/> the `implib` argument.</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[6] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implib</b> <i>bool | str</i>, since 0.42.0 <br/>
</p>
<p>When set to true, an import library is generated for the executable (the name of the import library is based on <b>exe_name</b>). Alternatively, when set to a string, that gives the base name for the import library. The import library is used when the returned build target object appears in `link_with:` elsewhere. Only has any effect on platforms where that is meaningful (e.g. Windows). Implies the `export_dynamic` argument.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>java_resources</b> <i>structured_src</i>, since 0.62.0 <br/>
</p>
<p>Resources to be added to the jar</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>main_class</b> <i>str</i> <br/>
</p>
<p>Main class for running the built jar</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>pic</b> <i>bool</i>, since 0.36.0 <br/>
</p>
<p>Builds the library as positional independent code (so it can be linked into a shared library). This option has no effect on Windows and OS X since it doesn't make sense on Windows and PIC cannot be disabled on OS X.</p>
<p><b>pie</b> <i>bool</i>, since 0.49.0 <br/>
</p>
<p>Build a position-independent executable.</p>
<p><b>prelink</b> <i>bool</i>, since 0.57.0 <br/>
</p>
<p>If `true` the object files in the target will be prelinked, meaning that it will contain only one prelinked object file rather than the individual object files.</p>
<p><b>rust_abi</b> <i>str</i>, since 1.3.0 <br/>
</p>
<p>Set the specific ABI to compile (when compiling rust). - 'rust' (default): Create a &quot;rlib&quot; or &quot;dylib&quot; crate depending on the library type being build.
<br/>
- 'c': Create a &quot;cdylib&quot; or &quot;staticlib&quot; crate depending on the library type being build.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[7] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>soversion</b> <i>str | int</i> <br/>
</p>
<p>A string or integer specifying the soversion of this shared library, such as `0`. On Linux and Windows this is used to set the soversion (or equivalent) in the filename. For example, if `soversion` is `4`, a Windows DLL will be called `foo-4.dll` and one of the aliases of the Linux shared library would be `libfoo.so.4`. If this is not specified, the first part of `version` is used instead (see below). For example, if `version` is `3.6.0` and `soversion` is not defined, it is set to `3`.</p>
<p><b>target_type</b> <i>str</i> <br/>
</p>
<p>The actual target type to build</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>vala_shared_args</b> <i>list[str | file]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a shared library Like `vala_args`, <i>files</i> is allowed in addition to string</p>
<p><b>vala_static_args</b> <i>list[str | file]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a static library Like `vala_args`, <i>files</i> is allowed in addition to string</p>
<p><b>version</b> <i>str</i> <br/>
</p>
<p>A string specifying the version of this shared library, such as `1.1.0`. On Linux and OS X, this is used to set the shared library version in the filename, such as `libfoo.so.1.1.0` and `libfoo.1.1.0.dylib`. If this is not specified, `soversion` is used instead (see above).</p>
<p><b>vs_module_defs</b> <i>str | file | custom_tgt | custom_idx</i>, since 1.3.0 <br/>
</p>
<p>Specify a Microsoft module definition file for controlling symbol exports, etc., on platforms where that is possible (e.g. Windows).</p><p>This can be used to expose which functions a shared_module loaded by an executable will be allowed to use.</p> <p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[8] for the full list.</p>
 <h3>configuration_data()</h3>
<p><b>SYNOPSIS</b></p><p><i>cfg_data</i> configuration_data([data])</p>
<p><b>DESCRIPTION</b></p>
<p>Creates an empty configuration object. You should add your configuration with the <i>cfg_data</i> method calls and finally use it in a call to <i>configure_file</i>.</p>
<p><b>OPTARGS</b></p>
<p><b>data</b> <i>dict[str | bool | int]</i>, since 0.49.0
</p><p>Optional dictionary to specify an initial data set. If provided, each key/value pair is added into the <i>cfg_data</i> object as if the <i>cfg_data.set</i> method was called for each of them.</p>
 <h3>configure_file()</h3>
<p><b>SYNOPSIS</b></p><p><i>file</i> configure_file(
</p><p>capture: <b>false</b>,
<br/>
command:,
<br/>
configuration:,
<br/>
copy: <b>false</b>,
<br/>
depfile:,
<br/>
encoding: <b>'utf-8'</b>,
<br/>
format: <b>'meson'</b>,
<br/>
input:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_tag:,
<br/>
macro_name:,
<br/>
output:,
<br/>
output_format:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>This function can run in three modes depending on the keyword arguments passed to it.</p><p>When a <i>cfg_data</i> object is passed to the `configuration:` keyword argument, it takes a template file as the `input:` (optional) and produces the `output:` (required) by substituting values from the configuration data as detailed in <i>the</i> <i>configuration file documentation</i>[10]. <b>(since 0.49.0)</b> A dictionary can be passed instead of a <i>cfg_data</i> object.</p>
<p>When a list of strings is passed to the `command:` keyword argument, it takes any source or configured file as the `input:` and assumes that the `output:` is produced when the specified command is run.</p>
<p><b>(since 0.47.0)</b> When the `copy:` keyword argument is set to `true`, this function will copy the file provided in `input:` to a file in the build directory with the name `output:` in the current directory.</p> <p><b>KWARGS</b></p>
<p><b>capture</b> <i>bool</i>, default: false, since 0.41.0
</p><p>When this argument is set to true, Meson captures `stdout` of the `command` and writes it to the target file specified as `output`.</p>
<p><b>command</b> <i>list[str | file | compiler | external_program | exe]</i> <br/>
</p>
<p>As explained above, if specified, Meson does not create the file itself but rather runs the specified command, which allows you to do fully custom file generation. <b>(since 0.52.0)</b> The command can contain file objects and more than one file can be passed to the `input` keyword argument, see <i>custom_target</i> for details about string substitutions.</p>
<p><b>configuration</b> <i>cfg_data | dict[str | int | bool]</i> <br/>
</p>
<p>As explained above, when passed this will provide the replacement data for the input file (if provided) or key value pairs to be written to the output.</p>
<p><b>copy</b> <i>bool</i>, default: false, since 0.47.0 <br/>
</p>
<p>As explained above, if specified Meson only copies the file from input to output.</p>
<p><b>depfile</b> <i>str</i>, since 0.52.0 <br/>
</p>
<p>A dependency file that the command can write listing all the additional files this target depends on. A change in any one of these files triggers a reconfiguration.</p>
<p><b>encoding</b> <i>str</i>, default: 'utf-8', since 0.47.0 <br/>
</p>
<p>Set the file encoding for the input and output file. The supported encodings are those of python3, see <i>standard-encodings</i>[11].</p>
<p><b>format</b> <i>str</i>, default: 'meson', since 0.46.0 <br/>
</p>
<p>The format of defines. It defaults to `'meson'`, and so substitutes `#mesondefine` statements and variables surrounded by `@` characters, you can also use `'cmake'` to replace `#cmakedefine` statements and variables with the `${variable}` syntax. Finally you can use `'cmake@'` in which case substitutions will apply on `#cmakedefine` statements and variables with the `@variable@` syntax.</p>
<p><b>input</b> <i>str | file</i> <br/>
</p>
<p>The input file name. If it's not specified in configuration mode, all the variables in the `configuration:` object (see above) are written to the `output:` file.</p>
<p><b>install</b> <i>bool</i>, default: false, since 0.50.0 <br/>
</p>
<p>When true, this generated file is installed during the install step, and `install_dir` must be set and not empty. When false, this generated file is not installed regardless of the value of `install_dir`. When omitted it defaults to true when `install_dir` is set and not empty, false otherwise.</p>
<p><b>install_dir</b> <i>str | bool</i> <br/>
</p>
<p>The subdirectory to install the generated file to (e.g. `share/myproject`), if omitted or given the value of empty string, the file is not installed.</p>
<p><b>install_mode</b> <i>list[str | int | bool]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default the file has no install tag which means it is not being installed when `--tags` argument is specified.</p>
<p><b>macro_name</b> <i>str</i>, since 1.3.0 <br/>
</p>
<p>When specified, macro guards will be used instead of '#pragma once'. The macro guard name will be the specified name.</p>
<p><b>output</b> <i>str</i> <br/>
</p>
<p>The output file name. <b>(since 0.41.0)</b> may contain `@PLAINNAME@` or `@BASENAME@` substitutions, as well as <b>(since 1.5.0)</b> their indexed versions, like `@PLAINNAME0@` or `@BASENAME0@`. In configuration mode, the permissions of the input file (if it is specified) are copied to the output file.</p>
<p><b>output_format</b> <i>str</i>, since 0.47.0 <br/>
</p>
<p>The format of the output to generate when no input was specified. It defaults to `c`, in which case preprocessor directives will be prefixed with `#`, you can also use `nasm`, in which case the prefix will be `%`. <b>(since 1.3.0)</b> `json` format can also be used.</p>

<p><b>WARNINGS</b></p><p>the `install_mode` kwarg ignored integer values between 0.62 -- 1.1.0.</p> <h3>custom_target()</h3>
<p><b>SYNOPSIS</b></p><p><i>custom_tgt</i> custom_target(
</p><p>[name],
<br/>
build_always:,
<br/>
build_always_stale: <b>false</b>,
<br/>
build_by_default:,
<br/>
capture: <b>false</b>,
<br/>
command:,
<br/>
console:,
<br/>
depend_files:,
<br/>
depends:,
<br/>
depfile:,
<br/>
env:,
<br/>
feed: <b>false</b>,
<br/>
input:,
<br/>
install:,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_tag:,
<br/>
output:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Create a custom top level build target. The only positional argument is the name of this target and cannot contain path separators (`/` or ``). The name of custom target might not be used by every backends, for instance with the Ninja backend, `subdir/meson.build` containing the example below, `ninja -C builddir foo` or `ninja -C builddir subdir/foo` won't work, it is instead `ninja -C builddir subdir/file.txt`. However, `meson compile subdir/foo` is accepted.</p><p>custom_target('foo', output: 'file.txt', ...)
</p><p><b>Since 0.60.0</b> the name argument is optional and defaults to the basename of the first output (`file.txt` in the example above).</p><p>The list of strings passed to the `command` keyword argument accept the following special string substitutions:</p>
<p>- `@INPUT@`: the full path to the input passed to `input`. If more than one input is specified, all of them will be substituted as separate arguments only if the command uses `'@INPUT@'` as a standalone-argument. For instance, this would not work: `command : ['cp', './@INPUT@']`, but this would: `command : ['cp', '@INPUT@']`. <br/> - `@OUTPUT@`: the full path to the output passed to `output`. If more than one outputs are specified, the behavior is the same as `@INPUT@`. <br/> - `@INPUT0@` `@INPUT1@` `...`: the full path to the input with the specified array index in `input` <br/> - `@OUTPUT0@` `@OUTPUT1@` `...`: the full path to the output with the specified array index in `output` <br/> - `@OUTDIR@`: the full path to the directory where the output(s) must be written <br/> - `@DEPFILE@`: the full path to the dependency file passed to `depfile` <br/> - `@PLAINNAME@`: the input filename, without a path <br/> - `@PLAINNAME0@` `@PLAINNAME1@` `...` <b>(since 1.5.0)</b>: the input filename without a path, with the specified array index in `input` <br/> - `@BASENAME@`: the input filename, with extension removed <br/> - `@BASENAME0@` `@BASENAME1@` `...` <b>(since 1.5.0)</b>: the input filename with extension removed, with the specified array index in `input` <br/> - `@PRIVATE_DIR@` <b>(since 0.50.1)</b>: path to a directory where the custom target must store all its intermediate files. <br/> - `@SOURCE_ROOT@`: the path to the root of the source tree. Depending on the backend, this may be an absolute or a relative to current workdir path. <br/> - `@BUILD_ROOT@`: the path to the root of the build tree. Depending on the backend, this may be an absolute or a relative to current workdir path. <br/> - `@CURRENT_SOURCE_DIR@`: this is the directory where the currently processed meson.build is located in. Depending on the backend, this may be an absolute or a relative to current workdir path.</p>
<p><b>(since 0.47.0)</b> The `depfile` keyword argument also accepts the `@BASENAME@` and `@PLAINNAME@` substitutions.</p>
<p>The returned object also has methods that are documented in <i>custom_tgt</i>.</p> <p><b>OPTARGS</b></p>
<p><b>name</b> <i>str</i>
</p><p>The <b>unique</b> id of the custom target</p><p>This posarg is optional <b>since 0.60.0</b>. It defaults to the basename of the first output.</p> 
<p><b>KWARGS</b></p><p><b>build_always</b> <i>bool</i>, <b>deprecated</b> since 0.47.0
</p><p>If `true` this target is always considered out of date and is rebuilt every time. Equivalent to setting both `build_always_stale` and `build_by_default` to true.</p>
<p><b>build_always_stale</b> <i>bool</i>, default: false, since 0.47.0 <br/>
</p>
<p>If `true` the target is always considered out of date. Useful for things such as build timestamps or revision control tags. The associated command is run even if the outputs are up to date.</p>
<p><b>build_by_default</b> <i>bool</i>, since 0.38.0 <br/>
</p>
<p>Causes, when set to true, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `false`.</p><p><b>(since 0.50.0)</b> If `build_by_default` is explicitly set to false, `install` will no longer override it. If `build_by_default` is not set, `install` will still determine its default.</p> <p><b>capture</b> <i>bool</i>, default: false <br/>
</p>
<p>There are some compilers that can't be told to write their output to a file but instead write it to standard output. When this argument is set to true, Meson captures `stdout` and writes it to the target file. Note that your command argument list may not contain `@OUTPUT@` when capture mode is active.</p>
<p><b>command</b> <i>list[str | file | exe | external_program | custom_tgt | build_tgt | custom_idx]</i> <br/>
</p>
<p>Command to run to create outputs from inputs. The command may be strings or the return value of functions that return file-like objects such as <i>find_program</i>, <i>executable</i>, <i>configure_file</i>, <i>files</i>, <i>custom_target</i>, etc. Meson will automatically insert the appropriate dependencies on targets and files listed in this keyword argument. Note: always specify commands in array form `['commandname', ´-arg1', '-arg2']` rather than as a string `'commandname -arg1 -arg2'` as the latter will <b>not</b> work.</p>
<p><b>console</b> <i>bool</i>, since 0.48.0 <br/>
</p>
<p>Keyword argument conflicts with `capture`, and is meant for commands that are resource-intensive and take a long time to finish. With the Ninja backend, setting this will add this target to <i>Ninja's `console` pool</i>[12], which has special properties such as not buffering stdout and serializing all targets in this pool.</p>
<p><b>depend_files</b> <i>list[str | file]</i> <br/>
</p>
<p>files (<i>str</i>, <i>file</i>, or the return value of <i>configure_file</i> that this target depends on but are not listed in the `command` keyword argument. Useful for adding regen dependencies.</p>
<p><b>depends</b> <i>list[build_tgt | custom_tgt | custom_idx]</i> <br/>
</p>
<p>Specifies that this target depends on the specified target(s), even though it does not take any of them as a command line argument. This is meant for cases where you have a tool that e.g. does globbing internally. Usually you should just put the generated sources as inputs and Meson will set up all dependencies automatically (custom_idx was unavailable as a type between 0.60 and 1.4.0).</p>
<p><b>depfile</b> <i>str</i> <br/>
</p>
<p>A dependency file that the command can write listing all the additional files this target depends on, for example a C compiler would list all the header files it included, and a change in any one of these files triggers a recompilation.</p><p><b>(since 0.47.0)</b> the `@BASENAME@` and `@PLAINNAME@` substitutions are also accepted.</p> <p><b>env</b> <i>env | list[str] | dict[str]</i>, since 0.57.0 <br/>
</p>
<p>environment variables to set, such as `{'NAME1': 'value1', 'NAME2': 'value2'}` or `['NAME1=value1', 'NAME2=value2']`, or an <i>env</i> object which allows more sophisticated environment juggling.</p>
<p><b>feed</b> <i>bool</i>, default: false, since 0.59.0 <br/>
</p>
<p>There are some compilers that can't be told to read their input from a file and instead read it from standard input. When this argument is set to `true`, Meson feeds the input file to `stdin`. Note that your argument list may not contain `@INPUT@` when feed mode is active.</p>
<p><b>input</b> <i>list[str | file | build_tgt | custom_idx | custom_tgt | external_program | extracted_obj | generated_list]</i> <br/>
</p>
<p>List of source files. <b>(since 0.41.0)</b> the list is flattened.</p>
<p><b>install</b> <i>bool</i> <br/>
</p>
<p>When true, one or more files of this target are installed during the install step (see `install_dir` for details).</p>
<p><b>install_dir</b> <i>bool | str | list[bool | str]</i> <br/>
</p>
<p>If only one install_dir is provided, all outputs are installed there. <b>Since 0.40.0</b> Allows you to specify the installation directory for each corresponding output. For example:</p><p>custom_target('different-install-dirs',
<br/> output : ['first.file', 'second.file'],
<br/> install : true,
<br/> install_dir : ['somedir', 'otherdir'])
</p><p>This would install `first.file` to `somedir` and `second.file` to `otherdir`.</p><p>To only install some outputs, pass `false` for the outputs that you don't want installed. For example:</p>
<p><br/> custom_target('only-install-second',
<br/> output : ['first.file', 'second.file'],
<br/> install : true,
<br/> install_dir : [false, 'otherdir'])
</p><p>This would install `second.file` to `otherdir` and not install `first.file`.</p>
<p><b>install_mode</b> <i>list[str | int | bool]</i>, since 0.47.0 <br/>
</p>
<p>The file mode and optionally the owner/uid and group/gid. See the `install_mode` kwarg of <i>install_data</i> for more information.</p>
<p><b>install_tag</b> <i>list[str | bool]</i>, since 0.60.0 <br/>
</p>
<p>A list of strings, one per output, used by the `meson install --tags` command to install only a subset of the files.</p><p>By default all outputs have no install tag which means they are not being installed when `--tags` argument is specified. If only one tag is specified, it is assumed that all outputs have the same tag. `false` can be used for outputs that have no tag or are not installed.</p> <p><b>output</b> <i>list[str]</i> <br/>
</p>
<p>List of output files.</p>

<p><b>NOTES</b></p><p>Assuming that `command:` is executed by a POSIX `sh` shell is not portable, notably to Windows. Instead, consider using a `native: true` <i>executable</i>, or a python script.</p><p><b>WARNINGS</b></p><p>the `install_mode` kwarg ignored integer values between 0.60.0 -- 1.1.0.</p> <h3>debug()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> debug(message, msg...)</p><p>since 0.63.0</p> <p><b>DESCRIPTION</b></p>
<p>Write the argument string to the meson build log.</p>
<p><b>POSARGS</b></p>
<p><b>message</b> <i>str | int | bool | list[str | int | bool] | dict[str | int | bool]</i>, <b>required</b>
</p><p>The message to print</p>

<p><b>VARARGS</b></p><p><b>msg</b> <i>str | int | bool | list[str | int | bool] | dict[str | int | bool]</i>, 0...N times
</p><p>Additional parameters will be separated by spaces</p>
 <h3>declare_dependency()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> declare_dependency(
</p><p>compile_args:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
dependencies:,
<br/>
extra_files:,
<br/>
include_directories:,
<br/>
link_args:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
objects:,
<br/>
sources:,
<br/>
variables:,
<br/>
version:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>This function returns a <i>dep</i> object that behaves like the return value of <i>dependency</i> but is internal to the current build. One use case for this is in subprojects. This allows a subproject to easily specify how it should be used. This makes it interchangeable with the same dependency that is provided externally by the system. Another common use case is to declare project targets as dependencies so they may be used as dependencies of other build targets.</p>
<p><b>KWARGS</b></p>
<p><b>compile_args</b> <i>list[str]</i>
</p><p>Compile arguments to use.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>str | int | list[str | int]</i>, since 0.62.0 <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>Other dependencies needed to use this dependency.</p>
<p><b>extra_files</b> <i>list[str | file]</i>, since 1.2.0 <br/>
</p>
<p>extra files to add to targets. mostly used for IDE integration.</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>the directories to add to header search path, must be <i>inc</i> objects or <b>(since 0.50.0)</b> plain strings.</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Link arguments to use.</p>
<p><b>link_whole</b> <i>list[lib]</i>, since 0.46.0 <br/>
</p>
<p>Libraries to link fully, same as <i>executable</i>.</p>
<p><b>link_with</b> <i>list[lib]</i> <br/>
</p>
<p>Libraries to link against.</p>
<p><b>objects</b> <i>list[extracted_obj]</i>, since 1.1.0 <br/>
</p>
<p>a list of object files, to be linked directly into the targets that use the dependency.</p>
<p><b>sources</b> <i>list[str | file | custom_tgt | custom_idx | generated_list]</i> <br/>
</p>
<p>sources to add to targets (or generated header files that should be built before sources including them are built)</p>
<p><b>variables</b> <i>dict[str] | list[str]</i>, since 0.54.0 <br/>
</p>
<p>a dictionary of arbitrary strings, this is meant to be used in subprojects where special variables would be provided via cmake or pkg-config. <b>since 0.56.0</b> it can also be a list of `'key=value'` strings.</p>
<p><b>version</b> <i>str</i> <br/>
</p>
<p>the version of this dependency, such as `1.2.3`. Defaults to the project version.</p>
 <h3>dependency()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> dependency(
</p><p>names...,
<br/>
allow_fallback:,
<br/>
default_options:,
<br/>
disabler: <b>false</b>,
<br/>
fallback:,
<br/>
include_type: <b>'preserve'</b>,
<br/>
language:,
<br/>
method: <b>'auto'</b>,
<br/>
native: <b>false</b>,
<br/>
not_found_message:,
<br/>
required: <b>true</b>,
<br/>
static:,
<br/>
version:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Finds an external dependency (usually a library installed on your system) with the given name with `pkg-config` and <i>with</i> <i>CMake</i>[13] if `pkg-config` fails. Additionally, frameworks (OSX only) and <i>library-specific fallback detection</i> <i>logic</i>[14] are also supported.</p><p><b>Since 0.60.0</b> more than one name can be provided, they will be tried in order and the first name to be found will be used. The fallback subproject will be used only if none of the names are found on the system. Once one of the name has been found, all other names are added into the cache so subsequent calls for any of those name will return the same value. This is useful in case a dependency could have different names, such as `png` and `libpng`.</p>
<p><b> Since </b>0.64.0* a dependency fallback can be provided by WrapDB. Simply download the database locally using `meson wrap update-db` command and Meson will automatically fallback to subprojects provided by WrapDB if the dependency is not found on the system and the project does not ship their own `.wrap` file.</p>
<p>Dependencies can also be resolved in two other ways:</p>
<p>* if the same name was used in a `meson.override_dependency` prior to the call to `dependency`, the overriding dependency will be returned unconditionally; that is, the overriding dependency will be used independent of whether an external dependency is installed in the system. Typically, `meson.override_dependency` will have been used by a subproject.</p>
<p>* by a fallback subproject which, if needed, will be brought into the current build specification as if <i>`subproject()`</i> had been called. The subproject can be specified with the `fallback` argument. Alternatively, if the `fallback` argument is absent, <b>since 0.55.0</b> Meson can automatically identify a subproject as a fallback if a wrap file <i>provides</i>[15] the dependency, or if a subproject has the same name as the dependency. In the latter case, the subproject must use `meson.override_dependency` to specify the replacement, or Meson will report a hard error. See the <i>Wrap documentation</i>[14] for more details. This automatic search can be controlled using the `allow_fallback` keyword argument.</p>
<p>If `dependency_name` is `''`, the dependency is always not found. So with `required: false`, this always returns a dependency object for which the `found()` method returns `false`, and which can be passed like any other dependency to the `dependencies:` keyword argument of a `build_target`. This can be used to implement a dependency which is sometimes not required e.g. in some branches of a conditional, or with a `fallback:` kwarg, can be used to declare an optional dependency that only looks in the specified subproject, and only if that's allowed by `--wrap-mode`.</p>
<p>The returned object <i>dep</i> also has additional methods.</p> <p><b>VARARGS</b></p>
<p><b>names</b> <i>str</i>, 1...N times, since 0.60.0
</p><p>The names of the dependency to look up. The dependencies are looked up in the order they are provided here. The first found dependency will then be used. The fallback subproject will be used only if none of the names are found on the system. Once one of the name has been found, all other names are added into the cache so subsequent calls for any of those name will return the same value. This is useful in case a dependency could have different names, such as `png` and `libpng`.</p><p><b></b>NOTE:<b></b> Before <b>0.60.0</b> only a single dependency name was allowed.</p> 
<p><b>KWARGS</b></p><p><b>allow_fallback</b> <i>bool</i>, since 0.56.0
</p><p>Specifies whether Meson should automatically pick a fallback subproject in case the dependency is not found in the system. If `true` and the dependency is not found on the system, Meson will fallback to a subproject that provides this dependency. If `false`, Meson will not fallback even if a subproject provides this dependency. By default, Meson will do so if `required` is `true` or <i>`enabled`</i>[0]; see the <i>Wrap</i> <i>documentation</i>[14] for more details.</p>
<p><b>default_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.38.0 <br/>
</p>
<p>An array of default option values that override those set in the subproject's `meson.options` (like `default_options` in <i>project</i>, they only have effect when Meson is run for the first time, and command line arguments override any default options in build files) <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>disabler</b> <i>bool</i>, default: false, since 0.49.0 <br/>
</p>
<p>Returns a <i>disabler</i> object instead of a not-found dependency if this kwarg is set to `true` and the dependency couldn't be found.</p>
<p><b>fallback</b> <i>list[str] | str</i> <br/>
</p>
<p>Manually specifies a subproject fallback to use in case the dependency is not found in the system. This is useful if the automatic search is not applicable or if you want to support versions of Meson older than 0.55.0. If the value is an array `['subproj_name', 'subproj_dep']`, the first value is the name of the subproject and the second is the variable name in that subproject that contains a dependency object such as the return value of <i>declare_dependency</i> or <i>dependency</i>, etc. Note that this means the fallback dependency may be a not-found dependency, in which case the value of the `required:` kwarg will be obeyed. <b>Since 0.54.0</b> the value can be a single string, the subproject name; in this case the subproject must use `meson.override_dependency('dependency_name', subproj_dep)` to specify the dependency object used in the superproject. If the value is an empty list, it has the same effect as `allow_fallback: false`.</p>
<p><b>include_type</b> <i>str</i>, default: 'preserve', since 0.52.0 <br/>
</p>
<p>An enum flag, marking how the dependency flags should be converted. Supported values are `'preserve'`, `'system'` and `'non-system'`. System dependencies may be handled differently on some platforms, for instance, using `-isystem` instead of `-I`, where possible. If `include_type` is set to `'preserve'`, no additional conversion will be performed.</p>
<p><b>language</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>Defines what language-specific dependency to find if it's available for multiple languages.</p>
<p><b>method</b> <i>str</i>, default: 'auto', since 0.40.0 <br/>
</p>
<p>Defines the way the dependency is detected, the default is `auto` but can be overridden to be e.g. `qmake` for Qt development, and <i>different dependencies support different values</i>[16] for this (though `auto` will work on all of them)</p>
<p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>If set to `true`, causes Meson to find the dependency on the build machine system rather than the host system (i.e. where the cross compiled binary will run on), usually only needed if you build a tool to be used during compilation.</p>
<p><b>not_found_message</b> <i>str</i>, since 0.50.0 <br/>
</p>
<p>An optional string that will be printed as a <i>message</i> if the dependency was not found.</p>
<p><b>required</b> <i>bool | feature</i>, default: true <br/>
</p>
<p>When set to `false`, Meson will proceed with the build even if the dependency is not found.</p><p>When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
<p><b>(since 0.47.0)</b> The value of a `feature` option can also be passed.</p> <p><b>static</b> <i>bool</i> <br/>
</p>
<p>Tells the dependency provider to try to get static libraries instead of dynamic ones (note that this is not supported by all dependency backends)</p><p><b>Since 0.60.0</b> it also sets `default_library` option accordingly on the fallback subproject if it was not set explicitly in `default_options` keyword argument.</p>
<p><b>Since 0.63.0</b> when the `prefer_static` option is set to `true` the default value is `true` otherwise the default value is `false`.</p> <p><b>version</b> <i>list[str] | str</i>, since 0.37.0 <br/>
</p>
<p>Specifies the required version, a string containing a comparison operator followed by the version string, examples include `&gt;1.0.0`, `&lt;=2.3.5` or `3.1.4` for exact matching. You can also specify multiple restrictions by passing a list to this keyword argument, such as: `['&gt;=3.14.0', '&lt;=4.1.0']`. These requirements are never met if the version is unknown.</p>

<p><b>NOTES</b></p><p>This function supports additional <i>library-specific</i>[13] keyword arguments that may also be accepted (e.g. `modules` specifies submodules to use for dependencies such as Qt5 or Boost. `components` allows the user to manually add CMake `COMPONENTS` for the `find_package` lookup)</p> <h3>disabler()</h3>
<p><b>SYNOPSIS</b></p><p><i>disabler</i> disabler()</p><p>since 0.44.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a <i>disabler</i> object.</p>
 <h3>environment()</h3>
<p><b>SYNOPSIS</b></p><p><i>env</i> environment([env], method:, separator:)</p><p>since 0.35.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns an empty <i>env</i> object.</p>
<p><b>OPTARGS</b></p>
<p><b>env</b> <i>str | list[str] | dict[str] | dict[list[str]]</i>, since 0.52.0
</p><p>If provided, each key/value pair is added into the <i>env</i> object as if <i>env.set</i> method was called for each of them. Since <b>0.62.0</b> list of strings is allowed in dictionary values. In that case values are joined using the separator.</p>

<p><b>KWARGS</b></p><p><b>method</b> <i>str</i>, since 0.62.0
</p><p>Must be one of 'set', 'prepend', or 'append' (defaults to 'set'). Controls if initial values defined in the first positional argument are prepended, appended or replace the current value of the environment variable.</p>
<p><b>separator</b> <i>str</i>, since 0.62.0 <br/>
</p>
<p>The separator to use for the initial values defined in the first positional argument. If not explicitly specified, the default path separator for the host operating system will be used, i.e. ';' for Windows and ':' for UNIX/POSIX systems.</p>
 <h3>error()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> error(message, msg...)</p>
<p><b>DESCRIPTION</b></p>
<p>Print the argument string and halts the build process.</p>
<p><b>POSARGS</b></p>
<p><b>message</b> <i>str</i>, <b>required</b>
</p><p>The message to print</p>

<p><b>VARARGS</b></p><p><b>msg</b> <i>str</i>, 0...N times, since 0.58.0
</p><p>Additional parameters will be separated by spaces</p>
 <h3>executable()</h3>
<p><b>SYNOPSIS</b></p><p><i>exe</i> executable(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
dependencies:,
<br/>
export_dynamic:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implib:,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
pie:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
vala_args:,
<br/>
vs_module_defs:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Creates a new executable. The first argument specifies its name and the remaining positional arguments define the input files to use.</p><p>The lists for the kwargs (such as `sources`, `objects`, and `dependencies`) are always flattened, which means you can freely nest and add lists while creating the final list.</p>
<p>The returned object also has methods that are documented in <i>exe</i>.</p>
<p><b>Since 1.3.0</b> executable names can be the same across multiple targets as long as they each have a different `name_suffix`.</p> <p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[3] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[4] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>export_dynamic</b> <i>bool</i>, since 0.45.0 <br/>
</p>
<p>when set to true causes the target's symbols to be
<br/> dynamically exported, allowing modules built using the
<br/> <i>shared_module</i> function to refer to functions,
<br/> variables and other symbols defined in the executable itself. Implies
<br/> the `implib` argument.</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[6] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implib</b> <i>bool | str</i>, since 0.42.0 <br/>
</p>
<p>When set to true, an import library is generated for the executable (the name of the import library is based on <b>exe_name</b>). Alternatively, when set to a string, that gives the base name for the import library. The import library is used when the returned build target object appears in `link_with:` elsewhere. Only has any effect on platforms where that is meaningful (e.g. Windows). Implies the `export_dynamic` argument.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>pie</b> <i>bool</i>, since 0.49.0 <br/>
</p>
<p>Build a position-independent executable.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[7] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>vs_module_defs</b> <i>str | file | custom_tgt | custom_idx</i>, since 1.3.0 <br/>
</p>
<p>Specify a Microsoft module definition file for controlling symbol exports, etc., on platforms where that is possible (e.g. Windows).</p><p>This can be used to expose which functions a shared_module loaded by an executable will be allowed to use.</p> <p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[8] for the full list.</p>

<p><b>WARNINGS</b></p><p>The `link_language` kwarg was broken until 0.55.0</p> <h3>files()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[file]</i> files(file...)</p>
<p><b>DESCRIPTION</b></p>
<p>This command takes the strings given to it in arguments and returns corresponding File objects that you can use as sources for build targets. The difference is that file objects remember the subdirectory they were defined in and can be used anywhere in the source tree.</p>
<p><b>VARARGS</b></p>
<p><b>file</b> <i>str</i>, 0...N times
</p><p>Path to the file.</p>

<p><b>EXAMPLE</b></p><p>As an example suppose you have source file `foo.cpp` in subdirectory `bar1` and you would like to use it in a build target that is defined in `bar2`. To make this happen you first create the object in `bar1` like this:</p><p><br/> foofile = files('foo.cpp')
</p><p>Then you can use it in `bar2` like this:</p><p><br/> executable('myprog', 'myprog.cpp', foofile, ...)
</p><p>Meson will then do the right thing.</p> <h3>find_program()</h3>
<p><b>SYNOPSIS</b></p><p><i>external_program | exe</i> find_program(
</p><p>program_name,
<br/>
fallback...,
<br/>
default_options:,
<br/>
dirs:,
<br/>
disabler: <b>false</b>,
<br/>
native: <b>false</b>,
<br/>
required: <b>true</b>,
<br/>
version:,
<br/>
version_argument:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>`program_name` here is a string that can be an executable or script to be searched for in `PATH` or other places inside the project. The search order is:</p><p>1. Program overrides set via <i>meson.override_find_program</i> 1. <i>`[provide]` sections</i>[14] <br/> in subproject wrap files, if <i>`wrap_mode`</i>[17] is <br/> set to `forcefallback` 1. <i>`[binaries]` section</i>[18] in your machine files 1. Directories provided using the `dirs:` kwarg (see below) 1. Project's source tree relative to the current subdir <br/> - If you use the return value of <i>configure_file</i>, the <br/> current subdir inside the build tree is used instead 1. `PATH` environment variable 1. <i>`[provide]` sections</i>[14] in <br/> subproject wrap files, if <i>`wrap_mode`</i>[16] is <br/> set to anything other than `nofallback`</p>
<p>Meson will also autodetect scripts with a shebang line and run them with the executable/interpreter specified in it both on Windows (because the command invocator will reject the command otherwise) and Unixes (if the script file does not have the executable bit set). Hence, you <b>must not</b> manually add the interpreter while using this script as part of a list of commands. Since <b>0.50.0</b> if the &quot;python3&quot; program is requested and it is not found in the system, Meson will return its current interpreter.</p>
<p>If you need to check for a program in a non-standard location, you can just pass an absolute path to `find_program`, e.g.</p>
<p>setcap = find_program('setcap', '/usr/sbin/setcap', '/sbin/setcap', required : false)
</p><p>It is also possible to pass an array to `find_program` in case you need to construct the set of paths to search on the fly:</p><p>setcap = find_program(['setcap', '/usr/sbin/setcap', '/sbin/setcap'], required : false)
</p><p><b>Since 1.2.0</b> `find_program('meson')` is automatically overridden to the Meson command used to execute the build script.</p><p>The returned <i>external_program</i> object also has documented methods.</p> <p><b>POSARGS</b></p>
<p><b>program_name</b> <i>str | file</i>, <b>required</b>
</p><p>The name of the program to search, or a <i>file</i> object to be used without searching.</p>

<p><b>VARARGS</b></p><p><b>fallback</b> <i>str | file</i>, 0...N times, since 0.37.0
</p><p>These parameters are used as fallback names to search for. This is meant to be used for cases where the program may have many alternative names, such as `foo` and `foo.py`. The function will check for the arguments one by one and the first one that is found is returned.</p>

<p><b>KWARGS</b></p><p><b>default_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 1.3.0
</p><p>An array of default option values that override those set in the subproject's `meson.options` (like `default_options` in <i>project</i>, they only have effect when Meson is run for the first time, and command line arguments override any default options in build files)</p>
<p><b>dirs</b> <i>list[str]</i>, since 0.53.0 <br/>
</p>
<p>extra list of absolute paths where to look for program names.</p>
<p><b>disabler</b> <i>bool</i>, default: false, since 0.49.0 <br/>
</p>
<p>If `true` and the program couldn't be found, return a <i>disabler</i> object instead of a not-found object.</p>
<p><b>native</b> <i>bool</i>, default: false, since 0.43.0 <br/>
</p>
<p>Defines how this executable should be searched. By default it is set to `false`, which causes Meson to first look for the executable in the cross file (when cross building) and if it is not defined there, then from the system. If set to `true`, the cross file is ignored and the program is only searched from the system.</p>
<p><b>required</b> <i>bool | feature</i>, default: true <br/>
</p>
<p>When `true`, Meson will abort if no program can be found. If `required` is set to `false`, Meson continue even if none of the programs can be found. You can then use the `.found()` method on the returned <i>external_program</i> to check whether it was found or not. <b>(since 0.47.0)</b> The value of a <i>`feature`</i>[0] option can also be passed to the `required` keyword argument.</p>
<p><b>version</b> <i>list[str]</i>, since 0.52.0 <br/>
</p>
<p>Specifies the required version, see <i>dependency</i> for argument format. By default, the version of the program is determined by running `program_name --version` command. If stdout is empty it fallbacks to stderr. If the output contains more text than simply a version number, only the first occurrence of numbers separated by dots is kept. If the output is more complicated than that, the version checking will have to be done manually using <i>run_command</i>.</p>
<p><b>version_argument</b> <i>str</i>, since 1.5.0 <br/>
</p>
<p>Specifies the argument to pass when trying to find the version of the program. If this is unspecified, `program_name --version` will be used.</p>
 <h3>generator()</h3>
<p><b>SYNOPSIS</b></p><p><i>generator</i> generator(
</p><p>exe,
<br/>
arguments:,
<br/>
capture: <b>false</b>,
<br/>
depends:,
<br/>
depfile:,
<br/>
output:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>See also: <i>custom_target</i></p><p>This function creates a <i>generator</i> object that can be used to run custom compilation commands. The only positional argument is the executable to use. It can either be a self-built executable or one returned by find_program.</p>
<p>The template strings passed to all the keyword arguments accept the following special substitutions:</p>
<p>- `@PLAINNAME@`: the complete input file name, e.g: `foo.c` becomes `foo.c` (unchanged) <br/> - `@BASENAME@`: the base of the input filename, e.g.: `foo.c.y` becomes `foo.c` (extension is removed)</p>
<p>Each string passed to the `output` keyword argument <b>must</b> be constructed using one or both of these two substitutions.</p>
<p>In addition to the above substitutions, the `arguments` keyword argument also accepts the following:</p>
<p>- `@OUTPUT@`: the full path to the output file <br/> - `@INPUT@`: the full path to the input file <br/> - `@DEPFILE@`: the full path to the depfile <br/> - `@SOURCE_DIR@`: the full path to the root of the source tree <br/> - `@CURRENT_SOURCE_DIR@`: this is the directory where the currently processed meson.build is located in <br/> - `@BUILD_DIR@`: the full path to the root of the build dir where the output will be placed</p>
<p>NOTE: Generators should only be used for outputs that will <b></b><b>only</b><b></b> be used as inputs for a <i>build_target</i> or a <i>custom_target</i>. When you use the processed output of a generator in multiple targets, the generator will be run multiple times to create outputs for each target. Each output will be created in a target-private directory `@BUILD_DIR@`.</p>
<p>If you want to generate files for general purposes such as for generating headers to be used by several sources, or data that will be installed, and so on, use a <i>custom_target</i> instead.</p> <p><b>POSARGS</b></p>
<p><b>exe</b> <i>exe | external_program</i>, <b>required</b>
</p><p>Executable for the command to run</p>

<p><b>KWARGS</b></p><p><b>arguments</b> <i>list[str]</i>
</p><p>A list of template strings that will be the command line arguments passed to the executable.</p>
<p><b>capture</b> <i>bool</i>, default: false, since 0.43.0 <br/>
</p>
<p>When this argument is set to true, Meson captures `stdout` of the `executable` and writes it to the target file specified as `output`.</p>
<p><b>depends</b> <i>list[build_tgt | custom_tgt | custom_idx]</i>, since 0.51.0 <br/>
</p>
<p>An array of build targets that must be built before this generator can be run. This is used if you have a generator that calls a second executable that is built in this project (custom_idx was not available between 0.60 and 1.4.0).</p>
<p><b>depfile</b> <i>str</i> <br/>
</p>
<p>A template string pointing to a dependency file that a generator can write listing all the additional files this target depends on, for example a C compiler would list all the header files it included, and a change in any one of these files triggers a recompilation,</p>
<p><b>output</b> <i>list[str]</i> <br/>
</p>
<p>Template string (or list of template strings) defining how an output file name is (or multiple output names are) generated from a single source file name.</p>
 <h3>get_option()</h3>
<p><b>SYNOPSIS</b></p><p><i>str | int | bool | feature | list[str | int | bool]</i> get_option(
</p><p>option_name,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Obtains the value of the <i>project build option</i>[19] specified in the positional argument.</p><p>Note that the value returned for built-in options that end in `dir` such as `bindir` and `libdir` is usually a path relative to (and inside) the `prefix` but you should not rely on that, as it can also be an absolute path <i>in some cases</i>[20]. <i>`install_dir` arguments</i>[21] handle that as expected but if you need an absolute path, e.g. to use in a define etc., you should use the path concatenation operator like this: `get_option('prefix') / get_option('localstatedir')`. Never manually join paths as if they were strings.</p>
<p>For options of type `feature` a <i>feature</i> option object is returned instead of a string. See <i>`feature` options</i>[0] documentation for more details.</p> <p><b>POSARGS</b></p>
<p><b>option_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the option to query</p>
 <h3>get_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>any</i> get_variable(variable_name, [default])</p>
<p><b>DESCRIPTION</b></p>
<p>This function can be used to dynamically obtain a variable. `res = get_variable(varname, fallback)` takes the value of `varname` (which must be a string) and stores the variable of that name into `res`. If the variable does not exist, the variable `fallback` is stored to `res`instead. If a fallback is not specified, then attempting to read a non-existing variable will cause a fatal error.</p>
<p><b>POSARGS</b></p>
<p><b>variable_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the variable to get</p>

<p><b>OPTARGS</b></p><p><b>default</b> <i>any</i>
</p><p>Fallback value to return when the variable does not exist</p>
 <h3>import()</h3>
<p><b>SYNOPSIS</b></p><p><i>module</i> import(module_name, disabler:, required: <b>true</b>)</p>
<p><b>DESCRIPTION</b></p>
<p>Imports the given extension module. Returns an object that can be used to call the methods of the module. Here's an example for a hypothetical `testmod` module.</p>
<p><b>POSARGS</b></p>
<p><b>module_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the module to import.</p>

<p><b>KWARGS</b></p><p><b>disabler</b> <i>bool</i>, since 0.59.0
</p><p>Returns a <i>disabler</i> object when not found.</p>
<p><b>required</b> <i>bool | feature</i>, default: true, since 0.59.0 <br/>
</p>
<p>When set to `false`, Meson will proceed with the build even if the module is not found. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>

<p><b>EXAMPLE</b></p>

<p>tmod = import('testmod')
<br/>
tmod.do_something()
</p>
 <h3>include_directories()</h3>
<p><b>SYNOPSIS</b></p><p><i>inc</i> include_directories(includes..., is_system: <b>false</b>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns an opaque object which contains the directories (relative to the current directory) given in the positional arguments. The result can then be passed to the `include_directories:` keyword argument when building executables or libraries. You can use the returned object in any subdirectory you want, Meson will make the paths work automatically.</p><p>Note that this function call itself does not add the directories into the search path, since there is no global search path. For something like that, see <i>`add_project_arguments()`</i>.</p>
<p>See also `implicit_include_directories` parameter of <i>executable</i>, which adds current source and build directories to include path.</p>
<p>Each directory given is converted to two include paths: one that is relative to the source root and one relative to the build root.</p> <p><b>VARARGS</b></p>
<p><b>includes</b> <i>str</i>, 0...N times
</p><p>Include paths to add.</p>

<p><b>KWARGS</b></p><p><b>is_system</b> <i>bool</i>, default: false
</p><p>If set to `true`, flags the specified directories as system directories. This means that they will be used with the `-isystem` compiler argument rather than `-I` on compilers that support this flag (in practice everything except Visual Studio).</p>

<p><b>EXAMPLE</b></p><p>For example, with the following source tree layout in `/home/user/project.git`:</p><p>`meson.build`:</p>
<p>project(...)</p><p>subdir('include') <br/> subdir('src')</p>

<p>`include/meson.build`:</p><p>inc = include_directories('.')</p>
<p>`src/meson.build`:</p><p>sources = [...]</p><p>executable('some-tool', sources, <br/> include_directories : inc, <br/> ...)</p>

<p>If the build tree is `/tmp/build-tree`, the following include paths will be added to the `executable()` call: `-I/tmp/build-tree/include -I/home/user/project.git/include`.</p> <h3>install_data()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> install_data(
</p><p>file...,
<br/>
follow_symlinks: <b>true</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_tag:,
<br/>
preserve_path: <b>false</b>,
<br/>
rename:,
<br/>
sources:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Installs files from the source tree that are listed as positional arguments.</p><p>See <i>Installing</i>[20] for more examples.</p> <p><b>VARARGS</b></p>
<p><b>file</b> <i>file | str</i>, 0...N times
</p><p>Files to install.</p>

<p><b>KWARGS</b></p><p><b>follow_symlinks</b> <i>bool</i>, default: true, since 1.3.0
</p><p>If true, dereferences links and copies their target instead. The default value will become false in the future.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>The absolute or relative path to the installation directory. If this is a relative path, it is assumed to be relative to the prefix.</p><p>If omitted, the directory defaults to `{datadir}/{projectname}` <b>(since 0.45.0)</b>.</p> <p><b>install_mode</b> <i>list[str | int | bool]</i>, since 0.38.0 <br/>
</p>
<p>specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files. For example:</p><p>`install_mode: 'rw-r--r--'` for just the file mode</p>
<p>`install_mode: ['rw-r--r--', 'nobody', 'nogroup']` for the file mode and the user/group</p>
<p>`install_mode: ['rw-r-----', 0, 0]` for the file mode and uid/gid</p>
<p>To leave any of these three as the default, specify `false`.</p> <p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default these files have no install tag which means they are not being installed when `--tags` argument is specified.</p>
<p><b>preserve_path</b> <i>bool</i>, default: false, since 0.64.0 <br/>
</p>
<p>Disable stripping child-directories from data files when installing.</p><p>This is equivalent to GNU Automake's `nobase` option.</p> <p><b>rename</b> <i>list[str]</i>, since 0.46.0 <br/>
</p>
<p>If specified renames each source file into corresponding file from `rename` list. Nested paths are allowed and they are joined with `install_dir`. Length of `rename` list must be equal to the number of sources.</p>
<p><b>sources</b> <i>list[file | str]</i> <br/>
</p>
<p>Additional files to install.</p>

<p><b>WARNINGS</b></p><p>the `install_mode` kwarg ignored integer values between 0.59.0 -- 1.1.0. an omitted `install_dir` kwarg did not work correctly inside of a subproject until 1.3.0. an omitted `install_dir` kwarg did not work correctly when combined with the `preserve_path` kwarg until 1.3.0.</p> <h3>install_emptydir()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> install_emptydir(dirpath..., install_mode:, install_tag:)</p><p>since 0.60.0</p> <p><b>DESCRIPTION</b></p>
<p>Installs a new directory entry to the location specified by the positional argument. If the directory exists and is not empty, the contents are left in place.</p>
<p><b>VARARGS</b></p>
<p><b>dirpath</b> <i>str</i>, 0...N times
</p><p>Directory to create during installation.</p>

<p><b>KWARGS</b></p><p><b>install_mode</b> <i>list[str | int | bool]</i>
</p><p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the created directory.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_tag</b> <i>str</i> <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default this directory has no install tag which means it is not installed when the `--tags` argument is specified.</p>

<p><b>WARNINGS</b></p><p>the `install_mode` kwarg ignored integer values before 1.1.0.</p> <h3>install_headers()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> install_headers(
</p><p>file...,
<br/>
follow_symlinks: <b>true</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
preserve_path: <b>false</b>,
<br/>
subdir:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Installs the specified header files from the source tree into the system header directory (usually `/{prefix}/include`) during the install step. This directory can be overridden by specifying it with the `install_dir` keyword argument. If you just want to install into a subdirectory of the system header directory, then use the `subdir` argument. As an example if this has the value `myproj` then the headers would be installed to `/{prefix}/include/myproj`.</p>
<p><b>VARARGS</b></p>
<p><b>file</b> <i>file | str</i>, 0...N times
</p><p>Header files to install.</p>

<p><b>KWARGS</b></p><p><b>follow_symlinks</b> <i>bool</i>, default: true, since 1.3.0
</p><p>If true, dereferences links and copies their target instead. The default value will become false in the future.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>Where to install to.</p>
<p><b>install_mode</b> <i>list[str | int | bool]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>preserve_path</b> <i>bool</i>, default: false, since 0.63.0 <br/>
</p>
<p>Disable stripping child-directories from header files when installing.</p><p>This is equivalent to GNU Automake's `nobase` option.</p> <p><b>subdir</b> <i>str</i> <br/>
</p>
<p>Install to the `subdir` subdirectory of the default includedir.</p><p>Incompatible with the `install_dir` kwarg.</p> 
<p><b>WARNINGS</b></p><p>the `install_mode` kwarg ignored integer values between 0.59.0 -- 1.1.0.</p><p><b>EXAMPLE</b></p><p>For example, this will install `common.h` and `kola.h` into `/{prefix}/include`:</p><p>install_headers('common.h', 'proj/kola.h')
</p><p>This will install `common.h` and `kola.h` into `/{prefix}/include/myproj`:</p><p>install_headers('common.h', 'proj/kola.h', subdir : 'myproj')
</p><p>This will install `common.h` and `kola.h` into `/{prefix}/cust/myproj`:</p><p>install_headers('common.h', 'proj/kola.h', install_dir : 'cust', subdir : 'myproj')
</p><p>This will install `common.h` into `/{prefix}/include` and `kola.h` into `/{prefix}/include/proj/`:</p><p>install_headers('common.h, 'proj/kola.h', preserve_path : true)
</p>
 <h3>install_man()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> install_man(file..., install_dir:, install_mode:, locale:)</p>
<p><b>DESCRIPTION</b></p>
<p>Installs the specified man files from the source tree into system's man directory during the install step. This directory can be overridden by specifying it with the `install_dir` keyword argument.</p><p><b>(since 0.49.0)</b> [manpages are no longer compressed implicitly][install_man_49].</p>
<p>[install_man_49]: https://mesonbuild.com/Release-notes-for-0-49-0.html#manpages-are-no-longer-compressed-implicitly</p> <p><b>VARARGS</b></p>
<p><b>file</b> <i>file | str</i>, 0...N times
</p><p>Man pages to install.</p>

<p><b>KWARGS</b></p><p><b>install_dir</b> <i>str</i>
</p><p>Where to install to.</p>
<p><b>install_mode</b> <i>list[str | int | bool]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>locale</b> <i>str</i>, since 0.58.0 <br/>
</p>
<p>Can be used to specify the locale into which the man page will be installed within the manual page directory tree. An example manual might be `foo.fr.1` with a locale of `fr`, such that `{mandir}/{locale}/man{num}/foo.1` becomes the installed file.</p>

<p><b>WARNINGS</b></p><p>the `install_mode` kwarg ignored integer values between 0.59.0 -- 1.1.0.</p> <h3>install_subdir()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> install_subdir(
</p><p>subdir_name,
<br/>
exclude_directories:,
<br/>
exclude_files:,
<br/>
follow_symlinks: <b>true</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_tag:,
<br/>
strip_directory: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Installs the entire given subdirectory and its contents from the source tree to the location specified by the keyword argument `install_dir`.</p><p><b>(since 0.45.0, deprecated since 0.60.0)</b> If the subdirectory does not exist in the source tree, an empty directory is created in the specified location. A newly created subdirectory may only be created in the keyword argument `install_dir`. There are a number of flaws with this method, and it was never intentionally designed to work this way, please use <i>install_emptydir</i> instead.</p> <p><b>POSARGS</b></p>
<p><b>subdir_name</b> <i>str</i>, <b>required</b>
</p><p>The sub-directory to install</p>

<p><b>KWARGS</b></p><p><b>exclude_directories</b> <i>list[str]</i>, since 0.47.0
</p><p>A list of directory names that should not be installed. Names are interpreted as paths relative to the `subdir_name` location.</p>
<p><b>exclude_files</b> <i>list[str]</i> <br/>
</p>
<p>A list of file names that should not be installed. Names are interpreted as paths relative to the `subdir_name` location.</p>
<p><b>follow_symlinks</b> <i>bool</i>, default: true, since 1.3.0 <br/>
</p>
<p>If true, dereferences links and copies their target instead. The default value will become false in the future.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>Where to install to.</p>
<p><b>install_mode</b> <i>list[str | int | bool]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default these files have no install tag which means they are not being installed when `--tags` argument is specified.</p>
<p><b>strip_directory</b> <i>bool</i>, default: false, since 0.45.0 <br/>
</p>
<p>Install directory contents. If `strip_directory=true` only the last component of the source path is used.</p>

<p><b>WARNINGS</b></p><p>the `install_mode` kwarg ignored integer values between 0.59.0 -- 1.1.0.</p><p><b>EXAMPLE</b></p><p>For a given directory `foo`:</p><p>text
<br/>
foo/
<br/> bar/
<br/> file1
<br/> file2
</p><p>`install_subdir('foo', install_dir : 'share', strip_directory : false)` creates</p><p>text
<br/>
share/
<br/> foo/
<br/> bar/
<br/> file1
<br/> file2
</p><p>`install_subdir('foo', install_dir : 'share', strip_directory : true)` creates</p><p>text
<br/>
share/
<br/> bar/
<br/> file1
<br/> file2
</p><p>`install_subdir('foo/bar', install_dir : 'share', strip_directory : false)` creates</p><p>text
<br/>
share/
<br/> bar/
<br/> file1
</p><p>`install_subdir('foo/bar', install_dir : 'share', strip_directory : true)` creates</p><p>text
<br/>
share/
<br/> file1
</p><p>`install_subdir('new_directory', install_dir : 'share')` creates</p><p>text
<br/>
share/
<br/> new_directory/
</p>
 <h3>install_symlink()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> install_symlink(
</p><p>link_name,
<br/>
install_dir:,
<br/>
install_tag:,
<br/>
pointing_to:,
</p><p>)</p><p>since 0.61.0</p> <p><b>DESCRIPTION</b></p>
<p>Installs a symbolic link to `pointing_to` target under install_dir.</p>
<p><b>POSARGS</b></p>
<p><b>link_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the created link under `install_dir`. It cannot contain path separators. Those should go in `install_dir`.</p>

<p><b>KWARGS</b></p><p><b>install_dir</b> <i>str</i>, <b>required</b>
</p><p>The absolute or relative path to the installation directory for the links. If this is a relative path, it is assumed to be relative to the prefix.</p>
<p><b>install_tag</b> <i>str</i> <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default these files have no install tag which means they are not being installed when `--tags` argument is specified.</p>
<p><b>pointing_to</b> <i>str</i>, <b>required</b> <br/>
</p>
<p>Target to point the link to. Can be absolute or relative and that will be respected when creating the link.</p>
 <h3>is_disabler()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> is_disabler(var)</p><p>since 0.52.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns true if a variable is a disabler and false otherwise.</p>
<p><b>POSARGS</b></p>
<p><b>var</b> <i>any</i>, <b>required</b>
</p><p>The variable to test</p>
 <h3>is_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> is_variable(var)</p><p>since 0.52.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns true if a variable of the given name exists and false otherwise.</p>
<p><b>POSARGS</b></p>
<p><b>var</b> <i>str</i>, <b>required</b>
</p><p>The variable to test</p>
 <h3>jar()</h3>
<p><b>SYNOPSIS</b></p><p><i>jar</i> jar(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
dependencies:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
java_resources:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
main_class:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
vala_args:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Build a jar from the specified Java source files. Keyword arguments are the same as <i>executable</i>'s, with the addition of `main_class` which specifies the main class to execute when running the jar with `java -jar file.jar`.</p>
<p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[3] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[4] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[6] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>java_resources</b> <i>structured_src</i>, since 0.62.0 <br/>
</p>
<p>Resources to be added to the jar</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>main_class</b> <i>str</i> <br/>
</p>
<p>Main class for running the built jar</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[7] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[8] for the full list.</p>
 <h3>join_paths()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> join_paths(part...)</p><p>since 0.36.0</p> <p><b>DESCRIPTION</b></p>
<p>Joins the given strings into a file system path segment. For example `join_paths('foo', 'bar')` results in `foo/bar`. If any one of the individual segments is an absolute path, all segments before it are dropped. That means that `join_paths('foo', '/bar')` returns `/bar`.</p><p><b>(since 0.49.0)</b> Using the `/` operator on strings is equivalent to calling <i>join_paths</i>.</p>
<p># res1 and res2 will have identical values
<br/>
res1 = join_paths(foo, bar)
<br/>
res2 = foo / bar
</p>
 <p><b>VARARGS</b></p>
<p><b>part</b> <i>str</i>, 1...N times
</p><p>The path parts to join.</p>

<p><b>WARNINGS</b></p><p>Don't use <i>join_paths</i> for sources in <i>library</i> and <i>executable</i>. You should use <i>files</i> instead.</p> <h3>library()</h3>
<p><b>SYNOPSIS</b></p><p><i>lib</i> library(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
&lt;lang&gt;_shared_args:,
<br/>
&lt;lang&gt;_static_args:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
darwin_versions:,
<br/>
dependencies:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
pic:,
<br/>
prelink:,
<br/>
rust_abi:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
soversion:,
<br/>
vala_args:,
<br/>
vala_shared_args:,
<br/>
vala_static_args:,
<br/>
version:,
<br/>
vs_module_defs:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Builds a library that is either static, shared or both depending on the value of `default_library` user <i>option</i>[22]. You should use this instead of <i>shared_library</i>, <i>static_library</i> or <i>both_libraries</i> most of the time. This allows you to toggle your entire project (including subprojects) from shared to static with only one option. This option applies to libraries being built internal to the entire project. For external dependencies, the default library type preferred is shared. This can be adapted on a per library basis using the <i>dependency</i> `static` keyword.</p><p>The keyword arguments for this are the same as for <i>build_target</i></p> <p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[3] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[4] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>&lt;lang&gt;_shared_args</b> <i>list[str]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a shared library</p>
<p><b>&lt;lang&gt;_static_args</b> <i>list[str]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a static library</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>darwin_versions</b> <i>str | int | list[str]</i>, since 0.48.0 <br/>
</p>
<p>Defines the `compatibility version` and `current version` for the dylib on macOS. If a list is specified, it must be either zero, one, or two elements. If only one element is specified or if it's not a list, the specified value will be used for setting both compatibility version and current version. If unspecified, the `soversion` will be used as per the aforementioned rules.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[6] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>pic</b> <i>bool</i>, since 0.36.0 <br/>
</p>
<p>Builds the library as positional independent code (so it can be linked into a shared library). This option has no effect on Windows and OS X since it doesn't make sense on Windows and PIC cannot be disabled on OS X.</p>
<p><b>prelink</b> <i>bool</i>, since 0.57.0 <br/>
</p>
<p>If `true` the object files in the target will be prelinked, meaning that it will contain only one prelinked object file rather than the individual object files.</p>
<p><b>rust_abi</b> <i>str</i>, since 1.3.0 <br/>
</p>
<p>Set the specific ABI to compile (when compiling rust). - 'rust' (default): Create a &quot;rlib&quot; or &quot;dylib&quot; crate depending on the library type being build.
<br/>
- 'c': Create a &quot;cdylib&quot; or &quot;staticlib&quot; crate depending on the library type being build.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[7] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>soversion</b> <i>str | int</i> <br/>
</p>
<p>A string or integer specifying the soversion of this shared library, such as `0`. On Linux and Windows this is used to set the soversion (or equivalent) in the filename. For example, if `soversion` is `4`, a Windows DLL will be called `foo-4.dll` and one of the aliases of the Linux shared library would be `libfoo.so.4`. If this is not specified, the first part of `version` is used instead (see below). For example, if `version` is `3.6.0` and `soversion` is not defined, it is set to `3`.</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>vala_shared_args</b> <i>list[str | file]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a shared library Like `vala_args`, <i>files</i> is allowed in addition to string</p>
<p><b>vala_static_args</b> <i>list[str | file]</i>, since 1.3.0 <br/>
</p>
<p>Arguments that are only passed to a static library Like `vala_args`, <i>files</i> is allowed in addition to string</p>
<p><b>version</b> <i>str</i> <br/>
</p>
<p>A string specifying the version of this shared library, such as `1.1.0`. On Linux and OS X, this is used to set the shared library version in the filename, such as `libfoo.so.1.1.0` and `libfoo.1.1.0.dylib`. If this is not specified, `soversion` is used instead (see above).</p>
<p><b>vs_module_defs</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Specify a Microsoft module definition file for controlling symbol exports, etc., on platforms where that is possible (e.g. Windows).</p><p><b>(Since 1.3.0)</b> <i>custom_idx</i> are supported</p> <p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[8] for the full list.</p>

<p><b>WARNINGS</b></p><p>using &lt;lang&gt;_shared_args and/or &lt;lang&gt;_static_args may lead to much higher compilation times with both_library, as object files cannot be shared between the static and shared targets. It is guaranteed to not duplicate the build if these arguments are empty arrays</p> <h3>message()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> message(text, more_text...)</p>
<p><b>DESCRIPTION</b></p>
<p>This function prints its argument to stdout.</p>
<p><b>POSARGS</b></p>
<p><b>text</b> <i>str | int | bool | list[str | int | bool] | dict[str | int | bool]</i>, <b>required</b>
</p><p>The message to print.</p>

<p><b>VARARGS</b></p><p><b>more_text</b> <i>str | int | bool | list[str | int | bool] | dict[str | int | bool]</i>, 0...N times, since 0.54.0
</p><p>Additional text that will be printed separated by spaces.</p>
 <h3>project()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> project(
</p><p>project_name,
<br/>
language...,
<br/>
default_options:,
<br/>
license:,
<br/>
license_files:,
<br/>
meson_version:,
<br/>
subproject_dir: <b>'subprojects'</b>,
<br/>
version:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>The first function called in each project, to initialize Meson.</p><p>The first argument to this function must be a string defining the name of this project.</p>
<p>The project name can be any string you want, it's not used for anything except descriptive purposes. However since it is written to e.g. the dependency manifest is usually makes sense to have it be the same as the project tarball or pkg-config name. So for example you would probably want to use the name _libfoobar_ instead of _The Foobar Library_.</p>
<p>It may be followed by the list of programming languages that the project uses.</p>
<p><b>(since 0.40.0)</b> The list of languages is optional.</p>
<p>These languages may be used both for `native: false` (the default) (host machine) targets and for `native: true` (build machine) targets. <b>(since 0.56.0)</b> The build machine compilers for the specified languages are not required.</p>
<p>Supported values for languages are `c`, `cpp` (for `C++`), `cuda`, `cython`, `d`, `objc`, `objcpp`, `fortran`, `java`, `cs` (for `C#`), `vala` and `rust`.</p> <p><b>POSARGS</b></p>
<p><b>project_name</b> <i>str</i>, <b>required</b>
</p><p>The name of the project.</p>

<p><b>VARARGS</b></p><p><b>language</b> <i>str</i>, 0...N times
</p><p>The languages that Meson should initialize.</p>

<p><b>KWARGS</b></p><p><b>default_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>
</p><p>Accepts strings in the form `key=value` which have the same format as options to `meson configure`. For example to set the default project type you would set this: `default_options : ['buildtype=debugoptimized']`. Note that these settings are only used when running Meson for the first time. Global options such as `buildtype` can only be specified in the master project, settings in subprojects are ignored. Project specific options are used normally even in subprojects.</p><p>Note that some options can override the default behavior; for example, using `c_args` here means that the `CFLAGS` environment variable is not used. Consider using <i>add_project_arguments()</i> instead.</p>
<p><b>(since 1.2.0)</b>: A dictionary may now be passed.</p> <p><b>license</b> <i>str | list[str]</i> <br/>
</p>
<p>Takes a string or array of strings describing the license(s) the code is under.</p><p>This <b>should</b> be an <i>SPDX license expression</i>[23], using the standardized license identifier from the <i>SPDX license</i> <i>list</i>[24]. Usually this would be something like `license : 'GPL-2.0-or-later'`. If there are multiple licenses you can use the `AND` and `OR` operators to join them: `license : 'Apache-2.0 OR GPL-2.0'`.</p>
<p>For backwards compatibility reasons you can also pass an array of licenses here. This is not recommended, as it is ambiguous: `license : ['Apache-2.0', 'GPL-2.0-only']` instead use an SPDX expression: `license : 'Apache-2.0 OR GPL-2.0-only'`, which makes it clear that the license mean OR, not AND.</p>
<p>Note that the text is informal and is only written to the dependency manifest. Meson does not do any license validation, you are responsible for verifying that you abide by all licensing terms. You can access the value in your Meson build files with `meson.project_license()`.</p> <p><b>license_files</b> <i>str | list[str]</i>, since 1.1.0 <br/>
</p>
<p>Takes a string or array of strings with the paths to the license file(s) the code is under.</p><p>This enhances the value of the `license` kwarg by allowing to specify both the short license name and the full license text. Usually this would be something like `license_files: ['COPYING']`.</p>
<p>Note that the files are informal and are only installed with the dependency manifest. Meson does not do any license validation, you are responsible for verifying that you abide by all licensing terms. You can access the value in your Meson build files with <i>meson.project_license_files</i>.</p> <p><b>meson_version</b> <i>str</i> <br/>
</p>
<p>Takes a string describing which Meson version the project requires. Usually something like `&gt;=0.28.0`.</p>
<p><b>subproject_dir</b> <i>str</i>, default: 'subprojects' <br/>
</p>
<p>Specifies the top level directory name that holds Meson subprojects. This is only meant as a compatibility option for existing code bases that house their embedded source code in a custom directory. All new projects should not set this but instead use the default value. It should be noted that this keyword argument is ignored inside subprojects. There can be only one subproject dir and it is set in the top level Meson file.</p>
<p><b>version</b> <i>str | file</i> <br/>
</p>
<p>A free form string describing the version of this project. You can access the value in your Meson build files with <i>meson.project_version</i>. <b>(Since 0.57.0)</b> this can also be a <i>file</i> object pointing to a file that contains exactly one line of text.</p>
 <h3>range()</h3>
<p><b>SYNOPSIS</b></p><p><i>range</i> range([start], [stop], [step])</p><p>since 0.58.0</p> <p><b>DESCRIPTION</b></p>
<p>Return an opaque object that can be only be used in `foreach` statements.</p><p>&lt;pre&gt;&lt;code class=&quot;language-meson&quot;&gt;<i>range</i> range(<i>int</i> &lt;b&gt;stop&lt;/b&gt;) <i>range</i> range(<i>int</i> &lt;b&gt;start&lt;/b&gt;, <i>int</i> &lt;b&gt;stop&lt;/b&gt;[, <i>int</i> &lt;b&gt;step&lt;/b&gt;])&lt;/code&gt;&lt;/pre&gt;</p>
<p>- `start` must be integer greater or equal to 0. Defaults to 0. <br/> - `stop` must be integer greater or equal to `start`. <br/> - `step` must be integer greater or equal to 1. Defaults to 1.</p>
<p>It cause the `foreach` loop to be called with the value from `start` included to `stop` excluded with an increment of `step` after each loop.</p> <p><b>OPTARGS</b></p>
<p><b>start</b> <i>int</i>, default: 0
</p><p>The start of the range</p>
<p><b>stop</b> <i>int</i> <br/>
</p>
<p>The end of the range</p>
<p><b>step</b> <i>int</i>, default: 1 <br/>
</p>
<p>The loop increment</p>

<p><b>EXAMPLE</b></p>

<p># Loop 15 times with i from 0 to 14 included.
<br/>
foreach i : range(15)
<br/> ...
<br/>
endforeach
</p><p>The range object can also be assigned to a variable and indexed.</p><p>r = range(5, 10, 2)
<br/>
assert(r[2] == 9)
</p>
 <h3>run_command()</h3>
<p><b>SYNOPSIS</b></p><p><i>runresult</i> run_command(
</p><p>command...,
<br/>
capture: <b>true</b>,
<br/>
check: <b>false</b>,
<br/>
env:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Runs the command specified in positional arguments. `command` can be a string, or the output of <i>find_program</i>, <i>files</i> or <i>configure_file</i>, or <i>a</i> <i>compiler object</i>.</p><p>Returns a <i>runresult</i> object containing the result of the invocation. The command is run from an <b>unspecified</b> directory, and Meson will set three environment variables `MESON_SOURCE_ROOT`, `MESON_BUILD_ROOT` and `MESON_SUBDIR` that specify the source directory, build directory and subdirectory the target was defined in, respectively.</p>
<p>See also <i>External commands</i>[25].</p> <p><b>VARARGS</b></p>
<p><b>command</b> <i>str | file | external_program | compiler</i>, 0...N times
</p><p>The command to execute during the setup process.</p>

<p><b>KWARGS</b></p><p><b>capture</b> <i>bool</i>, default: true, since 0.47.0
</p><p>If `true`, any output generated on stdout will be captured and returned by the `.stdout()` method. If it is false, then `.stdout()` will return an empty string.</p>
<p><b>check</b> <i>bool</i>, default: false, since 0.47.0 <br/>
</p>
<p>If `true`, the exit status code of the command will be checked, and the configuration will fail if it is non-zero. Note that the default value will be `true` in future releases.</p>
<p><b>env</b> <i>env | list[str] | dict[str]</i>, since 0.50.0 <br/>
</p>
<p>environment variables to set, such as `['NAME1=value1', 'NAME2=value2']`, or an <i>env</i> object which allows more sophisticated environment juggling. <b>(Since 0.52.0)</b> A dictionary is also accepted.</p>
 <h3>run_target()</h3>
<p><b>SYNOPSIS</b></p><p><i>run_tgt</i> run_target(target_name, command:, depends:, env:)</p>
<p><b>DESCRIPTION</b></p>
<p>This function creates a new top-level target that runs a specified command with the specified arguments. Like all top-level targets, this integrates with the selected backend. For instance, you can run it as `meson compile target_name`. Note that a run target produces no output as far as Meson is concerned. It is only meant for tasks such as running a code formatter or flashing an external device's firmware with a built file.</p><p>The command is run from an <b>unspecified</b> directory, and Meson will set three environment variables `MESON_SOURCE_ROOT`, `MESON_BUILD_ROOT` and `MESON_SUBDIR` that specify the source directory, build directory and subdirectory the target was defined in, respectively.</p>
<p><b>Since 0.57.0</b> The template strings passed to `command` keyword arguments accept the following special substitutions: - `@SOURCE_ROOT@`: the path to the root of the source tree. Depending on the backend, this may be an absolute or a relative to current workdir path. <br/> - `@BUILD_ROOT@`: the path to the root of the build tree. Depending on the backend, this may be an absolute or a relative to current workdir path. <br/> - `@CURRENT_SOURCE_DIR@` <b>Since 0.57.1</b>: this is the directory where the currently processed meson.build is located in. Depending on the backend, this may be an absolute or a relative to current workdir path.</p> <p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The name of the run target</p>

<p><b>KWARGS</b></p><p><b>command</b> <i>list[exe| external_program | custom_tgt | file | str]</i>
</p><p>A list containing the command to run and the arguments to pass to it. Each list item may be a string or a target. For instance, passing the return value of <i>executable</i> as the first item will run that executable, or passing a string as the first item will find that command in `PATH` and run it.</p>
<p><b>depends</b> <i>list[build_tgt | custom_tgt | custom_idx]</i> <br/>
</p>
<p>A list of targets that this target depends on but which are not listed in the command array (because, for example, the script does file globbing internally, custom_idx was not possible as a type between 0.60 and 1.4.0).</p>
<p><b>env</b> <i>env | list[str] | dict[str]</i>, since 0.57.0 <br/>
</p>
<p>environment variables to set, such as `{'NAME1': 'value1', 'NAME2': 'value2'}` or `['NAME1=value1', 'NAME2=value2']`, or an <i>env</i> object which allows more sophisticated environment juggling.</p>
 <h3>set_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> set_variable(variable_name, value)</p>
<p><b>DESCRIPTION</b></p>
<p>Assigns a value to the given variable name. Calling `set_variable('foo', bar)` is equivalent to `foo = bar`.</p><p><b>(since 0.46.1)</b> The `value` parameter can be an array type.</p> <p><b>POSARGS</b></p>
<p><b>variable_name</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to set</p>
<p><b>value</b> <i>any</i>, <b>required</b> <br/>
</p>
<p>The value to set the variable to</p>
 <h3>shared_library()</h3>
<p><b>SYNOPSIS</b></p><p><i>lib</i> shared_library(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
darwin_versions:,
<br/>
dependencies:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
rust_abi:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
soversion:,
<br/>
vala_args:,
<br/>
version:,
<br/>
vs_module_defs:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Builds a shared library with the given sources.</p>
<p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[3] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[4] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>darwin_versions</b> <i>str | int | list[str]</i>, since 0.48.0 <br/>
</p>
<p>Defines the `compatibility version` and `current version` for the dylib on macOS. If a list is specified, it must be either zero, one, or two elements. If only one element is specified or if it's not a list, the specified value will be used for setting both compatibility version and current version. If unspecified, the `soversion` will be used as per the aforementioned rules.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[6] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>rust_abi</b> <i>str</i>, since 1.3.0 <br/>
</p>
<p>Set the specific ABI to compile (when compiling rust). - 'rust' (default): Create a &quot;dylib&quot; crate.
<br/>
- 'c': Create a &quot;cdylib&quot; crate.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[7] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>soversion</b> <i>str | int</i> <br/>
</p>
<p>A string or integer specifying the soversion of this shared library, such as `0`. On Linux and Windows this is used to set the soversion (or equivalent) in the filename. For example, if `soversion` is `4`, a Windows DLL will be called `foo-4.dll` and one of the aliases of the Linux shared library would be `libfoo.so.4`. If this is not specified, the first part of `version` is used instead (see below). For example, if `version` is `3.6.0` and `soversion` is not defined, it is set to `3`.</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>version</b> <i>str</i> <br/>
</p>
<p>A string specifying the version of this shared library, such as `1.1.0`. On Linux and OS X, this is used to set the shared library version in the filename, such as `libfoo.so.1.1.0` and `libfoo.1.1.0.dylib`. If this is not specified, `soversion` is used instead (see above).</p>
<p><b>vs_module_defs</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Specify a Microsoft module definition file for controlling symbol exports, etc., on platforms where that is possible (e.g. Windows).</p><p><b>(Since 1.3.0)</b> <i>custom_idx</i> are supported</p> <p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[8] for the full list.</p>
 <h3>shared_module()</h3>
<p><b>SYNOPSIS</b></p><p><i>build_tgt</i> shared_module(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
dependencies:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
rust_abi:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
vala_args:,
<br/>
vs_module_defs:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p><p>since 0.37.0</p> <p><b>DESCRIPTION</b></p>
<p>Builds a shared module with the given sources.</p><p>This is useful for building modules that will be `dlopen()`ed and hence may contain undefined symbols that will be provided by the library that is loading it.</p>
<p>If you want the shared module to be able to refer to functions and variables defined in the <i>executable</i> it is loaded by, you will need to set the `export_dynamic` argument of the executable to `true`.</p> <p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[3] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[4] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[6] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>rust_abi</b> <i>str</i>, since 1.3.0 <br/>
</p>
<p>Set the specific ABI to compile (when compiling rust). - 'rust' (default): Create a &quot;dylib&quot; crate.
<br/>
- 'c': Create a &quot;cdylib&quot; crate.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[7] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>vs_module_defs</b> <i>str | file | custom_tgt | custom_idx</i>, since 0.52.0 <br/>
</p>
<p>Specify a Microsoft module definition file for controlling symbol exports, etc., on platforms where that is possible (e.g. Windows).</p><p><b>(Since 1.3.0)</b> <i>custom_idx</i> are supported</p> <p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[8] for the full list.</p>

<p><b>NOTES</b></p><p>*Linking to a shared module on platforms other than Android is deprecated, and will be an error in the future*. It was previously allowed because it was the only way to have a shared-library-like target that contained references to undefined symbols. However, since 0.40.0, the `override_options:` <i>build_target</i> keyword argument can be used to create such a <i>shared_library</i> by passing `override_options: 'b_lundef=false'`. Shared modules have other characteristics that make them incompatible with linking, such as a lack of SONAME. On macOS and iOS, linking to shared modules is disallowed by the linker, so we disallow it at configure time. On Android, if a shared module `foo` uses symbols from another shared module `bar`, `foo` must also be linked to `bar`. Hence, linking one shared module to another will always be allowed when building for Android.</p> <h3>static_library()</h3>
<p><b>SYNOPSIS</b></p><p><i>lib</i> static_library(
</p><p>target_name,
<br/>
source...,
<br/>
&lt;lang&gt;_args:,
<br/>
&lt;lang&gt;_pch:,
<br/>
build_by_default: <b>true</b>,
<br/>
build_rpath:,
<br/>
d_debug:,
<br/>
d_import_dirs:,
<br/>
d_module_versions:,
<br/>
d_unittest: <b>false</b>,
<br/>
dependencies:,
<br/>
extra_files:,
<br/>
gnu_symbol_visibility:,
<br/>
gui_app: <b>false</b>,
<br/>
implicit_include_directories: <b>true</b>,
<br/>
include_directories:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_rpath:,
<br/>
install_tag:,
<br/>
link_args:,
<br/>
link_depends:,
<br/>
link_language:,
<br/>
link_whole:,
<br/>
link_with:,
<br/>
name_prefix:,
<br/>
name_suffix:,
<br/>
native: <b>false</b>,
<br/>
objects:,
<br/>
override_options:,
<br/>
pic:,
<br/>
prelink:,
<br/>
rust_abi:,
<br/>
rust_crate_type:,
<br/>
rust_dependency_map:,
<br/>
sources:,
<br/>
vala_args:,
<br/>
win_subsystem: <b>'console'</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Builds a static library with the given sources.</p>
<p><b>POSARGS</b></p>
<p><b>target_name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> name of the build target</p>

<p><b>VARARGS</b></p><p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to compile. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p>
<p>These input files can be sources, objects, libraries, or any other file. Meson will automatically categorize them based on the extension and use them accordingly. For instance, sources (`.c`, `.cpp`, `.vala`, `.rs`, etc) will be compiled and objects (`.o`, `.obj`) and libraries (`.so`, `.dll`, etc) will be linked.</p>
<p>With the Ninja backend, Meson will create a build-time <i>order-only</i> <i>dependency</i>[3] on all generated input files, including unknown files. This is needed to bootstrap the generation of the real dependencies in the <i>depfile</i>[4] generated by your compiler to determine when to rebuild sources. Ninja relies on this dependency file for all input files, generated and non-generated. The behavior is similar for other backends.</p> 
<p><b>KWARGS</b></p><p><b>&lt;lang&gt;_args</b> <i>list[str]</i>
</p><p>compiler flags to use for the given language; eg: `cpp_args` for C++</p>
<p><b>&lt;lang&gt;_pch</b> <i>str</i> <br/>
</p>
<p>precompiled header file to use for the given language</p>
<p><b>build_by_default</b> <i>bool</i>, default: true, since 0.38.0 <br/>
</p>
<p>Causes, when set to `true`, to have this target be built by default. This means it will be built when `meson compile` is called without any arguments. The default value is `true` for all built target types.</p>
<p><b>build_rpath</b> <i>str</i>, since 0.42.0 <br/>
</p>
<p>A string to add to target's rpath definition in the build dir, but which will be removed on install</p>
<p><b>d_debug</b> <i>list[str]</i> <br/>
</p>
<p>The <i>D version identifiers</i>[5] to add during the compilation of D source files.</p>
<p><b>d_import_dirs</b> <i>list[inc | str]</i>, since 0.62.0 <br/>
</p>
<p>the directories to add to the string search path (i.e. `-J` switch for DMD). Must be <i>inc</i> objects or plain strings.</p>
<p><b>d_module_versions</b> <i>list[str | int]</i> <br/>
</p>
<p>List of module version identifiers set when compiling D sources.</p>
<p><b>d_unittest</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, the D modules are compiled in debug mode.</p>
<p><b>dependencies</b> <i>list[dep]</i> <br/>
</p>
<p>one or more dependency objects created with <i>dependency</i> or <i>compiler.find_library</i> (for external deps) or <i>declare_dependency</i> (for deps built by the project)</p>
<p><b>extra_files</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Not used for the build itself but are shown as source files in IDEs that group files by targets (such as Visual Studio)</p>
<p><b>gnu_symbol_visibility</b> <i>str</i>, since 0.48.0 <br/>
</p>
<p>Specifies how symbols should be exported, see e.g <i>the GCC Wiki</i>[6] for more information. This value can either be an empty string or one of `default`, `internal`, `hidden`, `protected` or `inlineshidden`, which is the same as `hidden` but also includes things like C++ implicit constructors as specified in the GCC manual. Ignored on compilers that do not support GNU visibility arguments.</p>
<p><b>gui_app</b> <i>bool</i>, default: false, <b>deprecated</b> since 0.56.0 <br/>
</p>
<p>When set to true flags this target as a GUI application on platforms where this makes a difference, <b></b>deprecated<b></b> since 0.56.0, use `win_subsystem` instead.</p>
<p><b>implicit_include_directories</b> <i>bool</i>, default: true, since 0.42.0 <br/>
</p>
<p>Controls whether Meson adds the current source and build directories to the include path</p>
<p><b>include_directories</b> <i>list[inc | str]</i> <br/>
</p>
<p>one or more objects created with the <i>include_directories</i> function, or <b>(since 0.50.0)</b> strings, which will be transparently expanded to include directory objects</p>
<p><b>install</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to true, this executable should be installed.</p>
<p><b>install_dir</b> <i>str</i> <br/>
</p>
<p>override install directory for this file. If the value is a relative path, it will be considered relative the `prefix` option. For example, if you want to install plugins into a subdir, you'd use something like this: `install_dir : get_option('libdir') / 'projectname-1.0'`.</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 0.47.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_rpath</b> <i>str</i> <br/>
</p>
<p>A string to set the target's rpath to after install (but <b>not</b> before that). On Windows, this argument has no effect.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default all build targets have the tag `runtime` except for static libraries that have the `devel` tag.</p>
<p><b>link_args</b> <i>list[str]</i> <br/>
</p>
<p>Flags to use during linking. You can use UNIX-style flags here for all platforms.</p>
<p><b>link_depends</b> <i>str | file | custom_tgt | custom_idx</i> <br/>
</p>
<p>Strings, files, or custom targets the link step depends on such as a symbol visibility map. The purpose is to automatically trigger a re-link (but not a re-compile) of the target when this file changes.</p>
<p><b>link_language</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>Makes the linker for this target be for the specified language. It is generally unnecessary to set this, as Meson will detect the right linker to use in most cases. There are only two cases where this is needed. One, your main function in an executable is not in the language Meson picked, or second you want to force a library to use only one ABI.</p><p><b>(broken until 0.55.0)</b></p> <p><b>link_whole</b> <i>list[lib | custom_tgt | custom_idx]</i>, since 0.40.0 <br/>
</p>
<p>Links all contents of the given static libraries whether they are used or not, equivalent to the `-Wl,--whole-archive` argument flag of GCC, or the ´/WHOLEARCHIVE' MSVC linker option. This allows the linked target to re-export symbols from all objects in the static libraries.</p><p><b>(since 0.41.0)</b> If passed a list that list will be flattened.</p>
<p><b>(since 0.51.0)</b> This argument also accepts outputs produced by custom targets. The user must ensure that the output is a library in the correct format.</p> <p><b>link_with</b> <i>list[lib | custom_tgt | custom_idx]</i> <br/>
</p>
<p>One or more shared or static libraries (built by this project) that this target should be linked with. <b>(since 0.41.0)</b> If passed a list this list will be flattened. <b>(since 0.51.0)</b> The arguments can also be custom targets. In this case Meson will assume that merely adding the output file in the linker command line is sufficient to make linking work. If this is not sufficient, then the build system writer must write all other steps manually.</p>
<p><b>name_prefix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the prefix for the target output filename by overriding the default (only used for libraries). By default this is `lib` on all platforms and compilers, except for MSVC shared libraries where it is omitted to follow convention, and Cygwin shared libraries where it is `cyg`.</p><p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>name_suffix</b> <i>str | list[void]</i> <br/>
</p>
<p>The string that will be used as the extension for the target by overriding the default. By default on Windows this is `exe` for executables and on other platforms it is omitted.</p><p>For shared libraries, the default value is `dylib` on macOS, `dll` on Windows, and `so` everywhere else. For static libraries, it is `a` everywhere. By convention MSVC static libraries use the `lib` suffix, but we use `a` to avoid a potential name clash with shared libraries which also generate import libraries with a `lib` suffix.</p>
<p>Set this to `[]`, or omit the keyword argument for the default behaviour.</p> <p><b>native</b> <i>bool</i>, default: false <br/>
</p>
<p>Controls whether the target is compiled for the build or host machines.</p>
<p><b>objects</b> <i>list[extracted_obj | file | str]</i> <br/>
</p>
<p>List of object files that should be linked in this target.</p><p><b></b>Since 1.1.0<b></b> this can include generated files in addition to object files that you don't have source to or that object files produced by other build targets. In earlier release, generated object files had to be placed in `sources`.</p> <p><b>override_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.40.0 <br/>
</p>
<p>takes an array of strings in the same format as `project`'s `default_options` overriding the values of these options for this target only. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>pic</b> <i>bool</i>, since 0.36.0 <br/>
</p>
<p>Builds the library as positional independent code (so it can be linked into a shared library). This option has no effect on Windows and OS X since it doesn't make sense on Windows and PIC cannot be disabled on OS X.</p>
<p><b>prelink</b> <i>bool</i>, since 0.57.0 <br/>
</p>
<p>If `true` the object files in the target will be prelinked, meaning that it will contain only one prelinked object file rather than the individual object files.</p>
<p><b>rust_abi</b> <i>str</i>, since 1.3.0 <br/>
</p>
<p>Set the specific ABI to compile (when compiling rust). - 'rust' (default): Create a &quot;rlib&quot; crate.
<br/>
- 'c': Create a &quot;staticlib&quot; crate.</p>
<p><b>rust_crate_type</b> <i>str</i>, <b>deprecated</b> since 1.3.0, since 0.42.0 <br/>
</p>
<p>Set the specific type of rust crate to compile (when compiling rust).</p><p>If the target is an <i>executable</i> this defaults to &quot;bin&quot;, the only allowed value.</p>
<p>If it is a <i>static_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;staticlib&quot;, or &quot;rlib&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;staticlib&quot; means a C ABI library, &quot;rlib&quot; means a Rust ABI.</p>
<p>If it is a <i>shared_library</i> it defaults to &quot;lib&quot;, and may be &quot;lib&quot;, &quot;dylib&quot;, &quot;cdylib&quot;, or &quot;proc-macro&quot;. If &quot;lib&quot; then Rustc will pick a default, &quot;cdylib&quot; means a C ABI library, &quot;dylib&quot; means a Rust ABI, and &quot;proc-macro&quot; is a special rust procedural macro crate.</p>
<p>&quot;proc-macro&quot; is new in 0.62.0.</p>
<p><b>Since 1.3.0</b> this is deprecated and replaced by &quot;rust_abi&quot; keyword argument. `proc_macro` crates are now handled by the <i>`rust.proc_macro()`</i>[7] method.</p> <p><b>rust_dependency_map</b> <i>dict[str]</i>, since 1.2.0 <br/>
</p>
<p>On rust targets this provides a map of library names to the crate name with which it would be available inside the rust code.</p><p>This allows renaming similar to the dependency renaming feature of cargo or `extern crate foo as bar` inside rust code.</p> <p><b>sources</b> <i>str | file | custom_tgt | custom_idx | generated_list | structured_src</i> <br/>
</p>
<p>Additional source files. Same as the source varargs.</p>
<p><b>vala_args</b> <i>list[str | file]</i> <br/>
</p>
<p>Compiler flags for Vala. Unlike other languages this may contain Files</p>
<p><b>win_subsystem</b> <i>str</i>, default: 'console', since 0.56.0 <br/>
</p>
<p>Specifies the subsystem type to use on the Windows platform. Typical values include `console` for text mode programs and `windows` for gui apps. The value can also contain version specification such as `windows,6.0`. See <i>MSDN</i> <i>documentation</i>[8] for the full list.</p>
 <h3>structured_sources()</h3>
<p><b>SYNOPSIS</b></p><p><i>structured_src</i> structured_sources(root, [additional])</p><p>since 0.62.0</p> <p><b>DESCRIPTION</b></p>
<p>Create a StructuredSource object, which is opaque and may be passed as a source to any build_target (including static_library, shared_library, executable, etc.). This is useful for languages like Rust, which use the filesystem layout to determine import names. This is only allowed in Rust targets, and cannot be mixed with non structured inputs.</p>
<p><b>POSARGS</b></p>
<p><b>root</b> <i>list[str | file | custom_tgt | custom_idx | generated_list]</i>, <b>required</b>
</p><p>Sources to put at the root of the generated structure</p>

<p><b>OPTARGS</b></p><p><b>additional</b> <i>dict[str | file | custom_tgt | custom_idx | generated_list]</i>
</p><p>Additional sources, where the key is the directory under the root to place the values</p>
 <h3>subdir()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> subdir(dir_name, if_found:)</p>
<p><b>DESCRIPTION</b></p>
<p>Enters the specified subdirectory and executes the `meson.build` file in it. Once that is done, it returns and execution continues on the line following this `subdir()` command. Variables defined in that `meson.build` file are then available for use in later parts of the current build file and in all subsequent build files executed with `subdir()`.</p><p>Note that this means that each `meson.build` file in a source tree can and must only be executed once.</p> <p><b>POSARGS</b></p>
<p><b>dir_name</b> <i>str</i>, <b>required</b>
</p><p>Directory relative to the current `meson.build` to enter.</p><p>Cannot contain `..`</p> 
<p><b>KWARGS</b></p><p><b>if_found</b> <i>list[dep]</i>, since 0.44.0
</p><p>Only enter the subdir if all <i>dep.found</i> methods return `true`.</p>
 <h3>subdir_done()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> subdir_done()</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>Stops further interpretation of the Meson script file from the point of the invocation. All steps executed up to this point are valid and will be executed by Meson. This means that all targets defined before the call of <i>subdir_done</i> will be built.</p><p>If the current script was called by `subdir`, the execution returns to the calling directory and continues as if the script had reached the end. If the current script is the top level script, Meson configures the project as defined up to this point.</p> <p><b>EXAMPLE</b></p> 
<p>project('example exit', 'cpp')
<br/>
executable('exe1', 'exe1.cpp')
<br/>
subdir_done()
<br/>
executable('exe2', 'exe2.cpp')
</p><p>The executable `exe1` will be built, while the executable `exe2` is not built.</p> <h3>subproject()</h3>
<p><b>SYNOPSIS</b></p><p><i>subproject</i> subproject(
</p><p>subproject_name,
<br/>
default_options:,
<br/>
required: <b>true</b>,
<br/>
version:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Takes the project specified in the positional argument and brings that in the current build specification by returning a <i>subproject</i> object. Subprojects must always be placed inside the `subprojects` directory at the top source directory. So for example a subproject called `foo` must be located in `${MESON_SOURCE_ROOT}/subprojects/foo`.</p><p>- `default_options` <b>(since 0.37.0)</b>: an array of default option values that override those set in the subproject's `meson.options` (like `default_options` in `project`, they only have effect when Meson is run for the first time, and command line arguments override any default options in build files). <b>(since 0.54.0)</b>: `default_library` built-in option can also be overridden. <b>(since 1.2.0)</b>: A dictionary may be passed instead of array. <br/> - `version`: works just like the same as in `dependency`. It specifies what version the subproject should be, as an example `&gt;=1.0.1` <br/> - `required` <b>(since 0.48.0)</b>: By default, `required` is `true` and Meson will abort if the subproject could not be setup. You can set this to `false` and then use the `.found()` method on the <i>subproject</i> object. You may also pass the value of a <i>`feature`</i>[0] option, same as <i>dependency</i>.</p>
<p>Note that you can use the returned <i>subproject</i> object to access any variable in the subproject. However, if you want to use a dependency object from inside a subproject, an easier way is to use the `fallback:` keyword argument to <i>dependency</i>.</p>
<p><i>See additional documentation</i>[26].</p> <p><b>POSARGS</b></p>
<p><b>subproject_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the subproject. The subproject must exist in the `subprojects` directory (or the directory specified in the `subproject_dir` of <i>project</i>) as a directory or wrap file.</p>

<p><b>KWARGS</b></p><p><b>default_options</b> <i>list[str] | dict[str | bool | int | list[str]]</i>, since 0.37.0
</p><p>An array of default option values that override those set in the subproject's `meson.options` (like `default_options` in <i>project</i>, they only have effect when Meson is run for the first time, and command line arguments override any default options in build files). <b>(since 0.54.0)</b>: `default_library` built-in option can also be overridden. <b>(since 1.2.0)</b>: A dictionary may now be passed.</p>
<p><b>required</b> <i>bool | feature</i>, default: true, since 0.48.0 <br/>
</p>
<p>Works just the same as in <i>dependency</i>.</p>
<p><b>version</b> <i>str | list[str]</i> <br/>
</p>
<p>Works just like the same as in <i>dependency</i>. It specifies what version the subproject should be, as an example `&gt;=1.0.1`.</p>
 <h3>summary()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> summary(
</p><p>key_or_dict,
<br/>
[value],
<br/>
bool_yn: <b>false</b>,
<br/>
list_sep:,
<br/>
section:,
</p><p>)</p><p>since 0.53.0</p> <p><b>DESCRIPTION</b></p>
<p>This function is used to summarize build configuration at the end of the build process. This function provides a way for projects (and subprojects) to report this information in a clear way.</p><p>The content is a series of key/value pairs grouped into sections. If the section keyword argument is omitted, those key/value pairs are implicitly grouped into a section with no title. key/value pairs can optionally be grouped into a dictionary, but keep in mind that dictionaries do not guarantee ordering. `key` must be string, `value` can be:</p>
<p>- an integer, boolean or string <br/> - <b>since 0.57.0</b> an external program or a dependency <br/> - <b>since 0.58.0</b> a feature option <br/> - a list of those.</p>
<p>Instead of calling summary as `summary(key, value)`, it is also possible to directly pass a dictionary to the <i>summary</i> function, as seen in the example below.</p>
<p>`summary()` can be called multiple times as long as the same section/key pair doesn't appear twice. All sections will be collected and printed at the end of the configuration in the same order as they have been called.</p> <p><b>POSARGS</b></p>
<p><b>key_or_dict</b> <i>str | dict[str | bool | int | dep | external_program | list[str | bool | int | dep | external_program]]</i>, <b>required</b>
</p><p>The name of the new entry, or a dict containing multiple entries. If a dict is passed it is equivalent to calling summary() once for each key-value pair. Keep in mind that dictionaries do not guarantee ordering.</p>

<p><b>OPTARGS</b></p><p><b>value</b> <i>str | bool | int | dep | external_program | list[str | bool | int | dep | external_program]</i>
</p><p>The value to print for the `key`. Only valid if `key_or_dict` is a str.</p>

<p><b>KWARGS</b></p><p><b>bool_yn</b> <i>bool</i>, default: false
</p><p>Convert bool values to yes and no</p>
<p><b>list_sep</b> <i>str</i>, since 0.54.0 <br/>
</p>
<p>The separator to use when printing list values in this summary. If no separator is given, each list item will be printed on its own line.</p>
<p><b>section</b> <i>str</i> <br/>
</p>
<p>The section to put this summary information under. If the section keyword argument is omitted, key/value pairs are implicitly grouped into a section with no title.</p>

<p><b>EXAMPLE</b></p><p>Example `meson.build`:</p><p>project('My Project', version : '1.0')
<br/>
summary({'bindir': get_option('bindir'),
<br/> 'libdir': get_option('libdir'),
<br/> 'datadir': get_option('datadir'),
<br/> }, section: 'Directories')
<br/>
summary({'Some boolean': false,
<br/> 'Another boolean': true,
<br/> 'Some string': 'Hello World',
<br/> 'A list': ['string', 1, true],
<br/> }, section: 'Configuration')
</p><p>Output:</p><p>My Project 1.0</p><p> <br/> Directories <br/> prefix : /opt/gnome <br/> bindir : bin <br/> libdir : lib/x86_64-linux-gnu <br/> datadir : share</p>
<p> <br/> Configuration <br/> Some boolean : False <br/> Another boolean: True <br/> Some string : Hello World <br/> A list : string <br/> 1 <br/> True <br/>
</p>  <h3>test()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> test(
</p><p>name,
<br/>
executable,
<br/>
args:,
<br/>
depends:,
<br/>
env:,
<br/>
is_parallel: <b>true</b>,
<br/>
priority: <b>0</b>,
<br/>
protocol: <b>'exitcode'</b>,
<br/>
should_fail: <b>false</b>,
<br/>
suite:,
<br/>
timeout: <b>30</b>,
<br/>
verbose: <b>false</b>,
<br/>
workdir:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Defines a test to run with the test harness. Takes two positional arguments, the first is the name of the test and the second is the executable to run. The executable can be an <i>exe</i> object returned by <i>executable</i> or an <i>external_program</i> object] returned by <i>find_program</i>.</p><p><b>(since 0.55.0)</b> When cross compiling, if an exe_wrapper is needed and defined the environment variable `MESON_EXE_WRAPPER` will be set to the string value of that wrapper (implementation detail: using `mesonlib.join_args`). Test scripts may use this to run cross built binaries. If your test needs `MESON_EXE_WRAPPER` in cross build situations it is your responsibility to return code 77 to tell the harness to report &quot;skip&quot;.</p>
<p>By default, environment variable <i>`MALLOC_PERTURB_`</i>[27] is automatically set by `meson test` to a random value between 1..255. This can help find memory leaks on configurations using glibc, including with non-GCC compilers. However, this can have a performance impact, and may fail a test due to external libraries whose internals are out of the user's control. To check if this feature is causing an expected runtime crash, disable the feature by temporarily setting environment variable `MALLOC_PERTURB_=0`. While it's preferable to only temporarily disable this check, if a project requires permanent disabling of this check in meson.build do like:</p>
<p>nomalloc = environment({'MALLOC_PERTURB_': '0'})</p><p>test(..., env: nomalloc, ...) <br/>
</p>
<p>By default, the environment variables `ASAN_OPTIONS`, `UBSAN_OPTIONS`, and `MSAN_OPTIONS` are set to enable aborting on detected violations and to give a backtrace. To suppress this, `ASAN_OPTIONS`, `UBSAN_OPTIONS`, or `MSAN_OPTIONS` can be set in the environment.</p><p>In addition to running individual executables as test cases, `test()` can also be used to invoke an external test harness. In this case, it is best to use `verbose: true` <b>(since 0.62.0)</b> and, if supported by the external harness, `protocol: 'tap'` <b>(since 0.50.0)</b>. This will ensure that Meson logs each subtest as it runs, instead of including the whole log at the end of the run.</p>
<p>Defined tests can be run in a backend-agnostic way by calling `meson test` inside the build dir, or by using backend-specific commands, such as `ninja test` or `msbuild RUN_TESTS.vcxproj`.</p> <p><b>POSARGS</b></p>
<p><b>name</b> <i>str</i>, <b>required</b>
</p><p>The <b>unique</b> test id</p>
<p><b>executable</b> <i>exe | jar | external_program | file | custom_tgt | custom_idx</i>, <b>required</b> <br/>
</p>
<p>The program to execute. <b>(Since 1.4.0)</b> A CustomTarget is also accepted.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str | file | build_tgt | custom_tgt | custom_idx | external_program]</i>
</p><p>Arguments to pass to the executable</p>
<p><b>depends</b> <i>list[build_tgt | custom_tgt]</i>, since 0.46.0 <br/>
</p>
<p>specifies that this test depends on the specified target(s), even though it does not take any of them as a command line argument. This is meant for cases where test finds those targets internally, e.g. plugins or globbing. Those targets are built before test is executed even if they have `build_by_default : false`.</p>
<p><b>env</b> <i>env | list[str] | dict[str]</i> <br/>
</p>
<p>environment variables to set, such as `['NAME1=value1', ´NAME2=value2']`, or an <i>env</i> object which allows more sophisticated environment juggling. <b>(Since 0.52.0)</b> A dictionary is also accepted.</p>
<p><b>is_parallel</b> <i>bool</i>, default: true <br/>
</p>
<p>when false, specifies that no other test must be running at the same time as this test</p>
<p><b>priority</b> <i>int</i>, default: 0, since 0.52.0 <br/>
</p>
<p>specifies the priority of a test. Tests with a higher priority are <b>started</b> before tests with a lower priority. The starting order of tests with identical priorities is implementation-defined. The default priority is 0, negative numbers are permitted.</p>
<p><b>protocol</b> <i>str</i>, default: 'exitcode', since 0.50.0 <br/>
</p>
<p>specifies how the test results are parsed and can be one of `exitcode`, `tap`, or `gtest`. For more information about test harness protocol read <i>Unit Tests</i>[1]. The following values are accepted:</p><p>- `exitcode`: the executable's exit code is used by the test harness to record the outcome of the test). <br/> - `tap`: <i>Test Anything Protocol</i>[2]. <br/> - `gtest` <b>(since 0.55.0)</b>: for Google Tests. <br/> - `rust` <b>(since 0.56.0)</b>: for native rust tests</p> <p><b>should_fail</b> <i>bool</i>, default: false <br/>
</p>
<p>when true the test is considered passed if the executable returns a non-zero return value (i.e. reports an error)</p>
<p><b>suite</b> <i>str | list[str]</i> <br/>
</p>
<p>`'label'` (or list of labels `['label1', 'label2']`) attached to this test. The suite name is qualified by a (sub)project name resulting in `(sub)project_name:label`. In the case of a list of strings, the suite names will be `(sub)project_name:label1`, `(sub)project_name:label2`, etc.</p>
<p><b>timeout</b> <i>int</i>, default: 30 <br/>
</p>
<p>the amount of seconds the test is allowed to run, a test that exceeds its time limit is always considered failed, defaults to 30 seconds. <b>Since 0.57</b> if timeout is `&lt;= 0` the test has infinite duration, in previous versions of Meson the test would fail with a timeout immediately.</p>
<p><b>verbose</b> <i>bool</i>, default: false, since 0.62.0 <br/>
</p>
<p>if true, forces the test results to be logged as if `--verbose` was passed to `meson test`.</p>
<p><b>workdir</b> <i>str</i> <br/>
</p>
<p>absolute path that will be used as the working directory for the test</p>
 <h3>unset_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> unset_variable(varname)</p><p>since 0.60.0</p> <p><b>DESCRIPTION</b></p>
<p>Unsets a variable. Referencing a variable which has been unset is an error until it has been set again.</p>
<p><b>POSARGS</b></p>
<p><b>varname</b> <i>str</i>, <b>required</b>
</p><p>The variable to unset.</p>
 <h3>vcs_tag()</h3>
<p><b>SYNOPSIS</b></p><p><i>custom_tgt</i> vcs_tag(
</p><p>command:,
<br/>
fallback: <b>[[meson.project_version]]</b>,
<br/>
input:,
<br/>
install: <b>false</b>,
<br/>
install_dir:,
<br/>
install_mode:,
<br/>
install_tag:,
<br/>
output:,
<br/>
replace_string: <b>'@VCS_TAG@'</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>This command detects revision control commit information at build time and places it in the specified output file. This file is guaranteed to be up to date on every build. Keywords are similar to <i>custom_target</i>.</p><p>Meson will read the contents of `input`, substitute the `replace_string` with the detected revision number, and write the result to `output`. This method returns a <i>custom_tgt</i> object that (as usual) should be used to signal dependencies if other targets use the file outputted by this.</p>
<p>For example, if you generate a header with this and want to use that in a build target, you must add the return value to the sources of that build target. Without that, Meson will not know the order in which to build the targets.</p>
<p>If you desire more specific behavior than what this command provides, you should use <i>custom_target</i>.</p> <p><b>KWARGS</b></p>
<p><b>command</b> <i>list[exe | external_program | custom_tgt | file | str]</i>
</p><p>The command to execute, see <i>custom_target</i> for details on how this command must be specified.</p><p>This parameter is optional. If it is absent, Meson will try its best to find a suitable default command.</p>
<p><b>(since 0.62.0)</b> <i>file</i> is accepted.</p>
<p><b>(since 0.63.0)</b> <i>custom_tgt</i>, <i>exe</i>, and <i>external_program</i> are accepted.</p> <p><b>fallback</b> <i>str</i>, default: [[meson.project_version]] <br/>
</p>
<p>Version number to use when no revision control information is present, such as when building from a release tarball.</p>
<p><b>input</b> <i>list[build_tgt | custom_idx | custom_tgt | external_program | extracted_obj | file | generated_list | str]</i>, <b>required</b> <br/>
</p>
<p>File to modify (e.g. `version.c.in`).</p>
<p><b>install</b> <i>bool</i>, default: false, since 1.7.0 <br/>
</p>
<p>When true, this generated file is installed during the install step, and `install_dir` must be set and not empty.</p>
<p><b>install_dir</b> <i>str</i>, since 1.7.0 <br/>
</p>
<p>The subdirectory to install the generated file to (e.g. `share/myproject`).</p>
<p><b>install_mode</b> <i>list[str | int]</i>, since 1.7.0 <br/>
</p>
<p>Specify the file mode in symbolic format and optionally the owner/uid and group/gid for the installed files.</p><p>See the `install_mode` kwarg of <i>install_data</i> for more information.</p> <p><b>install_tag</b> <i>str</i>, since 1.7.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default the file has no install tag which means it is not being installed when `--tags` argument is specified.</p>
<p><b>output</b> <i>str</i>, <b>required</b> <br/>
</p>
<p>File to write the results to (e.g. `version.c`).</p>
<p><b>replace_string</b> <i>str</i>, default: '@VCS_TAG@' <br/>
</p>
<p>String in the input file to substitute with the commit information.</p>
 <h3>warning()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> warning(text, more_text...)</p><p>since 0.44.0</p> <p><b>DESCRIPTION</b></p>
<p>This function prints its argument to stdout prefixed with WARNING:.</p>
<p><b>POSARGS</b></p>
<p><b>text</b> <i>str | int | bool | list[str | int | bool] | dict[str | int | bool]</i>, <b>required</b>
</p><p>The message to print.</p>

<p><b>VARARGS</b></p><p><b>more_text</b> <i>str | int | bool | list[str | int | bool] | dict[str | int | bool]</i>, 0...N times, since 0.54.0
</p><p>Additional text that will be printed separated by spaces.</p>
 <h3>bool.to_int()</h3>
<p><b>SYNOPSIS</b></p><p><i>int</i> bool.to_int()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `1` if `true` and `0` if `false`</p>
 <h3>bool.to_string()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> bool.to_string([true_str], [false_str])</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the string `'true'` if the boolean is true or `'false'` otherwise. You can also pass it two strings as positional arguments to specify what to return for true/false. For instance, `bool.to_string('yes', 'no')` will return `yes` if the boolean is true and `no` if it is false.</p>
<p><b>OPTARGS</b></p>
<p><b>true_str</b> <i>str</i>, default: 'true'
</p><p>The string to return when the boolean is `true`</p>
<p><b>false_str</b> <i>str</i>, default: 'false' <br/>
</p>
<p>The string to return when the boolean is `false`</p>
 <h3>both_libs.get_shared_lib()</h3>
<p><b>SYNOPSIS</b></p><p><i>lib</i> both_libs.get_shared_lib()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the stored shared library</p>
 <h3>both_libs.get_static_lib()</h3>
<p><b>SYNOPSIS</b></p><p><i>lib</i> both_libs.get_static_lib()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the stored static library</p>
 <h3>build_machine.cpu()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_machine.cpu()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a more specific CPU name, such as `i686`, `armv8l`, etc.</p>
 <h3>build_machine.cpu_family()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_machine.cpu_family()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the CPU family name. <i>This table</i>[28] contains all known CPU families. These are guaranteed to continue working.</p>
 <h3>build_machine.endian()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_machine.endian()</p>
<p><b>DESCRIPTION</b></p>
<p>returns `'big'` on big-endian systems and `'little'` on little-endian systems.</p>
 <h3>build_machine.kernel()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_machine.kernel()</p><p>since 1.2.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the name of the Operating System Kernel, such as `linux`, `xnu`, and `nt`. <i>See here for more complete</i> <i>list</i>[29] These are more specific than `system`. If this cannot be detected (for the build machine), or is not set in the cross file (for the host machine when cross compiling), calling this method is fatal.</p>
 <h3>build_machine.subsystem()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_machine.subsystem()</p><p>since 1.2.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the variant of the operating system, such as `ios` and `tvos`. <i>See</i> <i>here for more complete list</i>[28] These are more specific than `system`. If this cannot be detected (for the build machine), or is not set in the cross file (for the host machine when cross compiling), calling this method is fatal.</p>
 <h3>build_machine.system()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_machine.system()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the operating system name. <i>This table</i>[30] Lists all of the currently known Operating System names, these are guaranteed to continue working.</p>
 <h3>build_tgt.extract_all_objects()</h3>
<p><b>SYNOPSIS</b></p><p><i>extracted_obj</i> build_tgt.extract_all_objects(
</p><p>recursive: <b>true</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Acts the same as `extract_objects`, but returns all object files generated by this target.</p><p>By default only objects built for this target are returned to maintain backward compatibility with previous versions. The default value for the `recursive` kwarg will eventually be changed to `true` in a future version.</p> <p><b>KWARGS</b></p>
<p><b>recursive</b> <i>bool</i>, default: true, since 0.46.0
</p><p>Also return objects passed to the `objects` argument of this target.</p>
 <h3>build_tgt.extract_objects()</h3>
<p><b>SYNOPSIS</b></p><p><i>extracted_obj</i> build_tgt.extract_objects(source...)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns an opaque value representing the object files generated for those source files. This is typically used to take single object files and link them to unit tests or to compile some source files with custom flags. To use the object file(s) in another build target, use the `objects:` keyword argument to a <i>build_target</i> or <i>declare_dependency</i>, or include them in the command line of a <i>custom_target</i>.</p>
<p><b>VARARGS</b></p>
<p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 1...N times
</p><p>Source filenames for which the built objects should be extracted.</p>
 <h3>build_tgt.found()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> build_tgt.found()</p><p>since 0.59.0</p> <p><b>DESCRIPTION</b></p>
<p>Always returns `true`. This function is meant to make executables objects feature compatible with <i>external_program</i> objects. This simplifies use-cases where an executable is used instead of an <i>external_program</i>.</p>
 <h3>build_tgt.full_path()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_tgt.full_path()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a full path pointing to the result target file. <b></b>NOTE:<b></b> In most cases using the object itself will do the same job as this and will also allow Meson to setup inter-target dependencies correctly. Please file a bug if that doesn't work for you.</p>
 <h3>build_tgt.get_id()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_tgt.get_id()</p><p>since 0.26.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a unique id for the target</p>
 <h3>build_tgt.name()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_tgt.name()</p><p>since 0.54.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the name of the target.</p>
 <h3>build_tgt.outdir()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_tgt.outdir()</p><p>since 0.26.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the output directory relative to the build root of the target</p>
 <h3>build_tgt.path()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> build_tgt.path()</p><p><b>deprecated</b> since 0.59.0, since 0.59.0</p> <p><b>DESCRIPTION</b></p>
<p>Does the exact same as <i>build_tgt.full_path</i>. <b></b>NOTE<b></b>: This function is solely kept for compatibility with <i>external_program</i> objects. It will be removed once the, also deprecated, corresponding `path()` function in the <i>external_program</i> object is removed.</p>
 <h3>build_tgt.private_dir_include()</h3>
<p><b>SYNOPSIS</b></p><p><i>inc</i> build_tgt.private_dir_include()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a value that works like <i>include_directories</i>, but points to the private directory of this target. Usually only needed if an another target needs to access some generated internal headers of this target.</p>
 <h3>cfg_data.get()</h3>
<p><b>SYNOPSIS</b></p><p><i>str | int | bool</i> cfg_data.get(varname, [default_value])</p><p>since 0.38.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the value of `varname`, if the value has not been set returns `default_value` if it is defined <b>(since 0.38.0)</b> and errors out if not</p>
<p><b>POSARGS</b></p>
<p><b>varname</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to query</p>

<p><b>OPTARGS</b></p><p><b>default_value</b> <i>str | int | bool</i>
</p><p>The default value to return when `varname` does not exist</p>
 <h3>cfg_data.get_unquoted()</h3>
<p><b>SYNOPSIS</b></p><p><i>str | int | bool</i> cfg_data.get_unquoted(varname, [default_value])</p><p>since 0.44.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the value of `varname` but without surrounding double quotes (`&quot;`). If the value has not been set returns `default_value` if it is defined and errors out if not.</p>
<p><b>POSARGS</b></p>
<p><b>varname</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to query</p>

<p><b>OPTARGS</b></p><p><b>default_value</b> <i>str | int | bool</i>
</p><p>The default value to return when `varname` does not exist</p>
 <h3>cfg_data.has()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> cfg_data.has(varname)</p>
<p><b>DESCRIPTION</b></p>
<p>returns `true` if the specified variable is set</p>
<p><b>POSARGS</b></p>
<p><b>varname</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to query</p>
 <h3>cfg_data.keys()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> cfg_data.keys()</p><p>since 0.57.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns an array of keys of the configuration data object.</p><p>You can iterate over this array with the <i>`foreach`</i> <i>statement</i>[31].</p>  <h3>cfg_data.merge_from()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> cfg_data.merge_from(other)</p><p>since 0.42.0</p> <p><b>DESCRIPTION</b></p>
<p>Takes as argument a different configuration data object and copies all entries from that object to the current.</p>
<p><b>POSARGS</b></p>
<p><b>other</b> <i>cfg_data</i>, <b>required</b>
</p><p>The other <i>cfg_data</i> object to merge into this one.</p>
 <h3>cfg_data.set()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> cfg_data.set(varname, value, description:)</p>
<p><b>DESCRIPTION</b></p>
<p>Sets a variable to a given value</p>
<p><b>POSARGS</b></p>
<p><b>varname</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to set</p>
<p><b>value</b> <i>str | int | bool</i>, <b>required</b> <br/>
</p>
<p>The value to set</p>

<p><b>KWARGS</b></p><p><b>description</b> <i>str</i>
</p><p>Message / Comment that will be written in the result file. The replacement assumes a file with C syntax. If your generated file is source code in some other language, you probably don't want to add a description field because it most likely will cause a syntax error.</p>
 <h3>cfg_data.set10()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> cfg_data.set10(varname, value, description:)</p>
<p><b>DESCRIPTION</b></p>
<p>Is the same as <i>cfg_data.set</i> but the value is either `true` or `false` and will be written as 1 or 0, respectively</p>
<p><b>POSARGS</b></p>
<p><b>varname</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to set</p>
<p><b>value</b> <i>bool | int</i>, <b>required</b> <br/>
</p>
<p>The value to set as either `1` or `0`</p><p>Passing numbers was never intended to work, and since 0.62 it has been deprecated. It will be removed in a future version of Meson. If you need to pass numbers use the `.set` method.</p> 
<p><b>KWARGS</b></p><p><b>description</b> <i>str</i>
</p><p>Message / Comment that will be written in the result file. The replacement assumes a file with C syntax. If your generated file is source code in some other language, you probably don't want to add a description field because it most likely will cause a syntax error.</p>

<p><b>WARNINGS</b></p><p>numeric values &lt; 0 have the surprising behavior of being converted to `true`, values &gt; 1 have the more expected but unintentional behavior of being interpreted as `true`.</p> <h3>cfg_data.set_quoted()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> cfg_data.set_quoted(varname, value, description:)</p>
<p><b>DESCRIPTION</b></p>
<p>Is same as <i>cfg_data.set</i> but quotes the value in double quotes (`&quot;`)</p>
<p><b>POSARGS</b></p>
<p><b>varname</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to set</p>
<p><b>value</b> <i>str | int | bool</i>, <b>required</b> <br/>
</p>
<p>The value to set</p>

<p><b>KWARGS</b></p><p><b>description</b> <i>str</i>
</p><p>Message / Comment that will be written in the result file. The replacement assumes a file with C syntax. If your generated file is source code in some other language, you probably don't want to add a description field because it most likely will cause a syntax error.</p>
 <h3>cmake.subproject_options()</h3>
<p><b>SYNOPSIS</b></p><p><i>cmake_options</i> cmake.subproject_options()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns an empty `cmake_options` object.</p>
 <h3>cmake_options.add_cmake_defines()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> cmake_options.add_cmake_defines(defines...)</p>
<p><b>DESCRIPTION</b></p>
<p>Add CMake defines (`-D&lt;VAR&gt;=&lt;VAL&gt;`) to the CMake commandline</p>
<p><b>VARARGS</b></p>
<p><b>defines</b> <i>dict[str]</i>, 0...N times
</p><p>A `key` `value` map of CMake defines to add (`-D&lt;key&gt;=&lt;val&gt;`)</p>
 <h3>compiler.alignment()</h3>
<p><b>SYNOPSIS</b></p><p><i>int</i> compiler.alignment(typename, args:, dependencies:, prefix:)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the alignment of the specified type. For C-like languages, For C-like languages, the header `stddef.h` and `stdio.h` are included implicitly for native compilation, only `stddef.h` is included when cross-compiling.</p>
<p><b>POSARGS</b></p>
<p><b>typename</b> <i>str</i>, <b>required</b>
</p><p>The name of the type to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
 <h3>compiler.check_header()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.check_header(
</p><p>header_name,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
<br/>
required: <b>false</b>,
</p><p>)</p><p>since 0.47.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns true if the specified header is <b>usable</b> with the specified prefix, dependencies, and arguments.</p>
<p><b>POSARGS</b></p>
<p><b>header_name</b> <i>str</i>, <b>required</b>
</p><p>The header to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 0.50.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the header check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.cmd_array()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> compiler.cmd_array()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns an array containing the command(s) for the compiler.</p>
 <h3>compiler.compiles()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.compiles(
</p><p>code,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
name:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
required: <b>false</b>,
<br/>
werror: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if the code compiles.</p>
<p><b>POSARGS</b></p>
<p><b>code</b> <i>str | file</i>, <b>required</b>
</p><p>The source code to check.</p><p>If a string is passed, the code is used directly. If a <i>file</i> object is passed, its content is used for the compiler check.</p> 
<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>name</b> <i>str</i> <br/>
</p>
<p>The name to use for printing a message about the compiler check. If this keyword argument is not passed, no message will be printed about the check.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 1.5.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
<p><b>werror</b> <i>bool</i>, default: false, since 1.3.0 <br/>
</p>
<p>When set to `true`, compiler warnings are treated as error.</p>
 <h3>compiler.compute_int()</h3>
<p><b>SYNOPSIS</b></p><p><i>int</i> compiler.compute_int(
</p><p>expr,
<br/>
args:,
<br/>
dependencies:,
<br/>
guess:,
<br/>
high: <b>1024</b>,
<br/>
include_directories:,
<br/>
low: <b>-1024</b>,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
</p><p>)</p><p>since 0.40.0</p> <p><b>DESCRIPTION</b></p>
<p>Computes the value of the given expression (as an example `1 + 2`). When cross compiling this is evaluated with an iterative algorithm, you can specify keyword arguments `low` (defaults to -1024), `high` (defaults to 1024) and `guess` to specify max and min values for the search and the value to try first. For C-like languages, the header `stddef.h` and `stdio.h` are included implicitly for native compilation, only `stddef.h` is included when cross-compiling.</p>
<p><b>POSARGS</b></p>
<p><b>expr</b> <i>str</i>, <b>required</b>
</p><p>The expression to compute.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>guess</b> <i>int</i> <br/>
</p>
<p>The value to try first.</p>
<p><b>high</b> <i>int</i>, default: 1024 <br/>
</p>
<p>The max value.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>low</b> <i>int</i>, default: -1024 <br/>
</p>
<p>The min value.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
 <h3>compiler.find_library()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> compiler.find_library(
</p><p>libname,
<br/>
dirs:,
<br/>
disabler: <b>false</b>,
<br/>
has_headers:,
<br/>
header_args:,
<br/>
header_dependencies:,
<br/>
header_include_directories:,
<br/>
header_no_builtin_args: <b>false</b>,
<br/>
header_prefix:,
<br/>
header_required:,
<br/>
required: <b>true</b>,
<br/>
static: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Tries to find the library specified in the positional argument.</p>
<p><b>POSARGS</b></p>
<p><b>libname</b> <i>str</i>, <b>required</b>
</p><p>The library to find.</p>

<p><b>KWARGS</b></p><p><b>dirs</b> <i>list[str]</i>
</p><p>Additional directories to search in.</p><p>By default the library is searched for in the system library directory (e.g. /usr/lib). Specifying more directories here, causes Meson to search in those directories as well as the system directories.</p> <p><b>disabler</b> <i>bool</i>, default: false, since 0.49.0 <br/>
</p>
<p>If `true`, this method will return a <i>disabler</i> on a failed check.</p>
<p><b>has_headers</b> <i>list[str]</i>, since 0.50.0 <br/>
</p>
<p>List of headers that must be found as well. This check is equivalent to checking each header with a <i>compiler.has_header</i> call.</p><p>When used, kwargs that <i>compiler.has_header</i> would accept can be passed here prefixed with `header_`, and will have the same effect on the header check.</p> <p><b>header_args</b> <i>list[str]</i>, since 0.51.0 <br/>
</p>
<p>When the `has_headers` kwarg is also used, this argument is passed to <i>compiler.has_header</i> as `args`.</p>
<p><b>header_dependencies</b> <i>dep | list[dep]</i>, since 0.51.0 <br/>
</p>
<p>When the `has_headers` kwarg is also used, this argument is passed to <i>compiler.has_header</i> as `dependencies`.</p>
<p><b>header_include_directories</b> <i>inc | list[inc]</i>, since 0.51.0 <br/>
</p>
<p>When the `has_headers` kwarg is also used, this argument is passed to <i>compiler.has_header</i> as `include_directories`.</p>
<p><b>header_no_builtin_args</b> <i>bool</i>, default: false, since 0.51.0 <br/>
</p>
<p>When the `has_headers` kwarg is also used, this argument is passed to <i>compiler.has_header</i> as `no_builtin_args`.</p>
<p><b>header_prefix</b> <i>str</i>, since 0.51.0 <br/>
</p>
<p>When the `has_headers` kwarg is also used, this argument is passed to <i>compiler.has_header</i> as `prefix`.</p>
<p><b>header_required</b> <i>bool | feature</i>, since 0.50.0 <br/>
</p>
<p>When used in conjunction with the has_headers keyword, set the requirement of the headers.</p>
<p><b>required</b> <i>bool | feature</i>, default: true <br/>
</p>
<p>If set `true`, Meson will abort with an error if the library could not be found. Otherwise, Meson will continue and the found method of the returned object will return `false`.</p><p>When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
<p><b>(since 0.47.0)</b> The value of a `feature` option can also be passed here.</p> <p><b>static</b> <i>bool</i>, default: false, since 0.51.0 <br/>
</p>
<p>If `true`, the search is limited to static libraries only. Setting this value to `false` (the default) will search for both shared <b>and</b> static libraries.</p>
 <h3>compiler.first_supported_argument()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> compiler.first_supported_argument(arg...)</p><p>since 0.43.0</p> <p><b>DESCRIPTION</b></p>
<p>Given a list of strings, returns a single-element list containing the first argument that passes the <i>compiler.has_argument</i> test or an empty array if none pass.</p>
<p><b>VARARGS</b></p>
<p><b>arg</b> <i>str</i>, 0...N times
</p><p>The arguments to check.</p>
 <h3>compiler.first_supported_link_argument()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> compiler.first_supported_link_argument(arg...)</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>Given a list of strings, returns the first argument that passes the <i>compiler.has_link_argument</i> test or an empty array if none pass.</p>
<p><b>VARARGS</b></p>
<p><b>arg</b> <i>str</i>, 0...N times
</p><p>The link arguments to check.</p>
 <h3>compiler.get_argument_syntax()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> compiler.get_argument_syntax()</p><p>since 0.49.0</p> <p><b>DESCRIPTION</b></p>
<p>returns a string identifying the type of arguments the compiler takes. Can be one of `gcc`, `msvc`, or an undefined string value. This method is useful for identifying compilers that are not gcc or msvc, but use the same argument syntax as one of those two compilers such as clang or icc, especially when they use different syntax on different operating systems.</p>
 <h3>compiler.get_define()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> compiler.get_define(
</p><p>definename,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
</p><p>)</p><p>since 0.40.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the given preprocessor symbol's value as a string or empty string if it is not defined.</p><p><b>(since 0.47.0)</b> This method will concatenate string literals as the compiler would. E.g. `&quot;a&quot; &quot;b&quot;` will become `&quot;ab&quot;`.</p> <p><b>POSARGS</b></p>
<p><b>definename</b> <i>str</i>, <b>required</b>
</p><p>The define to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
 <h3>compiler.get_id()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> compiler.get_id()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a string identifying the compiler. For example, `gcc`, `msvc`, <i>and more</i>[32].</p>
 <h3>compiler.get_linker_id()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> compiler.get_linker_id()</p><p>since 0.53.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string identifying the linker. For example, `ld.bfd`, `link`, <i>and more</i>[33].</p>
 <h3>compiler.get_supported_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> compiler.get_supported_arguments(
</p><p>arg...,
<br/>
checked: <b>'off'</b>,
</p><p>)</p><p>since 0.43.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns an array containing only the arguments supported by the compiler, as if <i>compiler.has_argument</i> were called on them individually.</p>
<p><b>VARARGS</b></p>
<p><b>arg</b> <i>str</i>, 0...N times
</p><p>The arguments to check.</p>

<p><b>KWARGS</b></p><p><b>checked</b> <i>str</i>, default: 'off', since 0.59.0
</p><p>Supported values:
<br/> - `'off'`: Quietly ignore unsupported arguments
<br/> - `'warn'`: Print a warning for unsupported arguments
<br/> - `'require'`: Abort if at least one argument is not supported</p>
 <h3>compiler.get_supported_function_attributes()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> compiler.get_supported_function_attributes(name...)</p><p>since 0.48.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns an array containing any names that are supported GCC style attributes. Equivalent to <i>compiler.has_function_attribute</i> was called on each of them individually.</p>
<p><b>VARARGS</b></p>
<p><b>name</b> <i>str</i>, 1...N times
</p><p>The attribute names to check.</p>
 <h3>compiler.get_supported_link_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> compiler.get_supported_link_arguments(arg...)</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns an array containing only the arguments supported by the compiler, as if <i>compiler.has_link_argument</i> were called on them individually.</p>
<p><b>VARARGS</b></p>
<p><b>arg</b> <i>str</i>, 0...N times
</p><p>The link arguments to check.</p>
 <h3>compiler.has_argument()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_argument(argument, required: <b>false</b>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if the compiler accepts the specified command line argument, that is, can compile code without erroring out or printing a warning about an unknown flag.</p>
<p><b>POSARGS</b></p>
<p><b>argument</b> <i>str</i>, <b>required</b>
</p><p>The argument to check.</p>

<p><b>KWARGS</b></p><p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0
</p><p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_define()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_define(
</p><p>definename,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
</p><p>)</p><p>since 1.3.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns true if the given preprocessor symbol is <b>defined</b>.</p>
<p><b>POSARGS</b></p>
<p><b>definename</b> <i>str</i>, <b>required</b>
</p><p>The define to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
 <h3>compiler.has_function()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_function(
</p><p>funcname,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
<br/>
required: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if the given function is provided by the standard library or a library passed in with the `args` keyword.</p>
<p><b>POSARGS</b></p>
<p><b>funcname</b> <i>str</i>, <b>required</b>
</p><p>The function to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_function_attribute()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_function_attribute(
</p><p>name,
<br/>
required: <b>false</b>,
</p><p>)</p><p>since 0.48.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns `true` if the compiler supports the GNU style (`__attribute__(...)`) `name`. This is preferable to manual compile checks as it may be optimized for compilers that do not support such attributes. <i>This table</i>[34] lists all of the supported attributes.</p>
<p><b>POSARGS</b></p>
<p><b>name</b> <i>str</i>, <b>required</b>
</p><p>The attribute name to check.</p>

<p><b>KWARGS</b></p><p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0
</p><p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_header()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_header(
</p><p>header_name,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
<br/>
required: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if the specified header is <b>exists</b> with the specified prefix, dependencies, and arguments.</p><p>This method is faster than <i>compiler.check_header</i> since it only does a pre-processor check.</p> <p><b>POSARGS</b></p>
<p><b>header_name</b> <i>str</i>, <b>required</b>
</p><p>The header to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 0.50.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the header check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_header_symbol()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_header_symbol(
</p><p>header,
<br/>
symbol,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
<br/>
required: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Detects whether a particular symbol is declared in the specified header.</p><p>Symbols here include function, variable, `#define`, type definition, etc.</p> <p><b>POSARGS</b></p>
<p><b>header</b> <i>str</i>, <b>required</b>
</p><p>The header to check.</p>
<p><b>symbol</b> <i>str</i>, <b>required</b> <br/>
</p>
<p>The symbol to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 0.50.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the header check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_link_argument()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_link_argument(argument, required: <b>false</b>)</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns `true` if the linker accepts the specified command line argument, that is, can compile and link code without erroring out or printing a warning about an unknown flag. Link arguments will be passed to the compiler, so should usually have the `-Wl,` prefix. On VisualStudio a `/link` argument will be prepended.</p>
<p><b>POSARGS</b></p>
<p><b>argument</b> <i>str</i>, <b>required</b>
</p><p>The argument to check.</p>

<p><b>KWARGS</b></p><p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0
</p><p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_member()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_member(
</p><p>typename,
<br/>
membername,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
<br/>
required: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if the type has the specified member.</p>
<p><b>POSARGS</b></p>
<p><b>typename</b> <i>str</i>, <b>required</b>
</p><p>The type to check.</p>
<p><b>membername</b> <i>str</i>, <b>required</b> <br/>
</p>
<p>The member to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_members()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_members(
</p><p>typename,
<br/>
member...,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
<br/>
required: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if the type has <b>all</b> the specified members.</p>
<p><b>POSARGS</b></p>
<p><b>typename</b> <i>str</i>, <b>required</b>
</p><p>The type to check.</p>

<p><b>VARARGS</b></p><p><b>member</b> <i>str</i>, 1...N times
</p><p>The members to check</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_multi_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_multi_arguments(arg..., required: <b>false</b>)</p><p>since 0.37.0</p> <p><b>DESCRIPTION</b></p>
<p>the same as <i>compiler.has_argument</i> but takes multiple arguments and uses them all in a single compiler invocation.</p>
<p><b>VARARGS</b></p>
<p><b>arg</b> <i>str</i>, 0...N times
</p><p>The arguments to check.</p>

<p><b>KWARGS</b></p><p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0
</p><p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_multi_link_arguments()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_multi_link_arguments(
</p><p>arg...,
<br/>
required: <b>false</b>,
</p><p>)</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>the same as <i>compiler.has_link_argument</i> but takes multiple arguments and uses them all in a single compiler invocation.</p>
<p><b>VARARGS</b></p>
<p><b>arg</b> <i>str</i>, 0...N times
</p><p>The link arguments to check.</p>

<p><b>KWARGS</b></p><p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0
</p><p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.has_type()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.has_type(
</p><p>typename,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
<br/>
required: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if the specified token is a type.</p>
<p><b>POSARGS</b></p>
<p><b>typename</b> <i>str</i>, <b>required</b>
</p><p>The type to check.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 1.3.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
 <h3>compiler.links()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.links(
</p><p>code,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
name:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
required: <b>false</b>,
<br/>
werror: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if the code compiles and links.</p><p><b>Since 0.60.0</b>, if the `file` object's suffix does not match the compiler object's language, the compiler corresponding to the suffix is used to compile the source, while the target of the `links` method is used to link the resulting object file.</p> <p><b>POSARGS</b></p>
<p><b>code</b> <i>str | file</i>, <b>required</b>
</p><p>The source code to check.</p><p>If a string is passed, the code is used directly. If a <i>file</i> object is passed, its content is used for the compiler check.</p> 
<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>name</b> <i>str</i> <br/>
</p>
<p>The name to use for printing a message about the compiler check. If this keyword argument is not passed, no message will be printed about the check.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 1.5.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
<p><b>werror</b> <i>bool</i>, default: false, since 1.3.0 <br/>
</p>
<p>When set to `true`, compiler warnings are treated as error.</p>
 <h3>compiler.preprocess()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[custom_idx]</i> compiler.preprocess(
</p><p>source...,
<br/>
compile_args:,
<br/>
dependencies:,
<br/>
depends:,
<br/>
include_directories:,
<br/>
output:,
</p><p>)</p><p>since 0.64.0</p> <p><b>DESCRIPTION</b></p>
<p>Preprocess a list of source files but do not compile them. The preprocessor will receive the same arguments (include directories, defines, etc) as with normal compilation. That includes for example args added with `add_project_arguments()`, or on the command line with `-Dc_args=-DFOO`.</p>
<p><b>VARARGS</b></p>
<p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 0...N times
</p><p>Input source to preprocess. The following types are supported:</p><p>- Strings relative to the current source directory <br/> - <i>file</i> objects defined in any preceding build file <br/> - The return value of configure-time generators such as <i>configure_file</i> <br/> - The return value of build-time generators such as <i>custom_target</i> or <i>generator.process</i></p> 
<p><b>KWARGS</b></p><p><b>compile_args</b> <i>list[str]</i>
</p><p>Extra flags to pass to the preprocessor</p>
<p><b>dependencies</b> <i>dep | list[dep]</i>, since 1.1.0 <br/>
</p>
<p>Additionally dependencies required.</p>
<p><b>depends</b> <i>list[build_tgt | custom_tgt]</i>, since 1.4.0 <br/>
</p>
<p>Specifies that this target depends on the specified target(s). These targets should be built before starting to preprocess an input.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>output</b> <i>str</i> <br/>
</p>
<p>Template for name of preprocessed files: `@PLAINNAME@` is replaced by the source filename and `@BASENAME@` is replaced by the source filename without its extension.</p>
 <h3>compiler.run()</h3>
<p><b>SYNOPSIS</b></p><p><i>runresult</i> compiler.run(
</p><p>code,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
name:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
required: <b>false</b>,
<br/>
werror: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Attempts to compile and execute the given code fragment.</p>
<p><b>POSARGS</b></p>
<p><b>code</b> <i>str | file</i>, <b>required</b>
</p><p>The source code to check.</p><p>If a string is passed, the code is used directly. If a <i>file</i> object is passed, its content is used for the compiler check.</p> 
<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>name</b> <i>str</i> <br/>
</p>
<p>The name to use for printing a message about the compiler check. If this keyword argument is not passed, no message will be printed about the check.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>required</b> <i>bool | feature</i>, default: false, since 1.5.0 <br/>
</p>
<p>When set to `true`, Meson will halt if the check fails. When set to a <i>`feature`</i>[0] option, the feature will control if it is searched and whether to fail if not found.</p>
<p><b>werror</b> <i>bool</i>, default: false, since 1.3.0 <br/>
</p>
<p>When set to `true`, compiler warnings are treated as error.</p>
 <h3>compiler.sizeof()</h3>
<p><b>SYNOPSIS</b></p><p><i>int</i> compiler.sizeof(
</p><p>typename,
<br/>
args:,
<br/>
dependencies:,
<br/>
include_directories:,
<br/>
no_builtin_args: <b>false</b>,
<br/>
prefix:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>returns the size of the given type (e.g. `'int'`) or -1 if the type is unknown. For C-like languages, the header `stddef.h` and `stdio.h` are included implicitly for native compilation, only `stddef.h` is included when cross-compiling.</p>
<p><b>POSARGS</b></p>
<p><b>typename</b> <i>str</i>, <b>required</b>
</p><p>The type to compute.</p>

<p><b>KWARGS</b></p><p><b>args</b> <i>list[str]</i>
</p><p>Used to pass a list of compiler arguments. Defining include paths for headers not in the default include path via `-Isome/path/to/header` is generally supported, however, usually not recommended.</p><p>This is because include directories can also be specified via the `include_directories` or the `dependency` kwarg (if present). The same is also true for passing libraries to link with `-lfoo`.</p> <p><b>dependencies</b> <i>dep | list[dep]</i> <br/>
</p>
<p>Additionally dependencies required for compiling and / or linking.</p>
<p><b>include_directories</b> <i>inc | list[inc]</i>, since 0.38.0 <br/>
</p>
<p>Extra directories for header searches.</p>
<p><b>no_builtin_args</b> <i>bool</i>, default: false <br/>
</p>
<p>When set to `true`, the compiler arguments controlled by built-in configuration options are not added.</p>
<p><b>prefix</b> <i>str | list[str]</i> <br/>
</p>
<p>Used to add `#include`s and other things that are required for the symbol to be declared. Since 1.0.0 an array is accepted too. When an array is passed, the items are concatenated together separated by a newline. System definitions should be passed via compiler args (eg: `_GNU_SOURCE` is often required for some symbols to be exposed on Linux, and it should be passed via `args` keyword argument).</p>
 <h3>compiler.symbols_have_underscore_prefix()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> compiler.symbols_have_underscore_prefix()</p><p>since 0.37.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns `true` if the C symbol mangling is one underscore (`_`) prefixed to the symbol.</p>
 <h3>compiler.version()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> compiler.version()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the compiler's version number as a string.</p>
 <h3>custom_idx.full_path()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> custom_idx.full_path()</p><p>since 0.54.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a full path pointing to the result target file NOTE: In most cases using the object itself will do the same job as this and will also allow Meson to setup inter-target dependencies correctly. Please file a bug if that doesn't work for you.</p><p>See <i>custom_tgt.full_path</i></p>  <h3>custom_tgt.[index]()</h3>
<p><b>SYNOPSIS</b></p><p><i>custom_idx</i> custom_tgt.[index]()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns an opaque object that references this target, and can be used as a source in other targets. When it is used as such it will make that target depend on this custom target, but the only source added will be the one that corresponds to the index of the custom target's output argument.</p>
 <h3>custom_tgt.full_path()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> custom_tgt.full_path()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a full path pointing to the result target file NOTE: In most cases using the object itself will do the same job as this and will also allow Meson to setup inter-target dependencies correctly. Please file a bug if that doesn't work for you. <b>(since 0.54.0)</b> It can be also called on indexes objects: `custom_targets[i].full_path()`.</p>
 <h3>custom_tgt.to_list()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[custom_idx]</i> custom_tgt.to_list()</p><p>since 0.54.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a list of opaque objects that references this target, and can be used as a source in other targets. This can be used to iterate outputs with `foreach` loop.</p>
 <h3>dep.as_link_whole()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> dep.as_link_whole()</p><p>since 0.56.0</p> <p><b>DESCRIPTION</b></p>
<p>Only dependencies created with <i>declare_dependency</i>, returns a copy of the dependency object with all link_with arguments changed to link_whole. This is useful for example for fallback dependency from a subproject built with `default_library=static`. Note that all `link_with` objects must be static libraries otherwise an error will be raised when trying to `link_whole` a shared library.</p>
 <h3>dep.as_shared()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> dep.as_shared(recursive:)</p><p>since 1.6.0</p> <p><b>DESCRIPTION</b></p>
<p>Only for dependencies created with <i>declare_dependency</i>, returns a copy of the dependency object that prefer the `shared` version of <i>both_libraries</i>.</p>
<p><b>KWARGS</b></p>
<p><b>recursive</b> <i>bool</i>
</p><p>If true, this is recursively applied to dependencies</p>
 <h3>dep.as_static()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> dep.as_static(recursive:)</p><p>since 1.6.0</p> <p><b>DESCRIPTION</b></p>
<p>Only for dependencies created with <i>declare_dependency</i>, returns a copy of the dependency object that prefer the `static` version of <i>both_libraries</i>.</p>
<p><b>KWARGS</b></p>
<p><b>recursive</b> <i>bool</i>
</p><p>If true, this is recursively applied to dependencies</p>
 <h3>dep.as_system()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> dep.as_system([value])</p><p>since 0.52.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a copy of the dependency object, which has changed the value of `include_type` to `value`. The `value` argument is optional and defaults to `'system'`.</p>
<p><b>OPTARGS</b></p>
<p><b>value</b> <i>str</i>
</p><p>The new value. See <i>dependency</i> for supported values.</p>
 <h3>dep.found()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> dep.found()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns whether the dependency was found.</p>
 <h3>dep.get_configtool_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> dep.get_configtool_variable(var_name)</p><p><b>deprecated</b> since 0.56.0, since 0.44.0</p> <p><b>DESCRIPTION</b></p>
<p>Gets the command line argument from the config tool (with `--` prepended), or, if invoked on a non config-tool dependency, error out.</p>
<p><b>POSARGS</b></p>
<p><b>var_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the variable to query</p>
 <h3>dep.get_pkgconfig_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> dep.get_pkgconfig_variable(
</p><p>var_name,
<br/>
default:,
<br/>
define_variable:,
</p><p>)</p><p><b>deprecated</b> since 0.56.0, since 0.36.0</p> <p><b>DESCRIPTION</b></p>
<p>Gets the pkg-config variable specified, or, if invoked on a non pkg-config dependency, error out.</p>
<p><b>POSARGS</b></p>
<p><b>var_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the variable to query</p>

<p><b>KWARGS</b></p><p><b>default</b> <i>str</i>, since 0.45.0
</p><p>The value to return if the variable was not found. A warning is issued if the variable is not defined and this kwarg is not set.</p>
<p><b>define_variable</b> <i>list[str]</i>, since 0.44.0 <br/>
</p>
<p>You can also redefine a variable by passing a list to this kwarg that can affect the retrieved variable: `['prefix', '/'])`.</p><p><b>(Since 1.3.0)</b> Multiple variables can be specified in pairs.</p>  <h3>dep.get_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> dep.get_variable(
</p><p>[varname],
<br/>
cmake:,
<br/>
configtool:,
<br/>
default_value:,
<br/>
internal:,
<br/>
pkgconfig:,
<br/>
pkgconfig_define:,
<br/>
system:,
</p><p>)</p><p>since 0.51.0</p> <p><b>DESCRIPTION</b></p>
<p>A generic variable getter method, which replaces the `get_<b>type</b>_variable` methods. This allows one to get the variable from a dependency without knowing specifically how that dependency was found. If `default_value` is set and the value cannot be gotten from the object then `default_value` is returned, if it is not set then an error is raised.</p>
<p><b>OPTARGS</b></p>
<p><b>varname</b> <i>str</i>, since 0.58.0
</p><p>This argument is used as a default value for `cmake`, `pkgconfig`, `configtool`, `internal` and `system` keyword arguments. It is useful in the common case where `pkgconfig` and `internal` use the same variable name, in which case it's easier to write `dep.get_variable('foo')` instead of `dep.get_variable(pkgconfig: 'foo', internal: 'foo')`.</p>

<p><b>KWARGS</b></p><p><b>cmake</b> <i>str</i>
</p><p>The CMake variable name</p>
<p><b>configtool</b> <i>str</i> <br/>
</p>
<p>The configtool variable name</p>
<p><b>default_value</b> <i>str</i> <br/>
</p>
<p>The default value to return when the variable does not exist</p>
<p><b>internal</b> <i>str</i>, since 0.54.0 <br/>
</p>
<p>The internal variable name</p>
<p><b>pkgconfig</b> <i>str</i> <br/>
</p>
<p>The pkgconfig variable name</p>
<p><b>pkgconfig_define</b> <i>list[str]</i> <br/>
</p>
<p>See <i>dep.get_pkgconfig_variable</i></p>
<p><b>system</b> <i>str</i>, since 1.6.0 <br/>
</p>
<p>The system variable name</p>

<p><b>WARNINGS</b></p><p>Before 1.3.0, specifying multiple pkgconfig_define pairs would silently malform the results. Only the first variable would be redefined, but its value would contain both the second variable name, as well as its value.</p> <h3>dep.include_type()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> dep.include_type()</p><p>since 0.52.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the value set by the `include_type` kwarg.</p>
 <h3>dep.name()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> dep.name()</p><p>since 0.48.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the name of the dependency that was searched. Returns `'internal'` for dependencies created with <i>declare_dependency</i>.</p><p>NOTE: This was not implemented for dep objects returned by <i>compiler.find_library</i> until Meson 1.5.0</p>  <h3>dep.partial_dependency()</h3>
<p><b>SYNOPSIS</b></p><p><i>dep</i> dep.partial_dependency(
</p><p>compile_args: <b>false</b>,
<br/>
includes: <b>false</b>,
<br/>
link_args: <b>false</b>,
<br/>
links: <b>false</b>,
<br/>
sources: <b>false</b>,
</p><p>)</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a new dependency object with the same name, version, found status, type name, and methods as the object that called it. This new object will only inherit other attributes from its parent as controlled by keyword arguments.</p><p>If the parent has any dependencies, those will be applied to the new partial dependency with the same rules. So, given:</p>
<p>dep1 = declare_dependency(compile_args : '-Werror=foo', link_with : 'libfoo')
<br/>
dep2 = declare_dependency(compile_args : '-Werror=bar', dependencies : dep1)
<br/>
dep3 = dep2.partial_dependency(compile_args : true)
</p><p>dep3 will add `['-Werror=foo', '-Werror=bar']` to the compiler args of any target it is added to, but libfoo will not be added to the link_args.</p><p>The following arguments will add the following attributes:</p>
<p>- compile_args: any arguments passed to the compiler <br/> - link_args: any arguments passed to the linker <br/> - links: anything passed via link_with or link_whole <br/> - includes: any include_directories <br/> - sources: any compiled or static sources the dependency has</p> <p><b>KWARGS</b></p>
<p><b>compile_args</b> <i>bool</i>, default: false
</p><p>Whether to include compile_args</p>
<p><b>includes</b> <i>bool</i>, default: false <br/>
</p>
<p>Whether to include includes</p>
<p><b>link_args</b> <i>bool</i>, default: false <br/>
</p>
<p>Whether to include link_args</p>
<p><b>links</b> <i>bool</i>, default: false <br/>
</p>
<p>Whether to include links</p>
<p><b>sources</b> <i>bool</i>, default: false <br/>
</p>
<p>Whether to include sources</p>

<p><b>WARNINGS</b></p><p>A bug present until 0.50.1 results in the above behavior not working correctly.</p> <h3>dep.type_name()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> dep.type_name()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a string describing the type of the dependency, the most common values are `internal` for deps created with <i>declare_dependency</i> and `pkgconfig` for system dependencies obtained with Pkg-config.</p>
 <h3>dep.version()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> dep.version()</p>
<p><b>DESCRIPTION</b></p>
<p>the version number as a string, for example `1.2.8`. `unknown` if the dependency provider doesn't support determining the version.</p>
 <h3>dict.get()</h3>
<p><b>SYNOPSIS</b></p><p><i>any</i> dict.get(key, [fallback])</p>
<p><b>DESCRIPTION</b></p>
<p>returns the value for the key given as first argument if it is present in the dictionary, or the optional fallback value given as the second argument. If a single argument was given and the key was not found, causes a fatal error</p>
<p><b>POSARGS</b></p>
<p><b>key</b> <i>str</i>, <b>required</b>
</p><p>The key to query.</p>

<p><b>OPTARGS</b></p><p><b>fallback</b> <i>any</i>
</p><p>Fallback value that is returned if the key is not in the <i>dict</i>.</p>
 <h3>dict.has_key()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> dict.has_key(key)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if the dictionary contains the key given as argument, `false` otherwise.</p>
<p><b>POSARGS</b></p>
<p><b>key</b> <i>str</i>, <b>required</b>
</p><p>The key to query.</p>
 <h3>dict.keys()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> dict.keys()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns an array of keys in the dictionary.</p>
 <h3>disabler.found()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> disabler.found()</p>
<p><b>DESCRIPTION</b></p>
<p>Always returns `false`</p>
 <h3>env.append()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> env.append(variable, Value..., separator:)</p>
<p><b>DESCRIPTION</b></p>
<p>appends the given values to the old value of the environment variable, e.g. `env.append('FOO', ´BAR', 'BAZ', separator : ';')` produces `BOB;BAR;BAZ` if `FOO` had the value `BOB` and plain `BAR;BAZ` if the value was not defined.</p>
<p><b>POSARGS</b></p>
<p><b>variable</b> <i>str</i>, <b>required</b>
</p><p>The variable to modify</p>

<p><b>VARARGS</b></p><p><b>Value</b> <i>str</i>, 0...N times
</p><p>The values to append</p>

<p><b>KWARGS</b></p><p><b>separator</b> <i>str</i>
</p><p>The separator to use. If not explicitly specified, the default path separator for the host operating system will be used, i.e. ';' for Windows and ':' for UNIX/POSIX systems.</p>
 <h3>env.prepend()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> env.prepend(variable, Value..., separator:)</p>
<p><b>DESCRIPTION</b></p>
<p>Same as `append` except that it writes to the beginning of the variable.</p>
<p><b>POSARGS</b></p>
<p><b>variable</b> <i>str</i>, <b>required</b>
</p><p>The variable to modify</p>

<p><b>VARARGS</b></p><p><b>Value</b> <i>str</i>, 0...N times
</p><p>The values to prepend</p>

<p><b>KWARGS</b></p><p><b>separator</b> <i>str</i>
</p><p>The separator to use. If not explicitly specified, the default path separator for the host operating system will be used, i.e. ';' for Windows and ':' for UNIX/POSIX systems.</p>
 <h3>env.set()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> env.set(variable, Value..., separator:)</p>
<p><b>DESCRIPTION</b></p>
<p>Sets the environment variable specified in the first argument to the values in the varargs joined by the separator. For instance, `env.set('FOO', 'BAR'),` sets envvar `FOO` to value `BAR`.</p>
<p><b>POSARGS</b></p>
<p><b>variable</b> <i>str</i>, <b>required</b>
</p><p>The variable to modify</p>

<p><b>VARARGS</b></p><p><b>Value</b> <i>str</i>, 0...N times
</p><p>The values to set</p>

<p><b>KWARGS</b></p><p><b>separator</b> <i>str</i>
</p><p>The separator to use. If not explicitly specified, the default path separator for the host operating system will be used, i.e. ';' for Windows and ':' for UNIX/POSIX systems.</p>
 <h3>env.unset()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> env.unset()</p><p>since 1.4.0</p> <p><b>DESCRIPTION</b></p>
<p>Unset the specified environment variable. If this variable does not exist, nothing happens.</p>
 <h3>external_program.found()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> external_program.found()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns whether the executable was found.</p>
 <h3>external_program.full_path()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> external_program.full_path()</p><p>since 0.55.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string pointing to the script or executable.</p><p><b></b>NOTE:<b></b> You should not usually need to use this method. Passing the object itself should work in most contexts where a program can appear, and allows Meson to setup inter-target dependencies correctly (for example in cases where a program might be overridden by a <i>build_tgt</i>). Only use this if you specifically need a string, such as when embedding a program path into a header file, or storing it into an environment variable.</p>
<p>For example:</p>
<p>run_command(find_program('foo'), 'arg1', 'arg2')
</p>
  <h3>external_program.path()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> external_program.path()</p><p><b>deprecated</b> since 0.55.0</p> <p><b>DESCRIPTION</b></p>
<p><b>Deprecated:</b> Use <i>external_program.full_path</i> instead.</p><p>Returns a string pointing to the script or executable.</p>
<p><b></b>NOTE:<b></b> You should not usually need to use this method. Passing the object itself should work in most contexts where a program can appear, and allows Meson to setup inter-target dependencies correctly (for example in cases where a program might be overridden by a <i>build_tgt</i>). Only use this if you specifically need a string, such as when embedding a program path into a header file, or storing it into an environment variable.</p>
<p>For example:</p>
<p>run_command(find_program('foo'), 'arg1', 'arg2')
</p>
  <h3>external_program.version()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> external_program.version()</p><p>since 0.62.0</p> <p><b>DESCRIPTION</b></p>
<p>The version number as a string, for example `1.2.8`.</p><p>`unknown` if the program cannot determine the version via a `--version` argument.</p>  <h3>feature.allowed()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> feature.allowed()</p><p>since 0.59.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns whether the feature was set to `'enabled'` or `'auto'`</p>
 <h3>feature.auto()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> feature.auto()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns whether the feature was set to `'auto'`</p>
 <h3>feature.disable_auto_if()</h3>
<p><b>SYNOPSIS</b></p><p><i>feature</i> feature.disable_auto_if(value)</p><p>since 0.59.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the feature, with `'auto'` converted to `'disabled'` if value is true.</p><p>| Feature | `value = true` | `value = false` | | -------- | -------------- | --------------- | | Auto | Disabled | Auto | | Enabled | Enabled | Enabled | | Disabled | Disabled | Disabled |</p> <p><b>POSARGS</b></p>
<p><b>value</b> <i>bool</i>, <b>required</b>
</p><p>See the table above</p>

<p><b>EXAMPLE</b></p><p>`disable_auto_if` is useful to give precedence to mutually exclusive dependencies (that provide the same API) if either or both are available:</p><p># '-Dfoo=auto -Dbar=enabled' will not pick foo even if installed.
<br/>
use_bar = get_option('bar')
<br/>
use_foo = get_option('foo').disable_auto_if(use_bar.enabled())
<br/>
dep_foo = dependency('foo', required: use_foo)
<br/>
if not dep_foo.found()
<br/> dep_foo = dependency('bar', required: use_bar)
<br/>
endif
</p>
 <h3>feature.disable_if()</h3>
<p><b>SYNOPSIS</b></p><p><i>feature</i> feature.disable_if(value, error_message: <b>''</b>)</p><p>since 1.1.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the object itself if the value is false; an error if the object is `'enabled'` and the value is true; a disabled feature if the object is `'auto'` or `'disabled'` and the value is true.</p><p>| Feature | `value = true` | `value = false` | | -------- | -------------- | --------------- | | Auto | Disabled | Auto | | Enabled | Error | Enabled | | Disabled | Disabled | Disabled |</p>
<p>This is equivalent to `feature_opt.require(not condition)`, but may make code easier to reason about, especially when mixed with `enable_if`</p> <p><b>POSARGS</b></p>
<p><b>value</b> <i>bool</i>, <b>required</b>
</p><p>The value to check</p>

<p><b>KWARGS</b></p><p><b>error_message</b> <i>str</i>, default: ''
</p><p>The error message to print if the check fails</p>

<p><b>EXAMPLE</b></p><p>`disable_if` is useful to restrict the applicability of `'auto'` features, particularly when passing them to <i>dependency</i>:</p><p>use_os_feature = get_option('foo') .br
<br/> .disable_if(host_machine.system() == 'darwin', error_message : 'os feature not supported on MacOS')
<br/>
dep_os_feature = dependency('os_feature', required: use_os_feature)
</p>
 <h3>feature.disabled()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> feature.disabled()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns whether the feature was set to `'disabled'`</p>
 <h3>feature.enable_auto_if()</h3>
<p><b>SYNOPSIS</b></p><p><i>feature</i> feature.enable_auto_if(value)</p><p>since 1.1.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the feature, with `'auto'` converted to `'enabled'` if value is true.</p><p>| Feature | `value = true` | `value = false` | | -------- | -------------- | --------------- | | Auto | Enabled | Auto | | Enabled | Enabled | Enabled | | Disabled | Disabled | Disabled |</p> <p><b>POSARGS</b></p>
<p><b>value</b> <i>bool</i>, <b>required</b>
</p><p>See the table above</p>
 <h3>feature.enable_if()</h3>
<p><b>SYNOPSIS</b></p><p><i>feature</i> feature.enable_if(value, error_message: <b>''</b>)</p><p>since 1.1.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the object itself if the value is false; an error if the object is `'disabled'` and the value is true; an enabled feature if the object is `'auto'` or `'enabled'` and the value is true.</p><p>| Feature | `value = true` | `value = false` | | -------- | -------------- | --------------- | | Auto | Enabled | Auto | | Enabled | Enabled | Enabled | | Disabled | Error | Disabled |</p> <p><b>POSARGS</b></p>
<p><b>value</b> <i>bool</i>, <b>required</b>
</p><p>The value to check</p>

<p><b>KWARGS</b></p><p><b>error_message</b> <i>str</i>, default: ''
</p><p>The error message to print if the check fails</p>

<p><b>EXAMPLE</b></p><p>`enable_if` is useful to restrict the applicability of `'auto'` features, particularly when passing them to <i>dependency</i>:</p><p>use_llvm = get_option('llvm').enable_if(with_clang).enable_if(with_llvm_libs)
<br/>
dep_llvm = dependency('llvm', required: use_llvm)
</p>
 <h3>feature.enabled()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> feature.enabled()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns whether the feature was set to `'enabled'`</p>
 <h3>feature.require()</h3>
<p><b>SYNOPSIS</b></p><p><i>feature</i> feature.require(value, error_message: <b>''</b>)</p><p>since 0.59.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the object itself if the value is true; an error if the object is `'enabled'` and the value is false; a disabled feature if the object is `'auto'` or `'disabled'` and the value is false.</p><p>| Feature | `value = true` | `value = false` | | -------- | -------------- | --------------- | | Auto | Auto | Disabled | | Enabled | Enabled | Error | | Disabled | Disabled | Disabled |</p> <p><b>POSARGS</b></p>
<p><b>value</b> <i>bool</i>, <b>required</b>
</p><p>The value to check</p>

<p><b>KWARGS</b></p><p><b>error_message</b> <i>str</i>, default: ''
</p><p>The error message to print if the check fails</p>

<p><b>EXAMPLE</b></p><p>`require` is useful to restrict the applicability of `'auto'` features, for example based on other features or on properties of the host machine:</p><p>if get_option('directx').require(host_machine.system() == 'windows',
<br/> error_message: 'DirectX only available on Windows').allowed()
<br/> src += ['directx.c']
<br/> config.set10('HAVE_DIRECTX', true)
<br/>
endif
</p>
 <h3>file.full_path()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> file.full_path()</p><p>since 1.4.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a full path pointing to the file. This is useful for printing the path with e.g <i>message</i> function for debugging purpose. <b></b>NOTE:<b></b> In most cases using the object itself will do the same job as this and will also allow Meson to setup dependencies correctly.</p>
 <h3>generator.process()</h3>
<p><b>SYNOPSIS</b></p><p><i>generated_list</i> generator.process(
</p><p>source...,
<br/>
env:,
<br/>
extra_args:,
<br/>
preserve_path_from:,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Takes a list of files, causes them to be processed and returns an object containing the result which can then, for example, be passed into a build target definition.</p>
<p><b>VARARGS</b></p>
<p><b>source</b> <i>str | file | custom_tgt | custom_idx | generated_list</i>, 1...N times
</p><p>List of sources to process.</p>

<p><b>KWARGS</b></p><p><b>env</b> <i>env | list[str] | dict[str]</i>, since 1.3.0
</p><p>environment variables to set, such as `{'NAME1': 'value1', 'NAME2': 'value2'}` or `['NAME1=value1', 'NAME2=value2']`, or an <i>env</i> object which allows more sophisticated environment juggling.</p>
<p><b>extra_args</b> <i>list[str]</i> <br/>
</p>
<p>If present, will be used to replace an entry `@EXTRA_ARGS@` in the argument list.</p>
<p><b>preserve_path_from</b> <i>str</i>, since 0.45.0 <br/>
</p>
<p>If given, specifies that the output files need to maintain their directory structure inside the target temporary directory. The most common value for this is `meson.current_source_dir()`. With this value when a file called `subdir/one.input` is processed it generates a file `{target private directory}/subdir/one.out` as opposed to `{target private directory}/one.out`.</p>
 <h3>int.is_even()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> int.is_even()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if the number is even.</p>
 <h3>int.is_odd()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> int.is_odd()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if the number is odd</p>
 <h3>int.to_string()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> int.to_string([fill])</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the value of the number as a string.</p>
<p><b>OPTARGS</b></p>
<p><b>fill</b> <i>int</i>
</p><p>Left fill the string with zeros until it reaches the length specified by this argument. A leading negative sign counts towards the length, and is handled by inserting the padding after the `-` character rather than before. The original string is returned if the value provided is less than or equal to the former's length.</p>
 <h3>list.contains()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> list.contains(item)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if the array contains the object given as argument, `false` otherwise</p>
<p><b>POSARGS</b></p>
<p><b>item</b> <i>any</i>, <b>required</b>
</p><p>The item to check</p>
 <h3>list.get()</h3>
<p><b>SYNOPSIS</b></p><p><i>any</i> list.get(index, [fallback])</p>
<p><b>DESCRIPTION</b></p>
<p>returns the object at the given index, negative indices count from the back of the array, indexing out of bounds returns the `fallback` value <b>(since 0.38.0)</b> or, if it is not specified, causes a fatal error</p>
<p><b>POSARGS</b></p>
<p><b>index</b> <i>int</i>, <b>required</b>
</p><p>Index of the list position to query. Negative values start at the end of the list</p>

<p><b>OPTARGS</b></p><p><b>fallback</b> <i>any</i>
</p><p>Fallback value that is returned if the index is out of range.</p>
 <h3>list.length()</h3>
<p><b>SYNOPSIS</b></p><p><i>int</i> list.length()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the current size of the array / list.</p>
 <h3>meson.add_devenv()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> meson.add_devenv(env, method:, separator:)</p><p>since 0.58.0</p> <p><b>DESCRIPTION</b></p>
<p>add an <i>env</i> object (returned by <i>environment</i>) to the list of environments that will be applied when using <i>`meson devenv`</i>[35] command line.</p><p>This is useful for developers who wish to use the project without installing it, it is often needed to set for example the path to plugins directory, etc. Alternatively, a list or dictionary can be passed as first argument.</p>
<p>devenv = environment()
<br/>
devenv.set('PLUGINS_PATH', meson.current_build_dir())
<br/>
meson.add_devenv(devenv)
</p><p>After configuring and compiling that project, a terminal can be opened with the environment set:</p><p>sh
<br/>
$ meson devenv -C &lt;builddir&gt;
<br/>
$ echo $PLUGINS_PATH
<br/>
/path/to/source/subdir
</p><p>See <i>`meson devenv`</i>[34] command documentation for a list of environment variables that are set by default by Meson.</p>
<p><b>POSARGS</b></p>
<p><b>env</b> <i>env | str | list[str] | dict[str] | dict[list[str]]</i>, <b>required</b>
</p><p>The <i>env</i> object to add. Since <b>0.62.0</b> list of strings is allowed in dictionary values. In that case values are joined using the separator.</p>

<p><b>KWARGS</b></p><p><b>method</b> <i>str</i>, since 0.62.0
</p><p>Must be one of 'set', 'prepend', or 'append' (defaults to 'set'). Controls if initial values defined in the first positional argument are prepended, appended or replace the current value of the environment variable.</p>
<p><b>separator</b> <i>str</i>, since 0.62.0 <br/>
</p>
<p>The separator to use for the initial values defined in the first positional argument. If not explicitly specified, the default path separator for the host operating system will be used, i.e. ';' for Windows and ':' for UNIX/POSIX systems.</p>
 <h3>meson.add_dist_script()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> meson.add_dist_script(script_name, arg...)</p><p>since 0.48.0</p> <p><b>DESCRIPTION</b></p>
<p>Causes the script given as argument to run during `dist` operation after the distribution source has been generated but before it is archived. Note that this runs the script file that is in the _staging_ directory, not the one in the source directory. If the script file cannot be found in the staging directory, it is a hard error. The `MESON_DIST_ROOT` environment variables is set when dist scripts is run.</p><p><b>(since 0.54.0)</b> The `MESON_SOURCE_ROOT` and `MESON_BUILD_ROOT` environment variables are set when dist scripts are run. They are path to the root source and build directory of the main project, even when the script comes from a subproject.</p>
<p><b>(since 0.58.0)</b> This command can be invoked from a subproject, it was a hard error in earlier versions. Subproject dist scripts will only be executed when running `meson dist --include-subprojects`. `MESON_PROJECT_SOURCE_ROOT`, `MESON_PROJECT_BUILD_ROOT` and `MESON_PROJECT_DIST_ROOT` environment variables are set when dist scripts are run. They are identical to `MESON_SOURCE_ROOT`, `MESON_BUILD_ROOT` and `MESON_DIST_ROOT` for main project scripts, but for subproject scripts they have the path to the root of the subproject appended, usually `subprojects/&lt;subproject-name&gt;`.</p>
<p><b>(since 1.4.0)</b> The `MESONREWRITE` environment variable contains the path to the rewrite command that corresponds to the `meson` executable that was used to configure the build. (This might be a different path than the first executable found in `PATH`.) It can be used to remove or replace any <i>run_command</i> that depends on the revision control system from the build configuration. Note that the value will contain many parts. For example, it may be `python3 /path/to/meson.py introspect`. The user is responsible for splitting the string to an array if needed by splitting lexically like a UNIX shell would. If your script uses Python, `shlex.split()` is the easiest correct way to do this.</p> <p><b>POSARGS</b></p>
<p><b>script_name</b> <i>str | file | external_program</i>, <b>required</b>
</p><p>The script to execute.</p><p><b>(since 0.55.0)</b> The output of <i>find_program</i> as well as strings are accepted.</p>
<p><b>(since 0.57.0)</b> <i>file</i> objects and the output of <i>configure_file</i> may be used.</p> 
<p><b>VARARGS</b></p><p><b>arg</b> <i>str | file | external_program</i>, 0...N times, since 0.49.0
</p><p>Additional arguments</p><p><b>(since 0.55.0)</b> The output of <i>configure_file</i>, <i>files</i>, and <i>find_program</i> as well as strings are accepted.</p>  <h3>meson.add_install_script()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> meson.add_install_script(
</p><p>script_name,
<br/>
arg...,
<br/>
dry_run: <b>false</b>,
<br/>
install_tag:,
<br/>
skip_if_destdir: <b>false</b>,
</p><p>)</p>
<p><b>DESCRIPTION</b></p>
<p>Causes the script given as an argument to be run during the install step, this script will have the environment variables `MESON_SOURCE_ROOT`, `MESON_BUILD_ROOT`, `MESON_INSTALL_PREFIX`, `MESON_INSTALL_DESTDIR_PREFIX`, and `MESONINTROSPECT` set. All positional arguments are passed as parameters.</p><p><b>(since 0.54.0)</b> If `meson install` is called with the `--quiet` option, the environment variable `MESON_INSTALL_QUIET` will be set.</p>
<p><b>(since 1.1.0)</b> If `meson install` is called with the `--dry-run` option, the environment variable `MESON_INSTALL_DRY_RUN` will be set.</p>
<p>Meson uses the `DESTDIR` environment variable as set by the inherited environment to determine the (temporary) installation location for files. Your install script must be aware of this while manipulating and installing files. The correct way to handle this is with the `MESON_INSTALL_DESTDIR_PREFIX` variable which is always set and contains `DESTDIR` (if set) and `prefix` joined together. This is useful because both are usually absolute paths and there are platform-specific edge-cases in joining two absolute paths.</p>
<p>In case it is needed, `MESON_INSTALL_PREFIX` is also always set and has the value of the `prefix` option passed to Meson.</p>
<p>`MESONINTROSPECT` contains the path to the introspect command that corresponds to the `meson` executable that was used to configure the build. (This might be a different path than the first executable found in `PATH`.) It can be used to query build configuration. Note that the value will contain many parts, f.ex., it may be `python3 /path/to/meson.py introspect`. The user is responsible for splitting the string to an array if needed by splitting lexically like a UNIX shell would. If your script uses Python, `shlex.split()` is the easiest correct way to do this.</p> <p><b>POSARGS</b></p>
<p><b>script_name</b> <i>str | file | external_program | exe</i>, <b>required</b>
</p><p>The script to execute.</p><p><b>(since 0.55.0)</b> The output of <i>find_program</i>, <i>executable</i>, <i>custom_target</i>, as well as strings are accepted.</p>
<p><b>(since 0.57.0)</b> <i>file</i> objects and the output of <i>configure_file</i> may be used.</p> 
<p><b>VARARGS</b></p><p><b>arg</b> <i>str | file | external_program | exe | custom_tgt | custom_idx</i>, 0...N times, since 0.49.0
</p><p>Additional arguments</p><p><b>(since 0.55.0)</b> The output of <i>find_program</i>, <i>executable</i>, <i>custom_target</i>, as well as strings are accepted.</p> 
<p><b>KWARGS</b></p><p><b>dry_run</b> <i>bool</i>, default: false, since 1.1.0
</p><p>If `true` the script will be run even if `--dry-run` option is provided to the `meson install` command. The script can use the `MESON_INSTALL_DRY_RUN` variable to determine if it is in dry run mode or not.</p>
<p><b>install_tag</b> <i>str</i>, since 0.60.0 <br/>
</p>
<p>A string used by the `meson install --tags` command to install only a subset of the files. By default the script has no install tag which means it is not being run when `meson install --tags` argument is specified.</p>
<p><b>skip_if_destdir</b> <i>bool</i>, default: false, since 0.57.0 <br/>
</p>
<p>If `true` the script will not be run if DESTDIR is set during installation. This is useful in the case the script updates system wide cache that is only needed when copying files into final destination.</p>
 <h3>meson.add_postconf_script()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> meson.add_postconf_script(script_name, arg...)</p>
<p><b>DESCRIPTION</b></p>
<p>Runs the given command after all project files have been generated. This script will have the environment variables `MESON_SOURCE_ROOT` and `MESON_BUILD_ROOT` set.</p>
<p><b>POSARGS</b></p>
<p><b>script_name</b> <i>str | file | external_program</i>, <b>required</b>
</p><p>The script to execute.</p><p><b>(since 0.55.0)</b> The output of <i>find_program</i> as well as strings are accepted.</p>
<p><b>(since 0.57.0)</b> <i>file</i> objects and the output of <i>configure_file</i> may be used.</p> 
<p><b>VARARGS</b></p><p><b>arg</b> <i>str | file | external_program</i>, 0...N times, since 0.49.0
</p><p>Additional arguments</p><p><b>(since 0.55.0)</b> The output of <i>configure_file</i>, <i>files</i>, and <i>find_program</i> as well as strings are accepted.</p>  <h3>meson.backend()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.backend()</p><p>since 0.37.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string representing the current backend:</p><p>- `ninja` <br/> - `vs2010` <br/> - `vs2012` <br/> - `vs2013` <br/> - `vs2015` <br/> - `vs2017` <br/> - `vs2019` <br/> - `vs2022` <br/> - `xcode`</p>  <h3>meson.build_options()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.build_options()</p><p>since 1.1.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string with the configuration line used to set the current project up.</p>
<p><b>NOTES</b></p>
<p><b></b>Do not try to parse this string!<b></b></p><p>You should use <i>cfg_data.set_quoted</i> to safely escape any embedded quotes prior to storing it into e.g. a C header macro.</p>
<p>The contents returned by this function are the same as the &quot;Build Options:&quot; line reported in `&lt;builddir&gt;/meson-logs/meson-log.txt`.</p> <h3>meson.build_root()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.build_root()</p><p><b>deprecated</b> since 0.56.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string with the absolute path to the build root directory. This function will return the build root of the parent project if called from a subproject, which is usually not what you want. Try using <i>meson.current_build_dir</i> or <i>meson.project_build_root</i>. In the rare cases where the root of the main project is needed, use <i>meson.global_build_root</i> that has the same behaviour but with a more explicit name.</p>
 <h3>meson.can_run_host_binaries()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> meson.can_run_host_binaries()</p><p>since 0.55.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns true if the build machine can run binaries compiled for the host. This returns `true` unless you are cross compiling, need a helper to run host binaries, and don't have one. For example when cross compiling from Linux to Windows, one can use `wine` as the helper.</p>
 <h3>meson.current_build_dir()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.current_build_dir()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a string with the absolute path to the current build directory.</p>
 <h3>meson.current_source_dir()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.current_source_dir()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a string to the current source directory.</p>
<p><b>NOTES</b></p>
<p><b></b>You do not need to use this function!<b></b></p><p>When passing files from the current source directory to a function since that is the default. Also, you can use the <i>files</i> function to refer to files in the current or any other source directory instead of constructing paths manually with <i>meson.current_source_dir</i>.</p> <h3>meson.get_compiler()</h3>
<p><b>SYNOPSIS</b></p><p><i>compiler</i> meson.get_compiler(language, native: <b>false</b>)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns a <i>compiler</i> object describing a compiler.</p>
<p><b>POSARGS</b></p>
<p><b>language</b> <i>str</i>, <b>required</b>
</p><p>The language of the compiler to return.</p><p>See our <i>list of supported languages</i>[36].</p> 
<p><b>KWARGS</b></p><p><b>native</b> <i>bool</i>, default: false
</p><p>When set to `true` Meson returns the compiler for the build machine (the &quot;native&quot; compiler) and when `false` it returns the host compiler (the &quot;cross&quot; compiler). If `native` is omitted, Meson returns the &quot;cross&quot; compiler if we're currently cross-compiling and the &quot;native&quot; compiler if we're not.</p>
 <h3>meson.get_cross_property()</h3>
<p><b>SYNOPSIS</b></p><p><i>any</i> meson.get_cross_property(propname, [fallback_value])</p><p><b>deprecated</b> since 0.58.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the given property from a cross file, the optional fallback_value is returned if not cross compiling or the given property is not found.</p><p>This method is replaced by <i>meson.get_external_property</i>.</p> <p><b>POSARGS</b></p>
<p><b>propname</b> <i>str</i>, <b>required</b>
</p><p>Name of the property in the cross / native file.</p>

<p><b>OPTARGS</b></p><p><b>fallback_value</b> <i>any</i>
</p><p>Value to return if `propname` is not set in the machine file.</p>
 <h3>meson.get_external_property()</h3>
<p><b>SYNOPSIS</b></p><p><i>any</i> meson.get_external_property(
</p><p>propname,
<br/>
[fallback_value],
<br/>
native:,
</p><p>)</p><p>since 0.54.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the given property from a native or cross file. The optional fallback_value is returned if the given property is not found.</p>
<p><b>POSARGS</b></p>
<p><b>propname</b> <i>str</i>, <b>required</b>
</p><p>Name of the property in the cross / native file.</p>

<p><b>OPTARGS</b></p><p><b>fallback_value</b> <i>any</i>
</p><p>Value to return if `propname` is not set in the machine file.</p>

<p><b>KWARGS</b></p><p><b>native</b> <i>bool</i>
</p><p>Setting `native` to `true` forces retrieving a variable from the native file, even when cross-compiling. If `native: false` or not specified, the variable is retrieved from the cross-file if cross-compiling, and from the native-file when not cross-compiling.</p>
 <h3>meson.global_build_root()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.global_build_root()</p><p>since 0.58.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string with the absolute path to the build root directory. This function will return the build root of the main project if called from a subproject, which is usually not what you want. It is usually preferable to use <i>meson.current_build_dir</i> or <i>meson.project_build_root</i>.</p>
 <h3>meson.global_source_root()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.global_source_root()</p><p>since 0.58.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string with the absolute path to the source root directory. This function will return the source root of the main project if called from a subproject, which is usually not what you want. It is usually preferable to use <i>meson.current_source_dir</i> or <i>meson.project_source_root</i>.</p>
 <h3>meson.has_exe_wrapper()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> meson.has_exe_wrapper()</p><p><b>deprecated</b> since 0.55.0</p> <p><b>DESCRIPTION</b></p>
<p>Use <i>meson.can_run_host_binaries</i> instead.</p>
 <h3>meson.has_external_property()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> meson.has_external_property(propname, native:)</p><p>since 0.58.0</p> <p><b>DESCRIPTION</b></p>
<p>Checks whether the given property exist in a native or cross file.</p>
<p><b>POSARGS</b></p>
<p><b>propname</b> <i>str</i>, <b>required</b>
</p><p>Name of the property in the cross / native file.</p>

<p><b>KWARGS</b></p><p><b>native</b> <i>bool</i>
</p><p>Setting `native` to `true` forces retrieving a variable from the native file, even when cross-compiling. If `native: false` or not specified, the variable is retrieved from the cross-file if cross-compiling, and from the native-file when not cross-compiling.</p>
 <h3>meson.install_dependency_manifest()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> meson.install_dependency_manifest(output_name)</p>
<p><b>DESCRIPTION</b></p>
<p>Installs a manifest file containing a list of all subprojects, their versions and license names to the file name given as the argument.</p><p>If license files are defined as well, they will be copied next to the manifest and referenced in it.</p>
<p>If this function is not used, the builtin option `licensedir` can be used to install the manifest to a given directory with the name `depmf.json`.</p> <p><b>POSARGS</b></p>
<p><b>output_name</b> <i>str</i>, <b>required</b>
</p><p>Name of the manifest file to install</p>
 <h3>meson.is_cross_build()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> meson.is_cross_build()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if the current build is a <i>cross build</i>[37] and `false` otherwise.</p>
 <h3>meson.is_subproject()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> meson.is_subproject()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if the current project is being built as a subproject of some other project and `false` otherwise.</p>
 <h3>meson.is_unity()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> meson.is_unity()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` when doing a <i>unity build</i>[38] (multiple sources are combined before compilation to reduce build time) and `false` otherwise.</p>
 <h3>meson.override_dependency()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> meson.override_dependency(
</p><p>name,
<br/>
dep_object,
<br/>
native: <b>false</b>,
<br/>
static:,
</p><p>)</p><p>since 0.54.0</p> <p><b>DESCRIPTION</b></p>
<p>Specifies that whenever <i>dependency</i> with `name` is used, Meson should not look it up on the system but instead return `dep_object`, which may either be the result of <i>dependency</i> or <i>declare_dependency</i>.</p><p>Doing this in a subproject allows the parent project to retrieve the dependency without having to know the dependency variable name: `dependency(name, fallback : subproject_name)`.</p> <p><b>POSARGS</b></p>
<p><b>name</b> <i>str</i>, <b>required</b>
</p><p>The name of the dependency to override.</p>
<p><b>dep_object</b> <i>dep</i>, <b>required</b> <br/>
</p>
<p>The dependency to set as the override for `name`.</p>

<p><b>KWARGS</b></p><p><b>native</b> <i>bool</i>, default: false
</p><p>If set to `true`, the dependency is always overwritten for the build machine. Otherwise, the dependency is overwritten for the host machine, which differs from the build machine when cross-compiling.</p>
<p><b>static</b> <i>bool</i>, since 0.60.0 <br/>
</p>
<p>Used to override static and/or shared dependencies separately. If not specified it is assumed `dep_object` follows `default_library` option value.</p>
 <h3>meson.override_find_program()</h3>
<p><b>SYNOPSIS</b></p><p><i>void</i> meson.override_find_program(progname, program)</p><p>since 0.46.0</p> <p><b>DESCRIPTION</b></p>
<p>specifies that whenever <i>find_program</i> is used to find a program named `progname`, Meson should not look it up on the system but instead return `program`, which may either be the result of <i>find_program</i>, <i>configure_file</i> or <i>executable</i>.</p><p><b>(since 0.55.0)</b> If a version check is passed to <i>find_program</i> for a program that has been overridden with an executable, the current project version is used.</p> <p><b>POSARGS</b></p>
<p><b>progname</b> <i>str</i>, <b>required</b>
</p><p>The name of the program to override.</p>
<p><b>program</b> <i>exe | file | external_program</i>, <b>required</b> <br/>
</p>
<p>The program to set as the override for `progname`.</p>
 <h3>meson.project_build_root()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.project_build_root()</p><p>since 0.56.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string with the absolute path to the build root directory of the current (sub)project.</p>
 <h3>meson.project_license()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> meson.project_license()</p><p>since 0.45.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the array of licenses specified in <i>project</i> function call.</p>
 <h3>meson.project_license_files()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[file]</i> meson.project_license_files()</p><p>since 1.1.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns the array of license files specified in the <i>project</i> function call.</p>
 <h3>meson.project_name()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.project_name()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the project name specified in the <i>project</i> function call.</p>
 <h3>meson.project_source_root()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.project_source_root()</p><p>since 0.56.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string with the absolute path to the source root directory of the current (sub)project.</p>
 <h3>meson.project_version()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.project_version()</p>
<p><b>DESCRIPTION</b></p>
<p>Returns the version string specified in <i>project</i> function call.</p>
 <h3>meson.source_root()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.source_root()</p><p><b>deprecated</b> since 0.56.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a string with the absolute path to the source root directory.</p><p>This function will return the source root of the parent project if called from a subproject, which is usually not what you want. Try using <i>meson.current_source_dir</i> or <i>meson.project_source_root</i>. In the rare cases where the root of the main project is needed, use <i>meson.global_source_root</i> that has the same behaviour but with a more explicit name.</p> <p><b>NOTES</b></p>
<p>You should use the <i>files</i> function to refer to files in the root source directory instead of constructing paths manually with <i>meson.source_root</i>.</p> <h3>meson.version()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> meson.version()</p>
<p><b>DESCRIPTION</b></p>
<p>Return a string with the version of Meson.</p>
 <h3>module.found()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> module.found()</p><p>since 0.59.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns `true` if the module was successfully imported, otherwise `false`.</p>
 <h3>runresult.compiled()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> runresult.compiled()</p>
<p><b>DESCRIPTION</b></p>
<p>If `true`, the compilation succeeded, if `false` it did not and the other methods return unspecified data. This is only available for `compiler.run()` results.</p>
 <h3>runresult.returncode()</h3>
<p><b>SYNOPSIS</b></p><p><i>int</i> runresult.returncode()</p>
<p><b>DESCRIPTION</b></p>
<p>The return code of executing the compiled binary</p>
 <h3>runresult.stderr()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> runresult.stderr()</p>
<p><b>DESCRIPTION</b></p>
<p>The standard error produced when the command was run.</p>
 <h3>runresult.stdout()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> runresult.stdout()</p>
<p><b>DESCRIPTION</b></p>
<p>The standard out produced when the command was run.</p>
 <h3>str.contains()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> str.contains(fragment)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns `true` if string contains the string specified as the argument.</p>
<p><b>POSARGS</b></p>
<p><b>fragment</b> <i>str</i>, <b>required</b>
</p><p>The string fragment to check</p>

<p><b>EXAMPLE</b></p>

<p>target = 'x86_FreeBSD'
<br/>
is_fbsd = target.to_lower().contains('freebsd')
<br/>
# is_fbsd now has the boolean value 'true'
</p>
 <h3>str.endswith()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> str.endswith(fragment)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if string ends with the string specified as the argument.</p>
<p><b>POSARGS</b></p>
<p><b>fragment</b> <i>str</i>, <b>required</b>
</p><p>The string fragment to check</p>

<p><b>EXAMPLE</b></p>

<p>target = 'x86_FreeBSD'
<br/>
is_bsd = target.to_lower().endswith('bsd') # boolean value 'true'
</p>
 <h3>str.format()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.format(fmt, value...)</p>
<p><b>DESCRIPTION</b></p>
<p>Strings can be built using the string formatting functionality.</p><p>See <i>the Meson syntax entry</i>[39] for more information.</p>
<p><b>Since 1.3.0</b> values other than strings, integers, bools, options, dictionaries and lists thereof are deprecated. They were previously printing the internal representation of the raw Python object.</p> <p><b>POSARGS</b></p>
<p><b>fmt</b> <i>str</i>, <b>required</b>
</p><p>The string to format.</p><p>The formatting works by replacing placeholders of type `@number@` with the corresponding varargs.</p> 
<p><b>VARARGS</b></p><p><b>value</b> <i>int | bool | str</i>, 0...N times
</p><p>The values to replace the @number@ placeholders in the format string.</p>

<p><b>EXAMPLE</b></p>

<p>template = 'string: @0@, number: @1@, bool: @2@'
<br/>
res = template.format('text', 1, true)
<br/>
# res now has value 'string: text, number: 1, bool: true'
</p>
 <h3>str.join()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.join(strings...)</p>
<p><b>DESCRIPTION</b></p>
<p>The opposite of split, for example `'.'.join(['a', 'b', 'c']` yields `'a.b.c'`.</p>
<p><b>VARARGS</b></p>
<p><b>strings</b> <i>str</i>, 0...N times, since 0.60.0
</p><p>The strings to join with the current string.</p><p>Before Meson <b>0.60.0</b> this function only accepts a single positional argument of the type <i>list[str</i>].</p> 
<p><b>EXAMPLE</b></p>

<p># Similar to the Python str.join()
<br/>
output = ' '.join(['foo', 'bar'])
<br/>
# Output value is 'foo bar'
<br/>
pathsep = ':'
<br/>
path = pathsep.join(['/usr/bin', '/bin', '/usr/local/bin'])
<br/>
# path now has the value '/usr/bin:/bin:/usr/local/bin'
</p>
 <h3>str.replace()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.replace(old, new)</p><p>since 0.58.0</p> <p><b>DESCRIPTION</b></p>
<p>Search all occurrences of `old` and replace it with `new`</p>
<p><b>POSARGS</b></p>
<p><b>old</b> <i>str</i>, <b>required</b>
</p><p>The substring to search</p>
<p><b>new</b> <i>str</i>, <b>required</b> <br/>
</p>
<p>The replacement string</p>

<p><b>EXAMPLE</b></p>

<p># Replaces all instances of one substring with another
<br/>
s = 'semicolons;as;separators'
<br/>
s = s.replace('as', 'are')
<br/>
# 's' now has the value of 'semicolons;are;separators'
</p>
 <h3>str.split()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> str.split([split_string])</p>
<p><b>DESCRIPTION</b></p>
<p>Splits the string at the specified character (or whitespace if not set) and returns the parts in an array.</p>
<p><b>OPTARGS</b></p>
<p><b>split_string</b> <i>str</i>
</p><p>Specifies the character / substring where to split the string.</p>

<p><b>EXAMPLE</b></p>

<p># Similar to the Python str.split()
<br/>
components = 'a b c d '.split()
<br/>
# components now has the value ['a', 'b', 'c', 'd']
<br/>
components = 'a b c d '.split(' ')
<br/>
# components now has the value ['a', 'b', '', '', 'c', 'd', '']
</p>
 <h3>str.splitlines()</h3>
<p><b>SYNOPSIS</b></p><p><i>list[str]</i> str.splitlines()</p><p>since 1.2.0</p> <p><b>DESCRIPTION</b></p>
<p>Splits the string into an array of lines. Unlike .split('0), the empty string produced an empty array, and if the string ends in a newline, splitlines() doesn't split on that last newline. ´0, '' and '0 are all considered newlines.</p>
<p><b>EXAMPLE</b></p> 
<p>output = 'hello0orld0.splitlines()
<br/>
# Output value is ['hello', 'world']
<br/>
output = ''.splitlines()
<br/>
# Output value is []
<br/>
fs = import('fs')
<br/>
paths = fs.read('my_paths.list').splitlines()
<br/>
# paths is now the paths listed in 'my_paths.list', or an empty list
<br/>
# if 'my_paths.list' is empty
</p>
 <h3>str.startswith()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> str.startswith(fragment)</p>
<p><b>DESCRIPTION</b></p>
<p>Returns true if string starts with the string specified as the argument.</p>
<p><b>POSARGS</b></p>
<p><b>fragment</b> <i>str</i>, <b>required</b>
</p><p>The string fragment to check</p>

<p><b>EXAMPLE</b></p>

<p>target = 'x86_FreeBSD'
<br/>
is_x86 = target.startswith('x86') # boolean value 'true'
</p>
 <h3>str.strip()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.strip([strip_chars])</p>
<p><b>DESCRIPTION</b></p>
<p>Removes leading/ending characters from the string.</p><p>By default the characters to remove are spaces and newlines.</p> <p><b>OPTARGS</b></p>
<p><b>strip_chars</b> <i>str</i>, since 0.43.0
</p><p>Instead of whitespace, strip all the characters in this string.</p>

<p><b>EXAMPLE</b></p>

<p># Similar to the Python str.strip(). Removes leading/ending spaces and newlines
<br/>
define = ' -Dsomedefine '
<br/>
stripped_define = define.strip()
<br/>
# 'stripped_define' now has the value '-Dsomedefine'
</p>
 <h3>str.substring()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.substring([start], [end])</p><p>since 0.56.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns a substring specified from `start` to `end`. Both `start` and `end` arguments are optional, so, for example, `'foobar'.substring()` will return `'foobar'`.</p><p>The method accepts negative values where negative `start` is relative to the end of string `len(string) - start` as well as negative `end`.</p>
<p>If `start` or `end` are out of bounds, the position of the closest character will be used. If `start` is bigger than `end`, the result will be an empty substring.</p> <p><b>OPTARGS</b></p>
<p><b>start</b> <i>int</i>
</p><p>The start position</p>
<p><b>end</b> <i>int</i> <br/>
</p>
<p>The end position</p>

<p><b>EXAMPLE</b></p>

<p># Similar to the Python str[start:end] syntax
<br/>
target = 'x86_FreeBSD'
<br/>
platform = target.substring(0, 3) # prefix string value 'x86'
<br/>
system = target.substring(4) # suffix string value 'FreeBSD'
</p><p>Example with negative values:</p><p>string = 'foobar'
<br/>
string.substring(-5, -3) # =&gt; 'oo'
<br/>
string.substring(1, -1) # =&gt; 'ooba'
</p><p>Example with out of bound values:</p><p>string = 'foobar'
<br/>
string.substring(64) # =&gt; ''
<br/>
string.substring(0, 64) # =&gt; 'foobar'
<br/>
string.substring(64, 0) # =&gt; ''
</p>
 <h3>str.to_int()</h3>
<p><b>SYNOPSIS</b></p><p><i>int</i> str.to_int()</p>
<p><b>DESCRIPTION</b></p>
<p>Converts the string to an int and throws an error if it can't be</p>
<p><b>EXAMPLE</b></p> 
<p>version = '1'
<br/>
# Converts the string to an int and throws an error if it can't be
<br/>
ver_int = version.to_int()
</p>
 <h3>str.to_lower()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.to_lower()</p>
<p><b>DESCRIPTION</b></p>
<p>Converts all characters to lower case</p>
<p><b>EXAMPLE</b></p> 
<p>target = 'x86_FreeBSD'
<br/>
lower = target.to_lower() # t now has the value 'x86_freebsd'
</p>
 <h3>str.to_upper()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.to_upper()</p>
<p><b>DESCRIPTION</b></p>
<p>Converts all characters to upper case</p>
<p><b>EXAMPLE</b></p> 
<p>target = 'x86_FreeBSD'
<br/>
upper = target.to_upper() # t now has the value 'X86_FREEBSD'
</p>
 <h3>str.underscorify()</h3>
<p><b>SYNOPSIS</b></p><p><i>str</i> str.underscorify()</p>
<p><b>DESCRIPTION</b></p>
<p>Creates a string where every non-alphabetical non-number character is replaced with `_`.</p>
<p><b>EXAMPLE</b></p> 
<p>name = 'Meson Docs.txt#Reference-manual'
<br/>
# Replaces all characters other than `a-zA-Z0-9` with `_` (underscore)
<br/>
# Useful for substituting into #defines, filenames, etc.
<br/>
underscored = name.underscorify()
<br/>
# underscored now has the value 'Meson_Docs_txt_Reference_manual'
</p>
 <h3>str.version_compare()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> str.version_compare(compare_string)</p>
<p><b>DESCRIPTION</b></p>
<p>Does semantic version comparison.</p>
<p><b>POSARGS</b></p>
<p><b>compare_string</b> <i>str</i>, <b>required</b>
</p><p>The string to compare to.</p>

<p><b>EXAMPLE</b></p>

<p>version = '1.2.3'
<br/>
# Compare version numbers semantically
<br/>
is_new = version.version_compare('&gt;=2.0')
<br/>
# is_new now has the boolean value false
<br/>
# Supports the following operators: '&gt;', '&lt;', '&gt;=', '&lt;=', '!=', '==', '='
</p><p>Meson version comparison conventions include:</p><p>´3.6'.version_compare('&gt;=3.6.0') == false
</p><p>It is best to be unambiguous and specify the full revision level to compare.</p> <h3>subproject.found()</h3>
<p><b>SYNOPSIS</b></p><p><i>bool</i> subproject.found()</p><p>since 0.48.0</p> <p><b>DESCRIPTION</b></p>
<p>Returns whether the subproject was successfully setup.</p>
 <h3>subproject.get_variable()</h3>
<p><b>SYNOPSIS</b></p><p><i>any</i> subproject.get_variable(var_name, [fallback])</p>
<p><b>DESCRIPTION</b></p>
<p>fetches the specified variable from inside the subproject. This is useful to, for instance, get a <i>declare_dependency</i> from the <i>subproject</i>[25].</p><p>If the variable does not exist, the variable `fallback` is returned. If a fallback is not specified, then attempting to read a non-existing variable will cause a fatal error.</p> <p><b>POSARGS</b></p>
<p><b>var_name</b> <i>str</i>, <b>required</b>
</p><p>The name of the variable to query</p>

<p><b>OPTARGS</b></p><p><b>fallback</b> <i>any</i>
</p><p>The fallback value to return if `var_name` does not exist.</p>
 <h2>OBJECTS</h2> <h3>alias_tgt</h3>
<p><b>extends: </b>tgt
<br/>
<b>returned_by: </b>alias_target</p><p>Opaque object returned by <i>alias_target</i>.</p>
 <h3>any</h3>
<p><b>returned_by: </b>get_variable, get, get, get_cross_property, get_external_property, get_variable</p><p>A placeholder representing all types. This includes builtin, as well as returned objects.</p>
 <h3>bool</h3>
<p><b>returned_by: </b>add_languages, get_option, is_disabler, is_variable, found, get, get_unquoted, has, check_header, compiles, has_argument, has_define, has_function, has_function_attribute, has_header, has_header_symbol, has_link_argument, has_member, has_members, has_multi_arguments, has_multi_link_arguments, has_type, links, symbols_have_underscore_prefix, found, has_key, found, found, allowed, auto, disabled, enabled, is_even, is_odd, contains, can_run_host_binaries, has_exe_wrapper, has_external_property, is_cross_build, is_subproject, is_unity, found, compiled, contains, endswith, startswith, version_compare, found</p><p>A boolean object which is either `true` or `false`</p>
 <h3>both_libs</h3>
<p>since 0.46.0
<br/>
<b>extends: </b>lib
<br/>
<b>returned_by: </b>both_libraries</p><p>Container for both a static and shared library.</p>
 <h3>build_machine</h3>
<p><b>extended_by: </b>host_machine, target_machine</p><p>Provides information about the build machine -- the machine that is doing the actual compilation. See <i>Cross-compilation</i>[36].</p>
<p>Currently, these values are populated using <i>`platform.system()`</i>[40] and <i>`platform.machine()`</i>[41]. If you think the returned values for any of these are incorrect for your system or CPU, or if your OS is not in the linked table, please <i>file a bug</i>[42] report with details and we'll look into it.</p>
 <h3>build_tgt</h3>
<p><b>extends: </b>tgt
<br/>
<b>returned_by: </b>build_target, shared_module
<br/>
<b>extended_by: </b>exe, jar, lib</p><p>A build target is either an executable, shared library, static library, both shared and static library or shared module.</p>
 <h3>cfg_data</h3>
<p><b>returned_by: </b>configuration_data</p><p>This object encapsulates configuration values to be used for generating configuration files. A more in-depth description can be found in the <i>the configuration wiki</i> <i>page</i>[9].</p>
 <h3>cmake</h3> <p>The CMake module</p>
 <h3>cmake_options</h3>
<p>since 0.55.0
<br/>
<b>returned_by: </b>subproject_options</p><p>Central configuration object for CMake subprojects</p>
 <h3>compiler</h3>
<p><b>returned_by: </b>get_compiler</p><p>This object is returned by <i>meson.get_compiler</i>. It represents a compiler for a given language and allows you to query its properties.</p>
<p><b>NOTES</b></p>
<p>These compiler checks do not use compiler arguments added with `add_*_arguments()`, via `-Dlang_args` on the command-line, or through `CFLAGS`/`LDFLAGS`, etc in the environment. Hence, you can trust that the tests will be fully self-contained, and won't fail because of custom flags added by other parts of the build file or by users. Note that if you have a single prefix with all your dependencies, you might find it easier to append to the environment variables `C_INCLUDE_PATH` with GCC/Clang and `INCLUDE` with MSVC to expand the default include path, and `LIBRARY_PATH` with GCC/Clang and `LIB` with MSVC to expand the default library search path.</p><p>However, with GCC, these variables will be ignored when cross-compiling. In that case you need to use a specs file. See: http://www.mingw.org/wiki/SpecsFileHOWTO</p> <h3>custom_idx</h3>
<p><b>returned_by: </b>[index]</p><p>References a specific output file of a <i>custom_tgt</i> object.</p>
 <h3>custom_tgt</h3>
<p><b>extends: </b>tgt
<br/>
<b>returned_by: </b>custom_target, vcs_tag</p><p>This object is returned by <i>custom_target</i> and contains a target with the following methods:</p>
 <h3>dep</h3>
<p><b>returned_by: </b>declare_dependency, dependency, find_library, as_link_whole, as_shared, as_static, as_system, partial_dependency</p><p>Abstract representation of a dependency</p>
 <h3>dict</h3>
<p>since 0.47.0</p><p>Stores a mapping of strings to other objects. See <i>dictionaries</i>[43].</p>
<p>You can also iterate over dictionaries with the <i>`foreach`</i> <i>statement</i>[30].</p>
<p><b>(since 0.48.0)</b>: Dictionaries can be added (e.g. `d1 = d2 + d3` and `d1 += d2`). Values from the second dictionary overrides values from the first. <b>(since 0.62.0)</b>: Dictionary order is guaranteed to be insertion order.</p>
 <h3>disabler</h3>
<p><b>returned_by: </b>disabler</p><p>A disabler object is an object that behaves in much the same way as NaN numbers do in floating point math. That is when used in any statement (function call, logical op, etc) they will cause the statement evaluation to immediately short circuit to return a disabler object. A disabler object has one method:</p>
 <h3>env</h3>
<p><b>returned_by: </b>environment</p><p>This object is returned by <i>environment</i> and stores detailed information about how environment variables should be set. It should be passed as the `env` keyword argument to tests and other functions.</p>
<p><b>Since 0.58.0</b> <i>env.append</i> and <i>env.prepend</i> can be called multiple times on the same `varname`. Earlier Meson versions would warn and only the last operation took effect.</p>
<p><b>EXAMPLE</b></p> 
<p>env = environment()</p><p># MY_PATH will be '0:1:2:3' <br/> env.set('MY_PATH', '1') <br/> env.append('MY_PATH', '2') <br/> env.append('MY_PATH', '3') <br/> env.prepend('MY_PATH', '0') <br/>
</p>  <h3>exe</h3>
<p><b>extends: </b>build_tgt
<br/>
<b>returned_by: </b>executable, find_program</p><p>An executable</p>
 <h3>external_program</h3>
<p><b>returned_by: </b>find_program</p><p>Opaque object representing an external program</p>
 <h3>extracted_obj</h3>
<p><b>returned_by: </b>extract_all_objects, extract_objects</p><p>Opaque object representing extracted object files from build targets</p>
 <h3>feature</h3>
<p>since 0.47.0
<br/>
<b>returned_by: </b>get_option, disable_auto_if, disable_if, enable_auto_if, enable_if, require</p><p>Meson object representing a <i>`feature` options</i>[0]</p>
 <h3>file</h3>
<p><b>returned_by: </b>configure_file</p><p>Object that stores the path to an existing file</p>
 <h3>generated_list</h3>
<p><b>returned_by: </b>process</p><p>Opaque object representing the result of a <i>generator.process</i> call.</p>
 <h3>generator</h3>
<p><b>returned_by: </b>generator</p><p>This object is returned by <i>generator</i> and contains a generator that is used to transform files from one type to another by an executable (e.g. `idl` files into source code and headers).</p>
 <h3>host_machine</h3>
<p><b>extends: </b>build_machine</p><p>Provides information about the host machine -- the machine on which the compiled binary will run. See <i>Cross-compilation</i>[36].</p>
<p>It has the same methods as <i>build_machine</i>.</p>
<p>When not cross-compiling, all the methods return the same values as <i>build_machine</i> (because the build machine is the host machine)</p>
<p>Note that while cross-compiling, it simply returns the values defined in the cross-info file.</p>
 <h3>inc</h3>
<p><b>returned_by: </b>include_directories, private_dir_include</p><p>Opaque wrapper for storing include directories</p>
 <h3>int</h3>
<p><b>returned_by: </b>get_option, to_int, get, get_unquoted, alignment, compute_int, sizeof, length, returncode, to_int</p><p>All integer numbers. See <i>Numbers</i>[44] for more information.</p>
 <h3>jar</h3>
<p><b>extends: </b>build_tgt
<br/>
<b>returned_by: </b>jar</p><p>A Java JAR build target</p>
 <h3>lib</h3>
<p><b>extends: </b>build_tgt
<br/>
<b>returned_by: </b>library, shared_library, static_library, get_shared_lib, get_static_lib
<br/>
<b>extended_by: </b>both_libs</p><p>Represents either a shared or static library</p>
 <h3>list</h3>
<p><b>returned_by: </b>files, get_option, keys, cmd_array, first_supported_argument, first_supported_link_argument, get_supported_arguments, get_supported_function_attributes, get_supported_link_arguments, preprocess, to_list, keys, project_license, project_license_files, split, splitlines</p><p>An array of elements. See <i>arrays</i>[45].</p>
 <h3>meson</h3> <p>The `meson` object allows you to introspect various properties of the system. This object is always mapped in the `meson` variable.</p>
 <h3>module</h3>
<p><b>returned_by: </b>import</p><p>Base type for all modules.</p>
<p>Modules provide their own specific implementation methods, but all modules provide the following methods:</p>
 <h3>range</h3>
<p>since 0.58.0
<br/>
<b>returned_by: </b>range</p><p>Opaque object that can be used in a loop and accessed via `[num]`.</p>
 <h3>run_tgt</h3>
<p><b>extends: </b>tgt
<br/>
<b>returned_by: </b>run_target</p><p>Opaque object returned by <i>run_target</i>.</p>
 <h3>runresult</h3>
<p><b>returned_by: </b>run_command, run</p><p>This object encapsulates the result of trying to compile and run a sample piece of code with <i>compiler.run</i> or <i>run_command</i>.</p>
 <h3>str</h3>
<p><b>returned_by: </b>get_option, join_paths, to_string, cpu, cpu_family, endian, kernel, subsystem, system, full_path, get_id, name, outdir, path, get, get_unquoted, get_argument_syntax, get_define, get_id, get_linker_id, version, full_path, full_path, get_configtool_variable, get_pkgconfig_variable, get_variable, include_type, name, type_name, version, full_path, path, version, full_path, to_string, backend, build_options, build_root, current_build_dir, current_source_dir, global_build_root, global_source_root, project_build_root, project_name, project_source_root, project_version, source_root, version, stderr, stdout, format, join, replace, strip, substring, to_lower, to_upper, underscorify</p><p>All <i>strings</i>[46] have the following methods. Strings are immutable, all operations return their results as a new string.</p>
 <h3>structured_src</h3>
<p><b>returned_by: </b>structured_sources</p><p>Opaque object returned by <i>structured_sources</i>.</p>
 <h3>subproject</h3>
<p><b>returned_by: </b>subproject</p><p>This object is returned by <i>subproject</i> and is an opaque object representing it.</p>
 <h3>target_machine</h3>
<p><b>extends: </b>build_machine</p><p>Provides information about the target machine -- the machine on which the compiled binary's output will run. Hence, this object should only be used while cross-compiling a compiler. See <i>Cross-compilation</i>[36].</p>
<p>It has the same methods as <i>build_machine</i>.</p>
<p>When all compilation is 'native', all the methods return the same values as <i>build_machine</i> (because the build machine is the host machine and the target machine).</p>
<p>Note that while cross-compiling, it simply returns the values defined in the cross-info file. If `target_machine` values are not defined in the cross-info file, `host_machine` values are returned instead.</p>
 <h3>tgt</h3>
<p><b>extended_by: </b>alias_tgt, build_tgt, custom_tgt, run_tgt</p><p>Opaque base object for all Meson targets</p>
 <h3>void</h3>
<p><b>returned_by: </b>add_global_arguments, add_global_link_arguments, add_project_arguments, add_project_dependencies, add_project_link_arguments, add_test_setup, assert, benchmark, debug, error, install_data, install_emptydir, install_headers, install_man, install_subdir, install_symlink, message, project, set_variable, subdir, subdir_done, summary, test, unset_variable, warning, merge_from, set, set10, set_quoted, add_cmake_defines, append, prepend, set, unset, add_devenv, add_dist_script, add_install_script, add_postconf_script, install_dependency_manifest, override_dependency, override_find_program</p><p>Indicates that the function does not return anything. Similar to `void` in C and C++</p>
 <h2>SEE ALSO</h2>
<p>[1] Build-options.md#features <br/> [2] Unit-tests.md <br/> [3] https://www.testanything.org/ <br/> [4] https://ninja-build.org/manual.html#ref_dependencies <br/> [5] https://ninja-build.org/manual.html#ref_headers <br/> [6] https://dlang.org/spec/version.html#version <br/> [7] https://gcc.gnu.org/wiki/Visibility <br/> [8] Rust-module.md#proc_macro <br/> [9] https://docs.microsoft.com/en-us/cpp/build/reference/subsystem-specify-subsystem <br/> [10] Configuration.md <br/> [11] https://docs.python.org/3/library/codecs.html#standard-encodings <br/> [12] https://ninja-build.org/manual.html#_the_literal_console_literal_pool <br/> [13] Dependencies.md#cmake <br/> [14] Dependencies.md#dependencies-with-custom-lookup-functionality <br/> [15] Wrap-dependency-system-manual.md#provide-section <br/> [16] Dependencies.md#dependencies-with-custom-lookup-functionality <br/> [17] Builtin-options.md#core-options <br/> [18] Machine-files.md#binaries <br/> [19] Build-options.md <br/> [20] Builtin-options.md#universal-options <br/> [21] Installing.md <br/> [22] https://mesonbuild.com/Builtin-options.html <br/> [23] https://spdx.dev/ids/ <br/> [24] https://spdx.org/licenses/ <br/> [25] External-commands.md <br/> [26] Subprojects.md <br/> [27] http://man7.org/linux/man-pages/man3/mallopt.3.html <br/> [28] Reference-tables.md#cpu-families <br/> [29] Reference-tables.md#kernel-names-since-120 <br/> [30] Reference-tables.md#operating-system-names <br/> [31] Syntax.md#foreach-statements <br/> [32] Reference-tables.md#compiler-ids <br/> [33] Reference-tables.md#linker-ids <br/> [34] Reference-tables.md#gcc-__attribute__ <br/> [35] Commands.md#devenv <br/> [36] Reference-tables.md#language-arguments-parameter-names <br/> [37] Cross-compilation.md <br/> [38] Unity-builds.md <br/> [39] Syntax.md#string-formatting <br/> [40] https://docs.python.org/3.7/library/platform.html#platform.system <br/> [41] https://docs.python.org/3.7/library/platform.html#platform.machine <br/> [42] https://github.com/mesonbuild/meson/issues/new <br/> [43] Syntax.md#dictionaries <br/> [44] Syntax.md#numbers <br/> [45] Syntax.md#arrays <br/> [46] Syntax.md#strings</p> <h2>COPYRIGHT</h2>
<p>Documentation comes from the meson project (https://mesonbuild.com) and is released under Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). Code samples are released under CC0 1.0 Universal (CC0 1.0).</p>
<p>Meson is a registered trademark of Jussi Pakkanen.</p>
