---
title: "nix3-develop(1)"
name: "nix3-develop"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-develop/"
description: "nix develop – run a bash shell that provides the build environment of a derivation"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix develop - run a bash shell that provides the build environment of a derivation</p> <h2>Synopsis</h2>
<pre><code>nix develop [option…] installable</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Start a shell with the build environment of the default package of the flake in the current directory:</dd>
</dl>

<pre># nix develop
</pre>
<dl> 
 
<dd>Typical commands to run inside this shell are:</dd>
</dl>

<pre># configurePhase
# buildPhase
# installPhase
</pre>
<dl> 
 
<dd>Alternatively, you can run whatever build tools your project uses directly, e.g. for a typical Unix project:</dd>
</dl>

<pre># ./configure --prefix=$out
# make
# make install
</pre>
<dl> 
<dt>•</dt> 
<dd>Run a particular build phase directly:</dd>
</dl>

<pre># nix develop --unpack
# nix develop --configure
# nix develop --build
# nix develop --check
# nix develop --install
# nix develop --installcheck
</pre>
<dl> 
<dt>•</dt> 
<dd>Start a shell with the build environment of GNU Hello:</dd>
</dl>

<pre># nix develop nixpkgs#hello
</pre>
<dl> 
<dt>•</dt> 
<dd>Record a build environment in a profile:</dd>
</dl>

<pre># nix develop --profile /tmp/my-build-env nixpkgs#hello
</pre>
<dl> 
<dt>•</dt> 
<dd>Use a build environment previously recorded in a profile:</dd>
</dl>

<pre># nix develop /tmp/my-build-env
</pre>
<dl> 
<dt>•</dt> 
<dd>Replace all occurrences of the store path corresponding to glibc.dev with a writable directory:</dd>
</dl>

<pre># nix develop --redirect nixpkgs#glibc.dev ~/my-glibc/outputs/dev
</pre>
<dl> 
 
<dd>Note that this is useful if you’re running a nix develop shell for nixpkgs#glibc in ~/my-glibc and want to compile another package against it.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Run a series of script commands:</dd>
</dl>

<pre># nix develop --command bash -c &quot;mkdir build &amp;&amp; cmake .. &amp;&amp; make&quot;
</pre> <h2>Description</h2>
<p>nix develop starts a bash shell that provides an interactive build environment nearly identical to what Nix would use to build <b></b><i>installable</i>. Inside this shell, environment variables and shell functions are set up so that you can interactively and incrementally build your package.</p>
<p>Nix determines the build environment by building a modified version of the derivation <i>installable</i> that just records the environment initialised by stdenv and exits. This build environment can be recorded into a profile using --profile.</p>
<p>The prompt used by the bash shell can be customised by setting the bash-prompt, bash-prompt-prefix, and bash-prompt-suffix settings in nix.conf or in the flake’s nixConfig attribute.</p> <h2>Flake output attributes</h2>
<p>If no flake output attribute is given, nix develop tries the following flake output attributes:</p>
<ul> <li>devShells.&lt;system&gt;.default</li> <li>packages.&lt;system&gt;.default</li>
</ul>
<p>If a flake output <i>name</i> is given, nix develop tries the following flake output attributes:</p>
<ul> <li>devShells.&lt;system&gt;.&lt;name&gt;</li> <li>packages.&lt;system&gt;.&lt;name&gt;</li> <li>legacyPackages.&lt;system&gt;.&lt;name&gt;</li>
</ul> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--build</dd>
<dd>Run the build phase.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--check</dd>
<dd>Run the check phase.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--command / -c <i>command</i> <i>args</i></dd>
<dd>Instead of starting an interactive shell, start the specified command and arguments.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--configure</dd>
<dd>Run the configure phase.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--install</dd>
<dd>Run the install phase.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--installcheck</dd>
<dd>Run the installcheck phase.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--phase <i>phase-name</i></dd>
<dd>The stdenv phase to run (e.g. build or configure).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--profile <i>path</i></dd>
<dd>The profile to operate on.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--redirect <i>installable</i> <i>outputs-dir</i></dd>
<dd>Redirect a store path to a mutable location.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--unpack</dd>
<dd>Run the unpack phase.</dd></dl> <h3>Common evaluation options</h3>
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
<dd>Show version information.</dd></dl> <h3>Options that change environment variables</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--ignore-env / -i</dd>
<dd>Clear the entire environment, except for those specified with --keep-env-var.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--keep-env-var / -k <i>name</i></dd>
<dd>Keep the environment variable <i>name</i>, when using --ignore-env.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--set-env-var / -s <i>name</i> <i>value</i></dd>
<dd>Sets an environment variable <i>name</i> with <i>value</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--unset-env-var / -u <i>name</i></dd>
<dd>Unset the environment variable <i>name</i>.</dd></dl> <h3>Options that change the interpretation of <b>installables</b></h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--expr <i>expr</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression <i>expr</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--file / -f <i>file</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression stored in <i>file</i>. If <i>file</i> is the character -, then a Nix expression is read from standard input. Implies --impure.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
