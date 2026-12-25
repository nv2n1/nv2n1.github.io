---
title: "spi_cursor_find(3)"
name: "spi_cursor_find"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_find/"
description: "SPI_cursor_find – find an existing cursor by name"
---

<p>SPI_cursor_find – find an existing cursor by name</p> <h2>SYNOPSIS</h2>
<pre><code>Portal SPI_cursor_find(const char * name)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_find</b> finds an existing portal by name. This is primarily useful to resolve a cursor name returned as text by some other function.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>name</i></p>
<p>name of the portal</p> <h2>RETURN VALUE</h2>
<p>pointer to the portal with the specified name, or NULL if none was found</p> <h2>NOTES</h2>
<p>Beware that this function can return a Portal object that does not have cursor-like properties; for example it might not return tuples. If you simply pass the Portal pointer to other SPI functions, they can defend themselves against such cases, but caution is appropriate when directly inspecting the Portal.</p>
