---

title: "irsend(1)"
name: "irsend"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irsend/"
description: "irsend – basic LIRC program to send infra-red commands"
---

<p><b>irsend</b> - basic LIRC program to send infra-red commands</p> <h2>SYNOPSIS</h2>
<pre><code>irsend [options] send_once &lt;remote&gt; &lt;code&gt; [code...]
irsend [options] send_start &lt;remote&gt; &lt;code&gt;
irsend [options] send_stop &lt;remote&gt; &lt;code&gt;
irsend [options] list &lt;remote&gt; &lt;code&gt;
irsend [options] set_transmitters &lt;num&gt; [num...]
irsend [options] simulate &lt;button press packet&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Asks the <b>lircd</b> daemon to send one or more CIR (Consumer Infra-Red) commands. This is intended for remote control of electronic devices such as TV boxes, HiFi sets, etc.</p>
<p><b>irsend</b> supports six sub-commands:</p>
<pre><b>send_once</b>         - send one or more code(s) once
<b>send_start</b>        - start repeating a code.
<b>send_stop</b>         - stop repeating code.
<b>list</b>              - list configured remote items
<b>set_transmitters</b>  - set active transmitters
<b>simulate</b>          - simulate IR event</pre>
<p><i>remote</i> is the name of a remote, as described in the <b>lircd</b> configuration file.</p>
<p><i>code</i> is the name of a remote control key of <i>remote</i>, as it appears in the <b>lircd.conf</b> configuration file.</p>
<p><i>num</i> is the transmitter number of the hardware device.</p>
<p>For the <b>list</b> command, <i>remote</i> and/or <i>code</i> can be empty:</p>
<dl> 
 
<dd> <pre><b>list</b>   &quot;&quot;    &quot;&quot;   - list all configured remote names
<b>list</b> <i>remote</i>  &quot;&quot;   - list all codes of <i>remote</i>
<b>list</b> <i>remote</i> <i>code</i>  - list only <i>code</i> of <i>remote</i></pre> </dd>
</dl>
<p>The <b>simulate</b> command only works if it has been explicitly enabled in lircd using the --allow-simulate option. The required <i>button press packet</i> should formatted as a socket broadcast message documented in <b><a href="/docs/linux/man/8-lircd/">lircd</a>(8)</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display usage summary.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version.</dd> 
<dt><b>-d</b> <b>--device</b>=<i>device</i></dt> 
<dd>Use given lircd socket [/var/run/lirc/lircd].</dd> 
<dt><b>-a</b> <b>--address</b>=<i>host[</i>:port]</dt> 
<dd>Connect to lircd at this address.</dd> 
<dt>-# <b>--count</b>=<i>n</i></dt> 
<dd>Send command n times.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>LIRC_SOCKET_PATH</dt> 
<dd>The lircd socket to connect to, defaults to a hardcoded default value /var/run/lirc/lircd</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/lirc/lircd.conf</i></dt> 
<dd>Default <b>lircd</b> configuration file. It should contain all the remotes, their infra-red codes and the corresponding timing and waveform details.  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If <b>lircd</b> is not running (or /var/run/lirc/lircd lacks write permissions) <b>irsend</b> aborts with the following diagnostics:</p>
<pre>&quot;irsend: could not connect to socket&quot;
&quot;irsend: Connection refused&quot; (or &quot;Permission denied&quot;).</pre> <h2>EXAMPLES</h2>
<pre>irsend LIST DenonTuner &quot;&quot;
irsend SEND_ONCE  DenonTuner PROG-SCAN
irsend SEND_ONCE  OnkyoAmpli VOL-UP VOL-UP VOL-UP VOL-UP
irsend SEND_START OnkyoAmpli VOL-DOWN ; sleep 3
irsend SEND_STOP  OnkyoAmpli VOL-DOWN
irsend SET_TRANSMITTERS 1
irsend SET_TRANSMITTERS 1 3 4
irsend SIMULATE &quot;0000000000000476 00 OK TECHNISAT_ST3004S&quot;</pre> <h2>DRIVER LOADING</h2>
<p>Drivers are loaded dynamically. The directory used for this is determined by (falling priority):</p>
<ul> <li>The environment variable LIRC_PLUGINDIR.</li> <li>The 'plugindir' entry in the [lircd] section of the lirc_options.conf file.</li> <li>A hardcoded default (/usr/lib/aarch64-linux-gnu/lirc/plugins).</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-lircd/">lircd</a>(8), <br/> <a href="/docs/linux/man/1-mode2/">mode2</a>(1), <br/> <a href="/docs/linux/man/1-xmode2/">xmode2</a>(1), <br/> <a href="/docs/linux/man/1-irrecord/">irrecord</a>(1), <br/> irw(1)</p>
