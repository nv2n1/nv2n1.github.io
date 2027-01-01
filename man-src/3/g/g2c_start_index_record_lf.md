---
title: "g2c_start_index_record_lf(3)"
name: "g2c_start_index_record_lf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_start_index_record_lf/"
description: "g2cindex.c – Write summary output to an index file, as is done by utility grb2index."
---

<p>g2cindex.c – Write summary output to an index file, as is done by utility grb2index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;libgen.h&gt;
#include &lt;stdarg.h&gt;
#include &lt;time.h&gt;</code></pre><h3>Macros</h3><pre><code>#define G2C_INDEX_BASENAME_LEN 40
Length of the basename in header record 2. #define G2C_INDEX_BITMAP_BYTES 6
Length of bitmap section included in the index record. #define G2C_INDEX_DATE_STR_LEN 10
Length of date string in index record. #define G2C_INDEX_FIXED_LEN 44
Length of beginning of index record. #define G2C_INDEX_FIXED_LEN_2 48
Length of beginning of index record for large files. #define G2C_INDEX_HEADER_LEN 81
Length of the two header lines at the top of the index file. #define G2C_INDEX_STR1_LEN 7
Length of str1 string in index record. #define G2C_INDEX_TIME_STR_LEN 8
Length of time string in index record.</code></pre><h3>Functions</h3><p>EXTERN_MUTEX (m) Use externally-defined mutex for thread-safety. int g2c_get_prod_sections (G2C_MESSAGE_INFO_T *msg, int fieldnum, G2C_SECTION_INFO_T **sec3, G2C_SECTION_INFO_T **sec4, G2C_SECTION_INFO_T **sec5, G2C_SECTION_INFO_T **sec6, G2C_SECTION_INFO_T **sec7) Given a pointer to a message, and a field number, return pointers to all relevent section structs for that product. int g2c_open_index (const char *data_file, const char *index_file, int mode, int *g2cid) Open a GRIB2 file with the help of an index file. int g2c_open_index1 (const char *index_file) Open a GRIB1 index file and read the contents. int g2c_start_index1_record (FILE *f, int rw_flag, unsigned int *b2_msg, unsigned int *b2_pds, unsigned int *b2_gds, unsigned int *b2_bms, unsigned int *b2_bds, unsigned int *msglen, unsigned char *version, unsigned char *pds_val, unsigned char *gds_val, unsigned char *bms_val, unsigned char *bds_val, unsigned char *pds_val2, unsigned char *pds_val3, unsigned char *gds_val2) Read or write the start of a version 1 index record. int g2c_start_index_record (FILE *f, int rw_flag, int *reclen, int *msg, int *local, int *gds, int *pds, int *drs, int *bms, int *data, size_t *msglen, unsigned char *version, unsigned char *discipline, short *fieldnum) Read or write the start of a version 2 index record. int g2c_start_index_record_lf (FILE *f, int rw_flag, int *reclen, size_t *msg, size_t *local, size_t *gds, size_t *pds, size_t *drs, size_t *bms, size_t *data, size_t *msglen, unsigned char *version, unsigned char *discipline, short *fieldnum) Read or write the start of a version 2 index record. int g2c_write_index (int g2cid, int mode, const char *index_file) Create an index file from a GRIB2 file, just like those created by the grb2index utility. static int read_hdr_rec1 (FILE *f, int *ip, int *jp, int *kp, char *date_str, char *time_str) Read the header record apparently named after Steve Lord. static int read_hdr_rec2 (FILE *f, int *skipp, int *total_lenp, int *num_recp, char *basename, int *index_version) Read the second header record of an index file.</p><h3>Variables</h3><p>G2C_FILE_INFO_T g2c_file [G2C_MAX_FILES+1] Global file information.</p><h2>Detailed Description</h2>
<p>Write summary output to an index file, as is done by utility grb2index.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/12/22</p>
<p>Definition in file <b>g2cindex.c</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define G2C_INDEX_BASENAME_LEN 40</h3>
<p>Length of the basename in header record 2.</p>
<p>Definition at line <b>20</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, <b>g2c_write_index()</b>, and <b>read_hdr_rec2()</b>.</p> <h3>#define G2C_INDEX_BITMAP_BYTES 6</h3>
<p>Length of bitmap section included in the index record.</p>
<p>Definition at line <b>23</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_write_index()</b>.</p> <h3>#define G2C_INDEX_DATE_STR_LEN 10</h3>
<p>Length of date string in index record.</p>
<p>Definition at line <b>32</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, and <b>read_hdr_rec1()</b>.</p> <h3>#define G2C_INDEX_FIXED_LEN 44</h3>
<p>Length of beginning of index record.</p>
<p>Definition at line <b>26</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_write_index()</b>.</p> <h3>#define G2C_INDEX_FIXED_LEN_2 48</h3>
<p>Length of beginning of index record for large files.</p>
<p>Definition at line <b>29</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_write_index()</b>.</p> <h3>#define G2C_INDEX_HEADER_LEN 81</h3>
<p>Length of the two header lines at the top of the index file.</p>
<p>Definition at line <b>17</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, <b>g2c_write_index()</b>, <b>read_hdr_rec1()</b>, and <b>read_hdr_rec2()</b>.</p> <h3>#define G2C_INDEX_STR1_LEN 7</h3>
<p>Length of str1 string in index record.</p>
<p>Definition at line <b>38</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, and <b>read_hdr_rec1()</b>.</p> <h3>#define G2C_INDEX_TIME_STR_LEN 8</h3>
<p>Length of time string in index record.</p>
<p>Definition at line <b>35</b> of file <b>g2cindex.c</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, and <b>read_hdr_rec1()</b>.</p> <h2>Function Documentation</h2> <h3>EXTERN_MUTEX (m )</h3>
<p>Use externally-defined mutex for thread-safety.</p> <h3>int g2c_get_prod_sections (<b>G2C_MESSAGE_INFO_T</b> * msg, int fieldnum, <b>G2C_SECTION_INFO_T</b> ** sec3, <b>G2C_SECTION_INFO_T</b> ** sec4, <b>G2C_SECTION_INFO_T</b> ** sec5, <b>G2C_SECTION_INFO_T</b> ** sec6, <b>G2C_SECTION_INFO_T</b> ** sec7)</h3>
<p>Given a pointer to a message, and a field number, return pointers to all relevent section structs for that product. Each product is defined in a section 4, and has an associated section 3, 5, 6, and 7.</p>

