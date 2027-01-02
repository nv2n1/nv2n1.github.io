---
title: "cargo-1.96-yank(1)"
name: "cargo-1-96-yank"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-96-yank/"
description: "cargo-yank – Remove a pushed crate from the index"
---

<p>cargo-yank – Remove a pushed crate from the index</p> <h2>SYNOPSIS</h2>
<pre><code>cargo yank [options] crate@version
cargo yank [options] --version version [crate]</code></pre><h2>DESCRIPTION</h2>
<p>The yank command removes a previously published crate’s version from the server’s index. This command does not delete any data, and the crate will still be available for download via the registry’s download link.</p>
<p>Cargo will not use a yanked version for any new project or checkout without a pre-existing lockfile, and will generate an error if there are no longer any compatible versions for your crate.</p>
<p>This command requires you to be authenticated with either the <b>--token</b> option or using <b><a href="/docs/linux/man/1-cargo-login/">cargo-login</a></b>(1).</p>
<p>If the crate name is not specified, it will use the package name from the current directory.</p> <h3>How yank works</h3>
<p>For example, the <b>foo</b> crate published version <b>1.5.0</b> and another crate <b>bar</b> declared a dependency on version <b>foo = &quot;1.5&quot;</b>. Now <b>foo</b> releases a new, but not semver compatible, version <b>2.0.0</b>, and finds a critical issue with <b>1.5.0</b>. If <b>1.5.0</b> is yanked, no new project or checkout without an existing lockfile will be able to use crate <b>bar</b> as it relies on <b>1.5</b>.</p>
<p>In this case, the maintainers of <b>foo</b> should first publish a semver compatible version such as <b>1.5.1</b> prior to yanking <b>1.5.0</b> so that <b>bar</b> and all projects that depend on <b>bar</b> will continue to work.</p>
<p>As another example, consider a crate <b>bar</b> with published versions <b>1.5.0</b>, <b>1.5.1</b>, <b>1.5.2</b>, <b>2.0.0</b> and <b>3.0.0</b>. The following table identifies the versions cargo could use in the absence of a lockfile for different SemVer requirements, following a given release being yanked:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Yanked Version / SemVer requirement</td> <td style="vertical-align: top;"><b>bar = &quot;1.5.0&quot;</b></td> <td style="vertical-align: top;"><b>bar = &quot;=1.5.0&quot;</b></td> <td style="vertical-align: top;"><b>bar = &quot;2.0.0&quot;</b></td> </tr> <tr> <td style="vertical-align: top;"><b>1.5.0</b></td> <td style="vertical-align: top;">Use either <b>1.5.1</b> or <b>1.5.2</b></td> <td style="vertical-align: top;"><b>Return Error</b></td> <td style="vertical-align: top;">Use <b>2.0.0</b></td> </tr> <tr> <td style="vertical-align: top;"><b>1.5.1</b></td> <td style="vertical-align: top;">Use either <b>1.5.0</b> or <b>1.5.2</b></td> <td style="vertical-align: top;">Use <b>1.5.0</b></td> <td style="vertical-align: top;">Use <b>2.0.0</b></td> </tr> <tr> <td style="vertical-align: top;"><b>2.0.0</b></td> <td style="vertical-align: top;">Use either <b>1.5.0</b>, <b>1.5.1</b> or <b>1.5.2</b></td> <td style="vertical-align: top;">Use <b>1.5.0</b></td> <td style="vertical-align: top;"><b>Return Error</b></td> </tr>
</table>
 <h3>When to yank</h3>
<p>Crates should only be yanked in exceptional circumstances, for example, an accidental publish, unintentional SemVer breakages, or a significantly broken and unusable crate. In the case of security vulnerabilities, <i>RustSec</i> &lt;https://rustsec.org/&gt; is typically a less disruptive mechanism to inform users and encourage them to upgrade, and avoids the possibility of significant downstream disruption irrespective of susceptibility to the vulnerability in question.</p>
<p>A common workflow is to yank a crate having already published a semver compatible version, to reduce the probability of preventing dependent crates from compiling.</p>
<p>When addressing copyright, licensing, or personal data issues with a published crate, simply yanking it may not suffice. In such cases, contact the maintainers of the registry you used. For crates.io, refer to their <i>policies</i> &lt;https://crates.io/policies&gt; and contact them at &lt;help@crates.io&gt;.</p>
<p>If credentials have been leaked, the recommended course of action is to revoke them immediately. Once a crate has been published, it is impossible to determine if the leaked credentials have been copied. Yanking only prevents Cargo from selecting this version when resolving dependencies by default. Existing lock files or direct downloads are not affected, so yanking cannot stop further spreading of the leaked credentials.</p> <h2>OPTIONS</h2> <h3>Yank Options</h3>
<p><b>--vers</b> <i>version</i>, <b>--version</b> <i>version</i></p>
<p>The version to yank or un-yank.</p>
<p><b>--undo</b></p>
<p>Undo a yank, putting a version back into the index.</p>
<p><b>--token</b> <i>token</i></p>
<p>API token to use when authenticating. This overrides the token stored in the credentials file (which is created by <b><a href="/docs/linux/man/1-cargo-login/">cargo-login</a></b>(1)).</p><p><i>Cargo config</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt; environment variables can be used to override the tokens stored in the credentials file. The token for crates.io may be specified with the <b>CARGO_REGISTRY_TOKEN</b> environment variable. Tokens for other registries may be specified with environment variables of the form <b>CARGO_REGISTRIES_NAME_TOKEN</b> where <b>NAME</b> is the name of the registry in all capital letters.</p> <p><b>--index</b> <i>index</i></p>
<p>The URL of the registry index to use.</p>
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
<p>1.Yank a crate from the index:</p> <pre>cargo yank foo@1.0.7</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-login/">cargo-login</a></b>(1), <b><a href="/docs/linux/man/1-cargo-publish/">cargo-publish</a></b>(1)</p>
