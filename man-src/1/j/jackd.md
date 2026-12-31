---

title: "jackd(1)"
name: "jackd"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jackd/"
description: "jackd – JACK Audio Connection Kit sound server"
---

<p><b>jackd</b> - JACK Audio Connection Kit sound server</p>

 <h2>SYNOPSIS</h2>
<pre><code>jackd [options] -d backend [backend-parameters]
jackd --help</code></pre><h2>DESCRIPTION</h2>
<p><b>jackd</b> is the JACK audio server daemon that allows JACK client programs to process and route audio and MIDI data in a synchronous, sample-accurate and low-latency manner. Originally written for the GNU/Linux operating system, it also runs on various Unix platforms, Mac OS X and MS Windows. JACK can connect a number of different client applications to an audio device and also to each other. Most clients are external, running in their own processes as normal applications. JACK also supports internal clients, which run within the <b>jackd</b> process using a loadable &quot;plugin&quot; interface.</p>
<p>JACK differs from other audio servers in being designed from the ground up for professional audio work. It focuses on two key areas: synchronous execution of all clients and low latency operation.</p>
<p>The name JACK makes a reference to the classical way of patching audio connections with physical audio jack cables. JACK is also a recursive acronym, that is an abbreviation which is part of itself. <i>J</i>ACK <i>A</i>udio <i>C</i>onnection <i>K</i>it.</p>
<p>For the latest JACK information please consult the web site: &lt;<b>http://www.jackaudio.org/</b>&gt;.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --driver </b><i>backend</i> [<i>backend-parameters</i> ]</dt> 
<dd>Select the audio interface backend. The current list of supported backends is: <b>alsa</b>, <b>coreaudio</b>, <b>dummy</b>, <b>firewire</b>, <b>oss</b> <b>sun</b> and <b>portaudio</b>. They are not all available on all platforms. All <i>backend-parameters</i> are optional.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a brief usage message describing the main <b>jackd</b> options. These do not include <i>backend-parameters</i>, which are listed using the <b>--help</b> option for each specific backend. Examples below show how to list them.  </dd> 
<dt><b>-a, --autoconnect</b> <i>modechar</i></dt> 
<dd>Select how to handle self connect requests. They can be ignore or fail, on all port or just external ones. Use the <b>--help</b> option to know your system specific options. The default is to not restrict self connect requests.</dd> 
<dt><b>-m, --no-mlock</b></dt> 
<dd>Do not attempt to lock memory, even if <b>--realtime</b>.  </dd> 
<dt><b>-n, --name</b> <i>server-name</i></dt> 
<dd>Name this <b>jackd</b> instance <i>server-name</i>. If unspecified, this name comes from the <b>$JACK_DEFAULT_SERVER</b> environment variable. (default: &quot;default&quot;)  </dd> 
<dt><b>-p, --port-max </b><i> n</i></dt> 
<dd>Set the maximum number of ports the JACK server can manage. (default: 256)  </dd> 
<dt><b>--replace-registry</b></dt> 
<dd>Remove the shared memory registry used by all JACK server instances before startup. This should rarely be used, and is intended only for occasions when the structure of this registry changes in ways that are incompatible across JACK versions (which is rare).  </dd> 
<dt><b>-R, --realtime</b></dt> 
<dd>Use realtime scheduling. This is needed for reliable low-latency performance. On many systems, it requires <b>jackd</b> to run with special scheduler and memory allocation privileges, which may be obtained in several ways. (default: true)  </dd> 
<dt><b>-r, --no-realtime</b></dt> 
<dd>Do not use realtime scheduling.  </dd> 
<dt><b>-P, --realtime-priority </b><i>int</i></dt> 
<dd>When running <b>--realtime</b>, set the scheduler priority to <i>int</i>.  </dd> 
<dt><b>--silent</b></dt> 
<dd>Silence any output during operation.   </dd> 
<dt><b>-T, --temporary</b></dt> 
<dd>Exit once all clients have closed their connections.  </dd> 
<dt><b>-t, --timeout </b><i>int</i></dt> 
<dd>Set client timeout limit in milliseconds. In realtime mode the client timeout must be smaller than the watchdog timeout (5000 msec). (default: 500)  </dd> 
<dt><b>-Z, --nozombies</b></dt> 
<dd>Prevent JACK from ever kicking out clients because they were too slow. This cancels the effect any specified timeout value, but JACK and its clients are still subject to the supervision of the watchdog thread or its equivalent.  </dd> 
<dt><b>-C, --internal-session-file </b><i>internal-session-file</i></dt> 
<dd>Load internal clients and connections from <i>internal-session-file</i>. Each line of this configuration file starts with a command. The following commands are available: <br/> <b>l(oad)</b> <i>client-name lib-name client-args</i> <br/> With this command an internal JACK client will be instantiated. <i>client-name</i> and <i>lib-name</i> cannot contain spaces. The rest of the line will be interpreted as <i>client-args</i> and sent to the client library. <br/> <b>c(on)</b> <i>source-port destination-port</i> <br/> With this command a source port will be connected to a destination port. <i>source-port</i> and <i>destination-port</i> cannot contain spaces. <br/> Comments are allowed, they start with <b>#</b>. <br/> An example configuration could look like the following: <br/> l inprocess1 inprocess <br/> l amp1 jalv http://lv2plug.in/plugins/eg-amp <br/> c amp:out system:playback_1  </dd> 
<dt><b>-u, --unlock</b></dt> 
<dd>Unlock libraries GTK+, QT, FLTK, Wine.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Give verbose output.  </dd> 
<dt><b>-c, --clocksource</b> (<i> h(pet) </i> | <i> s(ystem) </i>)</dt> 
<dd>Select a specific wall clock (HPET timer, System timer).  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the current JACK version number and exit.   </dd>
</dl> <h3>ALSA BACKEND OPTIONS</h3>
<dl> 
<dt><b>-C, --capture</b> [ <i>name</i> ]</dt> 
<dd>Provide only capture ports, unless combined with -D or -P. Optionally set capture device name.  </dd> 
<dt><b>-d, --device </b><i>name</i></dt> 
<dd>The ALSA pcm device <i>name</i> to use. If none is specified, JACK will use &quot;hw:0&quot;, the first hardware card defined in <b>/etc/modules.conf</b>.  </dd> 
<dt><b>-z, --dither [rectangular,triangular,shaped,none]</b></dt> 
<dd>Set dithering mode. If <b>none</b> or unspecified, dithering is off. Only the first letter of the mode name is required.  </dd> 
<dt><b>-D, --duplex</b></dt> 
<dd>Provide both capture and playback ports. Defaults to on unless only one of -P or -C is specified. (default: true)  </dd> 
<dt><b>-h, --help</b> Print a brief usage message describing only the</dt> 
<dd><b>alsa</b> backend parameters.  </dd> 
<dt><b>-M, --hwmeter</b></dt> 
<dd>Enable hardware metering for devices that support it. Otherwise, use software metering.  </dd> 
<dt><b>-H, --hwmon</b></dt> 
<dd>Enable hardware monitoring of capture ports. This is a method for obtaining &quot;zero latency&quot; monitoring of audio input. It requires support in hardware and from the underlying ALSA device driver. <p>When enabled, requests to monitor capture ports will be satisfied by creating a direct signal path between audio interface input and output connectors, with no processing by the host computer at all. This offers the lowest possible latency for the monitored signal.</p> <p>Presently (March 2003), only the RME Hammerfall series and cards based on the ICE1712 chipset (M-Audio Delta series, Terratec, and others) support <b>--hwmon</b>. In the future, some consumer cards may also be supported by modifying their mixer settings.</p> <p>Without <b>--hwmon</b>, port monitoring requires JACK to read audio into system memory, then copy it back out to the hardware again, imposing the basic JACK system latency determined by the <b>--period</b> and <b>--nperiods</b> parameters.</p>  </dd> 
<dt><b>-i, --inchannels </b><i>int</i></dt> 
<dd>Number of capture channels. (default: maximum supported by hardware)  </dd> 
<dt><b>-I, --input-latency</b></dt> 
<dd>Extra input latency (frames). (default: 0)  </dd> 
<dt><b>-n, --nperiods </b><i>int</i></dt> 
<dd>Number of periods of playback latency. In seconds, this corresponds to <b>--nperiods</b> times <b>--period</b> divided by <b>--rate</b>. The default is 2, the minimum allowed. For most devices, there is no need for any other value with the <b>--realtime</b> option. Without realtime privileges or with boards providing unreliable interrupts (like ymfpci), a larger value may yield fewer xruns. This can also help if the system is not tuned for reliable realtime scheduling. <p>For most ALSA devices, the hardware buffer has exactly <b>--period</b> times <b>--nperiods</b> frames. Some devices demand a larger buffer. If so, JACK will use the smallest possible buffer containing at least <b>--nperiods</b>, but the playback latency does not increase.</p> <p>For USB audio devices it is recommended to use <b>-n 3</b>. Firewire devices supported by FFADO (formerly FreeBoB) are configured with <b>-n 3</b> by default.</p>  </dd> 
<dt><b>-o, --outchannels </b><i>int</i></dt> 
<dd>Number of playback channels. (default: maximum supported by hardware)  </dd> 
<dt><b>-O, --output-latency</b></dt> 
<dd>Extra output latency (frames). (default: 0)  </dd> 
<dt><b>-P, --playback</b> [ <i>name</i> ]</dt> 
<dd>Provide only playback ports, unless combined with -D or -C. Optionally set playback device name.  </dd> 
<dt><b>-p, --period </b><i>int</i></dt> 
<dd>Number of frames between JACK <b>process()</b> calls. This value must be a power of 2. If you need low latency, set <b>-p</b> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <b>--period</b> divided by <b>--rate</b>. (default: 1024)  </dd> 
<dt><b>-r, --rate </b><i>int</i></dt> 
<dd>Sample rate. (default: 48000)  </dd> 
<dt><b>-S, --shorts</b></dt> 
<dd>Try to configure card for 16-bit samples first, only trying 32-bits if unsuccessful. (default: 32-bit samples)  </dd> 
<dt><b>-s, --softmode</b></dt> 
<dd>Ignore xruns reported by the ALSA driver. This makes JACK less likely to disconnect unresponsive ports when running without <b>--realtime</b>.  </dd> 
<dt><b>-X, --midi </b>[<i>seq</i>|<i>raw</i>]</dt> 
<dd>Which ALSA MIDI system to provide access to. Using <b>raw</b> will provide a set of JACK MIDI ports that correspond to each raw ALSA device on the machine. Using <b>seq</b> will provide a set of JACK MIDI ports that correspond to each ALSA &quot;sequencer&quot; client (which includes each hardware MIDI port on the machine). <b>raw</b> provides slightly better performance but does not permit JACK MIDI communication with software written to use the ALSA &quot;sequencer&quot; API.   </dd>
</dl> <h3>COREAUDIO BACKEND PARAMETERS</h3>
<dl> 
<dt><b>-c, --channels</b></dt> 
<dd>Maximum number of channels. (default: 2)  </dd> 
<dt><b>-i, --inchannels</b></dt> 
<dd>Maximum number of input channels. (default: 2)  </dd> 
<dt><b>-o, --outchannels</b></dt> 
<dd>Maximum number of output channels. (default: 2)  </dd> 
<dt><b>-C, --capture</b></dt> 
<dd>Whether or not to capture. (default: true)  </dd> 
<dt><b>-P, --playback</b></dt> 
<dd>Whether or not to playback. (default: true)  </dd> 
<dt><b>-D, --monitor</b></dt> 
<dd>Provide monitor ports for the output. (default: false)  </dd> 
<dt><b>-D, --duplex</b></dt> 
<dd>Capture and playback. (default: true)  </dd> 
<dt><b>-r, --rate</b></dt> 
<dd>Sample rate. (default: 44100)  </dd> 
<dt><b>-p, --period</b></dt> 
<dd>Frames per period, must be a power of 2. (default: 128)  </dd> 
<dt><b>-d, --device</b></dt> 
<dd>CoreAudio device name. (default: none)  </dd> 
<dt><b>-I, --input-latency</b></dt> 
<dd>Extra input latency (frames). (default: 0)  </dd> 
<dt><b>-O, --output-latency</b></dt> 
<dd>Extra output latency (frames). (default: 0)  </dd> 
<dt><b>-l, --list-devices </b></dt> 
<dd>Display available CoreAudio devices. (default: false)  </dd> 
<dt><b>-H, --hog </b></dt> 
<dd>Take exclusive access of the audio device. (default: false)  </dd> 
<dt><b>-L, --async-latency </b></dt> 
<dd>Extra output latency in asynchronous mode (percent). (default: 100)  </dd> 
<dt><b>-G, --grain </b></dt> 
<dd>Computation grain in RT thread (percent). (default: 100)  </dd> 
<dt><b>-s, --clock-drift </b></dt> 
<dd>Whether or not to compensate clock drift in dynamically created aggregate device. (default: false)   </dd>
</dl> <h3>DUMMY BACKEND PARAMETERS</h3>
<dl> 
<dt><b>-C, --capture </b><i>int</i></dt> 
<dd>Number of capture ports. (default: 2)  </dd> 
<dt><b>-P, --playback </b><i>int</i></dt> 
<dd>Number of playback ports. (default: 2)  </dd> 
<dt><b>-r, --rate </b><i>int</i></dt> 
<dd>Sample rate. (default: 48000)  </dd> 
<dt><b>-p, --period </b><i>int</i></dt> 
<dd>Number of frames between JACK <b>process()</b> calls. This value must be a power of 2. If you need low latency, set <b>-p</b> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <b>--period</b> divided by <b>--rate</b>. (default: 1024)  </dd> 
<dt><b>-w, --wait </b><i>int</i></dt> 
<dd>Number of usecs to wait between engine processes. (default: 21333)   </dd>
</dl> <h3>NETONE BACKEND PARAMETERS</h3>
<dl> 
<dt><b>-i, --audio-ins </b><i>int</i></dt> 
<dd>Number of capture channels. (default: 2)  </dd> 
<dt><b>-o, --audio-outs </b><i>int</i></dt> 
<dd>Number of playback channels. (default: 2)  </dd> 
<dt><b>-I, --midi-ins </b><i>int</i></dt> 
<dd>Number of midi capture channels. (default: 1)  </dd> 
<dt><b>-O, --midi-outs </b><i>int</i></dt> 
<dd>Number of midi playback channels. (default: 1)  </dd> 
<dt><b>-r, --rate </b><i>int</i></dt> 
<dd>Sample rate. (default: 48000)  </dd> 
<dt><b>-p, --period </b><i>int</i></dt> 
<dd>Frames per period. (default: 1024)  </dd> 
<dt><b>-n, --num-periods </b><i>int</i></dt> 
<dd>Network latency setting in no. of periods. (default: 5)  </dd> 
<dt><b>-l, --listen-port </b><i>int</i></dt> 
<dd>The socket port we are listening on for sync packets. (default: 3000)  </dd> 
<dt><b>-f, --factor </b><i>int</i></dt> 
<dd>Factor for sample rate reduction. (default: 1)  </dd> 
<dt><b>-u, --upstream-factor </b><i>int</i></dt> 
<dd>Factor for sample rate reduction on the upstream. (default: 0)  </dd> 
<dt><b>-c, --celt </b><i>int</i></dt> 
<dd>Sets celt encoding and number of kbits per channel. (default: 0)  </dd> 
<dt><b>-b, --bit-depth </b><i>int</i></dt> 
<dd>Sample bit-depth (0 for float, 8 for 8bit and 16 for 16bit). (default: 0)  </dd> 
<dt><b>-t, --transport-sync </b><i>int</i></dt> 
<dd>Whether or not to slave the transport to the master transport. (default: true)  </dd> 
<dt><b>-a, --autoconf </b><i>int</i></dt> 
<dd>Whether or not to use Autoconfig, or just start. (default: true)  </dd> 
<dt><b>-R, --redundancy </b><i>int</i></dt> 
<dd>Send packets N times. (default: 1)  </dd> 
<dt><b>-e, --native-endian </b><i>int</i></dt> 
<dd>Don't convert samples to network byte order. (default: false)</dd> 
<dt><b>-J, --jitterval </b><i>int</i></dt> 
<dd>Attempted jitterbuffer microseconds on master. (default: 0)  </dd> 
<dt><b>-D, --always-deadline </b><i>int</i></dt> 
<dd>Always use deadline. (default: false)   </dd>
</dl> <h3>OSS BACKEND PARAMETERS</h3>
<dl> 
<dt><b>-r, --rate </b><i>int</i></dt> 
<dd>Sample rate. (default: 48000)  </dd> 
<dt><b>-p, --period </b><i>int</i></dt> 
<dd>Number of frames between JACK <b>process()</b> calls. This value must be a power of 2. If you need low latency, set <b>-p</b> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <b>--period</b> divided by <b>--rate</b>. (default: 1024)  </dd> 
<dt><b>-n, --nperiods </b><i>int</i></dt> 
<dd>Number of periods in the hardware buffer. The period size (<b>-p</b>) times <b>--nperiods</b> times four is the JACK buffer size in bytes. The JACK output latency in seconds is <b>--nperiods</b> times <b>--period</b> divided by <b>--rate</b>. (default: 2)  </dd> 
<dt><b>-w, --wordlength </b><i>int</i></dt> 
<dd>Sample size in bits. (default: 16)  </dd> 
<dt><b>-i, --inchannels </b><i>int</i></dt> 
<dd>Number of capture channels. (default: 2)  </dd> 
<dt><b>-o, --outchannels </b><i>int</i></dt> 
<dd>Number of playback channels. (default: 2)  </dd> 
<dt><b>-C, --capture </b><i>device_file</i></dt> 
<dd>Input device for capture. (default: /dev/dsp)  </dd> 
<dt><b>-P, --playback </b><i>device_file</i></dt> 
<dd>Output device for playback. (default: /dev/dsp)  </dd> 
<dt><b>-b, --ignorehwbuf </b><i>boolean</i></dt> 
<dd>Whether or not to ignore hardware period size. (default: false)  </dd> 
<dt><b>-e, --excl </b><i>boolean</i></dt> 
<dd>Request exclusive and direct access to the sound device. This avoids mixing and automatic audio conversion in the OSS driver, and the extra latency that comes with that. (default: false)  </dd> 
<dt><b>-I, --input-latency</b></dt> 
<dd>Extra input latency (frames). (default: 0)  </dd> 
<dt><b>-O, --output-latency</b></dt> 
<dd>Extra output latency (frames). (default: 0)   </dd>
</dl> <h3>SUN BACKEND PARAMETERS</h3>
<dl> 
<dt><b>-r, --rate </b><i>int</i></dt> 
<dd>Sample rate. (default: 48000)  </dd> 
<dt><b>-p, --period </b><i>int</i></dt> 
<dd>Number of frames between JACK <b>process()</b> calls. This value must be a power of 2. If you need low latency, set <b>-p</b> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <b>--period</b> divided by <b>--rate</b>. (default: 1024)  </dd> 
<dt><b>-n, --nperiods </b><i>int</i></dt> 
<dd>Number of periods in the hardware buffer. The period size (<b>-p</b>) times <b>--nperiods</b> times four (assuming 2 channels 16-bit samples) is the JACK buffer size in bytes. The JACK output latency in seconds is <b>--nperiods</b> times <b>--period</b> divided by <b>--rate</b>. (default: 2)  </dd> 
<dt><b>-w, --wordlength </b><i>int</i></dt> 
<dd>Sample size in bits. (default: 16)  </dd> 
<dt><b>-i, --inchannels </b><i>int</i></dt> 
<dd>Number of capture channels. (default: 2)  </dd> 
<dt><b>-o, --outchannels </b><i>int</i></dt> 
<dd>Number of playback channels. (default: 2)  </dd> 
<dt><b>-C, --capture </b><i>device_file</i></dt> 
<dd>Input device for capture. (default: /dev/audio)  </dd> 
<dt><b>-P, --playback </b><i>device_file</i></dt> 
<dd>Output device for playback. (default: /dev/audio)  </dd> 
<dt><b>-b, --ignorehwbuf </b><i>boolean</i></dt> 
<dd>Whether or not to ignore hardware period size. (default: false)   </dd>
</dl> <h3>PORTAUDIO BACKEND PARAMETERS</h3>
<dl> 
<dt><b>-c, --channel</b></dt> 
<dd>Maximum number of channels. (default: all available hardware channels)  </dd> 
<dt><b>-i, --channelin</b></dt> 
<dd>Maximum number of input channels. (default: all available hardware channels)  </dd> 
<dt><b>-I, --input-latency</b></dt> 
<dd>Extra input latency (frames). (default: 0)  </dd> 
<dt><b>-o, --channelout</b></dt> 
<dd>Maximum number of output channels. (default: all available hardware channels)  </dd> 
<dt><b>-O, --output-latency</b></dt> 
<dd>Extra output latency (frames). (default: 0)  </dd> 
<dt><b>-C, --capture</b></dt> 
<dd>Whether or not to capture. (default: true)  </dd> 
<dt><b>-P, --playback</b></dt> 
<dd>Whether or not to playback. (default: true)  </dd> 
<dt><b>-D, --duplex</b></dt> 
<dd>Capture and playback. (default: true)  </dd> 
<dt><b>-r, --rate</b></dt> 
<dd>Sample rate. (default: 48000)  </dd> 
<dt><b>-p, --period</b></dt> 
<dd>Frames per period, must be a power of 2. (default: 1024)  </dd> 
<dt><b>-n, --name</b></dt> 
<dd>Driver name. (default: none)  </dd> 
<dt><b>-z, --dither</b></dt> 
<dd>Dithering mode. (default: none)   </dd>
</dl> <h3>FIREWIRE BACKEND PARAMETERS</h3>
<dl> 
<dt><b>-d, --device </b><i>name</i></dt> 
<dd>The Firewire device <i>name</i> to use. If none is specified, JACK will try to use &quot;hw:0&quot;. To get a list of available Firewire devices, see <b>ffado-test</b>. It's recommended to use the GUID of a Firewire device to rule out any ambiguities. Once the GUID of the device is known (&quot;ffado-test ListDevices&quot;), it can be used like <b>-dguid:0xff2584e39b078a2e</b> to tell JACK which interface to use. Sometimes resetting the Firewire bus can help (&quot;ffado-test BusReset&quot;) if there is any problem. (default: hw:0)  </dd> 
<dt><b>-p, --period </b><i>int</i></dt> 
<dd>Number of frames between JACK <b>process()</b> calls. This value must be a power of 2. If you need low latency, set <b>-p</b> as low as you can go without seeing xruns. A larger period size yields higher latency, but makes xruns less likely. The JACK capture latency in seconds is <b>--period</b> divided by <b>--rate</b>. (default: 1024)  </dd> 
<dt><b>-n, --nperiods </b><i>int</i></dt> 
<dd>Number of periods of playback latency. Value must be greater or equal 2. In seconds, this corresponds to <b>--nperiods</b> times <b>--period</b> divided by <b>--rate</b>. (default: 3)  </dd> 
<dt><b>-r, --rate </b><i>int</i></dt> 
<dd>Sample rate. (default: 48000)  </dd> 
<dt><b>-C, --capture</b> [ <i>name</i> ]</dt> 
<dd>Provide only capture ports, unless combined with -D or -P. Optionally set capture device name.  </dd> 
<dt><b>-P, --playback</b> [ <i>name</i> ]</dt> 
<dd>Provide only playback ports, unless combined with -D or -C. Optionally set playback device name.  </dd> 
<dt><b>-D, --duplex</b></dt> 
<dd>Provide both capture and playback ports. This option is the default behaviour and can normally be omitted. -D can not be combined with -P or -C.  </dd> 
<dt><b>-I, --input-latency</b></dt> 
<dd>Extra input latency (frames). (default: 0)  </dd> 
<dt><b>-O, --output-latency</b></dt> 
<dd>Extra output latency (frames). (default: 0)  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>libffado verbose level. (default: 3)  </dd> 
<dt><b>-X, --snoop</b></dt> 
<dd>Snoop Firewire traffic. (default: false)  </dd> 
<dt><b>-h, --help</b> Print a brief usage message describing only the</dt> 
<dd><b>firewire</b> backend parameters.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Print usage message for the parameters specific to each backend.</p>

