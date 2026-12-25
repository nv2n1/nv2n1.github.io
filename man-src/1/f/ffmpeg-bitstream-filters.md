---

title: "ffmpeg-bitstream-filters(1)"
name: "ffmpeg-bitstream-filters"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg-bitstream-filters/"
description: "ffmpeg-bitstream-filters – FFmpeg bitstream filters"
---

<p>ffmpeg-bitstream-filters – FFmpeg bitstream filters</p> <h2>DESCRIPTION</h2>
<p>This document describes the bitstream filters provided by the libavcodec library.</p>
<p>A bitstream filter operates on the encoded stream data, and performs bitstream level modifications without performing decoding.</p> <h2>BITSTREAM FILTERS</h2>
<p>When you configure your FFmpeg build, all the supported bitstream filters are enabled by default. You can list all available ones using the configure option &quot;--list-bsfs&quot;.</p>
<p>You can disable all the bitstream filters using the configure option &quot;--disable-bsfs&quot;, and selectively enable any bitstream filter using the option &quot;--enable-bsf=BSF&quot;, or you can disable a particular bitstream filter using the option &quot;--disable-bsf=BSF&quot;.</p>
<p>The option &quot;-bsfs&quot; of the ff* tools will display the list of all the supported bitstream filters included in your build.</p>
<p>The ff* tools have a -bsf option applied per stream, taking a comma-separated list of filters, whose parameters follow the filter name after a '='.</p>

<pre>        ffmpeg -i INPUT -c:v copy -bsf:v filter1[=opt1=str1:opt2=str2][,filter2] OUTPUT
</pre>
<p>Below is a description of the currently available bitstream filters, with their parameters, if any.</p> <h3>aac_adtstoasc</h3>
<p>Convert MPEG-2/4 AAC ADTS to an MPEG-4 Audio Specific Configuration bitstream.</p>
<p>This filter creates an MPEG-4 AudioSpecificConfig from an MPEG-2/4 ADTS header and removes the ADTS header.</p>
<p>This filter is required for example when copying an AAC stream from a raw ADTS AAC or an MPEG-TS container to MP4A-LATM, to an FLV file, or to MOV/MP4 files and related formats such as 3GP or M4A. Please note that it is auto-inserted for MP4A-LATM and MOV/MP4 and related formats.</p> <h3>av1_metadata</h3>
<p>Modify metadata embedded in an AV1 stream.</p>
<dl> 
<dt><b>td</b></dt> 
<dd>Insert or remove temporal delimiter OBUs in all temporal units of the stream.</dd>
</dl> <dl> 
<dt><b>insert</b></dt> 
<dd>Insert a TD at the beginning of every TU which does not already have one.</dd> 
<dt><b>remove</b></dt> 
<dd>Remove the TD from the beginning of every TU which has one.</dd>
</dl> 
<dl> 
<dt><b>color_primaries</b></dt> 
 
<dt><b>transfer_characteristics</b></dt> 
 
<dt><b>matrix_coefficients</b></dt> 
<dd>Set the color description fields in the stream (see AV1 section 6.4.2).</dd> 
<dt><b>color_range</b></dt> 
<dd>Set the color range in the stream (see AV1 section 6.4.2; note that this cannot be set for streams using BT.709 primaries, sRGB transfer characteristic and identity (RGB) matrix coefficients).</dd>
</dl> <dl> 
<dt><b>tv</b></dt> 
<dd>Limited range.</dd> 
<dt><b>pc</b></dt> 
<dd>Full range.</dd>
</dl> 
<dl> 
<dt><b>chroma_sample_position</b></dt> 
<dd>Set the chroma sample location in the stream (see AV1 section 6.4.2). This can only be set for 4:2:0 streams.</dd>
</dl> <dl> 
<dt><b>vertical</b></dt> 
<dd>Left position (matching the default in MPEG-2 and H.264).</dd> 
<dt><b>colocated</b></dt> 
<dd>Top-left position.</dd>
</dl> 
<dl> 
<dt><b>tick_rate</b></dt> 
<dd>Set the tick rate (<i>time_scale / num_units_in_display_tick</i>) in the timing info in the sequence header.</dd> 
<dt><b>num_ticks_per_picture</b></dt> 
<dd>Set the number of ticks in each picture, to indicate that the stream has a fixed framerate. Ignored if <b>tick_rate</b> is not also set.</dd> 
<dt><b>delete_padding</b></dt> 
<dd>Deletes Padding OBUs.</dd>
</dl> <h3>chomp</h3>
<p>Remove zero padding at the end of a packet.</p> <h3>dca_core</h3>
<p>Extract the core from a DCA/DTS stream, dropping extensions such as DTS-HD.</p> <h3>dovi_rpu</h3>
<p>Manipulate Dolby Vision metadata in a HEVC/AV1 bitstream, optionally enabling metadata compression.</p>
<dl> 
<dt><b>strip</b></dt> 
<dd>If enabled, strip all Dolby Vision metadata (configuration record + RPU data blocks) from the stream.</dd> 
<dt><b>compression</b></dt> 
<dd>Which compression level to enable.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No metadata compression.</dd> 
<dt><b>limited</b></dt> 
<dd>Limited metadata compression scheme. Should be compatible with most devices. This is the default.</dd> 
<dt><b>extended</b></dt> 
<dd>Extended metadata compression. Devices are not required to support this. Note that this level currently behaves the same as <b>limited</b> in libavcodec.</dd>
</dl>  <h3>dump_extra</h3>
<p>Add extradata to the beginning of the filtered packets except when said packets already exactly begin with the extradata that is intended to be added.</p>
<dl> 
<dt><b>freq</b></dt> 
<dd>The additional argument specifies which packets should be filtered. It accepts the values:</dd>
</dl> <dl> 
<dt><b>k</b></dt> 
 
