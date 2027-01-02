---
title: "fitsverify(1)"
name: "fitsverify"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitsverify/"
description: "fitsverify – test if file conform to the FITS format"
---

<p>fitsverify – test if file conform to the FITS format</p> <h2>SYNOPSIS</h2>
<pre><code>fitsverify [OPTION]... FILE...
fitsverify [OPTION]... @FILELIST</code></pre><h2>DESCRIPTION</h2>
<p><b>fitsverify</b> is a utility program designed to verify that files conform to the specifications of the FITS Standard document (known as the NASA/Science Office of Standards and Technology 'Definition of the Current FITS Standard', document number, NOST 100-2.0, available online at https://fits.gsfc.nasa.gov/). The input filename template may contain wildcard characters, in which case all matching files will be tested. Alternatively, the name of an ASCII text file containing a list of file names, one per line, may be entered preceded by an '@' character.</p> <h2>OPTIONS</h2>
<p>Flags must be separate and appear before filenames.</p>
<dl> 
<dt><b>-H</b></dt> 
<dd>Test ESO HIERARCH keywords</dd> 
<dt><b>-l</b></dt> 
<dd>List all header keywords.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet, print one-line pass/fail summary per file.</dd> 
<dt><b>-e</b></dt> 
<dd>Only test for error conditions, don't issue warnings.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help.</dd>
</dl> <h2>ERROR CONDITIONS</h2>
<dl> 
<dt>•</dt> 
<dd>Mandatory keyword not present or out of order</dd> 
<dt>•</dt> 
<dd>Mandatory keyword has wrong datatype or illegal value</dd> 
<dt>•</dt> 
<dd>END header keyword is not present</dd> 
<dt>•</dt> 
<dd>Sum of table column widths is inconsistent with NAXIS1 value</dd> 
<dt>•</dt> 
<dd>BLANK keyword present in image with floating-point datatype</dd> 
<dt>•</dt> 
<dd>TNULLn keyword present for floating-point binary table column</dd> 
<dt>•</dt> 
<dd>Bit column has non-zero fill bits or is not left adjusted</dd> 
<dt>•</dt> 
<dd>ASCII TABLE column contains illegal value inconsistent with TFORMn</dd> 
<dt>•</dt> 
<dd>Address to a variable length array not within the data heap</dd> 
<dt>•</dt> 
<dd>Extraneous bytes in the FITS file following the last HDU</dd> 
<dt>•</dt> 
<dd>Mandatory keyword values not expressed in fixed format</dd> 
<dt>•</dt> 
<dd>Mandatory keyword duplicated elsewhere in the header</dd> 
<dt>•</dt> 
<dd>Header contains illegal ASCII character (not ASCII 32 - 126)</dd> 
<dt>•</dt> 
<dd>Keyword name contains illegal character</dd> 
<dt>•</dt> 
<dd>Keyword value field has illegal format</dd> 
<dt>•</dt> 
<dd>Value and comment fields not separated by a slash character</dd> 
<dt>•</dt> 
<dd>END keyword not filled with blanks in columns 9 - 80</dd> 
<dt>•</dt> 
<dd>Reserved keyword with wrong datatype or illegal value</dd> 
<dt>•</dt> 
<dd>EXTEND not present in the primary array if there are extensions</dd> 
<dt>•</dt> 
<dd>BLOCKED, if present, not among the first 36 keywords</dd> 
<dt>•</dt> 
<dd>XTENSION keyword in the primary array</dd> 
<dt>•</dt> 
<dd>Column related keyword (TFIELDS, TTYPEn,TFORMn, etc.) in an image</dd> 
<dt>•</dt> 
<dd>SIMPLE, EXTEND, or BLOCKED keyword in any extension</dd> 
<dt>•</dt> 
<dd>BSCALE, BZERO, BUNIT, BLANK, DATAMAX, DATAMIN keywords in a table</dd> 
<dt>•</dt> 
<dd>Image WCS keywords (CTYPEn, CRPIXn, CRVALn, etc.) in a table</dd> 
<dt>•</dt> 
<dd>Table WCS keywords (TCTYPn, TCRPXn, TCRVLn, etc.) in an image</dd> 
<dt>•</dt> 
<dd>TDIMn or THEAP keyword in an ASCII table</dd> 
<dt>•</dt> 
<dd>TBCOLn keyword in a Binary table</dd> 
<dt>•</dt> 
<dd>THEAP keyword in a binary table that has PCOUNT = 0</dd> 
<dt>•</dt> 
<dd>XTENSION, TFORMn, TDISPn or TDIMn value contains leading space(s)</dd> 
<dt>•</dt> 
<dd>Index of any WCS keyword (CRPIXn, CRVALn, etc.) greater than value of WCSAXES</dd> 
<dt>•</dt> 
<dd>Index of any table column descriptor keyword (TTYPEn, TFORMn, etc.) greater than value of TFIELDS</dd> 
<dt>•</dt> 
<dd>TSCALn or TZEROn present for an ASCII, logical, or Bit column</dd> 
<dt>•</dt> 
<dd>TDISPn value is inconsistent with the column datatype</dd> 
<dt>•</dt> 
<dd>Length of a variable length array greater than the maximum length as given by the TFORMn keyword</dd> 
<dt>•</dt> 
<dd>Logical column contains illegal value not equal to 'T', 'F', or 0</dd> 
<dt>•</dt> 
<dd>Character string column contains non-ASCII text character</dd> 
<dt>•</dt> 
<dd>Header fill bytes not all blanks</dd> 
<dt>•</dt> 
<dd>Data fill bytes not all blanks in ASCII tables or all zeros in any other type of HDU</dd> 
<dt>•</dt> 
<dd>Gaps between defined ASCII table columns contain characters with ASCII value &gt; 127</dd>
</dl> <h2>WARNING CONDITIONS</h2>
<dl> 
<dt>•</dt> 
<dd>SIMPLE = F</dd> 
<dt>•</dt> 
<dd>Presence of deprecated keywords BLOCKED or EPOCH</dd> 
<dt>•</dt> 
<dd>2 HDUs have identical EXTNAME, EXTVER, and EXTLEVEL values</dd> 
<dt>•</dt> 
<dd>BSCALE or TSCALn value = 0.</dd> 
<dt>•</dt> 
<dd>BLANK OR TNULLn value exceeds the legal range</dd> 
<dt>•</dt> 
<dd>TFORMn has 'rAw' format and r is not a multiple of w</dd> 
<dt>•</dt> 
<dd>DATE = 'dd/mm/yy' and yy is less than 10 (Y2K problem??)</dd> 
<dt>•</dt> 
<dd>Index of any WCS keyword (CRPIXn, CRVALn, etc.) greater than value of NAXIS, if the WCSAXES keyword is not present</dd> 
<dt>•</dt> 
<dd>Duplicated keyword (except COMMENT, HISTORY, blank, etc.)</dd> 
<dt>•</dt> 
<dd>Column name (TTYPEn) does not exist or contains characters other than letter, digit and underscore</dd> 
<dt>•</dt> 
<dd>Calculated checksum inconsistent with CHECKSUM or DATASUM keyword</dd>
</dl> <h2>AUTHOR</h2>
<p>HEASARC at NASA/GSFC</p> <h2>EXIT STATUS</h2>
<p>The exit status of <b>fitsverify</b> is the sum of the number of errors and warnings issued, capped at 255. It returns 0 if no errors or warnings have been found.</p> <h2>SEE ALSO</h2>
<p><b>fitscopy</b>(1).</p>