<dl> 
 
<dd><b>jackd -d alsa --help</b> <br/> <b>jackd -d coreaudio --help</b> <br/> <b>jackd -d net --help</b> <br/> <b>jackd -d dummy --help</b> <br/> <b>jackd -d firewire --help</b> <br/> <b>jackd -d oss --help</b> <br/> <b>jackd -d sun --help</b> <br/> <b>jackd -d portaudio --help</b></dd>
</dl>
<p>Run the JACK daemon with realtime priority using the first ALSA hardware card defined in <b>/etc/modules.conf</b>.</p>

<dl> 
 
<dd><b>jackstart --realtime --driver=alsa</b></dd>
</dl>
<p>Run the JACK daemon with low latency giving verbose output, which can be helpful for trouble-shooting system latency problems. A reasonably well-tuned system with a good sound card and a low-latency kernel can handle these values reliably. Some can do better. If you get xrun messages, try a larger buffer. Tuning a system for low latency can be challenging. Please consult the JACK FAQ for more suggestions.</p>

<dl> 
 
<dd><b>jackstart -Rv -d alsa -p 128 -n 2 -r 44100</b></dd>
</dl>
<p>Run <b>jackd</b> with realtime priority using the &quot;sblive&quot; ALSA device defined in ~/.asoundrc. Apply shaped dithering to playback audio.</p>

