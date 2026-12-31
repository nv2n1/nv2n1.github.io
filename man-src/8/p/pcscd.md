---
title: "pcscd(8)"
name: "pcscd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pcscd/"
description: "pcscd – PC/SC Smart Card Daemon"
---

<p>pcscd – PC/SC Smart Card Daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pcscd</code></td> <td>[<b>-acfTdeCvHSI</b>] [<b>--apdu</b>] [<b>--config</b> <i>dir</i>] [<b>--foreground</b>] [<b>--color</b>] [<b>--debug</b>] [<b>--info</b>] [<b>--error</b>] [<b>--critical</b>] [<b>--force-reader-polling</b>] [<b>-t</b> <i>number</i>] [<b>--max-thread</b> <i>number</i>] [<b>-s</b> <i>number</i>] [<b>--max-card-handle-per-thread</b> <i>number</i>] [<b>-r</b> <i>number</i>] [<b>--max-card-handle-per-reader</b> <i>number</i>] [<b>--version</b>] [<b>--hotplug</b>] [<b>--reader-name-no-serial</b>] [<b>--reader-name-no-interface</b>] [<b>--disable-polkit</b>]</td> </tr>
</table><table> <tr> <td><code>pcscd</code></td> <td><b>-h</b></td> </tr>
</table><table> <tr> <td><code>pcscd</code></td> <td><b>--help</b></td> </tr>
</table><h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--apdu</b></dt> 
<dd>log APDUs and SW using the debug method (see <b>--debug</b>).</dd> 
<dt><b>-c</b>, <b>--config</b> <i>dir</i></dt> 
<dd>Specifies the directory <i>dir</i> as an alternate location for <i>/etc/reader.conf.d/</i>. The argument can also be a single configuration file (for backward compatibility).</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Runs pcscd in the foreground and sends log messages to stderr instead of <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt><b>-T</b>, <b>--color</b></dt> 
<dd>force use of colored logs.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>use the lowest log level. Any log message of this level or above will be sent to stderr or <a href="/docs/linux/man/3-syslog/">syslog</a>(3) depending on the use of <b>--foreground</b>.</dd> 
<dt><b>--info</b></dt> 
<dd>use info log level. This is the default log level.</dd> 
<dt><b>-e</b>, <b>--error</b></dt> 
<dd>use error log level.</dd> 
<dt><b>-C</b>, <b>--critical</b></dt> 
<dd>use critical log level.</dd>
</dl>
<p>The log levels are ordered as: debug &lt; info &lt; error &lt; critical. Use a log level <i>l</i> will log this level and all the levels above it.</p>
<dl> 
<dt><b>--force-reader-polling</b></dt> 
<dd>ignore the IFD_GENERATE_HOTPLUG reader capability</dd> 
<dt><b>-t</b>, <b>--max-thread</b> <b><i>number</i></b></dt> 
<dd>maximum number of threads (default 200). <p>This is the maximum number of clients (SCardEstablishContext) that pcscd can handle.</p> </dd> 
<dt><b>-s</b>, <b>--max-card-handle-per-thread</b> <b><i>number</i></b></dt> 
<dd>maximum number of card handle per thread (default: 200). <p>This is the maximum number of card handle (SCardConnect) per client (SCardEstablishContext).</p> </dd> 
<dt><b>-r</b>, <b>--max-card-handle-per-reader</b> <b><i>number</i></b></dt> 
<dd>maximum number of card handle per reader (default: 200) <p>This is the maximum number of card handle (SCardConnect) per reader.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays information about the pcscd command line</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays the program version number</dd> 
<dt><b>-H</b>, <b>--hotplug</b></dt> 
<dd>Ask pcscd to re-read the <i>/etc/reader.conf.d/my_reader.conf</i> files to detect added or removed non-USB readers (serial or PCMCIA).</dd> 
<dt><b>-x</b>, <b>--auto-exit</b></dt> 
<dd>pcscd will quit after 60 seconds of inactivity after the release of the last PC/SC context. This is used when pcscd is started on demand by systemd.</dd> 
<dt><b>-S</b>, <b>--reader-name-no-serial</b></dt> 
<dd>Do not include the USB serial number in the reader name.</dd> 
<dt><b>-I</b>, <b>--reader-name-no-interface</b></dt> 
<dd>Do not include the USB interface name in the reader name.</dd> 
<dt><b>--disable-polkit</b></dt> 
<dd>Ignore polkit rules. All accesses are allowed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>pcscd is the daemon program for pcsc-lite. It is a resource manager that coordinates communications with smart card readers and smart cards and cryptographic tokens that are connected to the system.</p>
<p>It allows applications to access smart cards and readers using the WinSCard API but without knowing details of the card or reader.</p>
<p>pcscd coordinates the loading of drivers for card readers.</p> <h2>SERIAL SMART CARD READER DRIVERS</h2>
<p>Smart card reader drivers are placed in the <i>/usr/lib/pcsc/drivers</i> directory. Each driver is simply an <i>.so</i> file. pcscd locates the driver using the <i>/etc/reader.conf.d/my_reader.conf</i> files. See the <b><a href="/docs/linux/man/5-reader-conf/">reader.conf</a></b>(5) manual page for more information.</p>
<p>Some drivers are available at <i>https://muscle.apdu.fr/musclecard.com/drivers.html</i>.</p> <h2>USB SMART CARD READER DRIVERS</h2>
<p>USB smart card reader drivers are located in <i>/usr/lib/pcsc/drivers</i> directory as a bundle. You shall NOT add a USB driver in a <i>/etc/reader.conf.d/my_reader.conf</i> file.</p> <h2>CONFIGURATION FILE</h2>
<p>It is possible to set arguments that will be used by pcscd with the configuration file <i>/etc/default/pcscd</i> For example you can increase the debug level using:</p> <pre>PCSCD_ARGS=--debug
</pre> <p>Or set environment variables like:</p> <pre>PCSCLITE_FILTER_IGNORE_READER_NAMES=&quot;Twin&quot;
PCSCLITE_FILTER_EXTEND_READER_NAMES=&quot; $HOSTNAME&quot;
</pre> <p>See <a href="https://blog.apdu.fr/posts/2021/08/pcsc-lite-configuration-using/">https://blog.apdu.fr/posts/2021/08/pcsc-lite-configuration-using/</a> for more details.</p> <h2>UDEV USB READER FILTERING (LINUX ONLY)</h2>
<p>If udev support is enabled, setting the udev property <i>PCSCLITE_IGNORE=1</i> on a USB device will cause that reader to be ignored. For example to ignore any reader attached to USB port 3 of bus 1, add the following to a <i>foobar.rules</i> file in the <i>/etc/udev/rules.d/</i> directory:</p> <pre>ACTION!=&quot;remove|unbind&quot;, SUBSYSTEM==&quot;usb&quot;, KERNEL==&quot;1-3&quot;, ENV{PCSCLITE_IGNORE}=&quot;1&quot;
</pre> <h2>FILES</h2>
<p><i>/etc/default/pcscd</i> : daemon configuration file</p>
<p><i>/etc/reader.conf.d/*</i> : Serial reader configuration files</p>
<p><i>/run/pcscd/pcscd.pid</i> : process id of the running pcscd</p>
<p><i>/usr/lib/pcsc/drivers/</i> : directory containing bundles for USB drivers</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-reader-conf/">reader.conf</a></b>(5), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7)</p> <h2>AUTHORS</h2>
<p>David Corcoran &lt;corcoran@musclecard.com&gt; and Ludovic Rousseau &lt;ludovic.rousseau@free.fr&gt;</p>
