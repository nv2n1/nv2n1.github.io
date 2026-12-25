---

title: "ffmpeg-devices(1)"
name: "ffmpeg-devices"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg-devices/"
description: "ffmpeg-devices – FFmpeg devices"
---

<p>ffmpeg-devices – FFmpeg devices</p> <h2>DESCRIPTION</h2>
<p>This document describes the input and output devices provided by the libavdevice library.</p> <h2>DEVICE OPTIONS</h2>
<p>The libavdevice library provides the same interface as libavformat. Namely, an input device is considered like a demuxer, and an output device like a muxer, and the interface and generic device options are the same provided by libavformat (see the ffmpeg-formats manual).</p>
<p>In addition each input or output device may support so-called private options, which are specific for that component.</p>
<p>Options may be set by specifying -<i>option</i> <i>value</i> in the FFmpeg tools, or by setting the value explicitly in the device &quot;AVFormatContext&quot; options or using the <i>libavutil/opt.h</i> API for programmatic use.</p> <h2>INPUT DEVICES</h2>
<p>Input devices are configured elements in FFmpeg which enable accessing the data coming from a multimedia device attached to your system.</p>
<p>When you configure your FFmpeg build, all the supported input devices are enabled by default. You can list all available ones using the configure option &quot;--list-indevs&quot;.</p>
<p>You can disable all the input devices using the configure option &quot;--disable-indevs&quot;, and selectively enable an input device using the option &quot;--enable-indev=<i>INDEV</i>&quot;, or you can disable a particular input device using the option &quot;--disable-indev=<i>INDEV</i>&quot;.</p>
<p>The option &quot;-devices&quot; of the ff* tools will display the list of supported input devices.</p>
<p>A description of the currently available input devices follows.</p> <h3>alsa</h3>
<p>ALSA (Advanced Linux Sound Architecture) input device.</p>
<p>To enable this input device during configuration you need libasound installed on your system.</p>
<p>This device allows capturing from an ALSA device. The name of the device to capture has to be an ALSA card identifier.</p>
<p>An ALSA identifier has the syntax:</p>

<pre>        hw:&lt;CARD&gt;[,&lt;DEV&gt;[,&lt;SUBDEV&gt;]]
</pre>
<p>where the <i>DEV</i> and <i>SUBDEV</i> components are optional.</p>
<p>The three arguments (in order: <i>CARD</i>,<i>DEV</i>,<i>SUBDEV</i>) specify card number or identifier, device number and subdevice number (-1 means any).</p>
<p>To see the list of cards currently recognized by your system check the files <i>/proc/asound/cards</i> and <i>/proc/asound/devices</i>.</p>
<p>For example to capture with <b>ffmpeg</b> from an ALSA device with card id 0, you may run the command:</p>

<pre>        ffmpeg -f alsa -i hw:0 alsaout.wav
</pre>
<p>For more information see: &lt;<b>http://www.alsa-project.org/alsa-doc/alsa-lib/pcm.html</b>&gt;</p>
<p><i>Options</i></p>
<dl> 
<dt><b>sample_rate</b></dt> 
<dd>Set the sample rate in Hz. Default is 48000.</dd> 
<dt><b>channels</b></dt> 
<dd>Set the number of channels. Default is 2.</dd>
</dl> <h3>android_camera</h3>
<p>Android camera input device.</p>
<p>This input devices uses the Android Camera2 NDK API which is available on devices with API level 24+. The availability of android_camera is autodetected during configuration.</p>
<p>This device allows capturing from all cameras on an Android device, which are integrated into the Camera2 NDK API.</p>
<p>The available cameras are enumerated internally and can be selected with the <i>camera_index</i> parameter. The input file string is discarded.</p>
<p>Generally the back facing camera has index 0 while the front facing camera has index 1.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>video_size</b></dt> 
<dd>Set the video size given as a string such as 640x480 or hd720. Falls back to the first available configuration reported by Android if requested video size is not available or by default.</dd> 
<dt><b>framerate</b></dt> 
<dd>Set the video framerate. Falls back to the first available configuration reported by Android if requested framerate is not available or by default (-1).</dd> 
<dt><b>camera_index</b></dt> 
<dd>Set the index of the camera to use. Default is 0.</dd> 
<dt><b>input_queue_size</b></dt> 
<dd>Set the maximum number of frames to buffer. Default is 5.</dd>
</dl> <h3>avfoundation</h3>
<p>AVFoundation input device.</p>
<p>AVFoundation is the currently recommended framework by Apple for streamgrabbing on OSX &gt;= 10.7 as well as on iOS.</p>
<p>The input filename has to be given in the following syntax:</p>

<pre>        -i &quot;[[VIDEO]:[AUDIO]]&quot;
</pre>
<p>The first entry selects the video input while the latter selects the audio input. The stream has to be specified by the device name or the device index as shown by the device list. Alternatively, the video and/or audio input device can be chosen by index using the</p>

<pre>    B&lt;-video_device_index E&lt;lt&gt;INDEXE&lt;gt&gt;&gt;
</pre>
<p>and/or</p>

<pre>    B&lt;-audio_device_index E&lt;lt&gt;INDEXE&lt;gt&gt;&gt;
</pre>
<p>, overriding any device name or index given in the input filename.</p>
<p>All available devices can be enumerated by using <b>-list_devices true</b>, listing all device names and corresponding indices.</p>
<p>There are two device name aliases:</p>
<dl> 
<dt>&quot;default&quot;</dt> 
<dd>Select the AVFoundation default device of the corresponding type.</dd> 
<dt>&quot;none&quot;</dt> 
<dd>Do not record the corresponding media type. This is equivalent to specifying an empty device name or index.</dd>
</dl>
<p><i>Options</i></p>
<p>AVFoundation supports the following options:</p>
<dl> 
<dt><b>-list_devices &lt;TRUE|FALSE&gt;</b></dt> 
<dd>If set to true, a list of all available input devices is given showing all device names and indices.</dd> 
<dt><b>-video_device_index &lt;INDEX&gt;</b></dt> 
<dd>Specify the video device by its index. Overrides anything given in the input filename.</dd> 
<dt><b>-audio_device_index &lt;INDEX&gt;</b></dt> 
<dd>Specify the audio device by its index. Overrides anything given in the input filename.</dd> 
<dt><b>-pixel_format &lt;FORMAT&gt;</b></dt> 
<dd>Request the video device to use a specific pixel format. If the specified format is not supported, a list of available formats is given and the first one in this list is used instead. Available pixel formats are: &quot;monob, rgb555be, rgb555le, rgb565be, rgb565le, rgb24, bgr24, 0rgb, bgr0, 0bgr, rgb0, <br/> bgr48be, uyvy422, yuva444p, yuva444p16le, yuv444p, yuv422p16, yuv422p10, yuv444p10, <br/> yuv420p, nv12, yuyv422, gray&quot;</dd> 
<dt><b>-framerate</b></dt> 
<dd>Set the grabbing frame rate. Default is &quot;ntsc&quot;, corresponding to a frame rate of &quot;30000/1001&quot;.</dd> 
<dt><b>-video_size</b></dt> 
<dd>Set the video frame size.</dd> 
<dt><b>-capture_cursor</b></dt> 
<dd>Capture the mouse pointer. Default is 0.</dd> 
<dt><b>-capture_mouse_clicks</b></dt> 
<dd>Capture the screen mouse clicks. Default is 0.</dd> 
<dt><b>-capture_raw_data</b></dt> 
<dd>Capture the raw device data. Default is 0. Using this option may result in receiving the underlying data delivered to the AVFoundation framework. E.g. for muxed devices that sends raw DV data to the framework (like tape-based camcorders), setting this option to false results in extracted video frames captured in the designated pixel format only. Setting this option to true results in receiving the raw DV stream untouched.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Print the list of AVFoundation supported devices and exit:  <pre>        $ ffmpeg -f avfoundation -list_devices true -i &quot;&quot;
    </pre> </li> <li>Record video from video device 0 and audio from audio device 0 into out.avi:  <pre>        $ ffmpeg -f avfoundation -i &quot;0:0&quot; out.avi
    </pre> </li> <li>Record video from video device 2 and audio from audio device 1 into out.avi:  <pre>        $ ffmpeg -f avfoundation -video_device_index 2 -i &quot;:1&quot; out.avi
    </pre> </li> <li>Record video from the system default video device using the pixel format bgr0 and do not record any audio into out.avi:  <pre>        $ ffmpeg -f avfoundation -pixel_format bgr0 -i &quot;default:none&quot; out.avi
    </pre> </li> <li>Record raw DV data from a suitable input device and write the output into out.dv:  <pre>        $ ffmpeg -f avfoundation -capture_raw_data true -i &quot;zr100:none&quot; out.dv
    </pre> </li>
