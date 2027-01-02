---
title: "fbd-theme-validate(1)"
name: "fbd-theme-validate"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbd-theme-validate/"
description: "fbd-theme-validate – Validate feedbackd themes"
---

<p>fbd-theme-validate - Validate feedbackd themes</p> <h2>SYNOPSIS</h2>
<pre><code>fbd-theme-validate [OPTIONS...] &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>fbd-theme-validate</b> parses and validates the given feedbackd theme file. If the theme specifies parent themes then these are parsed and validates as well.</p> <h3>OPTIONS</h3> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>print help and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>print version information and exit</dd> 
<dt><b><b>--compatible=COMPATIBLE</b></b></dt> 
<dd>Specify the device compatible to use. Specify this if you validate a user theme and want to simulate how it would look like on a device with compatible <b>`COMPATIBLE`</b>.</dd>
</dl><h3>EXAMPLES</h3>
<p>Validate a custom theme in the users home directory the same way as it would be loaded on a Librem 5:</p> 
<pre>fbd-theme-validate --compatible=purism,librem5 ~/.config/feedbackd/themes/custom.json
</pre>
<p>Validate the device theme for a OnePlus 6T:</p> 
<pre>fbd-theme-validate /usr/share/feedbackd/themes/oneplus,fajita.json
</pre>
<h3>See also</h3>
<p><b>feedbackd(8)</b> <b>fbcli(1)</b> <b>feedback-themes</b></p>
