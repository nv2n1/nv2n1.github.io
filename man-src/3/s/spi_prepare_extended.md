---
title: "SPI_prepare_extended(3)"
name: "spi_prepare_extended"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_prepare_extended/"
description: "SPI_prepare_extended – prepare a statement, without executing it yet"
---

<p>SPI_prepare_extended – prepare a statement, without executing it yet</p> <h2>SYNOPSIS</h2>
<pre><code>SPIPlanPtr SPI_prepare_extended(const char * command,
                                const SPIPrepareOptions * options)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_prepare_extended</b> creates and returns a prepared statement for the specified command, but doesn't execute the command. This function is equivalent to <b>SPI_prepare</b>, with the addition that the caller can specify options to control the parsing of external parameter references, as well as other facets of query parsing and planning.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>command</i></p>
<p>command string</p>
<p>const SPIPrepareOptions * <i>options</i></p>
<p>struct containing optional arguments</p>
<p>Callers should always zero out the entire <i>options</i> struct, then fill whichever fields they want to set. This ensures forward compatibility of code, since any fields that are added to the struct in future will be defined to behave backwards-compatibly if they are zero. The currently available <i>options</i> fields are:</p>
<p>ParserSetupHook <i>parserSetup</i></p>
<p>Parser hook setup function</p>
<p>void * <i>parserSetupArg</i></p>
<p>pass-through argument for <i>parserSetup</i></p>
<p>RawParseMode <i>parseMode</i></p>
<p>mode for raw parsing; RAW_PARSE_DEFAULT (zero) produces default behavior</p>
<p>int <i>cursorOptions</i></p>
<p>integer bit mask of cursor options; zero produces default behavior</p> <h2>RETURN VALUE</h2>
<p><b>SPI_prepare_extended</b> has the same return conventions as <b>SPI_prepare</b>.</p>
