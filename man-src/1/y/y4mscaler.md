---

title: "y4mscaler(1)"
name: "y4mscaler"
section: "1"
letter: "y"
url: "/docs/linux/man/1-y4mscaler/"
description: "y4mscaler – Scale/crop/translate a YUV4MPEG2 stream"
---

<p>y4mscaler – Scale/crop/translate a YUV4MPEG2 stream</p>
 <h2>SYNOPSIS</h2>
<pre><code>y4mscaler [options] &lt; Y4Mstream &gt; Y4Mstream</code></pre><h2>DESCRIPTION</h2>
<p><b>y4mscaler</b> is a general-purpose video scaler which operates on YUV4MPEG2 streams, as produced and consumed by the MJPEGtools such as <b>lav2yuv</b> and <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1).</p>
<p><b>y4mscaler</b> is meant to be used in a pipeline. Thus, input is from stdin, and output is to stdout.</p>
<p>The essential function of <b>y4mscaler</b> is to scale a specified &quot;active&quot; region of the input stream (the source) into a specified active region of the output stream (the target). Pixels outside of the active region of the source are ignored; pixels outside of the active region of the target are filled with a background color. The source may additionally have a matte applied to it; pixels outside the source matte are set to a separately specified background color.</p>
<p><b>y4mscaler</b> correctly handles chroma subsampling, and thus it can also perform chroma subsampling conversions. The YUV4MPEG2 stream format supports three varieties of 4:2:0 subsampling, as well as 4:1:1, 4:2:2, 4:4:4, a 4:4:4 modes with an alpha channel, and a monochrome luma-only mode. (See &quot;NOTES ON CHROMA MODES AND SUBSAMPLING&quot;.)</p>
<p><b>y4mscaler</b> can perform simple interlacing conversions: switching from top-field-first to bottom-field-first and vice-versa (by lossily discarding the first field), and creating a progressive stream from interlaced by discarding every other field (effectively halving the vertical resolution).</p>
<p>The source and target are defined by many, many parameters, but <b>y4mscaler</b> has many, many heuristics built-in to automagically set them appropriately. Most source parameters are taken from the input stream header. Remaining source and target parameters which are not specified by the user are guessed in a sane manner.</p>
<p><b>y4mscaler</b> includes preset parameters for a number of common target streams: DVD, VideoCD (VCD), SuperVCD (SVCD), associated still image formats, and DV.</p>
 <h2>EXAMPLES</h2>
<p>To create a stream appropriate for use in an SVCD:</p>

<p>y4mscaler -O preset=svcd</p>
<p>To create a stream for a VideoCD (a non-interlaced format), from a DV source (an interlaced format), shifting the input frame 4 pixels to the left:</p>

<p>y4mscaler -I ilace=bottom-only -I active=-4+0cc -O preset=vcd</p>
<p>To take a widescreen NTSC DV source, and convert it to a letterboxed stream, with blue bars on the top and bottom:</p>

<p>y4mscaler -O sar=ntsc -O bg=RGB:0,0,255</p>
<p>To take a widescreen NTSC DV source, and convert it to a &quot;fullscreen&quot; stream (i.e. the sides are clipped, just like on TV):</p>

<p>y4mscaler -O sar=ntsc -O infer=clip</p>
<p>To take a centered, letterboxed NTSC source, and convert it to a widescreen (16:9) format stream for DVD, with the black bars removed:</p>

<p>y4mscaler -O preset=dvd -O sar=ntsc_wide -O infer=clip</p>
<p>To take the center 100x100 pixel chunk of an NTSC DV stream, surround it with a 20-pixel blue border, and blow that up to a full-screen SuperVCD stream:</p>

<p>y4mscaler -I active=140x140+0+0cc -I matte=100x100+0+0cc -I bg=RGB:0,0,255 -O preset=svcd</p>
 <h2>OPTIONS</h2>
