---
title: "Tk::Reindex(3)"
name: "tk-reindex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-reindex/"
description: "Tk::Reindex – change the base index of Text-like widgets"
---

<p>Tk::Reindex – change the base index of Text-like widgets</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::ReindexedText;
    $t1=$w-&gt;ReindexedText(-linestart =&gt; 2);
    use Tk::ReindexedROText;
    $t2=$w-&gt;ReindexedROText(-linestart =&gt; 0);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new widget class based on <b>Text</b>-like widgets that can redefine the line number base (normally <b>Text</b> widgets start line numbers at 1), or possibly other manipulations on indexes.</p> <h2>STANDARD OPTIONS</h2>
<p>The newly-defined widget takes all the same options as the base widget, which defaults to <b>Text</b>.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name: <b>lineStart</b></dt> 
 
<dt>Class: <b>LineStart</b></dt> 
 
<dt>Switch: <b>-linestart</b></dt> 
<dd>Sets the line number of the first line in the <b>Text</b> widget. The default <b>-toindexcmd</b> and <b>-fromindexcmd</b> use this configuration option. <p>-item Name: <b>toIndexCmd</b> <b>fromIndexCmd</b></p> <p>-item Class: <b>ToIndexCmd</b> <b>FromIndexCmd</b></p> <p>-item Switch: <b>-toindexcmd</b> <b>-fromindexcmd</b></p> <p>These two options specify callbacks that are called with a list of indexes and are responsible for translating them to/from indexes that the base <b>Text</b> widget can understand. The callback is passed the widget followed by a list of indexes, and should return a list of translated indexes. <b>-toindexcmd</b> should translate from 'user' indexes to 'native' <b>Text</b>-compatible indexes, and <b>-fromindexcmd</b> should translate from 'native' indexes to 'user' indexes.</p> <p>The default callbacks simply add/subtract the offset given by the <b>-linestart</b> option for all indexes in 'line.character' format.</p> <p>It would probably be prudent to make these functions inverses of each other.</p> </dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>import</dt> 
<dd>To make new Reindex widgets, this function should be called via <b>use</b> with the name of the Text-like base class that you are extending with &quot;Reindex&quot; capability. 'use base(Tk::Reindex Tk::nameofbasewidget)' should also be specified for that widget.</dd>
</dl> <h2>BUGS</h2>
<p>I've used the word &quot;indexes&quot; instead of &quot;indices&quot; throughout the documentation.</p>
<p>All the built-in perl code for widget bindings &amp; methods will use the new 'user' indexes. Which means all this index manipulation might might break code that is trying to parse/manipulate indexes. Or even assume that '1.0' is the beginning index. <b>Tk::Text::Contents</b> comes to mind.</p> <h2>AUTHOR</h2>
<p>Andrew Allen &lt;ada@fc.hp.com&gt;</p>
<p>This code may be distributed under the same conditions as Perl.</p>
