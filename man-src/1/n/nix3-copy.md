---
title: "nix3-copy(1)"
name: "nix3-copy"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-copy/"
description: "nix copy – copy paths between Nix stores"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix copy - copy paths between Nix stores</p> <h2>Synopsis</h2>
<pre><code>nix copy [option…] installables…</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Copy Firefox from the local store to a binary cache in /tmp/cache:</dd>
</dl>

<pre># nix copy --to file:///tmp/cache $(type -p firefox)
</pre>
<dl> 
 
<dd>Note the file:// - without this, the destination is a chroot store, not a binary cache.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Copy all store paths from a local binary cache in /tmp/cache to the local store:</dd>
</dl>

<pre># nix copy --all --from file:///tmp/cache
</pre>
<dl> 
<dt>•</dt> 
<dd>Copy the entire current NixOS system closure to another machine via SSH:</dd>
</dl>

<pre># nix copy --substitute-on-destination --to ssh://server /run/current-system
</pre>
<dl> 
 
<dd>The -s flag causes the remote machine to try to substitute missing store paths, which may be faster if the link between the local and remote machines is slower than the link between the remote machine and its substituters (e.g. https://cache.nixos.org).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Copy a closure from another machine via SSH:</dd>
</dl>

<pre># nix copy --from ssh://server /nix/store/a6cnl93nk1wxnq84brbbwr6hxw9gp2w9-blender-2.79-rc2
</pre>
<dl> 
<dt>•</dt> 
<dd>Copy Hello to a binary cache in an Amazon S3 bucket:</dd>
</dl>

<pre># nix copy --to s3://my-bucket?region=eu-west-1 nixpkgs#hello
</pre>
<dl> 
 
<dd>or to an S3-compatible storage system:</dd>
</dl>

<pre># nix copy --to s3://my-bucket?region=eu-west-1&amp;endpoint=example.com nixpkgs#hello
</pre>
<dl> 
 
<dd>Note that this only works if Nix is built with AWS support.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Copy a closure from /nix/store to the chroot store /tmp/nix/nix/store:</dd>
</dl>

<pre># nix copy --to /tmp/nix nixpkgs#hello --no-check-sigs
</pre>
<dl> 
<dt>•</dt> 
<dd>Update the NixOS system profile to point to a closure copied from a remote machine:</dd>
</dl>

<pre># nix copy --from ssh://server \
  --profile /nix/var/nix/profiles/system \
  /nix/store/r14v3km89zm3prwsa521fab5kgzvfbw4-nixos-system-foobar-24.05.20240925.759537f
</pre> <h2>Description</h2>
<p>nix copy copies store path closures between two Nix stores. The source store is specified using --from and the destination using --to. If one of these is omitted, it defaults to the local store.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--from <i>store-uri</i></dd>
<dd>URL of the source Nix store.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-check-sigs</dd>
<dd>Do not require that paths are signed by trusted keys.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--out-link / -o <i>path</i></dd>
<dd>Create symlinks prefixed with <i>path</i> to the top-level store paths fetched from the source store.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--profile <i>path</i></dd>
<dd>The profile to operate on.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--stdin</dd>
<dd>Read installables from the standard input. No default installable applied.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--substitute-on-destination / -s</dd>
<dd>Whether to try substitutes on the destination store (only supported by SSH stores).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--to <i>store-uri</i></dd>
<dd>URL of the destination Nix store.</dd></dl> <h3>Common evaluation options</h3>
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
<dd><b></b>--no-recursive</dd>
<dd>Apply operation to specified paths only.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
