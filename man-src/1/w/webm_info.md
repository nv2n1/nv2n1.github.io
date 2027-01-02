---
title: "webm_info(1)"
name: "webm_info"
section: "1"
letter: "w"
url: "/docs/linux/man/1-webm_info/"
description: "webm_info – Get information about WebM file"
---

<p>webm_info – Get information about WebM file</p> <h2>SYNOPSIS</h2>
<pre><code>webm_info [options] -i input</code></pre><h2>USAGE</h2>
<dl> 
<dt><b>-h</b> | -?</dt> 
<dd>show help</dd> 
<dt><b>-v</b></dt> 
<dd>show version</dd> 
<dt><b>-all</b></dt> 
<dd>Enable all output options.</dd> 
<dt><b>-video</b></dt> 
<dd>Output video tracks (true)</dd> 
<dt><b>-audio</b></dt> 
<dd>Output audio tracks (true)</dd> 
<dt><b>-size</b></dt> 
<dd>Output element sizes (false)</dd> 
<dt><b>-offset</b></dt> 
<dd>Output element offsets (false)</dd> 
<dt><b>-times_seconds</b></dt> 
<dd>Output times as seconds (true)</dd> 
<dt><b>-ebml_header</b></dt> 
<dd>Output EBML header (true)</dd> 
<dt><b>-segment</b></dt> 
<dd>Output Segment (true)</dd> 
<dt><b>-seekhead</b></dt> 
<dd>Output SeekHead (false)</dd> 
<dt><b>-segment_info</b></dt> 
<dd>Output SegmentInfo (true)</dd> 
<dt><b>-tracks</b></dt> 
<dd>Output Tracks (true)</dd> 
<dt><b>-clusters</b></dt> 
<dd>Output Clusters (false)</dd> 
<dt><b>-blocks</b></dt> 
<dd>Output Blocks (false)</dd> 
<dt><b>-codec_info</b></dt> 
<dd>Output video codec information (false)</dd> 
<dt><b>-clusters_size</b></dt> 
<dd>Output Total Clusters size (false)</dd> 
<dt><b>-encrypted_info</b></dt> 
<dd>Output encrypted frame info (false)</dd> 
<dt><b>-cues</b></dt> 
<dd>Output Cues entries (false)</dd> 
<dt><b>-frame_stats</b></dt> 
<dd>Output frame stats (VP9)(false)</dd> 
<dt><b>-vp9_level</b></dt> 
<dd>Output VP9 level(false)</dd>
</dl>
<p>Output options may be negated by prefixing 'no'.</p>
