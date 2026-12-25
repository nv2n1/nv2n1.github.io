---

title: "meson(1)"
name: "meson"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meson/"
description: "meson – a high productivity build system"
---

<p>meson – a high productivity build system</p> <h2>DESCRIPTION</h2>
<p>Meson is a build system designed to optimize programmer productivity. It aims to do this by providing simple, out-of-the-box support for modern software development tools and practices, such as unit tests, coverage reports, Valgrind, Ccache and the like.</p>
<p>The main Meson executable provides many subcommands to access all the functionality.</p>
 <h2>The setup command</h2>
<p>Using Meson is simple and follows the common two-phase process of most build systems. First you run Meson to configure your build:</p>
<p><b>meson setup [</b> <i>options</i> <b>] [</b> <i>build directory</i> <b>] [</b> <i>source directory</i> <b>]</b></p>
<p>Note that the build directory must be different from the source directory. Meson does not support building inside the source directory and attempting to do that leads to an error.</p>
<p>After a successful configuration step you can build the source by running the actual build command in the build directory. The default backend of Meson is Ninja, which can be invoked like this.</p>
<p><b>ninja [</b> <i>target</i> <b>]</b></p>
<p>You only need to run the Meson command once: when you first configure your build dir. After that you just run the build command. Meson will autodetect changes in your source tree and regenerate all files needed to build the project.</p>
<p>Meson includes many built-in options that can be used to tweak the configuration of a build directory; projects can also add their own options. To set values for the options, use the -D command line argument like this:</p>
<p><b>meson setup -Dopt1=value1 -Dopt2=value2</b> <i>rest of the command line...</i></p>
 <h3>options:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>print version number</dd> 
<dt><b>--help</b></dt> 
<dd>print command line help  </dd>
</dl> <h2>The configure command</h2>
<p><b>meson configure</b> provides a way to configure a Meson project from the command line. Its usage is simple:</p>
<p><b>meson configure [</b> <i>build directory</i> <b>] [</b> <i>options to set</i> <b>]</b></p>
<p>If build directory is omitted, the current directory is used instead.</p>
<p>If no parameters are set, <b>meson configure</b> will print the value of all build options to the console.</p>
<p>To set values, use the -D command line argument like this.</p>
<p><b>meson configure -Dopt1=value1 -Dopt2=value2</b></p>
 <h2>The dist command</h2>
<p><b>meson dist</b> generates a release archive.</p>
<p><b>meson dist [</b> <i>options</i> <b>]</b></p>
 <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>-C WD</b></dt> 
<dd>directory to cd into before running  </dd> 
<dt><b>--allow-dirty</b></dt> 
<dd>Allow even when repository contains uncommitted changes.  </dd> 
<dt><b>--formats FORMATS</b></dt> 
<dd>Comma separated list of archive types to create. Supports xztar (default), gztar, and zip.  </dd> 
<dt><b>--include-subprojects</b></dt> 
<dd>Include source code of subprojects that have been used for the build.  </dd> 
<dt><b>--no-tests</b></dt> 
<dd>Do not build and test generated packages.  </dd>
</dl> <h2>The install command</h2>
<p><b>meson install</b> installs the project.</p>
<p><b>meson install [</b> <i>options</i> <b>]</b></p>
 <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>-C WD</b></dt> 
<dd>directory to cd into before running  </dd> 
<dt><b>--no-rebuild</b></dt> 
<dd>Do not rebuild before installing.  </dd> 
<dt><b>--only-changed</b></dt> 
<dd>Only overwrite files that are older than the copied file.  </dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print every file that was installed.  </dd> 
<dt><b>--destdir DESTDIR</b></dt> 
<dd>Sets or overrides DESTDIR environment. (Since 0.57.0)  </dd> 
<dt><b>--dry-run, -n</b></dt> 
<dd>Doesn't actually install, but print logs. (Since 0.57.0)  </dd> 
<dt><b>--skip-subprojects [SKIP_SUBPROJECTS]</b></dt> 
<dd>Do not install files from given subprojects. (Since 0.58.0)  </dd> 
<dt><b>--tags TAGS</b></dt> 
<dd>Install only targets having one of the given tags. (Since 0.60.0)  </dd> 
<dt><b>--strip</b></dt> 
<dd>Strip targets even if strip option was not set during configure. (Since 0.62.0)  </dd>
</dl> <h2>The introspect command</h2>
<p>Meson introspect is a command designed to make it simple to integrate with other tools, such as IDEs. The output of this command is in JSON.</p>
<p><b>meson introspect [</b> <i>build directory</i> <b>] [</b> <i>option</i> <b>]</b></p>
<p>If build directory is omitted, the current directory is used instead.</p>
 <h3>options:</h3>
