---
title: "g2ccompare.c(3)"
name: "g2ccompare-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2ccompare-c/"
description: "g2ccompare.c – Compare the metadata of two open GRIB2 files."
---

<p>g2ccompare.c – Compare the metadata of two open GRIB2 files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdarg.h&gt;</code></pre><h3>Functions</h3><p>int g2c_compare (int g2cid1, int g2cid2) Compare the metadata of two open GRIB2 files.</p><h3>Variables</h3><p>G2C_FILE_INFO_T g2c_file [G2C_MAX_FILES+1] Global file information.</p><h2>Detailed Description</h2>
<p>Compare the metadata of two open GRIB2 files.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Dec 28, 2022</p>
<p>Definition in file <b>g2ccompare.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_compare (int g2cid1, int g2cid2)</h3>
<p>Compare the metadata of two open GRIB2 files.</p>
<p><b>Parameters</b></p>
<p><i>g2cid1</i> Indentifier for one file.
<br/>
<i>g2cid2</i> Indentifier for the other file.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid parameters.</li> <li><b>G2C_EFILE</b> File I/O error.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Dec 28, 2022</p>
<p>Definition at line <b>28</b> of file <b>g2ccompare.c</b>.</p>
<p>References <b>g2c_message_info::center</b>, <b>g2c_section5_info::data_def</b>, <b>g2c_message_info::day</b>, <b>g2c_message_info::discipline</b>, <b>G2C_EBADID</b>, <b>G2C_ENOSECTION</b>, <b>G2C_ERROR</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>g2c_section3_info::grid_def</b>, <b>g2c_message_info::hour</b>, <b>g2c_section3_info::interp_list</b>, <b>g2c_message_info::local_version</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>g2c_message_info::minute</b>, <b>g2c_message_info::month</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_section4_info::num_coord</b>, <b>g2c_section3_info::num_data_points</b>, <b>g2c_section5_info::num_data_points</b>, <b>g2c_message_info::num_fields</b>, <b>g2c_message_info::num_local</b>, <b>g2c_section3_info::num_opt</b>, <b>g2c_section_info::prev</b>, <b>g2c_section4_info::prod_def</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_num</b>, <b>g2c_message_info::second</b>, <b>g2c_message_info::sig_ref_time</b>, <b>g2c_section3_info::source_grid_def</b>, <b>g2c_message_info::status</b>, <b>g2c_message_info::subcenter</b>, <b>g2c_section_info::template</b>, <b>g2c_section_info::template_len</b>, <b>g2c_message_info::type</b>, and <b>g2c_message_info::year</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_FILE_INFO_T</b> g2c_file [extern]</h3>
<p>Global file information.</p>
<p>Definition at line <b>30</b> of file <b>g2cfile.c</b>.</p>
<p>Referenced by <b>find_available_g2cid()</b>, <b>free_metadata()</b>, <b>g2c_add_file()</b>, <b>g2c_close()</b>, <b>g2c_compare()</b>, <b>g2c_degrib2()</b>, <b>g2c_find_msg2()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_prod()</b>, <b>g2c_inq()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_log_file()</b>, <b>g2c_open_index()</b>, <b>g2c_seekmsg()</b>, <b>g2c_write_index()</b>, and <b>read_metadata()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
