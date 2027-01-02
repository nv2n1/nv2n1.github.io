---
title: "listplugins(1)"
name: "listplugins"
section: "1"
letter: "l"
url: "/docs/linux/man/1-listplugins/"
description: "listplugins – list available LADSPA plugins"
---

<p>listplugins – list available LADSPA plugins</p> <h2>SYNOPSIS</h2>
<pre><code>listplugins</code></pre><h2>DESCRIPTION</h2>
<p><b>listplugins</b> gives out a brief list of information about all available LADSPA plugins.</p> <h2>FILES</h2>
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
<p>ladspa-sdk was written by Richard Furse (richar@muse.demon.co.uk). This manpage was written by Junichi Uekawa (dancer@debian.org).</p> <h2>SEE ALSO</h2>
<p><b>analyseplugin</b>(1), <b>applyplugin</b>(1) </p>
