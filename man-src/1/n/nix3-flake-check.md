---
title: "nix3-flake-check(1)"
name: "nix3-flake-check"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-flake-check/"
description: "nix flake check – check whether the flake evaluates and run its tests"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix flake check - check whether the flake evaluates and run its tests</p> <h2>Synopsis</h2>
<pre><code>nix flake check [option…] flake-url</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Evaluate the flake in the current directory, and build its checks:</dd>
</dl>

<pre># nix flake check
</pre>
<dl> 
<dt>•</dt> 
<dd>Verify that the patchelf flake evaluates, but don’t build its checks:</dd>
</dl>

<pre># nix flake check --no-build github:NixOS/patchelf
</pre> <h2>Description</h2>
<p>This command verifies that the flake specified by flake reference <i>flake-url</i> can be evaluated successfully (as detailed below), and that the derivations specified by the flake’s checks output can be built successfully.</p>
<p>If the keep-going option is set to true, Nix will keep evaluating as much as it can and report the errors as it encounters them. Otherwise it will stop at the first error.</p> <h2>Evaluation checks</h2>
<p>The following flake output attributes must be derivations:</p>
<ul> <li>checks.<i>system</i>.<i>name</i>  </li> <li>devShells.<i>system</i>.default  </li> <li>devShells.<i>system</i>.<i>name</i>  </li> <li>nixosConfigurations.<i>name</i>.config.system.build.toplevel  </li> <li>packages.<i>system</i>.default  </li> <li>packages.<i>system</i>.<i>name</i></li>
</ul>
<p>The following flake output attributes must be <b>app</b> <b>definitions</b>:</p>
<ul> <li>apps.<i>system</i>.default  </li> <li>apps.<i>system</i>.<i>name</i></li>
</ul>
<p>The following flake output attributes must be <b>template</b> <b>definitions</b>:</p>
<ul> <li>templates.default  </li> <li>templates.<i>name</i></li>
</ul>
<p>The following flake output attributes must be <i>Nixpkgs overlays</i>:</p>
<ul> <li>overlays.default  </li> <li>overlays.<i>name</i></li>
</ul>
<p>The following flake output attributes must be <i>NixOS modules</i>:</p>
<ul> <li>nixosModules.default  </li> <li>nixosModules.<i>name</i></li>
</ul>
<p>The following flake output attributes must be <b>bundlers</b>:</p>
<ul> <li>bundlers.default  </li> <li>bundlers.<i>name</i></li>
</ul>
<p>Old default attributes are renamed, they will work but will emit a warning:</p>
<ul> <li>defaultPackage.&lt;system&gt; → packages.<i>system</i>.default  </li> <li>defaultApps.&lt;system&gt; → apps.<i>system</i>.default  </li> <li>defaultTemplate → templates.default  </li> <li>defaultBundler.&lt;system&gt; → bundlers.<i>system</i>.default  </li> <li>overlay → overlays.default  </li> <li>devShell.&lt;system&gt; → devShells.<i>system</i>.default  </li> <li>nixosModule → nixosModules.default</li>
</ul>
<p>In addition, the hydraJobs output is evaluated in the same way as Hydra’s hydra-eval-jobs (i.e. as a arbitrarily deeply nested attribute set of derivations). Similarly, the legacyPackages.<i>system</i> output is evaluated like nix-env --query --available.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--all-systems</dd>
<dd>Check the outputs for all systems.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-build</dd>
<dd>Do not build checks.</dd></dl> <h3>Common evaluation options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg <i>name</i> <i>expr</i></dd>
<dd>Pass the value <i>expr</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-file <i>name</i> <i>path</i></dd>
<dd>Pass the contents of file <i>path</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-stdin <i>name</i></dd>
<dd>Pass the contents of stdin as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--argstr <i>name</i> <i>string</i></dd>
<dd>Pass the string <i>string</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--debugger</dd>
<dd>Start an interactive environment if evaluation fails.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--eval-store <i>store-url</i></dd>
<dd>The <b>URL of the Nix store</b> to use for evaluation, i.e. to store derivations (.drv files) and inputs referenced by them.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--impure</dd>
<dd>Allow access to mutable paths and repositories.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--include / -I <i>path</i></dd>
<dd>Add <i>path</i> to search path entries used to resolve <b>lookup paths</b></dd> 
 
<dd>This option may be given multiple times.</dd> 
 
<dd>Paths added through -I take precedence over the <b></b>nix-path configuration setting and the <b></b>NIX_PATH environment variable.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--override-flake <i>original-ref</i> <i>resolved-ref</i></dd>
<dd>Override the flake registries, redirecting <i>original-ref</i> to <i>resolved-ref</i>.</dd></dl> <h3>Common flake-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--commit-lock-file</dd>
<dd>Commit changes to the flake’s lock file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--inputs-from <i>flake-url</i></dd>
<dd>Use the inputs of the specified flake as registry entries.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-registries</dd>
<dd>Don’t allow lookups in the flake registries.</dd><dd><b>DEPRECATED</b></dd> 
 
<dd>Use <b></b>--no-use-registries instead.</dd></dl> <dl> 
<dt>•</dt> 
<dd><b></b>--no-update-lock-file</dd>
<dd>Do not allow any updates to the flake’s lock file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-write-lock-file</dd>
<dd>Do not write the flake’s newly generated lock file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--output-lock-file <i>flake-lock-path</i></dd>
<dd>Write the given lock file instead of flake.lock within the top-level flake.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--override-input <i>input-path</i> <i>flake-url</i></dd>
<dd>Override a specific flake input (e.g. dwarffs/nixpkgs). The input path must not be empty. This implies --no-write-lock-file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--recreate-lock-file</dd>
<dd>Recreate the flake’s lock file from scratch.</dd><dd><b>DEPRECATED</b></dd> 
 
<dd>Use <b></b>nix flake update instead.</dd></dl> <dl> 
<dt>•</dt> 
<dd><b></b>--reference-lock-file <i>flake-lock-path</i></dd>
<dd>Read the given lock file instead of flake.lock within the top-level flake.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--update-input <i>input-path</i></dd>
<dd>Update a specific flake input (ignoring its previous entry in the lock file).</dd><dd><b>DEPRECATED</b></dd> 
 
<dd>Use <b></b>nix flake update instead.</dd></dl> <h3>Logging-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--debug</dd>
<dd>Set the logging verbosity level to ‘debug’.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>Set the format of log output; one of raw, internal-json, bar or bar-with-logs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-build-logs / -L</dd>
<dd>Print full build logs on standard error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decrease the logging verbosity level.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increase the logging verbosity level.</dd></dl> <h3>Miscellaneous global options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Show usage information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--offline</dd>
<dd>Disable substituters and consider all previously downloaded files up-to-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration setting <i>name</i> to <i>value</i> (overriding nix.conf).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--refresh</dd>
<dd>Consider all previously downloaded files out-of-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--repair</dd>
<dd>During evaluation, rewrite missing or corrupted files in the Nix store. During building, rebuild missing or corrupted store paths.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
