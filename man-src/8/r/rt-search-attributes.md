---
title: "rt-search-attributes(8)"
name: "rt-search-attributes"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-search-attributes/"
description: "rt-search-attributes – search RT Attribute objects"
---

<p>rt-search-attributes – search RT Attribute objects</p> <h2>SYNOPSIS</h2>
<pre><code>rt-search-attributes [OPTION] ATTRIBUTE_NAME QUALIFYING_CODE</code></pre><h2>DESCRIPTION</h2>
<p>This script searches all attributes named ATTRIBUTE_NAME with qualifying code QUALIFYING_CODE and prints out the details of matching attributes.</p>
<p>QUALIFYING_CODE can use a number of variables to call on RT::Attribute's properties: <br/> $Id, $ObjectType, $ObjectId, $Name, $Description, $Content <br/> $_ is available as shorthand for $Content</p>
<p>-c, --content <br/> Print attribute content</p>
<p>-h, --help <br/> Display this help and exit</p>
<p>e.g.</p>
<p>rt-search-attributes SavedSearch '$id &gt; 10' rt-search-attributes Search '$_-&gt;{Query} =~ /Status/'</p>
