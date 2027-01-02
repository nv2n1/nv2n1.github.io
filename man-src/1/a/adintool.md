---
title: "adintool(1)"
name: "adintool"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adintool/"
description: "adintool – a tool to record / split / send / receive audio streams"
---

<p><br/> adintool</p> <h2>NAME</h2><p> adintool <br/> - a tool to record / split / send / receive audio streams</p> <h2>SYNOPSIS</h2>
<pre><code>adintool {-in inputdev} {-out outputdev} [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>adintool</b> analyzes speech input, finds speech segments skipping silence, and records the detected segments in various ways. It performs speech detection based on zerocross number and power (level), and records the detected parts to files or other output devices sucessively.</p>
<p><b>adintool</b> is a upper version of adinrec with various functions. Supported input device are: microphone input, a speech file, standard tty input, and network socket (called adin-net server mode). Julius plugin can be also used. Detected speech segments will be saved to output devices: speech files, standard tty output, and network socket (called adin-net client mode). For example, you can split the incoming speech to segments and send them to Julius to be recognized.</p>
<p>Output format is WAV, 16bit (signed short), monoral. If the file already exist, it will be overridden.</p> <h2>OPTIONS</h2>
<p>All Julius options can be set. Only audio input related options are treated and others are silently skipped. Below is a list of options.</p> <h3>adintool specific options</h3>
<p><b> -freq </b> <i>Hz</i></p>
<p>Set sampling rate in Hz. (default: 16,000)</p>
<p><b> -in </b> <i>inputdev</i></p>
<p>Audio input device. &quot;mic&quot; to capture via microphone input, &quot;file&quot; for audio file input, and &quot;stdin&quot; to read raw data from standard-input. For file input, file name prompt will appear after startup. Use &quot;adinnet&quot; to make <b>adintool</b> as &quot;adinnet server&quot;, receiving data from client via network socket. Default port number is 5530, which can be altered by option &quot;<b>-inport</b>&quot;.</p><p>Alternatively, input device can be set by &quot;<b>-input</b>&quot; option, in which case you can use plugin input.</p> <p><b> -out </b> <i>outputdev</i></p>
<p>Audio output device store the data. Specify &quot;file&quot; to save to file, in which the output filename should be given by &quot;<b>-filename</b>&quot;. Use &quot;stdout&quot; to standard out. &quot;adinnet&quot; will make <b>adintool</b> to be an adinnet client, sending speech data to a server via tcp/ip socket. When using &quot;adinnet&quot; output, the server name to send data should be specified by &quot;<b>-server</b>&quot;. The default port number is 5530, which can be changed by &quot;<b>-port</b>&quot; option.</p>
<p><b> -inport </b> <i>num</i></p>
<p>When adintool becomes adinnet server to receive data (-in adinnet), set the port number to listen. (default: 5530)</p>
<p><b> -server </b> [host] [,host...]</p>
<p>When output to adinnet server (-out adinnet), set the hostname. You can send to multiple hosts by specifying their hostnames as comma-delimited list like &quot;host1,host2,host3&quot;.</p>
<p><b> -port </b> [num] [,num...]</p>
<p>When adintool send a data to adinnet server (-out adinnet), set the port number to connect. (default: 5530) For multiple servers, specify port numbers for all servers like &quot;5530,5530,5531&quot;.</p>
<p><b> -filename </b> <i>file</i></p>
<p>When output to file (<b>-out file</b>), set the output filename. The actual file name will be as &quot;<i>file.0000.wav</i>&quot; , &quot;<i>file.0001.wav</i>&quot; and so on, where the four digit number increases as speech segment detected. The initial number will be set to 0 by default, which can be changed by &quot;<b>-startid</b>&quot; option. When using &quot;<b>-oneshot</b>&quot; option to save only the first segment, the input will be saved as &quot;<i>file</i>&quot;.</p>
<p><b> -startid </b> <i>number</i></p>
<p>At file output, set the initial file number. (default: 0)</p>
<p><b> -oneshot </b></p>
<p>Exit after the end of first speech segment.</p>
<p><b> -nosegment </b></p>
<p>Do not perform speech detection for input, just treat all the input as a single valid segment.</p>
<p><b> -raw </b></p>
<p>Output as RAW file (no header).</p>
<p><b> -autopause </b></p>
<p>When output to adinnet server, <b>adintool</b> enter pause state at every end of speech segment. It will restart when the destination adinnet server sends it a resume signal.</p>
<p><b> -loosesync </b></p>
<p>When output to multiple adinnet server, not to do strict synchronization for restart. By default, when <b>adintool</b> has entered pause state, it will not restart until resume commands are received from all servers. This option will allow restart at least one restart command has arrived.</p>
<p><b> -rewind </b> <i>msec</i></p>
<p>When input is a live microphone device, and there has been some continuing input at the moment <b>adintool</b> resumes, it start recording backtracking by the specified milliseconds.</p> <h3>Concerning Julius options</h3>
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
<p>(using mic input with alsa device) specify a capture device name. If not specified, &quot;default&quot; will be used.</p>
<p><b> </b><b></b><b>AUDIODEV</b><b> </b></p>
<p>(using mic input with oss device) specify a capture device path. If not specified, &quot;<i>/dev/dsp</i>&quot; will be used.</p>
<p><b> </b><b></b><b>LATENCY_MSEC</b><b> </b></p>
<p>Try to set input latency of microphone input in milliseconds. Smaller value will shorten latency but sometimes make process unstable. Default value will depend on the running OS.</p> <h2>EXAMPLES</h2>
<p>Record microphone input to files: &quot;<i>data.0000.wav</i>&quot;, &quot;<i>data.0001.wav</i>&quot; and so on:</p>
<p>Split a long speech file &quot;<i>foobar.raw</i>&quot; into &quot;<i>foobar.1500.wav</i>&quot;, &quot;<i>foobar.1501.wav</i>&quot; ...:</p>
<p>Copy an entire audio file via network socket.</p>
<p>Detect speech segment, send to Julius via network and recognize it:</p>
 <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> adinrec </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
