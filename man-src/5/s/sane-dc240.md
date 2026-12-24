---
title: "sane-dc240(5)"
name: "sane-dc240"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-dc240/"
description: "sane-dc240 – SANE backend for Kodak DC240 Digital Camera"
---

<p>sane-dc240 – SANE backend for Kodak DC240 Digital Camera</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-dc240</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the Kodak DC240 camera. THIS IS EXTREMELY ALPHA CODE! USE AT YOUR OWN RISK!!</p> <h2>DEVICE NAMES</h2>
<p>The current version of the backend only allows one camera to be connected. The device name is always &quot;0&quot;.</p> <h2>CONFIGURATION</h2>
<p>The contents of the <i>dc240.conf</i> specify the serial port and baud rate to use. The <b>baud</b> rate specifies the maximum rate to use while downloading pictures. (The camera is always initialized using 9600 baud, then switches to the higher rate). On a 450MHz Pentium, I usually have no problems downloading at 115200 baud, though the camera sometimes has to resend packets due to lost characters. Results are better when the &quot;interrupt-unmask flag&quot; is set in the IDE driver (<i>hdparm -u1</i>). Supported baud rates are: 9600, 19200, 38400, 57600, and 115200.</p>
<p>The <b>dumpinquiry</b> line causes some information about the camera to be printed.</p>
<p><b>cmdrespause</b> specifies how many usec (1,000,000ths of a second) to wait between writing the command and reading the result. 125000 seems to be the lowest I could go reliably.</p>
<p><b>breakpause</b> specifies how many usec (1,000,000ths of a second) between sending the &quot;back to default&quot; break and sending commands.</p>
<p>Empty lines and lines starting with a hash mark (#) are ignored. A sample configuration file is shown below:</p>

<p>port=/dev/ttyS0
<br/>
# this is a comment
<br/>
baud=115200
<br/>
dumpinquiry
<br/>
cmdrespause=125000
<br/>
breakpause=1000000</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/dc240.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-dc240.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-dc240.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d.</i> If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_DC240</b></dt> 
<dd>If the library was compiled with debugging support enabled, this environment variable controls the debug level for this backend. A value of 128 requests maximally copious debug output; smaller levels reduce verbosity.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Peter S. Fales</p>

<p>This backend borrows heavily from the <b><a href="/docs/linux/man/5-sane-dc210/">sane-dc210</a></b>(5) backend by Brian J. Murrell which is based somewhat on the <b><a href="/docs/linux/man/5-sane-dc25/">sane-dc25</a></b>(5) backend by Peter Fales.</p>
<p>The manpage was largely copied from the <b><a href="/docs/linux/man/5-sane-dc210/">sane-dc210</a></b>(5) manpage.</p>
 <h2>BUGS</h2>
<p>The major limitation that I know of is that the backend assumes the directory in the camera is 100dc240. Once the camera has taken more than 9999 pictures, the directory will increment to 101dc240. Not only should we check for the additional directory, but pictures may actually be found in multiple directories.</p>
<p>More general comments, suggestions, and inquiries about frontends or SANE should go to the SANE Developers mailing list (see <i>http://www.sane-project.org/mailing-lists.html</i> for details). You must be subscribed to the list, otherwise your mail won't be sent to the subscribers.</p>
