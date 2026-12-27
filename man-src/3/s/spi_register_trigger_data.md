---
title: "SPI_register_trigger_data(3)"
name: "spi_register_trigger_data"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_register_trigger_data/"
description: "SPI_register_trigger_data – make ephemeral trigger data available in SPI queries"
---

<p>SPI_register_trigger_data – make ephemeral trigger data available in SPI queries</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_register_trigger_data(TriggerData *tdata)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_register_trigger_data</b> makes any ephemeral relations captured by a trigger available to queries planned and executed through the current SPI connection. Currently, this means the transition tables captured by an AFTER trigger defined with a REFERENCING OLD/NEW TABLE AS ... clause. This function should be called by a PL trigger handler function after connecting.</p> <h2>ARGUMENTS</h2>
<p>TriggerData *<i>tdata</i></p>
<p>the TriggerData object passed to a trigger handler function as fcinfo-&gt;context</p> <h2>RETURN VALUE</h2>
<p>If the execution of the command was successful then the following (nonnegative) value will be returned:</p>
<p>SPI_OK_TD_REGISTER</p>
<p>if the captured trigger data (if any) has been successfully registered</p>
<p>On error, one of the following negative values is returned:</p>
<p>SPI_ERROR_ARGUMENT</p>
<p>if <i>tdata</i> is NULL</p>
<p>SPI_ERROR_UNCONNECTED</p>
<p>if called from an unconnected C function</p>
<p>SPI_ERROR_REL_DUPLICATE</p>
<p>if the name of any trigger data transient relation is already registered for this connection</p>
