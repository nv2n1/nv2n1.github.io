---
title: "FvwmAuto1(1)"
name: "fvwmauto1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmauto1/"
description: "FvwmAuto – the FVWM auto-raise module"
---

<p>FvwmAuto – the FVWM auto-raise module</p> <h2>SYNOPSIS</h2>
<p>FvwmAuto is spawned by fvwm, so no command line invocation will work. An appropriate invocation from fvwm looks like:</p><pre><code>Module FvwmAuto 200</code></pre><p>or, from a menu: Popup "Module-Popup" Title "Modules" Module "GoodStuff" GoodStuff Module "NoClutter" FvwmClean Module "FvwmIdentify" FvwmIdent Module "Banner" FvwmBanner Module "Debug" FvwmDebug Module "SaveDesktop" FvwmSave Module "AutoRaise" FvwmAuto 200 EndPopup</p><p>The numeric argument is required. It specified how long a window must retain the keyboard input focus before it is raised. The delay is measured in milliseconds, and any integer 0 or greater is acceptable.</p><h2>AUTHOR</h2>
<p>FvwmAuto just appeared one day, nobody knows how.</p>
