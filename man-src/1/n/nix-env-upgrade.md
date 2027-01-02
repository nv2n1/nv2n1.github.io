---
title: "nix-env-upgrade(1)"
name: "nix-env-upgrade"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix-env-upgrade/"
description: "nix-env --upgrade – upgrade packages in user environment"
---

<p>nix-env --upgrade - upgrade packages in user environment</p> <h2>Synopsis</h2>
<pre><code>nix-env {--upgrade | -u} args [--lt | --leq | --eq | --always] [{--prebuilt-only | -b}] [{--attr | -A}] [--from-expression] [-E] [--from-profile path] [--preserve-installed | -P]</code></pre><h2>Description</h2>
<p>The upgrade operation creates a new user environment, based on the current generation of the active profile, in which all store paths are replaced for which there are newer versions in the set of paths described by <i>args</i>. Paths for which there are no newer versions are left untouched; this is not an error. It is also not an error if an element of <i>args</i> matches no installed derivations.</p>
<p>For a description of how <i>args</i> is mapped to a set of store paths, see <b></b>--install. If <i>args</i> describes multiple store paths with the same symbolic name, only the one with the highest version is installed.</p> <h2>Flags</h2>
<dl> 
<dt>•</dt> 
<dd>--lt</dd>
<dd>Only upgrade a derivation to newer versions. This is the default.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--leq</dd>
<dd>In addition to upgrading to newer versions, also “upgrade” to derivations that have the same version. Version are not a unique identification of a derivation, so there may be many derivations that have the same version. This flag may be useful to force “synchronisation” between the installed and available derivations.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--eq</dd>
<dd><i>Only</i> “upgrade” to derivations that have the same version. This may not seem very useful, but it actually is, e.g., when there is a new release of Nixpkgs and you want to replace installed applications with the same versions built against newer dependencies (to reduce the number of dependencies floating around on your system).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--always</dd>
<dd>In addition to upgrading to newer versions, also “upgrade” to derivations that have the same or a lower version. I.e., derivations may actually be downgraded depending on what is available in the active Nix expression.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--prebuilt-only / -b</dd>
<dd>Use only derivations for which a substitute is registered, i.e., there is a pre-built binary available that can be downloaded in lieu of building the derivation. Thus, no packages will be built from source.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--preserve-installed / -P</dd>
<dd>Do not remove derivations with a name matching one of the derivations being installed. Usually, trying to have two versions of the same package installed in the same generation of a profile will lead to an error in building the generation, due to file name clashes between the two versions. However, this is not the case for all packages.</dd></dl> <h2>Options</h2>
<p>The following options are allowed for all nix-env operations, but may not always have an effect.</p>
<dl> 
<dt>•</dt> 
<dd>--file / -f <i>path</i></dd>
<dd>Specifies the Nix expression (designated below as the <i>active Nix</i> <i>expression</i>) used by the --install, --upgrade, and --query --available operations to obtain derivations. The default is ~/.nix-defexpr.</dd> 
 
<dd>If the argument starts with http:// or https://, it is interpreted as the URL of a tarball that will be downloaded and unpacked to a temporary location. The tarball must include a single top-level directory containing at least a file named default.nix.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--profile / -p <i>path</i></dd>
<dd>Specifies the profile to be used by those operations that operate on a profile (designated below as the <i>active profile</i>). A profile is a sequence of user environments called <i>generations</i>, one of which is the <i>current generation</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--dry-run</dd>
<dd>For the --install, --upgrade, --uninstall, --switch-generation, --delete-generations and --rollback operations, this flag will cause nix-env to print what <i>would</i> be done if this flag had not been specified, without actually doing it.</dd> 
 
<dd>--dry-run also prints out which paths will be <b>substituted</b> (i.e., downloaded) and which paths will be built from source (because no substitute is available).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--system-filter <i>system</i></dd>
<dd>By default, operations such as --query --available show derivations matching any platform. This option allows you to use derivations for the specified platform <i>system</i>.</dd></dl> <h2>Common Options</h2>
<p>Most Nix commands accept the following command-line options:</p>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Prints out a summary of the command syntax and exits.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Prints out the Nix version number on standard output and exits.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increases the level of verbosity of diagnostic messages printed on standard error. For each Nix operation, the information printed on standard output is well-defined; any diagnostic information is printed on standard error, never on standard output.</dd> 
 
