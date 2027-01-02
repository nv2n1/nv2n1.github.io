---
title: "dpt-gen-itp(1)"
name: "dpt-gen-itp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-gen-itp/"
description: "dpt-gen-itp – generate ITP trivia"
---

<p>dpt-gen-itp – generate ITP trivia</p> <h2>SYNOPSIS</h2>
<pre><code>"dpt gen-itp &gt; tmp &amp;&amp; $EDITOR tmp &amp;&amp; sendmail &lt; tmp"</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt gen-itp</b> can help in constructing the Intent To Package bug report which is to be filed when one starts working on a package. The script itself doesn't send the mail, but prepares the boiler-plate so that you don't have to worry about the proper format or other trivia.</p>
<p><b>dpt gen-itp</b> gets the information from <i>debian/control</i> and <i>debian/copyright</i>, so filling up these files with real data will help.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, Ryan Niebur</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
