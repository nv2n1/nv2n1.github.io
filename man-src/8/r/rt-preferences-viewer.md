---
title: "rt-preferences-viewer(8)"
name: "rt-preferences-viewer"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-preferences-viewer/"
description: "rt-preferences-viewer – show user defined preferences"
---

<p>rt-preferences-viewer – show user defined preferences</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-preferences-viewer
    rt-preferences-viewer --user=falcone
        show only the falcone user's preferences
    rt-preferences-viewer --option=EmailFrequency
        show users who have set the EmailFrequency config option</code></pre><h2>DESCRIPTION</h2>
<p>This script shows user settings of preferences. If a user is using the system default, it will not be listed. You can limit to a user name or id or to users with a particular option set.</p>
