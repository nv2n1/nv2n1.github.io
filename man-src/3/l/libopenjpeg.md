---

title: "libopenjpeg(3)"
name: "libopenjpeg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libopenjpeg/"
description: "libopenjpeg – a library for reading and writing JPEG2000 image files."
---

<p> libopenjpeg &#8211; a library for reading and writing JPEG2000 image files.</p>
<h2>SYNOPSIS</h2>
<p> <code>#include &lt;openjpeg.h&gt;</code> </p>
<h3>CONVERSION FORMATS</h3>
<p> <code>PGX: imagetopgx() </code>/<code> pgxtoimage()</code> </p>
<p> <code>PXM: imagetopnm() </code>/<code> pnmtoimage()</code> </p>
<p> <code>BMP: imagetobmp() </code>/<code> bmptoimage()</code> </p>
<p> <code>TIF: imagetotif() </code>/<code> tiftoimage()</code> </p>
<p> <code>RAW: imagetoraw() </code>/<code> rawtoimage()</code> </p>
<p> <code>TGA: imagetotga() </code>/<code> tgatoimage()</code> </p>
<p> <code>PNG: imagetopng() </code>/<code> pngtoimage()</code> </p>
<p> <code>YUV: imagetoyuv() </code>/<code> yuvtoimage() </code>(MJ2) </p>
<h3>READ</h3>
<p> <code>opj_set_default_decoder_parameters(opj_dparameters_t *</code><i>params</i><code>);</code> </p>
<p> <code>opj_dinfo_t *opj_create_decompress(OPJ_CODEC_FORMAT </code><i>format</i><code>);</code> </p>
<p> <code>opj_event_mgr_t *opj_set_event_mgr(opj_common_ptr </code><i>info</i><code>, opj_event_mgr_t *</code><i>event_mgr</i><code>, void *</code><i>context</i><code>);</code> </p>
<p> <code>void opj_setup_decoder(opj_dinfo_t *</code><i>dinfo</i><code>, opj_dparameters_t * </code><i>params</i><code>);</code> </p>
<p> <code>opj_cio_t *opj_cio_open(opj_common_ptr </code><i>info</i><code>, unsigned char *</code><i>buf</i><code>, int </code><i>buf_len</i><code>);</code> </p>
<p> <code>opj_image_t *opj_decode(opj_dinfo_t *</code><i>dinfo</i><code>, opj_cio_t *</code><i>cio</i><code>);</code> </p>
<p> <code>void opj_cio_close(opj_cio_t *</code><i>cio</i><code>);</code> </p>
<p> <code>void opj_destroy_decompress(opj_dinfo_t *</code><i>dinfo</i><code>);</code> </p>
<p> <code>void opj_image_destroy(opj_image_t *</code><i>image</i><code>);</code> </p>
<h3>WRITE</h3>
<p> <code>void opj_set_default_encoder_parameters(opj_cparameters_t *</code><i>params</i><code>);</code> </p>
<p> /* <code>opj_image_t *FORMATtoimage(const char *</code><i>fname</i><code>, opj_cparameters_t *</code><i>params</i><code>);</code> </p>
<p> */<br/>
 <code>opj_cinfo_t* opj_create_compress(OPJ_CODEC_FORMAT </code><i>format</i><code>);</code> </p>
