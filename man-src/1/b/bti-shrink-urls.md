---

title: "bti-shrink-urls(1)"
name: "bti-shrink-urls"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bti-shrink-urls/"
description: "bti-shrink-urls – convert URLs to a shorter form using a web service"
---

<p>bti-shrink-urls – convert URLs to a shorter form using a web service</p> <h2>SYNOPSIS</h2>
<pre><code>bti [--escaped] [--help] [URL]</code></pre><h2>DESCRIPTION</h2>
<p>bti-shrink-urls converts URLs to a shorter form using a web service.</p>
<p>Currently http://2tu.us/ (default) and http://bit.ly / http://j.mp are supported.</p> <h2>OPTIONS</h2>
<p><b>--escaped</b></p>
<p>Don't escape special characters in the URL any more, they are already percent encoded.</p>
<p><b>--help</b></p>
<p>Print help text.</p>
<p><b>URL</b></p>
<p>Specify the URL to be converted. If no URL is given bti-shrink-urls waits for input on stdin.</p> <h2>CONFIGURATION</h2>
<p>bti-shrink-urls is configured by setting some values in ~/.bti:</p>
<p><b>shrink_host</b></p>
<p>Possible values: 2tu.us (default), bit.ly, j.mp</p>
<p><b>shrink_bitly_login</b></p>
<p>API login for bit.ly, j.mp, required if shrink_host is set to bit.ly or j.mp. See https://code.google.com/p/bitly-api/wiki/ApiDocumentation</p>
<p><b>shrink_bitly_key</b></p>
<p>API key for bit.ly, j.mp, required if shrink_host is set to bit.ly or j.mp. See https://code.google.com/p/bitly-api/wiki/ApiDocumentation</p> <h2>AUTHOR</h2>
<p>Written by Bart Trojanowski &lt;bart@jukie.net&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009 Bart Trojanowski &lt;bart@jukie.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
