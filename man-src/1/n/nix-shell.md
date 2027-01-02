---
title: "nix-shell(1)"
name: "nix-shell"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix-shell/"
description: "nix-shell – start an interactive shell based on a Nix expression"
---

<p>nix-shell - start an interactive shell based on a Nix expression</p> <h2>Synopsis</h2>
<pre><code>nix-shell [--arg name value] [--argstr name value] [{--attr | -A} attrPath] [--command cmd] [--run cmd] [--exclude regexp] [--pure] [--keep name] {{--packages | -p} {packages | expressions} … | [path]}</code></pre><h2>Disambiguation</h2>
<p>This man page describes the command nix-shell, which is distinct from nix shell. For documentation on the latter, run nix shell --help or see man nix3-env-shell.</p> <h2>Description</h2>
<p>The command nix-shell will build the dependencies of the specified derivation, but not the derivation itself. It will then start an interactive shell in which all environment variables defined by the derivation <i>path</i> have been set to their corresponding values, and the script $stdenv/setup has been sourced. This is useful for reproducing the environment of a derivation for development.</p>
<p>If <i>path</i> is not given, nix-shell defaults to shell.nix if it exists, and default.nix otherwise.</p>
<p>If <i>path</i> starts with http:// or https://, it is interpreted as the URL of a tarball that will be downloaded and unpacked to a temporary location. The tarball must include a single top-level directory containing at least a file named default.nix.</p>
<p>If the derivation defines the variable shellHook, it will be run after $stdenv/setup has been sourced. Since this hook is not executed by regular Nix builds, it allows you to perform initialisation specific to nix-shell. For example, the derivation attribute</p>

<pre>shellHook =
  ''
    echo &quot;Hello shell&quot;
    export SOME_API_TOKEN=&quot;$(cat ~/.config/some-app/api-token)&quot;
  '';
</pre>
<p>will cause nix-shell to print Hello shell and set the SOME_API_TOKEN environment variable to a user-configured value.</p> <h2>Options</h2>
<p>All options not listed here are passed to nix-store --realise, except for --arg and --attr / -A which are passed to nix-instantiate.</p>
<dl> 
<dt>•</dt> 
<dd>--command <i>cmd</i></dd>
<dd>In the environment of the derivation, run the shell command <i>cmd</i>. This command is executed in an interactive shell. (Use --run to use a non-interactive shell instead.) However, a call to exit is implicitly added to the command, so the shell will exit after running the command. To prevent this, add return at the end; e.g. --command &quot;echo Hello; return&quot; will print Hello and then drop you into the interactive shell. This can be useful for doing any additional initialisation.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--run <i>cmd</i></dd>
<dd>Like --command, but executes the command in a non-interactive shell. This means (among other things) that if you hit Ctrl-C while the command is running, the shell exits.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--exclude <i>regexp</i></dd>
<dd>Do not build any dependencies whose store path matches the regular expression <i>regexp</i>. This option may be specified multiple times.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--pure</dd>
<dd>If this flag is specified, the environment is almost entirely cleared before the interactive shell is started, so you get an environment that more closely corresponds to the “real” Nix build. A few variables, in particular HOME, USER and DISPLAY, are retained. Note that the shell used to run commands is obtained from <b></b>NIX_BUILD_SHELL / &lt;nixpkgs&gt; from NIX_PATH, and therefore not affected by --pure.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--packages / -p <i>packages</i>…</dd>
<dd>Set up an environment in which the specified packages are present. The command line arguments are interpreted as attribute names inside the Nix Packages collection. Thus, nix-shell --packages libjpeg openjdk will start a shell in which the packages denoted by the attribute names libjpeg and openjdk are present.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>-i <i>interpreter</i></dd>
<dd>The chained script interpreter to be invoked by nix-shell. Only applicable in #!-scripts (described below).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--keep <i>name</i></dd>
<dd>When a --pure shell is started, keep the listed environment variables.</dd></dl> <h2>Common Options</h2>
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
<dd>By default, output written by builders to standard output and standard error is echoed to the Nix command’s standard error. This option suppresses this behaviour. Note that the builder’s standard output and error are always written to a log file in prefix/nix/var/log/nix.</dd></dl>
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
<dd><b></b>NIX_BUILD_SHELL</dd>
<dd>Shell used to start the interactive environment. Defaults to the bash from bashInteractive found in &lt;nixpkgs&gt;, falling back to the bash found in PATH if not found.</dd><dd><b>Note</b></dd> 
 