<dt><b>keyframe</b></dt> 
<dd>add extradata to all key packets</dd> 
<dt><b>e</b></dt> 
 
<dt><b>all</b></dt> 
<dd>add extradata to all packets</dd>
</dl> 
<p>If not specified it is assumed <b>k</b>.</p>
<p>For example the following <b>ffmpeg</b> command forces a global header (thus disabling individual packet headers) in the H.264 packets generated by the &quot;libx264&quot; encoder, but corrects them by adding the header stored in extradata to the key packets:</p>

<pre>        ffmpeg -i INPUT -map 0 -flags:v +global_header -c:v libx264 -bsf:v dump_extra out.ts
</pre> <h3>dv_error_marker</h3>
<p>Blocks in DV which are marked as damaged are replaced by blocks of the specified color.</p>
<dl> 
<dt><b>color</b></dt> 
<dd>The color to replace damaged blocks by</dd> 
<dt><b>sta</b></dt> 
<dd>A 16 bit mask which specifies which of the 16 possible error status values are to be replaced by colored blocks. 0xFFFE is the default which replaces all non 0 error status values.</dd>
</dl> <dl> 
<dt><b>ok</b></dt> 
<dd>No error, no concealment</dd> 
<dt><b>err</b></dt> 
<dd>Error, No concealment</dd> 
<dt><b>res</b></dt> 
<dd>Reserved</dd> 
<dt><b>notok</b></dt> 
<dd>Error or concealment</dd> 
<dt><b>notres</b></dt> 
<dd>Not reserved</dd> 
<dt><b>Aa, Ba, Ca, Ab, Bb, Cb, A, B, C, a, b, erri, erru</b></dt> 
<dd>The specific error status code</dd>
</dl> <p>see page 44-46 or section 5.5 of &lt;<b>http://web.archive.org/web/20060927044735/http://www.smpte.org/smpte_store/standards/pdf/s314m.pdf</b>&gt;</p> <h3>eac3_core</h3>
<p>Extract the core from a E-AC-3 stream, dropping extra channels.</p> <h3>eia608_to_smpte436m</h3>
<p>Convert from a &quot;EIA_608&quot; stream to a &quot;SMPTE_436M_ANC&quot; data stream, wrapping the closed captions in CTA-708 CDP VANC packets.</p>
<dl> 
<dt><b>line_number</b></dt> 
<dd>Choose which line number the generated VANC packets should go on. You generally want either line 9 (the default) or 11.</dd> 
<dt><b>wrapping_type</b></dt> 
<dd>Choose the SMPTE 436M wrapping type, defaults to <b>vanc_frame</b>. It accepts the values:</dd>
</dl> <dl> 
<dt><b>vanc_frame</b></dt> 
<dd>VANC frame (interlaced or segmented progressive frame)</dd> 
<dt><b>vanc_field_1</b></dt> 
 
<dt><b>vanc_field_2</b></dt> 
 
<dt><b>vanc_progressive_frame</b></dt> 

</dl> 
<dl> 
<dt><b>sample_coding</b></dt> 
<dd>Choose the SMPTE 436M sample coding, defaults to <b>8bit_luma</b>. It accepts the values:</dd>
</dl> <dl> 
<dt><b>8bit_luma</b></dt> 
<dd>8-bit component luma samples</dd> 
<dt><b>8bit_color_diff</b></dt> 
<dd>8-bit component color difference samples</dd> 
<dt><b>8bit_luma_and_color_diff</b></dt> 
<dd>8-bit component luma and color difference samples</dd> 
<dt><b>10bit_luma</b></dt> 
<dd>10-bit component luma samples</dd> 
<dt><b>10bit_color_diff</b></dt> 
<dd>10-bit component color difference samples</dd> 
<dt><b>10bit_luma_and_color_diff</b></dt> 
<dd>10-bit component luma and color difference samples</dd> 
<dt><b>8bit_luma_parity_error</b></dt> 
<dd>8-bit component luma samples with parity error</dd> 
<dt><b>8bit_color_diff_parity_error</b></dt> 
<dd>8-bit component color difference samples with parity error</dd> 
<dt><b>8bit_luma_and_color_diff_parity_error</b></dt> 
<dd>8-bit component luma and color difference samples with parity error</dd>
</dl> 
<dl> 
<dt><b>initial_cdp_sequence_cntr</b></dt> 
<dd>The initial value of the CDP's 16-bit unsigned integer &quot;cdp_hdr_sequence_cntr&quot; and &quot;cdp_ftr_sequence_cntr&quot; fields. Defaults to 0.</dd> 
<dt><b>cdp_frame_rate</b></dt> 
<dd>Set the CDP's &quot;cdp_frame_rate&quot; field. This doesn't actually change the timing of the data stream, it just changes the values inserted in that field in the generated CDP packets. Defaults to <b>30000/1001</b>.</dd>
</dl> <h3>extract_extradata</h3>
<p>Extract the in-band extradata.</p>
<p>Certain codecs allow the long-term headers (e.g. MPEG-2 sequence headers, or H.264/HEVC (VPS/)SPS/PPS) to be transmitted either &quot;in-band&quot; (i.e. as a part of the bitstream containing the coded frames) or &quot;out of band&quot; (e.g. on the container level). This latter form is called &quot;extradata&quot; in FFmpeg terminology.</p>
<p>This bitstream filter detects the in-band headers and makes them available as extradata.</p>
<dl> 
<dt><b>remove</b></dt> 
<dd>When this option is enabled, the long-term headers are removed from the bitstream after extraction.</dd>
</dl> <h3>filter_units</h3>
<p>Remove units with types in or not in a given set from the stream.</p>
<dl> 
<dt><b>pass_types</b></dt> 
<dd>List of unit types or ranges of unit types to pass through while removing all others. This is specified as a '|'-separated list of unit type values or ranges of values with '-'.</dd> 
<dt><b>remove_types</b></dt> 
<dd>Identical to <b>pass_types</b>, except the units in the given set removed and all others passed through.</dd>
</dl>
<p>The types used by pass_types and remove_types correspond to NAL unit types (nal_unit_type) in H.264, HEVC and H.266 (see Table 7-1 in the H.264 and HEVC specifications or Table 5 in the H.266 specification), to marker values for JPEG (without 0xFF prefix) and to start codes without start code prefix (i.e. the byte following the 0x000001) for MPEG-2. For VP8 and VP9, every unit has type zero.</p>
<p>Extradata is unchanged by this transformation, but note that if the stream contains inline parameter sets then the output may be unusable if they are removed.</p>
<p>For example, to remove all non-VCL NAL units from an H.264 stream:</p>