</ul> <h3>decklink</h3>
<p>The decklink input device provides capture capabilities for Blackmagic DeckLink devices.</p>
<p>To enable this input device, you need the Blackmagic DeckLink SDK and you need to configure with the appropriate &quot;--extra-cflags&quot; and &quot;--extra-ldflags&quot;. On Windows, you need to run the IDL files through <b>widl</b>.</p>
<p>DeckLink is very picky about the formats it supports. Pixel format of the input can be set with <b>raw_format</b>. Framerate and video size must be determined for your device with <b>-list_formats 1</b>. Audio sample rate is always 48 kHz and the number of channels can be 2, 8 or 16. Note that all audio channels are bundled in one single audio track.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>list_devices</b></dt> 
<dd>If set to <b>true</b>, print a list of devices and exit. Defaults to <b>false</b>. This option is deprecated, please use the &quot;-sources&quot; option of ffmpeg to list the available input devices.</dd> 
<dt><b>list_formats</b></dt> 
<dd>If set to <b>true</b>, print a list of supported formats and exit. Defaults to <b>false</b>.</dd> 
<dt><b>format_code &lt;FourCC&gt;</b></dt> 
<dd>This sets the input video format to the format given by the FourCC. To see the supported values of your device(s) use <b>list_formats</b>. Note that there is a FourCC <b>'pal '</b> that can also be used as <b>pal</b> (3 letters). Default behavior is autodetection of the input video format, if the hardware supports it.</dd> 
<dt><b>raw_format</b></dt> 
<dd>Set the pixel format of the captured video. Available values are:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>This is the default which means 8-bit YUV 422 or 8-bit ARGB if format autodetection is used, 8-bit YUV 422 otherwise.</dd> 
<dt><b>uyvy422</b></dt> 
<dd>8-bit YUV 422.</dd> 
<dt><b>yuv422p10</b></dt> 
<dd>10-bit YUV 422.</dd> 
<dt><b>argb</b></dt> 
<dd>8-bit RGB.</dd> 
<dt><b>bgra</b></dt> 
<dd>8-bit RGB.</dd> 
<dt><b>rgb10</b></dt> 
<dd>10-bit RGB.</dd>
</dl> 
<dl> 
<dt><b>teletext_lines</b></dt> 
<dd>If set to nonzero, an additional teletext stream will be captured from the vertical ancillary data. Both SD PAL (576i) and HD (1080i or 1080p) sources are supported. In case of HD sources, OP47 packets are decoded. <p>This option is a bitmask of the SD PAL VBI lines captured, specifically lines 6 to 22, and lines 318 to 335. Line 6 is the LSB in the mask. Selected lines which do not contain teletext information will be ignored. You can use the special <b>all</b> constant to select all possible lines, or <b>standard</b> to skip lines 6, 318 and 319, which are not compatible with all receivers.</p> <p>For SD sources, ffmpeg needs to be compiled with &quot;--enable-libzvbi&quot;. For HD sources, on older (pre-4K) DeckLink card models you have to capture in 10 bit mode.</p> </dd> 
<dt><b>channels</b></dt> 
<dd>Defines number of audio channels to capture. Must be <b>2</b>, <b>8</b> or <b>16</b>. Defaults to <b>2</b>.</dd> 
<dt><b>duplex_mode</b></dt> 
<dd>Sets the decklink device duplex/profile mode. Must be <b>unset</b>, <b>half</b>, <b>full</b>, <b>one_sub_device_full</b>, <b>one_sub_device_half</b>, <b>two_sub_device_full</b>, <b>four_sub_device_half</b> Defaults to <b>unset</b>. <p>Note: DeckLink SDK 11.0 have replaced the duplex property by a profile property. For the DeckLink Duo 2 and DeckLink Quad 2, a profile is shared between any 2 sub-devices that utilize the same connectors. For the DeckLink 8K Pro, a profile is shared between all 4 sub-devices. So DeckLink 8K Pro support four profiles.</p> <p>Valid profile modes for DeckLink 8K Pro(with DeckLink SDK &gt;= 11.0): <b>one_sub_device_full</b>, <b>one_sub_device_half</b>, <b>two_sub_device_full</b>, <b>four_sub_device_half</b></p> <p>Valid profile modes for DeckLink Quad 2 and DeckLink Duo 2: <b>half</b>, <b>full</b></p> </dd> 
<dt><b>timecode_format</b></dt> 
<dd>Timecode type to include in the frame and video stream metadata. Must be <b>none</b>, <b>rp188vitc</b>, <b>rp188vitc2</b>, <b>rp188ltc</b>, <b>rp188hfr</b>, <b>rp188any</b>, <b>vitc</b>, <b>vitc2</b>, or <b>serial</b>. Defaults to <b>none</b> (not included). <p>In order to properly support 50/60 fps timecodes, the ordering of the queried timecode types for <b>rp188any</b> is HFR, VITC1, VITC2 and LTC for &gt;30 fps content. Note that this is slightly different to the ordering used by the DeckLink API, which is HFR, VITC1, LTC, VITC2.</p> </dd> 
<dt><b>video_input</b></dt> 
<dd>Sets the video input source. Must be <b>unset</b>, <b>sdi</b>, <b>hdmi</b>, <b>optical_sdi</b>, <b>component</b>, <b>composite</b> or <b>s_video</b>. Defaults to <b>unset</b>.</dd> 
<dt><b>audio_input</b></dt> 
<dd>Sets the audio input source. Must be <b>unset</b>, <b>embedded</b>, <b>aes_ebu</b>, <b>analog</b>, <b>analog_xlr</b>, <b>analog_rca</b> or <b>microphone</b>. Defaults to <b>unset</b>.</dd> 
<dt><b>video_pts</b></dt> 
<dd>Sets the video packet timestamp source. Must be <b>video</b>, <b>audio</b>, <b>reference</b>, <b>wallclock</b> or <b>abs_wallclock</b>. Defaults to <b>video</b>.</dd> 
<dt><b>audio_pts</b></dt> 
<dd>Sets the audio packet timestamp source. Must be <b>video</b>, <b>audio</b>, <b>reference</b>, <b>wallclock</b> or <b>abs_wallclock</b>. Defaults to <b>audio</b>.</dd> 
<dt><b>draw_bars</b></dt> 
<dd>If set to <b>true</b>, color bars are drawn in the event of a signal loss. Defaults to <b>true</b>. This option is deprecated, please use the &quot;signal_loss_action&quot; option.</dd> 
<dt><b>signal_loss_action</b></dt> 
<dd>Sets the action to take in the event of a signal loss. Accepts one of the following values:</dd>
</dl> <dl> 
<dt><b>1, none</b></dt> 
<dd>Do nothing on signal loss. This usually results in black frames.</dd> 
<dt><b>2, bars</b></dt> 
<dd>Draw color bars on signal loss. Only supported for 8-bit input signals.</dd> 
<dt><b>3, repeat</b></dt> 
<dd>Repeat the last video frame on signal loss.</dd>
</dl> <p>Defaults to <b>bars</b>.</p> <dl> 
<dt><b>queue_size</b></dt> 
<dd>Sets maximum input buffer size in bytes. If the buffering reaches this value, incoming frames will be dropped. Defaults to <b>1073741824</b>.</dd> 
<dt><b>audio_depth</b></dt> 
<dd>Sets the audio sample bit depth. Must be <b>16</b> or <b>32</b>. Defaults to <b>16</b>.</dd> 
<dt><b>decklink_copyts</b></dt> 
<dd>If set to <b>true</b>, timestamps are forwarded as they are without removing the initial offset. Defaults to <b>false</b>.</dd> 
<dt><b>timestamp_align</b></dt> 
<dd>Capture start time alignment in seconds. If set to nonzero, input frames are dropped till the system timestamp aligns with configured value. Alignment difference of up to one frame duration is tolerated. This is useful for maintaining input synchronization across N different hardware devices deployed for 'N-way' redundancy. The system time of different hardware devices should be synchronized with protocols such as NTP or PTP, before using this option. Note that this method is not foolproof. In some border cases input synchronization may not happen due to thread scheduling jitters in the OS. Either sync could go wrong by 1 frame or in a rarer case <b>timestamp_align</b> seconds. Defaults to <b>0</b>.</dd> 
<dt><b>wait_for_tc (</b><i>bool</i><b>)</b></dt> 
<dd>Drop frames till a frame with timecode is received. Sometimes serial timecode isn't received with the first input frame. If that happens, the stored stream timecode will be inaccurate. If this option is set to <b>true</b>, input frames are dropped till a frame with timecode is received. Option <i>timecode_format</i> must be specified. Defaults to <b>false</b>.</dd> 
<dt><b>enable_klv(</b><i>bool</i><b>)</b></dt> 
<dd>If set to <b>true</b>, extracts KLV data from VANC and outputs KLV packets. KLV VANC packets are joined based on MID and PSC fields and aggregated into one KLV packet. Defaults to <b>false</b>.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>List input devices:  <pre>        ffmpeg -sources decklink
    </pre> </li> <li>List supported formats:  <pre>        ffmpeg -f decklink -list_formats 1 -i 'Intensity Pro'
    </pre> </li> <li>Capture video clip at 1080i50:  <pre>        ffmpeg -format_code Hi50 -f decklink -i 'Intensity Pro' -c:a copy -c:v copy output.avi
    </pre> </li> <li>Capture video clip at 1080i50 10 bit:  <pre>        ffmpeg -raw_format yuv422p10 -format_code Hi50 -f decklink -i 'UltraStudio Mini Recorder' -c:a copy -c:v copy output.avi
    </pre> </li> <li>Capture video clip at 1080i50 with 16 audio channels:  <pre>        ffmpeg -channels 16 -format_code Hi50 -f decklink -i 'UltraStudio Mini Recorder' -c:a copy -c:v copy output.avi
    </pre> </li>
