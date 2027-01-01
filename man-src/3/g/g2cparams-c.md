---
title: "g2cparams.c(3)"
name: "g2cparams-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2cparams-c/"
description: "g2cparams.c – Functions for serving up NOAA parameter abbreviations and GRIB1/GRIB2 translations."
---

<p>g2cparams.c – Functions for serving up NOAA parameter abbreviations and GRIB1/GRIB2 translations.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Macros</h3><pre><code>#define CSV_FILE 'noaa_grib2_params.csv'
The name of the CSV file which contains the NOAA abbreviations.</code></pre><h3>Functions</h3><p>int g2c_param_abbrev (int g2disc, int g2cat, int g2num, char *abbrev) Get NOAA abbreviation for a GRIB2 parameter. int g2c_param_all (int param_idx, int *g1num, int *g1ver, int *g2disc, int *g2cat, int *g2num, char *abbrev) Return all the information about a parameter. int g2c_param_g1tog2 (int g1num, int g1ver, int *g2disc, int *g2cat, int *g2num) Translate GRIB1 parameter to GRIB2 parameter. int g2c_param_g2tog1 (int g2disc, int g2cat, int g2num, int *g1num, int *g1ver) Translate GRIB2 parameter to GRIB1 parameter.</p><h3>Variables</h3><p>static G2C_PARAM_T param [G2C_MAX_NOAA_PARAMS] An array of parameter information.</p><h2>Detailed Description</h2>
<p>Functions for serving up NOAA parameter abbreviations and GRIB1/GRIB2 translations.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>9/19/22</p>
<p>Definition in file <b>g2cparams.c</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define CSV_FILE 'noaa_grib2_params.csv'</h3>
<p>The name of the CSV file which contains the NOAA abbreviations.</p>
<p>Definition at line <b>11</b> of file <b>g2cparams.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_param_abbrev (int g2disc, int g2cat, int g2num, char * abbrev)</h3>
<p>Get NOAA abbreviation for a GRIB2 parameter.</p>
<p><b>Parameters</b></p>
<p><i>g2disc</i> The GRIB2 discipline number.
<br/>
<i>g2cat</i> The GRIB2 category number.
<br/>
<i>g2num</i> The GRIB2 parameter number.
<br/>
<i>abbrev</i> Pointer that gets the abbreviation. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EFILE</b> Error reading CSV file.</li> <li><b>G2C_ENOPARAM</b> Parameter not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>9/19/22</p>
<p>Definition at line <b>1430</b> of file <b>g2cparams.c</b>.</p>
<p>References <b>G2C_MAX_NOAA_ABBREV_LEN</b>, <b>G2C_MAX_NOAA_PARAMS</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, and <b>param</b>.</p>
<p>Referenced by <b>g2c_degrib2()</b>, and <b>g2c_log_section()</b>.</p> <h3>int g2c_param_all (int param_idx, int * g1num, int * g1ver, int * g2disc, int * g2cat, int * g2num, char * abbrev)</h3>
<p>Return all the information about a parameter.</p>
<p><b>Parameters</b></p>
<p><i>param_idx</i> Parameter index between 0 and <b>G2C_MAX_NOAA_PARAMS</b>.
<br/>
<i>g1num</i> Pointer that gets the GRIB1 parameter. Ignored if NULL.
<br/>
<i>g1ver</i> Pointer that gets the GRIB1 parameter table version number. Ignored if NULL.
<br/>
<i>g2disc</i> Pointer that gets the GRIB2 discipline number. Ignored if NULL.
<br/>
<i>g2cat</i> Pointer that gets the GRIB2 category number. Ignored if NULL.
<br/>
<i>g2num</i> Pointer that gets the GRIB2 parameter number. Ignored if NULL.
<br/>
<i>abbrev</i> Pointer that gets the abbreviation.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_EFILE</b> Error reading CSV file.</li> <li><b>G2C_ENOPARAM</b> Parameter not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>9/19/22</p>
<p>Definition at line <b>1524</b> of file <b>g2cparams.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_MAX_NOAA_ABBREV_LEN</b>, <b>G2C_MAX_NOAA_PARAMS</b>, <b>G2C_NOERROR</b>, and <b>param</b>.</p> <h3>int g2c_param_g1tog2 (int g1num, int g1ver, int * g2disc, int * g2cat, int * g2num)</h3>
<p>Translate GRIB1 parameter to GRIB2 parameter.</p>
<p><b>Parameters</b></p>
<p><i>g1num</i> The GRIB1 parameter.
<br/>
<i>g1ver</i> The GRIB1 parameter table version number.
<br/>
<i>g2disc</i> Pointer that gets the GRIB2 discipline number. Ignored if NULL.
<br/>
<i>g2cat</i> Pointer that gets the GRIB2 category number. Ignored if NULL.
<br/>
<i>g2num</i> Pointer that gets the GRIB2 parameter number. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EFILE</b> Error reading CSV file.</li> <li><b>G2C_ENOPARAM</b> Parameter not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>9/19/22</p>
<p>Definition at line <b>1390</b> of file <b>g2cparams.c</b>.</p>
<p>References <b>G2C_ENOPARAM</b>, <b>G2C_MAX_NOAA_PARAMS</b>, <b>G2C_NOERROR</b>, and <b>param</b>.</p> <h3>int g2c_param_g2tog1 (int g2disc, int g2cat, int g2num, int * g1num, int * g1ver)</h3>
<p>Translate GRIB2 parameter to GRIB1 parameter.</p>
<p><b>Parameters</b></p>
<p><i>g2disc</i> The GRIB2 discipline number.
<br/>
<i>g2cat</i> The GRIB2 category number.
<br/>
<i>g2num</i> The GRIB2 parameter number.
<br/>
<i>g1num</i> Pointer that gets the GRIB1 parameter. Ignored if NULL.
<br/>
<i>g1ver</i> Pointer that gets the GRIB1 parameter table version number. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EFILE</b> Error reading CSV file.</li> <li><b>G2C_ENOPARAM</b> Parameter not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>9/19/22</p>
<p>Definition at line <b>1475</b> of file <b>g2cparams.c</b>.</p>
<p>References <b>G2C_ENOPARAM</b>, <b>G2C_MAX_NOAA_PARAMS</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, and <b>param</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_PARAM_T</b> param[<b>G2C_MAX_NOAA_PARAMS</b>] [static]</h3>
<p>An array of parameter information.</p>
<p>Definition at line <b>14</b> of file <b>g2cparams.c</b>.</p>
<p>Referenced by <b>g2c_param_abbrev()</b>, <b>g2c_param_all()</b>, <b>g2c_param_g1tog2()</b>, and <b>g2c_param_g2tog1()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
