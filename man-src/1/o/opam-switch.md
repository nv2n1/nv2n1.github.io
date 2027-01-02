---
title: "opam-switch(1)"
name: "opam-switch"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opam-switch/"
description: "opam-switch – Manage multiple installation prefixes."
---

<p>opam-switch – Manage multiple installation prefixes.</p> <h2>SYNOPSIS</h2>
<pre><code>opam switch [OPTION]… [COMMAND] [ARG]…</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to manage &quot;switches&quot;, which are independent installation prefixes with their own compiler and sets of installed and pinned packages. This is typically useful to have different versions of the compiler available at once.</p>
<p>Use <b>opam switch create</b> to create a new switch, and <b>opam switch set</b> to set the currently active switch. Without argument, lists installed switches, with one switch argument, defaults to <b>set</b>.</p>
<p>Switch handles <i>SWITCH</i> can be either a plain name, for switches that will be held inside <i>~/.opam</i>, or a directory name, which in that case is the directory where the switch prefix will be installed, as _opam. Opam will automatically select a switch by that name found in the current directory or its parents, unless <i>OPAMSWITCH</i> is set or <b>--switch</b> is specified. When creating a directory switch, if package definitions are found locally, the user is automatically prompted to install them after the switch is created unless <b>--no-install</b> is specified.</p>
<p><b>opam switch set</b> sets the default switch globally. The shell hook, when enabled, synchronises the current shell session with this switch, unless the current directory is a local switch, when that local switch is used instead. You can always use <i>eval $(opam env --switch=SWITCH --set-switch)</i> to specify the switch explicitly, which overrides the shell hook.</p> <h2>COMMANDS</h2>
<p>Without argument, defaults to <b>list</b>.</p>
<dl> 
<dt><i>SWITCH</i></dt> 
<dd>With a <i>SWITCH</i> argument, defaults to <b>set</b> <i>SWITCH</i>.</dd> 
<dt><i>-</i></dt> 
<dd>Switches back to the previous non-local switch (similar to <b>git switch -</b>). To set the current switch to a switch named <i>-</i> use <b>--cli=2.1</b> or lower, or use <b>opam switch set -</b></dd> 
<dt><b>create</b> <i>SWITCH</i> <i>[COMPILER]</i></dt> 
<dd>Create a new switch, and install the given compiler there. <i>SWITCH</i> can be a plain name, or a directory, absolute or relative, in which case a local switch is created below the given directory. <i>COMPILER</i>, if omitted, defaults to <i>SWITCH</i> if it is a plain name, unless <b>--packages</b>, <b>--formula</b> or <b>--empty</b> is specified. When creating a local switch, and none of these options are present, the compiler is chosen according to the configuration default (see opam-init(1)). If the chosen directory contains package definitions, a compatible compiler is searched within the default selection, and the packages will automatically get installed.</dd> 
<dt><b>set</b> <i>SWITCH</i></dt> 
<dd>Set the currently active switch, among the installed switches.</dd> 
<dt><b>remove</b> <i>SWITCH</i></dt> 
<dd>Remove the given switch from disk.</dd> 
<dt><b>export</b> <i>FILE</i></dt> 
<dd>Save the current switch state to a file. If <b>--full</b> is specified, it includes the metadata of all installed packages, and if <b>--freeze</b> is specified, it freezes all vcs to their current commit.</dd> 
<dt><b>import</b> <i>FILE</i></dt> 
<dd>Import a saved switch state. If <b>--switch</b> is specified and doesn't point to an existing switch, the switch will be created for the import.</dd> 
<dt><b>reinstall</b> <i>[SWITCH]</i></dt> 
<dd>Reinstall the given compiler switch and all its packages.</dd> 
<dt><b>list</b></dt> 
<dd>Lists installed switches.</dd> 
<dt><b>list-available</b> <i>[PATTERN]</i></dt> 
<dd>Lists all the possible packages that are advised for installation when creating a new switch, i.e. packages with the <i>compiler</i> flag set. If no pattern is supplied, all versions are shown. By default, packages flagged with <i>avoid-version</i> or <i>deprecated</i> will not appear unless <b>--all</b> is given.</dd> 
<dt><b>show</b></dt> 
<dd>Prints the name of the current switch.</dd> 
<dt><b>invariant</b></dt> 
<dd>Prints the active switch invariant.</dd> 
<dt><b>set-invariant</b> <i>PACKAGES</i></dt> 
<dd>Updates the switch invariant, that is, the formula that the switch must keep verifying throughout all operations. The previous setting is overriden. See also options <b>--force</b> and <b>--no-action</b>. Without arguments, an invariant is chosen automatically.</dd> 
<dt><b>set-description</b> <i>STRING</i></dt> 
<dd>Sets the description for the selected switch.</dd> 
<dt><b>link</b> <i>SWITCH</i> <i>[DIR]</i></dt> 
<dd>Sets a local alias for a given switch, so that the switch gets automatically selected whenever in that directory or a descendant.</dd> 
<dt><b>install</b> <i>SWITCH</i></dt> 
<dd>Removed in <b>2.1</b>, use <i>create</i> instead.</dd> 
<dt><b>set-base</b> <i>PACKAGES</i></dt> 
<dd>Removed in <b>2.1</b>, use <i>set-invariant</i> instead.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>    opam switch create 4.08.0</pre>
<p>Create a new switch called &quot;4.08.0&quot; and select it, with a compiler automatically selected at version 4.08.0 (note that this can fail in case there is more than one compiler matching that version).</p>

