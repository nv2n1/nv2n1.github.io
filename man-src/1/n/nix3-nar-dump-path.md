---
title: "nix3-nar-dump-path(1)"
name: "nix3-nar-dump-path"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-nar-dump-path/"
description: "nix nar dump-path – serialise a path to stdout in NAR format"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix nar dump-path - serialise a path to stdout in NAR format</p> <h2>Synopsis</h2>
<pre><code>nix nar dump-path [option…] path</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>To serialise directory foo as a <b>Nix Archive (NAR)</b>:</dd>
</dl>

<pre># nix nar pack ./foo &gt; foo.nar
</pre> <h2>Description</h2>
<p>This command generates a <b>Nix Archive (NAR)</b> file containing the serialisation of <i>path</i>, which must contain only regular files, directories and symbolic links. The NAR is written to standard output.</p> <h2>Options</h2> <h3>Logging-related options</h3>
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
