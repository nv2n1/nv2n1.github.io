---
title: "uxplay(1)"
name: "uxplay"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uxplay/"
description: "uxplay – start AirPlay server"
---

<p>uxplay – start AirPlay server</p> <h2>SYNOPSIS</h2>
<pre><code>uxplay [-n name] [-s wxh] [-p [n]] [more OPTIONS ...]</code></pre><h2>DESCRIPTION</h2>
<p>UxPlay 1.73.6: An open-source AirPlay mirroring (+ audio streaming) server:</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-n</b> name Specify the network name of the AirPlay server (UTF-8/ascii)</b></dt> 
 
<dt><b>-nh</b> Do <b>NOT</b> append &quot;@<i>hostname</i>&quot; at end of AirPlay server name</dt> 
 
<dt><b>-h265</b> Support h265 (4K) video (with h265 versions of h264 plugins)</dt> 
 
<dt><b>-mp4</b><i> [fn]</i> Record (non-HLS)audio/video to mp4 file &quot;fn.[n].[format].mp4&quot;</dt> 

<dd>n=1,2,.. format = H264/5, ALAC/AAC. Default fn=&quot;recording&quot;</dd></dl>
<dl> 
<dt><b>-hls</b> [v] Support HTTP Live Streaming (HLS), YouTube app video only:</dt> 

<dd>v = 2 or 3 (default 3) optionally selects video player version</dd></dl>
<dl> 
<dt><b>-lang</b> xx HLS language preferences (&quot;fr:es:..&quot;, overrides $LANGUAGE)</dt> 
 
<dt><b>-lang</b> (or -lang 0): play undubbed HLS version (overrides $LANGUAGE)</dt> 
 
<dt><b>-scrsv</b><i> n</i> Screensaver override <i>n</i>:0=off 1=on while displaying video 2=always on.</dt> 
 
<dt><b>-pin</b><i>[xxxx]</i>Use a 4-digit pin code to control client access (default: no)</dt> 

<dd>without option, pin is random: optionally use fixed pin xxxx.</dd></dl>
<dl> 
<dt><b>-reg</b><i> [fn]</i> Keep a register in $HOME/.uxplay.register to verify returning</dt> 

<dd>client pin-registration; (option: use file &quot;fn&quot; for this)</dd></dl>
<dl> 
<dt><b>-pw</b><i> [pwd]</i> Require use of password &quot;pwd&quot; to control client access.</dt> 

<dd>(with no <i>pwd</i>, pin entry is required at <i>each</i> connection.)  </dd> 
 
<dd>(option &quot;-pw&quot; after &quot;-pin&quot; overrides it, and vice versa.)</dd></dl>
<dl> 
<dt><b>-vsync</b><i>[x]</i> Mirror mode: sync audio to video using timestamps (default)</dt> 

<dd><i>x</i> is optional audio delay: millisecs, decimal, can be neg.</dd></dl>
<dl> 
<dt><b>-vsync</b> no Switch off audio/(server)video timestamp synchronization.</dt> 
 
<dt><b>-async</b>[<i>x</i>] Audio-Only mode: sync audio to client video (default: no).</dt> 
 
<dt><b>-async</b> no Switch off audio/(client)video timestamp synchronization.</dt> 
 
<dt><b>-db</b><i> l[:h]</i> Set minumum volume attenuation to l dB (decibels, negative);</dt> 

<dd>optional: set maximum to h dB (+ or -); default -30.0:0.0</dd></dl>
<dl> 
<dt><b>-taper</b> Use a &quot;tapered&quot; AirPlay volume-control profile.</dt> 
 
<dt><b>-vol</b><i> v </i> Set initial audio-streaming volume: range [mute=0.0:1.0=full].</dt> 
 
<dt><b>-s</b> wxh[@r]Request to client for video display resolution [refresh_rate]</dt> 

<dd>default 1920x1080[@60] (or 3840x2160[@60] with -h265 option).</dd></dl>
<dl> 
<dt><b>-o</b> Set display &quot;overscanned&quot; mode on (not usually needed)</dt> 
 
<dt><b>-fs</b> Full-screen (only with X11, Wayland, VAAPI, D3D11, kms)</dt> 
 