</ul> <h3>dshow</h3>
<p>Windows DirectShow input device.</p>
<p>DirectShow support is enabled when FFmpeg is built with the mingw-w64 project. Currently only audio and video devices are supported.</p>
<p>Multiple devices may be opened as separate inputs, but they may also be opened on the same input, which should improve synchronism between them.</p>
<p>The input name should be in the format:</p>

<pre>        &lt;TYPE&gt;=&lt;NAME&gt;[:&lt;TYPE&gt;=&lt;NAME&gt;]
</pre>
<p>where <i>TYPE</i> can be either <i>audio</i> or <i>video</i>, and <i>NAME</i> is the device's name or alternative name..</p>
<p><i>Options</i></p>
<p>If no options are specified, the device's defaults are used. If the device does not support the requested options, it will fail to open.</p>
<dl> 
<dt><b>video_size</b></dt> 
<dd>Set the video size in the captured video.</dd> 
<dt><b>framerate</b></dt> 
<dd>Set the frame rate in the captured video.</dd> 
<dt><b>sample_rate</b></dt> 
<dd>Set the sample rate (in Hz) of the captured audio.</dd> 
<dt><b>sample_size</b></dt> 
<dd>Set the sample size (in bits) of the captured audio.</dd> 
<dt><b>channels</b></dt> 
<dd>Set the number of channels in the captured audio.</dd> 
<dt><b>list_devices</b></dt> 
<dd>If set to <b>true</b>, print a list of devices and exit.</dd> 
<dt><b>list_options</b></dt> 
<dd>If set to <b>true</b>, print a list of selected device's options and exit.</dd> 
<dt><b>video_device_number</b></dt> 
<dd>Set video device number for devices with the same name (starts at 0, defaults to 0).</dd> 
<dt><b>audio_device_number</b></dt> 
<dd>Set audio device number for devices with the same name (starts at 0, defaults to 0).</dd> 
<dt><b>pixel_format</b></dt> 
<dd>Select pixel format to be used by DirectShow. This may only be set when the video codec is not set or set to rawvideo.</dd> 
<dt><b>audio_buffer_size</b></dt> 
<dd>Set audio device buffer size in milliseconds (which can directly impact latency, depending on the device). Defaults to using the audio device's default buffer size (typically some multiple of 500ms). Setting this value too low can degrade performance. See also &lt;<b>http://msdn.microsoft.com/en-us/library/windows/desktop/dd377582(v=vs.85).aspx</b>&gt;</dd> 
<dt><b>video_pin_name</b></dt> 
<dd>Select video capture pin to use by name or alternative name.</dd> 
<dt><b>audio_pin_name</b></dt> 
<dd>Select audio capture pin to use by name or alternative name.</dd> 
<dt><b>crossbar_video_input_pin_number</b></dt> 
<dd>Select video input pin number for crossbar device. This will be routed to the crossbar device's Video Decoder output pin. Note that changing this value can affect future invocations (sets a new default) until system reboot occurs.</dd> 
<dt><b>crossbar_audio_input_pin_number</b></dt> 
<dd>Select audio input pin number for crossbar device. This will be routed to the crossbar device's Audio Decoder output pin. Note that changing this value can affect future invocations (sets a new default) until system reboot occurs.</dd> 
<dt><b>show_video_device_dialog</b></dt> 
<dd>If set to <b>true</b>, before capture starts, popup a display dialog to the end user, allowing them to change video filter properties and configurations manually. Note that for crossbar devices, adjusting values in this dialog may be needed at times to toggle between PAL (25 fps) and NTSC (29.97) input frame rates, sizes, interlacing, etc. Changing these values can enable different scan rates/frame rates and avoiding green bars at the bottom, flickering scan lines, etc. Note that with some devices, changing these properties can also affect future invocations (sets new defaults) until system reboot occurs.</dd> 
<dt><b>show_audio_device_dialog</b></dt> 
<dd>If set to <b>true</b>, before capture starts, popup a display dialog to the end user, allowing them to change audio filter properties and configurations manually.</dd> 
<dt><b>show_video_crossbar_connection_dialog</b></dt> 
<dd>If set to <b>true</b>, before capture starts, popup a display dialog to the end user, allowing them to manually modify crossbar pin routings, when it opens a video device.</dd> 
<dt><b>show_audio_crossbar_connection_dialog</b></dt> 
<dd>If set to <b>true</b>, before capture starts, popup a display dialog to the end user, allowing them to manually modify crossbar pin routings, when it opens an audio device.</dd> 
<dt><b>show_analog_tv_tuner_dialog</b></dt> 
<dd>If set to <b>true</b>, before capture starts, popup a display dialog to the end user, allowing them to manually modify TV channels and frequencies.</dd> 
<dt><b>show_analog_tv_tuner_audio_dialog</b></dt> 
<dd>If set to <b>true</b>, before capture starts, popup a display dialog to the end user, allowing them to manually modify TV audio (like mono vs. stereo, Language A,B or C).</dd> 
<dt><b>audio_device_load</b></dt> 
<dd>Load an audio capture filter device from file instead of searching it by name. It may load additional parameters too, if the filter supports the serialization of its properties to. To use this an audio capture source has to be specified, but it can be anything even fake one.</dd> 
<dt><b>audio_device_save</b></dt> 
<dd>Save the currently used audio capture filter device and its parameters (if the filter supports it) to a file. If a file with the same name exists it will be overwritten.</dd> 
<dt><b>video_device_load</b></dt> 
<dd>Load a video capture filter device from file instead of searching it by name. It may load additional parameters too, if the filter supports the serialization of its properties to. To use this a video capture source has to be specified, but it can be anything even fake one.</dd> 
<dt><b>video_device_save</b></dt> 
<dd>Save the currently used video capture filter device and its parameters (if the filter supports it) to a file. If a file with the same name exists it will be overwritten.</dd> 
<dt><b>use_video_device_timestamps</b></dt> 
<dd>If set to <b>false</b>, the timestamp for video frames will be derived from the wallclock instead of the timestamp provided by the capture device. This allows working around devices that provide unreliable timestamps.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Print the list of DirectShow supported devices and exit:  <pre>        $ ffmpeg -list_devices true -f dshow -i dummy
    </pre> </li> <li>Open video device <i>Camera</i>:  <pre>        $ ffmpeg -f dshow -i video=&quot;Camera&quot;
    </pre> </li> <li>Open second video device with name <i>Camera</i>:  <pre>        $ ffmpeg -f dshow -video_device_number 1 -i video=&quot;Camera&quot;
    </pre> </li> <li>Open video device <i>Camera</i> and audio device <i>Microphone</i>:  <pre>        $ ffmpeg -f dshow -i video=&quot;Camera&quot;:audio=&quot;Microphone&quot;
    </pre> </li> <li>Print the list of supported options in selected device and exit:  <pre>        $ ffmpeg -list_options true -f dshow -i video=&quot;Camera&quot;
    </pre> </li> <li>Specify pin names to capture by name or alternative name, specify alternative device name:  <pre>        $ ffmpeg -f dshow -audio_pin_name &quot;Audio Out&quot; -video_pin_name 2 -i video=video=&quot;@device_pnp_\\?\pci#ven_1a0a&amp;dev_6200&amp;subsys_62021461&amp;rev_01#4&amp;e2c7dd6&amp;0&amp;00e1#{65e8773d-8f56-11d0-a3b9-00a0c9223196}\{ca465100-deb0-4d59-818f-8c477184adf6}&quot;:audio=&quot;Microphone&quot;
    </pre> </li> <li>Configure a crossbar device, specifying crossbar pins, allow user to adjust video capture properties at startup:  <pre>        $ ffmpeg -f dshow -show_video_device_dialog true -crossbar_video_input_pin_number 0
             -crossbar_audio_input_pin_number 3 -i video=&quot;AVerMedia BDA Analog Capture&quot;:audio=&quot;AVerMedia BDA Analog Capture&quot;
    </pre> </li>
</ul> <h3>fbdev</h3>
<p>Linux framebuffer input device.</p>
<p>The Linux framebuffer is a graphic hardware-independent abstraction layer to show graphics on a computer monitor, typically on the console. It is accessed through a file device node, usually <i>/dev/fb0</i>.</p>
<p>For more detailed information read the file Documentation/fb/framebuffer.txt included in the Linux source tree.</p>
<p>See also &lt;<b>http://linux-fbdev.sourceforge.net/</b>&gt;, and <b>fbset</b>(1).</p>
<p>To record from the framebuffer device <i>/dev/fb0</i> with <b>ffmpeg</b>:</p>

<pre>        ffmpeg -f fbdev -framerate 10 -i /dev/fb0 out.avi
</pre>
<p>You can take a single screenshot image with the command:</p>

