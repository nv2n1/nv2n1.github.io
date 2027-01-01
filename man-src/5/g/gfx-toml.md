---
title: "gfx.toml(5)"
name: "gfx-toml"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gfx-toml/"
description: "gfx.toml – Configuration file for xrdp(8) graphics pipeline extension"
---

<p><b>gfx.toml</b> - Configuration file for <a href="/docs/linux/man/8-xrdp/">xrdp</a>(8) graphics pipeline extension</p>
 <h2>DESCRIPTION</h2>
<p>This file configures the detailed settings of the Graphics Pipeline Extension for <a href="/docs/linux/man/8-xrdp/">xrdp</a>(8). The file format is TOML. See the link in the SEE ALSO section for TOML syntax.</p>
<p>The file contains following sections:</p>

<dl> 
<dt><b>[codec]</b> - configure preferred codec and encoders for <b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8).</dt> 
 
<dt><b>[x264]</b> - parameters for x264 encoder.</dt> 
 
<dt><b>[OpenH264]</b> - parameters for Cisco OpenH264 encoder.</dt> 

</dl>
<p>All options and values are case-sensitive, with some exception, and are described in detail below.</p>
 <h2>CODEC</h2>
<p><b>[codec]</b> section defines preferred codec order and encoder. The options to be specified in this section are the following:</p>

<dl> 
<dt><b>order</b> = <i>&lt;array&gt;</i></dt> 
<dd>Define the order in which codecs should be used, &quot;H.264&quot; and &quot;RFX&quot;. Specify as an array of strings like <b>[ &quot;H.264&quot;, &quot;RFX ]</b>. Strings in the array are case-insensitive, while others are case-sensitive.  </dd> 
<dt><b>h264_encoder</b> = <i>&lt;string&gt;</i></dt> 
<dd>Specify a preferred H.264 encoder, <b>&quot;x264&quot;</b> or <b>&quot;OpenH264&quot;</b>. This parameter takes effect only when more than one encoder is enabled at compile time. If only one H.264 encoder is enabled, the encoder will be used regardless the value of this parameter. Defaults to <b>&quot;x264&quot;</b> if not specified or if an invalid encoder is specified. The encoder name is case-insensitive.  </dd>
</dl> <h2>X264</h2>
<p><b>[x264]</b> section defines encoding parameters that will be passed to x264 encoder. See <b>x264 --fullhelp</b> for the detailed explanations of the parameters. The options to be specified in this section are following:</p>

<dl> 
<dt><b>preset</b> = <i>&lt;string&gt;</i></dt> 
<dd>Select a preset encoding settings. Slower presets result in higher CPU usage but offer better screen image quality and require lower network bandwidth. Here are available presets: <p><b>ultrafast, superfast, veryfast, faster, fast, medium, slow, slower,</b> veryslow, placebo</p> <p>Presets slower than <b>medium</b> may not suitable for use with xrdp.</p>  </dd> 
<dt><b>tune</b> = <i>&lt;string&gt;</i></dt> 
<dd>Select a tune for source or situation. <b>zerolatency</b> is most appropriate for use with xrdp. Here are available options: <p><b>film, grain, stillimage, psnr, ssim, fastdecode, zerolatency</b></p>  </dd> 
<dt><b>profile</b> = <i>&lt;string&gt;</i></dt> 
<dd>Select a profile. Here are available options: <p><b>main, baseline, high, high10, high422, high444</b></p>  </dd> 
<dt><b>vbv_max_bitrate</b> = <i>&lt;integer&gt;</i></dt> 
<dd>Set the maximum fill rate for the VBV (Video Buffering Vefifier) buffer in kbps.  </dd> 
<dt><b>vbv_buffer_size</b> = <i>&lt;integer&gt;</i></dt> 
<dd>Set the size of the VBV buffer size in kilobits.  </dd> 
<dt><b>fps_num</b> = <i>&lt;integer&gt;</i></dt> 
<dd>Set the fps numerator.  </dd> 
<dt><b>fps_den</b> = <i>&lt;integer&gt;</i></dt> 
<dd>Set the fps denominator.  </dd> 
<dt><b>threads = </b><i>&lt;integer&gt;</i></dt> 
<dd>Specify how many CPU threads to use for H.264 encoding per screen (0 for auto). Carefully evaluate this value when configuring it to avoid exhausting the available threads. For example, if 3 users are connected simultaneously with dual screens, xrdp may use up to &lt;threads&gt; * 3 * 2 threads for H.264 encoding. Please also note that too many threads can hurt quality.  </dd>
</dl> <h2>OPENH264</h2>
<p><b>[OpenH264]</b> section defines encoding parameters that will be passed to OpenH264 encoder. The options to be specified in this section are following:</p>

