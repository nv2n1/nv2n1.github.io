---

title: "yuvscaler(1)"
name: "yuvscaler"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuvscaler/"
description: "yuvscaler – UPscales or DOWNscales a YUV4MPEG2 stream to a specified format"
---

<p>yuvscaler – UPscales or DOWNscales a YUV4MPEG2 stream to a specified format</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuvscaler [-I input_keyword] [-M mode_keyword] [-O output_keyword] [-n p|s|n] [-v 0-2] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>yuvscaler</b> is a general (UP or DOWN) scaling utility that is provided to allow conversion between different video formats. It reads in a YUV4MPEG2 format stream from stdin (such as that produced by <b>lav2yuv</b>) and outputs such stream to stdout (e.g. to be consumed by <b>mpeg2enc</b>). The most common use of yuvscaler is to generate input suitable for MPEG encoding to VCD or SVCD formats using <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1).</p>
<p><b>yuvscaler</b> will automatically take into account PAL/SECAM and NTSC format, as well as widescreen (16:9) format and interlacing. Use of yuvscaler was designed to be straightforward.</p>
 <h2>EXAMPLES</h2>
<p><b>VCD encoding:</b> <br/> lav2yuv my-file.avi | yuvscaler -O VCD | mpeg2enc -f 1 -o vcd.%d.m1v</p>
<p><b>SVCD encoding:</b> <br/> lav2yuv my-file.qt | yuvscaler -O SVCD | mpeg2enc -f 4 -o svcd.%d.m2v</p>
<p><b>Encoding anamorphic 16:9 as letterboxed VCD:</b> <br/> lav2yuv my-ana16-9.eli | yuvscaler -M WIDE2VCD | mpeg2enc -f 1 -o letterbox_vcd.%d.m1v</p>
<p><b>Encoding anamorphic 16:9 as letterboxed SVCD:</b> <br/> lav2yuv my-ana16-9.eli | yuvscaler -M WIDE2STD -O SVCD | mpeg2enc -f 4 -o letterbox_svcd.%d.m2v</p>
<p><b>Encoding anamorphic 16:9 as letterboxed DVD:</b> <br/> lav2yuv my-ana16-9.eli | yuvscaler -M WIDE2STD -O DVD | mpeg2enc -f 8 -o letterbox_dvd.%d.m2v</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-I <i>input_keyword</i></b></dt> 

<dd>Specifies input processing options. Input options may be combined by using multiple <b>-I</b> flags. Possible <i>input_keyword</i>s are:  </dd> 
 
<dd><b>USE_WidthxHeight+WidthOffset+HeightOffset</b> to select a useful area of the input frame (all multiple of 2, Height and HeightOffset multiple of 4 if interlaced), the rest of the image being discarded</dd> 
 
<dd><b>ACTIVE_WidthxHeight+WidthOffset+HeightOffset</b> to select an active area of the input frame (all multiple of 2, Height and HeightOffset multiple of 4 if interlaced), the rest of the image being made black  </dd></dl>
<dl> 
<dt><b>-M <i>mode_keyword</i></b></dt> 

<dd>Sets the scaling mode options. Scaling mode options can be combined by giving several <b>-M</b> flags. Possible are:  </dd> 
 
<dd><b>BICUBIC</b> - to use the (Mitchell-Netravalli) high-quality bicubic upsacling and/or downscaling algorithm</dd> 
 
<dd><b>RESAMPLE</b> - to use a classical resampling algorithm -only for downscaling- that goes much faster than bicubic. For coherence reason, <b>yuvscaler</b> will use RESAMPLE if only downscaling is necessary, BICUBIC if not.</dd> 
 
<dd><b>WIDE2STD</b> - convert widescreen anamorphic (16:9) input video into letterboxed (4:3), generating necessary black lines. Note that for MPEG applications if your <i>player</i> can properly decode anamorphic video you may wish to leave the video unscaled and simply specify the approprate format during MPEG encoding (see <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1)).</dd> 
 
<dd><b>RATIO_WidthIn_WidthOut_HeightIn_HeightOut</b> to specified scaling ratios of WidthIn/WidthOut for width and HeightIN/HeightOut for height to be applied to the useful area. The output frames that result from scaling can have a different format than the output format specified using <b>-O</b> options(s). In this case, <b>yuvscaler</b> automatically generate necessary black lines and columns and/or skips necessary lines and columns to center the scaled image in the output frame.</dd> 
 