<dl> 
<dt><b>--targets</b></dt> 
<dd>print all top level targets (executables, libraries, etc)</dd> 
<dt><b>--target-files</b></dt> 
<dd>print the source files of the given target</dd> 
<dt><b>--buildsystem-files</b></dt> 
<dd>print all files that make up the build system (meson.build, meson.options, meson_options.txt etc)</dd> 
<dt><b>--tests</b></dt> 
<dd>print all unit tests</dd> 
<dt><b>--help</b></dt> 
<dd>print command line help  </dd>
</dl> <h2>The init command</h2>
<p><b>meson init</b> creates a new project</p>
<p><b>meson init [</b> <i>options</i> <b>] [</b> <i>sourcefile...</i> <b>]</b></p>
 <h3>positional arguments:</h3>
<dl> 
<dt>sourcefile...</dt> 
<dd>source files. default: all recognized files in current directory  </dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>-C WD</b></dt> 
<dd>directory to cd into before running  </dd> 
<dt><b>-n NAME, --name NAME</b></dt> 
<dd>project name. default: name of current directory  </dd> 
<dt><b>-e EXECUTABLE, --executable EXECUTABLE</b></dt> 
<dd>executable name. default: project name  </dd> 
<dt><b>-d DEPS, --deps DEPS</b></dt> 
<dd>dependencies, comma-separated  </dd> 
<dt><b>-l {c,cpp,cs,cuda,d,fortran,java,objc,objcpp,rust,vala}, --language {c,cpp,cs,cuda,d,fortran,java,objc,objcpp,rust,vala}</b></dt> 
<dd>project language. default: autodetected based on source files  </dd> 
<dt><b>-b, --build</b></dt> 
<dd>build after generation  </dd> 
<dt><b>--builddir BUILDDIR</b></dt> 
<dd>directory for build  </dd> 
<dt><b>-f, --force</b></dt> 
<dd>force overwrite of existing files and directories.  </dd> 
<dt><b>--type {executable,library}</b></dt> 
<dd>project type. default: executable based project  </dd> 
<dt><b>--version VERSION</b></dt> 
<dd>project version. default: 0.1  </dd>
</dl> <h2>The test command</h2>
<p><b>meson test</b> is a helper tool for running test suites of projects using Meson. The default way of running tests is to invoke the default build command:</p>
<p><b>ninja [</b> <i>test</i> <b>]</b></p>
<p><b>meson test</b> provides a richer set of tools for invoking tests.</p>
<p><b>meson test</b> automatically rebuilds the necessary targets to run tests when used with the Ninja backend. Upon build failure, <b>meson test</b> will return an exit code of 125. This return code tells <b>git bisect run</b> to skip the current commit. Thus bisecting using git can be done conveniently like this.</p>
<p><b>git bisect run meson test -C build_dir</b></p>
 <h3>options:</h3>
<dl> 
<dt><b>--repeat</b></dt> 
<dd>run tests as many times as specified</dd> 
<dt><b>--gdb</b></dt> 
<dd>run tests under gdb</dd> 
<dt><b>--list</b></dt> 
<dd>list all available tests</dd> 
<dt><b>--wrapper</b></dt> 
<dd>invoke all tests via the given wrapper (e.g. valgrind)</dd> 
<dt><b>-C</b></dt> 
<dd>Change into the given directory before running tests (must be root of build directory).</dd> 
<dt><b>--suite</b></dt> 
<dd>run tests in this suite</dd> 
<dt><b>--no-suite</b></dt> 
<dd>do not run tests in this suite</dd> 
<dt><b>--no-stdsplit</b></dt> 
<dd>do not split stderr and stdout in test logs</dd> 
<dt><b>--benchmark</b></dt> 
<dd>run benchmarks instead of tests</dd> 
<dt><b>--logbase</b></dt> 
<dd>base of file name to use for writing test logs</dd> 
<dt><b>--num-processes</b></dt> 
<dd>how many parallel processes to use to run tests</dd> 
<dt><b>--verbose</b></dt> 
<dd>do not redirect stdout and stderr</dd> 
<dt><b>-t</b></dt> 
<dd>a multiplier to use for test timeout values (usually something like 100 for Valgrind)</dd> 
<dt><b>--setup</b></dt> 
<dd>use the specified test setup <b>--slice SLICE/NUM_SLICES</b> Split tests into NUM_SLICES slices and execute slice number SLICE. (Since 1.8.0)  </dd>
</dl> <h2>The wrap command</h2>
<p>Wraptool is a helper utility to manage source dependencies using the online wrapdb service.</p>
<p><b>meson wrap &lt;</b> <i>command</i> <b>&gt; [</b> <i>options</i> <b>]</b></p>
<p>You should run this command in the top level source directory of your project.</p>
 <h3>Commands:</h3>
