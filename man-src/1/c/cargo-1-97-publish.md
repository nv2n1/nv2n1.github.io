---
title: "cargo-1.97-publish(1)"
name: "cargo-1-97-publish"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-97-publish/"
description: "cargo-publish – Upload a package to the registry"
---

<p>cargo-publish – Upload a package to the registry</p> <h2>SYNOPSIS</h2>
<pre><code>cargo publish [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command will create a distributable, compressed <b>.crate</b> file with the source code of the package in the current directory and upload it to a registry. The default registry is &lt;https://crates.io&gt;. This performs the following steps:</p>

<p>1.Performs a few checks, including:</p>
<p>•Checks the <b>package.publish</b> key in the manifest for restrictions on which registries you are allowed to publish to.</p> 
<p>2.Create a <b>.crate</b> file by following the steps in <b><a href="/docs/linux/man/1-cargo-package/">cargo-package</a></b>(1).</p>

<p>3.Upload the crate to the registry. The server will perform additional checks on the crate.</p>

<p>4.The client will poll waiting for the package to appear in the index, and may timeout. In that case, you will need to check for completion manually. This timeout does not affect the upload.</p>
<p>This command requires you to be authenticated using <b><a href="/docs/linux/man/1-cargo-login/">cargo-login</a></b>(1) or environment variables of the <i></i><b><i>registry.token</i></b><i></i> &lt;https://doc.rust-lang.org/cargo/reference/config.html#registrytoken&gt; and <i></i><b><i>registries.&lt;name&gt;.token</i></b><i></i> &lt;https://doc.rust-lang.org/cargo/reference/config.html#registriesnametoken&gt; config fields.</p>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/publishing.html&gt; for more details about packaging and publishing.</p> <h2>OPTIONS</h2> <h3>Publish Options</h3>
<p><b>--dry-run</b></p>
<p>Perform all checks without uploading.</p>
<p><b>--no-verify</b></p>
<p>Don’t verify the contents by building them.</p>
<p><b>--allow-dirty</b></p>
<p>Allow working directories with uncommitted VCS changes to be packaged.</p>
<p><b>--index</b> <i>index</i></p>
<p>The URL of the registry index to use.</p>
<p><b>--registry</b> <i>registry</i></p>
<p>Name of the registry to publish to. Registry names are defined in <i>Cargo</i> <i>config files</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. If not specified, and there is a <i></i><b><i>package.publish</i></b><i></i> &lt;https://doc.rust-lang.org/cargo/reference/manifest.html#the-publish-field&gt; field in <b>Cargo.toml</b> with a single registry, then it will publish to that registry. Otherwise it will use the default registry, which is defined by the <i></i><b><i>registry.default</i></b><i></i> &lt;https://doc.rust-lang.org/cargo/reference/config.html#registrydefault&gt; config key which defaults to <b>crates-io</b>.</p> <h3>Package Selection</h3>
<p>By default, when no package selection options are given, the packages selected depend on the selected manifest file (based on the current working directory if <b>--manifest-path</b> is not given). If the manifest is the root of a workspace then the workspaces default members are selected, otherwise only the package defined by the manifest will be selected.</p>
<p>The default members of a workspace can be set explicitly with the <b>workspace.default-members</b> key in the root manifest. If this is not set, a virtual workspace will include all workspace members (equivalent to passing <b>--workspace</b>), and a non-virtual workspace will include only the root crate itself.</p>
<p><b>-p</b> <i>spec</i>…, <b>--package</b> <i>spec</i>…</p>
<p>Publish only the specified packages. See <b><a href="/docs/linux/man/1-cargo-pkgid/">cargo-pkgid</a></b>(1) for the SPEC format. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p>
<p><b>--workspace</b></p>
<p>Publish all members in the workspace.</p>
<p><b>--all</b></p>
<p>Deprecated alias for <b>--workspace</b>.</p>
<p><b>--exclude</b> <i>SPEC</i>…</p>
<p>Exclude the specified packages. Must be used in conjunction with the <b>--workspace</b> flag. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p> <h3>Compilation Options</h3>
<p><b>--target</b> <i>triple</i></p>
<p>Publish for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the triple is <b>&lt;arch&gt;&lt;sub&gt;-&lt;vendor&gt;-&lt;sys&gt;-&lt;abi&gt;</b>.</p><p>Possible values:</p>

<p>•Any supported target in <b>rustc --print target-list</b>.</p>

<p>•<b>&quot;host-tuple&quot;</b>, which will internally be substituted by the host’s target. This can be particularly useful if you’re cross-compiling some crates, and don’t want to specify your host’s machine as a target (for instance, an <b>xtask</b> in a shared project that may be worked on by many hosts).</p>

<p>•A path to a custom target specification. See <i>Custom Target Lookup Path</i> &lt;https://doc.rust-lang.org/rustc/targets/custom.html#custom-target-lookup-path&gt; for more information.</p>
<p>This may also be specified with the <b>build.target</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p>Note that specifying this flag makes Cargo run in a different mode where the target artifacts are placed in a separate directory. See the <i>build cache</i> &lt;https://doc.rust-lang.org/cargo/reference/build-cache.html&gt; documentation for more details.</p> <p><b>--target-dir</b> <i>directory</i></p>
<p>Directory for all generated artifacts and intermediate files. May also be specified with the <b>CARGO_TARGET_DIR</b> environment variable, or the <b>build.target-dir</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. Defaults to <b>target</b> in the root of the workspace.</p> <h3>Feature Selection</h3>
<p>The feature flags allow you to control which features are enabled. When no feature options are given, the <b>default</b> feature is activated for every selected package.</p>
<p>See <i>the features documentation</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#command-line-feature-options&gt; for more details.</p>
<p><b>-F</b> <i>features</i>, <b>--features</b> <i>features</i></p>
<p>Space or comma separated list of features to activate. Features of workspace members may be enabled with <b>package-name/feature-name</b> syntax. This flag may be specified multiple times, which enables all specified features.</p>
<p><b>--all-features</b></p>
<p>Activate all available features of all selected packages.</p>
<p><b>--no-default-features</b></p>
<p>Do not activate the <b>default</b> feature of the selected packages.</p> <h3>Manifest Options</h3>
<p><b>--manifest-path</b> <i>path</i></p>
<p>Path to the <b>Cargo.toml</b> file. By default, Cargo searches for the <b>Cargo.toml</b> file in the current directory or any parent directory.</p>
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
<p>Build as many crates in the dependency graph as possible, rather than aborting the build on the first one that fails to build.</p><p>For example if the current package depends on dependencies <b>fails</b> and <b>works</b>, one of which fails to build, <b>cargo publish -j1</b> may or may not build the one that succeeds (depending on which one of the two builds Cargo picked to run first), whereas <b>cargo publish -j1 --keep-going</b> would definitely run both builds, even if the one run first fails.</p> <h3>Display Options</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Use verbose output. May be specified twice for “very verbose” output which includes extra output such as dependency warnings and build script output. May also be specified with the <b>term.verbose</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Do not print cargo log messages. May also be specified with the <b>term.quiet</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p><b>--color</b> <i>when</i></p>
<p>Control when colored output is used. Valid values:</p>
<p>•<b>auto</b> (default): Automatically detect if color support is available on the terminal.</p>

<p>•<b>always</b>: Always display colors.</p>

<p>•<b>never</b>: Never display colors.</p>
<p>May also be specified with the <b>term.color</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <h3>Common Options</h3>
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
<p>1.Publish the current package:</p> <pre>cargo publish</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-package/">cargo-package</a></b>(1), <b><a href="/docs/linux/man/1-cargo-login/">cargo-login</a></b>(1)</p>
