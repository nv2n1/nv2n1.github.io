---

title: "ncftpls(1)"
name: "ncftpls"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncftpls/"
description: "ncftpls – Internet file transfer program for scripts"
---

<p>ncftpls – Internet file transfer program for scripts</p> <h2>SYNOPSIS</h2>
<pre><code>ncftpls [options] ftp://url.style/host/path/name/</code></pre><h2>OPTIONS</h2> <h3>Command line flags:</h3>
<dl> 
<dt><b>-m</b></dt> 
<dd>Use a machine readable list format, if the server supports it. This requires that the server software support the MLSD extensions, and many implementations do not have these features.</dd> 
<dt><b>-1</b></dt> 
<dd>Most basic format, one item per line.</dd> 
<dt><b>-l</b></dt> 
<dd>Long list format.</dd> 
<dt><b>-C</b></dt> 
<dd>Columnized list format. This is the default list format.</dd> 
<dt><b>-R</b></dt> 
<dd>Recurse all subdirectories while listing.</dd> 
<dt><b>-a</b></dt> 
<dd>Show all files, if server allows it (as in &quot;/bin/ls -a&quot;).</dd> 
<dt><b>-i </b><i>XX</i></dt> 
<dd>Filter the listing (if server supports it) with the wildcard <i>XX</i>.</dd> 
<dt><b>-x -</b><i>XX</i></dt> 
<dd>Set the <i>ls</i> flags to use on the server.</dd> 
<dt><b>-u </b><i>XX</i></dt> 
<dd>Use username <i>XX</i> instead of anonymous.</dd> 
<dt><b>-p </b><i>XX</i></dt> 
<dd>Use password <i>XX</i> with the username.</dd> 
<dt><b>-P </b><i>XX</i></dt> 
<dd>Use port number <i>XX</i> instead of the default FTP service port (21).</dd> 
<dt><b>-d </b><i>XX</i></dt> 
<dd>Use the file <i>XX</i> for debug logging.</dd> 
<dt><b>-t </b><i>XX</i></dt> 
<dd>Timeout after <i>XX</i> seconds.</dd> 
<dt><b>-E</b></dt> 
<dd>Use regular (PORT) data connections.</dd> 
<dt><b>-F</b></dt> 
<dd>Use passive (PASV) data connections. The default is to use passive, but to fallback to regular if the passive connection fails or times out.</dd> 
<dt><b>-r </b><i>XX</i></dt> 
<dd>Redial a maximum of <i>XX</i> times until connected to the remote FTP server.</dd> 
<dt><b>-W </b><i>XX</i></dt> 
<dd>Send raw FTP command <i>XX</i> after logging in.</dd> 
<dt><b>-X </b><i>XX</i></dt> 
<dd>Send raw FTP command <i>XX</i> after each file transferred.</dd> 
<dt><b>-Y </b><i>XX</i></dt> 
<dd>Send raw FTP command <i>XX</i> before logging out.</dd>
<dd>The <b>-W</b>, <b>-X</b>, and <b>-Y</b> options are useful for advanced users who need to tweak behavior on some servers. For example, users accessing mainframes might need to send some special SITE commands to set blocksize and record format information.</dd> 
 
<dd>For these options, you can use them multiple times each if you need to send multiple commands. For the <b>-X</b> option, you can use the cookie <b>%s</b> to expand into the name of the file that was transferred.</dd></dl>
<dl> 
<dt><b>-o </b><i>XX</i></dt> 
<dd>Set advanced option <i>XX</i>.</dd>
<dd>This option is used primarily for debugging. It sets the value of an internal variable to an integer value. An example usage would be: <b>-o </b><i>useFEAT=0,useCLNT=1</i> which in this case, disables use of the FEAT command and enables the CLNT command. The available variables include: usePASV, useSIZE, useMDTM, useREST, useNLST_a, useNLST_d, useFEAT, useMLSD, useMLST, useCLNT, useHELP_SITE, useSITE_UTIME, STATfileParamWorks, NLSTfileParamWorks, require20, allowProxyForPORT, doNotGetStartCWD.</dd></dl> <h2>DESCRIPTION</h2>
<p>The purpose of <i>ncftpls</i> is to do remote directory listings using the File Transfer Protocol without entering an interactive shell. This lets you write shell scripts or other unattended processes that can do FTP.</p>
<p>The default behavior is to print the directory listing in columnized format (i.e. ls -CF), but that is not very useful for scripting. This example uses the <b>-1</b> flag, to print one file per line:</p> <p>$ ncftpls -1 ftp://ftp.ncftp.com/pub/ncftp/</p> <p>You can also do a remote &quot;ls -l&quot;, by using &quot;ncftpls -l&quot;. If you want to try other flags, you have to use them with the <b>-x</b> flag. For example, if you wanted to do a remote &quot;ls -lrt&quot;, you could do this:</p> <p>$ ncftpls -x &quot;-lrt&quot; ftp://ftp.ncftp.com/pub/ncftp/</p> <p>By default the program tries to open the remote host and login anonymously, but you can specify a username and password information like you can with <i>ncftpget</i> or <i>ncftpput</i>.</p>
<p>Note that the standard specifies that URL pathnames are are relative pathnames. For FTP, this means that URLs specify relative pathnames from the start directory, which for user logins, are typically the user's home directory. If you want to use absolute pathnames, you need to include a literal slash, using the &quot;%2F&quot; code for a &quot;/&quot; character. Examples:</p> <p>$ ncftpls -u linus ftp://ftp.kernel.org/%2Fusr/src/ <br/> $ ncftpls ftp://steve@ftp.apple.com/%2Fetc/</p> <h2>DIAGNOSTICS</h2>
<p><i>ncftpls</i> returns the following exit values:</p>
<dl> 
<dt>0</dt> 
<dd>Success.</dd> 
<dt>1</dt> 
<dd>Could not connect to remote host.</dd> 
<dt>2</dt> 
<dd>Could not connect to remote host - timed out.</dd> 
<dt>3</dt> 
<dd>Transfer failed.</dd> 
<dt>4</dt> 
<dd>Transfer failed - timed out.</dd> 
<dt>5</dt> 
<dd>Directory change failed.</dd> 
<dt>6</dt> 
<dd>Directory change failed - timed out.</dd> 
<dt>7</dt> 
<dd>Malformed URL.</dd> 
<dt>8</dt> 
<dd>Usage error.</dd> 
<dt>9</dt> 
<dd>Error in login configuration file.</dd> 
<dt>10</dt> 
<dd>Library initialization failed.</dd> 
<dt>11</dt> 
<dd>Session initialization failed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mike Gleason, NcFTP Software (http://www.ncftp.com).</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ncftpput/">ncftpput</a></i>(1), <i><a href="/docs/linux/man/1-ncftpget/">ncftpget</a>(1),</i> <i><a href="/docs/linux/man/1-ncftp/">ncftp</a></i>(1), <i><a href="/docs/linux/man/1-ftp/">ftp</a></i>(1), <i><a href="/docs/linux/man/1-rcp/">rcp</a></i>(1), <i><a href="/docs/linux/man/1-tftp/">tftp</a></i>(1).</p>
<p><i>LibNcFTP</i> (http://www.ncftp.com/libncftp/).</p>
