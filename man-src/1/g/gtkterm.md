---

title: "gtkterm(1)"
name: "gtkterm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtkterm/"
description: "GTKTerm – A simple GTK+ serial port terminal"
---

<p>GTKTerm – A simple GTK+ serial port terminal</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtkterm [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gtkterm</b> is a simple GTK+ terminal used to communicate with the serial port.</p>
 <h2>OPTIONS</h2>
<p><b>gtkterm</b> accepts the following options:</p>
<p><b>-h, --help</b> Help screen.</p>
<dl> 
<dt><b>-c, --config &lt;configuration&gt;</b></dt> 
<dd>Load configuration (default is &quot;default&quot;).</dd> 
<dt><b>-p, --port &lt;device&gt;</b></dt> 
<dd>Serial port device (default /dev/ttyS0).</dd> 
<dt><b>-s, --speed &lt;speed&gt;</b></dt> 
<dd>Serial port speed (default 115200).</dd> 
<dt><b>-b, --bits &lt;bits&gt;</b></dt> 
<dd>Number of bits (default 8).</dd> 
<dt><b>-t, --stopbits &lt;stopbits&gt;</b></dt> 
<dd>Number of stopbits (default 1).</dd> 
<dt><b>-a, --parity &lt;odd | even&gt;</b></dt> 
<dd>Partity (default none).</dd> 
<dt><b>-w, --flow &lt;Xon | CTS&gt;</b></dt> 
<dd>Flow control (default none).</dd> 
<dt><b>-d, --delay &lt;ms&gt;</b></dt> 
<dd>End of line delay in ms (default none).</dd> 
<dt><b>-r, --char &lt;char&gt;</b></dt> 
<dd>Wait for a special char at end of line (default none).</dd> 
<dt><b>-f, --file &lt;filename&gt;</b></dt> 
<dd>Default file to send (default none).</dd> 
<dt><b>-e, --echo</b></dt> 
<dd>Set local echo.</dd> 
<dt><b>-x, --rts_time_before &lt;ms&gt;</b></dt> 
<dd>For rs485, time in ms before transmit with rts on</dd> 
<dt><b>-y, --rts_time_after &lt;ms&gt;</b></dt> 
<dd>For rs485, time in ms after transmit with rts on</dd> 
<dt><b>-e, --echo</b></dt> 
<dd>Switch on local echo</dd> 
<dt><b>-L, --disable-port-lock</b></dt> 
<dd>Do not lock serial port. Allows to send to serial port from different terminals.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>gtkterm</b> was written by Julien Schmitt. Maintained at https://github.com/Jeija/gtkterm by Willem van den Akker, Florian Euchner</p>

<p>This manual page was written by Sebastien Bacher &lt;seb128@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
