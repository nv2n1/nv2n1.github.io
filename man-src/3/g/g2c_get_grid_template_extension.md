---
title: "g2c_get_grid_template_extension(3)"
name: "g2c_get_grid_template_extension"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_get_grid_template_extension/"
description: "grib2.h – Header file for NCEPLIBS-g2c library."
---

<p>grib2.h – Header file for NCEPLIBS-g2c library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/types.h&gt;</code></pre><h3>Data Structures</h3><p>struct gribfield Struct for GRIB2 field.</p><h3>Macros</h3><pre><code>#define G2_ADD_MSG_COMPLETE -2
GRIB message already complete. #define G2_ADD_MSG_INIT -1
GRIB message was not initialized - call g2_create() first. #define G2_ADDFIELD_BAD_BITMAP -8
In g2_addfield() no bitmap in the GRIB message. #define G2_ADDFIELD_BAD_DRT -7
In g2_addfield() unsupported Data Representationi Template. #define G2_ADDFIELD_BAD_GDS -6
In g2_addfield() section 3 (GDS) not previously defined in message. #define G2_ADDFIELD_BAD_GDT -9
In g2_addfield() GDT of one of 5.50 through 5.53 required when using DRT 5.51. #define G2_ADDFIELD_BAD_PDT -5
In g2_addfield() could not find requested Product Definition Template. #define G2_ADDFIELD_ERR -10
In g2_addfield() error packing data field. #define G2_ADDGRID_BAD_GDT -5
In g2_addgrid() Could not find requested Grid Definition Template. #define G2_AEC_ENABLED 1
Decoding/encoding AEC/CCSDS is enabled. #define G2_BAD_SEC -4
Previous Section was unexpected. #define G2_BAD_SEC_COUNTS -3
Sum of Section byte counts doesn't add to total byte count. #define G2_CREATE_GRIB_VERSION -1
Wrong GRIB version for g2_create(), must be 2. #define G2_GETFLD_BAD_END 7
g2_getfld() didn't find 7777"atendofmessage. #define G2_GETFLD_BAD_SEC1 15
Error in g2_getfld() unpacking section 1. #define G2_GETFLD_BAD_SEC2 16
Error in g2_getfld() unpacking section 2. #define G2_GETFLD_BAD_SEC3 10
Error in g2_getfld() unpacking section 3. #define G2_GETFLD_BAD_SEC4 11
Error in g2_getfld() unpacking section 4. #define G2_GETFLD_BAD_SEC5 12
Error in g2_getfld() unpacking section 5. #define G2_GETFLD_BAD_SEC6 13
Error in g2_getfld() unpacking section 6. #define G2_GETFLD_BAD_SEC7 14
Error in g2_getfld() unpacking section 7. #define G2_GETFLD_GRIB_VERSION 2
Wrong GRIB version for g2_getfld(), must be 2. #define G2_GETFLD_INVAL 3
g2_getfld() data field request number was not positive. #define G2_GETFLD_INVAL_SEC 8
g2_getfld() encountered unrecognized section. #define G2_GETFLD_NO_BITMAP 17
In g2_getfld() previous bitmap specified, yet none exists. #define G2_GETFLD_NO_DRT 9
In g2_getfld(), Data Representation Template not implemented. #define G2_GETFLD_NO_GRIB 1
g2_getfld() can't find beginning characters GRIB". #define G2_GETFLD_WRONG_END 4
g2_info() found 7777"notwhereexpected. #define G2_GETFLD_WRONG_NFLDS 6
In g2_getfld() message did not contain the requested number of data fields. #define G2_GRIBEND_MSG_INIT -1
In g2_gribend() GRIB message was not initialized - call g2_create() first. #define G2_INFO_BAD_END 5
g2_info() didn't find 7777"atendofmessage. #define G2_INFO_GRIB_VERSION 2
Wrong GRIB version for g2_info(), must be 2. #define G2_INFO_INVAL_SEC 6
g2_info() found invalid section number. #define G2_INFO_NO_GRIB 1
g2_info() can't find beginning characters GRIB". #define G2_INFO_NO_SEC1 3
g2_info() can't find section 1. #define G2_INFO_WRONG_END 4
g2_info() found 7777"notwhereexpected. #define G2_JASPER_DECODE -3
In dec_jpeg2000() error decoding image with jasper. #define G2_JASPER_DECODE_COLOR -5
In dec_jpeg2000() decoded image had multiple color components. #define G2_JASPER_ENCODE -3
In enc_jpeg2000() error encoding image with jasper. #define G2_JASPER_INIT -2
In enc_jpeg2000()/dec_jpeg2000() error initializing jasper library. #define G2_JPCUNPACK_MEM 1
In jpcunpack() or other unpack function: out of memory. #define G2_JPEG2000_ENABLED 1
Decoding/encoding JPEG2000 is enabled. #define G2_NO_ERROR 0
Function succeeded. #define G2_PNG_ENABLED 1
Decoding/encoding PNG is enabled. #define G2_SPECUNPACK_TYPE -3
In specunpack() Can't handle 64 or 128 bit floats. #define G2_UNPACK3_BAD_GDT 5
In g2_unpack3(), undefined Grid Definition Template. #define G2_UNPACK4_BAD_PDT 5
In g2_unpack4(), undefined Product Definition Template. #define G2_UNPACK5_BAD_DRT 7
In g2_unpack5(), undefined Data Representation Template. #define G2_UNPACK6_BAD_BITMAP 4
In g2_unpack6(), unrecognized pre-defined bit-map. #define G2_UNPACK7_BAD_DRT 4
In g2_unpack7(), unrecognized Data Representation Template. #define G2_UNPACK7_CORRUPT_SEC 7
In g2_unpack7(), corrupt section 7. #define G2_UNPACK7_WRONG_GDT 5
In g2_unpack7(), need one of GDT 3.50 through 3.53 to decode DRT 5.51. #define G2_UNPACK_BAD_SEC 2
Bad section number in unpacking function. #define G2_UNPACK_NO_MEM 6
Error allocating memory in unpack function. #define G2C_AEC_DRS_TEMPLATE_LEN 8
Length of the idrstmpl array for AEC packing. #define G2C_BYTE 1
signed 1 byte integer #define G2C_CHAR 2
ISO/ASCII character. #define G2C_CLOBBER 0x0000
Destroy existing file. #define G2C_DOUBLE 6
double precision floating point number #define G2C_EAEC (-74)
Error encoding/decoding AEC data. #define G2C_EBADEND (-65)
End of message in wrong place. #define G2C_EBADID (-55)
Bad ID. #define G2C_EBADSECTION (-66)
Invalid section number. #define G2C_EBADTEMPLATE (-70)
Template problem. #define G2C_EBADTYPE (-73)
Type not found. #define G2C_ECSV (-75)
CSV error. #define G2C_EFILE (-54)
File I/O error. #define G2C_EINVAL (-53)
Invalid input. #define G2C_EJPEG (-67)
Error encoding/decoding JPEG data. #define G2C_EMSG (-58)
Error decoding GRIB message. #define G2C_EMSGCOMPLETE (-51)
GRIB message already complete. #define G2C_ENAMETOOLONG (-52)
Name too long. #define G2C_ENOEND (-64)
Cannot find end of GRIB message. #define G2C_ENOMEM (-57)
Out of memory. #define G2C_ENOMSG (-59)
No GRIB message found. #define G2C_ENOPARAM (-71)
Parameter not found. #define G2C_ENOPRODUCT (-72)
Product not found. #define G2C_ENOSECTION (-63)
Cannot find section. #define G2C_ENOTEMPLATE (-69)
Template not found. #define G2C_ENOTFOUND (-61)
Table or entry not found. #define G2C_ENOTGRIB (-50)
GRIB header not found. #define G2C_ENOTGRIB2 (-62)
Not GRIB 2. #define G2C_EPNG (-68)
Error encoding/decoding PNG data. #define G2C_ERROR 1
General error code, returned for some test errors. #define G2C_ETOOMANYFILES (-56)
Trying to open too many files. #define G2C_EXML (-60)
XML error. #define G2C_FLOAT 5
single precision floating point number #define G2C_INT 4
signed 4 byte integer #define G2C_INT64 10
signed 8-byte int #define G2C_JASPER_MAX_MEM
Maximum size for the Jasper memory buffer. #define G2C_JPEG_DRS_TEMPLATE_LEN 7
Length of the idrstmpl array for JPEG packing. #define G2C_LARGE_FILE_INDEX 0x0008
Create a large file index. #define G2C_MAX_DRS_TEMPLATE 11
Maximum number of DRS templates. #define G2C_MAX_DRS_TEMPLATE_MAPLEN 18
Maximum DRS template map length. #define G2C_MAX_FILES 3
Maximum number of open files. #define G2C_MAX_GDS_TEMPLATE 38
Maximum number of grid templates. #define G2C_MAX_GDS_TEMPLATE_MAPLEN 28
Maximum grid template map length. #define G2C_MAX_GRIB_CODE_LEN 20
Maximum length of code. #define G2C_MAX_GRIB_DESC_LEN 512
Maximum length of code description. #define G2C_MAX_GRIB_LEVEL_DESC_LEN 40
Maximum length of level description. #define G2C_MAX_GRIB_STATUS_LEN 40
Maximum length of code status. #define G2C_MAX_GRIB_TITLE_LEN 200
Maximum length of code table title. #define G2C_MAX_NAME 1024
Maximum length of a name. #define G2C_MAX_NOAA_ABBREV_LEN 11
Maximum length of a NOAA abbreviation of a parameter. #define G2C_MAX_NOAA_PARAM_LINE_LEN 120
Maximum length of a line in the NOAA abbreviation CSV file. #define G2C_MAX_NOAA_PARAMS 2000
Maximum number of known parameters with NOAA abbreviations. #define G2C_MAX_NUM_SECTIONS 1024
Maximum number of sections that can be handled in one message. #define G2C_MAX_PDS_TEMPLATE 102
Maximum number of PDS templates. #define G2C_MAX_PDS_TEMPLATE_MAPLEN 50
Maximum template map length. #define G2C_NOCLOBBER 0x0004
Don't destroy existing file. #define G2C_NOERROR 0
No error. #define G2C_NOWRITE 0x0000
Set read-only access for g2c_open(). #define G2C_PNG_DRS_TEMPLATE_LEN 5
Length of the idrstmpl array for PNG packing. #define G2C_PNG_HEIGHT_MAX 100000
Maximum height of PNG grid. #define G2C_PNG_WIDTH_MAX 100000000
Maximum width of PNG grid. #define G2C_SECTION0_ARRAY_LEN 3
Length of section 0 array. #define G2C_SECTION0_BYTES 16
Number of bytes in section 0. #define G2C_SECTION0_LEN 3
Length of section 0 array. #define G2C_SECTION1_ARRAY_LEN 13
Length of section 1 array. #define G2C_SECTION1_BYTES 21
Number of bytes in section 1 (not including reserved, optional data at the end of the section). #define G2C_SECTION1_LEN 13
Length of section 1 array. #define G2C_SHORT 3
signed 2 byte integer #define G2C_UBYTE 7
unsigned 1 byte int #define G2C_UINT 9
unsigned 4-byte int #define G2C_UINT64 11
unsigned 8-byte int #define G2C_USHORT 8
unsigned 2-byte int #define G2C_VERSION '2.3.0'
Current version of NCEPLIBS-g2c library. #define G2C_WRITE 0x0001
Set read-write access for g2c_open().</code></pre><h3>Typedefs</h3><pre><code>typedef float g2float
Float type. typedef int64_t g2int
Long integer type. typedef uint64_t g2intu
Unsigned long integer type. typedef struct gribfield gribfield
Struct for GRIB field.</code></pre><h3>Functions</h3><p>g2int g2_addfield (unsigned char *cgrib, g2int ipdsnum, g2int *ipdstmpl, float *coordlist, g2int numcoord, g2int idrsnum, g2int *idrstmpl, float *fld, g2int ngrdpts, g2int ibmap, g2int *bmap) Pack sections 4 through 7 and adds them to a GRIB2 message. g2int g2_addgrid (unsigned char *cgrib, g2int *igds, g2int *igdstmpl, g2int *ideflist, g2int idefnum) Packs a Grid Definition Section (Section 3) and adds it to a GRIB2 message. g2int g2_addlocal (unsigned char *cgrib, unsigned char *csec2, g2int lcsec2) Adds a Local Use Section (Section 2) to a GRIB2 message. g2int g2_create (unsigned char *cgrib, g2int *listsec0, g2int *listsec1) Initialize a new GRIB2 message and pack GRIB2 Section 0 (Indicator Section) and Section 1 (Identification Section). void g2_free (gribfield *gfld) Free memory that was allocated for struct gribfield. g2int g2_getfld (unsigned char *cgrib, g2int ifldnum, g2int unpack, g2int expand, gribfield **gfld) Return all the metadata, template values, bit-map (if applicable), and the unpacked data for a data field. g2int g2_gribend (unsigned char *cgrib) Finalize a GRIB2 message after all grids and fields have been added. g2int g2_info (unsigned char *cgrib, g2int *listsec0, g2int *listsec1, g2int *numfields, g2int *numlocal) Search through a GRIB2 message and return the number of gridded fields found in the message and the number (and maximum size) of Local Use Sections. g2int g2_unpack1 (unsigned char *cgrib, g2int *iofst, g2int **ids, g2int *idslen) Unpacks Section 1 - Identification Section of a GRIB2 message. g2int g2_unpack2 (unsigned char *cgrib, g2int *iofst, g2int *lencsec2, unsigned char **csec2) Unpack Section 2 (Local Use Section) of a GRIB2 message. g2int g2_unpack3 (unsigned char *cgrib, g2int *iofst, g2int **igds, g2int **igdstmpl, g2int *mapgridlen, g2int **ideflist, g2int *idefnum) Unpack Section 3 (Grid Definition Section) of a GRIB2 message. g2int g2_unpack4 (unsigned char *cgrib, g2int *iofst, g2int *ipdsnum, g2int **ipdstmpl, g2int *mappdslen, float **coordlist, g2int *numcoord) Unpack Section 4 (Product Definition Section) of a GRIB2 message. g2int g2_unpack5 (unsigned char *cgrib, g2int *iofst, g2int *ndpts, g2int *idrsnum, g2int **idrstmpl, g2int *mapdrslen) Unpack Section 5 (Data Representation Section) of a GRIB2 message. g2int g2_unpack6 (unsigned char *cgrib, g2int *iofst, g2int ngpts, g2int *ibmap, g2int **bmap) Unpack Section 6 (Bit-Map Section) of a GRIB2 message. g2int g2_unpack7 (unsigned char *cgrib, g2int *iofst, g2int igdsnum, g2int *igdstmpl, g2int idrsnum, g2int *idrstmpl, g2int ndpts, float **fld) This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. int g2c_aecpackd (double *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a double array into a AEC code stream. int g2c_aecpackf (float *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a float array into a AEC code stream. int g2c_aecunpackd (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, double *fld) Unpack AEC compressed data into an array of doubles, using info from the GRIB2 Data Representation Template 5.42. int g2c_aecunpackf (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, float *fld) Unpack AEC compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.42. int g2c_close (int g2cid) Close a GRIB2 file, freeing resources. int g2c_compare (int g2cid1, int g2cid2) Compare the metadata of two open GRIB2 files. int g2c_csv_init () Initialize tables from CodeFlag.txt". int g2c_dec_aec (unsigned char *cpack, int len, int nbits, int flags, int block_size, int rsi, unsigned char *cfld, int cfldlen) Decode an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book. int g2c_dec_jpeg2000 (char *injpc, size_t bufsize, int *outfld) Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. int g2c_dec_png (unsigned char *pngbuf, int *width, int *height, unsigned char *cout) Decode PNG. int g2c_degrib2 (int g2cid, const char *fileout) Write a summary file like the degrib2 utility. int g2c_enc_aec (unsigned char *data, int ctemplen, int nbits, int flags, int block_size, int rsi, unsigned char *aecbuf, int *aecbuflen) Encode data into an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book. int g2c_enc_jpeg2000 (unsigned char *cin, int width, int height, int nbits, int ltype, int ratio, int retry, char *outjpc, size_t jpclen) Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. int g2c_enc_png (unsigned char *data, int width, int height, int nbits, unsigned char *pngbuf) Encode PNG. int g2c_find_desc (char *title, int code, char *desc) Given a table title and an integer code, find a description. int g2c_find_desc_str (char *title, char *code, char *desc) Given a table title and a code, find a description. int g2c_find_msg2 (int g2cid, size_t skip_bytes, size_t max_bytes, size_t *bytes_to_msg, size_t *bytes_in_msg) Search a file for the next GRIB1 or GRIB2 message. void g2c_free_tables () Free table memory. void g2c_gbit_int (unsigned char *in, int *iout, int iskip, int nbits) Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. int g2c_gbits_int (unsigned char *in, int *iout, int iskip, int nbits, int nskip, int n) Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. int g2c_get_drs_template (int drs_template_num, int *maplen, int *map, int *needext) Get DRS template information. int g2c_get_gdt_len (int grid_template_num, int *maplen) Get initial length (number of entries) in static part of Grid Definition Template. int g2c_get_grid_template (int grid_template_num, int *maplen, int *map, int *needext) Get grid template information. int g2c_get_grid_template_extension (int grid_template_num, int *g2c_template, int *extlen, int *ext) Get grid template extension information. int g2c_get_msg (int g2cid, size_t skip_bytes, size_t max_bytes, size_t *bytes_to_msg, size_t *bytes_in_msg, unsigned char **cbuf) Search a file for the next GRIB1 or GRIB2 message, and read it, allocating space in memory to hold the message. int g2c_get_pds_template (int pds_template_num, int *maplen, int *map, int *needext) Get PDS template information. int g2c_get_pds_template_extension (int pds_template_num, int *g2c_template, int *extlen, int *ext) Get pds template extension information. int g2c_get_pdt_len (int pds_template_num, int *maplen) Get initial length (number of entries) in static part of PDS template. int g2c_get_prod (int g2cid, int msg_num, int prod_num, int *num_data_points, float *data) Read the data for a product. int g2c_inq (int g2cid, int *num_msg) Learn about a GRIB2 file. int g2c_inq_dim (int g2cid, int msg_num, int prod_num, int dim_num, size_t *len, char *name, float *val) Learn about the one of the dimensions of a GRIB2 product. int g2c_inq_dim_info (int g2cid, int msg_num, int prod_num, int dim_num, size_t *len, char *name) Learn about the one of the dimensions of a GRIB2 product. int g2c_inq_msg (int g2cid, int msg_num, unsigned char *discipline, int *num_fields, int *num_local, short *center, short *subcenter, unsigned char *master_version, unsigned char *local_version) Learn about a GRIB2 message. int g2c_inq_msg_time (int g2cid, int msg_num, unsigned char *sig_ref_time, short *year, unsigned char *month, unsigned char *day, unsigned char *hour, unsigned char *minute, unsigned char *second) Learn about the date/time information in a GRIB2 message. int g2c_inq_prod (int g2cid, int msg_num, int prod_num, int *pds_template_len, long long int *pds_template, int *gds_template_len, long long int *gds_template, int *drs_template_len, long long int *drs_template) Inquire about a product. int g2c_jpcpackd (double *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a double array into a JPEG2000 code stream. int g2c_jpcpackf (float *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a float array into a JPEG2000 code stream. int g2c_jpcunpackd (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, double *fld) Unpack JPEG2000 compressed data into an array of doubles, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. int g2c_jpcunpackf (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, float *fld) Unpack JPEG2000 compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. int g2c_log_file (int g2cid) Print a summary of the contents of an open GRIB2 file. int g2c_open (const char *path, int mode, int *g2cid) Open an existing GRIB2 file. int g2c_open_index (const char *data_file, const char *index_file, int mode, int *g2cid) Open a GRIB2 file with the help of an index file. int g2c_open_index1 (const char *index_file) Open a GRIB1 index file and read the contents. int g2c_param_abbrev (int g2disc, int g2cat, int g2num, char *abbrev) Get NOAA abbreviation for a GRIB2 parameter. int g2c_param_all (int param_idx, int *g1ver, int *g1val, int *g2disc, int *g2cat, int *g2num, char *abbdrev) Return all the information about a parameter. int g2c_param_g1tog2 (int g1val, int g1ver, int *g2disc, int *g2cat, int *g2num) Translate GRIB1 parameter to GRIB2 parameter. int g2c_param_g2tog1 (int g2disc, int g2cat, int g2num, int *g1val, int *g1ver) Translate GRIB2 parameter to GRIB1 parameter. int g2c_pngpackd (double *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, int *lcpack) This subroutine packs up a double data field into PNG image format. int g2c_pngpackf (float *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, int *lcpack) This subroutine packs up a float data field into PNG image format. int g2c_pngunpackd (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, double *fld) This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010. int g2c_pngunpackf (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, float *fld) This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010. int g2c_seekmsg (int g2cid, size_t skip, size_t *offset, size_t *msglen) Search a file for the next GRIB2 Message. int g2c_set_log_level (int new_level) Use this to set the global log level. const char * g2c_strerror (int g2cerr) Given an error code, return an error message. int g2c_unpack7 (unsigned char *cgrib, int igdsnum, int gds_tmpl_len, long long int *gdstmpl, int idrsnum, int drs_tmpl_len, long long int *drstmpl, int ndpts, float *fld) This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. int g2c_write_index (int g2cid, int mode, const char *index_file) Create an index file from a GRIB2 file, just like those created by the grb2index utility. void seekgb (FILE *lugb, g2int iseek, g2int mseek, g2int *lskip, g2int *lgrib) Search a file for the next GRIB Message.</p><h2>Detailed Description</h2>
<p>Header file for NCEPLIBS-g2c library.</p>

 <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-25 Gilbert Initial 2009-01-14 Vuong Changed struct template to gtemplate 2021-11-9 Ed Hartnett Moved many prototypes to new internal header <b>grib2_int.h</b>. 2022-04-15 Ed Hartnett Added error codes related to JPEG. 2022-08-15 Ed Hartnett Added compression functions for double. 2023-09-10 Eric Engle Added AEC compression.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-25</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition in file <b>grib2.h</b>.</p>  <h2>struct gribfield</h2>
<p>Struct for GRIB2 field.</p>
<p>Definition at line <b>45</b> of file <b>grib2.h</b>.</p>
<p><b>Data Fields:</b></p>
<p><b>g2int</b> * <i>bmap</i> Integer array containing decoded bitmap, if ibmap=0 or ibap=254.
<br/>
Otherwise NULL.
</p><p>float * <i>coord_list</i> Array containing floating point values intended to document the vertical discretisation associated to model data on hybrid coordinate vertical levels (part of Section 4). <br/>
</p>
<p><b>g2int</b> <i>discipline</i> Message Discipline (see Table 0.0). <br/>
</p>
<p><b>g2int</b> <i>expanded</i> Logical value indicating whether the data field was expanded to the grid in the case where a bit-map is present. <br/> If true, the data points in fld match the grid points and zeros were inserted at grid points where data was bit-mapped out. If false, the data values in ld were not expanded to the grid and are just a consecutive array of data points corresponding to each value of &quot;1&quot; in bmap. <br/>
</p>
<p>float * <i>fld</i> Array of ndpts unpacked data points. <br/>
</p>
<p><b>g2int</b> <i>griddef</i> Source of grid definition (see Table 3.0).</p>

<dl> 
<dt>•</dt> 
<dd>0 Specified in Table 3.1.</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>1 Predetermined grid Defined by originating centre.</dd>
</dl>
<p><b>g2int</b> <i>ibmap</i> Bitmap indicator (see Table 6.0).</p>

<ul> <li>0 bitmap applies and is included in Section 6.</li> <li>1-253 = Predefined bitmap applies</li> <li>254 = Previously defined bitmap applies to this field</li> <li>255 = Bit map does not apply to this product.</li>
</ul>
<p><b>g2int</b> <i>idrtlen</i> Number of elements in idrtmpl. <br/>
</p>
<p><b>g2int</b> * <i>idrtmpl</i> Contains the data values for the Data Representation Template specified by idrtnum. <br/>
</p>
<p><b>g2int</b> <i>idrtnum</i> Data Representation Template Number (see Table 5.0). <br/>
</p>
<p><b>g2int</b> * <i>idsect</i> Contains the entries in the Identification Section (Section 1).</p>

<ul> <li>idsect[0] Identification of originating Centre (see Table 0). 7 is the identification for the US National Weather Service.</li> <li>idsect[1] Identification of originating Sub-centre. (See Table C).</li> <li>idsect[2] GRIB Master Tables Version Number (see Table 1.0).</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>0 Experimental</dd> 
<dt> •</dt> 
<dd>1 Initial operational version number</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>idsect[3] GRIB Local Tables Version Number (see Table 1.1).</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>0 Local tables not used</dd> 
<dt> •</dt> 
<dd>1-254 Number of local tables version used</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>idsect[4] Significance of Reference Time (See Table 1.2).</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>0 Analysis</dd> 
<dt> •</dt> 
<dd>1 Start of forecast</dd> 
<dt> •</dt> 
<dd>2 Verifying time of forecast</dd> 
<dt> •</dt> 
<dd>3 Observation time</dd>
</dl>
<ul> <li>idsect[5] Year (4 digits)</li> <li>idsect[6] Month</li> <li>idsect[7) Day</li> <li>idsect[8] Hour</li> <li>idsect[9] Minute</li> <li>idsect[10] Second</li> <li>idsect[11] Production status of processed data (see Table 1.3).</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>0 Operational products</dd> 
<dt> •</dt> 
<dd>1 Operational test products</dd> 
<dt> •</dt> 
<dd>2 Research products</dd> 
<dt> •</dt> 
<dd>3 Re-analysis products</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>idsect[12] Type of processed data (see Table 1.4).</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>0 Analysis products</dd> 
<dt> •</dt> 
<dd>1 Forecast products</dd> 
<dt> •</dt> 
<dd>2 Analysis and forecast products</dd> 
<dt> •</dt> 
<dd>3 Control forecast products</dd> 
<dt> •</dt> 
<dd>4 Perturbed forecast products</dd> 
<dt> •</dt> 
<dd>5 Control and perturbed forecast products</dd> 
<dt> •</dt> 
<dd>6 Processed satellite observations</dd> 
<dt> •</dt> 
<dd>7 Processed radar observations</dd>
</dl>
<p><b>g2int</b> <i>idsectlen</i> Number of elements in idsect. <br/>
</p>
<p><b>g2int</b> <i>ifldnum</i> Field number within GRIB message. <br/>
</p>
<p><b>g2int</b> <i>igdtlen</i> Number of elements in igdtmpl - i.e. <br/> number of entries in Grid Defintion Template. <br/>
</p>
<p><b>g2int</b> * <i>igdtmpl</i> Contains the data values for the Grid Definition Template specified by igdtnum. <br/>
</p>
<p><b>g2int</b> <i>igdtnum</i> Grid Definition Template Number (See Table 3.1). <br/>
</p>
<p><b>g2int</b> <i>interp_opt</i> Interpretation of list for optional points definition. <br/> (See Table 3.11). <br/>
</p>
<p><b>g2int</b> <i>ipdtlen</i> Number of elements in ipdtmpl - i.e. <br/> number of entries in Product Defintion Template. <br/>
</p>
<p><b>g2int</b> * <i>ipdtmpl</i> Contains the data values for the Product Definition Template specified by ipdtnum. <br/>
</p>
<p><b>g2int</b> <i>ipdtnum</i> Product Definition Template Number (see Table 4.0). <br/>
</p>
<p><b>g2int</b> * <i>list_opt</i> (Used if numoct_opt .ne. <br/> 0) This array contains the number of grid points contained in each row (or column) (part of Section 3). NULL if numoct_opt = 0. <br/>
</p>
<p>unsigned char * <i>local</i> Pointer to character array containing contents of Local Section 2, if included. <br/>
</p>
<p><b>g2int</b> <i>locallen</i> Length of array local. <br/>
</p>
<p><b>g2int</b> <i>ndpts</i> Number of data points unpacked and returned. <br/>
</p>
<p><b>g2int</b> <i>ngrdpts</i> Number of grid points in the defined grid. <br/>
</p>
<p><b>g2int</b> <i>num_coord</i> Number of values in array coord_list. <br/>
</p>
<p><b>g2int</b> <i>num_opt</i> (Used if numoct_opt .ne. <br/> 0) The number of entries in array ideflist - i.e. number of rows (or columns) for which optional grid points are defined. This value is set to zero, if numoct_opt=0. <br/>
</p>
<p><b>g2int</b> <i>numoct_opt</i> Number of octets needed for each additional grid points definition. <br/> Used to define number of points in each row (or column) for non-regular grids. = 0, if using regular grid. <br/>
</p>
<p><b>g2int</b> <i>unpacked</i> Logical value indicating whether the bitmap and data values were unpacked. <br/> If false, bmap and fld pointers are NULL. <br/>
</p>
<p><b>g2int</b> <i>version</i> GRIB edition number (2). <br/>
</p> <h2>Macro Definition Documentation</h2> <h3>#define G2_ADD_MSG_COMPLETE -2</h3>
<p>GRIB message already complete. Cannot add new section.</p>
<p>Definition at line <b>473</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, and <b>g2_gribend()</b>.</p> <h3>#define G2_ADD_MSG_INIT -1</h3>
<p>GRIB message was not initialized - call <b>g2_create()</b> first.</p>
<p>Definition at line <b>472</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, and <b>g2_gribend()</b>.</p> <h3>#define G2_ADDFIELD_BAD_BITMAP -8</h3>
<p>In <b>g2_addfield()</b> no bitmap in the GRIB message.</p>
<p>Definition at line <b>478</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>#define G2_ADDFIELD_BAD_DRT -7</h3>
<p>In <b>g2_addfield()</b> unsupported Data Representationi Template.</p>
<p>Definition at line <b>477</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>#define G2_ADDFIELD_BAD_GDS -6</h3>
<p>In <b>g2_addfield()</b> section 3 (GDS) not previously defined in message.</p>
<p>Definition at line <b>476</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>#define G2_ADDFIELD_BAD_GDT -9</h3>
<p>In <b>g2_addfield()</b> GDT of one of 5.50 through 5.53 required when using DRT 5.51.</p>
<p>Definition at line <b>479</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>#define G2_ADDFIELD_BAD_PDT -5</h3>
<p>In <b>g2_addfield()</b> could not find requested Product Definition Template.</p>
<p>Definition at line <b>475</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>#define G2_ADDFIELD_ERR -10</h3>
<p>In <b>g2_addfield()</b> error packing data field.</p>
<p>Definition at line <b>480</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>#define G2_ADDGRID_BAD_GDT -5</h3>
<p>In <b>g2_addgrid()</b> Could not find requested Grid Definition Template.</p>
<p>Definition at line <b>481</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addgrid()</b>.</p> <h3>#define G2_AEC_ENABLED 1</h3>
<p>Decoding/encoding AEC/CCSDS is enabled.</p>
<p>Definition at line <b>29</b> of file <b>grib2.h</b>.</p> <h3>#define G2_BAD_SEC -4</h3>
<p>Previous Section was unexpected.</p>
<p>Definition at line <b>462</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, and <b>g2_gribend()</b>.</p> <h3>#define G2_BAD_SEC_COUNTS -3</h3>
<p>Sum of Section byte counts doesn't add to total byte count.</p>
<p>Definition at line <b>474</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, and <b>g2_gribend()</b>.</p> <h3>#define G2_CREATE_GRIB_VERSION -1</h3>
<p>Wrong GRIB version for <b>g2_create()</b>, must be 2.</p>
<p>Definition at line <b>438</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_create()</b>.</p> <h3>#define G2_GETFLD_BAD_END 7</h3>
<p><b>g2_getfld()</b> didn't find &quot;7777&quot; at end of message.</p>
<p>Definition at line <b>450</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_BAD_SEC1 15</h3>
<p>Error in <b>g2_getfld()</b> unpacking section 1.</p>
<p>Definition at line <b>453</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_BAD_SEC2 16</h3>
<p>Error in <b>g2_getfld()</b> unpacking section 2.</p>
<p>Definition at line <b>454</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_BAD_SEC3 10</h3>
<p>Error in <b>g2_getfld()</b> unpacking section 3.</p>
<p>Definition at line <b>455</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_BAD_SEC4 11</h3>
<p>Error in <b>g2_getfld()</b> unpacking section 4.</p>
<p>Definition at line <b>456</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_BAD_SEC5 12</h3>
<p>Error in <b>g2_getfld()</b> unpacking section 5.</p>
<p>Definition at line <b>457</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_BAD_SEC6 13</h3>
<p>Error in <b>g2_getfld()</b> unpacking section 6.</p>
<p>Definition at line <b>458</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_BAD_SEC7 14</h3>
<p>Error in <b>g2_getfld()</b> unpacking section 7.</p>
<p>Definition at line <b>459</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_GRIB_VERSION 2</h3>
<p>Wrong GRIB version for <b>g2_getfld()</b>, must be 2.</p>
<p>Definition at line <b>446</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_INVAL 3</h3>
<p><b>g2_getfld()</b> data field request number was not positive.</p>
<p>Definition at line <b>447</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_INVAL_SEC 8</h3>
<p><b>g2_getfld()</b> encountered unrecognized section.</p>
<p>Definition at line <b>451</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_NO_BITMAP 17</h3>
<p>In <b>g2_getfld()</b> previous bitmap specified, yet none exists.</p>
<p>Definition at line <b>460</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_NO_DRT 9</h3>
<p>In <b>g2_getfld()</b>, Data Representation Template not implemented.</p>
<p>Definition at line <b>452</b> of file <b>grib2.h</b>.</p> <h3>#define G2_GETFLD_NO_GRIB 1</h3>
<p><b>g2_getfld()</b> can't find beginning characters &quot;GRIB&quot;.</p>
<p>Definition at line <b>445</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_WRONG_END 4</h3>
<p><b>g2_info()</b> found &quot;7777&quot; not where expected.</p>
<p>Definition at line <b>448</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GETFLD_WRONG_NFLDS 6</h3>
<p>In <b>g2_getfld()</b> message did not contain the requested number of data fields.</p>
<p>Definition at line <b>449</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>#define G2_GRIBEND_MSG_INIT -1</h3>
<p>In <b>g2_gribend()</b> GRIB message was not initialized - call <b>g2_create()</b> first.</p>
<p>Definition at line <b>461</b> of file <b>grib2.h</b>.</p> <h3>#define G2_INFO_BAD_END 5</h3>
<p><b>g2_info()</b> didn't find &quot;7777&quot; at end of message.</p>
<p>Definition at line <b>443</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_info()</b>.</p> <h3>#define G2_INFO_GRIB_VERSION 2</h3>
<p>Wrong GRIB version for <b>g2_info()</b>, must be 2.</p>
<p>Definition at line <b>440</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_info()</b>.</p> <h3>#define G2_INFO_INVAL_SEC 6</h3>
<p><b>g2_info()</b> found invalid section number.</p>
<p>Definition at line <b>444</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_info()</b>.</p> <h3>#define G2_INFO_NO_GRIB 1</h3>
<p><b>g2_info()</b> can't find beginning characters &quot;GRIB&quot;.</p>
<p>Definition at line <b>439</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_info()</b>.</p> <h3>#define G2_INFO_NO_SEC1 3</h3>
<p><b>g2_info()</b> can't find section 1.</p>
<p>Definition at line <b>441</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_info()</b>.</p> <h3>#define G2_INFO_WRONG_END 4</h3>
<p><b>g2_info()</b> found &quot;7777&quot; not where expected.</p>
<p>Definition at line <b>442</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_info()</b>.</p> <h3>#define G2_JASPER_DECODE -3</h3>
<p>In <b>dec_jpeg2000()</b> error decoding image with jasper.</p>
<p>Definition at line <b>486</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>int_dec_jpeg2000()</b>.</p> <h3>#define G2_JASPER_DECODE_COLOR -5</h3>
<p>In <b>dec_jpeg2000()</b> decoded image had multiple color components.</p>
<p>Definition at line <b>487</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>int_dec_jpeg2000()</b>.</p> <h3>#define G2_JASPER_ENCODE -3</h3>
<p>In <b>enc_jpeg2000()</b> error encoding image with jasper.</p>
<p>Definition at line <b>485</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>enc_jpeg2000()</b>.</p> <h3>#define G2_JASPER_INIT -2</h3>
<p>In <b>enc_jpeg2000()</b>/dec_jpeg2000() error initializing jasper library.</p>
<p>Definition at line <b>484</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>enc_jpeg2000()</b>, and <b>int_dec_jpeg2000()</b>.</p> <h3>#define G2_JPCUNPACK_MEM 1</h3>
<p>In <b>jpcunpack()</b> or other unpack function: out of memory.</p>
<p>Definition at line <b>482</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>jpcunpack()</b>, <b>pngunpack()</b>, and <b>simunpack()</b>.</p> <h3>#define G2_JPEG2000_ENABLED 1</h3>
<p>Decoding/encoding JPEG2000 is enabled.</p>
<p>Definition at line <b>28</b> of file <b>grib2.h</b>.</p> <h3>#define G2_NO_ERROR 0</h3>
<p>Function succeeded.</p>
<p>Definition at line <b>437</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_getfld()</b>, <b>g2_unpack1()</b>, <b>g2_unpack2()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack5()</b>, <b>g2_unpack6()</b>, <b>g2c_unpack7_int()</b>, <b>simunpack()</b>, and <b>specunpack()</b>.</p> <h3>#define G2_PNG_ENABLED 1</h3>
<p>Decoding/encoding PNG is enabled.</p>
<p>Definition at line <b>27</b> of file <b>grib2.h</b>.</p> <h3>#define G2_SPECUNPACK_TYPE -3</h3>
<p>In <b>specunpack()</b> Can't handle 64 or 128 bit floats.</p>
<p>Definition at line <b>483</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>specunpack()</b>.</p> <h3>#define G2_UNPACK3_BAD_GDT 5</h3>
<p>In <b>g2_unpack3()</b>, undefined Grid Definition Template.</p>
<p>Definition at line <b>465</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_unpack3()</b>.</p> <h3>#define G2_UNPACK4_BAD_PDT 5</h3>
<p>In <b>g2_unpack4()</b>, undefined Product Definition Template.</p>
<p>Definition at line <b>466</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_unpack4()</b>.</p> <h3>#define G2_UNPACK5_BAD_DRT 7</h3>
<p>In <b>g2_unpack5()</b>, undefined Data Representation Template.</p>
<p>Definition at line <b>467</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_unpack5()</b>.</p> <h3>#define G2_UNPACK6_BAD_BITMAP 4</h3>
<p>In <b>g2_unpack6()</b>, unrecognized pre-defined bit-map.</p>
<p>Definition at line <b>468</b> of file <b>grib2.h</b>.</p> <h3>#define G2_UNPACK7_BAD_DRT 4</h3>
<p>In <b>g2_unpack7()</b>, unrecognized Data Representation Template.</p>
<p>Definition at line <b>471</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>#define G2_UNPACK7_CORRUPT_SEC 7</h3>
<p>In <b>g2_unpack7()</b>, corrupt section 7.</p>
<p>Definition at line <b>469</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>#define G2_UNPACK7_WRONG_GDT 5</h3>
<p>In <b>g2_unpack7()</b>, need one of GDT 3.50 through 3.53 to decode DRT 5.51.</p>
<p>Definition at line <b>470</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>#define G2_UNPACK_BAD_SEC 2</h3>
<p>Bad section number in unpacking function.</p>
<p>Definition at line <b>463</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_unpack1()</b>, <b>g2_unpack2()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack5()</b>, <b>g2_unpack6()</b>, and <b>g2c_unpack7_int()</b>.</p> <h3>#define G2_UNPACK_NO_MEM 6</h3>
<p>Error allocating memory in unpack function.</p>
<p>Definition at line <b>464</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_unpack1()</b>, <b>g2_unpack2()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack5()</b>, <b>g2_unpack6()</b>, and <b>g2c_unpack7_int()</b>.</p> <h3>#define G2C_AEC_DRS_TEMPLATE_LEN 8</h3>
<p>Length of the idrstmpl array for AEC packing.</p>
<p>Definition at line <b>419</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_aecpackd()</b>, <b>g2c_aecpackf()</b>, <b>g2c_aecunpackd()</b>, and <b>g2c_aecunpackf()</b>.</p> <h3>#define G2C_BYTE 1</h3>
<p>signed 1 byte integer</p>
<p>Definition at line <b>260</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_byte()</b>.</p> <h3>#define G2C_CHAR 2</h3>
<p>ISO/ASCII character.</p>
<p>Definition at line <b>261</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_CLOBBER 0x0000</h3>
<p>Destroy existing file. Mode flag for g2c_create().</p>
<p>Definition at line <b>277</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>#define G2C_DOUBLE 6</h3>
<p>double precision floating point number</p>
<p>Definition at line <b>265</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_EAEC (-74)</h3>
<p>Error encoding/decoding AEC data.</p>
<p>Definition at line <b>516</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>aecpack_int()</b>.</p> <h3>#define G2C_EBADEND (-65)</h3>
<p>End of message in wrong place.</p>
<p>Definition at line <b>507</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_strerror()</b>.</p> <h3>#define G2C_EBADID (-55)</h3>
<p>Bad ID.</p>
<p>Definition at line <b>497</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>free_metadata()</b>, <b>g2c_close()</b>, <b>g2c_compare()</b>, <b>g2c_degrib2()</b>, <b>g2c_find_msg2()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_prod()</b>, <b>g2c_inq()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_log_file()</b>, <b>g2c_seekmsg()</b>, <b>g2c_strerror()</b>, <b>g2c_write_index()</b>, and <b>read_metadata()</b>.</p> <h3>#define G2C_EBADSECTION (-66)</h3>
<p>Invalid section number.</p>
<p>Definition at line <b>508</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>add_section()</b>, <b>g2c_open_index()</b>, <b>g2c_strerror()</b>, and <b>read_msg_metadata()</b>.</p> <h3>#define G2C_EBADTEMPLATE (-70)</h3>
<p>Template problem.</p>
<p>Definition at line <b>512</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_EBADTYPE (-73)</h3>
<p>Type not found.</p>
<p>Definition at line <b>515</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ECSV (-75)</h3>
<p>CSV error.</p>
<p>Definition at line <b>517</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>.</p> <h3>#define G2C_EFILE (-54)</h3>
<p>File I/O error.</p>
<p>Definition at line <b>496</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_add_file()</b>, <b>g2c_close()</b>, <b>g2c_degrib2()</b>, <b>g2c_file_io()</b>, <b>g2c_find_msg2()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_prod()</b>, <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, <b>g2c_seekmsg()</b>, <b>g2c_start_index1_record()</b>, <b>g2c_strerror()</b>, <b>g2c_write_index()</b>, <b>read_hdr_rec1()</b>, <b>read_hdr_rec2()</b>, and <b>read_msg_metadata()</b>.</p> <h3>#define G2C_EINVAL (-53)</h3>
<p>Invalid input.</p>
<p>Definition at line <b>495</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>find_available_g2cid()</b>, <b>g2c_add_file()</b>, <b>g2c_degrib2()</b>, <b>g2c_file_io()</b>, <b>g2c_find_desc_str()</b>, <b>g2c_find_msg2()</b>, <b>g2c_gbits_int()</b>, <b>g2c_get_grid_template_extension()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_pds_template_extension()</b>, <b>g2c_get_prod()</b>, <b>g2c_get_prod_sections()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, <b>g2c_param_all()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_rw_section6_metadata()</b>, <b>g2c_start_index1_record()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>g2c_strerror()</b>, <b>g2c_unpack7()</b>, and <b>g2c_write_index()</b>.</p> <h3>#define G2C_EJPEG (-67)</h3>
<p>Error encoding/decoding JPEG data.</p>
<p>Definition at line <b>509</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_strerror()</b>, and <b>jpcpack_int()</b>.</p> <h3>#define G2C_EMSG (-58)</h3>
<p>Error decoding GRIB message.</p>
<p>Definition at line <b>500</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_find_msg2()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_EMSGCOMPLETE (-51)</h3>
<p>GRIB message already complete.</p>
<p>Definition at line <b>493</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, <b>g2_gribend()</b>, <b>g2c_check_msg()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENAMETOOLONG (-52)</h3>
<p>Name too long.</p>
<p>Definition at line <b>494</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_add_file()</b>, <b>g2c_csv_init()</b>, <b>g2c_open_index()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOEND (-64)</h3>
<p>Cannot find end of GRIB message.</p>
<p>Definition at line <b>506</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOMEM (-57)</h3>
<p>Out of memory.</p>
<p>Definition at line <b>499</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>add_msg()</b>, <b>add_section()</b>, <b>aecunpack_int()</b>, <b>determine_dims()</b>, <b>g2c_csv_init()</b>, <b>g2c_find_msg2()</b>, <b>g2c_gbits_int()</b>, <b>g2c_get_grid_template_extension()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_pds_template_extension()</b>, <b>g2c_get_prod()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_rw_section6_metadata()</b>, <b>g2c_seekmsg()</b>, <b>g2c_strerror()</b>, <b>g2c_unpack7()</b>, <b>jpcunpack_int()</b>, <b>main()</b>, <b>pngunpack()</b>, and <b>pngunpack_int()</b>.</p> <h3>#define G2C_ENOMSG (-59)</h3>
<p>No GRIB message found.</p>
<p>Definition at line <b>501</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_get_msg()</b>, <b>g2c_get_prod()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_strerror()</b>, and <b>read_metadata()</b>.</p> <h3>#define G2C_ENOPARAM (-71)</h3>
<p>Parameter not found.</p>
<p>Definition at line <b>513</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_param_g1tog2()</b>, <b>g2c_param_g2tog1()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOPRODUCT (-72)</h3>
<p>Product not found.</p>
<p>Definition at line <b>514</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_get_prod()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_prod()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOSECTION (-63)</h3>
<p>Cannot find section.</p>
<p>Definition at line <b>505</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_compare()</b>, <b>g2c_degrib2()</b>, <b>g2c_get_prod()</b>, <b>g2c_get_prod_sections()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_prod()</b>, <b>g2c_rw_section1_metadata()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOTEMPLATE (-69)</h3>
<p>Template not found.</p>
<p>Definition at line <b>511</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_get_drs_template()</b>, <b>g2c_get_gdt_len()</b>, <b>g2c_get_grid_template()</b>, <b>g2c_get_grid_template_extension()</b>, <b>g2c_get_pds_template()</b>, <b>g2c_get_pds_template_extension()</b>, <b>g2c_get_pdt_len()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOTFOUND (-61)</h3>
<p>Table or entry not found.</p>
<p>Definition at line <b>503</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_find_desc_str()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOTGRIB (-50)</h3>
<p>GRIB header not found.</p>
<p>Definition at line <b>492</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, <b>g2_gribend()</b>, <b>g2c_check_msg()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_ENOTGRIB2 (-62)</h3>
<p>Not GRIB 2.</p>
<p>Definition at line <b>504</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_strerror()</b>.</p> <h3>#define G2C_EPNG (-68)</h3>
<p>Error encoding/decoding PNG data.</p>
<p>Definition at line <b>510</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_strerror()</b>, and <b>pngpack_int()</b>.</p> <h3>#define G2C_ERROR 1</h3>
<p>General error code, returned for some test errors.</p>
<p>Definition at line <b>491</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_compare()</b>, <b>g2c_degrib2()</b>, <b>g2c_find_msg2()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_prod()</b>, and <b>main()</b>.</p> <h3>#define G2C_ETOOMANYFILES (-56)</h3>
<p>Trying to open too many files.</p>
<p>Definition at line <b>498</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>find_available_g2cid()</b>, and <b>g2c_strerror()</b>.</p> <h3>#define G2C_EXML (-60)</h3>
<p>XML error.</p>
<p>Definition at line <b>502</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_strerror()</b>.</p> <h3>#define G2C_FLOAT 5</h3>
<p>single precision floating point number</p>
<p>Definition at line <b>264</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_INT 4</h3>
<p>signed 4 byte integer</p>
<p>Definition at line <b>263</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_int()</b>.</p> <h3>#define G2C_INT64 10</h3>
<p>signed 8-byte int</p>
<p>Definition at line <b>269</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_longlong()</b>.</p> <h3>#define G2C_JASPER_MAX_MEM</h3>
<p>Maximum size for the Jasper memory buffer.</p>
<p>Definition at line <b>432</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>int_dec_jpeg2000()</b>.</p> <h3>#define G2C_JPEG_DRS_TEMPLATE_LEN 7</h3>
<p>Length of the idrstmpl array for JPEG packing.</p>
<p>Definition at line <b>417</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_jpcpackd()</b>, <b>g2c_jpcpackf()</b>, <b>g2c_jpcunpackd()</b>, and <b>g2c_jpcunpackf()</b>.</p> <h3>#define G2C_LARGE_FILE_INDEX 0x0008</h3>
<p>Create a large file index. Mode flag for <b>g2c_write_index()</b>.</p>
<p>Definition at line <b>279</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_write_index()</b>, and <b>main()</b>.</p> <h3>#define G2C_MAX_DRS_TEMPLATE 11</h3>
<p>Maximum number of DRS templates.</p>
<p>Definition at line <b>296</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_get_drs_template()</b>, and <b>getdrsindex()</b>.</p> <h3>#define G2C_MAX_DRS_TEMPLATE_MAPLEN 18</h3>
<p>Maximum DRS template map length.</p>
<p>Definition at line <b>297</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_MAX_FILES 3</h3>
<p>Maximum number of open files.</p>
<p>Definition at line <b>273</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>find_available_g2cid()</b>, <b>free_metadata()</b>, <b>g2c_close()</b>, <b>g2c_compare()</b>, <b>g2c_degrib2()</b>, <b>g2c_get_prod()</b>, <b>g2c_inq()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, and <b>g2c_write_index()</b>.</p> <h3>#define G2C_MAX_GDS_TEMPLATE 38</h3>
<p>Maximum number of grid templates.</p>
<p>Definition at line <b>292</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_get_gdt_len()</b>, <b>g2c_get_grid_template()</b>, <b>g2c_get_grid_template_extension()</b>, and <b>getgridindex()</b>.</p> <h3>#define G2C_MAX_GDS_TEMPLATE_MAPLEN 28</h3>
<p>Maximum grid template map length.</p>
<p>Definition at line <b>293</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_rw_section3_metadata()</b>.</p> <h3>#define G2C_MAX_GRIB_CODE_LEN 20</h3>
<p>Maximum length of code.</p>
<p>Definition at line <b>424</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>, <b>g2c_find_desc()</b>, and <b>g2c_find_desc_str()</b>.</p> <h3>#define G2C_MAX_GRIB_DESC_LEN 512</h3>
<p>Maximum length of code description.</p>
<p>Definition at line <b>421</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>, <b>g2c_find_entry()</b>, and <b>g2c_log_section1()</b>.</p> <h3>#define G2C_MAX_GRIB_LEVEL_DESC_LEN 40</h3>
<p>Maximum length of level description.</p>
<p>Definition at line <b>423</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>.</p> <h3>#define G2C_MAX_GRIB_STATUS_LEN 40</h3>
<p>Maximum length of code status.</p>
<p>Definition at line <b>422</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>.</p> <h3>#define G2C_MAX_GRIB_TITLE_LEN 200</h3>
<p>Maximum length of code table title.</p>
<p>Definition at line <b>425</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>, <b>g2c_find_desc_str()</b>, and <b>g2c_find_table()</b>.</p> <h3>#define G2C_MAX_NAME 1024</h3>
<p>Maximum length of a name.</p>
<p>Definition at line <b>274</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>determine_dims()</b>, <b>g2c_add_file()</b>, <b>g2c_inq_dim()</b>, and <b>g2c_open_index()</b>.</p> <h3>#define G2C_MAX_NOAA_ABBREV_LEN 11</h3>
<p>Maximum length of a NOAA abbreviation of a parameter.</p>
<p>Definition at line <b>429</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_degrib2()</b>, <b>g2c_log_section()</b>, <b>g2c_param_abbrev()</b>, and <b>g2c_param_all()</b>.</p> <h3>#define G2C_MAX_NOAA_PARAM_LINE_LEN 120</h3>
<p>Maximum length of a line in the NOAA abbreviation CSV file.</p>
<p>Definition at line <b>430</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_MAX_NOAA_PARAMS 2000</h3>
<p>Maximum number of known parameters with NOAA abbreviations.</p>
<p>Definition at line <b>428</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_param_abbrev()</b>, <b>g2c_param_all()</b>, <b>g2c_param_g1tog2()</b>, and <b>g2c_param_g2tog1()</b>.</p> <h3>#define G2C_MAX_NUM_SECTIONS 1024</h3>
<p>Maximum number of sections that can be handled in one message.</p>
<p>Definition at line <b>426</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_MAX_PDS_TEMPLATE 102</h3>
<p>Maximum number of PDS templates.</p>
<p>Definition at line <b>294</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_get_pds_template()</b>, <b>g2c_get_pds_template_extension()</b>, <b>g2c_get_pdt_len()</b>, and <b>getpdsindex()</b>.</p> <h3>#define G2C_MAX_PDS_TEMPLATE_MAPLEN 50</h3>
<p>Maximum template map length.</p>
<p>Definition at line <b>295</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_rw_section4_metadata()</b>, and <b>g2c_rw_section5_metadata()</b>.</p> <h3>#define G2C_NOCLOBBER 0x0004</h3>
<p>Don't destroy existing file. Mode flag for g2c_create().</p>
<p>Definition at line <b>278</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_write_index()</b>.</p> <h3>#define G2C_NOERROR 0</h3>
<p>No error.</p>
<p>Definition at line <b>490</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>add_msg()</b>, <b>add_section()</b>, <b>aecpack_int()</b>, <b>aecunpack_int()</b>, <b>determine_dims()</b>, <b>find_available_g2cid()</b>, <b>format_level()</b>, <b>free_metadata()</b>, <b>g2c_add_file()</b>, <b>g2c_check_msg()</b>, <b>g2c_close()</b>, <b>g2c_compare()</b>, <b>g2c_csv_init()</b>, <b>g2c_degrib2()</b>, <b>g2c_file_io()</b>, <b>g2c_file_io_template()</b>, <b>g2c_find_desc_str()</b>, <b>g2c_find_msg2()</b>, <b>g2c_gbits_int()</b>, <b>g2c_get_datetime()</b>, <b>g2c_get_drs_template()</b>, <b>g2c_get_gdt_len()</b>, <b>g2c_get_grid_template()</b>, <b>g2c_get_grid_template_extension()</b>, <b>g2c_get_level_desc()</b>, <b>g2c_get_msg()</b>, <b>g2c_get_pds_template()</b>, <b>g2c_get_pds_template_extension()</b>, <b>g2c_get_pdt_len()</b>, <b>g2c_get_prod()</b>, <b>g2c_get_prod_sections()</b>, <b>g2c_inq()</b>, <b>g2c_inq_dim()</b>, <b>g2c_inq_msg()</b>, <b>g2c_inq_msg_time()</b>, <b>g2c_inq_prod()</b>, <b>g2c_log_file()</b>, <b>g2c_log_section()</b>, <b>g2c_log_section1()</b>, <b>g2c_open_index()</b>, <b>g2c_open_index1()</b>, <b>g2c_param_abbrev()</b>, <b>g2c_param_all()</b>, <b>g2c_param_g1tog2()</b>, <b>g2c_param_g2tog1()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_rw_section6_metadata()</b>, <b>g2c_seekmsg()</b>, <b>g2c_set_log_level()</b>, <b>g2c_start_index1_record()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>g2c_strerror()</b>, <b>g2c_write_index()</b>, <b>jpcpack_int()</b>, <b>jpcunpack_int()</b>, <b>pngpack_int()</b>, <b>read_hdr_rec1()</b>, <b>read_hdr_rec2()</b>, <b>read_metadata()</b>, and <b>read_msg_metadata()</b>.</p> <h3>#define G2C_NOWRITE 0x0000</h3>
<p>Set read-only access for <b>g2c_open()</b>.</p>
<p>Definition at line <b>275</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>#define G2C_PNG_DRS_TEMPLATE_LEN 5</h3>
<p>Length of the idrstmpl array for PNG packing.</p>
<p>Definition at line <b>418</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_pngpackd()</b>, <b>g2c_pngpackf()</b>, <b>g2c_pngunpackd()</b>, and <b>g2c_pngunpackf()</b>.</p> <h3>#define G2C_PNG_HEIGHT_MAX 100000</h3>
<p>Maximum height of PNG grid.</p>
<p>Definition at line <b>435</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>dec_png()</b>.</p> <h3>#define G2C_PNG_WIDTH_MAX 100000000</h3>
<p>Maximum width of PNG grid.</p>
<p>Definition at line <b>434</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>dec_png()</b>.</p> <h3>#define G2C_SECTION0_ARRAY_LEN 3</h3>
<p>Length of section 0 array.</p>
<p>Definition at line <b>414</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_SECTION0_BYTES 16</h3>
<p>Number of bytes in section 0.</p>
<p>Definition at line <b>282</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>read_msg_metadata()</b>.</p> <h3>#define G2C_SECTION0_LEN 3</h3>
<p>Length of section 0 array.</p>
<p>Definition at line <b>288</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_SECTION1_ARRAY_LEN 13</h3>
<p>Length of section 1 array.</p>
<p>Definition at line <b>415</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_SECTION1_BYTES 21</h3>
<p>Number of bytes in section 1 (not including reserved, optional data at the end of the section).</p>
<p>Definition at line <b>286</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_rw_section1_metadata()</b>.</p> <h3>#define G2C_SECTION1_LEN 13</h3>
<p>Length of section 1 array.</p>
<p>Definition at line <b>289</b> of file <b>grib2.h</b>.</p> <h3>#define G2C_SHORT 3</h3>
<p>signed 2 byte integer</p>
<p>Definition at line <b>262</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_short()</b>.</p> <h3>#define G2C_UBYTE 7</h3>
<p>unsigned 1 byte int</p>
<p>Definition at line <b>266</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_ubyte()</b>.</p> <h3>#define G2C_UINT 9</h3>
<p>unsigned 4-byte int</p>
<p>Definition at line <b>268</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_uint()</b>.</p> <h3>#define G2C_UINT64 11</h3>
<p>unsigned 8-byte int</p>
<p>Definition at line <b>270</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_ulonglong()</b>.</p> <h3>#define G2C_USHORT 8</h3>
<p>unsigned 2-byte int</p>
<p>Definition at line <b>267</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>, and <b>g2c_file_io_ushort()</b>.</p> <h3>#define G2C_VERSION '2.3.0'</h3>
<p>Current version of NCEPLIBS-g2c library.</p>
<p>Definition at line <b>25</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>#define G2C_WRITE 0x0001</h3>
<p>Set read-write access for <b>g2c_open()</b>.</p>
<p>Definition at line <b>276</b> of file <b>grib2.h</b>.</p>
<p>Referenced by <b>g2c_add_file()</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef float <b>g2float</b></h3>
<p>Float type. This typedef is provided for backward compatibility and is not used by the library any more. Use float in new code.</p>
<p>Definition at line <b>40</b> of file <b>grib2.h</b>.</p> <h3>typedef int64_t <b>g2int</b></h3>
<p>Long integer type.</p>
<p>Definition at line <b>32</b> of file <b>grib2.h</b>.</p> <h3>typedef uint64_t <b>g2intu</b></h3>
<p>Unsigned long integer type. This typedef is provided for backward compatibility and is not used by the library any more.</p>
<p>Definition at line <b>36</b> of file <b>grib2.h</b>.</p> <h3>typedef struct gribfield gribfield</h3>
<p>Struct for GRIB field.</p>
<p>Definition at line <b>221</b> of file <b>grib2.h</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_addfield (unsigned char * cgrib, <b>g2int</b> ipdsnum, <b>g2int</b> * ipdstmpl, float * coordlist, <b>g2int</b> numcoord, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, float * fld, <b>g2int</b> ngrdpts, <b>g2int</b> ibmap, <b>g2int</b> * bmap)</h3>
<p>Pack sections 4 through 7 and adds them to a GRIB2 message. They are:</p>
<dl> 
<dt>4.</dt> 
<dd>Product Definition Section</dd> 
<dt>5.</dt> 
<dd>Data Representation Section</dd> 
<dt>6.</dt> 
<dd>Bit-Map Section</dd> 
<dt>7.</dt> 
<dd>Data Section</dd>
</dl>
<p>This routine is used with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message. Function <b>g2_create()</b> must be called first to initialize a new GRIB2 message. Function <b>g2_addgrid()</b> must be called after <b>g2_create()</b> and before this routine to add the appropriate grid description to the GRIB2 message. A call to <b>g2_gribend()</b> is required to complete GRIB2 message after all fields have been added.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-11-05 Gilbert Initial 2002-12-23 Gilbert Added complex spherical harmonic packing 2003-08-27 Gilbert Added support for new templates using PNG and JPEG2000 algorithms/templates. 2004-11-29 Gilbert JPEG2000 now can use WMO Template 5.40 PNG can use WMO Template 5.41. Added packing algorithm check. 2005-05-10 Gilbert Imposed minimum size on cpack. 2009-01-14 Vuong Changed structure name template to gtemplate 2023-09-08 Engle Added support for new template, 5.42, using CCSDS compression (libaec).</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array that contains the GRIB2 message to which sections 4 through 7 should be added. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>ipdsnum</i> Product Definition Template Number (see Code Table 4.0).
<br/>
<i>ipdstmpl</i> Contains the data values for the Product Definition Template specified by ipdsnum.
<br/>
<i>coordlist</i> Array containg floating point values intended to document the vertical discretisation associated to model data on hybrid coordinate vertical levels.
<br/>
<i>numcoord</i> number of values in array coordlist.
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>idrstmpl</i> The data values for the Data Representation Template specified by idrsnum. Note that some values in this template (eg. reference values, number of bits, etc...) may be changed by the data packing algorithms. Use this to specify scaling factors and order of spatial differencing, if desired.
<br/>
<i>fld</i> Array of data points to pack.
<br/>
<i>ngrdpts</i> Number of data points in grid. i.e. size of fld and bmap.
<br/>
<i>ibmap</i> Bitmap indicator (see Code Table 6.0)</p><ul> <li>0 = bitmap applies and is included in Section 6.</li> <li>1-253 = Predefined bitmap applies.</li> <li>254 = Previously defined bitmap applies to this field.</li> <li>255 = Bit map does not apply to this product.</li>
</ul>
<p><i>bmap</i> Integer array containing bitmap to be added (if ibmap = 0).</p> <p><b>Returns</b></p> <ul> <li>&gt; 0 Current size of updated GRIB2 message</li> <li><b>G2_ADD_MSG_INIT</b> GRIB message was not initialized. Need to call routine <b>g2_create()</b> first.</li> <li><b>G2_ADD_MSG_COMPLETE</b> GRIB message already complete. Cannot add new section.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count.</li> <li><b>G2_BAD_SEC</b> Previous Section was not 3 or 7.</li> <li><b>G2_ADDFIELD_BAD_PDT</b> Could not find requested Product Definition Template.</li> <li><b>G2_ADDFIELD_BAD_GDS</b> Section 3 (GDS) not previously defined in message.</li> <li><b>G2_ADDFIELD_BAD_DRT</b> Tried to use unsupported Data Representationi Template.</li> <li><b>G2_ADDFIELD_BAD_BITMAP</b> Specified use of a previously defined bitmap, but one does not exist in the GRIB message.</li> <li><b>G2_ADDFIELD_BAD_GDT</b> GDT of one of 5.50 through 5.53 required to pack field using DRT 5.51.</li> <li><b>G2_ADDFIELD_ERR</b> Error packing data field.</li>
</ul> <p><b>Note</b></p>
<p>Note that the Sections 4 through 7 can only follow Section 3 or Section 7 in a GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-05</p>
<p>Definition at line <b>100</b> of file <b>g2_addfield.c</b>.</p>
<p>References <b>aecpack()</b>, <b>cmplxpack()</b>, <b>gtemplate::ext</b>, <b>gtemplate::extlen</b>, <b>extpdstemplate()</b>, <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_ADDFIELD_BAD_BITMAP</b>, <b>G2_ADDFIELD_BAD_DRT</b>, <b>G2_ADDFIELD_BAD_GDS</b>, <b>G2_ADDFIELD_BAD_GDT</b>, <b>G2_ADDFIELD_BAD_PDT</b>, <b>G2_ADDFIELD_ERR</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, <b>getdim()</b>, <b>getdrstemplate()</b>, <b>getpdstemplate()</b>, <b>getpoly()</b>, <b>jpcpack()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, <b>mkieee()</b>, <b>gtemplate::needext</b>, <b>pngpack()</b>, <b>sbit()</b>, <b>sbits()</b>, <b>simpack()</b>, and <b>specpack()</b>.</p> <h3><b>g2int</b> g2_addgrid (unsigned char * cgrib, <b>g2int</b> * igds, <b>g2int</b> * igdstmpl, <b>g2int</b> * ideflist, <b>g2int</b> idefnum)</h3>
<p>Packs a Grid Definition Section (Section 3) and adds it to a GRIB2 message. This function is used with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message. <b>g2_create()</b> must be called first to initialize a new GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array that contains the GRIB2 message to which section should be added. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>igds</i> Contains information needed for GRIB Grid Definition Section 3. Must be dimensioned &gt;= 5.</p><ul> <li>igds[0] Source of grid definition (see Code Table 3.0).</li> <li>igds[1] Number of grid points in the defined grid.</li> <li>igds[2] Number of octets needed for each additional grid points definition. Used to define number of points in each row (or column) for non-regular grids. = 0, if using regular grid.</li> <li>igds[3] Interpretation of list for optional points definition. (See Code Table 3.11).</li> <li>igds[4] Grid Definition Template Number (See Code Table 3.1).</li>
</ul>
<p><i>igdstmpl</i> Contains the data values for the specified Grid Definition Template (igds[4]). Each element of this integer array contains an entry (in the order specified) of Grid Defintion Template. <br/> <i>ideflist</i> (Used if igds[2] != 0) This array contains the number of grid points contained in each row (or column). <br/> <i>idefnum</i> (Used if igds[2] != 0) The number of entries in array ideflist. i.e. number of rows (or columns) for which optional grid points are defined.</p> <p><b>Returns</b></p> <ul> <li>&gt; 0 Current size of updated GRIB2 message</li> <li><b>G2_ADD_MSG_INIT</b> GRIB message was not initialized. Need to call routine gribcreate first.</li> <li><b>G2_ADD_MSG_COMPLETE</b> GRIB message already complete. Cannot add new section.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count</li> <li><b>G2_BAD_SEC</b> Previous Section was not 1, 2 or 7.</li> <li><b>G2_ADDGRID_BAD_GDT</b> Could not find requested Grid Definition Template.</li>
</ul> <p><b>Note</b></p>
<p>The Grid Def Section (Section 3) can only follow Section 1, 2 or Section 7 in a GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-11-01</p>
<p>Definition at line <b>66</b> of file <b>g2_addgrid.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extgridtemplate()</b>, <b>gtemplate::extlen</b>, <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_ADDGRID_BAD_GDT</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, <b>getgridtemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, <b>gtemplate::needext</b>, <b>sbit()</b>, and <b>sbits()</b>.</p> <h3><b>g2int</b> g2_addlocal (unsigned char * cgrib, unsigned char * csec2, <b>g2int</b> lcsec2)</h3>
<p>Adds a Local Use Section (Section 2) to a GRIB2 message. This function is used with routines <b>g2_create()</b>, <b>g2_addgrid()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array that contains the GRIB2 message to which section 2 should be added. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>csec2</i> Character array containing information to be added in Section 2.
<br/>
<i>lcsec2</i> Number of bytes of character array csec2 to be added to Section 2.</p>
<p><b>Returns</b></p>
<p>&gt; 0 = Current size of updated GRIB2 message.</p>
<ul> <li><b>G2_ADD_MSG_INIT</b> GRIB message was not initialized. Need to call routine gribcreate first.</li> <li><b>G2_ADD_MSG_COMPLETE</b> GRIB message already complete. Cannot add new section.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count.</li> <li><b>G2_BAD_SEC</b> Previous Section was not 1 or 7.</li>
</ul>
<p><b>Note</b></p>
<p>The Local Use Section (Section 2) can only follow Section 1 or Section 7 in a GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-11-01</p>
<p>Definition at line <b>41</b> of file <b>g2_addlocal.c</b>.</p>
<p>References <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, and <b>sbit()</b>.</p> <h3><b>g2int</b> g2_create (unsigned char * cgrib, <b>g2int</b> * listsec0, <b>g2int</b> * listsec1)</h3>
<p>Initialize a new GRIB2 message and pack GRIB2 Section 0 (Indicator Section) and Section 1 (Identification Section). This routine is used with routines <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message. <b>g2_create()</b> must be called first to initialize a new GRIB2 message. A call to <b>g2_gribend()</b> is required to complete GRIB2 message after all fields have been added.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Character array to contain the GRIB2 message. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>listsec0</i> Contains information needed for GRIB Indicator Section 0. Must be dimensioned &gt;= 2.</p><ul> <li>listsec0[0] Discipline-GRIB Master Table Number ([Code Table 0.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table0-0.shtml)).</li> <li>listsec0[1] GRIB Edition Number (currently 2).</li>
</ul>
<p><i>listsec1</i> Contains information needed for GRIB Identification Section 1. Must be dimensioned &gt;= 13.</p>
<ul> <li>listsec1[0] Id of orginating centre ([Table 0] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/table0.html)).</li> <li>listsec1[1] Id of orginating sub-centre ([Table C] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/tablec.html)).</li> <li>listsec1[2] GRIB Master Tables Version Number ([Table 1.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-0.shtml)).</li> <li>listsec1[3] GRIB Local Tables Version Number ([Table 1.1] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-1.shtml)).</li> <li>listsec1[4] Significance of Reference Time ([Table 1.2] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-2.shtml))</li> <li>listsec1[5] Reference Time - Year (4 digits)</li> <li>listsec1[6] Reference Time - Month</li> <li>listsec1[7] Reference Time - Day</li> <li>listsec1[8] Reference Time - Hour</li> <li>listsec1[9] Reference Time - Minute</li> <li>listsec1[10] Reference Time - Second</li> <li>listsec1[11] Production status of data ([Table 1.3] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-3.shtml)).</li> <li>listsec1[12] Type of processed data ([Table 1.4] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-4.shtml)).</li>
</ul> <p><b>Returns</b></p> <ul> <li>&gt; 0 Current size of new GRIB2 message</li> <li><b>G2_CREATE_GRIB_VERSION</b> Tried to use for version other than GRIB Edition 2</li>
</ul> <p>This routine is intended for use with routines <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>68</b> of file <b>g2_create.c</b>.</p>
<p>References <b>G2_CREATE_GRIB_VERSION</b>, <b>LENSEC0</b>, <b>MAPSEC1LEN</b>, and <b>sbit()</b>.</p> <h3>void g2_free (<b>gribfield</b> * gfld)</h3>
<p>Free memory that was allocated for struct <b>gribfield</b>.</p>
<p><b>Parameters</b></p>
<p><i>gfld</i> pointer to <b>gribfield</b> structure (defined in include file <b>grib2.h</b>) returned from routine <b>g2_getfld()</b>.</p>
<p><b>Note</b></p>
<p>This routine must be called to free up memory used by the decode routine, <b>g2_getfld()</b>, when user no longer needs to reference this data.</p>
<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>23</b> of file <b>g2_free.c</b>.</p>
<p>References <b>gribfield::bmap</b>, <b>gribfield::coord_list</b>, <b>gribfield::fld</b>, <b>gribfield::idrtmpl</b>, <b>gribfield::idsect</b>, <b>gribfield::igdtmpl</b>, <b>gribfield::ipdtmpl</b>, <b>gribfield::list_opt</b>, and <b>gribfield::local</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3><b>g2int</b> g2_getfld (unsigned char * cgrib, <b>g2int</b> ifldnum, <b>g2int</b> unpack, <b>g2int</b> expand, <b>gribfield</b> ** gfld)</h3>
<p>Return all the metadata, template values, bit-map (if applicable), and the unpacked data for a data field. All of the information returned is stored in a <b>gribfield</b> structure, which is defined in file <b>grib2.h</b>. Users of this routine will need to include <b>grib2.h</b> in their source code that calls this routine.</p>

