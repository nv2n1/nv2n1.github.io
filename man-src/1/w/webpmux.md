---

title: "webpmux(1)"
name: "webpmux"
section: "1"
letter: "w"
url: "/docs/linux/man/1-webpmux/"
description: "webpmux – create animated WebP files from non-animated WebP images, extract frames from animated WebP images, and manage XMP/EXIF metadata and ICC profile."
---

<p>webpmux – create animated WebP files from non-animated WebP images, extract frames from animated WebP images, and manage XMP/EXIF metadata and ICC profile.</p> <h2>SYNOPSIS</h2>
<p>webpmux -get GET_OPTIONS INPUT -o OUTPUT webpmux -set SET_OPTIONS INPUT -o OUTPUT webpmux -strip STRIP_OPTIONS INPUT -o OUTPUT webpmux -frame FRAME_OPTIONS [ -frame ... ] [ -loop LOOP_COUNT ]</p><p>[ -bgcolor BACKGROUND_COLOR ] -o OUTPUT</p><p>webpmux -duration DURATION OPTIONS [ -duration ... ] INPUT -o OUTPUT webpmux -info INPUT webpmux [-h|-help] webpmux -version webpmux argument_file_name</p><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>webpmux</b> command.</p>
<p><b>webpmux</b> can be used to create/extract from animated WebP files, as well as to add/extract/strip XMP/EXIF metadata and ICC profile. If a single file name (not starting with the character '-') is supplied as the argument, the command line arguments are actually tokenized from this file. This allows for easy scripting or using a large number of arguments.</p> <h2>OPTIONS</h2> <h3>GET_OPTIONS (-get):</h3>
<dl> 
<dt><b>icc</b></dt> 
<dd>Get ICC profile.</dd> 
<dt><b>exif</b></dt> 
<dd>Get EXIF metadata.</dd> 
<dt><b>xmp</b></dt> 
<dd>Get XMP metadata.</dd> 
<dt><b>frame</b><i> n</i></dt> 
<dd>Get nth frame from an animated image. (n = 0 has a special meaning: last frame).  </dd>
</dl> <h3>SET_OPTIONS (-set)</h3>
<dl> 
<dt><b>loop</b><i> loop_count</i></dt> 
<dd>Set loop count on an animated file.</dd>
</dl>
<p>Where: 'loop_count' must be in range [0, 65535].</p>
<dl> 
<dt><b>bgcolor</b><i> A,R,G,B</i></dt> 
<dd>Set the background color of the canvas on an animated file.</dd>
</dl>
<p>where: 'A', 'R', 'G' and 'B' are integers in the range 0 to 255 specifying the Alpha, Red, Green and Blue component values respectively.</p>
<dl> 
<dt><b>icc</b><i> file.icc</i></dt> 
<dd>Set ICC profile.</dd>
</dl>
<p>Where: 'file.icc' contains the ICC profile to be set.</p>
<dl> 
<dt><b>exif</b><i> file.exif</i></dt> 
<dd>Set EXIF metadata.</dd>
</dl>
<p>Where: 'file.exif' contains the EXIF metadata to be set.</p>
<dl> 
<dt><b>xmp</b><i> file.xmp</i></dt> 
<dd>Set XMP metadata.</dd>
</dl>
<p>Where: 'file.xmp' contains the XMP metadata to be set.</p>
 <h3>STRIP_OPTIONS (-strip)</h3>
<dl> 
<dt><b>icc</b></dt> 
<dd>Strip ICC profile.</dd> 
<dt><b>exif</b></dt> 
<dd>Strip EXIF metadata.</dd> 
<dt><b>xmp</b></dt> 
<dd>Strip XMP metadata.  </dd>
</dl> <h3>DURATION_OPTIONS (-duration)</h3>
<p>Amend the duration of a specific interval of frames. This option is only effective on animated WebP and has no effect on a single-frame file.</p>
<dl> 
<dt><i>duration[,start[,end]]</i></dt> 
<dd>Where: <br/> <b>duration</b> is the duration for the interval in milliseconds (mandatory). Must be non-negative. <br/> <b>start</b> is the starting frame index of the interval (optional). <br/> <b>end</b> is the ending frame index (inclusive) of the interval (optional).</dd> 
<dt>The three typical usages of this option are:</dt> 
<dd><b>-duration d</b> <br/> set the duration to 'd' for the whole animation. <br/> <b>-duration d,f</b> <br/> set the duration of frame 'f' to 'd'. <br/> <b>-duration d,start,end</b> <br/> set the duration to 'd' for the whole [start,end] interval.</dd>
</dl>
<p>Note that the frames outside of the [start, end] interval will remain untouched. The 'end' value '0' has the special meaning 'last frame of the animation'.</p>
<dl> 
<dt><i>Reminder:</i></dt> 
<dd>frame indexing starts at '1'.  </dd>
</dl> <h3>FRAME_OPTIONS (-frame)</h3>
<p>Create an animated WebP file from multiple (non-animated) WebP images.</p>
<dl> 
<dt><i>file_i +di[+xi+yi[+mi[bi]]]</i></dt> 
<dd>Where: 'file_i' is the i'th frame (WebP format), 'xi','yi' specify the image offset for this frame, 'di' is the pause duration before next frame, 'mi' is the dispose method for this frame (0 for NONE or 1 for BACKGROUND) and 'bi' is the blending method for this frame (+b for BLEND or -b for NO_BLEND). Argument 'bi' can be omitted and will default to +b (BLEND). Also, 'mi' can be omitted if 'bi' is omitted and will default to 0 (NONE). Finally, if 'mi' and 'bi' are omitted then 'xi' and 'yi' can be omitted and will default to +0+0.</dd> 
<dt><b>-loop</b><i> n</i></dt> 
<dd>Loop the frames n number of times. 0 indicates the frames should loop forever. Valid range is 0 to 65535 [Default: 0 (infinite)].</dd> 
<dt><b>-bgcolor</b><i> A,R,G,B</i></dt> 
<dd>Background color of the canvas. <br/> where: 'A', 'R', 'G' and 'B' are integers in the range 0 to 255 specifying the Alpha, Red, Green and Blue component values respectively [Default: 255,255,255,255].  </dd>
</dl> <h3>INPUT</h3>
<dl> 
<dt>Input file in WebP format.</dt> 