<p>The first three options, -v, -V, and -h, are simple straightforward options which take either no arguments or one numeric argument.</p>
<dl> 
<dt><b>-v</b><i> [0,1,2]</i></dt> 
<dd>Set verbosity level. <br/> 0 = warnings and errors only. <br/> 1 = add informative messages, too (default). <br/> 2 = add chatty debugging message, too.  </dd> 
<dt><b>-V</b></dt> 
<dd>Show version information and exit.  </dd> 
<dt><b>-h</b></dt> 
<dd>Show a help message (synopsis of options).  </dd>
</dl>
<p>The -I, -O, and -S options each take one argument of the form <i>parameter=value,</i> which specify parameters for the input, output, and scaling, respectively. These options can be used repeatedly to specify multiple parameters. The parameter names and values are not case-sensitive. Definitions of the form &quot;parameter=[AAA|BBB|CCC]&quot; mean that only one of the listed keywords AAA, BBB, or CCC may be chosen. Succeeding options will override earlier ones.</p>

<dl> 
<dt><b>-I</b><i> input_parameter</i></dt> 

</dl>
<p>Specify parameters for the source/input stream. All '-I' arguments are evaluated in order, and later arguments on the command-line will override earlier ones. All '-I' arguments are evaluated before any '-O' arguments.</p><dl> 
<dt><b>active=</b><i>WxH+X+Yaa</i></dt> 
<dd>Specify the active region of the source frame, which is scaled to fit the active region of the target frame. The default is the full frame. (The &quot;WxH&quot; may be omitted, and the region size defaults to the size of of the source frame.) W and H are width and height. X and Y are the offset of the anchor point. &quot;aa&quot; is the anchor mode (default: TL); see &quot;NOTES ON REGION GEOMETRY&quot; for details. <br/> Example: active=200x180+30+24cc</dd> 
<dt><b>matte=</b><i>WxH+X+Y</i></dt> 
<dd>Specify a matte region for the source frame. All pixels outside of this region are set to the source background color. The default matte is the full frame. (The &quot;WxH&quot; may be omitted, and the region size defaults to the size of of the source frame.) W and H are width and height. X and Y are the offset of the anchor point. &quot;aa&quot; is the anchor mode (default: TL); see &quot;NOTES ON REGION GEOMETRY&quot; for details. <br/> Example: matte=200x180+30+24cc</dd>
</dl>
<p><b>bg=</b><i>RGB:r,g,b</i> <br/> <b>bg=</b><i>YCBCR:y,cb,cr</i> <br/> <b>bg=</b><i>RGBA:r,g,b,a</i> <br/> <b>bg=</b><i>YCBCRA:y,cb,cr,a</i></p>
<p>Set the source background color. Pixels outside of the source's matte region are set to this color. One can specify the color as either a R'G'B' or Y'CbCr triplet. For example, the default color is black, specified as &quot;bg=YCBCR:16,128,128&quot; or &quot;bg=RGB:0,0,0&quot;. The 'A' versions will set the alpha (transparency) value of the color. The alpha range is [0,255] for RGBA and [16,235] for YCBCRA. The default is fully-opaque (255 for RGBA, 235 for YCBCRA).</p>
<dl> 
<dt><b>norm=</b>[<b>NTSC</b>|<b>PAL</b>|<b>SECAM</b>]</dt> 
<dd>Specify the &quot;norm&quot; of the source stream. This is normally inferred from the stream header.</dd> 
<dt><b>ilace=</b>[<b>NONE</b>|<b>TOP_FIRST</b>|<b>BOTTOM_FIRST</b>|<b>TOP_ONLY</b>|<b>BOTTOM_ONLY</b>]</dt> 
<dd>Specify the interlacing used by the source stream. NONE, TOP_FIRST, and BOTTOM_FIRST correspond to non-interlaced, top-field-first, and bottom-field-first. These values are normally inferred from the stream header; specifying them will override the stream header. <br/> TOP_ONLY and BOTTOM_ONLY specify that only the top or bottom field of each frame should be used; the other field is discarded. These options can only be used with an interlaced input, and cause the interlaced stream to be treated as a progressive stream with half the height. (This is particularly useful in creating a VCD from a full-size interlaced input stream.) These two special options can only be used when the source is a pure progressive stream (as opposed to a YUV4MPEG2 &quot;mixed-mode&quot; stream).</dd> 
<dt><b>chromass=</b>[<b>420JPEG</b>|<b>420MPEG2</b>|<b>420PALDV</b>|<b>444</b>|<b>422</b>|<b>411</b>|<b>mono</b>|<b>444alpha</b>]</dt> 
<dd>Specify the chroma subsampling mode used in the source stream. This parameter is inferred from the stream header, so this keyword should almost never be used in a source specification. The only useful reason to specify this keyword is to override one variety of 4:2:0 with another. Any other use will cause processing to fail.</dd>
</dl>
<p><b>sar=</b><i>N:D</i> <br/> <b>sar=</b>[<b>NTSC</b>|<b>PAL</b>|<b>NTSC_WIDE</b>|<b>PAL_WIDE</b>]</p>
<p>Specify the sample-aspect-ratio of the source stream. The value can either be or numeric ratio (such as &quot;10:11&quot;) or one of the keywords, which correspond to the CCIR-601 values for 4:3 or 16:9 displays, respectively. This parameter is usually inferred from the stream header.</p> 
<dl> 
<dt><b>-O</b><i> output_parameter</i></dt> 

