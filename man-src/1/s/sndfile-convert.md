---

title: "sndfile-convert(1)"
name: "sndfile-convert"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-convert/"
description: "sndfile-convert – convert sound files from one format to another"
---

<p><code>sndfile-convert</code> – convert sound files from one format to another</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-convert</code></td> <td>[<code>-override-sample-rate</code>=<var>rate</var>] [<code>-endian</code>=<code>little</code> | <code>big</code> | <code>cpu</code>] [<code>-normalize</code>] [<var>encoding</var>] <var>input</var> <var>output</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-convert</code> converts sound files from one audio format to another. The output file is overwritten it it already exists.</p> <h3>Formats</h3>
<p>The format of the output file is determined by the filename extension. The following file formats are currently recognized:</p>

<dl> 
<dt>wav</dt> 
<dd>WAV (Microsoft)</dd> 
<dt>aif</dt> 
<dd>AIFF (Apple/SGI)</dd> 
<dt>au</dt> 
<dd>AU (Sun/NeXT)</dd> 
<dt>snd</dt> 
<dd>AU (Sun/NeXT)</dd> 
<dt>raw</dt> 
<dd>RAW (header-less)</dd> 
<dt>gsm</dt> 
<dd>RAW (header-less)</dd> 
<dt>vox</dt> 
<dd>RAW (header-less)</dd> 
<dt>paf</dt> 
<dd>PAF (Ensoniq PARIS, big-endian)</dd> 
<dt>fap</dt> 
<dd>PAF (Ensoniq PARIS, little-endian)</dd> 
<dt>svx</dt> 
<dd>IFF (Amiga IFF/SVX8/SV16)</dd> 
<dt>nist</dt> 
<dd>SPHERE (NIST SPeech HEader Resources)</dd> 
<dt>sph</dt> 
<dd>SPHERE (NIST SPeech HEader Resources)</dd> 
<dt>voc</dt> 
<dd>VOC (Creative Labs)</dd> 
<dt>ircam</dt> 
<dd>SF (Berkeley/IRCAM/CARL)</dd> 
<dt>sf</dt> 
<dd>SF (Berkeley/IRCAM/CARL)</dd> 
<dt>w64</dt> 
<dd>W64 (SoundFoundry WAVE 64)</dd> 
<dt>mat</dt> 
<dd>MAT4 (GNU Octave 2.0 / Matlab 4.2)</dd> 
<dt>mat4</dt> 
<dd>MAT4 (GNU Octave 2.0 / Matlab 4.2)</dd> 
<dt>mat5</dt> 
<dd>MAT5 (GNU Octave 2.1 / Matlab 5.0)</dd> 
<dt>pvf</dt> 
<dd>PVF (Portable Voice Format)</dd> 
<dt>xi</dt> 
<dd>XI (FastTracker 2)</dd> 
<dt>htk</dt> 
<dd>HTK (HMM Tool Kit)</dd> 
<dt>sds</dt> 
<dd>SDS (Midi Sample Dump Standard)</dd> 
<dt>avr</dt> 
<dd>AVR (Audio Visual Research)</dd> 
<dt>wavex</dt> 
<dd>WAVEX (MS WAVE with WAVEFORMATEX)</dd> 
<dt>sd2</dt> 
<dd>SD2 (Sound Designer II)</dd> 
<dt>flac</dt> 
<dd>FLAC (FLAC Lossless Audio Codec)</dd> 
<dt>caf</dt> 
<dd>CAF (Apple Core Audio File)</dd> 
<dt>wve</dt> 
<dd>WVE (Psion Series 3)</dd> 
<dt>prc</dt> 
<dd>WVE (Psion Series 3)</dd> 
<dt>ogg</dt> 
<dd>OGG (OGG Container format)</dd> 
<dt>oga</dt> 
<dd>OGG (OGG Container format)</dd> 
<dt>mpc</dt> 
<dd>MPC (Akai MPC 2k)</dd> 
<dt>rf64</dt> 
<dd>RF64 (RIFF 64)</dd>
</dl> <h3>Options</h3>
<p>The following options are recoginzed:</p>

<dl> 
<dt><code>-override-sample-rate</code>=<var>rate</var></dt> 
<dd>Make the input use sample rate of <var>rate</var> Hz.</dd> 
<dt><code>-endian</code>=<code>little</code></dt> 
<dd>Make the output file use little endian data.</dd> 
<dt><code>-endian</code>=<code>big</code></dt> 
<dd>Make the output file use big endian data.</dd> 
<dt><code>-endian</code>=<code>cpu</code></dt> 
<dd>Make the output file use CPU endianness.</dd> 
<dt><code>-normalize</code></dt> 
<dd>Normalize the audio data in the output file.</dd>
</dl> <h3>Encodings</h3>
<p>The optional <var>encoding</var> parameter allows setting of the data encoding for the output file. The following encodings are currently supported:</p>

<dl> 
<dt><code>-pcms8</code></dt> 
<dd>signed 8 bit pcm</dd> 
<dt><code>-pcmu8</code></dt> 
<dd>unsigned 8 bit pcm</dd> 
<dt><code>-pcm16</code></dt> 
<dd>16 bit pcm</dd> 
<dt><code>-pcm24</code></dt> 
<dd>24 bit pcm</dd> 
<dt><code>-pcm32</code></dt> 
<dd>32 bit pcm</dd> 
<dt><code>-float32</code></dt> 
<dd>32 bit floating point</dd> 
<dt><code>-ulaw</code></dt> 
<dd>ULAW</dd> 
<dt><code>-alaw</code></dt> 
<dd>ALAW</dd> 
<dt><code>-ima-adpcm</code></dt> 
<dd>IMA ADPCM (WAV only)</dd> 
<dt><code>-ms-adpcm</code></dt> 
<dd>MS ADPCM (WAV only)</dd> 
<dt><code>-gsm610</code></dt> 
<dd>GSM6.10 (WAV only)</dd> 
<dt><code>-dwvw12</code></dt> 
<dd>12 bit DWVW (AIFF only)</dd> 
<dt><code>-dwvw16</code></dt> 
<dd>16 bit DWVW (AIFF only)</dd> 
<dt><code>-dwvw24</code></dt> 
<dd>24 bit DWVW (AIFF only)</dd> 
<dt><code>-vorbis</code></dt> 
<dd>Vorbis (OGG only)</dd>
</dl>
<p>If no encoding is specified for the output file, <code>sndfile-convert</code> will try to use the encoding of the input file. This will not always work as most container formats (e.g. WAV, AIFF etc) only support a small subset of encodings (e.g. 16 bit PCM, a-law, Vorbis etc).</p> <h2>EXIT STATUS</h2>
<p>The <code>sndfile-convert</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;.</p>
