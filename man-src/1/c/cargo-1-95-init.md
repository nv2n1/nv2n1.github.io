---
title: "cargo-1.95-init(1)"
name: "cargo-1-95-init"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-95-init/"
description: "cargo-init – Create a new Cargo package in an existing directory"
---

<p>cargo-init – Create a new Cargo package in an existing directory</p> <h2>SYNOPSIS</h2>
<pre><code>cargo init [options] [path]</code></pre><h2>DESCRIPTION</h2>
<p>This command will create a new Cargo manifest in the current directory. Give a path as an argument to create in the given directory.</p>
<p>If there are typically-named Rust source files already in the directory, those will be used. If not, then a sample <b>src/main.rs</b> file will be created, or <b>src/lib.rs</b> if <b>--lib</b> is passed.</p>
<p>If the directory is not already in a VCS repository, then a new repository is created (see <b>--vcs</b> below).</p>
<p>See <b><a href="/docs/linux/man/1-cargo-new/">cargo-new</a></b>(1) for a similar command which will create a new package in a new directory.</p> <h2>OPTIONS</h2> <h3>Init Options</h3>
<p><b>--bin</b></p>
<p>Create a package with a binary target (<b>src/main.rs</b>). This is the default behavior.</p>
<p><b>--lib</b></p>
<p>Create a package with a library target (<b>src/lib.rs</b>).</p>
<p><b>--edition</b> <i>edition</i></p>
<p>Specify the Rust edition to use. Default is 2024. Possible values: 2015, 2018, 2021, 2024</p>
<p><b>--name</b> <i>name</i></p>
<p>Set the package name. Defaults to the directory name.</p>
<p><b>--vcs</b> <i>vcs</i></p>
<p>Initialize a new VCS repository for the given version control system (git, hg, pijul, or fossil) or do not initialize any version control at all (none). If not specified, defaults to <b>git</b> or the configuration value <b>cargo-new.vcs</b>, or <b>none</b> if already inside a VCS repository.</p>
<p><b>--registry</b> <i>registry</i></p>
<p>This sets the <b>publish</b> field in <b>Cargo.toml</b> to the given registry name which will restrict publishing only to that registry.</p><p>Registry names are defined in <i>Cargo config files</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;. If not specified, the default registry defined by the <b>registry.default</b> config key is used. If the default registry is not set and <b>--registry</b> is not used, the <b>publish</b> field will not be set which means that publishing will not be restricted.</p> <h3>Display Options</h3>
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
<p>1.Create a binary Cargo package in the current directory:</p> <pre>cargo init</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-new/">cargo-new</a></b>(1)</p>
