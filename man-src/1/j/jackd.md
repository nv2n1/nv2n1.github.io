---

title: "jackd(1)"
name: "jackd"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jackd/"
description: "jackd – JACK Audio Connection Kit sound server"
---

<p> jackd &#8211; JACK Audio Connection Kit sound server</p>
<h2>SYNOPSIS</h2>
<p> <code>jackd</code> [<i>options</i>] <code>-d</code><i> backend </i> [<i>backend-parameters</i>]<br/>
 <code>jackd --help</code></p>
<h2>DESCRIPTION</h2>
<p> <code>jackd</code> is the JACK audio server daemon, a low-latency audio server. Originally written for the GNU/Linux operating system, it also supports Mac OS X and various Unix platforms. JACK can connect a number of different client applications to an audio device and also to each other. Most clients are external, running in their own processes as normal applications. JACK also supports internal clients, which run within the <code>jackd</code> process using a loadable &quot;plugin&quot; interface. </p>
<p> JACK differs from other audio servers in being designed from the ground up for professional audio work. It focuses on two key areas: synchronous execution of all clients, and low latency operation. </p>
<p> For the latest JACK information, please consult the web site, &lt;<code><a rel="nofollow" href="http://www.jackaudio.org">http://www.jackaudio.org</a></code>&gt;.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-d, --driver </code><i>backend</i> [<i>backend-parameters</i> ]</dt>
<dd>
 Select the audio interface backend. The current list of supported backends is: <code>alsa</code>, <code>coreaudio</code>, <code>dummy</code>, <code>freebob</code>, <code>oss</code> <code>sun</code> and <code>portaudio</code>. They are not all available on all platforms. All <i>backend-parameters</i> are optional. </dd>
<dt><code>-h, --help</code></dt>
<dd>
 Print a brief usage message describing the main <code>jackd</code> options. These do not include <i>backend-parameters</i>, which are listed using the <code>--help</code> option for each specific backend. Examples below show how to list them.</dd>
<dt><code>-m, --no-mlock</code></dt>
<dd> Do not attempt to lock memory, even if <code>--realtime</code>.</dd>
<dt><code>-n, --name</code> <i>server-name</i></dt>
<dd> Name this <code>jackd</code> instance <i>server-name</i>. If unspecified, this name comes from the <code>$JACK_DEFAULT_SERVER</code> environment variable. It will be &quot;default&quot; if that is not defined.</dd>
<dt><code>-p, --port-max </code><i> n</i></dt>
<dd> Set the maximum number of ports the JACK server can manage. The default value is 256.</dd>
<dt><code>--replace-registry</code></dt>
<dd>
 Remove the shared memory registry used by all JACK server instances before startup. This should rarely be used, and is intended only for occasions when the structure of this registry changes in ways that are incompatible across JACK versions (which is rare).</dd>
<dt><code>-R, --realtime</code></dt>
<dd>
 Use realtime scheduling (default = true). This is needed for reliable low-latency performance. On many systems, it requires <code>jackd</code> to run with special scheduler and memory allocation privileges, which may be obtained in several ways.</dd>
<dt><code>-r, --no-realtime</code></dt>
<dd>
 Do not use realtime scheduling.</dd>
<dt><code>-P, --realtime-priority </code><i>int</i></dt>
<dd> When running <code>--realtime</code>, set the scheduler priority to <i>int</i>.</dd>
<dt><code>--silent</code></dt>
<dd> Silence any output during operation.</dd>
<dt><code>-T, --temporary</code></dt>
<dd> Exit once all clients have closed their connections.</dd>
<dt><code>-t, --timeout </code><i>int</i></dt>
<dd>
 Set client timeout limit in milliseconds. The default is 500 msec. In realtime mode the client timeout must be smaller than the watchdog timeout (5000 msec).</dd>
<dt><code>-Z, --nozombies</code></dt>
<dd>
 Prevent JACK from ever kicking out clients because they were too slow. This cancels the effect any specified timeout value, but JACK and its clients are still subject to the supervision of the watchdog thread or its equivalent.</dd>
<dt><code>-u, --unlock</code></dt>
<dd>
 Unlock libraries GTK+, QT, FLTK, Wine.</dd>