<p>Since there can be multiple data fields packed into a GRIB2 message, the calling routine indicates which field is being requested with the ifldnum argument.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-28 Gilbert Initial 2013-08-08 Vuong Free up memory in array igds - free(igds)</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Character pointer to the GRIB2 message.
<br/>
<i>ifldnum</i> Specifies which field in the GRIB2 message to return. The first field is number 1, Fortran style.
<br/>
<i>unpack</i> Boolean value indicating whether to unpack bitmap/data field.</p><ul> <li>1 unpack bitmap (if present) and data values.</li> <li>0 do not unpack bitmap and data values.</li>
</ul>
<p><i>expand</i> Boolean value indicating whether the data points should be expanded to the correspond grid, if a bit-map is present. This argument is ignored if unpack == 0 OR if the returned field does not contain a bit-map.</p>
<ul> <li>1 if possible, expand data field to grid, inserting zero values at gridpoints that are bitmapped out. (SEE REMARKS2)</li> <li>0 do not expand data field, leaving it an array of consecutive data points for each &quot;1&quot; in the bitmap.</li>
</ul>
<p><i>gfld</i> pointer to structure <b>gribfield</b> containing all decoded data for the data field.</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> no error</li> <li><b>G2_GETFLD_NO_GRIB</b> Beginning characters &quot;GRIB&quot; not found.</li> <li><b>G2_GETFLD_GRIB_VERSION</b> GRIB message is not Edition 2.</li> <li><b>G2_GETFLD_INVAL</b> The data field request number was not positive.</li> <li><b>G2_GETFLD_WRONG_END</b> End string &quot;7777&quot; found, but not where expected.</li> <li><b>G2_GETFLD_WRONG_NFLDS</b> GRIB message did not contain the requested number of data fields.</li> <li><b>G2_GETFLD_BAD_END</b> End string &quot;7777&quot; not found at end of message.</li> <li><b>G2_GETFLD_INVAL_SEC</b> Unrecognized Section encountered.</li> <li><b>G2_GETFLD_NO_DRT</b> Data Representation Template 5.NN not yet implemented.</li> <li><b>G2_GETFLD_BAD_SEC1</b> Error unpacking Section 1.</li> <li><b>G2_GETFLD_BAD_SEC2</b> Error unpacking Section 2.</li> <li><b>G2_GETFLD_BAD_SEC3</b> Error unpacking Section 3.</li> <li><b>G2_GETFLD_BAD_SEC4</b> Error unpacking Section 4.</li> <li><b>G2_GETFLD_BAD_SEC5</b> Error unpacking Section 5.</li> <li><b>G2_GETFLD_BAD_SEC6</b> Error unpacking Section 6.</li> <li><b>G2_GETFLD_BAD_SEC7</b> Error unpacking Section 7.</li> <li><b>G2_GETFLD_NO_BITMAP</b> Previous bitmap specified, yet none exists.</li>
</ul> <p><b>Note</b></p>
<p>Struct <b>gribfield</b> is allocated by this routine and it also contains pointers to many arrays of data that were allocated during decoding. Users are encouraged to free up this memory, when it is no longer needed, by an explicit call to routine <b>g2_free()</b>.</p> <h3>Example:</h3>
<pre>#include &quot;grib2.h&quot;
gribfield *gfld;
ret=g2_getfld(cgrib,1,1,1,&amp;gfld);
  ...
