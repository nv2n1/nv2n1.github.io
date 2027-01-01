---
title: "g2cprod.c(3)"
name: "g2cprod-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2cprod-c/"
description: "g2cprod.c – Product functions for the g2c library."
---

<p>g2cprod.c – Product functions for the g2c library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>EXTERN_MUTEX (m) If pthreads are enabled, use externally-defined mutex for thread-safety. int g2c_get_prod (int g2cid, int msg_num, int prod_num, int *num_data_points, float *data) Read the data for a product.</p><h3>Variables</h3><p>G2C_FILE_INFO_T g2c_file [G2C_MAX_FILES+1] Global file information.</p><h2>Detailed Description</h2>
<p>Product functions for the g2c library.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Oct 1, 2022</p>
<p>Definition in file <b>g2cprod.c</b>.</p> <h2>Function Documentation</h2> <h3>EXTERN_MUTEX (m )</h3>
<p>If pthreads are enabled, use externally-defined mutex for thread-safety.</p> <h3>int g2c_get_prod (int g2cid, int msg_num, int prod_num, int * num_data_points, float * data)</h3>
<p>Read the data for a product.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> File ID.
<br/>
<i>msg_num</i> Message number in file (first message in file is message 0).
<br/>
<i>prod_num</i> Product number in message (first product in message is product 0).
<br/>
<i>num_data_points</i> Pointer that gets the number of data points in the product. Ignored if NULL.
<br/>
<i>data</i> Pointer that gets the data. Ignored if NULL.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 28, 2022</p>
<p>Definition at line <b>32</b> of file <b>g2cprod.c</b>.</p>
<p>References <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_section_info::bytes_to_sec</b>, <b>g2c_section5_info::data_def</b>, <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOMSG</b>, <b>G2C_ENOPRODUCT</b>, <b>G2C_ENOSECTION</b>, <b>G2C_ERROR</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>g2c_unpack7()</b>, <b>g2c_section3_info::grid_def</b>, <b>g2c_section_info::msg</b>, <b>g2c_message_info::msg_num</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_section5_info::num_data_points</b>, <b>g2c_section_info::prev</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_len</b>, <b>g2c_section_info::sec_num</b>, <b>g2c_section_info::template</b>, and <b>g2c_section_info::template_len</b>.</p>
<p>Referenced by <b>g2c_degrib2()</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_FILE_INFO_T</b> g2c_file[<b>G2C_MAX_FILES</b>+1] [extern]</h3>
<p>Global file information.</p>
<p>Definition at line <b>10</b> of file <b>g2cfile.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
