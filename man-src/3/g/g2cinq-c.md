---
title: "g2cinq.c(3)"
name: "g2cinq-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2cinq-c/"
description: "g2cinq.c – Inquiry functions."
---

<p>g2cinq.c – Inquiry functions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdarg.h&gt;</code></pre><h3>Functions</h3><p>EXTERN_MUTEX (m) If pthreads are enabled, use externally-defined mutex for thread-safety. int g2c_inq (int g2cid, int *num_msg) Learn about a GRIB2 file. int g2c_inq_dim (int g2cid, int msg_num, int prod_num, int dim_num, size_t *len, char *name, float *val) Learn about the one of the dimensions of a GRIB2 product. int g2c_inq_dim_info (int g2cid, int msg_num, int prod_num, int dim_num, size_t *len, char *name) Learn about the one of the dimensions of a GRIB2 product. int g2c_inq_msg (int g2cid, int msg_num, unsigned char *discipline, int *num_fields, int *num_local, short *center, short *subcenter, unsigned char *master_version, unsigned char *local_version) Learn about a GRIB2 message. int g2c_inq_msg_time (int g2cid, int msg_num, unsigned char *sig_ref_time, short *year, unsigned char *month, unsigned char *day, unsigned char *hour, unsigned char *minute, unsigned char *second) Learn about the date/time information in a GRIB2 message. int g2c_inq_prod (int g2cid, int msg_num, int prod_num, int *pds_template_len, long long int *pds_template, int *gds_template_len, long long int *gds_template, int *drs_template_len, long long int *drs_template) Inquire about a product.</p><h3>Variables</h3><p>G2C_FILE_INFO_T g2c_file [G2C_MAX_FILES+1] Global file information.</p><h2>Detailed Description</h2>
<p>Inquiry functions.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/21/22</p>
<p>Definition in file <b>g2cinq.c</b>.</p> <h2>Function Documentation</h2> <h3>EXTERN_MUTEX (m )</h3>
<p>If pthreads are enabled, use externally-defined mutex for thread-safety.</p> <h3>int g2c_inq (int g2cid, int * num_msg)</h3>
<p>Learn about a GRIB2 file.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of the opened file, as from <b>g2c_open()</b>.
<br/>
<i>num_msg</i> Pointer that gets the number of messages in the file. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> File ID not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/21/22</p>
<p>Definition at line <b>31</b> of file <b>g2cinq.c</b>.</p>
<p>References <b>G2C_EBADID</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>MUTEX_LOCK</b>, and <b>MUTEX_UNLOCK</b>.</p> <h3>int g2c_inq_dim (int g2cid, int msg_num, int prod_num, int dim_num, size_t * len, char * name, float * val)</h3>
<p>Learn about the one of the dimensions of a GRIB2 product. This function will return the size, name, and values along the dimension.</p>

<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of the opened file, as from <b>g2c_open()</b>.
<br/>
<i>msg_num</i> Number of the message in the file, starting with the first message as 0.
<br/>
<i>prod_num</i> Product number.
<br/>
<i>dim_num</i> Dimension number, with the first dimension as 0.
<br/>
<i>len</i> Pointer that gets the length of this dimension. Ignored if NULL.
<br/>
<i>name</i> Pointer that gets the name of this dimension. Must have memory of size G2C_MAX_NAME. Ignored if NULL.
<br/>
<i>val</i> Pointer that gets array of dimension values, of length len. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> File ID not found.</li> <li><b>G2C_ENOMSG</b> Message not found.</li> <li><b>G2C_ENOPRODUCT</b> Product not found.</li> <li><b>G2C_ENOSECTION</b> GDS not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/21/22</p>
<p>Definition at line <b>372</b> of file <b>g2cinq.c</b>.</p>
<p>References <b>G2C_EBADID</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMSG</b>, <b>G2C_ENOPRODUCT</b>, <b>G2C_ENOSECTION</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_MAX_NAME</b>, <b>G2C_NOERROR</b>, <b>g2c_dim_info::len</b>, <b>g2c_message_info::msg_num</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>g2c_dim_info::name</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_section_info::prev</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_num</b>, and <b>g2c_dim_info::value</b>.</p>
<p>Referenced by <b>g2c_inq_dim_info()</b>.</p> <h3>int g2c_inq_dim_info (int g2cid, int msg_num, int prod_num, int dim_num, size_t * len, char * name)</h3>
<p>Learn about the one of the dimensions of a GRIB2 product. This function will return the size and name of the dimension.</p>