<p> <code>opj_event_mgr_t *opj_set_event_mgr(opj_common_ptr </code><i>info</i><code>, opj_event_mgr_t *</code><i>event_mgr</i><code>, void *</code><i>context</i><code>);</code> </p>
<p> <code>void opj_setup_encoder(opj_cinfo_t *</code><i>cinfo</i><code>, opj_cparameters_t *</code><i>params</i><code>, opj_image_t *</code><i>image</i><code>);</code> </p>
<p> <code>opj_cio_t *opj_cio_open(opj_common_ptr </code><i>cinfo</i><code>, </code><i>NULL</i><code>, </code><i>0</i><code>);</code> </p>
<p> <code>bool opj_encode(opj_cinfo_t *</code><i>cinfo</i><code>, opj_cio_t *</code><i>cio</i><code>, opj_image_t *</code><i>image</i><code>, char *</code><i>index</i><code>);</code> </p>
<p> <code>void opj_cio_close(opj_cio_t *</code><i>cio</i><code>);</code> </p>
<p> <code>void opj_destroy_compress(opj_cinfo_t *</code><i>cinfo</i><code>);</code> </p>
<p> <code>void opj_image_destroy(opj_image_t *</code><i>image</i><code>);</code> </p>
<h3>GENERAL</h3>
<p> <code>void opj_image_create(int </code><i>numcmpts</i><code>, opj_image_cmptparm_t *</code><i>cmptparms</i><code>, OPJ_COLOR_SPACE </code><i>clrspc</i><code>);</code> </p>
<p> <code>int cio_tell(opj_cio_t *</code><i>cio</i><code>);</code> </p>
<p> <code>void cio_seek(opj_cio_t *</code><i>cio</i><code>, int </code><i>pos</i><code>);</code> </p>
<p> <code>opj_image_t *opj_decode_with_info(opj_dinfo_t *</code><i>dinfo</i><code>, opj_cio_t *</code><i>cio</i><code>, opj_codestream_info_t *</code><i>cstr_info</i><code>);</code> </p>
<p> <code>bool opj_encode_with_info(opj_cinfo_t *</code><i>cinfo</i><code>, opj_cio_t *</code><i>cio</i><code>, opj_image_t *</code><i>image</i><code>, opj_codestream_info_t *</code><i>cstr_info</i><code>);</code> </p>
<p> <code>void opj_destroy_cstr_info(opj_codestream_info_t *</code><i>cstr_info</i><code>);</code> </p>
<p> <code>const char *opj_version(</code><i>void</i><code>);</code> </p>
<h2>OPJ_CODEC_FORMAT</h2>
<p> <code>CODEC_J2K</code> or <code>CODEC_JPT</code> or <code>CODEC_JP2</code> </p>
<h2>OPJ_COLOR_SPACE</h2>
<p> <code>CLRSPC_UNKNOWN</code> or <code>CLRSPC_UNSPECIFIED</code> or <code>CLRSPC_SRGB</code> or <code>CLRSPC_GRAY</code> or <code>CLRSPC_SYCC</code> </p>
<h2>DECOMPRESSION PARAMETERS</h2>
<p> typedef struct opj_dparameters<br/>
 {<br/>
&nbsp;/*<br/>
&nbsp;Set the number of highest resolution levels to be discarded.<br/>
&nbsp;The image resolution is effectively divided by 2 to the power&nbsp;<br/>
&nbsp;of the number of discarded levels.<br/>
&nbsp;The reduce factor is limited by the smallest total number of&nbsp;<br/>
&nbsp;decomposition levels among tiles.<br/>
&nbsp;if&nbsp;!=&nbsp;0, then original dimension divided by 2^(reduce);<br/>
&nbsp;if&nbsp;==&nbsp;0 or not used, image is decoded to the full resolution<br/>
&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_reduce;<br/>
&nbsp;/*<br/>
&nbsp;Set the maximum number of quality layers to decode.<br/>
&nbsp;If there are less quality layers than the specified number,&nbsp;<br/>
&nbsp;all the quality layers are decoded.<br/>
&nbsp;if&nbsp;!=&nbsp;0, then only the first&nbsp;&quot;layer&quot;&nbsp;layers are decoded;<br/>
&nbsp;if&nbsp;==&nbsp;0 or not used, all the quality layers are decoded<br/>
&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_layer; </p>
<p>&nbsp;/*command line encoder parameters&nbsp;(not used inside the library)&nbsp;*/<br/>
&nbsp;/*&nbsp;input file name&nbsp;*/<br/>
&nbsp;<code>char</code>&nbsp;infile[OPJ_PATH_LEN];<br/>
&nbsp;/*&nbsp;output file name&nbsp;*/<br/>
&nbsp;<code>char</code>&nbsp;outfile[OPJ_PATH_LEN];<br/>
&nbsp;/*&nbsp;input file format: see OPJ_CODEC_FORMAT&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;decod_format;<br/>
&nbsp;/*&nbsp;output file format&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cod_format; </p>
<p>&nbsp;/*JPWL decoding parameters&nbsp;*/<br/>
&nbsp;/*&nbsp;activates the JPWL correction capabilities&nbsp;*/<br/>
&nbsp;<code>bool</code>&nbsp;jpwl_correct;<br/>
&nbsp;/*&nbsp;expected number of components&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_exp_comps;<br/>
&nbsp;/*&nbsp;maximum number of tiles&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_max_tiles; </p>
<p>&nbsp;/*<br/>
&nbsp;Specify whether the decoding should be done on the entire&nbsp;<br/>
&nbsp;codestream, or be limited to the main header<br/>
&nbsp;Limiting the decoding to the main header makes it possible&nbsp;<br/>
&nbsp;to extract the characteristics of the codestream<br/>
&nbsp;if&nbsp;==&nbsp;NO_LIMITATION, the entire codestream is decoded;<br/>
&nbsp;if&nbsp;==&nbsp;LIMIT_TO_MAIN_HEADER, only the main header is decoded;<br/>
&nbsp;*/<br/>
&nbsp;<code>OPJ_LIMIT_DECODING</code>&nbsp;cp_limit_decoding;<br/>
 } opj_dparameters_t; </p>
