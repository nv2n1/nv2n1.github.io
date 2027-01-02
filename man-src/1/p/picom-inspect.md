---
title: "picom-inspect(1)"
name: "picom-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picom-inspect/"
description: "picom-inspect – easily test your picom rules"
---

<p>picom-inspect – easily test your picom rules</p> <h2>SYNOPSIS</h2>
<pre><code>picom-inspect [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>picom-inspect</b> matches your picom rules against a window of your choosing. It helps you test your rules, and shows you which ones of your rules (don’t) work.</p> <h2>OPTIONS</h2>
<p><b>picom-inspect</b> accepts all options that <b>picom</b> does. Naturally, most of those options will not be relevant.</p>
<p>These are some of the options you might find useful (See <b>picom</b>(1) for descriptions of what they do):</p>
<p><b>--config</b>, <b>--log-level</b>, <b>--log-file</b>, all the options related to rules.</p>
<p><b>picom-inspect</b> also accepts some extra options:</p> <p><b>--monitor</b></p>
<p>Keep <b>picom-inspect</b> running in a loop, and dump information every time something changed about a window.</p> <h2>NOTES</h2>
<p><b>picom-inspect</b> is prototype right now. If you find any bug, for example, if rules are matched differently compared to <b>picom</b>, please submit bug reports to:</p>
<p><i></i> &lt;https://github.com/yshui/picom&gt;</p> <h2>RESOURCES</h2>
<p>Homepage: <i></i> &lt;https://github.com/yshui/picom&gt;</p> <h2>SEE ALSO</h2>
<p><b>xcompmgr</b>(1), <b>picom</b>(1)</p> <h2>AUTHOR</h2>
<p>Yuxuan Shui</p>
