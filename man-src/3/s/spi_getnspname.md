---
title: "spi_getnspname(3)"
name: "spi_getnspname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_getnspname/"
description: "SPI_getnspname – return the namespace of the specified relation"
---

<p>SPI_getnspname – return the namespace of the specified relation</p> <h2>SYNOPSIS</h2>
<pre><code>char * SPI_getnspname(Relation rel)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_getnspname</b> returns a copy of the name of the namespace that the specified Relation belongs to. This is equivalent to the relation's schema. You should <b>pfree</b> the return value of this function when you are finished with it.</p> <h2>ARGUMENTS</h2>
<p>Relation <i>rel</i></p>
<p>input relation</p> <h2>RETURN VALUE</h2>
<p>The name of the specified relation's namespace.</p>
