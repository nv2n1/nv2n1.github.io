---

title: "ffmpeg-codecs(1)"
name: "ffmpeg-codecs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg-codecs/"
description: "ffmpeg-codecs – FFmpeg codecs"
---

<p>ffmpeg-codecs – FFmpeg codecs</p> <h2>DESCRIPTION</h2>
<p>This document describes the codecs (decoders and encoders) provided by the libavcodec library.</p> <h2>CODEC OPTIONS</h2>
<p>libavcodec provides some generic global options, which can be set on all the encoders and decoders. In addition, each codec may support so-called private options, which are specific for a given codec.</p>
<p>Sometimes, a global option may only affect a specific kind of codec, and may be nonsensical or ignored by another, so you need to be aware of the meaning of the specified options. Also some options are meant only for decoding or encoding.</p>
<p>Options may be set by specifying -<i>option</i> <i>value</i> in the FFmpeg tools, or by setting the value explicitly in the &quot;AVCodecContext&quot; options or using the <i>libavutil/opt.h</i> API for programmatic use.</p>
<p>The list of supported options follow:</p>
<dl> 
<dt><b>b</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
<dd>Set bitrate in bits/s. Default value is 200K.</dd> 
<dt><b>ab</b> <i>integer</i> <b>(</b><i>encoding,audio</i><b>)</b></dt> 
<dd>Set audio bitrate (in bits/s). Default value is 128K.</dd> 
<dt><b>bt</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set video bitrate tolerance (in bits/s). In 1-pass mode, bitrate tolerance specifies how far ratecontrol is willing to deviate from the target average bitrate value. This is not related to min/max bitrate. Lowering tolerance too much has an adverse effect on quality.</dd> 
<dt><b>flags</b> <i>flags</i> <b>(</b><i>decoding/encoding,audio,video,subtitles</i><b>)</b></dt> 
<dd>Set generic flags. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>mv4</b></dt> 
<dd>Use four motion vector by macroblock (mpeg4).</dd> 
<dt><b>qpel</b></dt> 
<dd>Use 1/4 pel motion compensation.</dd> 
<dt><b>loop</b></dt> 
<dd>Use loop filter.</dd> 
<dt><b>qscale</b></dt> 
<dd>Use fixed qscale.</dd> 
<dt><b>pass1</b></dt> 
<dd>Use internal 2pass ratecontrol in first pass mode.</dd> 
<dt><b>pass2</b></dt> 
<dd>Use internal 2pass ratecontrol in second pass mode.</dd> 
<dt><b>gray</b></dt> 
<dd>Only decode/encode grayscale.</dd> 
<dt><b>psnr</b></dt> 
<dd>Set error[?] variables during encoding.</dd> 
<dt><b>truncated</b></dt> 
<dd>Input bitstream might be randomly truncated.</dd> 
<dt><b>drop_changed</b></dt> 
<dd>Don't output frames whose parameters differ from first decoded frame in stream. Error AVERROR_INPUT_CHANGED is returned when a frame is dropped.</dd> 
<dt><b>ildct</b></dt> 
<dd>Use interlaced DCT.</dd> 
<dt><b>low_delay</b></dt> 
<dd>Force low delay.</dd> 
<dt><b>global_header</b></dt> 
<dd>Place global headers in extradata instead of every keyframe.</dd> 
<dt><b>bitexact</b></dt> 
<dd>Only write platform-, build- and time-independent data. (except (I)DCT). This ensures that file and data checksums are reproducible and match between platforms. Its primary use is for regression testing.</dd> 
<dt><b>aic</b></dt> 
<dd>Apply H263 advanced intra coding / mpeg4 ac prediction.</dd> 
<dt><b>ilme</b></dt> 
<dd>Apply interlaced motion estimation.</dd> 
<dt><b>cgop</b></dt> 
<dd>Use closed gop.</dd> 
<dt><b>output_corrupt</b></dt> 
<dd>Output even potentially corrupted frames.</dd>
</dl> 
<dl> 
<dt><b>time_base</b> <i>rational number</i></dt> 
<dd>Set codec time base. <p>It is the fundamental unit of time (in seconds) in terms of which frame timestamps are represented. For fixed-fps content, timebase should be &quot;1 / frame_rate&quot; and timestamp increments should be identically 1.</p> </dd> 
<dt><b>g</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set the group of picture (GOP) size. Default value is 12.</dd> 
<dt><b>ar</b> <i>integer</i> <b>(</b><i>decoding/encoding,audio</i><b>)</b></dt> 
<dd>Set audio sampling rate (in Hz).</dd> 
<dt><b>ac</b> <i>integer</i> <b>(</b><i>decoding/encoding,audio</i><b>)</b></dt> 
<dd>Set number of audio channels.</dd> 
<dt><b>cutoff</b> <i>integer</i> <b>(</b><i>encoding,audio</i><b>)</b></dt> 
<dd>Set cutoff bandwidth. (Supported only by selected encoders, see their respective documentation sections.)</dd> 
<dt><b>frame_size</b> <i>integer</i> <b>(</b><i>encoding,audio</i><b>)</b></dt> 
<dd>Set audio frame size. <p>Each submitted frame except the last must contain exactly frame_size samples per channel. May be 0 when the codec has CODEC_CAP_VARIABLE_FRAME_SIZE set, in that case the frame size is not restricted. It is set by some decoders to indicate constant frame size.</p> </dd> 
<dt><b>frame_number</b> <i>integer</i></dt> 
<dd>Set the frame number.</dd> 
<dt><b>delay</b> <i>integer</i></dt> 
 
<dt><b>qcomp</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set video quantizer scale compression (VBR). It is used as a constant in the ratecontrol equation. Recommended range for default rc_eq: 0.0-1.0.</dd> 
<dt><b>qblur</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set video quantizer scale blur (VBR).</dd> 
<dt><b>qmin</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set min video quantizer scale (VBR). Must be included between -1 and 69, default value is 2.</dd> 
<dt><b>qmax</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set max video quantizer scale (VBR). Must be included between -1 and 1024, default value is 31.</dd> 
<dt><b>qdiff</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set max difference between the quantizer scale (VBR).</dd> 
<dt><b>bf</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set max number of B frames between non-B-frames. <p>Must be an integer between -1 and 16. 0 means that B-frames are disabled. If a value of -1 is used, it will choose an automatic value depending on the encoder.</p> <p>Default value is 0.</p> </dd> 
<dt><b>b_qfactor</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set qp factor between P and B frames.</dd> 
<dt><b>codec_tag</b> <i>integer</i></dt> 
 
<dt><b>bug</b> <i>flags</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
<dd>Workaround not auto detected encoder bugs. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>autodetect</b></dt> 
 
<dt><b>xvid_ilace</b></dt> 
<dd>Xvid interlacing bug (autodetected if fourcc==XVIX)</dd> 
<dt><b>ump4</b></dt> 
<dd>(autodetected if fourcc==UMP4)</dd> 
<dt><b>no_padding</b></dt> 
<dd>padding bug (autodetected)</dd> 
<dt><b>amv</b></dt> 
 
<dt><b>qpel_chroma</b></dt> 
 
<dt><b>std_qpel</b></dt> 
<dd>old standard qpel (autodetected per fourcc/version)</dd> 
<dt><b>qpel_chroma2</b></dt> 
 
<dt><b>direct_blocksize</b></dt> 
<dd>direct-qpel-blocksize bug (autodetected per fourcc/version)</dd> 
<dt><b>edge</b></dt> 
<dd>edge padding bug (autodetected per fourcc/version)</dd> 
<dt><b>hpel_chroma</b></dt> 
 
<dt><b>dc_clip</b></dt> 
 
<dt><b>ms</b></dt> 
<dd>Workaround various bugs in microsoft broken decoders.</dd> 
<dt><b>trunc</b></dt> 
<dd>trancated frames</dd>
</dl> 
<dl> 
<dt><b>strict</b> <i>integer</i> <b>(</b><i>decoding/encoding,audio,video</i><b>)</b></dt> 
<dd>Specify how strictly to follow the standards. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>very</b></dt> 
<dd>strictly conform to an older more strict version of the spec or reference software</dd> 
<dt><b>strict</b></dt> 
<dd>strictly conform to all the things in the spec no matter what consequences</dd> 
<dt><b>normal</b></dt> 
 
<dt><b>unofficial</b></dt> 
<dd>allow unofficial extensions</dd> 
<dt><b>experimental</b></dt> 
<dd>allow non standardized experimental things, experimental (unfinished/work in progress/not well tested) decoders and encoders. Note: experimental decoders can pose a security risk, do not use this for decoding untrusted input.</dd>
</dl> 
<dl> 
<dt><b>b_qoffset</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set QP offset between P and B frames.</dd> 
<dt><b>err_detect</b> <i>flags</i> <b>(</b><i>decoding,audio,video</i><b>)</b></dt> 
<dd>Set error detection flags. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>crccheck</b></dt> 
<dd>verify embedded CRCs</dd> 
<dt><b>bitstream</b></dt> 
<dd>detect bitstream specification deviations</dd> 
<dt><b>buffer</b></dt> 
<dd>detect improper bitstream length</dd> 
<dt><b>explode</b></dt> 
<dd>abort decoding on minor error detection</dd> 
<dt><b>ignore_err</b></dt> 
<dd>ignore decoding errors, and continue decoding. This is useful if you want to analyze the content of a video and thus want everything to be decoded no matter what. This option will not result in a video that is pleasing to watch in case of errors.</dd> 
<dt><b>careful</b></dt> 
<dd>consider things that violate the spec and have not been seen in the wild as errors</dd> 
<dt><b>compliant</b></dt> 
<dd>consider all spec non compliancies as errors</dd> 
<dt><b>aggressive</b></dt> 
<dd>consider things that a sane encoder should not do as an error</dd>
</dl> 
<dl> 
<dt><b>has_b_frames</b> <i>integer</i></dt> 
 
<dt><b>block_align</b> <i>integer</i></dt> 
 
<dt><b>rc_override_count</b> <i>integer</i></dt> 
 
<dt><b>maxrate</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
<dd>Set max bitrate tolerance (in bits/s). Requires bufsize to be set.</dd> 
<dt><b>minrate</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
<dd>Set min bitrate tolerance (in bits/s). Most useful in setting up a CBR encode. It is of little use elsewise.</dd> 
<dt><b>bufsize</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
<dd>Set ratecontrol buffer size (in bits).</dd> 
<dt><b>i_qfactor</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set QP factor between P and I frames.</dd> 
<dt><b>i_qoffset</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set QP offset between P and I frames.</dd> 
<dt><b>dct</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set DCT algorithm. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>autoselect a good one (default)</dd> 
<dt><b>fastint</b></dt> 
<dd>fast integer</dd> 
<dt><b>int</b></dt> 
<dd>accurate integer</dd> 
<dt><b>mmx</b></dt> 
 
<dt><b>altivec</b></dt> 
 
<dt><b>faan</b></dt> 
<dd>floating point AAN DCT</dd>
</dl> 
<dl> 
<dt><b>lumi_mask</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Compress bright areas stronger than medium ones.</dd> 
<dt><b>tcplx_mask</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set temporal complexity masking.</dd> 
<dt><b>scplx_mask</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set spatial complexity masking.</dd> 
<dt><b>p_mask</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set inter masking.</dd> 
<dt><b>dark_mask</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Compress dark areas stronger than medium ones.</dd> 
<dt><b>idct</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Select IDCT implementation. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
 
<dt><b>int</b></dt> 
 
<dt><b>simple</b></dt> 
 
<dt><b>simplemmx</b></dt> 
 
<dt><b>simpleauto</b></dt> 
<dd>Automatically pick a IDCT compatible with the simple one</dd> 
<dt><b>arm</b></dt> 
 
<dt><b>altivec</b></dt> 
 
<dt><b>sh4</b></dt> 
 
<dt><b>simplearm</b></dt> 
 
<dt><b>simplearmv5te</b></dt> 
 
<dt><b>simplearmv6</b></dt> 
 
<dt><b>simpleneon</b></dt> 
 
<dt><b>xvid</b></dt> 
 
<dt><b>faani</b></dt> 
<dd>floating point AAN IDCT</dd>
</dl> 
<dl> 
<dt><b>slice_count</b> <i>integer</i></dt> 
 
<dt><b>ec</b> <i>flags</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
<dd>Set error concealment strategy. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>guess_mvs</b></dt> 
<dd>iterative motion vector (MV) search (slow)</dd> 
<dt><b>deblock</b></dt> 
<dd>use strong deblock filter for damaged MBs</dd> 
<dt><b>favor_inter</b></dt> 
<dd>favor predicting from the previous frame instead of the current</dd>
</dl> 
<dl> 
<dt><b>bits_per_coded_sample</b> <i>integer</i></dt> 
 
<dt><b>aspect</b> <i>rational number</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set sample aspect ratio.</dd> 
<dt><b>sar</b> <i>rational number</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set sample aspect ratio. Alias to <i>aspect</i>.</dd> 
<dt><b>debug</b> <i>flags</i> <b>(</b><i>decoding/encoding,audio,video,subtitles</i><b>)</b></dt> 
<dd>Print specific debug info. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>pict</b></dt> 
<dd>picture info</dd> 
<dt><b>rc</b></dt> 
<dd>rate control</dd> 
<dt><b>bitstream</b></dt> 
 
<dt><b>mb_type</b></dt> 
<dd>macroblock (MB) type</dd> 
<dt><b>qp</b></dt> 
<dd>per-block quantization parameter (QP)</dd> 
<dt><b>dct_coeff</b></dt> 
 
<dt><b>green_metadata</b></dt> 
<dd>display complexity metadata for the upcoming frame, GoP or for a given duration.</dd> 
<dt><b>skip</b></dt> 
 
<dt><b>startcode</b></dt> 
 
<dt><b>er</b></dt> 
<dd>error recognition</dd> 
<dt><b>mmco</b></dt> 
<dd>memory management control operations (H.264)</dd> 
<dt><b>bugs</b></dt> 
 
<dt><b>buffers</b></dt> 
<dd>picture buffer allocations</dd> 
<dt><b>thread_ops</b></dt> 
<dd>threading operations</dd> 
<dt><b>nomc</b></dt> 
<dd>skip motion compensation</dd>
</dl> 
<dl> 
<dt><b>cmp</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set full pel me compare function. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>sad</b></dt> 
<dd>sum of absolute differences, fast (default)</dd> 
<dt><b>sse</b></dt> 
<dd>sum of squared errors</dd> 
<dt><b>satd</b></dt> 
<dd>sum of absolute Hadamard transformed differences</dd> 
<dt><b>dct</b></dt> 
<dd>sum of absolute DCT transformed differences</dd> 
<dt><b>psnr</b></dt> 
<dd>sum of squared quantization errors (avoid, low quality)</dd> 
<dt><b>bit</b></dt> 
<dd>number of bits needed for the block</dd> 
<dt><b>rd</b></dt> 
<dd>rate distortion optimal, slow</dd> 
<dt><b>zero</b></dt> 
<dd>0</dd> 
<dt><b>vsad</b></dt> 
<dd>sum of absolute vertical differences</dd> 
<dt><b>vsse</b></dt> 
<dd>sum of squared vertical differences</dd> 
<dt><b>nsse</b></dt> 
<dd>noise preserving sum of squared differences</dd> 
<dt><b>w53</b></dt> 
<dd>5/3 wavelet, only used in snow</dd> 
<dt><b>w97</b></dt> 
<dd>9/7 wavelet, only used in snow</dd> 
<dt><b>dctmax</b></dt> 
 
<dt><b>chroma</b></dt> 

</dl> 
<dl> 
<dt><b>subcmp</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set sub pel me compare function. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>sad</b></dt> 
<dd>sum of absolute differences, fast (default)</dd> 
<dt><b>sse</b></dt> 
<dd>sum of squared errors</dd> 
<dt><b>satd</b></dt> 
<dd>sum of absolute Hadamard transformed differences</dd> 
<dt><b>dct</b></dt> 
<dd>sum of absolute DCT transformed differences</dd> 
<dt><b>psnr</b></dt> 
<dd>sum of squared quantization errors (avoid, low quality)</dd> 
<dt><b>bit</b></dt> 
<dd>number of bits needed for the block</dd> 
<dt><b>rd</b></dt> 
<dd>rate distortion optimal, slow</dd> 
<dt><b>zero</b></dt> 
<dd>0</dd> 
<dt><b>vsad</b></dt> 
<dd>sum of absolute vertical differences</dd> 
<dt><b>vsse</b></dt> 
<dd>sum of squared vertical differences</dd> 
<dt><b>nsse</b></dt> 
<dd>noise preserving sum of squared differences</dd> 
<dt><b>w53</b></dt> 
<dd>5/3 wavelet, only used in snow</dd> 
<dt><b>w97</b></dt> 
<dd>9/7 wavelet, only used in snow</dd> 
<dt><b>dctmax</b></dt> 
 
<dt><b>chroma</b></dt> 

</dl> 
<dl> 
<dt><b>mbcmp</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set macroblock compare function. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>sad</b></dt> 
<dd>sum of absolute differences, fast (default)</dd> 
<dt><b>sse</b></dt> 
<dd>sum of squared errors</dd> 
<dt><b>satd</b></dt> 
<dd>sum of absolute Hadamard transformed differences</dd> 
<dt><b>dct</b></dt> 
<dd>sum of absolute DCT transformed differences</dd> 
<dt><b>psnr</b></dt> 
<dd>sum of squared quantization errors (avoid, low quality)</dd> 
<dt><b>bit</b></dt> 
<dd>number of bits needed for the block</dd> 
<dt><b>rd</b></dt> 
<dd>rate distortion optimal, slow</dd> 
<dt><b>zero</b></dt> 
<dd>0</dd> 
<dt><b>vsad</b></dt> 
<dd>sum of absolute vertical differences</dd> 
<dt><b>vsse</b></dt> 
<dd>sum of squared vertical differences</dd> 
<dt><b>nsse</b></dt> 
<dd>noise preserving sum of squared differences</dd> 
<dt><b>w53</b></dt> 
<dd>5/3 wavelet, only used in snow</dd> 
<dt><b>w97</b></dt> 
<dd>9/7 wavelet, only used in snow</dd> 
<dt><b>dctmax</b></dt> 
 
<dt><b>chroma</b></dt> 

</dl> 
<dl> 
<dt><b>ildctcmp</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set interlaced dct compare function. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>sad</b></dt> 
<dd>sum of absolute differences, fast (default)</dd> 
<dt><b>sse</b></dt> 
<dd>sum of squared errors</dd> 
<dt><b>satd</b></dt> 
<dd>sum of absolute Hadamard transformed differences</dd> 
<dt><b>dct</b></dt> 
<dd>sum of absolute DCT transformed differences</dd> 
<dt><b>psnr</b></dt> 
<dd>sum of squared quantization errors (avoid, low quality)</dd> 
<dt><b>bit</b></dt> 
<dd>number of bits needed for the block</dd> 
<dt><b>rd</b></dt> 
<dd>rate distortion optimal, slow</dd> 
<dt><b>zero</b></dt> 
<dd>0</dd> 
<dt><b>vsad</b></dt> 
<dd>sum of absolute vertical differences</dd> 
<dt><b>vsse</b></dt> 
<dd>sum of squared vertical differences</dd> 
<dt><b>nsse</b></dt> 
<dd>noise preserving sum of squared differences</dd> 
<dt><b>w53</b></dt> 
<dd>5/3 wavelet, only used in snow</dd> 
<dt><b>w97</b></dt> 
<dd>9/7 wavelet, only used in snow</dd> 
<dt><b>dctmax</b></dt> 
 
<dt><b>chroma</b></dt> 

</dl> 
<dl> 
<dt><b>dia_size</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set diamond type &amp; size for motion estimation.</dd>
</dl> <dl> 
<dt><b>(1024, INT_MAX)</b></dt> 
<dd>full motion estimation(slowest)</dd> 
<dt><b>(768, 1024]</b></dt> 
<dd>umh motion estimation</dd> 
<dt><b>(512, 768]</b></dt> 
<dd>hex motion estimation</dd> 
<dt><b>(256, 512]</b></dt> 
<dd>l2s diamond motion estimation</dd> 
<dt><b>[2,256]</b></dt> 
<dd>var diamond motion estimation</dd> 
<dt><b>(-1, 2)</b></dt> 
<dd>small diamond motion estimation</dd> 
<dt><b>-1</b></dt> 
<dd>funny diamond motion estimation</dd> 
<dt><b>(INT_MIN, -1)</b></dt> 
<dd>sab diamond motion estimation</dd>
</dl> 
<dl> 
<dt><b>last_pred</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set amount of motion predictors from the previous frame.</dd> 
<dt><b>precmp</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set pre motion estimation compare function. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>sad</b></dt> 
<dd>sum of absolute differences, fast (default)</dd> 
<dt><b>sse</b></dt> 
<dd>sum of squared errors</dd> 
<dt><b>satd</b></dt> 
<dd>sum of absolute Hadamard transformed differences</dd> 
<dt><b>dct</b></dt> 
<dd>sum of absolute DCT transformed differences</dd> 
<dt><b>psnr</b></dt> 
<dd>sum of squared quantization errors (avoid, low quality)</dd> 
<dt><b>bit</b></dt> 
<dd>number of bits needed for the block</dd> 
<dt><b>rd</b></dt> 
<dd>rate distortion optimal, slow</dd> 
<dt><b>zero</b></dt> 
<dd>0</dd> 
<dt><b>vsad</b></dt> 
<dd>sum of absolute vertical differences</dd> 
<dt><b>vsse</b></dt> 
<dd>sum of squared vertical differences</dd> 
<dt><b>nsse</b></dt> 
<dd>noise preserving sum of squared differences</dd> 
<dt><b>w53</b></dt> 
<dd>5/3 wavelet, only used in snow</dd> 
<dt><b>w97</b></dt> 
<dd>9/7 wavelet, only used in snow</dd> 
<dt><b>dctmax</b></dt> 
 
<dt><b>chroma</b></dt> 

</dl> 
<dl> 
<dt><b>pre_dia_size</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set diamond type &amp; size for motion estimation pre-pass.</dd> 
<dt><b>subq</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set sub pel motion estimation quality.</dd> 
<dt><b>me_range</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set limit motion vectors range (1023 for DivX player).</dd> 
<dt><b>global_quality</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
 
<dt><b>slice_flags</b> <i>integer</i></dt> 
 
<dt><b>mbd</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set macroblock decision algorithm (high quality mode). <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>simple</b></dt> 
<dd>use mbcmp (default)</dd> 
<dt><b>bits</b></dt> 
<dd>use fewest bits</dd> 
<dt><b>rd</b></dt> 
<dd>use best rate distortion</dd>
</dl> 
<dl> 
<dt><b>rc_init_occupancy</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set number of bits which should be loaded into the rc buffer before decoding starts.</dd> 
<dt><b>flags2</b> <i>flags</i> <b>(</b><i>decoding/encoding,audio,video,subtitles</i><b>)</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>fast</b></dt> 
<dd>Allow non spec compliant speedup tricks.</dd> 
<dt><b>noout</b></dt> 
<dd>Skip bitstream encoding.</dd> 
<dt><b>ignorecrop</b></dt> 
<dd>Ignore cropping information from sps.</dd> 
<dt><b>local_header</b></dt> 
<dd>Place global headers at every keyframe instead of in extradata.</dd> 
<dt><b>chunks</b></dt> 
<dd>Frame data might be split into multiple chunks.</dd> 
<dt><b>showall</b></dt> 
<dd>Show all frames before the first keyframe.</dd> 
<dt><b>export_mvs</b></dt> 
<dd>Export motion vectors into frame side-data (see &quot;AV_FRAME_DATA_MOTION_VECTORS&quot;) for codecs that support it. See also <i>doc/examples/export_mvs.c</i>.</dd> 
<dt><b>skip_manual</b></dt> 
<dd>Do not skip samples and export skip information as frame side data.</dd> 
<dt><b>ass_ro_flush_noop</b></dt> 
<dd>Do not reset ASS ReadOrder field on flush.</dd> 
<dt><b>icc_profiles</b></dt> 
<dd>Generate/parse embedded ICC profiles from/to colorimetry tags.</dd>
</dl> 
<dl> 
<dt><b>export_side_data</b> <i>flags</i> <b>(</b><i>decoding/encoding,audio,video,subtitles</i><b>)</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>mvs</b></dt> 
<dd>Export motion vectors into frame side-data (see &quot;AV_FRAME_DATA_MOTION_VECTORS&quot;) for codecs that support it. See also <i>doc/examples/export_mvs.c</i>.</dd> 
<dt><b>prft</b></dt> 
<dd>Export encoder Producer Reference Time into packet side-data (see &quot;AV_PKT_DATA_PRFT&quot;) for codecs that support it.</dd> 
<dt><b>venc_params</b></dt> 
<dd>Export video encoding parameters through frame side data (see &quot;AV_FRAME_DATA_VIDEO_ENC_PARAMS&quot;) for codecs that support it. At present, those are H.264 and VP9.</dd> 
<dt><b>film_grain</b></dt> 
<dd>Export film grain parameters through frame side data (see &quot;AV_FRAME_DATA_FILM_GRAIN_PARAMS&quot;). Supported at present by AV1 decoders.</dd> 
<dt><b>enhancements</b></dt> 
<dd>Export picture enhancement metadata through frame side data, e.g. LCEVC (see &quot;AV_FRAME_DATA_LCEVC&quot;).</dd>
</dl> 
<dl> 
<dt><b>threads</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Set the number of threads to be used, in case the selected codec implementation supports multi-threading. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>auto, 0</b></dt> 
<dd>automatically select the number of threads to set</dd>
</dl> <p>Default value is <b>auto</b>.</p> <dl> 
<dt><b>dc</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set intra_dc_precision.</dd> 
<dt><b>nssew</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set nsse weight.</dd> 
<dt><b>skip_top</b> <i>integer</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
<dd>Set number of macroblock rows at the top which are skipped.</dd> 
<dt><b>skip_bottom</b> <i>integer</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
<dd>Set number of macroblock rows at the bottom which are skipped.</dd> 
<dt><b>profile</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
<dd>Set encoder codec profile. Default value is <b>unknown</b>. Encoder specific profiles are documented in the relevant encoder documentation.</dd> 
<dt><b>level</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
<dd>Set the encoder level. This level depends on the specific codec, and might correspond to the profile level. It is set by default to <b>unknown</b>. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>unknown</b></dt> 

</dl> 
<dl> 
<dt><b>lowres</b> <i>integer</i> <b>(</b><i>decoding,audio,video</i><b>)</b></dt> 
<dd>Decode at 1= 1/2, 2=1/4, 3=1/8 resolutions.</dd> 
<dt><b>mblmin</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set min macroblock lagrange factor (VBR).</dd> 
<dt><b>mblmax</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set max macroblock lagrange factor (VBR).</dd> 
<dt><b>skip_loop_filter</b> <i>integer</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
 
<dt><b>skip_idct</b> <i>integer</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
 
<dt><b>skip_frame</b> <i>integer</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
<dd>Make decoder discard processing depending on the frame type selected by the option value. <p><b>skip_loop_filter</b> skips frame loop filtering, <b>skip_idct</b> skips frame IDCT/dequantization, <b>skip_frame</b> skips decoding.</p> <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Discard no frame.</dd> 
<dt><b>default</b></dt> 
<dd>Discard useless frames like 0-sized frames.</dd> 
<dt><b>noref</b></dt> 
<dd>Discard all non-reference frames.</dd> 
<dt><b>bidir</b></dt> 
<dd>Discard all bidirectional frames.</dd> 
<dt><b>nokey</b></dt> 
<dd>Discard all frames excepts keyframes.</dd> 
<dt><b>nointra</b></dt> 
<dd>Discard all frames except I frames.</dd> 
<dt><b>all</b></dt> 
<dd>Discard all frames.</dd>
</dl> <p>Default value is <b>default</b>.</p> <dl> 
<dt><b>bidir_refine</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Refine the two motion vectors used in bidirectional macroblocks.</dd> 
<dt><b>keyint_min</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set minimum interval between IDR-frames.</dd> 
<dt><b>refs</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Set reference frames to consider for motion compensation.</dd> 
<dt><b>trellis</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
<dd>Set rate-distortion optimal quantization.</dd> 
<dt><b>mv0_threshold</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
 
<dt><b>compression_level</b> <i>integer</i> <b>(</b><i>encoding,audio,video</i><b>)</b></dt> 
 
<dt><b>bits_per_raw_sample</b> <i>integer</i></dt> 
 
<dt><b>channel_layout</b> <i>integer</i> <b>(</b><i>decoding/encoding,audio</i><b>)</b></dt> 
<dd>See <b>the Channel Layout section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b> for the required syntax.</dd> 
<dt><b>rc_max_vbv_use</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
 
<dt><b>rc_min_vbv_use</b> <i>float</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
 
<dt><b>color_primaries</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>bt709</b></dt> 
<dd>BT.709</dd> 
<dt><b>bt470m</b></dt> 
<dd>BT.470 M</dd> 
<dt><b>bt470bg</b></dt> 
<dd>BT.470 BG</dd> 
<dt><b>smpte170m</b></dt> 
<dd>SMPTE 170 M</dd> 
<dt><b>smpte240m</b></dt> 
<dd>SMPTE 240 M</dd> 
<dt><b>film</b></dt> 
<dd>Film</dd> 
<dt><b>bt2020</b></dt> 
<dd>BT.2020</dd> 
<dt><b>smpte428</b></dt> 
 
<dt><b>smpte428_1</b></dt> 
<dd>SMPTE ST 428-1</dd> 
<dt><b>smpte431</b></dt> 
<dd>SMPTE 431-2</dd> 
<dt><b>smpte432</b></dt> 
<dd>SMPTE 432-1</dd> 
<dt><b>jedec-p22</b></dt> 
<dd>JEDEC P22</dd>
</dl> 
<dl> 
<dt><b>color_trc</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>bt709</b></dt> 
<dd>BT.709</dd> 
<dt><b>gamma22</b></dt> 
<dd>BT.470 M</dd> 
<dt><b>gamma28</b></dt> 
<dd>BT.470 BG</dd> 
<dt><b>smpte170m</b></dt> 
<dd>SMPTE 170 M</dd> 
<dt><b>smpte240m</b></dt> 
<dd>SMPTE 240 M</dd> 
<dt><b>linear</b></dt> 
<dd>Linear</dd> 
<dt><b>log</b></dt> 
 
<dt><b>log100</b></dt> 
<dd>Log</dd> 
<dt><b>log_sqrt</b></dt> 
 
