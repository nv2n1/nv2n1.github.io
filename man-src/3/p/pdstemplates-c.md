---
title: "pdstemplates.c(3)"
name: "pdstemplates-c"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdstemplates-c/"
description: "pdstemplates.c – Functions for GRIB2 Product Definition Templates used in Section 4 - the Product Definition Section (PDS)."
---

<p>pdstemplates.c – Functions for GRIB2 Product Definition Templates used in Section 4 - the Product Definition Section (PDS).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>gtemplate * extpdstemplate (g2int number, g2int *list) This subroutine generates the remaining octet map for a given Product Definition Template, if required. int g2c_get_pds_template (int pds_template_num, int *maplen, int *map, int *needext) Get PDS template information. int g2c_get_pds_template_extension (int pds_template_num, int *template, int *extlen, int *ext) Get pds template extension information. int g2c_get_pdt_len (int pds_template_num, int *maplen) Get initial length (number of entries) in static part of PDS template. static g2int getpdsindex (g2int number) This function returns the index of specified Product Definition Template in array templates. gtemplate * getpdstemplate (g2int number) This subroutine returns PDS template information for a specified Product Definition Template.</p><h3>Variables</h3><p>static const struct pdstemplate templatespds [G2C_MAX_PDS_TEMPLATE] Data for struct for PDS template.</p><h2>Detailed Description</h2>
<p>Functions for GRIB2 Product Definition Templates used in Section 4 - the Product Definition Section (PDS).</p>
<p>Each Template has three parts:</p>
<dl> 
<dt>1.</dt> 
<dd>The number of entries in the template (mappdslen).</dd> 
<dt>2.</dt> 
<dd>A map of the template (mappds), which contains the number of octets in which to pack each of the template values.</dd> 
<dt>3.</dt> 
<dd>A logical value (needext) that indicates whether the Template needs to be extended. In some cases the number of entries in a template can vary depending upon values specified in the &quot;static&quot; part of the template. (See Template 4.3 as an example).</dd>
</dl>
<p><b>Note</b></p>
<p>Array mappds contains the number of octets in which the corresponding template values will be stored. A negative value in mappds is used to indicate that the corresponding template entry can contain negative values. This information is used later when packing (or unpacking) the template data values. Negative data values in GRIB are stored with the left most bit set to one, and a negative number of octets value in mappds[] indicates that this possibility should be considered. The number of octets used to store the data value in this case would be the absolute value of the negative value in mappds.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2001-06-28 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate 2009-12-15 Vuong Added Product Definition Templates 4.31, 4.15 2010-08-03 Vuong Added Product Definition Template 4.42 and 4.43 2010-12-08 Vuong Corrected Product Definition Template 4.42 and 4.43 2012-03-29 Vuong Added Templates 4.44,4.45,4.46,4.47,4.48,4.50, 4.51,4.91,4.32 and 4.52 2013-08-05 Vuong Corrected 4.91 and added Templates 4.33,4.34,4.53,4.54 2015-10-07 Vuong Added Templates 4.57, 4.60, 4.61 and allow a forecast time to be negative 2022-10-18 Hartnett Added <b>g2c_get_pds_template()</b> and <b>g2c_get_pds_template_extension()</b>. 2024-09-09 Stahl Added extension for Template 4.35 2024-12-04 Stahl Added 55 missing templates, including those from July 2024 WMO updates.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2001-06-28</p>
<p>Definition in file <b>pdstemplates.c</b>.</p> <h2>Function Documentation</h2> <h3><b>gtemplate</b> * extpdstemplate (<b>g2int</b> number, <b>g2int</b> * list)</h3>
<p>This subroutine generates the remaining octet map for a given Product Definition Template, if required. Some Templates can vary depending on data values given in an earlier part of the Template, and it is necessary to know some of the earlier entry values to generate the full octet map of the Template.</p>

<p>This function allocates memory in the ext field of the gtemplate struct. This memory must be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>number</i> number of the Product Definition Template 4.NN that is being requested.
<br/>
<i>list</i> The list of values for each entry in the the Product Definition Template.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL pointer if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-11</p>
<p>Definition at line <b>553</b> of file <b>pdstemplates.c</b>.</p>
<p>References <b>getpdsindex()</b>, and <b>getpdstemplate()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_unpack4()</b>, and <b>g2c_get_pds_template_extension()</b>.</p> <h3>int g2c_get_pds_template (int pds_template_num, int * maplen, int * map, int * needext)</h3>
<p>Get PDS template information. The PDS template consists of a template map, its length, and, for some templates, an extra extension map, and its length. If an extension is needed, use <b>g2c_get_pds_template_extension()</b> to get it.</p>

