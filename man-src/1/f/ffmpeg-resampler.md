---

title: "ffmpeg-resampler(1)"
name: "ffmpeg-resampler"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg-resampler/"
description: "ffmpeg-resampler – FFmpeg Resampler"
---

<p>ffmpeg-resampler – FFmpeg Resampler</p> <h2>DESCRIPTION</h2>
<p>The FFmpeg resampler provides a high-level interface to the libswresample library audio resampling utilities. In particular it allows one to perform audio resampling, audio channel layout rematrixing, and convert audio format and packing layout.</p> <h2>RESAMPLER OPTIONS</h2>
<p>The audio resampler supports the following named options.</p>
<p>Options may be set by specifying -<i>option</i> <i>value</i> in the FFmpeg tools, <i>option</i>=<i>value</i> for the aresample filter, by setting the value explicitly in the &quot;SwrContext&quot; options or using the <i>libavutil/opt.h</i> API for programmatic use.</p>
<dl> 
<dt><b>uchl, used_chlayout</b></dt> 
<dd>Set used input channel layout. Default is unset. This option is only used for special remapping.</dd> 
<dt><b>isr, in_sample_rate</b></dt> 
<dd>Set the input sample rate. Default value is 0.</dd> 
<dt><b>osr, out_sample_rate</b></dt> 
<dd>Set the output sample rate. Default value is 0.</dd> 
<dt><b>isf, in_sample_fmt</b></dt> 
<dd>Specify the input sample format. It is set by default to &quot;none&quot;.</dd> 
<dt><b>osf, out_sample_fmt</b></dt> 
<dd>Specify the output sample format. It is set by default to &quot;none&quot;.</dd> 
<dt><b>tsf, internal_sample_fmt</b></dt> 
<dd>Set the internal sample format. Default value is &quot;none&quot;. This will automatically be chosen when it is not explicitly set.</dd> 
<dt><b>ichl, in_chlayout</b></dt> 
 
