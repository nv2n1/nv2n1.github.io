---
title: "cargo-1.97-rustc(1)"
name: "cargo-1-97-rustc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-97-rustc/"
description: "cargo-rustc – Compile the current package, and pass extra options to the compiler"
---

<p>cargo-rustc – Compile the current package, and pass extra options to the compiler</p> <h2>SYNOPSIS</h2>
<pre><code>cargo rustc [options] [-- args]</code></pre><h2>DESCRIPTION</h2>
<p>The specified target for the current package (or package specified by <b>-p</b> if provided) will be compiled along with all of its dependencies. The specified <i>args</i> will all be passed to the final compiler invocation, not any of the dependencies. Note that the compiler will still unconditionally receive arguments such as <b>-L</b>, <b>--extern</b>, and <b>--crate-type</b>, and the specified <i>args</i> will simply be added to the compiler invocation.</p>
<p>See &lt;https://doc.rust-lang.org/rustc/index.html&gt; for documentation on rustc flags.</p>
<p>This command requires that only one target is being compiled when additional arguments are provided. If more than one target is available for the current package the filters of <b>--lib</b>, <b>--bin</b>, etc, must be used to select which target is compiled.</p>
<p>To pass flags to all compiler processes spawned by Cargo, use the <b>RUSTFLAGS</b> <i>environment variable</i> &lt;https://doc.rust-lang.org/cargo/reference/environment-variables.html&gt; or the <b>build.rustflags</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <h2>OPTIONS</h2> <h3>Package Selection</h3>
<p>By default, the package in the current working directory is selected. The <b>-p</b> flag can be used to choose a different package in a workspace.</p>
<p><b>-p</b> <i>spec</i>, <b>--package</b> <i>spec</i></p>
<p>The package to build. See <b><a href="/docs/linux/man/1-cargo-pkgid/">cargo-pkgid</a></b>(1) for the SPEC format.</p> <h3>Target Selection</h3>
<p>When no target selection options are given, <b>cargo rustc</b> will build all binary and library targets of the selected package.</p>
<p>Binary targets are automatically built if there is an integration test or benchmark being selected to build. This allows an integration test to execute the binary to exercise and test its behavior. The <b>CARGO_BIN_EXE_&lt;name&gt;</b> <i>environment variable</i> &lt;https://doc.rust-lang.org/cargo/reference/environment-variables.html#environment-variables-cargo-sets-for-crates&gt; is set when the integration test is built and run so that it can use the <i></i><b><i>env</i></b><i> macro</i> &lt;https://doc.rust-lang.org/std/macro.env.html&gt; or the <i></i><b><i>var</i></b><i> function</i> &lt;https://doc.rust-lang.org/std/env/fn.var.html&gt; to locate the executable.</p>
<p>Passing target selection flags will build only the specified targets.</p>
<p>Note that <b>--bin</b>, <b>--example</b>, <b>--test</b> and <b>--bench</b> flags also support common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each glob pattern.</p>
<p><b>--lib</b></p>
<p>Build the package’s library.</p>
<p><b>--bin</b> <i>name</i>…</p>
<p>Build the specified binary. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--bins</b></p>
<p>Build all binary targets.</p>
<p><b>--example</b> <i>name</i>…</p>
<p>Build the specified example. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--examples</b></p>
<p>Build all example targets.</p>
<p><b>--test</b> <i>name</i>…</p>
<p>Build the specified integration test. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--tests</b></p>
<p>Build all targets that have the <b>test = true</b> manifest flag set. By default this includes the library and binaries built as unittests, and integration tests. Be aware that this will also build any required dependencies, so the lib target may be built twice (once as a unittest, and once as a dependency for binaries, integration tests, etc.). Targets may be enabled or disabled by setting the <b>test</b> flag in the manifest settings for the target.</p>
<p><b>--bench</b> <i>name</i>…</p>
<p>Build the specified benchmark. This flag may be specified multiple times and supports common Unix glob patterns.</p>
<p><b>--benches</b></p>
<p>Build all targets that have the <b>bench = true</b> manifest flag set. By default this includes the library and binaries built as benchmarks, and bench targets. Be aware that this will also build any required dependencies, so the lib target may be built twice (once as a benchmark, and once as a dependency for binaries, benchmarks, etc.). Targets may be enabled or disabled by setting the <b>bench</b> flag in the manifest settings for the target.</p>
<p><b>--all-targets</b></p>
<p>Build all targets. This is equivalent to specifying <b>--lib --bins --tests --benches --examples</b>.</p> <h3>Feature Selection</h3>
<p>The feature flags allow you to control which features are enabled. When no feature options are given, the <b>default</b> feature is activated for every selected package.</p>
<p>See <i>the features documentation</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#command-line-feature-options&gt; for more details.</p>
<p><b>-F</b> <i>features</i>, <b>--features</b> <i>features</i></p>
<p>Space or comma separated list of features to activate. Features of workspace members may be enabled with <b>package-name/feature-name</b> syntax. This flag may be specified multiple times, which enables all specified features.</p>
<p><b>--all-features</b></p>
<p>Activate all available features of all selected packages.</p>
<p><b>--no-default-features</b></p>
<p>Do not activate the <b>default</b> feature of the selected packages.</p> <h3>Compilation Options</h3>
<p><b>--target</b> <i>triple</i></p>
<p>Build for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the triple is <b>&lt;arch&gt;&lt;sub&gt;-&lt;vendor&gt;-&lt;sys&gt;-&lt;abi&gt;</b>.</p><p>Possible values:</p>

