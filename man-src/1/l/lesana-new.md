---
title: "lesana-new(1)"
name: "lesana-new"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesana-new/"
description: "lesana-new – create a new lesana entry"
---

<p>lesana-new – create a new lesana entry</p> <h2>SYNOPSIS</h2>
<pre><code>lesana new [–help] [–collection &lt;collection&gt;] [–no-git]</code></pre><h2>DESCRIPTION</h2>
<p>Lesana new creates a new lesana entry.</p>
<p>It will create an empty entry and open an editor so that it can be filled.</p>
<p>If the collection is configured to use git, after the editor has been closed, it will add the file to the git staging area, unless <b>--no-git</b> is given.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Prints an help message and exits.</dd> 
<dt><b>--collection</b><i> COLLECTION,<b></b></i><b><b> -c</b></b><i><b> COLLECTION</b></i></dt> 
<dd>The collection to work on. Default is <b>.</b></dd> 
<dt><b>--no-git</b></dt> 
<dd>Don’t add the new entry to git.</dd>
</dl><h2>Author</h2>
<p>valhalla@trueelena.org</p> <h2>Copyright</h2>
<p>2020-2021, Elena Grandi</p>