<dd>The shell obtained using this method may not necessarily be the same as any shells requested in <i>path</i>.</dd>
<dd>**Example</dd> 
 
<dd>Despite --pure, this invocation will not result in a fully reproducible shell environment:</dd></dl>

<pre>#!/usr/bin/env -S nix-shell --pure
let
  pkgs = import (fetchTarball &quot;https://github.com/NixOS/nixpkgs/archive/854fdc68881791812eddd33b2fed94b954979a8e.tar.gz&quot;) {};
in
pkgs.mkShell {
  buildInputs = pkgs.bashInteractive;
}
</pre> <h2>Common Environment Variables</h2>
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
<dd>This variable should be set to daemon if you want to use the Nix daemon to execute Nix operations. This is necessary in <b>multi-user</b> <b>Nix installations</b>. If the Nix daemon’s Unix socket is at some non-standard path, this variable should be set to unix://path/to/socket. Otherwise, it should be left unset.</dd></dl>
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
<p>To build the dependencies of the package Pan, and start an interactive shell in which to build it:</p>

<pre>$ nix-shell '&lt;nixpkgs&gt;' --attr pan
[nix-shell]$ eval ${unpackPhase:-unpackPhase}
[nix-shell]$ cd $sourceRoot
[nix-shell]$ eval ${patchPhase:-patchPhase}
[nix-shell]$ eval ${configurePhase:-configurePhase}
[nix-shell]$ eval ${buildPhase:-buildPhase}
[nix-shell]$ ./pan/gui/pan
</pre>
<p>The reason we use form eval ${configurePhase:-configurePhase} here is because those packages that override these phases do so by exporting the overridden values in the environment variable of the same name. Here bash is being told to either evaluate the contents of ‘configurePhase’, if it exists as a variable, otherwise evaluate the configurePhase function.</p>
<p>To clear the environment first, and do some additional automatic initialisation of the interactive shell:</p>

<pre>$ nix-shell '&lt;nixpkgs&gt;' --attr pan --pure \
    --command 'export NIX_DEBUG=1; export NIX_CORES=8; return'
</pre>
<p>Nix expressions can also be given on the command line using the -E and -p flags. For instance, the following starts a shell containing the packages sqlite and libX11:</p>

<pre>$ nix-shell --expr 'with import &lt;nixpkgs&gt; { }; runCommand &quot;dummy&quot; { buildInputs = [ sqlite xorg.libX11 ]; } &quot;&quot;'
</pre>
<p>A shorter way to do the same is:</p>

<pre>$ nix-shell --packages sqlite xorg.libX11
[nix-shell]$ echo $NIX_LDFLAGS
… -L/nix/store/j1zg5v…-sqlite-3.8.0.2/lib -L/nix/store/0gmcz9…-libX11-1.6.1/lib …
</pre>
<p>Note that -p accepts multiple full nix expressions that are valid in the buildInputs = [ ... ] shown above, not only package names. So the following is also legal:</p>

<pre>$ nix-shell --packages sqlite 'git.override { withManual = false; }'
</pre>
<p>The -p flag looks up Nixpkgs in the Nix search path. You can override it by passing -I or setting NIX_PATH. For example, the following gives you a shell containing the Pan package from a specific revision of Nixpkgs:</p>

<pre>$ nix-shell --packages pan -I nixpkgs=https://github.com/NixOS/nixpkgs/archive/8a3eea054838b55aca962c3fbde9c83c102b8bf2.tar.gz
[nix-shell:~]$ pan --version
Pan 0.139
</pre> <h2>Use as a #!-interpreter</h2>
<p>You can use nix-shell as a script interpreter to allow scripts written in arbitrary languages to obtain their own dependencies via Nix. This is done by starting the script with the following lines:</p>

<pre>#! /usr/bin/env nix-shell
#! nix-shell -i real-interpreter --packages packages
</pre>
<p>where <i>real-interpreter</i> is the “real” script interpreter that will be invoked by nix-shell after it has obtained the dependencies and initialised the environment, and <i>packages</i> are the attribute names of the dependencies in Nixpkgs.</p>
<p>The lines starting with #! nix-shell specify nix-shell options (see above). Note that you cannot write #! /usr/bin/env nix-shell -i ... because many operating systems only allow one argument in #! lines.</p>
<p>For example, here is a Python script that depends on Python and the prettytable package:</p>

<pre>#! /usr/bin/env nix-shell
#! nix-shell -i python3 --packages python3 python3Packages.prettytable
import prettytable
# Print a simple table.
t = prettytable.PrettyTable([&quot;N&quot;, &quot;N^2&quot;])
for n in range(1, 10): t.add_row([n, n * n])
print(t)
</pre>
<p>Similarly, the following is a Perl script that specifies that it requires Perl and the HTML::TokeParser::Simple, LWP and LWP::Protocol::Https packages:</p>

<pre>#! /usr/bin/env nix-shell
#! nix-shell -i perl 
#! nix-shell --packages perl 
#! nix-shell --packages perlPackages.HTMLTokeParserSimple 
#! nix-shell --packages perlPackages.LWP
#! nix-shell --packages perlPackages.LWPProtocolHttps
use HTML::TokeParser::Simple;
# Fetch nixos.org and print all hrefs.
my $p = HTML::TokeParser::Simple-&gt;new(url =&gt; 'https://nixos.org/');
while (my $token = $p-&gt;get_tag(&quot;a&quot;)) {
    my $href = $token-&gt;get_attr(&quot;href&quot;);
    print &quot;$href\n&quot; if $href;
}
</pre>
<p>Sometimes you need to pass a simple Nix expression to customize a package like Terraform:</p>

<pre>#! /usr/bin/env nix-shell
#! nix-shell -i bash --packages 'terraform.withPlugins (plugins: [ plugins.openstack ])'
terraform apply
</pre> <p><b>Note</b></p>
<p>You must use single or double quotes (', &quot;) when passing a simple Nix expression in a nix-shell shebang.</p> <p>Finally, using the merging of multiple nix-shell shebangs the following Haskell script uses a specific branch of Nixpkgs/NixOS (the 20.03 stable branch):</p>

<pre>#! /usr/bin/env nix-shell
#! nix-shell -i runghc --packages 'haskellPackages.ghcWithPackages (ps: [ps.download-curl ps.tagsoup])'
#! nix-shell -I nixpkgs=https://github.com/NixOS/nixpkgs/archive/nixos-20.03.tar.gz
import Network.Curl.Download
import Text.HTML.TagSoup
import Data.Either
import Data.ByteString.Char8 (unpack)
-- Fetch nixos.org and print all hrefs.
main = do
  resp &lt;- openURI &quot;https://nixos.org/&quot;
  let tags = filter (isTagOpenName &quot;a&quot;) $ parseTags $ unpack $ fromRight undefined resp
  let tags' = map (fromAttrib &quot;href&quot;) tags
  mapM_ putStrLn $ filter (/= &quot;&quot;) tags'
</pre>
<p>If you want to be even more precise, you can specify a specific revision of Nixpkgs:</p>

<pre>#! nix-shell -I nixpkgs=https://github.com/NixOS/nixpkgs/archive/0672315759b3e15e2121365f067c1c8c56bb4722.tar.gz
</pre>
<p>The examples above all used -p to get dependencies from Nixpkgs. You can also use a Nix expression to build your own dependencies. For example, the Python example could have been written as:</p>

<pre>#! /usr/bin/env nix-shell
#! nix-shell deps.nix -i python
</pre>
<p>where the file deps.nix in the same directory as the #!-script contains:</p>

<pre>with import &lt;nixpkgs&gt; {};
runCommand &quot;dummy&quot; { buildInputs = [ python3 python3Packages.prettytable ]; } &quot;&quot;
</pre>
<p>The script’s file name is passed as the first argument to the interpreter specified by the -i flag.</p>
<p>Aside from the very first line, which is a directive to the operating system, the additional #! nix-shell lines do not need to be at the beginning of the file. This allows wrapping them in block comments for languages where # does not start a comment, such as ECMAScript, Erlang, PHP, or Ruby.</p>
