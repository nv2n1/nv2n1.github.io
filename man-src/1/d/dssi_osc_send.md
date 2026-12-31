---

title: "dssi_osc_send(1)"
name: "dssi_osc_send"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dssi_osc_send/"
description: "dssi_osc_send – send OSC messages to DSSI applications."
---

<p>dssi_osc_send – send OSC messages to DSSI applications.</p> <h2>SYNOPSIS</h2>
<pre><code>dssi_osc_send &lt;option&gt; &lt;OSC URL&gt; &lt;values&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>dssi_osc_send</b> sends DSSI OSC methods to DSSI applications. <b>dssi_osc_send</b> is typically used to control DSSI hosts (possibly for scripted operation), or to test DSSI user interfaces.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Send a `control' message. Requires two values to be supplied in the &lt;values&gt; section: control port and value. For example, to set control port 1 to 0.1: <br/> dssi_osc_send -c &lt;OSC URL&gt; 1 0.1</dd> 
<dt><b>-p</b></dt> 
<dd>Send a `program' message. Requires two values to be supplied in the &lt;values&gt; section: bank and program number. For example, to select bank 0 program number 7: <br/> dssi_osc_send -p &lt;OSC URL&gt; 0 7</dd> 
<dt><b>-m</b></dt> 
<dd>Send `midi' message. Requires four numbers to be supplied in the &lt;values&gt; section. For example, to send a note on, middle C, velocity 64: <br/> dssi_osc_send -m &lt;OSC URL&gt; 0 144 60 64</dd> 
<dt><b>-C</b></dt> 
<dd>Send a `configure' message. The &lt;values&gt; are the key and value pair. For example, to send key `load' and value `/tmp/patches.pat': <br/> dssi_osc_send -C &lt;OSC URL&gt; load /tmp/patches.pat</dd> 
<dt><b>-s</b></dt> 
<dd>Send a `show' message. <br/> dssi_osc_send -s &lt;OSC URL&gt;</dd> 
<dt><b>-h</b></dt> 
<dd>Send a `hide' message. <br/> dssi_osc_send -h &lt;OSC URL&gt;</dd> 
<dt><b>-q</b></dt> 
<dd>Send a `quit' message. <br/> dssi_osc_send -q &lt;OSC URL&gt;</dd> 
<dt><b>-e</b></dt> 
<dd>Send a `exiting' message. <br/> dssi_osc_send -e &lt;OSC URL&gt;</dd> 
<dt><b>&lt;OSC URL&gt;</b></dt> 
<dd>The URL to connect to. For example: <br/> osc.udp://localhost:19383/dssi/test.1 <br/> osc.udp://my.host.org:10886/dssi/xsynth-dssi/Xsynth/chan00</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dssi_osc_update/">dssi_osc_update</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was originally created by Mark Hymers from the help text of the application, for the Debian project (but may be freely used by others).</p>
