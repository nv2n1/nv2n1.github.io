---
title: "calf(7)"
name: "calf"
section: "7"
letter: "c"
url: "/docs/linux/man/7-calf/"
description: "Calf_Studio_Gear – audio plugin library"
---

<p>Calf_Studio_Gear – audio plugin library</p> <h2>SYNOPSIS</h2>
<pre><code>calfjackhost plugin ! [ plugin ! ] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The Calf project aims at providing a set of high quality open source audio plugins for musicians which can be used as LV2 plug-ins or standalone.</p>
<dl> 
<dt><b> Currently available plugins:</b></dt> 
 
<dt><b> * Instruments and Tone Generators:</b></dt> 
<dd>Organ, Monosynth, Fluidsynth, Wavetable</dd> 
<dt><b> * Modulation Effects:</b></dt> 
<dd>Multi Chorus, Phaser, Flanger, Rotary Speaker, Pulsator, Ring Modulator</dd> 
<dt><b> * Delay Effects:</b></dt> 
<dd>Reverb, Vintage Delay, Compensation Delay Line, Reverse Delay (experimental)</dd> 
<dt><b> * Dynamic Processors:</b></dt> 
<dd>Compressor, Sidechain Compressor, Multiband Compressor, Deesser, Gate, Sidechain Gate, Multiband Gate, Limiter, Multiband Limiter, Sidechain Limiter, Transient Designer</dd> 
<dt><b> * Filters and Equalizers:</b></dt> 
<dd>Filter, Filterclavier, Envelope Filter, Emphasis, Vocoder, Equalizer 5 Band, Equalizer 8 Band, Equalizer 12 Band, Equalizer 30 Band</dd> 
<dt><b> * Distortion and Enhancement:</b></dt> 
<dd>Saturator, Exciter, Bass Enhancer, Tape Simulator, Vinyl, Crusher</dd> 
<dt><b> * Tools:</b></dt> 
<dd>Mono Input, Stereo Tools, Bass Stereo Enhancer, Multi Spread, X-Over 2 Band, X-Over 3 Band, X-Over 4 Band</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b> How to use Calf plugins:</b></dt> 
 
<dt><b> * LV2 plugins</b></dt> 
<dd>Calf is installed as calf.lv2 library in your LV2 directory (typically /usr/lib/lv2). It means that typical LV2 hosts should be able to find Calf's plugins.  </dd> 
<dt><b> * JACK client application</b></dt> 
<dd>You can also use Calf plugins as one or more separate applications, connecting to other applications using JACK Audio Connection Kit (version 0.103 or newer is required). To run the client, type: <p> <br/> calfjackhost monosynth !</p> <p>(! means &quot;connect&quot;, last &quot;!&quot; means &quot;connect to output&quot;)</p> <p>Other examples:</p> <p> <br/> calfjackhost monosynth ! vintagedelay ! flanger !</p> <p>(runs monosynth into vintagedelay and vintagedelay into flanger, then to output)</p> <p> <br/> calfjackhost ! reverb !</p> <p>(takes signal from system:capture_1 and _2, puts it through reverb, and then sends to system:playback_1 and _2)</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-calfjackhost/">calfjackhost</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Krzysztof Foltman, Markus Schmidt, Christian Holschuh, Thor Harald Johansen, Damien Zammit, Tom Szilagyi, Hans Baier and others</p>
<p>Website: http://calf.sourceforge.net/</p>
