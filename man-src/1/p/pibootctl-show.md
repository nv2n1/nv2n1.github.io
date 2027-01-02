---
title: "pibootctl-show(1)"
name: "pibootctl-show"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-show/"
description: "pibootctl-show – pibootctl manual"
---

<p>pibootctl-show – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl show [-h] [-a] [--json | --yaml | --shell] name [pattern]</code></pre><h2>DESCRIPTION</h2>
<p>Display the specified stored boot configuration, or the sub-set of its settings that match the specified pattern.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the boot configuration to display.</dd>
</dl><dl> 
<dt><b>pattern</b></dt> 
<dd>If specified, only displays settings with names that match the specified pattern which may include shell globbing characters (e.g. *, ?, and simple [classes])</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>-a, --all</b></dt> 
<dd>Include all settings, regardless of modification, in the output; by default, only settings which have been modified are included.</dd>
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
<p>The <b>show</b> command is the equivalent of the status command for stored boot configurations. By default it displays only the settings in the specified configuration that have been modified from their default:</p> 
<pre>$ pibootctl show 720p
+------------------------+----------------+
| Name                   | Value          |
|------------------------+----------------|
| video.hdmi0.group      | 1 (CEA)        |
| video.hdmi0.mode       | 4 (720p @60Hz) |
+------------------------+----------------+
</pre>
<p>The full set of settings can be displayed (which is usually several pages long, and thus will implicitly invoke the system's pager) can be displayed with the <i>--all</i> option:</p> 
<pre>$ pibootctl show 720p --all
+------------------------------+----------+--------------------------------+
| Name                         | Modified | Value                          |
|------------------------------+----------+--------------------------------|
...
| video.hdmi0.enabled          |          | auto                           |
| video.hdmi0.encoding         |          | 0 (auto; 1 for CEA, 2 for DMT) |
| video.hdmi0.flip             |          | 0 (none)                       |
| video.hdmi0.group            | x        | 1 (CEA)                        |
| video.hdmi0.mode             | x        | 4 (720p @60Hz)                 |
| video.hdmi0.mode.force       |          | off                            |
| video.hdmi0.rotate           |          | 0                              |
| video.hdmi0.timings          |          | []                             |
| video.hdmi1.audio            |          | auto                           |
| video.hdmi1.boost            |          | 5                              |
...
</pre>
<p>Note that when <i>--all</i> is specified, a &quot;Modified&quot; column is included in the output to indicate which settings are no longer default.</p>
<p>As with the status command, the list of settings can be further filtered by specified a <i>pattern</i> with the command. The <i>pattern</i> can include any of the common shell wildcard characters:</p> <ul> <li><b>*</b> for any number of any character</li> <li><b>?</b> for any single character</li> <li><b>[seq]</b> for any character in <i>seq</i></li> <li><b>[!seq]</b> for any character not in <i>seq</i></li>
</ul><p>For example:</p> 
<pre>$ pibootctl show --all 720p i2c.*
+-------------+----------+--------+
| Name        | Modified | Value  |
|-------------+----------+--------|
| i2c.baud    |          | 100000 |
| i2c.enabled |          | off    |
+-------------+----------+--------+
</pre>
<p>For developers wishing to build on top of pibootctl, options are provided to produce the output in JSON (<i>--json</i>), YAML (<i>--yaml</i>), and shell-friendly (<i>--shell</i>). These combine with all aforementioned options as expected:</p> 
<pre>$ pibootctl show --json --all 720p i2c.*
{&quot;i2c.baud&quot;: 100000, &quot;i2c.enabled&quot;: false}
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
