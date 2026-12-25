---
title: "spi_modifytuple(3)"
name: "spi_modifytuple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_modifytuple/"
description: "SPI_modifytuple – create a row by replacing selected fields of a given row"
---

<p>SPI_modifytuple – create a row by replacing selected fields of a given row</p> <h2>SYNOPSIS</h2>
<pre><code>HeapTuple SPI_modifytuple(Relation rel, HeapTuple row, int ncols,
                          int * colnum, Datum * values, const char * nulls)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_modifytuple</b> creates a new row by substituting new values for selected columns, copying the original row's columns at other positions. The input row is not modified. The new row is returned in the upper executor context.</p>
<p>This function can only be used while connected to SPI. Otherwise, it returns NULL and sets <i>SPI_result</i> to SPI_ERROR_UNCONNECTED.</p> <h2>ARGUMENTS</h2>
<p>Relation <i>rel</i></p>
<p>Used only as the source of the row descriptor for the row. (Passing a relation rather than a row descriptor is a misfeature.)</p>
<p>HeapTuple <i>row</i></p>
<p>row to be modified</p>
<p>int <i>ncols</i></p>
<p>number of columns to be changed</p>
<p>int * <i>colnum</i></p>
<p>an array of length <i>ncols</i>, containing the numbers of the columns that are to be changed (column numbers start at 1)</p>
<p>Datum * <i>values</i></p>
<p>an array of length <i>ncols</i>, containing the new values for the specified columns</p>
<p>const char * <i>nulls</i></p>
<p>an array of length <i>ncols</i>, describing which new values are null</p><p>If <i>nulls</i> is NULL then <b>SPI_modifytuple</b> assumes that no new values are null. Otherwise, each entry of the <i>nulls</i> array should be ' ' if the corresponding new value is non-null, or 'n' if the corresponding new value is null. (In the latter case, the actual value in the corresponding <i>values</i> entry doesn't matter.) Note that <i>nulls</i> is not a text string, just an array: it does not need a '\0' terminator.</p> <h2>RETURN VALUE</h2>
<p>new row with modifications, allocated in the upper executor context, or NULL on error (see <i>SPI_result</i> for an error indication)</p>
<p>On error, <i>SPI_result</i> is set as follows:</p>
<p>SPI_ERROR_ARGUMENT</p>
<p>if <i>rel</i> is NULL, or if <i>row</i> is NULL, or if <i>ncols</i> is less than or equal to 0, or if <i>colnum</i> is NULL, or if <i>values</i> is NULL.</p>
<p>SPI_ERROR_NOATTRIBUTE</p>
<p>if <i>colnum</i> contains an invalid column number (less than or equal to 0 or greater than the number of columns in <i>row</i>)</p>
<p>SPI_ERROR_UNCONNECTED</p>
<p>if SPI is not active</p>