</dl>
<p>Specify parameters for the destination/output stream. All '-O' arguments are evaluated in order, and later arguments on the command-line will override earlier ones. All '-O' arguments are evaluated after any '-I' arguments.</p><p><b>size=</b><i>WxH</i> <br/> <b>size=SRC</b></p>
<p>Set the output/target frame size, as width W and height H in pixels. Use the keyword <b>SRC</b> to specify that the target frame size should match the source frame size.</p>
<dl> 
<dt><b>active=</b><i>WxH+X+Yaa</i></dt> 
<dd>Specify the active region of the target frame, into which the active region of the source frame is scaled. The default is the full target frame. (The &quot;WxH&quot; may be omitted, and the region size defaults to the size of of the target frame.) W and H are width and height. X and Y are the offset of the anchor point. &quot;aa&quot; is the anchor mode (default: TL); see &quot;NOTES ON REGION GEOMETRY&quot; for details. <br/> Example: active=200x180+30+24cc</dd>
</dl>
<p><b>bg=</b><i>RGB:r,g,b</i> <br/> <b>bg=</b><i>YCBCR:y,cb,cr</i> <br/> <b>bg=</b><i>RGBA:r,g,b,a</i> <br/> <b>bg=</b><i>YCBCRA:y,cb,cr,a</i></p>
<p>Set the target background color. Pixels outside of the target's active region are set to this color. One can specify the color as either a R'G'B' or Y'CbCr triplet. For example, the default color is black, specified as &quot;bg=YCBCR:16,128,128&quot; or &quot;bg=RGB:0,0,0&quot;. The 'A' versions will set the alpha (transparency) value of the color. The alpha range is [0,255] for RGBA and [16,235] for YCBCRA. The default is fully-opaque (255 for RGBA, 235 for YCBCRA).</p>
<dl> 
<dt><b>ilace=</b>[<b>NONE</b>|<b>TOP_FIRST</b>|<b>BOTTOM_FIRST</b>]</dt> 
<dd>Specify the interlacing used by the target stream. NONE, TOP_FIRST, and BOTTOM_FIRST correspond to non-interlaced, top-field-first, and bottom-field-first. The default if to match the source stream. <br/> If the source and target are both interlaced, but with different modes (i.e. one is bottom-first, and the other is top-first), then <b>y4mscaler</b> will convert one mode to the other by dropping the first source field.</dd> 
<dt><b>chromass=</b>[<b>420JPEG</b>|<b>420MPEG2</b>|<b>420PALDV</b>|<b>444</b>|<b>422</b>|<b>411</b>|<b>mono</b>|<b>444alpha</b>]</dt> 
<dd>Specify the chroma subsampling mode to be used in the target stream. The default is to match the source mode. See &quot;NOTES ON CHROMA MODES AND SUBSAMPLING&quot; for more information.</dd>
</dl>
<p><b>sar=</b><i>N:D</i> <br/> <b>sar=</b>[<b>SRC</b>|<b>NTSC</b>|<b>PAL</b>|<b>NTSC_WIDE</b>|<b>PAL_WIDE</b>]</p>
<p>Specify the sample-aspect-ratio of the source stream. The value can either be or numeric ratio (such as &quot;10:11&quot;) or one of the keywords, which correspond to the CCIR-601 values for 4:3 or 16:9 displays, respectively. The keyword <b>SRC</b> specifies that the target SAR should match the source.</p>
<p><b>scale=</b><i>N/D</i> <br/> <b>Xscale=</b><i>N/D</i> <br/> <b>Yscale=</b><i>N/D</i></p>
<p>Set the scaling ratios, as a fraction; for example, scale=1/2. &quot;scale=&quot; sets both X and Y factors simultaneously. &quot;Xscale=&quot; and &quot;Yscale=&quot; can be used to set them independently.</p>
<dl> 
<dt><b>infer=</b>[<b>PAD</b>|<b>CLIP</b>|<b>PRESERVE_X</b>|<b>PRESERVE_Y</b>]</dt> 
<dd>Set the mode used to infer scaling ratios from active regions and SAR's. The keywords are mutually exclusive. The default is PAD.</dd> 
<dt><b>infer=</b>[<b>SIMPLIFY</b>|<b>EXACT</b>]</dt> 
<dd>Set whether the above heuristic uses exact ratios, or whether it is allowed to slightly adjust active regions to simplify the scaling ratios. The keywords are mutually exclusive. The default is SIMPLIFY.</dd> 
<dt><b>align=</b>[<b>TL</b>|<b>TC</b>|<b>TR</b>|<b>CL</b>|<b>CC</b>|<b>CR</b>|<b>BL</b>|<b>BC</b>|<b>BR</b>]</dt> 
<dd>Set the alignment point between the source and target active regions. The keywords specify &quot;top-left&quot;, &quot;top-center&quot;, &quot;top-right&quot;, etc. The specified corner or point from the source region will be mapped to the same spot in the target region; and cropping or padding which is applied to the active regions will preserve this mapping. The default is CC, for &quot;center-center&quot;, i.e. the source and target regions are mutually centered. The keywords are mutually exclusive. The default is CC. See &quot;NOTES ON SOURCE AND TARGET ALIGNMENT&quot; for details.</dd>
</dl>
<p><b>preset=</b>[<b>VCD</b>|<b>CVD</b>|<b>SVCD</b>|<b>DVD</b>|<b>DVD_WIDE</b>|<b>DV</b>|<b>DV_WIDE</b>| <br/> <b> </b> <b>SVCD_STILL_HI</b>|<b>SVCD_STILL_LO</b>|<b>VCD_STILL_HI</b>|<b>VCD_STILL_LO</b>| <br/> <b> </b> <b>ATSC_720P</b>|<b>ATSC_1080I</b>|<b>ATSC_1080P</b>] <br/>
</p>
<p>Use preset target parameters for several common output formats. Individual parameters can be overridden by following with more &quot;-O&quot; settings. These keywords are mutually exclusive. For the details of what settings these preset keywords imply, see &quot;NOTES ON TARGET PRESETS&quot;.</p><dl> 
<dt><b>VCD</b> - 352-wide VideoCD, progressive</dt> 
 
