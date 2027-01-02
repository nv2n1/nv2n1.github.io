---
title: "cargo-1.95-fix(1)"
name: "cargo-1-95-fix"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-95-fix/"
description: "cargo-fix – Automatically fix lint warnings reported by rustc"
---

<p>cargo-fix – Automatically fix lint warnings reported by rustc</p> <h2>SYNOPSIS</h2>
<pre><code>cargo fix [options]</code></pre><h2>DESCRIPTION</h2>
<p>This Cargo subcommand will automatically take rustc’s suggestions from diagnostics like warnings and apply them to your source code. This is intended to help automate tasks that rustc itself already knows how to tell you to fix!</p>
<p>Executing <b>cargo fix</b> will under the hood execute <b><a href="/docs/linux/man/1-cargo-check/">cargo-check</a></b>(1). Any warnings applicable to your crate will be automatically fixed (if possible) and all remaining warnings will be displayed when the check process is finished. For example if you’d like to apply all fixes to the current package, you can run:</p>
 <pre>cargo fix</pre> <p>which behaves the same as <b>cargo check --all-targets</b>.</p>
<p><b>cargo fix</b> is only capable of fixing code that is normally compiled with <b>cargo check</b>. If code is conditionally enabled with optional features, you will need to enable those features for that code to be analyzed:</p>
 <pre>cargo fix --features foo</pre> <p>Similarly, other <b>cfg</b> expressions like platform-specific code will need to pass <b>--target</b> to fix code for the given target.</p>
 <pre>cargo fix --target x86_64-pc-windows-gnu</pre> <p>If you encounter any problems with <b>cargo fix</b> or otherwise have any questions or feature requests please don’t hesitate to file an issue at &lt;https://github.com/rust-lang/cargo&gt;.</p> <h3>Edition migration</h3>
<p>The <b>cargo fix</b> subcommand can also be used to migrate a package from one <i>edition</i> &lt;https://doc.rust-lang.org/edition-guide/editions/transitioning-an-existing-project-to-a-new-edition.html&gt; to the next. The general procedure is:</p>

<p>1.Run <b>cargo fix --edition</b>. Consider also using the <b>--all-features</b> flag if your project has multiple features. You may also want to run <b>cargo fix --edition</b> multiple times with different <b>--target</b> flags if your project has platform-specific code gated by <b>cfg</b> attributes.</p>

<p>2.Modify <b>Cargo.toml</b> to set the <i>edition field</i> &lt;https://doc.rust-lang.org/cargo/reference/manifest.html#the-edition-field&gt; to the new edition.</p>

