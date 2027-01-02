---
title: "Alzabo::Runtime::ColumnDefinition(3)"
name: "alzabo-runtime-columndefinition"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-columndefinition/"
description: "Alzabo::Runtime::ColumnDefinition – Column definition objects"
---

<p>Alzabo::Runtime::ColumnDefinition – Column definition objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::ColumnDefinition;</code></pre><h2>DESCRIPTION</h2>
<p>This object holds information on a column that might need to be shared with another column. The reason for this is that if a column is a key in two or more tables, then some of the information related to that column should change automatically for all tables (and all columns) whenever it is changed anywhere. Right now this is only type ('VARCHAR', 'NUMBER', etc) information. This object also has an 'owner', which is the column which created it.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::ColumnDefinition&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
