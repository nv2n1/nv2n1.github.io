---

title: "faac(1)"
name: "faac"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faac/"
description: "faac – open source MPEG-4 and MPEG-2 AAC encoder"
---

<p>faac – open source MPEG-4 and MPEG-2 AAC encoder</p>
 <h2>SYNOPSIS</h2>
<p>faac [options] [-o outfile] infiles ...</p><p>&lt;infiles&gt; and/or &lt;outfile&gt; can be "-", which means stdin/stdout.</p><h2>DESCRIPTION</h2>
<p><b>FAAC</b> is an open source MPEG-4 and MPEG-2 AAC encoder, it is licensed under the LGPL license. Note that the quality of <b>FAAC</b> is not up to par with the currently best AAC encoders available.</p>
 <h2>FEATURES</h2>
<dl> 
<dt>* Portable</dt> 
 
<dt>* Fast</dt> 
 
<dt>* AAC-LC and HE-AAC v1 (SBR) support</dt> 

</dl> <h2>HELP OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Short help on using FAAC</dd> 
<dt><b>-H</b></dt> 
<dd>Description of all options for FAAC</dd> 
<dt><b>--license</b></dt> 
<dd>License terms for FAAC.</dd> 
<dt><b>--help-qual</b></dt> 
<dd>Quality-related options</dd> 
<dt><b>--help-io</b></dt> 
<dd>Input/output options</dd> 
<dt><b>--help-mp4</b></dt> 
<dd>MP4 specific options Quality-related options</dd> 
<dt><b>--help-advanced</b></dt> 
<dd>Advanced options, only for testing purposes  </dd>
</dl> <h2>QUALITY-RELATED OPTIONS</h2>
<dl> 
<dt><b>--object-type &lt;<i>type</i>&gt;</b></dt> 
<dd>Force the AAC object type: <b>lc</b> (Low Complexity), <b>he-aac-v1</b> (High-Efficiency AAC v1, i.e. AAC-LC plus Spectral Band Replication), or <b>auto</b> (default), which selects LC or HE-AAC v1 from the bitrate and sample rate. HE-AAC v1 targets low bitrates; its core is coded at half the input sample rate and reconstructed to full rate by SBR in the decoder.</dd> 
<dt><b>--joint &lt;<i>mode</i>&gt;</b></dt> 
<dd>Joint stereo coding mode: <b>0</b> (off, independent left/right), <b>1</b> (Mid/Side), <b>2</b> (Intensity Stereo), or <b>3</b> (Mixed Mode, dynamic per-band Mid/Side and Intensity Stereo). Default is <b>3</b>.</dd> 
<dt><b>--pns &lt;<i>level</i>&gt;</b></dt> 
<dd>Perceptual Noise Substitution level, 0 to 10; <b>0</b> disables PNS.</dd> 
<dt><b>-q &lt;<i>quality</i>&gt;</b></dt> 
<dd>Set encoding quality. Set default variable bitrate (VBR) quality level in percent. max. 5000, min. 10. default: 100, averages at approx. 120 kbps VBR for a normal stereo input file with 16 bit and 44.1 kHz sample rate</dd> 
<dt><b>-b &lt;<i>bitrate</i>&gt;</b></dt> 
<dd>Set average bitrate (ABR) to approximately &lt;bitrate&gt; kbps. max. ~500 (stereo)</dd> 
<dt><b>-c &lt;<i>freq</i>&gt;</b></dt> 
<dd>Set the bandwidth in Hz. The actual frequency is adjusted to maximize upper spectral band usage.</dd>
</dl> <h2>INPUT/OUTPUT OPTIONS</h2>
<dl> 
<dt><b>-o &lt;<i>filename</i>&gt;</b></dt> 
<dd>Set output file to X (only for one input file) only for one input file; you can use *.aac, *.mp4, *.m4a or *.m4b as file extension, and the file format will be set automatically to ADTS or MP4).</dd> 
<dt><b>-</b></dt> 
<dd>Use stdin/stdout. If you simply use a hyphen/minus sign instead of a filename, FAAC can encode directly from stdin, thus enabling piping from other applications and utilities. The same works for stdout as well, so FAAC can pipe its output to other apps such as a server.</dd> 
<dt><b>-v &lt;<i>vebose</i>&gt;</b></dt> 
<dd>Verbosity level (-v0 is quiet mode)</dd> 
<dt><b>-r</b></dt> 
<dd>Use RAW AAC output file. Generate raw AAC bitstream (i.e. without any headers). Not advised!!!, RAW AAC files are practically useless!!!</dd> 
<dt><b>-P</b></dt> 
<dd>Raw PCM input mode (default 44100Hz 16bit stereo). Raw PCM input mode (default: off, i.e. expecting a WAV header; necessary for input files or bitstreams without a header; using only -P assumes the default values for -R, -B and -C in the input file).</dd> 
<dt><b>-R &lt;<i>samplerate</i>&gt;</b></dt> 
<dd>Raw PCM input rate. Raw PCM input sample rate in Hz (default: 44100 Hz, max. 96 kHz)</dd> 
<dt><b>-B &lt;<i>samplebits</i>&gt;</b></dt> 
<dd>Raw PCM input sample size (8, 16 (default), 24 or 32bits). Raw PCM input sample size (default: 16, also possible 8, 24, 32 bit fixed or float input).</dd> 
<dt><b>-C &lt;<i>channels</i>&gt;</b></dt> 
<dd>Raw PCM input channels. Raw PCM input channels (default: 2, max. 33 + 1 LFE).</dd> 
<dt><b>-X</b></dt> 
<dd>Raw PCM swap input bytes Raw PCM swap input bytes (default: bigendian).</dd> 
<dt><b>-I &lt;<i>C[,LFE]</i>&gt;</b></dt> 
<dd>Input channel config, default is 3,4 (Center third, LF fourth) Input multichannel configuration (default: 3,4 which means Center is third and LFE is fourth like in 5.1 WAV, so you only have to specify a different position of these two mono channels in your multichannel input files if they haven't been reordered already).</dd> 
<dt><b>--ignorelength</b></dt> 
<dd>Ignore wav length from header (useful with files over 4 GB)</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite existing output file</dd>
</dl> <h2>MP4 SPECIFIC OPTIONS</h2>
<dl> 
<dt><b>-w</b></dt> 
<dd>Wrap AAC data in MP4 container. (default for *.mp4, *.m4a and *.m4b)</dd> 
<dt><b>--tag &lt;<i>tagname,tagvalue</i>&gt;</b></dt> 
<dd>Add named tag (iTunes '----')</dd> 
<dt><b>--artist &lt;<i>name</i>&gt;</b></dt> 
<dd>Set artist name</dd> 
<dt><b>--composer &lt;<i>name</i>&gt;</b></dt> 
<dd>Set composer name</dd> 
<dt><b>--title &lt;<i>name</i>&gt;</b></dt> 
<dd>Set title/track name</dd> 
<dt><b>--genre &lt;<i>number</i>&gt;</b></dt> 
<dd>Set genre number</dd> 
<dt><b>--album &lt;<i>name</i>&gt;</b></dt> 
<dd>Set album/performer</dd> 
<dt><b>--compilation</b></dt> 
<dd>Mark as compilation</dd> 
<dt><b>--track &lt;<i>number/total</i>&gt;</b></dt> 
<dd>Set track number</dd> 
<dt><b>--disc &lt;<i>number/total</i>&gt;</b></dt> 
<dd>Set disc number</dd> 
<dt><b>--year &lt;<i>number</i>&gt;</b></dt> 
<dd>Set year</dd> 
<dt><b>--cover-art &lt;<i>filename</i>&gt;</b></dt> 
<dd>Read cover art from file X Supported image formats are GIF, JPEG, and PNG.</dd> 
<dt><b>--comment &lt;<i>string</i>&gt;</b></dt> 
<dd>Set comment</dd>
</dl> <h2>ADVANCED OPTIONS, ONLY FOR TESTING PURPOSES</h2>
<dl> 
<dt><b>--tns</b></dt> 
<dd>Enable coding of TNS, temporal noise shaping.</dd> 
<dt><b>--no-tns</b></dt> 
<dd>Disable coding of TNS, temporal noise shaping.</dd> 
<dt><b>--mpeg-vers <i>X</i></b></dt> 
<dd>Force AAC MPEG version, X can be 2 or 4</dd> 
<dt><b>--shortctl <i>X</i></b></dt> 
<dd>Enforce block type (0 = both (default); 1 = no short; 2 = no long).</dd>
</dl> <h2>AUTHORS</h2>
<p><b>FAAC</b> was written by M. Bakker.</p>
<p>Developed and maintained by Krzysztof Nikiel &lt;knik@users.sourceforge.net&gt;.</p>
<p>This manpage was written by Fabian Greffrath &lt;fabian@debian-unofficial.org&gt; for the Debian Unofficial project (but may be used by others, of course).</p>
