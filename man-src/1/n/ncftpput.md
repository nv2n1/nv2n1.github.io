---

title: "ncftpput(1)"
name: "ncftpput"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncftpput/"
description: "ncftpput – Internet file transfer program for scripts"
---

<p>ncftpput – Internet file transfer program for scripts</p> <h2>SYNOPSIS</h2>
<p>ncftpput [options] remote-host remote-directory local-files...</p><p>ncftpput [options] bookmark-name remote-directory local-files...</p><p>ncftpput -f login.cfg [options] remote-directory local-files...</p><p>ncftpput -c remote-host remote-path-name &lt; stdin</p><p>ncftpput -C remote-host local-path-name remote-path-name</p><h2>OPTIONS</h2> <h3>Command line flags:</h3>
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
<dt><b>-m</b></dt> 
<dd>Attempt to make the remote destination directory before copying.</dd> 
<dt><b>-t </b><i>XX</i></dt> 
<dd>Timeout after <i>XX</i> seconds.</dd> 
<dt><b>-U </b><i>XX</i></dt> 
<dd>Use value <i>XX</i> for the umask.</dd> 
<dt><b>-v</b>/<b>-V</b></dt> 
<dd>Do (do not) use progress meters. The default is to use progress meters if the output stream is a TTY.</dd> 
<dt><b>-f </b><i>XX</i></dt> 
<dd>Read the file <i>XX</i> for host, user, and password information.</dd> 
<dt><b>-c</b></dt> 
<dd>Read locally from standard input and write remotely to specified pathname.</dd> 
<dt><b>-C</b></dt> 
<dd>Similar to <b>-c</b>, except a local pathname is specified.</dd> 
<dt><b>-A</b></dt> 
<dd>Append to remote files, instead of overwriting them.</dd> 
<dt><b>-T </b><i>XX</i></dt> 
<dd>Upload into temporary files prefixed by <i>XX</i>.</dd> 
<dt><b>-S </b><i>XX</i></dt> 
<dd>Upload into temporary files suffixed by <i>XX</i>.</dd> 
<dt><b>-R</b></dt> 
<dd>Recursive mode; copy whole directory trees.</dd> 
<dt><b>-r </b><i>XX</i></dt> 
<dd>Redial a maximum of <i>XX</i> times until connected to the remote FTP server.</dd> 
<dt><b>-z</b>/<b>-Z</b></dt> 
<dd>Do (do not) try to resume transfers. The default is to <i>not</i> try to resume (-Z).</dd> 
<dt><b>-E</b></dt> 
<dd>Use regular (PORT) data connections.</dd> 
<dt><b>-F</b></dt> 
<dd>Use passive (PASV) data connections. The default is to use passive, but to fallback to regular if the passive connection fails or times out.</dd> 
<dt><b>-DD</b></dt> 
<dd>Delete local file after successfully uploading it.</dd> 
<dt><b>-y</b></dt> 
<dd>Try using &quot;SITE UTIME&quot; to preserve timestamps on remote host. Not many remote FTP servers support this, so it may not work.</dd> 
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
<p>The purpose of <i>ncftpput</i> is to do file transfers from the command-line without entering an interactive shell. This lets you write shell scripts or other unattended processes that can do FTP. It is also useful for advanced users who want to send files from the shell command line without entering an interactive FTP program such as <i>ncftp</i>.</p>
<p>By default the program tries to open the remote host and login anonymously, but you can specify a username and password information. The <b>-u</b> option is used to specify the username to login as, and the <b>-p</b> option is used to specify the password. If you are running the program from the shell, you may omit the <b>-p</b> option and the program will prompt you for the password.</p>
<p>Using the <b>-u</b> and <b>-p</b> options are not recommended, because your account information is exposed to anyone who can see your shell script or your process information. For example, someone using the <i>ps</i> program could see your password while the program runs.</p>
<p>You may use the <b>-f</b> option instead to specify a file with the account information. However, this is still not secure because anyone who has read access to the information file can see the account information. Nevertheless, if you choose to use the <b>-f</b> option the file should look something like this:</p> <p>host sphygmomanometer.ncftp.com <br/> user gleason <br/> pass mypassword</p>
<p>Don't forget to change the permissions on this file so no one else can read them.</p><p>The <b>-d</b> option is very useful when you are trying to diagnose why a file transfer is failing. It prints out the entire FTP conversation to the file you specify, so you can get an idea of what went wrong. If you specify the special name <i>stdout</i> as the name of the debugging output file, the output will instead print to the screen.</p>
<p>Using ASCII mode is helpful when the text format of your host differs from that of the remote host. For example, if you are sending a text file from a UNIX system to a Windows-based host, you could use the <b>-a</b> flag which would use ASCII transfer mode so that the file created on the Windows machine would be in its native text format instead of the UNIX text format.</p>
<p>You can upload an entire directory tree of files by using the <b>-R</b> flag. Example:</p> <p>$ ncftpput -R pikachu.nintendo.co.jp /incoming /tmp/stuff</p>
<p>This would create a /incoming/stuff hierarchy on the remote host.</p><p>The <b>-T</b> and <b>-S</b> options are useful when you want to upload file to the remote host, but you don't want to use the destination pathname until the file is complete. Using these options, you will not destroy a remote file by the same name until your file is finished. These options are also useful when a remote process on the remote host polls a specific filename, and you don't want that process to see that file until you know the file is finished sending. Here is an example that uploads to the file /pub/incoming/README, using the filename /pub/incoming/README.tmp as a temporary filename:</p> <p>$ ncftpput -S .tmp bowser.nintendo.co.jp /pub/incoming /a/README</p> <p>A neat way to pipe the output from any local command into a remote file is to use the <b>-c</b> option, which denotes that you're using <i>stdin</i> as input. The following example shows how to make a backup and store it on a remote machine:</p> <p>$ tar cf - / | ncftpput -c sonic.sega.co.jp /usr/local/backup.tar</p> <h2>DIAGNOSTICS</h2>
<p><i>ncftpput</i> returns the following exit values:</p>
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
<p><i><a href="/docs/linux/man/1-ncftpget/">ncftpget</a></i>(1), <i><a href="/docs/linux/man/1-ncftp/">ncftp</a></i>(1), <i><a href="/docs/linux/man/1-ftp/">ftp</a></i>(1), <i><a href="/docs/linux/man/1-rcp/">rcp</a></i>(1), <i><a href="/docs/linux/man/1-tftp/">tftp</a></i>(1).</p>
<p><i>LibNcFTP</i> (http://www.ncftp.com/libncftp/).</p>
