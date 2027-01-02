---
title: "cargo-1.96-login(1)"
name: "cargo-1-96-login"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-96-login/"
description: "cargo-login – Log in to a registry"
---

<p>cargo-login – Log in to a registry</p> <h2>SYNOPSIS</h2>
<pre><code>cargo login [options] [-- args]</code></pre><h2>DESCRIPTION</h2>
<p>This command will run a credential provider to save a token so that commands that require authentication, such as <b><a href="/docs/linux/man/1-cargo-publish/">cargo-publish</a></b>(1), will be automatically authenticated.</p>
<p>All the arguments following the two dashes (<b>--</b>) are passed to the credential provider.</p>
<p>For the default <b>cargo:token</b> credential provider, the token is saved in <b>$CARGO_HOME/credentials.toml</b>. <b>CARGO_HOME</b> defaults to <b>.cargo</b> in your home directory.</p>
<p>If a registry has a credential-provider specified, it will be used. Otherwise, the providers from the config value <b>registry.global-credential-providers</b> will be attempted, starting from the end of the list.</p>
<p>The <i>token</i> will be read from stdin.</p>
<p>The API token for crates.io may be retrieved from &lt;https://crates.io/me&gt;.</p>
<p>Take care to keep the token secret, it should not be shared with anyone else.</p> <h2>OPTIONS</h2> <h3>Login Options</h3>
<p><b>--registry</b> <i>registry</i></p>
<p>Name of the registry to use. Registry names are defined in <i>Cargo config</i> <i>files</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. If not specified, the default registry is used, which is defined by the <b>registry.default</b> config key which defaults to <b>crates-io</b>.</p> <h3>Display Options</h3>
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
<p>1.Save the token for the default registry:</p> <pre>cargo login</pre> 
<p>2.Save the token for a specific registry:</p> <pre>cargo login --registry my-registry</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b>cargo-logout</b>(1), <b><a href="/docs/linux/man/1-cargo-publish/">cargo-publish</a></b>(1)</p>