<pre>        ffmpeg -i INPUT -c:v copy -bsf:v 'filter_units=pass_types=1-5' OUTPUT
</pre>
<p>To remove all AUDs, SEI and filler from an H.265 stream:</p>

<pre>        ffmpeg -i INPUT -c:v copy -bsf:v 'filter_units=remove_types=35|38-40' OUTPUT
</pre>
<p>To remove all user data from a MPEG-2 stream, including Closed Captions:</p>

<pre>        ffmpeg -i INPUT -c:v copy -bsf:v 'filter_units=remove_types=178' OUTPUT
</pre>
<p>To remove all SEI from a H264 stream, including Closed Captions:</p>

<pre>        ffmpeg -i INPUT -c:v copy -bsf:v 'filter_units=remove_types=6' OUTPUT
</pre>
<p>To remove all prefix and suffix SEI from a HEVC stream, including Closed Captions and dynamic HDR:</p>

<pre>        ffmpeg -i INPUT -c:v copy -bsf:v 'filter_units=remove_types=39|40' OUTPUT
</pre> <h3>hapqa_extract</h3>
<p>Extract Rgb or Alpha part of an HAPQA file, without recompression, in order to create an HAPQ or an HAPAlphaOnly file.</p>
<dl> 
<dt><b>texture</b></dt> 
<dd>Specifies the texture to keep.</dd>
</dl> <dl> 
<dt><b>color</b></dt> 
 
<dt><b>alpha</b></dt> 

</dl> 
<p>Convert HAPQA to HAPQ</p>

<pre>        ffmpeg -i hapqa_inputfile.mov -c copy -bsf:v hapqa_extract=texture=color -tag:v HapY -metadata:s:v:0 encoder=&quot;HAPQ&quot; hapq_file.mov
</pre>
<p>Convert HAPQA to HAPAlphaOnly</p>

<pre>        ffmpeg -i hapqa_inputfile.mov -c copy -bsf:v hapqa_extract=texture=alpha -tag:v HapA -metadata:s:v:0 encoder=&quot;HAPAlpha Only&quot; hapalphaonly_file.mov
</pre> <h3>h264_metadata</h3>
<p>Modify metadata embedded in an H.264 stream.</p>
<dl> 
<dt><b>aud</b></dt> 
<dd>Insert or remove AUD NAL units in all access units of the stream.</dd>
</dl> <dl> 
<dt><b>pass</b></dt> 
 
<dt><b>insert</b></dt> 
 
<dt><b>remove</b></dt> 

</dl> <p>Default is pass.</p> <dl> 
<dt><b>sample_aspect_ratio</b></dt> 
<dd>Set the sample aspect ratio of the stream in the VUI parameters. See H.264 table E-1.</dd> 
<dt><b>overscan_appropriate_flag</b></dt> 
<dd>Set whether the stream is suitable for display using overscan or not (see H.264 section E.2.1).</dd> 
<dt><b>video_format</b></dt> 
 
<dt><b>video_full_range_flag</b></dt> 
<dd>Set the video format in the stream (see H.264 section E.2.1 and table E-2).</dd> 
<dt><b>colour_primaries</b></dt> 
 
<dt><b>transfer_characteristics</b></dt> 
 
