---
title: "opj_compress(1)"
name: "opj_compress"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opj_compress/"
description: "opj_compress – This program reads in an image of a certain type and converts it to a jpeg2000 file. It is part of the OpenJPEG library."
---

<p>opj_compress – This program reads in an image of a certain type and converts it to a jpeg2000 file. It is part of the OpenJPEG library.</p>
<p>Valid input image extensions are <b>.bmp, .pgm, .pgx, .png, .pnm, .ppm, .raw, .tga, .tif . For PNG resp. TIF it needs libpng resp. libtiff .</b></p>
<p>Valid output image extensions are <b>.j2k, .jp2</b></p> <h2>SYNOPSIS</h2>
<p>opj_compress -i infile.bmp -o outfile.j2k</p><p>opj_compress -ImgDir directory_name -OutFor jp2</p><p>opj_compress -h Print a help message and exit.</p><p>See JPWL OPTIONS for special options</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-b n,n</b></dt> 
<dd>(Size of code block (e.g. -b 32,32). Default: 64 x 64)</dd> 
<dt><b>-c n</b></dt> 
<dd>(Size of precinct (e.g. -c 128,128). Default: 2^15 x 2^15)</dd> 
<dt><b>-cinema2K fps</b></dt> 
<dd>Digital Cinema 2K profile compliant codestream. Valid <b>fps</b> values are 24 or 48.</dd> 
<dt><b>-cinema4K</b></dt> 
<dd>Digital Cinema 4K profile compliant codestream. Does not need an fps: default is 24 fps.</dd> 
<dt><b>-d X,Y</b></dt> 
<dd>(Offset of image origin (e.g. -d 150,300))</dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-i name</b></dt> 
<dd>(input file name)</dd> 
<dt><b>-n n</b></dt> 
<dd>(Number of resolutions. Default: 6)</dd> 
<dt><b>-o name</b></dt> 
<dd>(output file name)</dd> 
<dt><b>-p name</b></dt> 
<dd>Progression order. <b>name</b> can be one out of:LRCP, RLCP, RPCL, PCRL, CPRL. Default: LRCP.</dd> 
<dt><b>-q n</b></dt> 
<dd>different psnr for successive layers <br/> <b>Note: (options -r and -q cannot be used together)</b></dd> 
<dt><b>-r n</b></dt> 
<dd>different compression ratio(s) for successive layers. The rate specified for each quality level is the desired compression factor. <br/> <b>Note: (options -r and -q cannot be used together)</b></dd> 
<dt><b>-s X,Y</b></dt> 
<dd>sub-sampling factor (e.g. -s 2,2). Default: No sub-sampling in x or y direction. <br/> <b>Remark: sub-sampling bigger than 2 can produce errors.</b></dd> 
<dt><b>-t W,H</b></dt> 
<dd>(Size of tile (e.g. -t 512,512) )</dd> 
<dt><b>-x name</b></dt> 
<dd>(Create index file and fill it. Default: no index file)</dd> 
<dt><b>-EPH</b></dt> 
<dd>(Write EPH marker after each header packet. Default:no EPH)</dd> 
<dt><b>-F rawWidth,rawHeight,rawComp,rawBitDepth,s_or_u</b></dt> 
<dd>characteristics of the raw input image</dd> 
<dt><b>-I</b></dt> 
<dd>(Use the irreversible DWT 9-7. Default: Reversible DWT 5-3)</dd> 
<dt><b>-ImgDir directory_name</b></dt> 
<dd>(directory containing input files)</dd> 
<dt><b>-M n</b></dt> 
<dd>mode switch with values: 1, 2, 4, 8, 16, 32. Default:No mode switch activated. <br/> <i>Meaning:</i> <br/> BYPASS(1) <br/> RESET(2) <br/> RESTART(4) <br/> VSC(8) <br/> ERTERM(16) <br/> SEGMARK(32) <br/> Values can be added: RESTART(4) + RESET(2) + SEGMARK(32) = -M 38</dd> 
<dt><b>-OutFor ext</b></dt> 
<dd>(extension for output files)</dd> 
<dt><b>-POC TtileNr=resolutionStart, componentStart, layerEnd, resolutionEnd, componentEnd, progressionOrder</b></dt> 
<dd>(see Examples)</dd> 
<dt><b>-ROI c=n,U=n</b></dt> 
<dd>quantization indices upshifted for component c (0 or 1 or 2) with a value of U (&gt;= 0 and &lt;= 37) <br/> e.g. <b>-ROI c=0,U=25</b></dd> 
<dt><b>-SOP</b></dt> 
<dd>(Write SOP marker before each packet. Default: No SOP marker in the codestream.)</dd> 
<dt><b>-T X,Y</b></dt> 
<dd>(Offset of the origin of the tiles (e.g. -T 100,75) )</dd> 
<dt><b>-W</b></dt> 
<dd>(see JPWL OPTIONS)</dd>
</dl> <h2>JPWL OPTIONS</h2>
<p>Options usable only if the library has been compiled with <b>-DUSE_JPWL</b></p>
<p><b>-W h&lt;tilepart&gt;&lt;=type&gt;, s&lt;tilepart&gt;&lt;=method&gt;, a=&lt;addr&gt;, z=&lt;size&gt;, g=&lt;range&gt;, p&lt;tilepart:pack&gt;&lt;=type&gt;</b></p>
<p><b>h selects the header error protection (EPB): <b>type</b> can be</b> <br/> [0=none 1,absent=predefined 16=CRC-16 32=CRC-32 37-128=RS] <br/> if <b>tilepart</b> is absent, it is for main and tile headers <br/> if <b>tilepart</b> is present, it applies from that tile <br/> onwards, up to the next h&lt;&gt; spec, or to the last tilepart <br/> in the codestream (max. 16 specs)</p>
<p><b>p selects the packet error protection (EEP/UEP with EPBs)</b> <br/> to be applied to raw data: <b>type</b> can be <br/> [0=none 1,absent=predefined 16=CRC-16 32=CRC-32 37-128=RS] <br/> if <b>tilepart:pack</b> is absent, it is from tile 0, packet 0 <br/> if <b>tilepart:pack</b> is present, it applies from that tile <br/> and that packet onwards, up to the next packet spec <br/> or to the last packet in the last tilepart in the stream <br/> (max. 16 specs)</p>
<p><b>s enables sensitivity data insertion (ESD): <b>method</b> can be</b> <br/> [-1=NO ESD 0=RELATIVE ERROR 1=MSE 2=MSE REDUCTION 3=PSNR <br/> 4=PSNR INCREMENT 5=MAXERR 6=TSE 7=RESERVED] <br/> if <b>tilepart</b> is absent, it is for main header only <br/> if <b>tilepart</b> is present, it applies from that tile <br/> onwards, up to the next s&lt;&gt; spec, or to the last tilepart <br/> in the codestream (max. 16 specs)</p>
<p><b>g determines the addressing mode: <b>range</b> can be</b> <br/> [0=PACKET 1=BYTE RANGE 2=PACKET RANGE]</p>
<p><b>a determines the size of data addressing: <b>addr</b> can be</b> <br/> 2/4 bytes (small/large codestreams). If not set, auto-mode</p>
<p><b>z determines the size of sensitivity values: <b>size</b> can be</b> <br/> 1/2 bytes, for the transformed pseudo-floating point value</p> <h2>EXAMPLES</h2>
<p><b>opj_compress -i file.bmp <b>-o </b>file.j2k <b>-r </b>20,10,1 (compress 20x, then 10x, then lossless).</b></p>
<p><b>opj_compress -i file.ppm <b>-o </b>file.j2k <b>-q </b>30,40,50</b></p>
<p><b>opj_compress -i file.pgx <b>-o </b>file.j2k <b>-POC </b>T1=0,0,1,5,3,CPRL</b></p>
<p><b>opj_compress -i lena.raw <b>-o </b>lena.j2k <b>-F </b>512,512,3,8,u</b></p> <h2>AUTHORS</h2>
<p>Copyright (c) 2002-2014, Universite catholique de Louvain (UCL), Belgium <br/> Copyright (c) 2002-2014, Professor Benoit Macq <br/> Copyright (c) 2001-2003, David Janssens <br/> Copyright (c) 2002-2003, Yannick Verschueren <br/> Copyright (c) 2003-2007, Francois-Olivier Devaux and Antonin Descampe <br/> Copyright (c) 2005, Herve Drolon, FreeImage Team <br/> Copyright (c) 2006-2007, Parvatha Elangovan</p> <h2>SEE ALSO</h2>
<p>opj_decompress(1) opj_dump(1)</p>
