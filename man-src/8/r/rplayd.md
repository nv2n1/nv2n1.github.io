---
title: "rplayd(8)"
name: "rplayd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rplayd/"
description: "rplayd – rplay sound server"
---

<p>rplayd – rplay sound server</p> <h2>SYNOPSIS</h2>
<pre><code>rplayd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>rplayd</b> is the sound server for the rplay audio system. The server listens for requests to play, pause, continue, and stop sounds using both the RPLAY and RPTP protocols. Normally RPLAY requests are received on port 5555/udp and RPTP on 5556/tcp. (Older ports 55555/udp and 55556/tcp are also supported) Access to the server is restricted using the <i>rplay.hosts</i> file.</p>
<p>rplayd can be started during the system boot process, via inetd, or by individual users. root access may be required depending on audio device permissions.</p>
<p>In most causes rplayd will play sounds that are available on the local disk. However, rplayd can be sent sounds via the network and rplayd can also contact other rplayds to share sound files. The index of all the local sound files is stored in <i>rplay.conf</i> and remote rplayds are specified in <i>rplay.servers.</i> Sounds received from other rplayds will be stored in a cache directory normally located in <i>/tmp/.rplay-cache.</i> Cache entries are expired on an LRU basis.</p>
<p>Many sound file formats are supported by rplayd. These include:</p>
<pre>    AU AIFF WAV VOC UB UL
    G.721 4-bit, G.723 3-bit, G.723 5-bit
    GSM
