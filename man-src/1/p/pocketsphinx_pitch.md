---
title: "pocketsphinx_pitch(1)"
name: "pocketsphinx_pitch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocketsphinx_pitch/"
description: "spocketphinx_pitch – Extract pitch from audio files"
---

<p>spocketphinx_pitch – Extract pitch from audio files</p> <h2>SYNOPSIS</h2>
<pre><code>pocketsphinx_pitch [ options ]...</code></pre><h2>DESCRIPTION</h2>
<p>This program reads audio files and analyzes them for pitch and voicing.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>file for batch processing</dd> 
<dt><b>-di</b></dt> 
<dd>directory, input file names are relative to this, if defined</dd> 
<dt><b>-do</b></dt> 
<dd>directory, output files are relative to this</dd> 
<dt><b>-ei</b></dt> 
<dd>extension to be applied to all input files</dd> 
<dt><b>-eo</b></dt> 
<dd>extension to be applied to all output files</dd> 
<dt><b>-flen</b></dt> 
<dd>Number of seconds in each analysis frame (needs to be greater than twice the longest period you wish to detect - to detect down to 80Hz you need a frame length of 2.0/80 = 0.025).</dd> 
<dt><b>-fshift</b></dt> 
<dd>Frame shift: number of seconds between each analysis frame.</dd> 
<dt><b>-i</b></dt> 
<dd>audio input file</dd> 
<dt><b>-input_endian</b></dt> 
<dd>of audio data (will be determined automatically if not given)</dd> 
<dt><b>-mswav</b></dt> 
<dd>Defines input format as Microsoft Wav (RIFF)</dd> 
<dt><b>-nist</b></dt> 
<dd>Defines input format as NIST sphere</dd> 
<dt><b>-nskip</b></dt> 
<dd>If a control file was specified, the number of utterances to skip at the head of the file</dd> 
<dt><b>-o</b></dt> 
<dd>text output file (standard output will be used if not given)</dd> 
<dt><b>-raw</b></dt> 
<dd>Defines input format as raw binary data</dd> 
<dt><b>-runlen</b></dt> 
<dd>If a control file was specified, the number of utterances to process (see <b>-nskip</b> too)</dd> 
<dt><b>-samprate</b></dt> 
<dd>Sampling rate of audio data (will be determined automatically if 0)</dd> 
<dt><b>-search_range</b></dt> 
<dd>Fraction of the best local estimate to use as a search range for smoothing.</dd> 
<dt><b>-smooth_window</b></dt> 
<dd>Number of frames on either side of the current frame to use for smoothing.</dd> 
<dt><b>-voice_thresh</b></dt> 
<dd>Threshold of normalized difference under which to search for the fundamental period.</dd>
</dl> <h2>AUTHOR</h2>
<p>David Huggins-Daines &lt;dhdaines@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2008 Carnegie Mellon University. See the file <i>COPYING</i> included with this package for more information.</p>
