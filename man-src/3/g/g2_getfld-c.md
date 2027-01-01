---
title: "g2_getfld.c(3)"
name: "g2_getfld-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_getfld-c/"
description: "g2_getfld.c – Return all the metadata, template values, Bit-map (if applicable), and the unpacked data for a given data field."
---

<p>g2_getfld.c – Return all the metadata, template values, Bit-map (if applicable), and the unpacked data for a given data field.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_getfld (unsigned char *cgrib, g2int ifldnum, g2int unpack, g2int expand, gribfield **gfld) Return all the metadata, template values, bit-map (if applicable), and the unpacked data for a data field.</p><h2>Detailed Description</h2>
<p>Return all the metadata, template values, Bit-map (if applicable), and the unpacked data for a given data field.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition in file <b>g2_getfld.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_getfld (unsigned char * cgrib, <b>g2int</b> ifldnum, <b>g2int</b> unpack, <b>g2int</b> expand, <b>gribfield</b> ** gfld)</h3>
<p>Return all the metadata, template values, bit-map (if applicable), and the unpacked data for a data field. All of the information returned is stored in a <b>gribfield</b> structure, which is defined in file <b>grib2.h</b>. Users of this routine will need to include <b>grib2.h</b> in their source code that calls this routine.</p>

<p>Since there can be multiple data fields packed into a GRIB2 message, the calling routine indicates which field is being requested with the ifldnum argument.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-28 Gilbert Initial 2013-08-08 Vuong Free up memory in array igds - free(igds)</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Character pointer to the GRIB2 message.
<br/>
<i>ifldnum</i> Specifies which field in the GRIB2 message to return. The first field is number 1, Fortran style.
<br/>
<i>unpack</i> Boolean value indicating whether to unpack bitmap/data field.</p><ul> <li>1 unpack bitmap (if present) and data values.</li> <li>0 do not unpack bitmap and data values.</li>
</ul>
<p><i>expand</i> Boolean value indicating whether the data points should be expanded to the correspond grid, if a bit-map is present. This argument is ignored if unpack == 0 OR if the returned field does not contain a bit-map.</p>
<ul> <li>1 if possible, expand data field to grid, inserting zero values at gridpoints that are bitmapped out. (SEE REMARKS2)</li> <li>0 do not expand data field, leaving it an array of consecutive data points for each &quot;1&quot; in the bitmap.</li>
</ul>
<p><i>gfld</i> pointer to structure <b>gribfield</b> containing all decoded data for the data field.</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> no error</li> <li><b>G2_GETFLD_NO_GRIB</b> Beginning characters &quot;GRIB&quot; not found.</li> <li><b>G2_GETFLD_GRIB_VERSION</b> GRIB message is not Edition 2.</li> <li><b>G2_GETFLD_INVAL</b> The data field request number was not positive.</li> <li><b>G2_GETFLD_WRONG_END</b> End string &quot;7777&quot; found, but not where expected.</li> <li><b>G2_GETFLD_WRONG_NFLDS</b> GRIB message did not contain the requested number of data fields.</li> <li><b>G2_GETFLD_BAD_END</b> End string &quot;7777&quot; not found at end of message.</li> <li><b>G2_GETFLD_INVAL_SEC</b> Unrecognized Section encountered.</li> <li><b>G2_GETFLD_NO_DRT</b> Data Representation Template 5.NN not yet implemented.</li> <li><b>G2_GETFLD_BAD_SEC1</b> Error unpacking Section 1.</li> <li><b>G2_GETFLD_BAD_SEC2</b> Error unpacking Section 2.</li> <li><b>G2_GETFLD_BAD_SEC3</b> Error unpacking Section 3.</li> <li><b>G2_GETFLD_BAD_SEC4</b> Error unpacking Section 4.</li> <li><b>G2_GETFLD_BAD_SEC5</b> Error unpacking Section 5.</li> <li><b>G2_GETFLD_BAD_SEC6</b> Error unpacking Section 6.</li> <li><b>G2_GETFLD_BAD_SEC7</b> Error unpacking Section 7.</li> <li><b>G2_GETFLD_NO_BITMAP</b> Previous bitmap specified, yet none exists.</li>
</ul> <p><b>Note</b></p>
<p>Struct <b>gribfield</b> is allocated by this routine and it also contains pointers to many arrays of data that were allocated during decoding. Users are encouraged to free up this memory, when it is no longer needed, by an explicit call to routine <b>g2_free()</b>.</p> <h3>Example:</h3>
<pre>#include &quot;grib2.h&quot;
gribfield *gfld;
ret=g2_getfld(cgrib,1,1,1,&amp;gfld);
  ...
g2_free(gfld);</pre>
<p>Routine <b>g2_info()</b> can be used to first determine how many data fields exist in a given GRIB message.</p>

<p><b>Note</b></p>
<p>It may not always be possible to expand a bit-mapped data field. If a pre-defined bit-map is used and not included in the GRIB2 message itself, this routine would not have the necessary information to expand the data. In this case, gfld-&gt;expanded would would be set to 0 (false), regardless of the value of input argument expand.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>93</b> of file <b>g2_getfld.c</b>.</p>
<p>References <b>gribfield::bmap</b>, <b>gribfield::coord_list</b>, <b>gribfield::discipline</b>, <b>gribfield::expanded</b>, <b>gribfield::fld</b>, <b>g2_free()</b>, <b>G2_GETFLD_BAD_END</b>, <b>G2_GETFLD_BAD_SEC1</b>, <b>G2_GETFLD_BAD_SEC2</b>, <b>G2_GETFLD_BAD_SEC3</b>, <b>G2_GETFLD_BAD_SEC4</b>, <b>G2_GETFLD_BAD_SEC5</b>, <b>G2_GETFLD_BAD_SEC6</b>, <b>G2_GETFLD_BAD_SEC7</b>, <b>G2_GETFLD_GRIB_VERSION</b>, <b>G2_GETFLD_INVAL</b>, <b>G2_GETFLD_INVAL_SEC</b>, <b>G2_GETFLD_NO_BITMAP</b>, <b>G2_GETFLD_NO_GRIB</b>, <b>G2_GETFLD_WRONG_END</b>, <b>G2_GETFLD_WRONG_NFLDS</b>, <b>G2_NO_ERROR</b>, <b>g2_unpack1()</b>, <b>g2_unpack2()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack5()</b>, <b>g2_unpack6()</b>, <b>g2_unpack7()</b>, <b>gbit()</b>, <b>gribfield::griddef</b>, <b>gribfield::ibmap</b>, <b>gribfield::idrtlen</b>, <b>gribfield::idrtmpl</b>, <b>gribfield::idrtnum</b>, <b>gribfield::idsect</b>, <b>gribfield::idsectlen</b>, <b>gribfield::ifldnum</b>, <b>gribfield::igdtlen</b>, <b>gribfield::igdtmpl</b>, <b>gribfield::igdtnum</b>, <b>gribfield::interp_opt</b>, <b>gribfield::ipdtlen</b>, <b>gribfield::ipdtmpl</b>, <b>gribfield::ipdtnum</b>, <b>gribfield::list_opt</b>, <b>gribfield::local</b>, <b>gribfield::locallen</b>, <b>gribfield::ndpts</b>, <b>gribfield::ngrdpts</b>, <b>gribfield::num_coord</b>, <b>gribfield::num_opt</b>, <b>gribfield::numoct_opt</b>, <b>gribfield::unpacked</b>, and <b>gribfield::version</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
