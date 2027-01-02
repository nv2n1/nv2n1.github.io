---
title: "nix3-store-ls(1)"
name: "nix3-store-ls"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-store-ls/"
description: "nix store ls – show information about a path in the Nix store"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix store ls - show information about a path in the Nix store</p> <h2>Synopsis</h2>
<pre><code>nix store ls [option…] path</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>To list the contents of a store path in a binary cache:</dd>
</dl>

<pre># nix store ls --store https://cache.nixos.org/ --long --recursive /nix/store/qbhyj3blxpw2i6pb7c6grc9185nbnpvy-hello-2.10
dr-xr-xr-x                    0 ./bin
-r-xr-xr-x                38184 ./bin/hello
dr-xr-xr-x                    0 ./share
…
</pre>
<dl> 
<dt>•</dt> 
<dd>To show information about a specific file in a binary cache:</dd>
</dl>

<pre># nix store ls --store https://cache.nixos.org/ --long /nix/store/qbhyj3blxpw2i6pb7c6grc9185nbnpvy-hello-2.10/bin/hello
-r-xr-xr-x                38184 hello
</pre> <h2>Description</h2>
<p>This command shows information about <i>path</i> in a Nix store. <i>path</i> can be a top-level store path or any file inside a store path.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--directory / -d</dd>
<dd>Show directories rather than their contents.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--json</dd>
<dd>Produce output in JSON format, suitable for consumption by another program.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--long / -l</dd>
<dd>Show detailed file information.</dd></dl>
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
</pre>
<dl> 
<dt>•</dt> 
<dd><b></b>--recursive / -R</dd>
<dd>List subdirectories recursively.</dd></dl> <h3>Logging-related options</h3>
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
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
