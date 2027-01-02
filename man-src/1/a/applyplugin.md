---
title: "applyplugin(1)"
name: "applyplugin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-applyplugin/"
description: "applyplugin – apply LADSPA plugin to an audio file"
---

<p>applyplugin – apply LADSPA plugin to an audio file</p> <h2>SYNOPSIS</h2>
<pre><code>applyplugin [-s[seconds]] &lt;input wave file&gt; &lt;output wave file&gt; &lt;LADSPA plugin file name&gt; &lt;plugin label&gt; &lt;Control1&gt; &lt;Control2&gt; ... [&lt;LADSPA plugin file name&gt; &lt;plugin label&gt; &lt;Control1&gt; &lt;Control2&gt; ... ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>applyplugin</b> applies a series of LADSPA plugins to an audio data source to create a destination audio file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s[</b><i>seconds</i><b>]</b></dt> 
<dd>Add seconds of silence after end of input file.</dd>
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
<p><b>listplugins</b>(1), <b>analyseplugin</b>(1) </p>
