---
title: "xapers-adder(1)"
name: "xapers-adder"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xapers-adder/"
description: "xapers-adder – \"gui\" to import individual documents into Xapers database"
---

<p>xapers-adder – &quot;gui&quot; to import individual documents into Xapers database</p> <h2>SYNOPSIS</h2>
<pre><code>xapers-adder file.pdf</code></pre><h2>DESCRIPTION</h2>
<p>The specified PDF file is displayed (using <b><a href="/docs/linux/man/1-xdg-open/">xdg-open</a></b>(1)), then a terminal is opened (<b><a href="/docs/linux/man/1-x-terminal-emulator/">x-terminal-emulator</a></b>(1)) executing the following command:</p>
<p> <br/> xapers add --file=&lt;file.pdf&gt; --tags=new --prompt --view</p>
<p>This program is useful to use as your PDF handler in your browser.</p>
<p>See <b>xapers</b>(1) for more information.</p>
 <h2>CONTACT</h2>
<p>Feel free to email the author:</p>
<p> <br/> Jameson Rollins &lt;jrollins@finestructure.net&gt;</p>