<dt><b>CVD</b> - 352-wide (full-height) ChinaVideoDisc</dt> 
 
<dt><b>SVCD</b> - 480-wide SuperVCD</dt> 
 
<dt><b>DVD</b> - 720-wide DVD</dt> 
 
<dt><b>DVD_WIDE</b> - 720-wide DVD, anamorphic pixels</dt> 
 
<dt><b>DV</b> - 720-wide DV (bottom-field-first, 4:1:1)</dt> 
 
<dt><b>DV_WIDE</b> - 720-wide DV, anamorphic pixels</dt> 
 
<dt><b>SVCD_STILL_HI</b> - high-resolution SVCD still image</dt> 
 
<dt><b>SVCD_STILL_LO</b> - low-resolution SVCD still image</dt> 
 
<dt><b>VCD_STILL_HI</b> - high-resolution VCD still image</dt> 
 
<dt><b>VCD_STILL_LO</b> - low-resolution SVCD still image</dt> 
 
<dt><b>ATSC_720P</b> - ATSC 720p (progressive HDTV)</dt> 
 
<dt><b>ATSC_1080I</b> - ATSC 1080i (interlaced HDTV)</dt> 
 
<dt><b>ATSC_1080P</b> - ATSC 1080p (HDTV)</dt> 

</dl> 
<dl> 
<dt><b>-S</b><i> scaling_parameter</i></dt> 

