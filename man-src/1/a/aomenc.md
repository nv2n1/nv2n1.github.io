---
title: "aomenc(1)"
name: "aomenc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aomenc/"
description: "aomenc – AOMedia Project AV1 Encoder"
---

<p>aomenc – AOMedia Project AV1 Encoder</p> <h2>SYNOPSIS</h2>
<pre><code>aomenc &lt;options&gt; -o dst_filename src_filename</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show usage options and exit</dd> 
<dt><b>-c</b> &lt;arg&gt;, <b>--cfg=</b>&lt;arg&gt;</dt> 
<dd>Config file to use</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Debug mode (makes output deterministic)</dd> 
<dt><b>-o</b> &lt;arg&gt;, <b>--output=</b>&lt;arg&gt;</dt> 
<dd>Output filename</dd> 
<dt><b>--codec=</b>&lt;arg&gt;</dt> 
<dd>Codec to use</dd> 
<dt><b>-p</b> &lt;arg&gt;, <b>--passes=</b>&lt;arg&gt;</dt> 
<dd>Number of passes (1/2/3)</dd> 
<dt><b>--pass=</b>&lt;arg&gt;</dt> 
<dd>Pass to execute (1/2/3)</dd> 
<dt><b>--fpf=</b>&lt;arg&gt;</dt> 
<dd>First pass statistics file name</dd> 
<dt><b>--limit=</b>&lt;arg&gt;</dt> 
<dd>Stop encoding after n input frames</dd> 
<dt><b>--skip=</b>&lt;arg&gt;</dt> 
<dd>Skip the first n input frames</dd> 
<dt><b>--good</b></dt> 
<dd>Use Good Quality Deadline</dd> 
<dt><b>--rt</b></dt> 
<dd>Use Realtime Quality Deadline</dd> 
<dt><b>--allintra</b></dt> 
<dd>Use all intra mode</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print encode progress</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show encoder parameters</dd> 
<dt><b>--psnr=</b>&lt;arg&gt;</dt> 
<dd>Show PSNR in status line (0: Disable PSNR status line display, 1: PSNR calculated using input bit-depth (default), 2: PSNR calculated using stream bit-depth); takes default option when arguments are not specified</dd> 
<dt><b>--webm</b></dt> 
<dd>Output WebM (default when WebM IO is enabled)</dd> 
<dt><b>--ivf</b></dt> 
<dd>Output IVF</dd> 
<dt><b>--obu</b></dt> 
<dd>Output OBU</dd> 
<dt><b>--q-hist=</b>&lt;arg&gt;</dt> 
<dd>Show quantizer histogram (n-buckets)</dd> 
<dt><b>--rate-hist=</b>&lt;arg&gt;</dt> 
<dd>Show rate histogram (n-buckets)</dd> 
<dt><b>--disable-warnings</b></dt> 
<dd>Disable warnings about potentially incorrect encode settings</dd> 
<dt><b>-y</b>, <b>--disable-warning-prompt</b></dt> 
<dd>Display warnings, but do not prompt user to continue</dd> 
<dt><b>--test-decode=</b>&lt;arg&gt;</dt> 
<dd>Test encode/decode mismatch</dd>
<dd>off, fatal, warn</dd></dl> <h3>Encoder Global Options:</h3>
<dl> 
<dt><b>--nv12</b></dt> 
<dd>Input file is NV12</dd> 
<dt><b>--yv12</b></dt> 
<dd>Input file is YV12</dd> 
<dt><b>--i420</b></dt> 
<dd>Input file is I420 (default)</dd> 
<dt><b>--i422</b></dt> 
<dd>Input file is I422</dd> 
<dt><b>--i444</b></dt> 
<dd>Input file is I444</dd> 
<dt><b>-u</b> &lt;arg&gt;, <b>--usage=</b>&lt;arg&gt;</dt> 
<dd>Usage profile number to use (0: good, 1: rt, 2: allintra)</dd> 
<dt><b>-t</b> &lt;arg&gt;, <b>--threads=</b>&lt;arg&gt;</dt> 
<dd>Max number of threads to use</dd> 
<dt><b>--profile=</b>&lt;arg&gt;</dt> 
<dd>Bitstream profile number to use</dd> 
<dt><b>-w</b> &lt;arg&gt;, <b>--width=</b>&lt;arg&gt;</dt> 
<dd>Frame width</dd> 
<dt><b>-h</b> &lt;arg&gt;, <b>--height=</b>&lt;arg&gt;</dt> 
<dd>Frame height</dd> 
<dt><b>--forced_max_frame_width=</b>&lt;arg&gt;</dt> 
<dd>Maximum frame width value to force</dd> 
<dt><b>--forced_max_frame_height=</b>&lt;arg&gt;</dt> 
<dd>Maximum frame height value to force</dd> 
<dt><b>--stereo-mode=</b>&lt;arg&gt;</dt> 
<dd>Stereo 3D video format</dd>
<dd>mono, left-right, bottom-top, top-bottom, right-left</dd></dl>
<dl> 
<dt><b>--timebase=</b>&lt;arg&gt;</dt> 
<dd>Output timestamp precision (fractional seconds)</dd> 
<dt><b>--fps=</b>&lt;arg&gt;</dt> 
<dd>Stream frame rate (rate/scale)</dd> 
<dt><b>--global-error-resilient=</b>&lt;arg&gt;</dt> 
<dd>Enable global error resiliency features</dd> 
<dt><b>-b</b> &lt;arg&gt;, <b>--bit-depth=</b>&lt;arg&gt;</dt> 
<dd>Bit depth for codec 8, 10, 12</dd> 
<dt><b>--input-bit-depth=</b>&lt;arg&gt;</dt> 
<dd>Bit depth of input</dd> 
<dt><b>--lag-in-frames=</b>&lt;arg&gt;</dt> 
<dd>Max number of frames to lag</dd> 
<dt><b>--large-scale-tile=</b>&lt;arg&gt;</dt> 
<dd>Large scale tile coding (0: off (default), 1: on (ivf output only))</dd> 
<dt><b>--monochrome</b></dt> 
<dd>Monochrome video (no chroma planes)</dd> 
<dt><b>--full-still-picture-hdr</b></dt> 
<dd>Use full header for still picture</dd> 
<dt><b>--use-16bit-internal</b></dt> 
<dd>Force use of 16-bit pipeline</dd> 
<dt><b>--annexb=</b>&lt;arg&gt;</dt> 
<dd>Save as Annex-B</dd>
</dl> <h3>Rate Control Options:</h3>
<dl> 
<dt><b>--drop-frame=</b>&lt;arg&gt;</dt> 
<dd>Temporal resampling threshold (buf %)</dd> 
<dt><b>--resize-mode=</b>&lt;arg&gt;</dt> 
<dd>Frame resize mode (0: off (default), 1: fixed, 2: random, 3: dynamic)</dd> 
<dt><b>--resize-denominator=</b>&lt;arg&gt;</dt> 
<dd>Frame resize denominator</dd> 
<dt><b>--resize-kf-denominator=</b>&lt;arg&gt;</dt> 
<dd>Frame resize keyframe denominator</dd> 
<dt><b>--superres-mode=</b>&lt;arg&gt;</dt> 
<dd>Frame super-resolution mode (0: disabled (default), 1: fixed, 2: random, 3: qthresh, 4: auto)</dd> 
<dt><b>--superres-denominator=</b>&lt;arg&gt;</dt> 
<dd>Frame super-resolution denominator</dd> 
<dt><b>--superres-kf-denominator=</b>&lt;arg&gt;</dt> 
<dd>Frame super-resolution keyframe denominator</dd> 
<dt><b>--superres-qthresh=</b>&lt;arg&gt;</dt> 
<dd>Frame super-resolution qindex threshold</dd>
<dd><b>--superres-kf-qthresh=</b>&lt;arg&gt; Frame super-resolution keyframe qindex threshold <b>--end-usage=</b>&lt;arg&gt; Rate control mode</dd> 
 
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
<dt><b>--bias-pct=</b>&lt;arg&gt;</dt> 
<dd>CBR/VBR bias (0=CBR, 100=VBR)</dd> 
<dt><b>--minsection-pct=</b>&lt;arg&gt;</dt> 
<dd>GOP min bitrate (% of target)</dd> 
<dt><b>--maxsection-pct=</b>&lt;arg&gt;</dt> 
<dd>GOP max bitrate (% of target)</dd>
</dl> <h3>Keyframe Placement Options:</h3>
<dl> 
<dt><b>--enable-fwd-kf=</b>&lt;arg&gt;</dt> 
<dd>Enable forward reference keyframes</dd> 
<dt><b>--kf-min-dist=</b>&lt;arg&gt;</dt> 
<dd>Minimum keyframe interval (frames)</dd> 
<dt><b>--kf-max-dist=</b>&lt;arg&gt;</dt> 
<dd>Maximum keyframe interval (frames)</dd> 
<dt><b>--disable-kf</b></dt> 
<dd>Disable keyframe placement</dd> 
<dt><b>--sframe-dist=</b>&lt;arg&gt;</dt> 
<dd>S-Frame interval (frames)</dd> 
<dt><b>--sframe-mode=</b>&lt;arg&gt;</dt> 
<dd>S-Frame insertion mode (1..2)</dd>
</dl> <h3>AV1 Specific Options:</h3>
<dl> 
<dt><b>--cpu-used=</b>&lt;arg&gt;</dt> 
<dd>Speed setting (0..6 in good mode, 5..10 in realtime mode, 0..9 in all intra mode)</dd> 
<dt><b>--auto-alt-ref=</b>&lt;arg&gt;</dt> 
<dd>Enable automatic alt reference frames</dd> 
<dt><b>--sharpness=</b>&lt;arg&gt;</dt> 
<dd>Bias towards block sharpness in rate-distortion optimization of transform coefficients (0..7), default is 0</dd> 
<dt><b>--static-thresh=</b>&lt;arg&gt;</dt> 
<dd>Motion detection threshold</dd> 
<dt><b>--row-mt=</b>&lt;arg&gt;</dt> 
<dd>Enable row based multi-threading (0: off, 1: on (default))</dd> 
<dt><b>--fp-mt=</b>&lt;arg&gt;</dt> 
<dd>Enable frame parallel multi-threading (0: off (default), 1: on)</dd> 
<dt><b>--tile-columns=</b>&lt;arg&gt;</dt> 
<dd>Number of tile columns to use, log2</dd> 
<dt><b>--tile-rows=</b>&lt;arg&gt;</dt> 
<dd>Number of tile rows to use, log2</dd> 
<dt><b>--enable-tpl-model=</b>&lt;arg&gt;</dt> 
<dd>RDO based on frame temporal dependency (0: off, 1: backward source based); required for deltaq mode</dd> 
<dt><b>--enable-keyframe-filtering=</b>&lt;arg&gt;</dt> 
<dd>Apply temporal filtering on key frame (0: no filter, 1: filter without overlay (default), 2: filter with overlay - experimental, may break random access in players)</dd> 
<dt><b>--arnr-maxframes=</b>&lt;arg&gt;</dt> 
<dd>AltRef max frames (0..15)</dd> 
<dt><b>--arnr-strength=</b>&lt;arg&gt;</dt> 
<dd>AltRef filter strength (0..6)</dd> 
<dt><b>--tune=</b>&lt;arg&gt;</dt> 
<dd>Distortion metric tuned with</dd>
<dd>psnr, ssim, vmaf_with_preprocessing, vmaf_without_preprocessing, vmaf, vmaf_neg, butteraugli, vmaf_saliency_map</dd></dl>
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
<dt><b>--enable-cdef=</b>&lt;arg&gt;</dt> 
<dd>Enable the constrained directional enhancement filter (0: false, 1: true (default), 2: disable for non-reference frames)</dd> 
<dt><b>--enable-restoration=</b>&lt;arg&gt;</dt> 
<dd>Enable the loop restoration filter (0: false (default in realtime mode), 1: true (default in non-realtime mode))</dd> 
<dt><b>--enable-rect-partitions=</b>&lt;arg&gt;</dt> 
<dd>Enable rectangular partitions (0: false, 1: true (default))</dd> 
<dt><b>--enable-ab-partitions=</b>&lt;arg&gt;</dt> 
<dd>Enable ab partitions (0: false, 1: true (default))</dd> 
<dt><b>--enable-1to4-partitions=</b>&lt;arg&gt;</dt> 
<dd>Enable 1:4 and 4:1 partitions (0: false, 1: true (default))</dd> 
<dt><b>--min-partition-size=</b>&lt;arg&gt;</dt> 
<dd>Set min partition size (4:4x4, 8:8x8, 16:16x16, 32:32x32, 64:64x64, 128:128x128); with 4k+ resolutions or higher speed settings, min partition size will have a minimum of 8</dd> 
<dt><b>--max-partition-size=</b>&lt;arg&gt;</dt> 
<dd>Set max partition size (4:4x4, 8:8x8, 16:16x16, 32:32x32, 64:64x64, 128:128x128)</dd> 
<dt><b>--enable-dual-filter=</b>&lt;arg&gt;</dt> 
<dd>Enable dual filter (0: false, 1: true (default))</dd> 
<dt><b>--enable-chroma-deltaq=</b>&lt;arg&gt;</dt> 
<dd>Enable chroma delta quant (0: false (default), 1: true)</dd> 
<dt><b>--enable-intra-edge-filter=</b>&lt;arg&gt;</dt> 
<dd>Enable intra edge filtering (0: false, 1: true (default))</dd> 
<dt><b>--enable-order-hint=</b>&lt;arg&gt;</dt> 
<dd>Enable order hint (0: false, 1: true (default))</dd> 
<dt><b>--enable-tx64=</b>&lt;arg&gt;</dt> 
<dd>Enable 64-pt transform (0: false, 1: true (default))</dd> 
<dt><b>--enable-flip-idtx=</b>&lt;arg&gt;</dt> 
<dd>Enable extended transform type (0: false, 1: true (default)) including FLIPADST_DCT, DCT_FLIPADST, FLIPADST_FLIPADST, ADST_FLIPADST, FLIPADST_ADST, IDTX, V_DCT, H_DCT, V_ADST, H_ADST, V_FLIPADST, H_FLIPADST</dd> 
<dt><b>--enable-rect-tx=</b>&lt;arg&gt;</dt> 
<dd>Enable rectangular transform (0: false, 1: true (default))</dd> 
<dt><b>--enable-dist-wtd-comp=</b>&lt;arg&gt;</dt> 
<dd>Enable distance-weighted compound (0: false, 1: true (default))</dd> 
<dt><b>--enable-masked-comp=</b>&lt;arg&gt;</dt> 
<dd>Enable masked (wedge/diff-wtd) compound (0: false, 1: true (default))</dd> 
<dt><b>--enable-onesided-comp=</b>&lt;arg&gt;</dt> 
<dd>Enable one sided compound (0: false, 1: true (default))</dd> 
<dt><b>--enable-interintra-comp=</b>&lt;arg&gt;</dt> 
<dd>Enable interintra compound (0: false, 1: true (default))</dd> 
<dt><b>--enable-smooth-interintra=</b>&lt;arg&gt;</dt> 
<dd>Enable smooth interintra mode (0: false, 1: true (default))</dd> 
<dt><b>--enable-diff-wtd-comp=</b>&lt;arg&gt;</dt> 
<dd>Enable difference-weighted compound (0: false, 1: true (default))</dd> 
<dt><b>--enable-interinter-wedge=</b>&lt;arg&gt;</dt> 
<dd>Enable interinter wedge compound (0: false, 1: true (default))</dd> 
<dt><b>--enable-interintra-wedge=</b>&lt;arg&gt;</dt> 
<dd>Enable interintra wedge compound (0: false, 1: true (default))</dd> 
<dt><b>--enable-global-motion=</b>&lt;arg&gt;</dt> 
<dd>Enable global motion (0: false, 1: true (default))</dd> 
<dt><b>--enable-warped-motion=</b>&lt;arg&gt;</dt> 
<dd>Enable local warped motion (0: false, 1: true (default))</dd>
<dd><b>--enable-filter-intra=</b>&lt;arg&gt; Enable filter intra prediction mode (0: false, 1: true (default)) <b>--enable-smooth-intra=</b>&lt;arg&gt; Enable smooth intra prediction modes (0: false, 1: true (default)) <b>--enable-paeth-intra=</b>&lt;arg&gt; Enable Paeth intra prediction mode (0: false, 1: true (default)) <b>--enable-cfl-intra=</b>&lt;arg&gt; Enable chroma from luma intra prediction mode (0: false, 1: true (default)) <b>--enable-diagonal-intra=</b>&lt;arg&gt;</dd> 
 