<p>3.Run your project tests to verify that everything still works. If new warnings are issued, you may want to consider running <b>cargo fix</b> again (without the <b>--edition</b> flag) to apply any suggestions given by the compiler.</p>
<p>And hopefully that’s it! Just keep in mind of the caveats mentioned above that <b>cargo fix</b> cannot update code for inactive features or <b>cfg</b> expressions. Also, in some rare cases the compiler is unable to automatically migrate all code to the new edition, and this may require manual changes after building with the new edition.</p> <h2>OPTIONS</h2> <h3>Fix options</h3>
<p><b>--broken-code</b></p>
<p>Fix code even if it already has compiler errors. This is useful if <b>cargo fix</b> fails to apply the changes. It will apply the changes and leave the broken code in the working directory for you to inspect and manually fix.</p>
<p><b>--edition</b></p>
<p>Apply changes that will update the code to the next edition. This will not update the edition in the <b>Cargo.toml</b> manifest, which must be updated manually after <b>cargo fix --edition</b> has finished.</p>
<p><b>--edition-idioms</b></p>
<p>Apply suggestions that will update code to the preferred style for the current edition.</p>
<p><b>--allow-no-vcs</b></p>
<p>Fix code even if a VCS was not detected.</p>
<p><b>--allow-dirty</b></p>
<p>Fix code even if the working directory has changes (including staged changes).</p>
<p><b>--allow-staged</b></p>
<p>Fix code even if the working directory has staged changes.</p> <h3>Package Selection</h3>
<p>By default, when no package selection options are given, the packages selected depend on the selected manifest file (based on the current working directory if <b>--manifest-path</b> is not given). If the manifest is the root of a workspace then the workspaces default members are selected, otherwise only the package defined by the manifest will be selected.</p>
<p>The default members of a workspace can be set explicitly with the <b>workspace.default-members</b> key in the root manifest. If this is not set, a virtual workspace will include all workspace members (equivalent to passing <b>--workspace</b>), and a non-virtual workspace will include only the root crate itself.</p>
<p><b>-p</b> <i>spec</i>…, <b>--package</b> <i>spec</i>…</p>
<p>Fix only the specified packages. See <b><a href="/docs/linux/man/1-cargo-pkgid/">cargo-pkgid</a></b>(1) for the SPEC format. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p>
<p><b>--workspace</b></p>
<p>Fix all members in the workspace.</p>
<p><b>--all</b></p>
<p>Deprecated alias for <b>--workspace</b>.</p>
<p><b>--exclude</b> <i>SPEC</i>…</p>
<p>Exclude the specified packages. Must be used in conjunction with the <b>--workspace</b> flag. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p> <h3>Target Selection</h3>
<p>When no target selection options are given, <b>cargo fix</b> will fix all targets (<b>--all-targets</b> implied). Binaries are skipped if they have <b>required-features</b> that are missing.</p>
<p>Passing target selection flags will fix only the specified targets.</p>
<p>Note that <b>--bin</b>, <b>--example</b>, <b>--test</b> and <b>--bench</b> flags also support common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each glob pattern.</p>
<p><b>--lib</b></p>
<p>Fix the package’s library.</p>
<p><b>--bin</b> <i>name</i>…</p>
<p>Fix the specified binary. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--bins</b></p>
<p>Fix all binary targets.</p>
<p><b>--example</b> <i>name</i>…</p>
<p>Fix the specified example. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--examples</b></p>
<p>Fix all example targets.</p>
<p><b>--test</b> <i>name</i>…</p>
<p>Fix the specified integration test. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--tests</b></p>
<p>Fix all targets that have the <b>test = true</b> manifest flag set. By default this includes the library and binaries built as unittests, and integration tests. Be aware that this will also build any required dependencies, so the lib target may be built twice (once as a unittest, and once as a dependency for binaries, integration tests, etc.). Targets may be enabled or disabled by setting the <b>test</b> flag in the manifest settings for the target.</p>
<p><b>--bench</b> <i>name</i>…</p>
<p>Fix the specified benchmark. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--benches</b></p>
<p>Fix all targets that have the <b>bench = true</b> manifest flag set. By default this includes the library and binaries built as benchmarks, and bench targets. Be aware that this will also build any required dependencies, so the lib target may be built twice (once as a benchmark, and once as a dependency for binaries, benchmarks, etc.). Targets may be enabled or disabled by setting the <b>bench</b> flag in the manifest settings for the target.</p>
<p><b>--all-targets</b></p>
<p>Fix all targets. This is equivalent to specifying <b>--lib --bins --tests --benches --examples</b>.</p> <h3>Feature Selection</h3>
<p>The feature flags allow you to control which features are enabled. When no feature options are given, the <b>default</b> feature is activated for every selected package.</p>
<p>See <i>the features documentation</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#command-line-feature-options&gt; for more details.</p>
<p><b>-F</b> <i>features</i>, <b>--features</b> <i>features</i></p>
<p>Space or comma separated list of features to activate. Features of workspace members may be enabled with <b>package-name/feature-name</b> syntax. This flag may be specified multiple times, which enables all specified features.</p>
<p><b>--all-features</b></p>
<p>Activate all available features of all selected packages.</p>
<p><b>--no-default-features</b></p>
<p>Do not activate the <b>default</b> feature of the selected packages.</p> <h3>Compilation Options</h3>
<p><b>--target</b> <i>triple</i></p>
<p>Fix for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the triple is <b>&lt;arch&gt;&lt;sub&gt;-&lt;vendor&gt;-&lt;sys&gt;-&lt;abi&gt;</b>.</p><p>Possible values:</p>

<p>•Any supported target in <b>rustc --print target-list</b>.</p>

<p>•<b>&quot;host-tuple&quot;</b>, which will internally be substituted by the host’s target. This can be particularly useful if you’re cross-compiling some crates, and don’t want to specify your host’s machine as a target (for instance, an <b>xtask</b> in a shared project that may be worked on by many hosts).</p>

