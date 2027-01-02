---
title: "sshvnc(1)"
name: "sshvnc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshvnc/"
description: "ssvnc – a GUI wrapper for SSL and SSH VNC connections."
---

<p>ssvnc – a GUI wrapper for SSL and SSH VNC connections.</p> <h2>SYNOPSIS</h2>
<pre><code>ssvnc
ssvnc [host][:display]
ssvnc [saved-profile-name]
ssvnc [options] [host-or-profile]
ssvnc -cmd [ssvnc_cmd-args]
ssvnc -viewer [viewer-args]
ssvnc --help</code></pre><h2>DESCRIPTION</h2>
<p><b>ssvnc</b> is a tcl/tk gui wrapper that runs on Unix, MacOSX, and Windows. It sets up an SSL or SSH tunnel to the remote VNC Server and then launches the VNC viewer (either the one provided or another one that you have specified) to use that encrypted tunnel to connect to the VNC Server. The use of Proxies and Gateways to make the connections is implemented.</p>
<p>Once you have started the SSVNC gui, you can click on the buttons &quot;Help&quot;, &quot;Options -&gt; Help&quot;, &quot;Certs -&gt; Help&quot;, etc. for much information on how to use and configure the tool.</p>
<p>In short, you supply a VNC server &quot;hostname:display&quot; in the &quot;VNC Host:Display&quot; entry box and then press the &quot;Connect&quot; button to connect to the server via SSL (stunnel). E.g. &quot;far-away.east:0&quot;. Port numbers are also allowed, e.g. far-away.east:5905.</p>
<p>Or supply user@hostname:display and click on the &quot;Use SSH&quot; option, then press the &quot;Connect&quot; button to connect to the server via an SSH tunnel. E.g. &quot;fred@far-away.east:0&quot;.</p>
<p>Note it is also possible to disable the use of SSL/SSH encryption tunnels by using a vnc:// or Vnc:// prefix before host:display. Shift+Ctrl-E is a short-cut to add/remove it. See also the <b>-noenc</b> option below for the 'No Encryption' button.</p>
<p>Normally you do not specify any command line options. You simply run <b>ssvnc</b> and use the GUI that starts up.</p>
<p>However, as shortcuts you can supply a VNC host:display (or host:port) on the command line to connect to immediately (the GUI is started and the connection is initiated). For example, &quot;<b>ssvnc far-away.east:0</b>&quot; Instead of a host:display, you can specify the name of a saved profile to automatically load that profile and then connect to its server. For example &quot;<b>ssvnc far</b>&quot;, if you named the profile &quot;far&quot;. You can use the <b>-profiles</b> option to list the profiles you have saved.</p>
<p>The related commands <b>sshvnc</b> and <b>tsvnc</b> start up the GUI in simplified modes: SSH Only Mode, and Terminal Services Mode, respectively. See below and the application Help for more information on the modes.</p>
<p>You can also place certain settings in your ~/.ssvncrc, see the SSVNC Help panel ('Tips') for more info.</p>
<p>The <b>-cmd</b> option does not start the GUI, it runs the command line utility <b>ssvnc_cmd</b> directly with the given arguments. <b>ssvnc_cmd</b> can launch the viewer directly (<b>-viewer ...</b>) or, by default, the <b>ss_vncviewer</b> SSL/SSH tunnel wrapper script. See its help output for more information.</p>
<p>There are also some command line options described as follows.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b>, <b>-h</b></dt> 
<dd>Prints out to the terminal a brief description and the options.</dd> 
<dt><b>--help</b></dt> 
<dd>Starts up the GUI as though the 'Help' button was pressed to show the main Help panel.</dd> 
<dt><b>-cmd</b> <i>[ssvnc_cmd-args]</i></dt> 
<dd>Launch the ssvnc_cmd utility command directly (no GUI) with the given arguments (for use when ssvnc_cmd is not in one's PATH.) If neither ssvnc_cmd nor ssvncviewer is in PATH, one can launch the viewer directly via: ssvnc -cmd -viewer [viewer-args] See the next option -viewer for an alias.</dd> 
<dt><b>-viewer</b> <i>[viewer-args]</i></dt> 
<dd>Shorthand for ssvnc -cmd -viewer [viewer-args].</dd> 
<dt><b>-profiles</b></dt> 
<dd>List the saved SSVNC profiles you have created. A profile is a destination host with specific parameter settings.</dd> 
<dt><b>-list</b></dt> 
<dd>Same as <b>-profiles</b></dd> 
<dt><b>-ssh</b></dt> 
<dd>Start in &quot;SSH Only Mode&quot;. No SSL aspects are shown. Same as running the command <b>sshvnc</b></dd> 
<dt><b>-ts</b></dt> 
<dd>Start in &quot;Terminal Services Mode&quot;. This is like &quot;SSH Only Mode&quot;, but simpler and assumes <b>x11vnc</b> is available on the remote side to start and manage X and VNC sessions. Same as running the command <b>tsvnc</b></dd> 
<dt><b>-tso</b></dt> 
<dd>Same as <b>-ts</b> &quot;Terminal Services Mode&quot;, however never let the user leave this mode (no button to switch modes is provided.) Same as SSVNC_TS_ALWAYS=1.</dd> 
<dt><b>-ssl</b></dt> 
<dd>Force the full GUI Mode: both SSL and SSH. This is the default. Same as <b>-ss</b>.</dd> 
<dt><b>-nv</b></dt> 
<dd>Toggle the &quot;Verify All Certs&quot; button to be off at startup.</dd> 
<dt><b>-nvb</b></dt> 
<dd>Never show the &quot;Verify All Certs&quot; button. Same as SSVNC_NO_VERIFY_ALL_BUTTON=1.</dd> 
<dt><b>-bigger</b></dt> 
<dd>Make the Profile Selection Dialog window bigger. Same as SSVNC_BIGGER_DIALOG=1.</dd> 
<dt><b>-noenc</b></dt> 
<dd>Start off in a mode where a 'No Encryption' check button is present. You can toggle the mode with Ctrl-E. Same as SSVNC_DISABLE_ENCRYPTION_BUTTON=1. Or <i>noenc=1</i> in ~/.ssvncrc. Selecting no encryption is the same as the vnc:// and Vnc:// prefixes described below. The <b>-noenc</b> mode is now the default, use <b>-enc</b> or <i>noenc=0</i> for the opposite behavior.</dd> 
<dt><b>-killstunnel</b></dt> 
<dd>On Windows, automatically terminate the STUNNEL process when the viewer exits instead of prompting you (same as <i>killstunnel=1</i> in ssvnc_rc or toggle in Options menu)</dd> 
<dt><b>-nokillstunnel</b></dt> 
<dd>On Windows, disable <b>-killstunnel</b> mode. Same as <i>killstunnel=0</i> in ssvnc_rc or toggle in Options menu. Note that <b>-killstunnel</b> mode is now the default.</dd> 
<dt><b>-mycert</b> <i>/path/to/mycert.pem</i></dt> 
<dd>Set the default &quot;MyCert&quot; to be <i>/path/to/mycert.pem</i>. Same as <b>-cert</b>. If the file does not exist, ~/.vnc/certs is prefixed and tried. You can also set <i>mycert=/path/to/mycert.pem</i> in ~/.ssvncrc.</dd> 
<dt><b>-cacert</b> <i>/path/to/cacert.crt</i></dt> 
<dd>Set the default &quot;ServerCert&quot; to be <i>/path/to/cacert.crt</i>. Same as <b>-ca</b>. If the file does not exist, ~/.vnc/certs is prefixed and tried. You can also set <i>cacert=/path/to/cacert.crt</i> in ~/.ssvncrc.</dd> 
<dt><b>-crl</b> <i>/path/to/mycrl.pem</i></dt> 
<dd>Set the default Certificate Revocation List to be <i>/path/to/mycrl.pem</i>. If the file does not exist, ~/.vnc/certs is prefixed and tried. You can also set <i>crl=/path/to/mycrl.pem</i> in ~/.ssvncrc.</dd>
</dl> <h2>URL NOTATION</h2>
<p>Here are all of our URL-like prefixes that you can put in front of host:display (or host:port):</p>
<p>For SSL: vncs:// vncssl:// and vnc+ssl://</p>
<p>For SSH: vncssh:// and vnc+ssh://</p>
<p>For No Encryption: vnc:// and Vnc://</p>
<p>Examples:</p>
<p>To quickly make an SSL connection: <b>ssvnc vncs://snoopy.com:0</b></p>
<p>To quickly make an SSH connection: <b>ssvnc vnc+ssh://fred@snoopy.com:0</b></p>
<p>To quickly make a direct connection: <b>ssvnc Vnc://snoopy.com:0</b></p>
<p>The above will also work in the &quot;VNC Host:Display&quot; entry box in the GUI. Press the &quot;Connect&quot; button after entering them.</p>
<p>The difference between vnc:// and Vnc:// is that the latter one will not prompt you whether you really want to make an unencrypted connection or not.</p> <h2>FILES</h2>
<p>Your SSVNC vnc profiles are stored in the <b>$HOME/.vnc/profiles</b> directory. They end in suffix <b>.vnc</b></p>
<p>Your SSVNC vnc certificates and keys are stored in the <b>$HOME/.vnc/certs</b> directory. They typically end in <b>.pem</b> (both certificate and private key) or <b>.crt</b> (certificate only).</p>
<p>You can put a few global parameters (e.g. mode=sshvnc) in your <b>$HOME/.ssvncrc</b> file (<b>ssvnc_rc</b> on Windows); see the application Help for more information.</p>
 <h2>FONTS</h2>
<p>The following is from Tip 18 in the Help panel.</p>
<p>Fonts: To change the tk fonts, set these environment variables before starting up ssvnc: SSVNC_FONT_DEFAULT and SSVNC_FONT_FIXED. For example:</p>
<p>% env SSVNC_FONT_DEFAULT='helvetica -20 bold' ssvnc</p>
<p>% env SSVNC_FONT_FIXED='courier -14' ssvnc</p>
<p>or set both of them at once.</p>
<p>To achieve the same effect, you can also set parameters in your ~/.ssvncrc file, for example:</p>
<p>font_default=helvetica -20 bold</p>
<p>font_fixed=courier -14</p>
 <h2>SEE ALSO</h2>
<p><b>ssvncviewer</b><b>(1), </b><b><a href="/docs/linux/man/1-vncviewer/">vncviewer</a></b>(1), <b><a href="/docs/linux/man/8-stunnel/">stunnel</a></b>(8), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b>x11vnc</b>(1), <b><a href="/docs/linux/man/1-vncserver/">vncserver</a></b>(1) http://www.karlrunge.com/x11vnc http://www.karlrunge.com/x11vnc/ssvnc.html</p> <h2>AUTHORS</h2>
<p>Karl J. Runge &lt;runge@karlrunge.com&gt; wrote the SSVNC gui (tcl/tk) and associated wrapper scripts, and added features to the unix vncviewer source code.</p>
