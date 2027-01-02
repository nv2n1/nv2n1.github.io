---
title: "edbrowse-plugin-mpv(1)"
name: "edbrowse-plugin-mpv"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edbrowse-plugin-mpv/"
description: "edbrowse-plugin-mpv – play a media stream for edbrowse using mpv"
---

<p>edbrowse-plugin-mpv – play a media stream for edbrowse using mpv</p> <h2>SYNOPSIS</h2>
<pre><code>edbrowse-plugin-mpv [mpv-option...] file-or-url</code></pre><h2>DESCRIPTION</h2>
<p><b>edbrowse-plugin-mpv</b> is a helper invoked by <b>edbrowse</b>(1) through the plugin config fragments installed in <i>/usr/share/edbrowse/plugins</i>. It is not normally run by hand.</p>
<p>The script passes all its arguments on to <b><a href="/docs/linux/man/1-mpv/">mpv</a></b>(1). If the environment variable <b>PLUGINHEADERS</b> is set, its value is handed to mpv as <b>--http-header-fields</b>, so that cookies and other headers edbrowse used to reach the resource are reused for the media request.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PLUGINHEADERS</b></dt> 
<dd>HTTP headers to forward to mpv, as set by edbrowse.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>edbrowse</b>(1), <b><a href="/docs/linux/man/1-mpv/">mpv</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written for the Debian distribution.</p>