</pre>
<p>Other formats can be played using external helper applications which convert unknown file formats to CD quality data which can then be played by rplayd. See rplay.helpers(5)</p>
<p>Several sounds can be played at once and sounds can be played at any sample rate. rplayd can be configured to output many different formats using the various --audio options.</p>
<p>On some systems, namely Solaris and Linux, rplayd can read sounds directly from CDROM using CDDA. The special sound name <i>cdrom:</i> will play the entire CDROM. <i>cdrom:3-5</i> will play tracks 3 through 5.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-A DEVICE, --audio-device=DEVICE</i></dt> 
<dd>Use DEVICE for the audio device (/dev/dsp).</dd> 
<dt><i>-B N, --audio-bits=N</i></dt> 
<dd>Audio device bits per sample, 8 or 16.</dd> 
<dt><i>--audio-channels=N</i></dt> 
<dd>Number of audio channels to use, 1 == mono, 2 == stereo.</dd> 
<dt><i>-c N, --audio-close=N</i></dt> 
<dd>Close /dev/dsp after N idle seconds, disabled with 0 (5).</dd> 
<dt><i>-F N, --audio_flush=N</i></dt> 
<dd>Flush /dev/dsp after N idle seconds, disabled with 0 (-1). N = -1 : flush when spool is empty. N = -2 : flush after each audio write. (not recommended) N should be &lt;= to the audio close timeout.</dd> 
<dt><i>--audio-format=FORMAT</i></dt> 
<dd>Tell rplayd to write audio data using FORMAT, where FORMAT can be ulaw, linear-8, ulinear-8, linear-16, or ulinear-16. (linear = signed, ulinear = unsigned)</dd> 
<dt><i>--audio-fragsize=N</i></dt> 
<dd>Audio fragment size (0). The default size is zero which lets the audio driver pick the &quot;best&quot; size. The size specified must be a power of 2 greater than 16. Example: 256, 1024, 4096.</dd> 
<dt><i>--audio-info=INFO, --info=INFO, -i INFO</i></dt> 
<dd>Specify complete audio device information with one option. INFO is of the form: format,sample-rate,bits,channels Examples: `ulaw,8000,8,1' and `linear-16,44100,16,2' Also provided are: <br/> --audio-info-ulaw, --info-ulaw -&gt; ulaw,8000,8,1</dd> 
<dt><i>--audio-match</i></dt> 
<dd>Attempt to match the sample rate of the audio device with the sample rate of the current sound when no other sounds are playing. If the match fails, --audio-sample-rate is used. This option overrides --audio-bufsize.</dd> 
<dt><i>--audio-port=PORT[,PORT...]</i></dt> 
<dd>Output audio to the specified audio port(s). Valid ports are `speaker', `headphone', and `lineout'. Multiple ports can be specified using `speaker,headphone,lineout'</dd> 
<dt><i>-r N, --audio-rate=N</i></dt> 
<dd>Write the audio buffer N times per second (0).</dd> 
<dt><i>-R N, --audio-sample-rate=N</i></dt> 
<dd>Sample rate of the audio device.</dd> 
<dt><i>--auth</i></dt> 
<dd>Enable host access authentication.</dd> 
<dt><i>-D DIR, --cache-directory=DIR</i></dt> 
<dd>Use DIR for rplay.cache (/tmp/.rplay-cache).</dd> 
<dt><i>--cache-remove</i></dt> 
<dd>Remove the cache directory and all its contents when rplayd exists.</dd> 
<dt><i>-s N, --cache-size=N</i></dt> 
<dd>Maximum size in bytes of the rplay cache, disabled with 0 (8388608).</dd> 
<dt><i>--cdrom0=DEVICE, --cdrom1=DEVICE, --cdrom2=DEVICE, --cdrom3=DEVICE</i></dt> 
<dd>Specify the cdrom[0-3] to DEVICE mapping. For Solaris 2.x the default mapping is cdrom[0-3] -&gt; /vol/dev/aliases/cdrom[0-3]. Linux uses cdrom[0-3] -&gt; /dev/cdrom[0-3].</dd> 
<dt><i>-C FILE, --conf=FILE</i></dt> 
<dd>Use FILE for rplay.conf (/etc/rplay/rplay.conf).</dd> 
<dt><i>-T N, --connection-timeout=N</i></dt> 
<dd>Close idle RPTP connections after N seconds, disabled with 0 (300).</dd> 
<dt><i>-d, --debug</i></dt> 
<dd>Enable debug mode.</dd> 
<dt><i>-f HOST, --forward=HOST</i></dt> 
<dd>Forward all RPLAY packets to HOST.</dd> 
<dt><i>--fork</i></dt> 
<dd>Enable backgrounding rplayd at startup. (enabled)</dd> 
<dt><i>--group=GROUP</i></dt> 
<dd>Run with GROUP privs. (audio)</dd> 
<dt><i>--help</i></dt> 
<dd>Display helpful information.</dd> 
<dt><i>--helpers=FILE</i></dt> 
<dd>Use FILE for rplay.helpers (/etc/rplay/rplay.helpers).</dd> 
<dt><i>-H FILE, --hosts=FILE</i></dt> 
<dd>Use FILE for rplay.hosts (/etc/rplay/rplay.hosts).</dd> 
<dt><i>--inetd</i></dt> 
<dd>Enable inetd mode. (disabled)</dd> 
<dt><i>-L FILE, --log-file=FILE</i></dt> 
<dd>Use file for rplay.log (/tmp/rplay.log).</dd> 
<dt><i>-l N, --log-level=N</i></dt> 
<dd>Use logging level N where 0 &lt;= n &lt;= 4.</dd> 
<dt><i>--memory-cache-size=N</i></dt> 
<dd>Maximum size in bytes of the memory cache, disable caching with 0 (4194304).</dd> 
<dt><i>--memory-cache-sound-size=N</i></dt> 
<dd>Maximum size in bytes of a sound that can be cached in memory. A value of 0 means to try and cache all sounds. (2097152)</dd> 
<dt><i>-N, --no-audio</i></dt> 
<dd>Disable audio, RPTP file server mode.</dd> 
<dt><i>--no-auth</i></dt> 
<dd>Disable host access authentication.</dd> 
<dt><i>-n, --no-inetd</i></dt> 
<dd>Disable inetd mode. (disabled)</dd> 
<dt><i>--no-fork</i></dt> 
<dd>Disable backgrounding rplayd at startup. (enabled)</dd> 
<dt><i>--options-file=FILE</i></dt> 
<dd>Read rplayd options from FILE.</dd> 
<dt><i>--port=PORT, --rplay-port=PORT</i></dt> 
<dd>Use PORT as the RPLAY/UDP port. (5555) (--other-rplay-port may also be available)</dd> 
<dt><i>--rptp-port=PORT</i></dt> 
<dd>Use PORT as the RPTP/TCP port. (5556) (--other-rptp-port may also be available)</dd> 
<dt><i>-S FILE, --servers=FILE</i></dt> 
<dd>Use FILE for rplay.servers (/etc/rplay/rplay.servers).</dd> 
<dt><i>-t N, --timeout=N</i></dt> 
<dd>Exit after N idle seconds, disabled with 0 (0).</dd> 
<dt><i>--user=USER</i></dt> 
<dd>Run with USER privs. (nobody)</dd> 
<dt><i>-v, --version</i></dt> 
<dd>Print the rplay version and exit.</dd>
</dl> <h2>FILES</h2>
<pre>~/.rplaydrc
/tmp/.rplay-cache
/usr/local/etc/rplay.conf
/usr/local/etc/rplay.helpers
/usr/local/etc/rplay.hosts
/usr/local/etc/rplay.servers</pre> <h2>SEE ALSO</h2>
<p><i>rplay.conf</i>(5), <i>rplay.helpers</i>(5), <i>rplay.hosts</i>(5), <i>rplay.servers</i>(5), <i>rplay</i>(1), <i>rptp</i>(1)</p>