<dl> 
 
<dd><b>jackd -R -d alsa -d sblive --dither=shaped</b></dd>
</dl>
<p>Run <b>jackd</b> with no special privileges using the second ALSA hardware card defined in <b>/etc/modules.conf</b>. Any xruns reported by the ALSA backend will be ignored. The larger buffer helps reduce data loss. Rectangular dithering will be used for playback.</p>

<dl> 
 
<dd><b>jackd -d alsa -d hw:1 -p2048 -n3 --softmode -zr</b></dd>
</dl>
<p>Run <b>jackd</b> in full-duplex mode using the ALSA hw:0,0 device for playback and the hw:0,2 device for capture.</p>

<dl> 
 
<dd><b>jackd -d alsa -P hw:0,0 -C hw:0,2</b></dd>
</dl>
<p>Run <b>jackd</b> in playback-only mode using the ALSA hw:0,0 device.</p>

<dl> 
 
<dd><b>jackd -d alsa -P hw:0,0</b>   </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>JACK is evolving a mechanism for automatically starting the server when needed. Any client started without a running JACK server will attempt to start one itself using the command line found in the first line of <b>$HOME/.jackdrc</b> if it exists, or <b>/etc/jackdrc</b> if it does not. If neither file exists, a built-in default command will be used, including the <b>-T</b> flag, which causes the server to shut down when all clients have exited.</p>
<p>As a transition, this only happens when <b>$JACK_START_SERVER</b> is defined in the environment of the calling process. In the future this will become normal behavior. In either case, defining <b>$JACK_NO_START_SERVER</b> disables this feature.</p>
<p>To change where JACK looks for the backend drivers, set <b>$JACK_DRIVER_DIR</b>.</p>
<p><b>$JACK_DEFAULT_SERVER</b> specifies the default server name. If not defined, the string &quot;default&quot; is used. If set in their respective environments, this affects <b>jackd</b> unless its <b>--name</b> parameter is set, and all JACK clients unless they pass an explicit name to <b>jack_client_open()</b>.</p>
<p>Defining <b>$JACK_NO_AUDIO_RESERVATION</b> will bypass audio device reservation via session bus (DBus). This can be useful if JACK was compiled with DBus support but should run on a headless system.</p>
<p><b>$JACK_PROMISCUOUS_SERVER</b> enables an alternate way of handling the various shared resources (Unix sockets, semaphores, ...). In this mode, the generated names will not contain the user id anymore, and the permissions of those resources will be relaxed, allowing clients from different users to talk with the same server. Moreover, on platforms that support it (all POSIX variants), if set to a valid Unix group name or id, the permissions will be restricted to that group, so only members of that group will be able to launch clients that talk to this server. Important note: it must be set with the same value for both server and clients to work as expected.</p>
 <h2>SEE ALSO:</h2>