<pre>        ffmpeg -f fbdev -framerate 1 -i /dev/fb0 -frames:v 1 screenshot.jpeg
</pre>
<p><i>Options</i></p>
<dl> 
<dt><b>framerate</b></dt> 
<dd>Set the frame rate. Default is 25.</dd>
</dl> <h3>gdigrab</h3>
<p>Win32 GDI-based screen capture device.</p>
<p>This device allows you to capture a region of the display on Windows.</p>
<p>Amongst options for the input filenames are such elements as:</p>

<pre>        desktop
</pre>
<p>or</p>

<pre>        title=&lt;window_title&gt;
</pre>
<p>or</p>

<pre>        hwnd=&lt;window_hwnd&gt;
</pre>
<p>The first option will capture the entire desktop, or a fixed region of the desktop. The second and third options will instead capture the contents of a single window, regardless of its position on the screen.</p>
<p>For example, to grab the entire desktop using <b>ffmpeg</b>:</p>

<pre>        ffmpeg -f gdigrab -framerate 6 -i desktop out.mpg
</pre>
<p>Grab a 640x480 region at position &quot;10,20&quot;:</p>

<pre>        ffmpeg -f gdigrab -framerate 6 -offset_x 10 -offset_y 20 -video_size vga -i desktop out.mpg
</pre>
<p>Grab the contents of the window named &quot;Calculator&quot;</p>

<pre>        ffmpeg -f gdigrab -framerate 6 -i title=Calculator out.mpg
</pre>
<p><i>Options</i></p>
<dl> 
<dt><b>draw_mouse</b></dt> 
<dd>Specify whether to draw the mouse pointer. Use the value 0 to not draw the pointer. Default value is 1.</dd> 
<dt><b>framerate</b></dt> 
<dd>Set the grabbing frame rate. Default value is &quot;ntsc&quot;, corresponding to a frame rate of &quot;30000/1001&quot;.</dd> 
<dt><b>show_region</b></dt> 
<dd>Show grabbed region on screen. <p>If <i>show_region</i> is specified with 1, then the grabbing region will be indicated on screen. With this option, it is easy to know what is being grabbed if only a portion of the screen is grabbed.</p> <p>Note that <i>show_region</i> is incompatible with grabbing the contents of a single window.</p> <p>For example:</p>  <pre>        ffmpeg -f gdigrab -show_region 1 -framerate 6 -video_size cif -offset_x 10 -offset_y 20 -i desktop out.mpg
    </pre> </dd> 
<dt><b>video_size</b></dt> 
<dd>Set the video frame size. The default is to capture the full screen if <i>desktop</i> is selected, or the full window size if <i>title=window_title</i> is selected.</dd> 
<dt><b>offset_x</b></dt> 
<dd>When capturing a region with <i>video_size</i>, set the distance from the left edge of the screen or desktop. <p>Note that the offset calculation is from the top left corner of the primary monitor on Windows. If you have a monitor positioned to the left of your primary monitor, you will need to use a negative <i>offset_x</i> value to move the region to that monitor.</p> </dd> 
<dt><b>offset_y</b></dt> 
<dd>When capturing a region with <i>video_size</i>, set the distance from the top edge of the screen or desktop. <p>Note that the offset calculation is from the top left corner of the primary monitor on Windows. If you have a monitor positioned above your primary monitor, you will need to use a negative <i>offset_y</i> value to move the region to that monitor.</p> </dd>
</dl> <h3>iec61883</h3>
<p>FireWire DV/HDV input device using libiec61883.</p>
<p>To enable this input device, you need libiec61883, libraw1394 and libavc1394 installed on your system. Use the configure option &quot;--enable-libiec61883&quot; to compile with the device enabled.</p>
<p>The iec61883 capture device supports capturing from a video device connected via IEEE1394 (FireWire), using libiec61883 and the new Linux FireWire stack (juju). This is the default DV/HDV input method in Linux Kernel 2.6.37 and later, since the old FireWire stack was removed.</p>
<p>Specify the FireWire port to be used as input file, or &quot;auto&quot; to choose the first port connected.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>dvtype</b></dt> 
<dd>Override autodetection of DV/HDV. This should only be used if auto detection does not work, or if usage of a different device type should be prohibited. Treating a DV device as HDV (or vice versa) will not work and result in undefined behavior. The values <b>auto</b>, <b>dv</b> and <b>hdv</b> are supported.</dd> 
<dt><b>dvbuffer</b></dt> 
<dd>Set maximum size of buffer for incoming data, in frames. For DV, this is an exact value. For HDV, it is not frame exact, since HDV does not have a fixed frame size.</dd> 
<dt><b>dvguid</b></dt> 
<dd>Select the capture device by specifying its GUID. Capturing will only be performed from the specified device and fails if no device with the given GUID is found. This is useful to select the input if multiple devices are connected at the same time. Look at /sys/bus/firewire/devices to find out the GUIDs.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Grab and show the input of a FireWire DV/HDV device.  <pre>        ffplay -f iec61883 -i auto
    </pre> </li> <li>Grab and record the input of a FireWire DV/HDV device, using a packet buffer of 100000 packets if the source is HDV.  <pre>        ffmpeg -f iec61883 -i auto -dvbuffer 100000 out.mpg
    </pre> </li>
</ul> <h3>jack</h3>
<p>JACK input device.</p>
<p>To enable this input device during configuration you need libjack installed on your system.</p>
<p>A JACK input device creates one or more JACK writable clients, one for each audio channel, with name <i>client_name</i>:input_<i>N</i>, where <i>client_name</i> is the name provided by the application, and <i>N</i> is a number which identifies the channel. Each writable client will send the acquired data to the FFmpeg input device.</p>
<p>Once you have created one or more JACK readable clients, you need to connect them to one or more JACK writable clients.</p>
<p>To connect or disconnect JACK clients you can use the <b>jack_connect</b> and <b>jack_disconnect</b> programs, or do it through a graphical interface, for example with <b>qjackctl</b>.</p>
<p>To list the JACK clients and their properties you can invoke the command <b>jack_lsp</b>.</p>
<p>Follows an example which shows how to capture a JACK readable client with <b>ffmpeg</b>.</p>

<pre>        # Create a JACK writable client with name &quot;ffmpeg&quot;.
        $ ffmpeg -f jack -i ffmpeg -y out.wav
        
        # Start the sample jack_metro readable client.
        $ jack_metro -b 120 -d 0.2 -f 4000
        
        # List the current JACK clients.
        $ jack_lsp -c
        system:capture_1
        system:capture_2
        system:playback_1
        system:playback_2
        ffmpeg:input_1
        metro:120_bpm
        
        # Connect metro to the ffmpeg writable client.
        $ jack_connect metro:120_bpm ffmpeg:input_1
</pre>
<p>For more information read: &lt;<b>http://jackaudio.org/</b>&gt;</p>
<p><i>Options</i></p>
<dl> 
<dt><b>channels</b></dt> 
<dd>Set the number of channels. Default is 2.</dd>
</dl> <h3>kmsgrab</h3>
<p>KMS video input device.</p>
<p>Captures the KMS scanout framebuffer associated with a specified CRTC or plane as a DRM object that can be passed to other hardware functions.</p>
<p>Requires either DRM master or CAP_SYS_ADMIN to run.</p>
<p>If you don't understand what all of that means, you probably don't want this. Look at <b>x11grab</b> instead.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>device</b></dt> 
<dd>DRM device to capture on. Defaults to <b>/dev/dri/card0</b>.</dd> 
<dt><b>format</b></dt> 
<dd>Pixel format of the framebuffer. This can be autodetected if you are running Linux 5.7 or later, but needs to be provided for earlier versions. Defaults to <b>bgr0</b>, which is the most common format used by the Linux console and Xorg X server.</dd> 
<dt><b>format_modifier</b></dt> 
<dd>Format modifier to signal on output frames. This is necessary to import correctly into some APIs. It can be autodetected if you are running Linux 5.7 or later, but will need to be provided explicitly when needed in earlier versions. See the libdrm documentation for possible values.</dd> 
<dt><b>crtc_id</b></dt> 
<dd>KMS CRTC ID to define the capture source. The first active plane on the given CRTC will be used.</dd> 
<dt><b>plane_id</b></dt> 
<dd>KMS plane ID to define the capture source. Defaults to the first active plane found if neither <b>crtc_id</b> nor <b>plane_id</b> are specified.</dd> 
<dt><b>framerate</b></dt> 
<dd>Framerate to capture at. This is not synchronised to any page flipping or framebuffer changes - it just defines the interval at which the framebuffer is sampled. Sampling faster than the framebuffer update rate will generate independent frames with the same content. Defaults to 30.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Capture from the first active plane, download the result to normal frames and encode. This will only work if the framebuffer is both linear and mappable - if not, the result may be scrambled or fail to download.  <pre>        ffmpeg -f kmsgrab -i - -vf 'hwdownload,format=bgr0' output.mp4
    </pre> </li> <li>Capture from CRTC ID 42 at 60fps, map the result to VAAPI, convert to NV12 and encode as H.264.  <pre>        ffmpeg -crtc_id 42 -framerate 60 -f kmsgrab -i - -vf 'hwmap=derive_device=vaapi,scale_vaapi=w=1920:h=1080:format=nv12' -c:v h264_vaapi output.mp4
    </pre> </li> <li>To capture only part of a plane the output can be cropped - this can be used to capture a single window, as long as it has a known absolute position and size. For example, to capture and encode the middle quarter of a 1920x1080 plane:  <pre>        ffmpeg -f kmsgrab -i - -vf 'hwmap=derive_device=vaapi,crop=960:540:480:270,scale_vaapi=960:540:nv12' -c:v h264_vaapi output.mp4
    </pre> </li>