<dt><b>matrix_coefficients</b></dt> 
<dd>Set the colour description in the stream (see H.264 section E.2.1 and tables E-3, E-4 and E-5).</dd> 
<dt><b>chroma_sample_loc_type</b></dt> 
<dd>Set the chroma sample location in the stream (see H.264 section E.2.1 and figure E-1).</dd> 
<dt><b>tick_rate</b></dt> 
<dd>Set the tick rate (time_scale / num_units_in_tick) in the VUI parameters. This is the smallest time unit representable in the stream, and in many cases represents the field rate of the stream (double the frame rate).</dd> 
<dt><b>fixed_frame_rate_flag</b></dt> 
<dd>Set whether the stream has fixed framerate - typically this indicates that the framerate is exactly half the tick rate, but the exact meaning is dependent on interlacing and the picture structure (see H.264 section E.2.1 and table E-6).</dd> 
<dt><b>zero_new_constraint_set_flags</b></dt> 
<dd>Zero constraint_set4_flag and constraint_set5_flag in the SPS. These bits were reserved in a previous version of the H.264 spec, and thus some hardware decoders require these to be zero. The result of zeroing this is still a valid bitstream.</dd> 
<dt><b>crop_left</b></dt> 
 
<dt><b>crop_right</b></dt> 
 
<dt><b>crop_top</b></dt> 
 
<dt><b>crop_bottom</b></dt> 
<dd>Set the frame cropping offsets in the SPS. These values will replace the current ones if the stream is already cropped. <p>These fields are set in pixels. Note that some sizes may not be representable if the chroma is subsampled or the stream is interlaced (see H.264 section 7.4.2.1.1).</p> </dd> 
<dt><b>sei_user_data</b></dt> 
<dd>Insert a string as SEI unregistered user data. The argument must be of the form <i>UUID+string</i>, where the UUID is as hex digits possibly separated by hyphens, and the string can be anything. <p>For example, <b>086f3693-b7b3-4f2c-9653-21492feee5b8+hello</b> will insert the string ``hello'' associated with the given UUID.</p> </dd> 
<dt><b>delete_filler</b></dt> 
<dd>Deletes both filler NAL units and filler SEI messages.</dd> 
<dt><b>display_orientation</b></dt> 
<dd>Insert, extract or remove Display orientation SEI messages. See H.264 section D.1.27 and D.2.27 for syntax and semantics.</dd>
</dl> <dl> 
<dt><b>pass</b></dt> 
 
<dt><b>insert</b></dt> 
 
<dt><b>remove</b></dt> 
 
<dt><b>extract</b></dt> 

</dl> <p>Default is pass.</p>
<p>Insert mode works in conjunction with &quot;rotate&quot; and &quot;flip&quot; options. Any pre-existing Display orientation messages will be removed in insert or remove mode. Extract mode attaches the display matrix to the packet as side data.</p> <dl> 
<dt><b>rotate</b></dt> 
<dd>Set rotation in display orientation SEI (anticlockwise angle in degrees). Range is -360 to +360. Default is NaN.</dd> 
<dt><b>flip</b></dt> 
<dd>Set flip in display orientation SEI.</dd>
</dl> <dl> 
<dt><b>horizontal</b></dt> 
 
<dt><b>vertical</b></dt> 

</dl> <p>Default is unset.</p> <dl> 
<dt><b>level</b></dt> 
<dd>Set the level in the SPS. Refer to H.264 section A.3 and tables A-1 to A-5. <p>The argument must be the name of a level (for example, <b>4.2</b>), a level_idc value (for example, <b>42</b>), or the special name <b>auto</b> indicating that the filter should attempt to guess the level from the input stream properties.</p> </dd>
</dl> <h3>h264_mp4toannexb</h3>
<p>Convert an H.264 bitstream from length prefixed mode to start code prefixed mode (as defined in the Annex B of the ITU-T H.264 specification).</p>
<p>This is required by some streaming formats, typically the MPEG-2 transport stream format (muxer &quot;mpegts&quot;).</p>
<p>For example to remux an MP4 file containing an H.264 stream to mpegts format with <b>ffmpeg</b>, you can use the command:</p>

<pre>        ffmpeg -i INPUT.mp4 -codec copy -bsf:v h264_mp4toannexb OUTPUT.ts
</pre>
<p>Please note that this filter is auto-inserted for MPEG-TS (muxer &quot;mpegts&quot;) and raw H.264 (muxer &quot;h264&quot;) output formats.</p> <h3>h264_redundant_pps</h3>
<p>This applies a specific fixup to some Blu-ray BDMV H264 streams which contain redundant PPSs. The PPSs modify irrelevant parameters of the stream, confusing other transformations which require the correct extradata.</p>
<p>The encoder used on these impacted streams adds extra PPSs throughout the stream, varying the initial QP and whether weighted prediction was enabled. This causes issues after copying the stream into a global header container, as the starting PPS is not suitable for the rest of the stream. One side effect, for example, is seeking will return garbled output until a new PPS appears.</p>
<p>This BSF removes the extra PPSs and rewrites the slice headers such that the stream uses a single leading PPS in the global header, which resolves the issue.</p> <h3>hevc_metadata</h3>
<p>Modify metadata embedded in an HEVC stream.</p>
<dl> 
<dt><b>aud</b></dt> 
<dd>Insert or remove AUD NAL units in all access units of the stream.</dd>
</dl> <dl> 
<dt><b>insert</b></dt> 
 
<dt><b>remove</b></dt> 

</dl> 
<dl> 
<dt><b>sample_aspect_ratio</b></dt> 
<dd>Set the sample aspect ratio in the stream in the VUI parameters.</dd> 
<dt><b>video_format</b></dt> 
 
<dt><b>video_full_range_flag</b></dt> 
<dd>Set the video format in the stream (see H.265 section E.3.1 and table E.2).</dd> 
<dt><b>colour_primaries</b></dt> 
 
