---

title: "cspctl(1)"
name: "cspctl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cspctl/"
description: "cspctl – Sound Blaster 16 ASP/CSP control program"
---

<p>cspctl – Sound Blaster 16 ASP/CSP control program</p>
 <h2>SYNOPSIS</h2>
<pre><code>cspctl command [-options] &lt;filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>cspctl</b> is a simple CSP microcode loader for Creative Sound Blaster 16ASP and some Sound Blaster AWE32 sound cards with Creative Signal Processor (CSP) chip (CT1748A) installed. <b>cspctl</b> can also be used as a post-install function to <i>snd-sb16-csp</i> module to load default codec at module installation. If CSP chip is successfully detected and initialized, it will be installed as a hardware dependent device <i>hwC0D2</i> into /dev/snd directory. Currently, following codecs can be loaded to CSP device:</p>
<dl> 
 
<dd> <pre><b>wfm0001a.csp</b>	QSound decoder
<b>wfm0006a.csp</b>	A-law codec
<b>wfm0007a.csp</b>	u-law codec
<b>wfm0011a.csp</b>	IMA ADPCM codec (distorted output for IMA test files)
<b>wfm0200a.csp</b>	Creative ADPCM codec (sounds like Intel/DVI IMA ADPCM compatible)
<b>wfm0202a.csp</b>	Fast Speech 8 codec
<b>wfm0203a.csp</b>	Fast Speech 10 codec</pre> </dd>
</dl>
<p>These codecs are not yet supported by ALSA:</p>
<dl> 
 
<dd><b>wfm0201a.csp</b>	Text2Speech decoder</dd>
</dl>
<p>Qsound microcode file has <b>four functions,</b> each function is a decoder for different sample rate. Rates for QSound functions #1, #2, #3 and #4 are 44100, 22050, 11025 and 8000Hz respectively. IMA ADPCM and FastSpeech codecs are formed of <b>two functions,</b> the first one is for capture and the second one is for playback. A-law and u-law codecs have only <b>one function.</b> To load for example function #2 from QSound microcode file (decoder for 22050Hz), run as follows:</p>
<dl> 
 
<dd>% cspctl load -f 2 -d QSound wfm0001a.csp</dd>
</dl>
<p>After successful loading, /proc/asound/SB16/cspD2 will show:</p>
<dl> 
 
<dd> <pre>Creative Signal Processor [v1.0]
State: -x--L
Codec: QSound [func #2]
Sample rates: 22050Hz
QSound decoder disabled</pre> </dd>
</dl>
<p>With QSound decoder microcode loaded, all simple PCM file formats can be played with QSound 180 degree positioning applied. QSound element is dynamically added into mixer structure as <i>3DEffect1-space</i> element. It will only show if support for CSP has been compiled into ALSA drivers, CSP chip has been found, and QSound codec is loaded into CSP. When enabled, QSound position can be dynamically changed by mixer slider, and proc interface should follow the state of CSP chip and its current QSound position:</p>
<dl> 
 
<dd> <pre>Creative Signal Processor [v1.0]
State: Qx-RL
Codec: QSound [func #2]
Sample rates: 22050Hz
QSound decoder enabled
Processing 16bit mono PCM samples
Qsound position: left = 0x9, right = 0x9</pre> </dd>
</dl>
<p>Driver supports autoloading of u-Law, A-Law and Ima-ADPCM hardware codecs. Autoloading is active only when there is no microcode loaded to CSP, and there is no need to preload appropriate *.csp files. To unload manually loaded microcode, you should run</p>
<dl> 
 
<dd>% cspctl unload</dd>
</dl>
<p>If hardware codec microcode has been manually loaded, then CSP will support only loaded PCM format and autoloading will be disabled. In such case, proc interface will show loaded codec properties:</p>
<dl> 
 
<dd> <pre>Creative Signal Processor [v1.0]
State: -x--L
Codec: IMA-ADPCM [func #2]
Sample rates: All
PCM format ID: 0x400000 (16bit/-) [mono/stereo] [playback/-]</pre> </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>load</b></dt> 
<dd>Load microcode from filename to CSP.</dd> 
<dt><b>unload</b></dt> 
<dd>Unload microcode from CSP.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a short help.</dd> 
<dt><b>-c card</b></dt> 
<dd>Select a card number. Option defaults to 0.</dd> 
<dt><b>-f function</b></dt> 
<dd>Select a function from microcode file. Option defaults to 1.</dd> 
<dt><b>-d description</b></dt> 
<dd>Optional microcode description string.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Uros Bizjak &lt;uros@kss-loka.si&gt;.</p>