<dt><code>-v, --verbose</code></dt>
<dd> Give verbose output.</dd>
<dt><code>-c, --clocksource</code> (<i> c(ycle)</i> | <i> h(pet) </i> | <i> s(ystem) </i>)</dt>
<dd> Select a specific wall clock (Cycle Counter, HPET timer, System timer).</dd>
<dt><code>-V, --version</code></dt>
<dd> Print the current JACK version number and exit.</dd></dl>
<h3>ALSA BACKEND OPTIONS</h3>
<dl>
<dt><code>-C, --capture</code> [ <i>name</i> ]</dt>
<dd> Provide only capture ports, unless combined with -D or -P. Parameterally set capture device name.</dd>
<dt><code>-d, --device </code><i>name</i></dt>
<dd>
 The ALSA pcm device <i>name</i> to use. If none is specified, JACK will use &quot;hw:0&quot;, the first hardware card defined in <code>/etc/modules.conf</code>.</dd>
<dt><code>-z, --dither [rectangular,triangular,shaped,none]</dt>
<dd> Set dithering mode. If none</code> or unspecified, dithering is off. Only the first letter of the mode name is required.</dd>
<dt><code>-D, --duplex</code></dt>
<dd> Provide both capture and playback ports. Defaults to on unless only one of -P or -C is specified.</dd>
<dt><code>-h, --help</code> Print a brief usage message describing only the</dt>
<dd> <code>alsa</code> backend parameters.</dd>
<dt><code>-M, --hwmeter</code></dt>
<dd>
 Enable hardware metering for devices that support it. Otherwise, use software metering.</dd>
<dt><code>-H, --hwmon</code></dt>
<dd>
 Enable hardware monitoring of capture ports. This is a method for obtaining &quot;zero latency&quot; monitoring of audio input. It requires support in hardware and from the underlying ALSA device driver. </dd>
<p> When enabled, requests to monitor capture ports will be satisfied by creating a direct signal path between audio interface input and output connectors, with no processing by the host computer at all. This offers the lowest possible latency for the monitored signal. </p>
<p> Presently (March 2003), only the RME Hammerfall series and cards based on the ICE1712 chipset (M-Audio Delta series, Terratec, and others) support <code>--hwmon</code>. In the future, some consumer cards may also be supported by modifying their mixer settings. </p>
<p> Without <code>--hwmon</code>, port monitoring requires JACK to read audio into system memory, then copy it back out to the hardware again, imposing the basic JACK system latency determined by the <code>--period</code> and <code>--nperiods</code> parameters.</p>
<dt><code>-i, --inchannels </code><i>int</i></dt>
<dd>
 Number of capture channels. Default is maximum supported by hardware.</dd>
<dt><code>-n, --nperiods </code><i>int</i></dt>
<dd>
 Specify the number of periods of playback latency. In seconds, this corresponds to <code>--nperiods</code> times <code>--period</code> divided by <code>--rate</code>. The default is 2, the minimum allowable. For most devices, there is no need for any other value with the <code>--realtime</code> option. Without realtime privileges or with boards providing unreliable interrupts (like ymfpci), a larger value may yield fewer xruns. This can also help if the system is not tuned for reliable realtime scheduling. </dd>
<p> For most ALSA devices, the hardware buffer has exactly <code>--period</code> times <code>--nperiods</code> frames. Some devices demand a larger buffer. If so, JACK will use the smallest possible buffer containing at least <code>--nperiods</code>, but the playback latency does not increase. </p>
<p> For USB audio devices it is recommended to use <code>-n 3</code>. Firewire devices supported by FFADO (formerly Freebob) are configured with <code>-n 3</code> by default.</p>
<dt><code>-o, --outchannels </code><i>int</i></dt>
<dd>
 Number of playback channels. Default is maximum supported by hardware.</dd>
<dt><code>-P, --playback</code> [ <i>name</i> ]</dt>
<dd> Provide only playback ports, unless combined with -D or -C. Optionally set playback device name.</dd>
<dt><code>-p, --period </code><i>int</i></dt>
<dd>
 Specify the number of frames between JACK <code>process()</code> calls. This value must be a power of 2, and the default is 1024. If you need low latency, set <code>-p</code> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <code>--period</code> divided by <code>--rate</code>.</dd>
