---
title: "spi_getrelname(3)"
name: "spi_getrelname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_getrelname/"
description: "SPI_getrelname – return the name of the specified relation"
---

<p>SPI_getrelname – return the name of the specified relation</p> <h2>SYNOPSIS</h2>
<pre><code>char * SPI_getrelname(Relation rel)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_getrelname</b> returns a copy of the name of the specified relation. (You can use <b>pfree</b> to release the copy of the name when you don't need it anymore.)</p> <h2>ARGUMENTS</h2>
<p>Relation <i>rel</i></p>
<p>input relation</p> <h2>RETURN VALUE</h2>
<p>The name of the specified relation.</p>