<p>•A path to a custom target specification. See <i>Custom Target Lookup Path</i> &lt;https://doc.rust-lang.org/rustc/targets/custom.html#custom-target-lookup-path&gt; for more information.</p>
<p>This may also be specified with the <b>build.target</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p>Note that specifying this flag makes Cargo run in a different mode where the target artifacts are placed in a separate directory. See the <i>build cache</i> &lt;https://doc.rust-lang.org/cargo/reference/build-cache.html&gt; documentation for more details.</p> <p><b>-r</b>, <b>--release</b></p>
<p>Fix optimized artifacts with the <b>release</b> profile. See also the <b>--profile</b> option for choosing a specific profile by name.</p>
<p><b>--profile</b> <i>name</i></p>
<p>Fix with the given profile.</p><p>As a special case, specifying the <b>test</b> profile will also enable checking in test mode which will enable checking tests and enable the <b>test</b> cfg option. See <i>rustc tests</i> &lt;https://doc.rust-lang.org/rustc/tests/index.html&gt; for more detail.</p>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/profiles.html&gt; for more details on profiles.</p> <p><b>--timings</b></p>
<p>Output information how long each compilation takes, and track concurrency information over time.</p><p>A file <b>cargo-timing.html</b> will be written to the <b>target/cargo-timings</b> directory at the end of the build. An additional report with a timestamp in its filename is also written if you want to look at a previous run. These reports are suitable for human consumption only, and do not provide machine-readable timing data.</p> <h3>Output Options</h3>
<p><b>--target-dir</b> <i>directory</i></p>
<p>Directory for all generated artifacts and intermediate files. May also be specified with the <b>CARGO_TARGET_DIR</b> environment variable, or the <b>build.target-dir</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. Defaults to <b>target</b> in the root of the workspace.</p> <h3>Display Options</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Use verbose output. May be specified twice for “very verbose” output which includes extra output such as dependency warnings and build script output. May also be specified with the <b>term.verbose</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Do not print cargo log messages. May also be specified with the <b>term.quiet</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p><b>--color</b> <i>when</i></p>
<p>Control when colored output is used. Valid values:</p>
<p>•<b>auto</b> (default): Automatically detect if color support is available on the terminal.</p>

<p>•<b>always</b>: Always display colors.</p>

<p>•<b>never</b>: Never display colors.</p>
<p>May also be specified with the <b>term.color</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <p><b>--message-format</b> <i>fmt</i></p>
<p>The output format for diagnostic messages. Can be specified multiple times and consists of comma-separated values. Valid values:</p>
<p>•<b>human</b> (default): Display in a human-readable text format. Conflicts with <b>short</b> and <b>json</b>.</p>

<p>•<b>short</b>: Emit shorter, human-readable text messages. Conflicts with <b>human</b> and <b>json</b>.</p>

<p>•<b>json</b>: Emit JSON messages to stdout. See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/external-tools.html#json-messages&gt; for more details. Conflicts with <b>human</b> and <b>short</b>.</p>

<p>•<b>json-diagnostic-short</b>: Ensure the <b>rendered</b> field of JSON messages contains the “short” rendering from rustc. Cannot be used with <b>human</b> or <b>short</b>.</p>

<p>•<b>json-diagnostic-rendered-ansi</b>: Ensure the <b>rendered</b> field of JSON messages contains embedded ANSI color codes for respecting rustc’s default color scheme. Cannot be used with <b>human</b> or <b>short</b>.</p>

<p>•<b>json-render-diagnostics</b>: Instruct Cargo to not include rustc diagnostics in JSON messages printed, but instead Cargo itself should render the JSON diagnostics coming from rustc. Cargo’s own JSON diagnostics and others coming from rustc are still emitted. Cannot be used with <b>human</b> or <b>short</b>.</p> <h3>Manifest Options</h3>
<p><b>--manifest-path</b> <i>path</i></p>
<p>Path to the <b>Cargo.toml</b> file. By default, Cargo searches for the <b>Cargo.toml</b> file in the current directory or any parent directory.</p>
<p><b>--ignore-rust-version</b></p>
<p>Ignore <b>rust-version</b> specification in packages.</p>
<p><b>--locked</b></p>
<p>Asserts that the exact same dependencies and versions are used as when the existing <b>Cargo.lock</b> file was originally generated. Cargo will exit with an error when either of the following scenarios arises:</p>
<p>•The lock file is missing.</p>

