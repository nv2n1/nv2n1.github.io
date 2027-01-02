---
title: "cargo-1.95-install(1)"
name: "cargo-1-95-install"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-95-install/"
description: "cargo-install – Build and install a Rust binary"
---

<p>cargo-install – Build and install a Rust binary</p> <h2>SYNOPSIS</h2>
<pre><code>cargo install [options] crate[@version]…
cargo install [options] --path path
cargo install [options] --git url [crate…]
cargo install [options] --list</code></pre><h2>DESCRIPTION</h2>
<p>This command manages Cargo’s local set of installed binary crates. Only packages which have executable <b>[[bin]]</b> or <b>[[example]]</b> targets can be installed, and all executables are installed into the installation root’s <b>bin</b> folder. By default only binaries, not examples, are installed.</p>
<p>The installation root is determined, in order of precedence:</p>

<p>•<b>--root</b> option</p>

<p>•<b>CARGO_INSTALL_ROOT</b> environment variable</p>

<p>•<b>install.root</b> Cargo <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;</p>

<p>•<b>CARGO_HOME</b> environment variable</p>

<p>•<b>$HOME/.cargo</b></p>
<p>There are multiple sources from which a crate can be installed. The default source location is crates.io but the <b>--git</b>, <b>--path</b>, and <b>--registry</b> flags can change this source. If the source contains more than one package (such as crates.io or a git repository with multiple crates) the <i>crate</i> argument is required to indicate which crate should be installed.</p>
<p>Crates from crates.io can optionally specify the version they wish to install via the <b>--version</b> flags, and similarly packages from git repositories can optionally specify the branch, tag, or revision that should be installed. If a crate has multiple binaries, the <b>--bin</b> argument can selectively install only one of them, and if you’d rather install examples the <b>--example</b> argument can be used as well.</p>
<p>If the package is already installed, Cargo will reinstall it if the installed version does not appear to be up-to-date. If any of the following values change, then Cargo will reinstall the package:</p>

<p>•The package version and source.</p>

<p>•The set of binary names installed.</p>

<p>•The chosen features.</p>

<p>•The profile (<b>--profile</b>).</p>

<p>•The target (<b>--target</b>).</p>
<p>Installing with <b>--path</b> will always build and install, unless there are conflicting binaries from another package. The <b>--force</b> flag may be used to force Cargo to always reinstall the package.</p>
<p>If the source is crates.io or <b>--git</b> then by default the crate will be built in a temporary target directory. To avoid this, the target directory can be specified by setting the <b>CARGO_TARGET_DIR</b> environment variable to a relative path. In particular, this can be useful for caching build artifacts on continuous integration systems.</p> <h3>Dealing with the Lockfile</h3>
<p>By default, the <b>Cargo.lock</b> file that is included with the package will be ignored. This means that Cargo will recompute which versions of dependencies to use, possibly using newer versions that have been released since the package was published. The <b>--locked</b> flag can be used to force Cargo to use the packaged <b>Cargo.lock</b> file if it is available. This may be useful for ensuring reproducible builds, to use the exact same set of dependencies that were available when the package was published. It may also be useful if a newer version of a dependency is published that no longer builds on your system, or has other problems. The downside to using <b>--locked</b> is that you will not receive any fixes or updates to any dependency. Note that Cargo did not start publishing <b>Cargo.lock</b> files until version 1.37, which means packages published with prior versions will not have a <b>Cargo.lock</b> file available.</p> <h3>Configuration Discovery</h3>
<p>This command operates on system or user level, not project level. This means that the local <i>configuration discovery</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html#hierarchical-structure&gt; is ignored. Instead, the configuration discovery begins at <b>$CARGO_HOME/config.toml</b>. If the package is installed with <b>--path $PATH</b>, the local configuration will be used, beginning discovery at <b>$PATH/.cargo/config.toml</b>.</p> <h2>OPTIONS</h2> <h3>Install Options</h3>
<p><b>--vers</b> <i>version</i>, <b>--version</b> <i>version</i></p>
<p>Specify a version to install. This may be a <i>version</i> <i>requirement</i> &lt;https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html&gt;, like <b>~1.2</b>, to have Cargo select the newest version from the given requirement. If the version does not have a requirement operator (such as <b>^</b> or <b>~</b>), then it must be in the form <i>MAJOR.MINOR.PATCH</i>, and will install exactly that version; it is <i>not</i> treated as a caret requirement like Cargo dependencies are.</p>
<p><b>--git</b> <i>url</i></p>
<p>Git URL to install the specified crate from.</p>
<p><b>--branch</b> <i>branch</i></p>
<p>Branch to use when installing from git.</p>
<p><b>--tag</b> <i>tag</i></p>
<p>Tag to use when installing from git.</p>
<p><b>--rev</b> <i>sha</i></p>
<p>Specific commit to use when installing from git.</p>
<p><b>--path</b> <i>path</i></p>
<p>Filesystem path to local crate to install from.</p>
<p><b>--list</b></p>
<p>List all installed packages and their versions.</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>(unstable) Perform all checks without installing.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force overwriting existing crates or binaries. This can be used if a package has installed a binary with the same name as another package. This is also useful if something has changed on the system that you want to rebuild with, such as a newer version of <b>rustc</b>.</p>
<p><b>--no-track</b></p>
<p>By default, Cargo keeps track of the installed packages with a metadata file stored in the installation root directory. This flag tells Cargo not to use or create that file. With this flag, Cargo will refuse to overwrite any existing files unless the <b>--force</b> flag is used. This also disables Cargo’s ability to protect against multiple concurrent invocations of Cargo installing at the same time.</p>
<p><b>--bin</b> <i>name</i>…</p>
<p>Install only the specified binary.</p>
<p><b>--bins</b></p>
<p>Install all binaries. This is the default behavior.</p>
<p><b>--example</b> <i>name</i>…</p>
<p>Install only the specified example.</p>
<p><b>--examples</b></p>
<p>Install all examples.</p>
<p><b>--root</b> <i>dir</i></p>
<p>Directory to install packages into.</p>
<p><b>--registry</b> <i>registry</i></p>
<p>Name of the registry to use. Registry names are defined in <i>Cargo config</i> <i>files</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. If not specified, the default registry is used, which is defined by the <b>registry.default</b> config key which defaults to <b>crates-io</b>.</p>
<p><b>--index</b> <i>index</i></p>
<p>The URL of the registry index to use.</p> <h3>Feature Selection</h3>
<p>The feature flags allow you to control which features are enabled. When no feature options are given, the <b>default</b> feature is activated for every selected package.</p>
<p>See <i>the features documentation</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#command-line-feature-options&gt; for more details.</p>
<p><b>-F</b> <i>features</i>, <b>--features</b> <i>features</i></p>
<p>Space or comma separated list of features to activate. Features of workspace members may be enabled with <b>package-name/feature-name</b> syntax. This flag may be specified multiple times, which enables all specified features.</p>
<p><b>--all-features</b></p>
<p>Activate all available features of all selected packages.</p>
<p><b>--no-default-features</b></p>
<p>Do not activate the <b>default</b> feature of the selected packages.</p> <h3>Compilation Options</h3>
<p><b>--target</b> <i>triple</i></p>
<p>Install for the specified target architecture. The default is the host architecture. The general format of the triple is <b>&lt;arch&gt;&lt;sub&gt;-&lt;vendor&gt;-&lt;sys&gt;-&lt;abi&gt;</b>.</p><p>Possible values:</p>

