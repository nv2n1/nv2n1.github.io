---
title: "textile(1)"
name: "textile"
section: "1"
letter: "t"
url: "/docs/linux/man/1-textile/"
description: "textile – Translate Textile markup language to HTML"
---

<p>textile – Translate Textile markup language to HTML</p> <h2>SYNOPSIS</h2>
<pre><code> # translate a text file to HTML, print to screen
 textile file.txt
 # translate a snippet of text to HTML
 echo "hi there" | textile
 # translate a text file, output to a file
 textile -outfile out.html file.txt
 # translate a text file, output to a legal full HTML file
 # (By default, textile doesn't output &lt;html&gt;, &lt;head&gt; and &lt;body&gt; tags)
 textile -fullpage -outfile out.html file.txt
 
 # translate a text file, output to a legal full HTML file, add title
 # (-title implies -fullpage)
 textile -title "My &lt;blink&gt;133t&lt;/blink&gt; web page" -outfile out.html file.txt</code></pre><h2>DESCRIPTION</h2>
<p>This program uses Brad Choate's Text::Textile module to convert text in the Textile markup language into HTML. For example, it will convert &quot;_hi_ there&quot; to &quot;&lt;p&gt;&lt;em&gt;hi&lt;/em&gt; there&lt;/p&gt;&quot;. Textile (developed by Dean Allen of &lt;http://textism.com&gt; lets you quickly write simple (or not so simple) text that (a) can be read as is, and (b) turns into readable HTML.</p> <h2>AUTHOR</h2>
<p>Amir Karger, akarger@cpan.org</p>
<p>Brad Choate built Text::Textile Dean Allen of Textism.com developed Textile.</p> <h2>SEE ALSO</h2>
<p>Text::Textile, &lt;http://textism.com&gt;</p>
