---
title: "Image::PNG::Const(3)"
name: "image-png-const"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-png-const/"
description: "Image::PNG::Const – Constants for libpng"
---

<p>Image::PNG::Const – Constants for libpng</p> <h2>SYNOPSIS</h2>
<pre><code>    # Get just the constants you need:
    use Image::PNG::Const qw/PNG_TRANSFORM_INVERT_ALPHA
                             PNG_COLOR_MASK_ALPHA/;
    # Get everything:
    use Image::PNG::Const ':all';</code></pre><p>This module is a helper for Image::PNG::Libpng. It contains no functions, only constants.</p><h2>CONSTANTS</h2>
<p>This file contains the following constants, from the header file of the PNG library, &quot;png.h&quot;:</p>
<dl> 
<dt>PNG_AFTER_IDAT</dt> 
<dd>PNG_AFTER_IDAT has value 0x08.</dd> 
<dt>PNG_ALL_FILTERS</dt> 
<dd>PNG_ALL_FILTERS has value ((0x08 | 0x10 | 0x20) | 0x40 | 0x80).</dd> 
<dt>PNG_ALL_MNG_FEATURES</dt> 
<dd>PNG_ALL_MNG_FEATURES has value 0x05.</dd> 
<dt>PNG_ALPHA_ASSOCIATED</dt> 
<dd>PNG_ALPHA_ASSOCIATED has value 1.</dd> 
<dt>PNG_ALPHA_BROKEN</dt> 
<dd>PNG_ALPHA_BROKEN has value 3.</dd> 
<dt>PNG_ALPHA_OPTIMIZED</dt> 
<dd>PNG_ALPHA_OPTIMIZED has value 2.</dd> 
<dt>PNG_ALPHA_PNG</dt> 
<dd>PNG_ALPHA_PNG has value 0.</dd> 
<dt>PNG_ALPHA_PREMULTIPLIED</dt> 
<dd>PNG_ALPHA_PREMULTIPLIED has value 1.</dd> 
<dt>PNG_ALPHA_STANDARD</dt> 
<dd>PNG_ALPHA_STANDARD has value 1.</dd> 
<dt>PNG_ARM_NEON</dt> 
<dd>PNG_ARM_NEON has value 0.</dd> 
<dt>PNG_BACKGROUND_GAMMA_FILE</dt> 
<dd>PNG_BACKGROUND_GAMMA_FILE has value 2.</dd> 
<dt>PNG_BACKGROUND_GAMMA_SCREEN</dt> 
<dd>PNG_BACKGROUND_GAMMA_SCREEN has value 1.</dd> 
<dt>PNG_BACKGROUND_GAMMA_UNIQUE</dt> 
<dd>PNG_BACKGROUND_GAMMA_UNIQUE has value 3.</dd> 
<dt>PNG_BACKGROUND_GAMMA_UNKNOWN</dt> 
<dd>PNG_BACKGROUND_GAMMA_UNKNOWN has value 0.</dd> 
<dt>PNG_BLEND_OP_OVER</dt> 
<dd>PNG_BLEND_OP_OVER has value 0x01.</dd> 
<dt>PNG_BLEND_OP_SOURCE</dt> 
<dd>PNG_BLEND_OP_SOURCE has value 0x00.</dd> 
<dt>PNG_COLOR_MASK_ALPHA</dt> 
<dd>PNG_COLOR_MASK_ALPHA has value 4.</dd> 
<dt>PNG_COLOR_MASK_COLOR</dt> 
<dd>PNG_COLOR_MASK_COLOR has value 2.</dd> 
<dt>PNG_COLOR_MASK_PALETTE</dt> 
<dd>PNG_COLOR_MASK_PALETTE has value 1.</dd> 
<dt>PNG_COLOR_TYPE_GA</dt> 
<dd>PNG_COLOR_TYPE_GA has value (4).</dd> 
<dt>PNG_COLOR_TYPE_GRAY</dt> 
<dd>PNG_COLOR_TYPE_GRAY has value 0.</dd> 
<dt>PNG_COLOR_TYPE_GRAY_ALPHA</dt> 
<dd>PNG_COLOR_TYPE_GRAY_ALPHA has value (4).</dd> 
<dt>PNG_COLOR_TYPE_PALETTE</dt> 
<dd>PNG_COLOR_TYPE_PALETTE has value (2 | 1).</dd> 
<dt>PNG_COLOR_TYPE_RGB</dt> 
<dd>PNG_COLOR_TYPE_RGB has value (2).</dd> 
<dt>PNG_COLOR_TYPE_RGBA</dt> 
<dd>PNG_COLOR_TYPE_RGBA has value (2 | 4).</dd> 
<dt>PNG_COLOR_TYPE_RGB_ALPHA</dt> 
<dd>PNG_COLOR_TYPE_RGB_ALPHA has value (2 | 4).</dd> 
<dt>PNG_COMPRESSION_TYPE_BASE</dt> 
<dd>PNG_COMPRESSION_TYPE_BASE has value 0.</dd> 
<dt>PNG_COMPRESSION_TYPE_DEFAULT</dt> 
<dd>PNG_COMPRESSION_TYPE_DEFAULT has value 0.</dd> 
<dt>PNG_CRC_DEFAULT</dt> 
<dd>PNG_CRC_DEFAULT has value 0.</dd> 
<dt>PNG_CRC_ERROR_QUIT</dt> 
<dd>PNG_CRC_ERROR_QUIT has value 1.</dd> 
<dt>PNG_CRC_NO_CHANGE</dt> 
<dd>PNG_CRC_NO_CHANGE has value 5.</dd> 
<dt>PNG_CRC_QUIET_USE</dt> 
<dd>PNG_CRC_QUIET_USE has value 4.</dd> 
<dt>PNG_CRC_WARN_DISCARD</dt> 
<dd>PNG_CRC_WARN_DISCARD has value 2.</dd> 
<dt>PNG_CRC_WARN_USE</dt> 
<dd>PNG_CRC_WARN_USE has value 3.</dd> 
<dt>PNG_DEFAULT_sRGB</dt> 
<dd>PNG_DEFAULT_sRGB has value -1.</dd> 
<dt>PNG_DISPOSE_OP_BACKGROUND</dt> 
<dd>PNG_DISPOSE_OP_BACKGROUND has value 0x01.</dd> 
<dt>PNG_DISPOSE_OP_NONE</dt> 
<dd>PNG_DISPOSE_OP_NONE has value 0x00.</dd> 
<dt>PNG_DISPOSE_OP_PREVIOUS</dt> 
<dd>PNG_DISPOSE_OP_PREVIOUS has value 0x02.</dd> 
<dt>PNG_EQUATION_ARBITRARY</dt> 
<dd>PNG_EQUATION_ARBITRARY has value 2.</dd> 
<dt>PNG_EQUATION_BASE_E</dt> 
<dd>PNG_EQUATION_BASE_E has value 1.</dd> 
<dt>PNG_EQUATION_HYPERBOLIC</dt> 
<dd>PNG_EQUATION_HYPERBOLIC has value 3.</dd> 
<dt>PNG_EQUATION_LINEAR</dt> 
<dd>PNG_EQUATION_LINEAR has value 0.</dd> 
<dt>PNG_ERROR_ACTION_ERROR</dt> 
<dd>PNG_ERROR_ACTION_ERROR has value 3.</dd> 
<dt>PNG_ERROR_ACTION_NONE</dt> 
<dd>PNG_ERROR_ACTION_NONE has value 1.</dd> 
<dt>PNG_ERROR_ACTION_WARN</dt> 
<dd>PNG_ERROR_ACTION_WARN has value 2.</dd> 
<dt>PNG_FAST_FILTERS</dt> 
<dd>PNG_FAST_FILTERS has value (0x08 | 0x10 | 0x20).</dd> 
<dt>PNG_FILLER_AFTER</dt> 
<dd>PNG_FILLER_AFTER has value 1.</dd> 
<dt>PNG_FILLER_BEFORE</dt> 
<dd>PNG_FILLER_BEFORE has value 0.</dd> 
<dt>PNG_FILTER_AVG</dt> 
<dd>PNG_FILTER_AVG has value 0x40.</dd> 
<dt>PNG_FILTER_HEURISTIC_DEFAULT</dt> 
<dd>PNG_FILTER_HEURISTIC_DEFAULT has value 0.</dd> 
<dt>PNG_FILTER_HEURISTIC_UNWEIGHTED</dt> 
<dd>PNG_FILTER_HEURISTIC_UNWEIGHTED has value 1.</dd> 
<dt>PNG_FILTER_HEURISTIC_WEIGHTED</dt> 
<dd>PNG_FILTER_HEURISTIC_WEIGHTED has value 2.</dd> 
<dt>PNG_FILTER_NONE</dt> 
<dd>PNG_FILTER_NONE has value 0x08.</dd> 
<dt>PNG_FILTER_PAETH</dt> 
<dd>PNG_FILTER_PAETH has value 0x80.</dd> 
<dt>PNG_FILTER_SUB</dt> 
<dd>PNG_FILTER_SUB has value 0x10.</dd> 
<dt>PNG_FILTER_TYPE_BASE</dt> 
<dd>PNG_FILTER_TYPE_BASE has value 0.</dd> 
<dt>PNG_FILTER_TYPE_DEFAULT</dt> 
<dd>PNG_FILTER_TYPE_DEFAULT has value 0.</dd> 
<dt>PNG_FILTER_UP</dt> 
<dd>PNG_FILTER_UP has value 0x20.</dd> 
<dt>PNG_FILTER_VALUE_AVG</dt> 
<dd>PNG_FILTER_VALUE_AVG has value 3.</dd> 
<dt>PNG_FILTER_VALUE_NONE</dt> 
<dd>PNG_FILTER_VALUE_NONE has value 0.</dd> 
<dt>PNG_FILTER_VALUE_PAETH</dt> 
<dd>PNG_FILTER_VALUE_PAETH has value 4.</dd> 
<dt>PNG_FILTER_VALUE_SUB</dt> 
<dd>PNG_FILTER_VALUE_SUB has value 1.</dd> 
<dt>PNG_FILTER_VALUE_UP</dt> 
<dd>PNG_FILTER_VALUE_UP has value 2.</dd> 
<dt>PNG_FLAG_MNG_EMPTY_PLTE</dt> 
<dd>PNG_FLAG_MNG_EMPTY_PLTE has value 0x01.</dd> 
<dt>PNG_FLAG_MNG_FILTER_64</dt> 
<dd>PNG_FLAG_MNG_FILTER_64 has value 0x04.</dd> 
<dt>PNG_FORMAT_ABGR</dt> 
<dd>PNG_FORMAT_ABGR has value (((0x02|0x10)|0x01)|0x20).</dd> 
<dt>PNG_FORMAT_ABGR_COLORMAP</dt> 
<dd>PNG_FORMAT_ABGR_COLORMAP has value ((((0x02|0x10)|0x01)|0x20)|0x08).</dd> 
<dt>PNG_FORMAT_AG</dt> 
<dd>PNG_FORMAT_AG has value (0x01|0x20).</dd> 
<dt>PNG_FORMAT_ARGB</dt> 
<dd>PNG_FORMAT_ARGB has value ((0x02|0x01)|0x20).</dd> 
<dt>PNG_FORMAT_ARGB_COLORMAP</dt> 
<dd>PNG_FORMAT_ARGB_COLORMAP has value (((0x02|0x01)|0x20)|0x08).</dd> 
<dt>PNG_FORMAT_BGR</dt> 
<dd>PNG_FORMAT_BGR has value (0x02|0x10).</dd> 
<dt>PNG_FORMAT_BGRA</dt> 
<dd>PNG_FORMAT_BGRA has value ((0x02|0x10)|0x01).</dd> 
<dt>PNG_FORMAT_BGRA_COLORMAP</dt> 
<dd>PNG_FORMAT_BGRA_COLORMAP has value (((0x02|0x10)|0x01)|0x08).</dd> 
<dt>PNG_FORMAT_BGR_COLORMAP</dt> 
<dd>PNG_FORMAT_BGR_COLORMAP has value ((0x02|0x10)|0x08).</dd> 
<dt>PNG_FORMAT_FLAG_AFIRST</dt> 
<dd>PNG_FORMAT_FLAG_AFIRST has value 0x20.</dd> 
<dt>PNG_FORMAT_FLAG_ALPHA</dt> 
<dd>PNG_FORMAT_FLAG_ALPHA has value 0x01.</dd> 
<dt>PNG_FORMAT_FLAG_ASSOCIATED_ALPHA</dt> 
<dd>PNG_FORMAT_FLAG_ASSOCIATED_ALPHA has value 0x40.</dd> 
<dt>PNG_FORMAT_FLAG_BGR</dt> 
<dd>PNG_FORMAT_FLAG_BGR has value 0x10.</dd> 
<dt>PNG_FORMAT_FLAG_COLOR</dt> 
<dd>PNG_FORMAT_FLAG_COLOR has value 0x02.</dd> 
<dt>PNG_FORMAT_FLAG_COLORMAP</dt> 
<dd>PNG_FORMAT_FLAG_COLORMAP has value 0x08.</dd> 
<dt>PNG_FORMAT_FLAG_LINEAR</dt> 
<dd>PNG_FORMAT_FLAG_LINEAR has value 0x04.</dd> 
<dt>PNG_FORMAT_GA</dt> 
<dd>PNG_FORMAT_GA has value 0x01.</dd> 
<dt>PNG_FORMAT_GRAY</dt> 
<dd>PNG_FORMAT_GRAY has value 0.</dd> 
<dt>PNG_FORMAT_LINEAR_RGB</dt> 
<dd>PNG_FORMAT_LINEAR_RGB has value (0x04|0x02).</dd> 
<dt>PNG_FORMAT_LINEAR_Y</dt> 
<dd>PNG_FORMAT_LINEAR_Y has value 0x04.</dd> 
<dt>PNG_FORMAT_LINEAR_Y_ALPHA</dt> 
<dd>PNG_FORMAT_LINEAR_Y_ALPHA has value (0x04|0x01).</dd> 
<dt>PNG_FORMAT_RGB</dt> 
<dd>PNG_FORMAT_RGB has value 0x02.</dd> 
<dt>PNG_FORMAT_RGBA</dt> 
<dd>PNG_FORMAT_RGBA has value (0x02|0x01).</dd> 
<dt>PNG_FORMAT_RGBA_COLORMAP</dt> 
<dd>PNG_FORMAT_RGBA_COLORMAP has value ((0x02|0x01)|0x08).</dd> 
<dt>PNG_FORMAT_RGB_COLORMAP</dt> 
<dd>PNG_FORMAT_RGB_COLORMAP has value (0x02|0x08).</dd> 
<dt>PNG_FP_1</dt> 
<dd>PNG_FP_1 has value 100000.</dd> 
<dt>PNG_FP_HALF</dt> 
<dd>PNG_FP_HALF has value 50000.</dd> 
<dt>PNG_FP_MIN</dt> 
<dd>PNG_FP_MIN has value (-PNG_FP_MAX).</dd> 
<dt>PNG_FREE_ALL</dt> 
<dd>PNG_FREE_ALL has value 0xffff.</dd> 
<dt>PNG_FREE_EXIF</dt> 
<dd>PNG_FREE_EXIF has value 0x8000.</dd> 
<dt>PNG_FREE_HIST</dt> 
<dd>PNG_FREE_HIST has value 0x0008.</dd> 
<dt>PNG_FREE_ICCP</dt> 
<dd>PNG_FREE_ICCP has value 0x0010.</dd> 
<dt>PNG_FREE_MUL</dt> 
<dd>PNG_FREE_MUL has value 0x4220.</dd> 
<dt>PNG_FREE_PCAL</dt> 
<dd>PNG_FREE_PCAL has value 0x0080.</dd> 
<dt>PNG_FREE_PLTE</dt> 
<dd>PNG_FREE_PLTE has value 0x1000.</dd> 
<dt>PNG_FREE_ROWS</dt> 
<dd>PNG_FREE_ROWS has value 0x0040.</dd> 
<dt>PNG_FREE_SCAL</dt> 
<dd>PNG_FREE_SCAL has value 0x0100.</dd> 
<dt>PNG_FREE_SPLT</dt> 
<dd>PNG_FREE_SPLT has value 0x0020.</dd> 
<dt>PNG_FREE_TEXT</dt> 
<dd>PNG_FREE_TEXT has value 0x4000.</dd> 
<dt>PNG_FREE_TRNS</dt> 
<dd>PNG_FREE_TRNS has value 0x2000.</dd> 
<dt>PNG_FREE_UNKN</dt> 
<dd>PNG_FREE_UNKN has value 0x0200.</dd> 
<dt>PNG_GAMMA_LINEAR</dt> 
<dd>PNG_GAMMA_LINEAR has value 100000.</dd> 
<dt>PNG_GAMMA_MAC_18</dt> 
<dd>PNG_GAMMA_MAC_18 has value -2.</dd> 
<dt>PNG_GAMMA_THRESHOLD</dt> 
<dd>PNG_GAMMA_THRESHOLD has value (PNG_GAMMA_THRESHOLD_FIXED*.00001).</dd> 
<dt>PNG_GAMMA_sRGB</dt> 
<dd>PNG_GAMMA_sRGB has value 220000.</dd> 
<dt>PNG_HANDLE_CHUNK_ALWAYS</dt> 
<dd>PNG_HANDLE_CHUNK_ALWAYS has value 3.</dd> 
<dt>PNG_HANDLE_CHUNK_AS_DEFAULT</dt> 
<dd>PNG_HANDLE_CHUNK_AS_DEFAULT has value 0.</dd> 
<dt>PNG_HANDLE_CHUNK_IF_SAFE</dt> 
<dd>PNG_HANDLE_CHUNK_IF_SAFE has value 2.</dd> 
<dt>PNG_HANDLE_CHUNK_NEVER</dt> 
<dd>PNG_HANDLE_CHUNK_NEVER has value 1.</dd> 
<dt>PNG_HAVE_IHDR</dt> 
<dd>PNG_HAVE_IHDR has value 0x01.</dd> 
<dt>PNG_HAVE_PLTE</dt> 
<dd>PNG_HAVE_PLTE has value 0x02.</dd> 
<dt>PNG_IGNORE_ADLER32</dt> 
<dd>PNG_IGNORE_ADLER32 has value 8.</dd> 
<dt>PNG_IMAGE_ERROR</dt> 
<dd>PNG_IMAGE_ERROR has value 2.</dd> 
<dt>PNG_IMAGE_FLAG_16BIT_sRGB</dt> 
<dd>PNG_IMAGE_FLAG_16BIT_sRGB has value 0x04.</dd> 
<dt>PNG_IMAGE_FLAG_COLORSPACE_NOT_sRGB</dt> 
<dd>PNG_IMAGE_FLAG_COLORSPACE_NOT_sRGB has value 0x01.</dd> 
<dt>PNG_IMAGE_FLAG_FAST</dt> 
<dd>PNG_IMAGE_FLAG_FAST has value 0x02.</dd> 
<dt>PNG_IMAGE_VERSION</dt> 
<dd>PNG_IMAGE_VERSION has value 1.</dd> 
<dt>PNG_IMAGE_WARNING</dt> 
<dd>PNG_IMAGE_WARNING has value 1.</dd> 
<dt>PNG_INFO_IDAT</dt> 
<dd>PNG_INFO_IDAT has value 0x8000.</dd> 
<dt>PNG_INFO_PLTE</dt> 
<dd>PNG_INFO_PLTE has value 0x0008.</dd> 
<dt>PNG_INFO_acTL</dt> 
<dd>PNG_INFO_acTL has value 0x100000.</dd> 
<dt>PNG_INFO_bKGD</dt> 
<dd>PNG_INFO_bKGD has value 0x0020.</dd> 
<dt>PNG_INFO_cHRM</dt> 
<dd>PNG_INFO_cHRM has value 0x0004.</dd> 
<dt>PNG_INFO_cICP</dt> 
<dd>PNG_INFO_cICP has value 0x20000.</dd> 
<dt>PNG_INFO_cLLI</dt> 
<dd>PNG_INFO_cLLI has value 0x40000.</dd> 
<dt>PNG_INFO_eXIf</dt> 
<dd>PNG_INFO_eXIf has value 0x10000.</dd> 
<dt>PNG_INFO_fcTL</dt> 
<dd>PNG_INFO_fcTL has value 0x200000.</dd> 
<dt>PNG_INFO_fdAT</dt> 
<dd>PNG_INFO_fdAT has value 0x400000.</dd> 
<dt>PNG_INFO_gAMA</dt> 
<dd>PNG_INFO_gAMA has value 0x0001.</dd> 
<dt>PNG_INFO_hIST</dt> 
<dd>PNG_INFO_hIST has value 0x0040.</dd> 
<dt>PNG_INFO_iCCP</dt> 
<dd>PNG_INFO_iCCP has value 0x1000.</dd> 
<dt>PNG_INFO_mDCV</dt> 
<dd>PNG_INFO_mDCV has value 0x80000.</dd> 
<dt>PNG_INFO_oFFs</dt> 
<dd>PNG_INFO_oFFs has value 0x0100.</dd> 
<dt>PNG_INFO_pCAL</dt> 
<dd>PNG_INFO_pCAL has value 0x0400.</dd> 
<dt>PNG_INFO_pHYs</dt> 
<dd>PNG_INFO_pHYs has value 0x0080.</dd> 
<dt>PNG_INFO_sBIT</dt> 
<dd>PNG_INFO_sBIT has value 0x0002.</dd> 
<dt>PNG_INFO_sCAL</dt> 
<dd>PNG_INFO_sCAL has value 0x4000.</dd> 
<dt>PNG_INFO_sPLT</dt> 
<dd>PNG_INFO_sPLT has value 0x2000.</dd> 
<dt>PNG_INFO_sRGB</dt> 
<dd>PNG_INFO_sRGB has value 0x0800.</dd> 
<dt>PNG_INFO_tIME</dt> 
<dd>PNG_INFO_tIME has value 0x0200.</dd> 
<dt>PNG_INFO_tRNS</dt> 
<dd>PNG_INFO_tRNS has value 0x0010.</dd> 
<dt>PNG_INTERLACE_ADAM7</dt> 
<dd>PNG_INTERLACE_ADAM7 has value 1.</dd> 
<dt>PNG_INTERLACE_ADAM7_PASSES</dt> 
<dd>PNG_INTERLACE_ADAM7_PASSES has value 7.</dd> 
<dt>PNG_INTERLACE_NONE</dt> 
<dd>PNG_INTERLACE_NONE has value 0.</dd> 
<dt>PNG_INTRAPIXEL_DIFFERENCING</dt> 
<dd>PNG_INTRAPIXEL_DIFFERENCING has value 64.</dd> 
<dt>PNG_IO_CHUNK_CRC</dt> 
<dd>PNG_IO_CHUNK_CRC has value 0x0080.</dd> 
<dt>PNG_IO_CHUNK_DATA</dt> 
<dd>PNG_IO_CHUNK_DATA has value 0x0040.</dd> 
<dt>PNG_IO_CHUNK_HDR</dt> 
<dd>PNG_IO_CHUNK_HDR has value 0x0020.</dd> 
<dt>PNG_IO_MASK_LOC</dt> 
<dd>PNG_IO_MASK_LOC has value 0x00f0.</dd> 
<dt>PNG_IO_MASK_OP</dt> 
<dd>PNG_IO_MASK_OP has value 0x000f.</dd> 
<dt>PNG_IO_NONE</dt> 
<dd>PNG_IO_NONE has value 0x0000.</dd> 
<dt>PNG_IO_READING</dt> 
<dd>PNG_IO_READING has value 0x0001.</dd> 
<dt>PNG_IO_SIGNATURE</dt> 
<dd>PNG_IO_SIGNATURE has value 0x0010.</dd> 
<dt>PNG_IO_WRITING</dt> 
<dd>PNG_IO_WRITING has value 0x0002.</dd> 
<dt>PNG_ITXT_COMPRESSION_NONE</dt> 
<dd>PNG_ITXT_COMPRESSION_NONE has value 1.</dd> 
<dt>PNG_ITXT_COMPRESSION_zTXt</dt> 
<dd>PNG_ITXT_COMPRESSION_zTXt has value 2.</dd> 
<dt>PNG_KEYWORD_MAX_LENGTH</dt> 
<dd>PNG_KEYWORD_MAX_LENGTH has value 79.</dd> 
<dt>PNG_MAXIMUM_INFLATE_WINDOW</dt> 
<dd>PNG_MAXIMUM_INFLATE_WINDOW has value 2.</dd> 
<dt>PNG_MAX_PALETTE_LENGTH</dt> 
<dd>PNG_MAX_PALETTE_LENGTH has value 256.</dd> 
<dt>PNG_MIPS_MMI</dt> 
<dd>PNG_MIPS_MMI has value 12.</dd> 
<dt>PNG_MIPS_MSA</dt> 
<dd>PNG_MIPS_MSA has value 6.</dd> 
<dt>PNG_NO_FILTERS</dt> 
<dd>PNG_NO_FILTERS has value 0x00.</dd> 
<dt>PNG_OFFSET_MICROMETER</dt> 
<dd>PNG_OFFSET_MICROMETER has value 1.</dd> 
<dt>PNG_OFFSET_PIXEL</dt> 
<dd>PNG_OFFSET_PIXEL has value 0.</dd> 
<dt>PNG_OPTION_INVALID</dt> 
<dd>PNG_OPTION_INVALID has value 1.</dd> 
<dt>PNG_OPTION_NEXT</dt> 
<dd>PNG_OPTION_NEXT has value 16.</dd> 
<dt>PNG_OPTION_OFF</dt> 
<dd>PNG_OPTION_OFF has value 2.</dd> 
<dt>PNG_OPTION_ON</dt> 
<dd>PNG_OPTION_ON has value 3.</dd> 
<dt>PNG_OPTION_UNSET</dt> 
<dd>PNG_OPTION_UNSET has value 0.</dd> 
<dt>PNG_POWERPC_VSX</dt> 
<dd>PNG_POWERPC_VSX has value 10.</dd> 
<dt>PNG_RESOLUTION_METER</dt> 
<dd>PNG_RESOLUTION_METER has value 1.</dd> 
<dt>PNG_RESOLUTION_UNKNOWN</dt> 
<dd>PNG_RESOLUTION_UNKNOWN has value 0.</dd> 
<dt>PNG_RGB_TO_GRAY_DEFAULT</dt> 
<dd>PNG_RGB_TO_GRAY_DEFAULT has value (-1).</dd> 
<dt>PNG_RISCV_RVV</dt> 
<dd>PNG_RISCV_RVV has value 14.</dd> 
<dt>PNG_SCALE_METER</dt> 
<dd>PNG_SCALE_METER has value 1.</dd> 
<dt>PNG_SCALE_RADIAN</dt> 
<dd>PNG_SCALE_RADIAN has value 2.</dd> 
<dt>PNG_SCALE_UNKNOWN</dt> 
<dd>PNG_SCALE_UNKNOWN has value 0.</dd> 
<dt>PNG_SKIP_sRGB_CHECK_PROFILE</dt> 
<dd>PNG_SKIP_sRGB_CHECK_PROFILE has value 4.</dd> 
<dt>PNG_TEXT_COMPRESSION_NONE</dt> 
<dd>PNG_TEXT_COMPRESSION_NONE has value -1.</dd> 
<dt>PNG_TEXT_COMPRESSION_NONE_WR</dt> 
<dd>PNG_TEXT_COMPRESSION_NONE_WR has value -3.</dd> 
<dt>PNG_TEXT_COMPRESSION_zTXt</dt> 
<dd>PNG_TEXT_COMPRESSION_zTXt has value 0.</dd> 
<dt>PNG_TEXT_COMPRESSION_zTXt_WR</dt> 
<dd>PNG_TEXT_COMPRESSION_zTXt_WR has value -2.</dd> 
<dt>PNG_TRANSFORM_BGR</dt> 
<dd>PNG_TRANSFORM_BGR has value 0x0080.</dd> 
<dt>PNG_TRANSFORM_EXPAND</dt> 
<dd>PNG_TRANSFORM_EXPAND has value 0x0010.</dd> 
<dt>PNG_TRANSFORM_EXPAND_16</dt> 
<dd>PNG_TRANSFORM_EXPAND_16 has value 0x4000.</dd> 
<dt>PNG_TRANSFORM_GRAY_TO_RGB</dt> 
<dd>PNG_TRANSFORM_GRAY_TO_RGB has value 0x2000.</dd> 
<dt>PNG_TRANSFORM_IDENTITY</dt> 
<dd>PNG_TRANSFORM_IDENTITY has value 0x0000.</dd> 
<dt>PNG_TRANSFORM_INVERT_ALPHA</dt> 
<dd>PNG_TRANSFORM_INVERT_ALPHA has value 0x0400.</dd> 
<dt>PNG_TRANSFORM_INVERT_MONO</dt> 
<dd>PNG_TRANSFORM_INVERT_MONO has value 0x0020.</dd> 
<dt>PNG_TRANSFORM_PACKING</dt> 
<dd>PNG_TRANSFORM_PACKING has value 0x0004.</dd> 
<dt>PNG_TRANSFORM_PACKSWAP</dt> 
<dd>PNG_TRANSFORM_PACKSWAP has value 0x0008.</dd> 
<dt>PNG_TRANSFORM_SCALE_16</dt> 
<dd>PNG_TRANSFORM_SCALE_16 has value 0x8000.</dd> 
<dt>PNG_TRANSFORM_SHIFT</dt> 
<dd>PNG_TRANSFORM_SHIFT has value 0x0040.</dd> 
<dt>PNG_TRANSFORM_STRIP_16</dt> 
<dd>PNG_TRANSFORM_STRIP_16 has value 0x0001.</dd> 
<dt>PNG_TRANSFORM_STRIP_ALPHA</dt> 
<dd>PNG_TRANSFORM_STRIP_ALPHA has value 0x0002.</dd> 
<dt>PNG_TRANSFORM_STRIP_FILLER</dt> 
<dd>PNG_TRANSFORM_STRIP_FILLER has value 0x0800.</dd> 
<dt>PNG_TRANSFORM_STRIP_FILLER_AFTER</dt> 
<dd>PNG_TRANSFORM_STRIP_FILLER_AFTER has value 0x1000.</dd> 
<dt>PNG_TRANSFORM_STRIP_FILLER_BEFORE</dt> 
<dd>PNG_TRANSFORM_STRIP_FILLER_BEFORE has value 0x0800.</dd> 
<dt>PNG_TRANSFORM_SWAP_ALPHA</dt> 
<dd>PNG_TRANSFORM_SWAP_ALPHA has value 0x0100.</dd> 
<dt>PNG_TRANSFORM_SWAP_ENDIAN</dt> 
<dd>PNG_TRANSFORM_SWAP_ENDIAN has value 0x0200.</dd> 
<dt>PNG_sRGB_INTENT_ABSOLUTE</dt> 
<dd>PNG_sRGB_INTENT_ABSOLUTE has value 3.</dd> 
<dt>PNG_sRGB_INTENT_PERCEPTUAL</dt> 
<dd>PNG_sRGB_INTENT_PERCEPTUAL has value 0.</dd> 
<dt>PNG_sRGB_INTENT_RELATIVE</dt> 
<dd>PNG_sRGB_INTENT_RELATIVE has value 1.</dd> 
<dt>PNG_sRGB_INTENT_SATURATION</dt> 
<dd>PNG_sRGB_INTENT_SATURATION has value 2.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing is exported by default, but all the symbols in this module can be exported on request. There is one export tag, 'all', which exports all the symbols in this module:</p>

<pre>    use Image::PNG::Const ':all';
</pre> <h2>ABOUT THIS MODULE</h2>
<p>This Perl module was generated from the file <i>png.h</i> supplied with version 1.6.45 of libpng.</p> <h2>AUTHOR</h2>
<p>Ben Bullock, &lt;benkasminbullock@gmail.com&gt;</p> <h2>COPYRIGHT &amp; LICENCE</h2>
<p>This package and associated files are copyright (C) 2011-2026 Ben Bullock.</p>
<p>You can use, copy, modify and redistribute this package and associated files under the Perl Artistic Licence or the GNU General Public Licence.</p>
