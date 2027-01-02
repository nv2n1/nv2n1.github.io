---
title: "cfg-clex(1)"
name: "cfg-clex"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cfg-clex/"
description: "cfg-clex – CLEX configuration utility"
---

<p>cfg-clex – CLEX configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code>cfg-clex</code></pre><h2>DESCRIPTION</h2>
<p><b>cfg-clex</b> builds the initial configuration file for the CLEX file manager or migrates existing files from an older version.</p>
<p>Once the configuration file is created, all further changes should be made using the CLEX's configuration panel.</p> <h2>ENVIRONMENT</h2>
<p><b>cfg-clex</b> makes use of the following environment variables:</p>
<dl> 
<dt><i>PAGER</i></dt> 
<dd>Preferred pager for the view command. If not set, <i>less</i> is chosen if available, otherwise <i>more</i>.</dd> 
<dt><i>EDITOR</i></dt> 
<dd>Preferred editor for the edit command. If not set, <i>vim</i> is chosen if available, otherwise <i>vi</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>clex</i>(1)</p>
