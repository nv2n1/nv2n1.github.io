---
title: "cargo-1.97-package(1)"
name: "cargo-1-97-package"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-97-package/"
description: "cargo-package – Assemble the local package into a distributable tarball"
---

<p>cargo-package – Assemble the local package into a distributable tarball</p> <h2>SYNOPSIS</h2>
<pre><code>cargo package [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command will create a distributable, compressed <b>.crate</b> file with the source code of the package in the current directory. The resulting file will be stored in the <b>target/package</b> directory. This performs the following steps:</p>

<p>1.Load and check the current workspace, performing some basic checks.</p>
<p>•Path dependencies are not allowed unless they have a version key. Cargo will ignore the path key for dependencies in published packages. <b>dev-dependencies</b> do not have this restriction.</p> 
<p>2.Create the compressed <b>.crate</b> file.</p>
<p>•The original <b>Cargo.toml</b> file is rewritten and normalized.</p>

<p>•<b>[patch]</b>, <b>[replace]</b>, and <b>[workspace]</b> sections are removed from the manifest.</p>

<p>•<b>Cargo.lock</b> is always included. When missing, a new lock file will be generated unless the <b>--exclude-lockfile</b> flag is used. <b><a href="/docs/linux/man/1-cargo-install/">cargo-install</a></b>(1) will use the packaged lock file if the <b>--locked</b> flag is used.</p>

<p>•A <b>.cargo_vcs_info.json</b> file is included that contains information about the current VCS checkout hash if available, as well as a flag if the worktree is dirty.</p>

<p>•Symlinks are flattened to their target files.</p>

<p>•Files and directories are included or excluded based on rules mentioned in <i>the </i><b><i>[include]</i></b><i> and </i><b><i>[exclude]</i></b><i> fields</i> &lt;https://doc.rust-lang.org/cargo/reference/manifest.html#the-exclude-and-include-fields&gt;.</p> 
<p>3.Extract the <b>.crate</b> file and build it to verify it can build.</p>
<p>•This will rebuild your package from scratch to ensure that it can be built from a pristine state. The <b>--no-verify</b> flag can be used to skip this step.</p> 
<p>4.Check that build scripts did not modify any source files.</p>
<p>The list of files included can be controlled with the <b>include</b> and <b>exclude</b> fields in the manifest.</p>
<p>See <i>the reference</i> &lt;https://doc.rust-lang.org/cargo/reference/publishing.html&gt; for more details about packaging and publishing.</p> <h3>.cargo_vcs_info.json format</h3>
<p>Will generate a <b>.cargo_vcs_info.json</b> in the following format</p>
 <pre>{
 &quot;git&quot;: {
   &quot;sha1&quot;: &quot;aac20b6e7e543e6dd4118b246c77225e3a3a1302&quot;,
   &quot;dirty&quot;: true
 },
 &quot;path_in_vcs&quot;: &quot;&quot;
}</pre> <p><b>dirty</b> indicates that the Git worktree was dirty when the package was built.</p>
<p><b>path_in_vcs</b> will be set to a repo-relative path for packages in subdirectories of the version control repository.</p>
<p>The compatibility of this file is maintained under the same policy as the JSON output of <b><a href="/docs/linux/man/1-cargo-metadata/">cargo-metadata</a></b>(1).</p>
<p>Note that this file provides a best-effort snapshot of the VCS information. However, the provenance of the package is not verified. There is no guarantee that the source code in the tarball matches the VCS information.</p> <h2>OPTIONS</h2> <h3>Package Options</h3>
<p><b>-l</b>, <b>--list</b></p>
<p>Print files included in a package without making one.</p>
<p><b>--no-verify</b></p>
<p>Don’t verify the contents by building them.</p>
<p><b>--no-metadata</b></p>
<p>Ignore warnings about a lack of human-usable metadata (such as the description or the license).</p>
<p><b>--allow-dirty</b></p>
<p>Allow working directories with uncommitted VCS changes to be packaged.</p>
<p><b>--exclude-lockfile</b></p>
<p>Don’t include the lock file when packaging.</p><p>This flag is not for general use. Some tools may expect a lock file to be present (e.g. <b>cargo install --locked</b>). Consider other options before using this.</p> <p><b>--index</b> <i>index</i></p>
<p>The URL of the registry index to use.</p>
<p><b>--registry</b> <i>registry</i></p>
<p>Name of the registry to package for; see <b>cargo publish --help</b> for more details about configuration of registry names. The packages will not be published to this registry, but if we are packaging multiple inter-dependent crates, lock-files will be generated under the assumption that dependencies will be published to this registry.</p>
<p><b>--message-format</b> <i>fmt</i></p>
<p>Specifies the output message format. Currently, it only works with <b>--list</b> and affects the file listing format. This is unstable and requires <b>-Zunstable-options</b>. Valid output formats:</p>
<p>•<b>human</b> (default): Display in a file-per-line format.</p>

<p>•<b>json</b>: Emit machine-readable JSON information about each package. One package per JSON line (Newline delimited JSON).</p> <pre>{
  /* The Package ID Spec of the package. */
  &quot;id&quot;: &quot;path+file:///home/foo#0.0.0&quot;,
  /* Files of this package */
  &quot;files&quot; {
    /* Relative path in the archive file. */
    &quot;Cargo.toml.orig&quot;: {
      /* Where the file is from.
         - &quot;generate&quot; for file being generated during packaging
         - &quot;copy&quot; for file being copied from another location.
      */
      &quot;kind&quot;: &quot;copy&quot;,
      /* For the &quot;copy&quot; kind,
         it is an absolute path to the actual file content.
         For the &quot;generate&quot; kind,
         it is the original file the generated one is based on.
      */
      &quot;path&quot;: &quot;/home/foo/Cargo.toml&quot;
    },
    &quot;Cargo.toml&quot;: {
      &quot;kind&quot;: &quot;generate&quot;,
      &quot;path&quot;: &quot;/home/foo/Cargo.toml&quot;
    },
    &quot;src/main.rs&quot;: {
      &quot;kind&quot;: &quot;copy&quot;,
      &quot;path&quot;: &quot;/home/foo/src/main.rs&quot;
    }
  }
}</pre> <h3>Package Selection</h3>
<p>By default, when no package selection options are given, the packages selected depend on the selected manifest file (based on the current working directory if <b>--manifest-path</b> is not given). If the manifest is the root of a workspace then the workspaces default members are selected, otherwise only the package defined by the manifest will be selected.</p>
<p>The default members of a workspace can be set explicitly with the <b>workspace.default-members</b> key in the root manifest. If this is not set, a virtual workspace will include all workspace members (equivalent to passing <b>--workspace</b>), and a non-virtual workspace will include only the root crate itself.</p>
<p><b>-p</b> <i>spec</i>…, <b>--package</b> <i>spec</i>…</p>
<p>Package only the specified packages. See <b><a href="/docs/linux/man/1-cargo-pkgid/">cargo-pkgid</a></b>(1) for the SPEC format. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p>
<p><b>--workspace</b></p>
<p>Package all members in the workspace.</p>
<p><b>--exclude</b> <i>SPEC</i>…</p>
<p>Exclude the specified packages. Must be used in conjunction with the <b>--workspace</b> flag. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p> <h3>Compilation Options</h3>
<p><b>--target</b> <i>triple</i></p>
<p>Package for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the triple is <b>&lt;arch&gt;&lt;sub&gt;-&lt;vendor&gt;-&lt;sys&gt;-&lt;abi&gt;</b>.</p><p>Possible values:</p>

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
<p>Build as many crates in the dependency graph as possible, rather than aborting the build on the first one that fails to build.</p><p>For example if the current package depends on dependencies <b>fails</b> and <b>works</b>, one of which fails to build, <b>cargo package -j1</b> may or may not build the one that succeeds (depending on which one of the two builds Cargo picked to run first), whereas <b>cargo package -j1 --keep-going</b> would definitely run both builds, even if the one run first fails.</p> <h3>Display Options</h3>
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
<p>1.Create a compressed <b>.crate</b> file of the current package:</p> <pre>cargo package</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-publish/">cargo-publish</a></b>(1)</p>