<dt><code>-r, --rate </code><i>int</i></dt>
<dd> Specify the sample rate. The default is 48000.</dd>
<dt><code>-S, --shorts</dt>
<dd>
 Try to configure card for 16-bit samples first, only trying 32-bits if unsuccessful. Default is to prefer 32-bit samples.</dd>
<dt>-s, --softmode</code></dt>
<dd>
 Ignore xruns reported by the ALSA driver. This makes JACK less likely to disconnect unresponsive ports when running without <code>--realtime</code>.</dd>
<dt><code>-X, --midi </code>[<i>seq</i>|<i>raw</i>]</dt>
<dd>
 Specify which ALSA MIDI system to provide access to. Using <code>raw</code> will provide a set of JACK MIDI ports that correspond to each raw ALSA device on the machine. Using <code>seq</code> will provide a set of JACK MIDI ports that correspond to each ALSA &quot;sequencer&quot; client (which includes each hardware MIDI port on the machine). <code>raw</code> provides slightly better performance but does not permit JACK MIDI communication with software written to use the ALSA &quot;sequencer&quot; API.</dd></dl>
<h3>COREAUDIO BACKEND PARAMETERS</h3>
<dl>
<dt><code>-c --channels</code></dt>
<dd> Maximum number of channels (default: 2)</dd>
<dt><code>-i --inchannels</code></dt>
<dd> Maximum number of input channels (default: 2)</dd>
<dt><code>-o --outchannels</code></dt>
<dd> Maximum number of output channels (default: 2)</dd>
<dt><code>-C --capture</code></dt>
<dd> Whether or not to capture (default: true)</dd>
<dt><code>-P --playback</code></dt>
<dd> Whether or not to playback (default: true)</dd>
<dt><code>-D --monitor</code></dt>
<dd> Provide monitor ports for the output (default: false)</dd>
<dt><code>-D --duplex</code></dt>
<dd> Capture and playback (default: true)</dd>
<dt><code>-r --rate</code></dt>
<dd> Sample rate (default: 44100)</dd>
<dt><code>-p --period</code></dt>
<dd> Frames per period (default: 128). Must be a power of 2.</dd>
<dt><code>-d --device</code></dt>
<dd> CoreAudio device name (default: none)</dd>
<dt><code>-I --input-latency</code></dt>
<dd> Extra input latency (frames) (default: 0)</dd>
<dt><code>-O --output-latency</code></dt>
<dd> Extra output latency (frames) (default: 0)</dd>
<dt><code>-l --list-devices </code></dt>
<dd> Display available CoreAudio devices (default: false)</dd>
<dt><code>-H --hog </code></dt>
<dd> Take exclusive access of the audio device (default: false)</dd>
<dt><code>-L --async-latency </code></dt>
<dd> Extra output latency in asynchronous mode (percent) (default: 100)</dd>
<dt><code>-G --grain </code></dt>
<dd> Computation grain in RT thread (percent) (default: 100)</dd>
<dt><code>-s --clock-drift </code></dt>
<dd> Whether to compensate clock drift in dynamically created aggregate device (default: false)</dd></dl>
<h3>DUMMY BACKEND PARAMETERS</h3>
<dl>
<dt><code>-C, --capture </code><i>int</i></dt>
<dd> Specify number of capture ports. The default value is 2.</dd>
<dt><code>-P, --playback </code><i>int</i></dt>
<dd> Specify number of playback ports. The default value is 2.</dd>
<dt><code>-r, --rate </code><i>int</i></dt>
<dd> Specify sample rate. The default value is 48000.</dd>
<dt><code>-p, --period </code><i>int</i></dt>
<dd> Specify the number of frames between JACK <code>process()</code> calls. This value must be a power of 2, and the default is 1024. If you need low latency, set <code>-p</code> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <code>--period</code> divided by <code>--rate</code>.</dd>
<dt><code>-w, --wait </code><i>int</i></dt>
<dd> Specify number of usecs to wait between engine processes. The default value is 21333. </dd>
</dl>
<h3>NETONE BACKEND PARAMETERS</h3>
<dl>
<dt>
&nbsp;<code>-i, --audio-ins&nbsp;</code><i>int</i></dt>
<dd> Number of capture channels (default: 2)</dd>
<dt>
&nbsp;<code>-o, --audio-outs&nbsp;</code><i>int</i></dt>
<dd> Number of playback channels (default: 2)</dd>
<dt>
&nbsp;<code>-I, --midi-ins&nbsp;</code><i>int</i></dt>
<dd> Number of midi capture channels (default: 1)</dd>
<dt><code>-O, --midi-outs </code><i>int</i></dt>
<dd> Number of midi playback channels (default: 1)</dd>
<dt>
&nbsp;<code>-r, --rate&nbsp;</code><i>int</i></dt>
<dd> Sample rate (default: 48000)</dd>
<dt><code>-p, --period </code><i>int</i></dt>
<dd> Frames per period (default: 1024)</dd>
<dt><code>-n, --num-periods </code><i>int</i></dt>
<dd> Network latency setting in no. of periods (default: 5)</dd>
<dt><code>-l, --listen-port </code><i>int</i></dt>
<dd> The socket port we are listening on for sync packets (default: 3000)</dd>
<dt><code>-f, --factor </code><i>int</i></dt>
<dd> Factor for sample rate reduction (default: 1)</dd>
<dt><code>-u, --upstream-factor </code><i>int</i></dt>
<dd> Factor for sample rate reduction on the upstream (default: 0)</dd>
<dt><code>-c, --celt </code><i>int</i></dt>
<dd> sets celt encoding and number of kbits per channel (default: 0)</dd>
<dt><code>-b, --bit-depth </code><i>int</i></dt>
<dd> Sample bit-depth (0 for float, 8 for 8bit and 16 for 16bit) (default: 0)</dd>
<dt><code>-t, --transport-sync </code><i>int</i></dt>
<dd> Whether to slave the transport to the master transport (default: true)</dd>
<dt><code>-a, --autoconf </code><i>int</i></dt>
<dd> Whether to use Autoconfig, or just start. (default: true)</dd>
<dt><code>-R, --redundancy </code><i>int</i></dt>
<dd> Send packets N times (default: 1)</dd>
<dt><code>-e, --native-endian </code><i>int</i></dt>
<dd> Dont convert samples to network byte order. (default: false)</dd>
<dt><code>-J, --jitterval </code><i>int</i></dt>
<dd> attempted jitterbuffer microseconds on master (default: 0)</dd>
<dt><code>-D, --always-deadline </code><i>int</i></dt>
<dd> always use deadline (default: false) </dd>
</dl>
<h3>OSS BACKEND PARAMETERS</h3>
<dl>
<dt><code>-r, --rate </code><i>int</i></dt>
<dd> Specify the sample rate. The default is 48000.</dd>
<dt><code>-p, --period </code><i>int</i></dt>
<dd> Specify the number of frames between JACK <code>process()</code> calls. This value must be a power of 2, and the default is 1024. If you need low latency, set <code>-p</code> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <code>--period</code> divided by <code>--rate</code>.</dd>
<dt><code>-n, --nperiods </code><i>int</i></dt>
<dd> Specify the number of periods in the hardware buffer. The default is 2. The period size (<code>-p</code>) times <code>--nperiods</code> times four is the JACK buffer size in bytes. The JACK output latency in seconds is <code>--nperiods</code> times <code>--period</code> divided by <code>--rate</code>.</dd>
<dt><code>-w, --wordlength </code><i>int</i></dt>
<dd> Specify the sample size in bits. The default is 16.</dd>
<dt><code>-i, --inchannels </code><i>int</i></dt>
<dd> Specify how many channels to capture (default: 2)</dd>
<dt><code>-o, --outchannels </code><i>int</i></dt>
<dd> Specify number of playback channels (default: 2)</dd>
<dt><code>-C, --capture </code><i>device_file</i></dt>
<dd> Specify input device for capture (default: /dev/dsp)</dd>
<dt><code>-P, --playback </code><i>device_file</i></dt>
<dd> Specify output device for playback (default: /dev/dsp)</dd>
<dt><code>-b, --ignorehwbuf </code><i>boolean</i></dt>
<dd> Specify, whether to ignore hardware period size (default: false)</dd></dl>
<h3>SUN BACKEND PARAMETERS</h3>
<dl>
<dt><code>-r, --rate </code><i>int</i></dt>
<dd> Specify the sample rate. The default is 48000.</dd>
<dt><code>-p, --period </code><i>int</i></dt>
<dd> Specify the number of frames between JACK <code>process()</code> calls. This value must be a power of 2, and the default is 1024. If you need low latency, set <code>-p</code> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <code>--period</code> divided by <code>--rate</code>.</dd>
<dt><code>-n, --nperiods </code><i>int</i></dt>
<dd> Specify the number of periods in the hardware buffer. The default is 2. The period size (<code>-p</code>) times <code>--nperiods</code> times four (assuming 2 channels 16-bit samples) is the JACK buffer size in bytes. The JACK output latency in seconds is <code>--nperiods</code> times <code>--period</code> divided by <code>--rate</code>.</dd>
<dt><code>-w, --wordlength </code><i>int</i></dt>
<dd> Specify the sample size in bits. The default is 16.</dd>
<dt><code>-i, --inchannels </code><i>int</i></dt>
<dd> Specify how many channels to capture (default: 2)</dd>
<dt><code>-o, --outchannels </code><i>int</i></dt>
<dd> Specify number of playback channels (default: 2)</dd>
<dt><code>-C, --capture </code><i>device_file</i></dt>
<dd> Specify input device for capture (default: /dev/audio)</dd>
<dt><code>-P, --playback </code><i>device_file</i></dt>
<dd> Specify output device for playback (default: /dev/audio)</dd>
<dt><code>-b, --ignorehwbuf </code><i>boolean</i></dt>
<dd> Specify, whether to ignore hardware period size (default: false)</dd></dl>
<h3>PORTAUDIO BACKEND PARAMETERS</h3>
<dl>
<dt><code>-c --channel</code></dt>
<dd> Maximum number of channels (default: all available hardware channels)</dd>
<dt><code>-i --channelin</code></dt>
<dd> Maximum number of input channels (default: all available hardware channels)</dd>
<dt><code>-o --channelout</code></dt>
<dd> Maximum number of output channels (default: all available hardware channels)</dd>
<dt><code>-C --capture</code></dt>
<dd> Whether or not to capture (default: true)</dd>
<dt><code>-P --playback</code></dt>
<dd> Whether or not to playback (default: true)</dd>
<dt><code>-D --duplex</code></dt>
<dd> Capture and playback (default: true)</dd>
<dt><code>-r --rate</code></dt>
<dd> Sample rate (default: 48000)</dd>
<dt><code>-p --period</code></dt>
<dd> Frames per period (default: 1024). Must be a power of 2.</dd>
<dt><code>-n --name</code></dt>
<dd> Driver name (default: none)</dd>
<dt><code>-z --dither</code></dt>
<dd> Dithering mode (default: none)</dd></dl>
<h2>EXAMPLES</h2>
<p> Print usage message for the parameters specific to each backend.</p>
<dl>
<dd> <code>jackd -d alsa --help</code><br/>
 <code>jackd -d coreaudio --help</code><br/>
 <code>jackd -d net --help</code><br/>
 <code>jackd -d dummy --help</code><br/>
 <code>jackd -d firewire --help</code><br/>
 <code>jackd -d freebob --help</code><br/>
 <code>jackd -d oss --help</code><br/>
 <code>jackd -d sun --help</code><br/>
 <code>jackd -d portaudio --help</code></dd></dl>
