---
title: "nix3-build(1)"
name: "nix3-build"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-build/"
description: "nix build – build a derivation or fetch a store path"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix build - build a derivation or fetch a store path</p> <h2>Synopsis</h2>
<pre><code>nix build [option…] installables…</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Build the default package from the flake in the current directory:</dd>
</dl>

<pre># nix build
</pre>
<dl> 
<dt>•</dt> 
<dd>Build and run GNU Hello from the nixpkgs flake:</dd>
</dl>

<pre># nix build nixpkgs#hello
# ./result/bin/hello
Hello, world!
</pre>
<dl> 
<dt>•</dt> 
<dd>Build GNU Hello and Cowsay, leaving two result symlinks:</dd>
</dl>

<pre># nix build nixpkgs#hello nixpkgs#cowsay
# ls -l result*
lrwxrwxrwx 1 … result -&gt; /nix/store/10l19qifk7hjjq47px8m2prqk1gv4isy-hello-2.10
lrwxrwxrwx 1 … result-1 -&gt; /nix/store/frzgk3v1ycnarpfc2rkynravng27a86d-cowsay-3.03+dfsg2
</pre>
<dl> 
<dt>•</dt> 
<dd>Build GNU Hello and print the resulting store path.</dd>
</dl>

<pre># nix build nixpkgs#hello --print-out-paths
/nix/store/10l19qifk7hjjq47px8m2prqk1gv4isy-hello-2.10
</pre>
<dl> 
<dt>•</dt> 
<dd>Build a specific output:</dd>
</dl>

<pre># nix build nixpkgs#glibc.dev
# ls -ld ./result-dev
lrwxrwxrwx 1 … ./result-dev -&gt; /nix/store/hb4lb9n3gv855llky72hrs4pglpxq70m-glibc-2.32-dev
</pre>
<dl> 
<dt>•</dt> 
<dd>Build all outputs:</dd>
</dl>

<pre># nix build &quot;nixpkgs#openssl^*&quot; --print-out-paths
/nix/store/ah1slww3lfsj02w563wjf1xcz5fayj36-openssl-3.0.13-bin
/nix/store/vswlynn75s0bpba3vl6bi3wyzjym95yi-openssl-3.0.13-debug
/nix/store/z71nwwni9dcxdmd3v3a7j24v70c7v7z3-openssl-3.0.13-dev
/nix/store/iabzsa5c73p4f10zfmf5r2qsrn0hl4lk-openssl-3.0.13-doc
/nix/store/zqmfrpxvcll69a2lyawnpvp15zh421v2-openssl-3.0.13-man
/nix/store/l3nlzki957anyy7yb25qvwk6cqrnvb67-openssl-3.0.13
</pre>
<dl> 
<dt>•</dt> 
<dd>Build attribute build.x86_64-linux from (non-flake) Nix expression release.nix:</dd>
</dl>

<pre># nix build --file release.nix build.x86_64-linux
</pre>
<dl> 
<dt>•</dt> 
<dd>Build a NixOS system configuration from a flake, and make a profile point to the result:</dd>
</dl>

<pre># nix build --profile /nix/var/nix/profiles/system \
  ~/my-configurations#nixosConfigurations.machine.config.system.build.toplevel
</pre>
<dl> 
 
<dd>(This is essentially what nixos-rebuild does.)</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Build an expression specified on the command line:</dd>
</dl>

<pre># nix build --impure --expr \
  'with import &lt;nixpkgs&gt; {};
   runCommand &quot;foo&quot; {
     buildInputs = [ hello ];
   }
   &quot;hello &gt; $out&quot;'
# cat ./result
Hello, world!
</pre>
<dl> 
 
<dd>Note that --impure is needed because we’re using &lt;nixpkgs&gt;, which relies on the $NIX_PATH environment variable.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Fetch a store path from the configured substituters, if it doesn’t already exist:</dd>
</dl>

<pre># nix build /nix/store/frzgk3v1ycnarpfc2rkynravng27a86d-cowsay-3.03+dfsg2
</pre> <h2>Description</h2>
<p>nix build builds the specified <i>installables</i>. <b>Installables</b> that resolve to derivations are built (or substituted if possible). Store path installables are substituted.</p>
<p>Unless --no-link is specified, after a successful build, it creates symlinks to the store paths of the installables. These symlinks have the prefix ./result by default; this can be overridden using the --out-link option. Each symlink has a suffix -&lt;N&gt;-&lt;outname&gt;, where <i>N</i> is the index of the installable (with the left-most installable having index 0), and <i>outname</i> is the symbolic derivation output name (e.g. bin, dev or lib). -&lt;N&gt; is omitted if <i>N</i> = 0, and -&lt;outname&gt; is omitted if <i>outname</i> = out (denoting the default output).</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--dry-run</dd>
<dd>Show what this command would do without doing it.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--json</dd>
<dd>Produce output in JSON format, suitable for consumption by another program.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-link</dd>
<dd>Do not create symlinks to the build results.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-pretty</dd>
<dd>Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines.</dd></dl>

<pre>            See `--pretty`.
</pre>
<dl> 
<dt>•</dt> 
<dd><b></b>--out-link / -o <i>path</i></dd>
<dd>Use <i>path</i> as prefix for the symlinks to the build results. It defaults to result.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--pretty</dd>
<dd>Print multi-line, indented JSON output for readability.</dd></dl>

<pre>            Default: indent if output is to a terminal.
            This option is only effective when `--json` is also specified.
</pre>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-out-paths</dd>
<dd>Print the resulting output paths</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--profile <i>path</i></dd>
<dd>The profile to operate on.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--rebuild</dd>
<dd>Rebuild an already built package and compare the result to the existing store paths.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--stdin</dd>
<dd>Read installables from the standard input. No default installable applied.</dd></dl> <h3>Common evaluation options</h3>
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
<dd><b></b>--expr <i>expr</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression <i>expr</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--file / -f <i>file</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression stored in <i>file</i>. If <i>file</i> is the character -, then a Nix expression is read from standard input. Implies --impure.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
