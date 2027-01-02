---
title: "pibootctl-get(1)"
name: "pibootctl-get"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-get/"
description: "pibootctl-get – pibootctl manual"
---

<p>pibootctl-get – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl get [-h] [--json | --yaml | --shell] setting [setting ...]</code></pre><h2>DESCRIPTION</h2>
<p>Query the status of one or more boot configuration settings. If a single setting is requested then just that value is output. If multiple values are requested then both setting names and values are output. This applies whether output is in the default, JSON, YAML, or shell-friendly styles.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>setting</b></dt> 
<dd>The name(s) of the setting(s) to query; if a single setting is given its value alone is output, if multiple settings are queried the names and values of the settings are output.</dd>
</dl><dl> 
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
<dd>Use a var=value output format suitable for the shell.</dd>
</dl><h2>USAGE</h2>
<p>The <b>get</b> command is primarily of use to those wishing to build something on top of <b>pibootctl</b>; for end users wishing to query the current boot configuration the status command is of more use. When given a single setting to query the value of that setting is output on its own, in whatever output style is selected:</p> 
<pre>$ pibootctl get video.overscan.enabled
on
$ pibootctl get --json video.overscan.enabled
true
</pre>
<p>When given multiple settings, names and values of those settings are both output:</p> 
<pre>$ pibootctl get serial.enabled serial.baud serial.uart
+----------------+-------------------------+
| Name           | Value                   |
|----------------+-------------------------|
| serial.baud    | 115200                  |
| serial.enabled | on                      |
| serial.uart    | 0 (/dev/ttyAMA0; PL011) |
+----------------+-------------------------+
$ pibootctl get --json serial.enabled serial.baud serial.uart
{&quot;serial.enabled&quot;: true, &quot;serial.baud&quot;: 115200, &quot;serial.uart&quot;: 0}
</pre>
<p>Note that wildcards are not permitted with this command, unlike with the status command.</p> <h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