<p><b>Parameters</b></p>
<p><i>pds_template_num</i> The PDS template number.
<br/>
<i>maplen</i> Pointer that gets the length of the map. Ignored if NULL.
<br/>
<i>map</i> Pointer that gets the map as an array of int. Memory must be allocated by caller. Ignored if NULL.
<br/>
<i>needext</i> Pointer that a non-zero value if an extension to this template is needed. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOTEMPLATE</b> Template not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/18/22</p>
<p>Definition at line <b>1806</b> of file <b>pdstemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_PDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatespds</b>.</p>
<p>Referenced by <b>g2c_rw_section4_metadata()</b>.</p> <h3>int g2c_get_pds_template_extension (int pds_template_num, int * template, int * extlen, int * ext)</h3>
<p>Get pds template extension information.</p>
<p><b>Parameters</b></p>
<p><i>pds_template_num</i> The pds template number.
<br/>
<i>template</i> Pointer to array that contains the template values.
<br/>
<i>extlen</i> Pointer that gets the length of the extension. Ignored if NULL.
<br/>
<i>ext</i> Pointer that gets template extension array, if there is one. Memory must be allocated by the caller. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOTEMPLATE</b> Template not found.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/16/22</p>
<p>Definition at line <b>1731</b> of file <b>pdstemplates.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>gtemplate::extlen</b>, <b>extpdstemplate()</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_PDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatespds</b>.</p> <h3>int g2c_get_pdt_len (int pds_template_num, int * maplen)</h3>
<p>Get initial length (number of entries) in static part of PDS template.</p>
<p><b>Parameters</b></p>
<p><i>pds_template_num</i> The PDS template number.
<br/>
<i>maplen</i> Pointer that gets the length of the map. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOTEMPLATE</b> Template not found.</li>
</ul> <p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>01/21/25</p>
<p>Definition at line <b>1848</b> of file <b>pdstemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_PDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatespds</b>.</p> <h3><b>g2int</b> getpdsindex (<b>g2int</b> number) [static]</h3>
<p>This function returns the index of specified Product Definition Template in array templates.</p>
<p><b>Parameters</b></p>
<p><i>number</i> The number of the Product Definition Template that is being requested.</p>
<p><b>Returns</b></p>
<p>Index of PDT in array templates, if template exists. -1, otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2001-06-28</p>
<p>Definition at line <b>469</b> of file <b>pdstemplates.c</b>.</p>
<p>References <b>G2C_MAX_PDS_TEMPLATE</b>, <b>getpdsindex()</b>, and <b>templatespds</b>.</p>
<p>Referenced by <b>extpdstemplate()</b>, <b>getpdsindex()</b>, and <b>getpdstemplate()</b>.</p> <h3><b>gtemplate</b> * getpdstemplate (<b>g2int</b> number)</h3>
<p>This subroutine returns PDS template information for a specified Product Definition Template. The number of entries in the template is returned along with a map of the number of octets occupied by each entry. Also, a flag is returned to indicate whether the template would need to be extended.</p>

<p>This function allocates memory for the gtemplate struct, which must be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>number</i> the number of the Product Definition Template that is being requested.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL pointer if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-11</p>
<p>Definition at line <b>504</b> of file <b>pdstemplates.c</b>.</p>
<p>References <b>getpdsindex()</b>, and <b>templatespds</b>.</p>
<p>Referenced by <b>extpdstemplate()</b>, <b>g2_addfield()</b>, and <b>g2_unpack4()</b>.</p> <h2>Variable Documentation</h2> <h3>const struct pdstemplate templatespds[<b>G2C_MAX_PDS_TEMPLATE</b>] [static]</h3>
<p>Data for struct for PDS template.</p>
<p>Definition at line <b>59</b> of file <b>pdstemplates.c</b>.</p>
<p>Referenced by <b>g2c_get_pds_template()</b>, <b>g2c_get_pds_template_extension()</b>, <b>g2c_get_pdt_len()</b>, <b>getpdsindex()</b>, and <b>getpdstemplate()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