</dl>
<p>Specify parameters for the scaling engine. All '-S' arguments are evaluated in order, and later arguments on the command-line will override earlier ones.</p><dl> 
<dt><b>mode=MONO</b></dt> 
<dd>Request monochrome scaling. The source is treated as monochrome and its chroma channels are ignored. The chroma channels of the output stream will be zeroed to yield a grayscale output.</dd> 
<dt><b>mode=LINESWITCH</b></dt> 
<dd>Request line swapping. Effectively, the top and bottom fields within each frame will be swapped. This may help with malformed streams that have a messed up spatial order. This option is only effective on interlaced streams.</dd> 
<dt><b>scaler=</b><i>scaler-name</i></dt> 
<dd>Use a particular scaling engine. The available engines are:</dd>
</dl>
<p><br/> 'default' - Matto's Generic Scaler (the default)</p>
<dl> 
<dt><b>option=</b><i>scaler-option</i></dt> 
<dd>Specify an option for the chosen scaling engine. To see all the available options, use &quot;option=help&quot;.</dd>
</dl> <p>For the default engine, the available <i>scaler-option</i>s select the filter kernel:</p> <dl> 
<dt><b>box</b> - box filter</dt> 
 
<dt><b>linear</b> - linear interpolation</dt> 
 
<dt><b>quadratic</b> - quadratic interpolation</dt> 
 
<dt><b>cubic</b> - cubic interpolation, Mitchell-Netravali spline</dt> 
 
<dt><b>cubicCR</b> - cubic interpolation, Catmull-Rom spline</dt> 
 
<dt><b>cubicB</b> - cubic interpolation, B-spline</dt> 
 
<dt><b>cubicK4</b> - Keys 4th-order cubic</dt> 
 
<dt><b>sinc:N</b> - sinc with Lanczos window, N cycles</dt> 

</dl> <p>To select kernels for the x and y scaling directions independently, use two kernel names separated by a comma, e.g. <i>option=box,quadratic</i>.</p>
<p><b>sinc:N</b> will give the best quality results (least aliasing), but is the slowest. The quality improves with larger values of N, as does processing time. <b>cubic</b> is generally regarded in the graphics world as the 3rd-order cubic spline with the best trade-off between smoothing and aliasing. <b>box</b> yields the worst quality results (most aliasing), but is the fastest. The default kernel is <b>cubicK4</b>, which has a flatter passband and sharper cutoff than <b>cubic</b>. (It requires the same computational power as <b>sinc:4</b>, but produces less ringing artifacts.)</p>  <h2>NOTES ON TARGET PRESETS</h2>
<p>The following table details the settings provided by the various target &quot;preset=&quot; keywords. When two values are given the primary is for NTSC streams; the value in {braces} is for PAL streams. If interlace value is unspecified, it is inherited from the source, otherwise the indicated target interlacing is required.</p>

<pre> Preset         Frame Size    Interlace     SAR            Subsampling
-----------------------------------------------------------------------
  VCD           352x240{288}  none          10:11{59:54}   4:2:0-JPEG
  CVD           352x480{576}  ---           20:11{59:27}   4:2:0-MPEG2
 SVCD           480x480{576}  ---           15:11{59:36}   4:2:0-MPEG2
  DVD           720x480{576}  ---           10:11{59:54}   4:2:0-MPEG2
  DVD_WIDE      720x480{576}  ---           40:33{118:81}  4:2:0-MPEG2
  DV            720x480{576}  bottom-first  10:11{59:54}   4:1:1
  DV_WIDE       720x480{576}  bottom-first  40:33{118:81}  4:1:1
 SVCD_STILL_HI  704x480{576}  none          10:11{59:54}   4:2:0-MPEG2
 SVCD_STILL_LO  480x480{576}  none          15:11{59:36}   4:2:0-MPEG2
  VCD_STILL_HI  704x480{576}  none          10:11{59:54}   4:2:0-JPEG
  VCD_STILL_LO  352x240{288}  none          10:11{59:54}   4:2:0-JPEG
 ATSC_720p         1280x720   none          1:1            4:2:0-MPEG2
 ATSC_1080i        1920x1080  (required)    1:1            4:2:0-MPEG2
 ATSC_1080p        1920x1080  none          1:1            4:2:0-MPEG2</pre>
 <h2>NOTES ON REGION GEOMETRY</h2>