<dt><b>ochl, out_chlayout</b></dt> 
<dd>Set the input/output channel layout. <p>See <b>the Channel Layout section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b> for the required syntax.</p> </dd> 
<dt><b>clev, center_mix_level</b></dt> 
<dd>Set the center mix level. It is a value expressed in deciBel, and must be in the interval [-32,32].</dd> 
<dt><b>slev, surround_mix_level</b></dt> 
<dd>Set the surround mix level. It is a value expressed in deciBel, and must be in the interval [-32,32].</dd> 
<dt><b>lfe_mix_level</b></dt> 
<dd>Set LFE mix into non LFE level. It is used when there is a LFE input but no LFE output. It is a value expressed in deciBel, and must be in the interval [-32,32].</dd> 
<dt><b>rmvol, rematrix_volume</b></dt> 
<dd>Set rematrix volume. Default value is 1.0.</dd> 
<dt><b>rematrix_maxval</b></dt> 
<dd>Set maximum output value for rematrixing. This can be used to prevent clipping vs. preventing volume reduction. A value of 1.0 prevents clipping.</dd> 
<dt><b>flags, swr_flags</b></dt> 
<dd>Set flags used by the converter. Default value is 0. <p>It supports the following individual flags:</p> </dd>
</dl> <dl> 
<dt><b>res</b></dt> 
<dd>force resampling, this flag forces resampling to be used even when the input and output sample rates match.</dd>
</dl> 
<dl> 
<dt><b>dither_scale</b></dt> 
<dd>Set the dither scale. Default value is 1.</dd> 
<dt><b>dither_method</b></dt> 
<dd>Set dither method. Default value is 0. <p>Supported values:</p> </dd>
</dl> <dl> 
<dt><b>rectangular</b></dt> 
<dd>select rectangular dither</dd> 
<dt><b>triangular</b></dt> 
<dd>select triangular dither</dd> 
<dt><b>triangular_hp</b></dt> 
<dd>select triangular dither with high pass</dd> 
<dt><b>lipshitz</b></dt> 
<dd>select Lipshitz noise shaping dither.</dd> 
<dt><b>shibata</b></dt> 
<dd>select Shibata noise shaping dither.</dd> 
<dt><b>low_shibata</b></dt> 
<dd>select low Shibata noise shaping dither.</dd> 
<dt><b>high_shibata</b></dt> 
<dd>select high Shibata noise shaping dither.</dd> 
<dt><b>f_weighted</b></dt> 
<dd>select f-weighted noise shaping dither</dd> 
<dt><b>modified_e_weighted</b></dt> 
<dd>select modified-e-weighted noise shaping dither</dd> 
<dt><b>improved_e_weighted</b></dt> 
<dd>select improved-e-weighted noise shaping dither</dd>
</dl> 
<dl> 
<dt><b>resampler</b></dt> 
<dd>Set resampling engine. Default value is swr. <p>Supported values:</p> </dd>
</dl> <dl> 
<dt><b>swr</b></dt> 
<dd>select the native SW Resampler; filter options precision and cheby are not applicable in this case.</dd> 
<dt><b>soxr</b></dt> 
<dd>select the SoX Resampler (where available); compensation, and filter options filter_size, phase_shift, exact_rational, filter_type &amp; kaiser_beta, are not applicable in this case.</dd>
</dl> 
<dl> 
<dt><b>filter_size</b></dt> 
<dd>For swr only, set resampling filter size, default value is 32.</dd> 
<dt><b>phase_shift</b></dt> 
<dd>For swr only, set resampling phase shift, default value is 10, and must be in the interval [0,30].</dd> 
<dt><b>linear_interp</b></dt> 
<dd>Use linear interpolation when enabled (the default). Disable it if you want to preserve speed instead of quality when exact_rational fails.</dd> 
<dt><b>exact_rational</b></dt> 
<dd>For swr only, when enabled, try to use exact phase_count based on input and output sample rate. However, if it is larger than &quot;1 &lt;&lt; phase_shift&quot;, the phase_count will be &quot;1 &lt;&lt; phase_shift&quot; as fallback. Default is enabled.</dd> 
<dt><b>cutoff</b></dt> 
<dd>Set cutoff frequency (swr: 6dB point; soxr: 0dB point) ratio; must be a float value between 0 and 1. Default value is 0.97 with swr, and 0.91 with soxr (which, with a sample-rate of 44100, preserves the entire audio band to 20kHz).</dd> 
<dt><b>precision</b></dt> 
<dd>For soxr only, the precision in bits to which the resampled signal will be calculated. The default value of 20 (which, with suitable dithering, is appropriate for a destination bit-depth of 16) gives SoX's 'High Quality'; a value of 28 gives SoX's 'Very High Quality'.</dd> 
<dt><b>cheby</b></dt> 
<dd>For soxr only, selects passband rolloff none (Chebyshev) &amp; higher-precision approximation for 'irrational' ratios. Default value is 0.</dd> 
<dt><b>async</b></dt> 
<dd>For swr only, simple 1 parameter audio sync to timestamps using stretching, squeezing, filling and trimming. Setting this to 1 will enable filling and trimming, larger values represent the maximum amount in samples that the data may be stretched or squeezed for each second. Default value is 0, thus no compensation is applied to make the samples match the audio timestamps.</dd> 
<dt><b>first_pts</b></dt> 
<dd>For swr only, assume the first pts should be this value. The time unit is 1 / sample rate. This allows for padding/trimming at the start of stream. By default, no assumption is made about the first frame's expected pts, so no padding or trimming is done. For example, this could be set to 0 to pad the beginning with silence if an audio stream starts after the video stream or to trim any samples with a negative pts due to encoder delay.</dd> 
<dt><b>min_comp</b></dt> 
<dd>For swr only, set the minimum difference between timestamps and audio data (in seconds) to trigger stretching/squeezing/filling or trimming of the data to make it match the timestamps. The default is that stretching/squeezing/filling and trimming is disabled (<b>min_comp</b> = &quot;FLT_MAX&quot;).</dd> 
<dt><b>min_hard_comp</b></dt> 
<dd>For swr only, set the minimum difference between timestamps and audio data (in seconds) to trigger adding/dropping samples to make it match the timestamps. This option effectively is a threshold to select between hard (trim/fill) and soft (squeeze/stretch) compensation. Note that all compensation is by default disabled through <b>min_comp</b>. The default is 0.1.</dd> 
<dt><b>comp_duration</b></dt> 
<dd>For swr only, set duration (in seconds) over which data is stretched/squeezed to make it match the timestamps. Must be a non-negative double float value, default value is 1.0.</dd> 
<dt><b>max_soft_comp</b></dt> 
<dd>For swr only, set maximum factor by which data is stretched/squeezed to make it match the timestamps. Must be a non-negative double float value, default value is 0.</dd> 
<dt><b>matrix_encoding</b></dt> 
<dd>Select matrixed stereo encoding. <p>It accepts the following values:</p> </dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>select none</dd> 
<dt><b>dolby</b></dt> 
<dd>select Dolby</dd> 
<dt><b>dplii</b></dt> 
<dd>select Dolby Pro Logic II</dd>
</dl> <p>Default value is &quot;none&quot;.</p> <dl> 
<dt><b>filter_type</b></dt> 
<dd>For swr only, select resampling filter type. This only affects resampling operations. <p>It accepts the following values:</p> </dd>
</dl> <dl> 
<dt><b>cubic</b></dt> 
<dd>select cubic</dd> 
<dt><b>blackman_nuttall</b></dt> 
<dd>select Blackman Nuttall windowed sinc</dd> 
<dt><b>kaiser</b></dt> 
<dd>select Kaiser windowed sinc</dd>
</dl> 
<dl> 
<dt><b>kaiser_beta</b></dt> 
<dd>For swr only, set Kaiser window beta value. Must be a double float value in the interval [2,16], default value is 9.</dd> 
<dt><b>output_sample_bits</b></dt> 
<dd>For swr only, set number of used output sample bits for dithering. Must be an integer in the interval [0,64], default value is 0, which means it's not used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/3-libswresample/">libswresample</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