<p>•Any supported target in <b>rustc --print target-list</b>.</p>

<p>•<b>&quot;host-tuple&quot;</b>, which will internally be substituted by the host’s target. This can be particularly useful if you’re cross-compiling some crates, and don’t want to specify your host’s machine as a target (for instance, an <b>xtask</b> in a shared project that may be worked on by many hosts).</p>

<p>•A path to a custom target specification. See <i>Custom Target Lookup Path</i> &lt;https://doc.rust-lang.org/rustc/targets/custom.html#custom-target-lookup-path&gt; for more information.</p>
<p>This may also be specified with the <b>build.target</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p>Note that specifying this flag makes Cargo run in a different mode where the target artifacts are placed in a separate directory. See the <i>build cache</i> &lt;https://doc.rust-lang.org/cargo/reference/build-cache.html&gt; documentation for more details.</p> <p><b>--target-dir</b> <i>directory</i></p>
<p>Directory for all generated artifacts and intermediate files. May also be specified with the <b>CARGO_TARGET_DIR</b> environment variable, or the <b>build.target-dir</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. Defaults to a new temporary folder located in the temporary directory of the platform.</p><p>When using <b>--path</b>, by default it will use <b>target</b> directory in the workspace of the local crate unless <b>--target-dir</b> is specified.</p> <p><b>--debug</b></p>
<p>Build with the <b>dev</b> profile instead of the <b>release</b> profile. See also the <b>--profile</b> option for choosing a specific profile by name.</p>
<p><b>--profile</b> <i>name</i></p>
<p>Install with the given profile. See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/profiles.html&gt; for more details on profiles.</p>
<p><b>--timings</b></p>
<p>Output information how long each compilation takes, and track concurrency information over time.</p><p>A file <b>cargo-timing.html</b> will be written to the <b>target/cargo-timings</b> directory at the end of the build. An additional report with a timestamp in its filename is also written if you want to look at a previous run. These reports are suitable for human consumption only, and do not provide machine-readable timing data.</p> <h3>Manifest Options</h3>
<p><b>--ignore-rust-version</b></p>
<p>Ignore <b>rust-version</b> specification in packages.</p>
<p><b>--locked</b></p>
<p>Asserts that the exact same dependencies and versions are used as when the existing <b>Cargo.lock</b> file was originally generated. Cargo will exit with an error when either of the following scenarios arises:</p>
<p>•The lock file is missing.</p>