<dt><b>transfer_characteristics</b></dt> 
 
<dt><b>matrix_coefficients</b></dt> 
<dd>Set the colour description in the stream (see H.265 section E.3.1 and tables E.3, E.4 and E.5).</dd> 
<dt><b>chroma_sample_loc_type</b></dt> 
<dd>Set the chroma sample location in the stream (see H.265 section E.3.1 and figure E.1).</dd> 
<dt><b>tick_rate</b></dt> 
<dd>Set the tick rate in the VPS and VUI parameters (time_scale / num_units_in_tick). Combined with <b>num_ticks_poc_diff_one</b>, this can set a constant framerate in the stream. Note that it is likely to be overridden by container parameters when the stream is in a container.</dd> 
<dt><b>num_ticks_poc_diff_one</b></dt> 
<dd>Set poc_proportional_to_timing_flag in VPS and VUI and use this value to set num_ticks_poc_diff_one_minus1 (see H.265 sections 7.4.3.1 and E.3.1). Ignored if <b>tick_rate</b> is not also set.</dd> 
<dt><b>crop_left</b></dt> 
 
<dt><b>crop_right</b></dt> 
 
<dt><b>crop_top</b></dt> 
 
<dt><b>crop_bottom</b></dt> 
<dd>Set the conformance window cropping offsets in the SPS. These values will replace the current ones if the stream is already cropped. <p>These fields are set in pixels. Note that some sizes may not be representable if the chroma is subsampled (H.265 section 7.4.3.2.1).</p> </dd> 
<dt><b>width</b></dt> 
 
<dt><b>height</b></dt> 
<dd>Set width and height after crop.</dd> 
<dt><b>level</b></dt> 
<dd>Set the level in the VPS and SPS. See H.265 section A.4 and tables A.6 and A.7. <p>The argument must be the name of a level (for example, <b>5.1</b>), a <i>general_level_idc</i> value (for example, <b>153</b> for level 5.1), or the special name <b>auto</b> indicating that the filter should attempt to guess the level from the input stream properties.</p> </dd>
</dl> <h3>hevc_mp4toannexb</h3>
<p>Convert an HEVC/H.265 bitstream from length prefixed mode to start code prefixed mode (as defined in the Annex B of the ITU-T H.265 specification).</p>
<p>This is required by some streaming formats, typically the MPEG-2 transport stream format (muxer &quot;mpegts&quot;).</p>
<p>For example to remux an MP4 file containing an HEVC stream to mpegts format with <b>ffmpeg</b>, you can use the command:</p>

<pre>        ffmpeg -i INPUT.mp4 -codec copy -bsf:v hevc_mp4toannexb OUTPUT.ts
</pre>
<p>Please note that this filter is auto-inserted for MPEG-TS (muxer &quot;mpegts&quot;) and raw HEVC/H.265 (muxer &quot;h265&quot; or &quot;hevc&quot;) output formats.</p> <h3>imxdump</h3>
<p>Modifies the bitstream to fit in MOV and to be usable by the Final Cut Pro decoder. This filter only applies to the mpeg2video codec, and is likely not needed for Final Cut Pro 7 and newer with the appropriate <b>-tag:v</b>.</p>
<p>For example, to remux 30 MB/sec NTSC IMX to MOV:</p>

<pre>        ffmpeg -i input.mxf -c copy -bsf:v imxdump -tag:v mx3n output.mov
</pre> <h3>mjpeg2jpeg</h3>
<p>Convert MJPEG/AVI1 packets to full JPEG/JFIF packets.</p>
<p>MJPEG is a video codec wherein each video frame is essentially a JPEG image. The individual frames can be extracted without loss, e.g. by</p>

<pre>        ffmpeg -i ../some_mjpeg.avi -c:v copy frames_%d.jpg
</pre>
<p>Unfortunately, these chunks are incomplete JPEG images, because they lack the DHT segment required for decoding. Quoting from &lt;<b>http://www.digitalpreservation.gov/formats/fdd/fdd000063.shtml</b>&gt;:</p>
<p>Avery Lee, writing in the rec.video.desktop newsgroup in 2001, commented that &quot;MJPEG, or at least the MJPEG in AVIs having the MJPG fourcc, is restricted JPEG with a fixed -- and *omitted* -- Huffman table. The JPEG must be YCbCr colorspace, it must be 4:2:2, and it must use basic Huffman encoding, not arithmetic or progressive. . . . You can indeed extract the MJPEG frames and decode them with a regular JPEG decoder, but you have to prepend the DHT segment to them, or else the decoder won't have any idea how to decompress the data. The exact table necessary is given in the OpenDML spec.&quot;</p>
<p>This bitstream filter patches the header of frames extracted from an MJPEG stream (carrying the AVI1 header ID and lacking a DHT segment) to produce fully qualified JPEG images.</p>

<pre>        ffmpeg -i mjpeg-movie.avi -c:v copy -bsf:v mjpeg2jpeg frame_%d.jpg
        exiftran -i -9 frame*.jpg
        ffmpeg -i frame_%d.jpg -c:v copy rotated.avi