<pre>    opam switch create ./ --deps-only</pre>
<p>Prepare a local switch for building the packages defined in <i>./</i>. This scans the current directory for package definitions, chooses a compatible compiler, creates a local switch and installs the local package dependencies.</p>

<pre>    opam switch create trunk --repos default,beta=https://github.com/ocaml/ocaml-beta-repository.git ocaml-variants.4.10.0+trunk</pre>
<p>Create a new switch called &quot;trunk&quot;, with <b>ocaml-variants.4.10.0+trunk</b> as compiler, with a new <i>beta</i> repository bound to the given URL selected besides the default one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b> <i>COMP</i>, <b>--alias-of</b>=<i>COMP</i></dt> 
<dd>Removed in <b>2.1</b>.</dd> 
<dt><b>--all</b></dt> 
<dd>Only for <i>list-available</i>: show all available compilers, regardless of whether they are flagged with <i>avoid-version</i> or <i>deprecated</i>.</dd> 
<dt><b>--deps-only</b></dt> 
<dd>When creating a local switch in a project directory (i.e. a directory containing opam package definitions), install the dependencies of the project but not the project itself. When importing a switch, do not install root packages.</dd> 
<dt><b>--description</b>=<i>STRING</i></dt> 
<dd>Attach the given description to a switch when creating it. Use the <i>set-description</i> subcommand to modify the description of an existing switch.</dd> 
<dt><b>--empty</b></dt> 
<dd>Allow creating an empty switch, with no invariant.</dd> 
<dt><b>--force</b></dt> 
<dd>Only for <i>set-invariant</i>: force setting the invariant, bypassing consistency checks.</dd> 
<dt><b>--formula</b>=<i>FORMULA</i></dt> 
<dd>Allows specifying a complete &quot;dependency formula&quot;, possibly including disjunction cases, as the switch invariant. The format is the same as for expressing dependencies in package definition files, e.g. '&quot;foo&quot; {&gt;= &quot;1.1&quot;}'</dd> 
<dt><b>--freeze</b></dt> 
<dd>When exporting, locks all VCS urls to their current commit, failing if it can not be retrieved. This ensures that an import will restore the exact state. Implies <b>--full</b>.</dd> 
<dt><b>--full</b></dt> 
<dd>When exporting, include the metadata of all installed packages, allowing to re-import even if they don't exist in the repositories (the default is to include only the metadata of pinned packages).</dd> 
<dt><b>-n</b>, <b>--no-action</b></dt> 
<dd>Only for <i>set-invariant</i>: set the invariant, but don't enforce it right away: wait for the next <i>install</i>, <i>upgrade</i> or similar command.</dd> 
<dt><b>--no-autoinstall</b></dt> 
<dd>Removed in <b>2.1</b>.</dd> 
<dt><b>--no-install</b></dt> 
<dd>When creating a local switch, don't look for any local package definitions to install.</dd> 
<dt><b>--no-switch</b></dt> 
<dd>Don't automatically select newly installed switches.</dd> 
<dt><b>--packages</b>=<i>PACKAGES</i></dt> 
<dd>When installing a switch, explicitly define the set of packages to enforce as the switch invariant.</dd> 
<dt><b>--repositories</b>=<i>REPOS</i></dt> 
<dd>When creating a new switch, use the given selection of repositories instead of the default. <i>REPOS</i> should be a comma-separated list of either already registered repository names (configured through e.g. <i>opam repository add --dont-select</i>), or <b>NAME</b>=<b>URL</b> bindings, in which case <b>NAME</b> should not be registered already to a different URL, and the new repository will be registered. See <i>opam repository</i> for more details. This option also affects <i>list-available</i>.</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>Output raw lists of names, one per line, skipping any details.</dd>
</dl> <h2>PACKAGE BUILD OPTIONS</h2>
<dl> 
<dt><b>--assume-depexts</b></dt> 
<dd>Skip the installation step for any missing system packages, and attempt to proceed with compilation of the opam packages anyway. If the installation is successful, opam won't prompt again about these system packages. Only meaningful if external dependency handling is enabled.</dd> 
<dt><b>-b</b>, <b>--keep-build-dir</b></dt> 
<dd>Keep the build directories after compiling packages. This is equivalent to setting <b>$OPAMKEEPBUILDDIR</b> to &quot;true&quot;.</dd> 
<dt><b>--build-doc</b></dt> 
<dd>Removed in <b>2.1</b>, use <i>--with-doc</i> instead.</dd> 
<dt><b>--build-test</b></dt> 
<dd>Removed in <b>2.1</b>, use <i>--with-test</i> instead.</dd> 
<dt><b>-d</b>, <b>--with-doc</b></dt> 
<dd>Build the package documentation. This only affects packages listed on the command-line. This is equivalent to setting <b>$OPAMWITHDOC</b> (or the deprecated <b>$OPAMBUILDDOC</b>) to &quot;true&quot;.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Simulate the command, but don't actually perform any changes. This also can be set with environment variable <b>$OPAMDEBUG</b>.</dd> 
<dt><b>--fake</b></dt> 
<dd>This option registers the actions into the opam database, without actually performing them. WARNING: This option is dangerous and likely to break your opam environment. You probably want <b>--dry-run</b>. You've been <i>warned</i>.</dd> 
<dt><b>--ignore-constraints-on</b>[=<i>PACKAGES</i>] (default=<b></b>)</dt> 
<dd>Forces opam to ignore version constraints on all dependencies to the listed packages. This can be used to test compatibility, but expect builds to break when using this. Note that availability of the packages as well as version constraints on optional dependencies and conflicts are unaffected. This is equivalent to setting <b>$OPAMIGNORECONSTRAINTS</b>.</dd> 
<dt><b>--inplace-build</b></dt> 
<dd>When compiling a package which has its source bound to a local directory, process the build and install actions directly in that directory, rather than in a clean copy handled by opam. This only affects packages that are explicitly listed on the command-line. This is equivalent to setting <b>$OPAMINPLACEBUILD</b> to &quot;true&quot;.</dd> 
<dt><b>-j</b> <i>JOBS</i>, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>Set the maximal number of concurrent jobs to use. The default value is calculated from the number of cores. You can also set it using the <b>$OPAMJOBS</b> environment variable.</dd> 
<dt><b>--lock-suffix</b>=<i>SUFFIX</i> (absent=<b>locked</b>)</dt> 
<dd>Set locked files suffix to <i>SUFFIX</i>.</dd> 
<dt><b>--locked</b></dt> 
<dd>In commands that use opam files found from pinned sources, if a variant of the file with an added .<i>locked</i> extension is found (e.g. <b>foo.opam.locked</b> besides <b>foo.opam</b>), that will be used instead. This is typically useful to offer a more specific set of dependencies and reproduce similar build contexts, hence the name. The <i> lock</i>option can be used to generate such files, based on the versions of the dependencies currently installed on the host. This is equivalent to setting the <b>$OPAMLOCKED</b> environment variable. Note that this option doesn't generally affect already pinned packages.</dd> 
<dt><b>-m</b> <i>MAKE</i>, <b>--make</b>=<i>MAKE</i></dt> 
<dd>Removed in <b>2.1</b>, use <i>opam config set[-global] make MAKE</i> instead.</dd> 
<dt><b>--no-checksums</b></dt> 
<dd>Do not verify the checksum of downloaded archives.This is equivalent to setting <b>$OPAMNOCHECKSUMS</b> to &quot;true&quot;.</dd> 
<dt><b>--no-depexts</b></dt> 
<dd>Temporarily disables handling of external dependencies. This can be used if a package is not available on your system package manager, but you installed the required dependency by hand. Implies <b>--assume-depexts</b>, and stores the exceptions upon success as well.</dd> 
<dt><b>--require-checksums</b></dt> 
<dd>Reject the installation of packages that don't provide a checksum forthe upstream archives. This is equivalent to setting <b>$OPAMREQUIRECHECKSUMS</b> to &quot;true&quot;.</dd> 
<dt><b>--reuse-build-dir</b></dt> 
<dd>Reuse existing build directories (kept by using <b>--keep-build-dir</b>), instead of compiling from a fresh clone of the source. This can be faster, but also lead to failures if the build systems of the packages don't handle upgrades of dependencies well. This is equivalent to setting <b>$OPAMREUSEBUILDDIR</b> to &quot;true&quot;.</dd> 
<dt><b>--show-actions</b></dt> 
<dd>Call the solver and display the actions. Don't perform any changes. This is equivalent to setting <b>$OPAMSHOW</b>.</dd> 
<dt><b>--skip-updates</b></dt> 
<dd>When running an install, upgrade or reinstall on source-pinned packages, they are normally updated from their origin first. This flag disables that behaviour and will keep them to their version in cache. This is equivalent to setting <b>$OPAMSKIPUPDATE</b>.</dd> 
<dt><b>-t</b>, <b>--with-test</b></dt> 
<dd>Build and <b>run</b> the package unit-tests. This only affects packages listed on the command-line. This is equivalent to setting <b>$OPAMWITHTEST</b> (or the deprecated <b>$OPAMBUILDTEST</b>) to &quot;true&quot;.</dd> 
<dt><b>--unlock-base</b></dt> 
<dd>Removed in <b>2.1</b>, use <i>--update-invariant</i> instead.</dd> 
<dt><b>--update-invariant</b></dt> 
<dd>Allow changes to the packages set as switch base (typically, the main compiler). Use with caution. This is equivalent to setting the <b>$OPAMUNLOCKBASE</b> environment variable</dd> 
<dt><b>--verbose-on</b>=<i>PACKAGES</i></dt> 
<dd>Be more verbose on specific packages.This is equivalent to setting <b>$OPAMVERBOSE</b>.</dd> 
<dt><b>--with-dev-setup</b></dt> 
<dd>Include development tools only dependencies.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--best-effort</b></dt> 
<dd>Don't fail if all requested packages can't be installed: try to install as many as possible. Note that not all external solvers may support this option (recent versions of <i>aspcud</i> or <i>mccs</i> should). This is equivalent to setting <b>$OPAMBESTEFFORT</b> environment variable.</dd> 
<dt><b>--cli</b>=<i>MAJOR.MINOR</i> (absent=<b>2.5</b>)</dt> 
<dd>Use the command-line interface syntax and semantics of <i>MAJOR.MINOR</i>. Intended for any persistent use of opam (scripts, blog posts, etc.), any version of opam in the same MAJOR series will behave as for the specified MINOR release. The flag was not available in opam 2.0, so to select the 2.0 CLI, set the <b>OPAMCLI</b> environment variable to <i>2.0</i> instead of using this parameter.</dd> 
<dt><b>--color</b>=<i>WHEN</i></dt> 
<dd>Colorize the output. <i>WHEN</i> must be one of <b>always</b>, <b>never</b> or <b>auto</b>.</dd> 
<dt><b>--confirm-level</b>=<i>LEVEL</i></dt> 
<dd>Confirmation level, <i>LEVEL</i> must be one of <b>ask</b>, <b>no</b>, <b>yes</b> or <b>unsafe-yes</b>. Can be specified more than once. If <b>--yes</b> or <b>--no</b> are also given, the value of the last <b>--confirm-level</b> is taken into account. This is equivalent to setting <b> $OPAMCONFIRMLEVEL</b>`.</dd> 
<dt><b>--criteria</b>=<i>CRITERIA</i></dt> 
<dd>Specify user <i>preferences</i> for dependency solving for this run. Overrides <b>$OPAMCRITERIA</b>, <b>$OPAMFIXUPCRITERIA</b> and <b>$OPAMUPGRADECRITERIA</b>. For details on the supported language, and the external solvers available, see <i> http://opam.ocaml.org/doc/External_solvers.html</i>. A general guide to using solver preferences can be found at <i> http://www.dicosmo.org/Articles/usercriteria.pdf</i>.</dd> 
<dt><b>--cudf</b>=<i>FILENAME</i></dt> 
<dd>Debug option: Save the CUDF requests sent to the solver to <i>FILENAME</i>-&lt;n&gt;.cudf where &lt;n&gt; is the n-th call to the solver during the opam run.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debug message to stderr. This is equivalent to setting <b>$OPAMDEBUG</b> to &quot;true&quot;.</dd> 
<dt><b>--debug-level</b>=<i>LEVEL</i></dt> 
<dd>Like <b>--debug</b>, but allows specifying the debug level (<b>--debug</b> sets it to 1). Equivalent to setting <b>$OPAMDEBUG</b> to a positive integer.</dd> 
<dt><b>--git-version</b></dt> 
<dd>Print the git version of opam, if set (i.e. you are using a development version), and exit.</dd> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--ignore-pin-depends</b></dt> 
<dd>Ignore extra pins required by packages that get pinned, either manually through <i>opam pin</i> or through <i>opam install DIR</i>. This is equivalent to setting <b>IGNOREPINDEPENDS=true</b>.</dd> 
<dt><b>--json</b>=<i>FILENAME</i></dt> 
<dd>Save the results of the opam run in a computer-readable file. If the filename contains the character `%', it will be replaced by an index that doesn't overwrite an existing file. Similar to setting the <b>$OPAMJSON</b> variable.</dd> 
<dt><b>--no</b></dt> 
<dd>Answer no to all opam yes/no questions without prompting. See also <b>--confirm-level</b>. This is equivalent to setting <b>$OPAMNO</b> to &quot;true&quot;.</dd> 
<dt><b>--no-aspcud</b></dt> 
<dd>Removed in <b>2.1</b>.</dd> 
<dt><b>--no-auto-upgrade</b></dt> 
<dd>When configuring or updating a repository that is written for an earlier opam version (1.2), opam internally converts it to the current format. This disables this behaviour. Note that repositories should define their format version in a 'repo' file at their root, or they will be assumed to be in the older format. It is, in any case, preferable to upgrade the repositories manually using <i>opam admin upgrade [--mirror URL]</i> when possible.</dd> 
<dt><b>--no-self-upgrade</b></dt> 
<dd>Opam will replace itself with a newer binary found at <b>OPAMROOT/opam</b> if present. This disables this behaviour.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disables <b>--verbose</b>.</dd> 
<dt><b>--root</b>=<i>ROOT</i></dt> 
<dd>Use <i>ROOT</i> as the current root path. This is equivalent to setting <b>$OPAMROOT</b> to <i>ROOT</i>.</dd> 
<dt><b>--safe</b>, <b>--readonly</b></dt> 
<dd>Make sure nothing will be automatically updated or rewritten. Useful for calling from completion scripts, for example. Will fail whenever such an operation is needed ; also avoids waiting for locks, skips interactive questions and overrides the <b>$OPAMDEBUG</b> variable. This is equivalent to set environment variable <b>$OPAMSAFE</b>.</dd> 
<dt><b>--solver</b>=<i>CMD</i></dt> 
<dd>Specify the CUDF solver to use for resolving package installation problems. This is either a predefined solver (this version of opam supports builtin-mccs+lp(), builtin-mccs+glpk, builtin-dummy-z3-solver, builtin-0install, aspcud, mccs, aspcud-old, packup), or a custom command that should contain the variables %{input}%, %{output}%, %{criteria}%, and optionally %{timeout}%. This is equivalent to setting <b>$OPAMEXTERNALSOLVER</b>.</dd> 
<dt><b>--strict</b></dt> 
<dd>Fail whenever an error is found in a package definition or a configuration file. The default is to continue silently if possible.</dd> 
<dt><b>--switch</b>=<i>SWITCH</i></dt> 
<dd>Use <i>SWITCH</i> as the current compiler switch. This is equivalent to setting <b>$OPAMSWITCH</b> to <i>SWITCH</i>.</dd> 
<dt><b>--use-internal-solver</b></dt> 
<dd>Disable any external solver, and use the built-in one (this requires that opam has been compiled with a built-in solver). This is equivalent to setting <b>$OPAMNOASPCUD</b> or <b>$OPAMUSEINTERNALSOLVER</b>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be more verbose. One <b>-v</b> shows all package commands, repeat to also display commands called internally (e.g. <i>tar</i>, <i>curl</i>, <i>patch</i> etc.) Repeating <i>n</i> times is equivalent to setting <b>$OPAMVERBOSE</b> to &quot;<i>n</i>&quot;.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-w</b>, <b>--working-dir</b></dt> 
<dd>Whenever updating packages that are bound to a local, version-controlled directory, update to the current working state of their source instead of the last committed state, or the ref they are pointing to. As source directory is copied as it is, if it isn't clean it may result on a opam build failure. This only affects packages explicitly listed on the command-line. It can also be set with <b>$OPAMWORKINGDIR</b>.</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>Answer yes to all opam yes/no questions without prompting. See also <b>--confirm-level</b>. This is equivalent to setting <b>$OPAMYES</b> to &quot;true&quot;.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Opam makes use of the environment variables listed here. Boolean variables should be set to &quot;0&quot;, &quot;no&quot;, &quot;false&quot; or the empty string to disable, &quot;1&quot;, &quot;yes&quot; or &quot;true&quot; to enable.</p>
<p><i>OPAMALLPARENS</i> surround all filters with parenthesis.</p>
<p><i>OPAMASSUMEDEPEXTS</i> see option `--assume-depexts'.</p>
<p><i>OPAMAUTOANSWER</i> internal use only.</p>
<p><i>OPAMAUTOREMOVE</i> see remove option `--auto-remove'.</p>
<p><i>OPAMBESTEFFORT</i> see option `--best-effort'.</p>
<p><i>OPAMBESTEFFORTPREFIXCRITERIA</i> sets the string that must be prepended to the criteria when the `--best-effort' option is set, and is expected to maximise the `opam-query' property in the solution.</p>
<p><i>OPAMBUILDDOC</i> Removed in <b>2.1</b>.</p>
<p><i>OPAMBUILDTEST</i> Removed in <b>2.1</b>.</p>
<p><i>OPAMCLI</i> see option `--cli'.</p>
<p><i>OPAMCOLOR</i> when set to <i>always</i> or <i>never</i>, sets a default value for the `--color' option.</p>
<p><i>OPAMCONFIRMLEVEL</i> see option `--confirm-level`. <b>OPAMCONFIRMLEVEL</b> has priority over <b>OPAMYES</b> and <b>OPAMNO</b>.</p>
<p><i>OPAMCRITERIA</i> specifies user <i>preferences</i> for dependency solving. The default value depends on the solver version, use `config report' to know the current setting. See also option --criteria.</p>
<p><i>OPAMCUDFFILE</i> save the cudf graph to <i>file</i>-actions-explicit.dot.</p>
<p><i>OPAMCUDFTRIM</i> controls the filtering of unrelated packages during CUDF preprocessing.</p>
<p><i>OPAMCURL</i> can be used to select a given 'curl' program. See <i>OPAMFETCH</i> for more options.</p>
<p><i>OPAMDEBUG</i> see options `--debug' and `--debug-level'.</p>
<p><i>OPAMDEBUGSECTIONS</i> if set, limits debug messages to the space-separated list of sections. Sections can optionally have a specific debug level (for example, <b>CLIENT:2</b> or <b>CLIENT CUDF:2</b>), but otherwise use `--debug-level'.</p>
<p><i>OPAMDIGDEPTH</i> defines how aggressive the lookup for conflicts during CUDF preprocessing is.</p>
<p><i>OPAMDOWNLOADJOBS</i> sets the maximum number of simultaneous downloads.</p>
<p><i>OPAMDROPWORKINGDIR</i> overrides packages previously updated with <b>--working-dir</b> on update. Without this variable set, opam would keep them unchanged unless explicitly named on the command-line.</p>
<p><i>OPAMDRYRUN</i> see option `--dry-run'.</p>
<p><i>OPAMEDITOR</i> sets the editor to use for opam file editing, overrides <i>$EDITOR</i> and <i>$VISUAL</i>.</p>
<p><i>OPAMERRLOGLEN</i> sets the number of log lines printed when a sub-process fails. 0 to print all.</p>
<p><i>OPAMEXTERNALSOLVER</i> see option `--solver'.</p>
<p><i>OPAMFAKE</i> see option `--fake'.</p>
<p><i>OPAMFETCH</i> specifies how to download files: either `wget', `curl' or a custom command where variables <b>%{url}%</b>, <b>%{out}%</b>, <b>%{retry}%</b>, <b>%{compress}%</b> and <b>%{checksum}%</b> will be replaced. Overrides the 'download-command' value from the main config file.</p>
<p><i>OPAMFIXUPCRITERIA</i> same as <i>OPAMUPGRADECRITERIA</i>, but specific to fixup and reinstall.</p>
<p><i>OPAMIGNORECONSTRAINTS</i> see install option `--ignore-constraints-on'.</p>
<p><i>OPAMIGNOREPINDEPENDS</i> see option `--ignore-pin-depends'.</p>
<p><i>OPAMINPLACEBUILD</i> see option `--inplace-build'.</p>
<p><i>OPAMJOBS</i> sets the maximum number of parallel workers to run.</p>
<p><i>OPAMJSON</i> log json output to the given file (use character `%' to index the files).</p>
<p><i>OPAMKEEPBUILDDIR</i> see install option `--keep-build-dir'.</p>
<p><i>OPAMKEEPLOGS</i> tells opam to not remove some temporary command logs and some backups. This skips some finalisers and may also help to get more reliable backtraces.</p>
<p><i>OPAMLOCKED</i> combination of `--locked' and `--lock-suffix' options.</p>
<p><i>OPAMLOGS</i> <i>logdir</i> sets log directory, default is a temporary directory in /tmp</p>
<p><i>OPAMMAKECMD</i> set the system make command to use.</p>
<p><i>OPAMMERGEOUT</i> merge process outputs, stderr on stdout.</p>
<p><i>OPAMNO</i> answer no to any question asked, see options `--no` and `--confirm-level`. <b>OPAMNO</b> is ignored if either <b>OPAMCONFIRMLEVEL</b> or <b>OPAMYES</b> is set.</p>
<p><i>OPAMNOAGGREGATE</i> with `opam admin check', don't aggregate packages.</p>
<p><i>OPAMNOASPCUD</i> Deprecated.</p>
<p><i>OPAMNOAUTOUPGRADE</i> disables automatic internal upgrade of repositories in an earlier format to the current one, on 'update' or 'init'.</p>
<p><i>OPAMNOCHECKSUMS</i> enables option --no-checksums when available.</p>
<p><i>OPAMNODEPEXTS</i> disables system dependencies handling, see option `--no-depexts'.</p>
<p><i>OPAMNOENVNOTICE</i> Internal.</p>
<p><i>OPAMNOSELFUPGRADE</i> see option `--no-self-upgrade'</p>
<p><i>OPAMPINKINDAUTO</i> sets whether version control systems should be detected when pinning to a local path. Enabled by default since 1.3.0.</p>
<p><i>OPAMPRECISETRACKING</i> fine grain tracking of directories.</p>
<p><i>OPAMPREPRO</i> set this to false to disable CUDF preprocessing. Less efficient, but might help debugging solver issue.</p>
<p><i>OPAMREPOSITORYTARRING</i> internally store the repositories as tar.gz files. This can be much faster on filesystems that don't cope well with scanning large trees but have good caching in /tmp. However this is slower in the general case.</p>
<p><i>OPAMREQUIRECHECKSUMS</i> Enables option `--require-checksums' when available (e.g. for `opam install').</p>
<p><i>OPAMRETRIES</i> sets the number of tries before failing downloads.</p>
<p><i>OPAMREUSEBUILDDIR</i> see option `--reuse-build-dir'.</p>
<p><i>OPAMROOT</i> see option `--root'. This is automatically set by `opam env --root=DIR --set-root'.</p>
<p><i>OPAMROOTISOK</i> don't complain when running as root.</p>
<p><i>OPAMSAFE</i> see option `--safe'.</p>
<p><i>OPAMSHOW</i> see option `--show'.</p>
<p><i>OPAMSKIPUPDATE</i> see option `--skip-updates'.</p>
<p><i>OPAMSKIPVERSIONCHECKS</i> bypasses some version checks. Unsafe, for compatibility testing only.</p>
<p><i>OPAMSOLVERALLOWSUBOPTIMAL</i> (default `true') allows some solvers to still return a solution when they reach timeout; while the solution remains assured to be consistent, there is no guarantee in this case that it fits the expected optimisation criteria. If `true', opam willcontinue with a warning, if `false' a timeout is an error. Currently only the builtin-z3 backend handles this degraded case.</p>
<p><i>OPAMSOLVERTIMEOUT</i> change the time allowance of the solver. Default is 60.0, set to 0 for unlimited. Note that all solvers may not support this option.</p>
<p><i>OPAMSOLVERTOLERANCE</i> changes the tolerance towards the solver choosing an unoptimized solution (i.e. might pull outdated packages). Typical values range from 0.0 (best solution known to the solver) to 1.0 (unoptimized solution). Default is 0.0. This option is useful in case the solver can't find a solution in a reasonable time (see <b>$OPAMSOLVERTIMEOUT</b>). Note that all solvers may not support this option.</p>
<p><i>OPAMSTATS</i> Removed in <b>2.4</b>.</p>
<p><i>OPAMSTATUSLINE</i> display a dynamic status line showing what's currently going on on the terminal. (one of one of <b>always</b>, <b>never</b> or <b>auto</b>)</p>
<p><i>OPAMSTRICT</i> fail on inconsistencies (file reading, switch import, etc.).</p>
<p><i>OPAMSWITCH</i> see option `--switch'. Automatically set by `opam env --switch=SWITCH --set-switch'.</p>
<p><i>OPAMUNLOCKBASE</i> see install option `--unlock-base'.</p>
<p><i>OPAMUPGRADECRITERIA</i> specifies user <i>preferences</i> for dependency solving when performing an upgrade. Overrides <i>OPAMCRITERIA</i> in upgrades if both are set. See also option --criteria.</p>
<p><i>OPAMUSEINTERNALSOLVER</i> see option `--use-internal-solver'.</p>
<p><i>OPAMUSEOPENSSL</i> Removed in <b>2.2</b>.</p>
<p><i>OPAMUTF8</i> use UTF8 characters in output (one of one of <b>always</b>, <b>never</b> or <b>auto</b>). By default `auto', which is determined from the locale).</p>
<p><i>OPAMUTF8MSGS</i> use extended UTF8 characters (camels) in opam messages. Implies <i>OPAMUTF8</i>. This is set by default on macOS only.</p>
<p><i>OPAMVALIDATIONHOOK</i> if set, uses the `%{hook%}' command to validate an opam repository update.</p>
<p><i>OPAMVERBOSE</i> see option `--verbose'.</p>
<p><i>OPAMVERBOSEON</i> see option --verbose-on</p>
<p><i>OPAMVERSIONLAGPOWER</i> do not use.</p>
<p><i>OPAMWITHDEVSETUP</i> see install option `--with-dev-setup'.</p>
<p><i>OPAMWITHDOC</i> see install option `--with-doc'.</p>
<p><i>OPAMWITHTEST</i> see install option `--with-test.</p>
<p><i>OPAMWORKINGDIR</i> see option `--working-dir'.</p>
<p><i>OPAMYES</i> see options `--yes' and `--confirm-level`. <b>OPAMYES</b> has priority over <b>OPAMNO</b> and is ignored if <b>OPAMCONFIRMLEVEL</b> is set.</p>
<p><i>OPAMVAR_var</i> overrides the contents of the variable <i>var</i> when substituting `%{var}%` strings in `opam` files.</p>
<p><i>OPAMVAR_package_var</i> overrides the contents of the variable <i>package:var</i> when substituting `%{package:var}%` strings in `opam` files.</p> <h2>CLI VERSION</h2>
<p>All scripts and programmatic invocations of opam should use `--cli' in order to ensure that they work seamlessly with future versions of the opam client. Additionally, blog posts or other documentation can benefit, as it prevents information from becoming stale.</p>
<p>Although opam only supports roots (<i>~/.opam/</i>) for the current version, it does provide backwards compatibility for its command-line interface.</p>
<p>Since CLI version support was only added in opam 2.1, use <i>OPAMCLI</i> to select 2.0 support (as opam 2.0 will just ignore it), and `--cli=2.1' for 2.1 (or later) versions, since an environment variable controlling the parsing of syntax is brittle. To this end, opam displays a warning if <i>OPAMCLI</i> specifies a valid version other than 2.0, and also if `--cli=2.0' is specified.</p>
<p>The command-line version is selected by using the `--cli' option or the <i>OPAMCLI</i> environment variable. `--cli' may be specified morethan once, where the last instance takes precedence. <i>OPAMCLI</i> is only inspected if `--cli' is not given.</p> <h2>EXIT STATUS</h2>
<p>As an exception to the following, the `exec' command returns 127 if the command was not found or couldn't be executed, and the command's exit value otherwise.</p>
<dl> 
<dt>0</dt> 
<dd>Success, or true for boolean queries.</dd> 
<dt>1</dt> 
<dd>False. Returned when a boolean return value is expected, e.g. when running with <b>--check</b>, or for queries like <b>opam lint</b>.</dd> 
<dt>2</dt> 
<dd>Bad command-line arguments, or command-line arguments pointing to an invalid context (e.g. file not following the expected format).</dd> 
<dt>5</dt> 
<dd>Not found. You requested something (package, version, repository, etc.) that couldn't be found.</dd> 
<dt>10</dt> 
<dd>Aborted. The operation required confirmation, which wasn't given.</dd> 
<dt>15</dt> 
<dd>Could not acquire the locks required for the operation.</dd> 
<dt>20</dt> 
<dd>There is no solution to the user request. This can be caused by asking to install two incompatible packages, for example.</dd> 
<dt>30</dt> 
<dd>Error in package definition, or other metadata files. Using <b>--strict</b> raises this error more often.</dd> 
<dt>31</dt> 
<dd>Package script error. Some package operations were unsuccessful. This may be an error in the packages or an incompatibility with your system. This can be a partial error.</dd> 
<dt>40</dt> 
<dd>Sync error. Could not fetch some remotes from the network. This can be a partial error.</dd> 
<dt>50</dt> 
<dd>Configuration error. Opam or system configuration doesn't allow operation, and needs fixing.</dd> 
<dt>60</dt> 
<dd>Solver failure. The solver failed to return a sound answer. It can be due to a broken external solver, or an error in solver configuration.</dd> 
<dt>99</dt> 
<dd>Internal error. Something went wrong, likely due to a bug in opam itself.</dd> 
<dt>130</dt> 
<dd>User interrupt. SIGINT was received, generally due to the user pressing Ctrl-C.</dd> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>123</dt> 
<dd>on indiscriminate errors reported on standard error.</dd> 
<dt>124</dt> 
<dd>on command line parsing errors.</dd> 
<dt>125</dt> 
<dd>on unexpected internal errors (bugs).</dd>
</dl> <h2>FURTHER DOCUMENTATION</h2>
<p>See https://opam.ocaml.org/doc.</p> <h2>AUTHORS</h2>
<p>David Allsopp &lt;david@tarides.com&gt;</p>

<p>Vincent Bernardoff &lt;vb@luminar.eu.org&gt;</p>

<p>Raja Boujbel &lt;raja.boujbel@ocamlpro.com&gt;</p>

<p>Kate Deplaix &lt;kit-ty-kate@outlook.com&gt;</p>

<p>Roberto Di Cosmo &lt;roberto@dicosmo.org&gt;</p>

<p>Thomas Gazagnaire &lt;thomas@gazagnaire.org&gt;</p>

<p>Louis Gesbert &lt;louis.gesbert@ocamlpro.com&gt;</p>

<p>Fabrice Le Fessant &lt;Fabrice.Le_fessant@inria.fr&gt;</p>

<p>Anil Madhavapeddy &lt;anil@recoil.org&gt;</p>

<p>Guillem Rieu &lt;guillem.rieu@ocamlpro.com&gt;</p>

<p>Ralf Treinen &lt;ralf.treinen@pps.jussieu.fr&gt;</p>

<p>Frederic Tuong &lt;tuong@users.gforge.inria.fr&gt;</p> <h2>SEE ALSO</h2>
<p>opam(1)</p> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/opam/issues.</p>