<p>•Cargo attempted to change the lock file due to a different dependency resolution.</p>
<p>It may be used in environments where deterministic builds are desired, such as in CI pipelines.</p> <p><b>--offline</b></p>
<p>Prevents Cargo from accessing the network for any reason. Without this flag, Cargo will stop with an error if it needs to access the network and the network is not available. With this flag, Cargo will attempt to proceed without the network if possible.</p><p>Beware that this may result in different dependency resolution than online mode. Cargo will restrict itself to crates that are downloaded locally, even if there might be a newer version as indicated in the local copy of the index. See the <b><a href="/docs/linux/man/1-cargo-fetch/">cargo-fetch</a></b>(1) command to download dependencies before going offline.</p>
<p>May also be specified with the <b>net.offline</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <p><b>--frozen</b></p>
<p>Equivalent to specifying both <b>--locked</b> and <b>--offline</b>.</p> <h3>Miscellaneous Options</h3>
<p><b>-j</b> <i>N</i>, <b>--jobs</b> <i>N</i></p>
<p>Number of parallel jobs to run. May also be specified with the <b>build.jobs</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. Defaults to the number of logical CPUs. If negative, it sets the maximum number of parallel jobs to the number of logical CPUs plus provided value. If a string <b>default</b> is provided, it sets the value back to defaults. Should not be 0.</p>
<p><b>--keep-going</b></p>
<p>Build as many crates in the dependency graph as possible, rather than aborting the build on the first one that fails to build.</p><p>For example if the current package depends on dependencies <b>fails</b> and <b>works</b>, one of which fails to build, <b>cargo install -j1</b> may or may not build the one that succeeds (depending on which one of the two builds Cargo picked to run first), whereas <b>cargo install -j1 --keep-going</b> would definitely run both builds, even if the one run first fails.</p> <h3>Display Options</h3>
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

<p>•<b>json-render-diagnostics</b>: Instruct Cargo to not include rustc diagnostics in JSON messages printed, but instead Cargo itself should render the JSON diagnostics coming from rustc. Cargo’s own JSON diagnostics and others coming from rustc are still emitted. Cannot be used with <b>human</b> or <b>short</b>.</p> <h3>Common Options</h3>
<p><b>+</b><i>toolchain</i></p>
<p>If Cargo has been installed with rustup, and the first argument to <b>cargo</b> begins with <b>+</b>, it will be interpreted as a rustup toolchain name (such as <b>+stable</b> or <b>+nightly</b>). See the <i>rustup documentation</i> &lt;https://rust-lang.github.io/rustup/overrides.html&gt; for more information about how toolchain overrides work.</p>
<p><b>--config</b> <i>KEY=VALUE</i> or <i>PATH</i></p>
<p>Overrides a Cargo configuration value. The argument should be in TOML syntax of <b>KEY=VALUE</b>, or provided as a path to an extra configuration file. This flag may be specified multiple times. See the <i>command-line overrides section</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html#command-line-overrides&gt; for more information.</p>
<p><b>-C</b> <i>PATH</i></p>
<p>Changes the current working directory before executing any specified operations. This affects things like where cargo looks by default for the project manifest (<b>Cargo.toml</b>), as well as the directories searched for discovering <b>.cargo/config.toml</b>, for example. This option must appear before the command name, for example <b>cargo -C path/to/my-project build</b>.</p><p>This option is only available on the <i>nightly</i> <i>channel</i> &lt;https://doc.rust-lang.org/book/appendix-07-nightly-rust.html&gt; and requires the <b>-Z unstable-options</b> flag to enable (see <i>#10098</i> &lt;https://github.com/rust-lang/cargo/issues/10098&gt;).</p> <p><b>-h</b>, <b>--help</b></p>
<p>Prints help information.</p>
<p><b>-Z</b> <i>flag</i></p>
<p>Unstable (nightly-only) flags to Cargo. Run <b>cargo -Z help</b> for details.</p> <h2>ENVIRONMENT</h2>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/environment-variables.html&gt; for details on environment variables that Cargo reads.</p> <h2>EXIT STATUS</h2>
<p>•<b>0</b>: Cargo succeeded.</p>

<p>•<b>101</b>: Cargo failed to complete.</p> <h2>EXAMPLES</h2>
<p>1.Install or upgrade a package from crates.io:</p> <pre>cargo install ripgrep</pre> 
<p>2.Install or reinstall the package in the current directory:</p> <pre>cargo install --path .</pre> 
<p>3.View the list of installed packages:</p> <pre>cargo install --list</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-uninstall/">cargo-uninstall</a></b>(1), <b><a href="/docs/linux/man/1-cargo-search/">cargo-search</a></b>(1), <b><a href="/docs/linux/man/1-cargo-publish/">cargo-publish</a></b>(1)</p>
