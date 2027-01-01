---
title: "g2c_rw_section4_metadata(3)"
name: "g2c_rw_section4_metadata"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_rw_section4_metadata/"
description: "g2cfile.c – File functions for the g2c library."
---

<p>g2cfile.c – File functions for the g2c library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Macros</h3><pre><code>#define BYTES_TO_DISCIPLINE 6
Number of bytes to discipline field in GRIB2 message. #define G2C_SEEKMSG_BUFSIZE 4092
Size of buffer used in g2c_seekmsg(). #define MIN(a, b)
Find a minimum. #define READ_BUF_SIZE 4092
Default size of read-buffer.</code></pre><h3>Functions</h3><p>int add_msg (G2C_FILE_INFO_T *file, int msg_num, size_t bytes_to_msg, size_t bytes_in_msg, int read_file, G2C_MESSAGE_INFO_T **msg) Add new message to linked list. int add_section (FILE *f, G2C_MESSAGE_INFO_T *msg, int sec_id, unsigned int sec_len, size_t bytes_to_sec, unsigned char sec_num) Add metadata about a new section 3, 4, 5, 6, or 7. static int determine_dims (G2C_SECTION_INFO_T *sec) Determine the dimension information from the section 3 metadata. static int find_available_g2cid (int *g2cid) Find a g2cid to use for a newly opened or created file. static int free_metadata (int g2cid) Free resources holding the file metadata. int g2c_add_file (const char *path, int mode, int *g2cid) Open a GRIB2 file and add it to the list of open files. int g2c_close (int g2cid) Close a GRIB2 file, freeing resources. int g2c_find_msg2 (int g2cid, size_t skip_bytes, size_t max_bytes, size_t *bytes_to_msg, size_t *bytes_in_msg) Search a file for the next GRIB1 or GRIB2 message. int g2c_get_msg (int g2cid, size_t skip_bytes, size_t max_bytes, size_t *bytes_to_msg, size_t *bytes_in_msg, unsigned char **cbuf) Search a file for the next GRIB1 or GRIB2 message, and read it, allocating space in memory to hold the message. int g2c_open (const char *path, int mode, int *g2cid) Open an existing GRIB2 file. int g2c_rw_section1_metadata (FILE *f, int rw_flag, G2C_MESSAGE_INFO_T *msg) Read Section 1. int g2c_rw_section3_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read the metadata from section 3 (Grid Definition Section) of a GRIB2 message. int g2c_rw_section4_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read or write the metadata from section 4 (Product Definition Section) of a GRIB2 message. int g2c_rw_section5_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read or write the metadata from section 5 (Data Representation Section) of a GRIB2 message. int g2c_rw_section6_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read or write the metadata from section 6 (Data Representation Section) of a GRIB2 message. int g2c_seekmsg (int g2cid, size_t skip, size_t *offset, size_t *msglen) Search a file for the next GRIB2 Message. MUTEX (m) Define mutex for thread-safety. static int read_metadata (int g2cid) Read metadata from a GRIB2 file being opened with g2c_open(). static int read_msg_metadata (G2C_MESSAGE_INFO_T *msg) Read the file to get metadata about a message.</p><h3>Variables</h3><p>G2C_FILE_INFO_T g2c_file [G2C_MAX_FILES+1] Global file information. int g2c_next_g2cid = 1 Next g2cid file ID - used when opening or creating a file.</p><h2>Detailed Description</h2>
<p>File functions for the g2c library.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 16, 2022</p>
<p>Definition in file <b>g2cfile.c</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define BYTES_TO_DISCIPLINE 6</h3>
<p>Number of bytes to discipline field in GRIB2 message.</p>
<p>Definition at line <b>22</b> of file <b>g2cfile.c</b>.</p>
<p>Referenced by <b>read_msg_metadata()</b>.</p> <h3>#define G2C_SEEKMSG_BUFSIZE 4092</h3>
<p>Size of buffer used in <b>g2c_seekmsg()</b>.</p>
<p>Definition at line <b>27</b> of file <b>g2cfile.c</b>.</p>
<p>Referenced by <b>g2c_seekmsg()</b>.</p> <h3>#define MIN( a, b)</h3>
<p><b>Value:</b></p>
<pre>((a) &lt; (b) ? (a) : (b))</pre>

