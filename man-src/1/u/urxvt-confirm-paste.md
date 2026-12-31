---

title: "urxvt-confirm-paste(1)"
name: "urxvt-confirm-paste"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-confirm-paste/"
description: "confirm-paste – ask for confirmation before pasting control characters"
---

<p>confirm-paste – ask for confirmation before pasting control characters</p> <h2>DESCRIPTION</h2>
<p>Displays a confirmation dialog when a paste containing control characters is detected. The user can choose &quot;y&quot; to either paste a sanitized variant where all control characters are removed, &quot;p&quot; to paste the string unmodified or &quot;n&quot; to drop the paste request completely.</p>
<p>This is mostly meant as a defense-in-depth mechanism to protect against the common web browser bug of you selecting some text but the browser pasting a completely different text, which has some attack potential.</p>
<p>It can also be useful to prevent you from accidentally pasting large amounts of text.</p> <h3>DETAILS</h3>
<p>If a string containing unicode control characters (specifically U+0000 .. U+001F currrently) is pasted into the terminal, this extension will ask whether it should be pasted. Strings without control characters get pasted without prompt.</p>
<p>When a sanitized version is pasted (choice &quot;y&quot;), then contiguous sequences of those control characters will be replaced by a single spaces.</p>
<p>The exact detection and sanitization algorithm is subject to change in future versions.</p>
