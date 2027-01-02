---
title: "requestchoice(1)"
name: "requestchoice"
section: "1"
letter: "r"
url: "/docs/linux/man/1-requestchoice/"
description: "requestchoice – request a user choice"
---

<p>requestchoice – request a user choice</p> <h2>SYNOPSIS</h2>
<pre><code>requestchoice title text [ b1 ] [ b2 ] [ ... ] [ b0 ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>requestchoice</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>requestchoice</b> is a program that pops up a window with a title, a textarea, and one or more buttons from which the user can chose one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>title</b></dt> 
<dd>The title of the request window.</dd> 
<dt><b>text</b></dt> 
<dd>The text in the body of the request window.</dd> 
<dt><b>b1, b2, ...</b></dt> 
<dd>The text on the button. They're numbered from left to right, with the rightmost button being &quot;button 0&quot; and the leftmost being &quot;button 1&quot;. When clicked, requestchoice will print the button number to <i>stdout</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>amiwm</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jorgen Schaefer &lt;forcer@mindless.com&gt; for the Debian GNU/Linux system (but may be used by others).</p>
