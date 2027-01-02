---
title: "mpegcat(1)"
name: "mpegcat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpegcat/"
description: "mpegcat – Extracts structural information and PES streams from an MPEG2 video file"
---

<p>mpegcat – Extracts structural information and PES streams from an MPEG2 video file</p> <h2>SYNOPSIS</h2>
<pre><code>mpegcat { options } { file }</code></pre><h2>DESCRIPTION</h2>
<p><b>mpegcat</b> dumps detailed textual information about an MPEG2 file. It also has an option for writing out a particular Packetized Elementary Stream (PES) given its id.</p>
<p>The original purpose of <b>mpegcat</b> was for debugging stream parsing issues in the gopchop cuts-only MPEG2 video editor, but it has more general utility.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-d,--debug</b></dt> 
<dd>Report debug info</dd> 
<dt><b>-D,--dvd-format</b></dt> 
<dd>Enable DVD packet extensions</dd> 
<dt><b>-h,-?,--help</b></dt> 
<dd>Help</dd> 
<dt><b>-w,--write </b><i>FILE</i><b>,</b><i>0xID</i><b>[,</b><i>0xSID</i><b>]</b></dt> 
<dd>Write <i>PES</i> with id <i>ID</i> (and subid <i>SID</i>) to <i>FILE</i>. Sub Picture Unit (SPU) streams such as overlays, subtitles and DVD menus extracted using this option can be displayed using the companion <b>gtkspu</b> utility. <p>To find SPU streams in a .VOB ripped from a DVD:</p>  <pre>                $ <b>mpegcat -iDa VTS_01_0.VOB | grep SPU</b>
                   131086: 0xBD:  DVD Audio 0x20 (SPU 0): 2028 bytes (next marker @ 133120)
                   133134: 0xBD:  DVD Audio 0x20 (SPU 0): 2028 bytes (next marker @ 135168)
                   137230: 0xBD:  DVD Audio 0x20 (SPU 0): 190 bytes (next marker @ 137426)
                   ...
            </pre> <p>To save a given stream:</p>  <pre>                $ <b>mpegcat -iDaw dump.spu,0xBD,0x20 VTS_01_0.VOB &gt; /dev/null</b>
            </pre> <p>(And to view the stream)</p>  <pre>                $ <b>gtkspu dump.spu 1</b>
                $ <b>gtkspu dump.spu 2</b>
                $ <b>gtkspu dump.spu 3</b>
                ...
            </pre> </dd>
</dl> <h3>PROCESSING TOGGLES</h3>
<dl> 
<dt><b>-V,--enter-video</b></dt> 
<dd>Process video packets (forced by -t option)</dd>
</dl> <h3>GENERAL DISPLAY TOGGLES</h3>
<dl> 
<dt><b>-p,--pack</b></dt> 
<dd>Toggle Pack packet start display</dd> 
<dt><b>-v,--video</b></dt> 
<dd>Toggle video ES packet start display</dd> 
<dt><b>-a,--audio</b></dt> 
<dd>Toggle audio ES packet start display</dd> 
<dt><b>-o,--other</b></dt> 
<dd>Toggle other stream display (only show video &amp; audio)</dd> 
<dt><b>-y,--system</b></dt> 
<dd>Toggle system header display</dd> 
<dt><b>-e,--errors</b></dt> 
<dd>Toggle packet errors</dd> 
<dt><b>-i,--invert</b></dt> 
<dd>Invert all display toggles</dd>
</dl> <h3>VIDEO DISPLAY TOGGLES</h3>
<dl> 
<dt><b>-s,--slices</b></dt> 
<dd>Toggle slice starts (default off)</dd> 
<dt><b>-q,--sequence</b></dt> 
<dd>Toggle sequence header display</dd> 
<dt><b>-g,--GOPs</b></dt> 
<dd>Toggle GOP header display</dd> 
<dt><b>-f,--frames</b></dt> 
<dd>Toggle Picture header display</dd>
</dl> <h3>SHORT CUTS</h3>
<dl> 
<dt><b>-F,--just-frames</b></dt> 
<dd>Show only video frames (same as '-Vepvaoyq')</dd>
</dl> <h3>FILE OFFSET OPTIONS</h3>
<dl> 
<dt><b>-b,--begin=</b><i>NUM</i><b></b></dt> 
<dd>Start reading at offset <i>NUM</i></dd> 
<dt><b>-n,--num=</b><i>NUM</i><b></b></dt> 
<dd>Stop after reading <i>NUM</i> bytes</dd> 
<dt><b>-t,--scan-stream</b></dt> 
<dd>Scan every byte of the stream instead of using PES offsets (this can show erroneous 'start code emulation' codes)</dd>
</dl> <h2>AUTHOR</h2>
<p>Kees Cook, &lt;kees@outflux.net&gt;</p> <h2>SEE ALSO</h2>
<p>gopchop(1), gtkspu(1)</p>