<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of the opened file, as from <b>g2c_open()</b>.
<br/>
<i>msg_num</i> Number of the message in the file, starting with the first message as 0.
<br/>
<i>prod_num</i> Product number.
<br/>
<i>dim_num</i> Dimension number, with the first dimension as 0.
<br/>
<i>len</i> Pointer that gets the length of this dimension. Ignored if NULL.
<br/>
<i>name</i> Pointer that gets the name of this dimension. Must have memory of size G2C_MAX_NAME. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> File ID not found.</li> <li><b>G2C_ENOMSG</b> Message not found.</li> <li><b>G2C_ENOPRODUCT</b> Product not found.</li> <li><b>G2C_ENOSECTION</b> GDS not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/21/22</p>
<p>Definition at line <b>468</b> of file <b>g2cinq.c</b>.</p>
<p>References <b>g2c_inq_dim()</b>.</p> <h3>int g2c_inq_msg (int g2cid, int msg_num, unsigned char * discipline, int * num_fields, int * num_local, short * center, short * subcenter, unsigned char * master_version, unsigned char * local_version)</h3>
<p>Learn about a GRIB2 message.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of the opened file, as from <b>g2c_open()</b>.
<br/>
<i>msg_num</i> Number of the message in the file, starting with the first message as 0.
<br/>
<i>discipline</i> Pointer that gets the discipline from the message. Ignored if NULL.
<br/>
<i>num_fields</i> Pointer that gets the number of fields in the message. Ignored if NULL.
<br/>
<i>num_local</i> Pointer that gets the number of local sections in the message. Ignored if NULL.
<br/>
<i>center</i> Pointer that gets the code for the producing center from the message. Ignored if NULL.
<br/>
<i>subcenter</i> Pointer that gets the code for the producing subcenter from the message. Ignored if NULL.
<br/>
<i>master_version</i> Pointer that gets the master version from the message. Ignored if NULL.
<br/>
<i>local_version</i> Pointer that gets the local version from the message. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> File ID not found.</li> <li><b>G2C_ENOMSG</b> Message not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/21/22</p>
<p>Definition at line <b>87</b> of file <b>g2cinq.c</b>.</p>
<p>References <b>g2c_message_info::center</b>, <b>g2c_message_info::discipline</b>, <b>G2C_EBADID</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMSG</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>g2c_message_info::local_version</b>, <b>g2c_message_info::master_version</b>, <b>g2c_message_info::msg_num</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>g2c_message_info::next</b>, <b>g2c_message_info::num_fields</b>, <b>g2c_message_info::num_local</b>, and <b>g2c_message_info::subcenter</b>.</p> <h3>int g2c_inq_msg_time (int g2cid, int msg_num, unsigned char * sig_ref_time, short * year, unsigned char * month, unsigned char * day, unsigned char * hour, unsigned char * minute, unsigned char * second)</h3>
<p>Learn about the date/time information in a GRIB2 message.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of the opened file, as from <b>g2c_open()</b>.
<br/>
<i>msg_num</i> Number of the message in the file, starting with the first message as 0.
<br/>
<i>sig_ref_time</i> Pointer that gets Significane of reference time value from the message. Ignored if NULL.
<br/>
<i>year</i> Pointer that gets the year from the message. Ignored if NULL.
<br/>
<i>month</i> Pointer that gets the month from the message. Ignored if NULL.
<br/>
<i>day</i> Pointer that gets the day from the message. Ignored if NULL.
<br/>
<i>hour</i> Pointer that gets the hour from the message. Ignored if NULL.
<br/>
<i>minute</i> Pointer that gets the minute from the message. Ignored if NULL.
<br/>
<i>second</i> Pointer that gets the seconds from the message. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> File ID not found.</li> <li><b>G2C_ENOMSG</b> Message not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/22/22</p>
<p>Definition at line <b>170</b> of file <b>g2cinq.c</b>.</p>
<p>References <b>g2c_message_info::day</b>, <b>G2C_EBADID</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMSG</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>g2c_message_info::hour</b>, <b>g2c_message_info::minute</b>, <b>g2c_message_info::month</b>, <b>g2c_message_info::msg_num</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>g2c_message_info::next</b>, <b>g2c_message_info::second</b>, <b>g2c_message_info::sig_ref_time</b>, and <b>g2c_message_info::year</b>.</p> <h3>int g2c_inq_prod (int g2cid, int msg_num, int prod_num, int * pds_template_len, long long int * pds_template, int * gds_template_len, long long int * gds_template, int * drs_template_len, long long int * drs_template)</h3>
<p>Inquire about a product.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> File ID.
<br/>
<i>msg_num</i> Message number.
<br/>
<i>prod_num</i> Product number.
<br/>
<i>pds_template_len</i> PDS template length. Ignored if NULL.
<br/>
<i>pds_template</i> Pointer that gets the PDS template. Ignored if NULL.
<br/>
<i>gds_template_len</i> GDS template length. Ignored if NULL.
<br/>
<i>gds_template</i> Pointer that gets the GDS template. Ignored if NULL.
<br/>
<i>drs_template_len</i> The DRS template length. Ignored if NULL.
<br/>
<i>drs_template</i> Pointer that gets the DRS template. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> File ID not found.</li> <li><b>G2C_ENOMSG</b> Message not found.</li> <li><b>G2C_ENOPRODUCT</b> Product not found.</li> <li><b>G2C_ENOSECTION</b> Section not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/21/22</p>
<p>Definition at line <b>247</b> of file <b>g2cinq.c</b>.</p>
<p>References <b>G2C_EBADID</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMSG</b>, <b>G2C_ENOPRODUCT</b>, <b>G2C_ENOSECTION</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>g2c_message_info::msg_num</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_section_info::prev</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_num</b>, <b>g2c_section_info::template</b>, and <b>g2c_section_info::template_len</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_FILE_INFO_T</b> g2c_file[<b>G2C_MAX_FILES</b>+1] [extern]</h3>
<p>Global file information.</p>
<p>Definition at line <b>10</b> of file <b>g2cfile.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
