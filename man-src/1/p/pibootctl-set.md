---
title: "pibootctl-set(1)"
name: "pibootctl-set"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-set/"
description: "pibootctl-set – pibootctl manual"
---

<p>pibootctl-set – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl set [-h] [--no-backup] [--all | --this-model | --this-serial]
              [--json] [--yaml] [--shell]
              [name=[value] [name=[value] ...]]</code></pre><h2>DESCRIPTION</h2>
<p>Change the value of one or more boot configuration settings. To reset the value of a setting to its default, simply omit the new value.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>name=[value]</b></dt> 
<dd>Specify one or more settings to change on the command line; to reset a setting to its default omit the value.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>--no-backup</b></dt> 
<dd>Don't take an automatic backup of the current boot configuration if one doesn't exist.</dd>
</dl><dl> 
<dt><b>--all</b></dt> 
<dd>Set the specified settings on all Pis this SD card is used with. This is the default context.</dd>
</dl><dl> 
<dt><b>--this-model</b></dt> 
<dd>Set the specified settings for this model of Pi only.</dd>
</dl><dl> 
<dt><b>--this-serial</b></dt> 
<dd>Set the specified settings for this Pi's serial number only.</dd>
</dl><dl> 
<dt><b>--json</b></dt> 
<dd>Use JSON as the input format.</dd>
</dl><dl> 
<dt><b>--yaml</b></dt> 
<dd>Use YAML as the input format.</dd>
</dl><dl> 
<dt><b>--shell</b></dt> 
<dd>Use a var=value input format suitable for the shell.</dd>
</dl><h2>USAGE</h2>
<p>The <b>set</b> command can be used at the command line to update the boot configuration:</p> 
<pre>$ sudo pibootctl set video.overscan.enabled=off
Backed up current configuration in backup-20200309-230959
</pre>
<p>Note that, if no backup of the current boot configuration exists, a backup is automatically taken (unless <i>--no-backup</i> is specified). Multiple settings can be changed at once, and settings can be reset to their default value by omitting the new value after the &quot;=&quot; sign:</p> 
<pre>$ sudo pibootctl set --no-backup serial.enabled=on serial.uart=
</pre>
<p>By default, settings are written into an &quot;[all]&quot; section in <b>config.txt</b> meaning that they will apply everywhere the SD card is moved. However, you can opt to make settings specific to the current model of Pi, or even the current Pi's serial number:</p> 
<pre>$ sudo pibootctl set --this-serial camera.enabled=on gpu.mem=128
</pre>
<p>In this case an appropriate section like &quot;[0x123456789]&quot; will be added and the settings written under there.</p>
<p>For those wishing to build an interface on top of pibootctl, JSON, YAML, and shell-friendly formats can also be used to feed new values to the <b>set</b> command:</p> 
<pre>$ cat &lt;&lt; EOF | sudo pibootctl set --json --no-backup
{&quot;serial.enabled&quot;: true, &quot;serial.uart&quot;: null}
EOF
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
