---
title: "nix3-store-verify(1)"
name: "nix3-store-verify"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-store-verify/"
description: "nix store verify – verify the integrity of store paths"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix store verify - verify the integrity of store paths</p> <h2>Synopsis</h2>
<pre><code>nix store verify [option…] installables…</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Verify the entire Nix store:</dd>
</dl>

<pre># nix store verify --all
</pre>
<dl> 
<dt>•</dt> 
<dd>Check whether each path in the closure of Firefox has at least 2 signatures:</dd>
</dl>

<pre># nix store verify --recursive --sigs-needed 2 --no-contents $(type -p firefox)
</pre>
<dl> 
<dt>•</dt> 
<dd>Verify a store path in the binary cache https://cache.nixos.org/:</dd>
</dl>

<pre># nix store verify --store https://cache.nixos.org/ \
  /nix/store/10l19qifk7hjjq47px8m2prqk1gv4isy-hello-2.10
</pre> <h2>Description</h2>
<p>This command verifies the integrity of the store paths <b></b><i>installables</i>, or, if --all is given, the entire Nix store. For each path, it checks that</p>
<ul> <li>its contents match the NAR hash recorded in the Nix database; and</li> <li>it is <i>trusted</i>, that is, it is signed by at least one trusted signing key, is content-addressed, or is built locally (“ultimately trusted”).</li>
</ul> <h2>Exit status</h2>
<p>The exit status of this command is the sum of the following values:</p>
<ul> <li><b>1</b> if any path is corrupted (i.e. its contents don’t match the recorded NAR hash).</li> <li><b>2</b> if any path is untrusted.</li> <li><b>4</b> if any path couldn’t be verified for any other reason (such as an I/O error).</li>
</ul> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-contents</dd>
<dd>Do not verify the contents of each store path.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-trust</dd>
<dd>Do not verify whether each store path is trusted.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--sigs-needed / -n <i>n</i></dd>
<dd>Require that each path is signed by at least <i>n</i> different keys.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--stdin</dd>
<dd>Read installables from the standard input. No default installable applied.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--substituter / -s <i>store-uri</i></dd>
<dd>Use signatures from the specified store.</dd></dl> <h3>Common evaluation options</h3>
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
<dd>Show version information.</dd></dl> <h3>Options that change the interpretation of <b>installables</b></h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--all</dd>
<dd>Apply the operation to every store path.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--derivation</dd>
<dd>Operate on the <b>store derivation</b> rather than its outputs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--expr <i>expr</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression <i>expr</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--file / -f <i>file</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression stored in <i>file</i>. If <i>file</i> is the character -, then a Nix expression is read from standard input. Implies --impure.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--recursive / -r</dd>
<dd>Apply operation to closure of the specified paths.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
