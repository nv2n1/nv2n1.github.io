---
title: "analyseplugin(1)"
name: "analyseplugin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-analyseplugin/"
description: "analyseplugin – analyse plugin syntax"
---

<p>analyseplugin – analyse plugin syntax</p> <h2>SYNOPSIS</h2>
<pre><code>analyseplugin [-l] plugin name</code></pre><h2>DESCRIPTION</h2>
<p><b>analyseplugin</b> gives out a detailed information about LADSPA plugin and its properties.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Gives a brief listing (one line per plugin) instead of a more detailed output.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/lib/ladspa/*.so</b></dt> 
<dd>LADSPA plugin files are installed here by default.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LADSPA_PATH</b></dt> 
<dd>should be set to something like &quot;/usr/local/lib/ladspa:/usr/lib/ladspa:&quot; for plugins to be found at all.</dd>
</dl> <h2>BUGS</h2>
<p>Requires environmental variable to work properly.</p> <h2>CONFORMING TO</h2>
<p><b>LADSPA</b> standard, by <b>linux-audio-dev</b> mailing list members.</p> <h2>AUTHOR</h2>
<p>ladspa-sdk was written by Richard Furse (richard@muse.demon.co.uk). This manpage was written by Junichi Uekawa (dancer@debian.org).</p> <h2>SEE ALSO</h2>
<p><b>listplugins</b>(1), <b>applyplugin</b>(1) </p>
