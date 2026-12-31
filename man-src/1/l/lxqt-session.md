---

title: "lxqt-session(1)"
name: "lxqt-session"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxqt-session/"
description: "lxqt-session – This module handles starting applications under LXQt"
---

<h2>NAME.</h2>
<p><b>lxqt-session</b> - Session manager of <b>LXQt</b>: The Lightweight Qt Desktop Environment</p> <h2>SYNOPSIS</h2>
<pre><code>lxqt-session</code></pre><h2>DESCRIPTION</h2>
<p>This module handles starting applications under LXQt</p>
<p>The <b>LXQt modules</b> are desktop-independent tools and operate as daemons for the local user on desktop specific operations.</p>
<p><b>LXQt</b> is an advanced, easy-to-use, and fast desktop environment based on the Qt framework. It has been tailored for users who value simplicity, speed, and an intuitive interface, with minimal resource requirements. It comprises several optional desktop components:</p>
<p> <br/> * Session module (<i>this</i>, normally invoked by <b>startlxqt</b> (X11)) or by the compositor) <br/> * Wayland session <br/> * Configuration center <br/> * Application launcher <br/> * Desktop <br/> * Panel with optional plugins <br/> * Polkit authorization agent <br/> * SSH password access <br/> * Global shortcuts <br/> * Power management <br/> * Localization <br/> * User and system time administration <br/> * Sudo/su module (privilege elevation)</p>
<p>These components perform similar actions to those available in other desktop environments, and their names are self-descriptive. They are usually launched automatically, when choosing a <b>LXQt</b> session in the Display Manager, except Global shortcuts which is not launched under Wayland.</p> <h2>BEHAVIOR</h2>
<p>This application manages the <b>LXQt</b> session desktop behavior, module loading, and related startup programs prior loading the user workspace. By default this module loads the panel, desktop, globalshortcut, runner, notifications, policykit, and power management modules, thus it is important for a working <b>LXQt</b> session.</p> <h2>AUTOSTART</h2>
<p>The modules are only shown by default in the <b>LXQt</b> desktop environment, but an autostart action can be created for other desktop environments.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/lxqt/lxqt-session/issues</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-startlxqt/">startlxqt</a>(1)</b> LXQt session initialization and launch script (e.g. in <b>.xinitrc</b>)</p>
<p><b><a href="/docs/linux/man/1-lxqt-config-session/">lxqt-config-session</a>(1)</b> LXQt default and autostart applications settings, plus environment settings</p>
<p><b>lxqt-wayland-session(1)</b> LXQt Wayland session</p>
<p><b>lxqt-config(1)</b> LXQt Configuration Center</p>
<p><b><a href="/docs/linux/man/1-lxqt-leave/">lxqt-leave</a>(1)</b> Session logout, reboot, shutdown, suspend, hibernate and lock screen</p>
<p><b>lxqt-openssh-askpass(1)</b> Password access over ssh cryptography toolkit</p>
<p><b><a href="/docs/linux/man/1-lxqt-panel/">lxqt-panel</a>(1)</b> Desktop panel with optional plugins</p>
<p><b>lxqt-policykit-agent(1)</b> Polkit authorization agent</p>
<p><b>lxqt-globalshortcuts(1)</b> Global shortcuts // missing //</p>
<p><b>lxqt-runner(1)</b> Application launcher</p>
<p><b><a href="/docs/linux/man/1-lxqt-sudo/">lxqt-sudo</a>(1)</b> sudo/su GUI</p>
