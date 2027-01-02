---
title: "swayidle(1)"
name: "swayidle"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swayidle/"
description: "swayidle – Idle manager for Wayland"
---

<p>swayidle – Idle manager for Wayland</p> <h2>SYNOPSIS</h2>
<pre><code>swayidle [options] [events...]</code></pre><h2>OPTIONS</h2>
<p><b>-C</b> &lt;path&gt;</p>
<p>The config file to use. By default, the following paths are checked in the following order: $XDG_CONFIG_HOME/swayidle/config, $HOME/.swayidle/config. Config file entries are events as described in the EVENTS section. Specifying events in the config and as arguments is not mutually exclusive.</p>
<p><b>-h</b></p>
<p>Show help message and quit.</p>
<p><b>-d</b></p>
<p>Enable debug output.</p>
<p><b>-w</b></p>
<p>Wait for command to finish executing before continuing, helpful for ensuring that a <b>before-sleep</b> command has finished before the system goes to sleep.</p><p>Note: using this option causes swayidle to block until the command finishes.</p> <p><b>-S</b> &lt;seat-name&gt;</p>
<p>Specify which seat to use. By default, if no name is specified, an arbitrary seat will be picked instead.</p> <h2>DESCRIPTION</h2>
<p>swayidle listens for idle activity on your Wayland compositor and executes tasks on various idle-related events. You can specify any number of events at the command line and in the config file.</p> <h2>EVENTS</h2>
<p><b>timeout</b> &lt;timeout&gt; &lt;timeout command&gt; [resume &lt;resume command&gt;]</p>
<p>Execute <i>timeout command</i> if there is no activity for &lt;timeout&gt; seconds.</p><p>If you specify &quot;resume &lt;resume command&gt;&quot;, <i>resume command</i> will be run when there is activity again.</p> <p><b>before-sleep</b> &lt;command&gt;</p>
<p>If built with systemd support, executes <i>command</i> before systemd puts the computer to sleep.</p><p>Note: this only delays sleeping up to the limit set in <b><a href="/docs/linux/man/5-logind-conf/">logind.conf</a>(5)</b> by the option InhibitDelayMaxSec. A command that has not finished by then will continue running after resuming from sleep.</p> <p><b>after-resume</b> &lt;command&gt;</p>
<p>If built with systemd support, executes <i>command</i> after logind signals that the computer resumed from sleep.</p>
<p><b>lock</b> &lt;command&gt;</p>
<p>If built with systemd support, executes <i>command</i> when logind signals that the session should be locked</p>
<p><b>unlock</b> &lt;command&gt;</p>
<p>If built with systemd support, executes <i>command</i> when logind signals that the session should be unlocked</p>
<p><b>idlehint</b> &lt;timeout&gt;</p>
<p>If built with systemd support, set IdleHint to indicate an idle logind/elogind session after &lt;timeout&gt; seconds. Adding an idlehint event will also cause swayidle to call SetIdleHint(false) when run, on resume, unlock, etc.</p>
<p>All commands are executed in a shell.</p> <h2>SIGNALS</h2>
<p>swayidle responds to the following signals:</p>
<p><b>SIGTERM, SIGINT</b></p>
<p>Run all pending resume commands. When finished swayidle will terminate.</p>
<p><b>SIGUSR1</b></p>
<p>Immediately enter idle state.</p> <h2>EXAMPLE</h2> <pre>swayidle -w \
	timeout 300 'swaylock -f -c 000000' \
	timeout 600 'swaymsg &quot;output * power off&quot;' \
		resume 'swaymsg &quot;output * power on&quot;' \
	before-sleep 'swaylock -f -c 000000'</pre> <p>This will lock your screen after 300 seconds of inactivity, then turn off your displays after another 300 seconds, and turn your screens back on when resumed. It will also lock your screen before your computer goes to sleep.</p>
<p>To make sure swayidle waits for swaylock to lock the screen before it releases the inhibition lock, the <b>-w</b> options is used in swayidle, and <b>-f</b> in swaylock.</p> <h2>AUTHORS</h2>
<p>Maintained by Drew DeVault &lt;sir@cmpwn.com&gt;, who is assisted by other open source contributors. For more information about swayidle development, see https://github.com/swaywm/swayidle.</p> <h2>SEE ALSO</h2>
<p><b>sway</b>(5) <b>swaymsg</b>(1) <b>sway-input</b>(5) <b>sway-output</b>(5) <b>sway-bar</b>(5) <b><a href="/docs/linux/man/1-loginctl/">loginctl</a></b>(1)</p>
