---
title: "spi_prepare_params(3)"
name: "spi_prepare_params"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_prepare_params/"
description: "SPI_prepare_params – prepare a statement, without executing it yet"
---

<p>SPI_prepare_params – prepare a statement, without executing it yet</p> <h2>SYNOPSIS</h2>
<pre><code>SPIPlanPtr SPI_prepare_params(const char * command,
                              ParserSetupHook parserSetup,
                              void * parserSetupArg,
                              int cursorOptions)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_prepare_params</b> creates and returns a prepared statement for the specified command, but doesn't execute the command. This function is equivalent to <b>SPI_prepare_cursor</b>, with the addition that the caller can specify parser hook functions to control the parsing of external parameter references.</p>
<p>This function is now deprecated in favor of <b>SPI_prepare_extended</b>.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>command</i></p>
<p>command string</p>
<p>ParserSetupHook <i>parserSetup</i></p>
<p>Parser hook setup function</p>
<p>void * <i>parserSetupArg</i></p>
<p>pass-through argument for <i>parserSetup</i></p>
<p>int <i>cursorOptions</i></p>
<p>integer bit mask of cursor options; zero produces default behavior</p> <h2>RETURN VALUE</h2>
<p><b>SPI_prepare_params</b> has the same return conventions as <b>SPI_prepare</b>.</p>
