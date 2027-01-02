---
title: "cargo-1.96-vendor(1)"
name: "cargo-1-96-vendor"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-96-vendor/"
description: "cargo-vendor – Vendor all dependencies locally"
---

<p>cargo-vendor – Vendor all dependencies locally</p> <h2>SYNOPSIS</h2>
<pre><code>cargo vendor [options] [path]</code></pre><h2>DESCRIPTION</h2>
<p>This cargo subcommand will vendor all crates.io and git dependencies for a project into the specified directory at <b>&lt;path&gt;</b>. After this command completes the vendor directory specified by <b>&lt;path&gt;</b> will contain all remote sources from dependencies specified. Additional manifests beyond the default one can be specified with the <b>-s</b> option.</p>
<p>The configuration necessary to use the vendored sources would be printed to stdout after <b>cargo vendor</b> completes the vendoring process. You will need to add or redirect it to your Cargo configuration file, which is usually <b>.cargo/config.toml</b> locally for the current package.</p>
<p>Cargo treats vendored sources as read-only as it does to registry and git sources. If you intend to modify a crate from a remote source, use <b>[patch]</b> or a <b>path</b> dependency pointing to a local copy of that crate. Cargo will then correctly handle the crate on incremental rebuilds, as it knows that it is no longer a read-only dependency.</p> <h2>OPTIONS</h2> <h3>Vendor Options</h3>
<p><b>-s</b> <i>manifest</i>, <b>--sync</b> <i>manifest</i></p>
<p>Specify an extra <b>Cargo.toml</b> manifest to workspaces which should also be vendored and synced to the output. May be specified multiple times.</p>
<p><b>--no-delete</b></p>
<p>Don’t delete the “vendor” directory when vendoring, but rather keep all existing contents of the vendor directory</p>
<p><b>--respect-source-config</b></p>
<p>Instead of ignoring <b>[source]</b> configuration by default in <b>.cargo/config.toml</b> read it and use it when downloading crates from crates.io, for example</p>
<p><b>--versioned-dirs</b></p>
<p>Normally versions are only added to disambiguate multiple versions of the same package. This option causes all directories in the “vendor” directory to be versioned, which makes it easier to track the history of vendored packages over time, and can help with the performance of re-vendoring when only a subset of the packages have changed.</p> <h3>Manifest Options</h3>
<p><b>--manifest-path</b> <i>path</i></p>
<p>Path to the <b>Cargo.toml</b> file. By default, Cargo searches for the <b>Cargo.toml</b> file in the current directory or any parent directory.</p>
<p><b>--locked</b></p>
<p>Asserts that the exact same dependencies and versions are used as when the existing <b>Cargo.lock</b> file was originally generated. Cargo will exit with an error when either of the following scenarios arises:</p>
<p>•The lock file is missing.</p>

<p>•Cargo attempted to change the lock file due to a different dependency resolution.</p>
<p>It may be used in environments where deterministic builds are desired, such as in CI pipelines.</p> <p><b>--offline</b></p>
<p>Prevents Cargo from accessing the network for any reason. Without this flag, Cargo will stop with an error if it needs to access the network and the network is not available. With this flag, Cargo will attempt to proceed without the network if possible.</p><p>Beware that this may result in different dependency resolution than online mode. Cargo will restrict itself to crates that are downloaded locally, even if there might be a newer version as indicated in the local copy of the index. See the <b><a href="/docs/linux/man/1-cargo-fetch/">cargo-fetch</a></b>(1) command to download dependencies before going offline.</p>
<p>May also be specified with the <b>net.offline</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <p><b>--frozen</b></p>
<p>Equivalent to specifying both <b>--locked</b> and <b>--offline</b>.</p> <h3>Display Options</h3>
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
<p>1.Vendor all dependencies into a local “vendor” folder</p> <pre>cargo vendor</pre> 
<p>2.Vendor all dependencies into a local “third-party/vendor” folder</p> <pre>cargo vendor third-party/vendor</pre> 
<p>3.Vendor the current workspace as well as another to “vendor”</p> <pre>cargo vendor -s ../path/to/Cargo.toml</pre> 
<p>4.Vendor and redirect the necessary vendor configs to a config file.</p> <pre>cargo vendor &gt; path/to/my/cargo/config.toml</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1)</p>