<dl> 
<dt><b>EnableFrameSkip</b> = <i>&lt;boolean&gt;</i></dt> 
<dd>Allows the encoder to skip frames in order to keep the bitrate within the limits if it is about to exceed the maximum bitrate set by MaxBitrate.  </dd> 
<dt><b>TargetBitrate</b> = <i>&lt;integer&gt;</i></dt> 
<dd>Sets the target average bitrate (in bps) that the encoder will attempt to achieve throughout the encoding process.  </dd> 
<dt><b>MaxBitrate</b> = <i>&lt;integer&gt;</i></dt> 
<dd>Sets an upper limit of the bitrate in bps.</dd> 
<dt><b>MaxFrameRate</b> = <i>&lt;float&gt;</i></dt> 
<dd>Sets the maximum frame rate that the encoder will process per second.  </dd>
</dl> <h2>CONNECTION TYPES</h2>
<p><b>[x264]</b> and <b>[OpenH264]</b> section are tables (also known as dictionaries) that have subtables with connection types in their keys. For example, <b>[x264.lan]</b>, <b>[OpenH264.wan]</b>.</p>
<p>You can configure different parameters such as bitrate for the encoder per connection type. Define the default parameter set first, this will be inherited to all connection types unless explicitly overridden in each connection type.</p>
<p>List of available connection types are:</p>
<p><b>lan, wan, broadband_high, satellite, broadband_low, modem, and default</b></p>
<p>Currently, xrdp does not support connection type autodetection. If autodetect is selected on the client side, it will be treated as if LAN is selected.</p>
 <h2>EXAMPLES</h2>
<p>This is an example <b>gfx.toml</b>:</p>

<pre>[codec]
order = [ &quot;H.264&quot;, &quot;RFX&quot; ]
h264_encoder = &quot;x264&quot;
[x264.default]
preset = &quot;ultrafast&quot;
tune = &quot;zerolatency&quot;
profile = &quot;main&quot;     # profile is forced to baseline if preset == ultrafast
vbv_max_bitrate = 0
vbv_buffer_size = 0
fps_num = 60
fps_den = 1
[x264.lan]
# inherits default, everything is same with the default
[x264.wan]
# parameters that are not explicitly overridden inherit the default values
preset = &quot;veryfast&quot;
vbv_max_bitrate = 15_000
vbv_buffer_size = 1_500</pre>
<p>There are multiple ways to represent the data structure in TOML format. The following two representations are semantically equivalent but the latter is discouraged due to concerns about complexity and readability.</p>

<pre>[x264.default]
preset = &quot;ultrafast&quot;
tune = &quot;zerolatency&quot;</pre>

<pre>x264 = { default = { preset = &quot;ultrafast&quot;, tune=&quot;zerolatency&quot; } }</pre>
 <h2>SEE ALSO</h2>
<p>For more information on <b>gfx.toml</b> configuration, see the wiki page.</p>
<p><a href="https://github.com/neutrinolabs/xrdp/wiki/H.264-encoding">https://github.com/neutrinolabs/xrdp/wiki/H.264-encoding</a></p>
<p>The syntax for TOML files can be found at the following page.</p>
<p><a href="https://toml.io/en/v1.0.0">https://toml.io/en/v1.0.0</a></p>