<p> Run the JACK daemon with realtime priority using the first ALSA hardware card defined in <code>/etc/modules.conf</code>.</p>
<dl>
<dd> <code>jackstart --realtime --driver=alsa</code></dd></dl>
<p> Run the JACK daemon with low latency giving verbose output, which can be helpful for trouble-shooting system latency problems. A reasonably well-tuned system with a good sound card and a low-latency kernel can handle these values reliably. Some can do better. If you get xrun messages, try a larger buffer. Tuning a system for low latency can be challenging. The JACK FAQ, <i><a rel="nofollow" href="http://jackit.sourceforge.net/docs/faq.php">http://jackit.sourceforge.net/docs/faq.php</a></i> has some useful suggestions.</p>
<dl>
<dd> <code>jackstart -Rv -d alsa -p 128 -n 2 -r 44100</code></dd></dl>
<p> Run <code>jackd</code> with realtime priority using the &quot;sblive&quot; ALSA device defined in ~/.asoundrc. Apply shaped dithering to playback audio.</p>
<dl>
<dd> <code>jackd -R -d alsa -d sblive --dither=shaped</code></dd></dl>
<p> Run <code>jackd</code> with no special privileges using the second ALSA hardware card defined in <code>/etc/modules.conf</code>. Any xruns reported by the ALSA backend will be ignored. The larger buffer helps reduce data loss. Rectangular dithering will be used for playback.</p>
<dl>
<dd> <code>jackd -d alsa -d hw:1 -p2048 -n3 --softmode -zr</code></dd></dl>
<p> Run <code>jackd</code> in full-duplex mode using the ALSA hw:0,0 device for playback and the hw:0,2 device for capture.</p>
<dl>
<dd> <code>jackd -d alsa -P hw:0,0 -C hw:0,2</code></dd></dl>
<p> Run <code>jackd</code> in playback-only mode using the ALSA hw:0,0 device.</p>
<dl>
<dd> <code>jackd -d alsa -P hw:0,0</code></dd></dl>
<h2>ENVIRONMENT</h2>
<p> JACK is evolving a mechanism for automatically starting the server when needed. Any client started without a running JACK server will attempt to start one itself using the command line found in the first line of <code>$HOME/.jackdrc</code> if it exists, or <code>/etc/jackdrc</code> if it does not. If neither file exists, a built-in default command will be used, including the <code>-T</code> flag, which causes the server to shut down when all clients have exited. </p>
<p> As a transition, this only happens when <code>$JACK_START_SERVER</code> is defined in the environment of the calling process. In the future this will become normal behavior. In either case, defining <code>$JACK_NO_START_SERVER</code> disables this feature. </p>
<p> To change where JACK looks for the backend drivers, set <code>$JACK_DRIVER_DIR</code>. </p>
<p> <code>$JACK_DEFAULT_SERVER</code> specifies the default server name. If not defined, the string &quot;default&quot; is used. If set in their respective environments, this affects <code>jackd</code> unless its <code>--name</code> parameter is set, and all JACK clients unless they pass an explicit name to <code>jack_client_open()</code>. </p>
<h2>SEE ALSO:</h2>
<p> <i><a rel="nofollow" href="http://www.jackaudio.org">http://www.jackaudio.org</a></i><br/>
 The official JACK website with news, docs and a list of JACK clients. </p>
