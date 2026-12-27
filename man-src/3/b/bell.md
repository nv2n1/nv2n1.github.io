---
title: "bell(3)"
name: "bell"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bell/"
description: "bell – Ring a display's bell"
---

<p>bell – Ring a display's bell</p> <h2>SYNOPSIS</h2>
<p>bell ?-displayof window? ?-nice?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command rings the bell on the display for <i>window</i> and returns an empty string. If the <b>-displayof</b> option is omitted, the display of the application's main window is used by default. The command uses the current bell-related settings for the display, which may be modified with programs such as <b>xset</b>.</p>
<p>If <b>-nice</b> is not specified, this command also resets the screen saver for the screen. Some screen savers will ignore this, but others will reset so that the screen becomes visible again.</p> <h2>KEYWORDS</h2>
<p>beep, bell, ring</p>
