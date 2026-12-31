---

title: "axcall(1)"
name: "axcall"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axcall/"
description: "axcall – make an AX.25, NET/ROM or Rose connection."
---

<p>axcall – make an AX.25, NET/ROM or Rose connection.</p> <h2>SYNOPSIS</h2>
<p>For AX.25 axcall [-b l|e] [-d] [-h] [-m s|e] [-p paclen] [-s mycall] [-r] [-t] [-T timeout] [-v] [-w window] [-W] port callsign [[via] digipeaters.....]</p><p>For NET/ROM axcall [-d] [-h] [-p paclen] [-r] [-t] [-T timeout] [-v] port callsign</p><p>For Rose axcall [-d] [-h] [-r] [-t] [-T timeout] [-v] port callsign address [[via] digipeater]</p><h2>DESCRIPTION</h2>
<p><b>Axcall</b> is the general purpose AX.25, NET/ROM and Rose connection program. As is normal in AX.25 it runs entirely in line mode. All CR/LF translation is done transparently. The program provides ASCII, YAPP, YAPP-C and 7+ file transfer facilities. Some of the options are only valid in AX.25 mode, the program will quietly ignore them if given in NET/ROM mode or in Rose mode.</p>
<p>This version of <b>axcall</b> incorporates many changes that include a much improved user interface. The port name is mandatory and is the name of the port which the connection will be made on. The port name may be either an AX.25, a NET/ROM port or a Rose port, <b>axcall</b> will determine which automatically.</p>
<p>When using NET/ROM the use of digipeaters is meaningless and is not supported. However when using Rose up to one digipeater may be specified, as well as the Rose address of the distant node and the callsign of the remote station. The Rose address must be ten digits long and it must exist in the Rose node tables. For Rose connects to work <b>axparms</b> must have been used to set a callsign/uid mapping for the userid in use.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-8</b></dt> 
<dd>UTF-8 encoding (default)</dd> 
<dt><b>-b l|e</b></dt> 
<dd>Sets the method of backoff to use with AX.25 connections. The default is taken from the port specification, but can be overridden by this option. Valid values are <b>l</b> for linear backoff, and <b>e</b> for exponential backoff.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on socket level debugging.</dd> 
<dt><b>-h</b></dt> 
<dd>Selects Slave mode.</dd> 
<dt><b>-i</b></dt> 
<dd>Use IBM850 encoding</dd> 
<dt><b>-m s|e</b></dt> 
<dd>Sets the AX.25 mode to use. The default is taken from the port specification, but can be overridden by this option. Valid values are <b>s</b> for normal (modulus 8) AX.25 operation, or <b>e</b> for extended (modulus 128) AX.25 operation.</dd> 
<dt><b>-p paclen</b></dt> 
<dd>Specify a specific maximum amount of data to be sent in each AX.25 packet.</dd> 
<dt><b>-r</b></dt> 
<dd>Selects Raw mode.</dd> 
<dt><b>-s mycall</b></dt> 
<dd>Connect using the specified source axcall (you may need to be root).</dd> 
<dt><b>-t</b></dt> 
<dd>Selects Talk mode.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-w window</b></dt> 
<dd>Specify a specific AX.25 window for this connection. Only valid in AX.25 mode.</dd> 
<dt><b>-S</b></dt> 
<dd>Be silent. Useful for using axcall in shellscripts (together with option -r) in order to be really transparent.</dd> 
<dt><b>-R</b></dt> 
<dd>Disable all remote commands like autobin (#BIN#), 7plus downloads, //echo, etc. This is useful for scripting where you just don't like the remote site to trigger uncaught conditions here.</dd> 
<dt><b>-T timeout</b></dt> 
<dd>Set idle timeout seconds after a connection will be closed automatically when there's no data being transferred (in- and outbound). If timeout is set to 3600, the connection will close after 1h inactivity. A value of 0.5 is 500ms.</dd> 
<dt><b>-W</b></dt> 
<dd>Wait for remote disconnect even if stdin is closed. Normally, &quot;echo q | axcall ax0 db0fhn&quot; closes immediately after &quot;echo q&quot; terminates; thus we never see the greeting from db0fhn. With the -W option, axcall waits until the ax25-connection is disconnected (i.e. db0fhn disconnects after &quot;q&quot; command). Very useful for scripting. You might like to combine it with the -T option.</dd>
</dl>
<p>The axcall program interprets lines beginning with a '~' specially. The following '~' escapes are available.</p>
<dl> 
<dt><b>~?</b></dt> 
<dd>List escapes</dd> 
<dt><b>~~</b></dt> 
<dd>A ~ symbol</dd> 
<dt><b>~.</b></dt> 
<dd>Close connection</dd> 
<dt><b>~! [command]</b></dt> 
<dd>Run a command</dd> 
<dt><b>~0</b></dt> 
<dd>Change to Raw mode</dd> 
<dt><b>~1</b></dt> 
<dd>Change to Slave mode</dd> 
<dt><b>~2</b></dt> 
<dd>Change to Talk mode</dd> 
<dt><b>~8</b></dt> 
<dd>UTF-8 encoding</dd> 
<dt><b>~a</b></dt> 
<dd>Start a file transfer (Autobin)</dd> 
<dt><b>~b</b></dt> 
<dd>Start a file transfer (Binary)</dd> 
<dt><b>~c</b></dt> 
<dd>Close the logfile</dd> 
<dt><b>~h</b></dt> 
<dd>List escapes</dd> 
<dt><b>~i</b></dt> 
<dd>IBM850 encoding</dd> 
<dt><b>~o [filename]</b></dt> 
<dd>Open a logfile (default 'logfile.txt')</dd> 
<dt><b>~r</b></dt> 
<dd>Reconnect to remote station</dd> 
<dt><b>~s</b></dt> 
<dd>Stop an upload</dd> 
<dt><b>~u [filename]</b></dt> 
<dd>Upload a file (ASCII upload)</dd> 
<dt><b>~yu [filename]</b></dt> 
<dd>Upload a file (YAPP upload)</dd> 
<dt><b>~yd [filename]</b></dt> 
<dd>Download a file (YAPP download)</dd> 
<dt><b>~z</b></dt> 
<dd>Suspend program</dd>
</dl>
<p>The program provides no terminal emulation features. These are left up to the console facilities of the terminal in use. The program is however '8 bit clean'.</p> <h2>FILES</h2>
<pre>/proc/net/nr_nodes
/proc/net/rose_nodes
/etc/ax25/axports
/etc/ax25/nrports
/etc/ax25/rsports</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-axlisten/">axlisten</a></b>(1), <b><a href="/docs/linux/man/1-mheard/">mheard</a></b>(1), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/4-rose/">rose</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/5-nrports/">nrports</a></b>(5), <b><a href="/docs/linux/man/5-rsports/">rsports</a></b>(5), <b><a href="/docs/linux/man/8-axparms/">axparms</a></b>(8), <b><a href="/docs/linux/man/8-nrparms/">nrparms</a></b>(8), <b><a href="/docs/linux/man/8-rsparms/">rsparms</a></b>(8).</p> <h2>AUTHORS</h2>
<pre>Alexander Tietzel DG6XA &lt;TIETZE_A@etech.fh-hamburg.de&gt;
Joerg Reuter DL1BKE &lt;jreuter@poboxes.com&gt;
Alan Cox GW4PTS &lt;alan@cymru.net&gt;
Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;
Steve Henson G6IXS &lt;shenson@nyx.cs.du.edu&gt;</pre>