</ul> <h3>lavfi</h3>
<p>Libavfilter input virtual device.</p>
<p>This input device reads data from the open output pads of a libavfilter filtergraph.</p>
<p>For each filtergraph open output, the input device will create a corresponding stream which is mapped to the generated output. The filtergraph is specified through the option <b>graph</b>.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>graph</b></dt> 
<dd>Specify the filtergraph to use as input. Each video open output must be labelled by a unique string of the form &quot;out<i>N</i>&quot;, where <i>N</i> is a number starting from 0 corresponding to the mapped input stream generated by the device. The first unlabelled output is automatically assigned to the &quot;out0&quot; label, but all the others need to be specified explicitly. <p>The suffix &quot;+subcc&quot; can be appended to the output label to create an extra stream with the closed captions packets attached to that output (experimental; only for EIA-608 / CEA-708 for now). The subcc streams are created after all the normal streams, in the order of the corresponding stream. For example, if there is &quot;out19+subcc&quot;, &quot;out7+subcc&quot; and up to &quot;out42&quot;, the stream #43 is subcc for stream #7 and stream #44 is subcc for stream #19.</p> <p>If not specified defaults to the filename specified for the input device.</p> </dd> 
<dt><b>graph_file</b></dt> 
<dd>Set the filename of the filtergraph to be read and sent to the other filters. Syntax of the filtergraph is the same as the one specified by the option <i>graph</i>.</dd> 
<dt><b>dumpgraph</b></dt> 
<dd>Dump graph to stderr.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Create a color video stream and play it back with <b>ffplay</b>:  <pre>        ffplay -f lavfi -graph &quot;color=c=pink [out0]&quot; dummy
    </pre> </li> <li>As the previous example, but use filename for specifying the graph description, and omit the &quot;out0&quot; label:  <pre>        ffplay -f lavfi color=c=pink
    </pre> </li> <li>Create three different video test filtered sources and play them:  <pre>        ffplay -f lavfi -graph &quot;testsrc [out0]; testsrc,hflip [out1]; testsrc,negate [out2]&quot; test3
    </pre> </li> <li>Read an audio stream from a file using the amovie source and play it back with <b>ffplay</b>:  <pre>        ffplay -f lavfi &quot;amovie=test.wav&quot;
    </pre> </li> <li>Read an audio stream and a video stream and play it back with <b>ffplay</b>:  <pre>        ffplay -f lavfi &quot;movie=test.avi[out0];amovie=test.wav[out1]&quot;
    </pre> </li> <li>Dump decoded frames to images and Closed Captions to an RCWT backup:  <pre>        ffmpeg -f lavfi -i &quot;movie=test.ts[out0+subcc]&quot; -map v frame%08d.png -map s -c copy -f rcwt subcc.bin
    </pre> </li>
</ul> <h3>libcdio</h3>
<p>Audio-CD input device based on libcdio.</p>
<p>To enable this input device during configuration you need libcdio installed on your system. It requires the configure option &quot;--enable-libcdio&quot;.</p>
<p>This device allows playing and grabbing from an Audio-CD.</p>
<p>For example to copy with <b>ffmpeg</b> the entire Audio-CD in <i>/dev/sr0</i>, you may run the command:</p>

<pre>        ffmpeg -f libcdio -i /dev/sr0 cd.wav
</pre>
<p><i>Options</i></p>
<dl> 
<dt><b>speed</b></dt> 
<dd>Set drive reading speed. Default value is 0. <p>The speed is specified CD-ROM speed units. The speed is set through the libcdio &quot;cdio_cddap_speed_set&quot; function. On many CD-ROM drives, specifying a value too large will result in using the fastest speed.</p> </dd> 
<dt><b>paranoia_mode</b></dt> 
<dd>Set paranoia recovery mode flags. It accepts one of the following values:</dd>
</dl> <dl> 
<dt><b>disable</b></dt> 
 
<dt><b>verify</b></dt> 
 
<dt><b>overlap</b></dt> 
 
<dt><b>neverskip</b></dt> 
 
<dt><b>full</b></dt> 

</dl> <p>Default value is <b>disable</b>.</p>
<p>For more information about the available recovery modes, consult the paranoia project documentation.</p> <h3>libdc1394</h3>
<p>IIDC1394 input device, based on libdc1394 and libraw1394.</p>
<p>Requires the configure option &quot;--enable-libdc1394&quot;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>framerate</b></dt> 
<dd>Set the frame rate. Default is &quot;ntsc&quot;, corresponding to a frame rate of &quot;30000/1001&quot;.</dd> 
<dt><b>pixel_format</b></dt> 
<dd>Select the pixel format. Default is &quot;uyvy422&quot;.</dd> 
<dt><b>video_size</b></dt> 
<dd>Set the video size given as a string such as &quot;640x480&quot; or &quot;hd720&quot;. Default is &quot;qvga&quot;.</dd>
</dl> <h3>openal</h3>
<p>The OpenAL input device provides audio capture on all systems with a working OpenAL 1.1 implementation.</p>
<p>To enable this input device during configuration, you need OpenAL headers and libraries installed on your system, and need to configure FFmpeg with &quot;--enable-openal&quot;.</p>
<p>OpenAL headers and libraries should be provided as part of your OpenAL implementation, or as an additional download (an SDK). Depending on your installation you may need to specify additional flags via the &quot;--extra-cflags&quot; and &quot;--extra-ldflags&quot; for allowing the build system to locate the OpenAL headers and libraries.</p>
<p>An incomplete list of OpenAL implementations follows:</p>
<dl> 
<dt><b>Creative</b></dt> 
<dd>The official Windows implementation, providing hardware acceleration with supported devices and software fallback. See &lt;<b>http://openal.org/</b>&gt;.</dd> 
<dt><b>OpenAL Soft</b></dt> 
<dd>Portable, open source (LGPL) software implementation. Includes backends for the most common sound APIs on the Windows, Linux, Solaris, and BSD operating systems. See &lt;<b>http://kcat.strangesoft.net/openal.html</b>&gt;.</dd> 
<dt><b>Apple</b></dt> 
<dd>OpenAL is part of Core Audio, the official Mac OS X Audio interface. See &lt;<b>http://developer.apple.com/technologies/mac/audio-and-video.html</b>&gt;</dd>
</dl>
<p>This device allows one to capture from an audio input device handled through OpenAL.</p>
<p>You need to specify the name of the device to capture in the provided filename. If the empty string is provided, the device will automatically select the default device. You can get the list of the supported devices by using the option <i>list_devices</i>.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>channels</b></dt> 
<dd>Set the number of channels in the captured audio. Only the values <b>1</b> (monaural) and <b>2</b> (stereo) are currently supported. Defaults to <b>2</b>.</dd> 
<dt><b>sample_size</b></dt> 
<dd>Set the sample size (in bits) of the captured audio. Only the values <b>8</b> and <b>16</b> are currently supported. Defaults to <b>16</b>.</dd> 
<dt><b>sample_rate</b></dt> 
<dd>Set the sample rate (in Hz) of the captured audio. Defaults to <b>44.1k</b>.</dd> 
<dt><b>list_devices</b></dt> 
<dd>If set to <b>true</b>, print a list of devices and exit. Defaults to <b>false</b>.</dd>
</dl>
<p><i>Examples</i></p>
<p>Print the list of OpenAL supported devices and exit:</p>

<pre>        $ ffmpeg -list_devices true -f openal -i dummy out.ogg
</pre>
<p>Capture from the OpenAL device <i>DR-BT101 via PulseAudio</i>:</p>

<pre>        $ ffmpeg -f openal -i 'DR-BT101 via PulseAudio' out.ogg
</pre>
<p>Capture from the default device (note the empty string '' as filename):</p>

<pre>        $ ffmpeg -f openal -i '' out.ogg
</pre>
<p>Capture from two devices simultaneously, writing to two different files, within the same <b>ffmpeg</b> command:</p>

<pre>        $ ffmpeg -f openal -i 'DR-BT101 via PulseAudio' out1.ogg -f openal -i 'ALSA Default' out2.ogg
</pre>
<p>Note: not all OpenAL implementations support multiple simultaneous capture - try the latest OpenAL Soft if the above does not work.</p> <h3>oss</h3>
<p>Open Sound System input device.</p>
<p>The filename to provide to the input device is the device node representing the OSS input device, and is usually set to <i>/dev/dsp</i>.</p>
<p>For example to grab from <i>/dev/dsp</i> using <b>ffmpeg</b> use the command:</p>