<dd>Enable diagonal (D45 to D203) intra prediction modes, which are a subset of directional modes; has no effect if enable-directional-intra is 0 (0: false, 1: true (default))</dd></dl>
<dl> 
<dt><b>--force-video-mode=</b>&lt;arg&gt;</dt> 
<dd>Force video mode even for a single frame (0: false (default), 1: true)</dd> 
<dt><b>--enable-obmc=</b>&lt;arg&gt;</dt> 
<dd>Enable OBMC (0: false, 1: true (default))</dd> 
<dt><b>--enable-overlay=</b>&lt;arg&gt;</dt> 
<dd>Enable coding overlay frames (0: false, 1: true (default))</dd> 
<dt><b>--enable-palette=</b>&lt;arg&gt;</dt> 
<dd>Enable palette prediction mode (0: false, 1: true (default))</dd> 
<dt><b>--enable-intrabc=</b>&lt;arg&gt;</dt> 
<dd>Enable intra block copy prediction mode (0: false, 1: true (default))</dd> 
<dt><b>--enable-angle-delta=</b>&lt;arg&gt;</dt> 
<dd>Enable intra angle delta (0: false, 1: true (default))</dd> 
<dt><b>--disable-trellis-quant=</b>&lt;arg&gt;</dt> 
<dd>Disable trellis optimization of quantized coefficients (0: false 1: true 2: true for rd search 3: true for estimate yrd search (default))</dd> 
<dt><b>--enable-qm=</b>&lt;arg&gt;</dt> 
<dd>Enable quantisation matrices (0: false (default), 1: true)</dd> 
<dt><b>--qm-min=</b>&lt;arg&gt;</dt> 
<dd>Min quant matrix flatness (0..15), default is 8</dd> 
<dt><b>--qm-max=</b>&lt;arg&gt;</dt> 
<dd>Max quant matrix flatness (0..15), default is 15</dd>
<dd><b>--reduced-tx-type-set=</b>&lt;arg&gt; Use reduced set of transform types <b>--use-intra-dct-only=</b>&lt;arg&gt; Use DCT only for INTRA modes <b>--use-inter-dct-only=</b>&lt;arg&gt; Use DCT only for INTER modes <b>--use-intra-default-tx-only=</b>&lt;arg&gt;</dd> 
 