<dd><b>WIDE2VCD</b> to scale anamorphic widescreen (16:9) frames into letterboxed VCD format (equivalent to -M WIDE2STD -O VCD).</dd> 
 
<dd><b>FASTVCD</b> to transcode full sized frames to VCD (equivalent to -M RATIO_2_1_2_1 -O VCD, see below).</dd> 
 
<dd><b>FAST_WIDE2VCD</b> to transcode full-sized anamorphic (16:9) frames to letter-boxed VCD (equivalent to -M WIDE2STD -M RATIO_2_1_2_1 -O VCD, see below).</dd> 
 
<dd><b>NO_HEADER</b> to suppress stream header generation on output</dd> 
 
<dd><b>MMX</b> to use MMX functions for BICUBIC scaling (experimental feature!!)</dd></dl>
<dl> 
<dt><b>-O <i>output_keyword</i></b></dt> 

<dd>Sets the output frame format options. Output format options can be combined by giving several <b>-O</b> flags. By default, output frames size will be the same as input frame sizes, as well as output frames interlacing if coherent with output keyword specification which prevails, top_first if not.  </dd> 
 
<dd><b>MONOCHROME</b> to generate monochrome frames on output. Chrominance information for the scaled pixels is set neutral (white). MPEG encoding of black and white video will be both inefficient <i>and</i> show annonying chrominance artifacts unless this is done.</dd> 
 
<dd><b>VCD</b> to generate VCD compliant frames on output (taking care of PAL and NTSC standards). Non-interlaced output.</dd> 
 
<dd><b>SVCD</b> to generate SVCD compliant frames on output (taking care of PAL and NTSC standards). Top-field-first interlaced frames.</dd> 
 
<dd><b>DVD</b> to generate DVD compliant frames on output (taking care of PAL and NTSC standards). Top-field-first interlaced frames.</dd> 
 
<dd><b>SIZE_WidthxHeight</b> to generate frames of size WidthxHeight on output (multiple of 4)</dd> 
 
<dd>If VCD, SVCD or DVD keywords are not used, output interlacing is taken of the same type as input. By default, output frames size will be the same as input frame size.</dd></dl>
<dl> 
<dt><b>-n p|s|n</b></dt> 
<dd>(usually not necessary) if norm could not be determined from data flux, specifies the OUTPUT norm for VCD/SVCD (p=pal,s=secam,n=ntsc).  </dd> 
<dt><b>-v 0|1|2</b></dt> 
<dd>Specifies the degree of verbosity: 0=quiet, 1=normal, 2=verbose/debug  </dd> 
<dt><b>-h</b></dt> 
<dd>Prints a summary of command line syntax.    </dd>
</dl>
<p><b>Note:</b> The most useful downscaling ratios are handled using dedicated optimised scaling routines. They are:</p>
<dl> 
 
<dd>RATIO_WidthIn_WidthOut_2_1 =&gt; Full-sized frame to VCD downscaling</dd> 
 
<dd>RATIO_3_2_1_1 =&gt; Full-sized frame to SVCD downscaling</dd> 
 
<dd>RATIO_1_1_4_3 =&gt; WIDE2STD downscaling mode</dd> 
 
<dd>RATIO_WidthIn_WidthOut_1_1 =&gt; downscaling only concerns width, not height</dd> 
 
<dd>RATIO_1_1_HeightIn_HeightOut =&gt; downscaling only concerns height, not width</dd> 
 
<dd>RATIO_2_1_2_1 =&gt; FASTVCD, slightly width distorted (real ratio 45 to 22) but faster full-sized frame to VCD downscaling (-M RATIO_2_1_2_1 -O VCD)</dd> 
 
<dd>RATIO_WidthIn_WidthOut_8_3 =&gt; specific to WIDE2VCD downscaling (-M WIDE2STD -O VCD)</dd> 
 
<dd>RATIO_2_1_8_3 =&gt; specific to (slighly distorted) FAST_WIDE2VCD downscaling (-M WIDE2STD -M RATIO_2_1_2_1 -O VCD)</dd> 
 
<dd>RATIO_1_1_1_1 =&gt; copy useful input part of possible several files into output frames   </dd>
</dl> <h2>AUTHOR</h2>
<p>This man page was written by Xavier Biquard et al. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-lavpipe/">lavpipe</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1) <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1)</p>