<p>Find a minimum.</p>
<p>Definition at line <b>16</b> of file <b>g2cfile.c</b>.</p>
<p>Referenced by <b>g2c_find_msg2()</b>.</p> <h3>#define READ_BUF_SIZE 4092</h3>
<p>Default size of read-buffer.</p>
<p>Definition at line <b>19</b> of file <b>g2cfile.c</b>.</p>
<p>Referenced by <b>g2c_find_msg2()</b>.</p> <h2>Function Documentation</h2> <h3>int add_msg (<b>G2C_FILE_INFO_T</b> * file, int msg_num, size_t bytes_to_msg, size_t bytes_in_msg, int read_file, <b>G2C_MESSAGE_INFO_T</b> ** msg)</h3>
<p>Add new message to linked list.</p>
<p><b>Parameters</b></p>
<p><i>file</i> Pointer to the <b>G2C_FILE_INFO_T</b> for this file.
<br/>
<i>msg_num</i> Number of the message in file (0-based).
<br/>
<i>bytes_to_msg</i> Number of bytes to the start of the message in the file.
<br/>
<i>bytes_in_msg</i> Length of message in bytes.
<br/>
<i>read_file</i> Set to true to cause metadata to be read from a GRIB2 data file.
<br/>
<i>msg</i> Pointer to a pointer that will get the location of the newly created <b>G2C_MESSAGE_INFO_T</b> object. Ignored if NULL.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> - No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 12, 2022</p>
<p>Definition at line <b>1017</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>g2c_message_info::bytes_in_msg</b>, <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_message_info::file</b>, <b>G2C_ENOMEM</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, <b>g2c_file_info::msg</b>, <b>g2c_message_info::msg_num</b>, <b>g2c_message_info::next</b>, <b>g2c_file_info::num_messages</b>, and <b>read_msg_metadata()</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, and <b>read_metadata()</b>.</p> <h3>int add_section (FILE * f, <b>G2C_MESSAGE_INFO_T</b> * msg, int sec_id, unsigned int sec_len, size_t bytes_to_sec, unsigned char sec_num)</h3>
<p>Add metadata about a new section 3, 4, 5, 6, or 7.</p>
<p><b>Parameters</b></p>
<p><i>f</i> FILE pointer to open GRIB2 file.
<br/>
<i>msg</i> Pointer to the <b>G2C_MESSAGE_INFO_T</b> struct.
<br/>
<i>sec_id</i> 0-based section ID.
<br/>
<i>sec_len</i> Length of section.
<br/>
<i>bytes_to_sec</i> Number of bytes from start of message to this section.
<br/>
<i>sec_num</i> Section number.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> - No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 12, 2022</p>
<p>Definition at line <b>794</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>g2c_section_info::bytes_to_sec</b>, <b>G2C_EBADSECTION</b>, <b>G2C_ENOMEM</b>, <b>G2C_FILE_READ</b>, <b>G2C_NOERROR</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_rw_section6_metadata()</b>, <b>LOG</b>, <b>g2c_section_info::msg</b>, <b>g2c_section_info::next</b>, <b>g2c_message_info::num_local</b>, <b>g2c_section_info::prev</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_id</b>, <b>g2c_section_info::sec_len</b>, and <b>g2c_section_info::sec_num</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>int determine_dims (<b>G2C_SECTION_INFO_T</b> * sec) [static]</h3>
<p>Determine the dimension information from the section 3 metadata. See (GRIB2 - SECTION 3 GRID DEFINITION SECTION)[https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_sect3.shtml].</p>

<p>For a list of grid definitions see [GRIB2 - TABLE 3.1 Grid Definition Template Number](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table3-1.shtml).</p>

