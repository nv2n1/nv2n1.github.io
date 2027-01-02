---
title: "lesana-export(1)"
name: "lesana-export"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesana-export/"
description: "lesana-export – export data from one lesana collection to another"
---

<p>lesana-export – export data from one lesana collection to another</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lesana export [-h] [–collection COLLECTION] [–query QUERY]</b></dt> 
<dd>destination template</dd>
</dl><h2>DESCRIPTION</h2>
<p>Lesana export converts entries from one lesana collection to another, using a jinja2 template.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>Prints an help message and exits.</dd> 
<dt><b>--collection</b><i> COLLECTION,<b></b></i><b><b> -c</b></b><i><b> COLLECTION</b></i></dt> 
<dd>The collection to work on. Default is <b>.</b></dd> 
<dt><b>--query</b><i> QUERY,<b></b></i><b><b> -q</b></b><i><b> QUERY</b></i></dt> 
<dd>Xapian query to search in the collection</dd>
</dl><h2>Author</h2>
<p>valhalla@trueelena.org</p> <h2>Copyright</h2>
<p>2020-2021, Elena Grandi</p>
