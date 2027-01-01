---
title: "G2C_JASPER_JPEG_FORMAT_NAME(3)"
name: "g2c_jasper_jpeg_format_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_jasper_jpeg_format_name/"
description: "grib2_int.h – Header file with internal function prototypes NCEPLIBS-g2c library."
---

<p>grib2_int.h – Header file with internal function prototypes NCEPLIBS-g2c library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
#include &lt;ctype.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;errno.h&gt;
#include &lt;arpa/inet.h&gt;
#include 'grib2.h'</code></pre><h3>Data Structures</h3><p>struct g2c_code_table A GRIB2 code table. struct g2c_dim_info Keep information about dimensions defined in section 3. struct g2c_entry An entry in a GRIB2 code table. struct g2c_file_info This is the information about each open file. struct g2c_message_info This is the information about each message. struct g2c_param An entry in the table of NOAA abbreviations for GRIB parameters. struct g2c_section3_info Information about Section 3 GRID DEFINITION SECTION. struct g2c_section4_info Information about Section 4 PRODUCT DEFINITION SECTION. struct g2c_section5_info Information about Section 5 DATA REPRESENTATION SECTION. struct g2c_section6_info Information about Section 6 BIT-MAP SECTION. struct g2c_section_info Information about a section 3 through 7 in a GRIB2 message. struct gtemplate Struct for GRIB template, returned by getgridtemplate().</p><h3>Macros</h3><pre><code>#define ALOG2 (0.69314718)
ln(2.0) #define BYTE 8
Number of bits in a byte. #define EIGHT_BYTES 8
Eight bytes. #define EXTERN_MUTEX(m)
Pthreads not enabled, so do nothing. #define FOUR_BYTES 4
Four bytes. #define G2C_FILE_READ 0
Read. #define G2C_FILE_WRITE 1
Write. #define G2C_INDEX1_BDS_VAL_LEN 10
Length of the binary data section (bds) in index file. #define G2C_INDEX1_BMS_VAL_LEN 5
Length of the bitmap section (bms) in index file. #define G2C_INDEX1_GDS_VAL2_LEN 27
Length of the gds in index file. #define G2C_INDEX1_GDS_VAL_LEN 41
Length of the grid definition section (gds) in index file. #define G2C_INDEX1_PDS_VAL2_LEN 27
Length of the pds 2 section in the index file. #define G2C_INDEX1_PDS_VAL3_LEN 27
Length of the pds 3 section in the index file. #define G2C_INDEX1_PDS_VAL_LEN 27
Length of the product definition section (pds) in index file. #define G2C_JASPER_JPEG_FORMAT_NAME 'jpc'
Name of JPEG codec in Jasper. #define G2C_MAGIC_HEADER 'GRIB'
GRIB magic header string. #define G2C_MAGIC_HEADER_LEN 8
Full length of magic header string (includes GRIB version byte). #define G2C_MAX_MESSAGES 1024
Maximum number of messages in a file. #define G2C_MIN_MAX_BYTES 16
Minimum acceptable value for max_bytes parameter of g2c_get_msg(). #define hton64(x)
Byte swap 64-bit ints. #define LATITUDE 'Latitude'
Latitude. #define LOG(e)
Ignore logging to stdout. #define LONGITUDE 'Longitude'
Longitude. #define MUTEX(m)
Pthreads not enabled, so do nothing. #define MUTEX_LOCK(m)
Pthreads not enabled, so do nothing. #define MUTEX_UNLOCK(m)
Pthreads not enabled, so do nothing. #define ntoh64(x)
Byte swap 64-bit ints. #define ONE_BYTE 1
One byte. #define TWO_BYTES 2
Two bytes. #define WORD 32
Number of bits in four bytes.</code></pre><h3>Typedefs</h3><pre><code>typedef struct g2c_entry G2C_CODE_ENTRY_T
An entry in a GRIB2 code table. typedef struct g2c_code_table G2C_CODE_TABLE_T
A GRIB2 code table. typedef struct g2c_dim_info G2C_DIM_INFO_T
Keep information about dimensions defined in section 3. typedef struct g2c_file_info G2C_FILE_INFO_T
This is the information about each open file. typedef struct g2c_message_info G2C_MESSAGE_INFO_T
This is the information about each message. typedef struct g2c_param G2C_PARAM_T
An entry in the table of NOAA abbreviations for GRIB parameters. typedef struct g2c_section3_info G2C_SECTION3_INFO_T
Information about Section 3 GRID DEFINITION SECTION. typedef struct g2c_section4_info G2C_SECTION4_INFO_T
Information about Section 4 PRODUCT DEFINITION SECTION. typedef struct g2c_section5_info G2C_SECTION5_INFO_T
Information about Section 5 DATA REPRESENTATION SECTION. typedef struct g2c_section6_info G2C_SECTION6_INFO_T
Information about Section 6 BIT-MAP SECTION. typedef struct g2c_section_info G2C_SECTION_INFO_T
Information about a section 3 through 7 in a GRIB2 message. typedef struct gtemplate gtemplate
Struct for GRIB template.</code></pre><h3>Functions</h3><p>int add_msg (G2C_FILE_INFO_T *file, int msg_num, size_t bytes_to_msg, size_t bytes_in_msg, int read_file, G2C_MESSAGE_INFO_T **msg) Add new message to linked list. int add_section (FILE *f, G2C_MESSAGE_INFO_T *msg, int sec_id, unsigned int sec_len, size_t bytes_to_sec, unsigned char sec_num) Add metadata about a new section 3, 4, 5, 6, or 7. void aecpack (float *fld, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) This function packs up a float array into a AEC code stream. g2int aecunpack (unsigned char *cpack, g2int len, g2int *idrstmpl, g2int ndpts, float *fld) Unpack AEC compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.42. void cmplxpack (float *fld, g2int ndpts, g2int idrsnum, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack up a data field using a complex packing algorithm. void compack (float *fld, g2int ndpts, g2int idrsnum, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack a data field using a complex packing algorithm. int comunpack (unsigned char *cpack, g2int lensec, g2int idrsnum, g2int *idrstmpl, g2int ndpts, float *fld) Unpack a data field that was packed using a complex packing algorithm, using info from the GRIB2 Data Representation Template 5.2 or Template 5.3. int dec_aec (unsigned char *cpack, g2int len, g2int nbits, g2int flags, g2int block_size, g2int rsi, unsigned char *cfld, g2int cfldlen) Decode an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book. int dec_jpeg2000 (char *injpc, g2int bufsize, g2int *outfld) Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. int dec_png (unsigned char *pngbuf, g2int *width, g2int *height, unsigned char *cout) Decode PNG. int enc_aec (unsigned char *data, g2int ctemplen, g2int nbits, g2int flags, g2int block_size, g2int rsi, unsigned char *aecbuf, g2int *aecbuflen) Encode data into an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book. int enc_jpeg2000 (unsigned char *cin, g2int width, g2int height, g2int nbits, g2int ltype, g2int ratio, g2int retry, char *outjpc, g2int jpclen) Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. int enc_png (unsigned char *data, g2int width, g2int height, g2int nbits, unsigned char *pngbuf) Encode PNG. gtemplate * extdrstemplate (g2int number, g2int *list) This subroutine generates the remaining octet map for a given Data Representation Template, if required. gtemplate * extgridtemplate (g2int number, g2int *list) This subroutine generates the remaining octet map for a given Grid Definition Template, if required. gtemplate * extpdstemplate (g2int number, g2int *list) This subroutine generates the remaining octet map for a given Product Definition Template, if required. int g2c_add_file (const char *path, int mode, int *g2cid) Open a GRIB2 file and add it to the list of open files. int g2c_check_msg (unsigned char *cgrib, g2int *lencurr, int verbose, int from) Check for 'GRIB' at the beginning of a GRIB message, and check to see if the message is already terminated with '7777'. int g2c_file_io (FILE *f, int write, int g2ctype, void *var) Read or write a big-endian integer type to an open file, with conversion between native and big-endian format. int g2c_file_io_byte (FILE *f, int write, char *var) Read or write a big-endian signed byte to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_int (FILE *f, int write, int *var) Read or write a big-endian 4-byte signed int to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_longlong (FILE *f, int write, long long *var) Read or write a big-endian signed long long to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_short (FILE *f, int write, short *var) Read or write a big-endian signed short to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_template (FILE *f, int rw_flag, int map, long long int *template_value) Read or write a big-endian 4-byte int or unsigned int from or to an open file, with conversion between native and big-endian format, and handling of GRIB negative numbers. int g2c_file_io_ubyte (FILE *f, int write, unsigned char *var) Read or write a big-endian unsigned byte to an open GRIB2 file, with conversion between native and big-endian format. int g2c_file_io_uint (FILE *f, int write, unsigned int *var) Read or write a big-endian 4-byte unsigned int to an open GRIB2 file, with conversion between native and big-endian format. int g2c_file_io_ulonglong (FILE *f, int write, unsigned long long *var) Read or write a big-endian unsigned long long to an open GRIB2 file, with conversion between native and big-endian format. int g2c_file_io_ushort (FILE *f, int write, unsigned short *var) Read or write a big-endian unsigned short to an open GRIB2 file, with conversion between native and big-endian format. int g2c_get_datetime (int ipdtn, long long int *ipdtmpl, short year, unsigned char month, unsigned char day, unsigned char hour, unsigned char minute, unsigned char second, char *tabbrev) Convert date and time from GRIB2 info to string output. int g2c_get_level_desc (int ipdtn, long long int *ipdtmpl, char *level_desc) Determine the string that describes the level information, given the GRIB2 Product Definition Template information. int g2c_log_section1 (G2C_MESSAGE_INFO_T *msg) Log section 0 information. int g2c_rw_section1_metadata (FILE *f, int rw_flag, G2C_MESSAGE_INFO_T *msg) Read Section 1. int g2c_rw_section3_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read the metadata from section 3 (Grid Definition Section) of a GRIB2 message. int g2c_rw_section4_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read or write the metadata from section 4 (Product Definition Section) of a GRIB2 message. int g2c_rw_section5_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read or write the metadata from section 5 (Data Representation Section) of a GRIB2 message. int g2c_rw_section6_metadata (FILE *f, int rw_flag, G2C_SECTION_INFO_T *sec) Read or write the metadata from section 6 (Data Representation Section) of a GRIB2 message. void gbit (unsigned char *in, g2int *iout, g2int iskip, g2int nbits) Get arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. void gbits (unsigned char *in, g2int *iout, g2int iskip, g2int nbits, g2int nskip, g2int n) Unpack arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. g2int getdim (unsigned char *csec3, g2int *width, g2int *height, g2int *iscan) Return the dimensions and scanning mode of a grid definition. gtemplate * getdrstemplate (g2int number) This subroutine returns DRS template information for a specified Data Representation Template. gtemplate * getgridtemplate (g2int number) This subroutine returns grid template information for a specified Grid Definition Template for [Section 3 - the Grid Definition Section (GDS)](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_sect3.shtml). gtemplate * getpdstemplate (g2int number) This subroutine returns PDS template information for a specified Product Definition Template. g2int getpoly (unsigned char *csec3, g2int *jj, g2int *kk, g2int *mm) This subroutine returns the J, K, and M pentagonal resolution parameters specified in a GRIB Grid Definition Section (GDS) used spherical harmonic coefficients using GDT 5.50 through 5.53. double int_power (double x, g2int y) Function similar to C pow() power function. void jpcpack (float *fld, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) This function packs up a float array into a JPEG2000 code stream. g2int jpcunpack (unsigned char *cpack, g2int len, g2int *idrstmpl, g2int ndpts, float *fld) Unpack JPEG2000 compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. void misspack (float *fld, g2int ndpts, g2int idrsnum, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack a data field using a complex packing algorithm. void mkieee (float *a, g2int *rieee, g2int num) Store a list of real values in 32-bit IEEE floating point format. int pack_gp (g2int *kfildo, g2int *ic, g2int *nxy, g2int *is523, g2int *minpk, g2int *inc, g2int *missp, g2int *misss, g2int *jmin, g2int *jmax, g2int *lbit, g2int *nov, g2int *ndg, g2int *lx, g2int *ibit, g2int *jbit, g2int *kbit, g2int *novref, g2int *lbitref, g2int *ier) Determines groups of variable size, but at least of size minpk, the associated max (jmax( )) and min (jmin( )), the number of bits necessary to hold the values in each group (lbit( )), the number of values in each group (nov( )), the number of bits necessary to pack the jmin( ) values (ibit), the number of bits necessary to pack the lbit( ) values (jbit), and the number of bits necessary to pack the nov( ) values (kbit). void pngpack (float *fld, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) This subroutine packs up a float data field into PNG image format. g2int pngunpack (unsigned char *cpack, g2int len, g2int *idrstmpl, g2int ndpts, float *fld) This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010. void rdieee (g2int *rieee, float *a, g2int num) Read a list of real values in 32-bit IEEE floating point format. void sbit (unsigned char *out, g2int *in, g2int iskip, g2int nbits) Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array. void sbits (unsigned char *out, g2int *in, g2int iskip, g2int nbits, g2int nskip, g2int n) Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array. void simpack (float *fld, g2int ndpts, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Packs a data field using the simple packing algorithm. g2int simunpack (unsigned char *cpack, g2int *idrstmpl, g2int ndpts, float *fld) Unpack a data field that was packed using a simple packing algorithm, using info from the GRIB2 Data Representation Template 5.0. void specpack (float *fld, g2int ndpts, g2int JJ, g2int KK, g2int MM, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack a spectral data field using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 Data Representation Template 5.51. g2int specunpack (unsigned char *cpack, g2int *idrstmpl, g2int ndpts, g2int JJ, g2int KK, g2int MM, float *fld) Unpack a spectral data field that was packed using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 documention, using info from the GRIB2 Data Representation Template 5.51.</p><h2>Detailed Description</h2>
<p>Header file with internal function prototypes NCEPLIBS-g2c library.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2021-11-08</p>
<p>Definition in file <b>grib2_int.h</b>.</p>  <h2>struct g2c_code_table</h2>
<p>A GRIB2 code table.</p>
<p>Definition at line <b>256</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p><b>G2C_CODE_ENTRY_T</b> * <i>entry</i>
</p><p>struct <b>g2c_code_table</b> * <i>next</i> <br/>
</p>
<p>char <i>title[</i><b>G2C_MAX_GRIB_TITLE_LEN</b><i>+1]</i><b></b> <br/>
</p> <h2>struct g2c_dim_info</h2>
<p>Keep information about dimensions defined in section 3.</p>
<p>Definition at line <b>185</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>int <i>dimid</i> Dimension ID.
</p><p>size_t <i>len</i> Length of dimension. <br/>
</p>
<p>char <i>name[</i><b>G2C_MAX_NAME</b><i>+1]</i><b> Name of dimension.</b> <br/>
</p>
<p>float * <i>value</i> Array of dimension values. <br/>
</p> <h2>struct g2c_entry</h2>
<p>An entry in a GRIB2 code table.</p>
<p>Definition at line <b>247</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>char <i>code[</i><b>G2C_MAX_GRIB_CODE_LEN</b><i>+1]</i><b></b>
</p><p>char <i>desc[</i><b>G2C_MAX_GRIB_DESC_LEN</b><i>+1]</i><b></b> <br/>
</p>
<p>struct <b>g2c_entry</b> * <i>next</i> <br/>
</p>
<p>char <i>status[</i><b>G2C_MAX_GRIB_STATUS_LEN</b><i>+1]</i><b></b> <br/>
</p> <h2>struct g2c_file_info</h2>
<p>This is the information about each open file.</p>
<p>Definition at line <b>237</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>FILE * <i>f</i> FILE pointer to open file.
</p><p>int <i>g2cid</i> ID of the file. <br/>
</p>
<p><b>G2C_MESSAGE_INFO_T</b> * <i>msg</i> Information about each message in the file. <br/>
</p>
<p>size_t <i>num_messages</i> Number of messages in the file. <br/>
</p>
<p>char <i>path[</i><b>G2C_MAX_NAME</b><i>+1]</i><b> Path of the file.</b> <br/>
</p> <h2>struct g2c_message_info</h2>
<p>This is the information about each message.</p>
<p>Definition at line <b>135</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>size_t <i>bytes_in_msg</i> Number of bytes in this message.
</p><p>size_t <i>bytes_to_bms</i> Number of bytes in the message to the bitmap section. <br/>
</p>
<p>size_t <i>bytes_to_data</i> Number of bytes in the message to the (first) data section. <br/>
</p>
<p>size_t <i>bytes_to_local</i> Number of bytes in the message before the (first) local section. <br/>
</p>
<p>size_t <i>bytes_to_msg</i> Number of bytes to skip in the file, to get to this message. <br/>
</p>
<p>short <i>center</i> Originating center. <br/>
</p>
<p>unsigned char <i>day</i> Day. <br/>
</p>
<p>unsigned char <i>discipline</i> Discipline from section 0. <br/>
</p>
<p>struct <b>g2c_file_info</b> * <i>file</i> Pointer to containing file. <br/>
</p>
<p>unsigned char <i>hour</i> Hour. <br/>
</p>
<p>unsigned char <i>local_version</i> Version number of GRIB local tables used to augment Master Tables. <br/>
</p>
<p>unsigned char <i>master_version</i> GRIB master tables version number. <br/>
</p>
<p>unsigned char <i>minute</i> Minute. <br/>
</p>
<p>unsigned char <i>month</i> Month. <br/>
</p>
<p>size_t <i>msg_num</i> Number of message in file (0-based). <br/>
</p>
<p>struct <b>g2c_message_info</b> * <i>next</i> Pointer to next in list. <br/>
</p>
<p>int <i>num_fields</i> Number of fields in the message. <br/>
</p>
<p>int <i>num_local</i> Number of local sections in the message. <br/>
</p>
<p>int <i>num_sections</i> Number of sections in the file. <br/>
</p>
<p>struct <b>g2c_section_info</b> * <i>sec</i> List of section metadata. <br/>
</p>
<p>int <i>sec1_len</i> Length of section 1. <br/>
</p>
<p>unsigned char <i>second</i> Second. <br/>
</p>
<p>int <i>section1[</i><b>G2C_SECTION1_ARRAY_LEN</b><i>]</i><b> Section 1 array.</b> <br/>
</p>
<p>int * <i>section_number</i> Array (length num_sections) of section numbers. <br/>
</p>
<p>size_t * <i>section_offset</i> Array (length num_sections) of byte offsets from start of message to section. <br/>
</p>
<p>unsigned char <i>sig_ref_time</i> Significance of reference time. <br/>
</p>
<p>unsigned char <i>status</i> Production Status of Processed data in the GRIB message. <br/>
</p>
<p>short <i>subcenter</i> Originating subcenter. <br/>
</p>
<p>unsigned char <i>type</i> Type of processed data in this GRIB message. <br/>
</p>
<p>short <i>year</i> Year. <br/>
</p> <h2>struct g2c_param</h2>
<p>An entry in the table of NOAA abbreviations for GRIB parameters.</p>
<p>Definition at line <b>264</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>char <i>abbrev[</i><b>G2C_MAX_NOAA_ABBREV_LEN</b><i>+1]</i><b> NOAA abbreviation for this parameter.</b>
</p><p>int <i>g1num</i> GRIB1 parameter number. <br/>
</p>
<p>int <i>g1ver</i> GRIB1 table version. <br/>
</p>
<p>int <i>g2cat</i> GRIB2 category number. <br/>
</p>
<p>int <i>g2disc</i> GRIB2 discipline. <br/>
</p>
<p>int <i>g2num</i> GRIB2 parameter number. <br/>
</p> <h2>struct g2c_section3_info</h2>
<p>Information about Section 3 GRID DEFINITION SECTION.</p>
<p>Definition at line <b>195</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p><b>G2C_DIM_INFO_T</b> <i>dim[2]</i> Dimension information.
</p><p>unsigned short <i>grid_def</i> Grid definition template number (= N) (See Table 3.1). <br/>
</p>
<p>unsigned char <i>interp_list</i> Interpetation of list of numbers defining number of points (See Table 3.11). <br/>
</p>
<p>unsigned int <i>num_data_points</i> Number of data points. <br/>
</p>
<p>unsigned char <i>num_opt</i> Number of octets for optional list of numbers defining number of points. <br/>
</p>
<p>int * <i>optional</i> Optional list of numbers defining number of points. <br/>
</p>
<p>unsigned char <i>source_grid_def</i> Source of grid definition (See Table 3.0). <br/>
</p> <h2>struct g2c_section4_info</h2>
<p>Information about Section 4 PRODUCT DEFINITION SECTION.</p>
<p>Definition at line <b>208</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>int <i>field_num</i>
</p><p>unsigned short <i>num_coord</i> Number of coordinate values after template. <br/>
</p>
<p>int * <i>optional</i> Optional list of numbers defining number of points. <br/>
</p>
<p>unsigned short <i>prod_def</i> Product definition template number (See Table 4.0). <br/>
</p> <h2>struct g2c_section5_info</h2>
<p>Information about Section 5 DATA REPRESENTATION SECTION.</p>
<p>Definition at line <b>218</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>unsigned short <i>data_def</i> Data representation template number (See Table 5.0).
</p><p>unsigned int <i>num_data_points</i> Number of data points where one or more values are specified in Section 7 when a bit map is present, total number of data points when a bit map is absent. <br/>
</p> <h2>struct g2c_section6_info</h2>
<p>Information about Section 6 BIT-MAP SECTION.</p>
<p>Definition at line <b>229</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>unsigned char <i>indicator</i> Bit map indicator.
<br/>
See Table 6.0.
</p> <h2>struct g2c_section_info</h2>
<p>Information about a section 3 through 7 in a GRIB2 message.</p>
<p>Definition at line <b>170</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p>size_t <i>bytes_to_sec</i> Number of bytes from start of message to this section.
</p><p><b>G2C_MESSAGE_INFO_T</b> * <i>msg</i> Pointer to contianing message. <br/>
</p>
<p>struct <b>g2c_section_info</b> * <i>next</i> Pointer to next in list. <br/>
</p>
<p>struct <b>g2c_section_info</b> * <i>prev</i> Pointer to previous in list. <br/>
</p>
<p>int <i>sec_id</i> ID of the section (0-based). <br/>
</p>
<p>void * <i>sec_info</i> Pointer to struct specific for section 3, 4, 5, 6, or 7. <br/>
</p>
<p>unsigned int <i>sec_len</i> Length of the section (in bytes). <br/>
</p>
<p>unsigned char <i>sec_num</i> Section number. <br/>
</p>
<p>long long int * <i>template</i> Grid, product, or data template. <br/>
</p>
<p>int <i>template_len</i> Number of entries in template. <br/>
</p> <h2>struct gtemplate</h2>
<p>Struct for GRIB template, returned by <b>getgridtemplate()</b>.</p>
<p>Definition at line <b>277</b> of file <b>grib2_int.h</b>.</p>
<p><b>Data Fields:</b></p>
<p><b>g2int</b> * <i>ext</i> Number of octets of each entry in the extension part of the template.
</p><p><b>g2int</b> <i>extlen</i> Number of entries in the template extension. <br/>
</p>
<p><b>g2int</b> * <i>map</i> Number of octets of each entry in the static part of the template. <br/>
</p>
<p><b>g2int</b> <i>maplen</i> Number of entries in the static part of the template. <br/>
</p>
<p><b>g2int</b> <i>needext</i> Indicates whether or not the template needs to be extended. <br/>
</p>
<p><b>g2int</b> <i>num</i> The template number. <br/>
</p>
<p><b>g2int</b> <i>type</i> The template type: 3 Grid Defintion Template. <br/> 4 Product Defintion Template. 5 Data Representation Template. <br/>
</p> <h2>Macro Definition Documentation</h2> <h3>#define ALOG2 (0.69314718)</h3>
<p>ln(2.0)</p>
<p>Definition at line <b>30</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, <b>compack()</b>, <b>jpcpack_int()</b>, <b>misspack()</b>, <b>pngpack_int()</b>, and <b>simpack()</b>.</p> <h3>#define BYTE 8</h3>
<p>Number of bits in a byte.</p>
<p>Definition at line <b>47</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>seekgb()</b>.</p> <h3>#define EIGHT_BYTES 8</h3>
<p>Eight bytes.</p>
<p>Definition at line <b>53</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>.</p> <h3>#define EXTERN_MUTEX( m)</h3>
<p>Pthreads not enabled, so do nothing.</p>
<p>Definition at line <b>113</b> of file <b>grib2_int.h</b>.</p> <h3>#define FOUR_BYTES 4</h3>
<p>Four bytes.</p>
<p>Definition at line <b>52</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, <b>g2c_file_io_template()</b>, and <b>read_msg_metadata()</b>.</p> <h3>#define G2C_FILE_READ 0</h3>
<p>Read.</p>
<p>Definition at line <b>131</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>add_section()</b>, <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, and <b>read_msg_metadata()</b>.</p> <h3>#define G2C_FILE_WRITE 1</h3>
<p>Write.</p>
<p>Definition at line <b>132</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_write_index()</b>.</p> <h3>#define G2C_INDEX1_BDS_VAL_LEN 10</h3>
<p>Length of the binary data section (bds) in index file.</p>
<p>Definition at line <b>73</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_open_index1()</b>, and <b>g2c_start_index1_record()</b>.</p> <h3>#define G2C_INDEX1_BMS_VAL_LEN 5</h3>
<p>Length of the bitmap section (bms) in index file.</p>
<p>Definition at line <b>70</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_open_index1()</b>, and <b>g2c_start_index1_record()</b>.</p> <h3>#define G2C_INDEX1_GDS_VAL2_LEN 27</h3>
<p>Length of the gds in index file.</p>
<p>Definition at line <b>82</b> of file <b>grib2_int.h</b>.</p> <h3>#define G2C_INDEX1_GDS_VAL_LEN 41</h3>
<p>Length of the grid definition section (gds) in index file.</p>
<p>Definition at line <b>67</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_open_index1()</b>, and <b>g2c_start_index1_record()</b>.</p> <h3>#define G2C_INDEX1_PDS_VAL2_LEN 27</h3>
<p>Length of the pds 2 section in the index file.</p>
<p>Definition at line <b>76</b> of file <b>grib2_int.h</b>.</p> <h3>#define G2C_INDEX1_PDS_VAL3_LEN 27</h3>
<p>Length of the pds 3 section in the index file.</p>
<p>Definition at line <b>79</b> of file <b>grib2_int.h</b>.</p> <h3>#define G2C_INDEX1_PDS_VAL_LEN 27</h3>
<p>Length of the product definition section (pds) in index file.</p>
<p>Definition at line <b>64</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_open_index1()</b>, and <b>g2c_start_index1_record()</b>.</p> <h3>#define G2C_JASPER_JPEG_FORMAT_NAME 'jpc'</h3>
<p>Name of JPEG codec in Jasper.</p>
<p>Definition at line <b>33</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>enc_jpeg2000()</b>, and <b>int_dec_jpeg2000()</b>.</p> <h3>#define G2C_MAGIC_HEADER 'GRIB'</h3>
<p>GRIB magic header string.</p>
<p>Definition at line <b>39</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_seekmsg()</b>.</p> <h3>#define G2C_MAGIC_HEADER_LEN 8</h3>
<p>Full length of magic header string (includes GRIB version byte).</p>
<p>Definition at line <b>42</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_find_msg2()</b>.</p> <h3>#define G2C_MAX_MESSAGES 1024</h3>
<p>Maximum number of messages in a file.</p>
<p>Definition at line <b>45</b> of file <b>grib2_int.h</b>.</p> <h3>#define G2C_MIN_MAX_BYTES 16</h3>
<p>Minimum acceptable value for max_bytes parameter of <b>g2c_get_msg()</b>.</p>
<p>Definition at line <b>36</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_get_msg()</b>.</p> <h3>#define hton64( x)</h3>
<p><b>Value:</b></p>
<pre>((1==htonl(1)) ? (x) : (((uint64_t)htonl((x) &amp; 0xFFFFFFFFUL)) &lt;&lt; 32) | htonl((uint32_t)((x) &gt;&gt; 32)))</pre>

<p>Byte swap 64-bit ints. This converts native-endian 8-byte ints into big-endian 8-byte ints.</p>
<p>Definition at line <b>129</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_seekmsg()</b>.</p> <h3>#define LATITUDE 'Latitude'</h3>
<p>Latitude.</p>
<p>Definition at line <b>56</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>determine_dims()</b>.</p> <h3>#define LOG( e)</h3>
<p>Ignore logging to stdout. Library was not built with LOGGING=ON.</p>
<p>Definition at line <b>428</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>add_msg()</b>, <b>add_section()</b>, <b>aecpack_int()</b>, <b>aecunpack()</b>, <b>aecunpack_int()</b>, <b>comunpack()</b>, <b>dec_aec()</b>, <b>determine_dims()</b>, <b>enc_aec()</b>, <b>enc_jpeg2000()</b>, <b>free_metadata()</b>, <b>g2_info()</b>, <b>g2c_add_file()</b>, <b>g2c_aecunpackd()</b>, <b>g2c_aecunpackf()</b>, <b>g2c_close()</b>, <b>g2c_compare()</b>, <b>g2c_degrib2()</b>, <b>g2c_find_msg2()</b>, <b>g2c_get_msg()</b>, <b>g2c_jpcunpackd()</b>, <b>g2c_jpcunpackf()</b>, <b>g2c_log_file()</b>, <b>g2c_log_section()</b>, <b>g2c_log_section1()</b>, <b>g2c_open()</b>, <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, <b>g2c_param_abbrev()</b>, <b>g2c_param_g2tog1()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_rw_section6_metadata()</b>, <b>g2c_seekmsg()</b>, <b>g2c_set_log_level()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>g2c_unpack7()</b>, <b>g2c_unpack7_int()</b>, <b>g2c_write_index()</b>, <b>int_dec_jpeg2000()</b>, <b>jpcpack_int()</b>, <b>jpcunpack()</b>, <b>jpcunpack_int()</b>, <b>pngpack_int()</b>, <b>pngunpack_int()</b>, <b>read_hdr_rec1()</b>, <b>read_metadata()</b>, <b>read_msg_metadata()</b>, <b>seekgb()</b>, <b>simpack()</b>, and <b>simunpack()</b>.</p> <h3>#define LONGITUDE 'Longitude'</h3>
<p>Longitude.</p>
<p>Definition at line <b>59</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>determine_dims()</b>.</p> <h3>#define MUTEX( m)</h3>
<p>Pthreads not enabled, so do nothing.</p>
<p>Definition at line <b>110</b> of file <b>grib2_int.h</b>.</p> <h3>#define MUTEX_LOCK( m)</h3>
<p>Pthreads not enabled, so do nothing.</p>
<p>Definition at line <b>116</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_check_msg()</b>, <b>g2c_close()</b>, <b>g2c_get_prod()</b>, <b>g2c_inq()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_open()</b>, <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, and <b>g2c_write_index()</b>.</p> <h3>#define MUTEX_UNLOCK( m)</h3>
<p>Pthreads not enabled, so do nothing.</p>
<p>Definition at line <b>119</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_check_msg()</b>, <b>g2c_close()</b>, <b>g2c_get_prod()</b>, <b>g2c_inq()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_open()</b>, <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, and <b>g2c_write_index()</b>.</p> <h3>#define ntoh64( x)</h3>
<p><b>Value:</b></p>
<pre>((1==ntohl(1)) ? (x) : (((uint64_t)ntohl((x) &amp; 0xFFFFFFFFUL)) &lt;&lt; 32) | ntohl((uint32_t)((x) &gt;&gt; 32)))</pre>

<p>Byte swap 64-bit ints. This converts big-endian 8-byte ints into native endian 8-byte ints.</p>
<p>Definition at line <b>125</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>.</p> <h3>#define ONE_BYTE 1</h3>
<p>One byte.</p>
<p>Definition at line <b>50</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, <b>g2c_file_io_template()</b>, <b>g2c_write_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>#define TWO_BYTES 2</h3>
<p>Two bytes.</p>
<p>Definition at line <b>51</b> of file <b>grib2_int.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_template()</b>.</p> <h3>#define WORD 32</h3>
<p>Number of bits in four bytes.</p>
<p>Definition at line <b>48</b> of file <b>grib2_int.h</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>g2c_entry</b> <b>G2C_CODE_ENTRY_T</b></h3>
<p>An entry in a GRIB2 code table.</p> <h3>typedef struct <b>g2c_code_table</b> <b>G2C_CODE_TABLE_T</b></h3>
<p>A GRIB2 code table.</p> <h3>typedef struct <b>g2c_dim_info</b> <b>G2C_DIM_INFO_T</b></h3>
<p>Keep information about dimensions defined in section 3.</p> <h3>typedef struct <b>g2c_file_info</b> <b>G2C_FILE_INFO_T</b></h3>
<p>This is the information about each open file.</p> <h3>typedef struct <b>g2c_message_info</b> <b>G2C_MESSAGE_INFO_T</b></h3>
<p>This is the information about each message.</p> <h3>typedef struct <b>g2c_param</b> <b>G2C_PARAM_T</b></h3>
<p>An entry in the table of NOAA abbreviations for GRIB parameters.</p> <h3>typedef struct <b>g2c_section3_info</b> <b>G2C_SECTION3_INFO_T</b></h3>
<p>Information about Section 3 GRID DEFINITION SECTION.</p> <h3>typedef struct <b>g2c_section4_info</b> <b>G2C_SECTION4_INFO_T</b></h3>
<p>Information about Section 4 PRODUCT DEFINITION SECTION.</p> <h3>typedef struct <b>g2c_section5_info</b> <b>G2C_SECTION5_INFO_T</b></h3>
<p>Information about Section 5 DATA REPRESENTATION SECTION.</p> <h3>typedef struct <b>g2c_section6_info</b> <b>G2C_SECTION6_INFO_T</b></h3>
<p>Information about Section 6 BIT-MAP SECTION.</p> <h3>typedef struct <b>g2c_section_info</b> <b>G2C_SECTION_INFO_T</b></h3>
<p>Information about a section 3 through 7 in a GRIB2 message.</p> <h3>typedef struct gtemplate gtemplate</h3>
<p>Struct for GRIB template.</p>
<p>Definition at line <b>305</b> of file <b>grib2_int.h</b>.</p> <h2>Function Documentation</h2> <h3>int add_msg (<b>G2C_FILE_INFO_T</b> * file, int msg_num, size_t bytes_to_msg, size_t bytes_in_msg, int read_file, <b>G2C_MESSAGE_INFO_T</b> ** msg)</h3>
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
<p>Referenced by <b>g2c_open_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>void aecpack (float * fld, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>This function packs up a float array into a AEC code stream. After the data are scaled, and the reference value is subtracted out, the data are passed to the AEC encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.42 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.42.</p><ul> <li>0 Reference value - ignored on input, set by aecpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by aecpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by aecpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 CCSDS compression options mask.</li> <li>6 Block size.</li> <li>7 Reference sample interval. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Author</b></p>
<p>Eric Engle (adapted from jpcpack)</p>
<p>Definition at line <b>297</b> of file <b>aecpack.c</b>.</p>
<p>References <b>aecpack_int()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3><b>g2int</b> aecunpack (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>Unpack AEC compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.42.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.42.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values as an array of float.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-10-16</p>
<p>Definition at line <b>161</b> of file <b>aecunpack.c</b>.</p>
<p>References <b>aecunpack_int()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>void cmplxpack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack up a data field using a complex packing algorithm. This function supports GRIB2 complex packing templates with or without spatial differences (i.e. DRTs 5.2 and 5.3). It also fills in GRIB2 Data Representation Template 5.2 or 5.3 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack.
<br/>
<i>ndpts</i> The number of data values in array fld
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.2 or 5.3</p><ul> <li>0 Reference value - ignored on input, set by compack routine.</li> <li>1 Binary Scale Factor</li> <li>2 Decimal Scale Factor</li> <li>6 Missing value management</li> <li>7 Primary missing value</li> <li>8 Secondary missing value</li> <li>16 Order of Spatial Differencing ( 1 or 2 )</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack. Will be set to -1 if missing value management field is not 1 or 2.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2004-08-27</p>
<p>Definition at line <b>37</b> of file <b>cmplxpack.c</b>.</p>
<p>References <b>compack()</b>, and <b>misspack()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>void compack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack a data field using a complex packing algorithm. This function supports GRIB2 complex packing templates with or without spatial differences (i.e. DRTs 5.2 and 5.3). It also fills in GRIB2 Data Representation Template 5.2 or Template 5.3 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack.
<br/>
<i>ndpts</i> The number of data values in array fld.
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.2 or 5.3.</p><ul> <li>0 Reference value - ignored on input, set my <b>compack()</b>.</li> <li>1 Binary Scale Factor</li> <li>2 Decimal Scale Factor</li> <li>6 Missing value management</li> <li>7 Primary missing value</li> <li>8 Secondary missing value</li> <li>16 Order of Spatial Differencing (1 or 2)</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-07</p>
<p>Definition at line <b>42</b> of file <b>compack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>int_power()</b>, <b>mkieee()</b>, <b>pack_gp()</b>, <b>sbit()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>cmplxpack()</b>.</p> <h3>int comunpack (unsigned char * cpack, <b>g2int</b> lensec, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>Unpack a data field that was packed using a complex packing algorithm, using info from the GRIB2 Data Representation Template 5.2 or Template 5.3. Supports GRIB2 complex packing templates with or without spatial differences (i.e. DRTs 5.2 and 5.3).</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-29 Gilbert Initial 2004-12-16 Gilbert Added test (from Arthur Taylor/MDL) verifying group widths/lengths</p>

<p><b>Parameters</b></p>
<p><i>cpack</i> pointer to the packed data field.
<br/>
<i>lensec</i> length of section 7 (used for error checking).
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> pointer to the array of values for Data Representation Template 5.2 or 5.3
<br/>
<i>ndpts</i> The number of data values to unpack
<br/>
<i>fld</i> Contains the unpacked data values. Must be allocated with at least ndpts * sizeof(float) bytes before calling this routine.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>41</b> of file <b>comunpack.c</b>.</p>
<p>References <b>gbit()</b>, <b>gbits()</b>, <b>int_power()</b>, <b>LOG</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>int dec_aec (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> nbits, <b>g2int</b> flags, <b>g2int</b> block_size, <b>g2int</b> rsi, unsigned char * cfld, <b>g2int</b> cfldlen)</h3>
<p>Decode an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> Pointer to buffer that holds the input AEC code stream.
<br/>
<i>len</i> Length (in bytes) of the buffer that holds the input AEC code stream.
<br/>
<i>nbits</i> CCSDS bits per sample.
<br/>
<i>flags</i> CCSDS compression options mask.
<br/>
<i>block_size</i> CCSDS block size.
<br/>
<i>rsi</i> CCSDS reference sample interval.
<br/>
<i>cfld</i> Pointer to output buffer from the AEC decoder.
<br/>
<i>cfldlen</i> length of output buffer.</p>
<p><b>Returns</b></p> <ul> <li>&gt;0 Length of data from AEC decoder</li> <li>0 Successful decode (AEC_OK)</li> <li>-1 AEC_CONF_ERROR</li> <li>-2 AEC_STREAM_ERROR</li> <li>-3 AEC_DATA_ERROR</li> <li>-4 AEC_MEM_ERROR</li> <li>-5 AEC_RSI_OFFSETS_ERROR</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-10-16</p>
<p>Definition at line <b>38</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>LOG</b>.</p>
<p>Referenced by <b>aecunpack_int()</b>, and <b>g2c_dec_aec()</b>.</p> <h3>int dec_jpeg2000 (char * injpc, <b>g2int</b> bufsize, <b>g2int</b> * outfld)</h3>
<p>Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<p><b>Parameters</b></p>
<p><i>injpc</i> Pointer to buffer that holds the input JPEG2000 code stream.
<br/>
<i>bufsize</i> Length (in bytes) of the buffer that holds the input JPEG2000 code stream.
<br/>
<i>outfld</i> Pointer to <b>g2int</b> array, already allocated, that gets the unpacked data.</p>
<p><b>Returns</b></p> <ul> <li>0 Successful decode</li> <li><b>G2_JASPER_DECODE</b> Error decode jpeg2000 code stream.</li> <li><b>G2_JASPER_DECODE_COLOR</b> decoded image had multiple color components. Only grayscale is expected.</li> <li><b>G2_JASPER_INIT</b> Error inializing Jasper library.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert, Ed Hartnett</p>
<p>Definition at line <b>377</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>int_dec_jpeg2000()</b>.</p>
<p>Referenced by <b>jpcunpack_int()</b>.</p> <h3>int dec_png (unsigned char * pngbuf, <b>g2int</b> * width, <b>g2int</b> * height, unsigned char * cout)</h3>
<p>Decode PNG.</p>
<p><b>Parameters</b></p>
<p><i>pngbuf</i> Pointer to PNG buffer.
<br/>
<i>width</i> Pointer to width.
<br/>
<i>height</i> Pointer to height.
<br/>
<i>cout</i> Output buffer.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p>Definition at line <b>127</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>G2C_PNG_HEIGHT_MAX</b>, <b>G2C_PNG_WIDTH_MAX</b>, and <b>user_read_data()</b>.</p>
<p>Referenced by <b>g2c_dec_png()</b>, and <b>pngunpack_int()</b>.</p> <h3>int enc_aec (unsigned char * data, <b>g2int</b> ctemplen, <b>g2int</b> nbits, <b>g2int</b> flags, <b>g2int</b> block_size, <b>g2int</b> rsi, unsigned char * aecbuf, <b>g2int</b> * aecbuflen)</h3>
<p>Encode data into an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book.</p>
<p><b>Parameters</b></p>
<p><i>data</i> Pointer to buffer that holds the input data.
<br/>
<i>ctemplen</i> Length (in bytes) of the buffer that holds the input data..
<br/>
<i>nbits</i> CCSDS bits per sample.
<br/>
<i>flags</i> CCSDS compression options mask.
<br/>
<i>block_size</i> CCSDS block size.
<br/>
<i>rsi</i> CCSDS reference sample interval.
<br/>
<i>aecbuf</i> Pointer to buffer holding the AEC encoded stream.
<br/>
<i>aecbuflen</i> Length of AEC code stream.</p>
<p><b>Returns</b></p> <ul> <li>&gt;0 Exact length of AEC encoded data.</li> <li>0 Successful decode (AEC_OK)</li> <li>-1 AEC_CONF_ERROR</li> <li>-2 AEC_STREAM_ERROR</li> <li>-3 AEC_DATA_ERROR</li> <li>-4 AEC_MEM_ERROR</li> <li>-5 AEC_RSI_OFFSETS_ERROR</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-10-16</p>
<p>Definition at line <b>108</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>LOG</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, and <b>g2c_enc_aec()</b>.</p> <h3>int enc_jpeg2000 (unsigned char * cin, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> nbits, <b>g2int</b> ltype, <b>g2int</b> ratio, <b>g2int</b> retry, char * outjpc, <b>g2int</b> jpclen)</h3>
<p>Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<dl> 
<dt>•</dt> 
<dd>### Program History Log Date Programmer Comments 2002-12-02 Gilbert Initial 2004-12-16 Gilbert Added retry argument allowing increased guard bits. 2022-04-15 Hartnett Converted to use jas_ instead of jpc_ functions.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cin</i> Packed matrix of Grayscale image values to encode.
<br/>
<i>width</i> width of image.
<br/>
<i>height</i> height of image.
<br/>
<i>nbits</i> depth (in bits) of image. i.e number of bits used to hold each data value.
<br/>
<i>ltype</i> indicator of lossless or lossy compression.</p><ul> <li>1, for lossy compression</li> <li>!= 1, for lossless compression</li>
</ul>
<p><i>ratio</i> target compression ratio. (ratio:1) Used only when ltype == 1. <br/> <i>retry</i> If 1 try increasing number of guard bits. <br/> <i>outjpc</i> Output encoded JPEG2000 code stream. <br/> <i>jpclen</i> Number of bytes allocated for the output JPEG2000 code stream in outjpc.</p> <p><b>Returns</b></p> <ul> <li>&gt; 0 = Length in bytes of encoded JPEG2000 code stream</li> <li><b>G2_JASPER_INIT</b> Error initializing jasper library.</li> <li><b>G2_JASPER_ENCODE</b> Error encode jpeg2000 code stream.</li>
</ul> <p><b>Note</b></p>
<p>Requires JasPer Software version 1.500.4 or 1.700.2 or later.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-02</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>94</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>G2_JASPER_ENCODE</b>, <b>G2_JASPER_INIT</b>, <b>G2C_JASPER_JPEG_FORMAT_NAME</b>, <b>LOG</b>, and <b>MAXOPTSSIZE</b>.</p>
<p>Referenced by <b>g2c_enc_jpeg2000()</b>, and <b>jpcpack_int()</b>.</p> <h3>int enc_png (unsigned char * data, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> nbits, unsigned char * pngbuf)</h3>
<p>Encode PNG.</p>
<p><b>Parameters</b></p>
<p><i>data</i> data.
<br/>
<i>width</i> width.
<br/>
<i>height</i> height.
<br/>
<i>nbits</i> number of bits.
<br/>
<i>pngbuf</i> PNG buffer.</p>
<p><b>Returns</b></p>
<p>PNG length, or negative number for error.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p>Definition at line <b>259</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>user_flush_data()</b>, and <b>user_write_data()</b>.</p>
<p>Referenced by <b>g2c_enc_png()</b>, and <b>pngpack_int()</b>.</p> <h3><b>gtemplate</b> * extdrstemplate (<b>g2int</b> number, <b>g2int</b> * list)</h3>
<p>This subroutine generates the remaining octet map for a given Data Representation Template, if required. Some Templates can vary depending on data values given in an earlier part of the Template, and it is necessary to know some of the earlier entry values to generate the full octet map of the Template.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Data Representation Template that is being requested.
<br/>
<i>list</i> The list of values for each entry in the the Data Representation Template.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL pointer, if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-11</p>
<p>Definition at line <b>218</b> of file <b>drstemplates.c</b>.</p>
<p>References <b>getdrsindex()</b>, and <b>getdrstemplate()</b>.</p>
<p>Referenced by <b>g2_unpack5()</b>.</p> <h3><b>gtemplate</b> * extgridtemplate (<b>g2int</b> number, <b>g2int</b> * template)</h3>
<p>This subroutine generates the remaining octet map for a given Grid Definition Template, if required. Some Templates can vary depending on data values given in an earlier part of the Template, and it is necessary to know some of the earlier entry values to generate the full octet map of the Template.</p>

<p>This function allocates memory for the extension. The pointer ext in the gtemplate struct must be freed to prevent memory leaks.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Grid Definition Template that is being requested.
<br/>
<i>template</i> The grid definition template array.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL pointer, if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-09</p>
<p>Definition at line <b>241</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>getgridindex()</b>, and <b>getgridtemplate()</b>.</p>
<p>Referenced by <b>g2_addgrid()</b>, <b>g2_unpack3()</b>, and <b>g2c_get_grid_template_extension()</b>.</p> <h3><b>gtemplate</b> * extpdstemplate (<b>g2int</b> number, <b>g2int</b> * list)</h3>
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
<p>Referenced by <b>g2_addfield()</b>, <b>g2_unpack4()</b>, and <b>g2c_get_pds_template_extension()</b>.</p> <h3>int g2c_add_file (const char * path, int mode, int * g2cid)</h3>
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
<p>Referenced by <b>g2c_open()</b>, and <b>g2c_open_index()</b>.</p> <h3>int g2c_check_msg (unsigned char * cgrib, <b>g2int</b> * lencurr, int verbose, int from)</h3>
<p>Check for 'GRIB' at the beginning of a GRIB message, and check to see if the message is already terminated with '7777'. On rare occasions, the last 4 bytes of section 7 (data section) can be the GRIB terminating string of '7777'. This function accommodates for this by tracking which function called <b>g2c_check_msg()</b> via the from argument (see below).</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Buffer that contains the GRIB message.
<br/>
<i>lencurr</i> Pointer that gets the length of the GRIB message.
<br/>
<i>verbose</i> If non-zero, print any error messages to stdout.
<br/>
<i>from</i> Mapping of where this function was called from.</p><ul> <li>1 = From <b>g2_addlocal()</b></li> <li>2 = From <b>g2_addgrid()</b></li> <li>3 = From <b>g2_addfield()</b></li> <li>4 = From <b>g2_gribend()</b></li>
</ul> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOTGRIB</b> GRIB header not found.</li> <li><b>G2C_EMSGCOMPLETE</b> GRIB message already complete.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Nov 11, 2021</p>
<p><b>Author</b></p>
<p>Eric Engle</p>
<p>Definition at line <b>41</b> of file <b>util.c</b>.</p>
<p>References <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>G2C_NOERROR</b>, <b>gbit()</b>, <b>MUTEX_LOCK</b>, and <b>MUTEX_UNLOCK</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, and <b>g2_gribend()</b>.</p> <h3>int g2c_file_io (FILE * f, int write, int g2ctype, void * var)</h3>
<p>Read or write a big-endian integer type to an open file, with conversion between native and big-endian format. GRIB2 handles negative numbers in a special way. Instead of storing two-compliments, like every other programmer and computing organization in the world, GRIB2 flips the first bit, then stores the rest of the int as an unsigned number in the remaining 31 bits. How exciting!</p>

<p>This function takes the excitement out of GRIB2 negative numbers.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open FILE.
<br/>
<i>write</i> Non-zero if function should write, otherwise function will read.
<br/>
<i>g2ctype</i> The type to be read or written.
<br/>
<i>var</i> Pointer to the int to be written, or pointer to the storage that gets the int read.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>11/7/22</p>
<p>Definition at line <b>41</b> of file <b>g2cio.c</b>.</p>
<p>References <b>BITSHIFT_15</b>, <b>BITSHIFT_31</b>, <b>BITSHIFT_63</b>, <b>BITSHIFT_7</b>, <b>EIGHT_BYTES</b>, <b>FOUR_BYTES</b>, <b>G2C_BYTE</b>, <b>G2C_EBADTYPE</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_INT</b>, <b>G2C_INT64</b>, <b>G2C_NOERROR</b>, <b>G2C_SHORT</b>, <b>G2C_UBYTE</b>, <b>G2C_UINT</b>, <b>G2C_UINT64</b>, <b>G2C_USHORT</b>, <b>hton64</b>, <b>ntoh64</b>, <b>ONE_BYTE</b>, and <b>TWO_BYTES</b>.</p>
<p>Referenced by <b>g2c_file_io_byte()</b>, <b>g2c_file_io_int()</b>, <b>g2c_file_io_longlong()</b>, <b>g2c_file_io_short()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ulonglong()</b>, and <b>g2c_file_io_ushort()</b>.</p> <h3>int g2c_file_io_byte (FILE * f, int write, char * var)</h3>
<p>Read or write a big-endian signed byte to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the byte.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>316</b> of file <b>g2cio.c</b>.</p>
<p>References <b>G2C_BYTE</b>, and <b>g2c_file_io()</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>.</p> <h3>int g2c_file_io_int (FILE * f, int write, int * var)</h3>
<p>Read or write a big-endian 4-byte signed int to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the int.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/7/22</p>
<p>Definition at line <b>230</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_INT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>.</p> <h3>int g2c_file_io_longlong (FILE * f, int write, long long * var)</h3>
<p>Read or write a big-endian signed long long to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the long long.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>359</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_INT64</b>.</p> <h3>int g2c_file_io_short (FILE * f, int write, short * var)</h3>
<p>Read or write a big-endian signed short to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the short.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>273</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_SHORT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_start_index_record()</b>, and <b>g2c_start_index_record_lf()</b>.</p> <h3>int g2c_file_io_template (FILE * f, int rw_flag, int map, long long int * template_value)</h3>
<p>Read or write a big-endian 4-byte int or unsigned int from or to an open file, with conversion between native and big-endian format, and handling of GRIB negative numbers. This is for template values.</p>

<p>With template values, if the map value is negative, then the template value may be negative.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open FILE.
<br/>
<i>rw_flag</i> Non-zero if function should write, otherwise function will read.
<br/>
<i>map</i> The map value for this template item.
<br/>
<i>template_value</i> Pointer to the template value to be written, or pointer to the storage that gets the templage value read.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/7/22</p>
<p>Definition at line <b>408</b> of file <b>g2cio.c</b>.</p>
<p>References <b>FOUR_BYTES</b>, <b>G2C_EBADTEMPLATE</b>, <b>g2c_file_io_byte()</b>, <b>g2c_file_io_int()</b>, <b>g2c_file_io_short()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ushort()</b>, <b>G2C_NOERROR</b>, <b>ONE_BYTE</b>, and <b>TWO_BYTES</b>.</p>
<p>Referenced by <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, and <b>g2c_rw_section5_metadata()</b>.</p> <h3>int g2c_file_io_ubyte (FILE * f, int write, unsigned char * var)</h3>
<p>Read or write a big-endian unsigned byte to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned byte.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>337</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_UBYTE</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_open_index()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section6_metadata()</b>, <b>g2c_start_index1_record()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>g2c_write_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>int g2c_file_io_uint (FILE * f, int write, unsigned int * var)</h3>
<p>Read or write a big-endian 4-byte unsigned int to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned int.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/7/22</p>
<p>Definition at line <b>251</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_UINT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_open_index()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_start_index1_record()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>g2c_write_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>int g2c_file_io_ulonglong (FILE * f, int write, unsigned long long * var)</h3>
<p>Read or write a big-endian unsigned long long to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned long long.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>380</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_UINT64</b>.</p>
<p>Referenced by <b>g2c_start_index_record()</b>, and <b>g2c_start_index_record_lf()</b>.</p> <h3>int g2c_file_io_ushort (FILE * f, int write, unsigned short * var)</h3>
<p>Read or write a big-endian unsigned short to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned short.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>294</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_USHORT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, and <b>g2c_rw_section5_metadata()</b>.</p> <h3>int g2c_get_datetime (int ipdtn, long long int * ipdtmpl, short year, unsigned char month, unsigned char day, unsigned char hour, unsigned char minute, unsigned char second, char * tabbrev)</h3>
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
<p>Referenced by <b>g2c_degrib2()</b>.</p> <h3>int g2c_log_section1 (<b>G2C_MESSAGE_INFO_T</b> * msg)</h3>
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
<p>Referenced by <b>g2c_log_file()</b>, and <b>g2c_open_index()</b>.</p> <h3>int g2c_rw_section1_metadata (FILE * f, int rw_flag, <b>G2C_MESSAGE_INFO_T</b> * msg)</h3>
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
<p>Referenced by <b>add_section()</b>.</p> <h3>void gbit (unsigned char * in, <b>g2int</b> * iout, <b>g2int</b> iskip, <b>g2int</b> nbits)</h3>
<p>Get arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array.</p>
<p><b>Parameters</b></p>
<p><i>in</i> pointer to character array input.
<br/>
<i>iout</i> pointer that gets the unpacked array output.
<br/>
<i>iskip</i> initial number of bits to skip.
<br/>
<i>nbits</i> number of bits to take.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>20</b> of file <b>gbits.c</b>.</p>
<p>References <b>gbits()</b>.</p>
<p>Referenced by <b>comunpack()</b>, <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, <b>g2_getfld()</b>, <b>g2_gribend()</b>, <b>g2_info()</b>, <b>g2_unpack1()</b>, <b>g2_unpack2()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack5()</b>, <b>g2_unpack6()</b>, <b>g2c_check_msg()</b>, <b>g2c_unpack7_int()</b>, and <b>seekgb()</b>.</p> <h3>void gbits (unsigned char * in, <b>g2int</b> * iout, <b>g2int</b> iskip, <b>g2int</b> nbits, <b>g2int</b> nskip, <b>g2int</b> n)</h3>
<p>Unpack arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array.</p>
<p><b>Parameters</b></p>
<p><i>in</i> Pointer to character array input.
<br/>
<i>iout</i> Pointer that gets the unpacked array output.
<br/>
<i>iskip</i> Initial number of bits to skip.
<br/>
<i>nbits</i> Number of bits to take.
<br/>
<i>nskip</i> Additional number of bits to skip on each iteration.
<br/>
<i>n</i> Number of iterations.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>57</b> of file <b>gbits.c</b>.</p>
<p>Referenced by <b>aecunpack_int()</b>, <b>comunpack()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack6()</b>, <b>g2c_gbits_int()</b>, <b>gbit()</b>, <b>pngunpack_int()</b>, <b>simunpack()</b>, and <b>specunpack()</b>.</p> <h3><b>g2int</b> getdim (unsigned char * csec3, <b>g2int</b> * width, <b>g2int</b> * height, <b>g2int</b> * iscan)</h3>
<p>Return the dimensions and scanning mode of a grid definition.</p>
<p><b>Parameters</b></p>
<p><i>csec3</i> Character array that contains the packed GRIB2 GDS.
<br/>
<i>width</i> x (or i) dimension of the grid. 0 if grid is not recognized.
<br/>
<i>height</i> y (or j) dimension of the grid. 0 if grid is not recognized.
<br/>
<i>iscan</i> Scanning mode (see Table 3.4). 0 of grid not recognized.</p>
<p><b>Returns</b></p>
<p>Always returns 0.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-11</p>
<p>Definition at line <b>27</b> of file <b>getdim.c</b>.</p>
<p>References <b>g2_unpack3()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3><b>gtemplate</b> * getdrstemplate (<b>g2int</b> number)</h3>
<p>This subroutine returns DRS template information for a specified Data Representation Template. The number of entries in the template is returned along with a map of the number of octets occupied by each entry. Also, a flag is returned to indicate whether the template would need to be extended.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Data Representation Template that is being requested.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-11</p>
<p>Definition at line <b>172</b> of file <b>drstemplates.c</b>.</p>
<p>References <b>getdrsindex()</b>, and <b>templatesdrs</b>.</p>
<p>Referenced by <b>extdrstemplate()</b>, <b>g2_addfield()</b>, and <b>g2_unpack5()</b>.</p> <h3><b>gtemplate</b> * getgridtemplate (<b>g2int</b> number)</h3>
<p>This subroutine returns grid template information for a specified Grid Definition Template for [Section 3 - the Grid Definition Section (GDS)](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_sect3.shtml). The number of entries in the template is returned along with a map of the number of octets occupied by each entry. Also, a flag is returned to indicate whether the template would need to be extended.</p>

<p>This function allocates storage for the template. The returned pointer must be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Grid Definition Template that is being requested.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct (must be freed by caller). Returns NULL pointer, if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-09</p>
<p>Definition at line <b>193</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>getgridindex()</b>, and <b>templatesgrid</b>.</p>
<p>Referenced by <b>extgridtemplate()</b>, <b>g2_addgrid()</b>, and <b>g2_unpack3()</b>.</p> <h3><b>gtemplate</b> * getpdstemplate (<b>g2int</b> number)</h3>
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
<p>Referenced by <b>extpdstemplate()</b>, <b>g2_addfield()</b>, and <b>g2_unpack4()</b>.</p> <h3><b>g2int</b> getpoly (unsigned char * csec3, <b>g2int</b> * jj, <b>g2int</b> * kk, <b>g2int</b> * mm)</h3>
<p>This subroutine returns the J, K, and M pentagonal resolution parameters specified in a GRIB Grid Definition Section (GDS) used spherical harmonic coefficients using GDT 5.50 through 5.53. If 51 - complex data spectral packing is used as the data representation template number (see Table 5.0), then the Grid Definition Template Number in section 3 should be one of:</p>
<ul> <li>50: Spherical Harmonic Coefficients (See Template 3.50)</li> <li>51: Rotated Spherical Harmonic Coefficients (See Template 3.51)</li> <li>52: Stretched Spherical Harmonic Coefficients (See Template 3.52)</li> <li>53: Rotated and Stretched Spherical Harmonic Coefficients (See Template 3.53)</li>
</ul>
<p><b>Parameters</b></p>
<p><i>csec3</i> Character array that contains the packed GRIB2 GDS.
<br/>
<i>jj</i> J pentagonal resolution parameter.
<br/>
<i>kk</i> K pentagonal resolution parameter.
<br/>
<i>mm</i> M pentagonal resolution parameter.</p>
<p><b>Returns</b></p>
<p>always returns 0.</p>
<p><b>Note</b></p>
<p>Returns jj, kk, and mm set to zero, if grid template not recognized.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-11</p>
<p>Definition at line <b>40</b> of file <b>getpoly.c</b>.</p>
<p>References <b>g2_unpack3()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>double int_power (double x, <b>g2int</b> y)</h3>
<p>Function similar to C pow() power function.</p>
<p><b>Parameters</b></p>
<p><i>x</i> The base value whose power is to be calculated.
<br/>
<i>y</i> The power value.</p>
<p><b>Returns</b></p>
<p>x**y</p>
<p><b>Author</b></p>
<p>Wesley Ebisuzaki</p>
<p>Definition at line <b>18</b> of file <b>int_power.c</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, <b>aecunpack_int()</b>, <b>compack()</b>, <b>comunpack()</b>, <b>jpcpack_int()</b>, <b>jpcunpack_int()</b>, <b>misspack()</b>, <b>mkieee()</b>, <b>pngpack_int()</b>, <b>pngunpack_int()</b>, <b>rdieee()</b>, <b>simpack()</b>, <b>simunpack()</b>, and <b>specunpack()</b>.</p> <h3>void jpcpack (float * fld, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>This function packs up a float array into a JPEG2000 code stream. After the data are scaled, and the reference value is subtracted out, the data are treated as a grayscale image and passed to a JPEG2000 encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.40 or 5.40000 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.40 or 5.40000.</p><ul> <li>0 Reference value - ignored on input, set by jpcpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 if 0 use lossless compression, if 1 use lossy compression.</li> <li>6 Desired compression ratio, if idrstmpl[5]=1. Set to 255, if idrstmpl[5]=0. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert, Ed Hartnett</p>
<p>Definition at line <b>269</b> of file <b>jpcpack.c</b>.</p>
<p>References <b>jpcpack_int()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3><b>g2int</b> jpcunpack (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>Unpack JPEG2000 compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.40 or 5.40000.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.40 or 5.40000.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values as an array of float.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2_JPCUNPACK_MEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Stephem Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p>Definition at line <b>123</b> of file <b>jpcunpack.c</b>.</p>
<p>References <b>G2_JPCUNPACK_MEM</b>, <b>jpcunpack_int()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>void misspack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack a data field using a complex packing algorithm. This funciton supports GRIB2 complex packing templates with or without spatial differences (See Template 5.2 and Template 5.3).</p>

<p>This function fills in GRIB2 Data Representation template arrays with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack
<br/>
<i>ndpts</i> The number of data values in array fld
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.2 or 5.3.</p><ul> <li>0 Reference value - ignored on input, set by misspack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor- used on input.</li> <li>6 Missing value management.</li> <li>7 Primary missing value.</li> <li>8 Secondary missing value.</li> <li>16 Order of Spatial Differencing (1 or 2).</li>
</ul>
<p><i>cpack</i> The packed data field (character*1 array). <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-06-21</p>
<p>Definition at line <b>43</b> of file <b>misspack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>int_power()</b>, <b>mkieee()</b>, <b>pack_gp()</b>, <b>rdieee()</b>, <b>sbit()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>cmplxpack()</b>.</p> <h3>void mkieee (float * a, <b>g2int</b> * rieee, <b>g2int</b> num)</h3>
<p>Store a list of real values in 32-bit IEEE floating point format.</p>
<p><b>Parameters</b></p>
<p><i>a</i> Input array of floating point values.
<br/>
<i>num</i> Number of floating point values to convert.
<br/>
<i>rieee</i> Output array of data values in 32-bit IEEE format stored in <b>g2int</b> integer array. rieee must be allocated with at least 4*num bytes of memory before calling this function.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>22</b> of file <b>mkieee.c</b>.</p>
<p>References <b>int_power()</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, <b>compack()</b>, <b>g2_addfield()</b>, <b>jpcpack_int()</b>, <b>misspack()</b>, <b>pngpack_int()</b>, <b>simpack()</b>, and <b>specpack()</b>.</p> <h3>int pack_gp (<b>g2int</b> * kfildo, <b>g2int</b> * ic, <b>g2int</b> * nxy, <b>g2int</b> * is523, <b>g2int</b> * minpk, <b>g2int</b> * inc, <b>g2int</b> * missp, <b>g2int</b> * misss, <b>g2int</b> * jmin, <b>g2int</b> * jmax, <b>g2int</b> * lbit, <b>g2int</b> * nov, <b>g2int</b> * ndg, <b>g2int</b> * lx, <b>g2int</b> * ibit, <b>g2int</b> * jbit, <b>g2int</b> * kbit, <b>g2int</b> * novref, <b>g2int</b> * lbitref, <b>g2int</b> * ier)</h3>
<p>Determines groups of variable size, but at least of size minpk, the associated max (jmax( )) and min (jmin( )), the number of bits necessary to hold the values in each group (lbit( )), the number of values in each group (nov( )), the number of bits necessary to pack the jmin( ) values (ibit), the number of bits necessary to pack the lbit( ) values (jbit), and the number of bits necessary to pack the nov( ) values (kbit). The routine is designed to determine the groups such that a small number of bits is necessary to pack the data without excessive computations. If all values in the group are zero, the number of bits to use in packing is defined as zero when there can be no missing values; when there can be missing values, the number of bits must be at least 1 to have the capability to recognize the missing value. However, if all values in a group are missing, the number of bits needed is 0, and the unpacker recognizes this. All variables are <b>g2int</b>. Even though the groups are initially of size minpk or larger, an adjustment between two groups (the lookback procedure) may make a group smaller than minpk. The control on group size is that the sum of the sizes of the two consecutive groups, each of size minpk or larger, is not decreased. When determining the number of bits necessary for packing, the largest value that can be accommodated in, say, mbits, is 2**mbits-1; this largest value (and the next smallest value) is reserved for the missing value indicator (only) when is523 ne 0. If the dimension ndg is not large enough to hold all the groups, the local value of minpk is increased by 50 percent. This is repeated until ndg will suffice. A diagnostic is printed whenever this happens, which should be very rarely. If it happens often, ndg in subroutine pack should be increased and a corresponding increase in subroutine unpack made. Considerable code is provided so that no more checking for missing values within loops is done than necessary; the added efficiency of this is relatively minor, but does no harm. For grib2, the reference value for the length of groups in nov( ) and for the number of bits necessary to pack group values are determined, and subtracted before jbit and kbit are determined.</p>

<p>When 1 or more groups are large compared to the others, the width of all groups must be as large as the largest. A subroutine reduce breaks up large groups into 2 or more to reduce total bits required. If reduce should abort, pack_gp will be executed again without the call to reduce.</p>

<p>PROGRAM HISTORY LOG:</p>
<ul> <li>February 1994 Glahn tdl mos-2000</li> <li>June 1995 Glahn modified for lmiss error.</li> <li>July 1996 Glahn added misss</li> <li>February 1997 Glahn removed 4 redundant tests for missp.eq.0; inserted a test to better handle a string of 9999's</li> <li>February 1997 Glahn added loops to eliminate test for misss when misss = 0</li> <li>March 1997 Glahn corrected for secondary missing value</li> <li>March 1997 Glahn corrected for use of local value of minpk</li> <li>March 1997 Glahn corrected for secondary missing value</li> <li>March 1997 Glahn changed calculating number of bits through exponents to an array (improved overall packing performance by about 35 percent!). allowed 0 bits for packing jmin( ), lbit( ), and nov( ).</li> <li>May 1997 Glahn a number of changes for efficiency. mod functions eliminated and one ifthen added. jount removed. recomputation of bits not made unless necessary after moving points from one group to another. nendb adjusted to eliminate possibility of very small group at the end. about 8 percent improvement in overall packing. iskipa removed; there is always a group b that can become group a. control on size of group b (statement below 150) added. added adda, and use of ge and le instead of gt and lt in loops between 150 and 160. ibitbs added to shorten trips through loop.</li> <li>March 2000 Glahn modified for grib2; changed name from packgp</li> <li>january 2001 Glahn comments; ier = 706 substituted for stops; added return1; removed statement number 110; added ier and * return</li> <li>November 2001 Glahn changed some diagnostic formats to allow printing larger numbers</li> <li>November 2001 Glahn added misslx( ) to put maximum value into jmin( ) when all values missing to agree with grib standard.</li> <li>November 2001 Glahn changed two tests on missp and misss eq 0 to tests on is523. however, missp and misss cannot in general be = 0.</li> <li>November 2001 Glahn added call to reduce; defined itest before loops to reduce computation; started large group when all same value</li> <li>December 2001 Glahn modified and added a few comments</li> <li>January 2002 Glahn removed loop before 150 to determine a group of all same value</li> <li>January 2002 Glahn changed mallow from 9999999 to 2**30+1, and made it a parameter</li> <li>March 2002 Glahn added non fatal ier = 716, 717; removed nendb=nxy above 150; added iersav=0; comments</li>
</ul>
<p>DATA SET USE</p>
<dl> 
<dt>•</dt> 
<dd>kfildo - unit number for output (print) file. (output)</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>kfildo</i> unit number for output (print) file. (input)
<br/>
<i>ic</i> array to hold data for packing. the values do not have to be positive at this point, but must be in the range -2**30 to +2**30 (the the value of mallow). these <b>g2int</b> values will be retained exactly through packing and unpacking. (input)
<br/>
<i>nxy</i> number of values in ic( ). also treated as its dimension. (input)
<br/>
<i>is523</i> missing value management 0=data contains no missing values 1=data contains primary missing values 2=data contains primary and secondary missing values (input)
<br/>
<i>minpk</i> the minimum size of each group, except possibly the last one. (input)
<br/>
<i>inc</i> the number of values to add to an already existing group in determining whether or not to start a new group. ideally, this would be 1, but each time inc values are attempted, the max and min of the next minpk values must be found. this is &quot;a loop within aloop,&quot; and a slightly larger value may give about as good results with slightly less computational time. if inc is le 0, 1 is used, and a diagnostic is output. note: it is expected that inc will equal 1. the code uses inc primarily in the loops starting at statement 180. if inc were 1, there would not need to be loops as such. however, kinc (the local value of inc) is set ge 1 when near the end of the data to forestall a very small group at the end. (input)
<br/>
<i>missp</i> when missing points can be present in the data, they will have the value missp or misss. missp is the primary missing value and misss is the secondary missing value . these must not be values that would occur with subtracting the minimum (reference) value or scaling. for example, missp = 0 would not be advisable. (input)
<br/>
<i>misss</i> secondary missing value indicator (see missp). (input)
<br/>
<i>jmin</i> the minimum of each group (j=1,lx). (output)
<br/>
<i>jmax</i> the maximum of each group (j=1,lx). this is not really needed, but since the max of each group must be found, saving it here is cheap in case the user wants it. (output)
<br/>
<i>lbit</i> the number of bits necessary to pack each group (j=1,lx). it is assumed the minimum of each group will be removed before packing, and the values to pack will, therefore, all be positive. however, ic( ) does not necessarily contain all positive values. if the overall minimum has been removed (the usual case), then ic( ) will contain only positive values. (output)
<br/>
<i>nov</i> the number of values in each group (j=1,lx). (output)
<br/>
<i>ndg</i> the dimension of jmin, jmax, lbit, and nov. (input)
<br/>
<i>lx</i> the number of groups determined. (output)
<br/>
<i>ibit</i> the number of bits necessary to pack the jmin(j) values, j=1,lx. (output)
<br/>
<i>jbit</i> the number of bits necessary to pack the lbit(j) values, j=1,lx. (output)
<br/>
<i>kbit</i> the number of bits necessary to pack the nov(j) values, j=1,lx. (output)
<br/>
<i>novref</i> reference value for nov( ). (output)
<br/>
<i>lbitref</i> reference value for lbit( ). (output)
<br/>
<i>ier</i> Error code</p><ul> <li>0 No error.</li> <li>706 value will not pack in 30 bits--fatal</li> <li>714 error in reduce--non-fatal</li> <li>715 ngp not large enough in reduce--non-fatal</li> <li>716 minpk inceased--non-fatal</li> <li>717 inc set</li> <li>1--non-fatal</li> <li>alternate return when ier ne 0 and fatal error.</li>
</ul> <p><b>Returns</b></p>
<p>0 - check ier for error code.</p>
<pre>   INTERNAL VARIABLES
</pre>

<pre>              cfeed = contains the character representation
                      of a printer form feed.
              ifeed = contains the <b>g2int</b> value of a printer
                      form feed.
               kinc = working copy of inc. may be modified.
               mina = minimum value in group a.
               maxa = maximum value in group a.
              nenda = the place in ic( ) where group a ends.
             kstart = the place in ic( ) where group a starts.
              ibita = number of bits needed to hold values in group a.
               minb = minimum value in group b.
               maxb = maximum value in group b.
              nendb = the place in ic( ) where group b ends.
              ibitb = number of bits needed to hold values in group b.
               minc = minimum value in group c.
               maxc = maximum value in group c.
             ktotal = count of number of values in ic( ) processed.
              nount = number of values added to group a.
              lmiss = 0 when is523 = 0. when packing into a
                      specific number of bits, say mbits,
                      the maximum value that can be handled is
                      2**mbits-1. when is523 = 1, indicating
                      primary missing values, this maximum value
                      is reserved to hold the primary missing value
                      indicator and lmiss = 1. when is523 = 2,
                      the value just below the maximum i.e.,
                      2**mbits-2 is reserved to hold the secondary
                      missing value indicator and lmiss = 2.
             lminpk = local value of minpk. this will be adjusted
                      upward whenever ndg is not large enough to hold
                      all the groups.
             mallow = the largest allowable value for packing.
             mislla = set to 1 when all values in group a are missing.
                      this is used to distinguish between a real
                      minimum when all values are not missing
                      and a minimum that has been set to zero when
                      all values are missing. 0 otherwise.
                      note that this does not distinguish between
                      primary and secondary missings when secondary
                      missings are present. this means that
                      lbit( ) will not be zero with the resulting
                      compression efficiency when secondary missings
                      are present. also note that a check has been
                      made earlier to determine that secondary
                      missings are really there.
             misllb = set to 1 when all values in group b are missing.
                      this is used to distinguish between a real
                      minimum when all values are not missing
                      and a minimum that has been set to zero when
                      all values are missing. 0 otherwise.
             misllc = performs the same function for group c that
                      mislla and misllb do for groups b and c,
                      respectively.
           ibxx2(j) = an array that when this routine is first entered
                      is set to 2**j, j=0,30. ibxx2(30) = 2**30, which
                      is the largest value packable, because 2**31
                      is larger than the <b>g2int</b> word size.
             ifirst = set by data statement to 0. changed to 1 on
                      first
                      entry when ibxx2( ) is filled.
              minak = keeps track of the location in ic( ) where the
                      minimum value in group a is located.
              maxak = does the same as minak, except for the maximum.
              minbk = the same as minak for group b.
              maxbk = the same as maxak for group b.
              minck = the same as minak for group c.
              maxck = the same as maxak for group c.
               adda = keeps track whether or not an attempt to add
                      points to group a was made. if so, then adda
                      keeps from trying to put one back into b.
                      (<b>g2int</b>)
             ibitbs = keeps current value if ibitb so that loop
                      ending at 166 doesn't have to start at
                      ibitb = 0 every time.
          misslx(j) = mallow except when a group is all one value (and
                      lbit(j) = 0) and that value is missing. in
                      that case, misslx(j) is missp or misss. this
                      gets inserted into jmin(j) later as the
                      missing indicator; it can't be put in until
                      the end, because jmin( ) is used to calculate
                      the maximum number of bits (ibits) needed to
                      pack jmin( ).</pre> <p>Definition at line <b>255</b> of file <b>pack_gp.c</b>.</p>
<p>References <b>FALSE_</b>, <b>reduce()</b>, and <b>TRUE_</b>.</p>
<p>Referenced by <b>compack()</b>, and <b>misspack()</b>.</p> <h3>void pngpack (float * fld, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>This subroutine packs up a float data field into PNG image format. After the data field is scaled, and the reference value is subtracted out, it is treated as a grayscale image and passed to a PNG encoder. It also fills in GRIB2 Data Representation Template 5.41 or 5.40010 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to array of float that contains the data values to pack.
<br/>
<i>width</i> Number of points in the x direction.
<br/>
<i>height</i> Number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.41 or 5.40010.</p><ul> <li>0 Reference value - ignored on input, set by pngpack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor - used on input.</li> <li>3 number of bits for each grayscale pixel value - ignored on input.</li> <li>4 Original field type - currently ignored on input, set = 0 on output. Data values assumed to be reals.</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>254</b> of file <b>pngpack.c</b>.</p>
<p>References <b>pngpack_int()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3><b>g2int</b> pngunpack (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data field (character*1 array).
<br/>
<i>len</i> length of packed field cpack().
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.41 or 5.40010.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> Contains the unpacked data values.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2_JPCUNPACK_MEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>126</b> of file <b>pngunpack.c</b>.</p>
<p>References <b>G2_JPCUNPACK_MEM</b>, <b>G2C_ENOMEM</b>, and <b>pngunpack_int()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>void rdieee (<b>g2int</b> * rieee, float * a, <b>g2int</b> num)</h3>
<p>Read a list of real values in 32-bit IEEE floating point format.</p>
<p><b>Parameters</b></p>
<p><i>rieee</i> <b>g2int</b> array of floating point values in 32-bit IEEE format.
<br/>
<i>num</i> Number of floating point values to convert.
<br/>
<i>a</i> float array of real values. a must be allocated with at least 4*num bytes of memory before calling this function.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-25</p>
<p>Definition at line <b>20</b> of file <b>rdieee.c</b>.</p>
<p>References <b>int_power()</b>.</p>
<p>Referenced by <b>aecunpack_int()</b>, <b>comunpack()</b>, <b>g2_miss()</b>, <b>g2_unpack4()</b>, <b>g2c_unpack7_int()</b>, <b>jpcunpack_int()</b>, <b>misspack()</b>, <b>pngunpack_int()</b>, <b>simunpack()</b>, and <b>specunpack()</b>.</p> <h3>void sbit (unsigned char * out, <b>g2int</b> * in, <b>g2int</b> iskip, <b>g2int</b> nbits)</h3>
<p>Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array.</p>
<p><b>Parameters</b></p>
<p><i>out</i> Pointer to packed array output. Must be allocated large enough to hold output.
<br/>
<i>in</i> Pointer that gets the unpacked array input.
<br/>
<i>iskip</i> Initial number of bits to skip.
<br/>
<i>nbits</i> Number of bits to pack.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>38</b> of file <b>gbits.c</b>.</p>
<p>References <b>sbits()</b>.</p>
<p>Referenced by <b>compack()</b>, <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, <b>g2_create()</b>, <b>g2_gribend()</b>, <b>misspack()</b>, and <b>simpack()</b>.</p> <h3>void sbits (unsigned char * out, <b>g2int</b> * in, <b>g2int</b> iskip, <b>g2int</b> nbits, <b>g2int</b> nskip, <b>g2int</b> n)</h3>
<p>Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array.</p>
<p><b>Parameters</b></p>
<p><i>out</i> Pointer to packed array output. Must be allocated large enough to hold output.
<br/>
<i>in</i> Pointer that gets the unpacked array input.
<br/>
<i>iskip</i> Initial number of bits to skip.
<br/>
<i>nbits</i> Number of bits to pack.
<br/>
<i>nskip</i> Additional number of bits to skip on each iteration.
<br/>
<i>n</i> Number of iterations.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>178</b> of file <b>gbits.c</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, <b>compack()</b>, <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>jpcpack_int()</b>, <b>misspack()</b>, <b>pngpack_int()</b>, <b>sbit()</b>, and <b>simpack()</b>.</p> <h3>void simpack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Packs a data field using the simple packing algorithm. This function also fills in GRIB2 Data Representation Template 5.0 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack.
<br/>
<i>ndpts</i> The number of data values in array fld.
<br/>
<i>idrstmpl</i> Contains the array of values for [Data Representation Template 5.0](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_temp5-0.shtml).</p><ul> <li>0 Reference value - ignored on input - set by simpack routine.</li> <li>1 Binary Scale Factor - unchanged from input.</li> <li>2 Decimal Scale Factor - unchanged from input.</li> <li>3 Number of bits used to pack data, if value is &gt; 0 and &lt;= 31. If this input value is 0 or outside above range then the num of bits is calculated based on given data and scale factors.</li> <li>4 Original field type - currently ignored on input. Data values assumed to be reals. Set to 0 by simpack routine.</li>
</ul>
<p><i>cpack</i> The packed data field <br/> <i>lcpack</i> length of packed field starting at cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-06</p>
<p>Definition at line <b>36</b> of file <b>simpack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>int_power()</b>, <b>LOG</b>, <b>mkieee()</b>, <b>sbit()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, and <b>specpack()</b>.</p> <h3><b>g2int</b> simunpack (unsigned char * cpack, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>Unpack a data field that was packed using a simple packing algorithm, using info from the GRIB2 Data Representation Template 5.0.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> pointer to the packed data field.
<br/>
<i>idrstmpl</i> pointer to the array of values for Data Representation Template 5.0.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values. fld must be allocated with at least ndpts * sizeof(float) bytes before calling this routine.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>28</b> of file <b>simunpack.c</b>.</p>
<p>References <b>G2_JPCUNPACK_MEM</b>, <b>G2_NO_ERROR</b>, <b>gbits()</b>, <b>int_power()</b>, <b>LOG</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>void specpack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> JJ, <b>g2int</b> KK, <b>g2int</b> MM, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack a spectral data field using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 Data Representation Template 5.51.</p>
<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to be packed.
<br/>
<i>ndpts</i> The number of data values to pack.
<br/>
<i>JJ</i> J - pentagonal resolution parameter.
<br/>
<i>KK</i> K - pentagonal resolution parameter.
<br/>
<i>MM</i> M - pentagonal resolution parameter.
<br/>
<i>idrstmpl</i> Contains the array of 10 values for [Data Representation Template 5.51](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_temp5-51.shtml).
<br/>
<i>cpack</i> Pointer that gets the packed data field. Must be allocated by caller.
<br/>
<i>lcpack</i> length of packed field cpack.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-19</p>
<p>Definition at line <b>33</b> of file <b>specpack.c</b>.</p>
<p>References <b>mkieee()</b>, and <b>simpack()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3><b>g2int</b> specunpack (unsigned char * cpack, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, <b>g2int</b> JJ, <b>g2int</b> KK, <b>g2int</b> MM, float * fld)</h3>
<p>Unpack a spectral data field that was packed using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 documention, using info from the GRIB2 Data Representation Template 5.51.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> pointer to the packed data field.
<br/>
<i>idrstmpl</i> pointer to the array of values for Data Representation Template 5.51.
<br/>
<i>ndpts</i> The number of data values to unpack (real and imaginary parts).
<br/>
<i>JJ</i> pentagonal resolution parameter.
<br/>
<i>KK</i> pentagonal resolution parameter.
<br/>
<i>MM</i> pentagonal resolution parameter.
<br/>
<i>fld</i> Contains the unpacked data values. fld must be allocated with at least ndpts * sizeof(float) bytes before calling this routine.</p>
<p><b>Returns</b></p>
<p>0 for success, -3 for wrong type.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-06-21</p>
<p>Definition at line <b>35</b> of file <b>specunpack.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_SPECUNPACK_TYPE</b>, <b>gbits()</b>, <b>int_power()</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