<dd>This option may be specified repeatedly. Currently, the following verbosity levels exist:</dd></dl> <dl> 
<dt>•</dt> 
<dd>0 “Errors only”</dd>
<dd>Only print messages explaining why the Nix invocation failed.</dd></dl> <dl> 
<dt>•</dt> 
<dd>1 “Informational”</dd>
<dd>Print <i>useful</i> messages about what Nix is doing. This is the default.</dd></dl> <dl> 
<dt>•</dt> 
<dd>2 “Talkative”</dd>
<dd>Print more informational messages.</dd></dl> <dl> 
<dt>•</dt> 
<dd>3 “Chatty”</dd>
<dd>Print even more informational messages.</dd></dl> <dl> 
<dt>•</dt> 
<dd>4 “Debug”</dd>
<dd>Print debug information.</dd></dl> <dl> 
<dt>•</dt> 
<dd>5 “Vomit”</dd>
<dd>Print vast amounts of debug information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decreases the level of verbosity of diagnostic messages printed on standard error. This is the inverse option to -v / --verbose.</dd> 
 
<dd>This option may be specified repeatedly. See the previous verbosity levels list.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>This option can be used to change the output of the log format, with <i>format</i> being one of:</dd></dl> <dl> 
<dt>•</dt> 
<dd>raw</dd>
<dd>This is the raw format, as outputted by nix-build.</dd></dl> <dl> 
<dt>•</dt> 
<dd>internal-json</dd>
<dd>Outputs the logs in a structured manner.</dd><dd><b>Warning</b></dd> 
 
<dd>While the schema itself is relatively stable, the format of the error-messages (namely of the msg-field) can change between releases.</dd></dl>  <dl> 
<dt>•</dt> 
<dd>bar</dd>
<dd>Only display a progress bar during the builds.</dd></dl> <dl> 
<dt>•</dt> 
<dd>bar-with-logs</dd>
<dd>Display the raw logs, with the progress bar at the bottom.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-build-output / -Q</dd>
<dd>By default, output written by builders to standard output and standard error is echoed to the Nix command's standard error. This option suppresses this behaviour. Note that the builder's standard output and error are always written to a log file in prefix/nix/var/log/nix.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--max-jobs / -j <i>number</i></dd>
<dd>Sets the maximum number of build jobs that Nix will perform in parallel to the specified number. Specify auto to use the number of CPUs in the system. The default is specified by the max-jobs configuration setting, which itself defaults to 1. A higher value is useful on SMP systems or to exploit I/O latency.</dd> 
 
<dd>Setting it to 0 disallows building on the local machine, which is useful when you want builds to happen only on remote builders.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--cores</dd>
<dd>Sets the value of the NIX_BUILD_CORES environment variable in the invocation of builders. Builders can use this variable at their discretion to control the maximum amount of parallelism. For instance, in Nixpkgs, if the derivation attribute enableParallelBuilding is set to true, the builder passes the -jN flag to GNU Make. It defaults to the value of the cores configuration setting, if set, or 1 otherwise. The value 0 means that the builder should use all available CPU cores in the system.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--max-silent-time</dd>
<dd>Sets the maximum number of seconds that a builder can go without producing any data on standard output or standard error. The default is specified by the max-silent-time configuration setting. 0 means no time-out.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--timeout</dd>
<dd>Sets the maximum number of seconds that a builder can run. The default is specified by the timeout configuration setting. 0 means no timeout.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--keep-going / -k</dd>
<dd>Keep going in case of failed builds, to the greatest extent possible. That is, if building an input of some derivation fails, Nix will still build the other inputs, but not the derivation itself. Without this option, Nix stops if any build fails (except for builds of substitutes), possibly killing builds in progress (in case of parallel or distributed builds).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--keep-failed / -K</dd>
<dd>Specifies that in case of a build failure, the temporary directory (usually in /tmp) in which the build takes place should not be deleted. The path of the build directory is printed as an informational message.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--fallback</dd>
<dd>Whenever Nix attempts to build a derivation for which substitutes are known for each output path, but realising the output paths through the substitutes fails, fall back on building the derivation.</dd> 
 
