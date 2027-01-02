---
title: "nix3-flake-metadata(1)"
name: "nix3-flake-metadata"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-flake-metadata/"
description: "nix flake metadata – show flake metadata"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix flake metadata - show flake metadata</p> <h2>Synopsis</h2>
<pre><code>nix flake metadata [option…] flake-url</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Show what dwarffs resolves to:</dd>
</dl>

<pre># nix flake metadata dwarffs
Resolved URL:  github:edolstra/dwarffs
Locked URL:    github:edolstra/dwarffs/f691e2c991e75edb22836f1dbe632c40324215c5
Description:   A filesystem that fetches DWARF debug info from the Internet on demand
Path:          /nix/store/vdyf2s1pygcl4y3dn3bm9wy7mnl8hxcv-source
Revision:      f691e2c991e75edb22836f1dbe632c40324215c5
Last modified: 2021-01-21 15:41:26
Inputs:
├───nix: github:NixOS/nix/6254b1f5d298ff73127d7b0f0da48f142bdc753c
│   ├───lowdown-src: github:kristapsdz/lowdown/1705b4a26fbf065d9574dce47a94e8c7c79e052f
│   └───nixpkgs: github:NixOS/nixpkgs/ad0d20345219790533ebe06571f82ed6b034db31
└───nixpkgs follows input 'nix/nixpkgs'
</pre>
<dl> 
<dt>•</dt> 
<dd>Show information about dwarffs in JSON format:</dd>
</dl>

<pre># nix flake metadata dwarffs --json | jq .
{
&quot;description&quot;: &quot;A filesystem that fetches DWARF debug info from the Internet on demand&quot;,
&quot;lastModified&quot;: 1597153508,
&quot;locked&quot;: {
  &quot;lastModified&quot;: 1597153508,
  &quot;narHash&quot;: &quot;sha256-VHg3MYVgQ12LeRSU2PSoDeKlSPD8PYYEFxxwkVVDRd0=&quot;,
  &quot;owner&quot;: &quot;edolstra&quot;,
  &quot;repo&quot;: &quot;dwarffs&quot;,
  &quot;rev&quot;: &quot;d181d714fd36eb06f4992a1997cd5601e26db8f5&quot;,
  &quot;type&quot;: &quot;github&quot;
},
&quot;locks&quot;: { ... },
&quot;original&quot;: {
  &quot;id&quot;: &quot;dwarffs&quot;,
  &quot;type&quot;: &quot;indirect&quot;
},
&quot;originalUrl&quot;: &quot;flake:dwarffs&quot;,
&quot;path&quot;: &quot;/nix/store/l06r23gw4psl1f547il2hbnwnxaplbaz-source&quot;,
&quot;resolved&quot;: {
  &quot;owner&quot;: &quot;edolstra&quot;,
  &quot;repo&quot;: &quot;dwarffs&quot;,
  &quot;type&quot;: &quot;github&quot;
},
&quot;resolvedUrl&quot;: &quot;github:edolstra/dwarffs&quot;,
&quot;revision&quot;: &quot;d181d714fd36eb06f4992a1997cd5601e26db8f5&quot;,
&quot;url&quot;: &quot;github:edolstra/dwarffs/d181d714fd36eb06f4992a1997cd5601e26db8f5&quot;
}
</pre> <h2>Description</h2>
<p>This command shows information about the flake specified by the flake reference <i>flake-url</i>. It resolves the flake reference using the <b>flake registry</b>, fetches it, and prints some meta data. This includes:</p>
<ul> <li>Resolved URL: If <i>flake-url</i> is a flake identifier, then this is the flake reference that specifies its actual location, looked up in the flake registry.</li> <li>Locked URL: A flake reference that contains a commit or content hash and thus uniquely identifies a specific flake version.</li> <li>Description: A one-line description of the flake, taken from the description field in flake.nix.</li> <li>Path: The store path containing the source code of the flake.</li> <li>Revision: The Git or Mercurial commit hash of the locked flake.</li> <li>Revisions: The number of ancestors of the Git or Mercurial commit of the locked flake. Note that this is not available for github flakes.</li> <li>Last modified: For Git or Mercurial flakes, this is the commit time of the commit of the locked flake; for tarball flakes, it’s the most recent timestamp of any file inside the tarball.</li> <li>Inputs: The flake inputs with their corresponding lock file entries.</li>
</ul>
<p>With --json, the output is a JSON object with the following fields:</p>
<ul> <li>original and originalUrl: The flake reference specified by the user (<i>flake-url</i>) in attribute set and URL representation.</li> <li>resolved and resolvedUrl: The resolved flake reference (see above) in attribute set and URL representation.</li> <li>locked and lockedUrl: The locked flake reference (see above) in attribute set and URL representation.</li> <li>description: See Description above.</li> <li>path: See Path above.</li> <li>revision: See Revision above.</li> <li>revCount: See Revisions above.</li> <li>lastModified: See Last modified above.</li> <li>locks: The contents of flake.lock.</li>
</ul> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--json</dd>
<dd>Produce output in JSON format, suitable for consumption by another program.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-pretty</dd>
<dd>Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines.</dd></dl>

<pre>            See `--pretty`.
</pre>
<dl> 
<dt>•</dt> 
<dd><b></b>--pretty</dd>
<dd>Print multi-line, indented JSON output for readability.</dd></dl>

<pre>            Default: indent if output is to a terminal.
            This option is only effective when `--json` is also specified.
</pre> <h3>Common evaluation options</h3>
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
