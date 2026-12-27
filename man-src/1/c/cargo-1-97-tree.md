---
title: "cargo-1.97-tree(1)"
name: "cargo-1-97-tree"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-97-tree/"
description: "cargo-tree – Display a tree visualization of a dependency graph"
---

<p>cargo-tree – Display a tree visualization of a dependency graph</p> <h2>SYNOPSIS</h2>
<pre><code>cargo tree [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command will display a tree of dependencies to the terminal. An example of a simple project that depends on the “rand” package:</p>
 <pre>myproject v0.1.0 (/myproject)
`-- rand v0.7.3
    |-- getrandom v0.1.14
    |   |-- cfg-if v0.1.10
    |   `-- libc v0.2.68
    |-- libc v0.2.68 (*)
    |-- rand_chacha v0.2.2
    |   |-- ppv-lite86 v0.2.6
    |   `-- rand_core v0.5.1
    |       `-- getrandom v0.1.14 (*)
    `-- rand_core v0.5.1 (*)
[build-dependencies]
`-- cc v1.0.50</pre> <p>Packages marked with <b>(*)</b> have been “de-duplicated”. The dependencies for the package have already been shown elsewhere in the graph, and so are not repeated. Use the <b>--no-dedupe</b> option to repeat the duplicates.</p>
<p>The <b>-e</b> flag can be used to select the dependency kinds to display. The “features” kind changes the output to display the features enabled by each dependency. For example, <b>cargo tree -e features</b>:</p>
 <pre>myproject v0.1.0 (/myproject)
`-- log feature &quot;serde&quot;
    `-- log v0.4.8
        |-- serde v1.0.106
        `-- cfg-if feature &quot;default&quot;
            `-- cfg-if v0.1.10</pre> <p>In this tree, <b>myproject</b> depends on <b>log</b> with the <b>serde</b> feature. <b>log</b> in turn depends on <b>cfg-if</b> with “default” features. When using <b>-e features</b> it can be helpful to use <b>-i</b> flag to show how the features flow into a package. See the examples below for more detail.</p> <h3>Feature Unification</h3>
<p>This command shows a graph much closer to a feature-unified graph Cargo will build, rather than what you list in <b>Cargo.toml</b>. For instance, if you specify the same dependency in both <b>[dependencies]</b> and <b>[dev-dependencies]</b> but with different features on. This command may merge all features and show a <b>(*)</b> on one of the dependency to indicate the duplicate.</p>
<p>As a result, for a mostly equivalent overview of what <b>cargo build</b> does, <b>cargo tree -e normal,build</b> is pretty close; for a mostly equivalent overview of what <b>cargo test</b> does, <b>cargo tree</b> is pretty close. However, it doesn’t guarantee the exact equivalence to what Cargo is going to build, since a compilation is complex and depends on lots of different factors.</p>
<p>To learn more about feature unification, check out this <i>dedicated section</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#feature-unification&gt;.</p> <h2>OPTIONS</h2> <h3>Tree Options</h3>
<p><b>-i</b> <i>spec</i>, <b>--invert</b> <i>spec</i></p>
<p>Show the reverse dependencies for the given package. This flag will invert the tree and display the packages that depend on the given package.</p><p>Note that in a workspace, by default it will only display the package’s reverse dependencies inside the tree of the workspace member in the current directory. The <b>--workspace</b> flag can be used to extend it so that it will show the package’s reverse dependencies across the entire workspace. The <b>-p</b> flag can be used to display the package’s reverse dependencies only with the subtree of the package given to <b>-p</b>.</p> <p><b>--prune</b> <i>spec</i></p>
<p>Prune the given package from the display of the dependency tree.</p>
<p><b>--depth</b> <i>depth</i></p>
<p>Maximum display depth of the dependency tree. A depth of 1 displays the direct dependencies, for example.</p><p>If the given value is <b>workspace</b>, only shows the dependencies that are member of the current workspace, instead.</p> <p><b>--no-dedupe</b></p>
<p>Do not de-duplicate repeated dependencies. Usually, when a package has already displayed its dependencies, further occurrences will not re-display its dependencies, and will include a <b>(*)</b> to indicate it has already been shown. This flag will cause those duplicates to be repeated.</p>
<p><b>-d</b>, <b>--duplicates</b></p>
<p>Show only dependencies which come in multiple versions (implies <b>--invert</b>). When used with the <b>-p</b> flag, only shows duplicates within the subtree of the given package.</p><p>It can be beneficial for build times and executable sizes to avoid building that same package multiple times. This flag can help identify the offending packages. You can then investigate if the package that depends on the duplicate with the older version can be updated to the newer version so that only one instance is built.</p> <p><b>-e</b> <i>kinds</i>, <b>--edges</b> <i>kinds</i></p>
<p>The dependency kinds to display. Takes a comma separated list of values:</p>
<p>•<b>all</b> — Show all edge kinds.</p>

<p>•<b>normal</b> — Show normal dependencies.</p>

<p>•<b>build</b> — Show build dependencies.</p>

<p>•<b>dev</b> — Show development dependencies.</p>

<p>•<b>features</b> — Show features enabled by each dependency. If this is the only kind given, then it will automatically include the other dependency kinds.</p>

<p>•<b>no-normal</b> — Do not include normal dependencies.</p>

<p>•<b>no-build</b> — Do not include build dependencies.</p>

<p>•<b>no-dev</b> — Do not include development dependencies.</p>

<p>•<b>no-proc-macro</b> — Do not include procedural macro dependencies.</p>
<p>The <b>normal</b>, <b>build</b>, <b>dev</b>, and <b>all</b> dependency kinds cannot be mixed with <b>no-normal</b>, <b>no-build</b>, or <b>no-dev</b> dependency kinds.</p>
<p>The default is <b>normal,build,dev</b>.</p> <p><b>--target</b> <i>triple</i></p>
<p>Filter dependencies matching the given <i>target triple</i> &lt;https://doc.rust-lang.org/cargo/appendix/glossary.html#target&gt;. The default is the host platform. Use the value <b>all</b> to include <i>all</i> targets.</p> <h3>Tree Formatting Options</h3>
<p><b>--charset</b> <i>charset</i></p>
<p>Chooses the character set to use for the tree. Valid values are “utf8” or “ascii”. When unspecified, cargo will auto-select a value.</p>
<p><b>-f</b> <i>format</i>, <b>--format</b> <i>format</i></p>
<p>Set the format string for each package. The default is “{p}”.</p><p>This is an arbitrary string which will be used to display each package. The following strings will be replaced with the corresponding value:</p>

<p>•<b>{p}</b>, <b>{package}</b> — The package name.</p>

<p>•<b>{l}</b>, <b>{license}</b> — The package license.</p>

<p>•<b>{r}</b>, <b>{repository}</b> — The package repository URL.</p>

<p>•<b>{f}</b>, <b>{features}</b> — Comma-separated list of package features that are enabled.</p>

<p>•<b>{lib}</b> — The name, as used in a <b>use</b> statement, of the package’s library.</p> <p><b>--prefix</b> <i>prefix</i></p>
<p>Sets how each line is displayed. The <i>prefix</i> value can be one of:</p>
<p>•<b>indent</b> (default) — Shows each line indented as a tree.</p>

<p>•<b>depth</b> — Show as a list, with the numeric depth printed before each entry.</p>

<p>•<b>none</b> — Show as a flat list.</p> <h3>Package Selection</h3>
<p>By default, when no package selection options are given, the packages selected depend on the selected manifest file (based on the current working directory if <b>--manifest-path</b> is not given). If the manifest is the root of a workspace then the workspaces default members are selected, otherwise only the package defined by the manifest will be selected.</p>
<p>The default members of a workspace can be set explicitly with the <b>workspace.default-members</b> key in the root manifest. If this is not set, a virtual workspace will include all workspace members (equivalent to passing <b>--workspace</b>), and a non-virtual workspace will include only the root crate itself.</p>
<p><b>-p</b> <i>spec</i>…, <b>--package</b> <i>spec</i>…</p>
<p>Display only the specified packages. See <b><a href="/docs/linux/man/1-cargo-pkgid/">cargo-pkgid</a></b>(1) for the SPEC format. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p>
<p><b>--workspace</b></p>
<p>Display all members in the workspace.</p>
<p><b>--exclude</b> <i>SPEC</i>…</p>
<p>Exclude the specified packages. Must be used in conjunction with the <b>--workspace</b> flag. This flag may be specified multiple times and supports common Unix glob patterns like <b>*</b>, <b>?</b> and <b>[]</b>. However, to avoid your shell accidentally expanding glob patterns before Cargo handles them, you must use single quotes or double quotes around each pattern.</p> <h3>Manifest Options</h3>
<p><b>--manifest-path</b> <i>path</i></p>
<p>Path to the <b>Cargo.toml</b> file. By default, Cargo searches for the <b>Cargo.toml</b> file in the current directory or any parent directory.</p>
<p><b>--locked</b></p>
<p>Asserts that the exact same dependencies and versions are used as when the existing <b>Cargo.lock</b> file was originally generated. Cargo will exit with an error when either of the following scenarios arises:</p>
<p>•The lock file is missing.</p>

<p>•Cargo attempted to change the lock file due to a different dependency resolution.</p>
<p>It may be used in environments where deterministic builds are desired, such as in CI pipelines.</p> <p><b>--offline</b></p>
<p>Prevents Cargo from accessing the network for any reason. Without this flag, Cargo will stop with an error if it needs to access the network and the network is not available. With this flag, Cargo will attempt to proceed without the network if possible.</p><p>Beware that this may result in different dependency resolution than online mode. Cargo will restrict itself to crates that are downloaded locally, even if there might be a newer version as indicated in the local copy of the index. See the <b><a href="/docs/linux/man/1-cargo-fetch/">cargo-fetch</a></b>(1) command to download dependencies before going offline.</p>
<p>May also be specified with the <b>net.offline</b> <i>config value</i> &lt;https://doc.rust-lang.org/cargo/reference/config.html&gt;.</p> <p><b>--frozen</b></p>
<p>Equivalent to specifying both <b>--locked</b> and <b>--offline</b>.</p> <h3>Feature Selection</h3>
<p>The feature flags allow you to control which features are enabled. When no feature options are given, the <b>default</b> feature is activated for every selected package.</p>
<p>See <i>the features documentation</i> &lt;https://doc.rust-lang.org/cargo/reference/features.html#command-line-feature-options&gt; for more details.</p>
<p><b>-F</b> <i>features</i>, <b>--features</b> <i>features</i></p>
<p>Space or comma separated list of features to activate. Features of workspace members may be enabled with <b>package-name/feature-name</b> syntax. This flag may be specified multiple times, which enables all specified features.</p>
<p><b>--all-features</b></p>
<p>Activate all available features of all selected packages.</p>
<p><b>--no-default-features</b></p>
<p>Do not activate the <b>default</b> feature of the selected packages.</p> <h3>Display Options</h3>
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
<p>1.Display the tree for the package in the current directory:</p> <pre>cargo tree</pre> 
<p>2.Display all the packages that depend on the <b>syn</b> package:</p> <pre>cargo tree -i syn</pre> 
<p>3.Show the features enabled on each package:</p> <pre>cargo tree --format &quot;{p} {f}&quot;</pre> 
<p>4.Show all packages that are built multiple times. This can happen if multiple semver-incompatible versions appear in the tree (like 1.0.0 and 2.0.0).</p> <pre>cargo tree -d</pre> 
<p>5.Explain why features are enabled for the <b>syn</b> package:</p> <pre>cargo tree -e features -i syn</pre> <p>The <b>-e features</b> flag is used to show features. The <b>-i</b> flag is used to invert the graph so that it displays the packages that depend on <b>syn</b>. An example of what this would display:</p>
 <pre>syn v1.0.17
|-- syn feature &quot;clone-impls&quot;
|   `-- syn feature &quot;default&quot;
|       `-- rustversion v1.0.2
|           `-- rustversion feature &quot;default&quot;
|               `-- myproject v0.1.0 (/myproject)
|                   `-- myproject feature &quot;default&quot; (command-line)
|-- syn feature &quot;default&quot; (*)
|-- syn feature &quot;derive&quot;
|   `-- syn feature &quot;default&quot; (*)
|-- syn feature &quot;full&quot;
|   `-- rustversion v1.0.2 (*)
|-- syn feature &quot;parsing&quot;
|   `-- syn feature &quot;default&quot; (*)
|-- syn feature &quot;printing&quot;
|   `-- syn feature &quot;default&quot; (*)
|-- syn feature &quot;proc-macro&quot;
|   `-- syn feature &quot;default&quot; (*)
`-- syn feature &quot;quote&quot;
    |-- syn feature &quot;printing&quot; (*)
    `-- syn feature &quot;proc-macro&quot; (*)</pre> <p>To read this graph, you can follow the chain for each feature from the root to see why it is included. For example, the “full” feature is added by the <b>rustversion</b> crate which is included from <b>myproject</b> (with the default features), and <b>myproject</b> is the package selected on the command-line. All of the other <b>syn</b> features are added by the “default” feature (“quote” is added by “printing” and “proc-macro”, both of which are default features).</p>
<p>If you’re having difficulty cross-referencing the de-duplicated <b>(*)</b> entries, try with the <b>--no-dedupe</b> flag to get the full output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-metadata/">cargo-metadata</a></b>(1)</p>