<dd>The most common scenario in which this is useful is when we have registered substitutes in order to perform binary distribution from, say, a network repository. If the repository is down, the realisation of the derivation will fail. When this option is specified, Nix will build the derivation instead. Thus, installation from binaries falls back on installation from source. This option is not the default since it is generally not desirable for a transient failure in obtaining the substitutes to lead to a full build from source (with the related consumption of resources).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--readonly-mode</dd>
<dd>When this option is used, no attempt is made to open the Nix database. Most Nix operations do need database access, so those operations will fail.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg <i>name</i> <i>value</i></dd>
<dd>This option is accepted by nix-env, nix-instantiate, nix-shell and nix-build. When evaluating Nix expressions, the expression evaluator will automatically try to call functions that it encounters. It can automatically call functions for which every argument has a <b>default value</b> (e.g., { argName ? defaultValue }: ...).</dd> 
 
<dd>With --arg, you can also call functions that have arguments without a default value (or override a default value). That is, if the evaluator encounters a function with an argument named <i>name</i>, it will call it with value <i>value</i>.</dd> 
 
<dd>For instance, the top-level default.nix in Nixpkgs is actually a function:</dd></dl>

<pre>{ # The system (e.g., `i686-linux') for which to build the packages.
system ? builtins.currentSystem
...
}: ...
</pre>
<dl> 
 
<dd>So if you call this Nix expression (e.g., when you do nix-env --install --attr pkgname), the function will be called automatically using the value <b></b>builtins.currentSystem for the system argument. You can override this using --arg, e.g., nix-env --install --attr pkgname --arg system \&quot;i686-freebsd\&quot;. (Note that since the argument is a Nix string literal, you have to escape the quotes.)</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-file <i>name</i> <i>path</i></dd>
<dd>Pass the contents of file <i>path</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-stdin <i>name</i></dd>
<dd>Pass the contents of stdin as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--argstr <i>name</i> <i>value</i></dd>
<dd>This option is like --arg, only the value is not a Nix expression but a string. So instead of --arg system \&quot;i686-linux\&quot; (the outer quotes are to keep the shell happy) you can say --argstr system i686-linux.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--attr / -A <i>attrPath</i></dd>
<dd>Select an attribute from the top-level Nix expression being evaluated. (nix-env, nix-instantiate, nix-build and nix-shell only.) The <i>attribute path</i> <i>attrPath</i> is a sequence of attribute names separated by dots. For instance, given a top-level Nix expression <i>e</i>, the attribute path xorg.xorgserver would cause the expression e.xorg.xorgserver to be used. See <b></b>nix-env --install for some concrete examples.</dd> 
 
<dd>In addition to attribute names, you can also specify array indices. For instance, the attribute path foo.3.bar selects the bar attribute of the fourth element of the array in the foo attribute of the top-level expression.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--eval-store <i>store-url</i></dd>
<dd>The <b>URL to the Nix store</b> to use for evaluation, i.e. where to store derivations (.drv files) and inputs referenced by them.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--expr / -E</dd>
<dd>Interpret the command line arguments as a list of Nix expressions to be parsed and evaluated, rather than as a list of file names of Nix expressions. (nix-instantiate, nix-build and nix-shell only.)</dd> 
 
<dd>For nix-shell, this option is commonly used to give you a shell in which you can build the packages returned by the expression. If you want to get a shell which contain the <i>built</i> packages ready for use, give your expression to the nix-shell --packages convenience flag instead.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>-I / --include <i>path</i></dd>
<dd>Add an entry to the list of search paths used to resolve <b>lookup paths</b>. This option may be given multiple times.</dd> 
 
<dd>Paths added through -I take precedence over the <b></b>nix-path configuration setting and the <b></b>NIX_PATH environment variable.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--impure</dd>
<dd>Allow access to mutable paths and repositories.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration option <i>name</i> to <i>value</i>. This overrides settings in the Nix configuration file (see nix.conf5).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--repair</dd>
<dd>Fix corrupted or missing store paths by redownloading or rebuilding them. Note that this is slow because it requires computing a cryptographic hash of the contents of every path in the closure of the build. Also note the warning under nix-store --repair-path.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p> <h2>Environment variables</h2>
<dl> 
<dt>•</dt> 
<dd>NIX_PROFILE</dd>
<dd>Location of the Nix profile. Defaults to the target of the symlink ~/.nix-profile, if it exists, or /nix/var/nix/profiles/default otherwise.</dd></dl> <h2>Common Environment Variables</h2>
<p>Most Nix commands interpret the following environment variables:</p>
<dl> 
<dt>•</dt> 
<dd><b></b>IN_NIX_SHELL</dd>
<dd>Indicator that tells if the current environment was set up by nix-shell. It can have the values pure or impure.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_PATH</dd>
<dd>A colon-separated list of search path entries used to resolve <b>lookup paths</b>.</dd> 
 
