---
title: "pibootctl-status(1)"
name: "pibootctl-status"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-status/"
description: "pibootctl-status – pibootctl manual"
---

<p>pibootctl-status – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl status [-h] [-a] [--json | --yaml | --shell] [pattern]</code></pre><h2>DESCRIPTION</h2>
<p>Output the current value of modified boot time settings that match the specified pattern (or all if no pattern is provided). The <i>--all</i> option may be specified to output all boot settings regardless of modification state.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>pattern</b></dt> 
<dd>If specified, only displays settings with names that match the specified <i>pattern</i> which may include shell globbing characters (e.g. *, ?, and simple [classes]).</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>-a, --all</b></dt> 
<dd>Include all settings, regardless of modification, in the output. By default, only settings which have been modified are included.</dd>
</dl><dl> 
<dt><b>--json</b></dt> 
<dd>Use JSON as the output format.</dd>
</dl><dl> 
<dt><b>--yaml</b></dt> 
<dd>Use YAML as the output format.</dd>
</dl><dl> 
<dt><b>--shell</b></dt> 
<dd>Use a var=value format suitable for the shell.</dd>
</dl><h2>USAGE</h2>
<p>By default, the <b>status</b> command only outputs boot time settings which have been modified:</p> 
<pre>$ pibootctl status
+-------------+-------+
| Name        | Value |
|-------------+-------|
| i2c.enabled | on    |
| spi.enabled | on    |
+-------------+-------+
</pre>
<p>The full set of settings (which is usually several pages long, and thus will implicitly invoke the system's pager) can be displayed with the <i>--all</i> option:</p> 
<pre>$ pibootctl status --all
+------------------------------+----------+--------------------------+
| Name                         | Modified | Value                    |
|------------------------------+----------+--------------------------|
...
| i2c.baud                     |          | 100000                   |
| i2c.enabled                  | x        | on                       |
| i2s.enabled                  |          | off                      |
| serial.baud                  |          | 115200                   |
| serial.clock                 |          | 48000000                 |
| serial.enabled               |          | on                       |
| serial.uart                  |          | 0 (/dev/ttyAMA0; PL011)  |
| spi.enabled                  | x        | on                       |
| video.cec.enabled            |          | on                       |
...
</pre>
<p>Note that when <i>--all</i> is specified, a &quot;Modified&quot; column is included in the output to indicate which settings are no longer default.</p>
<p>The list of settings can be further filtered by specified a <i>pattern</i> with the command. The <i>pattern</i> can include any of the common shell wildcard characters:</p> <ul> <li><b>*</b> for any number of any character</li> <li><b>?</b> for any single character</li> <li><b>[seq]</b> for any character in <i>seq</i></li> <li><b>[!seq]</b> for any character not in <i>seq</i></li>
</ul><p>For example:</p> 
<pre>$ pibootctl status --all i2c.*
+-------------+----------+--------+
| Name        | Modified | Value  |
|-------------+----------+--------|
| i2c.baud    |          | 100000 |
| i2c.enabled | x        | on     |
+-------------+----------+--------+
</pre>
<p>For developers wishing to build on top of pibootctl, options are provided to produce the output in JSON (<i>--json</i>), YAML (<i>--yaml</i>), and shell-friendly (<i>--shell</i>). These combine with all aforementioned options as expected:</p> 
<pre>$ pibootctl status --json --all i2c.*
{&quot;i2c.baud&quot;: 100000, &quot;i2c.enabled&quot;: true}
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