<pre>        ffmpeg -f oss -i /dev/dsp /tmp/oss.wav
</pre>
<p>For more information about OSS see: &lt;<b>http://manuals.opensound.com/usersguide/dsp.html</b>&gt;</p>
<p><i>Options</i></p>
<dl> 
<dt><b>sample_rate</b></dt> 
<dd>Set the sample rate in Hz. Default is 48000.</dd> 
<dt><b>channels</b></dt> 
<dd>Set the number of channels. Default is 2.</dd>
</dl> <h3>pulse</h3>
<p>PulseAudio input device.</p>
<p>To enable this output device you need to configure FFmpeg with &quot;--enable-libpulse&quot;.</p>
<p>The filename to provide to the input device is a source device or the string &quot;default&quot;</p>
<p>To list the PulseAudio source devices and their properties you can invoke the command <b>pactl list sources</b>.</p>
<p>More information about PulseAudio can be found on &lt;<b>http://www.pulseaudio.org</b>&gt;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>server</b></dt> 
<dd>Connect to a specific PulseAudio server, specified by an IP address. Default server is used when not provided.</dd> 
<dt><b>name</b></dt> 
<dd>Specify the application name PulseAudio will use when showing active clients, by default it is the &quot;LIBAVFORMAT_IDENT&quot; string.</dd> 
<dt><b>stream_name</b></dt> 
<dd>Specify the stream name PulseAudio will use when showing active streams, by default it is &quot;record&quot;.</dd> 
<dt><b>sample_rate</b></dt> 
<dd>Specify the samplerate in Hz, by default 48kHz is used.</dd> 
<dt><b>channels</b></dt> 
<dd>Specify the channels in use, by default 2 (stereo) is set.</dd> 
<dt><b>frame_size</b></dt> 
<dd>This option does nothing and is deprecated.</dd> 
<dt><b>fragment_size</b></dt> 
<dd>Specify the size in bytes of the minimal buffering fragment in PulseAudio, it will affect the audio latency. By default it is set to 50 ms amount of data.</dd> 
<dt><b>wallclock</b></dt> 
<dd>Set the initial PTS using the current time. Default is 1.</dd>
</dl>
<p><i>Examples</i></p>
<p>Record a stream from default device:</p>

<pre>        ffmpeg -f pulse -i default /tmp/pulse.wav
</pre> <h3>sndio</h3>
<p>sndio input device.</p>
<p>To enable this input device during configuration you need libsndio installed on your system.</p>
<p>The filename to provide to the input device is the device node representing the sndio input device, and is usually set to <i>/dev/audio0</i>.</p>
<p>For example to grab from <i>/dev/audio0</i> using <b>ffmpeg</b> use the command:</p>

<pre>        ffmpeg -f sndio -i /dev/audio0 /tmp/oss.wav
</pre>
<p><i>Options</i></p>
<dl> 
<dt><b>sample_rate</b></dt> 
<dd>Set the sample rate in Hz. Default is 48000.</dd> 
<dt><b>channels</b></dt> 
<dd>Set the number of channels. Default is 2.</dd>
</dl> <h3>video4linux2, v4l2</h3>
<p>Video4Linux2 input video device.</p>
<p>&quot;v4l2&quot; can be used as alias for &quot;video4linux2&quot;.</p>
<p>If FFmpeg is built with v4l-utils support (by using the &quot;--enable-libv4l2&quot; configure option), it is possible to use it with the &quot;-use_libv4l2&quot; input device option.</p>
<p>The name of the device to grab is a file device node, usually Linux systems tend to automatically create such nodes when the device (e.g. an USB webcam) is plugged into the system, and has a name of the kind <i>/dev/videoN</i>, where <i>N</i> is a number associated to the device.</p>
<p>Video4Linux2 devices usually support a limited set of <i>width</i>x<i>height</i> sizes and frame rates. You can check which are supported using <b>-list_formats all</b> for Video4Linux2 devices. Some devices, like TV cards, support one or more standards. It is possible to list all the supported standards using <b>-list_standards all</b>.</p>
<p>The time base for the timestamps is 1 microsecond. Depending on the kernel version and configuration, the timestamps may be derived from the real time clock (origin at the Unix Epoch) or the monotonic clock (origin usually at boot time, unaffected by NTP or manual changes to the clock). The <b>-timestamps abs</b> or <b>-ts abs</b> option can be used to force conversion into the real time clock.</p>
<p>Some usage examples of the video4linux2 device with <b>ffmpeg</b> and <b>ffplay</b>:</p>
<ul> <li>List supported formats for a video4linux2 device:  <pre>        ffplay -f video4linux2 -list_formats all /dev/video0
    </pre> </li> <li>Grab and show the input of a video4linux2 device:  <pre>        ffplay -f video4linux2 -framerate 30 -video_size hd720 /dev/video0
    </pre> </li> <li>Grab and record the input of a video4linux2 device, leave the frame rate and size as previously set:  <pre>        ffmpeg -f video4linux2 -input_format mjpeg -i /dev/video0 out.mpeg
    </pre> </li>
</ul>
<p>For more information about Video4Linux, check &lt;<b>http://linuxtv.org/</b>&gt;.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>standard</b></dt> 
<dd>Set the standard. Must be the name of a supported standard. To get a list of the supported standards, use the <b>list_standards</b> option.</dd> 
<dt><b>channel</b></dt> 
<dd>Set the input channel number. Default to -1, which means using the previously selected channel.</dd> 
<dt><b>video_size</b></dt> 
<dd>Set the video frame size. The argument must be a string in the form <i>WIDTH</i>x<i>HEIGHT</i> or a valid size abbreviation.</dd> 
<dt><b>pixel_format</b></dt> 
<dd>Select the pixel format (only valid for raw video input).</dd> 
<dt><b>input_format</b></dt> 
<dd>Set the preferred pixel format (for raw video) or a codec name. This option allows one to select the input format, when several are available.</dd> 
<dt><b>framerate</b></dt> 
<dd>Set the preferred video frame rate.</dd> 
<dt><b>list_formats</b></dt> 
<dd>List available formats (supported pixel formats, codecs, and frame sizes) and exit. <p>Available values are:</p> </dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Show all available (compressed and non-compressed) formats.</dd> 
<dt><b>raw</b></dt> 
<dd>Show only raw video (non-compressed) formats.</dd> 
<dt><b>compressed</b></dt> 
<dd>Show only compressed formats.</dd>
</dl> 
<dl> 
<dt><b>list_standards</b></dt> 
<dd>List supported standards and exit. <p>Available values are:</p> </dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Show all supported standards.</dd>
</dl> 
<dl> 
<dt><b>timestamps, ts</b></dt> 
<dd>Set type of timestamps for grabbed frames. <p>Available values are:</p> </dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Use timestamps from the kernel.</dd> 
<dt><b>abs</b></dt> 
<dd>Use absolute timestamps (wall clock).</dd> 
<dt><b>mono2abs</b></dt> 
<dd>Force conversion from monotonic to absolute timestamps.</dd>
</dl> <p>Default value is &quot;default&quot;.</p> <dl> 
<dt><b>use_libv4l2</b></dt> 
<dd>Use libv4l2 (v4l-utils) conversion functions. Default is 0.</dd>
</dl> <h3>vfwcap</h3>
<p>VfW (Video for Windows) capture input device.</p>
<p>The filename passed as input is the capture driver number, ranging from 0 to 9. You may use &quot;list&quot; as filename to print a list of drivers. Any other filename will be interpreted as device number 0.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>video_size</b></dt> 
<dd>Set the video frame size.</dd> 
<dt><b>framerate</b></dt> 
<dd>Set the grabbing frame rate. Default value is &quot;ntsc&quot;, corresponding to a frame rate of &quot;30000/1001&quot;.</dd>
</dl> <h3>x11grab</h3>
<p>X11 video input device.</p>
<p>To enable this input device during configuration you need libxcb installed on your system. It will be automatically detected during configuration.</p>
<p>This device allows one to capture a region of an X11 display.</p>
<p>The filename passed as input has the syntax:</p>

<pre>        [&lt;hostname&gt;]:&lt;display_number&gt;.&lt;screen_number&gt;[+&lt;x_offset&gt;,&lt;y_offset&gt;]
</pre>
<p><i>hostname</i>:<i>display_number</i>.<i>screen_number</i> specifies the X11 display name of the screen to grab from. <i>hostname</i> can be omitted, and defaults to &quot;localhost&quot;. The environment variable <b>DISPLAY</b> contains the default display name.</p>
<p><i>x_offset</i> and <i>y_offset</i> specify the offsets of the grabbed area with respect to the top-left border of the X11 screen. They default to 0.</p>
<p>Check the X11 documentation (e.g. <b>man X</b>) for more detailed information.</p>
<p>Use the <b>xdpyinfo</b> program for getting basic information about the properties of your X11 display (e.g. grep for &quot;name&quot; or &quot;dimensions&quot;).</p>
<p>For example to grab from <i>:0.0</i> using <b>ffmpeg</b>:</p>

<pre>        ffmpeg -f x11grab -framerate 25 -video_size cif -i :0.0 out.mpg
</pre>
<p>Grab at position &quot;10,20&quot;:</p>