<p><b>Parameters</b></p>
<p><i>msg</i> Pointer to a <b>G2C_MESSAGE_INFO_T</b> with information about the message.
<br/>
<i>fieldnum</i> The field number (first field in message is 0).
<br/>
<i>sec3</i> Pointer that gets a pointer to the <b>G2C_SECTION_INFO_T</b> struct for the section 3 associated with this product.
<br/>
<i>sec4</i> Pointer that gets a pointer to the <b>G2C_SECTION_INFO_T</b> struct for the section 4 associated with this product.
<br/>
<i>sec5</i> Pointer that gets a pointer to the <b>G2C_SECTION_INFO_T</b> struct for the section 5 associated with this product.
<br/>
<i>sec6</i> Pointer that gets a pointer to the <b>G2C_SECTION_INFO_T</b> struct for the section 6 associated with this product. NULL is returned if there is no section 6.
<br/>
<i>sec7</i> Pointer that gets a pointer to the <b>G2C_SECTION_INFO_T</b> struct for the section 7 associated with this product.</p>
<p><b>Note</b></p>
<p>This is an internal function and should not be called by users.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOSECTION</b> Section not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/27/22</p>
<p>Definition at line <b>317</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOSECTION</b>, <b>G2C_NOERROR</b>, <b>g2c_section_info::next</b>, <b>g2c_section_info::prev</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, and <b>g2c_section_info::sec_num</b>.</p>
<p>Referenced by <b>g2c_write_index()</b>.</p> <h3>int g2c_open_index (const char * data_file, const char * index_file, int mode, int * g2cid)</h3>
<p>Open a GRIB2 file with the help of an index file. The index file, generated by the grb2index utility, of the <b>g2c_write_index()</b> function, contains the byte offsets for the sections of each message in the GRIB2 file. When a GRIB2 file is opened with an index file, the library does not have to scan the file to locate all metadata.</p>

