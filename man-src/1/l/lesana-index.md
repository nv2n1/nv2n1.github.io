---
title: "lesana-index(1)"
name: "lesana-index"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesana-index/"
description: "lesana-index – Index some entries"
---

<p>lesana-index – Index some entries</p> <h2>SYNOPSIS</h2>
<pre><code>lesana index [–help] [–collection COLLECTION] [files [files …]]</code></pre><h2>DESCRIPTION</h2>
<p>Lesana index adds some entries to the xapian cache, listed by filename (by default all of the files found in the items directory).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>Prints an help message and exits.</dd> 
<dt><b>--collection</b><i> COLLECTION,<b></b></i><b><b> -c</b></b><i><b> COLLECTION</b></i></dt> 
<dd>The collection to work on. Default is <b>.</b></dd> 
<dt><b>--reset</b></dt> 
<dd>Delete the existing xapian cache before indexing.</dd>
</dl><h2>Author</h2>
<p>valhalla@trueelena.org</p> <h2>Copyright</h2>
<p>2020-2021, Elena Grandi</p>
