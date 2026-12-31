---

title: "ncftpget(1)"
name: "ncftpget"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncftpget/"
description: "ncftpget – Internet file transfer program for scripts"
---

<p>ncftpget – Internet file transfer program for scripts</p> <h2>SYNOPSIS</h2>
<p>ncftpget [options] remote-host local-directory remote-files...</p><p>ncftpget [options] bookmark-name local-directory remote-files...</p><p>ncftpget -f login.cfg [options] local-directory remote-files...</p><p>ncftpget [options] ftp://url.style.host/path/name</p><p>ncftpget -c [options] remote-host remote-file &gt; stdout</p><p>ncftpget -C [options] remote-host remote-file local-path-name</p><p>ncftpget -c [options] ftp://url.style.host/path/name &gt; stdout</p><h2>OPTIONS</h2> <h3>Command line flags:</h3>
<dl> 
<dt><b>-u </b><i>XX</i></dt> 
<dd>Use username <i>XX</i> instead of anonymous.</dd> 
<dt><b>-p </b><i>XX</i></dt> 
<dd>Use password <i>XX</i> with the username.</dd> 
<dt><b>-P </b><i>XX</i></dt> 
<dd>Use port number <i>XX</i> instead of the default FTP service port (21).</dd> 
<dt><b>-j </b><i>XX</i></dt> 
<dd>Use account <i>XX</i> in supplement to the username and password (deprecated).</dd> 
<dt><b>-d </b><i>XX</i></dt> 
<dd>Use the file <i>XX</i> for debug logging.</dd> 
<dt><b>-a</b></dt> 
<dd>Use ASCII transfer type instead of binary.</dd> 
<dt><b>-t </b><i>XX</i></dt> 
<dd>Timeout after <i>XX</i> seconds.</dd> 
<dt><b>-v</b>/<b>-V</b></dt> 
<dd>Do (do not) use progress meters. The default is to use progress meters if the output stream is a TTY.</dd> 
<dt><b>-f </b><i>XX</i></dt> 
<dd>Read the file <i>XX</i> for host, user, and password information.</dd> 
<dt><b>-c</b></dt> 
<dd>Read from remote host and write locally to standard out.</dd> 
<dt><b>-C</b></dt> 
<dd>Read from remote host and write locally to specified pathname.</dd> 
<dt><b>-A</b></dt> 
<dd>Append to local files, instead of overwriting them.</dd> 
<dt><b>-z</b>/<b>-Z</b></dt> 
<dd>Do (do not) try to resume transfers. The default is to try to resume (-z).</dd> 
<dt><b>-E</b></dt> 
<dd>Use regular (PORT) data connections.</dd> 
<dt><b>-F</b></dt> 
<dd>Use passive (PASV) data connections. The default is to use passive, but to fallback to regular if the passive connection fails or times out.</dd> 
<dt><b>-DD</b></dt> 
<dd>Delete remote file after successfully downloading it.</dd> 
<dt><b>-R</b></dt> 
<dd>Recursive mode; copy whole directory trees.</dd> 
<dt><b>-T</b></dt> 
<dd>Do not use automatic on-the-fly TAR mode for downloading whole directory trees. <i>ncftpget</i> uses TAR whenever possible since this usually preserves symbolic links and file permissions. TAR mode can also result in faster transfers for directories containing many small files, since a single data connection can be used rather than an FTP data connection for each small file. The downside to using TAR is that it forces downloading of the whole directory, even if you had previously downloaded a portion of it earlier, so you may want to use this option if you want to resume downloading of a directory.</dd> 
<dt><b>-r </b><i>XX</i></dt> 
<dd>Redial a maximum of <i>XX</i> times until connected to the remote FTP server.</dd> 
<dt><b>-b</b></dt> 
<dd>Run in background (by submitting a batch job and then spawning <i>ncftpbatch</i>).</dd> 
<dt><b>-bb</b></dt> 
<dd>Similar to <b>-b</b> option, but only submits the batch job. You will need to run <i>ncftpbatch</i> for the batch job to be processed. This is useful if you already have a <i>ncftpbatch</i> process running, or wish to have better control of when batch jobs are processed.</dd>
<dd>For example, if you wanted to do background processing of three files all on the same remote server, it is more polite to use just one <i>ncftpbatch</i> process to process the three jobs sequentially, rather than having three <i>ncftpbatch</i> processes open three simultaneous FTP sessions to the same server.</dd></dl>
<dl> 
<dt><b>-B </b><i>XX</i></dt> 
<dd>Try setting the TCP/IP socket buffer size to <i>XX</i> bytes.</dd> 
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
<p>The purpose of <i>ncftpget</i> is to do file transfers from the command-line without entering an interactive shell. This lets you write shell scripts or other unattended processes that can do FTP. It is also useful for advanced users who want to retrieve files from the shell command line without entering an interactive FTP program such as <i>ncftp</i>.</p>
<p>One particularly useful feature of this program is that you can give it a <i>uniform resource locator</i> as the only argument and the program will download that file. You can then copy and paste from your web browser or newsreader and use that URL. Example:</p> <p>$ cd /tmp <br/> $ ncftpget ftp://ftp.ncftp.com/pub/ncftp/ncftp.tar.Z <br/> $ zcat ncftp.tar.Z | tar xf - <br/>
</p> <p>By default the program tries to open the remote host and login anonymously, but you can specify a username and password information. The <b>-u</b> option is used to specify the username to login as, and the <b>-p</b> option is used to specify the password. If you are running the program from the shell, you may omit the <b>-p</b> option and the program will prompt you for the password.</p>
<p>Using the <b>-u</b> and <b>-p</b> options are not recommended, because your account information is exposed to anyone who can see your shell script or your process information. For example, someone using the <i>ps</i> program could see your password while the program runs.</p>
<p>You may use the <b>-f</b> option instead to specify a file with the account information. However, this is still not secure because anyone who has read access to the information file can see the account information. Nevertheless, if you choose to use the <b>-f</b> option the file should look something like this:</p> <p>host sphygmomanometer.ncftp.com <br/> user gleason <br/> pass mypasswd</p>
<p>Don't forget to change the permissions on this file so no one else can read them.</p><p>The <b>-d</b> option is very useful when you are trying to diagnose why a file transfer is failing. It prints out the entire FTP conversation to the file you specify, so you can get an idea of what went wrong. If you specify the special name <i>stdout</i> as the name of the debugging output file, the output will instead print to the screen. Example:</p> <p>$ ncftpget -d stdout bowser.nintendo.co.jp . /pub/README <br/> 220: FTP server ready. <br/> Connected to bowser.nintendo.co.jp. <br/> Cmd: USER anonymous <br/> 331: Guest login ok, send your complete e-mail address as password. <br/> Cmd: PASS xxxxxxxx <br/> 230: Welcome! <br/> Logged in to bowser.nintendo.co.jp as anonymous. <br/> Cmd: TYPE I <br/> 200: Type set to I. <br/> Cmd: PORT 192,168,9,37,6,76 <br/> 200: PORT command successful. <br/> Cmd: RETR /pub/README <br/> 550: /pub/README: File in use. <br/> Cmd: QUIT <br/> 221: Goodbye. <br/>
</p> <p>Using ASCII mode is helpful when the text format of your host differs from that of the remote host. For example, if you are retrieving a .TXT file from a Windows-based host to a UNIX system, you could use the <b>-a</b> flag which would use ASCII transfer mode so that the file created on the UNIX system would be in the UNIX text format instead of the MS-DOS text format.</p>
<p>You can retrieve an entire directory tree of files by using the <b>-R</b> flag. However, this will work only if the remote FTP server is a UNIX server, or emulates UNIX's list output. Example:</p> <p>$ ncftpget -R ftp.ncftp.com /tmp /pub/ncftp</p>
<p>This would create a /tmp/ncftp hierarchy.</p><h2>DIAGNOSTICS</h2>
<p><i>ncftpget</i> returns the following exit values:</p>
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
<p><i><a href="/docs/linux/man/1-ncftpput/">ncftpput</a></i>(1), <i><a href="/docs/linux/man/1-ncftp/">ncftp</a></i>(1), <i><a href="/docs/linux/man/1-ftp/">ftp</a></i>(1), <i><a href="/docs/linux/man/1-rcp/">rcp</a></i>(1), <i><a href="/docs/linux/man/1-tftp/">tftp</a></i>(1).</p>
<p><i>LibNcFTP</i> (http://www.ncftp.com/libncftp/).</p>