<p><b>Parameters</b></p>
<p><i>data_file</i> The name of the data file to which the index applies.
<br/>
<i>index_file</i> The name that will be given to the index file. An existing file will be overwritten.
<br/>
<i>mode</i> Open mode flags.
<br/>
<i>g2cid</i> Pointer that gets the g2cid for this file. Ignored if NULL.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/12/22</p>
<p>Definition at line <b>914</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>add_msg()</b>, <b>add_section()</b>, <b>g2c_message_info::bytes_to_bms</b>, <b>g2c_message_info::bytes_to_data</b>, <b>g2c_message_info::bytes_to_local</b>, <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_message_info::discipline</b>, <b>g2c_add_file()</b>, <b>G2C_EBADSECTION</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_ENAMETOOLONG</b>, <b>g2c_file</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>G2C_FILE_READ</b>, <b>G2C_INDEX_BASENAME_LEN</b>, <b>G2C_INDEX_DATE_STR_LEN</b>, <b>G2C_INDEX_HEADER_LEN</b>, <b>G2C_INDEX_STR1_LEN</b>, <b>G2C_INDEX_TIME_STR_LEN</b>, <b>g2c_log_section1()</b>, <b>G2C_MAX_NAME</b>, <b>G2C_NOERROR</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>MUTEX_LOCK</b>, and <b>MUTEX_UNLOCK</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_open_index1 (const char * index_file)</h3>
<p>Open a GRIB1 index file and read the contents. This function opens the GRIB2 index file and reads its metadata, and opens the accompanying GRIB2 file.</p>

<p>GRIB2 messages in the file are assigned a message ID, starting with 0 for the first message in the file.</p>

<p>Each product within a message is assigned a product ID, starting with 0 for the first product in the message.</p>

<p>Files opened with this function should be closed with a call <b>g2c_close()</b> to release resources.</p>

<p><b>Parameters</b></p>
<p><i>index_file</i> The name that will be given to the index file. An existing file will be overwritten.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/12/22</p>
<p>Definition at line <b>812</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_FILE_READ</b>, <b>G2C_INDEX1_BDS_VAL_LEN</b>, <b>G2C_INDEX1_BMS_VAL_LEN</b>, <b>G2C_INDEX1_GDS_VAL_LEN</b>, <b>G2C_INDEX1_PDS_VAL_LEN</b>, <b>G2C_INDEX_BASENAME_LEN</b>, <b>G2C_INDEX_DATE_STR_LEN</b>, <b>G2C_INDEX_HEADER_LEN</b>, <b>G2C_INDEX_TIME_STR_LEN</b>, <b>G2C_NOERROR</b>, <b>g2c_start_index1_record()</b>, <b>LOG</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>read_hdr_rec1()</b>, and <b>read_hdr_rec2()</b>.</p> <h3>int g2c_start_index1_record (FILE * f, int rw_flag, unsigned int * b2_msg, unsigned int * b2_pds, unsigned int * b2_gds, unsigned int * b2_bms, unsigned int * b2_bds, unsigned int * msglen, unsigned char * version, unsigned char * pds_val, unsigned char * gds_val, unsigned char * bms_val, unsigned char * bds_val, unsigned char * pds_val2, unsigned char * pds_val3, unsigned char * gds_val2)</h3>
<p>Read or write the start of a version 1 index record. For more detail on version 1 of the index format, see the grbindex documentation in the NCEPLIBS-grib_util.</p>

