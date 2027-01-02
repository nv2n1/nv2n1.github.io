---
title: "cargo-1.95-metadata(1)"
name: "cargo-1-95-metadata"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-1-95-metadata/"
description: "cargo-metadata – Machine-readable metadata about the current package"
---

<p>cargo-metadata – Machine-readable metadata about the current package</p> <h2>SYNOPSIS</h2>
<pre><code>cargo metadata [options]</code></pre><h2>DESCRIPTION</h2>
<p>Output JSON to stdout containing information about the workspace members and resolved dependencies of the current package.</p>
<p>The output format is subject to change in future versions of Cargo. It is recommended to include the <b>--format-version</b> flag to future-proof your code and ensure the output is in the format you are expecting. For more on the expectations, see “Compatibility”.</p>
<p>See the <i>cargo_metadata crate</i> &lt;https://crates.io/crates/cargo_metadata&gt; for a Rust API for reading the metadata.</p> <h2>OUTPUT FORMAT</h2> <h3>Compatibility</h3>
<p>Within the same output format version, the compatibility is maintained, except some scenarios. The following is a non-exhaustive list of changes that are not considered as incompatible:</p>

<p>•<b>Adding new fields</b> — New fields will be added when needed. Reserving this helps Cargo evolve without bumping the format version too often.</p>

<p>•<b>Adding new values for enum-like fields</b> — Same as adding new fields. It keeps metadata evolving without stagnation.</p>

