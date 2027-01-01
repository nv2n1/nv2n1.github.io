---

title: "qjackctl(1)"
name: "qjackctl"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qjackctl/"
description: "qjackctl – User interface for controlling JACK (Jack Audio Connection Kit)"
---

<p>qjackctl – User interface for controlling JACK (Jack Audio Connection Kit)</p> <h2>SYNOPSIS</h2>
<pre><code>qjackctl [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>qjackctl</b> command-line options.</p>
<p><b>QjackCtl</b> is used for controlling the Jack Audio Connection Kit (JACK) and as a patchbay for ALSA MIDI and JACK MIDI devices. <b>QjackCtl</b> also has support for the JACK transport control protocol, so you can use it to start and stop the JACK transport. Once you start qjackctl, you get presented with a single GUI window, the buttons are self-explanatory and have tooltips.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--start</b></p>
<dl> 
 
<dd>Start JACK audio server immediately</dd>
</dl>
<p><b>-p</b>, <b>--preset</b>=[<i>label</i>]</p>
<dl> 
 
<dd>Set default settings preset name</dd>
</dl>
<p><b>-a</b>, <b>--active-patchbay</b>=[<i>path</i>]</p>
<dl> 
 
<dd>Set active patchbay definition file</dd>
</dl>
<p><b>-n</b>, <b>--server-name</b>=[<i>label</i>]</p>
<dl> 
 
<dd>Set default JACK audio server name</dd>
</dl>
<p><b>-?</b>, <b>--help</b></p>
<dl> 
 
<dd>Displays help on command-line options.</dd>
</dl>
<p><b>-v</b>, <b>--version</b></p>
<dl> 
 
<dd>Show version information.</dd>
</dl> <h2>D-BUS INTERFACE</h2>
<p>Enable 'Setup &gt; Misc &gt; Other &gt; Enable D-Bus interface' to use the D-Bus interface commands as shown below. <br/>
</p>
<p><b>dbus-send --system / org.rncbc.qjackctl.start</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.stop</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.reset</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.main</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.messages</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.status</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.session</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.connections</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.patchbay</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.graph</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.rewind</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.backward</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.play</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.pause</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.forward</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.setup</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.about</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.quit</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.preset string</b>:[<i>label</i>]</p>
<p><b>dbus-send --system / org.rncbc.qjackctl.active-patchbay string</b>:[<i>path</i>]</p>
<p><b>dbus-send --system / org.rncbc.qjackctl.load</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.save</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.savequit</b></p>
<p><b>dbus-send --system / org.rncbc.qjackctl.savetemplate</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jackd/">jackd</a></b>(1)</p> <h2>FILES</h2>
<p>Configuration settings are stored in ~/.config/rncbc.org/QjackCtl.conf</p> <h2>AUTHOR</h2>
<p>QjackCtl was written by Rui Nuno Capela.</p>
<p>This manual page was written by Guenter Geiger &lt;geiger@debian.org&gt;, for the Debian project (but may be used by others).</p>