<dd>This environment variable overrides the value of the <b></b>nix-path configuration setting.</dd> 
 
<dd>It can be extended using the <b></b>-I option.</dd><dd><b>Example</b></dd></dl>

<pre>$ export NIX_PATH=`/home/eelco/Dev:nixos-config=/etc/nixos
</pre> <dl> 
 
<dd>If NIX_PATH is set to an empty string, resolving search paths will always fail.</dd>
<dd><b>Example</b></dd></dl>

<pre>$ NIX_PATH= nix-instantiate --eval '&lt;nixpkgs&gt;'
error: file 'nixpkgs' was not found in the Nix search path (add it using $NIX_PATH or -I)
</pre> <dl> 
<dt>•</dt> 
<dd><b></b>NIX_IGNORE_SYMLINK_STORE</dd>
<dd>Normally, the Nix store directory (typically /nix/store) is not allowed to contain any symlink components. This is to prevent “impure” builds. Builders sometimes “canonicalise” paths by resolving all symlink components. Thus, builds on different machines (with /nix/store resolving to different locations) could yield different results. This is generally not a problem, except when builds are deployed to machines where /nix/store resolves differently. If you are sure that you’re not going to do that, you can set NIX_IGNORE_SYMLINK_STORE to 1.</dd> 
 
<dd>Note that if you’re symlinking the Nix store so that you can put it on another file system than the root file system, on Linux you’re better off using bind mount points, e.g.,</dd></dl>

<pre>$ mkdir /nix
$ mount -o bind /mnt/otherdisk/nix /nix
</pre>
<dl> 
 
<dd>Consult the mount 8 manual page for details.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_STORE_DIR</dd>
<dd>Overrides the location of the Nix store (default prefix/store).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_LOG_DIR</dd>
<dd>Overrides the location of the Nix log directory (default prefix/var/log/nix).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_STATE_DIR</dd>
<dd>Overrides the location of the Nix state directory (default prefix/var/nix).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_CONF_DIR</dd>
<dd>Overrides the location of the system Nix configuration directory (default sysconfdir/nix, i.e. /etc/nix on most systems).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_CONFIG</dd>
<dd>Applies settings from Nix configuration from the environment. The content is treated as if it was read from a Nix configuration file. Settings are separated by the newline character.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_USER_CONF_FILES</dd>
<dd>Overrides the location of the Nix user configuration files to load from.</dd> 
 
<dd>The default are the locations according to the <b>XDG Base Directory Specification</b>. See the <b>XDG Base Directories</b> sub-section for details.</dd> 
 
<dd>The variable is treated as a list separated by the : token.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>TMPDIR</dd>
<dd>Use the specified directory to store temporary files. In particular, this includes temporary build directories; these can take up substantial amounts of disk space. The default is /tmp.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_REMOTE</dd>
<dd>This variable should be set to daemon if you want to use the Nix daemon to execute Nix operations. This is necessary in <b>multi-user</b> <b>Nix installations</b>. If the Nix daemon's Unix socket is at some non-standard path, this variable should be set to unix://path/to/socket. Otherwise, it should be left unset.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_SHOW_STATS</dd>
<dd>If set to 1, Nix will print some evaluation statistics, such as the number of values allocated.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_COUNT_CALLS</dd>
<dd>If set to 1, Nix will print how often functions were called during Nix expression evaluation. This is useful for profiling your Nix expressions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>GC_INITIAL_HEAP_SIZE</dd>
<dd>If Nix has been configured to use the Boehm garbage collector, this variable sets the initial size of the heap in bytes. It defaults to 384 MiB. Setting it to a low value reduces memory consumption, but will increase runtime due to the overhead of garbage collection.</dd></dl> <h3>XDG Base Directories</h3>
<p>Nix follows the <b>XDG Base Directory Specification</b>.</p>
<p>For backwards compatibility, Nix commands will follow the standard only when <b></b>use-xdg-base-directories is enabled. <b>New Nix commands</b> (experimental) conform to the standard by default.</p>
<p>The following environment variables are used to determine locations of various state and configuration files:</p>
<ul> <li>[XDG_CONFIG_HOME]{#env-XDG<i>CONFIG</i>HOME} (default ~/.config)  </li> <li>[XDG_STATE_HOME]{#env-XDG<i>STATE</i>HOME} (default ~/.local/state)  </li> <li>[XDG_CACHE_HOME]{#env-XDG<i>CACHE</i>HOME} (default ~/.cache)</li>
</ul>
<p>In addition, setting the following environment variables overrides the XDG base directories:</p>
<ul> <li>[NIX_CONFIG_HOME]{#env-NIX<i>CONFIG</i>HOME} (default $XDG_CONFIG_HOME/nix)  </li> <li>[NIX_STATE_HOME]{#env-NIX<i>STATE</i>HOME} (default $XDG_STATE_HOME/nix)  </li> <li>[NIX_CACHE_HOME]{#env-NIX<i>CACHE</i>HOME} (default $XDG_CACHE_HOME/nix)</li>
</ul>
<p>When <b></b>use-xdg-base-directories is enabled, the configuration directory is:</p>
<dl> 
<dt>1.</dt> 
<dd>$NIX_CONFIG_HOME, if it is defined  </dd> 
<dt>2.</dt> 
<dd>Otherwise, $XDG_CONFIG_HOME/nix, if XDG_CONFIG_HOME is defined  </dd> 
<dt>3.</dt> 
<dd>Otherwise, ~/.config/nix.</dd>
</dl>
<p>Likewise for the state and cache directories.</p> <h2>Examples</h2>
<pre>$ nix-env --upgrade --attr nixpkgs.gcc
upgrading `gcc-3.3.1' to `gcc-3.4'
</pre>
<p>When there are no updates available, nothing will happen:</p>

