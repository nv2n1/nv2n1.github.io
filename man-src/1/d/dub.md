---
title: "dub(1)"
name: "dub"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub/"
description: "dub – Package and build management system for D"
---

<p>dub – Package and build management system for D</p> <h2>SYNOPSIS</h2>
<pre><code>dub [--version] [COMMAND] [OPTIONS...] -- [APPLICATION ARGUMENTS...]</code></pre><h2>DESCRIPTION</h2>
<p>Manages the DUB project in the current directory. DUB can serve as a build system and a package manager, automatically keeping track of project's dependencies - both downloading them and linking them into the application.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>init</b></dt> 
<dd>Initializes an empty package of the specified type in the given directory. By default, the current working directory is used. <p>Custom templates can be defined by packages by providing a sub-package called &quot;init-exec&quot;. No default source files are added in this case. The &quot;init-exec&quot; sub-package is compiled and executed inside the destination folder after the base project directory has been created. Free arguments &quot;dub init -t custom -- free args&quot; are passed into the &quot;init-exec&quot; sub-package as app arguments.</p> </dd> 
<dt><b>run</b></dt> 
<dd>Builds and runs a package (uses the main package in the current working directory by default)</dd> 
<dt><b>build</b></dt> 
<dd>Builds a package (uses the main package in the current working directory by default)</dd> 
<dt><b>test</b></dt> 
<dd>Builds the package and executes all contained unit tests. <p>If no explicit configuration is given, an existing &quot;unittest&quot; configuration will be preferred for testing. If none exists, the first library type configuration will be used, and if that doesn't exist either, the first executable configuration is chosen.</p> <p>When a custom main file (--main-file) is specified, only library configurations can be used. Otherwise, depending on the type of the selected configuration, either an existing main file will be used (and needs to be properly adjusted to just run the unit tests for 'version(unittest)'), or DUB will generate one for library type configurations.</p> <p>Finally, if the package contains a dependency to the &quot;tested&quot; package, the automatically generated main file will use it to run the unit tests.</p> </dd> 
<dt><b>lint</b></dt> 
<dd>Builds the package and executes D-Scanner linter tests.</dd> 
<dt><b>generate</b></dt> 
<dd>Generates project files using one of the supported generators: <p>visuald - VisualD project files sublimetext - SublimeText project file cmake - CMake build scripts build - Builds the package directly</p> <p>An optional package name can be given to generate a different package than the root/CWD package.</p> </dd> 
<dt><b>describe</b></dt> 
<dd>Prints a JSON build description for the root package an all of their dependencies in a format similar to a JSON package description file. This is useful mostly for IDEs. <p>All usual options that are also used for build/run/generate apply.</p> <p>When --data=VALUE is supplied, specific build settings for a project will be printed instead (by default, formatted for the current compiler).</p> <p>The --data=VALUE option can be specified multiple times to retrieve several pieces of information at once. A comma-separated list is also acceptable (ex: --data=dflags,libs). The data will be output in the same order requested on the command line.</p> <p>The accepted values for --data=VALUE are:</p> <p>main-source-file, dflags, lflags, libs, linker-files, source-files, versions, debug-versions, import-paths, string-import-paths, import-files, options</p> <p>The following are also accepted by --data if --data-list is used:</p> <p>target-type, target-path, target-name, working-directory, copy-files, string-import-files, pre-generate-commands, post-generate-commands, pre-build-commands, post-build-commands, pre-run-commands, post-run-commands, requirements</p> </dd> 
<dt><b>clean</b></dt> 
<dd>This command removes any cached build files of the given package(s). The final target file, as well as any copyFiles are currently not removed. Without arguments, the package in the current working directory will be cleaned.</dd> 
<dt><b>dustmite</b></dt> 
<dd>This command uses the Dustmite utility to isolate the cause of build errors in a DUB project. <p>It will create a copy of all involved packages and run dustmite on this copy, leaving a reduced test case.</p> <p>Determining the desired error condition is done by checking the compiler/linker status code, as well as their output (stdout and stderr combined). If --program-status or --program-regex is given and the generated binary is an executable, it will be executed and its output will also be incorporated into the final decision.</p> </dd> 
<dt><b>fetch</b></dt> 
<dd>When run with one or more arguments, regardless of the location it is run in, it will fetch the packages matching the argument(s). Examples: $ dub fetch vibe-d $ dub fetch vibe-d@v0.9.0 --cache=local --recursive <p>When run in a project with no arguments, it will fetch all dependencies for that project. If the project doesn't have set dependencies (no 'dub.selections.json'), it will also perform dependency resolution. Example: $ cd myProject &amp;&amp; dub fetch</p> <p>Note that the 'build', 'run', and any other command that need packages will automatically perform fetch, hence it is not generally necessary to run this command before any other.</p> </dd> 
<dt><b>add</b></dt> 
<dd>Adds &lt;packages&gt; as dependencies. <p>Running &quot;dub add &lt;package&gt;&quot; is the same as adding &lt;package&gt; to the &quot;dependencies&quot; section in dub.json/dub.sdl. If no version is specified for one of the packages, dub will query the registry for the latest version.</p> </dd> 
<dt><b>remove</b></dt> 
<dd>Removes a package that is cached on the local system.</dd> 
<dt><b>upgrade</b></dt> 
<dd>Upgrades all dependencies of the package by querying the package registry(ies) for new versions. <p>This will update the versions stored in the selections file (dub.selections.json) accordingly.</p> <p>If one or more package names are specified, only those dependencies will be upgraded. Otherwise all direct and indirect dependencies of the root package will get upgraded.</p> </dd> 
<dt><b>add-path</b></dt> 
<dd>Adds a default package search path. All direct sub folders of this path will be searched for package descriptions and will be made available as packages. Using this command has the equivalent effect as calling 'dub add-local' on each of the sub folders manually. <p>Any packages registered using add-path will be preferred over packages downloaded from the package registry when searching for dependencies during a build operation.</p> <p>The version of the packages will be determined by one of the following: <br/> - For GIT working copies, the last tag (git describe) is used to determine the version <br/> - If the package contains a &quot;version&quot; field in the package description, this is used <br/> - If neither of those apply, &quot;~master&quot; is assumed</p> </dd> 
<dt><b>remove-path</b></dt> 
<dd>Removes a package search path previously added with add-path.</dd> 
<dt><b>add-local</b></dt> 
<dd>Adds a local package directory to be used during dependency resolution. This command is useful for registering local packages, such as GIT working copies, that are either not available in the package registry, or are supposed to be overwritten. <p>The version of the package is either determined automatically (see the &quot;add-path&quot; command, or can be explicitly overwritten by passing a version on the command line.</p> <p>See 'dub add-path -h' for a way to register multiple local packages at once.</p> </dd> 
<dt><b>remove-local</b></dt> 
<dd>Removes a local package directory</dd> 
<dt><b>list</b></dt> 
<dd>Prints a list of all or selected local packages. This includes all cached packages (user or system wide), all packages in the package search paths (&quot;dub add-path&quot;) and all manually registered packages (&quot;dub add-local&quot;). If a package (and optionally a version spec) is specified, only matching packages are shown.</dd> 
<dt><b>search</b></dt> 
<dd>Search all specified providers for matching packages.</dd> 
<dt><b>add-override</b></dt> 
<dd>This command is deprecated. Use path based dependency, custom cache path, or edit `dub.selections.json` to achieve the same results.</dd> 
<dt><b>remove-override</b></dt> 
<dd>This command is deprecated. Use path based dependency, custom cache path, or edit `dub.selections.json` to achieve the same results.</dd> 
<dt><b>list-overrides</b></dt> 
<dd>This command is deprecated. Use path based dependency, custom cache path, or edit `dub.selections.json` to achieve the same results.</dd> 
<dt><b>clean-caches</b></dt> 
<dd>This command removes any cached metadata like the list of available packages and their latest version.</dd> 
<dt><b>convert</b></dt> 
<dd>This command will convert between JSON and SDLang formatted package recipe files. <p>Warning: Beware that any formatting and comments within the package recipe will get lost in the conversion process.</p> </dd>
</dl> <h2>COMMON OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display general or command specific help</p>
<p><b>--root</b>=<i>VALUE</i></p>
<p>Path to operate in instead of the current working dir</p>
<p><b>--recipe</b>=<i>VALUE</i></p>
<p>Loads a custom recipe path instead of dub.json/dub.sdl</p>
<p><b>--registry</b>=<i>VALUE</i></p>
<p>Search the given registry URL first when resolving dependencies. Can be specified multiple times. Available registry types:
<br/> DUB: URL to DUB registry (default)
<br/> Maven: URL to Maven repository + group id containing dub packages as artifacts. E.g. mvn+http://localhost:8040/maven/libs-release/dubpackages</p>
<p><b>--skip-registry</b>=<i>VALUE</i></p>
<p>Sets a mode for skipping the search on certain package registry types:
<br/> none: Search all configured or default registries (default)
<br/> standard: Don't search the main registry (e.g. https://code.dlang.org/)
<br/> configured: Skip all default and user configured registries
<br/> all: Only search registries specified with --registry</p>
<p><b>--annotate</b></p>
<p>Do not perform any action, just print what would be done</p>
<p><b>--bare</b></p>
<p>Read only packages contained in the current directory</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print diagnostic output</p>
<p><b>--vverbose</b></p>
<p>Print debug output</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Only print warnings and errors</p>
<p><b>--verror</b></p>
<p>Only print errors</p>
<p><b>--vquiet</b></p>
<p>Print no messages</p>
<p><b>--color</b>=<i>VALUE</i></p>
<p>Configure colored output. Accepted values:
<br/> auto: Colored output on console/terminal,
<br/> unless NO_COLOR is set and non-empty (default)
<br/> always: Force colors enabled
<br/> never: Force colors disabled</p>
<p><b>--cache</b>=<i>VALUE</i></p>
<p>Puts any fetched packages in the specified location [local|system|user].</p> <h2>FILES</h2>
<p><i>dub.sdl</i>, <i>dub.json</i></p> <h2>AUTHOR</h2>
<p>Copyright (c) 1999-2018 by The D Language Foundation</p> <h2>ONLINE DOCUMENTATION</h2>
<p>http://code.dlang.org/docs/commandline</p> <h2>SEE ALSO</h2>
<p><b>dmd</b>(1), <b>rdmd</b>(1), <b>dub-init</b>(1), <b>dub-run</b>(1), <b>dub-build</b>(1), <b>dub-test</b>(1), <b>dub-lint</b>(1), <b>dub-generate</b>(1), <b>dub-describe</b>(1), <b>dub-clean</b>(1), <b>dub-dustmite</b>(1), <b>dub-fetch</b>(1), <b>dub-add</b>(1), <b>dub-remove</b>(1), <b>dub-upgrade</b>(1), <b>dub-add-path</b>(1), <b>dub-remove-path</b>(1), <b>dub-add-local</b>(1), <b>dub-remove-local</b>(1), <b>dub-list</b>(1), <b>dub-search</b>(1), <b>dub-add-override</b>(1), <b>dub-remove-override</b>(1), <b>dub-list-overrides</b>(1), <b>dub-clean-caches</b>(1), <b>dub-convert</b>(1)</p>
