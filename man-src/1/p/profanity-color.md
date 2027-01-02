---
title: "profanity-color(1)"
name: "profanity-color"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-color/"
description: "/color – the Profanity /color command."
---

<p>/color – the Profanity /color command.</p>
 <h2>DESCRIPTION</h2>
<p>Settings for consistent color generation for nicks (XEP-0392). Including corrections for Color Vision Deficiencies. Your terminal needs to support 256 colors.</p>
 <h2>SYNOPSIS</h2>
<p>/color on|off|redgreen|blue</p><p>/color own on|off</p><h2>ARGUMENTS</h2>
<p><b>on|off|redgreen|blue</b></p>
<p>Enable or disable nick colorization for MUC nicks. 'redgreen' is for people with red/green blindness and 'blue' for people with blue blindness.</p>
<p><b>own on|off</b></p>
<p>Enable color generation for own nick. If disabled the color from the color from the theme ('me') will get used.</p>
 <h2>EXAMPLES</h2>
<p>/color off</p>

<p>/color on</p>

<p>/color blue</p>

<p>/color own off</p>
