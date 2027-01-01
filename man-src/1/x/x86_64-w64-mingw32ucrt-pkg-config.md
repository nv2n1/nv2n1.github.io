---
title: "x86_64-w64-mingw32ucrt-pkg-config(1)"
name: "x86_64-w64-mingw32ucrt-pkg-config"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-w64-mingw32ucrt-pkg-config/"
description: "pkgconf – a system for configuring build dependency information"
---

<p><code>pkgconf</code> – a system for configuring build dependency information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pkgconf</code></td> <td>[<var>options</var>] <var>module ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>pkgconf</code> program retrieves configuration information related to the <var>module</var> arguments from <a href="/docs/linux/man/5-pc/">pc</a>(5) files installed on the system and prints parts of the retrieved information depending on the specified <var>options</var>. The most common use is printing the compiler and linker flags needed to build software that uses the libraries given by the <var>module</var> arguments.</p>
<p>The <a href="/docs/linux/man/5-pc/">pc</a>(5) files are searched for along a path constructed from the <code>--with-path</code> option, the <code>PKG_CONFIG_PATH</code> and <code>PKG_CONFIG_LIBDIR</code> environment variables, and some compiled-in default directories. The <var>module</var> arguments correspond to the file names, but without the .pc filename extension.</p>
<p>Several of the <var>options</var> cause immediate exit. If multiple of these options are given, only the option with the highest priority takes effect and those with lower priority are silently ignored. These options are, ordered by descending priority:</p>
<ol> <li>No-module options: <code>--relocate</code>, <code>--dump-personality</code>, <code>--about</code>, <code>--version</code>, <code>--help</code>, <code>--atleast-pkgconfig-version</code>, <code>--list-all</code>, and <code>--list-package-names</code>: These options cause all arguments to be ignored.</li> <li>Argument-only options: <code>--atleast-version</code>, <code>--exact-version</code>, and <code>--max-version</code>: These options only inspect modules explicitly specified on the command line and do not look at dependencies.</li> <li>Limited-output options: <code>--validate</code>, <code>--license</code>, <code>--uninstalled</code>, and <code>--env</code>: These options perform dependency resolution, but exit after printing the information requested by the highest-priority option, ignoring other output options that may have been specified.</li>
</ol>
<p>Several other options require at least one <var>module</var> argument, produce output, do not cause early exit, can be combined with each other, but override and disable all <code>--cflags</code> and <code>--libs</code> options:</p>
<ol> <li>Single-module output options: <code>--path</code>, <code>--print-variables</code>, <code>--variable</code>: If any of these options is specified, only the first <var>module</var> argument is used, all other arguments are silently ignored, and no dependency resolution is attempted.</li> <li>Depth-one output options: <code>--print-provides</code>, <code>--modversion</code>, <code>--print-requires</code>, and <code>--print-requires-private</code>: If any of these options is specified, only modules explicitly specified on the command line are inspected and no dependency resolution is attempted.</li> <li>General output options: <code>--simulate</code>, <code>--digraph</code>, <code>--solution</code>, <code>--fragment-tree</code>: These options do not limit dependency resolution.</li>
</ol>
<p>The most important output options <code>--cflags</code> and <code>--libs</code> can be combined with each other, but are overridden and ignored if any of the options listed above are specified.</p>
<p>The complete list of <var>options</var> is as follows:</p>
<dl> 
<dt><code>--about</code></dt> 
<dd>Print the version number, the Copyright notice, and the license of the <code>pkgconf</code> program to standard output and exit. Most other options and all command line arguments are ignored.</dd> 
<dt><code>--atleast-pkgconfig-version</code>=<var>version</var></dt> 
<dd>Exit with error if the requested <var>version</var> number is greater than the version number of the <code>pkgconf</code> program, or with success otherwise. Most other options and all command line arguments are ignored.</dd> 
<dt><code>--atleast-version</code>=<var>version</var></dt> 
<dd>Check the <var>module</var> arguments in the given order. Exit with error as soon as a <var>module</var> does not exist, and exit with success as soon as the version number of a <var>module</var> is greater than or equal to the requested <var>version</var> number. Exit with error if the version number of each <var>module</var> is less than the requested <var>version</var> number.</dd> 
<dt><code>--cflags</code>, <code>--cflags-only-I</code>, <code>--cflags-only-other</code></dt> 
<dd>Print all compiler flags required to compile against the <var>module</var>, or only the include path (<code>-I</code>) flags, or only the compiler flags that are not include path flags, respectively. These options imply <code>--print-errors</code>.</dd> 
<dt><code>--debug</code></dt> 
<dd>Print some non-fatal warning messages to standard error output that would otherwise silently be ignored. This option also implies <code>--print-errors</code>. If <code>pkgconf</code> was compiled without defining the preprocessor macro <code>PKGCONF_LITE</code>, this option also prints many debugging messages to standard error output.</dd> 
<dt><code>--define-prefix</code></dt> 
<dd>Attempts to determine the prefix variable to use for CFLAGS and LIBS entry relocations. This is mainly useful for platforms where framework SDKs are relocatable, such as Windows.</dd> 
<dt><code>--define-variable</code>=<var>varname</var>=<var>value</var></dt> 
<dd>Define <var>varname</var> as <var>value</var>. Variables are used in query output, and some modules' results may change based on the presence of a variable definition.</dd> 
<dt><code>--digraph</code></dt> 
<dd>Dump the dependency resolver's solution as a graphviz ‘dot’ file. This can be used with graphviz to visualize module interdependencies. This option is only available if the preprocessor macro <code>PKGCONF_LITE</code> was not defined during compilation.</dd> 
<dt><code>--dont-define-prefix</code></dt> 
<dd>Disables the ‘define-prefix’ feature.</dd> 
<dt><code>--dont-relocate-paths</code></dt> 
<dd>Disables the path relocation feature.</dd> 
<dt><code>--dump-personality</code></dt> 
<dd>Print some default settings to standard output, in particular the default module search path that is used when <code>PKG_CONFIG_LIBDIR</code> is not defined, the default list of include paths that are filtered out when <code>PKG_CONFIG_SYSTEM_INCLUDE_PATH</code> is not defined, and the default list of library paths that are filtered out when <code>PKG_CONFIG_SYSTEM_LIBRARY_PATH</code> is not defined, and exit. Most other options and all command line arguments are ignored. This option is only available if the preprocessor macro <code>PKGCONF_LITE</code> was not defined during compilation.</dd> 
<dt><code>--env</code>=<var>varname</var></dt> 
<dd>Print the requested values as variable declarations in a similar format as the <a href="/docs/linux/man/1-env/">env</a>(1) command.</dd> 
<dt><code>--env-only</code></dt> 
<dd>Initialize the module search path from <code>--with-path</code> and <code>PKG_CONFIG_PATH</code> only, ignoring <code>PKG_CONFIG_LIBDIR</code> and the compiled-in default directories.</dd> 
<dt><code>--errors-to-stdout</code></dt> 
<dd>Print all error, warning, and debugging messages to standard output instead of to standard error output.</dd> 
<dt><code>--exact-version</code>=<var>version</var></dt> 
<dd>Check the <var>module</var> arguments in the given order. Exit with error as soon as a <var>module</var> does not exist, and exit with success as soon as the version number of a <var>module</var> is exactly the requested <var>version</var> number. Exit with error if the version number of each <var>module</var> differs from the requested <var>version</var> number.</dd> 
<dt><code>--exists</code></dt> 
<dd>Exit with a non-zero exit status if the dependency resolver is unable to find all of the requested <var>module</var>s. This option is active by default and cannot be disabled. However, various other options cause <code>pkgconf</code> to exit and report success or failure before all arguments have been inspected.</dd> 
<dt><code>--fragment-filter</code>=<var>types</var></dt> 
<dd>Filter the fragment lists for the specified <var>types</var>.</dd> 
<dt><code>--help</code></dt> 
<dd>Print a usage summary on standard output and exit. Most other options and all command line arguments are ignored.</dd> 
<dt><code>--ignore-conflicts</code></dt> 
<dd>Ignore ‘Conflicts’ rules in modules.</dd> 
<dt><code>--keep-system-cflags</code>, <code>--keep-system-libs</code></dt> 
<dd>Keep CFLAGS or linker flag fragments that would be filtered due to being included by default in the compiler.</dd> 
<dt><code>--libs</code>, <code>--libs-only-L</code>, <code>--libs-only-l</code>, <code>--libs-only-other</code></dt> 
<dd>Print all linker flags required to link against the <var>module</var>, or only the library path (<code>-L</code>) flags, or only the library (<code>-l</code>) flags, or only the linker flags that are neither library path nor library flags, respectively. These options imply <code>--print-errors</code>.</dd> 
<dt><code>--list-all</code></dt> 
<dd>Walk the module search path in the order of descending priority. For each <a href="/docs/linux/man/5-pc/">pc</a>(5) file found, print one line to standard output, containing the basename of the file without the extension, the <code>Name</code> property, a dash (‘-’), and the <code>Description</code> property. This option implies <code>--print-errors</code>. All command line arguments are ignored.</dd> 
<dt><code>--list-package-names</code></dt> 
<dd>Perform the same search as <code>--list-all</code>, but only print the basename of each <a href="/docs/linux/man/5-pc/">pc</a>(5) file without the extension, not the module name and the description. This option implies <code>--print-errors</code>. All command line arguments are ignored.</dd> 
<dt><code>--log-file</code>=<var>file</var></dt> 
<dd>Set the name of the output <var>file</var> where information about selected modules is logged, both about those selected by arguments and as dependencies. For each selected module, one line is printed, containing the basename of the <a href="/docs/linux/man/5-pc/">pc</a>(5) file without the extension, optionally an operator and version number describing the desired range of versions, and either the actual version number in square brackets or the string &quot;NOT-FOUND&quot;. If this option is not provided, the name of the output file is instead taken from the <code>PKG_CONFIG_LOG</code> environment variable, and if that is not provided either, this kind of logging is disabled.</dd> 
<dt><code>--max-version</code>=<var>version</var></dt> 
<dd>Check the <var>module</var> arguments in the given order. Exit with error as soon as a <var>module</var> does not exist, and exit with success as soon as the version number of a <var>module</var> is less than or equal to the requested <var>version</var> number. Exit with error if the version number of each <var>module</var> is greater than the requested <var>version</var> number.</dd> 
<dt><code>--maximum-traverse-depth</code>=<var>depth</var></dt> 
<dd>Impose a limit on the allowed depth in the dependency graph. For example, a <var>depth</var> of 2 restricts the resolver from acting on child dependencies of modules added to the resolver's solution. This option is overridden by the <code>PKG_CONFIG_MAXIMUM_TRAVERSE_DEPTH</code> environment variable and by the options <code>--modversion</code>, <code>--path</code>, <code>--print-provides</code>, <code>--print-requires</code>, <code>--print-requires-private</code>, <code>--print-variables</code>, and <code>--variable</code>.</dd> 
<dt><code>--modversion</code></dt> 
<dd>For each specified <var>module</var>, print the version number to standard output. If the <code>--verbose</code> option is also specified, the name of the respective <var>module</var> and a colon is printed before each version number. This option implies <code>--print-errors</code> and <code>--maximum-traverse-depth</code>=1 and overrides and disables all <code>--cflags</code> and <code>--libs</code> flags.</dd> 
<dt><code>--msvc-syntax</code></dt> 
<dd>Use MSVC syntax for <code>--cflags</code>, <code>--env</code>, and <code>--libs</code> output. This option is only available if the preprocessor macro <code>PKGCONF_LITE</code> was not defined during compilation.</dd> 
<dt><code>--no-cache</code></dt> 
<dd>Skip caching packages when they are loaded into the internal resolver. This may result in an alternate dependency graph being computed.</dd> 
<dt><code>--no-provides</code></dt> 
<dd>Ignore ‘Provides’ rules in modules when resolving dependencies.</dd> 
<dt><code>--no-uninstalled</code></dt> 
<dd>Forbids the dependency resolver from considering 'uninstalled' modules as part of a solution.</dd> 
<dt><code>--path</code></dt> 
<dd>For the first <var>module</var> given on the command line, let the dependency resolver find the <a href="/docs/linux/man/5-pc/">pc</a>(5) file describing that module, print the absolute pathname of that file to standard output, and exit immediately, ignoring most other options and all other arguments.</dd> 
<dt><code>--prefix-variable</code>=<var>variable</var></dt> 
<dd>Sets the ‘prefix’ variable used by the ‘define-prefix’ feature.</dd> 
<dt><code>--print-errors</code></dt> 
<dd>Print some messages about fatal errors to standard error output that would otherwise be omitted. This option is implied by many other options, but not by all. It can be overridden with <code>--silence-errors</code>.</dd> 
<dt><code>--print-provides</code></dt> 
<dd>For each specified <var>module</var>, print one line to standard output containing the <code>Name</code> property, an equal sign (‘=’), and the <code>Version</code> property. If the <var>module</var> contains one or more <code>Provides</code> properties, print additional lines in dependency list format, one name per line, each name optionally followed by an operator and a version. This option implies <code>--maximum-traverse-depth</code>=1 and overrides and disables all <code>--cflags</code> and <code>--libs</code> flags.</dd> 
<dt><code>--print-requires</code>, <code>--print-requires-private</code></dt> 
<dd>For each specified <var>module</var>, print the <code>Requires</code> or <code>Requires.private</code> properties, respectively, in dependency list format to standard output. Both of these options imply <code>--maximum-traverse-depth</code>=1 and override and disable all <code>--cflags</code> and <code>--libs</code> flags.</dd> 
<dt><code>--print-variables</code></dt> 
<dd>For the first <var>module</var> given on the command line, print the names of all seen variables to standard output, one per line. Any subsequent arguments are silently ignored. This option implies <code>--print-errors</code> and <code>--maximum-traverse-depth</code>=1 and overrides and disables all <code>--cflags</code> and <code>--libs</code> flags.</dd> 
<dt><code>--pure</code></dt> 
<dd>Treats the computed dependency graph as if it were pure. This is mainly intended for use with the <code>--static</code> flag and has no effect if <code>--shared</code> is also specified.</dd> 
<dt><code>--relocate</code>=<var>path</var></dt> 
<dd>Relocates a path using the pkgconf_path_relocate API. This is mainly used by the testsuite to provide a guaranteed interface to the system's path relocation backend.</dd> 
<dt><code>--shared</code></dt> 
<dd>Compute a simple dependency graph that is only suitable for shared linking. This option overrides <code>--static</code>.</dd> 
<dt><code>--short-errors</code></dt> 
<dd>When printing error messages about modules that are not found or conflict with each other, avoid printing additional, verbose instructions explaining potential methods for solving the problem.</dd> 
<dt><code>--silence-errors</code></dt> 
<dd>Do not print any error, warning, or debugging messages at all. Overrides all of <code>--debug</code>, <code>--errors-to-stdout</code>, and <code>--print-errors</code>. This option is overridden and disabled if the <code>PKG_CONFIG_DEBUG_SPEW</code> environment variable is set.</dd> 
<dt><code>--simulate</code></dt> 
<dd>Simulates resolving a dependency graph based on the requested modules on the command line. Dumps a series of trees denoting pkgconf's resolver state. This option is only available if the preprocessor macro <code>PKGCONF_LITE</code> was not defined during compilation.</dd> 
<dt><code>--solution</code></dt> 
<dd>Print the names of the modules requested with <var>module</var> arguments and their dependencies to standard output. This option is only available if the preprocessor macro <code>PKGCONF_LITE</code> was not defined during compilation.</dd> 
<dt><code>--static</code></dt> 
<dd>Compute a deeper dependency graph and use compiler/linker flags intended for static linking. This option is overridden by <code>--shared</code>.</dd> 
<dt><code>--uninstalled</code></dt> 
<dd>Exit with a non-zero result if the dependency resolver uses an ‘uninstalled’ module as part of its solution.</dd> 
<dt><code>--validate</code> <var>package ...</var></dt> 
<dd>Validate specific ‘.pc’ files for correctness. This option implies <code>--print-errors</code> and <code>--errors-to-stdout</code>.</dd> 
<dt><code>--variable</code>=<var>varname</var></dt> 
<dd>For the first <var>module</var> given on the command line, print the value of the variable with the name <var>varname</var> to standard output. Any subsequent arguments are silently ignored. This option implies <code>--maximum-traverse-depth</code>=1 and overrides and disables all <code>--cflags</code> and <code>--libs</code> flags.</dd> 
<dt><code>--verbose</code></dt> 
<dd>This option only has an effect if <code>--modversion</code> is also specified. It prints the name of the respective <var>module</var> and a colon before each version number.</dd> 
<dt><code>--version</code></dt> 
<dd>Print the version number of the <code>pkgconf</code> program to standard output and exit. Most other options and all command line arguments are ignored.</dd> 
<dt><code>--with-path</code>=<var>path</var></dt> 
<dd>Prepend the directory <var>path</var> to the module search path, giving it priority over all other directories including those from <code>PKG_CONFIG_PATH</code> and <code>PKG_CONFIG_LIBDIR</code>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>CPATH</code></dt> 
<dd>First supplementary colon-separated list of include paths filtered out in the same way as <code>PKG_CONFIG_SYSTEM_INCLUDE_PATH</code>.</dd> 
<dt><code>CPLUS_INCLUDE_PATH</code></dt> 
<dd>Third supplementary colon-separated list of include paths filtered out in the same way as <code>PKG_CONFIG_SYSTEM_INCLUDE_PATH</code>.</dd> 
<dt><code>C_INCLUDE_PATH</code></dt> 
<dd>Second supplementary colon-separated list of include paths filtered out in the same way as <code>PKG_CONFIG_SYSTEM_INCLUDE_PATH</code>.</dd> 
<dt><code>DESTDIR</code></dt> 
<dd>If set to the same value as <code>PKG_CONFIG_SYSROOT_DIR</code>, behave in the same way as if <code>PKG_CONFIG_FDO_SYSROOT_RULES</code> is set. If <code>PKG_CONFIG_SYSROOT_DIR</code> is not set or set to a different value, <code>DESTDIR</code> is ignored.</dd> 
<dt><code>LIBRARY_PATH</code></dt> 
<dd>Supplementary colon-separated list of library paths filtered out in the same way as <code>PKG_CONFIG_SYSTEM_LIBRARY_PATH</code>.</dd> 
<dt><code>OBJC_INCLUDE_PATH</code></dt> 
<dd>Fourth supplementary colon-separated list of include paths filtered out in the same way as <code>PKG_CONFIG_SYSTEM_INCLUDE_PATH</code>.</dd> 
<dt><code>PKG_CONFIG_ALLOW_SYSTEM_CFLAGS</code></dt> 
<dd>If set, this variable has the same effect as the <code>--keep-system-cflags</code> option.</dd> 
<dt><code>PKG_CONFIG_ALLOW_SYSTEM_LIBS</code></dt> 
<dd>If set, this variable has the same effect as the <code>--keep-system-libs</code> option.</dd> 
<dt><code>PKG_CONFIG_DEBUG_SPEW</code></dt> 
<dd>If set, override and disable the <code>--silence-errors</code> option.</dd> 
<dt><code>PKG_CONFIG_DISABLE_UNINSTALLED</code></dt> 
<dd>If set, enables the same behaviour as the <code>--no-uninstalled</code> flag.</dd> 
<dt><code>PKG_CONFIG_DONT_DEFINE_PREFIX</code></dt> 
<dd>If set, this variable has the same effect as the <code>--dont-define-prefix</code> option.</dd> 
<dt><code>PKG_CONFIG_DONT_RELOCATE_PATHS</code></dt> 
<dd>If set, disables the path relocation feature.</dd> 
<dt><code>PKG_CONFIG_FDO_SYSROOT_RULES</code></dt> 
<dd>If set, follow the sysroot prefixing rules that freedesktop.org pkg-config uses.</dd> 
<dt><code>PKG_CONFIG_IGNORE_CONFLICTS</code></dt> 
<dd>If set, ignore <code>Conflicts</code> rules in modules. Has the same effect as the <code>--ignore-conflicts</code> option.</dd> 
<dt><code>PKG_CONFIG_LIBDIR</code></dt> 
<dd>A colon-separated list of low-priority directories where <a href="/docs/linux/man/5-pc/">pc</a>(5) files are looked up. The module search path is constructed by appending this list to <code>PKG_CONFIG_PATH</code>, which enjoys higher priority. If <code>PKG_CONFIG_LIBDIR</code> is not defined, the default list compiled into the <code>pkgconf</code> program from the <code>PKG_DEFAULT_PATH</code> preprocessor macro is appended instead. If <code>PKG_CONFIG_LIBDIR</code> is defined but empty, nothing is appended.</dd> 
<dt><code>PKG_CONFIG_LOG</code></dt> 
<dd>If set, log information about selected modules to the file with the name stored in this variable. For more details, see the <code>--log-file</code> command line option, which overrides this variable.</dd> 
<dt><code>PKG_CONFIG_MAXIMUM_TRAVERSE_DEPTH</code></dt> 
<dd>Impose a limit on the allowed depth in the dependency graph. This variable overrides the <code>--maximum-traverse-depth</code> option, but is overridden by the other options mentioned there.</dd> 
<dt><code>PKG_CONFIG_MSVC_SYNTAX</code></dt> 
<dd>If set, use MSVC syntax for <code>--cflags</code>, <code>--env</code>, and <code>--libs</code> output. This variable has the same effect as the <code>--msvc-syntax</code> option. If the preprocessor macro <code>PKGCONF_LITE</code> was defined during compilation, this variable is ignored.</dd> 
<dt><code>PKG_CONFIG_PATH</code></dt> 
<dd>A colon-separated list of high-priority directories where <a href="/docs/linux/man/5-pc/">pc</a>(5) files are looked up. The module search path is constructed by prepending the directory specified with <code>--with-path</code>, if any, and unless <code>--env-only</code> is specified, by appending either <code>PKG_CONFIG_LIBDIR</code> or the compiled-in default directories with lower priority.</dd> 
<dt><code>PKG_CONFIG_PRELOADED_FILES</code></dt> 
<dd>Colon-separated list of <a href="/docs/linux/man/5-pc/">pc</a>(5) files which are loaded before any other pkg-config files. These packages are given highest priority over any other <a href="/docs/linux/man/5-pc/">pc</a>(5) files that would otherwise provide a given package.</dd> 
<dt><code>PKG_CONFIG_PURE_DEPGRAPH</code></dt> 
<dd>If set, enables the same behaviour as the <code>--pure</code> flag.</dd> 
<dt><code>PKG_CONFIG_RELOCATE_PATHS</code></dt> 
<dd>If set, this variable has the same effect as the <code>--define-prefix</code> option.</dd> 
<dt><code>PKG_CONFIG_SYSROOT_DIR</code></dt> 
<dd>If set, this variable defines a ‘sysroot’ directory, which will be prepended to every path variable beginning with the prefix variable in a given <a href="/docs/linux/man/5-pc/">pc</a>(5) file. Useful for cross compilation. The value of this environment variable is also copied into the global variable <var>pc_sysrootdir</var>.</dd> 
<dt><code>PKG_CONFIG_SYSTEM_INCLUDE_PATH</code></dt> 
<dd>Colon-separated list of include paths that are filtered out and not printed by the <code>--cflags</code> and <code>--cflags-only-I</code> options because they are considered system include paths. If not defined, the default list compiled into the <code>pkgconf</code> program from the <code>SYSTEM_INCLUDEDIR</code> preprocessor macro is used instead. This variable is a pkgconf-specific extension. Any directories listed in the environment variables <code>CPATH</code>, <code>C_INCLUDE_PATH</code>, <code>CPLUS_INCLUDE_PATH</code>, and <code>OBJC_INCLUDE_PATH</code> are also filtered out.</dd> 
<dt><code>PKG_CONFIG_SYSTEM_LIBRARY_PATH</code></dt> 
<dd>Colon-separated list of library paths that are filtered out and not printed by the <code>--libs</code> and <code>--libs-only-L</code> options because they are considered system library paths. If not defined, the default list compiled into the <code>pkgconf</code> program from the <code>SYSTEM_LIBDIR</code> preprocessor macro is used instead. This variable is a pkgconf-specific extension.</dd> 
<dt><code>PKG_CONFIG_TOP_BUILD_DIR</code></dt> 
<dd>The value of the <var>pc_top_builddir</var> global variable. If this environment variable is not defined, the string &quot;$(top_builddir)&quot; is used as the value of <var>pc_top_builddir</var>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>pkgconf</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Displaying the CFLAGS of a package:</p>
<p><code>$ pkgconf --cflags foo</code></p>
<p><code>-fPIC -I/usr/include/foo</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-pc/">pc</a>(5), <a href="/docs/linux/man/7-pkg-m4/">pkg.m4</a>(7)</p>
