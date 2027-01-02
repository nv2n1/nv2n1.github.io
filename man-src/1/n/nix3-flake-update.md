---
title: "nix3-flake-update(1)"
name: "nix3-flake-update"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-flake-update/"
description: "nix flake update – update flake lock file"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix flake update - update flake lock file</p> <h2>Synopsis</h2>
<pre><code>nix flake update [option…] inputs…</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Update all inputs (i.e. recreate the lock file from scratch):</dd>
</dl>

<pre># nix flake update
warning: updating lock file '/home/myself/repos/testflake/flake.lock':
• Updated input 'nix':
  'github:NixOS/nix/9fab14adbc3810d5cc1f88672fde1eee4358405c' (2023-06-28)
→ 'github:NixOS/nix/8927cba62f5afb33b01016d5c4f7f8b7d0adde3c' (2023-07-11)
• Updated input 'nixpkgs':
  'github:NixOS/nixpkgs/3d2d8f281a27d466fa54b469b5993f7dde198375' (2023-06-30)
→ 'github:NixOS/nixpkgs/a3a3dda3bacf61e8a39258a0ed9c924eeca8e293' (2023-07-05)
</pre>
<dl> 
<dt>•</dt> 
<dd>Update only a single input:</dd>
</dl>

<pre># nix flake update nixpkgs
warning: updating lock file '/home/myself/repos/testflake/flake.lock':
• Updated input 'nixpkgs':
  'github:NixOS/nixpkgs/3d2d8f281a27d466fa54b469b5993f7dde198375' (2023-06-30)
→ 'github:NixOS/nixpkgs/a3a3dda3bacf61e8a39258a0ed9c924eeca8e293' (2023-07-05)
</pre>
<dl> 
<dt>•</dt> 
<dd>Update multiple inputs:</dd>
</dl>

<pre># nix flake update nixpkgs nixpkgs-unstable
warning: updating lock file '/home/myself/repos/testflake/flake.lock':
• Updated input 'nixpkgs':
  'github:nixos/nixpkgs/8f7492cce28977fbf8bd12c72af08b1f6c7c3e49' (2024-09-14)
→ 'github:nixos/nixpkgs/086b448a5d54fd117f4dc2dee55c9f0ff461bdc1' (2024-09-16)
• Updated input 'nixpkgs-unstable':
  'github:nixos/nixpkgs/345c263f2f53a3710abe117f28a5cb86d0ba4059' (2024-09-13)
→ 'github:nixos/nixpkgs/99dc8785f6a0adac95f5e2ab05cc2e1bf666d172' (2024-09-16)
</pre>
<dl> 
<dt>•</dt> 
<dd>Update only a single input of a flake in a different directory:</dd>
</dl>

<pre># nix flake update nixpkgs --flake ~/repos/another
warning: updating lock file '/home/myself/repos/another/flake.lock':
• Updated input 'nixpkgs':
  'github:NixOS/nixpkgs/3d2d8f281a27d466fa54b469b5993f7dde198375' (2023-06-30)
→ 'github:NixOS/nixpkgs/a3a3dda3bacf61e8a39258a0ed9c924eeca8e293' (2023-07-05)
</pre> <dl> 
 
<dd><b>Note</b></dd> 
 
<dd>When trying to refer to a flake in a subdirectory, write ./another instead of another. Otherwise Nix will try to look up the flake in the registry.</dd>
</dl> <h2>Description</h2>
<p>This command updates the inputs in a lock file (flake.lock). <b>By default, all inputs are updated</b>. If the lock file doesn’t exist yet, it will be created. If inputs are not in the lock file yet, they will be added.</p>
<p>Unlike other nix flake commands, nix flake update takes a list of names of inputs to update as its positional arguments and operates on the flake in the current directory. You can pass a different flake-url with --flake to override that default.</p>
<p>The related command <b></b>nix flake lock also creates lock files and adds missing inputs, but is safer as it will never update inputs already in the lock file.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--flake <i>flake-url</i></dd>
<dd>The flake to operate on. Default is the current directory.</dd></dl> <h3>Common evaluation options</h3>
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