<p>Active and matte regions are specified using a geometry string of the form &quot;WxH+X+Yaa&quot;. The &quot;WxH&quot; part specifies the size of the region, as a Width and Height in pixels. (In some cases, the &quot;WxH&quot; may be omitted, and the region size defaults to the full frame size.) The &quot;+X+Y&quot; specifies the position of the region, as an offset relative to the anchor point specified by &quot;aa&quot;.</p>
<p>The &quot;aa&quot; code can be one of <b>TL</b>, <b>TC</b>, <b>TR</b>, <b>CL</b>, <b>CC</b>, <b>CR</b>, <b>BL</b>, <b>BC</b>, or <b>BR</b>. These stand for &quot;top-left&quot;, &quot;top-center&quot;, ..., &quot;bottom-center&quot;, &quot;bottom-right&quot;. These codes are not case-sensitive.</p>
<p>The &quot;+X+Y&quot; specifies the offset of the region's anchor point from the frame's anchor point. For example, &quot;+20+30TL&quot; means that the top-left corner of the region will be offset 20 pixels to the right and 30 pixels down from the top-left corner of the frame.</p>
<p>The offset values can also be negative. For example, &quot;-4+0CC&quot; means that the center (vertical and horizontal) of the region is offset 4 pixels to the left of the center of the frame.</p>
<p>The default anchoring point for geometry strings is <b>TL</b>, i.e. the top-left corner.</p>
 <h2>NOTES ON SOURCE AND TARGET ALIGNMENT</h2>
<p>Often, the source and target active regions do not match exactly. This happens when, using the given or calculated scaling ratios, the source region scales to a different size or shape than the target region. In this case, the source and target regions are mutually clipped, so that only the portion of the source which fits will be scaled into the target.</p>
<p>Before any clipping or padding, the source and target regions are aligned so that the points specified via the &quot;align=aa&quot; parameter coincide. The &quot;aa&quot; code specifies an anchor point as described above.</p>
<p>For example, &quot;align=BC&quot; specifies that the bottom-center of the source region should get mapped to the bottom-center of the target region. In other words, the source region will be horizontally centered and vertically aligned to the bottom of the target region before clipping:</p>

<pre>        ----------------  source
        |abcdefghijklmn|
     ---|opqrstuvwxyz01|---  target      ----------------  
     |  |234567890ABCDE|  |              |234567890ABCDE|  
     |  |FGHIJKLMNOPQRS|  |              |FGHIJKLMNOPQRS|  
     |  |TUVWXYZabcdefg|  |              |TUVWXYZabcdefg|  
     ----------------------              ----------------
            Before                       Mutually Clipped</pre>
<p>If instead &quot;align=TR&quot; were centered, the source would be clipped in a different place, and scaled into a different region of the target frame:</p>

<pre>     ----------------------                 ----------------
     |     |abcdefghijklmn|                 |abcdefghijklmn|
     |     |opqrstuvwxyz01|                 |opqrstuvwxyz01|  
     |     |234567890ABCDE|                 |234567890ABCDE|   
     ------|FGHIJKLMNOPQRS|                 ----------------   
  target   |TUVWXYZabcdefg| source          
           ----------------                 
            Before                       Mutually Clipped</pre>
<p>The default alignment mode is &quot;CC&quot;, that is, the source and target are mutually centered.</p>
 <h2>NOTES ON SCALE FACTOR INFERENCE</h2>