</pre> <h3>mjpegadump</h3>
<p>Add an MJPEG A header to the bitstream, to enable decoding by Quicktime.</p> <h3>mov2textsub</h3>
<p>Extract a representable text file from MOV subtitles, stripping the metadata header from each subtitle packet.</p>
<p>See also the <b>text2movsub</b> filter.</p> <h3>mpeg2_metadata</h3>
<p>Modify metadata embedded in an MPEG-2 stream.</p>
<dl> 
<dt><b>display_aspect_ratio</b></dt> 
<dd>Set the display aspect ratio in the stream. <p>The following fixed values are supported:</p> </dd>
</dl> <dl> 
<dt><b>4/3</b></dt> 
 
<dt><b>16/9</b></dt> 
 
<dt><b>221/100</b></dt> 

</dl> <p>Any other value will result in square pixels being signalled instead (see H.262 section 6.3.3 and table 6-3).</p> <dl> 
<dt><b>frame_rate</b></dt> 
<dd>Set the frame rate in the stream. This is constructed from a table of known values combined with a small multiplier and divisor - if the supplied value is not exactly representable, the nearest representable value will be used instead (see H.262 section 6.3.3 and table 6-4).</dd> 
<dt><b>video_format</b></dt> 
<dd>Set the video format in the stream (see H.262 section 6.3.6 and table 6-6).</dd> 
<dt><b>colour_primaries</b></dt> 
 
<dt><b>transfer_characteristics</b></dt> 
 
<dt><b>matrix_coefficients</b></dt> 
<dd>Set the colour description in the stream (see H.262 section 6.3.6 and tables 6-7, 6-8 and 6-9).</dd>
</dl> <h3>mpeg4_unpack_bframes</h3>
<p>Unpack DivX-style packed B-frames.</p>
<p>DivX-style packed B-frames are not valid MPEG-4 and were only a workaround for the broken Video for Windows subsystem. They use more space, can cause minor AV sync issues, require more CPU power to decode (unless the player has some decoded picture queue to compensate the 2,0,2,0 frame per packet style) and cause trouble if copied into a standard container like mp4 or mpeg-ps/ts, because MPEG-4 decoders may not be able to decode them, since they are not valid MPEG-4.</p>
<p>For example to fix an AVI file containing an MPEG-4 stream with DivX-style packed B-frames using <b>ffmpeg</b>, you can use the command:</p>

<pre>        ffmpeg -i INPUT.avi -codec copy -bsf:v mpeg4_unpack_bframes OUTPUT.avi
</pre> <h3>noise</h3>
<p>Damages the contents of packets or simply drops them without damaging the container. Can be used for fuzzing or testing error resilience/concealment.</p>
<p>Parameters:</p>
<dl> 
<dt><b>amount</b></dt> 
<dd>Accepts an expression whose evaluation per-packet determines how often bytes in that packet will be modified. A value below 0 will result in a variable frequency. Default is 0 which results in no modification. However, if neither amount nor drop is specified, amount will be set to <i>-1</i>. See below for accepted variables.</dd> 
<dt><b>drop</b></dt> 
<dd>Accepts an expression evaluated per-packet whose value determines whether that packet is dropped. Evaluation to a positive value results in the packet being dropped. Evaluation to a negative value results in a variable chance of it being dropped, roughly inverse in proportion to the magnitude of the value. Default is 0 which results in no drops. See below for accepted variables.</dd> 
<dt><b>dropamount</b></dt> 
<dd>Accepts a non-negative integer, which assigns a variable chance of it being dropped, roughly inverse in proportion to the value. Default is 0 which results in no drops. This option is kept for backwards compatibility and is equivalent to setting drop to a negative value with the same magnitude i.e. &quot;dropamount=4&quot; is the same as &quot;drop=-4&quot;. Ignored if drop is also specified.</dd>
</dl>
<p>Both &quot;amount&quot; and &quot;drop&quot; accept expressions containing the following variables:</p>
<dl> 
<dt><b>n</b></dt> 
<dd>The index of the packet, starting from zero.</dd> 
<dt><b>tb</b></dt> 
<dd>The timebase for packet timestamps.</dd> 
<dt><b>pts</b></dt> 
<dd>Packet presentation timestamp.</dd> 
<dt><b>dts</b></dt> 
<dd>Packet decoding timestamp.</dd> 
<dt><b>nopts</b></dt> 
<dd>Constant representing AV_NOPTS_VALUE.</dd> 
<dt><b>startpts</b></dt> 
<dd>First non-AV_NOPTS_VALUE PTS seen in the stream.</dd> 
<dt><b>startdts</b></dt> 
<dd>First non-AV_NOPTS_VALUE DTS seen in the stream.</dd> 
<dt><b>duration</b></dt> 
 
<dt><b>d</b></dt> 
<dd>Packet duration, in timebase units.</dd> 
<dt><b>pos</b></dt> 
<dd>Packet position in input; may be -1 when unknown or not set.</dd> 
<dt><b>size</b></dt> 
<dd>Packet size, in bytes.</dd> 
<dt><b>key</b></dt> 
<dd>Whether packet is marked as a keyframe.</dd> 
<dt><b>state</b></dt> 
<dd>A pseudo random integer, primarily derived from the content of packet payload.</dd>
</dl>
<p><i>Examples</i></p>
<p>Apply modification to every byte but don't drop any packets.</p>

<pre>        ffmpeg -i INPUT -c copy -bsf noise=1 output.mkv
</pre>
<p>Drop every video packet not marked as a keyframe after timestamp 30s but do not modify any of the remaining packets.</p>