<dt><b>log316</b></dt> 
<dd>Log square root</dd> 
<dt><b>iec61966_2_4</b></dt> 
 
<dt><b>iec61966-2-4</b></dt> 
<dd>IEC 61966-2-4</dd> 
<dt><b>bt1361</b></dt> 
 
<dt><b>bt1361e</b></dt> 
<dd>BT.1361</dd> 
<dt><b>iec61966_2_1</b></dt> 
 
<dt><b>iec61966-2-1</b></dt> 
<dd>IEC 61966-2-1</dd> 
<dt><b>bt2020_10</b></dt> 
 
<dt><b>bt2020_10bit</b></dt> 
<dd>BT.2020 - 10 bit</dd> 
<dt><b>bt2020_12</b></dt> 
 
<dt><b>bt2020_12bit</b></dt> 
<dd>BT.2020 - 12 bit</dd> 
<dt><b>smpte2084</b></dt> 
<dd>SMPTE ST 2084</dd> 
<dt><b>smpte428</b></dt> 
 
<dt><b>smpte428_1</b></dt> 
<dd>SMPTE ST 428-1</dd> 
<dt><b>arib-std-b67</b></dt> 
<dd>ARIB STD-B67</dd>
</dl> 
<dl> 
<dt><b>colorspace</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>rgb</b></dt> 
<dd>RGB</dd> 
<dt><b>bt709</b></dt> 
<dd>BT.709</dd> 
<dt><b>fcc</b></dt> 
<dd>FCC</dd> 
<dt><b>bt470bg</b></dt> 
<dd>BT.470 BG</dd> 
<dt><b>smpte170m</b></dt> 
<dd>SMPTE 170 M</dd> 
<dt><b>smpte240m</b></dt> 
<dd>SMPTE 240 M</dd> 
<dt><b>ycocg</b></dt> 
<dd>YCOCG</dd> 
<dt><b>bt2020nc</b></dt> 
 
<dt><b>bt2020_ncl</b></dt> 
<dd>BT.2020 NCL</dd> 
<dt><b>bt2020c</b></dt> 
 
<dt><b>bt2020_cl</b></dt> 
<dd>BT.2020 CL</dd> 
<dt><b>smpte2085</b></dt> 
<dd>SMPTE 2085</dd> 
<dt><b>chroma-derived-nc</b></dt> 
<dd>Chroma-derived NCL</dd> 
<dt><b>chroma-derived-c</b></dt> 
<dd>Chroma-derived CL</dd> 
<dt><b>ictcp</b></dt> 
<dd>ICtCp</dd>
</dl> 
<dl> 
<dt><b>color_range</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>If used as input parameter, it serves as a hint to the decoder, which color_range the input has. Possible values:</dd>
</dl> <dl> 
<dt><b>tv</b></dt> 
 
<dt><b>mpeg</b></dt> 
 
<dt><b>limited</b></dt> 
<dd>MPEG (219*2^(n-8))</dd> 
<dt><b>pc</b></dt> 
 
<dt><b>jpeg</b></dt> 
 
<dt><b>full</b></dt> 
<dd>JPEG (2^n-1)</dd>
</dl> 
<dl> 
<dt><b>chroma_sample_location</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>left</b></dt> 
 
<dt><b>center</b></dt> 
 
<dt><b>topleft</b></dt> 
 
<dt><b>top</b></dt> 
 
<dt><b>bottomleft</b></dt> 
 
<dt><b>bottom</b></dt> 

</dl> 
<dl> 
<dt><b>alpha_mode</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>premultiplied</b></dt> 
 
<dt><b>straight</b></dt> 

</dl> 
<dl> 
<dt><b>log_level_offset</b> <i>integer</i></dt> 
<dd>Set the log level offset.</dd> 
<dt><b>slices</b> <i>integer</i> <b>(</b><i>encoding,video</i><b>)</b></dt> 
<dd>Number of slices, used in parallelized encoding.</dd> 
<dt><b>thread_type</b> <i>flags</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Select which multithreading methods to use. <p>Use of <b>frame</b> will increase decoding delay by one frame per thread, so clients which cannot provide future frames should not use it.</p> <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>slice</b></dt> 
<dd>Decode more than one part of a single frame at once. <p>Multithreading using slices works only when the video was encoded with slices.</p> </dd> 
<dt><b>frame</b></dt> 
<dd>Decode more than one frame at once.</dd>
</dl> <p>Default value is <b>slice+frame</b>.</p> <dl> 
<dt><b>audio_service_type</b> <i>integer</i> <b>(</b><i>encoding,audio</i><b>)</b></dt> 
<dd>Set audio service type. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>ma</b></dt> 
<dd>Main Audio Service</dd> 
<dt><b>ef</b></dt> 
<dd>Effects</dd> 
<dt><b>vi</b></dt> 
<dd>Visually Impaired</dd> 
<dt><b>hi</b></dt> 
<dd>Hearing Impaired</dd> 
<dt><b>di</b></dt> 
<dd>Dialogue</dd> 
<dt><b>co</b></dt> 
<dd>Commentary</dd> 
<dt><b>em</b></dt> 
<dd>Emergency</dd> 
<dt><b>vo</b></dt> 
<dd>Voice Over</dd> 
<dt><b>ka</b></dt> 
<dd>Karaoke</dd>
</dl> 
<dl> 
<dt><b>request_sample_fmt</b> <i>sample_fmt</i> <b>(</b><i>decoding,audio</i><b>)</b></dt> 
<dd>Set sample format audio decoders should prefer. Default value is &quot;none&quot;.</dd> 
<dt><b>pkt_timebase</b> <i>rational number</i></dt> 
 
<dt><b>sub_charenc</b> <i>encoding</i> <b>(</b><i>decoding,subtitles</i><b>)</b></dt> 
<dd>Set the input subtitles character encoding.</dd> 
<dt><b>field_order</b> <i>field_order</i> <b>(</b><i>video</i><b>)</b></dt> 
<dd>Set/override the field order of the video. Possible values:</dd>
</dl> <dl> 
<dt><b>progressive</b></dt> 
<dd>Progressive video</dd> 
<dt><b>tt</b></dt> 
<dd>Interlaced video, top field coded and displayed first</dd> 
<dt><b>bb</b></dt> 
<dd>Interlaced video, bottom field coded and displayed first</dd> 
<dt><b>tb</b></dt> 
<dd>Interlaced video, top coded first, bottom displayed first</dd> 
<dt><b>bt</b></dt> 
<dd>Interlaced video, bottom coded first, top displayed first</dd>
</dl> 
<dl> 
<dt><b>skip_alpha</b> <i>bool</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
<dd>Set to 1 to disable processing alpha (transparency). This works like the <b>gray</b> flag in the <b>flags</b> option which skips chroma information instead of alpha. Default is 0.</dd> 
<dt><b>codec_whitelist</b> <i>list</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>&quot;,&quot; separated list of allowed decoders. By default all are allowed.</dd> 
<dt><b>dump_separator</b> <i>string</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>Separator used to separate the fields printed on the command line about the Stream parameters. For example, to separate the fields with newlines and indentation:  <pre>        ffprobe -dump_separator &quot;
                                  &quot;  -i ~/videos/matrixbench_mpeg2.mpg
    </pre> </dd> 
<dt><b>max_pixels</b> <i>integer</i> <b>(</b><i>decoding/encoding,video</i><b>)</b></dt> 
<dd>Maximum number of pixels per image. This value can be used to avoid out of memory failures due to large images.</dd> 
<dt><b>apply_cropping</b> <i>bool</i> <b>(</b><i>decoding,video</i><b>)</b></dt> 
<dd>Enable cropping if cropping parameters are multiples of the required alignment for the left and top parameters. If the alignment is not met the cropping will be partially applied to maintain alignment. Default is 1 (enabled). Note: The required alignment depends on if &quot;AV_CODEC_FLAG_UNALIGNED&quot; is set and the CPU. &quot;AV_CODEC_FLAG_UNALIGNED&quot; cannot be changed from the command line. Also hardware decoders will not apply left/top Cropping.</dd>
</dl> <h2>DECODERS</h2>
<p>Decoders are configured elements in FFmpeg which allow the decoding of multimedia streams.</p>
<p>When you configure your FFmpeg build, all the supported native decoders are enabled by default. Decoders requiring an external library must be enabled manually via the corresponding &quot;--enable-lib&quot; option. You can list all available decoders using the configure option &quot;--list-decoders&quot;.</p>
<p>You can disable all the decoders with the configure option &quot;--disable-decoders&quot; and selectively enable / disable single decoders with the options &quot;--enable-decoder=<i>DECODER</i>&quot; / &quot;--disable-decoder=<i>DECODER</i>&quot;.</p>
<p>The option &quot;-decoders&quot; of the ff* tools will display the list of enabled decoders.</p> <h2>VIDEO DECODERS</h2>
<p>A description of some of the currently available video decoders follows.</p> <h3>av1</h3>
<p>AOMedia Video 1 (AV1) decoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>operating_point</b></dt> 
<dd>Select an operating point of a scalable AV1 bitstream (0 - 31). Default is 0.</dd>
</dl> <h3>hevc</h3>
<p>HEVC (AKA ITU-T H.265 or ISO/IEC 23008-2) decoder.</p>
<p>The decoder supports MV-HEVC multiview streams with at most two views. Views to be output are selected by supplying a list of view IDs to the decoder (the <b>view_ids</b> option). This option may be set either statically before decoder init, or from the get_format() callback - useful for the case when the view count or IDs change dynamically during decoding.</p>
<p>Only the base layer is decoded by default.</p>
<p>Note that if you are using the &quot;ffmpeg&quot; CLI tool, you should be using view specifiers as documented in its manual, rather than the options documented here.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>view_ids (MV-HEVC)</b></dt> 
<dd>Specify a list of view IDs that should be output. This option can also be set to a single '-1', which will cause all views defined in the VPS to be decoded and output.</dd> 
<dt><b>view_ids_available (MV-HEVC)</b></dt> 
<dd>This option may be read by the caller to retrieve an array of view IDs available in the active VPS. The array is empty for single-layer video. <p>The value of this option is guaranteed to be accurate when read from the get_format() callback. It may also be set at other times (e.g. after opening the decoder), but the value is informational only and may be incorrect (e.g. when the stream contains multiple distinct VPS NALUs).</p> </dd> 
<dt><b>view_pos_available (MV-HEVC)</b></dt> 
<dd>This option may be read by the caller to retrieve an array of view positions (left, right, or unspecified) available in the active VPS, as &quot;AVStereo3DView&quot; values. When the array is available, its elements apply to the corresponding elements of <b>view_ids_available</b>, i.e. &quot;view_pos_available[i]&quot; contains the position of view with ID &quot;view_ids_available[i]&quot;. <p>Same validity restrictions as for <b>view_ids_available</b> apply to this option.</p> </dd>
</dl> <h3>rawvideo</h3>
<p>Raw video decoder.</p>
<p>This decoder decodes rawvideo streams.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>top</b> <i>top_field_first</i></dt> 
<dd>Specify the assumed field type of the input video.</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
<dd>the video is assumed to be progressive (default)</dd> 
<dt><b>0</b></dt> 
<dd>bottom-field-first is assumed</dd> 
<dt><b>1</b></dt> 
<dd>top-field-first is assumed</dd>
</dl>  <h3>libdav1d</h3>
<p>dav1d AV1 decoder.</p>
<p>libdav1d allows libavcodec to decode the AOMedia Video 1 (AV1) codec. Requires the presence of the libdav1d headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libdav1d&quot;.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libdav1d wrapper.</p>
<dl> 
<dt><b>max_frame_delay</b></dt> 
<dd>Set max amount of frames the decoder may buffer internally. The default value is 0 (autodetect).</dd> 
<dt><b>filmgrain</b></dt> 
<dd>Apply film grain to the decoded video if present in the bitstream. Defaults to the internal default of the library. This option is deprecated and will be removed in the future. See the global option &quot;export_side_data&quot; to export Film Grain parameters instead of applying it.</dd> 
<dt><b>oppoint</b></dt> 
<dd>Select an operating point of a scalable AV1 bitstream (0 - 31). Defaults to the internal default of the library.</dd> 
<dt><b>alllayers</b></dt> 
<dd>Output all spatial layers of a scalable AV1 bitstream. The default value is false.</dd>
</dl> <h3>libdavs2</h3>
<p>AVS2-P2/IEEE1857.4 video decoder wrapper.</p>
<p>This decoder allows libavcodec to decode AVS2 streams with davs2 library.</p> <h3>libuavs3d</h3>
<p>AVS3-P2/IEEE1857.10 video decoder.</p>
<p>libuavs3d allows libavcodec to decode AVS3 streams. Requires the presence of the libuavs3d headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libuavs3d&quot;.</p>
<p><i>Options</i></p>
<p>The following option is supported by the libuavs3d wrapper.</p>
<dl> 
<dt><b>frame_threads</b></dt> 
<dd>Set amount of frame threads to use during decoding. The default value is 0 (autodetect).</dd>
</dl> <h3>libxevd</h3>
<p>eXtra-fast Essential Video Decoder (XEVD) MPEG-5 EVC decoder wrapper.</p>
<p>This decoder requires the presence of the libxevd headers and library during configuration. You need to explicitly configure the build with <b>--enable-libxevd</b>.</p>
<p>The xevd project website is at &lt;<b>https://github.com/mpeg5/xevd</b>&gt;.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libxevd wrapper. The xevd-equivalent options or values are listed in parentheses for easy migration.</p>
<p>To get a more accurate and extensive documentation of the libxevd options, invoke the command &quot;xevd_app --help&quot; or consult the libxevd documentation.</p>
<dl> 
<dt><b>threads (</b><i>threads</i><b>)</b></dt> 
<dd>Force to use a specific number of threads</dd>
</dl> <h3>QSV Decoders</h3>
<p>The family of Intel QuickSync Video decoders (VC1, MPEG-2, H.264, HEVC, JPEG/MJPEG, VP8, VP9, AV1, VVC).</p>
<p><i>Common Options</i></p>
<p>The following options are supported by all qsv decoders.</p>
<dl> 
<dt><i>async_depth</i></dt> 
<dd>Internal parallelization depth, the higher the value the higher the latency.</dd> 
<dt><i>gpu_copy</i></dt> 
<dd>A GPU-accelerated copy between video and system memory</dd>
</dl> <dl> 
<dt><b>default</b></dt> 
 
<dt><b>on</b></dt> 
 
<dt><b>off</b></dt> 

</dl> 
<p><i>HEVC Options</i></p>
<p>Extra options for hevc_qsv.</p>
<dl> 
<dt><i>load_plugin</i></dt> 
<dd>A user plugin to load in an internal session</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
 
<dt><b>hevc_sw</b></dt> 
 
<dt><b>hevc_hw</b></dt> 