<p>•<b>Changing opaque representations</b> — The inner representations of some fields are implementation details. For example, fields related to “Source ID” are treated as opaque identifiers to differentiate packages or sources. Consumers shouldn’t rely on those representations unless specified.</p> <h3>JSON format</h3>
<p>The JSON output has the following format:</p>
 <pre>{
    /* Array of all packages in the workspace.
       It also includes all feature-enabled dependencies unless --no-deps is used.
    */
    &quot;packages&quot;: [
        {
            /* The name of the package. */
            &quot;name&quot;: &quot;my-package&quot;,
            /* The version of the package. */
            &quot;version&quot;: &quot;0.1.0&quot;,
            /* The Package ID for referring to the
               package within the document and as the `--package` argument to many commands
            */
            &quot;id&quot;: &quot;file:///path/to/my-package#0.1.0&quot;,
            /* The license value from the manifest, or null. */
            &quot;license&quot;: &quot;MIT/Apache-2.0&quot;,
            /* The license-file value from the manifest, or null. */
            &quot;license_file&quot;: &quot;LICENSE&quot;,
            /* The description value from the manifest, or null. */
            &quot;description&quot;: &quot;Package description.&quot;,
            /* The source ID of the package, an &quot;opaque&quot; identifier representing
               where a package is retrieved from. See &quot;Compatibility&quot; above for
               the stability guarantee.
               This is null for path dependencies and workspace members.
               For other dependencies, it is a string with the format:
               - &quot;registry+URL&quot; for registry-based dependencies.
                 Example: &quot;registry+https://github.com/rust-lang/crates.io-index&quot;
               - &quot;git+URL&quot; for git-based dependencies.
                 Example: &quot;git+https://github.com/rust-lang/cargo?rev=5e85ba14aaa20f8133863373404cb0af69eeef2c#5e85ba14aaa20f8133863373404cb0af69eeef2c&quot;
               - &quot;sparse+URL&quot; for dependencies from a sparse registry
                 Example: &quot;sparse+https://my-sparse-registry.org&quot;
               The value after the `+` is not explicitly defined, and may change
               between versions of Cargo and may not directly correlate to other
               things, such as registry definitions in a config file. New source
               kinds may be added in the future which will have different `+`
               prefixed identifiers.
            */
            &quot;source&quot;: null,
            /* Array of dependencies declared in the package's manifest. */
            &quot;dependencies&quot;: [
                {
                    /* The name of the dependency. */
                    &quot;name&quot;: &quot;bitflags&quot;,
                    /* The source ID of the dependency. May be null, see
                       description for the package source.
                    */
                    &quot;source&quot;: &quot;registry+https://github.com/rust-lang/crates.io-index&quot;,
                    /* The version requirement for the dependency.
                       Dependencies without a version requirement have a value of &quot;*&quot;.
                    */
                    &quot;req&quot;: &quot;^1.0&quot;,
                    /* The dependency kind.
                       &quot;dev&quot;, &quot;build&quot;, or null for a normal dependency.
                    */
                    &quot;kind&quot;: null,
                    /* If the dependency is renamed, this is the new name for
                       the dependency as a string.  null if it is not renamed.
                    */
                    &quot;rename&quot;: null,
                    /* Boolean of whether or not this is an optional dependency. */
                    &quot;optional&quot;: false,
                    /* Boolean of whether or not default features are enabled. */
                    &quot;uses_default_features&quot;: true,
                    /* Array of features enabled. */
                    &quot;features&quot;: [],
                    /* The target platform for the dependency.
                       null if not a target dependency.
                    */
                    &quot;target&quot;: &quot;cfg(windows)&quot;,
                    /* The file system path for a local path dependency.
                       not present if not a path dependency.
                    */
                    &quot;path&quot;: &quot;/path/to/dep&quot;,
                    /* A string of the URL of the registry this dependency is from.
                       If not specified or null, the dependency is from the default
                       registry (crates.io).
                    */
                    &quot;registry&quot;: null,
                    /* (unstable) Boolean flag of whether or not this is a pulbic
                       dependency. This field is only present when
                       `-Zpublic-dependency` is enabled.
                    */
                    &quot;public&quot;: false
                }
            ],
            /* Array of Cargo targets. */
            &quot;targets&quot;: [
                {
                    /* Array of target kinds.
                       - lib targets list the `crate-type` values from the
                         manifest such as &quot;lib&quot;, &quot;rlib&quot;, &quot;dylib&quot;,
                         &quot;proc-macro&quot;, etc. (default [&quot;lib&quot;])
                       - binary is [&quot;bin&quot;]
                       - example is [&quot;example&quot;]
                       - integration test is [&quot;test&quot;]
                       - benchmark is [&quot;bench&quot;]
                       - build script is [&quot;custom-build&quot;]
                    */
                    &quot;kind&quot;: [
                        &quot;bin&quot;
                    ],
                    /* Array of crate types.
                       - lib and example libraries list the `crate-type` values
                         from the manifest such as &quot;lib&quot;, &quot;rlib&quot;, &quot;dylib&quot;,
                         &quot;proc-macro&quot;, etc. (default [&quot;lib&quot;])
                       - all other target kinds are [&quot;bin&quot;]
                    */
                    &quot;crate_types&quot;: [
                        &quot;bin&quot;
                    ],
                    /* The name of the target.
                       For lib targets, dashes will be replaced with underscores.
                    */
                    &quot;name&quot;: &quot;my-package&quot;,
                    /* Absolute path to the root source file of the target. */
                    &quot;src_path&quot;: &quot;/path/to/my-package/src/main.rs&quot;,
                    /* The Rust edition of the target.
                       Defaults to the package edition.
                    */
                    &quot;edition&quot;: &quot;2018&quot;,
                    /* Array of required features.
                       This property is not included if no required features are set.
                    */
                    &quot;required-features&quot;: [&quot;feat1&quot;],
                    /* Whether the target should be documented by `cargo doc`. */
                    &quot;doc&quot;: true,
                    /* Whether or not this target has doc tests enabled, and
                       the target is compatible with doc testing.
                    */
                    &quot;doctest&quot;: false,
                    /* Whether or not this target should be built and run with `--test`
                    */
                    &quot;test&quot;: true
                }
            ],
            /* Set of features defined for the package.
               Each feature maps to an array of features or dependencies it
               enables.
            */
            &quot;features&quot;: {
                &quot;default&quot;: [
                    &quot;feat1&quot;
                ],
                &quot;feat1&quot;: [],
                &quot;feat2&quot;: []
            },
            /* Absolute path to this package's manifest. */
            &quot;manifest_path&quot;: &quot;/path/to/my-package/Cargo.toml&quot;,
            /* Package metadata.
               This is null if no metadata is specified.
            */
            &quot;metadata&quot;: {
                &quot;docs&quot;: {
                    &quot;rs&quot;: {
                        &quot;all-features&quot;: true
                    }
                }
            },
            /* List of registries to which this package may be published.
               Publishing is unrestricted if null, and forbidden if an empty array. */
            &quot;publish&quot;: [
                &quot;crates-io&quot;
            ],
            /* Array of authors from the manifest.
               Empty array if no authors specified.
            */
            &quot;authors&quot;: [
                &quot;Jane Doe &lt;user@example.com&gt;&quot;
            ],
            /* Array of categories from the manifest. */
            &quot;categories&quot;: [
                &quot;command-line-utilities&quot;
            ],
            /* Optional string that is the default binary picked by cargo run. */
            &quot;default_run&quot;: null,
            /* Optional string that is the minimum supported rust version */
            &quot;rust_version&quot;: &quot;1.56&quot;,
            /* Array of keywords from the manifest. */
            &quot;keywords&quot;: [
                &quot;cli&quot;
            ],
            /* The readme value from the manifest or null if not specified. */
            &quot;readme&quot;: &quot;README.md&quot;,
            /* The repository value from the manifest or null if not specified. */
            &quot;repository&quot;: &quot;https://github.com/rust-lang/cargo&quot;,
            /* The homepage value from the manifest or null if not specified. */
            &quot;homepage&quot;: &quot;https://rust-lang.org&quot;,
            /* The documentation value from the manifest or null if not specified. */
            &quot;documentation&quot;: &quot;https://doc.rust-lang.org/stable/std&quot;,
            /* The default edition of the package.
               Note that individual targets may have different editions.
            */
            &quot;edition&quot;: &quot;2018&quot;,
            /* Optional string that is the name of a native library the package
               is linking to.
            */
            &quot;links&quot;: null,
        }
    ],
    /* Array of members of the workspace.
       Each entry is the Package ID for the package.
    */
    &quot;workspace_members&quot;: [
        &quot;file:///path/to/my-package#0.1.0&quot;,
    ],
    /* Array of default members of the workspace.
       Each entry is the Package ID for the package.
    */
    &quot;workspace_default_members&quot;: [
        &quot;file:///path/to/my-package#0.1.0&quot;,
    ],
    // The resolved dependency graph for the entire workspace. The enabled
    // features are based on the enabled features for the &quot;current&quot; package.
    // Inactivated optional dependencies are not listed.
    //
    // This is null if --no-deps is specified.
    //
    // By default, this includes all dependencies for all target platforms.
    // The `--filter-platform` flag may be used to narrow to a specific
    // target triple.
    &quot;resolve&quot;: {
        /* Array of nodes within the dependency graph.
           Each node is a package.
        */
        &quot;nodes&quot;: [
            {
                /* The Package ID of this node. */
                &quot;id&quot;: &quot;file:///path/to/my-package#0.1.0&quot;,
                /* The dependencies of this package, an array of Package IDs. */
                &quot;dependencies&quot;: [
                    &quot;https://github.com/rust-lang/crates.io-index#bitflags@1.0.4&quot;
                ],
                /* The dependencies of this package. This is an alternative to
                   &quot;dependencies&quot; which contains additional information. In
                   particular, this handles renamed dependencies.
                */
                &quot;deps&quot;: [
                    {
                        /* The name of the dependency's library target.
                           If this is a renamed dependency, this is the new
                           name.
                        */
                        &quot;name&quot;: &quot;bitflags&quot;,
                        /* The Package ID of the dependency. */
                        &quot;pkg&quot;: &quot;https://github.com/rust-lang/crates.io-index#bitflags@1.0.4&quot;
                        /* Array of dependency kinds. Added in Cargo 1.40. */
                        &quot;dep_kinds&quot;: [
                            {
                                /* The dependency kind.
                                   &quot;dev&quot;, &quot;build&quot;, or null for a normal dependency.
                                */
                                &quot;kind&quot;: null,
                                /* The target platform for the dependency.
                                   null if not a target dependency.
                                */
                                &quot;target&quot;: &quot;cfg(windows)&quot;
                            }
                        ]
                    }
                ],
                /* Array of features enabled on this package. */
                &quot;features&quot;: [
                    &quot;default&quot;
                ]
            }
        ],
        /* The package in the current working directory (if --manifest-path is not given).
           This is null if there is a virtual workspace. Otherwise it is
           the Package ID of the package.
        */
        &quot;root&quot;: &quot;file:///path/to/my-package#0.1.0&quot;,
    },
    /* The absolute path to the target directory where Cargo places its output. */
    &quot;target_directory&quot;: &quot;/path/to/my-package/target&quot;,
    /* The absolute path to the build directory where Cargo places intermediate build artifacts. (unstable) */
    &quot;build_directory&quot;: &quot;/path/to/my-package/build-dir&quot;,
    /* The version of the schema for this metadata structure.
       This will be changed if incompatible changes are ever made.
    */
    &quot;version&quot;: 1,
    /* The absolute path to the root of the workspace. */
    &quot;workspace_root&quot;: &quot;/path/to/my-package&quot;
    /* Workspace metadata.
       This is null if no metadata is specified. */
    &quot;metadata&quot;: {
        &quot;docs&quot;: {
            &quot;rs&quot;: {
                &quot;all-features&quot;: true
            }
        }
    }
}</pre> <p>Notes:</p>