<p><b>Parameters</b></p>
<p><i>sec</i> <b>G2C_SECTION3_INFO_T</b> struct.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 15, 2022</p>
<p>Definition at line <b>415</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>g2c_section3_info::dim</b>, <b>G2C_ENOMEM</b>, <b>G2C_MAX_NAME</b>, <b>G2C_NOERROR</b>, <b>g2c_section3_info::grid_def</b>, <b>LATITUDE</b>, <b>g2c_dim_info::len</b>, <b>LOG</b>, <b>LONGITUDE</b>, <b>g2c_dim_info::name</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::template</b>, and <b>g2c_dim_info::value</b>.</p>
<p>Referenced by <b>g2c_rw_section3_metadata()</b>.</p> <h3>int find_available_g2cid (int * g2cid) [static]</h3>
<p>Find a g2cid to use for a newly opened or created file.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> Pointer that gets the next available g2cid.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> - No error.</li> <li><b>G2C_EINVAL</b> - Invalid input.</li> <li><b>G2C_ETOOMANYFILES</b> - Trying to open too many files at the same time. '</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 8/18/22</p>
<p>Definition at line <b>363</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ETOOMANYFILES</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>g2c_next_g2cid</b>, and <b>G2C_NOERROR</b>.</p>
<p>Referenced by <b>g2c_add_file()</b>.</p> <h3>int free_metadata (int g2cid) [static]</h3>
<p>Free resources holding the file metadata.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> Indentifier for the file.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> - No error.</li> <li><b>G2C_EBADID</b> - Bad file ID.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 16, 2022</p>
<p>Definition at line <b>1304</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>G2C_EBADID</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_num</b>, and <b>g2c_section_info::template</b>.</p>
<p>Referenced by <b>g2c_close()</b>.</p> <h3>int g2c_add_file (const char * path, int mode, int * g2cid)</h3>
<p>Open a GRIB2 file and add it to the list of open files.</p>
<p><b>Parameters</b></p>
<p><i>path</i> Path of the file.
<br/>
<i>mode</i> Open mode flags.
<br/>
<i>g2cid</i> Pointer that gets an indentifier for the file.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> - No error.</li> <li><b>G2C_EINVAL</b> - Invalid input.</li> <li><b>G2C_ETOOMANYFILES</b> - Trying to open too many files at the same time.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 16, 2022</p>
<p>Definition at line <b>1143</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>find_available_g2cid()</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_ENAMETOOLONG</b>, <b>g2c_file</b>, <b>G2C_MAX_NAME</b>, <b>G2C_NOERROR</b>, <b>G2C_WRITE</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_open()</b>, and <b>g2c_open_index()</b>.</p> <h3>int g2c_close (int g2cid)</h3>
<p>Close a GRIB2 file, freeing resources.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> Indentifier for the file.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> - No error.</li> <li><b>G2C_EBADID</b> - Bad file ID.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 16, 2022</p>
<p>Definition at line <b>1367</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>free_metadata()</b>, <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, <b>MUTEX_LOCK</b>, and <b>MUTEX_UNLOCK</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_find_msg2 (int g2cid, size_t skip_bytes, size_t max_bytes, size_t * bytes_to_msg, size_t * bytes_in_msg)</h3>
<p>Search a file for the next GRIB1 or GRIB2 message. A grib message is identified by its indicator section, i.e. an 8-byte sequence with 'GRIB' in bytes 1-4 and a '1' or '2' in byte 8. If found, the length of the message is decoded from bytes 5-7. The search is done over a given section of the file. The search is terminated if an eof or i/o error is encountered.</p>

<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of the opened grib file, returned by <b>g2c_open()</b>.
<br/>
<i>skip_bytes</i> Number of bytes to skip before search.
<br/>
<i>max_bytes</i> Maximum number of bytes to search.
<br/>
<i>bytes_to_msg</i> Pointer that gets the number of bytes to skip before message.
<br/>
<i>bytes_in_msg</i> Pointer that gets the number of bytes in message (or 0 if no message found)</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> g2cid not found.</li> <li><b>G2C_EFILE</b> File error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-08-19</p>
<p>Definition at line <b>164</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_EMSG</b>, <b>G2C_ENOMEM</b>, <b>G2C_ERROR</b>, <b>g2c_file</b>, <b>G2C_MAGIC_HEADER_LEN</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, <b>MIN</b>, and <b>READ_BUF_SIZE</b>.</p> <h3>int g2c_get_msg (int g2cid, size_t skip_bytes, size_t max_bytes, size_t * bytes_to_msg, size_t * bytes_in_msg, unsigned char ** cbuf)</h3>
<p>Search a file for the next GRIB1 or GRIB2 message, and read it, allocating space in memory to hold the message. A grib message is identified by its indicator section, i.e. an 8-byte sequence with 'GRIB' in bytes 1-4 and a '1' or '2' in byte 8. If found, the length of the message is decoded from bytes 5-7. The search is done over a given section of the file. The search is terminated if an EOF or I/O error is encountered.</p>