<dt><b>-p</b> Use legacy ports UDP 6000:6001:7011 TCP 7000:7001:7100</dt> 
 
<dt><b>-p</b> n Use TCP and UDP ports n,n+1,n+2. range 1024-65535</dt> 

<dd>use &quot;-p n1,n2,n3&quot; to set each port, &quot;n1,n2&quot; for n3 = n2+1</dd> 
 
<dd>&quot;-p tcp n&quot; or &quot;-p udp n&quot; sets TCP or UDP ports separately.</dd></dl>
<dl> 
<dt><b>-avdec</b> Force software h264 video decoding with libav decoder.</dt> 
 
<dt><b>-vp</b><i> prs </i> Choose GStreamer h264 parser; default &quot;h264parse&quot;</dt> 
 
<dt><b>-vd</b><i> dec </i> Choose GStreamer h264 decoder; default &quot;decodebin&quot;</dt> 

<dd>choices: (software) avdec_h264; (hardware) v4l2h264dec,</dd> 
 
<dd>nvdec, nvh264dec, vaapih264dec, vtdec, ...</dd></dl>
<dl> 
<dt><b>-vc</b><i> cnv </i> Choose GStreamer videoconverter; default &quot;videoconvert&quot;</dt> 

<dd>another choice when using v4l2h264dec: v4l2convert.</dd></dl>
<dl> 
<dt><b>-vs</b><i> sink</i> Choose the GStreamer videosink; default &quot;autovideosink&quot;</dt> 

<dd>choices: ximagesink,xvimagesink,vaapisink,glimagesink,</dd> 
 
<dd>gtksink,waylandsink,kmssink,fbdevsink,osxvideosink,</dd> 
 
<dd>d3d11videosink,d3d12videosink ...</dd></dl>
<dl> 
<dt><b>-vs</b> 0 Streamed audio only, with no video display window.</dt> 
 
<dt><b>-vrtp</b><i> pl</i> Use rtph26[4,5]pay to send decoded video elsewhere: &quot;pl&quot;</dt> 

<dd>is the remaining pipeline, starting with rtph26*pay options:</dd> 
 
<dd>e.g. &quot;config-interval=1 ! udpsink host=127.0.0.1 port=5000&quot;</dd></dl>
<dl> 
<dt><b>-artp</b><i> pl</i> Use rtpL16pay to send decoded audio elsewhere: &quot;pl&quot;</dt> 

<dd>is the remaining pipeline, starting with rtpL16pay options:</dd> 
 
<dd>e.g. &quot;pt=96 ! udpsink host=127.0.0.1 port=5002&quot;</dd></dl>
<dl> 
<dt><b>-v4l2</b> Use Video4Linux2 for GPU hardware h264 video decoding.</dt> 
 
<dt><b>-bt709</b> Sometimes needed for Raspberry Pi models using Video4Linux2.</dt> 
 
<dt><b>-srgb</b> Display &quot;Full range&quot; [0-255] color, not &quot;Limited Range&quot;[16-235]</dt> 

<dd>This is a workaround for a GStreamer problem, until it is fixed.</dd></dl>
<p><b>-srgb</b> no Disable srgb option (use when enabled by default: Linux, *BSD)</p>
<dl> 
<dt><b>-as</b><i> sink</i> Choose the GStreamer audiosink; default &quot;autoaudiosink&quot;</dt> 

<dd>choices:pulsesink,alsasink,pipewiresink,osssink,oss4sink,</dd> 
 
<dd>jackaudiosink,osxaudiosink,wasapisink,directsoundsink,..</dd></dl>
<dl> 
<dt><b>-as</b> 0 (or <b>-a</b>) Turn audio off, streamed video only.</dt> 
 
<dt><b>-al</b> x Audio latency in seconds (default 0.25) reported to client.</dt> 
 
<dt><b>-ca</b> Display cover-art in AirPlay Audio (ALAC) mode.</dt> 
 
<dt><b>-ca</b><i> fn </i> In Airplay Audio (ALAC) mode, write cover-art to file fn.</dt> 
 
<dt><b>-md</b><i> fn </i> In Airplay Audio (ALAC) mode, write metadata text to file fn.</dt> 
 
<dt><b>-reset</b> n Reset after n seconds client silence (default n=15, 0=never).</dt> 
 
