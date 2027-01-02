---
title: "adinrec(1)"
name: "adinrec"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adinrec/"
description: "adinrec – record audio device and save one utterance to a file"
---

<p><br/> adinrec</p> <h2>NAME</h2><p> adinrec <br/> - record audio device and save one utterance to a file</p> <h2>SYNOPSIS</h2>
<pre><code>adinrec [options...] {filename}</code></pre><h2>DESCRIPTION</h2>
<p><b>adinrec</b> opens an audio stream, detects an utterance input and store it to a specified file. The utterance detection is done by level and zero-cross thresholds. Default input device is microphone, but other audio input source, including Julius A/D-in plugin, can be used by using &quot;<b>-input</b>&quot; option.</p>
<p>The audio format is 16 bit, 1 channel, in Microsoft WAV format. If the given filename already exists, it will be overridden.</p>
<p>If filename is &quot;-&quot; , the captured data will be streamed into standard out, with no header (raw format).</p> <h2>OPTIONS</h2>
<p><b>adinrec</b> uses JuliusLib and adopts Julius options. Below is a list of valid options.</p> <h3>adinrec specific options</h3>
<p><b> -freq </b> <i>Hz</i></p>
<p>Set sampling rate in Hz. (default: 16,000)</p>
<p><b> -raw </b></p>
<p>Output in raw file format.</p> <h3>JuliusLib options</h3>
<p><b> -input </b> {mic|rawfile|adinnet|stdin|netaudio|esd|alsa|oss}</p>
<p>Choose speech input source. Specify 'file' or 'rawfile' for waveform file. On file input, users will be prompted to enter the file name from stdin.</p><p>´mic' is to get audio input from a default live microphone device, and 'adinnet' means receiving waveform data via tcpip network from an adinnet client. 'netaudio' is from DatLink/NetAudio input, and 'stdin' means data input from standard input.</p>
<p>At Linux, you can choose API at run time by specifying alsa, oss and esd.</p> <p><b> -chunk_size </b> <i>samples</i></p>
<p>Audio fragment size in number of samples. (default: 1000)</p>
<p><b> -lv </b> <i>thres</i></p>
<p>Level threshold for speech input detection. Values should be in range from 0 to 32767. (default: 2000)</p>
<p><b> -zc </b> <i>thres</i></p>
<p>Zero crossing threshold per second. Only input that goes over the level threshold (<b>-lv</b>) will be counted. (default: 60)</p>
<p><b> -headmargin </b> <i>msec</i></p>
<p>Silence margin at the start of speech segment in milliseconds. (default: 300)</p>
<p><b> -tailmargin </b> <i>msec</i></p>
<p>Silence margin at the end of speech segment in milliseconds. (default: 400)</p>
<p><b> -zmean </b></p>
<p>This option enables DC offset removal.</p>
<p><b> -smpFreq </b> <i>Hz</i></p>
<p>Set sampling rate in Hz. (default: 16,000)</p>
<p><b> -48 </b></p>
<p>Record input with 48kHz sampling, and down-sample it to 16kHz on-the-fly. This option is valid for 16kHz model only. The down-sampling routine was ported from sptk. (Rev. 4.0)</p>
<p><b> -NA </b> <i>devicename</i></p>
<p>Host name for DatLink server input (<b>-input netaudio</b>).</p>
<p><b> -adport </b> <i>port_number</i></p>
<p>With <b>-input adinnet</b>, specify adinnet port number to listen. (default: 5530)</p>
<p><b> -nostrip </b></p>
<p>Julius by default removes successive zero samples in input speech data. This option stop it.</p>
<p><b> -C </b> <i>jconffile</i></p>
<p>Load a jconf file at here. The content of the jconffile will be expanded at this point.</p>
<p><b> -plugindir </b> <i>dirlist</i></p>
<p>Specify which directories to load plugin. If several direcotries exist, specify them by colon-separated list.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b> </b><b></b><b>ALSADEV</b><b> </b></p>
<p>Device name string for ALSA. (default: &quot;default&quot;)</p>
<p><b> </b><b></b><b>AUDIODEV</b><b> </b></p>
<p>Device name string for OSS. (default: &quot;<i>/dev/dsp</i>&quot;)</p>
<p><b> </b><b></b><b>LATENCY_MSEC</b><b> </b></p>
<p>Input latency of microphone input in milliseconds. Smaller value will shorten latency but sometimes make process unstable. Default value will depend on the running OS.</p> <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> adintool </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