<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of the opened grib file, returned by <b>g2c_open()</b>.
<br/>
<i>skip_bytes</i> The number of bytes to skip before search.
<br/>
<i>max_bytes</i> The maximum number of bytes to search. Must be at least 16.
<br/>
<i>bytes_to_msg</i> A pointer that gets the number of bytes to skip before message.
<br/>
<i>bytes_in_msg</i> A pointer that gets the number of bytes in message (or 0 if no message found)
<br/>
<i>cbuf</i> A pointer that gets allocation of memory, into which the message is copied. This memory must be freed by the caller.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> g2cid not found.</li> <li><b>G2C_EFILE</b> File error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li> <li><b>G2C_ENOMSG</b> No GRIB message found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-08-20</p>
<p>Definition at line <b>291</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOMSG</b>, <b>G2C_ERROR</b>, <b>g2c_file</b>, <b>G2C_MIN_MAX_BYTES</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, and <b>seekgb()</b>.</p> <h3>int g2c_open (const char * path, int mode, int * g2cid)</h3>
<p>Open an existing GRIB2 file. This function opens the GRIB2 file and reads its metadata.</p>

<p>GRIB2 messages in the file are assigned a message ID, starting with 0 for the first message in the file.</p>

<p>Each product within a message is assigned a product ID, starting with 0 for the first product in the message.</p>

<p>Files opened with this function should be closed with a call <b>g2c_close()</b> to release resources.</p>

<p><b>Parameters</b></p>
<p><i>path</i> Path of the file.
<br/>
<i>mode</i> Open mode flags.
<br/>
<i>g2cid</i> Pointer that gets an indentifier for the file.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> - No error.</li> <li><b>G2C_EINVAL</b> - Invalid input.</li> <li><b>G2C_ETOOMANYFILES</b> - Trying to open too many files at the same time.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 16, 2022</p>
<p>Definition at line <b>1201</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>g2c_add_file()</b>, <b>LOG</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, and <b>read_metadata()</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_rw_section1_metadata (FILE * f, int rw_flag, <b>G2C_MESSAGE_INFO_T</b> * msg)</h3>
<p>Read Section 1.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to open file.
<br/>
<i>rw_flag</i> <b>G2C_FILE_WRITE</b> if function should write, <b>G2C_FILE_READ</b> if it should read.
<br/>
<i>msg</i> Pointer to <b>G2C_MESSAGE_INFO_T</b> which will be populated with the values of section 0.</p>
<p><b>Returns</b></p>
<p>-G2C_NOERROR No error.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/16/22</p>
<p>Definition at line <b>874</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>g2c_message_info::center</b>, <b>g2c_message_info::day</b>, <b>G2C_ENOSECTION</b>, <b>g2c_file_io_short()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>G2C_NOERROR</b>, <b>G2C_SECTION1_BYTES</b>, <b>g2c_message_info::hour</b>, <b>g2c_message_info::local_version</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>g2c_message_info::minute</b>, <b>g2c_message_info::month</b>, <b>g2c_message_info::sec1_len</b>, <b>g2c_message_info::second</b>, <b>g2c_message_info::sig_ref_time</b>, <b>g2c_message_info::status</b>, <b>g2c_message_info::subcenter</b>, <b>g2c_message_info::type</b>, and <b>g2c_message_info::year</b>.</p>
<p>Referenced by <b>g2c_open_index()</b>, <b>g2c_write_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>int g2c_rw_section3_metadata (FILE * f, int rw_flag, <b>G2C_SECTION_INFO_T</b> * sec)</h3>
<p>Read the metadata from section 3 (Grid Definition Section) of a GRIB2 message. When this function is called, the file cursor is positioned just after the section number field in the section. The size of the section, and the section number, have already been read when this function is called.</p>