<pre>        ffmpeg -i INPUT -c copy -bsf:v noise=drop='gt(pts*tb\,30)*not(key)' output.mkv
</pre>
<p>Drop one second of audio every 10 seconds and add some random noise to the rest.</p>

<pre>        ffmpeg -i INPUT -c copy -bsf:a noise=amount=-1:drop='between(mod(pts*tb\,10)\,9\,10)' output.mkv
</pre> <h3>null</h3>
<p>This bitstream filter passes the packets through unchanged.</p> <h3>pcm_rechunk</h3>
<p>Repacketize PCM audio to a fixed number of samples per packet or a fixed packet rate per second. This is similar to the <b>asetnsamples audio</b> <b>filter</b> but works on audio packets instead of audio frames.</p>
<dl> 
<dt><b>nb_out_samples, n</b></dt> 
<dd>Set the number of samples per each output audio packet. The number is intended as the number of samples <i>per each channel</i>. Default value is 1024.</dd> 
<dt><b>pad, p</b></dt> 
<dd>If set to 1, the filter will pad the last audio packet with silence, so that it will contain the same number of samples (or roughly the same number of samples, see <b>frame_rate</b>) as the previous ones. Default value is 1.</dd> 
<dt><b>frame_rate, r</b></dt> 
<dd>This option makes the filter output a fixed number of packets per second instead of a fixed number of samples per packet. If the audio sample rate is not divisible by the frame rate then the number of samples will not be constant but will vary slightly so that each packet will start as close to the frame boundary as possible. Using this option has precedence over <b>nb_out_samples</b>.</dd>
</dl>
<p>You can generate the well known 1602-1601-1602-1601-1602 pattern of 48kHz audio for NTSC frame rate using the <b>frame_rate</b> option.</p>

<pre>        ffmpeg -f lavfi -i sine=r=48000:d=1 -c pcm_s16le -bsf pcm_rechunk=r=30000/1001 -f framecrc -
</pre> <h3>pgs_frame_merge</h3>
<p>Merge a sequence of PGS Subtitle segments ending with an &quot;end of display set&quot; segment into a single packet.</p>
<p>This is required by some containers that support PGS subtitles (muxer &quot;matroska&quot;).</p> <h3>prores_metadata</h3>
<p>Modify color property metadata embedded in prores stream.</p>
<dl> 
<dt><b>color_primaries</b></dt> 
<dd>Set the color primaries. Available values are:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Keep the same color primaries property (default).</dd> 
<dt><b>unknown</b></dt> 
 
<dt><b>bt709</b></dt> 
 
<dt><b>bt470bg</b></dt> 
<dd>BT601 625</dd> 
<dt><b>smpte170m</b></dt> 
<dd>BT601 525</dd> 
<dt><b>bt2020</b></dt> 
 
<dt><b>smpte431</b></dt> 
<dd>DCI P3</dd> 
<dt><b>smpte432</b></dt> 
<dd>P3 D65</dd>
</dl> 
<dl> 
<dt><b>transfer_characteristics</b></dt> 
<dd>Set the color transfer. Available values are:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Keep the same transfer characteristics property (default).</dd> 
<dt><b>unknown</b></dt> 
 
<dt><b>bt709</b></dt> 
<dd>BT 601, BT 709, BT 2020</dd> 
<dt><b>smpte2084</b></dt> 
<dd>SMPTE ST 2084</dd> 
<dt><b>arib-std-b67</b></dt> 
<dd>ARIB STD-B67</dd>
</dl> 
<dl> 
<dt><b>matrix_coefficients</b></dt> 
<dd>Set the matrix coefficient. Available values are:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Keep the same colorspace property (default).</dd> 
<dt><b>unknown</b></dt> 
 
<dt><b>bt709</b></dt> 
 
<dt><b>smpte170m</b></dt> 
<dd>BT 601</dd> 
<dt><b>bt2020nc</b></dt> 

</dl> 
<p>Set Rec709 colorspace for each frame of the file</p>

<pre>        ffmpeg -i INPUT -c copy -bsf:v prores_metadata=color_primaries=bt709:color_trc=bt709:colorspace=bt709 output.mov
</pre>
<p>Set Hybrid Log-Gamma parameters for each frame of the file</p>

<pre>        ffmpeg -i INPUT -c copy -bsf:v prores_metadata=color_primaries=bt2020:color_trc=arib-std-b67:colorspace=bt2020nc output.mov
</pre> <h3>remove_extra</h3>
<p>Remove extradata from packets.</p>
<p>It accepts the following parameter:</p>
<dl> 
<dt><b>freq</b></dt> 
<dd>Set which frame types to remove extradata from.</dd>
</dl> <dl> 
<dt><b>k</b></dt> 
<dd>Remove extradata from non-keyframes only.</dd> 
<dt><b>keyframe</b></dt> 
<dd>Remove extradata from keyframes only.</dd> 
<dt><b>e, all</b></dt> 
<dd>Remove extradata from all frames.</dd>
</dl>  <h3>setts</h3>
<p>Set PTS and DTS in packets.</p>
<p>It accepts the following parameters:</p>
<dl> 
<dt><b>ts</b></dt> 
 
<dt><b>pts</b></dt> 
 
