---
title: "gh-extension-browse(1)"
name: "gh-extension-browse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-extension-browse/"
description: "gh-extension-browse – Enter a UI for browsing, adding, and removing extensions"
---

<p>gh-extension-browse – Enter a UI for browsing, adding, and removing extensions</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh extension browse [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command will take over your terminal and run a fully interactive interface for browsing, adding, and removing gh extensions. A terminal width greater than 100 columns is recommended.</p>

<p>To learn how to control this interface, press <b>?</b> after running to see the help text.</p>

<p>Press <b>q</b> to quit.</p>

<p>Running this command with <b>--single-column</b> should make this command more intelligible for users who rely on assistive technology like screen readers or high zoom.</p>

<p>For a more traditional way to discover extensions, see:</p>

<pre>gh ext search
</pre>

<p>along with <b>gh ext install</b>, <b>gh ext remove</b>, and <b>gh repo view</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>log to /tmp/extBrowse-*  </dd> 
<dt><b>-s</b>, <b>--single-column</b></dt> 
<dd>Render TUI with only one column of text   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-extension(1)</b></p>
