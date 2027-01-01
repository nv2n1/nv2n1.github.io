---
title: "opj_decompress(1)"
name: "opj_decompress"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opj_decompress/"
description: "opj_decompress – This program reads in a jpeg2000 image and converts it to another image type. It is part of the OpenJPEG library."
---

<p>opj_decompress – This program reads in a jpeg2000 image and converts it to another image type. It is part of the OpenJPEG library.</p>
<p>Valid input image extensions are <b>.j2k, .jp2, .j2c, .jpt</b></p>
<p>Valid output image extensions are <b>.bmp, .pgm, .pgx, .png, .pnm, .ppm, .raw, .tga, .tif . For PNG resp. TIF it needs libpng resp. libtiff .</b></p> <h2>SYNOPSIS</h2>
<p>opj_decompress -i infile.j2k -o outfile.png</p><p>opj_decompress -ImgDir images/ -OutFor bmp</p><p>opj_decompress -h Print help message and exit</p><p>See JPWL OPTIONS for special options</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-i name</b></dt> 
<dd>(jpeg2000 input file name)</dd> 
<dt><b>-l n</b></dt> 
<dd>n is the maximum number of quality layers to decode. See LAYERS below)</dd> 
<dt><b>-o name</b></dt> 
<dd>(output file name with extension)</dd> 
<dt><b>-r n</b></dt> 
<dd>(n is the highest resolution level to be discarded. See REDUCTION below)</dd> 
<dt><b>-x name</b></dt> 
<dd>(use name as index file and fill it)</dd> 
<dt><b>-ImgDir directory_name</b></dt> 
<dd>(directory containing input files)</dd> 
<dt><b>-OutFor ext</b></dt> 
<dd>(extension for output files)</dd>
</dl> <h2>JPIP OPTIONS</h2>
<p>Options usable only if the library has been compiled with <b>BUILD_JPIP</b></p>
<dl> 
<dt><b>-jpip</b></dt> 
<dd>Embed index table box into the output JP2 file (compulsory for JPIP)</dd> 
<dt><b>-TP R</b></dt> 
<dd>Partition a tile into tile parts of different resolution levels (compulsory for JPT-stream)</dd>
</dl> <h2>JPWL OPTIONS</h2>
<p>Options usable only if the library has been compiled with <b>BUILD_JPWL</b></p>
<dl> 
<dt><b>-W c[=Nc] (Nc is the number of expected components in the codestream; default:3)</b></dt> 
 
<dt><b>-W t[=Nt] (Nt is the maximum number of tiles in the codestream; default:8192)</b></dt> 
 
<dt><b>-W c[=Nc]<b>, t</b>[=Nt] (same as above)</b></dt> 

</dl> <h2>REDUCTION</h2>
<p>Set the number of highest resolution levels to be discarded. The image resolution is effectively divided by 2 to the power of the number of discarded levels. The reduce factor is limited by the smallest total number of decomposition levels among tiles.</p> <h2>TILES</h2>
<p>Set the maximum number of quality layers to decode. If there are less quality layers than the specified number, all the quality layers are decoded.</p> <h2>AUTHORS</h2>
<p>Copyright (c) 2002-2014, Universite catholique de Louvain (UCL), Belgium <br/> Copyright (c) 2002-2014, Professor Benoit Macq <br/> Copyright (c) 2001-2003, David Janssens <br/> Copyright (c) 2002-2003, Yannick Verschueren <br/> Copyright (c) 2003-2007, Francois-Olivier Devaux and Antonin Descampe <br/> Copyright (c) 2005, Herve Drolon, FreeImage Team <br/> Copyright (c) 2006-2007, Parvatha Elangovan</p> <h2>SEE ALSO</h2>
<p>opj_compress(1) opj_dump(1)</p>
