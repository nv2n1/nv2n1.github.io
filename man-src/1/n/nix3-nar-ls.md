---
title: "nix3-nar-ls(1)"
name: "nix3-nar-ls"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-nar-ls/"
description: "nix nar ls – show information about a path inside a NAR file"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix nar ls - show information about a path inside a NAR file</p> <h2>Synopsis</h2>
<pre><code>nix nar ls [option…] nar path</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>To list a specific file in a <b>NAR</b>:</dd>
</dl>

<pre># nix nar ls --long ./hello.nar /bin/hello
-r-xr-xr-x                38184 hello
</pre>
<dl> 
<dt>•</dt> 
<dd>To recursively list the contents of a directory inside a NAR, in JSON format:</dd>
</dl>

<pre># nix nar ls --json --recursive ./hello.nar /bin
{&quot;type&quot;:&quot;directory&quot;,&quot;entries&quot;:{&quot;hello&quot;:{&quot;type&quot;:&quot;regular&quot;,&quot;size&quot;:38184,&quot;executable&quot;:true,&quot;narOffset&quot;:400}}}
</pre> <h2>Description</h2>
<p>This command shows information about a <i>path</i> inside <b>Nix Archive (NAR)</b> file <i>nar</i>.</p> <h2>Options</h2>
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
