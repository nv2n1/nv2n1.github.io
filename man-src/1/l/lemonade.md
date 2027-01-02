---
title: "lemonade(1)"
name: "lemonade"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lemonade/"
description: "lemonade – command line interface"
---

<p>lemonade – command line interface</p> <h2>SYNOPSIS</h2>
<pre><code>lemonade [OPTIONS] [SUBCOMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>Lemonade CLI - HTTP client for Lemonade Server</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>,--help</dt> 
<dd>Display help information</dd> 
<dt><b>--help-all</b></dt> 
<dd>Display help information for all subcommands</dd> 
<dt><b>-v</b>,--version</dt> 
<dd>Display program version information and exit</dd> 
<dt><b>--host</b> HOST [127.0.0.1]</dt> 
<dd>(Env:LEMONADE_HOST) Server host</dd> 
<dt><b>--port</b> PORT [13305]</dt> 
<dd>(Env:LEMONADE_PORT) Server port</dd> 
<dt><b>--api-key</b> KEY (Env:LEMONADE_API_KEY, Env:LEMONADE_ADMIN_API_KEY)</dt> 
<dd>API key for authentication. If both LEMONADE_ADMIN_API_KEY and LEMONADE_API_KEY are set, LEMONADE_ADMIN_API_KEY takes precedence.</dd>
</dl> <h3>Subcommands:</h3>
<dl> 
<dt>status</dt> 
<dd>Check server status</dd> 
<dt>list</dt> 
<dd>List available models</dd> 
<dt>pull</dt> 
<dd>Pull/download a model</dd> 
<dt>import</dt> 
<dd>Import a model from JSON file or remote recipe flow</dd> 
<dt>delete</dt> 
<dd>Delete a model</dd> 
<dt>load</dt> 
<dd>Load a model</dd> 
<dt>unload</dt> 
<dd>Unload a model (or all models)</dd> 
<dt>run</dt> 
<dd>Load a model and open the webapp in browser</dd> 
<dt>backends</dt> 
<dd>List available recipes and backends</dd> 
<dt>export</dt> 
<dd>Export model information to JSON</dd> 
<dt>launch</dt> 
<dd>Launch an agent with a model</dd> 
<dt>scan</dt> 
<dd>Scan for network beacons</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>lemonade</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lemonade</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lemonade</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
