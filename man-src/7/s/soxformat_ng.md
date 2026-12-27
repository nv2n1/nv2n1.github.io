---
title: "soxformat_ng(7)"
name: "soxformat_ng"
section: "7"
letter: "s"
url: "/docs/linux/man/7-soxformat_ng/"
description: "SoX – Sound eXchange_ng, another Swiss Army knife of audio manipulation"
---

<p>SoX – Sound eXchange_ng, another Swiss Army knife of audio manipulation</p> <h2>DESCRIPTION</h2>
<p>This manual describes the file formats and audio device types supported by SoX; the SoX manual set starts with <b>sox_ng</b>(1).</p>
<p>Format types that SoX can determine by a filename extension are listed with their names preceded by a dot. Format types that are optionally built into SoX are marked `(optional)'.</p>
<p>Format types that are handled by the external library <b>sndfile</b> are marked `(with sndfile)' and format types that can only be read using the external program <b>ffmpeg</b> are marked `(with ffmpeg)'</p>
<p>Formats for which SoX has internal drivers but that are also supported by <b>sndfile</b> or <b>ffmpeg</b> are marked (also with <b>-t sndfile</b>) or (also with <b>-t ffmpeg</b>). This might be useful if you have a file that doesn't work with SoX's built-in readers and writers.</p>
<p>To see if SoX has support for an optional format or device, enter <b>sox_ng -h</b> and look for its name under `AUDIO FILE FORMATS' or `AUDIO DEVICE DRIVERS'.</p>
<p>To know everything about a format - whether it reads it or writes it or both and what encodings it can write - enter something like <b>--help-format wav</b> or, to see details for all formats, <b>--help-format all</b>.</p> <h3>FORMATS &amp; DEVICE DRIVERS</h3>
<dl> 
<dt><b>.raw</b> (also with <b>-t sndfile</b>), <b>.f32</b>, <b>.f64</b>, <b>.s8</b>, <b>.s16</b>, <b>.s24</b>, <b>.s32</b>, <b>.u8</b>, <b>.u16</b>, <b>.u24</b>, <b>.u32</b>, <b>.ul</b>, <b>.al</b>, <b>.lu</b>, <b>.la</b></dt> 
<dd>Raw (headerless) audio files. For <b>raw</b>, the sample rate and the data encoding must be given using command-line format options; for the other listed types, the sample rate defaults to 8kHz and the data encoding is defined by the given suffix. Thus <b>f32</b> and <b>f64</b> indicate files encoded as 32 and 64-bit IEEE-754 single and double precision floating point PCM respectively; <b>s8</b>, <b>s16</b>, <b>s24</b> and <b>s32</b> indicate 8, 16, 24 and 32-bit signed integer PCM respectively; <b>u8</b>, <b>u16</b>, <b>u24</b> and <b>u32</b> indicate 8, 16, 24 and 32-bit unsigned integer PCM respectively; <b>ul</b> indicates `μ-law' (8-bit), <b>al</b> indicates `A-law' (8-bit) and <b>lu</b> and <b>la</b> are inverse bit-order `μ-law' and `A-law' respectively. For all raw formats, the number of channels defaults to 1. <p>Headerless audio files on a SPARC computer are likely to be of format <b>ul</b>; on a Mac, they're likely to be <b>u8</b> but with a sample rate of 11025 or 22050Hz.</p> <p>See <b>.ima</b> and <b>.vox</b> for raw ADPCM formats and <b>.cdda</b> for raw CD digital audio.</p> </dd> 
<dt><b>.f4</b>, <b>.f8</b>, <b>.s1</b>, <b>.s2</b>, <b>.s3</b>, <b>.s4</b>, <b>.u1</b>, <b>.u2</b>, <b>.u3</b>, <b>.u4</b>, <b>.sb</b>, <b>.sw</b>, <b>.sl</b>, <b>.ub</b>, <b>.uw</b></dt> 
<dd>Deprecated aliases for <b>.f32</b>, <b>.f64</b>, <b>.s8</b>, <b>.s16</b>, <b>.s24</b>, <b>.s32</b>, <b>.u8</b>, <b>.u16</b>, <b>.u24</b>, <b>.u32</b>, <b>.s8</b>, <b>.s16</b>, <b>.s32</b>, <b>.u8</b> and <b>.u16</b> respectively.</dd> 
<dt><b>.3gp</b>, <b>.3gpp</b> (with ffmpeg)</dt> 
<dd>Third Generation Partnership Project format.</dd> 
<dt><b>.3g2</b>, <b>.3gp2</b>, <b>.3gpp2</b> (with ffmpeg)</dt> 
<dd>Third Generation Partnership Project 2 format.</dd> 
<dt><b>.8svx</b> (also with <b>-t sndfile</b>)</dt> 
<dd>Amiga 8SVX musical instrument description format.</dd> 
<dt><b>.aac</b> (with ffmpeg)</dt> 
<dd>Advanced Audio Coding format.</dd> 
<dt><b>.ac3</b> (with ffmpeg)</dt> 
<dd>Audio Codec 3 (Dolby Digital) format.</dd> 
<dt><b>.adts</b> (with ffmpeg)</dt> 
<dd>Audio Data Transport Stream format.</dd> 
<dt><b>.aiff</b>, <b>.aif</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>AIFF files as used on old Apple Macs, Apple IIc/IIgs and SGI. SoX's AIFF support does not include multiple audio chunks nor the 8SVX musical instrument description format. AIFF files are multimedia archives and can have multiple audio and picture chunks; you may need a separate archiver to work with them. On MacOS X, AIFF has been superseded by CAF.</dd> 
<dt><b>.aiffc</b>, <b>.aifc</b> (also with <b>-t sndfile</b>)</dt> 
<dd>AIFF-C is based on AIFF but also handles compressed audio. It can also handle little-endian uncompressed linear data that is often referred to as <b>sowt</b> encoding. This encoding has become the defacto format produced by modern Macs as well as iTunes on any platform. AIFF-C files produced by other applications typically have the file extension .aif and require looking at its header to detect the true format. <b>sowt</b>, <b>a-law</b> and <b>u-law</b> are the only encodings that SoX can read and write natively; for other compression types like GSM try <b>-t ffmpeg</b>. <p>AIFF-C is defined in DAVIC 1.4 Part 9 Annex B. This format is referred from ARIB STD-B24, which is specified for Japanese data broadcasting. Private chunks are not supported.</p> </dd> 
<dt><b>alsa</b> (optional)</dt> 
<dd>The Advanced Linux Sound Architecture device driver supports both playing and recording audio. ALSA is only used in Linux-based operating systems, though these often support OSS (see below) as well. Examples:  <pre>	sox_ng infile -t alsa
	sox_ng infile -t alsa default
	sox_ng infile -t alsa plughw:0,0
	sox_ng -b 16 -t alsa hw:1 outfile

    </pre> </dd> 
<dt><b>.amb</b></dt> 
<dd>Ambisonic B-Format is a specialization of <b>.wav</b> with between 3 and 16 channels of audio for use with an Ambisonic decoder. See http://www.ambisonia.com/Members/mleese/file-format-for-b-format for details. It is up to you to get the channels together in the right order and at the correct amplitude.</dd> 
<dt><b>.amr-nb</b>, <b>.amr-wb</b> (both optional, also with <b>-t ffmpeg</b>)</dt> 
<dd>Adaptive Multi Rate Narrow and Wide Band are lossy formats for speech used in 3rd generation mobile telephony and defined in 3GPP TS 26.071 and TS 26.171 <p>AMR-NB audio has a fixed sampling rate of 8kHz and AMR-WB of 16kHz and they support encoding to the following bit rates, selected by the <b>-C</b> option:</p> <table> <tr> <td colspan="2" style="text-align: center;"><b>amr-nb</b></td> <td style="text-align: center;"> </td> <td colspan="2" style="text-align: center;"><b>amr-wb</b></td> </tr> <tr> <td style="text-align: center;"><b>-C</b></td> <td>kbit/s</td> <td style="text-align: center;"> </td> <td style="text-align: center;"><b>-C</b></td> <td>kbit/s</td> </tr> <tr> <td style="text-align: center;">0</td> <td style="text-align: right;">4.75</td> <td style="text-align: center;"> </td> <td style="text-align: center;">0</td> <td style="text-align: right;">6.6 </td> </tr> <tr> <td style="text-align: center;">1</td> <td style="text-align: right;">5.15</td> <td style="text-align: center;"> </td> <td style="text-align: center;">1</td> <td style="text-align: right;">8.85</td> </tr> <tr> <td style="text-align: center;">2</td> <td style="text-align: right;">5.9 </td> <td style="text-align: center;"> </td> <td style="text-align: center;">2</td> <td style="text-align: right;">12.65</td> </tr> <tr> <td style="text-align: center;">3</td> <td style="text-align: right;">6.7 </td> <td style="text-align: center;"> </td> <td style="text-align: center;">3</td> <td style="text-align: right;">14.25</td> </tr> <tr> <td style="text-align: center;">4</td> <td style="text-align: right;">7.4 </td> <td style="text-align: center;"> </td> <td style="text-align: center;">4</td> <td style="text-align: right;">15.85</td> </tr> <tr> <td style="text-align: center;">5</td> <td style="text-align: right;">7.95</td> <td style="text-align: center;"> </td> <td style="text-align: center;">5</td> <td style="text-align: right;">18.25</td> </tr> <tr> <td style="text-align: center;">6</td> <td style="text-align: right;">10.2 </td> <td style="text-align: center;"> </td> <td style="text-align: center;">6</td> <td style="text-align: right;">19.85</td> </tr> <tr> <td style="text-align: center;">7</td> <td style="text-align: right;">12.2 </td> <td style="text-align: center;"> </td> <td style="text-align: center;">7</td> <td style="text-align: right;">23.05</td> </tr> <tr> <td style="text-align: center;"> </td> <td style="text-align: right;">    </td> <td style="text-align: center;"> </td> <td style="text-align: center;">8</td> <td style="text-align: right;">23.85</td> </tr> </table> </dd> 
<dt><b>ao</b> (optional)</dt> 
<dd>Xiph.org's Audio Output device driver only works for playing audio. It supports a wide range of devices and sound systems; see its documentation for the full range. For the most part, SoX's use of libao cannot be configured directly; instead, libao configuration files must be used. <p>The filename is used to determine which libao plugin to use and normally, you should specify `default'. If that doesn't give the desired behavior, you can specify the short name for a given plugin (such as <b>pulse</b> for the PulseAudio plugin or <b>null</b> for testing. See http://xiph.org/ao). Examples:</p>  <pre>	sox_ng infile -t ao
	sox_ng infile -t ao default
	sox_ng infile -t ao pulse

    </pre> </dd> 
<dt><b>.ape</b> (with ffmpeg)</dt> 
<dd>Monkey's Audio format.</dd> 
<dt><b>.apm</b> (with ffmpeg)</dt> 
<dd>Ubisoft Rayman 2 APM format.</dd> 
<dt><b>.aptx</b> (with ffmpeg)</dt> 
<dd>Audio Processing Technology for Bluetooth format. <p>SoX can only autodetect this type of file from its filename extension; if it is read from `standard input' (stdin) or from a file whose name does not end in `.aptx', you will need to prefix it with `<b>-t ffmpeg</b>'.</p> </dd> 
<dt><b>.argo_asf</b> (with ffmpeg)</dt> 
<dd>Argonaut Games ASF format.</dd> 
<dt><b>.asf</b> (with ffmpeg)</dt> 
<dd>Advanced / Active Streaming Format.</dd> 
<dt><b>.ast</b> (with ffmpeg)</dt> 
<dd>AST Audio Stream format.</dd> 
<dt><b>.au</b>, <b>.snd</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>Sun Microsystems AU files. There are many types of AU file; DEC has invented its own with a different magic number and byte order. To write a DEC file, use the <b>-L</b> (little-endian) output file option. <p>Some <b>.au</b> files are known to have invalid AU headers; these are probably original Sun μ-law 8000 Hz files and can be dealt with using the <b>.ul</b> format.</p> <p>It is possible to override AU file header information with the <b>-r</b> (sampling rate) and <b>-c</b> (number of channels) options, in which case SoX will issue a warning about the mismatch.</p> </dd> 
<dt><b>.avi</b> (with ffmpeg)</dt> 
<dd>Audio Video Interleaved format.</dd> 
<dt><b>.avr</b> (also with <b>-t ffmpeg</b>)</dt> 
<dd>Audio Visual Research format, used by a number of commercial packages on the Mac.</dd> 
<dt><b>.caf</b> (with sndfile, also with <b>-t ffmpeg</b>)</dt> 
<dd>Apple's Core Audio File format.</dd> 
<dt><b>.cdda</b>, <b>.cdr</b></dt> 
<dd>`Red Book' Compact Disc Digital Audio (raw audio). CDDA has two audio channels formatted as 16-bit big-endian signed integers at a sample rate of 44.1 kHz. The number of stereo samples in each CDDA track is always a multiple of 588.</dd> 
<dt><b>coreaudio</b> (optional)</dt> 
<dd>The MacOS X CoreAudio device driver supports both playing and recording. If a filename is not specific or if the name is &quot;default&quot;, the default audio device is selected. Any other name will be used to select a specific device. The valid names can be seen in the System Preferences-&gt;Sound menu and then under the Output and Input tabs. <p>Examples:</p>  <pre>	sox_ng infile -t coreaudio
	sox_ng infile -t coreaudio default
	sox_ng infile -t coreaudio &quot;Internal Speakers&quot;

    </pre> </dd> 
<dt><b>.cvsd</b>, <b>.cvs</b></dt> 
<dd>Continuously Variable Slope Delta modulation is a headerless format used to compress speech audio for applications such as voice mail with a fixed bit rate of 8kHz. This format is sometimes used with bit-reversed samples; the <b>-X</b> option can be used to set the bit order.</dd> 
<dt><b>.cvu</b></dt> 
<dd>Unfiltered Continuously Variable Slope Delta modulation is an alternative handler for CVSD that is unfiltered but can be used with any sampling rate. As it is a headerless format, you have to specify the sampling rate with <b>-r</b> if it is different from 8kHz.  <pre>	sox_ng infile outfile.cvu rate 28k
	play -r 28k outfile.cvu sinc -3.4k

    </pre> </dd> 
<dt><b>.dat</b></dt> 
<dd>Text Data files contain a textual representation of sample data. There is one line at the beginning that contains the sample rate and one that contains the number of channels. Subsequent lines contain two or more numeric data items: the time since the beginning of the first sample and the sample value for each channel. <p>Values are normalized so the maximum and minimum are 1 and -1. This file format can be used to create data files for external programs such as FFT analyzers or graph routines. SoX can also convert a file in this format back into one of the other formats.</p> <p>Example containing only 2 stereo samples of silence:</p>   <pre>    ; Sample Rate 8012
    ; Channels 2
                0	0	0
    0.00012481278	0	0

    </pre> </dd> 
<dt><b>.dfpwm</b> (with ffmpeg)</dt> 
<dd>DFPWM1a format. <p>SoX can only autodetect this type of file from its filename extension; if it is read from `standard input' (stdin) or from a file whose name does not end in `.dfpwm', you will need to prefix it with `<b>-t ffmpeg</b>'.</p> </dd> 
<dt><b>.dts</b> (with ffmpeg)</dt> 
<dd>Digital Theatre Systems format. <p>SoX can only autodetect this type of file from its filename extension; if it is read from `standard input' (stdin) or from a file whose name does not end in `.dts', you will need to prefix it with `<b>-t ffmpeg</b>'.</p> </dd> 
<dt><b>.dff</b></dt> 
<dd>Direct Stream Digital Interchange File Format (DSDIFF) is a format defined by Philips for storing 1-bit DSD data, used in SACD mastering and occasionally for online distribution.</dd> 
<dt><b>.dsf</b>, <b>.wsd</b></dt> 
<dd>DSD Stream File is a format defined by Sony for storing 1-bit DSD data, commonly used for online distribution of audiophile recordings.</dd> 
<dt><b>.dvms</b>, <b>.vms</b></dt> 
<dd>The Digital Voice Messaging System format is used in Germany to compress speech audio for voice mail. It is a self-describing variant of <b>cvsd</b>.</dd> 
<dt><b>.eac3</b> (with ffmpeg)</dt> 
<dd>Enhanced AC-3 Audio.</dd> 
<dt><b>.f4v</b> (with ffmpeg)</dt> 
<dd>Another name for <b>.mov</b>.</dd> 
<dt><b>.fap</b> (with sndfile)</dt> 
<dd>See <b>.paf</b>.</dd> 
<dt><b>ffmpeg</b> (optional)</dt> 
<dd>This is a pseudo-type that uses the external program <b>ffmpeg</b> if it is installed. It can only read files, not write them, and will extract the sound track from many video file formats. <b>ffmpeg</b> deduces the actual file type from the file's contents with a far more advanced algorithm than that used by SoX, which only recognizes up to two fixed byte sequences at fixed offsets.</dd> 
<dt><b>.flac</b> (optional; also with <b>-t sndfile</b> or <b>-t ffmpeg</b><b>)</b></dt> 
<dd>Xiph.org's Free Lossless Audio Codec compressed audio. FLAC is an open, patent-free codec designed for compressing music. It is similar to MP3 and Ogg Vorbis but lossless, so the audio is compressed without any loss in quality. <p>SoX can read native FLAC files (.flac) but can only read Ogg FLAC files (<b>.oga</b>) if <b>ffmpeg</b> is installed.</p> <p>See <b>.ogg</b> below for information relating to support for Ogg Vorbis files.</p> <p>SoX can write native FLAC files according to a given or default compression level. 8 is the default compression level and gives the best (but slowest) compression; 0 gives the least (but fastest) compression. The compression level is selected using the <b>-C</b> option (see <b>sox_ng</b>(1)) with a whole number from 0 to 8.</p> </dd> 
<dt><b>.flv</b> (with ffmpeg)</dt> 
<dd>Macromedia Flash Video format.</dd> 
<dt><b>.fssd</b></dt> 
<dd>Flexible Sound Studio Data format, a raw format that defaults to <b>.u8</b> at 8kHz.</dd> 
<dt><b>.gsrt</b></dt> 
<dd>Grandstream ring-tone files. Whilst this file format can contain A-Law, μ-law, GSM, G.722, G.723, G.726, G.728, or iLBC encoded audio, SoX supports reading and writing only A-Law and μ-law. E.g.  <pre>   sox_ng music.wav -t gsrt ring.bin
   play ring.bin

    </pre> </dd> 
<dt><b>.gsm</b> (optional; also with <b>-t sndfile</b> or <b>-t ffmpeg</b>))</dt> 
<dd>GSM 06.10 Lossy Speech Compression. A lossy format for compressing speech which is used in the Global Standard for Mobile telecommunications (GSM). It's good for its purpose, shrinking audio data size, but it will introduce lots of noise when an audio signal is encoded and decoded multiple times. This format is used by some voice mail applications and is rather CPU intensive.</dd> 
<dt><b>.gxf</b> (with ffmpeg)</dt> 
<dd>General eXchange Format.</dd> 
<dt><b>.hcom</b> (also with <b>-t ffmpeg</b>)</dt> 
<dd>Macintosh HCOM files. These are Mac FSSD files with Huffman compression.</dd> 
<dt><b>.htk</b> (also with <b>-t sndfile</b>)</dt> 
<dd>Single channel 16-bit PCM format used by HTK, a toolkit for building Hidden Markov Model speech processing tools.</dd> 
<dt><b>.ircam</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>Another name for <b>.sf</b>.</dd> 
<dt><b>.ima</b> (also with <b>-t sndfile</b>)</dt> 
<dd>A headerless file of IMA ADPCM audio data. IMA ADPCM claims 16-bit precision packed into only 4 bits, but in fact sounds no better than <b>.vox</b>.</dd> 
<dt><b>.ism</b> (with ffmpeg)</dt> 
<dd>ISM streaming video format.</dd> 
<dt><b>.kvag</b> (with ffmpeg)</dt> 
<dd>Simon &amp; Schuster Interactive VAG format.</dd> 
<dt><b>.lpc</b>, <b>.lpc10</b></dt> 
<dd>LPC-10 is a compression scheme for speech developed by the United States Department of Defense. See https://github.com/jafingerhut/lpc10 for details. There is no associated file format, so SoX's implementation is headerless.</dd> 
<dt><b>.m4a</b> (with ffmpeg)</dt> 
<dd>MPEG-4 Audio format.</dd> 
<dt><b>.m4b</b> (with ffmpeg)</dt> 
<dd>Another name for <b>.mov</b>.</dd> 
<dt><b>.m4v</b>, <b>.mp4</b> (with ffmpeg)</dt> 
<dd>MPEG-4 Video format.</dd> 
<dt><b>.mat</b>, <b>.mat4</b>, <b>.mat5</b> (with sndfile)</dt> 
<dd>Matlab 4.2/5.0 (respectively GNU Octave 2.0/2.1) format. <b>.mat</b> is the same as <b>.mat4</b>.</dd> 
<dt><b>.m3u</b></dt> 
<dd>A playlist format, containing a list of audio files. SoX can read but not write this file format. See [1] for details of this format.</dd> 
<dt><b>.maud</b></dt> 
<dd>An IFF-conforming audio file type registered by MS MacroSystem Computer GmbH and published along with the `Toccata' sound card on the Amiga allows 8bit linear, 16bit linear, A-Law and μ-law in mono and stereo.</dd> 
<dt><b>.mj2</b> (with ffmpeg)</dt> 
<dd>Another name for <b>.mov</b>.</dd> 
<dt><b>.mkv</b>, <b>.webm</b> (with ffmpeg)</dt> 
<dd>Matroska video format.</dd> 
<dt><b>.mlp</b> (with ffmpeg)</dt> 
<dd>Meridian Lossless Packing format.</dd> 
<dt><b>.mov</b> (with ffmpeg)</dt> 
<dd>MPEG-1 Systems / MPEG program stream format.</dd> 
<dt><b>.mp1</b>, <b>.m1a</b>, <b>.mp2</b> (optional, also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>MP1, MP2 and MP3 compressed audio (MPEG 1 Layers 1, 2 and 3) are part of the MPEG standards for audio and video compression whose patents have expired. They are lossy compression formats that achieve good compression rates with little quality loss. <p><b>libmad</b>, which SoX uses to decode MPEG files, does not work on files with a bit-rate higher than 192K but you can read those with <b>-t sndfile</b> or <b>-t ffmpeg</b>.</p> <p>SoX uses <b>twolame</b> to write MP2 files, and the target bit rate is set using the <b>-C</b> option in kbps: 32, 48, 56, 64, 80, 96, 112, 128, 160 or 192 for a constant bit rate (CBR) for mono files and double those for stereo ones. Variable bit rate encoding (VBR) is selected by values from −50 to 50 (of which only −10 to 10 are said to be useful); if you really want VBR at qualities 32 or 48, use something like 32.01 or 48.01.</p> <p>Unfortunately, <b>twolame</b> outputs 0.005 seconds of quiet garbage at the start and truncates the end by 0.002 seconds.</p> <p>SoX cannot only read MP1 files, not write them.</p> </dd> 
<dt><b>.mp3</b> (optional, also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>SoX uses <b>libmad</b> to decode MP3 files; to decode using <b>libmpg123</b>, which generally gives better quality results and is better at decoding damaged or corrupt files, use <b>-t sndfile</b>, while -t ffmpeg uses yet another MPEG decoder, `mpglib'. <p>SoX decodes MP2 and MP3 files with a precision of 28 bits but by default it declares a precision of 16 bits so that decoding MP3s to WAVs gives the CD quality that most people expect. You can specify a higher precision for the output file to keep this extra information.</p> <p>SoX uses <b>liblame</b> when writing MP3 files, and can use up to 25 bits of precision.</p> <p>At present, SoX's use of <b>liblame</b> adds 0.01 seconds of quiet garbage at the start and at the end; encoding with <b>-t sndfile</b> gets the length right and no garbage.</p> <p>MP3 compression parameters can be selected using SoX's <b>-C</b> option as follows:</p> <p>The primary parameter to the LAME MP3 encoder is the bit rate. If the value of the <b>-C</b> value is a positive integer, it's taken as the bitrate in kbps (e.g. if you specify 128, it uses 128 kbps).</p> <p>The second most important parameter is &quot;quality&quot; which allows balancing encoding speed vs. quality. In LAME, 0 specifies highest quality but is very slow, while 9 selects poor quality, but is fast. (5 is the default and 2 is recommended as a good trade-off for high quality encodes.)</p> <p>Because the <b>-C</b> value is a float, the fractional part is used to select quality. 128.2 selects 128 kbps encoding with a quality of 2. There is one problem with this approach. We need 128 to specify 128 kbps encoding with default quality, so 0 means use default. Instead of 0 you have to use .01 (or .99) to specify the highest or lowest quality (128.01 or 128.99).</p> <p>LAME uses bitrate to specify a constant bitrate but higher quality can be achieved using Variable Bit Rate (VBR). VBR quality (really size) is selected using a number from 0 to 9. Use a value of 0 for high quality, larger files and 9 for smaller files of lower quality. 4 is the default.</p> <p>In order to squeeze the selection of VBR into the the <b>-C</b> value we use negative numbers to select VBR. -4.2 would select default VBR encoding (size) with high quality (speed). One special case is 0, which is a valid VBR encoding parameter but not a valid bitrate. Compression value of 0 is always treated as a high quality VBR, as a result both -0.2 and 0.2 are treated as highest quality VBR (size) and high quality (speed).</p> <p>See <b>Ogg Vorbis</b> and <b>opus</b> for similar formats that achieve higher signal quality with less bandwidth.</p> </dd> 
<dt><b>.mp4</b> (with ffmpeg)</dt> 
<dd>MPEG-4 video format.</dd> 
<dt><b>.mpeg</b>, <b>.mpg</b> (with ffmpeg)</dt> 
<dd>MPEG-1 Systems / MPEG program stream format.</dd> 
<dt><b>.mpegts</b> (with ffmpeg)</dt> 
<dd>MPEG-TS (MPEG-2 Transport Stream) format.</dd> 
<dt><b>.mxf</b>, <b>.mxf_opatom</b> (with ffmpeg)</dt> 
<dd>Material eXchange Format Operational Pattern OP1A &quot;OP-Atom&quot; format (SMPTE 390M).</dd> 
<dt><b>.nist</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>See <b>.sph</b>.</dd> 
<dt><b>.nsp</b> (also with <b>-t ffmpeg</b>)</dt> 
<dd>SoX can read Computerized Speech Lab NSP files that may contain both audio and bioelectric data. Typically, the first channel is sound pressure (audio) and additional channels are data such as laryngeal kinematic or aerodynamic (air pressure or air flow). <p>The NSP file format was also used for the Phonetic Database (PDB) from Speech Technology Research who had a free NSP Player, SpeakNSP. CSL NSP file reading and writing is supported by the WaveSurfer package.</p> </dd> 
<dt><b>.nut</b> (with ffmpeg)</dt> 
<dd>NUT is a low overhead generic container format that stores audio, video, subtitle and user-defined streams in a simple yet efficient way.</dd> 
<dt><b>.oga</b> (with ffmpeg)</dt> 
<dd>Various Xiph.org audio formats in an Ogg container.</dd> 
<dt><b>.ogg</b>, <b>.vorbis</b> (optional, also with <b>-t sndfile</b> or <b>-t ffmpeg</b>))</dt> 
<dd>Xiph.org's Ogg Vorbis compressed audio; an open, patent-free codec designed for music and streaming audio. It is a lossy compression format (similar to MP3 and AAC) that achieves good compression rates with a minimal amount of quality loss. <p>SoX can decode all types of Ogg Vorbis files and can encode at different compression levels/qualities given as a number from -1 (highest compression/lowest quality) to 10 (lowest compression, highest quality). By default the encoding quality level is 3 (which gives an encoded rate of approx. 112kbps) but this can be changed using the <b>-C</b> option with a number from -1 to 10; fractional numbers (e.g. 3.6) are also allowed. Decoding is somewhat CPU intensive and encoding is very CPU intensive.</p> <p>See <b>.mp3</b> for a similar format.</p> </dd> 
<dt><b>.opus</b> (optional)</dt> 
<dd>Xiph.org's Opus compressed audio is an open, lossy, low-latency codec offering a wide range of compression rates and uses the Ogg container. <p>SoX can only read Opus files, not write them.</p> </dd> 
<dt><b>oss</b> (optional)</dt> 
<dd>The Open Sound System /dev/dsp device driver supports both playing and recording audio. OSS support is available in Unix-like operating systems, sometimes together with alternative sound systems (such as ALSA). Examples:  <pre>	sox_ng infile -t oss
	sox_ng infile -t oss /dev/dsp
	sox_ng -b 16 -t oss /dev/dsp outfile

    </pre> </dd> 
<dt><b>.paf</b>, <b>.fap</b> (with sndfile, also with <b>-t ffmpeg</b><b>)</b></dt> 
<dd>Ensoniq PARIS file format (big and little-endian respectively).</dd> 
<dt><b>.pls</b></dt> 
<dd>A <i>playlist</i> format containing a list of audio files. SoX can read, but not write this file format. See [2] for details of this format. <p>Note: SoX support for SHOUTcast PLS relies on <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) and is only partially supported: it's necessary to specify the audio type manually, e.g.</p>  <pre>	play -t mp3 &quot;http://a.server/pls?rn=265&amp;file=filename.pls&quot;

    </pre> and SoX does not know about alternative servers - hit Ctrl-C twice in quick succession to quit.</dd> 
<dt><b>.prc</b></dt> 
<dd>Psion Record are used in Psion EPOC PDAs (Series 5, Revo and similar) for System alarms and recordings made by the built-in Record application. When writing, SoX defaults to A-law, which is recommended; if you must use ADPCM, use the <b>-e ima-adpcm</b> switch. The sound quality is poor because Psion Record seems to insist on frames of 800 samples or fewer, so that the ADPCM CODEC has to be reset at every 800 frames, which causes the sound to glitch every tenth of a second.</dd> 
<dt><b>pulseaudio</b> (optional)</dt> 
<dd>PulseAudio is a cross-platform networked sound server. The PulseAudio driver supports both playing and recording of audio. If a file name is specified with this driver, it is ignored. Examples:</dd> 
<dt><b>.pvf</b> (with sndfile)</dt> 
<dd>Portable Voice Format.</dd> 
<dt><b>.ra</b> (with ffmpeg)</dt> 
<dd>RealAudio format.</dd> 
<dt><b>raw</b></dt> 
<dd>Headerless audio data. See the first entry in this list for details.</dd> 
<dt><b>.rm</b> (with ffmpeg)</dt> 
<dd>RealMedia format.</dd> 
<dt><b>.rso</b> (with ffmpeg)</dt> 
<dd>Lego Mindstorms RSO format. <p>SoX can only autodetect this type of file from its filename extension; if it is read from `standard input' (stdin) or from a file whose name does not end in `.rso', you will need to prefix it with `-t ffmpeg'.</p> </dd> 
<dt><b>.sbc</b> (with ffmpeg)</dt> 
<dd>Bluetooth SIG low-complexity subband audio format. <p>SoX can only autodetect this type of file from its filename extension; if it is read from `standard input' (stdin) or from a file whose name does not end in `.sbc', you will need to prefix it with `-t ffmpeg'.</p> </dd> 
<dt><b>.sd2</b> (with sndfile)</dt> 
<dd>Sound Designer 2 format.</dd> 
<dt><b>.sds</b> (with sndfile, also with <b>-t ffmpeg</b>)</dt> 
<dd>MIDI Sample Dump Standard.</dd> 
<dt><b>.sf</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>IRCAM SDIF (Institut de Recherche et Coordination Acoustique/Musique Sound Description Interchange Format) is used by academic music software such as the CSound package and the MixView sound sample editor.</dd> 
<dt><b>.sln</b> (also with <b>-t ffmpeg</b>)</dt> 
<dd>Asterisk PBX `signed linear' 8khz, 16-bit signed integer, little-endian raw format.</dd> 
<dt><b>.smjpeg</b> (with ffmpeg)</dt> 
<dd>Loki SDL MJPEG.</dd> 
<dt><b>.smp</b></dt> 
<dd>SMP files are for use with the PC-DOS package SampleVision by Turtle Beach Softworks, which communicates with several MIDI samplers. All sample rates are supported by the package although not all are supported by the samplers themselves. Loop points are currently ignored.</dd> 
<dt><b>.snd</b></dt> 
<dd>Several file formats use the <b>.snd</b> extension. <p>The main one was by NeXT, essentially the same as Sun Microsystems' <b>.au</b> format. See <b>.au</b></p> <p>Apple made another <b>.snd</b> format in which the first two bytes are a 16-bit integer representing the numbers 1 or 2 but which can often be read as a raw format.</p> <p>Akai had an audio file format for its MPC range of samplers of which the first byte contains the number 1 and the second the number 4. See <b>.mpc2k</b></p> <p>There are also Sounder and SoundTool files from MS-DOS/Windows in the early '90s. See <b>.sndr</b> and <b>.sndt</b>.</p> <p>Lastly, the HOM-BOT Robot Vacuum Cleaner and the V.Flash Home Entertainment System use <b>.snd</b> audio files which are raw single-channel 16-bit 16kHz PCM and the Unity Game Engine uses a compressed format called <b>.snd</b>.</p> </dd> 
<dt><b>sndfile</b> (optional)</dt> 
<dd>This is a pseudo-type that forces libsndfile to be used. For writing files, the actual file type is taken from the output file name; for reading them, it is deduced from the file.</dd> 
<dt><b>sndio</b> (optional)</dt> 
<dd>The OpenBSD audio device driver supports both playing and recording audio.</dd> 
<dt><b>.sndr</b></dt> 
<dd>Sounder files are an MS-DOS/Windows format from the early '90s that usually have the extension `.snd'.</dd> 
<dt><b>.sndt</b></dt> 
<dd>SoundTool files are another MS-DOS/Windows format from the early '90s that usually have the extension `.snd'.</dd> 
<dt><b>.sou</b></dt> 
<dd>An alias for the <b>.u8</b> raw format.</dd> 
<dt><b>.sox</b> (also with <b>-t ffmpeg</b>)</dt> 
<dd>SoX's native uncompressed PCM format is intended for storing or piping audio at intermediate processing points between SoX invocations. It has much in common with WAV, AIFF and AU uncompressed PCM formats but has the following specific characteristics: the PCM samples are stored as 32 bit signed integers, the samples are stored (by default) as `native endian' and the number of samples in the file is recorded as a 64-bit integer. Comments are also supported. <p>See the section `<b>Special Filenames</b>' in <b>sox_ng</b>(1) for examples of using the <b>.sox</b> format with pipes.</p> </dd> 
<dt><b>.spdif</b> (with ffmpeg)</dt> 
<dd>IEC 61937 S/PDIF format. <p>SoX can only autodetect this type of file from its filename extension; if it is read from `standard input' (stdin) or from a file whose name does not end in `.spdif', you will need to prefix it with `-t ffmpeg'.</p> </dd> 
<dt><b>.sph</b>, <b>.nist</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>SPHERE (SPeech HEader REsources) is a file format defined by NIST (National Institute of Standards and Technology) and is used with speech audio. SoX can read these files when they contain μ-law and PCM data. It will ignore header information that says the data is compressed using <i>shorten</i> compression and will treat the data as either μ-law or PCM. SoX and the command line <i>shorten</i> program can be run together using pipes to encompasses the data and then pass the result to SoX for processing.</dd> 
<dt><b>.spx</b>, <b>.speex</b> (with ffmpeg)</dt> 
<dd>Ogg Speex format is for high compression of speech that, in VBR mode, achieves higher quality than AMR or GSM, but is now considered superseded by their more recent Opus codec.</dd> 
<dt><b>sunau</b> (optional)</dt> 
<dd>The Sun /dev/audio device driver supports both playing and recording audio. For example:  <pre>	sox_ng infile -t sunau /dev/audio

    </pre> or  <pre>	sox_ng infile -t sunau -e mu-law -c 1 /dev/audio

    </pre> for older Sun equipment.  </dd> 
<dt><b>.svcd</b> (with ffmpeg)</dt> 
<dd>Another name for <b>.mov</b>.</dd> 
<dt><b>.tta</b> (with ffmpeg)</dt> 
<dd>True Audio format.</dd> 
<dt><b>.vag</b> (with ffmpeg)</dt> 
<dd>Sony PS2 VAG format.</dd> 
<dt><b>.txw</b></dt> 
<dd>TXW is a file format from the Yamaha TX-16W sampling keyboard which wrote samples onto IBM/PC-format 3.5&quot; floppies at sample rates of 16kHz, 33kHz and 50kHz, all exact divisors of 100kHz. <p>SoX handles reading of files which do not have the sample rate field set to one of the expected rates by looking at some other bytes in the attack/loop length fields and defaulting to 33kHz if the sample rate is still unknown.</p> </dd> 
<dt><b>.vcd</b> (with ffmpeg)</dt> 
<dd>Another name for <b>.mov</b>.</dd> 
<dt><b>.vms</b></dt> 
<dd>See <b>.dvms</b>.</dd> 
<dt><b>.vob</b> (with ffmpeg)</dt> 
<dd>Another name for <b>.mov</b>.</dd> 
<dt><b>.voc</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>Sound Blaster VOC files are multi-part and contain silence parts, looping and different sample rates for different chunks. On input, the silence parts are filled out, loops are rejected, and sample data with a new sample rate is rejected. Silence with a different sample rate is generated appropriately. On output, silence is not detected, nor are impossible sample rates. SoX reads but cannot write VOC files with multiple blocks and files containing μ-law, A-law and 2/3/4-bit ADPCM samples.</dd> 
<dt><b>.vorbis</b></dt> 
<dd>See <b>.ogg</b>.</dd> 
<dt><b>.vox</b></dt> 
<dd>Headerless files of Dialogic/OKI ADPCM audio data commonly come with the extension .vox. This ADPCM data has 12-bit precision packed into only 4-bits. <p>Note: some early Dialogic hardware does not always reset the ADPCM encoder at the start of each vox file. This can result in clipping and/or DC offset problems when it comes to decoding the audio. While little can be done about the clipping, a DC offset can be removed by passing the decoded audio through a high-pass filter, e.g.:</p>  <pre>	sox_ng input.vox output.wav highpass 10

    </pre> </dd> 
<dt><b>.w64</b> (with sndfile, also with <b>-t ffmpeg</b>)</dt> 
<dd>Sonic Foundry's 64-bit RIFF/WAV format. <p>SoX can only autodetect this type of file from its filename extension; if it is read from `standard input' (stdin) or from a file whose name does not end in `.w64', you will need to prefix it with `-t w64'.</p> </dd> 
<dt><b>.wav</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>Microsoft .WAV RIFF files are the native audio file format of Windows and widely used for uncompressed audio. <p>Normally <b>.wav</b> files have all formatting information in their headers, so format options do not usually need to be specified for input files. If any are, they override the file header and you will be warned to this effect. Output format options will cause a format conversion and the <b>.wav</b> is written appropriately.</p> <p>SoX can read and write linear PCM, floating point, μ-law, A-law, MS ADPCM and IMA (or DVI) ADPCM-encoded samples. WAV files can also contain audio encoded in other ways not currently supported with SoX (e.g. MP3); in some cases such a file can still be read by SoX by overriding the file type, e.g.</p>  <pre>   play -t mp3 mp3-encoded.wav

    </pre> <p>Natively, SoX can only read WAV files with a bit-depth of 8, 16, 24 or 32; files with other bit-depths can be read by preceding them with -t sndfile.</p> <p>Big endian versions of RIFF files, called RIFX, are also supported. To write a RIFX file, use the <b>-B</b> output file option.</p> <p>See also <b>.wavpcm</b>.</p> </dd> 
<dt><b>waveaudio</b> (optional)</dt> 
<dd>The MS-Windows native audio device driver. Examples:  <pre>	sox_ng infile -t waveaudio
	sox_ng infile -t waveaudio default
	sox_ng infile -t waveaudio 1
	sox_ng infile -t waveaudio &quot;High Definition Audio Device&quot;

    </pre> If the device name is omitted, <b>-1</b>, or <b>default</b>, you get the `Microsoft Wave Mapper' device. Wave Mapper means `use the system default audio devices' and you can control what `default' means via the OS Control Panel. <p>If the given device name is some other number, you get that audio device by its index, so recording with device name <b>0</b> would get the first input device (perhaps the microphone), <b>1</b> would get the second (perhaps line in), etc. Playback using device name <b>0</b> will get the first output device (usually the only audio device).</p> <p>If the given device name is something other than a number, SoX tries to match it (to a maximum of 31 characters) against the names of the available devices.</p>  </dd> 
<dt><b>.wavpcm</b></dt> 
<dd>A non-standard but widely used variant of <b>.wav</b>. Some applications cannot read a standard WAV file header for PCM-encoded data with a sample size greater than 16 bits or with more than two channels but can read a non-standard WAV header. It is likely that such applications will eventually be updated to support the standard header but, in the mean time, this SoX format can be used to create files with the non-standard header that should work with these applications. SoX will automatically detect and read WAV files with a non-standard header. <p>The most common use of this file type is likely to be along the following lines:</p>  <pre>	sox_ng infile.any -t wavpcm -e signed-integer outfile.wav

    </pre> </dd> 
<dt><b>.webm</b> (with ffmpeg)</dt> 
<dd>See <b>.mkv</b>.</dd> 
<dt><b>.wma</b> (with ffmpeg)</dt> 
<dd>Windows Media Audio format.</dd> 
<dt><b>.wsaud</b> (with ffmpeg)</dt> 
<dd>Westwood Studios audio format.</dd> 
<dt><b>.wsd</b></dt> 
<dd>Wideband Single-bit Data is the same as <b>.dsf</b> but with a different header.</dd> 
<dt><b>.wtv</b> (with ffmpeg)</dt> 
<dd>Windows Television format.</dd> 
<dt><b>.wv</b> (also with <b>-t sndfile</b> or <b>-t ffmpeg</b>)</dt> 
<dd>WavPack lossless audio compression. Note that, when converting <b>.wav</b> to this format and back again, the RIFF header is not necessarily preserved losslessly, though the audio is.</dd> 
<dt><b>.wve</b> (also with <b>-t sndfile</b>)</dt> 
<dd>Psion 8-bit A-law is used on Psion SIBO PDAs (Series 3 and similar).</dd> 
<dt><b>.xa</b> (also with <b>-t ffmpeg</b>)</dt> 
<dd>Maxis XA files are 16-bit ADPCM audio files used by Maxis games. Writing <b>.xa</b> files is currently not supported, although adding write support should not be very difficult.</dd> 
<dt><b>.xi</b> (with sndfile)</dt> 
<dd>Fasttracker 2 Extended Instrument format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sox_ng</b>(1), <b>soxi_ng</b>(1).</p>
<p>The SoX web site at https://codeberg.org/sox_ng</p> <h3>References</h3>
<dl> 
<dt>[1]</dt> 
<dd>Wikipedia, <i>M3U</i>, http://en.wikipedia.org/wiki/M3U</dd> 
<dt>[2]</dt> 
<dd>Wikipedia, <i>PLS</i>, http://en.wikipedia.org/wiki/PLS_(file_format)</dd>
</dl> <h2>AUTHORS</h2>
<p>Lance Norskog, Chris Bagwell and many other authors and contributors listed in the README file that is distributed with the source code.</p>
