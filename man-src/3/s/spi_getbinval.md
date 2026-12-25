---
title: "spi_getbinval(3)"
name: "spi_getbinval"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_getbinval/"
description: "SPI_getbinval – return the binary value of the specified column"
---

<p>SPI_getbinval – return the binary value of the specified column</p> <h2>SYNOPSIS</h2>
<pre><code>Datum SPI_getbinval(HeapTuple row, TupleDesc rowdesc, int colnumber,
                    bool * isnull)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_getbinval</b> returns the value of the specified column in the internal form (as type Datum).</p>
<p>This function does not allocate new space for the datum. In the case of a pass-by-reference data type, the return value will be a pointer into the passed row.</p> <h2>ARGUMENTS</h2>
<p>HeapTuple <i>row</i></p>
<p>input row to be examined</p>
<p>TupleDesc <i>rowdesc</i></p>
<p>input row description</p>
<p>int <i>colnumber</i></p>
<p>column number (count starts at 1)</p>
<p>bool * <i>isnull</i></p>
<p>flag for a null value in the column</p> <h2>RETURN VALUE</h2>
<p>The binary value of the column is returned. The variable pointed to by <i>isnull</i> is set to true if the column is null, else to false.</p>
<p><i>SPI_result</i> is set to SPI_ERROR_NOATTRIBUTE on error.</p>
