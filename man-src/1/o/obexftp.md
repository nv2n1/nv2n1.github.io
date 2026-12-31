---

title: "obexftp(1)"
name: "obexftp"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obexftp/"
description: "obexftp – Mobile Equipment file transfer tool"
---

<p>obexftp – Mobile Equipment file transfer tool</p> <h2>SYNOPSIS</h2>
<pre><code>obexftp [OPTION] [COMMANDS]</code></pre><h2>DESCRIPTION</h2>
<p><b>obexftp</b> is used to access files on mobile equipment, i.e. cell phones. With <b>obexftpd</b> you can transfer files between any computers using <b>IrDA</b>, <b>Bluetooth</b> and <b>TCP/IP</b>.</p>
<p>This tool lets you access the <b>ObexFTP</b> library by the means of a command line interface. You might consider using the other means available. E.g. the <b>ObexFS</b> filesystem for Linux.</p> <h2>OPTIONS</h2>
<p>The ordering of options is important. Every command will use the most recent device set. Every file without command switch will apply to the command given most recent. See <b>EXAMPLES</b></p> <h3>Transport Options</h3>
<p><b>-i</b>, <b>--irda</b></p>
<p>Connect using the IrDA protocol. This is the default.</p>
<p><b>-b</b> <i>device</i>, <b>--bluetooth</b> <i>device</i></p>
<p>Connect to this bluetooth device. If the device is not given the first device found will be used.</p>
<p><b>-B</b> <i>number</i>, <b>--channel</b> <i>number</i></p>
<p>Use this bluetooth channel when connecting. The channel will be discoverd automatically if this option is not used.</p>
<p><b>-d</b> <i>no/address</i>, <b>--hci</b> <i>no/address</i></p>
<p>Use the bluetooth device referenced by number or address as source device for the connection.</p>
<p><b>-u</b> <i>intf no</i>, <b>--usb</b> <i>intf no</i></p>
<p>Connect to this usb interface or list all available usb interfaces.</p>
<p><b>-t</b> <i>device</i>, <b>--tty</b> <i>device</i></p>
<p>Connect to this tty device.</p>
<p><b>-n</b> <i>host</i>, <b>--network</b> <i>host</i></p>
<p>Connect to this network host.</p> <h3>Compatibility Options</h3>
<p><b>-U</b> <i>uuid</i>, <b>--uuid</b> <i>uuid</i></p>
<p>Select the UUID to connect with. Recognized values are currently &quot;none&quot; needed by some Nokia mobile devices, &quot;FBS&quot; (default) for the normal file browsing service, &quot;IRMC&quot; for IRMC synchronisation and &quot;S45&quot; when connecting to a Siemens Mobile phone via cable or &quot;SHARP&quot; for PCSOFTWARE UUID with Sharp devices.</p>
<p><b>-H</b>, <b>--noconn</b></p>
<p>Suppress connection IDs (i.e. send no connection header to the mobile).</p>
<p><b>-S</b>, <b>--nopath</b></p>
<p>Don’t use &quot;setpath&quot; commands (i.e. send the whole path as filename to the mobile). Can be used together with <b>--noconn</b> and <b>--uuid none</b> to send an OBEX-PUSH.</p> <h3>Setting The File Path</h3>
<p><b>-c</b> <i>folder</i>, <b>--chdir</b> <i>folder</i></p>
<p>Set the mobiles current working directory.</p>
<p><b>-C</b> <i>folder</i>, <b>--mkdir</b> <i>folder</i></p>
<p>Set the mobiles current working directory. The folder will be created if it doesn’t exist.</p>
<p><b>-l</b> <i>folder</i>, <b>--list</b> <i>folder</i></p>
<p>List a folder.</p> <h3>Sending And Retrieving Files</h3>
<p><b>-o</b> <i>path</i>, <b>--output</b> <i>path</i></p>
<p>Specify the target file name, overriding the implicit local name from <b>--get</b> or the implicit remote name from <b>--put</b></p>
<p><b>-g</b> <i>source</i>, <b>--get</b> <i>source</i></p>
<p>Retrieve files from mobile.</p>
<p><b>-G</b> <i>source</i>, <b>--getdelete</b> <i>source</i></p>
<p>Retrieve files from mobile and delete them on the mobile</p>
<p><b>-p</b> <i>source</i>, <b>--put</b> <i>source</i></p>
<p>Send files to the mobile.</p>
<p><b>-k</b> <i>source</i>, <b>--delete</b> <i>source</i></p>
<p>Delete files from the mobile.</p> <h3>Experimental Extras</h3>
<p><b>-X</b>, <b>--capability</b></p>
<p>Retrieve the capability object from the mobile (if available).</p>
<p><b>-Y</b>, <b>--probe</b></p>
<p>Probe and report device characteristics</p>
<p><b>-x</b>, <b>--info</b></p>
<p>Retrieve misc infos from mobile. I.e. memory size and free memory. Siemens specific for now.</p>
<p><b>-m</b> <i>src</i> <i>dest</i>, <b>--move</b> <i>src</i> <i>dest</i></p>
<p>Move (rename) files on the mobile. Siemens specific for now.</p> <h3>Version Information And Help</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose and give some additional infos.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version string and exit.</p>
<p><b>-h</b>, <b>--help</b>, <b>--usage</b></p>
<p>Print short usage instructions.</p> <h2>EXAMPLES</h2>
<p>To get the directory listing from the first irda device</p>
<p><b>obexftp -i -l</b> or just <b>obexftp -l</b> as IrDA is the default.</p>
<p>To get the file bar from directory foo from the first bluetooth device</p>
<p><b>obexftp -b -c foo -g bar</b></p>
<p>To send the file bar to directory foo with device on first serial port</p>
<p><b>obexftp -t /dev/ttyS0 -c foo -p bar</b></p>
<p>It is possible to use RfComm (serial port over bluetooth)</p>
<p><b>obexftp -t /dev/rfcomm0 -c foo -p bar</b></p>
<p>And also IrComm (serial port over IrDA)</p>
<p><b>obexftp -t /dev/ircomm0 -c foo -p bar</b></p>
<p>To send the file bar using plain OBEX PUSH</p>
<p><b>obexftp --bluetooth --nopath --noconn --uuid none --put bar</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obexftpd/">obexftpd</a>(1), openobex(3), obexftp(3), multicobex(3), libbfb(3).</p> <h2>BUGS</h2>
<p>Bugs ? Features !</p> <h2>NOTES</h2>
<p>The software has been tested and reported working on at least Siemens, Ericsson, and Nokia phones.</p> <h2>AUTHOR</h2>
<p>Christian W. Zuckschwerdt &lt;<b>zany@triq.net</b>[1]&gt;</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zany@triq.net</dd>
</dl>
<p>mailto:zany@triq.net</p>