<p>If the X and Y scaling factors are not explicitly provided, <b>y4mscaler</b> will infer the factors from the source and target active regions and sample aspect ratios (SAR's).</p>
<p>If the active regions are not compatible shape-wise (given the SAR's), the source and target regions will be clipped or padded according to one of four policies. The policy is selected using the &quot;infer=&quot; parameter and one of the keywords <b>PAD</b>, <b>CLIP</b>, <b>PRESERVE_X</b>, or <b>PRESERVE_Y</b>. (The default is <b>PAD</b>.)</p> <dl> 
<dt><b>PAD</b></dt> 
<dd>Pick scaling factors which will pad the source, but ensure that all of the source image content ends up in the target.</dd> 
<dt><b>CLIP</b></dt> 
<dd>Pick scaling factors which will clip the source, but which will fill the target region as much as possible.</dd> 
<dt><b>PRESERVE_X</b></dt> 
<dd>Pick scaling factors which preserve as much of the horizontal source content as possible.</dd> 
<dt><b>PRESERVE_Y</b></dt> 
<dd>Pick scaling factors which preserve as much of the vertical source content as possible.</dd>
</dl> <p>The policy is further affected by a choice of two other keywords, <b>SIMPLIFY</b>, or <b>EXACT</b>. (The default is <b>SIMPLIFY</b>.)</p> <dl> 
<dt><b>EXACT</b></dt> 
<dd>Calculate exact scaling factors.</dd> 
<dt><b>SIMPLIFY</b></dt> 
<dd>Adjust the active regions and scaling factors (within 10% or so), to simplify the ratios as much as possible. (For example, crop or pad slightly to achieve a ratio of 2/1 rather than 45/22.)</dd>
</dl>  <h2>NOTES ON CHROMA MODES AND SUBSAMPLING</h2>
<p><b>y4mscaler</b> can convert streams from one chroma subsampling mode to another. Such conversions are always lossy operations, even if the overall frame is undergoing 1/1 scaling.</p>
<p><b>y4mscaler</b> will infer the source's subsampling mode from tags in the input stream header. The target presets (&quot;preset=XXX&quot;) will attempt to set the target subsampling mode appropriately. Otherwise, by default the target subsampling mode will match the source. One can explicitly set the subsampling mode for the source and/or the target by using the &quot;chromass=&quot; parameter.</p>
<p><b>y4mscaler</b> is capable of reading and writing streams in the 4:4:4, 4:2:2, 4:1:1, and 4:2:0 (all three varieties) subsampling modes. The first three, however, are a relatively new addition to the YUV4MPEG2 standard, and many MJPEGtools will fail to process them correctly, if at all. smil2yuv and raw2yuv can produce native 4:1:1 streams from NTSC DV video, which can then be converted to 4:2:0 by <b>y4mscaler</b> before further processing by other tools.</p>
<p>If the source has an alpha-channel (i.e. 444ALPHA mode) and the target does not, the alpha channel will simply be discarded. On the other hand, if the target has an alpha-channel but the source does not, a constant alpha-channel will be created using the alpha-value of the target's background color (as set by &quot;-O bg=&quot;). The default is fully-opaque.</p>
<p>Similarly, if the target has chroma channels but the source does not (i.e. a luma-only MONO stream), then the chroma channels in the output will be set according to the background color.</p>
 <h2>NOTES ON ANOMALOUS INTERLACE MIXTURES</h2>
<p>The YUV4MPEG2 format allows for &quot;mixed-mode interlacing&quot; streams, which may contain a mixture of progressive and interlaced frames. Each frame is tagged as temporally interlaced or progressive, and vertically-subsampled frames (4:2:0 formats) are further tagged as spatially interlaced or not. Unfortunately, this allows for the possibility of <b>anomalous</b> frames, which happen to be temporally interlaced (fields sampled at different times) but spatially progressive (subsampling performed across entire frame), or vice-versa. The only reasonable thing to do with such anomalous frames is to vertically-upsample the chroma, essentially making to problem go away as quickly as possible.</p>
<p><b>y4mscaler</b> will only process such frames if the target output format is non-vertically-subsampled (e.g. 4:4:4, 4:2:2, etc.) and no other vertical processing is required. Otherwise <b>y4mscaler</b> will bail on processing in midstream when it encounters an anomalous frame. If there is any possibility of encountering such an error, <b>y4mscaler</b> will print a warning when processing begins.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Successful program execution.</dd> 
<dt>1</dt> 
<dd>Usage, syntax, or operational error.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page is copyright 2005 by Matthew Marjanovic. <br/> Feel free to direct any questions, remarks, problems, or bug reports concerning this tool to <i>&lt;dmg @ mir.com&gt;.</i></p>

<dl> 
<dt>For more info, see our website at:</dt> 
<dd><a href="http://www.mir.com/DMG/">&lt;http://www.mir.com/DMG/&gt;</a>  </dd> 
<dt>For more information on MJPEGtools, consult:</dt> 
<dd><a href="http://mjpeg.sourceforge.net/">&lt;http://mjpeg.sourceforge.net/&gt;</a>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-ppmtoy4m/">ppmtoy4m</a></b>(1), <b>raw2yuv</b>(1), <b>smil2yuv</b>(1), <b><a href="/docs/linux/man/1-yuvplay/">yuvplay</a></b>(1), <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1)</p>
