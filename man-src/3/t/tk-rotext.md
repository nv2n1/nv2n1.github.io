---
title: "Tk::ROText(3)"
name: "tk-rotext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-rotext/"
description: "Tk::ROText – 'readonly' perl/Tk Text widget"
---

<p>Tk::ROText – 'readonly' perl/Tk Text widget</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::ROText;
    ...
    $ro = $mw-&gt;ROText(?options,...?);</code></pre><h2>DESCRIPTION</h2>
<p>This &quot;<i>IS A</i>&quot; text widget with all bindings removed that would alter the contents of the text widget. The contents can still be modified via method calls.</p> <h3>BINDINGS</h3>
<p>Only read-only bindings from Tk::Text are available in <b>Tk::ROText</b>. Additionally the following bindings are defined:</p>
<dl> 
<dt>&lt;space&gt;</dt> 
<dd>Move the cursor forward by one screenful.</dd> 
<dt>&lt;BackSpace&gt;</dt> 
<dd>Move the cursor backward by one screenful.</dd>
</dl> <h2>KEYWORDS</h2>
<p>widget, text, readonly</p> <h2>SEE ALSO</h2>
<p>Tk::Text</p>
