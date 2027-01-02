---
title: "cargo-1.95-pkgid(1)"
name: "cargo-1-95-pkgid"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-95-pkgid/"
description: "cargo-pkgid – Print a fully qualified package specification"
---

<p>cargo-pkgid – Print a fully qualified package specification</p> <h2>SYNOPSIS</h2>
<pre><code>cargo pkgid [options] [spec]</code></pre><h2>DESCRIPTION</h2>
<p>Given a <i>spec</i> argument, print out the fully qualified package ID specifier for a package or dependency in the current workspace. This command will generate an error if <i>spec</i> is ambiguous as to which package it refers to in the dependency graph. If no <i>spec</i> is given, then the specifier for the local package is printed.</p>
<p>This command requires that a lockfile is available and dependencies have been fetched.</p>
<p>A package specifier consists of a name, version, and source URL. You are allowed to use partial specifiers to succinctly match a specific package as long as it matches only one package. This specifier is also used by other parts in Cargo, such as <b><a href="/docs/linux/man/1-cargo-metadata/">cargo-metadata</a></b>(1) and <i>JSON messages</i> &lt;https://doc.rust-lang.org/cargo/reference/external-tools.html#json-messages&gt; emitted by Cargo.</p>
<p>The format of a <i>spec</i> can be one of the following:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">SPEC Structure</td> <td style="vertical-align: top;">Example SPEC</td> </tr> <tr> <td style="vertical-align: top;"><i>name</i></td> <td style="vertical-align: top;"><b>bitflags</b></td> </tr> <tr> <td style="vertical-align: top;"><i>name</i><b>@</b><i>version</i></td> <td style="vertical-align: top;"><b>bitflags@1.0.4</b></td> </tr> <tr> <td style="vertical-align: top;"><i>url</i></td> <td style="vertical-align: top;"><b>https://github.com/rust-lang/cargo</b></td> </tr> <tr> <td style="vertical-align: top;"><i>url</i><b>#</b><i>version</i></td> <td style="vertical-align: top;"><b>https://github.com/rust-lang/cargo#0.33.0</b></td> </tr> <tr> <td style="vertical-align: top;"><i>url</i><b>#</b><i>name</i></td> <td style="vertical-align: top;"><b>https://github.com/rust-lang/crates.io-index#bitflags</b></td> </tr> <tr> <td style="vertical-align: top;"><i>url</i><b>#</b><i>name</i><b>@</b><i>version</i></td> <td style="vertical-align: top;"><b>https://github.com/rust-lang/cargo#crates-io@0.21.0</b></td> </tr>
</table>

<p>The specification grammar can be found in chapter <i>Package ID Specifications</i> &lt;https://doc.rust-lang.org/cargo/reference/pkgid-spec.html&gt;.</p> <h2>OPTIONS</h2> <h3>Package Selection</h3>
<p><b>-p</b> <i>spec</i>, <b>--package</b> <i>spec</i></p>
<p>Get the package ID for the given package instead of the current package.</p> <h3>Display Options</h3>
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
<p>1.Retrieve package specification for <b>foo</b> package:</p> <pre>cargo pkgid foo</pre> 
<p>2.Retrieve package specification for version 1.0.0 of <b>foo</b>:</p> <pre>cargo pkgid foo@1.0.0</pre> 
<p>3.Retrieve package specification for <b>foo</b> from crates.io:</p> <pre>cargo pkgid https://github.com/rust-lang/crates.io-index#foo</pre> 
<p>4.Retrieve package specification for <b>foo</b> from a local package:</p> <pre>cargo pkgid file:///path/to/local/package#foo</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-generate-lockfile/">cargo-generate-lockfile</a></b>(1), <b><a href="/docs/linux/man/1-cargo-metadata/">cargo-metadata</a></b>(1), <i>Package ID Specifications</i> &lt;https://doc.rust-lang.org/cargo/reference/pkgid-spec.html&gt;, <i>JSON messages</i> &lt;https://doc.rust-lang.org/cargo/reference/external-tools.html#json-messages&gt;</p>
