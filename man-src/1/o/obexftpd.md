---

title: "obexftpd(1)"
name: "obexftpd"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obexftpd/"
description: "obexftpd – Mobile Equipment file transfer server"
---

<p>obexftpd – Mobile Equipment file transfer server</p> <h2>SYNOPSIS</h2>
<pre><code>obexftpd [OPTIONS] [TRANSPORT]</code></pre><h2>DESCRIPTION</h2>
<p>With <b>obexftpd</b> you can set up an obex server on any computers using <b>IrDA</b>, <b>Bluetooth</b> or <b>TCP/IP</b>. Use e.g. <b>obexftp</b> or the <b>ObexFS</b> to access the files on this server.</p> <h2>OPTIONS</h2>
<p>The ordering of options is important. The first transport option will start the server. Use basedir and verbose options prior to any transport. See <b>EXAMPLES</b></p> <h3>Transport Options</h3>
<p><b>-i</b>, <b>--irda</b></p>
<p>Acceopt connections using the IrDA protocol.</p>
<p><b>-b</b>, <b>--bluetooth</b></p>
<p>Accept connections via bluetooth.</p>
<p><b>-t</b> <i>device</i>, <b>--tty</b> <i>device</i></p>
<p>Accept connections from this tty device. NOT WORKING!</p>
<p><b>-n</b> <i>host</i>, <b>--network</b> <i>host</i></p>
<p>Accept connections from the network to this port.</p> <h3>Setting The File Path</h3>
<p><b>-c</b> <i>folder</i>, <b>--chdir</b> <i>folder</i></p>
<p>Set the base directory for the server.</p> <h3>Version Information And Help</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose and give some additional infos.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version string and exit.</p>
<p><b>-h</b>, <b>--help</b>, <b>--usage</b></p>
<p>Print short usage instructions.</p> <h2>EXAMPLES</h2>
<p>Start listening for bluetooth connections and use a safe basedir</p>
<p><b>obexftpd -c /tmp/inbox -b</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obexftp/">obexftp</a>(1), openobex(3), obexftp(3), multicobex(3), libbfb(3).</p> <h2>BUGS</h2>
<p>Bugs ? Features !</p> <h2>NOTES</h2>
<p>The software has been tested and reported working on at least Siemens, Ericsson, and Nokia phones.</p> <h2>AUTHOR</h2>
<p>Christian W. Zuckschwerdt &lt;<b>zany@triq.net</b>[1]&gt; Alan Zhang &lt;<b>vibra@tom.com</b>[2]&gt;</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zany@triq.net</dd>
</dl>
<p>mailto:zany@triq.net</p>
<dl> 
<dt> 2.</dt> 
<dd>vibra@tom.com</dd>
</dl>
<p>mailto:vibra@tom.com</p>
