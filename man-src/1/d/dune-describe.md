---
title: "dune-describe(1)"
name: "dune-describe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-describe/"
description: "dune-describe – Describe the workspace."
---

<p>dune-describe – Describe the workspace.</p> <h2>SYNOPSIS</h2>
<pre><code>dune describe [COMMAND] …</code></pre><h2>DESCRIPTION</h2>
<p>Describe what is in the current workspace in either human or machine readable form. By default, this command output a human readable description of the current workspace. This output is aimed at human and is not suitable for machine processing. In particular, it is not versioned. If you want to interpret the output of this command from a program, you must use the <b>--format</b> option to specify a machine readable format as well as the <b>--lang</b> option to get a stable output.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>aliases</b> [<i>OPTION</i>]… [<i>DIR</i>]…</dt> 
<dd>Print aliases in a given directory. Works similarly to ls.</dd> 
<dt><b>contexts</b> [<i>OPTION</i>]…</dt> 
<dd>List the build contexts available in the workspace.</dd> 
<dt><b>depexts</b> [<i>OPTION</i>]…</dt> 
<dd>Print the list of all the available depexts</dd> 
<dt><b>env</b> [<i>OPTION</i>]… [<i>PATH</i>]</dt> 
<dd>Print the environment of a directory.</dd> 
<dt><b>external-lib-deps</b> [<i>OPTION</i>]…</dt> 
<dd>Print out external libraries needed to build the project. It's an approximated set of libraries.</dd> 
<dt><b>installed-libraries</b> [<i>OPTION</i>]…</dt> 
<dd>Print out libraries installed on the system.</dd> 
<dt><b>location</b> [<i>OPTION</i>]… <i>PROG</i></dt> 
<dd>Print the path to the executable using the same resolution logic as [dune exec].</dd> 
<dt><b>opam-files</b> [<i>OPTION</i>]…</dt> 
<dd>Print information about the opam files that have been discovered.</dd> 
<dt><b>package-entries</b> [<i>OPTION</i>]…</dt> 
<dd>prints information about the entries per package.</dd> 
<dt><b>pkg</b> <i>COMMAND</i> …</dt> 
<dd>Subcommands related to package management</dd> 
<dt><b>pp</b> [<i>OPTION</i>]… <i>FILE</i></dt> 
<dd>Build a given FILE and print the preprocessed output.</dd> 
<dt><b>rules</b> [<i>OPTION</i>]… [<i>TARGET</i>]…</dt> 
<dd>Dump rules.</dd> 
<dt><b>targets</b> [<i>OPTION</i>]… [<i>DIR</i>]…</dt> 
<dd>Print targets in a given directory. Works similarly to ls.</dd> 
<dt><b>tests</b> [<i>OPTION</i>]…</dt> 
<dd>Print out the tests defined in the project. The output format of this command is experimental and is subject to change without warning</dd> 
<dt><b>workspace</b> [<i>OPTION</i>]… [<i>DIRS</i>]…</dt> 
<dd>Print a description of the workspace's structure. If some directories DIRS are provided, then only those directories of the workspace are considered.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>DIRS</i></dt> 
<dd>prints a description of the workspace's structure. If some directories DIRS are provided, then only those directories of the workspace are considered.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--action-stderr-on-success</b>=<i>VAL</i></dt> 
<dd>Same as <b>--action-stdout-on-success</b> but for standard error instead of standard output. A good default for large mono-repositories is <b>--action-stdout-on-success=swallow --action-stderr-on-success=must-be-empty</b>. This ensures that a successful build has a &quot;clean&quot; empty output.</dd> 
<dt><b>--action-stdout-on-success</b>=<i>VAL</i></dt> 
<dd>Specify how to deal with the standard output of actions when they succeed. Possible values are: <b>print</b> to just print it to Dune's output, <b>swallow</b> to completely ignore it and <b>must-be-empty</b> to enforce that the action printed nothing. With <b>must-be-empty</b>, Dune will consider that the action failed if it printed something to its standard output. The default is <b>print</b>.</dd> 
<dt><b>--build-info</b></dt> 
<dd>Show build information.</dd> 
<dt><b>--context</b>=<i>CONTEXT</i> (absent=<b>default</b>)</dt> 
<dd>Build context to use.</dd> 
<dt><b>--display-separate-messages</b></dt> 
<dd>Separate error messages with a blank line.</dd> 
<dt><b>--error-reporting</b>=<i>VAL</i> (absent=<b>deterministic</b>)</dt> 
<dd>Controls when the build errors are reported. <b>early</b> reports errors as soon as they are discovered. <b>deterministic</b> reports errors at the end of the build in a deterministic order. <b>twice</b> reports each error twice: once as soon as the error is discovered and then again at the end of the build, in a deterministic order.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force actions associated to aliases to be re-executed even if their dependencies haven't changed.</dd> 
<dt><b>--file-watcher</b>=<i>VAL</i> (absent=<b>automatic</b>)</dt> 
<dd>Mechanism to detect changes in the source. Automatic to make dune run an external program to detect changes. Manual to notify dune that files have changed manually.</dd> 
<dt><b>--format</b>=<i>FORMAT</i> (absent=<b>sexp</b>)</dt> 
<dd><i>FORMAT</i> must be either <b>sexp</b> or <b>csexp</b></dd> 
<dt><b>--lang</b>=<i>VERSION</i> (absent=<b>0.1</b>)</dt> 
<dd>Behave the same as this version of Dune.</dd> 
<dt><b>--no-recursive</b></dt> 
<dd>Do not traverse subdirectories. Only consider the provided directories, or the workspace root when none are given.</dd> 
<dt><b>--passive-watch-mode</b></dt> 
<dd>Similar to [--watch], but only start a build when instructed externally by an RPC.</dd> 
<dt><b>--sandbox</b>=<i>VAL</i> (absent <b>DUNE_SANDBOX</b> env)</dt> 
<dd>Set sandboxing mode. Some actions require a certain sandboxing mode, so they will ignore this setting. The allowed values are: none, symlink, copy, hardlink.</dd> 
<dt><b>--sanitize-for-tests</b></dt> 
<dd>Sanitize the absolute paths in workspace items, and the associated UIDs, so that the output is reproducible.</dd> 
<dt><b>--stop-on-first-error</b></dt> 
<dd>Stop the build as soon as an error is encountered.</dd> 
<dt><b>-w</b>, <b>--watch</b></dt> 
<dd>Instead of terminating build after completion, wait continuously for file changes.</dd> 
<dt><b>--wait-for-filesystem-clock</b></dt> 
<dd>Dune digest file contents for better incrementally. These digests are themselves cached. In some cases, Dune needs to drop some digest cache entries in order for things to be reliable. This option makes Dune wait for the file system clock to advance so that it doesn't need to drop anything. You should probably not care about this option; it is mostly useful for Dune developers to make Dune tests of the digest cache more reproducible.</dd> 
<dt><b>--with-deps</b></dt> 
<dd>Whether the dependencies between modules should be printed.</dd> 
<dt><b>--with-pps</b></dt> 
<dd>Whether the dependencies towards ppx-rewriters (that are called at compile time) should be taken into account.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--always-show-command-line</b></dt> 
<dd>Always show the full command lines of programs executed by dune.</dd> 
<dt><b>--auto-promote</b></dt> 
<dd>Automatically promote files. This is similar to running <b>dune promote</b> after the build.</dd> 
<dt><b>--build-dir</b>=<i>FILE</i> (absent <b>DUNE_BUILD_DIR</b> env)</dt> 
<dd>Specified build directory. _build if unspecified</dd> 
<dt><b>--cache</b>=<i>VAL</i> (absent <b>DUNE_CACHE</b> env)</dt> 
<dd>Enable or disable Dune cache (one of <b>disabled</b>, <b>enabled-except-user-rules</b> or <b>enabled</b>). Default is `enabled-except-user-rules'.</dd> 
<dt><b>--cache-check-probability</b>=<i>VAL</i> (absent <b>DUNE_CACHE_CHECK_PROBABILITY</b> env)</dt> 
<dd>Check build reproducibility by re-executing randomly chosen rules and comparing their results with those stored in Dune cache. Note: by increasing the probability of such checks you slow down the build. The default probability is zero, i.e. no rules are checked.</dd> 
<dt><b>--cache-storage-mode</b>=<i>VAL</i> (absent <b>DUNE_CACHE_STORAGE_MODE</b> env)</dt> 
<dd>Dune cache storage mode (one of <b>auto</b>, <b>hardlink</b> or <b>copy</b>). Default is `hardlink'.</dd> 
<dt><b>--config-file</b>=<i>FILE</i></dt> 
<dd>Load this configuration file instead of the default one.</dd> 
<dt><b>--debug-backtraces</b></dt> 
<dd>Always print exception backtraces.</dd> 
<dt><b>--debug-dependency-path</b></dt> 
<dd>In case of error, print the dependency path from the targets on the command line to the rule that failed.</dd> 
<dt><b>--debug-package-logs</b> (absent <b>DUNE_DEBUG_PACKAGE_LOGS</b> env)</dt> 
<dd>Always print the standard logs when building packages</dd> 
<dt><b>--default-target</b>=<i>TARGET</i> (absent=<b>@@default</b>)</dt> 
<dd>Set the default target that is used when none is specified to <b>dune build</b>.</dd> 
<dt><b>--diff-command</b>=<i>VAL</i> (absent <b>DUNE_DIFF_COMMAND</b> env)</dt> 
<dd>Shell command to use to diff files. Use - to disable printing the diff.</dd> 
<dt><b>--disable-promotion</b> (absent <b>DUNE_DISABLE_PROMOTION</b> env)</dt> 
<dd>Disable all promotion rules</dd> 
<dt><b>--display</b>=<i>MODE</i></dt> 
<dd>Control the display mode of Dune. See <b>dune-config(5)</b> for more details. Valid values for this option are progress, verbose, short, quiet or tui.</dd> 
<dt><b>--dump-gc-stats</b>=<i>FILE</i></dt> 
<dd>Dump the garbage collector stats to a file after the build is complete.</dd> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--ignore-promoted-rules</b></dt> 
<dd>Ignore rules with (mode promote), except ones with (only ...). The variable %{ignoring_promoted_rules} in dune files reflects whether this option was passed or not.</dd> 
<dt><b>--instrument-with</b>=<i>BACKENDS</i> (absent <b>DUNE_INSTRUMENT_WITH</b> env)</dt> 
<dd>Enable instrumentation by <b>BACKENDS</b>. <b>BACKENDS</b> is a comma-separated list of library names, each one of which must declare an instrumentation backend.</dd> 
<dt><b>-j</b> <i>JOBS</i> (absent <b>DUNE_JOBS</b> env)</dt> 
<dd>Run no more than <i>JOBS</i> commands simultaneously. <i>JOBS</i> must be a positive integer or <b>auto</b> to auto-detect the number of cores (the default).</dd> 
<dt><b>--no-buffer</b></dt> 
<dd>Do not buffer the output of commands executed by dune. By default dune buffers the output of subcommands, in order to prevent interleaving when multiple commands are executed in parallel. However, this can be an issue when debugging long running tests. With <b>--no-buffer</b>, commands have direct access to the terminal. Note that as a result their output won't be captured in the log file. You should use this option in conjunction with <b>-j 1</b>, to avoid interleaving. Additionally you should use <b>--verbose</b> as well, to make sure that commands are printed before they are being executed.</dd> 
<dt><b>--no-config</b></dt> 
<dd>Do not load the configuration file</dd> 
<dt><b>--no-print-directory</b></dt> 
<dd>Suppress &quot;Entering directory&quot; messages.</dd> 
<dt><b>--only-packages</b>=<i>PACKAGES</i></dt> 
<dd>Ignore stanzas referring to a package that is not in <b>PACKAGES</b>. <b>PACKAGES</b> is a comma-separated list of package names. Note that this has the same effect as deleting the relevant stanzas from dune files. It is mostly meant for releases. During development, it is likely that what you want instead is to build a particular <b>&lt;package&gt;.install</b> target.</dd> 
<dt><b>-p</b> <i>PACKAGES</i>, <b>--for-release-of-packages</b>=<i>PACKAGES</i> (required)</dt> 
<dd>Shorthand for <b>--release --pkg=disabled --only-packages PACKAGE</b>. You must use this option in your <i>&lt;package&gt;.opam</i> files, in order to build only what's necessary when your project contains multiple packages as well as getting reproducible builds.</dd> 
<dt><b>--pkg</b>=<i>VAL</i></dt> 
<dd>Enable or disable package management. The default behaviour depends on whether a lock directory exists.</dd> 
<dt><b>--profile</b>=<i>VAL</i> (absent <b>DUNE_PROFILE</b> env)</dt> 
<dd>Select the build profile, for instance <b>dev</b> or <b>release</b>. The default is <b>dev</b>.</dd> 
<dt><b>--promote-install-files</b>[=<i>VAL</i>] (default=<b>true</b>)</dt> 
<dd>Promote any generated &lt;package&gt;.install files to the source tree.</dd> 
<dt><b>--release</b></dt> 
<dd>Put <b>dune</b> into a reproducible <i>release</i> mode. Shorthand for <b>--root . --ignore-promoted-rules --no-config --profile release --always-show-command-line --promote-install-files --require-dune-project-file --default-target @install</b>. You should use this option for release builds. For instance, you must use this option in your <i>&lt;package&gt;.opam</i> files. Except if you already use <b>-p</b>, as <b>-p</b> implies this option.</dd> 
<dt><b>--require-dune-project-file</b>[=<i>VAL</i>] (default=<b>true</b>)</dt> 
<dd>Fail if a dune-project file is missing.</dd> 
<dt><b>--root</b>=<i>DIR</i> (absent <b>DUNE_ROOT</b> env)</dt> 
<dd>Use this directory as workspace root instead of guessing it. Note that this option doesn't change the interpretation of targets given on the command line. It is only intended for scripts.</dd> 
<dt><b>--store-orig-source-dir</b> (absent <b>DUNE_STORE_ORIG_SOURCE_DIR</b> env)</dt> 
<dd>Store original source location in dune-package metadata.</dd> 
<dt><b>--target-exec</b>=<i>TOOLCHAIN=CMD</i> (absent <b>DUNE_TARGET_EXEC</b> env)</dt> 
<dd>Wrapper command for running target binaries when cross-compiling. Format: TOOLCHAIN=CMD (e.g., 'windows=wine').</dd> 
<dt><b>--terminal-persistence</b>=<i>MODE</i></dt> 
<dd>Change how the log of build results are displayed to the console between rebuilds while in <b>--watch</b> mode. Supported modes: <b>preserve</b>, <b>clear-on-rebuild</b>, <b>clear-on-rebuild-and-flush-history</b>.</dd> 
<dt><b>--trace-file</b>=<i>FILE</i></dt> 
<dd>Output trace data in catapult format (compatible with chrome://tracing).</dd> 
<dt><b>--verbose</b></dt> 
<dd>Same as <b>--display verbose</b></dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>--watch-exclusions</b>=<i>REGEX</i></dt> 
<dd>Adds a POSIX regular expression that will exclude matching directories from <b>`dune build --watch`</b>. The option <b>--watch-exclusions</b> can be repeated to add multiple exclusions. Semicolons can be also used as a separator. If no exclusions are provided, then a standard set of exclusions is used; however, if <i>one or more</i> <b>--watch-exclusions</b> are used, <b>none</b> of the standard exclusions are used. The standard exclusions are: ^_opam /_opam ^_esy /_esy ^\.#.* /\.#.* ~$ ^#[^#]*#$ /#[^#]*#$ ^4913$ /4913$ /.git /.hg :/windows</dd> 
<dt><b>--workspace</b>=<i>FILE</i> (absent <b>DUNE_WORKSPACE</b> env)</dt> 
<dd>Use this specific workspace file instead of looking it up.</dd> 
<dt><b>-x</b> <i>VAL</i> (absent <b>DUNE_CROSS_TARGET</b> env)</dt> 
<dd>Cross-compile using this toolchain.</dd>
</dl> <h2>MORE HELP</h2>
<p>Use `<b>dune</b> <i>COMMAND</i> --help' for help on a single command.</p> <h2>EXIT STATUS</h2>
<p><b>dune describe</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>These environment variables affect the execution of <b>describe</b>:</p>
<dl> 
<dt><b>DUNE_BUILD_DIR</b></dt> 
<dd>Specified build directory. _build if unspecified</dd> 
<dt><b>DUNE_CACHE</b></dt> 
<dd>Enable or disable Dune cache (one of <b>disabled</b>, <b>enabled-except-user-rules</b> or <b>enabled</b>). Default is `enabled-except-user-rules'.</dd> 
<dt><b>DUNE_CACHE_CHECK_PROBABILITY</b></dt> 
<dd>Check build reproducibility by re-executing randomly chosen rules and comparing their results with those stored in Dune cache. Note: by increasing the probability of such checks you slow down the build. The default probability is zero, i.e. no rules are checked.</dd> 
<dt><b>DUNE_CACHE_STORAGE_MODE</b></dt> 
<dd>Dune cache storage mode (one of <b>auto</b>, <b>hardlink</b> or <b>copy</b>). Default is `hardlink'.</dd> 
<dt><b>DUNE_CROSS_TARGET</b></dt> 
<dd>Cross-compile using this toolchain.</dd> 
<dt><b>DUNE_DEBUG_PACKAGE_LOGS</b></dt> 
<dd>Always print the standard logs when building packages</dd> 
<dt><b>DUNE_DIFF_COMMAND</b></dt> 
<dd>Shell command to use to diff files. Use - to disable printing the diff.</dd> 
<dt><b>DUNE_DISABLE_PROMOTION</b></dt> 
<dd>Disable all promotion rules</dd> 
<dt><b>DUNE_INSTRUMENT_WITH</b></dt> 
<dd>Enable instrumentation by <b>BACKENDS</b>. <b>BACKENDS</b> is a comma-separated list of library names, each one of which must declare an instrumentation backend.</dd> 
<dt><b>DUNE_JOBS</b></dt> 
<dd>Run no more than <i>JOBS</i> commands simultaneously. <i>JOBS</i> must be a positive integer or <b>auto</b> to auto-detect the number of cores (the default).</dd> 
<dt><b>DUNE_PROFILE</b></dt> 
<dd>Build profile. <b>dev</b> if unspecified or <b>release</b> if -p is set.</dd> 
<dt><b>DUNE_ROOT</b></dt> 
<dd>Use this directory as workspace root instead of guessing it. Note that this option doesn't change the interpretation of targets given on the command line. It is only intended for scripts.</dd> 
<dt><b>DUNE_SANDBOX</b></dt> 
<dd>Sandboxing mode to use by default. (see --sandbox)</dd> 
<dt><b>DUNE_STORE_ORIG_SOURCE_DIR</b></dt> 
<dd>Store original source location in dune-package metadata.</dd> 
<dt><b>DUNE_TARGET_EXEC</b></dt> 
<dd>Wrapper command for running target binaries when cross-compiling. Format: TOOLCHAIN=CMD (e.g., 'windows=wine').</dd> 
<dt><b>DUNE_WORKSPACE</b></dt> 
<dd>Use this specific workspace file instead of looking it up.</dd>
</dl> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/dune/issues</p> <h2>SEE ALSO</h2>
<p>dune(1)</p>