<p>•Any supported target in <b>rustc --print target-list</b>.</p>

<p>•<b>&quot;host-tuple&quot;</b>, which will internally be substituted by the host’s target. This can be particularly useful if you’re cross-compiling some crates, and don’t want to specify your host’s machine as a target (for instance, an <b>xtask</b> in a shared project that may be worked on by many hosts).</p>

<p>•A path to a custom target specification. See <i>Custom Target Lookup Path</i> &lt;https://doc.rust-lang.org/rustc/targets/custom.html#custom-target-lookup-path&gt; for more information.</p>
<p>This may also be specified with the <b>build.target</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p>Note that specifying this flag makes Cargo run in a different mode where the target artifacts are placed in a separate directory. See the <i>build cache</i> &lt;https://doc.rust-lang.org/cargo/reference/build-cache.html&gt; documentation for more details.</p> <p><b>-r</b>, <b>--release</b></p>
<p>Build optimized artifacts with the <b>release</b> profile. See also the <b>--profile</b> option for choosing a specific profile by name.</p>
<p><b>--profile</b> <i>name</i></p>
<p>Build with the given profile.</p><p>The <b>rustc</b> subcommand will treat the following named profiles with special behaviors:</p>

<p>•<b>check</b> — Builds in the same way as the <b><a href="/docs/linux/man/1-cargo-check/">cargo-check</a></b>(1) command with the <b>dev</b> profile.</p>

<p>•<b>test</b> — Builds in the same way as the <b><a href="/docs/linux/man/1-cargo-test/">cargo-test</a></b>(1) command, enabling building in test mode which will enable tests and enable the <b>test</b> cfg option. See <i>rustc</i> <i>tests</i> &lt;https://doc.rust-lang.org/rustc/tests/index.html&gt; for more detail.</p>

<p>•<b>bench</b> — Builds in the same was as the <b><a href="/docs/linux/man/1-cargo-bench/">cargo-bench</a></b>(1) command, similar to the <b>test</b> profile.</p>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/profiles.html&gt; for more details on profiles.</p> <p><b>--timings</b></p>
<p>Output information how long each compilation takes, and track concurrency information over time.</p><p>A file <b>cargo-timing.html</b> will be written to the <b>target/cargo-timings</b> directory at the end of the build. An additional report with a timestamp in its filename is also written if you want to look at a previous run. These reports are suitable for human consumption only, and do not provide machine-readable timing data.</p> <p><b>--crate-type</b> <i>crate-type</i></p>
<p>Build for the given crate type. This flag accepts a comma-separated list of 1 or more crate types, of which the allowed values are the same as <b>crate-type</b> field in the manifest for configuring a Cargo target. See <i></i><b><i>crate-type</i></b><i> field</i> &lt;https://doc.rust-lang.org/cargo/reference/cargo-targets.html#the-crate-type-field&gt; for possible values.</p><p>If the manifest contains a list, and <b>--crate-type</b> is provided, the command-line argument value will override what is in the manifest.</p>
<p>This flag only works when building a <b>lib</b> or <b>example</b> library target.</p> <h3>Output Options</h3>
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
<p>Build as many crates in the dependency graph as possible, rather than aborting the build on the first one that fails to build.</p><p>For example if the current package depends on dependencies <b>fails</b> and <b>works</b>, one of which fails to build, <b>cargo rustc -j1</b> may or may not build the one that succeeds (depending on which one of the two builds Cargo picked to run first), whereas <b>cargo rustc -j1 --keep-going</b> would definitely run both builds, even if the one run first fails.</p> <p><b>--future-incompat-report</b></p>
<p>Displays a future-incompat report for any future-incompatible warnings produced during execution of this command</p><p>See <b>cargo-report</b>(1)</p> <h2>ENVIRONMENT</h2>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/environment-variables.html&gt; for details on environment variables that Cargo reads.</p> <h2>EXIT STATUS</h2>
<p>•<b>0</b>: Cargo succeeded.</p>

<p>•<b>101</b>: Cargo failed to complete.</p> <h2>EXAMPLES</h2>
<p>1.Check if your package (not including dependencies) uses unsafe code:</p> <pre>cargo rustc --lib -- -D unsafe-code</pre> 
<p>2.Try an experimental flag on the nightly compiler, such as this which prints the size of every type:</p> <pre>cargo rustc --lib -- -Z print-type-sizes</pre> 
<p>3.Override <b>crate-type</b> field in Cargo.toml with command-line option:</p> <pre>cargo rustc --lib --crate-type lib,cdylib</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-build/">cargo-build</a></b>(1), <b><a href="/docs/linux/man/1-rustc/">rustc</a></b>(1)</p>
