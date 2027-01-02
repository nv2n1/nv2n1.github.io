---
title: "pibootctl-help(1)"
name: "pibootctl-help"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-help/"
description: "pibootctl-help – pibootctl manual"
---

<p>pibootctl-help – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl help [-h] [command | setting]</code></pre><h2>DESCRIPTION</h2>
<p>With no arguments, displays the list of <b>pibootctl</b> commands. If a command name is given, displays the description and options for the named command. If a setting name is given, displays the description and default value for that setting.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>command</b></dt> 
<dd>The name of the command to output help for. The full command name must be given; abbreviations are not accepted.</dd>
</dl><dl> 
<dt><b>setting</b></dt> 
<dd>The name of the setting to output help for. <p>If the setting is not recognized, and contains an underscore ('_') character, the utility will assume it is a config.txt configuration command and attempt to output help for the setting that corresponds to it. If multiple settings correspond, their names will be printed instead.</p> </dd>
</dl><h2>USAGE</h2>
<p>The <b>help</b> command is the default command, and thus will be invoked if <b>pibootctl</b> is called with no other arguments. However it can also be used to retrieve help for specific commands:</p> 
<pre>$ pibootctl help ls
usage: pibootctl list [-h] [--json | --yaml | --shell]
List all stored boot configurations.
optional arguments:
  -h, --help  show this help message and exit
  --json      Use JSON as the format
  --yaml      Use YAML as the format
  --shell     Use a var=value or tab-delimited format suitable for the
              shell
</pre>
<p>Alternatively, it can be used to describe settings:</p> 
<pre>$ pibootctl help boot.debug.enabled
      Name: boot.debug.enabled
   Default: off
Command(s): start_debug, start_file, fixup_file
Enables loading the debugging firmware. This implies that start_db.elf (or
start4db.elf) will be loaded as the GPU firmware rather than the default
start.elf (or start4.elf). Note that the debugging firmware incorporates
the camera firmware so this will implicitly switch camera.enabled on if it
is not already.
The debugging firmware performs considerably more logging than the default
firmware but at a performance cost, ergo it should only be used when
required.
</pre>
<p>Finally, if you are more familiar with the &quot;classic&quot; boot configuration commands, it can be used to discover which <b>pibootctl</b> settings correspond to those commands:</p> 
<pre>$ pibootctl help start_file
start_file is affected by the following settings:
camera.enabled
boot.debug.enabled
boot.firmware.filename
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