<dt><b>-nofreeze</b> Do NOT leave frozen screen in place after reset.</dt> 
 
<dt><b>-nc</b> Do NOT close video window when client stops mirroring.</dt> 
 
<dt><b>-nc</b> no Cancel the -nc option (DO close video window).</dt> 
 
<dt><b>-nohold</b> Drop current connection when new client connects.</dt> 
 
<dt><b>-restrict</b> Restrict clients to those specified by &quot;-allow deviceID&quot;.</dt> 

<dd>Uxplay displays deviceID when a client attempts to connect.</dd> 
 
<dd>Use &quot;-restrict no&quot; for no client restrictions (default).</dd></dl>
<p><b>-allow</b> id Permit deviceID = id to connect if restrictions are imposed.</p>
<dl> 
<dt><b>-block</b> id Always block connections from deviceID = id.</dt> 
 
<dt><b>-FPSdata</b> Show video-streaming performance reports sent by client.</dt> 
 
<dt><b>-fps</b> n Set maximum allowed streaming framerate, default 30</dt> 
 
<dt><b>-f</b> {H|V|I}Horizontal|Vertical flip, or both=Inversion=rotate 180 deg</dt> 
 
<dt><b>-r</b> {R|L} Rotate 90 degrees Right (cw) or Left (ccw)</dt> 
 
<dt><b>-m</b><i> [mac]</i> Set MAC address (also Device ID); use for concurrent UxPlays</dt> 

<dd>if mac xx:xx:xx:xx:xx:xx is not given, a random MAC is used.</dd></dl>
<dl> 
<dt><b>-key</b><i> [fn]</i> Store private key in $HOME/.uxplay.pem (or in file &quot;fn&quot;)</dt> 
 
<dt><b>-dacp</b><i> [fn]</i>Export client DACP information to file $HOME/.uxplay.dacp</dt> 

<dd>(option to use file &quot;fn&quot; instead); used for client remote.</dd></dl>
<dl> 
<dt><b>-vdmp</b> [n] Dump h264 video output to &quot;fn.h264&quot;; fn=&quot;videodump&quot;, change</dt> 

<dd>with &quot;-vdmp [n] filename&quot;. If [n] is given, file fn.x.h264</dd> 
 
<dd>x=1,2,.. opens whenever a new SPS/PPS NAL arrives, and &lt;=n</dd> 
 
<dd>NAL units are dumped.</dd></dl>
<dl> 
<dt><b>-admp</b> [n] Dump audio output to &quot;fn.x.fmt&quot;, fmt ={aac, alac, aud}, x</dt> 

<dd>=1,2,..; fn=&quot;audiodump&quot;; change with &quot;-admp [n] filename&quot;.</dd> 
 
<dd>x increases when audio format changes. If n is given, &lt;= n</dd> 
 
<dd>audio packets are dumped. &quot;aud&quot;= unknown format.</dd></dl>
<dl> 
<dt><b>-ble</b><i> [fn]</i> For BluetoothLE beacon: write data to default file ~/.uxplay.ble</dt> 

<dd>optional: write to file &quot;fn&quot; (&quot;fn&quot; = &quot;off&quot; to cancel)</dd></dl>
<dl> 
<dt><b>-d [n]</b> Enable debug logging; optional: n=1 to skip normal packet data.</dt> 
 
<dt><b>-v</b> Displays version information</dt> 
 
<dt><b>-h</b> Displays help information</dt> 
 
<dt><b>-rc</b><i> fn</i> Read startup options from file &quot;fn&quot; instead of ~/.uxplayrc, etc</dt> 

</dl> <h2>FILES</h2>
<p>Options in one of $UXPLAYRC, or ~/.uxplayrc, or ~/.config/uxplayrc</p>
<dl> 
<dt>are applied first (command-line options may modify them). Format:</dt> 
 
<dt>one option per line,<i> no</i> initial &quot;-&quot;; lines beginning with &quot;#&quot; ignored.</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Various, see website or distribution.</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>Various, see website or distribution. License: GPL v3+:</dt> 
 
<dt>GNU GPL version 3 or later. (some parts LGPL v.2.1+ or MIT).</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Website: &lt;https://github.com/FDH2/UxPlay&gt;</dt> 

</dl>
