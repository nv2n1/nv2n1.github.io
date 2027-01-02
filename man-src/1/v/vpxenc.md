---
title: "vpxenc(1)"
name: "vpxenc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpxenc/"
description: "vpxenc – VP8 and VP9 video codec encoding tool"
---

<p>vpxenc – VP8 and VP9 video codec encoding tool</p> <h2>SYNOPSIS</h2>
<pre><code>vpxenc &lt;options&gt; -o dst_filename src_filename</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Debug mode (makes output deterministic)</dd> 
<dt><b>-o</b> &lt;arg&gt;, <b>--output=</b>&lt;arg&gt;</dt> 
<dd>Output filename</dd> 
<dt><b>--codec=</b>&lt;arg&gt;</dt> 
<dd>Codec to use</dd> 
<dt><b>-p</b> &lt;arg&gt;, <b>--passes=</b>&lt;arg&gt;</dt> 
<dd>Number of passes (1/2)</dd> 
<dt><b>--pass=</b>&lt;arg&gt;</dt> 
<dd>Pass to execute (1/2)</dd> 
<dt><b>--fpf=</b>&lt;arg&gt;</dt> 
<dd>First pass statistics file name</dd> 
<dt><b>--limit=</b>&lt;arg&gt;</dt> 
<dd>Stop encoding after n input frames</dd> 
<dt><b>--skip=</b>&lt;arg&gt;</dt> 
<dd>Skip the first n input frames</dd> 
<dt><b>-d</b> &lt;arg&gt;, <b>--deadline=</b>&lt;arg&gt;</dt> 
<dd>Deadline per frame (usec)</dd> 
<dt><b>--best</b></dt> 
<dd>Use Best Quality Deadline</dd> 
<dt><b>--good</b></dt> 
<dd>Use Good Quality Deadline</dd> 
<dt><b>--rt</b></dt> 
<dd>Use Realtime Quality Deadline</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print encode progress</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show encoder parameters</dd> 
<dt><b>--psnr</b></dt> 
<dd>Show PSNR in status line</dd> 
<dt><b>--webm</b></dt> 
<dd>Output WebM (default when WebM IO is enabled)</dd> 
<dt><b>--ivf</b></dt> 
<dd>Output IVF</dd> 
<dt><b>-P</b>, <b>--output-partitions</b></dt> 
<dd>Makes encoder output partitions. Requires IVF output!</dd> 
<dt><b>--q-hist=</b>&lt;arg&gt;</dt> 
<dd>Show quantizer histogram (n-buckets)</dd> 
<dt><b>--rate-hist=</b>&lt;arg&gt;</dt> 
<dd>Show rate histogram (n-buckets)</dd> 
<dt><b>--disable-warnings</b></dt> 
<dd>Disable warnings about potentially incorrect encode settings.</dd> 
<dt><b>-y</b>, <b>--disable-warning-prompt</b></dt> 
<dd>Display warnings, but do not prompt user to continue.</dd> 
<dt><b>--test-decode=</b>&lt;arg&gt;</dt> 
<dd>Test encode/decode mismatch</dd>
<dd>off, fatal, warn</dd></dl> <h3>Encoder Global Options:</h3>
<dl> 
<dt><b>--yv12</b></dt> 
<dd>Input file is YV12</dd> 
<dt><b>--i420</b></dt> 
<dd>Input file is I420 (default)</dd> 
<dt><b>--i422</b></dt> 
<dd>Input file is I422</dd> 
<dt><b>--i444</b></dt> 
<dd>Input file is I444</dd> 
<dt><b>--i440</b></dt> 
<dd>Input file is I440</dd> 
<dt><b>-u</b> &lt;arg&gt;, <b>--usage=</b>&lt;arg&gt;</dt> 
<dd>Usage profile number to use</dd> 
<dt><b>-t</b> &lt;arg&gt;, <b>--threads=</b>&lt;arg&gt;</dt> 
<dd>Max number of threads to use</dd> 
<dt><b>--profile=</b>&lt;arg&gt;</dt> 
<dd>Bitstream profile number to use</dd> 
<dt><b>-w</b> &lt;arg&gt;, <b>--width=</b>&lt;arg&gt;</dt> 
<dd>Frame width</dd> 
<dt><b>-h</b> &lt;arg&gt;, <b>--height=</b>&lt;arg&gt;</dt> 
<dd>Frame height</dd> 
<dt><b>--stereo-mode=</b>&lt;arg&gt;</dt> 
<dd>Stereo 3D video format</dd>
<dd>mono, left-right, bottom-top, top-bottom, right-left</dd></dl>
<dl> 
<dt><b>--timebase=</b>&lt;arg&gt;</dt> 
<dd>Output timestamp precision (fractional seconds)</dd> 
<dt><b>--fps=</b>&lt;arg&gt;</dt> 
<dd>Stream frame rate (rate/scale)</dd> 
<dt><b>--error-resilient=</b>&lt;arg&gt;</dt> 
<dd>Enable error resiliency features</dd> 
<dt><b>--lag-in-frames=</b>&lt;arg&gt;</dt> 
<dd>Max number of frames to lag</dd>
</dl> <h3>Rate Control Options:</h3>
<dl> 
<dt><b>--drop-frame=</b>&lt;arg&gt;</dt> 
<dd>Temporal resampling threshold (buf %)</dd> 
<dt><b>--resize-allowed=</b>&lt;arg&gt;</dt> 
<dd>Spatial resampling enabled (bool)</dd> 
<dt><b>--resize-width=</b>&lt;arg&gt;</dt> 
<dd>Width of encoded frame</dd> 
<dt><b>--resize-height=</b>&lt;arg&gt;</dt> 
<dd>Height of encoded frame</dd> 
<dt><b>--resize-up=</b>&lt;arg&gt;</dt> 
<dd>Upscale threshold (buf %)</dd> 
<dt><b>--resize-down=</b>&lt;arg&gt;</dt> 
<dd>Downscale threshold (buf %)</dd> 
<dt><b>--end-usage=</b>&lt;arg&gt;</dt> 
<dd>Rate control mode</dd>
<dd>vbr, cbr, cq, q</dd></dl>
<dl> 
<dt><b>--target-bitrate=</b>&lt;arg&gt;</dt> 
<dd>Bitrate (kbps)</dd> 
<dt><b>--min-q=</b>&lt;arg&gt;</dt> 
<dd>Minimum (best) quantizer</dd> 
<dt><b>--max-q=</b>&lt;arg&gt;</dt> 
<dd>Maximum (worst) quantizer</dd> 
<dt><b>--undershoot-pct=</b>&lt;arg&gt;</dt> 
<dd>Datarate undershoot (min) target (%)</dd> 
<dt><b>--overshoot-pct=</b>&lt;arg&gt;</dt> 
<dd>Datarate overshoot (max) target (%)</dd> 
<dt><b>--buf-sz=</b>&lt;arg&gt;</dt> 
<dd>Client buffer size (ms)</dd> 
<dt><b>--buf-initial-sz=</b>&lt;arg&gt;</dt> 
<dd>Client initial buffer size (ms)</dd> 
<dt><b>--buf-optimal-sz=</b>&lt;arg&gt;</dt> 
<dd>Client optimal buffer size (ms)</dd>
</dl> <h3>Twopass Rate Control Options:</h3>
<dl> 
<dt><b>--bias-pct=</b>&lt;arg&gt;</dt> 
<dd>CBR/VBR bias (0=CBR, 100=VBR)</dd> 
<dt><b>--minsection-pct=</b>&lt;arg&gt;</dt> 
<dd>GOP min bitrate (% of target)</dd> 
<dt><b>--maxsection-pct=</b>&lt;arg&gt;</dt> 
<dd>GOP max bitrate (% of target)</dd>
</dl> <h3>Keyframe Placement Options:</h3>
<dl> 
<dt><b>--kf-min-dist=</b>&lt;arg&gt;</dt> 
<dd>Minimum keyframe interval (frames)</dd> 
<dt><b>--kf-max-dist=</b>&lt;arg&gt;</dt> 
<dd>Maximum keyframe interval (frames)</dd> 
<dt><b>--disable-kf</b></dt> 
<dd>Disable keyframe placement</dd>
</dl> <h3>VP8 Specific Options:</h3>
<dl> 
<dt><b>--cpu-used=</b>&lt;arg&gt;</dt> 
<dd>CPU Used (<b>-16</b>..16)</dd> 
<dt><b>--auto-alt-ref=</b>&lt;arg&gt;</dt> 
<dd>Enable automatic alt reference frames</dd> 
<dt><b>--noise-sensitivity=</b>&lt;arg&gt;</dt> 
<dd>Noise sensitivity (frames to blur)</dd> 
<dt><b>--sharpness=</b>&lt;arg&gt;</dt> 
<dd>Loop filter sharpness (0..7)</dd> 
<dt><b>--static-thresh=</b>&lt;arg&gt;</dt> 
<dd>Motion detection threshold</dd> 
<dt><b>--token-parts=</b>&lt;arg&gt;</dt> 
<dd>Number of token partitions to use, log2</dd> 
<dt><b>--arnr-maxframes=</b>&lt;arg&gt;</dt> 
<dd>AltRef max frames (0..15)</dd> 
<dt><b>--arnr-strength=</b>&lt;arg&gt;</dt> 
<dd>AltRef filter strength (0..6)</dd> 
<dt><b>--arnr-type=</b>&lt;arg&gt;</dt> 
<dd>AltRef type</dd> 
<dt><b>--tune=</b>&lt;arg&gt;</dt> 
<dd>Material to favor</dd>
<dd>psnr, ssim</dd></dl>
<dl> 
<dt><b>--cq-level=</b>&lt;arg&gt;</dt> 
<dd>Constant/Constrained Quality level</dd> 
<dt><b>--max-intra-rate=</b>&lt;arg&gt;</dt> 
<dd>Max I-frame bitrate (pct)</dd> 
<dt><b>--screen-content-mode=</b>&lt;arg</dt> 
<dd>Screen content mode</dd>
</dl> <h3>VP9 Specific Options:</h3>
<dl> 
<dt><b>--cpu-used=</b>&lt;arg&gt;</dt> 
<dd>CPU Used (<b>-8</b>..8)</dd> 
<dt><b>--auto-alt-ref=</b>&lt;arg&gt;</dt> 
<dd>Enable automatic alt reference frames</dd> 
<dt><b>--sharpness=</b>&lt;arg&gt;</dt> 
<dd>Loop filter sharpness (0..7)</dd> 
<dt><b>--static-thresh=</b>&lt;arg&gt;</dt> 
<dd>Motion detection threshold</dd> 
<dt><b>--tile-columns=</b>&lt;arg&gt;</dt> 
<dd>Number of tile columns to use, log2</dd> 
<dt><b>--tile-rows=</b>&lt;arg&gt;</dt> 
<dd>Number of tile rows to use, log2 (set to 0 while threads &gt; 1)</dd> 
<dt><b>--arnr-maxframes=</b>&lt;arg&gt;</dt> 
<dd>AltRef max frames (0..15)</dd> 
<dt><b>--arnr-strength=</b>&lt;arg&gt;</dt> 
<dd>AltRef filter strength (0..6)</dd> 
<dt><b>--arnr-type=</b>&lt;arg&gt;</dt> 
<dd>AltRef type</dd> 
<dt><b>--tune=</b>&lt;arg&gt;</dt> 
<dd>Material to favor</dd>
<dd>psnr, ssim</dd></dl>
<dl> 
<dt><b>--cq-level=</b>&lt;arg&gt;</dt> 
<dd>Constant/Constrained Quality level</dd> 
<dt><b>--max-intra-rate=</b>&lt;arg&gt;</dt> 
<dd>Max I-frame bitrate (pct)</dd> 
<dt><b>--max-inter-rate=</b>&lt;arg&gt;</dt> 
<dd>Max P-frame bitrate (pct)</dd> 
<dt><b>--gf-cbr-boost=</b>&lt;arg&gt;</dt> 
<dd>Boost for Golden Frame in CBR mode (pct)</dd> 
<dt><b>--lossless=</b>&lt;arg&gt;</dt> 
<dd>Lossless mode (0: false (default), 1: true)</dd> 
<dt><b>--frame-parallel=</b>&lt;arg&gt;</dt> 
<dd>Enable frame parallel decodability features</dd> 
<dt><b>--aq-mode=</b>&lt;arg&gt;</dt> 
<dd>Adaptive quantization mode (0: off (default), 1: variance 2: complexity, 3: cyclic refresh, 4: equator360)</dd> 
<dt><b>--frame-boost=</b>&lt;arg&gt;</dt> 
<dd>Enable frame periodic boost (0: off (default), 1: on)</dd> 
<dt><b>--noise-sensitivity=</b>&lt;arg&gt;</dt> 
<dd>Noise sensitivity (frames to blur)</dd> 
<dt><b>--tune-content=</b>&lt;arg&gt;</dt> 
<dd>Tune content type</dd>
<dd>default, screen</dd></dl>
<dl> 
<dt><b>--color-space=</b>&lt;arg&gt;</dt> 
<dd>The color space of input content:</dd>
<dd>unknown, bt601, bt709, smpte170, smpte240, bt2020, reserved, sRGB</dd></dl>
<dl> 
<dt><b>--min-gf-interval=</b>&lt;arg&gt;</dt> 
<dd>min gf/arf frame interval (default 0, indicating in-built behavior)</dd> 
<dt><b>--max-gf-interval=</b>&lt;arg&gt;</dt> 
<dd>max gf/arf frame interval (default 0, indicating in-built behavior)</dd> 
<dt><b>--target-level=</b>&lt;arg&gt;</dt> 
<dd>Target level (255: off (default); 0: only keep level stats; 10: level 1.0; 11: level 1.1; ... 62: level 6.2)</dd>
</dl> <h3>Stream timebase (--timebase):</h3>
<dl> 
 
