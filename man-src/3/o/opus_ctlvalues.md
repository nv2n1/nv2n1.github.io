---
title: "opus_ctlvalues(3)"
name: "opus_ctlvalues"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_ctlvalues/"
description: "opus_ctlvalues – Pre-defined values for CTL interface"
---

<p>opus_ctlvalues – Pre-defined values for CTL interface</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define OPUS_AUTO
Auto/default setting. #define OPUS_BITRATE_MAX
Maximum bitrate. #define OPUS_APPLICATION_VOIP
Best for most VoIP/videoconference applications where listening quality and intelligibility matter most. #define OPUS_APPLICATION_AUDIO
Best for broadcast/high-fidelity application where the decoded audio should be as close as possible to the input. #define OPUS_APPLICATION_RESTRICTED_LOWDELAY
Only use when lowest-achievable latency is what matters most. #define OPUS_APPLICATION_RESTRICTED_SILK 2052
Experts only: forces SILK encoding; don't allocate CELT state at all. #define OPUS_APPLICATION_RESTRICTED_CELT 2053
Experts only: forces CELT encoding; don't allocate SILK state at all. #define OPUS_SIGNAL_VOICE 3001
Signal being encoded is voice. #define OPUS_SIGNAL_MUSIC 3002
Signal being encoded is music. #define OPUS_BANDWIDTH_NARROWBAND
4 kHz bandpass #define OPUS_BANDWIDTH_MEDIUMBAND
6 kHz bandpass #define OPUS_BANDWIDTH_WIDEBAND
8 kHz bandpass #define OPUS_BANDWIDTH_SUPERWIDEBAND
12 kHz bandpass #define OPUS_BANDWIDTH_FULLBAND
20 kHz bandpass #define OPUS_FRAMESIZE_ARG 5000
Select frame size from the argument (default). #define OPUS_FRAMESIZE_2_5_MS 5001
Use 2.5 ms frames. #define OPUS_FRAMESIZE_5_MS 5002
Use 5 ms frames. #define OPUS_FRAMESIZE_10_MS 5003
Use 10 ms frames. #define OPUS_FRAMESIZE_20_MS 5004
Use 20 ms frames. #define OPUS_FRAMESIZE_40_MS 5005
Use 40 ms frames. #define OPUS_FRAMESIZE_60_MS 5006
Use 60 ms frames. #define OPUS_FRAMESIZE_80_MS 5007
Use 80 ms frames. #define OPUS_FRAMESIZE_100_MS 5008
Use 100 ms frames. #define OPUS_FRAMESIZE_120_MS 5009
Use 120 ms frames.</code></pre><h2>Detailed Description</h2>
<p><b>See also</b></p>
<p><b>Generic CTLs</b>, <b>Encoder related CTLs</b></p> <h2>Macro Definition Documentation</h2> <h3>#define OPUS_APPLICATION_AUDIO</h3>
<p>Best for broadcast/high-fidelity application where the decoded audio should be as close as possible to the input.</p> <h3>#define OPUS_APPLICATION_RESTRICTED_CELT 2053</h3>
<p>Experts only: forces CELT encoding; don't allocate SILK state at all. Disables OPUS_SET_APPLICATION.</p> <h3>#define OPUS_APPLICATION_RESTRICTED_LOWDELAY</h3>
<p>Only use when lowest-achievable latency is what matters most. Voice-optimized modes cannot be used.</p> <h3>#define OPUS_APPLICATION_RESTRICTED_SILK 2052</h3>
<p>Experts only: forces SILK encoding; don't allocate CELT state at all. Disables OPUS_SET_APPLICATION.</p> <h3>#define OPUS_APPLICATION_VOIP</h3>
<p>Best for most VoIP/videoconference applications where listening quality and intelligibility matter most.</p> <h3>#define OPUS_AUTO</h3>
<p>Auto/default setting.</p> <h3>#define OPUS_BANDWIDTH_FULLBAND</h3>
<p>20 kHz bandpass</p> <h3>#define OPUS_BANDWIDTH_MEDIUMBAND</h3>
<p>6 kHz bandpass</p> <h3>#define OPUS_BANDWIDTH_NARROWBAND</h3>
<p>4 kHz bandpass</p> <h3>#define OPUS_BANDWIDTH_SUPERWIDEBAND</h3>
<p>12 kHz bandpass</p> <h3>#define OPUS_BANDWIDTH_WIDEBAND</h3>
<p>8 kHz bandpass</p> <h3>#define OPUS_BITRATE_MAX</h3>
<p>Maximum bitrate.</p> <h3>#define OPUS_FRAMESIZE_100_MS 5008</h3>
<p>Use 100 ms frames.</p> <h3>#define OPUS_FRAMESIZE_10_MS 5003</h3>
<p>Use 10 ms frames.</p> <h3>#define OPUS_FRAMESIZE_120_MS 5009</h3>
<p>Use 120 ms frames.</p> <h3>#define OPUS_FRAMESIZE_20_MS 5004</h3>
<p>Use 20 ms frames.</p> <h3>#define OPUS_FRAMESIZE_2_5_MS 5001</h3>
<p>Use 2.5 ms frames.</p> <h3>#define OPUS_FRAMESIZE_40_MS 5005</h3>
<p>Use 40 ms frames.</p> <h3>#define OPUS_FRAMESIZE_5_MS 5002</h3>
<p>Use 5 ms frames.</p> <h3>#define OPUS_FRAMESIZE_60_MS 5006</h3>
<p>Use 60 ms frames.</p> <h3>#define OPUS_FRAMESIZE_80_MS 5007</h3>
<p>Use 80 ms frames.</p> <h3>#define OPUS_FRAMESIZE_ARG 5000</h3>
<p>Select frame size from the argument (default).</p> <h3>#define OPUS_SIGNAL_MUSIC 3002</h3>
<p>Signal being encoded is music.</p> <h3>#define OPUS_SIGNAL_VOICE 3001</h3>
<p>Signal being encoded is voice.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
