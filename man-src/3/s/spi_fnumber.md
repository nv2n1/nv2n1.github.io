---
title: "spi_fnumber(3)"
name: "spi_fnumber"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_fnumber/"
description: "SPI_fnumber – determine the column number for the specified column name"
---

<p>SPI_fnumber – determine the column number for the specified column name</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_fnumber(TupleDesc rowdesc, const char * colname)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_fnumber</b> returns the column number for the column with the specified name.</p>
<p>If <i>colname</i> refers to a system column (e.g., ctid) then the appropriate negative column number will be returned. The caller should be careful to test the return value for exact equality to SPI_ERROR_NOATTRIBUTE to detect an error; testing the result for less than or equal to 0 is not correct unless system columns should be rejected.</p> <h2>ARGUMENTS</h2>
<p>TupleDesc <i>rowdesc</i></p>
<p>input row description</p>
<p>const char * <i>colname</i></p>
<p>column name</p> <h2>RETURN VALUE</h2>
<p>Column number (count starts at 1 for user-defined columns), or SPI_ERROR_NOATTRIBUTE if the named column was not found.</p>