<h2>COMPRESSION PARAMETERS</h2>
<p> typedef struct opj_cparameters<br/>
 {<br/>
&nbsp;/*&nbsp;size of tile: tile_size_on&nbsp;=&nbsp;false&nbsp;(not in argument)&nbsp;<br/>
&nbsp;or tile_size_on&nbsp;=&nbsp;true&nbsp;(in argument)&nbsp;*/<br/>
&nbsp;<code>bool</code>&nbsp;tile_size_on;<br/>
&nbsp;/*&nbsp;XTOsiz&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_tx0;<br/>
&nbsp;/*&nbsp;YTOsiz&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_ty0;<br/>
&nbsp;/*&nbsp;XTsiz&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_tdx;<br/>
&nbsp;/*&nbsp;YTsiz&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_tdy;<br/>
&nbsp;/*&nbsp;allocation by rate/distortion&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_disto_alloc;<br/>
&nbsp;/*&nbsp;allocation by fixed layer&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_fixed_alloc;<br/>
&nbsp;/*&nbsp;add fixed_quality&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cp_fixed_quality;<br/>
&nbsp;/*&nbsp;fixed layer&nbsp;*/<br/>
&nbsp;<code>int&nbsp;*</code>cp_matrice;<br/>
&nbsp;/*&nbsp;comment for coding&nbsp;*/<br/>
&nbsp;<code>char&nbsp;*</code>cp_comment;<br/>
&nbsp;/*&nbsp;coding style&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;csty;<br/>
&nbsp;/*&nbsp;progression order:<br/>
&nbsp;PROG_UNKNOWN, LRCP(default), RLCP, RPCL, PCRL, CPRL&nbsp;*/<br/>
&nbsp;<code>OPJ_PROG_ORDER</code>&nbsp;prog_order;<br/>
&nbsp;/*&nbsp;progression order changes&nbsp;*/<br/>
&nbsp;<code>opj_poc_t</code>&nbsp;POC[32];<br/>
&nbsp;/*&nbsp;number of progression order changes&nbsp;(POC), default: 0&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;numpocs;<br/>
&nbsp;/*&nbsp;number of layers&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;tcp_numlayers;<br/>
&nbsp;/*&nbsp;rates of layers&nbsp;*/<br/>
&nbsp;<code>float</code>&nbsp;tcp_rates[100];<br/>
&nbsp;/*&nbsp;different psnr for successive layers&nbsp;*/<br/>
&nbsp;<code>float</code>&nbsp;tcp_distoratio[100];<br/>
&nbsp;/*&nbsp;number of resolutions&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;numresolution;<br/>
&nbsp;/*&nbsp;initial code block width, default: 64&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cblockw_init;<br/>
&nbsp;/*&nbsp;initial code block height, default: 64&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cblockh_init;<br/>
&nbsp;/*&nbsp;mode switch&nbsp;(cblk_style)&nbsp;*/<br/>
&nbsp;/*&nbsp;1 : use the irreversible DWT 9-7,&nbsp;<br/>
&nbsp;&nbsp;0 : use lossless compression&nbsp;(default)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;irreversible;<br/>
&nbsp;/*&nbsp;region of interest: affected component in&nbsp;[0..3],&nbsp;<br/>
&nbsp;&nbsp;-1 means no ROI&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;roi_compno;<br/>
&nbsp;/*&nbsp;region of interest: upshift value&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;roi_shift;<br/>
&nbsp;/*&nbsp;number of precinct size specifications&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;res_spec;<br/>
&nbsp;/*&nbsp;initial precinct width&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;prcw_init[J2K_MAXRLVLS];<br/>
&nbsp;/*&nbsp;initial precinct height&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;prch_init[J2K_MAXRLVLS]; </p>
<p>&nbsp;/*command line encoder parameters&nbsp;(not used inside the library)&nbsp;*/<br/>
&nbsp;/*&nbsp;input file name&nbsp;*/<br/>
&nbsp;<code>char</code>&nbsp;infile[OPJ_PATH_LEN];<br/>
&nbsp;/*&nbsp;output file name&nbsp;*/<br/>
&nbsp;<code>char</code>&nbsp;outfile[OPJ_PATH_LEN];<br/>
&nbsp;/*&nbsp;DEPRECATED. Index generation is now handeld with the&nbsp;<br/>
&nbsp;&nbsp;opj_encode_with_info()&nbsp;function. Set to NULL&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;index_on;<br/>
&nbsp;/*&nbsp;DEPRECATED. Index generation is now handeld with the&nbsp;<br/>
&nbsp;&nbsp;opj_encode_with_info()&nbsp;function. Set to NULL&nbsp;*/<br/>
&nbsp;<code>char</code>&nbsp;index[OPJ_PATH_LEN];<br/>
&nbsp;/*&nbsp;subimage encoding: origin image offset in x direction&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;image_offset_x0;<br/>
&nbsp;/*&nbsp;subimage encoding: origin image offset in y direction&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;image_offset_y0;<br/>
&nbsp;/*&nbsp;subsampling value for dx&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;subsampling_dx;<br/>
&nbsp;/*&nbsp;subsampling value for dy&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;subsampling_dy;<br/>
&nbsp;/*&nbsp;input file format&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;decod_format;<br/>
&nbsp;/*&nbsp;output file format: see OPJ_CODEC_FORMAT&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;cod_format; </p>
<p>&nbsp;/*JPWL encoding parameters&nbsp;*/<br/>
&nbsp;/*&nbsp;enables writing of EPC in MH, thus activating JPWL&nbsp;*/<br/>
&nbsp;<code>bool</code>&nbsp;jpwl_epc_on;<br/>
&nbsp;/*&nbsp;error protection method for MH&nbsp;(0,1,16,32,37-128)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_hprot_MH;<br/>
&nbsp;/*&nbsp;tile number of header protection specification&nbsp;(&gt;=0)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_hprot_TPH_tileno[JPWL_MAX_NO_TILESPECS];<br/>
&nbsp;/*&nbsp;error protection methods for TPHs&nbsp;(0,1,16,32,37-128)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_hprot_TPH[JPWL_MAX_NO_TILESPECS];<br/>
&nbsp;/*&nbsp;tile number of packet protection specification&nbsp;(&gt;=0)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_pprot_tileno[JPWL_MAX_NO_PACKSPECS];<br/>
&nbsp;/*&nbsp;packet number of packet protection specification&nbsp;(&gt;=0)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_pprot_packno[JPWL_MAX_NO_PACKSPECS];<br/>
&nbsp;/*&nbsp;error protection methods for packets&nbsp;(0,1,16,32,37-128)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_pprot[JPWL_MAX_NO_PACKSPECS];<br/>
&nbsp;/*&nbsp;enables writing of ESD,&nbsp;(0=no/1/2 bytes)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_sens_size;<br/>
&nbsp;/*&nbsp;sensitivity addressing size&nbsp;(0=auto/2/4 bytes)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_sens_addr;<br/>
&nbsp;/*&nbsp;sensitivity range&nbsp;(0-3)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_sens_range;<br/>
&nbsp;/*&nbsp;sensitivity method for MH&nbsp;(-1=no,0-7)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_sens_MH;<br/>
&nbsp;/*&nbsp;tile number of sensitivity specification&nbsp;(&gt;=0)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_sens_TPH_tileno[JPWL_MAX_NO_TILESPECS];<br/>
&nbsp;/*&nbsp;sensitivity methods for TPHs&nbsp;(-1=no,0-7)&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;jpwl_sens_TPH[JPWL_MAX_NO_TILESPECS]; </p>
<p>&nbsp;/*&nbsp;Digital Cinema compliance: OFF-not compliant,&nbsp;<br/>
&nbsp;CINEMA2K_24, CINEMA2K_48, CINEMA4K_24&nbsp;*/<br/>
&nbsp;<code>OPJ_CINEMA_MODE</code>&nbsp;cp_cinema;<br/>
&nbsp;/*&nbsp;Maximum rate for each component.&nbsp;<br/>
&nbsp;&nbsp;If&nbsp;==&nbsp;0, component size limitation is not considered&nbsp;*/<br/>
&nbsp;<code>int</code>&nbsp;max_comp_size;<br/>
&nbsp;/*&nbsp;Profile name*/<br/>
&nbsp;<code>OPJ_RSIZ_CAPABILITIES</code>&nbsp;cp_rsiz;<br/>
&nbsp;/*&nbsp;Tile part generation*/<br/>
&nbsp;<code>char</code>&nbsp;tp_on;<br/>
&nbsp;/*&nbsp;Flag for Tile part generation*/<br/>
&nbsp;<code>char</code>&nbsp;tp_flag;<br/>
&nbsp;/*&nbsp;MCT&nbsp;(multiple component transform)&nbsp;*/<br/>
&nbsp;<code>char</code>&nbsp;tcp_mct;<br/>
 } opj_cparameters_t; </p>
<h2>AUTHORS</h2>
<p> Copyright (c) 2002-2007, Communications and Remote Sensing Laboratory, Universite catholique de Louvain (UCL), Belgium </p>
<p> Copyright (c) 2002-2007, Professor Benoit Macq </p>
<p> Copyright (c) 2001-2003, David Janssens </p>
<p> Copyright (c) 2002-2003, Yannick Verschueren </p>
<p> Copyright (c) 2003-2007, Francois-Olivier Devaux and Antonin Descampe </p>
<p> Copyright (c) 2005, Herve Drolon, FreeImage Team </p>
<p> Copyright (c) 2006-2007, Parvatha Elangovan </p>
<h2>SEE ALSO</h2>
<p> <code>image_to_j2k</code>(1) <code>j2k_to_image</code>(1) <code>j2k_dump</code>(1) </p>
<p> <code>JPWL_image_to_j2k</code>(1) <code>JPWL_j2k_to_image</code>(1) </p>
<p> <code>extract_j2k_from_mj2</code>(1) <code>wrap_j2k_in_mj2</code>(1) <code>frames_to_mj2</code>(1) <code>mj2_to_frames</code>(1) </p>
