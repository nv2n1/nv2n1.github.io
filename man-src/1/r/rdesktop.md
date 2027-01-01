---

title: "rdesktop(1)"
name: "rdesktop"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdesktop/"
description: "rdesktop – Remote Desktop Protocol client"
---

<p><i>rdesktop</i> - Remote Desktop Protocol client</p> <h2>SYNOPSIS</h2>
<pre><code>rdesktop [options] server[:port]</code></pre><h2>DESCRIPTION</h2>
<p><i>rdesktop</i> is a client for Remote Desktop Protocol (RDP), used in a number of Microsoft products. It is known to work with Microsoft Windows server versions ranging from NT 4 terminal server to Windows Server 2012 R2.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u &lt;username&gt;</b></dt> 
<dd>Username for authentication on the server.</dd> 
<dt><b>-d &lt;domain&gt;</b></dt> 
<dd>Domain for authentication.</dd> 
<dt><b>-s &lt;shell&gt;</b></dt> 
<dd>Startup shell for the user - starts a specific application instead of Explore. If SeamlessRDP is enabled this is the application which is started in seamless mode.</dd> 
<dt><b>-c &lt;directory&gt;</b></dt> 
<dd>The initial working directory for the user. Often used in combination with -s to set up a fixed login environment.</dd> 
<dt><b>-p &lt;password&gt;</b></dt> 
<dd>The password to authenticate with. Note that this may have no effect if &quot;Always prompt for password&quot; is enabled on the server. WARNING: if you specify a password on the command line it may be visible to other users when they use tools like ps. Use -p - to make rdesktop request a password at startup (from standard input).</dd> 
<dt><b>-n &lt;hostname&gt;</b></dt> 
<dd>Client hostname. Normally rdesktop automatically obtains the hostname of the client.</dd> 
<dt><b>-k &lt;keyboard-map&gt;</b></dt> 
<dd>Keyboard layout to emulate. This requires a corresponding keymap file to be installed. The standard keymaps provided with rdesktop follow the RFC1766 naming scheme: a language code followed by a country code if necessary - e.g. en-us, en-gb, de, fr, sv, etc. <p>The default keyboard map depends on the current locale (LC_* and LANG environment variables). If the current locale is unknown, the default keyboard map is en-us (a US English keyboard).</p> <p>The keyboard maps are file names, which means that they are case sensitive. The standard keymaps are all in lowercase.</p> <p>The keyboard maps are searched relative to the directories $HOME/.rdesktop/keymaps, KEYMAP_PATH (specified at build time), and $CWD/keymaps, in this order. The keyboard-map argument can also be an absolute filename.</p> <p>The special value `none' can be used instead of a keyboard map. In this case, rdesktop will guess the scancodes from the X11 event key codes using an internal mapping method. This method only supports the basic alphanumeric keys and may not work properly on all platforms so its use is discouraged.</p> </dd> 
<dt><b>-g &lt;geometry&gt;</b></dt> 
<dd>Desktop geometry (WxH[@DPI][+X[+Y]]). If geometry is the special word &quot;workarea&quot;, the geometry will be fetched from the extended window manager hints property _NET_WORKAREA, from the root window. The geometry can also be specified as a percentage of the whole screen, e.g. &quot;-g 80%&quot;, &quot;-g 80%x70%&quot;. <p>If the specified geometry depends on the screen size, and the screen size is changed, rdesktop will automatically reconnect using the new screen size. This requires that rdesktop has been compiled with RandR support.</p> <p>The optional DPI parameter should be specified if the screen rdesktop is being displayed on is too far from 96 DPI for unscaled Windows to be readable. Windows currently accepts values from 96 to 480.</p> <p>Offset placement of window is optional. Starting point is upper left corner of screen. Window manager might push into visible area, if a panel would be covered. The schema is &quot;-g &lt;value&gt;+&lt;xoff&gt;+&lt;yoff&gt;, f.e. &quot;-g 30%+200+600&quot;.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Use password as smartcard pin. If a valid user certificate is matched in smart card reader the password passed with p argument is used as pin for the smart card. This feature also requires that smart card redirection is used using r scard argument.</dd> 
<dt><b>-f</b></dt> 
<dd>Enable fullscreen mode. This overrides the window manager and causes the rdesktop window to fully cover the current screen. Fullscreen mode can be toggled at any time using Ctrl-Alt-Enter.</dd> 
<dt><b>-b</b></dt> 
<dd>Force the server to send screen updates as bitmaps rather than using higher-level drawing operations.</dd> 
<dt><b>-t</b></dt> 
<dd>Disable use of remote control. This will disable features like seamless connection sharing.</dd> 
<dt><b>-A &lt;seamlessrdpshell&gt;</b></dt> 
<dd>Enable SeamlessRDP by specifying the path to seamless rdp shell. In this mode, rdesktop creates a X11 window for each window on the server side. This mode requires the SeamlessRDP server side component, which is available from <i>http://www.cendio.com/seamlessrdp/</i>. <p>When using this option, you should normally specify a startup shell which launches the desired application through SeamlessRDP.</p> <p>Example: rdesktop -A 'c:\seamlessrdp\seamlessrdpshell.exe' -s 'notepad' mywts.domain.com</p> <p>Any subsequential call to the above command line example will make use of the seamless connection sharing feature which spawns another notepad in the current connection to the specified server and then exit.</p>  </dd> 
<dt><b>-V &lt;tls version&gt;</b></dt> 
<dd>Set the Transport Level Security (also known as SSL) Version used. Should be one of the following values: 1.0, 1.1, 1.2. By default all versions are supported.</dd> 
<dt><b>-B</b></dt> 
<dd>Use the BackingStore of the Xserver instead of the integrated one in rdesktop.</dd> 
<dt><b>-e</b></dt> 
<dd>Disable encryption. This option is only needed (and will only work) if you have a French version of NT TSE.</dd> 
<dt><b>-E</b></dt> 
<dd>Disable encryption from client to server. This sends an encrypted login packet, but everything after this is unencrypted (including interactive logins).</dd> 
<dt><b>-m</b></dt> 
<dd>Do not send mouse motion events. This saves bandwidth, although some Windows applications may rely on receiving mouse motion.</dd> 
<dt><b>-M</b></dt> 
<dd>Use local X cursor inherited from window manager instead of server cursor. This is mostly useful with -m, but is also useful if the server is sending bogus mouse cursors.</dd> 
<dt><b>-C</b></dt> 
<dd>Use private colourmap. This will improve colour accuracy on an 8-bit display, but rdesktop will appear in false colour when not focused.</dd> 
<dt><b>-D</b></dt> 
<dd>Hide window manager decorations, by using MWM hints.</dd> 
<dt><b>-K</b></dt> 
<dd>Do not override window manager key bindings. By default rdesktop attempts to grab all keyboard input when it is in focus.</dd> 
<dt><b>-S &lt;button size&gt;</b></dt> 
<dd>Enable single application mode. This option can be used when running a single, maximized application (via -s). When the minimize button of the windows application is pressed, the rdesktop window is minimized instead of the remote application. The maximize/restore button is disabled. For this to work, you must specify the correct button size, in pixels. The special word &quot;standard&quot; means 18 pixels.</dd> 
<dt><b>-T &lt;title&gt;</b></dt> 
<dd>Sets the window title. The title must be specified using an UTF-8 string.</dd> 
<dt><b>-N</b></dt> 
<dd>Enable numlock synchronization between the Xserver and the remote RDP session. This is useful with applications that looks at the numlock state, but might cause problems with some Xservers like Xvnc.</dd> 
<dt><b>-X &lt;windowid&gt;</b></dt> 
<dd>Embed rdesktop-window in another window. The windowid is expected to be decimal or hexadecimal (prefixed by 0x).</dd> 
<dt><b>-a &lt;bpp&gt;</b></dt> 
<dd>Sets the colour depth for the connection (8, 15, 16, 24 or 32). More than 8 bpp are only supported when connecting to Windows XP (up to 16 bpp) or newer. Note that the colour depth may also be limited by the server configuration. The default value is the depth of the root window.</dd> 
<dt><b>-z</b></dt> 
<dd>Enable compression of the RDP datastream.</dd> 
<dt><b>-x &lt;experience&gt;</b></dt> 
<dd>Changes default bandwidth performance behaviour for RDP5. By default only theming is enabled, and all other options are disabled (corresponding to modem (56 Kbps)). Setting experience to b[roadband] enables menu animations and full window dragging. Setting experience to l[an] will also enable the desktop wallpaper. Setting experience to m[odem] disables all (including themes). Experience can also be a hexadecimal number containing the flags.</dd> 
<dt><b>-P</b></dt> 
<dd>Enable caching of bitmaps to disk (persistent bitmap caching). This generally improves performance (especially on low bandwidth connections) and reduces network traffic at the cost of slightly longer startup and some disk space. (10MB for 8-bit colour, 20MB for 15/16-bit colour, 30MB for 24-bit colour and 40MB for 32-bit colour sessions)</dd> 
<dt><b>-r &lt;device&gt;</b></dt> 
<dd>Enable redirection of the specified device on the client, such that it appears on the server. Note that the allowed redirections may be restricted by the server configuration. <p>Following devices are currently supported:</p> </dd> 
<dt><b>-r comport:&lt;comport&gt;=&lt;device&gt;,...</b></dt> 
<dd>Redirects serial devices on your client to the server. Note that if you need to change any settings on the serial device(s), do so with an appropriate tool before starting rdesktop. In most OSes you would use stty. Bidirectional/Read support requires Windows XP or newer. In Windows 2000 it will create a port, but it's not seamless, most shell programs will not work with it.</dd> 
<dt><b>-r disk:&lt;sharename&gt;=&lt;path&gt;,...</b></dt> 
<dd>Redirects a path to the share \\tsclient\&lt;sharename&gt; on the server (requires Windows XP or newer). The share name is limited to 8 characters.</dd> 
<dt><b>-r lptport:&lt;lptport&gt;=&lt;device&gt;,...</b></dt> 
<dd>Redirects parallel devices on your client to the server. Bidirectional/Read support requires Windows XP or newer. In Windows 2000 it will create a port, but it's not seamless, most shell programs will not work with it.</dd> 
<dt><b>-r printer:&lt;printername&gt;[=&lt;driver&gt;],...</b></dt> 
<dd>Redirects a printer queue on the client to the server. The &lt;printername&gt; is the name of the queue in your local system. &lt;driver&gt; defaults to a simple PS-driver unless you specify one. Keep in mind that you need a 100% match in the server environment, or the driver will fail. The first printer on the command line will be set as your default printer.</dd> 
<dt><b>-r sound:[local|off|remote]</b></dt> 
<dd>Redirects sound generated on the server to the client. &quot;remote&quot; only has any effect when you connect to the console with the -0 option. (Requires Windows XP or newer).</dd> 
<dt><b>-r lspci</b></dt> 
<dd>Activates the lspci channel, which allows the server to enumerate the clients PCI devices. See the file lspci-channel.txt in the documentation for more information.</dd> 
<dt><b>-r scard[:&lt;Scard Name&gt;=&lt;Alias Name&gt;[;&lt;Vendor Name&gt;][,...]]</b></dt> 
<dd>Enables redirection of one or more smart-cards. You can provide static name binding between GNU/Linux and Windows. To do this you can use optional parameters as described: &lt;Scard Name&gt; - device name in GNU/Linux and UNIX environment, &lt;Alias Name&gt; - device name shown in Windows environment &lt;Vendor Name&gt; - optional device vendor name. For list of examples run rdesktop without parameters.</dd> 
<dt><b>-r clipboard:[off|PRIMARYCLIPBOARD|CLIPBOARD]</b></dt> 
<dd>Enable clipboard redirection. 'PRIMARYCLIPBOARD' looks at both PRIMARY and CLIPBOARD when sending data to server. 'CLIPBOARD' looks at only 'CLIPBOARD'.</dd> 
<dt><b>-0</b></dt> 
<dd>Attach to the console of the server (requires Windows Server 2003 or newer).</dd> 
<dt><b>-4</b></dt> 
<dd>Use RDP version 4.</dd> 
<dt><b>-5</b></dt> 
<dd>Use RDP version 5 (default).</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose output</dd>
</dl> <h2>CredSSP Smartcard options</h2>
<dl> 
<dt><b>--sc-csp-name &lt;name&gt;</b></dt> 
<dd>Specify the CSP (Crypto Service Provider) to use on the windows side for the smartcard authentication. CSP is the driver for your smartcard and it seems like this is required to be specified for CredSSP authentication. For Swedish NetID the following CSP name is used; &quot;Net iD - CSP&quot;.</dd> 
<dt><b>--sc-container-name &lt;name&gt;</b></dt> 
<dd>Specify the container name, usually this is the username for default container and it seems like this is required to be specified for CredSSP authentication.</dd> 
<dt><b>--sc-reader-name &lt;name&gt;</b></dt> 
<dd>Specify the reader name to be used to prevent the pin code being sent to wrong card if there are several readers.</dd> 
<dt><b>--sc-card-name &lt;name&gt;</b></dt> 
<dd>Specify the card name for example; &quot;Telia EID IP5a&quot;.</dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>RDP session terminated normally</dd> 
<dt><b>1</b></dt> 
<dd>Administrator initiated disconnect (also returned for logoff by Windows XP joined to a domain)</dd> 
<dt><b>2</b></dt> 
<dd>Administrator initiated logout</dd> 
<dt><b>3</b></dt> 
<dd>Server idle session time limit reached</dd> 
<dt><b>4</b></dt> 
<dd>Server active session time limit reached</dd> 
<dt><b>5</b></dt> 
<dd>The session was replaced</dd> 
<dt><b>6</b></dt> 
<dd>The server is out of memory</dd> 
<dt><b>7</b></dt> 
<dd>The server denied the connection</dd> 
<dt><b>8</b></dt> 
<dd>The server denied the connection for security reasons</dd> 
<dt><b>9</b></dt> 
<dd>The user cannot connect to the server due to insufficient access privileges</dd> 
<dt><b>10</b></dt> 
<dd>The server does not accept saved user credentials and requires that the user enter their credentials for each connection</dd> 
<dt><b>11</b></dt> 
<dd>Disconnect initiated by user</dd> 
<dt><b>12</b></dt> 
<dd>Logout initiated by user</dd> 
<dt><b>16</b></dt> 
<dd>Internal licensing error</dd> 
<dt><b>17</b></dt> 
<dd>No license server available</dd> 
<dt><b>18</b></dt> 
<dd>No valid license available</dd> 
<dt><b>19</b></dt> 
<dd>Invalid licensing message from client</dd> 
<dt><b>20</b></dt> 
<dd>The client license has been modified and does no longer match the hardware ID</dd> 
<dt><b>21</b></dt> 
<dd>The client license is in an invalid format</dd> 
<dt><b>22</b></dt> 
<dd>Network error during licensing protocol</dd> 
<dt><b>23</b></dt> 
<dd>Licensing protocol was not completed</dd> 
<dt><b>24</b></dt> 
<dd>Incorrect client license encryption</dd> 
<dt><b>25</b></dt> 
<dd>Can't upgrade or renew license</dd> 
<dt><b>26</b></dt> 
<dd>The server is not licensed to accept remote connections</dd> 
<dt><b>30</b></dt> 
<dd>The target endpoint chosen by the broker could not be found</dd> 
<dt><b>32</b></dt> 
<dd>The target endpoint is disconnecting from the broker</dd> 
<dt><b>34</b></dt> 
<dd>Error occurred while being redirected by broker</dd> 
<dt><b>35</b></dt> 
<dd>Error while the endpoint VM was being awakened by the broker</dd> 
<dt><b>36</b></dt> 
<dd>Error while the endpoint VM was being started by the broker</dd> 
<dt><b>37</b></dt> 
<dd>The IP address of the endpoint VM could not be determined by the broker</dd> 
<dt><b>38</b></dt> 
<dd>No available endpoints in the connection broker pool</dd> 
<dt><b>39</b></dt> 
<dd>Connection processing cancelled by the broker</dd> 
<dt><b>40</b></dt> 
<dd>The connection settings could not be validated by the broker</dd> 
<dt><b>41</b></dt> 
<dd>Timeout while the endpoint VM was being started by the broker</dd> 
<dt><b>42</b></dt> 
<dd>Session monitoring error while the endpoint VM was being started by the broker</dd> 
<dt><b>50</b></dt> 
<dd>The server can only host Remote Applications</dd> 
<dt><b>51</b></dt> 
<dd>Update of session keys failed</dd> 
<dt><b>52</b></dt> 
<dd>Decryption or session key creation failed</dd> 
<dt><b>53</b></dt> 
<dd>Encryption failed</dd> 
<dt><b>62</b></dt> 
<dd>The local client window was closed</dd> 
<dt><b>63</b></dt> 
<dd>Some other, unknown error occurred</dd> 
<dt><b>64</b></dt> 
<dd>Command line usage error</dd> 
<dt><b>69</b></dt> 
<dd>A service or resource (such as memory) is unavailable</dd> 
<dt><b>70</b></dt> 
<dd>An internal software error has been detected</dd> 
<dt><b>71</b></dt> 
<dd>Operating system error</dd> 
<dt><b>76</b></dt> 
<dd>Protocol error or unable to connect to remote host.  </dd>
</dl> <h2>LINKS</h2>
<p>Main website of rdesktop <br/> <i>http://www.rdesktop.org/</i></p>
