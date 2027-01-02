---
title: "ftp-ssl(1)"
name: "ftp-ssl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftp-ssl/"
description: "ftp – Internet file transfer program"
---

<p><code>ftp</code> – Internet file transfer program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ftp</code></td> <td>[<code>-46pinegvd</code>] [<code>-z</code> <var>debug</var>] [<code>-z</code> <var>nossl</var>] [<code>-z</code> <var>secure</var>] [<code>-z</code> <var>verbose</var>] [<code>-z</code> <var>verify=flags</var>] [<code>-z</code> <var>cacert=ca_file</var>] [<code>-z</code> <var>cert=cert_file</var>] [<code>-z</code> <var>key=key_file</var>] [<code>-z</code> <var>cipher=list</var>] [<var>host</var> [<var>port</var>]]</td> </tr>
</table><table> <tr> <td><code>pftp</code></td> <td>[<code>-46inegvd</code>] [<code>-z</code> <var>debug</var>] [<code>-z</code> <var>nossl</var>] [<code>-z</code> <var>secure</var>] [<code>-z</code> <var>verbose</var>] [<code>-z</code> <var>verify=flags</var>] [<code>-z</code> <var>cacert=ca_file</var>] [<code>-z</code> <var>cert=cert_file</var>] [<code>-z</code> <var>key=key_file</var>] [<code>-z</code> <var>cipher=list</var>] [<var>host</var> [<var>port</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Ftp</code> is the user interface to the Internet standard File Transfer Protocol. The program allows a user to transfer files to and from a remote network site.</p>
<p>Options may be specified at the command line, or to the command interpreter.</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>Use only IPv4 to contact any host.</dd> 
<dt><code>-6</code></dt> 
<dd>Use IPv6 only.</dd> 
<dt><code>-p</code></dt> 
<dd>Use passive mode for data transfers. Allows use of ftp in environments where a firewall prevents connections from the outside world back to the client machine. Requires that the ftp server support the PASV command. This is the default if invoked as <code>pftp.</code></dd> 
<dt><code>-i</code></dt> 
<dd>Turns off interactive prompting during multiple file transfers.</dd> 
<dt><code>-n</code></dt> 
<dd>Restrains <code>ftp</code> from attempting “auto-login” upon initial connection. If auto-login is enabled, <code>ftp</code> will check the .netrc (see <a href="/docs/linux/man/5-netrc/">netrc</a>(5)) file in the user's home directory for an entry describing an account on the remote machine. If no entry exists, <code>ftp</code> will prompt for the remote machine login name (default is the user identity on the local machine), and, if necessary, prompt for a password and an account with which to login.</dd> 
<dt><code>-e</code></dt> 
<dd>Disables command editing and history support, if it was compiled into the <code>ftp</code> executable. Otherwise, does nothing.</dd> 
<dt><code>-g</code></dt> 
<dd>Disables file name globbing.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose option forces <code>ftp</code> to show all responses from the remote server, as well as report on data transfer statistics.</dd> 
<dt><code>-d</code></dt> 
<dd>Enables debugging.</dd> 
<dt><code>-z</code> <var>option</var></dt> 
<dd>Set SSL (Secure Socket Layer) parameters. The default is to negotiate via ftp protocol if SSL is available on the server side and then to switch it on. In this mode you can connect to both conventional and SSL enhanced ftpd's. <p>The SSL parameters are:</p> <dl> 
<dt><code>debug</code></dt> 
<dd>Send SSL related debugging information to stderr.</dd> 
<dt><code>ssl</code></dt> 
<dd>Negotiate SSL at first, then use FTP protocol. Only the FTP protocol negotiation goes encrypted. (Not yet implemented)</dd> 
<dt><code>nossl, !ssl</code></dt> 
<dd>switch off SSL negotiation</dd> 
<dt><code>secure</code></dt> 
<dd>Don't switch back to unencrypted mode (no SSL) if SSL is not available.</dd> 
<dt><code>verbose</code></dt> 
<dd>Be verbose about certificates etc.</dd> 
<dt><code>verify=</code><var>int</var></dt> 
<dd>Set the SSL verify flags. The only sensible value for a client like <code>ftp</code> is 1. (See the macros SSL_VERIFY_* in <var>openssl/ssl.h</var> ).</dd> 
<dt><code>cacert=</code><var>ca_file</var></dt> 
<dd>Accept the CA-certificates found in <var>ca_file</var> as verification of the remote server.</dd> 
<dt><code>cert=</code><var>cert_file</var></dt> 
<dd>Use the certificate(s) in <var>cert_file</var>. This file may also carry a key.</dd> 
<dt><code>key=</code><var>key_file</var></dt> 
<dd>Read the key(s) from <var>key_file</var> whenever the certificate file does not suffice.</dd> 
<dt><code>cipher=</code><var>ciph_list</var></dt> 
<dd>Set the preferred ciphers to <var>ciph_list</var>. The environment variable SSL_CIPHER serves the same purpose. (See <var>openssl/ssl.h</var> for suggestions).</dd> </dl> </dd>
</dl>
<p>The client host and an optional port number with which <code>ftp</code> is to communicate may be specified on the command line. If this is done, <code>ftp</code> will immediately attempt to establish a connection to an FTP server on that host; otherwise, <code>ftp</code> will enter its command interpreter and await instructions from the user. When <code>ftp</code> is awaiting commands from the user the prompt ‘<code>ftp&gt;</code>’ is provided to the user. The following commands are recognized by <code>ftp</code>:</p>
<dl> 
<dt><code>!</code> [<var>command</var> [<var>args</var>]]</dt> 
<dd>Invoke an interactive shell on the local machine. If there are arguments, the first is taken to be a command to execute directly, with the rest of the arguments as its arguments.</dd> 
<dt><code>$</code> <var>macro-name</var> [<var>args</var>]</dt> 
<dd>Execute the macro <var>macro-name</var> that was defined with the <code>macdef</code> command. Arguments are passed to the macro unglobbed.</dd> 
<dt><code>account</code> [<var>passwd</var>]</dt> 
<dd>Supply a supplemental password required by a remote system for access to resources once a login has been successfully completed. If no argument is included, the user will be prompted for an account password in a non-echoing input mode.</dd> 
<dt><code>append</code> <var>local-file</var> [<var>remote-file</var>]</dt> 
<dd>Append a local file to a file on the remote machine. If <var>remote-file</var> is left unspecified, the local file name is used in naming the remote file after being altered by any <code>ntrans</code> or <code>nmap</code> setting. File transfer uses the current settings for <code>type</code>, <code>format</code>, <code>mode</code>, and <code>structure</code>.</dd> 
<dt><code>ascii</code></dt> 
<dd>Set the file transfer <code>type</code> to network ASCII. This is the default type.</dd> 
<dt><code>bell</code></dt> 
<dd>Arrange that a bell be sounded after each file transfer command is completed.</dd> 
<dt><code>binary</code></dt> 
<dd>Set the file transfer <code>type</code> to support binary image transfer.</dd> 
<dt><code>bye</code></dt> 
<dd>Terminate the FTP session with the remote server and exit <code>ftp</code>. An end of file will also terminate the session and exit.</dd> 
<dt><code>case</code></dt> 
<dd>Toggle remote computer file name case mapping during <code>mget</code> commands. When <code>case</code> is on (default is off), remote computer file names with all letters in upper case are written in the local directory with the letters mapped to lower case.</dd> 
<dt><code>cd</code> <var>remote-directory</var></dt> 
<dd>Change the working directory on the remote machine to <var>remote-directory</var>.</dd> 
<dt><code>cdup</code></dt> 
<dd>Change the remote machine working directory to the parent of the current remote machine working directory.</dd> 
<dt><code>chmod</code> <var>mode file-name</var></dt> 
<dd>Change the permission modes of the file <var>file-name</var> on the remote system to <var>mode</var>.</dd> 
<dt><code>close</code></dt> 
<dd>Terminate the FTP session with the remote server, and return to the command interpreter. Any defined macros are erased.</dd> 
<dt><code>cr</code></dt> 
<dd>Toggle carriage return stripping during ascii type file retrieval. Records are denoted by a carriage return/linefeed sequence during ascii type file transfer. When <code>cr</code> is on (the default), carriage returns are stripped from this sequence to conform with the UNIX single linefeed record delimiter. Records on non-UNIX remote systems may contain single linefeeds; when an ascii type transfer is made, these linefeeds may be distinguished from a record delimiter only when <code>cr</code> is off.</dd> 
<dt><code>qc</code></dt> 
<dd>Toggle the printing of control characters in the output of ASCII type commands. When this is turned on, control characters are replaced with a question mark if the output file is the standard output. This is the default when the standard output is a tty.</dd> 
<dt><code>delete</code> <var>remote-file</var></dt> 
<dd>Delete the file <var>remote-file</var> on the remote machine.</dd> 
<dt><code>debug</code> [<var>debug-value</var>]</dt> 
<dd>Toggle debugging mode. If an optional <var>debug-value</var> is specified it is used to set the debugging level. When debugging is on, <code>ftp</code> prints each command sent to the remote machine, preceded by the string ‘<code>--&gt;</code>’</dd> 
<dt><code>dir</code> [<var>remote-directory</var>] [<var>local-file</var>]</dt> 
<dd>Print a listing of the directory contents in the directory, <var>remote-directory</var>, and, optionally, placing the output in <var>local-file</var>. If interactive prompting is on, <code>ftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>dir</code> output. If no directory is specified, the current working directory on the remote machine is used. If no local file is specified, or <var>local-file</var> is <code>-</code>, output comes to the terminal.</dd> 
<dt><code>disconnect</code></dt> 
<dd>A synonym for <var>close</var>.</dd> 
<dt><code>form</code> <var>format</var></dt> 
<dd>Set the file transfer <code>form</code> to <var>format</var>. The default format is “file”.</dd> 
<dt><code>get</code> <var>remote-file</var> [<var>local-file</var>]</dt> 
<dd>Retrieve the <var>remote-file</var> and store it on the local machine. If the local file name is not specified, it is given the same name it has on the remote machine, subject to alteration by the current <code>case</code>, <code>ntrans</code>, and <code>nmap</code> settings. The current settings for <code>type</code>, <code>form</code>, <code>mode</code>, and <code>structure</code> are used while transferring the file.</dd> 
<dt><code>glob</code></dt> 
<dd>Toggle filename expansion for <code>mdelete</code>, <code>mget</code> and <code>mput</code>. If globbing is turned off with <code>glob</code>, the file name arguments are taken literally and not expanded. Globbing for <code>mput</code> is done as in <a href="/docs/linux/man/1-csh/">csh</a>(1). For <code>mdelete</code> and <code>mget</code>, each remote file name is expanded separately on the remote machine and the lists are not merged. Expansion of a directory name is likely to be different from expansion of the name of an ordinary file: the exact result depends on the foreign operating system and ftp server, and can be previewed by doing ‘<code>mls remote-files -</code>’ Note: <code>mget</code> and <code>mput</code> are not meant to transfer entire directory subtrees of files. That can be done by transferring a <a href="/docs/linux/man/1-tar/">tar</a>(1) archive of the subtree (in binary mode).</dd> 
<dt><code>hash</code> [<var>increment</var>]</dt> 
<dd>Toggle hash-sign (``#'') printing for each transferred data block, but only in the absence of an argument. The size of a data block is set to 1024 bytes by default, but can be changed by the argument <var>increment</var>, which also accepts the suffixed multipliers 'k' and 'K' for kilobytes, 'm' and 'M' for Megabytes, and finally 'g' and 'G' for Gigabytes. Setting a size activates hash printing unconditionally.</dd> 
<dt><code>help</code> [<var>command</var>]</dt> 
<dd>Print an informative message about the meaning of <var>command</var>. If no argument is given, <code>ftp</code> prints a list of the known commands.</dd> 
<dt><code>idle</code> [<var>seconds</var>]</dt> 
<dd>Set the inactivity timer on the remote server to <var>seconds</var> seconds. If <var>seconds</var> is omitted, the current inactivity timer is printed.</dd> 
<dt><code>ipany</code></dt> 
<dd>Allow the address resolver to return any address family.</dd> 
<dt><code>ipv4</code></dt> 
<dd>Restrict the address resolver to look only for IPv4 addresses.</dd> 
<dt><code>ipv6</code></dt> 
<dd>Restrict host adressing to IPv6 only.</dd> 
<dt><code>lcd</code> [<var>directory</var>]</dt> 
<dd>Change the working directory on the local machine. If no <var>directory</var> is specified, the user's home directory is used.</dd> 
<dt><code>ls</code> [<var>remote-directory</var>] [<var>local-file</var>]</dt> 
<dd>Print a listing of the contents of a directory on the remote machine. The listing includes any system-dependent information that the server chooses to include; for example, most UNIX systems will produce output from the command ‘<code>ls -l</code>’. (See also <code>nlist</code>.) If <var>remote-directory</var> is left unspecified, the current working directory is used. If interactive prompting is on, <code>ftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>ls</code> output. If no local file is specified, or if <var>local-file</var> is ‘<code>-</code>’, the output is sent to the terminal.</dd> 
<dt><code>macdef</code> <var>macro-name</var></dt> 
<dd>Define a macro. Subsequent lines are stored as the macro <var>macro-name</var>; a null line (consecutive newline characters in a file or carriage returns from the terminal) terminates macro input mode. There is a limit of 16 macros and 4096 total characters in all defined macros. Macros remain defined until a <code>close</code> command is executed. The macro processor interprets `$' and `\' as special characters. A `$' followed by a number (or numbers) is replaced by the corresponding argument on the macro invocation command line. A `$' followed by an `i' signals that macro processor that the executing macro is to be looped. On the first pass `$i' is replaced by the first argument on the macro invocation command line, on the second pass it is replaced by the second argument, and so on. A `\' followed by any character is replaced by that character. Use the `\' to prevent special treatment of the `$'.</dd> 
<dt><code>mdelete</code> [<var>remote-files</var>]</dt> 
<dd>Delete the <var>remote-files</var> on the remote machine.</dd> 
<dt><code>mdir</code> <var>remote-files local-file</var></dt> 
<dd>Like <code>dir</code>, except multiple remote files may be specified. If interactive prompting is on, <code>ftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>mdir</code> output.</dd> 
<dt><code>mget</code> <var>remote-files</var></dt> 
<dd>Expand the <var>remote-files</var> on the remote machine and do a <code>get</code> for each file name thus produced. See <code>glob</code> for details on the filename expansion. Resulting file names will then be processed according to <code>case</code>, <code>ntrans</code>, and <code>nmap</code> settings. Files are transferred into the local working directory, which can be changed with ‘<code>lcd directory</code>’; new local directories can be created with ‘<code>! mkdir directory</code>’.</dd> 
<dt><code>mkdir</code> <var>directory-name</var></dt> 
<dd>Make a directory on the remote machine.</dd> 
<dt><code>mls</code> <var>remote-files local-file</var></dt> 
<dd>Like <code>nlist</code>, except multiple remote files may be specified, and the <var>local-file</var> must be specified. If interactive prompting is on, <code>ftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>mls</code> output.</dd> 
<dt><code>mode</code> [<var>mode-name</var>]</dt> 
<dd>Set the file transfer <code>mode</code> to <var>mode-name</var>. The default mode is “stream” mode.</dd> 
<dt><code>modtime</code> <var>file-name</var></dt> 
<dd>Show the last modification time of the file on the remote machine.</dd> 
<dt><code>mput</code> <var>local-files</var></dt> 
<dd>Expand wild cards in the list of local files given as arguments and do a <code>put</code> for each file in the resulting list. See <code>glob</code> for details of filename expansion. Resulting file names will then be processed according to <code>ntrans</code> and <code>nmap</code> settings.</dd> 
<dt><code>newer</code> <var>file-name</var> [<var>local-file</var>]</dt> 
<dd>Get the file only if the modification time of the remote file is more recent that the file on the current system. If the file does not exist on the current system, the remote file is considered <code>newer</code>. Otherwise, this command is identical to <var>get</var>.</dd> 
<dt><code>nlist</code> [<var>remote-directory</var>] [<var>local-file</var>]</dt> 
<dd>Print a list of the files in a directory on the remote machine. If <var>remote-directory</var> is left unspecified, the current working directory is used. If interactive prompting is on, <code>ftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>nlist</code> output. If no local file is specified, or if <var>local-file</var> is <code>-</code>, the output is sent to the terminal.</dd> 
<dt><code>nmap</code> [<var>inpattern outpattern</var>]</dt> 
<dd>Set or unset the filename mapping mechanism. If no arguments are specified, the filename mapping mechanism is unset. If arguments are specified, remote filenames are mapped during <code>mput</code> commands and <code>put</code> commands issued without a specified remote target filename. If arguments are specified, local filenames are mapped during <code>mget</code> commands and <code>get</code> commands issued without a specified local target filename. This command is useful when connecting to a non-UNIX remote computer with different file naming conventions or practices. The mapping follows the pattern set by <var>inpattern</var> and <var>outpattern</var>. [<var>Inpattern</var>] is a template for incoming filenames (which may have already been processed according to the <code>ntrans</code> and <code>case</code> settings). Variable templating is accomplished by including the sequences `$1', `$2', ..., `$9' in <var>inpattern</var>. Use `\' to prevent this special treatment of the `$' character. All other characters are treated literally, and are used to determine the <code>nmap</code> [<var>inpattern</var>] variable values. For example, given <var>inpattern</var> $1.$2 and the remote file name &quot;mydata.data&quot;, $1 would have the value &quot;mydata&quot;, and $2 would have the value &quot;data&quot;. The <var>outpattern</var> determines the resulting mapped filename. The sequences `$1', `$2', ...., `$9' are replaced by any value resulting from the <var>inpattern</var> template. The sequence `$0' is replace by the original filename. Additionally, the sequence ‘<code>[<var>seq1</var>, <var>seq2</var>]</code>’ is replaced by [<var>seq1</var>] if <var>seq1</var> is not a null string; otherwise it is replaced by <var>seq2</var>. For example, the command  <pre>nmap $1.$2.$3 [$1,$2].[$2,file]</pre> <p>would yield the output filename &quot;myfile.data&quot; for input filenames &quot;myfile.data&quot; and &quot;myfile.data.old&quot;, &quot;myfile.file&quot; for the input filename &quot;myfile&quot;, and &quot;myfile.myfile&quot; for the input filename &quot;.myfile&quot;. Spaces may be included in <var>outpattern</var>, as in the example: `nmap $1 sed &quot;s/ *$//&quot; &gt; $1' . Use the `\' character to prevent special treatment of the `$','[','[', and `,' characters.</p> </dd> 
<dt><code>ntrans</code> [<var>inchars</var> [<var>outchars</var>]]</dt> 
<dd>Set or unset the filename character translation mechanism. If no arguments are specified, the filename character translation mechanism is unset. If arguments are specified, characters in remote filenames are translated during <code>mput</code> commands and <code>put</code> commands issued without a specified remote target filename. If arguments are specified, characters in local filenames are translated during <code>mget</code> commands and <code>get</code> commands issued without a specified local target filename. This command is useful when connecting to a non-UNIX remote computer with different file naming conventions or practices. Characters in a filename matching a character in <var>inchars</var> are replaced with the corresponding character in <var>outchars</var>. If the character's position in <var>inchars</var> is longer than the length of <var>outchars</var>, the character is deleted from the file name.</dd> 
<dt><code>open</code> <var>host</var> [<var>port</var>]</dt> 
<dd>Establish a connection to the specified <var>host</var> FTP server. An optional port number may be supplied, in which case, <code>ftp</code> will attempt to contact an FTP server at that port. If the <code>auto-login</code> option is on (default), <code>ftp</code> will also attempt to automatically log the user in to the FTP server (see below).</dd> 
<dt><code>prompt</code></dt> 
<dd>Toggle interactive prompting. Interactive prompting occurs during multiple file transfers to allow the user to selectively retrieve or store files. If prompting is turned off (default is on), any <code>mget</code> or <code>mput</code> will transfer all files, and any <code>mdelete</code> will delete all files.</dd> 
<dt><code>proxy</code> <var>ftp-command</var></dt> 
<dd>Execute an ftp command on a secondary control connection. This command allows simultaneous connection to two remote ftp servers for transferring files between the two servers. The first <code>proxy</code> command should be an <code>open</code>, to establish the secondary control connection. Enter the command &quot;proxy ?&quot; to see other ftp commands executable on the secondary connection. The following commands behave differently when prefaced by <code>proxy</code>: <code>open</code> will not define new macros during the auto-login process, <code>close</code> will not erase existing macro definitions, <code>get</code> and <code>mget</code> transfer files from the host on the primary control connection to the host on the secondary control connection, and <code>put</code>, <code>mput</code>, and <code>append</code> transfer files from the host on the secondary control connection to the host on the primary control connection. Third party file transfers depend upon support of the ftp protocol <code>PASV</code> command by the server on the secondary control connection.</dd> 
<dt><code>put</code> <var>local-file</var> [<var>remote-file</var>]</dt> 
<dd>Store a local file on the remote machine. If <var>remote-file</var> is left unspecified, the local file name is used after processing according to any <code>ntrans</code> or <code>nmap</code> settings in naming the remote file. File transfer uses the current settings for <code>type</code>, <code>format</code>, <code>mode</code>, and <code>structure</code>.</dd> 
<dt><code>pwd</code></dt> 
<dd>Print the name of the current working directory on the remote machine.</dd> 
<dt><code>quit</code></dt> 
<dd>A synonym for <code>bye</code>.</dd> 
<dt><code>quote</code> <var>arg1 arg2 ...</var></dt> 
<dd>The arguments specified are sent, verbatim, to the remote FTP server.</dd> 
<dt><code>recv</code> <var>remote-file</var> [<var>local-file</var>]</dt> 
<dd>A synonym for get.</dd> 
<dt><code>reget</code> <var>remote-file</var> [<var>local-file</var>]</dt> 
<dd>Reget acts like get, except that if <var>local-file</var> exists and is smaller than <var>remote-file</var>, <var>local-file</var> is presumed to be a partially transferred copy of <var>remote-file</var> and the transfer is continued from the apparent point of failure. If <var>local-file</var> does not exist ftp won't fetch the file. This command is useful when transferring very large files over networks that are prone to dropping connections.</dd> 
<dt><code>remotehelp</code> [<var>command-name</var>]</dt> 
<dd>Request help from the remote FTP server. If a <var>command-name</var> is specified it is supplied to the server as well.</dd> 
<dt><code>remotestatus</code> [<var>file-name</var>]</dt> 
<dd>With no arguments, show status of remote machine. If <var>file-name</var> is specified, show status of <var>file-name</var> on remote machine.</dd> 
<dt><code>rename</code> [<var>from</var>] [<var>to</var>]</dt> 
<dd>Rename the file <var>from</var> on the remote machine, to the file <var>to</var>.</dd> 
<dt><code>reset</code></dt> 
<dd>Clear reply queue. This command re-synchronizes command/reply sequencing with the remote ftp server. Resynchronization may be necessary following a violation of the ftp protocol by the remote server.</dd> 
<dt><code>restart</code> <var>marker</var></dt> 
<dd>Restart the immediately following <code>get</code> or <code>put</code> at the indicated <var>marker</var>. On UNIX systems, marker is usually a byte offset into the file.</dd> 
<dt><code>rmdir</code> <var>directory-name</var></dt> 
<dd>Delete a directory on the remote machine.</dd> 
<dt><code>runique</code></dt> 
<dd>Toggle storing of files on the local system with unique filenames. If a file already exists with a name equal to the target local filename for a <code>get</code> or <code>mget</code> command, a &quot;.1&quot; is appended to the name. If the resulting name matches another existing file, a &quot;.2&quot; is appended to the original name. If this process continues up to &quot;.99&quot;, an error message is printed, and the transfer does not take place. The generated unique filename will be reported. Note that <code>runique</code> will not affect local files generated from a shell command (see below). The default value is off.</dd> 
<dt><code>send</code> <var>local-file</var> [<var>remote-file</var>]</dt> 
<dd>A synonym for put.</dd> 
<dt><code>sendport</code></dt> 
<dd>Toggle the use of <code>PORT</code> commands. By default, <code>ftp</code> will attempt to use a <code>PORT</code> command when establishing a connection for each data transfer. The use of <code>PORT</code> commands can prevent delays when performing multiple file transfers. If the <code>PORT</code> command fails, <code>ftp</code> will use the default data port. When the use of <code>PORT</code> commands is disabled, no attempt will be made to use <code>PORT</code> commands for each data transfer. This is useful for certain FTP implementations which do ignore <code>PORT</code> commands but, incorrectly, indicate they've been accepted.</dd> 
<dt><code>site</code> <var>arg1 arg2 ...</var></dt> 
<dd>The arguments specified are sent, verbatim, to the remote FTP server as a <code>SITE</code> command.</dd> 
<dt><code>size</code> <var>file-name</var></dt> 
<dd>Return size of <var>file-name</var> on remote machine.</dd> 
<dt><code>status</code></dt> 
<dd>Show the current status of <code>ftp</code>.</dd> 
<dt><code>struct</code> [<var>struct-name</var>]</dt> 
<dd>Set the file transfer <var>structure</var> to <var>struct-name</var>. By default “stream” structure is used.</dd> 
<dt><code>sunique</code></dt> 
<dd>Toggle storing of files on remote machine under unique file names. Remote ftp server must support ftp protocol <code>STOU</code> command for successful completion. The remote server will report unique name. Default value is off.</dd> 
<dt><code>system</code></dt> 
<dd>Show the type of operating system running on the remote machine.</dd> 
<dt><code>tenex</code></dt> 
<dd>Set the file transfer type to that needed to talk to TENEX machines.</dd> 
<dt><code>trace</code></dt> 
<dd>Toggle packet tracing.</dd> 
<dt><code>type</code> [<var>type-name</var>]</dt> 
<dd>Set the file transfer <code>type</code> to <var>type-name</var>. If no type is specified, the current type is printed. The default type is network ASCII.</dd> 
<dt><code>umask</code> [<var>newmask</var>]</dt> 
<dd>Set the default umask on the remote server to <var>newmask</var>. If <var>newmask</var> is omitted, the current umask is printed.</dd> 
<dt><code>user</code> <var>user-name</var> [<var>password</var>] [<var>account</var>]</dt> 
<dd>Identify yourself to the remote FTP server. If the <var>password</var> is not specified and the server requires it, <code>ftp</code> will prompt the user for it (after disabling local echo). If an <var>account</var> field is not specified, and the FTP server requires it, the user will be prompted for it. If an <var>account</var> field is specified, an account command will be relayed to the remote server after the login sequence is completed if the remote server did not require it for logging in. Unless <code>ftp</code> is invoked with “auto-login” disabled, this process is done automatically on initial connection to the FTP server.</dd> 
<dt><code>verbose</code></dt> 
<dd>Toggle verbose mode. In verbose mode, all responses from the FTP server are displayed to the user. In addition, if verbose is on, when a file transfer completes, statistics regarding the efficiency of the transfer are reported. By default, verbose is on.</dd> 
<dt>? [<var>command</var>]</dt> 
<dd>A synonym for help.</dd>
</dl>
<p>Command arguments which have embedded spaces may be quoted with quote `&quot;' marks.</p> <h2>ABORTING A FILE TRANSFER</h2>
<p>To abort a file transfer, use the terminal interrupt key (usually Ctrl-C). Sending transfers will be immediately halted. Receiving transfers will be halted by sending a ftp protocol <code>ABOR</code> command to the remote server, and discarding any further data received. The speed at which this is accomplished depends upon the remote server's support for <code>ABOR</code> processing. If the remote server does not support the <code>ABOR</code> command, an ‘<code>ftp&gt;</code>’ prompt will not appear until the remote server has completed sending the requested file.</p>
<p>The terminal interrupt key sequence will be ignored when <code>ftp</code> has completed any local processing and is awaiting a reply from the remote server. A long delay in this mode may result from the ABOR processing described above, or from unexpected behavior by the remote server, including violations of the ftp protocol. If the delay results from unexpected remote server behavior, the local <code>ftp</code> program must be killed by hand.</p> <h2>FILE NAMING CONVENTIONS</h2>
<p>Files specified as arguments to <code>ftp</code> commands are processed according to the following rules.</p>
<ol> <li>If the file name ‘<code>-</code>’ is specified, the <var>stdin</var> (for reading) or <var>stdout</var> (for writing) is used.</li> <li>If the first character of the file name is ‘|’, the remainder of the argument is interpreted as a shell command. <code>Ftp</code> then forks a shell, using <a href="/docs/linux/man/3-popen/">popen</a>(3) with the argument supplied, and reads (writes) from the stdout (stdin). If the shell command includes spaces, the argument must be quoted; e.g. “&quot; ls -lt&quot;”. A particularly useful example of this mechanism is: “dir more”.</li> <li>Failing the above checks, if ``globbing'' is enabled, local file names are expanded according to the rules used in the <a href="/docs/linux/man/1-csh/">csh</a>(1); c.f. the <code>glob</code> command. If the <code>ftp</code> command expects a single local file (.e.g. <code>put</code>), only the first filename generated by the &quot;globbing&quot; operation is used.</li> <li>For <code>mget</code> commands and <code>get</code> commands with unspecified local file names, the local filename is the remote filename, which may be altered by a <code>case</code>, <code>ntrans</code>, or <code>nmap</code> setting. The resulting filename may then be altered if <code>runique</code> is on.</li> <li>For <code>mput</code> commands and <code>put</code> commands with unspecified remote file names, the remote filename is the local filename, which may be altered by a <code>ntrans</code> or <code>nmap</code> setting. The resulting filename may then be altered by the remote server if <code>sunique</code> is on.</li>
</ol> <h2>FILE TRANSFER PARAMETERS</h2>
<p>The FTP specification specifies many parameters which may affect a file transfer. The <code>type</code> may be one of “ascii”, “image” (binary), “ebcdic”, and “local byte size” (for PDP-10's and PDP-20's mostly). <code>Ftp</code> supports the ascii and image types of file transfer, plus local byte size 8 for <code>tenex</code> mode transfers.</p>
<p><code>Ftp</code> supports only the default values for the remaining file transfer parameters: <code>mode</code>, <code>form</code>, and <code>struct</code>.</p> <h2>ENVIRONMENT</h2>
<p><code>Ftp</code> utilizes the following environment variables.</p>
<dl> 
<dt><code>HOME</code></dt> 
<dd>For default location of a .netrc file, if one exists.</dd> 
<dt><code>SHELL</code></dt> 
<dd>For default shell.</dd> 
<dt><code>SSL_CIPHER</code></dt> 
<dd>For acceptable cipher combinations.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ftpd(8), <a href="/docs/linux/man/5-netrc/">netrc</a>(5), RFC 959</p> <h2>HISTORY</h2>
<p>The <code>ftp</code> command appeared in 4.2BSD.</p> <h2>BUGS</h2>
<p>Correct execution of many commands depends upon proper behavior by the remote server.</p>
<p>An error in the treatment of carriage returns in the 4.2BSD ascii-mode transfer code has been corrected. This correction may result in incorrect transfers of binary files to and from 4.2BSD servers using the ascii type. Avoid this problem by using the binary image type.</p>
