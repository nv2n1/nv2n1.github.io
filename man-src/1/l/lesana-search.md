---
title: "lesana-search(1)"
name: "lesana-search"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesana-search/"
description: "lesana-search – search inside a lesana collection"
---

<p>lesana-search – search inside a lesana collection</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lesana search [–help] [–collection COLLECTION] [–template TEMPLATE]</b></dt> 
<dd>[–offset OFFSET] [–pagesize PAGESIZE] [–all] [–expand-query-template] [–sort FIELD1 [–sort FIELD2 …]] [query [query …]]</dd>
</dl><h2>DESCRIPTION</h2>
<p>Lesana search allows one to make searches in the collection and render the results.</p>
<p>The section Search syntax in the full documentation describes the query syntax in more detail; it is available online at &lt;https://lesana.trueelena.org/user/search.html&gt; or it may be installed on your system (e.g. in Debian and derivatives it will be at <b>/usr/share/doc/lesana/html/user/search.html</b>).</p>
<p>By default entries are printed according to the <b>entry_label</b> from the <b>settings.yaml</b> file, but they can be rendered according to a jinja2 template.</p>
<p>If no query is specified, it will default to <b>'*'</b>, i.e. search all entries: thus <b>lesana search --all</b> will print all entries, while just <b>lesana search</b> will print the first 12 entries, possibly according to the relevant sorting options.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Prints an help message and exits.</dd> 
<dt><b>--collection</b><i> COLLECTION,<b></b></i><b><b> -c</b></b><i><b> COLLECTION</b></i></dt> 
<dd>The collection to work on. Default is <b>.</b></dd> 
<dt><b>--template</b><i> TEMPLATE,<b></b></i><b><b> -t</b></b><i><b> TEMPLATE</b></i></dt> 
<dd>Template to use when displaying results</dd> 
<dt><b>--offset</b><i> OFFSET</i></dt> 
<dd>.</dd> 
<dt><b>--pagesize</b><i> PAGESIZE</i></dt> 
<dd>.</dd> 
<dt><b>--all</b></dt> 
<dd>Return all available results</dd> 
<dt><b>--sort</b></dt> 
<dd>Sort the results by a sortable field. <p>This option can be added multiple times; prefix the name of the field with <b>-</b> to reverse the results (e.g. <b>--sort='-date'</b>).</p> </dd> 
<dt><b>--expand-query-template</b></dt> 
<dd>Render search_aliases in the query as a jinja2 template</dd>
</dl><h2>Author</h2>
<p>valhalla@trueelena.org</p> <h2>Copyright</h2>
<p>2020-2021, Elena Grandi</p>
