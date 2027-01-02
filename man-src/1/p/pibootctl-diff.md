---
title: "pibootctl-diff(1)"
name: "pibootctl-diff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-diff/"
description: "pibootctl-diff – pibootctl manual"
---

<p>pibootctl-diff – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl diff [-h] [--json | --yaml | --shell] [left] right</code></pre><h2>DESCRIPTION</h2>
<p>Display the settings that differ between two stored boot configurations, or between one stored boot configuration and the current configuration.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>left</b></dt> 
<dd>The boot configuration to compare from, or the current configuration if omitted.</dd>
</dl><dl> 
<dt><b>right</b></dt> 
<dd>The boot configuration to compare against.</dd>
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
<dd>Use a tab-delimited output format suitable for the shell.</dd>
</dl><h2>USAGE</h2>
<p>The <b>diff</b> command is used to display the differences between two boot configurations; either two stored configurations (if two names are supplied on the command line), or between the current boot configuration and a stored one (if one name is supplied on the command line):</p> 
<pre>$ sudo pibootctl save default
$ sudo pibootctl set video.hdmi0.group=1 video.hdmi0.mode=4
$ pibootctl diff default
+-------------------+----------------+--------------------+
| Name              | &lt;Current&gt;      | default            |
|-------------------+----------------+--------------------|
| video.hdmi0.group | 1 (CEA)        | 0 (auto from EDID) |
| video.hdmi0.mode  | 4 (720p @60Hz) | 0 (auto from EDID) |
+-------------------+----------------+--------------------+
$ sudo pibootctl save 720p
$ pibootctl diff default 720p
+-------------------+--------------------+----------------+
| Name              | default            | 720p           |
|-------------------+--------------------+----------------|
| video.hdmi0.group | 0 (auto from EDID) | 1 (CEA)        |
| video.hdmi0.mode  | 0 (auto from EDID) | 4 (720p @60Hz) |
+-------------------+--------------------+----------------+
</pre>
<p>For developers wishing to build on top of pibootctl, options are provided to produce the output in JSON (<i>--json</i>), YAML (<i>--yaml</i>), and shell-friendly (<i>--shell</i>):</p> 
<pre>$ pibootctl diff --json default 720p
{&quot;video.hdmi0.mode&quot;: {&quot;right&quot;: 4, &quot;left&quot;: 0}, &quot;video.hdmi0.group&quot;:
{&quot;right&quot;: 1, &quot;left&quot;: 0}}
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
