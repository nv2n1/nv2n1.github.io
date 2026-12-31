---

title: "libopenjp2(3)"
name: "libopenjp2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libopenjp2/"
description: "libopenjp2 – a library for reading and writing JPEG2000 image files."
---

<p>libopenjp2 – a library for reading and writing JPEG2000 image files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;openjpeg.h&gt;</code></pre><h3>CONVERSION FORMATS</h3><pre><code>PGX: imagetopgx() / pgxtoimage()
PXM: imagetopnm() / pnmtoimage()
BMP: imagetobmp() / bmptoimage()
TIF: imagetotif() / tiftoimage()
RAW: imagetoraw() / rawtoimage()
TGA: imagetotga() / tgatoimage()
PNG: imagetopng() / pngtoimage()
YUV: imagetoyuv() / yuvtoimage() (MJ2)</code></pre><h3>READ</h3><pre><code>opj_set_default_decoder_parameters(opj_dparameters_t *params);
opj_dinfo_t *opj_create_decompress(OPJ_CODEC_FORMAT format);
opj_event_mgr_t *opj_set_event_mgr(opj_common_ptr info, opj_event_mgr_t *event_mgr, void *context);
void opj_setup_decoder(opj_dinfo_t *dinfo, opj_dparameters_t * params);
opj_cio_t *opj_cio_open(opj_common_ptr info, unsigned char *buf, int buf_len);
opj_image_t *opj_decode(opj_dinfo_t *dinfo, opj_cio_t *cio);
void opj_cio_close(opj_cio_t *cio);
void opj_destroy_decompress(opj_dinfo_t *dinfo);
void opj_image_destroy(opj_image_t *image);</code></pre><h3>WRITE</h3><pre><code>void opj_set_default_encoder_parameters(opj_cparameters_t *params);
/* opj_image_t *FORMATtoimage(const char *fname, opj_cparameters_t *params);
*/
opj_cinfo_t* opj_create_compress(OPJ_CODEC_FORMAT format);
opj_event_mgr_t *opj_set_event_mgr(opj_common_ptr info, opj_event_mgr_t *event_mgr, void *context);
void opj_setup_encoder(opj_cinfo_t *cinfo, opj_cparameters_t *params, opj_image_t *image);
opj_cio_t *opj_cio_open(opj_common_ptr cinfo, NULL, 0);
bool opj_encode(opj_cinfo_t *cinfo, opj_cio_t *cio, opj_image_t *image, char *index);
void opj_cio_close(opj_cio_t *cio);
void opj_destroy_compress(opj_cinfo_t *cinfo);
void opj_image_destroy(opj_image_t *image);</code></pre><h3>GENERAL</h3><pre><code>void opj_image_create(int numcmpts, opj_image_cmptparm_t *cmptparms, OPJ_COLOR_SPACE clrspc);
int cio_tell(opj_cio_t *cio);
void cio_seek(opj_cio_t *cio, int pos);
opj_image_t *opj_decode_with_info(opj_dinfo_t *dinfo, opj_cio_t *cio, opj_codestream_info_t *cstr_info);
bool opj_encode_with_info(opj_cinfo_t *cinfo, opj_cio_t *cio, opj_image_t *image, opj_codestream_info_t *cstr_info);
void opj_destroy_cstr_info(opj_codestream_info_t *cstr_info);
const char *opj_version(void);</code></pre><h2>OPJ_CODEC_FORMAT</h2>
<p><b>CODEC_J2K or <b>CODEC_JPT</b> or <b>CODEC_JP2</b></b></p> <h2>OPJ_COLOR_SPACE</h2>
<p><b>CLRSPC_UNKNOWN or <b>CLRSPC_UNSPECIFIED</b> or <b>CLRSPC_SRGB</b> or <b>CLRSPC_GRAY</b> or <b>CLRSPC_SYCC</b></b></p> <h2>DECOMPRESSION PARAMETERS</h2>
<p>typedef struct opj_dparameters <br/> { <br/> /* <br/> Set the number of highest resolution levels to be discarded. <br/> The image resolution is effectively divided by 2 to the power <br/> of the number of discarded levels. <br/> The reduce factor is limited by the smallest total number of <br/> decomposition levels among tiles. <br/> if != 0, then original dimension divided by 2^(reduce); <br/> if == 0 or not used, image is decoded to the full resolution <br/> */ <br/> <b>int</b> cp_reduce; <br/> /* <br/> Set the maximum number of quality layers to decode. <br/> If there are less quality layers than the specified number, <br/> all the quality layers are decoded. <br/> if != 0, then only the first &quot;layer&quot; layers are decoded; <br/> if == 0 or not used, all the quality layers are decoded <br/> */ <br/> <b>int</b> cp_layer;</p>
<p> <br/> /*command line encoder parameters (not used inside the library) */ <br/> /* input file name */ <br/> <b>char</b> infile[OPJ_PATH_LEN]; <br/> /* output file name */ <br/> <b>char</b> outfile[OPJ_PATH_LEN]; <br/> /* input file format: see OPJ_CODEC_FORMAT */ <br/> <b>int</b> decod_format; <br/> /* output file format */ <br/> <b>int</b> cod_format;</p>
<p> <br/> /*JPWL decoding parameters */ <br/> /* activates the JPWL correction capabilities */ <br/> <b>bool</b> jpwl_correct; <br/> /* expected number of components */ <br/> <b>int</b> jpwl_exp_comps; <br/> /* maximum number of tiles */ <br/> <b>int</b> jpwl_max_tiles;</p>
<p> <br/> /* <br/> Specify whether the decoding should be done on the entire <br/> codestream, or be limited to the main header <br/> Limiting the decoding to the main header makes it possible <br/> to extract the characteristics of the codestream <br/> if == NO_LIMITATION, the entire codestream is decoded; <br/> if == LIMIT_TO_MAIN_HEADER, only the main header is decoded; <br/> */ <br/> <b>OPJ_LIMIT_DECODING</b> cp_limit_decoding; <br/> } opj_dparameters_t;</p>
 <h2>COMPRESSION PARAMETERS</h2>
