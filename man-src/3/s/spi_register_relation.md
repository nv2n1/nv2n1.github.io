---
title: "SPI_register_relation(3)"
name: "spi_register_relation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_register_relation/"
description: "SPI_register_relation – make an ephemeral named relation available by name in SPI queries"
---

<p>SPI_register_relation – make an ephemeral named relation available by name in SPI queries</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_register_relation(EphemeralNamedRelation enr)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_register_relation</b> makes an ephemeral named relation, with associated information, available to queries planned and executed through the current SPI connection.</p> <h2>ARGUMENTS</h2>
<p>EphemeralNamedRelation <i>enr</i></p>
<p>the ephemeral named relation registry entry</p> <h2>RETURN VALUE</h2>
<p>If the execution of the command was successful then the following (nonnegative) value will be returned:</p>
<p>SPI_OK_REL_REGISTER</p>
<p>if the relation has been successfully registered by name</p>
<p>On error, one of the following negative values is returned:</p>
<p>SPI_ERROR_ARGUMENT</p>
<p>if <i>enr</i> is NULL or its <i>name</i> field is NULL</p>
<p>SPI_ERROR_UNCONNECTED</p>
<p>if called from an unconnected C function</p>
<p>SPI_ERROR_REL_DUPLICATE</p>
<p>if the name specified in the <i>name</i> field of <i>enr</i> is already registered for this connection</p>
