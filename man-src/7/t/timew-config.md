---
title: "timew-config(7)"
name: "timew-config"
section: "7"
letter: "t"
url: "/docs/linux/man/7-timew-config/"
description: "timew-config – Timewarrior configuration file and override options"
---

<p>timew-config – Timewarrior configuration file and override options</p> <h2>SYNOPSIS</h2>
<pre><code>timew rc.&lt;name&gt;=&lt;value&gt; &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Timewarrior stores its configuration in the user’s home directory in <i>~/.timewarrior/timewarrior.cfg</i> on non-Unix systems (e.g. Windows).</p>
<p>On Unix systems, XDG Base Directory specification is supported, if <i>~/.timewarrior</i> directory doesn’t exist (old config directory is still supported and has precedence over XDG BD compliant locations).</p>
<p>This means configuration is stored in <i>$XDG_CONFIG_HOME/timewarrior/timewarrior.cfg</i>, which defaults to <i>~/.config/timewarrior/timewarrior.cfg</i> if <i>$XDG_CONFIG_HOME</i> environment variable is not specified.</p>
<p>Those wanting to migrate their data to a new directory scheme, might do that with following shell snippet:</p>
 <pre>LEGACY=&quot;${HOME}/.timewarrior&quot;
CONFIG_DIR=&quot;${XDG_CONFIG_HOME:-$HOME/.config}/timewarrior&quot;
DATA_DIR=&quot;${XDG_DATA_HOME:-$HOME/.local/share}/timewarrior&quot;
mkdir -p &quot;${CONFIG_DIR}&quot;
mkdir -p &quot;${DATA_DIR}&quot;
mv &quot;${LEGACY}/timewarrior.cfg&quot; &quot;${CONFIG_DIR}&quot;
mv &quot;${LEGACY}/extensions&quot; &quot;${CONFIG_DIR}&quot;
mv &quot;${LEGACY}/data&quot; &quot;${DATA_DIR}&quot;
rmdir &quot;${LEGACY}&quot;</pre> <p>This file contains a mix of rules and configuration settings. Note that the TIMEWARRIORDB environment variable can be set to override this location.</p>
<p>The values 'true', '1', 'y', 'yes' and 'on' are all equivalent and enable a setting. Any other value means disable the setting.</p>
<p>Default values may be overridden by timewarrior.cfg values, which may in turn be overridden on the command line using: <b>rc.</b><i>&lt;name&gt;</i><b>=</b><i>&lt;value&gt;</i></p>
<p>For example, to turn off verbose mode:</p>
 <pre>rc.verbose=0</pre> <p>Note that hints can also do this (:quiet).</p> <h2>CONFIGURATION</h2>
<p><b>confirmation</b></p>
<p>Determines whether harmful operations require interactive confirmation.</p><p>May be overridden by the ':yes' hint.</p>
<p>Default value is 'yes'.</p> <p><b>verbose</b></p>
<p>Determines whether Timewarrior generates feedback.</p><p>May be overridden by the ':quiet' hint.</p>
<p>Default value is 'yes'.</p> <p><b>debug</b></p>
<p>Determines whether diagnostic debugging information is shown.</p><p>Useful for troubleshooting, but not for general use.</p>
<p>Default value is 'off'.</p> <p><b>debug.indicator</b></p>
<p>The debug output prefix string.</p><p>Default value is '&gt;&gt;'.</p>