g2_free(gfld);</pre>
<p>Routine <b>g2_info()</b> can be used to first determine how many data fields exist in a given GRIB message.</p>

<p><b>Note</b></p>
<p>It may not always be possible to expand a bit-mapped data field. If a pre-defined bit-map is used and not included in the GRIB2 message itself, this routine would not have the necessary information to expand the data. In this case, gfld-&gt;expanded would would be set to 0 (false), regardless of the value of input argument expand.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>93</b> of file <b>g2_getfld.c</b>.</p>
<p>References <b>gribfield::bmap</b>, <b>gribfield::coord_list</b>, <b>gribfield::discipline</b>, <b>gribfield::expanded</b>, <b>gribfield::fld</b>, <b>g2_free()</b>, <b>G2_GETFLD_BAD_END</b>, <b>G2_GETFLD_BAD_SEC1</b>, <b>G2_GETFLD_BAD_SEC2</b>, <b>G2_GETFLD_BAD_SEC3</b>, <b>G2_GETFLD_BAD_SEC4</b>, <b>G2_GETFLD_BAD_SEC5</b>, <b>G2_GETFLD_BAD_SEC6</b>, <b>G2_GETFLD_BAD_SEC7</b>, <b>G2_GETFLD_GRIB_VERSION</b>, <b>G2_GETFLD_INVAL</b>, <b>G2_GETFLD_INVAL_SEC</b>, <b>G2_GETFLD_NO_BITMAP</b>, <b>G2_GETFLD_NO_GRIB</b>, <b>G2_GETFLD_WRONG_END</b>, <b>G2_GETFLD_WRONG_NFLDS</b>, <b>G2_NO_ERROR</b>, <b>g2_unpack1()</b>, <b>g2_unpack2()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack5()</b>, <b>g2_unpack6()</b>, <b>g2_unpack7()</b>, <b>gbit()</b>, <b>gribfield::griddef</b>, <b>gribfield::ibmap</b>, <b>gribfield::idrtlen</b>, <b>gribfield::idrtmpl</b>, <b>gribfield::idrtnum</b>, <b>gribfield::idsect</b>, <b>gribfield::idsectlen</b>, <b>gribfield::ifldnum</b>, <b>gribfield::igdtlen</b>, <b>gribfield::igdtmpl</b>, <b>gribfield::igdtnum</b>, <b>gribfield::interp_opt</b>, <b>gribfield::ipdtlen</b>, <b>gribfield::ipdtmpl</b>, <b>gribfield::ipdtnum</b>, <b>gribfield::list_opt</b>, <b>gribfield::local</b>, <b>gribfield::locallen</b>, <b>gribfield::ndpts</b>, <b>gribfield::ngrdpts</b>, <b>gribfield::num_coord</b>, <b>gribfield::num_opt</b>, <b>gribfield::numoct_opt</b>, <b>gribfield::unpacked</b>, and <b>gribfield::version</b>.</p> <h3><b>g2int</b> g2_gribend (unsigned char * cgrib)</h3>
<p>Finalize a GRIB2 message after all grids and fields have been added. This function adds the End Section (&quot;7777&quot;) to the end of the GRIB message and calculates the length and stores it in the appropriate place in Section 0. This routine is used with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_addfield()</b> to create a complete GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array containing all the data sections added be previous calls to <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_addfield()</b>. After function is called, contains the finalized GRIB2 message.</p>
<p><b>Returns</b></p> <ul> <li>&gt; 0 Length of the final GRIB2 message in bytes.</li> <li><b>G2_GRIBEND_MSG_INIT</b> GRIB message was not initialized - call <b>g2_create()</b> first.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count.</li> <li><b>G2_BAD_SEC</b> Previous Section was not 7.</li>
</ul> <p><b>Note</b></p>
<p>This routine is intended for use with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_addfield()</b> to create a complete GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>40</b> of file <b>g2_gribend.c</b>.</p>
<p>References <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, and <b>sbit()</b>.</p> <h3><b>g2int</b> g2_info (unsigned char * cgrib, <b>g2int</b> * listsec0, <b>g2int</b> * listsec1, <b>g2int</b> * numfields, <b>g2int</b> * numlocal)</h3>
<p>Search through a GRIB2 message and return the number of gridded fields found in the message and the number (and maximum size) of Local Use Sections. Other checks are performed to see if the message is a valid GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Pointer to a buffer containing the GRIB2 message.
<br/>
<i>listsec0</i> Pointer to an array that gets the information decoded from GRIB Indicator Section 0. Must be allocated with &gt;= 3 elements (see <b>G2C_SECTION0_LEN</b>).</p><ul> <li>listsec0(0) Discipline-GRIB Master Table Number ([Code Table 0.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table0-0.shtml)).</li> <li>listsec0[1] GRIB Edition Number (currently 2).</li> <li>listsec0[2] Length of GRIB message.</li>
</ul>
<p><i>listsec1</i> Pointer to an array that gets the information read from GRIB Identification Section 1. Must be allocated with &gt;= 13 elements (see <b>G2C_SECTION1_LEN</b>).</p>
<ul> <li>listsec1[0] Id of orginating centre ([Table 0] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/table0.html)).</li> <li>listsec1[1] Id of orginating sub-centre ([Table C] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/tablec.html)).</li> <li>listsec1[2] GRIB Master Tables Version Number ([Table 1.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-0.shtml)).</li> <li>listsec1[3] GRIB Local Tables Version Number ([Table 1.1] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-1.shtml)).</li> <li>listsec1[4] Significance of Reference Time ([Table 1.2] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-1.shtml))</li> <li>listsec1[5] Reference Time - Year (4 digits)</li> <li>listsec1[6] Reference Time - Month</li> <li>listsec1[7] Reference Time - Day</li> <li>listsec1[8] Reference Time - Hour</li> <li>listsec1[9] Reference Time - Minute</li> <li>listsec1[10] Reference Time - Second</li> <li>listsec1[11] Production status of data ([Table 1.3] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-3.shtml)).</li> <li>listsec1[12] Type of processed data ([Table 1.4] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-4.shtml)).</li>
</ul>
<p><i>numfields</i> A pointer that gets the number of gridded fields found in the GRIB message. That is, the number of occurences of Sections 4 - 7. <br/> <i>numlocal</i> A pointer that gets the number of Local Use Sections (section 2) found in the GRIB message.</p> <p><b>Returns</b></p>
<p>0 for success, otherwise:</p><ul> <li><b>G2_INFO_NO_GRIB</b> Beginning characters &quot;GRIB&quot; not found.</li> <li><b>G2_INFO_GRIB_VERSION</b> GRIB message is not Edition 2.</li> <li><b>G2_INFO_NO_SEC1</b> Could not find Section 1, where expected.</li> <li><b>G2_INFO_WRONG_END</b> End string &quot;7777&quot; found, but not where expected.</li> <li><b>G2_INFO_BAD_END</b> End string &quot;7777&quot; not found at end of message.</li> <li><b>G2_INFO_INVAL_SEC</b> Invalid section number found.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>70</b> of file <b>g2_info.c</b>.</p>
<p>References <b>G2_INFO_BAD_END</b>, <b>G2_INFO_GRIB_VERSION</b>, <b>G2_INFO_INVAL_SEC</b>, <b>G2_INFO_NO_GRIB</b>, <b>G2_INFO_NO_SEC1</b>, <b>G2_INFO_WRONG_END</b>, <b>gbit()</b>, and <b>LOG</b>.</p> <h3><b>g2int</b> g2_unpack1 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> ** ids, <b>g2int</b> * idslen)</h3>
<p>Unpacks Section 1 - Identification Section of a GRIB2 message.</p>
<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 1 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset for the beginning of Section 1 in cgrib.
<br/>
<i>ids</i> Pointer that gets an array which contians the information read from Section 1, the Identification section. This array is allocated by this function, and must be freed by caller (using <b>g2_free()</b>).</p><ul> <li>ids[0] Identification of originating Centre (see Table 0).</li> <li>ids[1] Identification of originating Sub-centre (see Table C).</li> <li>ids[2] GRIB Master Tables Version Number (see Table 1.0).</li> <li>ids[3] GRIB Local Tables Version Number (see Table 1.1).</li> <li>ids[4] Significance of Reference Time (see Table 1.2).</li> <li>ids[5] Year (4 digits)</li> <li>ids[6] Month</li> <li>ids[7] Day</li> <li>ids[8] Hour</li> <li>ids[9] Minute</li> <li>ids[10] Second</li> <li>ids[11] Production status of processed data (see Table 1.3).</li> <li>ids[12] Type of processed data (see Table 1.4).</li>
</ul>
<p><i>idslen</i> Number of elements in ids.</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed is not section 1.</li> <li><b>G2_UNPACK_NO_MEM</b> memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>55</b> of file <b>g2_unpack1.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, and <b>gbit()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3><b>g2int</b> g2_unpack2 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> * lencsec2, unsigned char ** csec2)</h3>
<p>Unpack Section 2 (Local Use Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2008-12-23 Wesley Initialize lencsec2 Length of Local Use data 2010-08-05 Vuong If section 2 has zero length, ierr=0</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 2 of the GRIB2 message.
<br/>
<i>iofst</i> Pointer that contains the bit offset for the beginning of Section 2 in cgrib. The modified version will be returned.
<br/>
<i>lencsec2</i> Length (in octets) of Local Use data.
<br/>
<i>csec2</i> Pointer to a pointer that will get an allocated array containing local use data. This memory must be freed by the caller.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>37</b> of file <b>g2_unpack2.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, and <b>gbit()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3><b>g2int</b> g2_unpack3 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> ** igds, <b>g2int</b> ** igdstmpl, <b>g2int</b> * mapgridlen, <b>g2int</b> ** ideflist, <b>g2int</b> * idefnum)</h3>
<p>Unpack Section 3 (Grid Definition Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array ontaining Section 3 of the GRIB2 message.
<br/>
<i>iofst</i> Pointer to <b>g2int</b> which contains the bit offset for the beginning of Section 3 in cgrib.
<br/>
<i>igds</i> Pointer to a pointer which will get a pointer to memory allocated for the GDS array, of length 5. The array will contain information read from the appropriate GRIB Grid Definition Section 3 for the field being returned.</p><ul> <li>igds[0] Source of grid definition (see Table 3.0).</li> <li>igds[1] Number of grid points in the defined grid.</li> <li>igds[2] Number of octets needed for each additional grid points definition. Used to define number of points in each row (or column) for non-regular grids. = 0, if using regular grid.</li> <li>igds[3] Interpretation of list for optional points definition. (See Table 3.11)</li> <li>igds[4] Grid Definition Template Number (see Table 3.1).</li>
</ul>
<p><i>igdstmpl</i> Pointer a pointer to <b>g2int</b>, which will get a pointer to an allocated array that contians containing the data values from the Grid Definition Template specified by igds[4]. <br/> <i>mapgridlen</i> A pointer tat gets the number of elements in igdstmpl. i.e. number of entries in Grid Defintion Template specified by igds[4]. <br/> <i>ideflist</i> (Used if igds[2] .ne. 0) Pointer to integer array containing the number of grid points contained in each row (or column). <br/> <i>idefnum</i> (Used if igds[2] != 0.) A pointer that gets the number of entries in array ideflist - i.e. number of rows (or columns) for which optional grid points are defined.</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK3_BAD_GDT</b> message contains an undefined Grid Definition Template.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>62</b> of file <b>g2_unpack3.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extgridtemplate()</b>, <b>gtemplate::extlen</b>, <b>G2_NO_ERROR</b>, <b>G2_UNPACK3_BAD_GDT</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, <b>gbits()</b>, <b>getgridtemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, and <b>gtemplate::needext</b>.</p>
<p>Referenced by <b>g2_getfld()</b>, <b>getdim()</b>, and <b>getpoly()</b>.</p> <h3><b>g2int</b> g2_unpack4 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> * ipdsnum, <b>g2int</b> ** ipdstmpl, <b>g2int</b> * mappdslen, float ** coordlist, <b>g2int</b> * numcoord)</h3>
<p>Unpack Section 4 (Product Definition Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Array containing Section 4 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset of the beginning of Section 4 in cgrib. Returned with updated bit offset.
<br/>
<i>ipdsnum</i> Product Definition Template Number (see Table 4.0).
<br/>
<i>ipdstmpl</i> Pointer that gets an integer array containing the data values for the Product Definition Template specified by ipdsnum.
<br/>
<i>mappdslen</i> Number of elements in ipdstmpl - i.e. number of entries in Product Defintion Template specified by ipdsnum.
<br/>
<i>coordlist</i> Pointer that gets an array containing floating point values intended to document the vertical discretisation associated to model data on hybrid coordinate vertical levels.
<br/>
<i>numcoord</i> number of values in array coordlist.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK4_BAD_PDT</b> message contains an undefined Product Definition Template.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>45</b> of file <b>g2_unpack4.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>gtemplate::extlen</b>, <b>extpdstemplate()</b>, <b>G2_NO_ERROR</b>, <b>G2_UNPACK4_BAD_PDT</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, <b>gbits()</b>, <b>getpdstemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, <b>gtemplate::needext</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3><b>g2int</b> g2_unpack5 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> * ndpts, <b>g2int</b> * idrsnum, <b>g2int</b> ** idrstmpl, <b>g2int</b> * mapdrslen)</h3>
<p>Unpack Section 5 (Data Representation Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 5 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset for the beginning of Section 5 in cgrib. Returned with bit offset at the end of Section 5.
<br/>
<i>ndpts</i> Number of data points unpacked and returned.
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>idrstmpl</i> Pointer to an integer array containing the data values for the specified Data Representation Template (N=idrsnum). Each element of this integer array contains an entry (in the order specified) of Data Representation Template 5.N.
<br/>
<i>mapdrslen-</i> Number of elements in idrstmpl. i.e. number of entries in Data Representation Template 5.N (N=idrsnum).</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li> <li><b>G2_UNPACK5_BAD_DRT</b> &quot;GRIB&quot; message contains an undefined Data Representation Template.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>40</b> of file <b>g2_unpack5.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extdrstemplate()</b>, <b>gtemplate::extlen</b>, <b>G2_NO_ERROR</b>, <b>G2_UNPACK5_BAD_DRT</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, <b>getdrstemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, and <b>gtemplate::needext</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3><b>g2int</b> g2_unpack6 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> ngpts, <b>g2int</b> * ibmap, <b>g2int</b> ** bmap)</h3>
<p>Unpack Section 6 (Bit-Map Section) of a GRIB2 message.</p>
<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 6 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset of the beginning of Section 6 in cgrib.
<br/>
<i>ngpts</i> Number of grid points specified in the bit-map
<br/>
<i>ibmap</i> Bitmap indicator (see Code Table 6.0)</p><ul> <li>0 bitmap applies and is included in Section 6.</li> <li>1-253 Predefined bitmap applies</li> <li>254 Previously defined bitmap applies to this field</li> <li>255 Bit map does not apply to this product.</li>
</ul>
<p><i>bmap</i> Pointer to an integer array containing decoded bitmap. (if ibmap=0)</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK6_BAD_BITMAP</b> Unrecognized pre-defined bit-map.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>32</b> of file <b>g2_unpack6.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, and <b>gbits()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3><b>g2int</b> g2_unpack7 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> igdsnum, <b>g2int</b> * igdstmpl, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float ** fld)</h3>
<p>This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. This function is maintained for backward compatibility. Users may wish to use the newer <b>g2c_unpack7()</b> function instead.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 7 of the GRIB2 message
<br/>
<i>iofst</i> Pointer to a bit offset of the beginning of Section 7 in cgrib. This is updated by this function to reflect the data read in this function. After this function is successfully called, the value pointed to by iofst will be the number of bits to the end of section 7 in cbuf.
<br/>
<i>igdsnum</i> Grid Definition Template Number (see Code Table 3.0). (Only used for DRS Template 5.51.)
<br/>
<i>igdstmpl</i> Pointer to an integer array containing the data values for the specified Grid Definition Template (N=igdsnum). Each element of this integer array contains an entry (in the order specified) of Grid Definition Template 3.N. (Only used for DRS Template 5.51).
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>idrstmpl</i> Pointer to an integer array containing the data values for the specified Data Representation Template (N=idrsnum). Each element of this integer array contains an entry (in the order specified) of Data Representation Template 5.N
<br/>
<i>ndpts</i> Number of data points to be unpacked and returned.
<br/>
<i>fld</i> Pointer to a float pointer which gets a pointer to an array allocated by this function to hold the unpacked data. This memory must be freed by the caller.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK7_BAD_DRT</b> Unrecognized Data Representation Template.</li> <li><b>G2_UNPACK7_WRONG_GDT</b> need one of GDT 3.50 through 3.53 to decode DRT 5.51</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li> <li><b>G2_UNPACK7_CORRUPT_SEC</b> Corrupt section 7.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>214</b> of file <b>g2_unpack7.c</b>.</p>
<p>References <b>g2c_unpack7_int()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>int g2c_aecpackd (double * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a double array into a AEC code stream. After the data are scaled, and the reference value is subtracted out, the data are passed to the AEC encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.42 with the appropriate values.</p>

<p>This function is the V2 API version of <b>aecpack()</b> for floats.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.42.</p><ul> <li>0 Reference value - ignored on input, set by aecpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by aecpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by aecpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 CCSDS compression options mask.</li> <li>6 Block size.</li> <li>7 Reference sample interval. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EAEC</b> Error encoding/decoding AEC data.</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle (adapted from jpcpack)</p>
<p>Definition at line <b>410</b> of file <b>aecpack.c</b>.</p>
<p>References <b>aecpack_int()</b>, and <b>G2C_AEC_DRS_TEMPLATE_LEN</b>.</p> <h3>int g2c_aecpackf (float * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a float array into a AEC code stream. After the data are scaled, and the reference value is subtracted out, the data are passed to the AEC encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.42 with the appropriate values.</p>

<p>This function is the V2 API version of <b>aecpack()</b> for floats.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.42.</p><ul> <li>0 Reference value - ignored on input, set by aecpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by aecpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by aecpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 CCSDS compression options mask.</li> <li>6 Block size.</li> <li>7 Reference sample interval. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EAEC</b> Error encoding/decoding AEC data.</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle (adapted from jpcpack)</p>
<p>Definition at line <b>346</b> of file <b>aecpack.c</b>.</p>
<p>References <b>aecpack_int()</b>, and <b>G2C_AEC_DRS_TEMPLATE_LEN</b>.</p> <h3>int g2c_aecunpackd (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, double * fld)</h3>
<p>Unpack AEC compressed data into an array of doubles, using info from the GRIB2 Data Representation Template 5.42. This function is the V2 API version of <b>aecunpack()</b> for doubles.</p>

<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.42.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values as an array of double.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-10-16</p>
<p>Definition at line <b>232</b> of file <b>aecunpack.c</b>.</p>
<p>References <b>aecunpack_int()</b>, <b>G2C_AEC_DRS_TEMPLATE_LEN</b>, and <b>LOG</b>.</p> <h3>int g2c_aecunpackf (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, float * fld)</h3>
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
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2022-10-16</p>
<p>Definition at line <b>194</b> of file <b>aecunpack.c</b>.</p>
<p>References <b>aecunpack_int()</b>, <b>G2C_AEC_DRS_TEMPLATE_LEN</b>, and <b>LOG</b>.</p> <h3>int g2c_close (int g2cid)</h3>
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
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_compare (int g2cid1, int g2cid2)</h3>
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
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_csv_init ()</h3>
<p>Initialize tables from &quot;CodeFlag.txt&quot;.</p>
<p><b>Returns</b></p> 
<dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>8/2/24</p>
<p>Definition at line <b>215</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>doc</b>, <b>g2c_csv_strsep()</b>, <b>G2C_ECSV</b>, <b>G2C_ENAMETOOLONG</b>, <b>G2C_ENOMEM</b>, <b>g2c_find_table()</b>, <b>G2C_MAX_GRIB_CODE_LEN</b>, <b>G2C_MAX_GRIB_DESC_LEN</b>, <b>G2C_MAX_GRIB_LEVEL_DESC_LEN</b>, <b>G2C_MAX_GRIB_STATUS_LEN</b>, <b>G2C_MAX_GRIB_TITLE_LEN</b>, <b>G2C_NOERROR</b>, and <b>g2c_table</b>.</p>
<p>Referenced by <b>g2c_log_file()</b>, and <b>g2c_log_section1()</b>.</p> <h3>int g2c_dec_aec (unsigned char * cpack, int len, int nbits, int flags, int block_size, int rsi, unsigned char * cfld, int cfldlen)</h3>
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
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>10/2025</p>
<p>Definition at line <b>179</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>dec_aec()</b>.</p> <h3>int g2c_dec_jpeg2000 (char * injpc, size_t bufsize, int * outfld)</h3>
<p>Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<p><b>Parameters</b></p>
<p><i>injpc</i> Pointer to buffer that holds the input JPEG2000 code stream.
<br/>
<i>bufsize</i> Length (in bytes) of the buffer that holds the input JPEG2000 code stream.
<br/>
<i>outfld</i> Pointer to int array, already allocated, that gets the unpacked data.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2_JASPER_DECODE</b> Error decode jpeg2000 code stream.</li> <li><b>G2_JASPER_DECODE_COLOR</b> decoded image had multiple color components. Only grayscale is expected.</li> <li><b>G2_JASPER_INIT</b> Error inializing Jasper library.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>9/7/22</p>
<p>Definition at line <b>350</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>int_dec_jpeg2000()</b>.</p> <h3>int g2c_dec_png (unsigned char * pngbuf, int * width, int * height, unsigned char * cout)</h3>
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
<p>Alyson Stahl</p>
<p>Definition at line <b>100</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>dec_png()</b>.</p> <h3>int g2c_degrib2 (int g2cid, const char * fileout)</h3>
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
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_enc_aec (unsigned char * data, int ctemplen, int nbits, int flags, int block_size, int rsi, unsigned char * aecbuf, int * aecbuflen)</h3>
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
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>10/2025</p>
<p>Definition at line <b>215</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>enc_aec()</b>.</p> <h3>int g2c_enc_jpeg2000 (unsigned char * cin, int width, int height, int nbits, int ltype, int ratio, int retry, char * outjpc, size_t jpclen)</h3>
<p>Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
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
<p>Definition at line <b>45</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>enc_jpeg2000()</b>.</p> <h3>int g2c_enc_png (unsigned char * data, int width, int height, int nbits, unsigned char * pngbuf)</h3>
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
<p>Alyson Stahl</p>
<p>Definition at line <b>237</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>enc_png()</b>.</p> <h3>int g2c_find_desc (char * title, int code, char * desc)</h3>
<p>Given a table title and an integer code, find a description.</p>
<p><b>Parameters</b></p>
<p><i>title</i> Title of table.
<br/>
<i>code</i> Code to search for as an int.
<br/>
<i>desc</i> Pointer that gets a copy of the description. Must be allocated to <b>G2C_MAX_GRIB_DESC_LEN</b> + 1.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p>Definition at line <b>131</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>g2c_find_desc_str()</b>, and <b>G2C_MAX_GRIB_CODE_LEN</b>.</p>
<p>Referenced by <b>g2c_log_section1()</b>.</p> <h3>int g2c_find_desc_str (char * title, char * code, char * desc)</h3>
<p>Given a table title and a code, find a description.</p>
<p><b>Parameters</b></p>
<p><i>title</i> Title of table.
<br/>
<i>code</i> Code to search for.
<br/>
<i>desc</i> Pointer that gets a copy of the description. Must be allocated to <b>G2C_MAX_GRIB_DESC_LEN</b> + 1.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p>Definition at line <b>84</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOTFOUND</b>, <b>G2C_MAX_GRIB_CODE_LEN</b>, <b>G2C_MAX_GRIB_TITLE_LEN</b>, <b>G2C_NOERROR</b>, and <b>g2c_table</b>.</p>
<p>Referenced by <b>g2c_find_desc()</b>.</p> <h3>int g2c_find_msg2 (int g2cid, size_t skip_bytes, size_t max_bytes, size_t * bytes_to_msg, size_t * bytes_in_msg)</h3>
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
<p>References <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_EMSG</b>, <b>G2C_ENOMEM</b>, <b>G2C_ERROR</b>, <b>g2c_file</b>, <b>G2C_MAGIC_HEADER_LEN</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, <b>MIN</b>, and <b>READ_BUF_SIZE</b>.</p> <h3>void g2c_free_tables ()</h3>
<p>Free table memory.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p>Definition at line <b>42</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>g2c_table</b>.</p>
<p>Referenced by <b>g2c_log_file()</b>.</p> <h3>void g2c_gbit_int (unsigned char * in, int * iout, int iskip, int nbits)</h3>
<p>Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. This is similar to <b>gbit()</b>, but with int types instead of <b>g2int</b>.</p>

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
<p>Definition at line <b>113</b> of file <b>gbits.c</b>.</p>
<p>References <b>g2c_gbits_int()</b>.</p> <h3>int g2c_gbits_int (unsigned char * in, int * iout, int iskip, int nbits, int nskip, int n)</h3>
<p>Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. This is similar to <b>gbits()</b>, but with int types instead of <b>g2int</b>.</p>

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
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/31/22</p>
<p>Definition at line <b>137</b> of file <b>gbits.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_NOERROR</b>, and <b>gbits()</b>.</p>
<p>Referenced by <b>g2c_gbit_int()</b>.</p> <h3>int g2c_get_drs_template (int drs_template_num, int * maplen, int * map, int * needext)</h3>
<p>Get DRS template information. The DRS template consists of a template map, and its length. There are no supported DRS templates with extensions.</p>

<p><b>Parameters</b></p>
<p><i>drs_template_num</i> The DRS template number.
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
<p>Definition at line <b>266</b> of file <b>drstemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_DRS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesdrs</b>.</p>
<p>Referenced by <b>g2c_rw_section5_metadata()</b>.</p> <h3>int g2c_get_gdt_len (int grid_template_num, int * maplen)</h3>
<p>Get initial length (number of entries) in static part of Grid Definition Template.</p>
<p><b>Parameters</b></p>
<p><i>grid_template_num</i> The Grid template number.
<br/>
<i>maplen</i> Pointer that gets the length of the map. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOTEMPLATE</b> Template not found.</li>
</ul> <p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>01/21/25</p>
<p>Definition at line <b>433</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_GDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesgrid</b>.</p> <h3>int g2c_get_grid_template (int grid_template_num, int * maplen, int * map, int * needext)</h3>
<p>Get grid template information. The grid template consists of a template map, its length, and, for some templates, an extra extension map, and its length. If an extension is needed, use <b>g2c_get_grid_template_extension()</b> to get it.</p>

<p><b>Parameters</b></p>
<p><i>grid_template_num</i> The grid template number.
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
<p>10/16/22</p>
<p>Definition at line <b>391</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_GDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesgrid</b>.</p>
<p>Referenced by <b>g2c_rw_section3_metadata()</b>.</p> <h3>int g2c_get_grid_template_extension (int grid_template_num, int * template, int * extlen, int * ext)</h3>
<p>Get grid template extension information.</p>
<p><b>Parameters</b></p>
<p><i>grid_template_num</i> The grid template number.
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
<p>Definition at line <b>316</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extgridtemplate()</b>, <b>gtemplate::extlen</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_GDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesgrid</b>.</p> <h3>int g2c_get_msg (int g2cid, size_t skip_bytes, size_t max_bytes, size_t * bytes_to_msg, size_t * bytes_in_msg, unsigned char ** cbuf)</h3>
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
<p>References <b>G2C_EBADID</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOMSG</b>, <b>G2C_ERROR</b>, <b>g2c_file</b>, <b>G2C_MIN_MAX_BYTES</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, and <b>seekgb()</b>.</p> <h3>int g2c_get_pds_template (int pds_template_num, int * maplen, int * map, int * needext)</h3>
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
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_PDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatespds</b>.</p> <h3>int g2c_get_prod (int g2cid, int msg_num, int prod_num, int * num_data_points, float * data)</h3>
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
<p>Referenced by <b>g2c_degrib2()</b>.</p> <h3>int g2c_inq (int g2cid, int * num_msg)</h3>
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
<p>References <b>G2C_EBADID</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMSG</b>, <b>G2C_ENOPRODUCT</b>, <b>G2C_ENOSECTION</b>, <b>g2c_file</b>, <b>G2C_MAX_FILES</b>, <b>G2C_NOERROR</b>, <b>g2c_message_info::msg_num</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_section_info::prev</b>, <b>g2c_message_info::sec</b>, <b>g2c_section_info::sec_info</b>, <b>g2c_section_info::sec_num</b>, <b>g2c_section_info::template</b>, and <b>g2c_section_info::template_len</b>.</p> <h3>int g2c_jpcpackd (double * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a double array into a JPEG2000 code stream. After the data are scaled, and the reference value is subtracted out, the data are treated as a grayscale image and passed to a JPEG2000 encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.40 or 5.40000 with the appropriate values.</p>

<p>This function is the V2 API version of <b>jpcpack()</b> for doubles.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the double data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.40 or 5.40000.</p><ul> <li>0 Reference value - ignored on input, set by jpcpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 if 0 use lossless compression, if 1 use lossy compression.</li> <li>6 Desired compression ratio, if idrstmpl[5]=1. Set to 255, if idrstmpl[5]=0. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EJPEG</b> Error encoding/decoding JPEG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>386</b> of file <b>jpcpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, and <b>jpcpack_int()</b>.</p> <h3>int g2c_jpcpackf (float * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a float array into a JPEG2000 code stream. After the data are scaled, and the reference value is subtracted out, the data are treated as a grayscale image and passed to a JPEG2000 encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.40 or 5.40000 with the appropriate values.</p>

<p>This function is the V2 API version of <b>jpcpack()</b> for floats.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.40 or 5.40000.</p><ul> <li>0 Reference value - ignored on input, set by jpcpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 if 0 use lossless compression, if 1 use lossy compression.</li> <li>6 Desired compression ratio, if idrstmpl[5]=1. Set to 255, if idrstmpl[5]=0. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EJPEG</b> Error encoding/decoding JPEG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>320</b> of file <b>jpcpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, and <b>jpcpack_int()</b>.</p> <h3>int g2c_jpcunpackd (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, double * fld)</h3>
<p>Unpack JPEG2000 compressed data into an array of doubles, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. This function is the V2 API version of <b>jpcunpack()</b> for doubles.</p>

<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.40 or 5.40000.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values as an array of double.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-08-12</p>
<p>Definition at line <b>199</b> of file <b>jpcunpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, <b>jpcunpack_int()</b>, and <b>LOG</b>.</p> <h3>int g2c_jpcunpackf (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, float * fld)</h3>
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
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-09-08</p>
<p>Definition at line <b>159</b> of file <b>jpcunpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, <b>jpcunpack_int()</b>, and <b>LOG</b>.</p> <h3>int g2c_log_file (int g2cid)</h3>
<p>Print a summary of the contents of an open GRIB2 file. If the NCEPLIBS-g2c library is built without the LOGGING option, this function will do nothing.</p>

<p><b>Parameters</b></p>
<p><i>g2cid</i> The file ID, returned by <b>g2c_open()</b> or g2c_create().</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EBADID</b> g2cid not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 8/22/22</p>
<p>Definition at line <b>189</b> of file <b>g2cutil.c</b>.</p>
<p>References <b>g2c_message_info::bytes_in_msg</b>, <b>g2c_message_info::bytes_to_msg</b>, <b>g2c_message_info::center</b>, <b>g2c_message_info::day</b>, <b>g2c_csv_init()</b>, <b>G2C_EBADID</b>, <b>g2c_file</b>, <b>g2c_free_tables()</b>, <b>g2c_log_section()</b>, <b>g2c_log_section1()</b>, <b>G2C_NOERROR</b>, <b>g2c_table</b>, <b>g2c_message_info::hour</b>, <b>g2c_message_info::local_version</b>, <b>LOG</b>, <b>g2c_message_info::master_version</b>, <b>g2c_message_info::minute</b>, <b>g2c_message_info::month</b>, <b>g2c_message_info::msg_num</b>, <b>g2c_message_info::next</b>, <b>g2c_section_info::next</b>, <b>g2c_message_info::num_fields</b>, <b>g2c_message_info::num_local</b>, <b>g2c_message_info::sec</b>, <b>g2c_message_info::sec1_len</b>, <b>g2c_message_info::second</b>, <b>g2c_message_info::sig_ref_time</b>, <b>g2c_message_info::status</b>, <b>g2c_message_info::subcenter</b>, <b>g2c_message_info::type</b>, and <b>g2c_message_info::year</b>.</p>
<p>Referenced by <b>read_metadata()</b>.</p> <h3>int g2c_open (const char * path, int mode, int * g2cid)</h3>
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
<p>Referenced by <b>main()</b>.</p> <h3>int g2c_open_index (const char * data_file, const char * index_file, int mode, int * g2cid)</h3>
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
<p>References <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_FILE_READ</b>, <b>G2C_INDEX1_BDS_VAL_LEN</b>, <b>G2C_INDEX1_BMS_VAL_LEN</b>, <b>G2C_INDEX1_GDS_VAL_LEN</b>, <b>G2C_INDEX1_PDS_VAL_LEN</b>, <b>G2C_INDEX_BASENAME_LEN</b>, <b>G2C_INDEX_DATE_STR_LEN</b>, <b>G2C_INDEX_HEADER_LEN</b>, <b>G2C_INDEX_TIME_STR_LEN</b>, <b>G2C_NOERROR</b>, <b>g2c_start_index1_record()</b>, <b>LOG</b>, <b>MUTEX_LOCK</b>, <b>MUTEX_UNLOCK</b>, <b>read_hdr_rec1()</b>, and <b>read_hdr_rec2()</b>.</p> <h3>int g2c_param_abbrev (int g2disc, int g2cat, int g2num, char * abbrev)</h3>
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
<p>References <b>G2C_ENOPARAM</b>, <b>G2C_MAX_NOAA_PARAMS</b>, <b>G2C_NOERROR</b>, <b>LOG</b>, and <b>param</b>.</p> <h3>int g2c_pngpackd (double * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, int * lcpack)</h3>
<p>This subroutine packs up a double data field into PNG image format. After the data field is scaled, and the reference value is subtracted out, it is treated as a grayscale image and passed to a PNG encoder. It also fills in GRIB2 Data Representation Template 5.41 or 5.40010 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to array of double that contains the data values to pack.
<br/>
<i>width</i> Number of points in the x direction.
<br/>
<i>height</i> Number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.41 or 5.40010.</p><ul> <li>0 Reference value - ignored on input, set by pngpack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor - used on input.</li> <li>3 number of bits for each grayscale pixel value - ignored on input.</li> <li>4 Original field type - currently ignored on input, set = 0 on output. Data values assumed to be reals.</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EPNG</b> Error encoding/decoding PNG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 8, 2022</p>
<p>Definition at line <b>348</b> of file <b>pngpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngpack_int()</b>.</p> <h3>int g2c_pngpackf (float * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, int * lcpack)</h3>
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
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EPNG</b> Error encoding/decoding PNG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>294</b> of file <b>pngpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngpack_int()</b>.</p> <h3>int g2c_pngunpackd (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, double * fld)</h3>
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
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No Error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 8, 2022</p>
<p>Definition at line <b>188</b> of file <b>pngunpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngunpack_int()</b>.</p> <h3>int g2c_pngunpackf (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, float * fld)</h3>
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
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No Error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 8, 2022</p>
<p>Definition at line <b>156</b> of file <b>pngunpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngunpack_int()</b>.</p> <h3>int g2c_seekmsg (int g2cid, size_t skip, size_t * offset, size_t * msglen)</h3>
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
<p>Referenced by <b>read_metadata()</b>.</p> <h3>int g2c_set_log_level (int new_level)</h3>
<p>Use this to set the global log level. Settings:</p>
<ul> <li>-1 turn off all logging.</li> <li>0 show only errors.</li> <li>1 output useful as verbose to utilities.</li> <li>2 or 3 shows some/all calls to top-level functions.</li> <li>4+ ever greater levels of detail.</li>
</ul>
<p>If logging is not enabled when building NCEPLIBS-g2c, this function will do nothing.</p>

<p><b>Parameters</b></p>
<p><i>new_level</i> The new logging level.</p>
<p><b>Returns</b></p>
<p><b>G2C_NOERROR</b> No error.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>165</b> of file <b>util.c</b>.</p>
<p>References <b>G2C_NOERROR</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h3>const char * g2c_strerror (int g2cerr)</h3>
<p>Given an error code, return an error message.</p>
<p><b>Parameters</b></p>
<p><i>g2cerr</i> An error number returned by one of the g2c_* functions.</p>
<p><b>Returns</b></p>
<p>The error message.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>29</b> of file <b>g2cutil.c</b>.</p>
<p>References <b>G2C_EBADEND</b>, <b>G2C_EBADID</b>, <b>G2C_EBADSECTION</b>, <b>G2C_EBADTEMPLATE</b>, <b>G2C_EBADTYPE</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_EJPEG</b>, <b>G2C_EMSG</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENAMETOOLONG</b>, <b>G2C_ENOEND</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOMSG</b>, <b>G2C_ENOPARAM</b>, <b>G2C_ENOPRODUCT</b>, <b>G2C_ENOSECTION</b>, <b>G2C_ENOTEMPLATE</b>, <b>G2C_ENOTFOUND</b>, <b>G2C_ENOTGRIB</b>, <b>G2C_ENOTGRIB2</b>, <b>G2C_EPNG</b>, <b>G2C_ETOOMANYFILES</b>, <b>G2C_EXML</b>, and <b>G2C_NOERROR</b>.</p> <h3>int g2c_unpack7 (unsigned char * cgrib, int igdsnum, int gds_tmpl_len, long long int * gdstmpl, int idrsnum, int drs_tmpl_len, long long int * drstmpl, int ndpts, float * fld)</h3>
<p>This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. This function is the newer version of <b>g2_unpack7()</b>.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 7 of the GRIB2 message
<br/>
<i>igdsnum</i> Grid Definition Template Number (see Code Table 3.0). (Only used for DRS Template 5.51.) May be zero for other templates.
<br/>
<i>gds_tmpl_len</i> Number of elements in the GDS template.
<br/>
<i>gdstmpl</i> Pointer to an integer array containing the data values for the specified Grid Definition Template (N=igdsnum). Each element of this integer array contains an entry (in the order specified) of Grid Definition Template 3.N. (Only used for DRS Template 5.51). May be NULL.
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>drs_tmpl_len</i> Number of elements in the DRS template.
<br/>
<i>drstmpl</i> Pointer to an integer array containing the data values for the specified Data Representation Template (N=idrsnum). Each element of this integer array contains an entry (in the order specified) of Data Representation Template 5.N
<br/>
<i>ndpts</i> Number of data points to be unpacked and returned.
<br/>
<i>fld</i> Pointer which the data. Memory must be allocated in advance by caller.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK7_BAD_DRT</b> Unrecognized Data Representation Template.</li> <li><b>G2_UNPACK7_WRONG_GDT</b> need one of GDT 3.50 through 3.53 to decode DRT 5.51</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li> <li><b>G2_UNPACK7_CORRUPT_SEC</b> Corrupt section 7.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>259</b> of file <b>g2_unpack7.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>g2c_unpack7_int()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_get_prod()</b>.</p> <h3>int g2c_write_index (int g2cid, int mode, const char * index_file)</h3>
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
<p>Referenced by <b>main()</b>.</p> <h3>void seekgb (FILE * lugb, <b>g2int</b> iseek, <b>g2int</b> mseek, <b>g2int</b> * lskip, <b>g2int</b> * lgrib)</h3>
<p>Search a file for the next GRIB Message. The search is done starting at byte offset iseek of the file referenced by lugb for mseek bytes at a time. If found, the starting position and length of the message are returned in lskip and lgrib, respectively. The search is terminated when an EOF or I/O error is encountered.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-28 GILBERT Modified from Iredell's skgb subroutine 2009-01-16 VUONG Changed lskip to 4 instead of sizof(g2int)</p>

<p><b>Parameters</b></p>
<p><i>lugb</i> FILE pointer for the file to search. File must be opened before this routine is called.
<br/>
<i>iseek</i> The number of bytes in the file to skip before search.
<br/>
<i>mseek</i> The maximum number of bytes to search at a time (must be at least 16, but larger numbers like 4092 will result in better perfomance).
<br/>
<i>lskip</i> Pointer that gets the number of bytes to skip from the beggining of the file to where the GRIB message starts.
<br/>
<i>lgrib</i> Pointer that gets the number of bytes in message (set to 0, if no message found).</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>46</b> of file <b>seekgb.c</b>.</p>
<p>References <b>BYTE</b>, <b>gbit()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_get_msg()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