<dl> 
<dt><b>list</b></dt> 
<dd>list all available projects</dd> 
<dt><b>search</b></dt> 
<dd>search projects by name</dd> 
<dt><b>install</b></dt> 
<dd>install a project with the given name</dd> 
<dt><b>update</b></dt> 
<dd>update the specified project to latest available version</dd> 
<dt><b>info</b></dt> 
<dd>show available versions of the specified project</dd> 
<dt><b>status</b></dt> 
<dd>show installed and available versions of currently used subprojects  </dd>
</dl> <h2>The subprojects command</h2>
<p><b>meson subprojects</b> is used to manage subprojects.</p>
<p><b>meson subprojects [</b> <i>options</i> <b>] [</b> <i>command</i> <b>]</b></p>
 <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd>
</dl> <h3>commands:</h3>
<dl> 
<dt><b>update</b></dt> 
<dd>Update all subprojects from wrap files  </dd> 
<dt><b>checkout</b></dt> 
<dd>Checkout a branch (git only)  </dd> 
<dt><b>download</b></dt> 
<dd>Ensure subprojects are fetched, even if not in use. Already downloaded subprojects are not modified. This can be used to pre-fetch all subprojects and avoid downloads during configure.  </dd> 
<dt><b>foreach</b></dt> 
<dd>Execute a command in each subproject directory.  </dd> 
<dt><b>purge</b></dt> 
<dd>Remove all wrap-based subproject artifacts  </dd> 
<dt><b>packagefiles</b></dt> 
<dd>Manage the packagefiles overlay  </dd>
</dl> <h2>The rewrite command</h2>
<p><b>meson rewrite</b> modifies the project definition.</p>
<p><b>meson rewrite [</b> <i>options</i> <b>] [</b> <i>command</i> <b>]</b></p>
 <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>-s SRCDIR, --sourcedir SRCDIR</b></dt> 
<dd>Path to source directory.  </dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Enable verbose output  </dd> 
<dt><b>-S, --skip-errors</b></dt> 
<dd>Skip errors instead of aborting  </dd>
</dl> <h3>commands:</h3>
<dl> 
<dt><b>target (tgt)</b></dt> 
<dd>Modify a target  </dd> 
<dt><b>kwargs</b></dt> 
<dd>Modify keyword arguments  </dd> 
<dt><b>default-options (def)</b></dt> 
<dd>Modify the project default options  </dd> 
<dt><b>command (cmd)</b></dt> 
<dd>Execute a JSON array of commands  </dd>
</dl> <h2>The compile command</h2>
<p><b>meson compile</b> builds the project.</p>
<p><b>meson compile [</b> <i>options</i> <b>] [</b> <i>TARGET...</i> <b>]</b></p>
 <h3>positional arguments:</h3>
<dl> 
<dt><b>TARGET</b></dt> 
<dd>Targets to build. Target has the following format: [PATH_TO_TARGET/]TARGET_NAME.TARGET_SUFFIX[:TARGET_TYPE].  </dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>--clean</b></dt> 
<dd>Clean the build directory.  </dd> 
<dt><b>-C WD</b></dt> 
<dd>directory to cd into before running  </dd> 
<dt><b>-j JOBS, --jobs JOBS</b></dt> 
<dd>The number of worker jobs to run (if supported). If the value is less than 1 the build program will guess.  </dd> 
<dt><b>-l LOAD_AVERAGE, --load-average LOAD_AVERAGE</b></dt> 
<dd>The system load average to try to maintain (if supported).  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Show more verbose output.  </dd> 
<dt><b>--ninja-args NINJA_ARGS</b></dt> 
<dd>Arguments to pass to `ninja` (applied only on `ninja` backend).  </dd> 
<dt><b>--vs-args VS_ARGS</b></dt> 
<dd>Arguments to pass to `msbuild` (applied only on `vs` backend).  </dd> 
<dt><b>--xcode-args XCODE_ARGS</b></dt> 
<dd>Arguments to pass to `xcodebuild` (applied only on `xcode` backend).  </dd>
</dl> <h2>The devenv command</h2>
<p><b>meson devenv</b> runs commands in the developer environment.</p>
<p><b>meson devenv [</b> <i>options</i> <b>] [</b> <i>command</i> <b>]</b></p>
 <h3>positional arguments:</h3>