<p>•For <b>&quot;id&quot;</b> field syntax, see <i>Package ID Specifications</i> &lt;https://doc.rust-lang.org/cargo/reference/pkgid-spec.html&gt; in the reference.</p> <h2>OPTIONS</h2> <h3>Output Options</h3>
<p><b>--no-deps</b></p>
<p>Output information only about the workspace members and don’t fetch dependencies.</p>
<p><b>--format-version</b> <i>version</i></p>
<p>Specify the version of the output format to use. Currently <b>1</b> is the only possible value.</p>
<p><b>--filter-platform</b> <i>triple</i></p>
<p>This filters the <b>resolve</b> output to only include dependencies for the given <i>target triple</i> &lt;https://doc.rust-lang.org/cargo/appendix/glossary.html#target&gt;. A literal <b>&quot;host-tuple&quot;</b> can be used, which will internally be substituted by the host’s target. Without this flag, the resolve includes all targets.</p><p>Note that the dependencies listed in the “packages” array still includes all dependencies. Each package definition is intended to be an unaltered reproduction of the information within <b>Cargo.toml</b>.</p> <h3>Feature Selection</h3>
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
<p>1.Output JSON about the current package:</p> <pre>cargo metadata --format-version=1</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cargo/">cargo</a></b>(1), <b><a href="/docs/linux/man/1-cargo-pkgid/">cargo-pkgid</a></b>(1), <i>Package ID Specifications</i> &lt;https://doc.rust-lang.org/cargo/reference/pkgid-spec.html&gt;, <i>JSON messages</i> &lt;https://doc.rust-lang.org/cargo/reference/external-tools.html#json-messages&gt;</p>
