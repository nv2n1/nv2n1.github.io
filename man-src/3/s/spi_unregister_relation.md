---
title: "SPI_unregister_relation(3)"
name: "spi_unregister_relation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_unregister_relation/"
description: "SPI_unregister_relation – remove an ephemeral named relation from the registry"
---

<p>SPI_unregister_relation – remove an ephemeral named relation from the registry</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_unregister_relation(const char * name)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_unregister_relation</b> removes an ephemeral named relation from the registry for the current connection.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>name</i></p>
<p>the relation registry entry name</p> <h2>RETURN VALUE</h2>
<p>If the execution of the command was successful then the following (nonnegative) value will be returned:</p>
<p>SPI_OK_REL_UNREGISTER</p>
<p>if the tuplestore has been successfully removed from the registry</p>
<p>On error, one of the following negative values is returned:</p>
<p>SPI_ERROR_ARGUMENT</p>
<p>if <i>name</i> is NULL</p>
<p>SPI_ERROR_UNCONNECTED</p>
<p>if called from an unconnected C function</p>
<p>SPI_ERROR_REL_NOT_FOUND</p>
<p>if <i>name</i> is not found in the registry for the current connection</p>
