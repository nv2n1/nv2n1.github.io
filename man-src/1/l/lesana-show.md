---
title: "lesana-show(1)"
name: "lesana-show"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesana-show/"
description: "lesana-show – show a lesana entry"
---

<p>lesana-show – show a lesana entry</p> <h2>SYNOPSIS</h2>
<pre><code>lesana show [–help] [–collection COLLECTION] [–template TEMPLATE] &lt;entry&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lesana show</b> will print an entry (specified by id or partial id) to stdout.</p>
<p>A template can be specified with <b>--template &lt;template&gt;</b> to pretty print entries.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Prints an help message and exits.</dd> 
<dt><b>--collection</b><i> COLLECTION,<b></b></i><b><b> -c</b></b><i><b> COLLECTION</b></i></dt> 
<dd>The collection to work on. Default is <b>.</b></dd> 
<dt><b>--template</b><i> TEMPLATE,<b></b></i><b><b> -t</b></b><i><b> TEMPLATE</b></i></dt> 
<dd>Use the specified template to display results.</dd>
</dl><h2>TEMPLATES</h2>
<p>The templates used by <b>lesana show</b> are jinja2 templates.</p>
<p>The entry fields are available as variables, and the full entry is available as the variable <b>entry</b> and can be used to give access to fields with names that aren’t valid jinja2 variables e.g. as <b>entry.data[&lt;field-name&gt;]</b>.</p> <h2>Author</h2>
<p>valhalla@trueelena.org</p> <h2>Copyright</h2>
<p>2020-2021, Elena Grandi</p>