<p><b>Parameters</b></p>
<p><i>f</i> FILE pointer to open GRIB2 file.
<br/>
<i>rw_flag</i> <b>G2C_FILE_WRITE</b> if function should write, <b>G2C_FILE_READ</b> (0) if it should read.
<br/>
<i>sec</i> Pointer to the <b>G2C_SECTION_INFO_T</b> struct.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li> <li><b>G2C_ENOTEMPLATE</b> Can't find template.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 15, 2022</p>
<p>Definition at line <b>478</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>determine_dims()</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>g2c_file_io_template()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ushort()</b>, <b>g2c_get_grid_template()</b>, <b>G2C_MAX_GDS_TEMPLATE_MAPLEN</b>, <b>G2C_NOERROR</b>, <b>g2c_section3_info::grid_def</b>, <b>g2c_section3_info::interp_list</b>, <b>LOG</b>, <b>g2c_section3_info::num_data_points</b>, <b>g2c_section3_info::num_opt</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_num</b>, <b>g2c_section3_info::source_grid_def</b>, <b>g2c_section_info::template</b>, and <b>g2c_section_info::template_len</b>.</p>
<p>Referenced by <b>add_section()</b>, and <b>g2c_write_index()</b>.</p> <h3>int g2c_rw_section4_metadata (FILE * f, int rw_flag, <b>G2C_SECTION_INFO_T</b> * sec)</h3>
<p>Read or write the metadata from section 4 (Product Definition Section) of a GRIB2 message. When this function is called, the file cursor is positioned just after the section number field in the section. The size of the section, and the section number, have already been read/written when this function is called.</p>

<p><b>Parameters</b></p>
<p><i>f</i> FILE pointer to open GRIB2 file.
<br/>
<i>rw_flag</i> <b>G2C_FILE_WRITE</b> if function should write, <b>G2C_FILE_READ</b> if it should read.
<br/>
<i>sec</i> Pointer to the <b>G2C_SECTION_INFO_T</b> struct.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li> <li><b>G2C_ENOTEMPLATE</b> Can't find template.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 16, 2022</p>
<p>Definition at line <b>574</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>g2c_file_io_template()</b>, <b>g2c_file_io_ushort()</b>, <b>g2c_get_pds_template()</b>, <b>G2C_MAX_PDS_TEMPLATE_MAPLEN</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, <b>g2c_section_info::msg</b>, <b>g2c_section4_info::num_coord</b>, <b>g2c_message_info::num_fields</b>, <b>g2c_section4_info::prod_def</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_num</b>, <b>g2c_section_info::template</b>, and <b>g2c_section_info::template_len</b>.</p>
<p>Referenced by <b>add_section()</b>, and <b>g2c_write_index()</b>.</p> <h3>int g2c_rw_section5_metadata (FILE * f, int rw_flag, <b>G2C_SECTION_INFO_T</b> * sec)</h3>
<p>Read or write the metadata from section 5 (Data Representation Section) of a GRIB2 message. When this function is called, the file cursor is positioned just after the section number field in the section. The size of the section, and the section number, have already been read when this function is called.</p>

<p><b>Parameters</b></p>
<p><i>f</i> FILE pointer to open GRIB2 file.
<br/>
<i>rw_flag</i> <b>G2C_FILE_WRITE</b> if function should write, <b>G2C_FILE_READ</b> if it should read.
<br/>
<i>sec</i> Pointer to the <b>G2C_SECTION_INFO_T</b> struct.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li> <li><b>G2C_ENOTEMPLATE</b> Can't find template.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 16, 2022</p>
<p>Definition at line <b>663</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>g2c_section5_info::data_def</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>g2c_file_io_template()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ushort()</b>, <b>g2c_get_drs_template()</b>, <b>G2C_MAX_PDS_TEMPLATE_MAPLEN</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, <b>g2c_section5_info::num_data_points</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::template</b>, and <b>g2c_section_info::template_len</b>.</p>
<p>Referenced by <b>add_section()</b>, and <b>g2c_write_index()</b>.</p> <h3>int g2c_rw_section6_metadata (FILE * f, int rw_flag, <b>G2C_SECTION_INFO_T</b> * sec)</h3>
<p>Read or write the metadata from section 6 (Data Representation Section) of a GRIB2 message. When this function is called, the file cursor is positioned just after the section number field in the section. The size of the section, and the section number, have already been read when this function is called.</p>

<p><b>Parameters</b></p>
<p><i>f</i> FILE pointer to open GRIB2 file.
<br/>
<i>rw_flag</i> <b>G2C_FILE_WRITE</b> if function should write, <b>G2C_FILE_READ</b> if it should read.
<br/>
<i>sec</i> Pointer to the <b>G2C_SECTION_INFO_T</b> struct.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li> <li><b>G2C_ENOTEMPLATE</b> Can't find template.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 16, 2022</p>
<p>Definition at line <b>745</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>g2c_file_io_ubyte()</b>, <b>G2C_NOERROR</b>, <b>g2c_section6_info::indicator</b>, <b>LOG</b>, and <b>g2c_section_info::sec_info</b>.</p>
<p>Referenced by <b>add_section()</b>.</p> <h3>int g2c_seekmsg (int g2cid, size_t skip, size_t * offset, size_t * msglen)</h3>
<p>Search a file for the next GRIB2 Message. The search is terminated when a GRIB2 message is found, or the end of the file is reached.</p>

