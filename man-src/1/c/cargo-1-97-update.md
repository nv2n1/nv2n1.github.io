---
title: "cargo-1.97-update(1)"
name: "cargo-1-97-update"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-97-update/"
description: "cargo-update – Update dependencies as recorded in the local lock file"
---

<p>cargo-update – Update dependencies as recorded in the local lock file</p> <h2>SYNOPSIS</h2>
<pre><code>cargo update [options] spec</code></pre><h2>DESCRIPTION</h2>
<p>This command will update dependencies in the <b>Cargo.lock</b> file to the latest version. If the <b>Cargo.lock</b> file does not exist, it will be created with the latest available versions.</p> <h2>OPTIONS</h2> <h3>Update Options</h3>
<p><i>spec</i>…</p>
<p>Update only the specified packages. This flag may be specified multiple times. See <b><a href="/docs/linux/man/1-cargo-pkgid/">cargo-pkgid</a></b>(1) for the SPEC format.</p><p>If packages are specified with <i>spec</i>, then a conservative update of the lockfile will be performed. This means that only the dependency specified by SPEC will be updated. Its transitive dependencies will be updated only if SPEC cannot be updated without updating dependencies. All other dependencies will remain locked at their currently recorded versions.</p>
<p>If <i>spec</i> is not specified, all dependencies are updated.</p> <p><b>--recursive</b></p>
<p>When used with <i>spec</i>, dependencies of <i>spec</i> are forced to update as well. Cannot be used with <b>--precise</b>.</p>
<p><b>--precise</b> <i>precise</i></p>
<p>When used with <i>spec</i>, allows you to specify a specific version number to set the package to. If the package comes from a git repository, this can be a git revision (such as a SHA hash or tag).</p><p>While not recommended, you can specify a yanked version of a package. When possible, try other non-yanked SemVer-compatible versions or seek help from the maintainers of the package.</p>
<p>A compatible <b>pre-release</b> version can also be specified even when the version requirement in <b>Cargo.toml</b> doesn’t contain any pre-release identifier (nightly only).</p> <p><b>--breaking</b> <i>directory</i></p>
<p>Update <i>spec</i> to latest SemVer-breaking version.</p><p>Version requirements will be modified to allow this update.</p>
<p>This only applies to dependencies when</p>

<p>•The package is a dependency of a workspace member</p>

<p>•The dependency is not renamed</p>

<p>•A SemVer-incompatible version is available</p>

<p>•The “SemVer operator” is used (<b>^</b> which is the default)</p>
<p>This option is unstable and available only on the <i>nightly channel</i> &lt;https://doc.rust-lang.org/book/appendix-07-nightly-rust.html&gt; and requires the <b>-Z unstable-options</b> flag to enable. See &lt;https://github.com/rust-lang/cargo/issues/12425&gt; for more information.</p> <p><b>-w</b>, <b>--workspace</b></p>
<p>Attempt to update only packages defined in the workspace. Other packages are updated only if they don’t already exist in the lockfile. This option is useful for updating <b>Cargo.lock</b> after you’ve changed version numbers in <b>Cargo.toml</b>.</p>
<p><b>--dry-run</b></p>
<p>Displays what would be updated, but doesn’t actually write the lockfile.</p> <h3>Display Options</h3>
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
<p>1.Update all dependencies in the lockfile:</p> <pre>cargo update</pre> 
<p>2.Update only specific dependencies:</p> <pre>cargo update foo bar</pre> 
<p>3.Set a specific dependency to a specific version:</p> <pre>cargo update foo --precise 1.2.3</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-generate-lockfile/">cargo-generate-lockfile</a></b>(1)</p>
