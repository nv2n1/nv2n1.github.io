---
title: "cargo-1.95-add(1)"
name: "cargo-1-95-add"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-95-add/"
description: "cargo-add – Add dependencies to a Cargo.toml manifest file"
---

<p>cargo-add – Add dependencies to a Cargo.toml manifest file</p> <h2>SYNOPSIS</h2>
<pre><code>cargo add [options] crate…
cargo add [options] --path path
cargo add [options] --git url [crate…]</code></pre><h2>DESCRIPTION</h2>
<p>This command can add or modify dependencies.</p>
<p>The source for the dependency can be specified with:</p>

<p>•<i>crate</i><b>@</b><i>version</i>: Fetch from a registry with a version constraint of “<i>version</i>”</p>

<p>•<b>--path</b> <i>path</i>: Fetch from the specified <i>path</i></p>

<p>•<b>--git</b> <i>url</i>: Pull from a git repo at <i>url</i></p>
<p>If no source is specified, then a best effort will be made to select one, including:</p>

<p>•Existing dependencies in other tables (like <b>dev-dependencies</b>)</p>

<p>•Workspace members</p>

<p>•Latest release in the registry</p>
<p>When you add a package that is already present, the existing entry will be updated with the flags specified.</p>
<p>Upon successful invocation, the enabled (<b>+</b>) and disabled (<b>-</b>) <i>features</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html&gt; of the specified dependency will be listed in the command’s output.</p> <h2>OPTIONS</h2> <h3>Source options</h3>
<p><b>--git</b> <i>url</i></p>
<p><i>Git URL to add the specified crate from</i> &lt;https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#specifying-dependencies-from-git-repositories&gt;.</p>
<p><b>--branch</b> <i>branch</i></p>
<p>Branch to use when adding from git.</p>
<p><b>--tag</b> <i>tag</i></p>
<p>Tag to use when adding from git.</p>
<p><b>--rev</b> <i>sha</i></p>
<p>Specific commit to use when adding from git.</p>
<p><b>--path</b> <i>path</i></p>
<p><i>Filesystem path</i> &lt;https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#specifying-path-dependencies&gt; to local crate to add.</p>
<p><b>--base</b> <i>base</i></p>
<p>The <i>path base</i> &lt;https://doc.rust-lang.org/cargo/reference/unstable.html#path-bases&gt; to use when adding a local crate.</p><p><i>Unstable (nightly-only)</i> &lt;https://doc.rust-lang.org/cargo/reference/unstable.html#path-bases&gt;</p> <p><b>--registry</b> <i>registry</i></p>
<p>Name of the registry to use. Registry names are defined in <i>Cargo config</i> <i>files</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. If not specified, the default registry is used, which is defined by the <b>registry.default</b> config key which defaults to <b>crates-io</b>.</p> <h3>Section options</h3>
<p><b>--dev</b></p>
<p>Add as a <i>development dependency</i> &lt;https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#development-dependencies&gt;.</p>
<p><b>--build</b></p>
<p>Add as a <i>build dependency</i> &lt;https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#build-dependencies&gt;.</p>
<p><b>--target</b> <i>target</i></p>
<p>Add as a dependency to the <i>given target platform</i> &lt;https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#platform-specific-dependencies&gt;.</p><p>To avoid unexpected shell expansions, you may use quotes around each target, e.g., <b>--target 'cfg(unix)'</b>.</p> <h3>Dependency options</h3>
<p><b>--dry-run</b></p>
<p>Don’t actually write the manifest</p>
<p><b>--rename</b> <i>name</i></p>
<p><i>Rename</i> &lt;https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#renaming-dependencies-in-cargotoml&gt; the dependency.</p>
<p><b>--optional</b></p>
<p>Mark the dependency as <i>optional</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#optional-dependencies&gt;.</p>
<p><b>--no-optional</b></p>
<p>Mark the dependency as <i>required</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#optional-dependencies&gt;.</p>
<p><b>--public</b></p>
<p>Mark the dependency as public.</p><p>The dependency can be referenced in your library’s public API.</p>
<p><i>Unstable (nightly-only)</i> &lt;https://doc.rust-lang.org/cargo/reference/unstable.html#public-dependency&gt;</p> <p><b>--no-public</b></p>
<p>Mark the dependency as private.</p><p>While you can use the crate in your implementation, it cannot be referenced in your public API.</p>
<p><i>Unstable (nightly-only)</i> &lt;https://doc.rust-lang.org/cargo/reference/unstable.html#public-dependency&gt;</p> <p><b>--no-default-features</b></p>
<p>Disable the <i>default features</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#dependency-features&gt;.</p>
<p><b>--default-features</b></p>
<p>Re-enable the <i>default features</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#dependency-features&gt;.</p>
<p><b>-F</b> <i>features</i>, <b>--features</b> <i>features</i></p>
<p>Space or comma separated list of <i>features to</i> <i>activate</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#dependency-features&gt;. When adding multiple crates, the features for a specific crate may be enabled with <b>package-name/feature-name</b> syntax. This flag may be specified multiple times, which enables all specified features.</p> <h3>Display Options</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Use verbose output. May be specified twice for “very verbose” output which includes extra output such as dependency warnings and build script output. May also be specified with the <b>term.verbose</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Do not print cargo log messages. May also be specified with the <b>term.quiet</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p>
<p><b>--color</b> <i>when</i></p>
<p>Control when colored output is used. Valid values:</p>
<p>•<b>auto</b> (default): Automatically detect if color support is available on the terminal.</p>

<p>•<b>always</b>: Always display colors.</p>

<p>•<b>never</b>: Never display colors.</p>
<p>May also be specified with the <b>term.color</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <h3>Manifest Options</h3>
<p><b>--manifest-path</b> <i>path</i></p>
<p>Path to the <b>Cargo.toml</b> file. By default, Cargo searches for the <b>Cargo.toml</b> file in the current directory or any parent directory.</p>
<p><b>-p</b> <i>spec</i>, <b>--package</b> <i>spec</i></p>
<p>Add dependencies to only the specified package.</p>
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
<p>Unstable (nightly-only) flags to Cargo. Run <b>cargo -Z help</b> for details.</p> <h2>ENVIRONMENT</h2>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/environment-variables.html&gt; for details on environment variables that Cargo reads.</p> <h2>EXIT STATUS</h2>
<p>•<b>0</b>: Cargo succeeded.</p>

<p>•<b>101</b>: Cargo failed to complete.</p> <h2>EXAMPLES</h2>
<p>1.Add <b>regex</b> as a dependency</p> <pre>cargo add regex</pre> 
<p>2.Add <b>trybuild</b> as a dev-dependency</p> <pre>cargo add --dev trybuild</pre> 
<p>3.Add an older version of <b>nom</b> as a dependency</p> <pre>cargo add nom@5</pre> 
<p>4.Add support for serializing data structures to json with <b>derive</b>s</p> <pre>cargo add serde serde_json -F serde/derive</pre> 
<p>5.Add <b>windows</b> as a platform specific dependency on <b>cfg(windows)</b></p> <pre>cargo add windows --target 'cfg(windows)'</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b>cargo-remove</b>(1)</p>
