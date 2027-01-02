---
title: "edbrowse-plugin-chrome(1)"
name: "edbrowse-plugin-chrome"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edbrowse-plugin-chrome/"
description: "edbrowse-plugin-chrome – render a page with headless Chrome for edbrowse"
---

<p>edbrowse-plugin-chrome – render a page with headless Chrome for edbrowse</p> <h2>SYNOPSIS</h2>
<pre><code>edbrowse-plugin-chrome url</code></pre><h2>DESCRIPTION</h2>
<p><b>edbrowse-plugin-chrome</b> is a helper invoked by <b>edbrowse</b>(1) through the plugin config fragments installed in <i>/usr/share/edbrowse/plugins</i>. It is not normally run by hand.</p>
<p>It drives a headless Chrome through Selenium, waits for the page to settle, and writes the resulting HTML to standard output. This is meant for pages whose content only appears after scripting that edbrowse's own engine cannot run. Images are disabled.</p>
<p>edbrowse selects it by prefixing the URL with <i>chrmrndr://</i>, which the script strips again; a plain path is accepted too and is converted to a <i>file://</i> URL.</p> <h2>DEPENDENCIES</h2>
<p>Needs <b>python3-selenium</b> and a Chrome or Chromium binary with a matching driver. Neither is pulled in by the package, since the plugin is optional.</p> <h2>EXIT STATUS</h2>
<p>Non-zero if no URL was given, or if Chrome cannot be started.</p> <h2>SEE ALSO</h2>
<p><b>edbrowse</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written for the Debian distribution.</p>
