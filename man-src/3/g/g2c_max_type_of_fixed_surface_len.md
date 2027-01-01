---
title: "G2C_MAX_TYPE_OF_FIXED_SURFACE_LEN(3)"
name: "g2c_max_type_of_fixed_surface_len"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_max_type_of_fixed_surface_len/"
description: "g2cdegrib2.c – Write summary output to a file, as is done by utility grb2index."
---

<p>g2cdegrib2.c – Write summary output to a file, as is done by utility grb2index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdarg.h&gt;</code></pre><h3>Macros</h3><pre><code>#define G2C_DATE_TIME_LEN 25
Size of the date/time string. #define G2C_MAX_TYPE_OF_FIXED_SURFACE_LEN 40
Maximum length of Typeoffirstfixedsurface"string.</code></pre><h3>Functions</h3><p>static int format_level (char *cbuf, int ival, int scale) Format the level string for degrib2 output. int g2c_degrib2 (int g2cid, const char *fileout) Write a summary file like the degrib2 utility. int g2c_get_datetime (int ipdtn, long long int *ipdtmpl, short year, unsigned char month, unsigned char day, unsigned char hour, unsigned char minute, unsigned char second, char *tabbrev) Convert date and time from GRIB2 info to string output. int g2c_get_level_desc (int ipdtn, long long int *ipdtmpl, char *level_desc) Determine the string that describes the level information, given the GRIB2 Product Definition Template information.</p><h3>Variables</h3><p>G2C_FILE_INFO_T g2c_file [G2C_MAX_FILES+1] Global file information. G2C_CODE_TABLE_T * g2c_table Pointer to the list of code tables.</p><h2>Detailed Description</h2>
<p>Write summary output to a file, as is done by utility grb2index.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 17, 2022</p>
<p>Definition in file <b>g2cdegrib2.c</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define G2C_DATE_TIME_LEN 25</h3>
<p>Size of the date/time string.</p>
<p>Definition at line <b>21</b> of file <b>g2cdegrib2.c</b>.</p>
<p>Referenced by <b>g2c_get_datetime()</b>.</p> <h3>#define G2C_MAX_TYPE_OF_FIXED_SURFACE_LEN 40</h3>
<p>Maximum length of &quot;Type of first fixed surface&quot; string.</p>
<p>Definition at line <b>19</b> of file <b>g2cdegrib2.c</b>.</p>
<p>Referenced by <b>g2c_degrib2()</b>.</p> <h2>Function Documentation</h2> <h3>int format_level (char * cbuf, int ival, int scale) [static]</h3>
<p>Format the level string for degrib2 output.</p>
<p><b>Parameters</b></p>
<p><i>cbuf</i> Character buffer of length 11 which will get the formatted level description.
<br/>
<i>ival</i> Integer value which may need scaling.
<br/>
<i>scale</i> Scaling factor information.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>11/16/22</p>
<p>Definition at line <b>254</b> of file <b>g2cdegrib2.c</b>.</p>
<p>References <b>G2C_NOERROR</b>.</p>
<p>Referenced by <b>g2c_get_level_desc()</b>.</p> <h3>int g2c_degrib2 (int g2cid, const char * fileout)</h3>
<p>Write a summary file like the degrib2 utility.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> Indentifier for the file, returned by <b>g2c_open()</b> or g2c_create().
<br/>
<i>fileout</i> Path of output file. Any existing file of this name will be overwritten.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid parameters.</li> <li><b>G2C_EFILE</b> File I/O error.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 17, 2022</p>
<p>Definition at line <b>634</b> of file <b>g2cdegrib2.c</b>.</p>
<p>References <b>g2c_message_info::bytes_in_msg</b>, <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_message_info::center</b>, <b>g2c_section5_info::data_def</b>, <b>g2c_message_info::day</b>, <b>g2c_message_info::discipline</b>, <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOSECTION</b>, <b>G2C_ERROR</b>, <b>g2c_file</b>, <b>g2c_get_datetime()</b>, <b>g2c_get_level_desc()</b>, <b>g2c_get_prod()</b>, <b>G2C_MAX_FILES</b>, <b>G2C_MAX_NOAA_ABBREV_LEN</b>, <b>G2C_MAX_TYPE_OF_FIXED_SURFACE_LEN</b>, <b>G2C_NOERROR</b>, <b>g2c_param_abbrev()</b>, <b>g2c_section3_info::grid_def</b>, <b>g2c_message_info::hour</b>, <b>g2c_section6_info::indicator</b>, <b>g2c_section3_info::interp_list</b>, <b>g2c_message_info::local_version</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>g2c_message_info::minute</b>, <b>g2c_message_info::month</b>, <b>g2c_section_info::msg</b>, <b>g2c_message_info::msg_num</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_section4_info::num_coord</b>, <b>g2c_section3_info::num_data_points</b>, <b>g2c_section5_info::num_data_points</b>, <b>g2c_message_info::num_fields</b>, <b>g2c_message_info::num_local</b>, <b>g2c_section3_info::num_opt</b>, <b>g2c_section3_info::optional</b>, <b>g2c_section_info::prev</b>, <b>g2c_section4_info::prod_def</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_len</b>, <b>g2c_section_info::sec_num</b>, <b>g2c_message_info::second</b>, <b>g2c_message_info::sig_ref_time</b>, <b>g2c_section3_info::source_grid_def</b>, <b>g2c_message_info::status</b>, <b>g2c_message_info::subcenter</b>, <b>g2c_section_info::template</b>, <b>g2c_section_info::template_len</b>, <b>g2c_message_info::type</b>, and <b>g2c_message_info::year</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_get_datetime (int ipdtn, long long int * ipdtmpl, short year, unsigned char month, unsigned char day, unsigned char hour, unsigned char minute, unsigned char second, char * tabbrev)</h3>
<p>Convert date and time from GRIB2 info to string output.</p>
<p><b>Note</b></p>
<p>This function is based on the prvtime() function in NCEPLIBS-grib_utils.</p>
<p><b>Parameters</b></p>
<p><i>ipdtn</i> Product Definition Template Number ([Code Table 4.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table4-0.shtml)).
<br/>
<i>ipdtmpl</i> Array of data values for the Product Definition Template specified by ipdtn.
<br/>
<i>year</i> year
<br/>
<i>month</i> month
<br/>
<i>day</i> day
<br/>
<i>hour</i> hour
<br/>
<i>minute</i> minute
<br/>
<i>second</i> second
<br/>
<i>tabbrev</i> Character array that will get the date and time string. Must be of length 100.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 28, 2022</p>
<p>Definition at line <b>49</b> of file <b>g2cdegrib2.c</b>.</p>
<p>References <b>G2C_DATE_TIME_LEN</b>, and <b>G2C_NOERROR</b>.</p>
<p>Referenced by <b>g2c_degrib2()</b>.</p> <h3>int g2c_get_level_desc (int ipdtn, long long int * ipdtmpl, char * level_desc)</h3>
<p>Determine the string that describes the level information, given the GRIB2 Product Definition Template information. This subroutine finds the &quot;Type of first fixed surface&quot; (see [Code table 4.5](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_temp4-0.shtml)) using the product definition template value and product template array. The location in the template array varies depending on the template number.</p>

<p><b>Parameters</b></p>
<p><i>ipdtn</i> Product Definition Template Number ([Code Table 4.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table4-0.shtml)).
<br/>
<i>ipdtmpl</i> Array of data values for the Product Definition Template specified by ipdtn.
<br/>
<i>level_desc</i> Character array which gets the string describing the level. Must be of length 40.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 28, 2022</p>
<p>Definition at line <b>309</b> of file <b>g2cdegrib2.c</b>.</p>
<p>References <b>format_level()</b>, and <b>G2C_NOERROR</b>.</p>
<p>Referenced by <b>g2c_degrib2()</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_FILE_INFO_T</b> g2c_file[<b>G2C_MAX_FILES</b>+1] [extern]</h3>
<p>Global file information.</p>
<p>Definition at line <b>10</b> of file <b>g2cfile.c</b>.</p> <h3><b>G2C_CODE_TABLE_T</b>* g2c_table [extern]</h3>
<p>Pointer to the list of code tables.</p>
<p>Definition at line <b>16</b> of file <b>g2ccsv.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
