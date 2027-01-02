---
title: "pgagroal-config(1)"
name: "pgagroal-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgagroal-config/"
description: "pgagroal-config – Configuration utility for pgagroal"
---

<p>pgagroal-config - Configuration utility for pgagroal</p> <h2>SYNOPSIS</h2>
<pre><code>pgagroal-config [ -o OUTPUT_FILE ] [ -q ] [ -F ] [ -V ] [ -? ] [ COMMAND ]</code></pre><h2>DESCRIPTION</h2>
<p>pgagroal-config is a command line utility for generating and managing pgagroal configurations.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-o,<b></b></b><i><b>--output</b></i><b><b> OUTPUT_FILE</b></b></dt> 
<dd>Set the output file path. Default is ./pgagroal.conf.</dd> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>In init mode, generate a configuration file with default values without prompting the user.</dd> 
<dt><b>-F<b>,</b><b> --force</b></b></dt> 
<dd>Force overwriting the output file if it already exists.</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Display version information.</dd>
</dl><dl> 
<dt><b>-?, --help</b></dt> 
<dd>Display help.</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>init</b></dt> 
<dd>Initialize a new configuration file. The utility will prompt the user for various configuration options unless the --quiet flag is used.</dd> 
<dt><b>get &lt;FILE&gt; &lt;SECTION&gt; &lt;KEY&gt;</b></dt> 
<dd>Get the value of a configuration key from a specific section in the configuration file.</dd> 
<dt><b>set &lt;FILE&gt; &lt;SECTION&gt; &lt;KEY&gt; &lt;VALUE&gt;</b></dt> 
<dd>Set or update the value of a configuration key in a specific section. If the section or key does not exist, they will be created.</dd> 
<dt><b>del &lt;FILE&gt; &lt;SECTION&gt; [KEY]</b></dt> 
<dd>Delete a configuration key or an entire section.</dd> 
<dt><b>ls &lt;FILE&gt; [SECTION]</b></dt> 
<dd>List all sections in the configuration file, or list all keys in a specific section.</dd>
</dl><h2>EXAMPLES</h2>
<p>Generate a new configuration file:</p> <p>pgagroal-config -o pgagroal.conf init</p><p>Get a configuration value:</p> <p>pgagroal-config get pgagroal.conf pgagroal port</p><p>Set a configuration value:</p> <p>pgagroal-config set pgagroal.conf pgagroal max_connections 200</p><p>List all sections:</p> <p>pgagroal-config ls pgagroal.conf</p><h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal(1), pgagroal-cli(1), pgagroal-admin(1), pgagroal.conf(5)</p>