<dd>Use Default-transform only for INTRA modes</dd></dl>
<dl> 
<dt><b>--quant-b-adapt=</b>&lt;arg&gt;</dt> 
<dd>Use adaptive quantize_b</dd>
<dd><b>--coeff-cost-upd-freq=</b>&lt;arg&gt; Update freq for coeff costs. 0: SB, 1: SB Row per Tile, 2: Tile, 3: Off <b>--mode-cost-upd-freq=</b>&lt;arg&gt; Update freq for mode costs. 0: SB, 1: SB Row per Tile, 2: Tile, 3: Off <b>--mv-cost-upd-freq=</b>&lt;arg&gt; Update freq for mv costs. 0: SB, 1: SB Row per Tile, 2: Tile, 3: Off <b>--frame-parallel=</b>&lt;arg&gt; Enable frame parallel decodability features (0: false (default), 1: true) <b>--error-resilient=</b>&lt;arg&gt; Enable error resilient features (0: false (default), 1: true) <b>--aq-mode=</b>&lt;arg&gt; Adaptive quantization mode (0: off (default), 1: variance 2: complexity, 3: cyclic refresh) <b>--deltaq-mode=</b>&lt;arg&gt; Delta qindex mode (0: off, 1: deltaq objective (default), 2: deltaq placeholder, 3: key frame visual quality, 4: user rating based visual quality optimization); requires <b>--enable-tpl-model</b>=<i>1</i> <b>--deltaq-strength=</b>&lt;arg&gt; Deltaq strength for <b>--deltaq-mode</b>=<i>4</i> (%) <b>--delta-lf-mode=</b>&lt;arg&gt; Enable delta-lf-mode (0: off (default), 1: on) <b>--frame-boost=</b>&lt;arg&gt; Enable frame periodic boost (0: off (default), 1: on) <b>--noise-sensitivity=</b>&lt;arg&gt; Noise sensitivity (frames to blur) <b>--tune-content=</b>&lt;arg&gt; Tune content type</dd> 
 