<dt><b>dts</b></dt> 
<dd>Set expressions for PTS, DTS or both.</dd> 
<dt><b>duration</b></dt> 
<dd>Set expression for duration.</dd> 
<dt><b>time_base</b></dt> 
<dd>Set output time base.</dd> 
<dt><b>prescale</b></dt> 
<dd>Set whether to convert time fields to user-set output time base before evaluation of expressions. Defaults to 0.</dd>
</dl>
<p>The expressions are evaluated through the eval API and can contain the following constants:</p>
<dl> 
<dt><b>N</b></dt> 
<dd>The count of the input packet. Starting from 0.</dd> 
<dt><b>TS</b></dt> 
<dd>The demux timestamp in input in case of &quot;ts&quot; or &quot;dts&quot; option or presentation timestamp in case of &quot;pts&quot; option.</dd> 
<dt><b>POS</b></dt> 
<dd>The original position in the file of the packet, or undefined if undefined for the current packet</dd> 
<dt><b>DTS</b></dt> 
<dd>The demux timestamp in input.</dd> 
<dt><b>PTS</b></dt> 
<dd>The presentation timestamp in input.</dd> 
<dt><b>DURATION</b></dt> 
<dd>The duration in input.</dd> 
<dt><b>STARTDTS</b></dt> 
<dd>The DTS of the first packet.</dd> 
<dt><b>STARTPTS</b></dt> 
<dd>The PTS of the first packet.</dd> 
<dt><b>PREV_INDTS</b></dt> 
<dd>The previous input DTS.</dd> 
<dt><b>PREV_INPTS</b></dt> 
<dd>The previous input PTS.</dd> 
<dt><b>PREV_INDURATION</b></dt> 
<dd>The previous input duration.</dd> 
<dt><b>PREV_OUTDTS</b></dt> 
<dd>The previous output DTS.</dd> 
<dt><b>PREV_OUTPTS</b></dt> 
<dd>The previous output PTS.</dd> 
<dt><b>PREV_OUTDURATION</b></dt> 
<dd>The previous output duration.</dd> 
<dt><b>NEXT_DTS</b></dt> 
<dd>The next input DTS.</dd> 
<dt><b>NEXT_PTS</b></dt> 
<dd>The next input PTS.</dd> 
<dt><b>NEXT_DURATION</b></dt> 
<dd>The next input duration.</dd> 
<dt><b>TB</b></dt> 
<dd>The timebase in which time fields are denominated. The user-set output timebase if prescale is enabled, else the input timebase.</dd> 
<dt><b>TB_OUT</b></dt> 
<dd>The output timebase.</dd> 
<dt><b>SR</b></dt> 
<dd>The sample rate of stream packet belongs.</dd> 
<dt><b>NOPTS</b></dt> 
<dd>The AV_NOPTS_VALUE constant.</dd>
</dl>
<p>For example, to set PTS equal to DTS (not recommended if B-frames are involved):</p>

<pre>        ffmpeg -i INPUT -c:a copy -bsf:a setts=pts=DTS out.mkv
</pre> <h3>showinfo</h3>
<p>Log basic packet information. Mainly useful for testing, debugging, and development.</p> <h3>smpte436m_to_eia608</h3>
<p>Convert from a &quot;SMPTE_436M_ANC&quot; data stream to a &quot;EIA_608&quot; stream, extracting the closed captions from CTA-708 CDP VANC packets, and ignoring all other data.</p> <h3>text2movsub</h3>
<p>Convert text subtitles to MOV subtitles (as used by the &quot;mov_text&quot; codec) with metadata headers.</p>
<p>See also the <b>mov2textsub</b> filter.</p> <h3>trace_headers</h3>
<p>Log trace output containing all syntax elements in the coded stream headers (everything above the level of individual coded blocks). This can be useful for debugging low-level stream issues.</p>
<p>Supports AV1, H.264, H.265, (M)JPEG, MPEG-2 and VP9, but depending on the build only a subset of these may be available.</p> <h3>truehd_core</h3>
<p>Extract the core from a TrueHD stream, dropping ATMOS data.</p> <h3>vp9_metadata</h3>
<p>Modify metadata embedded in a VP9 stream.</p>
<dl> 
<dt><b>color_space</b></dt> 
<dd>Set the color space value in the frame header. Note that any frame set to RGB will be implicitly set to PC range and that RGB is incompatible with profiles 0 and 2.</dd>
</dl> <dl> 
<dt><b>unknown</b></dt> 
 
<dt><b>bt601</b></dt> 
 
<dt><b>bt709</b></dt> 
 
<dt><b>smpte170</b></dt> 
 
<dt><b>smpte240</b></dt> 
 
<dt><b>bt2020</b></dt> 
 
<dt><b>rgb</b></dt> 

</dl> 
<dl> 
<dt><b>color_range</b></dt> 
<dd>Set the color range value in the frame header. Note that any value imposed by the color space will take precedence over this value.</dd>
</dl> <dl> 
<dt><b>tv</b></dt> 
 
<dt><b>pc</b></dt> 

</dl>  <h3>vp9_superframe</h3>
<p>Merge VP9 invisible (alt-ref) frames back into VP9 superframes. This fixes merging of split/segmented VP9 streams where the alt-ref frame was split from its visible counterpart.</p> <h3>vp9_superframe_split</h3>
<p>Split VP9 superframes into single frames.</p> <h3>vp9_raw_reorder</h3>
<p>Given a VP9 stream with correct timestamps but possibly out of order, insert additional show-existing-frame packets to correct the ordering.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/3-libavcodec/">libavcodec</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