<p>&lt;<b>http://www.jackaudio.org/</b>&gt; <br/> The official JACK website with news, docs and a list of JACK clients.</p>
<p>&lt;<b>http://www.github.com/jackaudio/</b>&gt; <br/> The official JACK github code repository. Pull requests are welcome.</p>
<p>&lt;<b>http://lists.jackaudio.org/listinfo.cgi/jack-devel-jackaudio.org</b>&gt; <br/> The JACK developers' mailing list. Subscribe to take part in development of JACK or JACK clients. User questions are also welcome, there is no user-specific mailing list.</p>
<p>&lt;<b>http://www.jackosx.com/</b>&gt; <br/> Tools specific to the Mac OS X version of JACK.</p>
<p>&lt;<b>http://www.alsa-project.org/</b>&gt; <br/> The Advanced Linux Sound Architecture.</p>
<p>&lt;<b>http://www.ffado.org/</b>&gt; <br/> The Free Firewire Audio Drivers (FFADO) Site.</p>
<p>&lt;<b>irc.freenode.net#jack</b>&gt; <br/> Join the JACK community with your favourite IRC client.</p>

 <h2>BUGS</h2>
<p>Please report bugs as issues to the corresponding repository: <br/> &lt;<b>http://www.github.com/jackaudio/</b>&gt;</p>

 <h2>AUTHORS</h2>
<p>Architect and original implementer: Paul Davis</p>
<p>Original design group: Paul Davis, David Olofson, Kai Vehmanen, Benno Sennoner, Richard Guenther and other members of the Linux Audio Developers group.</p>
<p>Programming: Paul Davis, Jack O'Quin, Taybin Rutkin, Stéphane Letz, Fernando Pablo Lopez-Lezcano, Steve Harris, Jeremy Hall, Andy Wingo, Kai Vehmanen, Melanie Thielker, Jussi Laako, Tilman Linneweh, Johnny Petrantoni, Torben Hohn.</p>
<p>Manpage written by Stefan Schwandter, Jack O'Quin, Alexandre Prokoudine and Thomas Brand.</p>
<p>Create a PDF file from this manpage:</p>
<dl> 
 
<dd><b>man -t jackd | ps2pdf - &gt; jackd.pdf</b></dd>
</dl>