<p><b>Parameters</b></p>
<p><i>f</i> FILE * to open index file.
<br/>
<i>rw_flag</i> True if function should write, false if it should read.
<br/>
<i>b2_msg</i> Pointer that gets the bytes to skip in file before msg.
<br/>
<i>b2_pds</i> Pointer that gets bytes to skip in message before pds.
<br/>
<i>b2_gds</i> Pointer that gets bytes to skip in message before gds (0 if no gds).
<br/>
<i>b2_bms</i> Pointer that gets bytes to skip in message before bms (0 if no bms).
<br/>
<i>b2_bds</i> Pointer that gets bytes to skip in message before bds.
<br/>
<i>msglen</i> Pointer that gets bytes total in the message.
<br/>
<i>version</i> Pointer that gets grib version number (always 1 for this function).
<br/>
<i>pds_val</i> Pointer that gets an arry of 27 bytes of the product definition section (pds).
<br/>
<i>gds_val</i> Pointer that gets an arry of 41 bytes of the gds.
<br/>
<i>bms_val</i> Pointer that gets an arry of 5 bytes of the bms.
<br/>
<i>bds_val</i> Pointer that gets an arry of 10 bytes, bytes 41-100 of the bds.
<br/>
<i>pds_val2</i> Pointer that gets an arry of 59 bytes 41-100 of the pds. Ignored if null.
<br/>
<i>pds_val3</i> Pointer that gets an arry of 11 bytes 29-40 of the pds. Ignored if null.
<br/>
<i>gds_val2</i> Pointer that gets an arry of 135 bytes 43-178 of the gds. Ignored if null.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_EFILE</b> File I/O error.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 9/11/23</p>
<p>Definition at line <b>238</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>G2C_INDEX1_BDS_VAL_LEN</b>, <b>G2C_INDEX1_BMS_VAL_LEN</b>, <b>G2C_INDEX1_GDS_VAL_LEN</b>, <b>G2C_INDEX1_PDS_VAL_LEN</b>, and <b>G2C_NOERROR</b>.</p>
<p>Referenced by <b>g2c_open_index1()</b>.</p> <h3>int g2c_start_index_record (FILE * f, int rw_flag, int * reclen, int * msg, int * local, int * gds, int * pds, int * drs, int * bms, int * data, size_t * msglen, unsigned char * version, unsigned char * discipline, short * fieldnum)</h3>
<p>Read or write the start of a version 2 index record.</p>
<p><b>Parameters</b></p>
<p><i>f</i> FILE * to open index file.
<br/>
<i>rw_flag</i> True if function should write, false if it should read.
<br/>
<i>reclen</i> Pointer to reclen.
<br/>
<i>msg</i> Pointer to msg.
<br/>
<i>local</i> Pointer to local.
<br/>
<i>gds</i> Pointer to gds.
<br/>
<i>pds</i> Pointer to pds.
<br/>
<i>drs</i> Pointer to drs.
<br/>
<i>bms</i> Pointer to bms.
<br/>
<i>data</i> Pointer to data.
<br/>
<i>msglen</i> Pointer to msglen.
<br/>
<i>version</i> Pointer to version.
<br/>
<i>discipline</i> Pointer to discipline.
<br/>
<i>fieldnum</i> Pointer to fieldnum, 0- based. (It is 1-based in the index file.)</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_EFILE</b> File I/O error.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 10/26/22</p>
<p>Definition at line <b>70</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>g2c_file_io_short()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ulonglong()</b>, <b>G2C_NOERROR</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, and <b>g2c_write_index()</b>.</p> <h3>int g2c_start_index_record_lf (FILE * f, int rw_flag, int * reclen, size_t * msg, size_t * local, size_t * gds, size_t * pds, size_t * drs, size_t * bms, size_t * data, size_t * msglen, unsigned char * version, unsigned char * discipline, short * fieldnum)</h3>
<p>Read or write the start of a version 2 index record.</p>
<p><b>Parameters</b></p>
<p><i>f</i> FILE pointer to open index file.
<br/>
<i>rw_flag</i> True if function should write, false if it should read.
<br/>
<i>reclen</i> Pointer to reclen, the length of the index record in bytes.
<br/>
<i>msg</i> Pointer to bytes to skip in file to reach msg.
<br/>
<i>local</i> Pointer to bytes to skip in message to reach local.
<br/>
<i>gds</i> Pointer to bytes to skip in message to reach gds.
<br/>
<i>pds</i> Pointer to bytes to skip in message to reach pds.
<br/>
<i>drs</i> Pointer to bytes to skip in message to reach drs.
<br/>
<i>bms</i> Pointer to bytes to skip in message to reach bms.
<br/>
<i>data</i> Pointer to bytes to skip in message to reach data.
<br/>
<i>msglen</i> Pointer to msglen.
<br/>
<i>version</i> Pointer to version.
<br/>
<i>discipline</i> Pointer to discipline.
<br/>
<i>fieldnum</i> Pointer to fieldnum, 0- based. (It is 1-based in the index file.)</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_EFILE</b> File I/O error.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 10/26/22</p>
<p>Definition at line <b>151</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>g2c_file_io_short()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ulonglong()</b>, <b>G2C_NOERROR</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, and <b>g2c_write_index()</b>.</p> <h3>int g2c_write_index (int g2cid, int mode, const char * index_file)</h3>
<p>Create an index file from a GRIB2 file, just like those created by the grb2index utility. The index file starts with two header records:</p>
<dl> 
<dt>1.</dt> 
<dd>81-byte header with 'gb2ix1' in columns 42-47.</dd> 
<dt>2.</dt> 
<dd>81-byte header with number of bytes to skip before index records, total length in bytes of the index records, number of index records, and grib file basename written in format ('ix1form:',3i10,2x,a40).</dd>
</dl>
<p>Each following index record corresponds to a grib message and has the internal format:</p>
<ul> <li>byte 001 - 004 length of index record</li> <li>byte 005 - 008 bytes to skip in data file before grib message</li> <li>byte 009 - 012 bytes to skip in message before lus (local use) (0, if none).</li> <li>byte 013 - 016 bytes to skip in message before gds</li> <li>byte 017 - 020 bytes to skip in message before pds</li> <li>byte 021 - 024 bytes to skip in message before drs</li> <li>byte 025 - 028 bytes to skip in message before bms</li> <li>byte 029 - 032 bytes to skip in message before data section</li> <li>byte 033 - 040 bytes total in the message</li> <li>byte 041 - 041 grib version number (currently 2)</li> <li>byte 042 - 042 message discipline</li> <li>byte 043 - 044 field number within grib2 message (1-based)</li> <li>byte 045 - ii identification section (ids)</li> <li>byte ii+1- jj grid definition section (gds)</li> <li>byte jj+1- kk product definition section (pds)</li> <li>byte kk+1- ll the data representation section (drs)</li> <li>byte ll+1-ll+6 first 6 bytes of the bit map section (bms)</li>
</ul>
<p><b>Parameters</b></p>
<p><i>g2cid</i> File it for an open GRIB2 file, as returned by <b>g2c_open()</b>.
<br/>
<i>mode</i> Mode flags. Set <b>G2C_NOCLOBBER</b> to avoid overwriting and existing file.
<br/>
<i>index_file</i> The name that will be given to the index file. An existing file will be overwritten.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/12/22</p>
<p>Definition at line <b>431</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>g2c_message_info::bytes_in_msg</b>, <b>g2c_message_info::bytes_to_local</b>, <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_section_info::bytes_to_sec</b>, <b>g2c_message_info::discipline</b>, <b>g2c_file_info::f</b>, <b>g2c_message_info::file</b>, <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>g2c_file</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>G2C_FILE_WRITE</b>, <b>g2c_get_prod_sections()</b>, <b>G2C_INDEX_BASENAME_LEN</b>, <b>G2C_INDEX_BITMAP_BYTES</b>, <b>G2C_INDEX_FIXED_LEN</b>, <b>G2C_INDEX_FIXED_LEN_2</b>, <b>G2C_INDEX_HEADER_LEN</b>, <b>G2C_LARGE_FILE_INDEX</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOCLOBBER</b>, <b>G2C_NOERROR</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>g2c_message_info::next</b>, <b>g2c_message_info::num_fields</b>, <b>ONE_BYTE</b>, <b>g2c_message_info::sec1_len</b>, and <b>g2c_section_info::sec_len</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>int read_hdr_rec1 (FILE * f, int * ip, int * jp, int * kp, char * date_str, char * time_str) [static]</h3>
<p>Read the header record apparently named after Steve Lord. This function reads the first of two 81-byte header records of an index file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Pointer to open FILE.
<br/>
<i>ip</i> Pointer that gets i value. Ignored if NULL.
<br/>
<i>jp</i> Pointer that gets j value. Ignored if NULL.
<br/>
<i>kp</i> Pointer that gets k value. Ignored if NULL.
<br/>
<i>date_str</i> Pointer to char array of size <b>G2C_INDEX_DATE_STR_LEN</b> + 1 which will get the date string from the header. Ignored if NULL.
<br/>
<i>time_str</i> Pointer to char array of size <b>G2C_INDEX_TIME_STR_LEN</b> + 1 which will get the time string from the header. Ignored if NULL.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Edward Hartnett</p>
<p><b>Date</b></p>
<p>9/10/23</p>
<p>Definition at line <b>684</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>G2C_EFILE</b>, <b>G2C_INDEX_DATE_STR_LEN</b>, <b>G2C_INDEX_HEADER_LEN</b>, <b>G2C_INDEX_STR1_LEN</b>, <b>G2C_INDEX_TIME_STR_LEN</b>, <b>G2C_NOERROR</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_open_index1()</b>.</p> <h3>int read_hdr_rec2 (FILE * f, int * skipp, int * total_lenp, int * num_recp, char * basename, int * index_version) [static]</h3>
<p>Read the second header record of an index file. This function reads the second of two 81-byte header records of an index file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Pointer to open FILE.
<br/>
<i>skipp</i> Pointer that gets number of bytes to skip before index records. Ignored if NULL.
<br/>
<i>total_lenp</i> Pointer that gets number of bytes in each index record. Ignored if NULL.
<br/>
<i>num_recp</i> Pointer that gets number of index records in the file. Ignored if NULL.
<br/>
<i>basename</i> Pointer to char array of size <b>G2C_INDEX_BASENAME_LEN</b> + 1 which will get the basename string from the second header record. Ignored if NULL.
<br/>
<i>index_version</i> The version of the index, 1 for legacy, 2 to allow for &gt; 2 GB GRIB2 files.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Edward Hartnett</p>
<p><b>Date</b></p>
<p>9/10/23</p>
<p>Definition at line <b>753</b> of file <b>g2cindex.c</b>.</p>
<p>References <b>G2C_EFILE</b>, <b>G2C_INDEX_BASENAME_LEN</b>, <b>G2C_INDEX_HEADER_LEN</b>, and <b>G2C_NOERROR</b>.</p>
<p>Referenced by <b>g2c_open_index1()</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_FILE_INFO_T</b> g2c_file[<b>G2C_MAX_FILES</b>+1] [extern]</h3>
<p>Global file information.</p>
<p>Definition at line <b>10</b> of file <b>g2cfile.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