<dd>default, screen, film</dd></dl>
<dl> 
<dt><b>--cdf-update-mode=</b>&lt;arg&gt;</dt> 
<dd>CDF update mode for entropy coding (0: no CDF update, 1: update CDF on all frames (default), 2: selectively update CDF on some frames)</dd> 
<dt><b>--color-primaries=</b>&lt;arg&gt;</dt> 
<dd>Color primaries (CICP) of input content:</dd>
<dd>bt709, unspecified, bt601, bt470m, bt470bg, smpte240, film, bt2020, xyz, smpte431, smpte432, ebu3213</dd></dl>
<dl> 
<dt><b>--transfer-characteristics=</b>&lt;arg&gt;</dt> 
<dd>Transfer characteristics (CICP) of input content:</dd>
<dd>unspecified, bt709, bt470m, bt470bg, bt601, smpte240, lin, log100, log100sq10, iec61966, bt1361, srgb, bt2020-10bit, bt2020-12bit, smpte2084, hlg, smpte428</dd></dl>
<dl> 
<dt><b>--matrix-coefficients=</b>&lt;arg&gt; Matrix coefficients (CICP) of input content:</dt> 
<dd>identity, bt709, unspecified, fcc73, bt470bg, bt601, smpte240, ycgco, bt2020ncl, bt2020cl, smpte2085, chromncl, chromcl, ictcp</dd> 
<dt><b>--chroma-sample-position=</b>&lt;arg&gt;</dt> 
<dd>The chroma sample position when chroma 4:2:0 is signaled:</dd>
<dd>unknown, vertical, colocated</dd></dl>
<dl> 
<dt><b>--min-gf-interval=</b>&lt;arg&gt;</dt> 
<dd>Min gf/arf frame interval (default 0, indicating in-built behavior)</dd> 
<dt><b>--max-gf-interval=</b>&lt;arg&gt;</dt> 
<dd>Max gf/arf frame interval (default 0, indicating in-built behavior)</dd> 
<dt><b>--gf-min-pyr-height=</b>&lt;arg&gt;</dt> 
<dd>Min height for GF group pyramid structure (0 (default) to 5)</dd> 
<dt><b>--gf-max-pyr-height=</b>&lt;arg&gt;</dt> 
<dd>Maximum height for GF group pyramid structure (0 to 5 (default))</dd> 
<dt><b>--sb-size=</b>&lt;arg&gt;</dt> 
<dd>Superblock size to use</dd>
<dd>dynamic, 64, 128</dd></dl>
<dl> 
<dt><b>--num-tile-groups=</b>&lt;arg&gt;</dt> 
<dd>Maximum number of tile groups, default is 1</dd> 
<dt><b>--mtu-size=</b>&lt;arg&gt;</dt> 
<dd>MTU size for a tile group, default is 0 (no MTU targeting), overrides maximum number of tile groups</dd> 
<dt><b>--timing-info=</b>&lt;arg&gt;</dt> 
<dd>Signal timing info in the bitstream (model only works for no hidden frames, no super-res yet):</dd>
<dd>unspecified, constant, model</dd></dl>
<dl> 
<dt><b>--film-grain-test=</b>&lt;arg&gt;</dt> 
<dd>Film grain test vectors (0: none (default), 1: test-1 2: test-2, ... 16: test-16)</dd> 
<dt><b>--film-grain-table=</b>&lt;arg&gt;</dt> 
<dd>Path to file containing film grain parameters</dd>
<dd><b>--denoise-noise-level=</b>&lt;arg&gt; Amount of noise (from 0 = don't denoise, to 50) <b>--denoise-block-size=</b>&lt;arg&gt; Denoise block size (default = 32) <b>--enable-dnl-denoising=</b>&lt;arg&gt;</dd> 
 
<dd>Apply denoising to the frame being encoded when denoise-noise-level is enabled (0: false, 1: true (default))</dd></dl>
<dl> 
<dt><b>--max-reference-frames=</b>&lt;arg&gt;</dt> 
<dd>Maximum number of reference frames allowed per frame (3 to 7 (default))</dd> 
<dt><b>--reduced-reference-set=</b>&lt;arg&gt;</dt> 
<dd>Use reduced set of single and compound references (0: off (default), 1: on)</dd> 
<dt><b>--enable-ref-frame-mvs=</b>&lt;arg&gt;</dt> 
<dd>Enable temporal mv prediction (default is 1)</dd> 
<dt><b>--target-seq-level-idx=</b>&lt;arg&gt;</dt> 
<dd>Target sequence level index. Possible values are in the form of &quot;ABxy&quot;. AB: Operating point (OP) index, xy: Target level index for the OP. E.g. &quot;0&quot; means target level index 0 (2.0) for the 0th OP, &quot;1019&quot; means target level index 19 (6.3) for the 10th OP.</dd> 
<dt><b>--set-tier-mask=</b>&lt;arg&gt;</dt> 
<dd>Set bit mask to specify which tier each of the 32 possible operating points conforms to. Bit value 0 (default): Main Tier, 1: High Tier.</dd> 
<dt><b>--min-cr=</b>&lt;arg&gt;</dt> 
<dd>Set minimum compression ratio. Take integer values. Default is 0. If non-zero, encoder will try to keep the compression ratio of each frame to be higher than the given value divided by 100.</dd> 
<dt><b>--vbr-corpus-complexity-lap=</b>&lt;arg&gt;</dt> 
<dd>Set average corpus complexity per mb for single pass VBR using lap. (0..10000), default is 0</dd> 
<dt><b>--input-chroma-subsampling-x=</b>&lt;arg&gt;</dt> 
<dd>Chroma subsampling x value</dd> 
<dt><b>--input-chroma-subsampling-y=</b>&lt;arg&gt;</dt> 
<dd>Chroma subsampling y value</dd> 
<dt><b>--dv-cost-upd-freq=</b>&lt;arg&gt;</dt> 
<dd>Update freq for dv costs. 0: SB, 1: SB Row per Tile, 2: Tile, 3: Off</dd>
<dd><b>--partition-info-path=</b>&lt;arg&gt; Partition information read and write path <b>--enable-rate-guide-deltaq=</b>&lt;arg&gt;</dd> 
 
<dd>Enable rate guide deltaq (1), by default off (0). It requires <b>--deltaq-mode</b>=<i>3</i>. If turned on, it requires an input file specified by <b>--rate-distribution-info</b>.</dd></dl>
<dl> 
<dt><b>--rate-distribution-info=</b>&lt;arg&gt;</dt> 
<dd>Rate distribution information input.It requires <b>--enable-rate-guide-deltaq</b>=<i>1</i>.</dd> 
<dt><b>--enable-directional-intra=</b>&lt;arg&gt;</dt> 
<dd>Enable directional intra prediction modes (0: false, 1: true (default))</dd> 
<dt><b>--enable-tx-size-search=</b>&lt;arg&gt;</dt> 
<dd>Enable transform size search to find the best size for each block. If false, transforms always have the largest possible size (0: false, 1: true (default)). Ignored in non rd pick mode in real-time coding.</dd> 
<dt><b>--loopfilter-control=</b>&lt;arg&gt;</dt> 
<dd>Control loop filtering (0: Loopfilter disabled for all frames, 1: Enable loopfilter for all frames (default), 2: Disable loopfilter for non-reference frames, 3: Disable loopfilter for frames with low motion)</dd> 
<dt><b>--auto-intra-tools-off=</b>&lt;arg&gt;</dt> 
<dd>Automatically turn off several intra coding tools for allintra mode; only in effect if <b>--deltaq-mode</b>=<i>3</i></dd> 
<dt><b>-p</b> &lt;arg&gt;, <b>--passes=</b>&lt;arg&gt;</dt> 
<dd>Number of passes (1/2/3)</dd> 
<dt><b>--two-pass-output=</b>&lt;arg&gt;</dt> 
<dd>The output file for the first two passes for three-pass encoding</dd> 
<dt><b>-spf</b> &lt;arg&gt;, <b>--second-pass-log=</b>&lt;arg&gt;</dt> 
<dd>Log file from second pass</dd> 
<dt><b>--fwd-kf-dist=</b>&lt;arg&gt;</dt> 
<dd>Set distance between forward keyframes. A value of <b>-1</b> (default) means no repetitive forward keyframes.</dd> 
<dt><b>--strict-level-conformance=</b>&lt;arg&gt;</dt> 
<dd>When set to 1, exit the encoder when it fails to encode to a given target level</dd> 
<dt><b>--sb-qp-sweep=</b>&lt;arg&gt;</dt> 
<dd>When set to 1, enable the superblock level qp sweep for a given lambda to minimize the rdcost.</dd> 
<dt><b>--dist-metric=</b>&lt;arg&gt;</dt> 
<dd>Distortion metric to use for in-block optimization</dd>
<dd>psnr, qm-psnr</dd></dl>
<dl> 
<dt><b>--kf-max-pyr-height=</b>&lt;arg&gt;</dt> 
<dd>Maximum height of pyramid structure used for the GOP starting with a key frame (<b>-1</b> to 5). When set to <b>-1</b> (default), it does not have any effect. The actual maximum pyramid height will be the minimum of this value and the value of gf_max_pyr_height.</dd>
</dl> <h3>Stream timebase (--timebase):</h3>
<dl> 
 
<dd>The desired precision of timestamps in the output, expressed in fractional seconds. Default is 1/1000.</dd>
</dl>
<p>Included encoders:</p>
<dl> 
<dt>av1</dt> 
<dd>- AOMedia Project AV1 Encoder v3.7.0 (default)</dd>
<dd>Use <b>--codec</b> to switch to a non-default encoder.</dd></dl>
