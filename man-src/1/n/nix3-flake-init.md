---
title: "nix3-flake-init(1)"
name: "nix3-flake-init"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-flake-init/"
description: "nix flake init – create a flake in the current directory from a template"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix flake init - create a flake in the current directory from a template</p> <h2>Synopsis</h2>
<pre><code>nix flake init [option…]</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Create a flake using the default template:</dd>
</dl>

<pre># nix flake init
</pre>
<dl> 
<dt>•</dt> 
<dd>List available templates:</dd>
</dl>

<pre># nix flake show templates
</pre>
<dl> 
<dt>•</dt> 
<dd>Create a flake from a specific template:</dd>
</dl>

<pre># nix flake init -t templates#simpleContainer
</pre> <h2>Description</h2>
<p>This command creates a flake in the current directory by copying the files of a template. It will not overwrite existing files. The default template is templates#templates.default, but this can be overridden using -t.</p> <h2>Template definitions</h2>
<p>A flake can declare templates through its templates output attribute. A template has the following attributes:</p>
<ul> <li>description: A one-line description of the template, in CommonMark syntax.</li> <li>path: The path of the directory to be copied.</li> <li>welcomeText: A block of markdown text to display when a user initializes a new flake based on this template.</li>
</ul>
<p>Here is an example:</p>

<pre>outputs = { self }: {
  templates.rust = {
    path = ./rust;
    description = &quot;A simple Rust/Cargo project&quot;;
    welcomeText = ''
      # Simple Rust/Cargo Template
      ## Intended usage
      The intended usage of this flake is...
      ## More info
      - [Rust language](https://www.rust-lang.org/)
      - [Rust on the NixOS Wiki](https://wiki.nixos.org/wiki/Rust)
      - ...
    '';
  };
  templates.default = self.templates.rust;
}
</pre> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--template / -t <i>template</i></dd>
<dd>The template to use.</dd></dl> <h3>Common evaluation options</h3>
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
<dd>Override the flake registries, redirecting <i>original-ref</i> to <i>resolved-ref</i>.</dd></dl> <h3>Logging-related options</h3>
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
