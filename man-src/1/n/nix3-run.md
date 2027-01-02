---
title: "nix3-run(1)"
name: "nix3-run"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-run/"
description: "nix run – run a Nix application"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix run - run a Nix application</p> <h2>Synopsis</h2>
<pre><code>nix run [option…] installable args…</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Run the default app from the blender-bin flake:</dd>
</dl>

<pre># nix run blender-bin
</pre>
<dl> 
<dt>•</dt> 
<dd>Run a non-default app from the blender-bin flake:</dd>
</dl>

<pre># nix run blender-bin#blender_2_83
</pre>
<dl> 
 
<dd>Tip: you can find apps provided by this flake by running nix flake show blender-bin.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Run vim from the nixpkgs flake:</dd>
</dl>

<pre># nix run nixpkgs#vim
</pre>
<dl> 
 
<dd>Note that vim (as of the time of writing of this page) is not an app but a package. Thus, Nix runs the eponymous file from the vim package.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Run vim with arguments:</dd>
</dl>

<pre># nix run nixpkgs#vim -- --help
</pre>
<dl> 
<dt>•</dt> 
<dd>Run the default app from the current directory with arguments:</dd>
</dl>

<pre># nix run . -- arg1 arg2
</pre>
<dl> 
 
<dd>Note: The first positional argument is always treated as the <i>installable</i>, even after --. To pass arguments to the default installable, specify it explicitly: nix run . -- arg1 arg2 or nix run -- . arg1 arg2.</dd>
</dl> <h2>Description</h2>
<p>nix run builds and runs <b></b><i>installable</i>, which must evaluate to an <i>app</i> or a regular Nix derivation.</p>
<p>If <i>installable</i> evaluates to an <i>app</i> (see below), it executes the program specified by the app definition.</p>
<p>If <i>installable</i> evaluates to a derivation, it will try to execute the program &lt;out&gt;/bin/&lt;name&gt;, where <i>out</i> is the primary output store path of the derivation, and <i>name</i> is the first of the following that exists:</p>
<ul> <li>The meta.mainProgram attribute of the derivation.  </li> <li>The pname attribute of the derivation.  </li> <li>The name part of the value of the name attribute of the derivation.</li>
</ul>
<p>For instance, if name is set to hello-1.10, nix run will run $out/bin/hello.</p> <h2>Flake output attributes</h2>
<p>If no flake output attribute is given, nix run tries the following flake output attributes:</p>
<ul> <li>apps.&lt;system&gt;.default</li> <li>packages.&lt;system&gt;.default</li>
</ul>
<p>If an attribute <i>name</i> is given, nix run tries the following flake output attributes:</p>
<ul> <li>apps.&lt;system&gt;.&lt;name&gt;</li> <li>packages.&lt;system&gt;.&lt;name&gt;</li> <li>legacyPackages.&lt;system&gt;.&lt;name&gt;</li>
</ul> <h2>Apps</h2>
<p>An app is specified by a flake output attribute named apps.&lt;system&gt;.&lt;name&gt;. It looks like this:</p>

<pre>apps.x86_64-linux.blender_2_79 = {
  type = &quot;app&quot;;
  program = &quot;${self.packages.x86_64-linux.blender_2_79}/bin/blender&quot;;
  meta.description = &quot;Run Blender, a free and open-source 3D creation suite.&quot;;
};
</pre>
<p>The only supported attributes are:</p>
<ul> <li>type (required): Must be set to app.</li> <li>program (required): The full path of the executable to run. It must reside in the Nix store.</li> <li>meta.description (optional): A description of the app.</li>
</ul> <h2>Options</h2> <h3>Common evaluation options</h3>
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