<dd>The desired precision of timestamps in the output, expressed in fractional seconds. Default is 1/1000.</dd>
</dl>
<p>Included encoders:</p>
<dl> 
<dt>vp8</dt> 
<dd>- WebM Project VP8 Encoder v1.6.0</dd> 
<dt>vp9</dt> 
<dd>- WebM Project VP9 Encoder v1.6.0 (default)</dd>
<dd>Use <b>--codec</b> to switch to a non-default encoder.</dd></dl>
<dl> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Debug mode (makes output deterministic)</dd> 
<dt><b>-o</b> &lt;arg&gt;, <b>--output=</b>&lt;arg&gt;</dt> 
<dd>Output filename</dd> 
<dt><b>--codec=</b>&lt;arg&gt;</dt> 
<dd>Codec to use</dd> 
<dt><b>-p</b> &lt;arg&gt;, <b>--passes=</b>&lt;arg&gt;</dt> 
<dd>Number of passes (1/2)</dd> 
<dt><b>--pass=</b>&lt;arg&gt;</dt> 
<dd>Pass to execute (1/2)</dd> 
<dt><b>--fpf=</b>&lt;arg&gt;</dt> 
<dd>First pass statistics file name</dd> 
<dt><b>--limit=</b>&lt;arg&gt;</dt> 
<dd>Stop encoding after n input frames</dd> 
<dt><b>--skip=</b>&lt;arg&gt;</dt> 
<dd>Skip the first n input frames</dd> 
<dt><b>-d</b> &lt;arg&gt;, <b>--deadline=</b>&lt;arg&gt;</dt> 
<dd>Deadline per frame (usec)</dd> 
<dt><b>--best</b></dt> 
<dd>Use Best Quality Deadline</dd> 
<dt><b>--good</b></dt> 
<dd>Use Good Quality Deadline</dd> 
<dt><b>--rt</b></dt> 
<dd>Use Realtime Quality Deadline</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print encode progress</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show encoder parameters</dd> 
<dt><b>--psnr</b></dt> 
<dd>Show PSNR in status line</dd> 
<dt><b>--webm</b></dt> 
<dd>Output WebM (default when WebM IO is enabled)</dd> 
<dt><b>--ivf</b></dt> 
<dd>Output IVF</dd> 
<dt><b>-P</b>, <b>--output-partitions</b></dt> 
<dd>Makes encoder output partitions. Requires IVF output!</dd> 
<dt><b>--q-hist=</b>&lt;arg&gt;</dt> 
<dd>Show quantizer histogram (n-buckets)</dd> 
<dt><b>--rate-hist=</b>&lt;arg&gt;</dt> 
<dd>Show rate histogram (n-buckets)</dd> 
<dt><b>--disable-warnings</b></dt> 
<dd>Disable warnings about potentially incorrect encode settings.</dd> 
<dt><b>-y</b>, <b>--disable-warning-prompt</b></dt> 
<dd>Display warnings, but do not prompt user to continue.</dd> 
<dt><b>--test-decode=</b>&lt;arg&gt;</dt> 
<dd>Test encode/decode mismatch</dd>
<dd>off, fatal, warn</dd></dl> <h3>Encoder Global Options:</h3>
<dl> 
<dt><b>--yv12</b></dt> 
<dd>Input file is YV12</dd> 
<dt><b>--i420</b></dt> 
<dd>Input file is I420 (default)</dd> 
<dt><b>--i422</b></dt> 
<dd>Input file is I422</dd> 
<dt><b>--i444</b></dt> 
<dd>Input file is I444</dd> 
<dt><b>--i440</b></dt> 
<dd>Input file is I440</dd> 
<dt><b>-u</b> &lt;arg&gt;, <b>--usage=</b>&lt;arg&gt;</dt> 
<dd>Usage profile number to use</dd> 
<dt><b>-t</b> &lt;arg&gt;, <b>--threads=</b>&lt;arg&gt;</dt> 
<dd>Max number of threads to use</dd> 
<dt><b>--profile=</b>&lt;arg&gt;</dt> 
<dd>Bitstream profile number to use</dd> 
<dt><b>-w</b> &lt;arg&gt;, <b>--width=</b>&lt;arg&gt;</dt> 
<dd>Frame width</dd> 
<dt><b>-h</b> &lt;arg&gt;, <b>--height=</b>&lt;arg&gt;</dt> 
<dd>Frame height</dd> 
<dt><b>--stereo-mode=</b>&lt;arg&gt;</dt> 
<dd>Stereo 3D video format</dd>
<dd>mono, left-right, bottom-top, top-bottom, right-left</dd></dl>
<dl> 
<dt><b>--timebase=</b>&lt;arg&gt;</dt> 
<dd>Output timestamp precision (fractional seconds)</dd> 
<dt><b>--fps=</b>&lt;arg&gt;</dt> 
<dd>Stream frame rate (rate/scale)</dd> 
<dt><b>--error-resilient=</b>&lt;arg&gt;</dt> 
<dd>Enable error resiliency features</dd> 
<dt><b>--lag-in-frames=</b>&lt;arg&gt;</dt> 
<dd>Max number of frames to lag</dd>
</dl> <h3>Rate Control Options:</h3>
<dl> 
<dt><b>--drop-frame=</b>&lt;arg&gt;</dt> 
<dd>Temporal resampling threshold (buf %)</dd> 
<dt><b>--resize-allowed=</b>&lt;arg&gt;</dt> 
<dd>Spatial resampling enabled (bool)</dd> 
<dt><b>--resize-width=</b>&lt;arg&gt;</dt> 
<dd>Width of encoded frame</dd> 
<dt><b>--resize-height=</b>&lt;arg&gt;</dt> 
<dd>Height of encoded frame</dd> 
<dt><b>--resize-up=</b>&lt;arg&gt;</dt> 
<dd>Upscale threshold (buf %)</dd> 
<dt><b>--resize-down=</b>&lt;arg&gt;</dt> 
<dd>Downscale threshold (buf %)</dd> 
<dt><b>--end-usage=</b>&lt;arg&gt;</dt> 
<dd>Rate control mode</dd>
<dd>vbr, cbr, cq, q</dd></dl>
<dl> 
<dt><b>--target-bitrate=</b>&lt;arg&gt;</dt> 
<dd>Bitrate (kbps)</dd> 
<dt><b>--min-q=</b>&lt;arg&gt;</dt> 
<dd>Minimum (best) quantizer</dd> 
<dt><b>--max-q=</b>&lt;arg&gt;</dt> 
<dd>Maximum (worst) quantizer</dd> 
<dt><b>--undershoot-pct=</b>&lt;arg&gt;</dt> 
<dd>Datarate undershoot (min) target (%)</dd> 
<dt><b>--overshoot-pct=</b>&lt;arg&gt;</dt> 
<dd>Datarate overshoot (max) target (%)</dd> 
<dt><b>--buf-sz=</b>&lt;arg&gt;</dt> 
<dd>Client buffer size (ms)</dd> 
<dt><b>--buf-initial-sz=</b>&lt;arg&gt;</dt> 
<dd>Client initial buffer size (ms)</dd> 
<dt><b>--buf-optimal-sz=</b>&lt;arg&gt;</dt> 
<dd>Client optimal buffer size (ms)</dd>
</dl> <h3>Twopass Rate Control Options:</h3>
<dl> 
<dt><b>--bias-pct=</b>&lt;arg&gt;</dt> 
<dd>CBR/VBR bias (0=CBR, 100=VBR)</dd> 
<dt><b>--minsection-pct=</b>&lt;arg&gt;</dt> 
<dd>GOP min bitrate (% of target)</dd> 
<dt><b>--maxsection-pct=</b>&lt;arg&gt;</dt> 
<dd>GOP max bitrate (% of target)</dd>
</dl> <h3>Keyframe Placement Options:</h3>
<dl> 
<dt><b>--kf-min-dist=</b>&lt;arg&gt;</dt> 
<dd>Minimum keyframe interval (frames)</dd> 
<dt><b>--kf-max-dist=</b>&lt;arg&gt;</dt> 
<dd>Maximum keyframe interval (frames)</dd> 
<dt><b>--disable-kf</b></dt> 
<dd>Disable keyframe placement</dd>
</dl> <h3>VP8 Specific Options:</h3>
<dl> 
<dt><b>--cpu-used=</b>&lt;arg&gt;</dt> 
<dd>CPU Used (<b>-16</b>..16)</dd> 
<dt><b>--auto-alt-ref=</b>&lt;arg&gt;</dt> 
<dd>Enable automatic alt reference frames</dd> 
<dt><b>--noise-sensitivity=</b>&lt;arg&gt;</dt> 
<dd>Noise sensitivity (frames to blur)</dd> 
<dt><b>--sharpness=</b>&lt;arg&gt;</dt> 
<dd>Loop filter sharpness (0..7)</dd> 
<dt><b>--static-thresh=</b>&lt;arg&gt;</dt> 
<dd>Motion detection threshold</dd> 
<dt><b>--token-parts=</b>&lt;arg&gt;</dt> 
<dd>Number of token partitions to use, log2</dd> 
<dt><b>--arnr-maxframes=</b>&lt;arg&gt;</dt> 
<dd>AltRef max frames (0..15)</dd> 
<dt><b>--arnr-strength=</b>&lt;arg&gt;</dt> 
<dd>AltRef filter strength (0..6)</dd> 
<dt><b>--arnr-type=</b>&lt;arg&gt;</dt> 
<dd>AltRef type</dd> 
<dt><b>--tune=</b>&lt;arg&gt;</dt> 
<dd>Material to favor</dd>
<dd>psnr, ssim</dd></dl>
<dl> 
<dt><b>--cq-level=</b>&lt;arg&gt;</dt> 
<dd>Constant/Constrained Quality level</dd> 
<dt><b>--max-intra-rate=</b>&lt;arg&gt;</dt> 
<dd>Max I-frame bitrate (pct)</dd> 
<dt><b>--screen-content-mode=</b>&lt;arg</dt> 
<dd>Screen content mode</dd>
</dl> <h3>VP9 Specific Options:</h3>
<dl> 
<dt><b>--cpu-used=</b>&lt;arg&gt;</dt> 
<dd>CPU Used (<b>-8</b>..8)</dd> 
<dt><b>--auto-alt-ref=</b>&lt;arg&gt;</dt> 
<dd>Enable automatic alt reference frames</dd> 
<dt><b>--sharpness=</b>&lt;arg&gt;</dt> 
<dd>Loop filter sharpness (0..7)</dd> 
<dt><b>--static-thresh=</b>&lt;arg&gt;</dt> 
<dd>Motion detection threshold</dd> 
<dt><b>--tile-columns=</b>&lt;arg&gt;</dt> 
<dd>Number of tile columns to use, log2</dd> 
<dt><b>--tile-rows=</b>&lt;arg&gt;</dt> 
<dd>Number of tile rows to use, log2 (set to 0 while threads &gt; 1)</dd> 
<dt><b>--arnr-maxframes=</b>&lt;arg&gt;</dt> 
<dd>AltRef max frames (0..15)</dd> 
<dt><b>--arnr-strength=</b>&lt;arg&gt;</dt> 
<dd>AltRef filter strength (0..6)</dd> 
<dt><b>--arnr-type=</b>&lt;arg&gt;</dt> 
<dd>AltRef type</dd> 
<dt><b>--tune=</b>&lt;arg&gt;</dt> 
<dd>Material to favor</dd>
<dd>psnr, ssim</dd></dl>
<dl> 
<dt><b>--cq-level=</b>&lt;arg&gt;</dt> 
<dd>Constant/Constrained Quality level</dd> 
<dt><b>--max-intra-rate=</b>&lt;arg&gt;</dt> 
<dd>Max I-frame bitrate (pct)</dd> 
<dt><b>--max-inter-rate=</b>&lt;arg&gt;</dt> 
<dd>Max P-frame bitrate (pct)</dd> 
<dt><b>--gf-cbr-boost=</b>&lt;arg&gt;</dt> 
<dd>Boost for Golden Frame in CBR mode (pct)</dd> 
<dt><b>--lossless=</b>&lt;arg&gt;</dt> 
<dd>Lossless mode (0: false (default), 1: true)</dd> 
<dt><b>--frame-parallel=</b>&lt;arg&gt;</dt> 
<dd>Enable frame parallel decodability features</dd> 
<dt><b>--aq-mode=</b>&lt;arg&gt;</dt> 
<dd>Adaptive quantization mode (0: off (default), 1: variance 2: complexity, 3: cyclic refresh, 4: equator360)</dd> 
<dt><b>--frame-boost=</b>&lt;arg&gt;</dt> 
<dd>Enable frame periodic boost (0: off (default), 1: on)</dd> 
<dt><b>--noise-sensitivity=</b>&lt;arg&gt;</dt> 
<dd>Noise sensitivity (frames to blur)</dd> 
<dt><b>--tune-content=</b>&lt;arg&gt;</dt> 
<dd>Tune content type</dd>
<dd>default, screen</dd></dl>
<dl> 
<dt><b>--color-space=</b>&lt;arg&gt;</dt> 
<dd>The color space of input content:</dd>
<dd>unknown, bt601, bt709, smpte170, smpte240, bt2020, reserved, sRGB</dd></dl>
<dl> 
<dt><b>--min-gf-interval=</b>&lt;arg&gt;</dt> 
<dd>min gf/arf frame interval (default 0, indicating in-built behavior)</dd> 
<dt><b>--max-gf-interval=</b>&lt;arg&gt;</dt> 
<dd>max gf/arf frame interval (default 0, indicating in-built behavior)</dd> 
<dt><b>--target-level=</b>&lt;arg&gt;</dt> 
<dd>Target level (255: off (default); 0: only keep level stats; 10: level 1.0; 11: level 1.1; ... 62: level 6.2)</dd>
</dl> <h3>Stream timebase (--timebase):</h3>
<dl> 
 
<dd>The desired precision of timestamps in the output, expressed in fractional seconds. Default is 1/1000.</dd>
</dl> <h3>Included encoders:</h3>
<dl> 
<dt>vp8</dt> 
<dd>- WebM Project VP8 Encoder v1.6.0</dd> 
<dt>vp9</dt> 
<dd>- WebM Project VP9 Encoder v1.6.0 (default)</dd>
<dd>Use <b>--codec</b> to switch to a non-default encoder.</dd></dl>