<p><b>Parameters</b></p>
<p><i>g2cid</i> ID of an open GRIB2 file, returned from <b>g2c_open()</b>/g2c_create().
<br/>
<i>skip</i> The number of bytes in the file to skip before starting the search.
<br/>
<i>offset</i> Pointer that gets the number of bytes to skip from the beggining of the file to where the GRIB message starts. Ignored if NULL.
<br/>
<i>msglen</i> Pointer that gets the number of bytes in message (set to 0, if no message found). Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> Bad g2cid.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-09-11</p>
<p>Definition at line <b>56</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_ENOMEM</b>, <b>g2c_file</b>, <b>G2C_MAGIC_HEADER</b>, <b>G2C_NOERROR</b>, <b>G2C_SEEKMSG_BUFSIZE</b>, <b>hton64</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>read_metadata()</b>.</p> <h3>MUTEX (m )</h3>
<p>Define mutex for thread-safety.</p> <h3>int read_metadata (int g2cid) [static]</h3>
<p>Read metadata from a GRIB2 file being opened with <b>g2c_open()</b>.</p>
<p><b>Parameters</b></p>
<p><i>g2cid</i> The indentifier for the file.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> - No error.</li> <li><b>G2C_EBADID</b> g2cid not found.</li> <li><b>G2C_EFILE</b> File error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li> <li><b>G2C_ENOMSG</b> No GRIB message found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 22, 2022</p>
<p>Definition at line <b>1079</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>add_msg()</b>, <b>G2C_EBADID</b>, <b>G2C_ENOMSG</b>, <b>g2c_file</b>, <b>g2c_log_file()</b>, <b>G2C_NOERROR</b>, <b>g2c_seekmsg()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_open()</b>.</p> <h3>int read_msg_metadata (<b>G2C_MESSAGE_INFO_T</b> * msg) [static]</h3>
<p>Read the file to get metadata about a message.</p>
<p><b>Parameters</b></p>
<p><i>msg</i> Pointer to the <b>G2C_MESSAGE_INFO_T</b> struct for this message.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> - No error.</dd>
</dl> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 12, 2022</p>
<p>Definition at line <b>937</b> of file <b>g2cfile.c</b>.</p>
<p>References <b>add_section()</b>, <b>BYTES_TO_DISCIPLINE</b>, <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_message_info::discipline</b>, <b>g2c_file_info::f</b>, <b>g2c_message_info::file</b>, <b>FOUR_BYTES</b>, <b>G2C_EBADSECTION</b>, <b>G2C_EFILE</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>G2C_FILE_READ</b>, <b>G2C_NOERROR</b>, <b>g2c_rw_section1_metadata()</b>, <b>G2C_SECTION0_BYTES</b>, <b>LOG</b>, <b>ONE_BYTE</b>, and <b>g2c_message_info::sec1_len</b>.</p>
<p>Referenced by <b>add_msg()</b>.</p> <h2>Variable Documentation</h2> <h3><b>G2C_FILE_INFO_T</b> g2c_file[<b>G2C_MAX_FILES</b>+1]</h3>
<p>Global file information.</p>
<p>Definition at line <b>10</b> of file <b>g2cfile.c</b>.</p>
<p>Referenced by <b>find_available_g2cid()</b>, <b>free_metadata()</b>, <b>g2c_add_file()</b>, <b>g2c_close()</b>, <b>g2c_compare()</b>, <b>g2c_degrib2()</b>, <b>g2c_find_msg2()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_prod()</b>, <b>g2c_inq()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_log_file()</b>, <b>g2c_open_index()</b>, <b>g2c_seekmsg()</b>, <b>g2c_write_index()</b>, and <b>read_metadata()</b>.</p> <h3>int g2c_next_g2cid = 1</h3>
<p>Next g2cid file ID - used when opening or creating a file.</p>
<p>Definition at line <b>13</b> of file <b>g2cfile.c</b>.</p>
<p>Referenced by <b>find_available_g2cid()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
