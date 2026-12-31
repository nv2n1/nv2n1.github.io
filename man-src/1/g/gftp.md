---

title: "gftp(1)"
name: "gftp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gftp/"
description: "gftp – file transfer client for *NIX based machines."
---

<p>gftp – file transfer client for *NIX based machines.</p> <h2>SYNOPSIS</h2>
<pre><code>gftp [options] [[proto://][ user : [pass] @] server [: port ][/ directory ]]</code></pre><h2>DESCRIPTION</h2>
<p>gFTP is a file transfer client for *NIX based machines. It currently has a text interface and a GTK graphical interface. It currently supports the FTP, FTPS (control connection only), and SSH protocols.</p> <h2>OPTIONS</h2>
<p>You may enter a url on the command line that gFTP will automatically connect to when it starts up.</p>
<dl> 
<dt>--help, -h</dt> 
<dd>Display program usage.</dd> 
<dt>--info</dt> 
<dd>Display some information about how gFTP was built. Please send the output of this command when submitting a bug report.</dd> 
<dt>--version, -v</dt> 
<dd>Display the current version of gFTP.</dd> 
<dt>proto</dt> 
<dd>This specifies the protocol that should be used. It can currently be one of the following options: ftp, ftps, ssh, local and bookmark. If omitted, the protocol specified by the default_protocol option will be used.</dd> 
<dt>user</dt> 
<dd>The username that will be used to log into the remote server. If omitted, your current username will be used for most protocols. For the FTP protocol, the anonymous username will be used.</dd> 
<dt>pass</dt> 
<dd>The password that will be used to log into the remote server. If omitted, you will be prompted for the password. If you are using the FTP protocol, and the username is anonymous, then your email address will be used as the password.</dd> 
<dt>server</dt> 
<dd>The remote server to connect to.</dd> 
<dt>port</dt> 
<dd>The remote port on the server to connect to. If omitted, the default port for the protocol will be used. The port will be looked up in the <b><a href="/docs/linux/man/5-services/">services</a>(5)</b> file.</dd> 
<dt>directory</dt> 
<dd>The directory to change to once you are connected to the remote server.</dd>
</dl> <h2>FILES</h2>
<p><i>~/.gftp/gftprc</i></p>
<p>Per user configuration file. Most of these options can be edited inside gFTP. This file is also commented very well. <i>~/.gftp/bookmarks</i></p><p>Per user bookmarks file.</p> <h2>BUGS</h2>
<p>Report bugs at https://github.com/masneyb/gftp/issues</p> <h2>AUTHOR</h2>
<p>Brian Masney &lt;masneyb@gftp.org&gt; - http://www.gftp.org/</p>