<dl> 
<dt><b>command</b></dt> 
<dd>Command to run in developer environment (default: interactive shell)  </dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>-C BUILDDIR</b></dt> 
<dd>Path to build directory  </dd> 
<dt><b>--workdir WORKDIR, -w WORKDIR</b></dt> 
<dd>Directory to cd into before running (default: builddir, Since 1.0.0)  </dd> 
<dt><b>--dump [DUMP]</b></dt> 
<dd>Only print required environment (Since 0.62.0) Takes an optional file path (Since 1.1.0)  </dd> 
<dt><b>--dump-format {sh,export,vscode}</b></dt> 
<dd>Format used with --dump (Since 1.1.0)  </dd>
</dl> <h2>The env2mfile command</h2>
<p><b>meson env2mfile</b> converts the current environment to a cross or native file.</p>
<p><b>meson env2mfile [</b> <i>options</i> <b>]</b></p>
 <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>--debarch DEBARCH</b></dt> 
<dd>The dpkg architecture to generate.  </dd> 
<dt><b>--gccsuffix GCCSUFFIX</b></dt> 
<dd>A particular gcc version suffix if necessary.  </dd> 
<dt><b>-o OUTFILE</b></dt> 
<dd>The output file.  </dd> 
<dt><b>--cross</b></dt> 
<dd>Generate a cross compilation file.  </dd> 
<dt><b>--native</b></dt> 
<dd>Generate a native compilation file.  </dd> 
<dt><b>--system SYSTEM</b></dt> 
<dd>Define system for cross compilation.  </dd> 
<dt><b>--subsystem SUBSYSTEM</b></dt> 
<dd>Define subsystem for cross compilation.  </dd> 
<dt><b>--kernel KERNEL</b></dt> 
<dd>Define kernel for cross compilation.  </dd> 
<dt><b>--cpu CPU</b></dt> 
<dd>Define cpu for cross compilation.  </dd> 
<dt><b>--cpu-family CPU_FAMILY</b></dt> 
<dd>Define cpu family for cross compilation.  </dd> 
<dt><b>--endian {big,little}</b></dt> 
<dd>Define endianness for cross compilation.  </dd>
</dl> <h2>The format command</h2>
<p><b>meson format</b> formats a meson source file.</p>
<p><b>meson format [</b> <i>options</i> <b>] [</b> <i>sources...</i> <b>]</b></p>
 <h3>positional arguments:</h3>
<dl> 
<dt><b>sources...</b></dt> 
<dd>meson source files  </dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>-q, --check-only</b></dt> 
<dd>exit with 1 if files would be modified by meson format  </dd> 
<dt><b>-i, --inplace</b></dt> 
<dd>format files in-place  </dd> 
<dt><b>-r, --recursive</b></dt> 
<dd>recurse subdirs (requires --check-only or --inplace option)  </dd> 
<dt><b>-c meson.format, --configuration meson.format</b></dt> 
<dd>read configuration from meson.format  </dd> 
<dt><b>-e, --editor-config</b></dt> 
<dd>try to read configuration from .editorconfig  </dd> 
<dt><b>-o OUTPUT, --output OUTPUT</b></dt> 
<dd>output file (implies having exactly one input)  </dd>
</dl> <h2>When no command is specified</h2>
<p>If you run Meson without a subcommand, it will assume you meant <b>meson setup</b>. However, this syntax is deprecated, and Meson will print a warning message if it is used. You should always use <b>meson setup</b> explicitly, instead of relying on the default.</p>
 <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful.</dd> 
<dt><b>1</b></dt> 
<dd>Usage error, or an error parsing or executing meson.build.</dd> 
<dt><b>2</b></dt> 
<dd>Internal error.</dd> 
<dt><b>125</b></dt> 
<dd><b>meson test</b> could not rebuild the required targets.</dd>
</dl> <h2>SEE ALSO</h2>
<p>https://mesonbuild.com/</p>
<p>https://wrapdb.mesonbuild.com/</p>