<p>•Cargo attempted to change the lock file due to a different dependency resolution.</p>
<p>It may be used in environments where deterministic builds are desired, such as in CI pipelines.</p> <p><b>--offline</b></p>
<p>Prevents Cargo from accessing the network for any reason. Without this flag, Cargo will stop with an error if it needs to access the network and the network is not available. With this flag, Cargo will attempt to proceed without the network if possible.</p><p>Beware that this may result in different dependency resolution than online mode. Cargo will restrict itself to crates that are downloaded locally, even if there might be a newer version as indicated in the local copy of the index. See the <b><a href="/docs/linux/man/1-cargo-fetch/">cargo-fetch</a></b>(1) command to download dependencies before going offline.</p>
<p>May also be specified with the <b>net.offline</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <p><b>--frozen</b></p>
<p>Equivalent to specifying both <b>--locked</b> and <b>--offline</b>.</p> <h3>Common Options</h3>
<p><b>+</b><i>toolchain</i></p>
<p>If Cargo has been installed with rustup, and the first argument to <b>cargo</b> begins with <b>+</b>, it will be interpreted as a rustup toolchain name (such as <b>+stable</b> or <b>+nightly</b>). See the <i>rustup documentation</i> &lt;https://rust-lang.github.io/rustup/overrides.html&gt; for more information about how toolchain overrides work.</p>
<p><b>--config</b> <i>KEY=VALUE</i> or <i>PATH</i></p>
<p>Overrides a Cargo configuration value. The argument should be in TOML syntax of <b>KEY=VALUE</b>, or provided as a path to an extra configuration file. This flag may be specified multiple times. See the <i>command-line overrides section</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html#command-line-overrides&gt; for more information.</p>
<p><b>-C</b> <i>PATH</i></p>
<p>Changes the current working directory before executing any specified operations. This affects things like where cargo looks by default for the project manifest (<b>Cargo.toml</b>), as well as the directories searched for discovering <b>.cargo/config.toml</b>, for example. This option must appear before the command name, for example <b>cargo -C path/to/my-project build</b>.</p><p>This option is only available on the <i>nightly</i> <i>channel</i> &lt;https://doc.rust-lang.org/book/appendix-07-nightly-rust.html&gt; and requires the <b>-Z unstable-options</b> flag to enable (see <i>#10098</i> &lt;https://github.com/rust-lang/cargo/issues/10098&gt;).</p> <p><b>-h</b>, <b>--help</b></p>
<p>Prints help information.</p>
<p><b>-Z</b> <i>flag</i></p>
<p>Unstable (nightly-only) flags to Cargo. Run <b>cargo -Z help</b> for details.</p> <h3>Miscellaneous Options</h3>
<p><b>-j</b> <i>N</i>, <b>--jobs</b> <i>N</i></p>
<p>Number of parallel jobs to run. May also be specified with the <b>build.jobs</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. Defaults to the number of logical CPUs. If negative, it sets the maximum number of parallel jobs to the number of logical CPUs plus provided value. If a string <b>default</b> is provided, it sets the value back to defaults. Should not be 0.</p>
<p><b>--keep-going</b></p>
<p>Build as many crates in the dependency graph as possible, rather than aborting the build on the first one that fails to build.</p><p>For example if the current package depends on dependencies <b>fails</b> and <b>works</b>, one of which fails to build, <b>cargo fix -j1</b> may or may not build the one that succeeds (depending on which one of the two builds Cargo picked to run first), whereas <b>cargo fix -j1 --keep-going</b> would definitely run both builds, even if the one run first fails.</p> <h2>ENVIRONMENT</h2>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/environment-variables.html&gt; for details on environment variables that Cargo reads.</p> <h2>EXIT STATUS</h2>
<p>•<b>0</b>: Cargo succeeded.</p>

<p>•<b>101</b>: Cargo failed to complete.</p> <h2>EXAMPLES</h2>
<p>1.Apply compiler suggestions to the local package:</p> <pre>cargo fix</pre> 
<p>2.Update a package to prepare it for the next edition:</p> <pre>cargo fix --edition</pre> 
<p>3.Apply suggested idioms for the current edition:</p> <pre>cargo fix --edition-idioms</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-check/">cargo-check</a></b>(1)</p>
