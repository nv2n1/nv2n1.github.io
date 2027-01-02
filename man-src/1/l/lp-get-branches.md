---
title: "lp-get-branches(1)"
name: "lp-get-branches"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-get-branches/"
description: "get-branches – downloads all branches related to a Launchpad team or person"
---

<p>get-branches – downloads all branches related to a Launchpad team or person</p>
 <h2>SYNOPSIS</h2>
<pre><code>get-branches [-d directory] [-o branch|checkout] -t team
get-branches team
get-branches --help</code></pre><h2>DESCRIPTION</h2>
<p><b>get-branches</b> uses the LP API to get a list of branches for a person or team and calls Bazaar to download all branches.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for <b>get-branches</b>:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-d</b>, <b>--directory</b></dt> 
<dd>Download branches to a directory other than the current directory.</dd> 
<dt><b>-o</b>, <b>--operation</b></dt> 
<dd>Specifies which Bazaar operation to use when downloading the branches; may be either <i>branch</i> or <i>checkout</i>.</dd> 
<dt><b>-t</b>, <b>--team</b></dt> 
<dd>Specifies which Launchpad team/person to download branches from. This option is required.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>get-branches</b> was written by Daniel Holbach &lt;daniel.holbach@ubuntu.com&gt;, and this manual page was written by Jonathan Patrick Davies &lt;jpds@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the GNU General Public License, version 3.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bzr/">bzr</a>(1)</b></p>