<pre>        ffmpeg -f x11grab -framerate 25 -video_size cif -i :0.0+10,20 out.mpg
</pre>
<p><i>Options</i></p>
<dl> 
<dt><b>select_region</b></dt> 
<dd>Specify whether to select the grabbing area graphically using the pointer. A value of 1 prompts the user to select the grabbing area graphically by clicking and dragging. A single click with no dragging will select the whole screen. A region with zero width or height will also select the whole screen. This option overwrites the <i>video_size</i>, <i>grab_x</i>, and <i>grab_y</i> options. Default value is 0.</dd> 
<dt><b>draw_mouse</b></dt> 
<dd>Specify whether to draw the mouse pointer. A value of 0 specifies not to draw the pointer. Default value is 1.</dd> 
<dt><b>follow_mouse</b></dt> 
<dd>Make the grabbed area follow the mouse. The argument can be &quot;centered&quot; or a number of pixels <i>PIXELS</i>. <p>When it is specified with &quot;centered&quot;, the grabbing region follows the mouse pointer and keeps the pointer at the center of region; otherwise, the region follows only when the mouse pointer reaches within <i>PIXELS</i> (greater than zero) to the edge of region.</p> <p>For example:</p>  <pre>        ffmpeg -f x11grab -follow_mouse centered -framerate 25 -video_size cif -i :0.0 out.mpg
    </pre> <p>To follow only when the mouse pointer reaches within 100 pixels to edge:</p>  <pre>        ffmpeg -f x11grab -follow_mouse 100 -framerate 25 -video_size cif -i :0.0 out.mpg
    </pre> </dd> 
<dt><b>framerate</b></dt> 
<dd>Set the grabbing frame rate. Default value is &quot;ntsc&quot;, corresponding to a frame rate of &quot;30000/1001&quot;.</dd> 
<dt><b>show_region</b></dt> 
<dd>Show grabbed region on screen. <p>If <i>show_region</i> is specified with 1, then the grabbing region will be indicated on screen. With this option, it is easy to know what is being grabbed if only a portion of the screen is grabbed.</p> </dd> 
<dt><b>region_border</b></dt> 
<dd>Set the region border thickness if <b>-show_region 1</b> is used. Range is 1 to 128 and default is 3 (XCB-based x11grab only). <p>For example:</p>  <pre>        ffmpeg -f x11grab -show_region 1 -framerate 25 -video_size cif -i :0.0+10,20 out.mpg
    </pre> <p>With <i>follow_mouse</i>:</p>  <pre>        ffmpeg -f x11grab -follow_mouse centered -show_region 1 -framerate 25 -video_size cif -i :0.0 out.mpg
    </pre> </dd> 
<dt><b>window_id</b></dt> 
<dd>Grab this window, instead of the whole screen. Default value is 0, which maps to the whole screen (root window). <p>The id of a window can be found using the <b>xwininfo</b> program, possibly with options -tree and -root.</p> <p>If the window is later enlarged, the new area is not recorded. Video ends when the window is closed, unmapped (i.e., iconified) or shrunk beyond the video size (which defaults to the initial window size).</p> <p>This option disables options <b>follow_mouse</b> and <b>select_region</b>.</p> </dd> 
<dt><b>video_size</b></dt> 
<dd>Set the video frame size. Default is the full desktop or window.</dd> 
<dt><b>grab_x</b></dt> 
 
<dt><b>grab_y</b></dt> 
<dd>Set the grabbing region coordinates. They are expressed as offset from the top left corner of the X11 window and correspond to the <i>x_offset</i> and <i>y_offset</i> parameters in the device name. The default value for both options is 0.</dd>
</dl> <h2>OUTPUT DEVICES</h2>
<p>Output devices are configured elements in FFmpeg that can write multimedia data to an output device attached to your system.</p>
<p>When you configure your FFmpeg build, all the supported output devices are enabled by default. You can list all available ones using the configure option &quot;--list-outdevs&quot;.</p>
<p>You can disable all the output devices using the configure option &quot;--disable-outdevs&quot;, and selectively enable an output device using the option &quot;--enable-outdev=<i>OUTDEV</i>&quot;, or you can disable a particular input device using the option &quot;--disable-outdev=<i>OUTDEV</i>&quot;.</p>
<p>The option &quot;-devices&quot; of the ff* tools will display the list of enabled output devices.</p>
<p>A description of the currently available output devices follows.</p> <h3>alsa</h3>
<p>ALSA (Advanced Linux Sound Architecture) output device.</p>
<p><i>Examples</i></p>
<ul> <li>Play a file on default ALSA device:  <pre>        ffmpeg -i INPUT -f alsa default
    </pre> </li> <li>Play a file on soundcard 1, audio device 7:  <pre>        ffmpeg -i INPUT -f alsa hw:1,7
    </pre> </li>
</ul> <h3>AudioToolbox</h3>
<p>AudioToolbox output device.</p>
<p>Allows native output to CoreAudio devices on OSX.</p>
<p>The output filename can be empty (or &quot;-&quot;) to refer to the default system output device or a number that refers to the device index as shown using: &quot;-list_devices true&quot;.</p>
<p>Alternatively, the audio input device can be chosen by index using the</p>

<pre>    B&lt;-audio_device_index E&lt;lt&gt;INDEXE&lt;gt&gt;&gt;
</pre>
<p>, overriding any device name or index given in the input filename.</p>
<p>All available devices can be enumerated by using <b>-list_devices true</b>, listing all device names, UIDs and corresponding indices.</p>
<p><i>Options</i></p>
<p>AudioToolbox supports the following options:</p>
<dl> 
<dt><b>-audio_device_index &lt;INDEX&gt;</b></dt> 
<dd>Specify the audio device by its index. Overrides anything given in the output filename.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Print the list of supported devices and output a sine wave to the default device:  <pre>        $ ffmpeg -f lavfi -i sine=r=44100 -f audiotoolbox -list_devices true -
    </pre> </li> <li>Output a sine wave to the device with the index 2, overriding any output filename:  <pre>        $ ffmpeg -f lavfi -i sine=r=44100 -f audiotoolbox -audio_device_index 2 -
    </pre> </li>
</ul> <h3>caca</h3>
<p>CACA output device.</p>
<p>This output device allows one to show a video stream in CACA window. Only one CACA window is allowed per application, so you can have only one instance of this output device in an application.</p>
<p>To enable this output device you need to configure FFmpeg with &quot;--enable-libcaca&quot;. libcaca is a graphics library that outputs text instead of pixels.</p>
<p>For more information about libcaca, check: &lt;<b>http://caca.zoy.org/wiki/libcaca</b>&gt;</p>
<p><i>Options</i></p>
<dl> 
<dt><b>window_title</b></dt> 
<dd>Set the CACA window title, if not specified default to the filename specified for the output device.</dd> 
<dt><b>window_size</b></dt> 
<dd>Set the CACA window size, can be a string of the form <i>width</i>x<i>height</i> or a video size abbreviation. If not specified it defaults to the size of the input video.</dd> 
<dt><b>driver</b></dt> 
<dd>Set display driver.</dd> 
<dt><b>algorithm</b></dt> 
<dd>Set dithering algorithm. Dithering is necessary because the picture being rendered has usually far more colours than the available palette. The accepted values are listed with &quot;-list_dither algorithms&quot;.</dd> 
<dt><b>antialias</b></dt> 
<dd>Set antialias method. Antialiasing smoothens the rendered image and avoids the commonly seen staircase effect. The accepted values are listed with &quot;-list_dither antialiases&quot;.</dd> 
<dt><b>charset</b></dt> 
<dd>Set which characters are going to be used when rendering text. The accepted values are listed with &quot;-list_dither charsets&quot;.</dd> 
<dt><b>color</b></dt> 
<dd>Set color to be used when rendering text. The accepted values are listed with &quot;-list_dither colors&quot;.</dd> 
<dt><b>list_drivers</b></dt> 
<dd>If set to <b>true</b>, print a list of available drivers and exit.</dd> 
<dt><b>list_dither</b></dt> 
<dd>List available dither options related to the argument. The argument must be one of &quot;algorithms&quot;, &quot;antialiases&quot;, &quot;charsets&quot;, &quot;colors&quot;.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>The following command shows the <b>ffmpeg</b> output is an CACA window, forcing its size to 80x25:  <pre>        ffmpeg -i INPUT -c:v rawvideo -pix_fmt rgb24 -window_size 80x25 -f caca -
    </pre> </li> <li>Show the list of available drivers and exit:  <pre>        ffmpeg -i INPUT -pix_fmt rgb24 -f caca -list_drivers true -
    </pre> </li> <li>Show the list of available dither colors and exit:  <pre>        ffmpeg -i INPUT -pix_fmt rgb24 -f caca -list_dither colors -
    </pre> </li>