<pre>$ nix-env --upgrade --attr nixpkgs.pan
</pre>
<p>Using -A is preferred when possible, as it is faster and unambiguous but it is also possible to upgrade to a specific version by matching the derivation name:</p>

<pre>$ nix-env --upgrade gcc-3.3.2 --always
upgrading `gcc-3.4' to `gcc-3.3.2'
</pre>
<p>To try to upgrade everything (matching packages based on the part of the derivation name without version):</p>

<pre>$ nix-env --upgrade
upgrading `hello-2.1.2' to `hello-2.1.3'
upgrading `mozilla-1.2' to `mozilla-1.4'
</pre> <h2>Versions</h2>
<p>The upgrade operation determines whether a derivation y is an upgrade of a derivation x by looking at their respective name attributes. The names (e.g., gcc-3.3.1 are split into two parts: the package name (gcc), and the version (3.3.1). The version part starts after the first dash not followed by a letter. y is considered an upgrade of x if their package names match, and the version of y is higher than that of x.</p>
<p>The versions are compared by splitting them into contiguous components of numbers and letters. E.g., 3.3.1pre5 is split into [3, 3, 1, &quot;pre&quot;, 5]. These lists are then compared lexicographically (from left to right). Corresponding components a and b are compared as follows. If they are both numbers, integer comparison is used. If a is an empty string and b is a number, a is considered less than b. The special string component pre (for <i>pre-release</i>) is considered to be less than other components. String components are considered less than number components. Otherwise, they are compared lexicographically (i.e., using case-sensitive string comparison).</p>
<p>This is illustrated by the following examples:</p>

<pre>1.0 &lt; 2.3
2.1 &lt; 2.3
2.3 = 2.3
2.5 &gt; 2.3
3.1 &gt; 2.3
2.3.1 &gt; 2.3
2.3.1 &gt; 2.3a
2.3pre1 &lt; 2.3
2.3pre3 &lt; 2.3pre12
2.3a &lt; 2.3c
2.3pre1 &lt; 2.3c
2.3pre1 &lt; 2.3q
</pre>