</dl> <h3>OUTPUT (-o)</h3>
<dl> 
<dt>Output file in WebP format.</dt> 

</dl> <h3>Note:</h3>
<dl> 
<dt>The nature of EXIF, XMP and ICC data is not checked and is assumed to be valid.</dt> 

</dl> <h2>EXIT STATUS</h2>
<p>If there were no problems during execution, <b>webpmux</b> exits with the value of the C constant <b>EXIT_SUCCESS</b>. This is usually zero.</p>
<p>If an error occurs, <b>webpmux</b> exits with the value of the C constant <b>EXIT_FAILURE</b>. This is usually one.</p>
 <h2>EXAMPLES</h2>
<p>Add ICC profile: <br/> webpmux -set icc image_profile.icc in.webp -o icc_container.webp</p>
<p>Extract ICC profile: <br/> webpmux -get icc icc_container.webp -o image_profile.icc</p>
<p>Strip ICC profile: <br/> webpmux -strip icc icc_container.webp -o without_icc.webp</p>
<p>Add XMP metadata: <br/> webpmux -set xmp image_metadata.xmp in.webp -o xmp_container.webp</p>
<p>Extract XMP metadata: <br/> webpmux -get xmp xmp_container.webp -o image_metadata.xmp</p>
<p>Strip XMP metadata: <br/> webpmux -strip xmp xmp_container.webp -o without_xmp.webp</p>
<p>Add EXIF metadata: <br/> webpmux -set exif image_metadata.exif in.webp -o exif_container.webp</p>
<p>Extract EXIF metadata: <br/> webpmux -get exif exif_container.webp -o image_metadata.exif</p>
<p>Strip EXIF metadata: <br/> webpmux -strip exif exif_container.webp -o without_exif.webp</p>
<p>Create an animated WebP file from 3 (non-animated) WebP images: <br/> webpmux -frame 1.webp +100 -frame 2.webp +100+50+50 <br/>
</p>
<p>-frame 3.webp +100+50+50+1+b -loop 10 -bgcolor 255,255,255,255
<br/>
-o anim_container.webp</p>
<p>Get the 2nd frame from an animated WebP file: <br/> webpmux -get frame 2 anim_container.webp -o frame_2.webp</p>
<p>Using -get/-set/-strip with input file name starting with '-': <br/> webpmux -set icc image_profile.icc -o icc_container.webp -- ---in.webp <br/> webpmux -get icc -o image_profile.icc -- ---icc_container.webp <br/> webpmux -strip icc -o without_icc.webp -- ---icc_container.webp</p>
 <h2>AUTHORS</h2>
<p><b>webpmux</b> is a part of libwebp and was written by the WebP team. <br/> The latest source tree is available at https://chromium.googlesource.com/webm/libwebp</p>
<p>This manual page was written by Vikas Arora &lt;vikaas.arora@gmail.com&gt;, for the Debian project (and may be used by others).</p>
 <h2>REPORTING BUGS</h2>
<p>Please report all bugs to the issue tracker: https://issues.webmproject.org <br/> Patches welcome! See this page to get started: https://www.webmproject.org/code/contribute/submitting-patches/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cwebp/">cwebp</a></b>(1), <b><a href="/docs/linux/man/1-dwebp/">dwebp</a></b>(1), <b><a href="/docs/linux/man/1-gif2webp/">gif2webp</a></b>(1) <br/> Please refer to https://developers.google.com/speed/webp/ for additional information.</p>