<p>typedef struct opj_cparameters <br/> { <br/> /* size of tile: tile_size_on = false (not in argument) <br/> or tile_size_on = true (in argument) */ <br/> <b>bool</b> tile_size_on; <br/> /* XTOsiz */ <br/> <b>int</b> cp_tx0; <br/> /* YTOsiz */ <br/> <b>int</b> cp_ty0; <br/> /* XTsiz */ <br/> <b>int</b> cp_tdx; <br/> /* YTsiz */ <br/> <b>int</b> cp_tdy; <br/> /* allocation by rate/distortion */ <br/> <b>int</b> cp_disto_alloc; <br/> /* allocation by fixed layer */ <br/> <b>int</b> cp_fixed_alloc; <br/> /* add fixed_quality */ <br/> <b>int</b> cp_fixed_quality; <br/> /* fixed layer */ <br/> <b>int *</b>cp_matrice; <br/> /* comment for coding */ <br/> <b>char *</b>cp_comment; <br/> /* coding style */ <br/> <b>int</b> csty; <br/> /* progression order: <br/> PROG_UNKNOWN, LRCP(default), RLCP, RPCL, PCRL, CPRL */ <br/> <b>OPJ_PROG_ORDER</b> prog_order; <br/> /* progression order changes */ <br/> <b>opj_poc_t</b> POC[32]; <br/> /* number of progression order changes (POC), default: 0 */ <br/> <b>int</b> numpocs; <br/> /* number of layers */ <br/> <b>int</b> tcp_numlayers; <br/> /* rates of layers */ <br/> <b>float</b> tcp_rates[100]; <br/> /* different psnr for successive layers */ <br/> <b>float</b> tcp_distoratio[100]; <br/> /* number of resolutions */ <br/> <b>int</b> numresolution; <br/> /* initial code block width, default: 64 */ <br/> <b>int</b> cblockw_init; <br/> /* initial code block height, default: 64 */ <br/> <b>int</b> cblockh_init; <br/> /* mode switch (cblk_style) */ <br/> /* 1 : use the irreversible DWT 9-7, <br/> 0 : use lossless compression (default) */ <br/> <b>int</b> irreversible; <br/> /* region of interest: affected component in [0..3], <br/> -1 means no ROI */ <br/> <b>int</b> roi_compno; <br/> /* region of interest: upshift value */ <br/> <b>int</b> roi_shift; <br/> /* number of precinct size specifications */ <br/> <b>int</b> res_spec; <br/> /* initial precinct width */ <br/> <b>int</b> prcw_init[J2K_MAXRLVLS]; <br/> /* initial precinct height */ <br/> <b>int</b> prch_init[J2K_MAXRLVLS];</p>
<p> <br/> /*command line encoder parameters (not used inside the library) */ <br/> /* input file name */ <br/> <b>char</b> infile[OPJ_PATH_LEN]; <br/> /* output file name */ <br/> <b>char</b> outfile[OPJ_PATH_LEN]; <br/> /* DEPRECATED. Index generation is now handled with the <br/> opj_encode_with_info() function. Set to NULL */ <br/> <b>int</b> index_on; <br/> /* DEPRECATED. Index generation is now handled with the <br/> opj_encode_with_info() function. Set to NULL */ <br/> <b>char</b> index[OPJ_PATH_LEN]; <br/> /* subimage encoding: origin image offset in x direction */ <br/> <b>int</b> image_offset_x0; <br/> /* subimage encoding: origin image offset in y direction */ <br/> <b>int</b> image_offset_y0; <br/> /* subsampling value for dx */ <br/> <b>int</b> subsampling_dx; <br/> /* subsampling value for dy */ <br/> <b>int</b> subsampling_dy; <br/> /* input file format */ <br/> <b>int</b> decod_format; <br/> /* output file format: see OPJ_CODEC_FORMAT */ <br/> <b>int</b> cod_format;</p>
<p> <br/> /*JPWL encoding parameters */ <br/> /* enables writing of EPC in MH, thus activating JPWL */ <br/> <b>bool</b> jpwl_epc_on; <br/> /* error protection method for MH (0,1,16,32,37-128) */ <br/> <b>int</b> jpwl_hprot_MH; <br/> /* tile number of header protection specification (&gt;=0) */ <br/> <b>int</b> jpwl_hprot_TPH_tileno[JPWL_MAX_NO_TILESPECS]; <br/> /* error protection methods for TPHs (0,1,16,32,37-128) */ <br/> <b>int</b> jpwl_hprot_TPH[JPWL_MAX_NO_TILESPECS]; <br/> /* tile number of packet protection specification (&gt;=0) */ <br/> <b>int</b> jpwl_pprot_tileno[JPWL_MAX_NO_PACKSPECS]; <br/> /* packet number of packet protection specification (&gt;=0) */ <br/> <b>int</b> jpwl_pprot_packno[JPWL_MAX_NO_PACKSPECS]; <br/> /* error protection methods for packets (0,1,16,32,37-128) */ <br/> <b>int</b> jpwl_pprot[JPWL_MAX_NO_PACKSPECS]; <br/> /* enables writing of ESD, (0=no/1/2 bytes) */ <br/> <b>int</b> jpwl_sens_size; <br/> /* sensitivity addressing size (0=auto/2/4 bytes) */ <br/> <b>int</b> jpwl_sens_addr; <br/> /* sensitivity range (0-3) */ <br/> <b>int</b> jpwl_sens_range; <br/> /* sensitivity method for MH (-1=no,0-7) */ <br/> <b>int</b> jpwl_sens_MH; <br/> /* tile number of sensitivity specification (&gt;=0) */ <br/> <b>int</b> jpwl_sens_TPH_tileno[JPWL_MAX_NO_TILESPECS]; <br/> /* sensitivity methods for TPHs (-1=no,0-7) */ <br/> <b>int</b> jpwl_sens_TPH[JPWL_MAX_NO_TILESPECS];</p>
<p> <br/> /* Digital Cinema compliance: OFF-not compliant, <br/> CINEMA2K_24, CINEMA2K_48, CINEMA4K_24 */ <br/> <b>OPJ_CINEMA_MODE</b> cp_cinema; <br/> /* Maximum rate for each component. <br/> If == 0, component size limitation is not considered */ <br/> <b>int</b> max_comp_size; <br/> /* Profile name*/ <br/> <b>OPJ_RSIZ_CAPABILITIES</b> cp_rsiz; <br/> /* Tile part generation*/ <br/> <b>char</b> tp_on; <br/> /* Flag for Tile part generation*/ <br/> <b>char</b> tp_flag; <br/> /* MCT (multiple component transform) */ <br/> <b>char</b> tcp_mct; <br/> } opj_cparameters_t;</p>

 <h2>AUTHORS</h2>
<p>Copyright (c) 2002-2014, Universite catholique de Louvain (UCL), Belgium</p>
<p>Copyright (c) 2002-2014, Professor Benoit Macq</p>
<p>Copyright (c) 2001-2003, David Janssens</p>
<p>Copyright (c) 2002-2003, Yannick Verschueren</p>
<p>Copyright (c) 2003-2007, Francois-Olivier Devaux and Antonin Descampe</p>
<p>Copyright (c) 2005, Herve Drolon, FreeImage Team</p>
<p>Copyright (c) 2006-2007, Parvatha Elangovan</p>
 <h2>SEE ALSO</h2>
<p><b>image_to_j2k</b>(1) <b>j2k_to_image</b>(1) <b>j2k_dump</b>(1)</p>
<p><b>JPWL_image_to_j2k</b>(1) <b>JPWL_j2k_to_image</b>(1)</p>
<p><b>extract_j2k_from_mj2</b>(1) <b>wrap_j2k_in_mj2</b>(1) <b>frames_to_mj2</b>(1) <b>mj2_to_frames</b>(1)</p>
