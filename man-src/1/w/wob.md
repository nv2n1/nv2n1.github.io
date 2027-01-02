---
title: "wob(1)"
name: "wob"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wob/"
description: "wob – Wayland Overlay Bar"
---

<p>wob – Wayland Overlay Bar</p> <h2>DESCRIPTION</h2>
<p>wob is a lightweight overlay volume/backlight/progress/anything bar for Wayland.</p> <h2>SYNOPSIS</h2>
<pre><code>wob [options...]</code></pre><h2>OPTIONS</h2>
<p><b>-c, --config &lt;file&gt;</b></p>
<p>Configuration file location.</p>
<p><b>-v, --verbose</b></p>
<p>Increase verbosity of messages, defaults to errors and warnings only.</p>
<p><b>-V, --version</b></p>
<p>Show the version number and quit.</p>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p> <h2>USAGE</h2>
<p>wob reads values to display from standard input in the following formats:</p>
<p>&lt;value&gt;</p>
<p>or</p>
<p>&lt;value&gt; &lt;style&gt;</p>
<p>Where &lt;value&gt; is number in interval from 0 to <b>max</b> and &lt;style&gt; is style defined in <b>wob.ini</b>(5).</p> <h2>CONFIGURATION</h2>
<p>wob searches for a config file in the following locations, in this order:</p>
<p>1. $XDG_CONFIG_HOME/wob/wob.ini 2. ~/.config/wob/wob.ini 3. /etc/wob/wob.ini</p>
<p>For information on the config file format, see <b>wob.ini</b>(5).</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables have an effect on wob:</p>
<p><b>WOB_DISABLE_PLEDGE</b></p>
<p>Disable seccomp syscall filtering on Linux. Set this if you are having trouble running wob with tools like valgrind.</p> <h2>See also</h2>
<p><b>wob.ini</b>(5)</p>