<p> <i><a rel="nofollow" href="http://jackaudio.org/email">http://jackaudio.org/email</a></i><br/>
 The JACK developers&#8217; mailing list. Subscribe, to take part in development of JACK or JACK clients. User questions are also welcome, there is no user-specific mailing list. </p>
<p> <i><a rel="nofollow" href="http://www.jackosx.com/">http://www.jackosx.com/</a></i><br/>
 Tools specific to the Mac OS X version of JACK. </p>
<p> <i><a rel="nofollow" href="http://www.alsa-project.org">http://www.alsa-project.org</a></i><br/>
 The Advanced Linux Sound Architecture.</p>
<h2>BUGS</h2>
<p> Please report bugs to<br/>
 <i><a rel="nofollow" href="http://trac.jackaudio.org/">http://trac.jackaudio.org/</a></i></p>
<h2>AUTHORS</h2>
<p> Architect and original implementor: Paul Davis </p>
<p> Original design Group: Paul Davis, David Olofson, Kai Vehmanen, Benno Sennoner, Richard Guenther, and other members of the Linux Audio Developers group. </p>
<p> Programming: Paul Davis, Jack O&#8217;Quin, Taybin Rutkin, Stephane Letz, Fernando Pablo Lopez-Lezcano, Steve Harris, Jeremy Hall, Andy Wingo, Kai Vehmanen, Melanie Thielker, Jussi Laako, Tilman Linneweh, Johnny Petrantoni, Torben Hohn. </p>
<p> Manpage written by Stefan Schwandter, Jack O&#8217;Quin and Alexandre Prokoudine. </p>
