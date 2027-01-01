---
title: "g2c_log_section1(3)"
name: "g2c_log_section1"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_log_section1/"
description: "g2cutil.c – Internal utility functions for the NCEPLIBS-g2c library for the new g2c API."
---

<p>g2cutil.c – Internal utility functions for the NCEPLIBS-g2c library for the new g2c API.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdarg.h&gt;</code></pre><h3>Functions</h3><p>int g2c_log_file (int g2cid) Print a summary of the contents of an open GRIB2 file. int g2c_log_section (G2C_SECTION_INFO_T *sec) Log info about a section. int g2c_log_section1 (G2C_MESSAGE_INFO_T *msg) Log section 0 information. const char * g2c_strerror (int g2cerr) Given an error code, return an error message.</p><h3>Variables</h3><p>G2C_FILE_INFO_T g2c_file [G2C_MAX_FILES+1] Global file information. G2C_CODE_TABLE_T * g2c_table Pointer to the list of code tables.</p><h2>Detailed Description</h2>
<p>Internal utility functions for the NCEPLIBS-g2c library for the new g2c API.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Oct 11, 2023</p>
<p>Definition in file <b>g2cutil.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_log_file (int g2cid)</h3>
<p>Print a summary of the contents of an open GRIB2 file. If the NCEPLIBS-g2c library is built without the LOGGING option, this function will do nothing.</p>

<p><b>Parameters</b></p>
<p><i>g2cid</i> The file ID, returned by <b>g2c_open()</b> or g2c_create().</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> g2cid not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 8/22/22</p>
<p>Definition at line <b>189</b> of file <b>g2cutil.c</b>.</p>
<p>References <b>g2c_message_info::bytes_in_msg</b>, <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_message_info::center</b>, <b>g2c_message_info::day</b>, <b>g2c_csv_init()</b>, <b>G2C_EBADID</b>, <b>g2c_file</b>, <b>g2c_free_tables()</b>, <b>g2c_log_section()</b>, <b>g2c_log_section1()</b>, <b>G2C_NOERROR</b>, <b>g2c_table</b>, <b>g2c_message_info::hour</b>, <b>g2c_message_info::local_version</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>g2c_message_info::minute</b>, <b>g2c_message_info::month</b>, <b>g2c_message_info::msg_num</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_message_info::num_fields</b>, <b>g2c_message_info::num_local</b>, <b>g2c_message_info::sec</b>, <b>g2c_message_info::sec1_len</b>, <b>g2c_message_info::second</b>, <b>g2c_message_info::sig_ref_time</b>, <b>g2c_message_info::status</b>, <b>g2c_message_info::subcenter</b>, <b>g2c_message_info::type</b>, and <b>g2c_message_info::year</b>.</p>
<p>Referenced by <b>read_metadata()</b>.</p> <h3>int g2c_log_section (<b>G2C_SECTION_INFO_T</b> * sec)</h3>
<p>Log info about a section.</p>
<p><b>Parameters</b></p>
<p><i>sec</i> Pointer to <b>G2C_SECTION_INFO_T</b>.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett 10/20/22</p>
<p>Definition at line <b>152</b> of file <b>g2cutil.c</b>.</p>
<p>References <b>g2c_section_info::bytes_to_sec</b>, <b>g2c_message_info::discipline</b>, <b>G2C_MAX_NOAA_ABBREV_LEN</b>, <b>G2C_NOERROR</b>, <b>g2c_param_abbrev()</b>, <b>LOG</b>, <b>g2c_section_info::msg</b>, <b>g2c_section_info::sec_id</b>, <b>g2c_section_info::sec_len</b>, <b>g2c_section_info::sec_num</b>, and <b>g2c_section_info::template</b>.</p>
<p>Referenced by <b>g2c_log_file()</b>.</p> <h3>int g2c_log_section1 (<b>G2C_MESSAGE_INFO_T</b> * msg)</h3>
<p>Log section 0 information.</p>
<p><b>Parameters</b></p>
<p><i>msg</i> Pointer to <b>G2C_MESSAGE_INFO_T</b> which contains section 0 information.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/16/22</p>
<p>Definition at line <b>101</b> of file <b>g2cutil.c</b>.</p>
<p>References <b>g2c_message_info::center</b>, <b>g2c_message_info::day</b>, <b>g2c_message_info::discipline</b>, <b>g2c_csv_init()</b>, <b>g2c_find_desc()</b>, <b>G2C_MAX_GRIB_DESC_LEN</b>, <b>G2C_NOERROR</b>, <b>g2c_message_info::hour</b>, <b>g2c_message_info::local_version</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>g2c_message_info::minute</b>, <b>g2c_message_info::month</b>, <b>g2c_message_info::second</b>, <b>g2c_message_info::sig_ref_time</b>, <b>g2c_message_info::status</b>, <b>g2c_message_info::subcenter</b>, <b>g2c_message_info::type</b>, and <b>g2c_message_info::year</b>.</p>
<p>Referenced by <b>g2c_log_file()</b>, and <b>g2c_open_index()</b>.</p> <h3>const char * g2c_strerror (int g2cerr)</h3>
<p>Given an error code, return an error message.</p>
<p><b>Parameters</b></p>
<p><i>g2cerr</i> An error number returned by one of the g2c_* functions.</p>
<p><b>Returns</b></p>
<p>The error message.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>29</b> of file <b>g2cutil.c</b>.</p>
<p>References <b>G2C_EBADEND</b>, <b>G2C_EBADID</b>, <b>G2C_EBADSECTION</b>, <b>G2C_EBADTEMPLATE</b>, <b>G2C_EBADTYPE</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_EJPEG</b>, <b>G2C_EMSG</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENAMETOOLONG</b>, <b>G2C_ENOEND</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOMSG</b>, <b>G2C_ENOPARAM</b>, <b>G2C_ENOPRODUCT</b>, <b>G2C_ENOSECTION</b>, <b>G2C_ENOTEMPLATE</b>, <b>G2C_ENOTFOUND</b>, <b>G2C_ENOTGRIB</b>, <b>G2C_ENOTGRIB2</b>, <b>G2C_EPNG</b>, <b>G2C_ETOOMANYFILES</b>, <b>G2C_EXML</b>, and <b>G2C_NOERROR</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_FILE_INFO_T</b> g2c_file[<b>G2C_MAX_FILES</b>+1] [extern]</h3>
<p>Global file information.</p>
<p>Definition at line <b>10</b> of file <b>g2cfile.c</b>.</p> <h3><b>G2C_CODE_TABLE_T</b>* g2c_table [extern]</h3>
<p>Pointer to the list of code tables.</p>
<p>Definition at line <b>16</b> of file <b>g2ccsv.c</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>, <b>g2c_find_desc_str()</b>, <b>g2c_find_table()</b>, <b>g2c_free_tables()</b>, <b>g2c_log_file()</b>, and <b>g2c_print_tables()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