</dl> 
<dl> 
<dt><i>load_plugins</i></dt> 
<dd>A :-separate list of hexadecimal plugin UIDs to load in an internal session</dd>
</dl> <h3>v210</h3>
<p>Uncompressed 4:2:2 10-bit decoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>custom_stride</b></dt> 
<dd>Set the line size of the v210 data in bytes. The default value is 0 (autodetect). You can use the special -1 value for a strideless v210 as seen in BOXX files.</dd>
</dl> <h2>AUDIO DECODERS</h2>
<p>A description of some of the currently available audio decoders follows.</p> <h3>ac3</h3>
<p>AC-3 audio decoder.</p>
<p>This decoder implements part of ATSC A/52:2010 and ETSI TS 102 366, as well as the undocumented RealAudio 3 (a.k.a. dnet).</p>
<p><i>AC-3 Decoder Options</i></p>
<dl> 
<dt><b>-drc_scale</b> <i>value</i></dt> 
<dd>Dynamic Range Scale Factor. The factor to apply to dynamic range values from the AC-3 stream. This factor is applied exponentially. The default value is 1. There are 3 notable scale factor ranges:</dd>
</dl> <dl> 
<dt><b>drc_scale == 0</b></dt> 
<dd>DRC disabled. Produces full range audio.</dd> 
<dt><b>0 &lt; drc_scale &lt;= 1</b></dt> 
<dd>DRC enabled. Applies a fraction of the stream DRC value. Audio reproduction is between full range and full compression.</dd> 
<dt><b>drc_scale &gt; 1</b></dt> 
<dd>DRC enabled. Applies drc_scale asymmetrically. Loud sounds are fully compressed. Soft sounds are enhanced.</dd>
</dl>  <h3>flac</h3>
<p>FLAC audio decoder.</p>
<p>This decoder aims to implement the complete FLAC specification from Xiph.</p>
<p><i>FLAC Decoder options</i></p>
<dl> 
<dt><b>-use_buggy_lpc</b></dt> 
<dd>The lavc FLAC encoder used to produce buggy streams with high lpc values (like the default value). This option makes it possible to decode such streams correctly by using lavc's old buggy lpc logic for decoding.</dd>
</dl> <h3>ffwavesynth</h3>
<p>Internal wave synthesizer.</p>
<p>This decoder generates wave patterns according to predefined sequences. Its use is purely internal and the format of the data it accepts is not publicly documented.</p> <h3>libcelt</h3>
<p>libcelt decoder wrapper.</p>
<p>libcelt allows libavcodec to decode the Xiph CELT ultra-low delay audio codec. Requires the presence of the libcelt headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libcelt&quot;.</p> <h3>libgsm</h3>
<p>libgsm decoder wrapper.</p>
<p>libgsm allows libavcodec to decode the GSM full rate audio codec. Requires the presence of the libgsm headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libgsm&quot;.</p>
<p>This decoder supports both the ordinary GSM and the Microsoft variant.</p> <h3>libilbc</h3>
<p>libilbc decoder wrapper.</p>
<p>libilbc allows libavcodec to decode the Internet Low Bitrate Codec (iLBC) audio codec. Requires the presence of the libilbc headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libilbc&quot;.</p>
<p><i>Options</i></p>
<p>The following option is supported by the libilbc wrapper.</p>
<dl> 
<dt><b>enhance</b></dt> 
<dd>Enable the enhancement of the decoded audio when set to 1. The default value is 0 (disabled).</dd>
</dl> <h3>libmpeghdec</h3>
<p>libmpeghdec decoder wrapper.</p>
<p>libmpeghdec allows libmpeghdec to decode the MPEG-H 3D audio codec. Requires the presence of the libmpeghdec headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libmpeghdec --enable-nonfree&quot;.</p> <h3>libopencore-amrnb</h3>
<p>libopencore-amrnb decoder wrapper.</p>
<p>libopencore-amrnb allows libavcodec to decode the Adaptive Multi-Rate Narrowband audio codec. Using it requires the presence of the libopencore-amrnb headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libopencore-amrnb&quot;.</p>
<p>An FFmpeg native decoder for AMR-NB exists, so users can decode AMR-NB without this library.</p> <h3>libopencore-amrwb</h3>
<p>libopencore-amrwb decoder wrapper.</p>
<p>libopencore-amrwb allows libavcodec to decode the Adaptive Multi-Rate Wideband audio codec. Using it requires the presence of the libopencore-amrwb headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libopencore-amrwb&quot;.</p>
<p>An FFmpeg native decoder for AMR-WB exists, so users can decode AMR-WB without this library.</p> <h3>libopus</h3>
<p>libopus decoder wrapper.</p>
<p>libopus allows libavcodec to decode the Opus Interactive Audio Codec. Requires the presence of the libopus headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libopus&quot;.</p>
<p>An FFmpeg native decoder for Opus exists, so users can decode Opus without this library.</p> <h2>SUBTITLES DECODERS</h2> <h3>libaribb24</h3>
<p>ARIB STD-B24 caption decoder.</p>
<p>Implements profiles A and C of the ARIB STD-B24 standard.</p>
<p><i>libaribb24 Decoder Options</i></p>
<dl> 
<dt><b>-aribb24-base-path</b> <i>path</i></dt> 
<dd>Sets the base path for the libaribb24 library. This is utilized for reading of configuration files (for custom unicode conversions), and for dumping of non-text symbols as images under that location. <p>Unset by default.</p> </dd> 
<dt><b>-aribb24-skip-ruby-text</b> <i>boolean</i></dt> 
<dd>Tells the decoder wrapper to skip text blocks that contain half-height ruby text. <p>Enabled by default.</p> </dd>
</dl> <h3>libaribcaption</h3>
<p>Yet another ARIB STD-B24 caption decoder using external <i>libaribcaption</i> library.</p>
<p>Implements profiles A and C of the Japanese ARIB STD-B24 standard, Brazilian ABNT NBR 15606-1, and Philippines version of ISDB-T.</p>
<p>Requires the presence of the libaribcaption headers and library (&lt;<b>https://github.com/xqq/libaribcaption</b>&gt;) during configuration. You need to explicitly configure the build with &quot;--enable-libaribcaption&quot;. If both <i>libaribb24</i> and <i>libaribcaption</i> are enabled, <i>libaribcaption</i> decoder precedes.</p>
<p><i>libaribcaption Decoder Options</i></p>
<dl> 
<dt><b>-sub_type</b> <i>subtitle_type</i></dt> 
<dd>Specifies the format of the decoded subtitles.</dd>
</dl> <dl> 
<dt><b>bitmap</b></dt> 
<dd>Graphical image.</dd> 
<dt><b>ass</b></dt> 
<dd>ASS formatted text.</dd> 
<dt><b>text</b></dt> 
<dd>Simple text based output without formatting.</dd>
</dl> <p>The default is <i>ass</i> as same as <i>libaribb24</i> decoder. Some present players (e.g., <i>mpv</i>) expect ASS format for ARIB caption.</p> <dl> 
<dt><b>-caption_encoding</b> <i>encoding_scheme</i></dt> 
<dd>Specifies the encoding scheme of input subtitle text.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Automatically detect text encoding (default).</dd> 
<dt><b>jis</b></dt> 
<dd>8bit-char JIS encoding defined in ARIB STD B24. This encoding used in Japan for ISDB captions.</dd> 
<dt><b>utf8</b></dt> 
<dd>UTF-8 encoding defined in ARIB STD B24. This encoding is used in Philippines for ISDB-T captions.</dd> 
<dt><b>latin</b></dt> 
<dd>Latin character encoding defined in ABNT NBR 15606-1. This encoding is used in South America for SBTVD / ISDB-Tb captions.</dd>
</dl> 
<dl> 
<dt><b>-font</b> <i>font_name[,font_name2,...]</i></dt> 
<dd>Specify comma-separated list of font family names to be used for <i>bitmap</i> or <i>ass</i> type subtitle rendering. Only first font name is used for <i>ass</i> type subtitle. <p>If not specified, use internally defined default font family.</p> </dd> 
<dt><b>-ass_single_rect</b> <i>boolean</i></dt> 
<dd>ARIB STD-B24 specifies that some captions may be displayed at different positions at a time (multi-rectangle subtitle). Since some players (e.g., old <i>mpv</i>) can't handle multiple ASS rectangles in a single AVSubtitle, or multiple ASS rectangles of indeterminate duration with the same start timestamp, this option can change the behavior so that all the texts are displayed in a single ASS rectangle. <p>The default is <i>false</i>.</p> <p>If your player cannot handle AVSubtitles with multiple ASS rectangles properly, set this option to <i>true</i> or define <b>ASS_SINGLE_RECT=1</b> to change default behavior at compilation.</p> </dd> 
<dt><b>-force_outline_text</b> <i>boolean</i></dt> 
<dd>Specify whether always render outline text for all characters regardless of the indication by character style. <p>The default is <i>false</i>.</p> </dd> 
<dt><b>-outline_width</b> <i>number</i> <b>(0.0 - 3.0)</b></dt> 
<dd>Specify width for outline text, in dots (relative). <p>The default is <i>1.5</i>.</p> </dd> 
<dt><b>-ignore_background</b> <i>boolean</i></dt> 
<dd>Specify whether to ignore background color rendering. <p>The default is <i>false</i>.</p> </dd> 
<dt><b>-ignore_ruby</b> <i>boolean</i></dt> 
<dd>Specify whether to ignore rendering for ruby-like (furigana) characters. <p>The default is <i>false</i>.</p> </dd> 
<dt><b>-replace_drcs</b> <i>boolean</i></dt> 
<dd>Specify whether to render replaced DRCS characters as Unicode characters. <p>The default is <i>true</i>.</p> </dd> 
<dt><b>-replace_msz_ascii</b> <i>boolean</i></dt> 
<dd>Specify whether to replace MSZ (Middle Size; half width) fullwidth alphanumerics with halfwidth alphanumerics. <p>The default is <i>true</i>.</p> </dd> 
<dt><b>-replace_msz_japanese</b> <i>boolean</i></dt> 
<dd>Specify whether to replace some MSZ (Middle Size; half width) fullwidth japanese special characters with halfwidth ones. <p>The default is <i>true</i>.</p> </dd> 
<dt><b>-replace_msz_glyph</b> <i>boolean</i></dt> 
<dd>Specify whether to replace MSZ (Middle Size; half width) characters with halfwidth glyphs if the fonts supports it. This option works under FreeType or DirectWrite renderer with Adobe-Japan1 compliant fonts. e.g., IBM Plex Sans JP, Morisawa BIZ UDGothic, Morisawa BIZ UDMincho, Yu Gothic, Yu Mincho, and Meiryo. <p>The default is <i>true</i>.</p> </dd> 
<dt><b>-canvas_size</b> <i>image_size</i></dt> 
<dd>Specify the resolution of the canvas to render subtitles to; usually, this should be frame size of input video. This only applies when &quot;-subtitle_type&quot; is set to <i>bitmap</i>. <p>The libaribcaption decoder assumes input frame size for bitmap rendering as below:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>PROFILE_A : 1440 x 1080 with SAR (PAR) 4:3</dd> 
<dt>2.</dt> 
<dd>PROFILE_C : 320 x 180 with SAR (PAR) 1:1</dd>
</dl> <p>If actual frame size of input video does not match above assumption, the rendered captions may be distorted. To make the captions undistorted, add &quot;-canvas_size&quot; option to specify actual input video size.</p>
<p>Note that the &quot;-canvas_size&quot; option is not required for video with different size but same aspect ratio. In such cases, the caption will be stretched or shrunk to actual video size if &quot;-canvas_size&quot; option is not specified. If &quot;-canvas_size&quot; option is specified with different size, the caption will be stretched or shrunk as specified size with calculated SAR.</p> <p><i>libaribcaption decoder usage examples</i></p>
<p>Display MPEG-TS file with ARIB subtitle by &quot;ffplay&quot; tool:</p>

<pre>        ffplay -sub_type bitmap MPEG.TS
</pre>
<p>Display MPEG-TS file with input frame size 1920x1080 by &quot;ffplay&quot; tool:</p>

<pre>        ffplay -sub_type bitmap -canvas_size 1920x1080 MPEG.TS
</pre>
<p>Embed ARIB subtitle in transcoded video:</p>

<pre>        ffmpeg -sub_type bitmap -i src.m2t -filter_complex &quot;[0:v][0:s]overlay&quot; -vcodec h264 dest.mp4
</pre> <h3>dvbsub</h3>
<p><i>Options</i></p>
<dl> 
<dt><b>compute_clut</b></dt> 

</dl> <dl> 
<dt><b>-2</b></dt> 
<dd>Compute clut once if no matching CLUT is in the stream.</dd> 
<dt><b>-1</b></dt> 
<dd>Compute clut if no matching CLUT is in the stream.</dd> 
<dt><b>0</b></dt> 
<dd>Never compute CLUT</dd> 
<dt><b>1</b></dt> 
<dd>Always compute CLUT and override the one provided in the stream.</dd>
</dl> 
<dl> 
<dt><b>dvb_substream</b></dt> 
<dd>Selects the dvb substream, or all substreams if -1 which is default.</dd>
</dl> <h3>dvdsub</h3>
<p>This codec decodes the bitmap subtitles used in DVDs; the same subtitles can also be found in VobSub file pairs and in some Matroska files.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>palette</b></dt> 
<dd>Specify the global palette used by the bitmaps. When stored in VobSub, the palette is normally specified in the index file; in Matroska, the palette is stored in the codec extra-data in the same format as in VobSub. In DVDs, the palette is stored in the IFO file, and therefore not available when reading from dumped VOB files. <p>The format for this option is a string containing 16 24-bits hexadecimal numbers (without 0x prefix) separated by commas, for example &quot;0d00ee, ee450d, 101010, eaeaea, 0ce60b, ec14ed, ebff0b, 0d617a, 7b7b7b, d1d1d1, 7b2a0e, 0d950c, 0f007b, cf0dec, cfa80c, 7c127b&quot;.</p> </dd> 
<dt><b>ifo_palette</b></dt> 
<dd>Specify the IFO file from which the global palette is obtained. (experimental)</dd> 
<dt><b>forced_subs_only</b></dt> 
<dd>Only decode subtitle entries marked as forced. Some titles have forced and non-forced subtitles in the same track. Setting this flag to 1 will only keep the forced subtitles. Default value is 0.</dd>
</dl> <h3>libzvbi-teletext</h3>
<p>Libzvbi allows libavcodec to decode DVB teletext pages and DVB teletext subtitles. Requires the presence of the libzvbi headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libzvbi&quot;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>txt_page</b></dt> 
<dd>List of teletext page numbers to decode. Pages that do not match the specified list are dropped. You may use the special &quot;*&quot; string to match all pages, or &quot;subtitle&quot; to match all subtitle pages. Default value is *.</dd> 
<dt><b>txt_default_region</b></dt> 
<dd>Set default character set used for decoding, a value between 0 and 87 (see ETS 300 706, Section 15, Table 32). Default value is -1, which does not override the libzvbi default. This option is needed for some legacy level 1.0 transmissions which cannot signal the proper charset.</dd> 
<dt><b>txt_chop_top</b></dt> 
<dd>Discards the top teletext line. Default value is 1.</dd> 
<dt><b>txt_format</b></dt> 
<dd>Specifies the format of the decoded subtitles.</dd>
</dl> <dl> 
<dt><b>bitmap</b></dt> 
<dd>The default format, you should use this for teletext pages, because certain graphics and colors cannot be expressed in simple text or even ASS.</dd> 
<dt><b>text</b></dt> 
<dd>Simple text based output without formatting.</dd> 
<dt><b>ass</b></dt> 
<dd>Formatted ASS output, subtitle pages and teletext pages are returned in different styles, subtitle pages are stripped down to text, but an effort is made to keep the text alignment and the formatting.</dd>
</dl> 
<dl> 
<dt><b>txt_left</b></dt> 
<dd>X offset of generated bitmaps, default is 0.</dd> 
<dt><b>txt_top</b></dt> 
<dd>Y offset of generated bitmaps, default is 0.</dd> 
<dt><b>txt_chop_spaces</b></dt> 
<dd>Chops leading and trailing spaces and removes empty lines from the generated text. This option is useful for teletext based subtitles where empty spaces may be present at the start or at the end of the lines or empty lines may be present between the subtitle lines because of double-sized teletext characters. Default value is 1.</dd> 
<dt><b>txt_duration</b></dt> 
<dd>Sets the display duration of the decoded teletext pages or subtitles in milliseconds. Default value is -1 which means infinity or until the next subtitle event comes.</dd> 
<dt><b>txt_transparent</b></dt> 
<dd>Force transparent background of the generated teletext bitmaps. Default value is 0 which means an opaque background.</dd> 
<dt><b>txt_opacity</b></dt> 
<dd>Sets the opacity (0-255) of the teletext background. If <b>txt_transparent</b> is not set, it only affects characters between a start box and an end box, typically subtitles. Default value is 0 if <b>txt_transparent</b> is set, 255 otherwise.</dd>
</dl> <h2>ENCODERS</h2>
<p>Encoders are configured elements in FFmpeg which allow the encoding of multimedia streams.</p>
<p>When you configure your FFmpeg build, all the supported native encoders are enabled by default. Encoders requiring an external library must be enabled manually via the corresponding &quot;--enable-lib&quot; option. You can list all available encoders using the configure option &quot;--list-encoders&quot;.</p>
<p>You can disable all the encoders with the configure option &quot;--disable-encoders&quot; and selectively enable / disable single encoders with the options &quot;--enable-encoder=<i>ENCODER</i>&quot; / &quot;--disable-encoder=<i>ENCODER</i>&quot;.</p>
<p>The option &quot;-encoders&quot; of the ff* tools will display the list of enabled encoders.</p> <h2>AUDIO ENCODERS</h2>
<p>A description of some of the currently available audio encoders follows.</p> <h3>aac</h3>
<p>Advanced Audio Coding (AAC) encoder.</p>
<p>This encoder is the default AAC encoder, natively implemented into FFmpeg.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set bit rate in bits/s. Setting this automatically activates constant bit rate (CBR) mode. If this option is unspecified it is set to 128kbps.</dd> 
<dt><b>q</b></dt> 
<dd>Set quality for variable bit rate (VBR) mode. This option is valid only using the <b>ffmpeg</b> command-line tool. For library interface users, use <b>global_quality</b>.</dd> 
<dt><b>cutoff</b></dt> 
<dd>Set cutoff frequency. If unspecified will allow the encoder to dynamically adjust the cutoff to improve clarity on low bitrates.</dd> 
<dt><b>aac_coder</b></dt> 
<dd>Set AAC encoder coding method. Possible values:</dd>
</dl> <dl> 
<dt><b>twoloop</b></dt> 
<dd>Two loop searching (TLS) method. This is the default method. <p>This method first sets quantizers depending on band thresholds and then tries to find an optimal combination by adding or subtracting a specific value from all quantizers and adjusting some individual quantizer a little. Will tune itself based on whether <b>aac_is</b>, <b>aac_ms</b> and <b>aac_pns</b> are enabled.</p> </dd> 
<dt><b>anmr</b></dt> 
<dd>Average noise to mask ratio (ANMR) trellis-based solution. <p>This is an experimental coder which currently produces a lower quality, is more unstable and is slower than the default twoloop coder but has potential. Currently has no support for the <b>aac_is</b> or <b>aac_pns</b> options. Not currently recommended.</p> </dd> 
<dt><b>fast</b></dt> 
<dd>Constant quantizer method. <p>Uses a cheaper version of twoloop algorithm that doesn't try to do as many clever adjustments. Worse with low bitrates (less than 64kbps), but is better and much faster at higher bitrates.</p> </dd>
</dl> 
<dl> 
<dt><b>aac_ms</b></dt> 
<dd>Sets mid/side coding mode. The default value of &quot;auto&quot; will automatically use M/S with bands which will benefit from such coding. Can be forced for all bands using the value &quot;enable&quot;, which is mainly useful for debugging or disabled using &quot;disable&quot;.</dd> 
<dt><b>aac_is</b></dt> 
<dd>Sets intensity stereo coding tool usage. By default, it's enabled and will automatically toggle IS for similar pairs of stereo bands if it's beneficial. Can be disabled for debugging by setting the value to &quot;disable&quot;.</dd> 
<dt><b>aac_pns</b></dt> 
<dd>Uses perceptual noise substitution to replace low entropy high frequency bands with imperceptible white noise during the decoding process. By default, it's enabled, but can be disabled for debugging purposes by using &quot;disable&quot;.</dd> 
<dt><b>aac_tns</b></dt> 
<dd>Enables the use of a multitap FIR filter which spans through the high frequency bands to hide quantization noise during the encoding process and is reverted by the decoder. As well as decreasing unpleasant artifacts in the high range this also reduces the entropy in the high bands and allows for more bits to be used by the mid-low bands. By default it's enabled but can be disabled for debugging by setting the option to &quot;disable&quot;.</dd> 
<dt><b>aac_ltp</b></dt> 
<dd>Enables the use of the long term prediction extension which increases coding efficiency in very low bandwidth situations such as encoding of voice or solo piano music by extending constant harmonic peaks in bands throughout frames. This option is implied by profile:a aac_low. Use in conjunction with <b>-ar</b> to decrease the samplerate.</dd> 
<dt><b>profile</b></dt> 
<dd>Sets the encoding profile, possible values:</dd>
</dl> <dl> 
<dt><b>aac_low</b></dt> 
<dd>The default, AAC &quot;Low-complexity&quot; profile. Is the most compatible and produces decent quality.</dd> 
<dt><b>mpeg2_aac_low</b></dt> 
<dd>Equivalent to &quot;-profile:a aac_low -aac_pns 0&quot;. PNS was introduced with the MPEG4 specifications.</dd> 
<dt><b>aac_ltp</b></dt> 
<dd>Long term prediction profile, is enabled by and will enable the <b>aac_ltp</b> option. Introduced in MPEG4.</dd>
</dl> <p>If this option is unspecified it is set to <b>aac_low</b>.</p> <h3>ac3 and ac3_fixed</h3>
<p>AC-3 audio encoders.</p>
<p>These encoders implement part of ATSC A/52:2010 and ETSI TS 102 366.</p>
<p>The <i>ac3</i> encoder uses floating-point math, while the <i>ac3_fixed</i> encoder only uses fixed-point integer math. This does not mean that one is always faster, just that one or the other may be better suited to a particular system. The <i>ac3_fixed</i> encoder is not the default codec for any of the output formats, so it must be specified explicitly using the option &quot;-acodec ac3_fixed&quot; in order to use it.</p>
<p><i>AC-3 Metadata</i></p>
<p>The AC-3 metadata options are used to set parameters that describe the audio, but in most cases do not affect the audio encoding itself. Some of the options do directly affect or influence the decoding and playback of the resulting bitstream, while others are just for informational purposes. A few of the options will add bits to the output stream that could otherwise be used for audio data, and will thus affect the quality of the output. Those will be indicated accordingly with a note in the option list below.</p>
<p>These parameters are described in detail in several publicly-available documents.</p>
<dl> 
<dt>*&lt;&lt;<b>http://www.atsc.org/cms/standards/a_52-2010.pdf</b>&gt;&gt;</dt> 
 
<dt>*&lt;&lt;<b>http://www.atsc.org/cms/standards/a_54a_with_corr_1.pdf</b>&gt;&gt;</dt> 
 
<dt>*&lt;&lt;<b>http://www.dolby.com/uploadedFiles/zz-_Shared_Assets/English_PDFs/Professional/18_Metadata.Guide.pdf</b>&gt;&gt;</dt> 
 
<dt>*&lt;&lt;<b>http://www.dolby.com/uploadedFiles/zz-_Shared_Assets/English_PDFs/Professional/46_DDEncodingGuidelines.pdf</b>&gt;&gt;</dt> 

</dl>
<p>Metadata Control Options</p>
<dl> 
<dt><b>-per_frame_metadata</b> <i>boolean</i></dt> 
<dd>Allow Per-Frame Metadata. Specifies if the encoder should check for changing metadata for each frame.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>The metadata values set at initialization will be used for every frame in the stream. (default)</dd> 
<dt><b>1</b></dt> 
<dd>Metadata values can be changed before encoding each frame.</dd>
</dl> 
<p>Downmix Levels</p>
<dl> 
<dt><b>-center_mixlev</b> <i>level</i></dt> 
<dd>Center Mix Level. The amount of gain the decoder should apply to the center channel when downmixing to stereo. This field will only be written to the bitstream if a center channel is present. The value is specified as a scale factor. There are 3 valid values:</dd>
</dl> <dl> 
<dt><b>0.707</b></dt> 
<dd>Apply -3dB gain</dd> 
<dt><b>0.595</b></dt> 
<dd>Apply -4.5dB gain (default)</dd> 
<dt><b>0.500</b></dt> 
<dd>Apply -6dB gain</dd>
</dl> 
<dl> 
<dt><b>-surround_mixlev</b> <i>level</i></dt> 
<dd>Surround Mix Level. The amount of gain the decoder should apply to the surround channel(s) when downmixing to stereo. This field will only be written to the bitstream if one or more surround channels are present. The value is specified as a scale factor. There are 3 valid values:</dd>
</dl> <dl> 
<dt><b>0.707</b></dt> 
<dd>Apply -3dB gain</dd> 
<dt><b>0.500</b></dt> 
<dd>Apply -6dB gain (default)</dd> 
<dt><b>0.000</b></dt> 
<dd>Silence Surround Channel(s)</dd>
</dl> 
<p>Audio Production Information</p>
<p>Audio Production Information is optional information describing the mixing environment. Either none or both of the fields are written to the bitstream.</p>
<dl> 
<dt><b>-mixing_level</b> <i>number</i></dt> 
<dd>Mixing Level. Specifies peak sound pressure level (SPL) in the production environment when the mix was mastered. Valid values are 80 to 111, or -1 for unknown or not indicated. The default value is -1, but that value cannot be used if the Audio Production Information is written to the bitstream. Therefore, if the &quot;room_type&quot; option is not the default value, the &quot;mixing_level&quot; option must not be -1.</dd> 
<dt><b>-room_type</b> <i>type</i></dt> 
<dd>Room Type. Describes the equalization used during the final mixing session at the studio or on the dubbing stage. A large room is a dubbing stage with the industry standard X-curve equalization; a small room has flat equalization. This field will not be written to the bitstream if both the &quot;mixing_level&quot; option and the &quot;room_type&quot; option have the default values.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>notindicated</b></dt> 
<dd>Not Indicated (default)</dd> 
<dt><b>1</b></dt> 
 
<dt><b>large</b></dt> 
<dd>Large Room</dd> 
<dt><b>2</b></dt> 
 
<dt><b>small</b></dt> 
<dd>Small Room</dd>
</dl> 
<p>Other Metadata Options</p>
<dl> 
<dt><b>-copyright</b> <i>boolean</i></dt> 
<dd>Copyright Indicator. Specifies whether a copyright exists for this audio.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>off</b></dt> 
<dd>No Copyright Exists (default)</dd> 
<dt><b>1</b></dt> 
 
<dt><b>on</b></dt> 
<dd>Copyright Exists</dd>
</dl> 
<dl> 
<dt><b>-dialnorm</b> <i>value</i></dt> 
<dd>Dialogue Normalization. Indicates how far the average dialogue level of the program is below digital 100% full scale (0 dBFS). This parameter determines a level shift during audio reproduction that sets the average volume of the dialogue to a preset level. The goal is to match volume level between program sources. A value of -31dB will result in no volume level change, relative to the source volume, during audio reproduction. Valid values are whole numbers in the range -31 to -1, with -31 being the default.</dd> 
<dt><b>-dsur_mode</b> <i>mode</i></dt> 
<dd>Dolby Surround Mode. Specifies whether the stereo signal uses Dolby Surround (Pro Logic). This field will only be written to the bitstream if the audio stream is stereo. Using this option does <b>NOT</b> mean the encoder will actually apply Dolby Surround processing.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>notindicated</b></dt> 
<dd>Not Indicated (default)</dd> 
<dt><b>1</b></dt> 
 
<dt><b>off</b></dt> 
<dd>Not Dolby Surround Encoded</dd> 
<dt><b>2</b></dt> 
 
<dt><b>on</b></dt> 
<dd>Dolby Surround Encoded</dd>
</dl> 
<dl> 
<dt><b>-original</b> <i>boolean</i></dt> 
<dd>Original Bit Stream Indicator. Specifies whether this audio is from the original source and not a copy.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>off</b></dt> 
<dd>Not Original Source</dd> 
<dt><b>1</b></dt> 
 
<dt><b>on</b></dt> 
<dd>Original Source (default)</dd>
</dl> 
<p><i>Extended Bitstream Information</i></p>
<p>The extended bitstream options are part of the Alternate Bit Stream Syntax as specified in Annex D of the A/52:2010 standard. It is grouped into 2 parts. If any one parameter in a group is specified, all values in that group will be written to the bitstream. Default values are used for those that are written but have not been specified. If the mixing levels are written, the decoder will use these values instead of the ones specified in the &quot;center_mixlev&quot; and &quot;surround_mixlev&quot; options if it supports the Alternate Bit Stream Syntax.</p>
<p>Extended Bitstream Information - Part 1</p>
<dl> 
<dt><b>-dmix_mode</b> <i>mode</i></dt> 
<dd>Preferred Stereo Downmix Mode. Allows the user to select either Lt/Rt (Dolby Surround) or Lo/Ro (normal stereo) as the preferred stereo downmix mode.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>notindicated</b></dt> 
<dd>Not Indicated (default)</dd> 
<dt><b>1</b></dt> 
 
<dt><b>ltrt</b></dt> 
<dd>Lt/Rt Downmix Preferred</dd> 
<dt><b>2</b></dt> 
 
<dt><b>loro</b></dt> 
<dd>Lo/Ro Downmix Preferred</dd>
</dl> 
<dl> 
<dt><b>-ltrt_cmixlev</b> <i>level</i></dt> 
<dd>Lt/Rt Center Mix Level. The amount of gain the decoder should apply to the center channel when downmixing to stereo in Lt/Rt mode.</dd>
</dl> <dl> 
<dt><b>1.414</b></dt> 
<dd>Apply +3dB gain</dd> 
<dt><b>1.189</b></dt> 
<dd>Apply +1.5dB gain</dd> 
<dt><b>1.000</b></dt> 
<dd>Apply 0dB gain</dd> 
<dt><b>0.841</b></dt> 
<dd>Apply -1.5dB gain</dd> 
<dt><b>0.707</b></dt> 
<dd>Apply -3.0dB gain</dd> 
<dt><b>0.595</b></dt> 
<dd>Apply -4.5dB gain (default)</dd> 
<dt><b>0.500</b></dt> 
<dd>Apply -6.0dB gain</dd> 
<dt><b>0.000</b></dt> 
<dd>Silence Center Channel</dd>
</dl> 
<dl> 
<dt><b>-ltrt_surmixlev</b> <i>level</i></dt> 
<dd>Lt/Rt Surround Mix Level. The amount of gain the decoder should apply to the surround channel(s) when downmixing to stereo in Lt/Rt mode.</dd>
</dl> <dl> 
<dt><b>0.841</b></dt> 
<dd>Apply -1.5dB gain</dd> 
<dt><b>0.707</b></dt> 
<dd>Apply -3.0dB gain</dd> 
<dt><b>0.595</b></dt> 
<dd>Apply -4.5dB gain</dd> 
<dt><b>0.500</b></dt> 
<dd>Apply -6.0dB gain (default)</dd> 
<dt><b>0.000</b></dt> 
<dd>Silence Surround Channel(s)</dd>
</dl> 
<dl> 
<dt><b>-loro_cmixlev</b> <i>level</i></dt> 
<dd>Lo/Ro Center Mix Level. The amount of gain the decoder should apply to the center channel when downmixing to stereo in Lo/Ro mode.</dd>
</dl> <dl> 
<dt><b>1.414</b></dt> 
<dd>Apply +3dB gain</dd> 
<dt><b>1.189</b></dt> 
<dd>Apply +1.5dB gain</dd> 
<dt><b>1.000</b></dt> 
<dd>Apply 0dB gain</dd> 
<dt><b>0.841</b></dt> 
<dd>Apply -1.5dB gain</dd> 
<dt><b>0.707</b></dt> 
<dd>Apply -3.0dB gain</dd> 
<dt><b>0.595</b></dt> 
<dd>Apply -4.5dB gain (default)</dd> 
<dt><b>0.500</b></dt> 
<dd>Apply -6.0dB gain</dd> 
<dt><b>0.000</b></dt> 
<dd>Silence Center Channel</dd>
</dl> 
<dl> 
<dt><b>-loro_surmixlev</b> <i>level</i></dt> 
<dd>Lo/Ro Surround Mix Level. The amount of gain the decoder should apply to the surround channel(s) when downmixing to stereo in Lo/Ro mode.</dd>
</dl> <dl> 
<dt><b>0.841</b></dt> 
<dd>Apply -1.5dB gain</dd> 
<dt><b>0.707</b></dt> 
<dd>Apply -3.0dB gain</dd> 
<dt><b>0.595</b></dt> 
<dd>Apply -4.5dB gain</dd> 
<dt><b>0.500</b></dt> 
<dd>Apply -6.0dB gain (default)</dd> 
<dt><b>0.000</b></dt> 
<dd>Silence Surround Channel(s)</dd>
</dl> 
<p>Extended Bitstream Information - Part 2</p>
<dl> 
<dt><b>-dsurex_mode</b> <i>mode</i></dt> 
<dd>Dolby Surround EX Mode. Indicates whether the stream uses Dolby Surround EX (7.1 matrixed to 5.1). Using this option does <b>NOT</b> mean the encoder will actually apply Dolby Surround EX processing.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>notindicated</b></dt> 
<dd>Not Indicated (default)</dd> 
<dt><b>1</b></dt> 
 
<dt><b>on</b></dt> 
<dd>Dolby Surround EX Off</dd> 
<dt><b>2</b></dt> 
 
<dt><b>off</b></dt> 
<dd>Dolby Surround EX On</dd>
</dl> 
<dl> 
<dt><b>-dheadphone_mode</b> <i>mode</i></dt> 
<dd>Dolby Headphone Mode. Indicates whether the stream uses Dolby Headphone encoding (multi-channel matrixed to 2.0 for use with headphones). Using this option does <b>NOT</b> mean the encoder will actually apply Dolby Headphone processing.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>notindicated</b></dt> 
<dd>Not Indicated (default)</dd> 
<dt><b>1</b></dt> 
 
<dt><b>on</b></dt> 
<dd>Dolby Headphone Off</dd> 
<dt><b>2</b></dt> 
 
<dt><b>off</b></dt> 
<dd>Dolby Headphone On</dd>
</dl> 
<dl> 
<dt><b>-ad_conv_type</b> <i>type</i></dt> 
<dd>A/D Converter Type. Indicates whether the audio has passed through HDCD A/D conversion.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
 
<dt><b>standard</b></dt> 
<dd>Standard A/D Converter (default)</dd> 
<dt><b>1</b></dt> 
 
<dt><b>hdcd</b></dt> 
<dd>HDCD A/D Converter</dd>
</dl> 
<p><i>Other AC-3 Encoding Options</i></p>
<dl> 
<dt><b>-stereo_rematrixing</b> <i>boolean</i></dt> 
<dd>Stereo Rematrixing. Enables/Disables use of rematrixing for stereo input. This is an optional AC-3 feature that increases quality by selectively encoding the left/right channels as mid/side. This option is enabled by default, and it is highly recommended that it be left as enabled except for testing purposes.</dd> 
<dt><b>cutoff</b> <i>frequency</i></dt> 
<dd>Set lowpass cutoff frequency. If unspecified, the encoder selects a default determined by various other encoding parameters.</dd>
</dl>
<p><i>Floating-Point-Only AC-3 Encoding Options</i></p>
<p>These options are only valid for the floating-point encoder and do not exist for the fixed-point encoder due to the corresponding features not being implemented in fixed-point.</p>
<dl> 
<dt><b>-channel_coupling</b> <i>boolean</i></dt> 
<dd>Enables/Disables use of channel coupling, which is an optional AC-3 feature that increases quality by combining high frequency information from multiple channels into a single channel. The per-channel high frequency information is sent with less accuracy in both the frequency and time domains. This allows more bits to be used for lower frequencies while preserving enough information to reconstruct the high frequencies. This option is enabled by default for the floating-point encoder and should generally be left as enabled except for testing purposes or to increase encoding speed.</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
 
<dt><b>auto</b></dt> 
<dd>Selected by Encoder (default)</dd> 
<dt><b>0</b></dt> 
 
<dt><b>off</b></dt> 
<dd>Disable Channel Coupling</dd> 
<dt><b>1</b></dt> 
 
<dt><b>on</b></dt> 
<dd>Enable Channel Coupling</dd>
</dl> 
<dl> 
<dt><b>-cpl_start_band</b> <i>number</i></dt> 
<dd>Coupling Start Band. Sets the channel coupling start band, from 1 to 15. If a value higher than the bandwidth is used, it will be reduced to 1 less than the coupling end band. If <i>auto</i> is used, the start band will be determined by the encoder based on the bit rate, sample rate, and channel layout. This option has no effect if channel coupling is disabled.</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
 
<dt><b>auto</b></dt> 
<dd>Selected by Encoder (default)</dd>
</dl>  <h3>flac</h3>
<p>FLAC (Free Lossless Audio Codec) Encoder</p>
<p><i>Options</i></p>
<p>The following options are supported by FFmpeg's flac encoder.</p>
<dl> 
<dt><b>compression_level</b></dt> 
<dd>Sets the compression level, which chooses defaults for many other options if they are not set explicitly. Valid values are from 0 to 12, 5 is the default.</dd> 
<dt><b>frame_size</b></dt> 
<dd>Sets the size of the frames in samples per channel.</dd> 
<dt><b>lpc_coeff_precision</b></dt> 
<dd>Sets the LPC coefficient precision, valid values are from 1 to 15, 15 is the default.</dd> 
<dt><b>lpc_type</b></dt> 
<dd>Sets the first stage LPC algorithm</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>LPC is not used</dd> 
<dt><b>fixed</b></dt> 
<dd>fixed LPC coefficients</dd> 
<dt><b>levinson</b></dt> 
 
<dt><b>cholesky</b></dt> 

</dl> 
<dl> 
<dt><b>lpc_passes</b></dt> 
<dd>Number of passes to use for Cholesky factorization during LPC analysis</dd> 
<dt><b>min_partition_order</b></dt> 
<dd>The minimum partition order</dd> 
<dt><b>max_partition_order</b></dt> 
<dd>The maximum partition order</dd> 
<dt><b>prediction_order_method</b></dt> 

</dl> <dl> 
<dt><b>estimation</b></dt> 
 
<dt><b>2level</b></dt> 
 
<dt><b>4level</b></dt> 
 
<dt><b>8level</b></dt> 
 
<dt><b>search</b></dt> 
<dd>Bruteforce search</dd> 
<dt><b>log</b></dt> 

</dl> 
<dl> 
<dt><b>ch_mode</b></dt> 
<dd>Channel mode</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>The mode is chosen automatically for each frame</dd> 
<dt><b>indep</b></dt> 
<dd>Channels are independently coded</dd> 
<dt><b>left_side</b></dt> 
 
<dt><b>right_side</b></dt> 
 
<dt><b>mid_side</b></dt> 

</dl> 
<dl> 
<dt><b>exact_rice_parameters</b></dt> 
<dd>Chooses if rice parameters are calculated exactly or approximately. if set to 1 then they are chosen exactly, which slows the code down slightly and improves compression slightly.</dd> 
<dt><b>multi_dim_quant</b></dt> 
<dd>Multi Dimensional Quantization. If set to 1 then a 2nd stage LPC algorithm is applied after the first stage to finetune the coefficients. This is quite slow and slightly improves compression.</dd>
</dl> <h3>opus</h3>
<p>Opus encoder.</p>
<p>This is a native FFmpeg encoder for the Opus format. Currently, it's in development and only implements the CELT part of the codec. Its quality is usually worse and at best is equal to the libopus encoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set bit rate in bits/s. If unspecified it uses the number of channels and the layout to make a good guess.</dd> 
<dt><b>opus_delay</b></dt> 
<dd>Sets the maximum delay in milliseconds. Lower delays than 20ms will very quickly decrease quality.</dd>
</dl> <h3>libfdk_aac</h3>
<p>libfdk-aac AAC (Advanced Audio Coding) encoder wrapper.</p>
<p>The libfdk-aac library is based on the Fraunhofer FDK AAC code from the Android project.</p>
<p>Requires the presence of the libfdk-aac headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libfdk-aac&quot;. The library is also incompatible with GPL, so if you allow the use of GPL, you should configure with &quot;--enable-gpl --enable-nonfree --enable-libfdk-aac&quot;.</p>
<p>This encoder has support for the AAC-HE profiles.</p>
<p>VBR encoding, enabled through the <b>vbr</b> or <b>flags</b> <b>+qscale</b> options, is experimental and only works with some combinations of parameters.</p>
<p>Support for encoding 7.1 audio is only available with libfdk-aac 0.1.3 or higher.</p>
<p>For more information see the fdk-aac project at &lt;<b>http://sourceforge.net/p/opencore-amr/fdk-aac/</b>&gt;.</p>
<p><i>Options</i></p>
<p>The following options are mapped on the shared FFmpeg codec options.</p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set bit rate in bits/s. If the bitrate is not explicitly specified, it is automatically set to a suitable value depending on the selected profile. <p>In case VBR mode is enabled the option is ignored.</p> </dd> 
<dt><b>ar</b></dt> 
<dd>Set audio sampling rate (in Hz).</dd> 
<dt><b>channels</b></dt> 
<dd>Set the number of audio channels.</dd> 
<dt><b>flags +qscale</b></dt> 
<dd>Enable fixed quality, VBR (Variable Bit Rate) mode. Note that VBR is implicitly enabled when the <b>vbr</b> value is positive.</dd> 
<dt><b>cutoff</b></dt> 
<dd>Set cutoff frequency. If not specified (or explicitly set to 0) it will use a value automatically computed by the library. Default value is 0.</dd> 
<dt><b>profile</b></dt> 
<dd>Set audio profile. <p>The following profiles are recognized:</p> </dd>
</dl> <dl> 
<dt><b>aac_low</b></dt> 
<dd>Low Complexity AAC (LC)</dd> 
<dt><b>aac_he</b></dt> 
<dd>High Efficiency AAC (HE-AAC)</dd> 
<dt><b>aac_he_v2</b></dt> 
<dd>High Efficiency AAC version 2 (HE-AACv2)</dd> 
<dt><b>aac_ld</b></dt> 
<dd>Low Delay AAC (LD)</dd> 
<dt><b>aac_eld</b></dt> 
<dd>Enhanced Low Delay AAC (ELD)</dd>
</dl> <p>If not specified it is set to <b>aac_low</b>.</p> <p>The following are private options of the libfdk_aac encoder.</p>
<dl> 
<dt><b>afterburner</b></dt> 
<dd>Enable afterburner feature if set to 1, disabled if set to 0. This improves the quality but also the required processing power. <p>Default value is 1.</p> </dd> 
<dt><b>eld_sbr</b></dt> 
<dd>Enable SBR (Spectral Band Replication) for ELD if set to 1, disabled if set to 0. <p>Default value is 0.</p> </dd> 
<dt><b>eld_v2</b></dt> 
<dd>Enable ELDv2 (LD-MPS extension for ELD stereo signals) for ELDv2 if set to 1, disabled if set to 0. <p>Note that option is available when fdk-aac version (AACENCODER_LIB_VL0.AACENCODER_LIB_VL1.AACENCODER_LIB_VL2) &gt; (4.0.0).</p> <p>Default value is 0.</p> </dd> 
<dt><b>signaling</b></dt> 
<dd>Set SBR/PS signaling style. <p>It can assume one of the following values:</p> </dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>choose signaling implicitly (explicit hierarchical by default, implicit if global header is disabled)</dd> 
<dt><b>implicit</b></dt> 
<dd>implicit backwards compatible signaling</dd> 
<dt><b>explicit_sbr</b></dt> 
<dd>explicit SBR, implicit PS signaling</dd> 
<dt><b>explicit_hierarchical</b></dt> 
<dd>explicit hierarchical signaling</dd>
</dl> <p>Default value is <b>default</b>.</p> <dl> 
<dt><b>latm</b></dt> 
<dd>Output LATM/LOAS encapsulated data if set to 1, disabled if set to 0. <p>Default value is 0.</p> </dd> 
<dt><b>header_period</b></dt> 
<dd>Set StreamMuxConfig and PCE repetition period (in frames) for sending in-band configuration buffers within LATM/LOAS transport layer. <p>Must be a 16-bits non-negative integer.</p> <p>Default value is 0.</p> </dd> 
<dt><b>vbr</b></dt> 
<dd>Set VBR mode, from 1 to 5. 1 is lowest quality (though still pretty good) and 5 is highest quality. A value of 0 will disable VBR, and CBR (Constant Bit Rate) is enabled. <p>Currently only the <b>aac_low</b> profile supports VBR encoding.</p> <p>VBR modes 1-5 correspond to roughly the following average bit rates:</p> </dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>32 kbps/channel</dd> 
<dt><b>2</b></dt> 
<dd>40 kbps/channel</dd> 
<dt><b>3</b></dt> 
<dd>48-56 kbps/channel</dd> 
<dt><b>4</b></dt> 
<dd>64 kbps/channel</dd> 
<dt><b>5</b></dt> 
<dd>about 80-96 kbps/channel</dd>
</dl> <p>Default value is 0.</p> <dl> 
<dt><b>frame_length</b></dt> 
<dd>Set the audio frame length in samples. Default value is the internal default of the library. Refer to the library's documentation for information about supported values.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Use <b>ffmpeg</b> to convert an audio file to VBR AAC in an M4A (MP4) container:  <pre>        ffmpeg -i input.wav -codec:a libfdk_aac -vbr 3 output.m4a
    </pre> </li> <li>Use <b>ffmpeg</b> to convert an audio file to CBR 64k kbps AAC, using the High-Efficiency AAC profile:  <pre>        ffmpeg -i input.wav -c:a libfdk_aac -profile:a aac_he -b:a 64k output.m4a
    </pre> </li>
</ul> <h3>liblc3</h3>
<p>liblc3 LC3 (Low Complexity Communication Codec) encoder wrapper.</p>
<p>Requires the presence of the liblc3 headers and library during configuration. You need to explicitly configure the build with &quot;--enable-liblc3&quot;.</p>
<p>This encoder has support for the Bluetooth SIG LC3 codec for the LE Audio protocol, and the following features of LC3plus:</p>
<ul> <li>Frame duration of 2.5 and 5ms.</li> <li>High-Resolution mode, 48 KHz, and 96 kHz sampling rates.</li>
</ul>
<p>For more information see the liblc3 project at &lt;<b>https://github.com/google/liblc3</b>&gt;.</p>
<p><i>Options</i></p>
<p>The following options are mapped on the shared FFmpeg codec options.</p>
<dl> 
<dt><b>b</b> <i>bitrate</i></dt> 
<dd>Set the bit rate in bits/s. This will determine the fixed size of the encoded frames, for a selected frame duration.</dd> 
<dt><b>ar</b> <i>frequency</i></dt> 
<dd>Set the audio sampling rate (in Hz).</dd> 
<dt><b>channels</b></dt> 
<dd>Set the number of audio channels.</dd> 
<dt><b>frame_duration</b></dt> 
<dd>Set the audio frame duration in milliseconds. Default value is 10ms. Allowed frame durations are 2.5ms, 5ms, 7.5ms and 10ms. LC3 (Bluetooth LE Audio), allows 7.5ms and 10ms; and LC3plus 2.5ms, 5ms and 10ms. <p>The 10ms frame duration is available in LC3 and LC3 plus standard. In this mode, the produced bitstream can be referenced either as LC3 or LC3plus.</p> </dd> 
<dt><b>high_resolution</b> <i>boolean</i></dt> 
<dd>Enable the high-resolution mode if set to 1. The high-resolution mode is available with all LC3plus frame durations and for a sampling rate of 48 KHz, and 96 KHz. <p>The encoder automatically turns off this mode at lower sampling rates and activates it at 96 KHz.</p> <p>This mode should be preferred at high bitrates. In this mode, the audio bandwidth is always up to the Nyquist frequency, compared to LC3 at 48 KHz, which limits the bandwidth to 20 KHz.</p> </dd>
</dl> <h3>libmp3lame</h3>
<p>LAME (Lame Ain't an MP3 Encoder) MP3 encoder wrapper.</p>
<p>Requires the presence of the libmp3lame headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libmp3lame&quot;.</p>
<p>See <b>libshine</b> for a fixed-point MP3 encoder, although with a lower quality.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libmp3lame wrapper. The <b>lame</b>-equivalent of the options are listed in parentheses.</p>
<dl> 
<dt><b>b (</b><i>-b</i><b>)</b></dt> 
<dd>Set bitrate expressed in bits/s for CBR or ABR. LAME &quot;bitrate&quot; is expressed in kilobits/s.</dd> 
<dt><b>q (</b><i>-V</i><b>)</b></dt> 
<dd>Set constant quality setting for VBR. This option is valid only using the <b>ffmpeg</b> command-line tool. For library interface users, use <b>global_quality</b>.</dd> 
<dt><b>compression_level (</b><i>-q</i><b>)</b></dt> 
<dd>Set algorithm quality. Valid arguments are integers in the 0-9 range, with 0 meaning highest quality but slowest, and 9 meaning fastest while producing the worst quality.</dd> 
<dt><b>cutoff (</b><i>--lowpass</i><b>)</b></dt> 
<dd>Set lowpass cutoff frequency. If unspecified, the encoder dynamically adjusts the cutoff.</dd> 
<dt><b>reservoir</b></dt> 
<dd>Enable use of bit reservoir when set to 1. Default value is 1. LAME has this enabled by default, but can be overridden by use <b>--nores</b> option.</dd> 
<dt><b>joint_stereo (</b><i>-m j</i><b>)</b></dt> 
<dd>Enable the encoder to use (on a frame by frame basis) either L/R stereo or mid/side stereo. Default value is 1.</dd> 
<dt><b>abr (</b><i>--abr</i><b>)</b></dt> 
<dd>Enable the encoder to use ABR when set to 1. The <b>lame</b> <b>--abr</b> sets the target bitrate, while this options only tells FFmpeg to use ABR still relies on <b>b</b> to set bitrate.</dd> 
<dt><b>copyright (</b><i>-c</i><b>)</b></dt> 
<dd>Set MPEG audio copyright flag when set to 1. The default value is 0 (disabled).</dd> 
<dt><b>original (</b><i>-o</i><b>)</b></dt> 
<dd>Set MPEG audio original flag when set to 1. The default value is 1 (enabled).</dd>
</dl> <h3>libopencore-amrnb</h3>
<p>OpenCORE Adaptive Multi-Rate Narrowband encoder.</p>
<p>Requires the presence of the libopencore-amrnb headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libopencore-amrnb --enable-version3&quot;.</p>
<p>This is a mono-only encoder. Officially it only supports 8000Hz sample rate, but you can override it by setting <b>strict</b> to <b>unofficial</b> or lower.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set bitrate in bits per second. Only the following bitrates are supported, otherwise libavcodec will round to the nearest valid bitrate.</dd>
</dl> <dl> 
<dt><b>4750</b></dt> 
 
<dt><b>5150</b></dt> 
 
<dt><b>5900</b></dt> 
 
<dt><b>6700</b></dt> 
 
<dt><b>7400</b></dt> 
 
<dt><b>7950</b></dt> 
 
<dt><b>10200</b></dt> 
 
<dt><b>12200</b></dt> 

</dl> 
<dl> 
<dt><b>dtx</b></dt> 
<dd>Allow discontinuous transmission (generate comfort noise) when set to 1. The default value is 0 (disabled).</dd>
</dl> <h3>libopus</h3>
<p>libopus Opus Interactive Audio Codec encoder wrapper.</p>
<p>Requires the presence of the libopus headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libopus&quot;.</p>
<p><i>Option Mapping</i></p>
<p>Most libopus options are modelled after the <b>opusenc</b> utility from opus-tools. The following is an option mapping chart describing options supported by the libopus wrapper, and their <b>opusenc</b>-equivalent in parentheses.</p>
<dl> 
<dt><b>b (</b><i>bitrate</i><b>)</b></dt> 
<dd>Set the bit rate in bits/s. FFmpeg's <b>b</b> option is expressed in bits/s, while <b>opusenc</b>'s <b>bitrate</b> in kilobits/s.</dd> 
<dt><b>vbr (</b><i>vbr</i><b>,</b> <i>hard-cbr</i><b>, and</b> <i>cvbr</i><b>)</b></dt> 
<dd>Set VBR mode. The FFmpeg <b>vbr</b> option has the following valid arguments, with the <b>opusenc</b> equivalent options in parentheses:</dd>
</dl> <dl> 
<dt><b>off (</b><i>hard-cbr</i><b>)</b></dt> 
<dd>Use constant bit rate encoding.</dd> 
<dt><b>on (</b><i>vbr</i><b>)</b></dt> 
<dd>Use variable bit rate encoding (the default).</dd> 
<dt><b>constrained (</b><i>cvbr</i><b>)</b></dt> 
<dd>Use constrained variable bit rate encoding.</dd>
</dl> 
<dl> 
<dt><b>compression_level (</b><i>comp</i><b>)</b></dt> 
<dd>Set encoding algorithm complexity. Valid options are integers in the 0-10 range. 0 gives the fastest encodes but lower quality, while 10 gives the highest quality but slowest encoding. The default is 10.</dd> 
<dt><b>frame_duration (</b><i>framesize</i><b>)</b></dt> 
<dd>Set maximum frame size, or duration of a frame in milliseconds. The argument must be exactly the following: 2.5, 5, 10, 20, 40, 60. Smaller frame sizes achieve lower latency but less quality at a given bitrate. Sizes greater than 20ms are only interesting at fairly low bitrates. The default is 20ms.</dd> 
<dt><b>packet_loss (</b><i>expect-loss</i><b>)</b></dt> 
<dd>Set expected packet loss percentage. The default is 0.</dd> 
<dt><b>fec (</b><i>n/a</i><b>)</b></dt> 
<dd>Enable inband forward error correction. <b>packet_loss</b> must be non-zero to take advantage - frequency of FEC 'side-data' is proportional to expected packet loss. Default is disabled.</dd> 
<dt><b>application (N.A.)</b></dt> 
<dd>Set intended application type. Valid options are listed below:</dd>
</dl> <dl> 
<dt><b>voip</b></dt> 
<dd>Favor improved speech intelligibility.</dd> 
<dt><b>audio</b></dt> 
<dd>Favor faithfulness to the input (the default).</dd> 
<dt><b>lowdelay</b></dt> 
<dd>Restrict to only the lowest delay modes by disabling voice-optimized modes.</dd>
</dl> 
<dl> 
<dt><b>cutoff (N.A.)</b></dt> 
<dd>Set cutoff bandwidth in Hz. The argument must be exactly one of the following: 4000, 6000, 8000, 12000, or 20000, corresponding to narrowband, mediumband, wideband, super wideband, and fullband respectively. The default is 0 (cutoff disabled). Note that libopus forces a wideband cutoff for bitrates &lt; 15 kbps, unless CELT-only (<b>application</b> set to <b>lowdelay</b>) mode is used.</dd> 
<dt><b>mapping_family (</b><i>mapping_family</i><b>)</b></dt> 
<dd>Set channel mapping family to be used by the encoder. The default value of -1 uses mapping family 0 for mono and stereo inputs, and mapping family 1 otherwise. The default also disables the surround masking and LFE bandwidth optimizations in libopus, and requires that the input contains 8 channels or fewer. <p>Other values include 0 for mono and stereo, 1 for surround sound with masking and LFE bandwidth optimizations, and 255 for independent streams with an unspecified channel layout.</p> </dd> 
<dt><b>apply_phase_inv (N.A.) (requires libopus &gt;= 1.2)</b></dt> 
<dd>If set to 0, disables the use of phase inversion for intensity stereo, improving the quality of mono downmixes, but slightly reducing normal stereo quality. The default is 1 (phase inversion enabled).</dd>
</dl> <h3>libshine</h3>
<p>Shine Fixed-Point MP3 encoder wrapper.</p>
<p>Shine is a fixed-point MP3 encoder. It has a far better performance on platforms without an FPU, e.g. armel CPUs, and some phones and tablets. However, as it is more targeted on performance than quality, it is not on par with LAME and other production-grade encoders quality-wise. Also, according to the project's homepage, this encoder may not be free of bugs as the code was written a long time ago and the project was dead for at least 5 years.</p>
<p>This encoder only supports stereo and mono input. This is also CBR-only.</p>
<p>The original project (last updated in early 2007) is at &lt;<b>http://sourceforge.net/projects/libshine-fxp/</b>&gt;. We only support the updated fork by the Savonet/Liquidsoap project at &lt;<b>https://github.com/savonet/shine</b>&gt;.</p>
<p>Requires the presence of the libshine headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libshine&quot;.</p>
<p>See also <b>libmp3lame</b>.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libshine wrapper. The <b>shineenc</b>-equivalent of the options are listed in parentheses.</p>
<dl> 
<dt><b>b (</b><i>-b</i><b>)</b></dt> 
<dd>Set bitrate expressed in bits/s for CBR. <b>shineenc</b> <b>-b</b> option is expressed in kilobits/s.</dd>
</dl> <h3>libtwolame</h3>
<p>TwoLAME MP2 encoder wrapper.</p>
<p>Requires the presence of the libtwolame headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libtwolame&quot;.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libtwolame wrapper. The <b>twolame</b>-equivalent options follow the FFmpeg ones and are in parentheses.</p>
<dl> 
<dt><b>b (</b><i>-b</i><b>)</b></dt> 
<dd>Set bitrate expressed in bits/s for CBR. <b>twolame</b> <b>b</b> option is expressed in kilobits/s. Default value is 128k.</dd> 
<dt><b>q (</b><i>-V</i><b>)</b></dt> 
<dd>Set quality for experimental VBR support. Maximum value range is from -50 to 50, useful range is from -10 to 10. The higher the value, the better the quality. This option is valid only using the <b>ffmpeg</b> command-line tool. For library interface users, use <b>global_quality</b>.</dd> 
<dt><b>mode (</b><i>--mode</i><b>)</b></dt> 
<dd>Set the mode of the resulting audio. Possible values:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Choose mode automatically based on the input. This is the default.</dd> 
<dt><b>stereo</b></dt> 
<dd>Stereo</dd> 
<dt><b>joint_stereo</b></dt> 
<dd>Joint stereo</dd> 
<dt><b>dual_channel</b></dt> 
<dd>Dual channel</dd> 
<dt><b>mono</b></dt> 
<dd>Mono</dd>
</dl> 
<dl> 
<dt><b>psymodel (</b><i>--psyc-mode</i><b>)</b></dt> 
<dd>Set psychoacoustic model to use in encoding. The argument must be an integer between -1 and 4, inclusive. The higher the value, the better the quality. The default value is 3.</dd> 
<dt><b>energy_levels (</b><i>--energy</i><b>)</b></dt> 
<dd>Enable energy levels extensions when set to 1. The default value is 0 (disabled).</dd> 
<dt><b>error_protection (</b><i>--protect</i><b>)</b></dt> 
<dd>Enable CRC error protection when set to 1. The default value is 0 (disabled).</dd> 
<dt><b>copyright (</b><i>--copyright</i><b>)</b></dt> 
<dd>Set MPEG audio copyright flag when set to 1. The default value is 0 (disabled).</dd> 
<dt><b>original (</b><i>--original</i><b>)</b></dt> 
<dd>Set MPEG audio original flag when set to 1. The default value is 0 (disabled).</dd>
</dl> <h3>libvo-amrwbenc</h3>
<p>VisualOn Adaptive Multi-Rate Wideband encoder.</p>
<p>Requires the presence of the libvo-amrwbenc headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libvo-amrwbenc --enable-version3&quot;.</p>
<p>This is a mono-only encoder. Officially it only supports 16000Hz sample rate, but you can override it by setting <b>strict</b> to <b>unofficial</b> or lower.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set bitrate in bits/s. Only the following bitrates are supported, otherwise libavcodec will round to the nearest valid bitrate.</dd>
</dl> <dl> 
<dt><b>6600</b></dt> 
 
<dt><b>8850</b></dt> 
 
<dt><b>12650</b></dt> 
 
<dt><b>14250</b></dt> 
 
<dt><b>15850</b></dt> 
 
<dt><b>18250</b></dt> 
 
<dt><b>19850</b></dt> 
 
<dt><b>23050</b></dt> 
 
<dt><b>23850</b></dt> 

</dl> 
<dl> 
<dt><b>dtx</b></dt> 
<dd>Allow discontinuous transmission (generate comfort noise) when set to 1. The default value is 0 (disabled).</dd>
</dl> <h3>libvorbis</h3>
<p>libvorbis encoder wrapper.</p>
<p>Requires the presence of the libvorbisenc headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libvorbis&quot;.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libvorbis wrapper. The <b>oggenc</b>-equivalent of the options are listed in parentheses.</p>
<p>To get a more accurate and extensive documentation of the libvorbis options, consult the libvorbisenc's and <b>oggenc</b>'s documentations. See &lt;<b>http://xiph.org/vorbis/</b>&gt;, &lt;<b>http://wiki.xiph.org/Vorbis-tools</b>&gt;, and <b><a href="/docs/linux/man/1-oggenc/">oggenc</a></b>(1).</p>
<dl> 
<dt><b>b (</b><i>-b</i><b>)</b></dt> 
<dd>Set bitrate expressed in bits/s for ABR. <b>oggenc</b> <b>-b</b> is expressed in kilobits/s.</dd> 
<dt><b>q (</b><i>-q</i><b>)</b></dt> 
<dd>Set constant quality setting for VBR. The value should be a float number in the range of -1.0 to 10.0. The higher the value, the better the quality. The default value is <b>3.0</b>. <p>This option is valid only using the <b>ffmpeg</b> command-line tool. For library interface users, use <b>global_quality</b>.</p> </dd> 
<dt><b>cutoff (</b><i>--advanced-encode-option lowpass_frequency=N</i><b>)</b></dt> 
<dd>Set cutoff bandwidth in Hz, a value of 0 disables cutoff. <b>oggenc</b>'s related option is expressed in kHz. The default value is <b>0</b> (cutoff disabled).</dd> 
<dt><b>minrate (</b><i>-m</i><b>)</b></dt> 
<dd>Set minimum bitrate expressed in bits/s. <b>oggenc</b> <b>-m</b> is expressed in kilobits/s.</dd> 
<dt><b>maxrate (</b><i>-M</i><b>)</b></dt> 
<dd>Set maximum bitrate expressed in bits/s. <b>oggenc</b> <b>-M</b> is expressed in kilobits/s. This only has effect on ABR mode.</dd> 
<dt><b>iblock (</b><i>--advanced-encode-option impulse_noisetune=N</i><b>)</b></dt> 
<dd>Set noise floor bias for impulse blocks. The value is a float number from -15.0 to 0.0. A negative bias instructs the encoder to pay special attention to the crispness of transients in the encoded audio. The tradeoff for better transient response is a higher bitrate.</dd>
</dl> <h3>mjpeg</h3>
<p>Motion JPEG encoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>huffman</b></dt> 
<dd>Set the huffman encoding strategy. Possible values:</dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Use the default huffman tables. This is the default strategy.</dd> 
<dt><b>optimal</b></dt> 
<dd>Compute and use optimal huffman tables.</dd>
</dl>  <h3>wavpack</h3>
<p>WavPack lossless audio encoder.</p>
<p><i>Options</i></p>
<p>The equivalent options for <b>wavpack</b> command line utility are listed in parentheses.</p>
<p>Shared options</p>
<p>The following shared options are effective for this encoder. Only special notes about this particular encoder will be documented here. For the general meaning of the options, see <b>the Codec Options chapter</b>.</p>
<dl> 
<dt><b>frame_size (</b><i>--blocksize</i><b>)</b></dt> 
<dd>For this encoder, the range for this option is between 128 and 131072. Default is automatically decided based on sample rate and number of channel. <p>For the complete formula of calculating default, see <i>libavcodec/wavpackenc.c</i>.</p> </dd> 
<dt><b>compression_level (</b><i>-f</i><b>,</b> <i>-h</i><b>,</b> <i>-hh</i><b>, and</b> <i>-x</i><b>)</b></dt> 

</dl>
<p>Private options</p>
<dl> 
<dt><b>joint_stereo (</b><i>-j</i><b>)</b></dt> 
<dd>Set whether to enable joint stereo. Valid values are:</dd>
</dl> <dl> 
<dt><b>on (</b><i>1</i><b>)</b></dt> 
<dd>Force mid/side audio encoding.</dd> 
<dt><b>off (</b><i>0</i><b>)</b></dt> 
<dd>Force left/right audio encoding.</dd> 
<dt><b>auto</b></dt> 
<dd>Let the encoder decide automatically.</dd>
</dl> 
<dl> 
<dt><b>optimize_mono</b></dt> 
<dd>Set whether to enable optimization for mono. This option is only effective for non-mono streams. Available values:</dd>
</dl> <dl> 
<dt><b>on</b></dt> 
<dd>enabled</dd> 
<dt><b>off</b></dt> 
<dd>disabled</dd>
</dl>  <h2>VIDEO ENCODERS</h2>
<p>A description of some of the currently available video encoders follows.</p> <h3>a64_multi, a64_multi5</h3>
<p>A64 / Commodore 64 multicolor charset encoder. &quot;a64_multi5&quot; is extended with 5th color (colram).</p> <h3>Cinepak</h3>
<p>Cinepak aka CVID encoder. Compatible with Windows 3.1 and vintage MacOS.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>g</b> <i>integer</i></dt> 
<dd>Keyframe interval. A keyframe is inserted at least every &quot;-g&quot; frames, sometimes sooner.</dd> 
<dt><b>q:v</b> <i>integer</i></dt> 
<dd>Quality factor. Lower is better. Higher gives lower bitrate. The following table lists bitrates when encoding akiyo_cif.y4m for various values of &quot;-q:v&quot; with &quot;-g 100&quot;:</dd>
</dl> <dl> 
<dt><b>&quot;-q:v 1&quot;</b><b> 1918 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 2&quot;</b><b> 1735 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 4&quot;</b><b> 1500 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 10&quot;</b><b> 1041 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 20&quot;</b><b> 826 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 40&quot;</b><b> 553 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 100&quot;</b><b> 394 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 200&quot;</b><b> 312 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 400&quot;</b><b> 266 kb/s</b></dt> 
 
<dt><b>&quot;-q:v 1000&quot;</b><b> 237 kb/s</b></dt> 

</dl> 
<dl> 
<dt><b>max_extra_cb_iterations</b> <i>integer</i></dt> 
<dd>Max extra codebook recalculation passes, more is better and slower.</dd> 
<dt><b>skip_empty_cb</b> <i>boolean</i></dt> 
<dd>Avoid wasting bytes, ignore vintage MacOS decoder.</dd> 
<dt><b>max_strips</b> <i>integer</i></dt> 
 
<dt><b>min_strips</b> <i>integer</i></dt> 
<dd>The minimum and maximum number of strips to use. Wider range sometimes improves quality. More strips is generally better quality but costs more bits. Fewer strips tend to yield more keyframes. Vintage compatible is 1..3.</dd> 
<dt><b>strip_number_adaptivity</b> <i>integer</i></dt> 
<dd>How much number of strips is allowed to change between frames. Higher is better but slower.</dd>
</dl> <h3>ffv1</h3>
<p>FFv1 Encoder</p>
<p><i>Options</i></p>
<p>The following options are supported by FFmpeg's FFv1 encoder.</p>
<dl> 
<dt><b>context</b></dt> 
<dd>Sets the context size, 0 (default) is small, 1 is big.</dd> 
<dt><b>coder</b></dt> 
<dd>Set the coder,</dd>
</dl> <dl> 
<dt><b>rice</b></dt> 
<dd>Golomb rice coder</dd> 
<dt><b>range_def</b></dt> 
<dd>Range coder with default table</dd> 
<dt><b>range_tab</b></dt> 
<dd>Range coder with custom table</dd>
</dl> 
<dl> 
<dt><b>slicecrc</b></dt> 
<dd>-1 (default, automatic), 1 use crc with zero initial and final state, 2 use crc with non zero initial and final state</dd> 
<dt><b>qtable</b></dt> 

</dl> <dl> 
<dt><b>default</b></dt> 
<dd>default, automatic</dd> 
<dt><b>8bit</b></dt> 
<dd>use 8bit default</dd> 
<dt><b>greater8bit</b></dt> 
<dd>use &gt;8bit default</dd>
</dl> 
<dl> 
<dt><b>remap_optimizer</b></dt> 
<dd>0 - 5, default 3, how much effort the encoder puts into optimizing the remap table.</dd>
</dl> <h3>GIF</h3>
<p>GIF image/animation encoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>gifflags</b> <i>integer</i></dt> 
<dd>Sets the flags used for GIF encoding.</dd>
</dl> <dl> 
<dt><b>offsetting</b></dt> 
<dd>Enables picture offsetting. <p>Default is enabled.</p> </dd> 
<dt><b>transdiff</b></dt> 
<dd>Enables transparency detection between frames. <p>Default is enabled.</p> </dd>
</dl> 
<dl> 
<dt><b>gifimage</b> <i>integer</i></dt> 
<dd>Enables encoding one full GIF image per frame, rather than an animated GIF. <p>Default value is <b>0</b>.</p> </dd> 
<dt><b>global_palette</b> <i>integer</i></dt> 
<dd>Writes a palette to the global GIF header where feasible. <p>If disabled, every frame will always have a palette written, even if there is a global palette supplied.</p> <p>Default value is <b>1</b>.</p> </dd>
</dl> <h3>Hap</h3>
<p>Vidvox Hap video encoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>format</b> <i>integer</i></dt> 
<dd>Specifies the Hap format to encode.</dd>
</dl> <dl> 
<dt><b>hap</b></dt> 
 
<dt><b>hap_alpha</b></dt> 
 
<dt><b>hap_q</b></dt> 

</dl> <p>Default value is <b>hap</b>.</p> <dl> 
<dt><b>chunks</b> <i>integer</i></dt> 
<dd>Specifies the number of chunks to split frames into, between 1 and 64. This permits multithreaded decoding of large frames, potentially at the cost of data-rate. The encoder may modify this value to divide frames evenly. <p>Default value is <i>1</i>.</p> </dd> 
<dt><b>compressor</b> <i>integer</i></dt> 
<dd>Specifies the second-stage compressor to use. If set to <b>none</b>, <b>chunks</b> will be limited to 1, as chunked uncompressed frames offer no benefit.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
 
<dt><b>snappy</b></dt> 

</dl> <p>Default value is <b>snappy</b>.</p> <h3>jpeg2000</h3>
<p>The native jpeg 2000 encoder is lossy by default, the &quot;-q:v&quot; option can be used to set the encoding quality. Lossless encoding can be selected with &quot;-pred 1&quot;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>format</b> <i>integer</i></dt> 
<dd>Can be set to either &quot;j2k&quot; or &quot;jp2&quot; (the default) that makes it possible to store non-rgb pix_fmts.</dd> 
<dt><b>tile_width</b> <i>integer</i></dt> 
<dd>Sets tile width. Range is 1 to 1073741824. Default is 256.</dd> 
<dt><b>tile_height</b> <i>integer</i></dt> 
<dd>Sets tile height. Range is 1 to 1073741824. Default is 256.</dd> 
<dt><b>pred</b> <i>integer</i></dt> 
<dd>Allows setting the discrete wavelet transform (DWT) type</dd>
</dl> <dl> 
<dt><b>dwt97int (Lossy)</b></dt> 
 
<dt><b>dwt53 (Lossless)</b></dt> 

</dl> <p>Default is &quot;dwt97int&quot;</p> <dl> 
<dt><b>sop</b> <i>boolean</i></dt> 
<dd>Enable this to add SOP marker at the start of each packet. Disabled by default.</dd> 
<dt><b>eph</b> <i>boolean</i></dt> 
<dd>Enable this to add EPH marker at the end of each packet header. Disabled by default.</dd> 
<dt><b>prog</b> <i>integer</i></dt> 
<dd>Sets the progression order to be used by the encoder. Possible values are:</dd>
</dl> <dl> 
<dt><b>lrcp</b></dt> 
 
<dt><b>rlcp</b></dt> 
 
<dt><b>rpcl</b></dt> 
 
<dt><b>pcrl</b></dt> 
 
<dt><b>cprl</b></dt> 

</dl> <p>Set to &quot;lrcp&quot; by default.</p> <dl> 
<dt><b>layer_rates</b> <i>string</i></dt> 
<dd>By default, when this option is not used, compression is done using the quality metric. This option allows for compression using compression ratio. The compression ratio for each level could be specified. The compression ratio of a layer &quot;l&quot; species the what ratio of total file size is contained in the first &quot;l&quot; layers. <p>Example usage:</p>  <pre>        ffmpeg -i input.bmp -c:v jpeg2000 -layer_rates &quot;100,10,1&quot; output.j2k
    </pre> <p>This would compress the image to contain 3 layers, where the data contained in the first layer would be compressed by 1000 times, compressed by 100 in the first two layers, and shall contain all data while using all 3 layers.</p> </dd>
</dl> <h3>librav1e</h3>
<p>rav1e AV1 encoder wrapper.</p>
<p>Requires the presence of the rav1e headers and library during configuration. You need to explicitly configure the build with &quot;--enable-librav1e&quot;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>qmax</b></dt> 
<dd>Sets the maximum quantizer to use when using bitrate mode.</dd> 
<dt><b>qmin</b></dt> 
<dd>Sets the minimum quantizer to use when using bitrate mode.</dd> 
<dt><b>qp</b></dt> 
<dd>Uses quantizer mode to encode at the given quantizer (0-255).</dd> 
<dt><b>speed</b></dt> 
<dd>Selects the speed preset (0-10) to encode with.</dd> 
<dt><b>tiles</b></dt> 
<dd>Selects how many tiles to encode with.</dd> 
<dt><b>tile-rows</b></dt> 
<dd>Selects how many rows of tiles to encode with.</dd> 
<dt><b>tile-columns</b></dt> 
<dd>Selects how many columns of tiles to encode with.</dd> 
<dt><b>rav1e-params</b></dt> 
<dd>Set rav1e options using a list of <i>key</i>=<i>value</i> pairs separated by &quot;:&quot;. See <b>rav1e --help</b> for a list of options. <p>For example to specify librav1e encoding options with <b>-rav1e-params</b>:</p>  <pre>        ffmpeg -i input -c:v librav1e -b:v 500K -rav1e-params speed=5:low_latency=true output.mp4
    </pre> </dd>
</dl> <h3>libaom-av1</h3>
<p>libaom AV1 encoder wrapper.</p>
<p>Requires the presence of the libaom headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libaom&quot;.</p>
<p><i>Options</i></p>
<p>The wrapper supports the following standard libavcodec options:</p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set bitrate target in bits/second. By default this will use variable-bitrate mode. If <b>maxrate</b> and <b>minrate</b> are also set to the same value then it will use constant-bitrate mode, otherwise if <b>crf</b> is set as well then it will use constrained-quality mode.</dd> 
<dt><b>g keyint_min</b></dt> 
<dd>Set key frame placement. The GOP size sets the maximum distance between key frames; if zero the output stream will be intra-only. The minimum distance is ignored unless it is the same as the GOP size, in which case key frames will always appear at a fixed interval. Not set by default, so without this option the library has completely free choice about where to place key frames.</dd> 
<dt><b>qmin qmax</b></dt> 
<dd>Set minimum/maximum quantisation values. Valid range is from 0 to 63 (warning: this does not match the quantiser values actually used by AV1 - divide by four to map real quantiser values to this range). Defaults to min/max (no constraint).</dd> 
<dt><b>minrate maxrate bufsize rc_init_occupancy</b></dt> 
<dd>Set rate control buffering parameters. Not used if not set - defaults to unconstrained variable bitrate.</dd> 
<dt><b>threads</b></dt> 
<dd>Set the number of threads to use while encoding. This may require the <b>tiles</b> or <b>row-mt</b> options to also be set to actually use the specified number of threads fully. Defaults to the number of hardware threads supported by the host machine.</dd> 
<dt><b>profile</b></dt> 
<dd>Set the encoding profile. Defaults to using the profile which matches the bit depth and chroma subsampling of the input.</dd>
</dl>
<p>The wrapper also has some specific options:</p>
<dl> 
<dt><b>cpu-used</b></dt> 
<dd>Set the quality/encoding speed tradeoff. Valid range is from 0 to 8, higher numbers indicating greater speed and lower quality. The default value is 1, which will be slow and high quality.</dd> 
<dt><b>auto-alt-ref</b></dt> 
<dd>Enable use of alternate reference frames. Defaults to the internal default of the library.</dd> 
<dt><b>arnr-max-frames (</b><i>frames</i><b>)</b></dt> 
<dd>Set altref noise reduction max frame count. Default is -1.</dd> 
<dt><b>arnr-strength (</b><i>strength</i><b>)</b></dt> 
<dd>Set altref noise reduction filter strength. Range is -1 to 6. Default is -1.</dd> 
<dt><b>aq-mode (</b><i>aq-mode</i><b>)</b></dt> 
<dd>Set adaptive quantization mode. Possible values:</dd>
</dl> <dl> 
<dt><b>none (</b><i>0</i><b>)</b></dt> 
<dd>Disabled.</dd> 
<dt><b>variance (</b><i>1</i><b>)</b></dt> 
<dd>Variance-based.</dd> 
<dt><b>complexity (</b><i>2</i><b>)</b></dt> 
<dd>Complexity-based.</dd> 
<dt><b>cyclic (</b><i>3</i><b>)</b></dt> 
<dd>Cyclic refresh.</dd>
</dl> 
<dl> 
<dt><b>tune (</b><i>tune</i><b>)</b></dt> 
<dd>Set the distortion metric the encoder is tuned with. Default is &quot;psnr&quot;.</dd>
</dl> <dl> 
<dt><b>psnr (</b><i>0</i><b>)</b></dt> 
 
<dt><b>ssim (</b><i>1</i><b>)</b></dt> 

</dl> 
<dl> 
<dt><b>lag-in-frames</b></dt> 
<dd>Set the maximum number of frames which the encoder may keep in flight at any one time for lookahead purposes. Defaults to the internal default of the library.</dd> 
<dt><b>error-resilience</b></dt> 
<dd>Enable error resilience features:</dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Improve resilience against losses of whole frames.</dd>
</dl> <p>Not enabled by default.</p> <dl> 
<dt><b>crf</b></dt> 
<dd>Set the quality/size tradeoff for constant-quality (no bitrate target) and constrained-quality (with maximum bitrate target) modes. Valid range is 0 to 63, higher numbers indicating lower quality and smaller output size. Only used if set; by default only the bitrate target is used.</dd> 
<dt><b>static-thresh</b></dt> 
<dd>Set a change threshold on blocks below which they will be skipped by the encoder. Defined in arbitrary units as a nonnegative integer, defaulting to zero (no blocks are skipped).</dd> 
<dt><b>drop-threshold</b></dt> 
<dd>Set a threshold for dropping frames when close to rate control bounds. Defined as a percentage of the target buffer - when the rate control buffer falls below this percentage, frames will be dropped until it has refilled above the threshold. Defaults to zero (no frames are dropped).</dd> 
<dt><b>denoise-noise-level (</b><i>level</i><b>)</b></dt> 
<dd>Amount of noise to be removed for grain synthesis. Grain synthesis is disabled if this option is not set or set to 0.</dd> 
<dt><b>denoise-block-size (</b><i>pixels</i><b>)</b></dt> 
<dd>Block size used for denoising for grain synthesis. If not set, AV1 codec uses the default value of 32.</dd> 
<dt><b>undershoot-pct (</b><i>pct</i><b>)</b></dt> 
<dd>Set datarate undershoot (min) percentage of the target bitrate. Range is -1 to 100. Default is -1.</dd> 
<dt><b>overshoot-pct (</b><i>pct</i><b>)</b></dt> 
<dd>Set datarate overshoot (max) percentage of the target bitrate. Range is -1 to 1000. Default is -1.</dd> 
<dt><b>minsection-pct (</b><i>pct</i><b>)</b></dt> 
<dd>Minimum percentage variation of the GOP bitrate from the target bitrate. If minsection-pct is not set, the libaomenc wrapper computes it as follows: &quot;(minrate * 100 / bitrate)&quot;. Range is -1 to 100. Default is -1 (unset).</dd> 
<dt><b>maxsection-pct (</b><i>pct</i><b>)</b></dt> 
<dd>Maximum percentage variation of the GOP bitrate from the target bitrate. If maxsection-pct is not set, the libaomenc wrapper computes it as follows: &quot;(maxrate * 100 / bitrate)&quot;. Range is -1 to 5000. Default is -1 (unset).</dd> 
<dt><b>frame-parallel (</b><i>boolean</i><b>)</b></dt> 
<dd>Enable frame parallel decodability features. Default is true.</dd> 
<dt><b>tiles</b></dt> 
<dd>Set the number of tiles to encode the input video with, as columns x rows. Larger numbers allow greater parallelism in both encoding and decoding, but may decrease coding efficiency. Defaults to the minimum number of tiles required by the size of the input video (this is 1x1 (that is, a single tile) for sizes up to and including 4K).</dd> 
<dt><b>tile-columns tile-rows</b></dt> 
<dd>Set the number of tiles as log2 of the number of tile rows and columns. Provided for compatibility with libvpx/VP9.</dd> 
<dt><b>row-mt (Requires libaom &gt;= 1.0.0-759-g90a15f4f2)</b></dt> 
<dd>Enable row based multi-threading. Disabled by default.</dd> 
<dt><b>enable-cdef (</b><i>boolean</i><b>)</b></dt> 
<dd>Enable Constrained Directional Enhancement Filter. The libaom-av1 encoder enables CDEF by default.</dd> 
<dt><b>enable-restoration (</b><i>boolean</i><b>)</b></dt> 
<dd>Enable Loop Restoration Filter. Default is true for libaom-av1.</dd> 
<dt><b>enable-global-motion (</b><i>boolean</i><b>)</b></dt> 
<dd>Enable the use of global motion for block prediction. Default is true.</dd> 
<dt><b>enable-intrabc (</b><i>boolean</i><b>)</b></dt> 
<dd>Enable block copy mode for intra block prediction. This mode is useful for screen content. Default is true.</dd> 
<dt><b>enable-rect-partitions (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable rectangular partitions. Default is true.</dd> 
<dt><b>enable-1to4-partitions (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable 1:4/4:1 partitions. Default is true.</dd> 
<dt><b>enable-ab-partitions (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable AB shape partitions. Default is true.</dd> 
<dt><b>enable-angle-delta (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable angle delta intra prediction. Default is true.</dd> 
<dt><b>enable-cfl-intra (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable chroma predicted from luma intra prediction. Default is true.</dd> 
<dt><b>enable-filter-intra (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable filter intra predictor. Default is true.</dd> 
<dt><b>enable-intra-edge-filter (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable intra edge filter. Default is true.</dd> 
<dt><b>enable-smooth-intra (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable smooth intra prediction mode. Default is true.</dd> 
<dt><b>enable-paeth-intra (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable paeth predictor in intra prediction. Default is true.</dd> 
<dt><b>enable-palette (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable palette prediction mode. Default is true.</dd> 
<dt><b>enable-flip-idtx (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable extended transform type, including FLIPADST_DCT, DCT_FLIPADST, FLIPADST_FLIPADST, ADST_FLIPADST, FLIPADST_ADST, IDTX, V_DCT, H_DCT, V_ADST, H_ADST, V_FLIPADST, H_FLIPADST. Default is true.</dd> 
<dt><b>enable-tx64 (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable 64-pt transform. Default is true.</dd> 
<dt><b>reduced-tx-type-set (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Use reduced set of transform types. Default is false.</dd> 
<dt><b>use-intra-dct-only (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Use DCT only for INTRA modes. Default is false.</dd> 
<dt><b>use-inter-dct-only (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Use DCT only for INTER modes. Default is false.</dd> 
<dt><b>use-intra-default-tx-only (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Use Default-transform only for INTRA modes. Default is false.</dd> 
<dt><b>enable-ref-frame-mvs (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable temporal mv prediction. Default is true.</dd> 
<dt><b>enable-reduced-reference-set (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Use reduced set of single and compound references. Default is false.</dd> 
<dt><b>enable-obmc (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable obmc. Default is true.</dd> 
<dt><b>enable-dual-filter (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable dual filter. Default is true.</dd> 
<dt><b>enable-diff-wtd-comp (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable difference-weighted compound. Default is true.</dd> 
<dt><b>enable-dist-wtd-comp (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable distance-weighted compound. Default is true.</dd> 
<dt><b>enable-onesided-comp (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable one sided compound. Default is true.</dd> 
<dt><b>enable-interinter-wedge (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable interinter wedge compound. Default is true.</dd> 
<dt><b>enable-interintra-wedge (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable interintra wedge compound. Default is true.</dd> 
<dt><b>enable-masked-comp (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable masked compound. Default is true.</dd> 
<dt><b>enable-interintra-comp (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable interintra compound. Default is true.</dd> 
<dt><b>enable-smooth-interintra (</b><i>boolean</i><b>) (Requires libaom &gt;= v2.0.0)</b></dt> 
<dd>Enable smooth interintra mode. Default is true.</dd> 
<dt><b>aom-params</b></dt> 
<dd>Set libaom options using a list of <i>key</i>=<i>value</i> pairs separated by &quot;:&quot;. For a list of supported options, see <b>aomenc --help</b> under the section &quot;AV1 Specific Options&quot;. <p>For example to specify libaom encoding options with <b>-aom-params</b>:</p>  <pre>        ffmpeg -i input -c:v libaom-av1 -b:v 500K -aom-params tune=psnr:enable-tpl-model=1 output.mp4
    </pre> </dd>
</dl> <h3>liboapv</h3>
<p>Advanced Professional Video codec encoder wrapper.</p>
<p>This encoder requires the presence of the liboapv headers and library during configuration. You need to explicitly configure the build with <b>--enable-liboapv</b>.</p>

<p>Many liboapv encoder options are mapped to FFmpeg global codec options, while unique encoder options are provided through private options.</p>
<p>The apv project website is at &lt;<b>https://github.com/AcademySoftwareFoundation/openapv</b>&gt;.</p>
<p><i>Options</i></p>
<p>The following options are supported by the liboapv wrapper.</p>

<p>To get a more extensive documentation of the liboapv options, consult the liboapv documentation.</p>
<dl> 
<dt><b>preset</b></dt> 
<dd>Set the quality-speed tradeoff [fastest, fast, medium, slow, placebo, default]</dd> 
<dt><b>qp</b></dt> 
<dd>Set the quantization parameter value for CQP rate control mode.</dd> 
<dt><b>oapv-params (</b><i>parse_apv_params</i><b>)</b></dt> 
<dd>Set liboapvenc options using a list of <i>key</i>=<i>value</i> pairs separated by &quot;:&quot;. See the liboapv encoder user guide for a list of accepted parameters.</dd>
</dl> <h3>libsvtav1</h3>
<p>SVT-AV1 encoder wrapper.</p>
<p>Requires the presence of the SVT-AV1 headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libsvtav1&quot;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>profile</b></dt> 
<dd>Set the encoding profile.</dd>
</dl> <dl> 
<dt><b>main</b></dt> 
 
<dt><b>high</b></dt> 
 
<dt><b>professional</b></dt> 

</dl> 
<dl> 
<dt><b>level</b></dt> 
<dd>Set the operating point level. For example: '4.0'</dd> 
<dt><b>hielevel</b></dt> 
<dd>Set the Hierarchical prediction levels.</dd>
</dl> <dl> 
<dt><b>3level</b></dt> 
 
<dt><b>4level</b></dt> 
<dd>This is the default.</dd>
</dl> 
<dl> 
<dt><b>tier</b></dt> 
<dd>Set the operating point tier.</dd>
</dl> <dl> 
<dt><b>main</b></dt> 
<dd>This is the default.</dd> 
<dt><b>high</b></dt> 

</dl> 
<dl> 
<dt><b>qmax</b></dt> 
<dd>Set the maximum quantizer to use when using a bitrate mode.</dd> 
<dt><b>qmin</b></dt> 
<dd>Set the minimum quantizer to use when using a bitrate mode.</dd> 
<dt><b>crf</b></dt> 
<dd>Constant rate factor value used in crf rate control mode (0-63).</dd> 
<dt><b>qp</b></dt> 
<dd>Set the quantizer used in cqp rate control mode (0-63).</dd> 
<dt><b>sc_detection</b></dt> 
<dd>Enable scene change detection.</dd> 
<dt><b>la_depth</b></dt> 
<dd>Set number of frames to look ahead (0-120).</dd> 
<dt><b>preset</b></dt> 
<dd>Set the quality-speed tradeoff, in the range 0 to 13. Higher values are faster but lower quality.</dd> 
<dt><b>tile_rows</b></dt> 
<dd>Set log2 of the number of rows of tiles to use (0-6).</dd> 
<dt><b>tile_columns</b></dt> 
<dd>Set log2 of the number of columns of tiles to use (0-4).</dd> 
<dt><b>svtav1-params</b></dt> 
<dd>Set SVT-AV1 options using a list of <i>key</i>=<i>value</i> pairs separated by &quot;:&quot;. See the SVT-AV1 encoder user guide for a list of accepted parameters.</dd>
</dl> <h3>libsvtjpegxs</h3>
<p>SVT-JPEG-XS encoder wrapper.</p>
<p>Requires the presence of the SVT-JPEG-XS headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libsvtjpegxs&quot;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>decomp_v</b></dt> 
<dd>Set vertical decomposition level</dd> 
<dt><b>decomp_h</b></dt> 
<dd>Set horizontal decomposition level</dd> 
<dt><b>quantization</b></dt> 
<dd>Set the quantization algorithm.</dd>
</dl> <dl> 
<dt><b>deadzone</b></dt> 
 
<dt><b>uniform</b></dt> 

</dl> 
<dl> 
<dt><b>coding-signs</b></dt> 
<dd>Enable Signs handling strategy</dd>
</dl> <dl> 
<dt><b>disable</b></dt> 
 
<dt><b>fast</b></dt> 
 
<dt><b>full</b></dt> 

</dl> 
<dl> 
<dt><b>coding-sigf</b></dt> 
<dd>Enable Significance coding</dd> 
<dt><b>coding-vpred</b></dt> 
<dd>Enable Vertical Prediction coding</dd>
</dl> <dl> 
<dt><b>disable</b></dt> 
 
<dt><b>no_residuals</b></dt> 
 
<dt><b>no_coeffs</b></dt> 

</dl>  <h3>libjxl</h3>
<p>libjxl JPEG XL encoder wrapper.</p>
<p>Requires the presence of the libjxl headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libjxl&quot;.</p>
<p><i>Options</i></p>
<p>The libjxl wrapper supports the following options:</p>
<dl> 
<dt><b>distance</b></dt> 
<dd>Set the target Butteraugli distance. This is a quality setting: lower distance yields higher quality, with distance=1.0 roughly comparable to libjpeg Quality 90 for photographic content. Setting distance=0.0 yields true lossless encoding. Valid values range between 0.0 and 15.0, and sane values rarely exceed 5.0. Setting distance=0.1 usually attains transparency for most input. The default is 1.0.</dd> 
<dt><b>effort</b></dt> 
<dd>Set the encoding effort used. Higher effort values produce more consistent quality and usually produces a better quality/bpp curve, at the cost of more CPU time required. Valid values range from 1 to 9, and the default is 7.</dd> 
<dt><b>modular</b></dt> 
<dd>Force the encoder to use Modular mode instead of choosing automatically. The default is to use VarDCT for lossy encoding and Modular for lossless. VarDCT is generally superior to Modular for lossy encoding but does not support lossless encoding.</dd>
</dl> <h3>libkvazaar</h3>
<p>Kvazaar H.265/HEVC encoder.</p>
<p>Requires the presence of the libkvazaar headers and library during configuration. You need to explicitly configure the build with <b>--enable-libkvazaar</b>.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set target video bitrate in bit/s and enable rate control.</dd> 
<dt><b>kvazaar-params</b></dt> 
<dd>Set kvazaar parameters as a list of <i>name</i>=<i>value</i> pairs separated by commas (,). See kvazaar documentation for a list of options.</dd>
</dl> <h3>libopenh264</h3>
<p>Cisco libopenh264 H.264/MPEG-4 AVC encoder wrapper.</p>
<p>This encoder requires the presence of the libopenh264 headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libopenh264&quot;. The library is detected using <b>pkg-config</b>.</p>
<p>For more information about the library see &lt;<b>http://www.openh264.org</b>&gt;.</p>
<p><i>Options</i></p>
<p>The following FFmpeg global options affect the configurations of the libopenh264 encoder.</p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set the bitrate (as a number of bits per second).</dd> 
<dt><b>g</b></dt> 
<dd>Set the GOP size.</dd> 
<dt><b>maxrate</b></dt> 
<dd>Set the max bitrate (as a number of bits per second).</dd> 
<dt><b>flags +global_header</b></dt> 
<dd>Set global header in the bitstream.</dd> 
<dt><b>slices</b></dt> 
<dd>Set the number of slices, used in parallelized encoding. Default value is 0. This is only used when <b>slice_mode</b> is set to <b>fixed</b>.</dd> 
<dt><b>loopfilter</b></dt> 
<dd>Enable loop filter, if set to 1 (automatically enabled). To disable set a value of 0.</dd> 
<dt><b>profile</b></dt> 
<dd>Set profile restrictions. If set to the value of <b>main</b> enable CABAC (set the &quot;SEncParamExt.iEntropyCodingModeFlag&quot; flag to 1).</dd> 
<dt><b>max_nal_size</b></dt> 
<dd>Set maximum NAL size in bytes.</dd> 
<dt><b>allow_skip_frames</b></dt> 
<dd>Allow skipping frames to hit the target bitrate if set to 1.</dd>
</dl> <h3>libtheora</h3>
<p>libtheora Theora encoder wrapper.</p>
<p>Requires the presence of the libtheora headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libtheora&quot;.</p>
<p>For more information about the libtheora project see &lt;<b>http://www.theora.org/</b>&gt;.</p>
<p><i>Options</i></p>
<p>The following global options are mapped to internal libtheora options which affect the quality and the bitrate of the encoded stream.</p>
<dl> 
<dt><b>b</b></dt> 
<dd>Set the video bitrate in bit/s for CBR (Constant Bit Rate) mode. In case VBR (Variable Bit Rate) mode is enabled this option is ignored.</dd> 
<dt><b>flags</b></dt> 
<dd>Used to enable constant quality mode (VBR) encoding through the <b>qscale</b> flag, and to enable the &quot;pass1&quot; and &quot;pass2&quot; modes.</dd> 
<dt><b>g</b></dt> 
<dd>Set the GOP size.</dd> 
<dt><b>global_quality</b></dt> 
<dd>Set the global quality as an integer in lambda units. <p>Only relevant when VBR mode is enabled with &quot;flags +qscale&quot;. The value is converted to QP units by dividing it by &quot;FF_QP2LAMBDA&quot;, clipped in the [0 - 10] range, and then multiplied by 6.3 to get a value in the native libtheora range [0-63]. A higher value corresponds to a higher quality.</p> </dd> 
<dt><b>q</b></dt> 
<dd>Enable VBR mode when set to a non-negative value, and set constant quality value as a double floating point value in QP units. <p>The value is clipped in the [0-10] range, and then multiplied by 6.3 to get a value in the native libtheora range [0-63].</p> <p>This option is valid only using the <b>ffmpeg</b> command-line tool. For library interface users, use <b>global_quality</b>.</p> </dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Set maximum constant quality (VBR) encoding with <b>ffmpeg</b>:  <pre>        ffmpeg -i INPUT -codec:v libtheora -q:v 10 OUTPUT.ogg
    </pre> </li> <li>Use <b>ffmpeg</b> to convert a CBR 1000 kbps Theora video stream:  <pre>        ffmpeg -i INPUT -codec:v libtheora -b:v 1000k OUTPUT.ogg
    </pre> </li>
</ul> <h3>libvpx</h3>
<p>VP8/VP9 format supported through libvpx.</p>
<p>Requires the presence of the libvpx headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libvpx&quot;.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libvpx wrapper. The <b>vpxenc</b>-equivalent options or values are listed in parentheses for easy migration.</p>
<p>To reduce the duplication of documentation, only the private options and some others requiring special attention are documented here. For the documentation of the undocumented generic options, see <b>the Codec Options chapter</b>.</p>
<p>To get more documentation of the libvpx options, invoke the command <b>ffmpeg -h encoder=libvpx</b>, <b>ffmpeg -h encoder=libvpx-vp9</b> or <b>vpxenc --help</b>. Further information is available in the libvpx API documentation.</p>
<dl> 
<dt><b>b (</b><i>target-bitrate</i><b>)</b></dt> 
<dd>Set bitrate in bits/s. Note that FFmpeg's <b>b</b> option is expressed in bits/s, while <b>vpxenc</b>'s <b>target-bitrate</b> is in kilobits/s.</dd> 
<dt><b>g (</b><i>kf-max-dist</i><b>)</b></dt> 
 
<dt><b>keyint_min (</b><i>kf-min-dist</i><b>)</b></dt> 
 
<dt><b>qmin (</b><i>min-q</i><b>)</b></dt> 
<dd>Minimum (Best Quality) Quantizer.</dd> 
<dt><b>qmax (</b><i>max-q</i><b>)</b></dt> 
<dd>Maximum (Worst Quality) Quantizer. Can be changed per-frame.</dd> 
<dt><b>bufsize (</b><i>buf-sz</i><b>,</b> <i>buf-optimal-sz</i><b>)</b></dt> 
<dd>Set ratecontrol buffer size (in bits). Note <b>vpxenc</b>'s options are specified in milliseconds, the libvpx wrapper converts this value as follows: &quot;buf-sz = bufsize * 1000 / bitrate&quot;, &quot;buf-optimal-sz = bufsize * 1000 / bitrate * 5 / 6&quot;.</dd> 
<dt><b>rc_init_occupancy (</b><i>buf-initial-sz</i><b>)</b></dt> 
<dd>Set number of bits which should be loaded into the rc buffer before decoding starts. Note <b>vpxenc</b>'s option is specified in milliseconds, the libvpx wrapper converts this value as follows: &quot;rc_init_occupancy * 1000 / bitrate&quot;.</dd> 
<dt><b>undershoot-pct</b></dt> 
<dd>Set datarate undershoot (min) percentage of the target bitrate.</dd> 
<dt><b>overshoot-pct</b></dt> 
<dd>Set datarate overshoot (max) percentage of the target bitrate.</dd> 
<dt><b>skip_threshold (</b><i>drop-frame</i><b>)</b></dt> 
 
<dt><b>qcomp (</b><i>bias-pct</i><b>)</b></dt> 
 
<dt><b>maxrate (</b><i>maxsection-pct</i><b>)</b></dt> 
<dd>Set GOP max bitrate in bits/s. Note <b>vpxenc</b>'s option is specified as a percentage of the target bitrate, the libvpx wrapper converts this value as follows: &quot;(maxrate * 100 / bitrate)&quot;.</dd> 
<dt><b>minrate (</b><i>minsection-pct</i><b>)</b></dt> 
<dd>Set GOP min bitrate in bits/s. Note <b>vpxenc</b>'s option is specified as a percentage of the target bitrate, the libvpx wrapper converts this value as follows: &quot;(minrate * 100 / bitrate)&quot;.</dd> 
<dt><b>minrate, maxrate, b</b> <i>end-usage=cbr</i></dt> 
<dd>&quot;(minrate == maxrate == bitrate)&quot;.</dd> 
<dt><b>crf (</b><i>end-usage=cq</i><b>,</b> <i>cq-level</i><b>)</b></dt> 
 
<dt><b>tune (</b><i>tune</i><b>)</b></dt> 

</dl> <dl> 
<dt><b>psnr (</b><i>psnr</i><b>)</b></dt> 
 
<dt><b>ssim (</b><i>ssim</i><b>)</b></dt> 

</dl> 
<dl> 
<dt><b>quality, deadline (</b><i>deadline</i><b>)</b></dt> 

</dl> <dl> 
<dt><b>best</b></dt> 
<dd>Use best quality deadline. Poorly named and quite slow, this option should be avoided as it may give worse quality output than good.</dd> 
<dt><b>good</b></dt> 
<dd>Use good quality deadline. This is a good trade-off between speed and quality when used with the <b>cpu-used</b> option.</dd> 
<dt><b>realtime</b></dt> 
<dd>Use realtime quality deadline.</dd>
</dl> 
<dl> 
<dt><b>speed, cpu-used (</b><i>cpu-used</i><b>)</b></dt> 
<dd>Set quality/speed ratio modifier. Higher values speed up the encode at the cost of quality.</dd> 
<dt><b>nr (</b><i>noise-sensitivity</i><b>)</b></dt> 
 
<dt><b>static-thresh</b></dt> 
<dd>Set a change threshold on blocks below which they will be skipped by the encoder.</dd> 
<dt><b>slices (</b><i>token-parts</i><b>)</b></dt> 
<dd>Note that FFmpeg's <b>slices</b> option gives the total number of partitions, while <b>vpxenc</b>'s <b>token-parts</b> is given as log2(partitions).</dd> 
<dt><b>max-intra-rate</b></dt> 
<dd>Set maximum I-frame bitrate as a percentage of the target bitrate. A value of 0 means unlimited.</dd> 
<dt><b>force_key_frames</b></dt> 
<dd>&quot;VPX_EFLAG_FORCE_KF&quot;</dd> 
<dt><b>Alternate reference frame related</b></dt> 

</dl> <dl> 
<dt><b>auto-alt-ref</b></dt> 
<dd>Enable use of alternate reference frames (2-pass only). Values greater than 1 enable multi-layer alternate reference frames (VP9 only).</dd> 
<dt><b>arnr-maxframes</b></dt> 
<dd>Set altref noise reduction max frame count.</dd> 
<dt><b>arnr-type</b></dt> 
<dd>Set altref noise reduction filter type: backward, forward, centered.</dd> 
<dt><b>arnr-strength</b></dt> 
<dd>Set altref noise reduction filter strength.</dd> 
<dt><b>rc-lookahead, lag-in-frames (</b><i>lag-in-frames</i><b>)</b></dt> 
<dd>Set number of frames to look ahead for frametype and ratecontrol.</dd> 
<dt><b>min-gf-interval</b></dt> 
<dd>Set minimum golden/alternate reference frame interval (VP9 only).</dd>
</dl> 
<dl> 
<dt><b>error-resilient</b></dt> 
<dd>Enable error resiliency features.</dd> 
<dt><b>sharpness</b> <i>integer</i></dt> 
<dd>Increase sharpness at the expense of lower PSNR. The valid range is [0, 7].</dd> 
<dt><b>ts-parameters</b></dt> 
<dd>Sets the temporal scalability configuration using a :-separated list of key=value pairs. For example, to specify temporal scalability parameters with &quot;ffmpeg&quot;:  <pre>        ffmpeg -i INPUT -c:v libvpx -ts-parameters ts_number_layers=3:\
        ts_target_bitrate=250,500,1000:ts_rate_decimator=4,2,1:\
        ts_periodicity=4:ts_layer_id=0,2,1,2:ts_layering_mode=3 OUTPUT
    </pre> <p>Below is a brief explanation of each of the parameters, please refer to &quot;struct vpx_codec_enc_cfg&quot; in &quot;vpx/vpx_encoder.h&quot; for more details.</p> </dd>
</dl> <dl> 
<dt><b>ts_number_layers</b></dt> 
<dd>Number of temporal coding layers.</dd> 
<dt><b>ts_target_bitrate</b></dt> 
<dd>Target bitrate for each temporal layer (in kbps). (bitrate should be inclusive of the lower temporal layer).</dd> 
<dt><b>ts_rate_decimator</b></dt> 
<dd>Frame rate decimation factor for each temporal layer.</dd> 
<dt><b>ts_periodicity</b></dt> 
<dd>Length of the sequence defining frame temporal layer membership.</dd> 
<dt><b>ts_layer_id</b></dt> 
<dd>Template defining the membership of frames to temporal layers.</dd> 
<dt><b>ts_layering_mode</b></dt> 
<dd>(optional) Selecting the temporal structure from a set of pre-defined temporal layering modes. Currently supports the following options.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>No temporal layering flags are provided internally, relies on flags being passed in using &quot;metadata&quot; field in &quot;AVFrame&quot; with following keys.</dd>
</dl> <dl> 
<dt><b>vp8-flags</b></dt> 
<dd>Sets the flags passed into the encoder to indicate the referencing scheme for the current frame. Refer to function &quot;vpx_codec_encode&quot; in &quot;vpx/vpx_encoder.h&quot; for more details.</dd> 
<dt><b>temporal_id</b></dt> 
<dd>Explicitly sets the temporal id of the current frame to encode.</dd>
</dl> 
<dl> 
<dt><b>2</b></dt> 
<dd>Two temporal layers. 0-1...</dd> 
<dt><b>3</b></dt> 
<dd>Three temporal layers. 0-2-1-2...; with single reference frame.</dd> 
<dt><b>4</b></dt> 
<dd>Same as option &quot;3&quot;, except there is a dependency between the two temporal layer 2 frames within the temporal period.</dd>
</dl>  
<dl> 
<dt><b>VP8-specific options</b></dt> 

</dl> <dl> 
<dt><b>screen-content-mode</b></dt> 
<dd>Screen content mode, one of: 0 (off), 1 (screen), 2 (screen with more aggressive rate control).</dd>
</dl> 
<dl> 
<dt><b>VP9-specific options</b></dt> 

</dl> <dl> 
<dt><b>lossless</b></dt> 
<dd>Enable lossless mode.</dd> 
<dt><b>tile-columns</b></dt> 
<dd>Set number of tile columns to use. Note this is given as log2(tile_columns). For example, 8 tile columns would be requested by setting the <b>tile-columns</b> option to 3.</dd> 
<dt><b>tile-rows</b></dt> 
<dd>Set number of tile rows to use. Note this is given as log2(tile_rows). For example, 4 tile rows would be requested by setting the <b>tile-rows</b> option to 2.</dd> 
<dt><b>frame-parallel</b></dt> 
<dd>Enable frame parallel decodability features.</dd> 
<dt><b>aq-mode</b></dt> 
<dd>Set adaptive quantization mode (0: off (default), 1: variance 2: complexity, 3: cyclic refresh, 4: equator360).</dd> 
<dt><b>colorspace</b> <i>color-space</i></dt> 
<dd>Set input color space. The VP9 bitstream supports signaling the following colorspaces:</dd>
</dl> <dl> 
<dt><b>rgb </b><b><i>sRGB</i></b></dt> 
 
<dt><b>bt709 </b><b><i>bt709</i></b></dt> 
 
<dt><b>unspecified </b><b><i>unknown</i></b></dt> 
 
<dt><b>bt470bg </b><b><i>bt601</i></b></dt> 
 
<dt><b>smpte170m </b><b><i>smpte170</i></b></dt> 
 
<dt><b>smpte240m </b><b><i>smpte240</i></b></dt> 
 
<dt><b>bt2020_ncl </b><b><i>bt2020</i></b></dt> 

</dl> 
<dl> 
<dt><b>row-mt</b> <i>boolean</i></dt> 
<dd>Enable row based multi-threading.</dd> 
<dt><b>tune-content</b></dt> 
<dd>Set content type: default (0), screen (1), film (2).</dd> 
<dt><b>corpus-complexity</b></dt> 
<dd>Corpus VBR mode is a variant of standard VBR where the complexity distribution midpoint is passed in rather than calculated for a specific clip or chunk. <p>The valid range is [0, 10000]. 0 (default) uses standard VBR.</p> </dd> 
<dt><b>enable-tpl</b> <i>boolean</i></dt> 
<dd>Enable temporal dependency model.</dd> 
<dt><b>ref-frame-config</b></dt> 
<dd>Using per-frame metadata, set members of the structure &quot;vpx_svc_ref_frame_config_t&quot; in &quot;vpx/vp8cx.h&quot; to fine-control referencing schemes and frame buffer management. Use a :-separated list of key=value pairs. For example,  <pre>        av_dict_set(&amp;av_frame-&gt;metadata, &quot;ref-frame-config&quot;, \
        &quot;rfc_update_buffer_slot=7:rfc_lst_fb_idx=0:rfc_gld_fb_idx=1:rfc_alt_fb_idx=2:rfc_reference_last=0:rfc_reference_golden=0:rfc_reference_alt_ref=0&quot;);
    </pre> </dd>
</dl> <dl> 
<dt><b>rfc_update_buffer_slot</b></dt> 
<dd>Indicates the buffer slot number to update</dd> 
<dt><b>rfc_update_last</b></dt> 
<dd>Indicates whether to update the LAST frame</dd> 
<dt><b>rfc_update_golden</b></dt> 
<dd>Indicates whether to update GOLDEN frame</dd> 
<dt><b>rfc_update_alt_ref</b></dt> 
<dd>Indicates whether to update ALT_REF frame</dd> 
<dt><b>rfc_lst_fb_idx</b></dt> 
<dd>LAST frame buffer index</dd> 
<dt><b>rfc_gld_fb_idx</b></dt> 
<dd>GOLDEN frame buffer index</dd> 
<dt><b>rfc_alt_fb_idx</b></dt> 
<dd>ALT_REF frame buffer index</dd> 
<dt><b>rfc_reference_last</b></dt> 
<dd>Indicates whether to reference LAST frame</dd> 
<dt><b>rfc_reference_golden</b></dt> 
<dd>Indicates whether to reference GOLDEN frame</dd> 
<dt><b>rfc_reference_alt_ref</b></dt> 
<dd>Indicates whether to reference ALT_REF frame</dd> 
<dt><b>rfc_reference_duration</b></dt> 
<dd>Indicates frame duration</dd>
</dl>  
<p>For more information about libvpx see: &lt;<b>http://www.webmproject.org/</b>&gt;</p> <h3>libvvenc</h3>
<p>VVenC H.266/VVC encoder wrapper.</p>
<p>This encoder requires the presence of the libvvenc headers and library during configuration. You need to explicitly configure the build with <b>--enable-libvvenc</b>.</p>
<p>The VVenC project website is at &lt;<b>https://github.com/fraunhoferhhi/vvenc</b>&gt;.</p>
<p><i>Supported Pixel Formats</i></p>
<p>VVenC supports only 10-bit color spaces as input. But the internal (encoded) bit depth can be set to 8-bit or 10-bit at runtime.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Sets target video bitrate.</dd> 
<dt><b>g</b></dt> 
<dd>Set the GOP size. Currently support for g=1 (Intra only) or default.</dd> 
<dt><b>preset</b></dt> 
<dd>Set the VVenC preset.</dd> 
<dt><b>levelidc</b></dt> 
<dd>Set level idc.</dd> 
<dt><b>tier</b></dt> 
<dd>Set vvc tier.</dd> 
<dt><b>qp</b></dt> 
<dd>Set constant quantization parameter.</dd> 
<dt><b>subopt</b> <i>boolean</i></dt> 
<dd>Set subjective (perceptually motivated) optimization. Default is 1 (on).</dd> 
<dt><b>bitdepth8</b> <i>boolean</i></dt> 
<dd>Set 8bit coding mode instead of using 10bit. Default is 0 (off).</dd> 
<dt><b>period</b></dt> 
<dd>set (intra) refresh period in seconds.</dd> 
<dt><b>vvenc-params</b></dt> 
<dd>Set vvenc options using a list of <i>key</i>=<i>value</i> couples separated by &quot;:&quot;. See <b>vvencapp --fullhelp</b> or <b>vvencFFapp --fullhelp</b> for a list of options. <p>For example, the options might be provided as:</p>  <pre>        intraperiod=64:decodingrefreshtype=idr:poc0idr=1:internalbitdepth=8
    </pre> <p>For example the encoding options might be provided with <b>-vvenc-params</b>:</p>  <pre>        ffmpeg -i input -c:v libvvenc -b 1M -vvenc-params intraperiod=64:decodingrefreshtype=idr:poc0idr=1:internalbitdepth=8 output.mp4
    </pre> </dd>
</dl> <h3>libwebp</h3>
<p>libwebp WebP Image encoder wrapper</p>
<p>libwebp is Google's official encoder for WebP images. It can encode in either lossy or lossless mode. Lossy images are essentially a wrapper around a VP8 frame. Lossless images are a separate codec developed by Google.</p>
<p><i>Pixel Format</i></p>
<p>Currently, libwebp only supports YUV420 for lossy and RGB for lossless due to limitations of the format and libwebp. Alpha is supported for either mode. Because of API limitations, if RGB is passed in when encoding lossy or YUV is passed in for encoding lossless, the pixel format will automatically be converted using functions from libwebp. This is not ideal and is done only for convenience.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>-lossless</b> <i>boolean</i></dt> 
<dd>Enables/Disables use of lossless mode. Default is 0.</dd> 
<dt><b>-compression_level</b> <i>integer</i></dt> 
<dd>For lossy, this is a quality/speed tradeoff. Higher values give better quality for a given size at the cost of increased encoding time. For lossless, this is a size/speed tradeoff. Higher values give smaller size at the cost of increased encoding time. More specifically, it controls the number of extra algorithms and compression tools used, and varies the combination of these tools. This maps to the <i>method</i> option in libwebp. The valid range is 0 to 6. Default is 4.</dd> 
<dt><b>-quality</b> <i>float</i></dt> 
<dd>For lossy encoding, this controls image quality. For lossless encoding, this controls the effort and time spent in compression. Range is 0 to 100. Default is 75.</dd> 
<dt><b>-preset</b> <i>type</i></dt> 
<dd>Configuration preset. This does some automatic settings based on the general type of the image.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Do not use a preset.</dd> 
<dt><b>default</b></dt> 
<dd>Use the encoder default.</dd> 
<dt><b>picture</b></dt> 
<dd>Digital picture, like portrait, inner shot</dd> 
<dt><b>photo</b></dt> 
<dd>Outdoor photograph, with natural lighting</dd> 
<dt><b>drawing</b></dt> 
<dd>Hand or line drawing, with high-contrast details</dd> 
<dt><b>icon</b></dt> 
<dd>Small-sized colorful images</dd> 
<dt><b>text</b></dt> 
<dd>Text-like</dd>
</dl>  <h3>libx264, libx264rgb</h3>
<p>x264 H.264/MPEG-4 AVC encoder wrapper.</p>
<p>This encoder requires the presence of the libx264 headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libx264&quot;.</p>
<p>libx264 supports an impressive number of features, including 8x8 and 4x4 adaptive spatial transform, adaptive B-frame placement, CAVLC/CABAC entropy coding, interlacing (MBAFF), lossless mode, psy optimizations for detail retention (adaptive quantization, psy-RD, psy-trellis).</p>
<p>Many libx264 encoder options are mapped to FFmpeg global codec options, while unique encoder options are provided through private options. Additionally the <b>x264opts</b> and <b>x264-params</b> private options allows one to pass a list of key=value tuples as accepted by the libx264 &quot;x264_param_parse&quot; function.</p>
<p>The x264 project website is at &lt;<b>http://www.videolan.org/developers/x264.html</b>&gt;.</p>
<p>The libx264rgb encoder is the same as libx264, except it accepts packed RGB pixel formats as input instead of YUV.</p>
<p><i>Supported Pixel Formats</i></p>
<p>x264 supports 8- to 10-bit color spaces. The exact bit depth is controlled at x264's configure time.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libx264 wrapper. The <b>x264</b>-equivalent options or values are listed in parentheses for easy migration.</p>
<p>To reduce the duplication of documentation, only the private options and some others requiring special attention are documented here. For the documentation of the undocumented generic options, see <b>the Codec Options chapter</b>.</p>
<p>To get a more accurate and extensive documentation of the libx264 options, invoke the command <b>x264 --fullhelp</b> or consult the libx264 documentation.</p>
<p>In the list below, note that the <b>x264</b> option name is shown in parentheses after the libavcodec corresponding name, in case there is a direct mapping.</p>
<dl> 
<dt><b>b (</b><i>bitrate</i><b>)</b></dt> 
<dd>Set bitrate in bits/s. Note that FFmpeg's <b>b</b> option is expressed in bits/s, while <b>x264</b>'s <b>bitrate</b> is in kilobits/s.</dd> 
<dt><b>bf (</b><i>bframes</i><b>)</b></dt> 
<dd>Number of B-frames between I and P-frames</dd> 
<dt><b>g (</b><i>keyint</i><b>)</b></dt> 
<dd>Maximum GOP size</dd> 
<dt><b>qmin (</b><i>qpmin</i><b>)</b></dt> 
<dd>Minimum quantizer scale</dd> 
<dt><b>qmax (</b><i>qpmax</i><b>)</b></dt> 
<dd>Maximum quantizer scale</dd> 
<dt><b>qdiff (</b><i>qpstep</i><b>)</b></dt> 
<dd>Maximum difference between quantizer scales</dd> 
<dt><b>qblur (</b><i>qblur</i><b>)</b></dt> 
<dd>Quantizer curve blur</dd> 
<dt><b>qcomp (</b><i>qcomp</i><b>)</b></dt> 
<dd>Quantizer curve compression factor</dd> 
<dt><b>refs (</b><i>ref</i><b>)</b></dt> 
<dd>Number of reference frames each P-frame can use. The range is <i>0-16</i>.</dd> 
<dt><b>level (</b><i>level</i><b>)</b></dt> 
<dd>Set the &quot;x264_param_t.i_level_idc&quot; value in case the value is positive, it is ignored otherwise. <p>This value can be set using the &quot;AVCodecContext&quot; API (e.g. by setting the &quot;AVCodecContext&quot; value directly), and is specified as an integer mapped on a corresponding level (e.g. the value 31 maps to H.264 level IDC &quot;3.1&quot;, as defined in the &quot;x264_levels&quot; table). It is ignored when set to a non positive value.</p> <p>Alternatively it can be set as a private option, overriding the value set in &quot;AVCodecContext&quot;, and in this case must be specified as the level IDC identifier (e.g. &quot;3.1&quot;), as defined by H.264 Annex A.</p> </dd> 
<dt><b>sc_threshold (</b><i>scenecut</i><b>)</b></dt> 
<dd>Sets the threshold for the scene change detection.</dd> 
<dt><b>trellis (</b><i>trellis</i><b>)</b></dt> 
<dd>Performs Trellis quantization to increase efficiency. Enabled by default.</dd> 
<dt><b>nr (</b><i>nr</i><b>)</b></dt> 
<dd>Noise reduction</dd> 
<dt><b>me_range (</b><i>merange</i><b>)</b></dt> 
<dd>Maximum range of the motion search in pixels.</dd> 
<dt><b>me_method (</b><i>me</i><b>)</b></dt> 
<dd>Set motion estimation method. Possible values in the decreasing order of speed:</dd>
</dl> <dl> 
<dt><b>dia (</b><i>dia</i><b>)</b></dt> 
 
<dt><b>epzs (</b><i>dia</i><b>)</b></dt> 
<dd>Diamond search with radius 1 (fastest). <b>epzs</b> is an alias for <b>dia</b>.</dd> 
<dt><b>hex (</b><i>hex</i><b>)</b></dt> 
<dd>Hexagonal search with radius 2.</dd> 
<dt><b>umh (</b><i>umh</i><b>)</b></dt> 
<dd>Uneven multi-hexagon search.</dd> 
<dt><b>esa (</b><i>esa</i><b>)</b></dt> 
<dd>Exhaustive search.</dd> 
<dt><b>tesa (</b><i>tesa</i><b>)</b></dt> 
<dd>Hadamard exhaustive search (slowest).</dd>
</dl> 
<dl> 
<dt><b>forced-idr</b></dt> 
<dd>Normally, when forcing a I-frame type, the encoder can select any type of I-frame. This option forces it to choose an IDR-frame.</dd> 
<dt><b>subq (</b><i>subme</i><b>)</b></dt> 
<dd>Sub-pixel motion estimation method.</dd> 
<dt><b>b_strategy (</b><i>b-adapt</i><b>)</b></dt> 
<dd>Adaptive B-frame placement decision algorithm. Use only on first-pass.</dd> 
<dt><b>keyint_min (</b><i>min-keyint</i><b>)</b></dt> 
<dd>Minimum GOP size.</dd> 
<dt><b>coder</b></dt> 
<dd>Set entropy encoder. Possible values:</dd>
</dl> <dl> 
<dt><b>ac</b></dt> 
<dd>Enable CABAC.</dd> 
<dt><b>vlc</b></dt> 
<dd>Enable CAVLC and disable CABAC. It generates the same effect as <b>x264</b>'s <b>--no-cabac</b> option.</dd>
</dl> 
<dl> 
<dt><b>cmp</b></dt> 
<dd>Set full pixel motion estimation comparison algorithm. Possible values:</dd>
</dl> <dl> 
<dt><b>chroma</b></dt> 
<dd>Enable chroma in motion estimation.</dd> 
<dt><b>sad</b></dt> 
<dd>Ignore chroma in motion estimation. It generates the same effect as <b>x264</b>'s <b>--no-chroma-me</b> option.</dd>
</dl> 
<dl> 
<dt><b>threads (</b><i>threads</i><b>)</b></dt> 
<dd>Number of encoding threads.</dd> 
<dt><b>thread_type</b></dt> 
<dd>Set multithreading technique. Possible values:</dd>
</dl> <dl> 
<dt><b>slice</b></dt> 
<dd>Slice-based multithreading. It generates the same effect as <b>x264</b>'s <b>--sliced-threads</b> option.</dd> 
<dt><b>frame</b></dt> 
<dd>Frame-based multithreading.</dd>
</dl> 
<dl> 
<dt><b>flags</b></dt> 
<dd>Set encoding flags. It can be used to disable closed GOP and enable open GOP by setting it to &quot;-cgop&quot;. The result is similar to the behavior of <b>x264</b>'s <b>--open-gop</b> option.</dd> 
<dt><b>rc_init_occupancy (</b><i>vbv-init</i><b>)</b></dt> 
<dd>Initial VBV buffer occupancy</dd> 
<dt><b>preset (</b><i>preset</i><b>)</b></dt> 
<dd>Set the encoding preset.</dd> 
<dt><b>tune (</b><i>tune</i><b>)</b></dt> 
<dd>Set tuning of the encoding params.</dd> 
<dt><b>profile (</b><i>profile</i><b>)</b></dt> 
<dd>Set profile restrictions.</dd> 
<dt><b>fastfirstpass</b></dt> 
<dd>Enable fast settings when encoding first pass, when set to 1. When set to 0, it has the same effect of <b>x264</b>'s <b>--slow-firstpass</b> option.</dd> 
<dt><b>crf (</b><i>crf</i><b>)</b></dt> 
<dd>Set the quality for constant quality mode.</dd> 
<dt><b>crf_max (</b><i>crf-max</i><b>)</b></dt> 
<dd>In CRF mode, prevents VBV from lowering quality beyond this point.</dd> 
<dt><b>qp (</b><i>qp</i><b>)</b></dt> 
<dd>Set constant quantization rate control method parameter.</dd> 
<dt><b>aq-mode (</b><i>aq-mode</i><b>)</b></dt> 
<dd>Set AQ method. Possible values:</dd>
</dl> <dl> 
<dt><b>none (</b><i>0</i><b>)</b></dt> 
<dd>Disabled.</dd> 
<dt><b>variance (</b><i>1</i><b>)</b></dt> 
<dd>Variance AQ (complexity mask).</dd> 
<dt><b>autovariance (</b><i>2</i><b>)</b></dt> 
<dd>Auto-variance AQ (experimental).</dd>
</dl> 
<dl> 
<dt><b>aq-strength (</b><i>aq-strength</i><b>)</b></dt> 
<dd>Set AQ strength, reduce blocking and blurring in flat and textured areas.</dd> 
<dt><b>psy</b></dt> 
<dd>Use psychovisual optimizations when set to 1. When set to 0, it has the same effect as <b>x264</b>'s <b>--no-psy</b> option.</dd> 
<dt><b>psy-rd (</b><i>psy-rd</i><b>)</b></dt> 
<dd>Set strength of psychovisual optimization, in <i>psy-rd</i>:<i>psy-trellis</i> format.</dd> 
<dt><b>rc-lookahead (</b><i>rc-lookahead</i><b>)</b></dt> 
<dd>Set number of frames to look ahead for frametype and ratecontrol.</dd> 
<dt><b>weightb</b></dt> 
<dd>Enable weighted prediction for B-frames when set to 1. When set to 0, it has the same effect as <b>x264</b>'s <b>--no-weightb</b> option.</dd> 
<dt><b>weightp (</b><i>weightp</i><b>)</b></dt> 
<dd>Set weighted prediction method for P-frames. Possible values:</dd>
</dl> <dl> 
<dt><b>none (</b><i>0</i><b>)</b></dt> 
<dd>Disabled</dd> 
<dt><b>simple (</b><i>1</i><b>)</b></dt> 
<dd>Enable only weighted refs</dd> 
<dt><b>smart (</b><i>2</i><b>)</b></dt> 
<dd>Enable both weighted refs and duplicates</dd>
</dl> 
<dl> 
<dt><b>ssim (</b><i>ssim</i><b>)</b></dt> 
<dd>Enable calculation and printing SSIM stats after the encoding.</dd> 
<dt><b>intra-refresh (</b><i>intra-refresh</i><b>)</b></dt> 
<dd>Enable the use of Periodic Intra Refresh instead of IDR frames when set to 1.</dd> 
<dt><b>avcintra-class (</b><i>class</i><b>)</b></dt> 
<dd>Configure the encoder to generate AVC-Intra. Valid values are 50, 100 and 200</dd> 
<dt><b>bluray-compat (</b><i>bluray-compat</i><b>)</b></dt> 
<dd>Configure the encoder to be compatible with the bluray standard. It is a shorthand for setting &quot;bluray-compat=1 force-cfr=1&quot;.</dd> 
<dt><b>b-bias (</b><i>b-bias</i><b>)</b></dt> 
<dd>Set the influence on how often B-frames are used.</dd> 
<dt><b>b-pyramid (</b><i>b-pyramid</i><b>)</b></dt> 
<dd>Set method for keeping of some B-frames as references. Possible values:</dd>
</dl> <dl> 
<dt><b>none (</b><i>none</i><b>)</b></dt> 
<dd>Disabled.</dd> 
<dt><b>strict (</b><i>strict</i><b>)</b></dt> 
<dd>Strictly hierarchical pyramid.</dd> 
<dt><b>normal (</b><i>normal</i><b>)</b></dt> 
<dd>Non-strict (not Blu-ray compatible).</dd>
</dl> 
<dl> 
<dt><b>mixed-refs</b></dt> 
<dd>Enable the use of one reference per partition, as opposed to one reference per macroblock when set to 1. When set to 0, it has the same effect as <b>x264</b>'s <b>--no-mixed-refs</b> option.</dd> 
<dt><b>8x8dct</b></dt> 
<dd>Enable adaptive spatial transform (high profile 8x8 transform) when set to 1. When set to 0, it has the same effect as <b>x264</b>'s <b>--no-8x8dct</b> option.</dd> 
<dt><b>fast-pskip</b></dt> 
<dd>Enable early SKIP detection on P-frames when set to 1. When set to 0, it has the same effect as <b>x264</b>'s <b>--no-fast-pskip</b> option.</dd> 
<dt><b>aud (</b><i>aud</i><b>)</b></dt> 
<dd>Enable use of access unit delimiters when set to 1.</dd> 
<dt><b>mbtree</b></dt> 
<dd>Enable use macroblock tree ratecontrol when set to 1. When set to 0, it has the same effect as <b>x264</b>'s <b>--no-mbtree</b> option.</dd> 
<dt><b>deblock (</b><i>deblock</i><b>)</b></dt> 
<dd>Set loop filter parameters, in <i>alpha</i>:<i>beta</i> form.</dd> 
<dt><b>cplxblur (</b><i>cplxblur</i><b>)</b></dt> 
<dd>Set fluctuations reduction in QP (before curve compression).</dd> 
<dt><b>partitions (</b><i>partitions</i><b>)</b></dt> 
<dd>Set partitions to consider as a comma-separated list of values. Possible values in the list:</dd>
</dl> <dl> 
<dt><b>p8x8</b></dt> 
<dd>8x8 P-frame partition.</dd> 
<dt><b>p4x4</b></dt> 
<dd>4x4 P-frame partition.</dd> 
<dt><b>b8x8</b></dt> 
<dd>4x4 B-frame partition.</dd> 
<dt><b>i8x8</b></dt> 
<dd>8x8 I-frame partition.</dd> 
<dt><b>i4x4</b></dt> 
<dd>4x4 I-frame partition. (Enabling <b>p4x4</b> requires <b>p8x8</b> to be enabled. Enabling <b>i8x8</b> requires adaptive spatial transform (<b>8x8dct</b> option) to be enabled.)</dd> 
<dt><b>none (</b><i>none</i><b>)</b></dt> 
<dd>Do not consider any partitions.</dd> 
<dt><b>all (</b><i>all</i><b>)</b></dt> 
<dd>Consider every partition.</dd>
</dl> 
<dl> 
<dt><b>direct-pred (</b><i>direct</i><b>)</b></dt> 
<dd>Set direct MV prediction mode. Possible values:</dd>
</dl> <dl> 
<dt><b>none (</b><i>none</i><b>)</b></dt> 
<dd>Disable MV prediction.</dd> 
<dt><b>spatial (</b><i>spatial</i><b>)</b></dt> 
<dd>Enable spatial predicting.</dd> 
<dt><b>temporal (</b><i>temporal</i><b>)</b></dt> 
<dd>Enable temporal predicting.</dd> 
<dt><b>auto (</b><i>auto</i><b>)</b></dt> 
<dd>Automatically decided.</dd>
</dl> 
<dl> 
<dt><b>slice-max-size (</b><i>slice-max-size</i><b>)</b></dt> 
<dd>Set the limit of the size of each slice in bytes. If not specified but RTP payload size (<b>ps</b>) is specified, that is used.</dd> 
<dt><b>stats (</b><i>stats</i><b>)</b></dt> 
<dd>Set the file name for multi-pass stats.</dd> 
<dt><b>nal-hrd (</b><i>nal-hrd</i><b>)</b></dt> 
<dd>Set signal HRD information (requires <b>vbv-bufsize</b> to be set). Possible values:</dd>
</dl> <dl> 
<dt><b>none (</b><i>none</i><b>)</b></dt> 
<dd>Disable HRD information signaling.</dd> 
<dt><b>vbr (</b><i>vbr</i><b>)</b></dt> 
<dd>Variable bit rate.</dd> 
<dt><b>cbr (</b><i>cbr</i><b>)</b></dt> 
<dd>Constant bit rate (not allowed in MP4 container).</dd>
</dl> 
<dl> 
<dt><b>x264opts</b> <i>opts</i></dt> 
 
<dt><b>x264-params</b> <i>opts</i></dt> 
<dd>Override the x264 configuration using a :-separated list of key=value options. <p>The argument for both options is a list of <i>key</i>=<i>value</i> couples separated by &quot;:&quot;. With <b>x264opts</b> the value can be omitted, and the value 1 is assumed in that case.</p> <p>For <i>filter</i> and <i>psy-rd</i> options values that use &quot;:&quot; as a separator themselves, use &quot;,&quot; instead. They accept it as well since long ago but this is kept undocumented for some reason.</p> <p>For example, the options might be provided as:</p>  <pre>        level=30:bframes=0:weightp=0:cabac=0:ref=1:vbv-maxrate=768:vbv-bufsize=2000:analyse=all:me=umh:no-fast-pskip=1:subq=6:8x8dct=0:trellis=0
    </pre> <p>For example to specify libx264 encoding options with <b>ffmpeg</b>:</p>  <pre>        ffmpeg -i foo.mpg -c:v libx264 -x264opts keyint=123:min-keyint=20 -an out.mkv
    </pre> <p>To get the complete list of the libx264 options, invoke the command <b>x264 --fullhelp</b> or consult the libx264 documentation.</p> </dd> 
<dt><b>a53cc</b> <i>boolean</i></dt> 
<dd>Import closed captions (which must be ATSC compatible format) into output. Only the mpeg2 and h264 decoders provide these. Default is 1 (on).</dd> 
<dt><b>udu_sei</b> <i>boolean</i></dt> 
<dd>Import user data unregistered SEI if available into output. Default is 0 (off).</dd> 
<dt><b>mb_info</b> <i>boolean</i></dt> 
<dd>Set mb_info data through AVFrameSideData, only useful when used from the API. Default is 0 (off).</dd>
</dl>
<p>Encoding ffpresets for common usages are provided so they can be used with the general presets system (e.g. passing the <b>pre</b> option).</p> <h3>libx265</h3>
<p>x265 H.265/HEVC encoder wrapper.</p>
<p>This encoder requires the presence of the libx265 headers and library during configuration. You need to explicitly configure the build with <b>--enable-libx265</b>.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Sets target video bitrate.</dd> 
<dt><b>bf</b></dt> 
 
<dt><b>g</b></dt> 
<dd>Set the GOP size.</dd> 
<dt><b>keyint_min</b></dt> 
<dd>Minimum GOP size.</dd> 
<dt><b>refs</b></dt> 
<dd>Number of reference frames each P-frame can use. The range is from <i>1-16</i>.</dd> 
<dt><b>preset</b></dt> 
<dd>Set the x265 preset.</dd> 
<dt><b>tune</b></dt> 
<dd>Set the x265 tune parameter.</dd> 
<dt><b>profile</b></dt> 
<dd>Set profile restrictions.</dd> 
<dt><b>crf</b></dt> 
<dd>Set the quality for constant quality mode.</dd> 
<dt><b>qp</b></dt> 
<dd>Set constant quantization rate control method parameter.</dd> 
<dt><b>qmin</b></dt> 
<dd>Minimum quantizer scale.</dd> 
<dt><b>qmax</b></dt> 
<dd>Maximum quantizer scale.</dd> 
<dt><b>qdiff</b></dt> 
<dd>Maximum difference between quantizer scales.</dd> 
<dt><b>qblur</b></dt> 
<dd>Quantizer curve blur</dd> 
<dt><b>qcomp</b></dt> 
<dd>Quantizer curve compression factor</dd> 
<dt><b>i_qfactor</b></dt> 
 
<dt><b>b_qfactor</b></dt> 
 
<dt><b>forced-idr</b></dt> 
<dd>Normally, when forcing a I-frame type, the encoder can select any type of I-frame. This option forces it to choose an IDR-frame.</dd> 
<dt><b>x265-stats</b></dt> 
<dd>Specify the file name for 2-pass stats. This is set automatically when using the <b>-passlogfile</b> option.</dd> 
<dt><b>udu_sei</b> <i>boolean</i></dt> 
<dd>Import user data unregistered SEI if available into output. Default is 0 (off).</dd> 
<dt><b>x265-params</b></dt> 
<dd>Set x265 options using a list of <i>key</i>=<i>value</i> couples separated by &quot;:&quot;. See <b>x265 --help</b> for a list of options. <p>For example to specify libx265 encoding options with <b>-x265-params</b>:</p>  <pre>        ffmpeg -i input -c:v libx265 -x265-params crf=26:psy-rd=1 output.mp4
    </pre> </dd>
</dl> <h3>libxavs2</h3>
<p>xavs2 AVS2-P2/IEEE1857.4 encoder wrapper.</p>
<p>This encoder requires the presence of the libxavs2 headers and library during configuration. You need to explicitly configure the build with <b>--enable-libxavs2</b>.</p>
<p>The following standard libavcodec options are used:</p>
<ul> <li><b>b</b> / <b>bit_rate</b></li> <li><b>g</b> / <b>gop_size</b></li> <li><b>bf</b> / <b>max_b_frames</b></li>
</ul>
<p>The encoder also has its own specific options:</p>
<p><i>Options</i></p>
<dl> 
<dt><b>lcu_row_threads</b></dt> 
<dd>Set the number of parallel threads for rows from 1 to 8 (default 5).</dd> 
<dt><b>initial_qp</b></dt> 
<dd>Set the xavs2 quantization parameter from 1 to 63 (default 34). This is used to set the initial qp for the first frame.</dd> 
<dt><b>qp</b></dt> 
<dd>Set the xavs2 quantization parameter from 1 to 63 (default 34). This is used to set the qp value under constant-QP mode.</dd> 
<dt><b>max_qp</b></dt> 
<dd>Set the max qp for rate control from 1 to 63 (default 55).</dd> 
<dt><b>min_qp</b></dt> 
<dd>Set the min qp for rate control from 1 to 63 (default 20).</dd> 
<dt><b>speed_level</b></dt> 
<dd>Set the Speed level from 0 to 9 (default 0). Higher is better but slower.</dd> 
<dt><b>log_level</b></dt> 
<dd>Set the log level from -1 to 3 (default 0). -1: none, 0: error, 1: warning, 2: info, 3: debug.</dd> 
<dt><b>xavs2-params</b></dt> 
<dd>Set xavs2 options using a list of <i>key</i>=<i>value</i> couples separated by &quot;:&quot;. <p>For example to specify libxavs2 encoding options with <b>-xavs2-params</b>:</p>  <pre>        ffmpeg -i input -c:v libxavs2 -xavs2-params RdoqLevel=0 output.avs2
    </pre> </dd>
</dl> <h3>libxeve</h3>
<p>eXtra-fast Essential Video Encoder (XEVE) MPEG-5 EVC encoder wrapper. The xeve-equivalent options or values are listed in parentheses for easy migration.</p>
<p>This encoder requires the presence of the libxeve headers and library during configuration. You need to explicitly configure the build with <b>--enable-libxeve</b>.</p>

<p>Many libxeve encoder options are mapped to FFmpeg global codec options, while unique encoder options are provided through private options. Additionally the xeve-params private options allows one to pass a list of key=value tuples as accepted by the libxeve &quot;parse_xeve_params&quot; function.</p>
<p>The xeve project website is at &lt;<b>https://github.com/mpeg5/xeve</b>&gt;.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libxeve wrapper. The xeve-equivalent options or values are listed in parentheses for easy migration.</p>

<p>To reduce the duplication of documentation, only the private options and some others requiring special attention are documented here. For the documentation of the undocumented generic options, see <b>the Codec Options chapter</b>.</p>

<p>To get a more accurate and extensive documentation of the libxeve options, invoke the command &quot;xeve_app --help&quot; or consult the libxeve documentation.</p>
<dl> 
<dt><b>b (</b><i>bitrate</i><b>)</b></dt> 
<dd>Set target video bitrate in bits/s. Note that FFmpeg's b option is expressed in bits/s, while xeve's bitrate is in kilobits/s.</dd> 
<dt><b>bf (</b><i>bframes</i><b>)</b></dt> 
<dd>Set the maximum number of B frames (1,3,7,15).</dd> 
<dt><b>g (</b><i>keyint</i><b>)</b></dt> 
<dd>Set the GOP size (I-picture period).</dd> 
<dt><b>preset (</b><i>preset</i><b>)</b></dt> 
<dd>Set the xeve preset. Set the encoder preset value to determine encoding speed [fast, medium, slow, placebo]</dd> 
<dt><b>tune (</b><i>tune</i><b>)</b></dt> 
<dd>Set the encoder tune parameter [psnr, zerolatency]</dd> 
<dt><b>profile (</b><i>profile</i><b>)</b></dt> 
<dd>Set the encoder profile [0: baseline; 1: main]</dd> 
<dt><b>crf (</b><i>crf</i><b>)</b></dt> 
<dd>Set the quality for constant quality mode. Constant rate factor &lt;10..49&gt; [default: 32]</dd> 
<dt><b>qp (</b><i>qp</i><b>)</b></dt> 
<dd>Set constant quantization rate control method parameter. Quantization parameter qp &lt;0..51&gt; [default: 32]</dd> 
<dt><b>threads (</b><i>threads</i><b>)</b></dt> 
<dd>Force to use a specific number of threads</dd>
</dl> <h3>libxvid</h3>
<p>Xvid MPEG-4 Part 2 encoder wrapper.</p>
<p>This encoder requires the presence of the libxvidcore headers and library during configuration. You need to explicitly configure the build with &quot;--enable-libxvid --enable-gpl&quot;.</p>
<p>The native &quot;mpeg4&quot; encoder supports the MPEG-4 Part 2 format, so users can encode to this format without this library.</p>
<p><i>Options</i></p>
<p>The following options are supported by the libxvid wrapper. Some of the following options are listed but are not documented, and correspond to shared codec options. See <b>the Codec</b> <b>Options chapter</b> for their documentation. The other shared options which are not listed have no effect for the libxvid encoder.</p>
<dl> 
<dt><b>b</b></dt> 
 
<dt><b>g</b></dt> 
 
<dt><b>qmin</b></dt> 
 
<dt><b>qmax</b></dt> 
 
<dt><b>mpeg_quant</b></dt> 
 
<dt><b>threads</b></dt> 
 
<dt><b>bf</b></dt> 
 
<dt><b>b_qfactor</b></dt> 
 
<dt><b>b_qoffset</b></dt> 
 
<dt><b>flags</b></dt> 
<dd>Set specific encoding flags. Possible values:</dd>
</dl> <dl> 
<dt><b>mv4</b></dt> 
<dd>Use four motion vector by macroblock.</dd> 
<dt><b>aic</b></dt> 
<dd>Enable high quality AC prediction.</dd> 
<dt><b>gray</b></dt> 
<dd>Only encode grayscale.</dd> 
<dt><b>qpel</b></dt> 
<dd>Enable quarter-pixel motion compensation.</dd> 
<dt><b>cgop</b></dt> 
<dd>Enable closed GOP.</dd> 
<dt><b>global_header</b></dt> 
<dd>Place global headers in extradata instead of every keyframe.</dd>
</dl> 
<dl> 
<dt><b>gmc</b></dt> 
<dd>Enable the use of global motion compensation (GMC). Default is 0 (disabled).</dd> 
<dt><b>me_quality</b></dt> 
<dd>Set motion estimation quality level. Possible values in decreasing order of speed and increasing order of quality:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Use no motion estimation (default).</dd> 
<dt><b>1, 2</b></dt> 
<dd>Enable advanced diamond zonal search for 16x16 blocks and half-pixel refinement for 16x16 blocks.</dd> 
<dt><b>3, 4</b></dt> 
<dd>Enable all of the things described above, plus advanced diamond zonal search for 8x8 blocks and half-pixel refinement for 8x8 blocks, also enable motion estimation on chroma planes for P and B-frames.</dd> 
<dt><b>5, 6</b></dt> 
<dd>Enable all of the things described above, plus extended 16x16 and 8x8 blocks search.</dd>
</dl> 
<dl> 
<dt><b>mbd</b></dt> 
<dd>Set macroblock decision algorithm. Possible values in the increasing order of quality:</dd>
</dl> <dl> 
<dt><b>simple</b></dt> 
<dd>Use macroblock comparing function algorithm (default).</dd> 
<dt><b>bits</b></dt> 
<dd>Enable rate distortion-based half pixel and quarter pixel refinement for 16x16 blocks.</dd> 
<dt><b>rd</b></dt> 
<dd>Enable all of the things described above, plus rate distortion-based half pixel and quarter pixel refinement for 8x8 blocks, and rate distortion-based search using square pattern.</dd>
</dl> 
<dl> 
<dt><b>lumi_aq</b></dt> 
<dd>Enable lumi masking adaptive quantization when set to 1. Default is 0 (disabled).</dd> 
<dt><b>variance_aq</b></dt> 
<dd>Enable variance adaptive quantization when set to 1. Default is 0 (disabled). <p>When combined with <b>lumi_aq</b>, the resulting quality will not be better than any of the two specified individually. In other words, the resulting quality will be the worse one of the two effects.</p> </dd> 
<dt><b>trellis</b></dt> 
<dd>Set rate-distortion optimal quantization.</dd> 
<dt><b>ssim</b></dt> 
<dd>Set structural similarity (SSIM) displaying method. Possible values:</dd>
</dl> <dl> 
<dt><b>off</b></dt> 
<dd>Disable displaying of SSIM information.</dd> 
<dt><b>avg</b></dt> 
<dd>Output average SSIM at the end of encoding to stdout. The format of showing the average SSIM is:  <pre>        Average SSIM: %f
    </pre> <p>For users who are not familiar with C, %f means a float number, or a decimal (e.g. 0.939232).</p> </dd> 
<dt><b>frame</b></dt> 
<dd>Output both per-frame SSIM data during encoding and average SSIM at the end of encoding to stdout. The format of per-frame information is:  <pre>               SSIM: avg: %1.3f min: %1.3f max: %1.3f
    </pre> <p>For users who are not familiar with C, %1.3f means a float number rounded to 3 digits after the dot (e.g. 0.932).</p> </dd>
</dl> 
<dl> 
<dt><b>ssim_acc</b></dt> 
<dd>Set SSIM accuracy. Valid options are integers within the range of 0-4, while 0 gives the most accurate result and 4 computes the fastest.</dd>
</dl> <h3>MediaCodec</h3>
<p>MediaCodec encoder wrapper enables hardware-accelerated video encoding on Android device. It supports H.264, H.265 (HEVC), VP8, VP9, MPEG-4, and AV1 encoding (whether works or not is device dependent).</p>
<p>Android provides two sets of APIs: Java MediaCodec and NDK MediaCodec. The MediaCodec encoder wrapper supports both. Note that the NDK MediaCodec API operates without requiring JVM, but may fail to function outside the JVM environment due to dependencies on system framework services, particularly after Android 15.</p>
<dl> 
<dt><b>ndk_codec</b> <i>boolean</i></dt> 
<dd>Use the NDK-based MediaCodec API instead of the Java API. Enabled by default if av_jni_get_java_vm() return NULL.</dd> 
<dt><b>ndk_async</b> <i>boolean</i></dt> 
<dd>Use NDK MediaCodec in async mode. Async mode has less overhead than poll in a loop in sync mode. The drawback of async mode is AV_CODEC_FLAG_GLOBAL_HEADER doesn't work (use extract_extradata bsf when necessary). It doesn't work and will be disabled automatically on devices below Android 8.0.</dd> 
<dt><b>codec_name</b> <i>string</i></dt> 
<dd>A codec type can have multiple implementations on a single device, this option specify which backend to use (via MediaCodec createCodecByName API). It's NULL by default, and encoder is created by createEncoderByType.</dd> 
<dt><b>bitrate_mode</b> <i>integer</i></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>cq</b></dt> 
<dd>Constant quality mode</dd> 
<dt><b>vbr</b></dt> 
<dd>Variable bitrate mode</dd> 
<dt><b>cbr</b></dt> 
<dd>Constant bitrate mode</dd> 
<dt><b>cbr_fd</b></dt> 
<dd>Constant bitrate mode with frame drops</dd>
</dl> 
<dl> 
<dt><b>pts_as_dts</b> <i>boolean</i></dt> 
<dd>Use PTS as DTS. This is a workaround since MediaCodec API doesn't provide decoding timestamp. It is enabled automatically if B frame is 0.</dd> 
<dt><b>operating_rate</b> <i>integer</i></dt> 
<dd>The desired operating rate that the codec will need to operate at, zero for unspecified. This is used for cases like high-speed/slow-motion video capture, where the video encoder format contains the target playback rate (e.g. 30fps), but the component must be able to handle the high operating capture rate (e.g. 240fps). This rate will be used by codec for resource planning and setting the operating points.</dd> 
<dt><b>qp_i_min</b> <i>integer</i></dt> 
<dd>Minimum quantization parameter for I frame.</dd> 
<dt><b>qp_p_min</b> <i>integer</i></dt> 
<dd>Minimum quantization parameter for P frame.</dd> 
<dt><b>qp_b_min</b> <i>integer</i></dt> 
<dd>Minimum quantization parameter for B frame.</dd> 
<dt><b>qp_i_max</b> <i>integer</i></dt> 
<dd>Maximum quantization parameter for I frame.</dd> 
<dt><b>qp_p_max</b> <i>integer</i></dt> 
<dd>Maximum quantization parameter for P frame.</dd> 
<dt><b>qp_b_max</b> <i>integer</i></dt> 
<dd>Maximum quantization parameter for B frame.</dd>
</dl> <h3>MediaFoundation</h3>
<p>The following wrappers for encoders in the MediaFoundation framework are available:</p>
<dl> 
<dt>*&lt;h264_mf&gt;</dt> 
 
<dt>*&lt;hevc_mf&gt;</dt> 
 
<dt>*&lt;av1_mf&gt;</dt> 

</dl>
<p>These support both software and hardware encoding.</p>
<p>Video encoders can take input in either of nv12 or yuv420p form (some encoders support both, some support only either - in practice, nv12 is the safer choice, especially among HW encoders).</p>
<p>Hardware-accelerated encoding requires D3D11, including hardware scaling capabilities through the scale_d3d11 filter.</p>
<p>To list all available options for the MediaFoundation encoders, use: <b>ffmpeg -h encoder=&lt;encoder&gt;</b> e.g. <b>ffmpeg -h encoder=h264_mf</b></p>
<p><i>Options</i></p>
<dl> 
<dt><b>rate_control</b></dt> 
<dd>Select rate control mode. Available modes:</dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Default mode</dd> 
<dt><b>cbr</b></dt> 
<dd>CBR mode</dd> 
<dt><b>pc_vbr</b></dt> 
<dd>Peak constrained VBR mode</dd> 
<dt><b>u_vbr</b></dt> 
<dd>Unconstrained VBR mode</dd> 
<dt><b>quality</b></dt> 
<dd>Quality mode</dd> 
<dt><b>ld_vbr</b></dt> 
<dd>Low delay VBR mode (requires Windows 8+)</dd> 
<dt><b>g_vbr</b></dt> 
<dd>Global VBR mode (requires Windows 8+)</dd> 
<dt><b>gld_vbr</b></dt> 
<dd>Global low delay VBR mode (requires Windows 8+)</dd>
</dl> 
<dl> 
<dt><b>scenario</b></dt> 
<dd>Select usage scenario. Available scenarios:</dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Default scenario</dd> 
<dt><b>display_remoting</b></dt> 
<dd>Display remoting scenario</dd> 
<dt><b>video_conference</b></dt> 
<dd>Video conference scenario</dd> 
<dt><b>archive</b></dt> 
<dd>Archive scenario</dd> 
<dt><b>live_streaming</b></dt> 
<dd>Live streaming scenario</dd> 
<dt><b>camera_record</b></dt> 
<dd>Camera record scenario</dd> 
<dt><b>display_remoting_with_feature_map</b></dt> 
<dd>Display remoting with feature map scenario</dd>
</dl> 
<dl> 
<dt><b>quality</b></dt> 
<dd>Set encoding quality (0-100). -1 means default quality.</dd> 
<dt><b>hw_encoding</b></dt> 
<dd>Force hardware encoding (0-1). Default is 0 (disabled).</dd>
</dl>
<p><i>Examples</i></p>
<p>Hardware encoding:</p>

<pre>        ffmpeg -i input.mp4 -c:v h264_mf -hw_encoding 1 output.mp4
</pre>
<p>Hardware-accelerated decoding with hardware encoding:</p>

<pre>        ffmpeg -hwaccel d3d11va -i input.mp4 -c:v h264_mf -hw_encoding 1 output.mp4
</pre>
<p>Hardware-accelerated decoding, HW scaling and encoding with quality setting:</p>

<pre>        ffmpeg -hwaccel d3d11va -hwaccel_output_format d3d11 -i input.mp4 -vf scale_d3d11=1920:1080 -c:v hevc_mf -hw_encoding 1 -quality 80 output.mp4
</pre> <h3>Microsoft RLE</h3>
<p>Microsoft RLE aka MSRLE encoder. Only 8-bit palette mode supported. Compatible with Windows 3.1 and Windows 95.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>g</b> <i>integer</i></dt> 
<dd>Keyframe interval. A keyframe is inserted at least every &quot;-g&quot; frames, sometimes sooner.</dd>
</dl> <h3>mpeg2</h3>
<p>MPEG-2 video encoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>profile</b></dt> 
<dd>Select the mpeg2 profile to encode:</dd>
</dl> <dl> 
<dt><b>422</b></dt> 
 
<dt><b>high</b></dt> 
 
<dt><b>ss</b></dt> 
<dd>Spatially Scalable</dd> 
<dt><b>snr</b></dt> 
<dd>SNR Scalable</dd> 
<dt><b>main</b></dt> 
 
<dt><b>simple</b></dt> 

</dl> 
<dl> 
<dt><b>level</b></dt> 
<dd>Select the mpeg2 level to encode:</dd>
</dl> <dl> 
<dt><b>high</b></dt> 
 
<dt><b>high1440</b></dt> 
 
<dt><b>main</b></dt> 
 
<dt><b>low</b></dt> 

</dl> 
<dl> 
<dt><b>seq_disp_ext</b> <i>integer</i></dt> 
<dd>Specifies if the encoder should write a sequence_display_extension to the output.</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
 
<dt><b>auto</b></dt> 
<dd>Decide automatically to write it or not (this is the default) by checking if the data to be written is different from the default or unspecified values.</dd> 
<dt><b>0</b></dt> 
 
<dt><b>never</b></dt> 
<dd>Never write it.</dd> 
<dt><b>1</b></dt> 
 
<dt><b>always</b></dt> 
<dd>Always write it.</dd>
</dl> 
<dl> 
<dt><b>video_format</b> <i>integer</i></dt> 
<dd>Specifies the video_format written into the sequence display extension indicating the source of the video pictures. The default is <b>unspecified</b>, can be <b>component</b>, <b>pal</b>, <b>ntsc</b>, <b>secam</b> or <b>mac</b>. For maximum compatibility, use <b>component</b>.</dd> 
<dt><b>a53cc</b> <i>boolean</i></dt> 
<dd>Import closed captions (which must be ATSC compatible format) into output. Default is 1 (on).</dd>
</dl> <h3>png</h3>
<p>PNG image encoder.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>compression_level</b></dt> 
<dd>Sets the compression level, from 0 to 9(default)</dd>
</dl>
<p><i>Private options</i></p>
<dl> 
<dt><b>dpi</b> <i>integer</i></dt> 
<dd>Set physical density of pixels, in dots per inch, unset by default</dd> 
<dt><b>dpm</b> <i>integer</i></dt> 
<dd>Set physical density of pixels, in dots per meter, unset by default</dd> 
<dt><b>pred</b> <i>method</i></dt> 
<dd>Set prediction method (none, sub, up, avg, paeth, mixed), default is paeth</dd>
</dl> <h3>ProRes</h3>
<p>Apple ProRes encoder.</p>
<p>FFmpeg contains 2 ProRes encoders, the prores-aw and prores-ks encoder. The used encoder can be chosen with the &quot;-vcodec&quot; option.</p>
<p><i>Private Options for prores-ks</i></p>
<dl> 
<dt><b>profile</b> <i>integer</i></dt> 
<dd>Select the ProRes profile to encode</dd>
</dl> <dl> 
<dt><b>proxy</b></dt> 
 
<dt><b>lt</b></dt> 
 
<dt><b>standard</b></dt> 
 
<dt><b>hq</b></dt> 
 
<dt><b>4444</b></dt> 
 
<dt><b>4444xq</b></dt> 

</dl> 
<dl> 
<dt><b>quant_mat</b> <i>integer</i></dt> 
<dd>Select quantization matrix.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
 
<dt><b>default</b></dt> 
 
<dt><b>proxy</b></dt> 
 
<dt><b>lt</b></dt> 
 
<dt><b>standard</b></dt> 
 
<dt><b>hq</b></dt> 

</dl> <p>If set to <i>auto</i>, the matrix matching the profile will be picked. If not set, the matrix providing the highest quality, <i>default</i>, will be picked.</p> <dl> 
<dt><b>bits_per_mb</b> <i>integer</i></dt> 
<dd>How many bits to allot for coding one macroblock. Different profiles use between 200 and 2400 bits per macroblock, the maximum is 8000.</dd> 
<dt><b>mbs_per_slice</b> <i>integer</i></dt> 
<dd>Number of macroblocks in each slice (1-8); the default value (8) should be good in almost all situations.</dd> 
<dt><b>vendor</b> <i>string</i></dt> 
<dd>Override the 4-byte vendor ID. A custom vendor ID like <i>apl0</i> would claim the stream was produced by the Apple encoder.</dd> 
<dt><b>alpha_bits</b> <i>integer</i></dt> 
<dd>Specify number of bits for alpha component. Possible values are <i>0</i>, <i>8</i> and <i>16</i>. Use <i>0</i> to disable alpha plane coding.</dd>
</dl>
<p><i>Speed considerations</i></p>
<p>In the default mode of operation the encoder has to honor frame constraints (i.e. not produce frames with size bigger than requested) while still making output picture as good as possible. A frame containing a lot of small details is harder to compress and the encoder would spend more time searching for appropriate quantizers for each slice.</p>
<p>Setting a higher <b>bits_per_mb</b> limit will improve the speed.</p>
<p>For the fastest encoding speed set the <b>qscale</b> parameter (4 is the recommended value) and do not set a size constraint.</p> <h3>QSV Encoders</h3>
<p>The family of Intel QuickSync Video encoders (MPEG-2, H.264, HEVC, JPEG/MJPEG, VP9, AV1)</p>
<p><i>Ratecontrol Method</i></p>
<p>The ratecontrol method is selected as follows:</p>
<dl> 
<dt>•</dt> 
<dd>When <b>global_quality</b> is specified, a quality-based mode is used. Specifically this means either</dd>
</dl> <ul> <li><i>CQP</i> - constant quantizer scale, when the <b>qscale</b> codec flag is also set (the <b>-qscale</b> ffmpeg option).</li> <li><i>LA_ICQ</i> - intelligent constant quality with lookahead, when the <b>look_ahead</b> option is also set.</li> <li><i>ICQ</i> -- intelligent constant quality otherwise. For the ICQ modes, global quality range is 1 to 51, with 1 being the best quality.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Otherwise when the desired average bitrate is specified with the <b>b</b> option, a bitrate-based mode is used.</dd>
</dl> <ul> <li><i>LA</i> - VBR with lookahead, when the <b>look_ahead</b> option is specified.</li> <li><i>VCM</i> - video conferencing mode, when the <b>vcm</b> option is set.</li> <li><i>CBR</i> - constant bitrate, when <b>maxrate</b> is specified and equal to the average bitrate.</li> <li><i>VBR</i> - variable bitrate, when <b>maxrate</b> is specified, but is higher than the average bitrate.</li> <li><i>AVBR</i> - average VBR mode, when <b>maxrate</b> is not specified, both <b>avbr_accuracy</b> and <b>avbr_convergence</b> are set to non-zero. This mode is available for H264 and HEVC on Windows.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Otherwise the default ratecontrol method <i>CQP</i> is used.</dd>
</dl>
<p>Note that depending on your system, a different mode than the one you specified may be selected by the encoder. Set the verbosity level to <i>verbose</i> or higher to see the actual settings used by the QSV runtime.</p>
<p><i>Global Options -&gt; MSDK Options</i></p>
<p>Additional libavcodec global options are mapped to MSDK options as follows:</p>
<ul> <li><b>g/gop_size</b> -&gt; <b>GopPicSize</b></li> <li><b>bf/max_b_frames</b>+1 -&gt; <b>GopRefDist</b></li> <li><b>rc_init_occupancy/rc_initial_buffer_occupancy</b> -&gt; <b>InitialDelayInKB</b></li> <li><b>slices</b> -&gt; <b>NumSlice</b></li> <li><b>refs</b> -&gt; <b>NumRefFrame</b></li> <li><b>b_strategy/b_frame_strategy</b> -&gt; <b>BRefType</b></li> <li><b>cgop/CLOSED_GOP</b> codec flag -&gt; <b>GopOptFlag</b></li> <li>For the <i>CQP</i> mode, the <b>i_qfactor/i_qoffset</b> and <b>b_qfactor/b_qoffset</b> set the difference between <i>QPP</i> and <i>QPI</i>, and <i>QPP</i> and <i>QPB</i> respectively.</li> <li>Setting the <b>coder</b> option to the value <i>vlc</i> will make the H.264 encoder use CAVLC instead of CABAC.</li>
</ul>
<p><i>Common Options</i></p>
<p>Following options are used by all qsv encoders.</p>
<dl> 
<dt><i>async_depth</i></dt> 
<dd>Specifies how many asynchronous operations an application performs before the application explicitly synchronizes the result. If zero, the value is not specified.</dd> 
<dt><i>preset</i></dt> 
<dd>This option itemizes a range of choices from veryfast (best speed) to veryslow (best quality).</dd>
</dl> <dl> 
<dt><b>veryfast</b></dt> 
 
<dt><b>faster</b></dt> 
 
<dt><b>fast</b></dt> 
 
<dt><b>medium</b></dt> 
 
<dt><b>slow</b></dt> 
 
<dt><b>slower</b></dt> 
 
<dt><b>veryslow</b></dt> 

</dl> 
<dl> 
<dt><i>forced_idr</i></dt> 
<dd>Forcing I frames as IDR frames.</dd> 
<dt><i>low_power</i></dt> 
<dd>For encoders set this flag to ON to reduce power consumption and GPU usage.</dd>
</dl>
<p><i>Runtime Options</i></p>
<p>Following options can be used during qsv encoding.</p>
<dl> 
<dt><i>global_quality</i></dt> 
 
<dt><i>i_quant_factor</i></dt> 
 
<dt><i>i_quant_offset</i></dt> 
 
<dt><i>b_quant_factor</i></dt> 
 
<dt><i>b_quant_offset</i></dt> 
<dd>Supported in h264_qsv and hevc_qsv. Change these value to reset qsv codec's qp configuration.</dd> 
<dt><i>max_frame_size</i></dt> 
<dd>Supported in h264_qsv and hevc_qsv. Change this value to reset qsv codec's MaxFrameSize configuration.</dd> 
<dt><i>gop_size</i></dt> 
<dd>Change this value to reset qsv codec's gop configuration.</dd> 
<dt><i>int_ref_type</i></dt> 
 
<dt><i>int_ref_cycle_size</i></dt> 
 
<dt><i>int_ref_qp_delta</i></dt> 
 
<dt><i>int_ref_cycle_dist</i></dt> 
<dd>Supported in h264_qsv and hevc_qsv. Change these value to reset qsv codec's Intra Refresh configuration.</dd> 
<dt><i>qmax</i></dt> 
 
<dt><i>qmin</i></dt> 
 
<dt><i>max_qp_i</i></dt> 
 
<dt><i>min_qp_i</i></dt> 
 
<dt><i>max_qp_p</i></dt> 
 
<dt><i>min_qp_p</i></dt> 
 
<dt><i>max_qp_b</i></dt> 
 
<dt><i>min_qp_b</i></dt> 
<dd>Supported in h264_qsv. Change these value to reset qsv codec's max/min qp configuration.</dd> 
<dt><i>low_delay_brc</i></dt> 
<dd>Supported in h264_qsv, hevc_qsv and av1_qsv. Change this value to reset qsv codec's low_delay_brc configuration.</dd> 
<dt><i>framerate</i></dt> 
<dd>Change this value to reset qsv codec's framerate configuration.</dd> 
<dt><i>bit_rate</i></dt> 
 
<dt><i>rc_buffer_size</i></dt> 
 
<dt><i>rc_initial_buffer_occupancy</i></dt> 
 
<dt><i>rc_max_rate</i></dt> 
<dd>Change these value to reset qsv codec's bitrate control configuration.</dd> 
<dt><i>pic_timing_sei</i></dt> 
<dd>Supported in h264_qsv and hevc_qsv. Change this value to reset qsv codec's pic_timing_sei configuration.</dd> 
<dt><i>qsv_params</i></dt> 
<dd>Set QSV encoder parameters as a colon-separated list of key-value pairs. <p>The <b>qsv_params</b> should be formatted as &quot;key1=value1:key2=value2:...&quot;.</p> <p>These parameters are passed directly to the underlying Intel Quick Sync Video (QSV) encoder using the MFXSetParameter function.</p> <p>Example:</p>  <pre>        ffmpeg -i input.mp4 -c:v h264_qsv -qsv_params &quot;CodingOption1=1:CodingOption2=2&quot; output.mp4
    </pre> <p>This option allows fine-grained control over various encoder-specific settings provided by the QSV encoder.</p> </dd>
</dl>
<p><i>H264 options</i></p>
<p>These options are used by h264_qsv</p>
<dl> 
<dt><i>extbrc</i></dt> 
<dd>Extended bitrate control.</dd> 
<dt><i>recovery_point_sei</i></dt> 
<dd>Set this flag to insert the recovery point SEI message at the beginning of every intra refresh cycle.</dd> 
<dt><i>rdo</i></dt> 
<dd>Enable rate distortion optimization.</dd> 
<dt><i>max_frame_size</i></dt> 
<dd>Maximum encoded frame size in bytes.</dd> 
<dt><i>max_frame_size_i</i></dt> 
<dd>Maximum encoded frame size for I frames in bytes. If this value is set as larger than zero, then for I frames the value set by max_frame_size is ignored.</dd> 
<dt><i>max_frame_size_p</i></dt> 
<dd>Maximum encoded frame size for P frames in bytes. If this value is set as larger than zero, then for P frames the value set by max_frame_size is ignored.</dd> 
<dt><i>max_slice_size</i></dt> 
<dd>Maximum encoded slice size in bytes.</dd> 
<dt><i>bitrate_limit</i></dt> 
<dd>Toggle bitrate limitations. Modifies bitrate to be in the range imposed by the QSV encoder. Setting this flag off may lead to violation of HRD conformance. Mind that specifying bitrate below the QSV encoder range might significantly affect quality. If on this option takes effect in non CQP modes: if bitrate is not in the range imposed by the QSV encoder, it will be changed to be in the range.</dd> 
<dt><i>mbbrc</i></dt> 
<dd>Setting this flag enables macroblock level bitrate control that generally improves subjective visual quality. Enabling this flag may have negative impact on performance and objective visual quality metric.</dd> 
<dt><i>low_delay_brc</i></dt> 
<dd>Setting this flag turns on or off LowDelayBRC feature in qsv plugin, which provides more accurate bitrate control to minimize the variance of bitstream size frame by frame. Value: -1-default 0-off 1-on</dd> 
<dt><i>adaptive_i</i></dt> 
<dd>This flag controls insertion of I frames by the QSV encoder. Turn ON this flag to allow changing of frame type from P and B to I.</dd> 
<dt><i>adaptive_b</i></dt> 
<dd>This flag controls changing of frame type from B to P.</dd> 
<dt><i>p_strategy</i></dt> 
<dd>Enable P-pyramid: 0-default 1-simple 2-pyramid(bf need to be set to 0).</dd> 
<dt><i>b_strategy</i></dt> 
<dd>This option controls usage of B frames as reference.</dd> 
<dt><i>dblk_idc</i></dt> 
<dd>This option disable deblocking. It has value in range 0~2.</dd> 
<dt><i>cavlc</i></dt> 
<dd>If set, CAVLC is used; if unset, CABAC is used for encoding.</dd> 
<dt><i>vcm</i></dt> 
<dd>Video conferencing mode, please see ratecontrol method.</dd> 
<dt><i>idr_interval</i></dt> 
<dd>Distance (in I-frames) between IDR frames.</dd> 
<dt><i>pic_timing_sei</i></dt> 
<dd>Insert picture timing SEI with pic_struct_syntax element.</dd> 
<dt><i>single_sei_nal_unit</i></dt> 
<dd>Put all the SEI messages into one NALU.</dd> 
<dt><i>max_dec_frame_buffering</i></dt> 
<dd>Maximum number of frames buffered in the DPB.</dd> 
<dt><i>look_ahead</i></dt> 
<dd>Use VBR algorithm with look ahead.</dd> 
<dt><i>look_ahead_depth</i></dt> 
<dd>Depth of look ahead in number frames.</dd> 
<dt><i>look_ahead_downsampling</i></dt> 
<dd>Downscaling factor for the frames saved for the lookahead analysis.</dd>
</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>auto</b></dt> 
 
<dt><b>off</b></dt> 
 
<dt><b>2x</b></dt> 
 
<dt><b>4x</b></dt> 

</dl> 
<dl> 
<dt><i>int_ref_type</i></dt> 
<dd>Specifies intra refresh type. The major goal of intra refresh is improvement of error resilience without significant impact on encoded bitstream size caused by I frames. The SDK encoder achieves this by encoding part of each frame in refresh cycle using intra MBs. <i>none</i> means no refresh. <i>vertical</i> means vertical refresh, by column of MBs. <i>horizontal</i> means horizontal refresh, by rows of MBs. <i>slice</i> means horizontal refresh by slices without overlapping. In case of <i>slice</i>, in_ref_cycle_size is ignored. To enable intra refresh, B frame should be set to 0.</dd> 
<dt><i>int_ref_cycle_size</i></dt> 
<dd>Specifies number of pictures within refresh cycle starting from 2. 0 and 1 are invalid values.</dd> 
<dt><i>int_ref_qp_delta</i></dt> 
<dd>Specifies QP difference for inserted intra MBs. This is signed value in [-51, 51] range if target encoding bit-depth for luma samples is 8 and this range is [-63, 63] for 10 bit-depth or [-75, 75] for 12 bit-depth respectively.</dd> 
<dt><i>int_ref_cycle_dist</i></dt> 
<dd>Distance between the beginnings of the intra-refresh cycles in frames.</dd> 
<dt><i>profile</i></dt> 

</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>baseline</b></dt> 
 
<dt><b>main</b></dt> 
 
<dt><b>high</b></dt> 

</dl> 
<dl> 
<dt><i>a53cc</i></dt> 
<dd>Use A53 Closed Captions (if available).</dd> 
<dt><i>aud</i></dt> 
<dd>Insert the Access Unit Delimiter NAL.</dd> 
<dt><i>mfmode</i></dt> 
<dd>Multi-Frame Mode.</dd>
</dl> <dl> 
<dt><b>off</b></dt> 
 
<dt><b>auto</b></dt> 

</dl> 
<dl> 
<dt><i>repeat_pps</i></dt> 
<dd>Repeat pps for every frame.</dd> 
<dt><i>max_qp_i</i></dt> 
<dd>Maximum video quantizer scale for I frame.</dd> 
<dt><i>min_qp_i</i></dt> 
<dd>Minimum video quantizer scale for I frame.</dd> 
<dt><i>max_qp_p</i></dt> 
<dd>Maximum video quantizer scale for P frame.</dd> 
<dt><i>min_qp_p</i></dt> 
<dd>Minimum video quantizer scale for P frame.</dd> 
<dt><i>max_qp_b</i></dt> 
<dd>Maximum video quantizer scale for B frame.</dd> 
<dt><i>min_qp_b</i></dt> 
<dd>Minimum video quantizer scale for B frame.</dd> 
<dt><i>scenario</i></dt> 
<dd>Provides a hint to encoder about the scenario for the encoding session.</dd>
</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>displayremoting</b></dt> 
 
<dt><b>videoconference</b></dt> 
 
<dt><b>archive</b></dt> 
 
<dt><b>livestreaming</b></dt> 
 
<dt><b>cameracapture</b></dt> 
 
<dt><b>videosurveillance</b></dt> 
 
<dt><b>gamestreaming</b></dt> 
 
<dt><b>remotegaming</b></dt> 

</dl> 
<dl> 
<dt><i>avbr_accuracy</i></dt> 
<dd>Accuracy of the AVBR ratecontrol (unit of tenth of percent).</dd> 
<dt><i>avbr_convergence</i></dt> 
<dd>Convergence of the AVBR ratecontrol (unit of 100 frames) <p>The parameters <i>avbr_accuracy</i> and <i>avbr_convergence</i> are for the average variable bitrate control (AVBR) algorithm. The algorithm focuses on overall encoding quality while meeting the specified bitrate, <i>target_bitrate</i>, within the accuracy range <i>avbr_accuracy</i>, after a <i>avbr_Convergence</i> period. This method does not follow HRD and the instant bitrate is not capped or padded.</p> </dd> 
<dt><i>skip_frame</i></dt> 
<dd>Use per-frame metadata &quot;qsv_skip_frame&quot; to skip frame when encoding. This option defines the usage of this metadata.</dd>
</dl> <dl> 
<dt><b>no_skip</b></dt> 
<dd>Frame skipping is disabled.</dd> 
<dt><b>insert_dummy</b></dt> 
<dd>Encoder inserts into bitstream frame where all macroblocks are encoded as skipped.</dd> 
<dt><b>insert_nothing</b></dt> 
<dd>Similar to insert_dummy, but encoder inserts nothing into bitstream. The skipped frames are still used in brc. For example, gop still include skipped frames, and the frames after skipped frames will be larger in size.</dd> 
<dt><b>brc_only</b></dt> 
<dd>skip_frame metadata indicates the number of missed frames before the current frame.</dd>
</dl> 
<p><i>HEVC Options</i></p>
<p>These options are used by hevc_qsv</p>
<dl> 
<dt><i>extbrc</i></dt> 
<dd>Extended bitrate control.</dd> 
<dt><i>recovery_point_sei</i></dt> 
<dd>Set this flag to insert the recovery point SEI message at the beginning of every intra refresh cycle.</dd> 
<dt><i>rdo</i></dt> 
<dd>Enable rate distortion optimization.</dd> 
<dt><i>max_frame_size</i></dt> 
<dd>Maximum encoded frame size in bytes.</dd> 
<dt><i>max_frame_size_i</i></dt> 
<dd>Maximum encoded frame size for I frames in bytes. If this value is set as larger than zero, then for I frames the value set by max_frame_size is ignored.</dd> 
<dt><i>max_frame_size_p</i></dt> 
<dd>Maximum encoded frame size for P frames in bytes. If this value is set as larger than zero, then for P frames the value set by max_frame_size is ignored.</dd> 
<dt><i>max_slice_size</i></dt> 
<dd>Maximum encoded slice size in bytes.</dd> 
<dt><i>mbbrc</i></dt> 
<dd>Setting this flag enables macroblock level bitrate control that generally improves subjective visual quality. Enabling this flag may have negative impact on performance and objective visual quality metric.</dd> 
<dt><i>low_delay_brc</i></dt> 
<dd>Setting this flag turns on or off LowDelayBRC feature in qsv plugin, which provides more accurate bitrate control to minimize the variance of bitstream size frame by frame. Value: -1-default 0-off 1-on</dd> 
<dt><i>adaptive_i</i></dt> 
<dd>This flag controls insertion of I frames by the QSV encoder. Turn ON this flag to allow changing of frame type from P and B to I.</dd> 
<dt><i>adaptive_b</i></dt> 
<dd>This flag controls changing of frame type from B to P.</dd> 
<dt><i>p_strategy</i></dt> 
<dd>Enable P-pyramid: 0-default 1-simple 2-pyramid(bf need to be set to 0).</dd> 
<dt><i>b_strategy</i></dt> 
<dd>This option controls usage of B frames as reference.</dd> 
<dt><i>dblk_idc</i></dt> 
<dd>This option disable deblocking. It has value in range 0~2.</dd> 
<dt><i>idr_interval</i></dt> 
<dd>Distance (in I-frames) between IDR frames.</dd>
</dl> <dl> 
<dt><b>begin_only</b></dt> 
<dd>Output an IDR-frame only at the beginning of the stream.</dd>
</dl> 
<dl> 
<dt><i>load_plugin</i></dt> 
<dd>A user plugin to load in an internal session.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
 
<dt><b>hevc_sw</b></dt> 
 
<dt><b>hevc_hw</b></dt> 

</dl> 
<dl> 
<dt><i>load_plugins</i></dt> 
<dd>A :-separate list of hexadecimal plugin UIDs to load in an internal session.</dd> 
<dt><i>look_ahead_depth</i></dt> 
<dd>Depth of look ahead in number frames, available when extbrc option is enabled.</dd> 
<dt><i>profile</i></dt> 
<dd>Set the encoding profile (scc requires libmfx &gt;= 1.32).</dd>
</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>main</b></dt> 
 
<dt><b>main10</b></dt> 
 
<dt><b>mainsp</b></dt> 
 
<dt><b>rext</b></dt> 
 
<dt><b>scc</b></dt> 

</dl> 
<dl> 
<dt><i>tier</i></dt> 
<dd>Set the encoding tier (only level &gt;= 4 can support high tier). This option only takes effect when the level option is specified.</dd>
</dl> <dl> 
<dt><b>main</b></dt> 
 
<dt><b>high</b></dt> 

</dl> 
<dl> 
<dt><i>gpb</i></dt> 
<dd>1: GPB (generalized P/B frame) <p>0: regular P frame.</p> </dd> 
<dt><i>tile_cols</i></dt> 
<dd>Number of columns for tiled encoding.</dd> 
<dt><i>tile_rows</i></dt> 
<dd>Number of rows for tiled encoding.</dd> 
<dt><i>aud</i></dt> 
<dd>Insert the Access Unit Delimiter NAL.</dd> 
<dt><i>pic_timing_sei</i></dt> 
<dd>Insert picture timing SEI with pic_struct_syntax element.</dd> 
<dt><i>transform_skip</i></dt> 
<dd>Turn this option ON to enable transformskip. It is supported on platform equal or newer than ICL.</dd> 
<dt><i>int_ref_type</i></dt> 
<dd>Specifies intra refresh type. The major goal of intra refresh is improvement of error resilience without significant impact on encoded bitstream size caused by I frames. The SDK encoder achieves this by encoding part of each frame in refresh cycle using intra MBs. <i>none</i> means no refresh. <i>vertical</i> means vertical refresh, by column of MBs. <i>horizontal</i> means horizontal refresh, by rows of MBs. <i>slice</i> means horizontal refresh by slices without overlapping. In case of <i>slice</i>, in_ref_cycle_size is ignored. To enable intra refresh, B frame should be set to 0.</dd> 
<dt><i>int_ref_cycle_size</i></dt> 
<dd>Specifies number of pictures within refresh cycle starting from 2. 0 and 1 are invalid values.</dd> 
<dt><i>int_ref_qp_delta</i></dt> 
<dd>Specifies QP difference for inserted intra MBs. This is signed value in [-51, 51] range if target encoding bit-depth for luma samples is 8 and this range is [-63, 63] for 10 bit-depth or [-75, 75] for 12 bit-depth respectively.</dd> 
<dt><i>int_ref_cycle_dist</i></dt> 
<dd>Distance between the beginnings of the intra-refresh cycles in frames.</dd> 
<dt><i>max_qp_i</i></dt> 
<dd>Maximum video quantizer scale for I frame.</dd> 
<dt><i>min_qp_i</i></dt> 
<dd>Minimum video quantizer scale for I frame.</dd> 
<dt><i>max_qp_p</i></dt> 
<dd>Maximum video quantizer scale for P frame.</dd> 
<dt><i>min_qp_p</i></dt> 
<dd>Minimum video quantizer scale for P frame.</dd> 
<dt><i>max_qp_b</i></dt> 
<dd>Maximum video quantizer scale for B frame.</dd> 
<dt><i>min_qp_b</i></dt> 
<dd>Minimum video quantizer scale for B frame.</dd> 
<dt><i>scenario</i></dt> 
<dd>Provides a hint to encoder about the scenario for the encoding session.</dd>
</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>displayremoting</b></dt> 
 
<dt><b>videoconference</b></dt> 
 
<dt><b>archive</b></dt> 
 
<dt><b>livestreaming</b></dt> 
 
<dt><b>cameracapture</b></dt> 
 
<dt><b>videosurveillance</b></dt> 
 
<dt><b>gamestreaming</b></dt> 
 
<dt><b>remotegaming</b></dt> 

</dl> 
<dl> 
<dt><i>avbr_accuracy</i></dt> 
<dd>Accuracy of the AVBR ratecontrol (unit of tenth of percent).</dd> 
<dt><i>avbr_convergence</i></dt> 
<dd>Convergence of the AVBR ratecontrol (unit of 100 frames) <p>The parameters <i>avbr_accuracy</i> and <i>avbr_convergence</i> are for the average variable bitrate control (AVBR) algorithm. The algorithm focuses on overall encoding quality while meeting the specified bitrate, <i>target_bitrate</i>, within the accuracy range <i>avbr_accuracy</i>, after a <i>avbr_Convergence</i> period. This method does not follow HRD and the instant bitrate is not capped or padded.</p> </dd> 
<dt><i>skip_frame</i></dt> 
<dd>Use per-frame metadata &quot;qsv_skip_frame&quot; to skip frame when encoding. This option defines the usage of this metadata.</dd>
</dl> <dl> 
<dt><b>no_skip</b></dt> 
<dd>Frame skipping is disabled.</dd> 
<dt><b>insert_dummy</b></dt> 
<dd>Encoder inserts into bitstream frame where all macroblocks are encoded as skipped.</dd> 
<dt><b>insert_nothing</b></dt> 
<dd>Similar to insert_dummy, but encoder inserts nothing into bitstream. The skipped frames are still used in brc. For example, gop still include skipped frames, and the frames after skipped frames will be larger in size.</dd> 
<dt><b>brc_only</b></dt> 
<dd>skip_frame metadata indicates the number of missed frames before the current frame.</dd>
</dl> 
<p><i>MPEG2 Options</i></p>
<p>These options are used by mpeg2_qsv</p>
<dl> 
<dt><i>profile</i></dt> 

</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>simple</b></dt> 
 
<dt><b>main</b></dt> 
 
<dt><b>high</b></dt> 

</dl> 
<p><i>VP9 Options</i></p>
<p>These options are used by vp9_qsv</p>
<dl> 
<dt><i>profile</i></dt> 

</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>profile0</b></dt> 
 
<dt><b>profile1</b></dt> 
 
<dt><b>profile2</b></dt> 
 
<dt><b>profile3</b></dt> 

</dl> 
<dl> 
<dt><i>tile_cols</i></dt> 
<dd>Number of columns for tiled encoding (requires libmfx &gt;= 1.29).</dd> 
<dt><i>tile_rows</i></dt> 
<dd>Number of rows for tiled encoding (requires libmfx &gt;= 1.29).</dd>
</dl>
<p><i>AV1 Options</i></p>
<p>These options are used by av1_qsv (requires libvpl).</p>
<dl> 
<dt><i>profile</i></dt> 

</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>main</b></dt> 

</dl> 
<dl> 
<dt><i>tile_cols</i></dt> 
<dd>Number of columns for tiled encoding.</dd> 
<dt><i>tile_rows</i></dt> 
<dd>Number of rows for tiled encoding.</dd> 
<dt><i>adaptive_i</i></dt> 
<dd>This flag controls insertion of I frames by the QSV encoder. Turn ON this flag to allow changing of frame type from P and B to I.</dd> 
<dt><i>adaptive_b</i></dt> 
<dd>This flag controls changing of frame type from B to P.</dd> 
<dt><i>b_strategy</i></dt> 
<dd>This option controls usage of B frames as reference.</dd> 
<dt><i>extbrc</i></dt> 
<dd>Extended bitrate control.</dd> 
<dt><i>look_ahead_depth</i></dt> 
<dd>Depth of look ahead in number frames, available when extbrc option is enabled.</dd> 
<dt><i>low_delay_brc</i></dt> 
<dd>Setting this flag turns on or off LowDelayBRC feature in qsv plugin, which provides more accurate bitrate control to minimize the variance of bitstream size frame by frame. Value: -1-default 0-off 1-on</dd> 
<dt><i>max_frame_size</i></dt> 
<dd>Set the allowed max size in bytes for each frame. If the frame size exceeds the limitation, encoder will adjust the QP value to control the frame size. Invalid in CQP rate control mode.</dd> 
<dt><i>max_frame_size_i</i></dt> 
<dd>Maximum encoded frame size for I frames in bytes. If this value is set as larger than zero, then for I frames the value set by max_frame_size is ignored.</dd> 
<dt><i>max_frame_size_p</i></dt> 
<dd>Maximum encoded frame size for P frames in bytes. If this value is set as larger than zero, then for P frames the value set by max_frame_size is ignored.</dd>
</dl> <h3>snow</h3>
<p><i>Options</i></p>
<dl> 
<dt><b>iterative_dia_size</b></dt> 
<dd>dia size for the iterative motion estimation</dd>
</dl> <h3>VAAPI encoders</h3>
<p>Wrappers for hardware encoders accessible via VAAPI.</p>
<p>These encoders only accept input in VAAPI hardware surfaces. If you have input in software frames, use the <b>hwupload</b> filter to upload them to the GPU.</p>
<p>The following standard libavcodec options are used:</p>
<ul> <li><b>g</b> / <b>gop_size</b></li> <li><b>bf</b> / <b>max_b_frames</b></li> <li><b>profile</b> <p>If not set, this will be determined automatically from the format of the input frames and the profiles supported by the driver.</p> </li> <li><b>level</b></li> <li><b>b</b> / <b>bit_rate</b></li> <li><b>maxrate</b> / <b>rc_max_rate</b></li> <li><b>bufsize</b> / <b>rc_buffer_size</b></li> <li><b>rc_init_occupancy</b> / <b>rc_initial_buffer_occupancy</b></li> <li><b>compression_level</b> <p>Speed / quality tradeoff: higher values are faster / worse quality.</p> </li> <li><b>q</b> / <b>global_quality</b> <p>Size / quality tradeoff: higher values are smaller / worse quality.</p> </li> <li><b>qmin</b></li> <li><b>qmax</b></li> <li><b>i_qfactor</b> / <b>i_quant_factor</b></li> <li><b>i_qoffset</b> / <b>i_quant_offset</b></li> <li><b>b_qfactor</b> / <b>b_quant_factor</b></li> <li><b>b_qoffset</b> / <b>b_quant_offset</b></li> <li><b>slices</b></li>
</ul>
<p>All encoders support the following options:</p>
<dl> 
<dt><b>low_power</b></dt> 
<dd>Some drivers/platforms offer a second encoder for some codecs intended to use less power than the default encoder; setting this option will attempt to use that encoder. Note that it may support a reduced feature set, so some other options may not be available in this mode.</dd> 
<dt><b>idr_interval</b></dt> 
<dd>Set the number of normal intra frames between full-refresh (IDR) frames in open-GOP mode. The intra frames are still IRAPs, but will not include global headers and may have non-decodable leading pictures.</dd> 
<dt><b>b_depth</b></dt> 
<dd>Set the B-frame reference depth. When set to one (the default), all B-frames will refer only to P- or I-frames. When set to greater values multiple layers of B-frames will be present, frames in each layer only referring to frames in higher layers.</dd> 
<dt><b>async_depth</b></dt> 
<dd>Maximum processing parallelism. Increase this to improve single channel performance. This option doesn't work if driver doesn't implement vaSyncBuffer function. Please make sure there are enough hw_frames allocated if a large number of async_depth is used.</dd> 
<dt><b>max_frame_size</b></dt> 
<dd>Set the allowed max size in bytes for each frame. If the frame size exceeds the limitation, encoder will adjust the QP value to control the frame size. Invalid in CQP rate control mode.</dd> 
<dt><b>rc_mode</b></dt> 
<dd>Set the rate control mode to use. A given driver may only support a subset of modes. <p>Possible modes:</p> </dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Choose the mode automatically based on driver support and the other options. This is the default.</dd> 
<dt><b>CQP</b></dt> 
<dd>Constant-quality.</dd> 
<dt><b>CBR</b></dt> 
<dd>Constant-bitrate.</dd> 
<dt><b>VBR</b></dt> 
<dd>Variable-bitrate.</dd> 
<dt><b>ICQ</b></dt> 
<dd>Intelligent constant-quality.</dd> 
<dt><b>QVBR</b></dt> 
<dd>Quality-defined variable-bitrate.</dd> 
<dt><b>AVBR</b></dt> 
<dd>Average variable bitrate.</dd>
</dl> 
<dl> 
<dt><b>blbrc</b></dt> 
<dd>Enable block level rate control, which assigns different bitrate block by block. Invalid for CQP mode.</dd>
</dl>
<p>Each encoder also has its own specific options:</p>
<dl> 
<dt><b>av1_vaapi</b></dt> 
<dd><b>profile</b> sets the value of <i>seq_profile</i>. <b>tier</b> sets the value of <i>seq_tier</i>. <b>level</b> sets the value of <i>seq_level_idx</i>.</dd>
</dl> <dl> 
<dt><b>tiles</b></dt> 
<dd>Set the number of tiles to encode the input video with, as columns x rows. (default is auto, which means use minimal tile column/row number).</dd> 
<dt><b>tile_groups</b></dt> 
<dd>Set tile groups number. All the tiles will be distributed as evenly as possible to each tile group. (default is 1).</dd>
</dl> 
<dl> 
<dt><b>h264_vaapi</b></dt> 
<dd><b>profile</b> sets the value of <i>profile_idc</i> and the <i>constraint_set*_flag</i>s. <b>level</b> sets the value of <i>level_idc</i>.</dd>
</dl> <dl> 
<dt><b>coder</b></dt> 
<dd>Set entropy encoder (default is <i>cabac</i>). Possible values:</dd>
</dl> <dl> 
<dt><b>ac</b></dt> 
 
<dt><b>cabac</b></dt> 
<dd>Use CABAC.</dd> 
<dt><b>vlc</b></dt> 
 
<dt><b>cavlc</b></dt> 
<dd>Use CAVLC.</dd>
</dl> 
<dl> 
<dt><b>aud</b></dt> 
<dd>Include access unit delimiters in the stream (not included by default).</dd> 
<dt><b>sei</b></dt> 
<dd>Set SEI message types to include. Some combination of the following values:</dd>
</dl> <dl> 
<dt><b>identifier</b></dt> 
<dd>Include a <i>user_data_unregistered</i> message containing information about the encoder.</dd> 
<dt><b>timing</b></dt> 
<dd>Include picture timing parameters (<i>buffering_period</i> and <i>pic_timing</i> messages).</dd> 
<dt><b>recovery_point</b></dt> 
<dd>Include recovery points where appropriate (<i>recovery_point</i> messages).</dd>
</dl>  
<dl> 
<dt><b>hevc_vaapi</b></dt> 
<dd><b>profile</b> and <b>level</b> set the values of <i>general_profile_idc</i> and <i>general_level_idc</i> respectively.</dd>
</dl> <dl> 
<dt><b>aud</b></dt> 
<dd>Include access unit delimiters in the stream (not included by default).</dd> 
<dt><b>tier</b></dt> 
<dd>Set <i>general_tier_flag</i>. This may affect the level chosen for the stream if it is not explicitly specified.</dd> 
<dt><b>sei</b></dt> 
<dd>Set SEI message types to include. Some combination of the following values:</dd>
</dl> <dl> 
<dt><b>hdr</b></dt> 
<dd>Include HDR metadata if the input frames have it (<i>mastering_display_colour_volume</i> and <i>content_light_level</i> messages).</dd>
</dl> 
<dl> 
<dt><b>tiles</b></dt> 
<dd>Set the number of tiles to encode the input video with, as columns x rows. Larger numbers allow greater parallelism in both encoding and decoding, but may decrease coding efficiency.</dd>
</dl> 
<dl> 
<dt><b>mjpeg_vaapi</b></dt> 
<dd>Only baseline DCT encoding is supported. The encoder always uses the standard quantisation and huffman tables - <b>global_quality</b> scales the standard quantisation table (range 1-100). <p>For YUV, 4:2:0, 4:2:2 and 4:4:4 subsampling modes are supported. RGB is also supported, and will create an RGB JPEG.</p> </dd>
</dl> <dl> 
<dt><b>jfif</b></dt> 
<dd>Include JFIF header in each frame (not included by default).</dd> 
<dt><b>huffman</b></dt> 
<dd>Include standard huffman tables (on by default). Turning this off will save a few hundred bytes in each output frame, but may lose compatibility with some JPEG decoders which don't fully handle MJPEG.</dd>
</dl> 
<dl> 
<dt><b>mpeg2_vaapi</b></dt> 
<dd><b>profile</b> and <b>level</b> set the value of <i>profile_and_level_indication</i>.</dd> 
<dt><b>vp8_vaapi</b></dt> 
<dd>B-frames are not supported. <p><b>global_quality</b> sets the <i>q_idx</i> used for non-key frames (range 0-127).</p> </dd>
</dl> <dl> 
<dt><b>loop_filter_level</b></dt> 
 
<dt><b>loop_filter_sharpness</b></dt> 
<dd>Manually set the loop filter parameters.</dd>
</dl> 
<dl> 
<dt><b>vp9_vaapi</b></dt> 
<dd><b>global_quality</b> sets the <i>q_idx</i> used for P-frames (range 0-255).</dd>
</dl> <dl> 
<dt><b>loop_filter_level</b></dt> 
 
<dt><b>loop_filter_sharpness</b></dt> 
<dd>Manually set the loop filter parameters.</dd>
</dl> <p>B-frames are supported, but the output stream is always in encode order rather than display order. If B-frames are enabled, it may be necessary to use the <b>vp9_raw_reorder</b> bitstream filter to modify the output stream to display frames in the correct order.</p>
<p>Only normal frames are produced - the <b>vp9_superframe</b> bitstream filter may be required to produce a stream usable with all decoders.</p> <h3>vbn</h3>
<p>Vizrt Binary Image encoder.</p>
<p>This format is used by the broadcast vendor Vizrt for quick texture streaming. Advanced features of the format such as LZW compression of texture data or generation of mipmaps are not supported.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>format</b> <i>string</i></dt> 
<dd>Sets the texture compression used by the VBN file. Can be <i>dxt1</i>, <i>dxt5</i> or <i>raw</i>. Default is <i>dxt5</i>.</dd>
</dl> <h3>vc2</h3>
<p>SMPTE VC-2 (previously BBC Dirac Pro). This codec was primarily aimed at professional broadcasting but since it supports yuv420, yuv422 and yuv444 at 8 (limited range or full range), 10 or 12 bits, this makes it suitable for other tasks which require low overhead and low compression (like screen recording).</p>
<p><i>Options</i></p>
<dl> 
<dt><b>b</b></dt> 
<dd>Sets target video bitrate. Usually that's around 1:6 of the uncompressed video bitrate (e.g. for 1920x1080 50fps yuv422p10 that's around 400Mbps). Higher values (close to the uncompressed bitrate) turn on lossless compression mode.</dd> 
<dt><b>field_order</b></dt> 
<dd>Enables field coding when set (e.g. to tt - top field first) for interlaced inputs. Should increase compression with interlaced content as it splits the fields and encodes each separately.</dd> 
<dt><b>wavelet_depth</b></dt> 
<dd>Sets the total amount of wavelet transforms to apply, between 1 and 5 (default). Lower values reduce compression and quality. Less capable decoders may not be able to handle values of <b>wavelet_depth</b> over 3.</dd> 
<dt><b>wavelet_type</b></dt> 
<dd>Sets the transform type. Currently only <i>5_3</i> (LeGall) and <i>9_7</i> (Deslauriers-Dubuc) are implemented, with 9_7 being the one with better compression and thus is the default.</dd> 
<dt><b>slice_width</b></dt> 
 
<dt><b>slice_height</b></dt> 
<dd>Sets the slice size for each slice. Larger values result in better compression. For compatibility with other more limited decoders use <b>slice_width</b> of 32 and <b>slice_height</b> of 8.</dd> 
<dt><b>tolerance</b></dt> 
<dd>Sets the undershoot tolerance of the rate control system in percent. This is to prevent an expensive search from being run.</dd> 
<dt><b>qm</b></dt> 
<dd>Sets the quantization matrix preset to use by default or when <b>wavelet_depth</b> is set to 5</dd>
</dl> <ul> <li><i>default</i> Uses the default quantization matrix from the specifications, extended with values for the fifth level. This provides a good balance between keeping detail and omitting artifacts.</li> <li><i>flat</i> Use a completely zeroed out quantization matrix. This increases PSNR but might reduce perception. Use in bogus benchmarks.</li> <li><i>color</i> Reduces detail but attempts to preserve color at extremely low bitrates.</li>
</ul>  <h2>SUBTITLES ENCODERS</h2> <h3>dvbsub</h3>
<p>This codec encodes the bitmap subtitle format that is used in DVB broadcasts and recordings. The bitmaps are typically embedded in a container such as MPEG-TS as a separate stream.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>min_bpp</b> <i>integer (2, 4, or 8)</i></dt> 
<dd>Set a minimum bits-per-pixel value for the subtitle color lookup tables. <p>DVB supports 2, 4, and 8 bits-per-pixel color lookup tables. This option enables forcing a particular bits-per-pixel value regardless of the number of colors. Since not all players support or properly support 2 bits-per-pixel, this value defaults to 4.</p> </dd>
</dl> <h3>dvdsub</h3>
<p>This codec encodes the bitmap subtitle format that is used in DVDs. Typically they are stored in VOBSUB file pairs (*.idx + *.sub), and they can also be used in Matroska files.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>palette</b></dt> 
<dd>Specify the global palette used by the bitmaps. <p>The format for this option is a string containing 16 24-bits hexadecimal numbers (without 0x prefix) separated by commas, for example &quot;0d00ee, ee450d, 101010, eaeaea, 0ce60b, ec14ed, ebff0b, 0d617a, 7b7b7b, d1d1d1, 7b2a0e, 0d950c, 0f007b, cf0dec, cfa80c, 7c127b&quot;.</p> </dd> 
<dt><b>even_rows_fix</b></dt> 
<dd>When set to 1, enable a work-around that makes the number of pixel rows even in all subtitles. This fixes a problem with some players that cut off the bottom row if the number is odd. The work-around just adds a fully transparent row if needed. The overhead is low, typically one byte per subtitle on average. <p>By default, this work-around is disabled.</p> </dd>
</dl> <h3>lrc</h3>
<p>This codec encodes the LRC lyrics format.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>precision</b></dt> 
<dd>Specify the precision of the fractional part of the timestamp. Time base is determined based on this value. <p>Defaults to 2 for centiseconds.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/3-libavcodec/">libavcodec</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
