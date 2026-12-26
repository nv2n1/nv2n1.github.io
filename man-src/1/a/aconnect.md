---

title: "aconnect(1)"
name: "aconnect"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aconnect/"
description: "aconnect – ALSA sequencer connection manager"
---

<p>aconnect – ALSA sequencer connection manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>aconnect [-d] [-options] sender receiver
  
  aconnect -i|-o [-options]
  
  aconnect -x</code></pre><h2>DESCRIPTION</h2>
<p><b>aconnect</b> is a utility to connect and disconnect two existing ports on ALSA sequencer system. The ports with the arbitrary subscription permission, such as created by <b>aseqview(1),</b> can be connected to any (MIDI) device ports using <b>aconnect.</b> For example, to connect from port 64:0 to 65:0, run as follows:</p>
<dl> 
 
<dd>% aconnect 64:0 65:0</dd>
</dl>
<p>The connection is one-way, and the whole data to the sender port (64:0) is redirected to the receiver port (65:0). When another port (e.g. 65:1) is attached to the same sender port, the data is sent to both receiver ports. For disconnection, use <b>-d</b> option.</p>

<pre>% aconnect -d 64:0 65:0
</pre>
<p>The address can be given using the client's name.</p>

<pre>% aconnect External:0 Emu8000:1
</pre>
<p>Then the port 0 of the client matching with the string &quot;External&quot; is connected to the port 1 of the client matching with the &quot;Emu8000&quot;.</p>
<p>Another function of <b>aconnect</b> is to list the present ports on the given condition. The input ports, which may become <i>sender</i> ports, can be listed with <b>-i</b> option.</p>

<pre>% aconnect -i
client 0: 'System' [type=kernel]
    0 'Timer           '
    1 'Announce        '
client 64: 'External MIDI-0' [type=kernel]
    0 'MIDI 0-0        '
</pre>
<p>Similarly, to see the output ports, use <b>-o</b> flag.</p>
<p>You can remove all existing exported connections using <b>-x</b> option. This function is useful for terminating the ALSA drivers, because the modules with sequencer connections cannot be unloaded unless their connections are removed.</p>
 <h2>OPTIONS</h2> <h3>CONNECTION MANAGEMENT</h3>
<dl> 
<dt><b>-d, --disconnect</b></dt> 
<dd>Disconnect the given subscription.</dd> 
<dt><b>-e, --exclusive</b></dt> 
<dd>Connect ports with exclusive mode. Both sender and receiver ports can be no longer connected by any other ports.</dd> 
<dt><b>-r, --real queue</b></dt> 
<dd>Convert time-stamps of event packets to the current value of the given <i>real-time</i> queue. This is option is, however, not so useful, since the receiver port must use (not necessarily own) the specified queue.</dd> 
<dt><b>-t, --tick queue</b></dt> 
<dd>Like <b>-r</b> option, but time-stamps are converted to the current value of the given <i>tick</i> queue.  </dd>
</dl> <h3>LIST PORTS</h3>
<dl> 
<dt><b>-i, --input</b></dt> 
<dd>List existing input (readable) ports. This option is exclusive to <b>-o.</b></dd> 
<dt><b>-o, --output</b></dt> 
<dd>List existing output (writable) ports. This option is exclusive to <b>-i.</b></dd> 
<dt><b>-a, --all</b></dt> 
<dd>List inactive ports, too.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>List the current connection status. The connected and connecting ports from/to each port are listed together. The suffix flag <b>[ex]</b> means the connection is exclusive. The suffix flag <b>[real:#]</b> and <b>[tick:#]</b> mean the connection includes real-time and tick conversion on the listed queue, respectively.  </dd>
</dl> <h3>REMOVE ALL CONNECTIONS</h3>
<dl> 
<dt><b>-x, --removeall</b></dt> 
<dd>Remove all exported connections.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-aseqnet/">aseqnet</a>(1), aseqview(1)</p>
 <h2>AUTHOR</h2>
<p>Takashi Iwai &lt;tiwai@suse.de&gt;</p>
