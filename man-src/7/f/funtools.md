---
title: "funtools(7)"
name: "funtools"
section: "7"
letter: "f"
url: "/docs/linux/man/7-funtools/"
description: "Funtools – FITS Users Need Tools"
---

<p>Funtools – FITS Users Need Tools</p> <h2>SYNOPSIS</h2>
<pre><code>This document is the Table of Contents for Funtools.</code></pre><h2>DESCRIPTION</h2>
<p>Funtools, is a &quot;minimal buy-in&quot; FITS library and utility package developed at the the High Energy Astrophysics Division of SAO. The Funtools library provides simplified access to a wide array of file types: standard astronomical FITS images and binary tables, raw arrays and binary event lists, and even tables of ASCII column data. A sophisticated region filtering library (compatible with ds9) filters images and tables using boolean operations between geometric shapes, support world coordinates, etc. Funtools also supports advanced capabilities such as optimized data searching using index files.</p>
<p>The main goal of the Funtools project has been to develop a minimal buy-in FITS library for researchers who are occasional (but serious) coders. In this case, &quot;minimal buy-in&quot; means &quot;easy to learn, easy to use, and easy to re-learn next month&quot;. We have tried to achieve this goal by emphasizing two essential capabilities. The first is the ability to develop FITS programs without knowing much about FITS, i.e., without having to deal with the arcane rules for generating a properly formatted FITS file. The second is to support the use of already-familiar C/Unix facilities, especially C structs and Unix stdio. Taken together, these two capabilities should allow researchers to leverage their existing programming expertise while minimizing the need to learn new and complex coding rules.</p>
<p>Choose from the following topics:</p>
<dl> 
<dt>•</dt> 
<dd>Funtools User Programs</dd>
</dl> <ul> <li>funcalc: Funtools calculator (for binary tables) [<i><a href="/docs/linux/man/1-funcalc/">funcalc</a></i>(1)]</li> <li>funcen: find centroid (for binary tables) [<i><a href="/docs/linux/man/1-funcen/">funcen</a></i>(1)]</li> <li>funcnts: count photons in specified regions [<i><a href="/docs/linux/man/1-funcnts/">funcnts</a></i>(1)]</li> <li>funcone: cone search on RA, Dec columns [<i><a href="/docs/linux/man/1-funcone/">funcone</a></i>(1)]</li> <li>fundisp: display data in a Funtools data file [<i><a href="/docs/linux/man/1-fundisp/">fundisp</a></i>(1)]</li> <li>funhead: display a header in a Funtools file [<i><a href="/docs/linux/man/1-funhead/">funhead</a></i>(1)]</li> <li>funhist: create a 1D histogram of a column [<i><a href="/docs/linux/man/1-funhist/">funhist</a></i>(1)]</li> <li>funimage: create a FITS image from a Funtools data file [<i><a href="/docs/linux/man/1-funimage/">funimage</a></i>(1)]</li> <li>funindex: create an index on a column in a binary table [<i><a href="/docs/linux/man/1-funindex/">funindex</a></i>(1)]</li> <li>funjoin: join two or more FITS binary tables on specified columns [<i><a href="/docs/linux/man/1-funjoin/">funjoin</a></i>(1)]</li> <li>funmerge: merge one or more Funtools table files [<i><a href="/docs/linux/man/1-funmerge/">funmerge</a></i>(1)]</li> <li>funsky: convert between image and sky coordinates, using WCS info from a FITS header [<i><a href="/docs/linux/man/1-funsky/">funsky</a></i>(1)]</li> <li>funtable: copy selected rows from a Funtools file to a FITS binary table [<i><a href="/docs/linux/man/1-funtable/">funtable</a></i>(1)]</li> <li>funtbl: extract a table from Funtools ASCII output [<i><a href="/docs/linux/man/1-funtbl/">funtbl</a></i>(1)]</li> <li>funtools and ds9 image display [funds9(7)]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Funtools Programming</dd>
</dl> <ul> <li>Funtools Programming Summary [<i><a href="/docs/linux/man/3-funlib/">funlib</a></i>(3)]</li> <li>Funtools Programming Tutorial [<i><a href="/docs/linux/man/3-funlib/">funlib</a></i>(3)]</li> <li>A Short Digression on Subroutine Order [<i><a href="/docs/linux/man/3-funlib/">funlib</a></i>(3)]</li> <li>Compiling and Linking [<i><a href="/docs/linux/man/3-funlib/">funlib</a></i>(3)]</li> <li>The Funtools Reference Handle [<i><a href="/docs/linux/man/3-funlib/">funlib</a></i>(3)]</li> <li>The Funtools Programming Reference Manual</li>
</ul> <ul> <li>FunOpen: open a Funtools file [<i><a href="/docs/linux/man/3-funopen/">funopen</a></i>(3)]</li> <li>FunImageGet: retrieve image data [<i><a href="/docs/linux/man/3-funimageget/">funimageget</a></i>(3)]</li> <li>FunImagePut: output image data [<i><a href="/docs/linux/man/3-funimageput/">funimageput</a></i>(3)]</li> <li>FunImageRowGet: retrieve image data by row [<i><a href="/docs/linux/man/3-funimagerowget/">funimagerowget</a></i>(3)]</li> <li>FunImageRowPut: output image data by row [<i><a href="/docs/linux/man/3-funimagerowput/">funimagerowput</a></i>(3)]</li> <li>FunTableRowGet: retrieve rows from a table [<i><a href="/docs/linux/man/3-funtablerowget/">funtablerowget</a></i>(3)]</li> <li>FunTableRowPut: output rows to a table [<i><a href="/docs/linux/man/3-funtablerowput/">funtablerowput</a></i>(3)]</li> <li>FunColumnSelect: select columns in a table for access [<i><a href="/docs/linux/man/3-funcolumnselect/">funcolumnselect</a></i>(3)]</li> <li>FunColumnActivate: activate columns in a table for read/write [<i><a href="/docs/linux/man/3-funcolumnactivate/">funcolumnactivate</a></i>(3)]</li> <li>FunColumnLookup: lookup info about the columns in a table [<i><a href="/docs/linux/man/3-funcolumnlookup/">funcolumnlookup</a></i>(3)]</li> <li>FunInfoGet: get info about an image or table [<i><a href="/docs/linux/man/3-funinfoget/">funinfoget</a></i>(3)]</li> <li>FunInfoPut: put info about an image or table [<i><a href="/docs/linux/man/3-funinfoput/">funinfoput</a></i>(3)]</li> <li>FunParamGet: get header param [<i><a href="/docs/linux/man/3-funparamget/">funparamget</a></i>(3)]</li> <li>FunParamPut: put header param [<i><a href="/docs/linux/man/3-funparamput/">funparamput</a></i>(3)]</li> <li>FunFlush: flush I/O in a Funtools file [<i><a href="/docs/linux/man/3-funflush/">funflush</a></i>(3)]</li> <li>FunClose: close a Funtools file [<i><a href="/docs/linux/man/3-funclose/">funclose</a></i>(3)]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Funtools Programming Examples [<i><a href="/docs/linux/man/3-funlib/">funlib</a></i>(3)]</dd>
</dl> <ul> <li>evmerge: merge new columns with existing columns</li> <li>evcols: add column and rows to binary tables</li> <li>imblank: blank out image values below a threshold</li>
</ul>  
<dl> 
<dt>•</dt> 
<dd>Funtools Data Files [funfiles(7)]</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Supported Data Formats</dd>
</dl> <ul> <li>FITS File and Extensions</li> <li>Non-FITS Raw Event Files</li> <li>Non-FITS Array Files</li> <li>Column-based Text (ASCII) Files</li> <li>Database Views of Tables</li>
</ul> 
<ul> <li>Image Sections and Blocking</li> <li>Binning FITS Binary Tables and Non-FITS Event Files</li> <li>Disk Files and Other Supported File Types</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Funtools Data Filtering</dd>
</dl> <ul> <li>Table Filtering [funfilters(7)]</li> <li>Fast Table Filtering using Indexes [funidx(7)]</li> <li>Spatial Region Filtering [funregions(7)]</li>
</ul> <ul> <li>Region Geometry [reggeometry(7)]</li> <li>Region Algebra [regalgebra(7)]</li> <li>Region Coordinates [regcoords(7)]</li> <li>Region Boundaries [regbounds(7)]</li> <li>Differences Between Funtools and IRAF Regions [regdiff(7)]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Combining Table and Region Filters [funcombine(7)]</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Miscellaneous</dd>
</dl> <ul> <li>Funtools Environment Variables [funenv(7)]</li> <li>Funtools ChangeLog</li>
</ul>