</ul> <h3>decklink</h3>
<p>The decklink output device provides playback capabilities for Blackmagic DeckLink devices.</p>
<p>To enable this output device, you need the Blackmagic DeckLink SDK and you need to configure with the appropriate &quot;--extra-cflags&quot; and &quot;--extra-ldflags&quot;. On Windows, you need to run the IDL files through <b>widl</b>.</p>
<p>DeckLink is very picky about the formats it supports. Pixel format is always uyvy422, framerate, field order and video size must be determined for your device with <b>-list_formats 1</b>. Audio sample rate is always 48 kHz.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>list_devices</b></dt> 
<dd>If set to <b>true</b>, print a list of devices and exit. Defaults to <b>false</b>. This option is deprecated, please use the &quot;-sinks&quot; option of ffmpeg to list the available output devices.</dd> 
<dt><b>list_formats</b></dt> 
<dd>If set to <b>true</b>, print a list of supported formats and exit. Defaults to <b>false</b>.</dd> 
<dt><b>preroll</b></dt> 
<dd>Amount of time to preroll video in seconds. Defaults to <b>0.5</b>.</dd> 
<dt><b>duplex_mode</b></dt> 
<dd>Sets the decklink device duplex/profile mode. Must be <b>unset</b>, <b>half</b>, <b>full</b>, <b>one_sub_device_full</b>, <b>one_sub_device_half</b>, <b>two_sub_device_full</b>, <b>four_sub_device_half</b> Defaults to <b>unset</b>. <p>Note: DeckLink SDK 11.0 have replaced the duplex property by a profile property. For the DeckLink Duo 2 and DeckLink Quad 2, a profile is shared between any 2 sub-devices that utilize the same connectors. For the DeckLink 8K Pro, a profile is shared between all 4 sub-devices. So DeckLink 8K Pro support four profiles.</p> <p>Valid profile modes for DeckLink 8K Pro(with DeckLink SDK &gt;= 11.0): <b>one_sub_device_full</b>, <b>one_sub_device_half</b>, <b>two_sub_device_full</b>, <b>four_sub_device_half</b></p> <p>Valid profile modes for DeckLink Quad 2 and DeckLink Duo 2: <b>half</b>, <b>full</b></p> </dd> 
<dt><b>timing_offset</b></dt> 
<dd>Sets the genlock timing pixel offset on the used output. Defaults to <b>unset</b>.</dd> 
<dt><b>link</b></dt> 
<dd>Sets the SDI video link configuration on the used output. Must be <b>unset</b>, <b>single</b> link SDI, <b>dual</b> link SDI or <b>quad</b> link SDI. Defaults to <b>unset</b>.</dd> 
<dt><b>sqd</b></dt> 
<dd>Enable Square Division Quad Split mode for Quad-link SDI output. Must be <b>unset</b>, <b>true</b> or <b>false</b>. Defaults to <b>unset</b>.</dd> 
<dt><b>level_a</b></dt> 
<dd>Enable SMPTE Level A mode on the used output. Must be <b>unset</b>, <b>true</b> or <b>false</b>. Defaults to <b>unset</b>.</dd> 
<dt><b>vanc_queue_size</b></dt> 
<dd>Sets maximum output buffer size in bytes for VANC data. If the buffering reaches this value, outgoing VANC data will be dropped. Defaults to <b>1048576</b>.</dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>List output devices:  <pre>        ffmpeg -sinks decklink
    </pre> </li> <li>List supported formats:  <pre>        ffmpeg -i test.avi -f decklink -list_formats 1 'DeckLink Mini Monitor'
    </pre> </li> <li>Play video clip:  <pre>        ffmpeg -i test.avi -f decklink -pix_fmt uyvy422 'DeckLink Mini Monitor'
    </pre> </li> <li>Play video clip with non-standard framerate or video size:  <pre>        ffmpeg -i test.avi -f decklink -pix_fmt uyvy422 -s 720x486 -r 24000/1001 'DeckLink Mini Monitor'
    </pre> </li>
</ul> <h3>fbdev</h3>
<p>Linux framebuffer output device.</p>
<p>The Linux framebuffer is a graphic hardware-independent abstraction layer to show graphics on a computer monitor, typically on the console. It is accessed through a file device node, usually <i>/dev/fb0</i>.</p>
<p>For more detailed information read the file <i>Documentation/fb/framebuffer.txt</i> included in the Linux source tree.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>xoffset</b></dt> 
 
<dt><b>yoffset</b></dt> 
<dd>Set x/y coordinate of top left corner. Default is 0.</dd>
</dl>
<p><i>Examples</i></p>
<p>Play a file on framebuffer device <i>/dev/fb0</i>. Required pixel format depends on current framebuffer settings.</p>

<pre>        ffmpeg -re -i INPUT -c:v rawvideo -pix_fmt bgra -f fbdev /dev/fb0
</pre>
<p>See also &lt;<b>http://linux-fbdev.sourceforge.net/</b>&gt;, and <b>fbset</b>(1).</p> <h3>oss</h3>
<p>OSS (Open Sound System) output device.</p> <h3>pulse</h3>
<p>PulseAudio output device.</p>
<p>To enable this output device you need to configure FFmpeg with &quot;--enable-libpulse&quot;.</p>
<p>More information about PulseAudio can be found on &lt;<b>http://www.pulseaudio.org</b>&gt;</p>
<p><i>Options</i></p>
<dl> 
<dt><b>server</b></dt> 
<dd>Connect to a specific PulseAudio server, specified by an IP address. Default server is used when not provided.</dd> 
<dt><b>name</b></dt> 
<dd>Specify the application name PulseAudio will use when showing active clients, by default it is the &quot;LIBAVFORMAT_IDENT&quot; string.</dd> 
<dt><b>stream_name</b></dt> 
<dd>Specify the stream name PulseAudio will use when showing active streams, by default it is set to the specified output name.</dd> 
<dt><b>device</b></dt> 
<dd>Specify the device to use. Default device is used when not provided. List of output devices can be obtained with command <b>pactl list sinks</b>.</dd> 
<dt><b>buffer_size</b></dt> 
 
<dt><b>buffer_duration</b></dt> 
<dd>Control the size and duration of the PulseAudio buffer. A small buffer gives more control, but requires more frequent updates. <p><b>buffer_size</b> specifies size in bytes while <b>buffer_duration</b> specifies duration in milliseconds.</p> <p>When both options are provided then the highest value is used (duration is recalculated to bytes using stream parameters). If they are set to 0 (which is default), the device will use the default PulseAudio duration value. By default PulseAudio set buffer duration to around 2 seconds.</p> </dd> 
<dt><b>prebuf</b></dt> 
<dd>Specify pre-buffering size in bytes. The server does not start with playback before at least <b>prebuf</b> bytes are available in the buffer. By default this option is initialized to the same value as <b>buffer_size</b> or <b>buffer_duration</b> (whichever is bigger).</dd> 
<dt><b>minreq</b></dt> 
<dd>Specify minimum request size in bytes. The server does not request less than <b>minreq</b> bytes from the client, instead waits until the buffer is free enough to request more bytes at once. It is recommended to not set this option, which will initialize this to a value that is deemed sensible by the server.</dd>
</dl>
<p><i>Examples</i></p>
<p>Play a file on default device on default server:</p>

<pre>        ffmpeg  -i INPUT -f pulse &quot;stream name&quot;
</pre> <h3>sndio</h3>
<p>sndio audio output device.</p> <h3>v4l2</h3>
<p>Video4Linux2 output device.</p> <h3>xv</h3>
<p>XV (XVideo) output device.</p>
<p>This output device allows one to show a video stream in a X Window System window.</p>
<p><i>Options</i></p>
<dl> 
<dt><b>display_name</b></dt> 
<dd>Specify the hardware display name, which determines the display and communications domain to be used. <p>The display name or DISPLAY environment variable can be a string in the format <i>hostname</i>[:<i>number</i>[.<i>screen_number</i>]].</p> <p><i>hostname</i> specifies the name of the host machine on which the display is physically attached. <i>number</i> specifies the number of the display server on that host machine. <i>screen_number</i> specifies the screen to be used on that server.</p> <p>If unspecified, it defaults to the value of the DISPLAY environment variable.</p> <p>For example, &quot;dual-headed:0.1&quot; would specify screen 1 of display 0 on the machine named ``dual-headed''.</p> <p>Check the X11 specification for more detailed information about the display name format.</p> </dd> 
<dt><b>window_id</b></dt> 
<dd>When set to non-zero value then device doesn't create new window, but uses existing one with provided <i>window_id</i>. By default this options is set to zero and device creates its own window.</dd> 
<dt><b>window_size</b></dt> 
<dd>Set the created window size, can be a string of the form <i>width</i>x<i>height</i> or a video size abbreviation. If not specified it defaults to the size of the input video. Ignored when <i>window_id</i> is set.</dd> 
<dt><b>window_x</b></dt> 
 
<dt><b>window_y</b></dt> 
<dd>Set the X and Y window offsets for the created window. They are both set to 0 by default. The values may be ignored by the window manager. Ignored when <i>window_id</i> is set.</dd> 
<dt><b>window_title</b></dt> 
<dd>Set the window title, if not specified default to the filename specified for the output device. Ignored when <i>window_id</i> is set.</dd>
</dl>
<p>For more information about XVideo see &lt;<b>http://www.x.org/</b>&gt;.</p>
<p><i>Examples</i></p>
<ul> <li>Decode, display and encode video input with <b>ffmpeg</b> at the same time:  <pre>        ffmpeg -i INPUT OUTPUT -f xv display
    </pre> </li> <li>Decode and display the input video to multiple X11 windows:  <pre>        ffmpeg -i INPUT -f xv normal -vf negate -f xv negated
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/3-libavdevice/">libavdevice</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
