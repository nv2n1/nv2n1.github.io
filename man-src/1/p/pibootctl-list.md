---
title: "pibootctl-list(1)"
name: "pibootctl-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-list/"
description: "pibootctl-list – pibootctl manual"
---

<p>pibootctl-list – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl list [-h] [--json | --yaml | --shell]</code></pre><h2>DESCRIPTION</h2>
<p>List all stored boot configurations.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>--json</b></dt> 
<dd>Use JSON as the output format.</dd>
</dl><dl> 
<dt><b>--yaml</b></dt> 
<dd>Use YAML as the output format.</dd>
</dl><dl> 
<dt><b>--shell</b></dt> 
<dd>Use a tab-delimited output format suitable for the shell.</dd>
</dl><h2>USAGE</h2>
<p>The <b>list</b> command is used to display the content of the store of boot configurations:</p> 
<pre>$ pibootctl list
+---------+--------+---------------------+
| Name    | Active | Timestamp           |
|---------+--------+---------------------|
| 720p    | x      | 2020-03-10 11:33:24 |
| default |        | 2020-03-10 11:32:12 |
| dpi     |        | 2020-02-01 15:46:48 |
| gpi     |        | 2020-02-01 16:13:02 |
+---------+--------+---------------------+
</pre>
<p>If one (or more) of the stored configurations match the current boot configuration, this will be indicated in the &quot;Active&quot; column. Note that equivalence is based on a hash of all files in the configuration, not on the resulting settings. Hence a simple edit like, for example, reversing the order of two lines (which might not make any difference to the resulting settings) would be sufficient to mark the configuration as &quot;different&quot;.</p>
<p>The &quot;timestamp&quot; of a stored configuration is the last modification date of that configuration (calculated as the latest modification date of all files within the configuration).</p>
<p>For developers wishing to build on top of pibootctl, options are provided to produce the output in JSON (<i>--json</i>), YAML (<i>--yaml</i>), and shell-friendly (<i>--shell</i>). These combine with all aforementioned options as expected:</p> 
<pre>$ pibootctl list --json
[{&quot;timestamp&quot;: &quot;2020-02-01T15:46:48&quot;, &quot;active&quot;: false, &quot;name&quot;: &quot;dpi&quot;},
{&quot;timestamp&quot;: &quot;2020-03-10T11:32:12&quot;, &quot;active&quot;: false, &quot;name&quot;: &quot;default&quot;},
{&quot;timestamp&quot;: &quot;2020-02-01T16:13:02&quot;, &quot;active&quot;: false, &quot;name&quot;: &quot;gpi&quot;},
{&quot;timestamp&quot;: &quot;2020-03-10T11:33:24&quot;, &quot;active&quot;: true, &quot;name&quot;: &quot;720p&quot;}]
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
