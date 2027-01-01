---

title: "tnftp(1)"
name: "tnftp"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tnftp/"
description: "tnftp – Internet file transfer program"
---

<p><code>tnftp</code> – Internet file transfer program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tnftp</code></td> <td>[<code>-46AadefginpRtVv</code>] [<code>-b</code> <var>bufsize</var>] [<code>-H</code> <var>header</var>] [<code>-N</code> <var>netrc</var>] [<code>-o</code> <var>output</var>] [<code>-P</code> <var>port</var>] [<code>-q</code> <var>quittime</var>] [<code>-r</code> <var>retry</var>] [<code>-s</code> <var>srcaddr</var>] [<code>-T</code> <var>dir</var><code>,</code><var>max</var>[<code>,</code><var>inc</var>]] [<code>-x</code> <var>xfersize</var>] [[<var>user</var><code>@</code>]<var>host</var> [<var>port</var>]] [[<var>user</var><code>@</code>]<var>host</var><code>:</code>[<var>path</var>][<code>/</code>]] [<code>file:///</code><var>path</var>] [<code>ftp://</code>[<var>user</var>[<code>:</code><var>password</var>]<code>@</code>]<var>host</var>[<code>:</code><var>port</var>]<code>/</code><var>path</var>[<code>/</code>][<code>;type=</code><var>type</var>]] [<code>http://</code>[<var>user</var>[<code>:</code><var>password</var>]<code>@</code>]<var>host</var>[<code>:</code><var>port</var>]<code>/</code><var>path</var>] [<code>https://</code>[<var>user</var>[<code>:</code><var>password</var>]<code>@</code>]<var>host</var>[<code>:</code><var>port</var>]<code>/</code><var>path</var>] <var>...</var></td> </tr>
</table><table> <tr> <td><code>tnftp</code></td> <td><code>-u</code> <var>url</var> <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>tnftp</code></td> <td><code>-?</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tnftp</code> is the user interface to the Internet standard File Transfer Protocol. The program allows a user to transfer files to and from a remote network site.</p>
<p>The last five arguments will fetch a file using the FTP or HTTP protocols, or by direct copying, into the current directory. This is ideal for scripts. Refer to AUTO-FETCHING FILES below for more information.</p>
<p>Options may be specified at the command line, or to the command interpreter.</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>Forces <code>tnftp</code> to only use IPv4 addresses.</dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>tnftp</code> to only use IPv6 addresses.</dd> 
<dt><code>-A</code></dt> 
<dd>Force active mode FTP. By default, <code>tnftp</code> will try to use passive mode FTP and fall back to active mode if passive is not supported by the server. This option causes <code>tnftp</code> to always use an active connection. It is only useful for connecting to very old servers that do not implement passive mode properly.</dd> 
<dt><code>-a</code></dt> 
<dd>Causes <code>tnftp</code> to bypass normal login procedure, and use an anonymous login instead.</dd> 
<dt><code>-b</code> <var>bufsize</var></dt> 
<dd>Change the buffer size used for parsing HTTP response lines to <var>bufsize</var> bytes. The default <var>bufsize</var> is <code>16384</code> (16 KiB).</dd> 
<dt><code>-d</code></dt> 
<dd>Enables debugging.</dd> 
<dt><code>-e</code></dt> 
<dd>Disables command line editing. This is useful for Emacs ange-ftp mode.</dd> 
<dt><code>-f</code></dt> 
<dd>Forces a cache reload for transfers that go through the FTP or HTTP proxies.</dd> 
<dt><code>-g</code></dt> 
<dd>Disables file name globbing.</dd> 
<dt><code>-H</code> <var>header</var></dt> 
<dd>Include the provided <var>header</var> string as a custom HTTP header for an HTTP request. The <code>-H</code> option can be repeated to add additional headers.</dd> 
<dt><code>-i</code></dt> 
<dd>Turns off interactive prompting during multiple file transfers.</dd> 
<dt><code>-N</code> <var>netrc</var></dt> 
<dd>Use <var>netrc</var> instead of ~/.netrc. Refer to THE .netrc FILE for more information.</dd> 
<dt><code>-n</code></dt> 
<dd>Restrains <code>tnftp</code> from attempting “auto-login” upon initial connection for non auto-fetch transfers. If auto-login is enabled, <code>tnftp</code> will check the .netrc (see below) file in the user's home directory for an entry describing an account on the remote machine. If no entry exists, <code>tnftp</code> will prompt for the remote machine login name (default is the user identity on the local machine), and, if necessary, prompt for a password and an account with which to login. To override the auto-login for auto-fetch transfers, specify the username (and optionally, password) as appropriate.</dd> 
<dt><code>-o</code> <var>output</var></dt> 
<dd>When auto-fetching files, save the contents in <var>output</var>. <var>output</var> is parsed according to the FILE NAMING CONVENTIONS below. If <var>output</var> is not ‘<code>-</code>’ or doesn't start with ‘<code>|</code>’, then only the first file specified will be retrieved into <var>output</var>; all other files will be retrieved into the basename of their remote name.</dd> 
<dt><code>-P</code> <var>port</var></dt> 
<dd>Sets the port number to <var>port</var>.</dd> 
<dt><code>-p</code></dt> 
<dd>Enable passive mode operation for use behind connection filtering firewalls. This option has been deprecated as <code>tnftp</code> now tries to use passive mode by default, falling back to active mode if the server does not support passive connections.</dd> 
<dt><code>-q</code> <var>quittime</var></dt> 
<dd>Quit if the connection has stalled for <var>quittime</var> seconds.</dd> 
<dt><code>-R</code></dt> 
<dd>Restart all non-proxied auto-fetches.</dd> 
<dt><code>-r</code> <var>retry</var></dt> 
<dd>Retry the connection attempt if it failed, pausing for <var>retry</var> seconds.</dd> 
<dt><code>-s</code> <var>srcaddr</var></dt> 
<dd>Uses <var>srcaddr</var> as the local IP address for all connections.</dd> 
<dt><code>-t</code></dt> 
<dd>Enables packet tracing.</dd> 
<dt><code>-T</code> <var>direction</var><code>,</code><var>maximum</var>[<code>,</code><var>increment</var>]</dt> 
<dd>Set the maximum transfer rate for <var>direction</var> to <var>maximum</var> bytes/second, and if specified, the increment to <var>increment</var> bytes/second. Refer to <code>rate</code> for more information.</dd> 
<dt><code>-u</code> <var>url</var> <var>file ...</var></dt> 
<dd>Upload files on the command line to <var>url</var> where <var>url</var> is one of the ‘<code>ftp://</code>’ URL types as supported by auto-fetch (with an optional target filename for single file uploads), and <var>file</var> is one or more local files to be uploaded.</dd> 
<dt><code>-V</code></dt> 
<dd>Disable <code>verbose</code> and <code>progress</code>, overriding the default of enabled when output is to a terminal.</dd> 
<dt><code>-v</code></dt> 
<dd>Enable <code>verbose</code> and <code>progress</code>. This is the default if output is to a terminal (and in the case of <code>progress</code>, <code>tnftp</code> is the foreground process). Forces <code>tnftp</code> to show all responses from the remote server, as well as report on data transfer statistics.</dd> 
<dt><code>-x</code> <var>xfersize</var></dt> 
<dd>Set the size of the socket send and receive buffers to <var>xfersize</var> bytes. Refer to <code>xferbuf</code> for more information.</dd> 
<dt><code>-?</code></dt> 
<dd>Display help to stdout, and exit.</dd>
</dl>
<p>The client host with which <code>tnftp</code> is to communicate may be specified on the command line. If this is done, <code>tnftp</code> will immediately attempt to establish a connection to an FTP server on that host; otherwise, <code>tnftp</code> will enter its command interpreter and await instructions from the user. When <code>tnftp</code> is awaiting commands from the user the prompt ‘<code>ftp&gt;</code>’ is provided to the user. The following commands are recognized by <code>tnftp</code>:</p>
<dl> 
<dt><code>!</code> [<var>command</var> [<var>args</var>]]</dt> 
<dd>Invoke an interactive shell on the local machine. If there are arguments, the first is taken to be a command to execute directly, with the rest of the arguments as its arguments.</dd> 
<dt><code>$</code> <var>macro-name</var> [<var>args</var>]</dt> 
<dd>Execute the macro <var>macro-name</var> that was defined with the <code>macdef</code> command. Arguments are passed to the macro unglobbed.</dd> 
<dt><code>account</code> [<var>passwd</var>]</dt> 
<dd>Supply a supplemental password required by a remote system for access to resources once a login has been successfully completed. If no argument is included, the user will be prompted for an account password in a non-echoing input mode.</dd> 
<dt><code>append</code> <var>local-file</var> [<var>remote-file</var>]</dt> 
<dd>Append a local file to a file on the remote machine. If <var>remote-file</var> is left unspecified, the local file name is used in naming the remote file after being altered by any <code>ntrans</code> or <code>nmap</code> setting. File transfer uses the current settings for <code>type</code>, <code>form</code>, <code>mode</code>, and <code>struct</code>.</dd> 
<dt><code>ascii</code></dt> 
<dd>A synonym for <code>type</code> <code>ascii</code>.</dd> 
<dt><code>bell</code></dt> 
<dd>Arrange that a bell be sounded after each file transfer command is completed.</dd> 
<dt><code>binary</code></dt> 
<dd>A synonym for <code>type</code> <code>binary</code>.</dd> 
<dt><code>bye</code></dt> 
<dd>Terminate the FTP session with the remote server and exit <code>tnftp</code>. An end of file will also terminate the session and exit.</dd> 
<dt><code>case</code></dt> 
<dd>Toggle remote computer file name case mapping during <code>get</code>, <code>mget</code> and <code>mput</code> commands. When <code>case</code> is on (default is off), remote computer file names with all letters in upper case are written in the local directory with the letters mapped to lower case.</dd> 
<dt><code>cd</code> <var>remote-directory</var></dt> 
<dd>Change the working directory on the remote machine to <var>remote-directory</var>.</dd> 
<dt><code>cdup</code></dt> 
<dd>Change the remote machine working directory to the parent of the current remote machine working directory.</dd> 
<dt><code>chmod</code> <var>mode remote-file</var></dt> 
<dd>Change the permission modes of the file <var>remote-file</var> on the remote system to <var>mode</var>.</dd> 
<dt><code>close</code></dt> 
<dd>Terminate the FTP session with the remote server, and return to the command interpreter. Any defined macros are erased.</dd> 
<dt><code>connect</code> <var>host</var> [<var>port</var>]</dt> 
<dd>A synonym for <code>open</code>.</dd> 
<dt><code>cr</code></dt> 
<dd>Toggle carriage return stripping during <code>type</code> <code>ascii</code> file retrieval. Records are denoted by a carriage return/linefeed sequence during <code>type</code> <code>ascii</code> file transfer. When <code>cr</code> is on (the default), carriage returns are stripped from this sequence to conform with the UNIX single linefeed record delimiter. Records on non-UNIX remote systems may contain single linefeeds; when a <code>type</code> <code>ascii</code> transfer is made, these linefeeds may be distinguished from a record delimiter only when <code>cr</code> is off.</dd> 
<dt><code>debug</code> [<var>debug-value</var>]</dt> 
<dd>Toggle debugging mode. If an optional <var>debug-value</var> is specified it is used to set the debugging level. When debugging is on, <code>tnftp</code> prints each command sent to the remote machine, preceded by the string ‘<code>--&gt;</code>’.</dd> 
<dt><code>delete</code> <var>remote-file</var></dt> 
<dd>Delete the file <var>remote-file</var> on the remote machine.</dd> 
<dt><code>dir</code> [<var>remote-path</var> [<var>local-file</var>]]</dt> 
<dd>Print a listing of the contents of a directory on the remote machine. The listing includes any system-dependent information that the server chooses to include; for example, most UNIX systems will produce output from the command ‘<code>ls -l</code>’. If <var>remote-path</var> is left unspecified, the current working directory is used. If interactive prompting is on, <code>tnftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>dir</code> output. If no local file is specified, or if <var>local-file</var> is ‘<code>-</code>’, the output is sent to the terminal.</dd> 
<dt><code>disconnect</code></dt> 
<dd>A synonym for <code>close</code>.</dd> 
<dt><code>edit</code></dt> 
<dd>Toggle command line editing, and context sensitive command and file completion. This is automatically enabled if input is from a terminal, and disabled otherwise.</dd> 
<dt><code>epsv</code>, <code>epsv4</code>, <code>epsv6</code></dt> 
<dd>Toggle the use of the extended <code>EPSV</code> and <code>EPRT</code> commands on all IP, IPv4, and IPv6 connections respectively. First try <code>EPSV</code>/<code>EPRT</code>, and then <code>PASV</code>/<code>PORT</code>. This is enabled by default. If an extended command fails then this option will be temporarily disabled for the duration of the current connection, or until <code>epsv</code>, <code>epsv4</code>, or <code>epsv6</code> is executed again.</dd> 
<dt><code>exit</code></dt> 
<dd>A synonym for <code>bye</code>.</dd> 
<dt><code>features</code></dt> 
<dd>Display what features the remote server supports (using the <code>FEAT</code> command).</dd> 
<dt><code>fget</code> <var>localfile</var></dt> 
<dd>Retrieve the files listed in <var>localfile</var>, which has one line per filename.</dd> 
<dt><code>form</code> <var>format</var></dt> 
<dd>Set the file transfer format control to <var>format</var>. The default (and only supported) <var>format</var> is ‘<code>non-print</code>’.</dd> 
<dt><code>ftp</code> <var>host</var> [<var>port</var>]</dt> 
<dd>A synonym for <code>open</code>.</dd> 
<dt><code>gate</code> [<var>host</var> [<var>port</var>]]</dt> 
<dd>Toggle gate-ftp mode, which used to connect through the TIS FWTK and Gauntlet FTP proxies. This will not be permitted if the gate-ftp server hasn't been set (either explicitly by the user, or from the <code>FTPSERVER</code> environment variable). If <var>host</var> is given, then gate-ftp mode will be enabled, and the gate-ftp server will be set to <var>host</var>. If <var>port</var> is also given, that will be used as the port to connect to on the gate-ftp server.</dd> 
<dt><code>get</code> <var>remote-file</var> [<var>local-file</var>]</dt> 
<dd>Retrieve the <var>remote-file</var> and store it on the local machine. If the local file name is not specified, it is given the same name it has on the remote machine, subject to alteration by the current <code>case</code>, <code>ntrans</code>, and <code>nmap</code> settings. The current settings for <code>type</code>, <code>form</code>, <code>mode</code>, and <code>struct</code> are used while transferring the file.</dd> 
<dt><code>glob</code></dt> 
<dd>Toggle filename expansion for <code>mdelete</code>, <code>mget</code>, <code>mput</code>, and <code>mreget</code>. If globbing is turned off with <code>glob</code>, the file name arguments are taken literally and not expanded. Globbing for <code>mput</code> is done as in <a href="/docs/linux/man/1-csh/">csh</a>(1). For <code>mdelete</code>, <code>mget</code>, and <code>mreget</code>, each remote file name is expanded separately on the remote machine and the lists are not merged. Expansion of a directory name is likely to be different from expansion of the name of an ordinary file: the exact result depends on the foreign operating system and FTP server, and can be previewed by doing ‘<code>mls remote-files -</code>’. Note: <code>mget</code>, <code>mput</code> and <code>mreget</code> are not meant to transfer entire directory subtrees of files. That can be done by transferring a <a href="/docs/linux/man/1-tar/">tar</a>(1) archive of the subtree (in <code>type</code> <code>binary</code> mode).</dd> 
<dt><code>hash</code> [<var>size</var>]</dt> 
<dd>Toggle hash-sign (‘<code>#</code>’) printing for each data block transferred. The size of a data block defaults to 1024 bytes. This can be changed by specifying <var>size</var> in bytes. Enabling <code>hash</code> disables <code>progress</code>.</dd> 
<dt><code>help</code> [<var>command</var>]</dt> 
<dd>Print an informative message about the meaning of <var>command</var>. If no argument is given, <code>tnftp</code> prints a list of the known commands.</dd> 
<dt><code>idle</code> [<var>seconds</var>]</dt> 
<dd>Set the inactivity timer on the remote server to <var>seconds</var> seconds. If <var>seconds</var> is omitted, the current inactivity timer is printed.</dd> 
<dt><code>image</code></dt> 
<dd>A synonym for <code>type</code> <code>binary</code>.</dd> 
<dt><code>lcd</code> [<var>directory</var>]</dt> 
<dd>Change the working directory on the local machine. If no <var>directory</var> is specified, the user's home directory is used.</dd> 
<dt><code>less</code> <var>file</var></dt> 
<dd>A synonym for <code>page</code>.</dd> 
<dt><code>lpage</code> <var>local-file</var></dt> 
<dd>Display <var>local-file</var> with the program specified by the <code>set pager</code> option.</dd> 
<dt><code>lpwd</code></dt> 
<dd>Print the working directory on the local machine.</dd> 
<dt><code>ls</code> [<var>remote-path</var> [<var>local-file</var>]]</dt> 
<dd>A synonym for <code>dir</code>.</dd> 
<dt><code>macdef</code> <var>macro-name</var></dt> 
<dd>Define a macro. Subsequent lines are stored as the macro <var>macro-name</var>; a null line (consecutive newline characters in a file or carriage returns from the terminal) terminates macro input mode. There is a limit of 16 macros and 4096 total characters in all defined macros. Macro names can be a maximum of 8 characters. Macros are only applicable to the current session they are defined within (or if defined outside a session, to the session invoked with the next <code>open</code> command), and remain defined until a <code>close</code> command is executed. To invoke a macro, use the <code>$</code> command (see above). <p>The macro processor interprets ‘<code>$</code>’ and ‘<code>\</code>’ as special characters. A ‘<code>$</code>’ followed by a number (or numbers) is replaced by the corresponding argument on the macro invocation command line. A ‘<code>$</code>’ followed by an ‘<code>i</code>’ signals the macro processor that the executing macro is to be looped. On the first pass ‘<code>$i</code>’ is replaced by the first argument on the macro invocation command line, on the second pass it is replaced by the second argument, and so on. A ‘<code>\</code>’ followed by any character is replaced by that character. Use the ‘<code>\</code>’ to prevent special treatment of the ‘<code>$</code>’.</p> </dd> 
<dt><code>mdelete</code> [<var>remote-files</var>]</dt> 
<dd>Delete the <var>remote-files</var> on the remote machine.</dd> 
<dt><code>mdir</code> <var>remote-files local-file</var></dt> 
<dd>Like <code>dir</code>, except multiple remote files may be specified. If interactive prompting is on, <code>tnftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>mdir</code> output.</dd> 
<dt><code>mget</code> <var>remote-files</var></dt> 
<dd>Expand the <var>remote-files</var> on the remote machine and do a <code>get</code> for each file name thus produced. See <code>glob</code> for details on the filename expansion. Resulting file names will then be processed according to <code>case</code>, <code>ntrans</code>, and <code>nmap</code> settings. Files are transferred into the local working directory, which can be changed with <code>lcd</code> <var>directory</var>; new local directories can be created with <code>! mkdir</code> <var>directory</var>.</dd> 
<dt><code>mkdir</code> <var>directory-name</var></dt> 
<dd>Make a directory on the remote machine.</dd> 
<dt><code>mls</code> <var>remote-files local-file</var></dt> 
<dd>Like <code>ls</code>, except multiple remote files may be specified, and the <var>local-file</var> must be specified. If interactive prompting is on, <code>tnftp</code> will prompt the user to verify that the last argument is indeed the target local file for receiving <code>mls</code> output.</dd> 
<dt><code>mlsd</code> [<var>remote-path</var>]</dt> 
<dd>Display the contents of <var>remote-path</var> (which should default to the current directory if not given) in a machine-parsable form, using <code>MLSD</code>. The format of display can be changed with ‘<code>remopts mlst</code> <var>...</var>’.</dd> 
<dt><code>mlst</code> [<var>remote-path</var>]</dt> 
<dd>Display the details about <var>remote-path</var> (which should default to the current directory if not given) in a machine-parsable form, using <code>MLST</code>. The format of display can be changed with ‘<code>remopts mlst</code> <var>...</var>’.</dd> 
<dt><code>mode</code> <var>mode-name</var></dt> 
<dd>Set the file transfer transmission mode to <var>mode-name</var>. The default (and only supported) <var>mode-name</var> is ‘<code>stream</code>’.</dd> 
<dt><code>modtime</code> <var>remote-file</var></dt> 
<dd>Show the last modification time of the file on the remote machine, in <code>RFC 2822</code> format.</dd> 
<dt><code>more</code> <var>file</var></dt> 
<dd>A synonym for <code>page</code>.</dd> 
<dt><code>mput</code> <var>local-files</var></dt> 
<dd>Expand wild cards in the list of local files given as arguments and do a <code>put</code> for each file in the resulting list. See <code>glob</code> for details of filename expansion. Resulting file names will then be processed according to <code>ntrans</code> and <code>nmap</code> settings.</dd> 
<dt><code>mreget</code> <var>remote-files</var></dt> 
<dd>As per <code>mget</code>, but performs a <code>reget</code> instead of <code>get</code>.</dd> 
<dt><code>msend</code> <var>local-files</var></dt> 
<dd>A synonym for <code>mput</code>.</dd> 
<dt><code>newer</code> <var>remote-file</var> [<var>local-file</var>]</dt> 
<dd>Get the file only if the modification time of the remote file is more recent that the file on the current system. If the file does not exist on the current system, the remote file is considered <code>newer</code>. Otherwise, this command is identical to <code>get</code>.</dd> 
<dt><code>nlist</code> [<var>remote-path</var> [<var>local-file</var>]]</dt> 
<dd>A synonym for <code>ls</code>.</dd> 
<dt><code>nmap</code> [<var>inpattern outpattern</var>]</dt> 
<dd>Set or unset the filename mapping mechanism. If no arguments are specified, the filename mapping mechanism is unset. If arguments are specified, remote filenames are mapped during <code>mput</code> commands and <code>put</code> commands issued without a specified remote target filename. If arguments are specified, local filenames are mapped during <code>mget</code> commands and <code>get</code> commands issued without a specified local target filename. This command is useful when connecting to a non-UNIX remote computer with different file naming conventions or practices. The mapping follows the pattern set by <var>inpattern</var> and <var>outpattern</var>. <p><var>inpattern</var> is a template for incoming filenames (which may have already been processed according to the <code>ntrans</code> and <code>case</code> settings). Variable templating is accomplished by including the sequences ‘<code>$1</code>’, ‘<code>$2</code>’, ..., ‘<code>$9</code>’ in <var>inpattern</var>. Use ‘<code>\</code>’ to prevent this special treatment of the ‘<code>$</code>’ character. All other characters are treated literally, and are used to determine the <code>nmap</code> [<var>inpattern</var>] variable values. For example, given <var>inpattern</var> ‘<code>$1.$2</code>’ and the remote file name ‘<code>mydata.data</code>’, ‘<code>$1</code>’ would have the value ‘<code>mydata</code>’, and ‘<code>$2</code>’ would have the value ‘<code>data</code>’.</p> <p>The <var>outpattern</var> determines the resulting mapped filename. The sequences ‘<code>$1</code>’, ‘<code>$2</code>’, ..., ‘<code>$9</code>’ are replaced by any value resulting from the <var>inpattern</var> template. The sequence ‘<code>$0</code>’ is replaced by the original filename. Additionally, the sequence <code>[</code><var>seq1</var><code>,</code><var>seq2</var><code>]</code> is replaced by <var>seq1</var> if <var>seq1</var> is not a null string; otherwise it is replaced by <var>seq2</var>. For example, the command</p>  <p><code>nmap $1.$2.$3 [$1,$2].[$2,file]</code></p> <p>would yield the output filename ‘<code>myfile.data</code>’ for input filenames ‘<code>myfile.data</code>’ and ‘<code>myfile.data.old</code>’, ‘<code>myfile.file</code>’ for the input filename ‘<code>myfile</code>’, and ‘<code>myfile.myfile</code>’ for the input filename ‘<code>.myfile</code>’. Spaces may be included in <var>outpattern</var>, as in the example:</p>  <p><code>nmap $1 sed s/ *$// &gt; $1</code></p> <p>Use the ‘<code>\</code>’ character to prevent special treatment of the ‘<code>$</code>’, ‘<code>[</code>’, ‘<code>]</code>’, and ‘<code>,</code>’ characters.</p> </dd> 
<dt><code>ntrans</code> [<var>inchars</var> [<var>outchars</var>]]</dt> 
<dd>Set or unset the filename character translation mechanism. If no arguments are specified, the filename character translation mechanism is unset. If arguments are specified, characters in remote filenames are translated during <code>mput</code> commands and <code>put</code> commands issued without a specified remote target filename. If arguments are specified, characters in local filenames are translated during <code>mget</code> commands and <code>get</code> commands issued without a specified local target filename. This command is useful when connecting to a non-UNIX remote computer with different file naming conventions or practices. Characters in a filename matching a character in <var>inchars</var> are replaced with the corresponding character in <var>outchars</var>. If the character's position in <var>inchars</var> is longer than the length of <var>outchars</var>, the character is deleted from the file name.</dd> 
<dt><code>open</code> <var>host</var> [<var>port</var>]</dt> 
<dd>Establish a connection to the specified <var>host</var> FTP server. An optional port number may be supplied, in which case, <code>tnftp</code> will attempt to contact an FTP server at that port. If the <code>set auto-login</code> option is on (default), <code>tnftp</code> will also attempt to automatically log the user in to the FTP server (see below).</dd> 
<dt><code>page</code> <var>file</var></dt> 
<dd>Retrieve <code>file</code> and display with the program specified by the <code>set pager</code> option.</dd> 
<dt><code>passive</code> [<code>auto</code>]</dt> 
<dd>Toggle passive mode (if no arguments are given). If <code>auto</code> is given, act as if <code>FTPMODE</code> is set to ‘auto’. If passive mode is turned on (default), <code>tnftp</code> will send a <code>PASV</code> command for all data connections instead of a <code>PORT</code> command. The <code>PASV</code> command requests that the remote server open a port for the data connection and return the address of that port. The remote server listens on that port and the client connects to it. When using the more traditional <code>PORT</code> command, the client listens on a port and sends that address to the remote server, who connects back to it. Passive mode is useful when using <code>tnftp</code> through a gateway router or host that controls the directionality of traffic. (Note that though FTP servers are required to support the <code>PASV</code> command by <code>RFC 1123</code>, some do not.)</dd> 
<dt><code>pdir</code> [<var>remote-path</var>]</dt> 
<dd>Perform <code>dir</code> [<var>remote-path</var>], and display the result with the program specified by the <code>set pager</code> option.</dd> 
<dt><code>pls</code> [<var>remote-path</var>]</dt> 
<dd>Perform <code>ls</code> [<var>remote-path</var>], and display the result with the program specified by the <code>set pager</code> option.</dd> 
<dt><code>pmlsd</code> [<var>remote-path</var>]</dt> 
<dd>Perform <code>mlsd</code> [<var>remote-path</var>], and display the result with the program specified by the <code>set pager</code> option.</dd> 
<dt><code>preserve</code></dt> 
<dd>Toggle preservation of modification times on retrieved files.</dd> 
<dt><code>progress</code></dt> 
<dd>Toggle display of transfer progress bar. The progress bar will be disabled for a transfer that has <var>local-file</var> as ‘<code>-</code>’ or a command that starts with ‘<code>|</code>’. Refer to FILE NAMING CONVENTIONS for more information. Enabling <code>progress</code> disables <code>hash</code>.</dd> 
<dt><code>prompt</code></dt> 
<dd>Toggle interactive prompting. Interactive prompting occurs during multiple file transfers to allow the user to selectively retrieve or store files. If prompting is turned off (default is on), any <code>mget</code> or <code>mput</code> will transfer all files, and any <code>mdelete</code> will delete all files. <p>When prompting is on, the following commands are available at a prompt:</p> <dl> 
<dt><code>a</code></dt> 
<dd>Answer ‘yes’ to the current file, and automatically answer ‘yes’ to any remaining files for the current command.</dd> 
<dt><code>n</code></dt> 
<dd>Answer ‘no’, and do not transfer the file.</dd> 
<dt><code>p</code></dt> 
<dd>Answer ‘yes’ to the current file, and turn off prompt mode (as if <code>prompt off</code> had been given).</dd> 
<dt><code>q</code></dt> 
<dd>Terminate the current operation.</dd> 
<dt><code>y</code></dt> 
<dd>Answer ‘yes’, and transfer the file.</dd> 
<dt><code>?</code></dt> 
<dd>Display a help message.</dd> </dl> <p>Any other response will answer ‘yes’ to the current file.</p> </dd> 
<dt><code>proxy</code> <var>ftp-command</var></dt> 
<dd>Execute an FTP command on a secondary control connection. This command allows simultaneous connection to two remote FTP servers for transferring files between the two servers. The first <code>proxy</code> command should be an <code>open</code>, to establish the secondary control connection. Enter the command ‘<code>proxy ?</code>’ to see other FTP commands executable on the secondary connection. The following commands behave differently when prefaced by <code>proxy</code>: <code>open</code> will not define new macros during the auto-login process, <code>close</code> will not erase existing macro definitions, <code>get</code> and <code>mget</code> transfer files from the host on the primary control connection to the host on the secondary control connection, and <code>put</code>, <code>mput</code>, and <code>append</code> transfer files from the host on the secondary control connection to the host on the primary control connection. Third party file transfers depend upon support of the FTP protocol <code>PASV</code> command by the server on the secondary control connection.</dd> 
<dt><code>put</code> <var>local-file</var> [<var>remote-file</var>]</dt> 
<dd>Store a local file on the remote machine. If <var>remote-file</var> is left unspecified, the local file name is used after processing according to any <code>ntrans</code> or <code>nmap</code> settings in naming the remote file. File transfer uses the current settings for <code>type</code>, <code>form</code>, <code>mode</code>, and <code>struct</code>.</dd> 
<dt><code>pwd</code></dt> 
<dd>Print the name of the current working directory on the remote machine.</dd> 
<dt><code>quit</code></dt> 
<dd>A synonym for <code>bye</code>.</dd> 
<dt><code>quote</code> [<var>arg ...</var>]</dt> 
<dd>The arguments specified are sent, verbatim, to the remote FTP server.</dd> 
<dt><code>rate</code> <var>direction</var> [<var>maximum</var> [<var>increment</var>]]</dt> 
<dd>Throttle the maximum transfer rate to <var>maximum</var> bytes/second. If <var>maximum</var> is 0, disable the throttle. <p><var>direction</var> may be one of:</p> <dl> 
<dt><code>all</code></dt> 
<dd>Both directions.</dd> 
<dt><code>get</code></dt> 
<dd>Incoming transfers.</dd> 
<dt><code>put</code></dt> 
<dd>Outgoing transfers.</dd> </dl> <p><var>maximum</var> can be modified on the fly by <var>increment</var> bytes (default: 1024) each time a given signal is received:</p> <dl> 
<dt><code>SIGUSR1</code></dt> 
<dd>Increment <var>maximum</var> by <var>increment</var> bytes.</dd> 
<dt><code>SIGUSR2</code></dt> 
<dd>Decrement <var>maximum</var> by <var>increment</var> bytes. The result must be a positive number.</dd> </dl> <p>If <var>maximum</var> is not supplied, the current throttle rates are displayed.</p> <p>Note: <code>rate</code> is not yet implemented for <code>type</code> <code>ascii</code> transfers.</p> </dd> 
<dt><code>rcvbuf</code> <var>size</var></dt> 
<dd>Set the size of the socket receive buffer to <var>size</var>.</dd> 
<dt><code>recv</code> <var>remote-file</var> [<var>local-file</var>]</dt> 
<dd>A synonym for <code>get</code>.</dd> 
<dt><code>reget</code> <var>remote-file</var> [<var>local-file</var>]</dt> 
<dd><code>reget</code> acts like <code>get</code>, except that if <var>local-file</var> exists and is smaller than <var>remote-file</var>, <var>local-file</var> is presumed to be a partially transferred copy of <var>remote-file</var> and the transfer is continued from the apparent point of failure. This command is useful when transferring very large files over networks that are prone to dropping connections.</dd> 
<dt><code>remopts</code> <var>command</var> [<var>command-options</var>]</dt> 
<dd>Set options on the remote FTP server for <var>command</var> to <var>command-options</var> (whose absence is handled on a command-specific basis). Remote FTP commands known to support options include: <code>MLST</code> (used for <code>MLSD</code> and <code>MLST</code>).</dd> 
<dt><code>rename</code> [<var>from</var> [<var>to</var>]]</dt> 
<dd>Rename the file <var>from</var> on the remote machine, to the file <var>to</var>.</dd> 
<dt><code>reset</code></dt> 
<dd>Clear reply queue. This command re-synchronizes command/reply sequencing with the remote FTP server. Resynchronization may be necessary following a violation of the FTP protocol by the remote server.</dd> 
<dt><code>restart</code> <var>marker</var></dt> 
<dd>Restart the immediately following <code>get</code> or <code>put</code> at the indicated <var>marker</var>. On UNIX systems, marker is usually a byte offset into the file.</dd> 
<dt><code>rhelp</code> [<var>command-name</var>]</dt> 
<dd>Request help from the remote FTP server. If a <var>command-name</var> is specified it is supplied to the server as well.</dd> 
<dt><code>rmdir</code> <var>directory-name</var></dt> 
<dd>Delete a directory on the remote machine.</dd> 
<dt><code>rstatus</code> [<var>remote-file</var>]</dt> 
<dd>With no arguments, show status of remote machine. If <var>remote-file</var> is specified, show status of <var>remote-file</var> on remote machine.</dd> 
<dt><code>runique</code></dt> 
<dd>Toggle storing of files on the local system with unique filenames. If a file already exists with a name equal to the target local filename for a <code>get</code> or <code>mget</code> command, a ‘<code>.1</code>’ is appended to the name. If the resulting name matches another existing file, a ‘<code>.2</code>’ is appended to the original name. If this process continues up to ‘<code>.99</code>’, an error message is printed, and the transfer does not take place. The generated unique filename will be reported. Note that <code>runique</code> will not affect local files generated from a shell command (see below). The default value is off.</dd> 
<dt><code>send</code> <var>local-file</var> [<var>remote-file</var>]</dt> 
<dd>A synonym for <code>put</code>.</dd> 
<dt><code>sendport</code></dt> 
<dd>Toggle the use of <code>PORT</code> commands. By default, <code>tnftp</code> will attempt to use a <code>PORT</code> command when establishing a connection for each data transfer. The use of <code>PORT</code> commands can prevent delays when performing multiple file transfers. If the <code>PORT</code> command fails, <code>tnftp</code> will use the default data port. When the use of <code>PORT</code> commands is disabled, no attempt will be made to use <code>PORT</code> commands for each data transfer. This is useful for certain FTP implementations which do ignore <code>PORT</code> commands but, incorrectly, indicate they've been accepted.</dd> 
<dt><code>set</code> [<var>option</var> <var>value</var>]</dt> 
<dd>Set <var>option</var> to <var>value</var>. If <var>option</var> and <var>value</var> are not given, display all of the options and their values. The supported <var>option</var> values are: <dl> 
<dt><code>anonpass</code></dt> 
<dd>Defaults to <code>$FTPANONPASS</code></dd> 
<dt><code>ftp_proxy</code></dt> 
<dd>Defaults to <code>$ftp_proxy</code>.</dd> 
<dt><code>http_proxy</code></dt> 
<dd>Defaults to <code>$http_proxy</code>.</dd> 
<dt><code>https_proxy</code></dt> 
<dd>Defaults to <code>$https_proxy</code>.</dd> 
<dt><code>no_proxy</code></dt> 
<dd>Defaults to <code>$no_proxy</code>.</dd> 
<dt><code>pager</code></dt> 
<dd>Defaults to <code>$PAGER</code>.</dd> 
<dt><code>prompt</code></dt> 
<dd>Defaults to <code>$FTPPROMPT</code>.</dd> 
<dt><code>rprompt</code></dt> 
<dd>Defaults to <code>$FTPRPROMPT</code>.</dd> 
<dt><code>sslnoverify</code></dt> 
<dd>Defaults to <code>$FTPSSLNOVERIFY</code>.</dd> </dl> </dd> 
<dt><code>site</code> [<var>arg ...</var>]</dt> 
<dd>The arguments specified are sent, verbatim, to the remote FTP server as a <code>SITE</code> command.</dd> 
<dt><code>size</code> <var>remote-file</var></dt> 
<dd>Return size of <var>remote-file</var> on remote machine.</dd> 
<dt><code>sndbuf</code> <var>size</var></dt> 
<dd>Set the size of the socket send buffer to <var>size</var>.</dd> 
<dt><code>status</code></dt> 
<dd>Show the current status of <code>tnftp</code>.</dd> 
<dt><code>struct</code> <var>struct-name</var></dt> 
<dd>Set the file transfer data structures to <var>struct-name</var>. The default (and only supported) <var>struct-name</var> is ‘<code>file</code>’.</dd> 
<dt><code>sunique</code></dt> 
<dd>Toggle storing of files on remote machine under unique file names. The remote FTP server must support FTP protocol <code>STOU</code> command for successful completion. The remote server will report unique name. Default value is off.</dd> 
<dt><code>system</code></dt> 
<dd>Show the type of operating system running on the remote machine.</dd> 
<dt><code>tenex</code></dt> 
<dd>A synonym for <code>type</code> <code>tenex</code>.</dd> 
<dt><code>throttle</code></dt> 
<dd>A synonym for <code>rate</code>.</dd> 
<dt><code>trace</code></dt> 
<dd>Toggle packet tracing.</dd> 
<dt><code>type</code> [<var>type-name</var>]</dt> 
<dd>Set the file transfer data type to <var>type-name</var>. If no type is specified, the current type is printed. Supported <var>type-name</var> values are: <dl> 
<dt><code>ascii</code></dt> 
<dd>Network ASCII. This is the default type.</dd> 
<dt><code>binary</code></dt> 
<dd>8-bit byte binary transfer, without any transformations.</dd> 
<dt><code>ebcdic</code></dt> 
<dd>EBCDIC transfer. Not implemented in <code>tnftp</code>.</dd> 
<dt><code>image</code></dt> 
<dd>A synonym for <code>type</code> <code>binary</code>.</dd> 
<dt><code>tenex</code></dt> 
<dd>Set the file transfer type to that needed to binary transfer with TENEX machines, with local byte size 8.</dd> </dl> </dd> 
<dt><code>umask</code> [<var>newmask</var>]</dt> 
<dd>Set the default umask on the remote server to <var>newmask</var>. If <var>newmask</var> is omitted, the current umask is printed.</dd> 
<dt><code>unset</code> <var>option</var></dt> 
<dd>Unset <var>option</var>. Refer to <code>set</code> for more information.</dd> 
<dt><code>usage</code> <var>command</var></dt> 
<dd>Print the usage message for <var>command</var>.</dd> 
<dt><code>user</code> <var>user-name</var> [<var>password</var> [<var>account</var>]]</dt> 
<dd>Identify yourself to the remote FTP server. If the <var>password</var> is not specified and the server requires it, <code>tnftp</code> will prompt the user for it (after disabling local echo). If an <var>account</var> field is not specified, and the FTP server requires it, the user will be prompted for it. If an <var>account</var> field is specified, an account command will be relayed to the remote server after the login sequence is completed if the remote server did not require it for logging in. Unless <code>tnftp</code> is invoked with “auto-login” disabled, this process is done automatically on initial connection to the FTP server.</dd> 
<dt><code>verbose</code></dt> 
<dd>Toggle verbose mode. In verbose mode, all responses from the FTP server are displayed to the user. In addition, if verbose is on, when a file transfer completes, statistics regarding the efficiency of the transfer are reported. By default, verbose is on.</dd> 
<dt><code>xferbuf</code> <var>size</var></dt> 
<dd>Set the size of the socket send and receive buffers to <var>size</var>. If <var>size</var> is 0, the default values for the operating system are used.</dd> 
<dt><code>?</code> [<var>command</var>]</dt> 
<dd>A synonym for <code>help</code>.</dd>
</dl>
<p>Command arguments which have embedded spaces may be quoted with quote ‘<code>&quot;</code>’ marks.</p>
<p>Commands which toggle settings can take an explicit <code>on</code> or <code>off</code> argument to force the setting appropriately.</p>
<p>Commands which take a byte count as an argument (e.g., <code>hash</code>, <code>rate</code>, and <code>xferbuf</code>) support an optional suffix on the argument which changes the interpretation of the argument. Supported suffixes are:</p> <dl> 
<dt><code>b</code></dt> 
<dd>Causes no modification. (Optional)</dd> 
<dt><code>k</code></dt> 
<dd>Kilo; multiply the argument by 1024</dd> 
<dt><code>m</code></dt> 
<dd>Mega; multiply the argument by 1048576</dd> 
<dt><code>g</code></dt> 
<dd>Giga; multiply the argument by 1073741824</dd>
</dl> <p>If <code>tnftp</code> receives a <code>SIGINFO</code> (see the <code>status</code> argument of <a href="/docs/linux/man/1-stty/">stty</a>(1)) or <code>SIGQUIT</code> signal whilst a transfer is in progress, the current transfer rate statistics will be written to the standard error output, in the same format as the standard completion message.</p> <h2>AUTO-FETCHING FILES</h2>
<p>In addition to standard commands, this version of <code>tnftp</code> supports an auto-fetch feature. To enable auto-fetch, simply pass the list of hostnames/files on the command line.</p>
<p>The following formats are valid syntax for an auto-fetch element:</p>
<dl> 
<dt>[<var>user</var><code>@</code>]<var>host</var><code>:</code>[<var>path</var>][<code>/</code>]</dt> 
<dd>“Classic” FTP format. <p>If <var>path</var> contains a glob character and globbing is enabled, (see <code>glob</code>), then the equivalent of <code>mget</code> <var>path</var> is performed.</p> <p>If the directory component of <var>path</var> contains no globbing characters, it is stored locally with the name basename (see <a href="/docs/linux/man/1-basename/">basename</a>(1)) of <code>path</code>, in the current directory. Otherwise, the full remote name is used as the local name, relative to the local root directory.</p> </dd> 
<dt><code>ftp://</code>[<var>user</var>[<code>:</code><var>password</var>]<code>@</code>]<var>host</var>[<code>:</code><var>port</var>]<code>/</code><var>path</var>[<code>/</code>][<code>;type=</code><var>type</var>]</dt> 
<dd>An FTP URL, retrieved using the FTP protocol if <code>set ftp_proxy</code> isn't defined. Otherwise, transfer the URL using HTTP via the proxy defined in <code>set ftp_proxy</code>. If <code>set ftp_proxy</code> isn't defined and <var>user</var> is given, login as <var>user</var>. In this case, use <var>password</var> if supplied, otherwise prompt the user for one. <p>If a suffix of ‘<code>;type=A</code>’ or ‘<code>;type=I</code>’ is supplied, then the transfer type will take place as <code>type</code> <code>ascii</code> or <code>type</code> <code>binary</code> (respectively). The default transfer type is <code>type</code> <code>binary</code>.</p> <p>In order to be compliant with <code>RFC 3986</code>, <code>tnftp</code> interprets the <var>path</var> part of an ‘<code>ftp://</code>’ auto-fetch URL as follows:</p> <ul> <li>The ‘<code>/</code>’ immediately after the <var>host</var>[<code>:</code><var>port</var>] is interpreted as a separator before the <var>path</var>, and not as part of the <var>path</var> itself.</li> <li>The <var>path</var> is interpreted as a ‘<code>/</code>’-separated list of name components. For all but the last such component, <code>tnftp</code> performs the equivalent of a <code>cd</code> command. For the last path component, <code>tnftp</code> performs the equivalent of a <code>get</code> command.</li> <li>Empty name components, which result from ‘<code>//</code>’ within the <var>path</var>, or from an extra ‘<code>/</code>’ at the beginning of the <var>path</var>, will cause the equivalent of a <code>cd</code> command without a directory name. This is unlikely to be useful.</li> <li>Any ‘<code>%</code><var>XX</var>’ codes (per <code>RFC 3986</code>) within the path components are decoded, with <var>XX</var> representing a character code in hexadecimal. This decoding takes place after the <var>path</var> has been split into components, but before each component is used in the equivalent of a <code>cd</code> or <code>get</code> command. Some often-used codes are ‘<code>%2F</code>’ (which represents ‘<code>/</code>’) and ‘<code>%7E</code>’ (which represents ‘<code>~</code>’).</li> </ul> <p>The above interpretation has the following consequences:</p> <ul> <li>The path is interpreted relative to the default login directory of the specified user or of the ‘anonymous’ user. If the / directory is required, use a leading path of ‘<code>%2F</code>’. If a user's home directory is required (and the remote server supports the syntax), use a leading path of ‘<code>%7E<var>user</var><code>/</code></code>’. For example, to retrieve /etc/motd from ‘<code>localhost</code>’ as the user ‘<code>myname</code>’ with the password ‘<code>mypass</code>’, use ‘<code>ftp://myname:mypass@localhost/%2fetc/motd</code>’</li> <li>The exact <code>cd</code> and <code>get</code> commands can be controlled by careful choice of where to use ‘<code>/</code>’ and where to use ‘<code>%2F</code>’ (or ‘<code>%2f</code>’). For example, the following URLs correspond to the equivalents of the indicated commands: <dl> 
<dt><code>ftp://</code><var>host</var><code>/</code><var>dir1</var><code>/</code><var>dir2</var><code>/</code><var>file</var></dt> 
<dd><code>cd</code> <var>dir1</var>, <code>cd</code> <var>dir2</var>, <code>get</code> <var>file</var>.</dd> 
<dt><code>ftp://</code><var>host</var><code>/%2F</code><var>dir1</var><code>/</code><var>dir2</var><code>/</code><var>file</var></dt> 
<dd><code>cd /</code><var>dir1</var>, <code>cd</code> <var>dir2</var>, <code>get</code> <var>file</var>.</dd> 
<dt><code>ftp://</code><var>host</var><code>/</code><var>dir1</var><code>%2F</code><var>dir2</var><code>/</code><var>file</var></dt> 
<dd><code>cd</code> <var>dir1</var><code>/</code><var>dir2</var>, <code>get</code> <var>file</var>.</dd> </dl> </li> <li>You must have appropriate access permission for each of the intermediate directories that is used in the equivalent of a <code>cd</code> command.</li> </ul> </dd> 
<dt><code>http://</code>[<var>user</var>[<code>:</code><var>password</var>]<code>@</code>]<var>host</var>[<code>:</code><var>port</var>]<code>/</code><var>path</var></dt> 
<dd>An HTTP URL, retrieved using the HTTP protocol. If <code>set http_proxy</code> is defined, it is used as a URL to an HTTP proxy server. If HTTP authorization is required to retrieve <var>path</var>, and <var>user</var> (and optionally <var>password</var>) is in the URL, use them for the first attempt to authenticate.</dd> 
<dt><code>https://</code>[<var>user</var>[<code>:</code><var>password</var>]<code>@</code>]<var>host</var>[<code>:</code><var>port</var>]<code>/</code><var>path</var></dt> 
<dd>An HTTPS URL, retrieved using the HTTPS protocol. If <code>set https_proxy</code> is defined, it is used as a URL to an HTTPS proxy server. If HTTPS authorization is required to retrieve <var>path</var>, and <var>user</var> (and optionally <var>password</var>) is in the URL, use them for the first attempt to authenticate.</dd> 
<dt><code>file:///</code><var>path</var></dt> 
<dd>A local URL, copied from /<var>path</var> on the local host.</dd> 
<dt><code>about:</code><var>topic</var></dt> 
<dd>Display information regarding <var>topic</var>; no file is retrieved for this auto-fetched element. Supported values include: <dl> 
<dt><code>about:ftp</code></dt> 
<dd>Information about <code>tnftp</code>.</dd> 
<dt><code>about:version</code></dt> 
<dd>The version of <code>tnftp</code>. Useful to provide when reporting problems.</dd> </dl> </dd>
</dl>
<p>Unless noted otherwise above, and <code>-o</code> <var>output</var> is not given, the file is stored in the current directory as the <a href="/docs/linux/man/1-basename/">basename</a>(1) of <var>path</var>. Note that if a HTTP redirect is received, the fetch is retried using the new target URL supplied by the server, with a corresponding new <var>path</var>. Using an explicit <code>-o</code> <var>output</var> is recommended, to avoid writing to unexpected file names.</p>
<p>If a classic format or an FTP URL format has a trailing ‘<code>/</code>’ or an empty <var>path</var> component, then <code>tnftp</code> will connect to the site and <code>cd</code> to the directory given as the path, and leave the user in interactive mode ready for further input. This will not work if <code>set ftp_proxy</code> is being used.</p>
<p>Direct HTTP transfers use HTTP 1.1. Proxied FTP and HTTP transfers use HTTP 1.0.</p>
<p>If <code>-R</code> is given, all auto-fetches that don't go via the FTP or HTTP proxies will be restarted. For FTP, this is implemented by using <code>reget</code> instead of <code>get</code>. For HTTP, this is implemented by using the ‘Range: bytes=’ HTTP/1.1 directive.</p>
<p>If WWW or proxy WWW authentication is required, you will be prompted to enter a username and password to authenticate with.</p>
<p>When specifying IPv6 numeric addresses in a URL, you need to surround the address in square brackets. E.g.: ‘<code>ftp://[::1]:21/</code>’. This is because colons are used in IPv6 numeric address as well as being the separator for the port number.</p> <h2>ABORTING A FILE TRANSFER</h2>
<p>To abort a file transfer, use the terminal interrupt key (usually Ctrl-C). Sending transfers will be immediately halted. Receiving transfers will be halted by sending an FTP protocol <code>ABOR</code> command to the remote server, and discarding any further data received. The speed at which this is accomplished depends upon the remote server's support for <code>ABOR</code> processing. If the remote server does not support the <code>ABOR</code> command, the prompt will not appear until the remote server has completed sending the requested file.</p>
<p>If the terminal interrupt key sequence is used whilst <code>tnftp</code> is awaiting a reply from the remote server for the <code>ABOR</code> processing, then the connection will be closed. This is different from the traditional behaviour (which ignores the terminal interrupt during this phase), but is considered more useful.</p> <h2>FILE NAMING CONVENTIONS</h2>
<p>Files specified as arguments to <code>tnftp</code> commands are processed according to the following rules.</p>
<ol> <li>If the file name ‘<code>-</code>’ is specified, the <var>stdin</var> (for reading) or <var>stdout</var> (for writing) is used.</li> <li>If the first character of the file name is ‘<code>|</code>’, the remainder of the argument is interpreted as a shell command. <code>tnftp</code> then forks a shell, using <a href="/docs/linux/man/3-popen/">popen</a>(3) with the argument supplied, and reads (writes) from the stdout (stdin). If the shell command includes spaces, the argument must be quoted; e.g. ‘<code>&quot;| ls -lt&quot;</code>’. A particularly useful example of this mechanism is: ‘<code>dir &quot;&quot; |more</code>’.</li> <li>Failing the above checks, if globbing is enabled, local file names are expanded according to the rules used in the <a href="/docs/linux/man/1-csh/">csh</a>(1); see the <code>glob</code> command. If the <code>tnftp</code> command expects a single local file (e.g. <code>put</code>), only the first filename generated by the globbing operation is used.</li> <li>For <code>mget</code> commands and <code>get</code> commands with unspecified local file names, the local filename is the remote filename, which may be altered by a <code>case</code>, <code>ntrans</code>, or <code>nmap</code> setting. The resulting filename may then be altered if <code>runique</code> is on.</li> <li>For <code>mput</code> commands and <code>put</code> commands with unspecified remote file names, the remote filename is the local filename, which may be altered by a <code>ntrans</code> or <code>nmap</code> setting. The resulting filename may then be altered by the remote server if <code>sunique</code> is on.</li>
</ol> <h2>FILE TRANSFER PARAMETERS</h2>
<p>The FTP specification in RFC 959 specifies many parameters which may affect a file transfer.</p>
<p>The file transfer parameter data type is specified as one of “ASCII type”, “EBCDIC type”, “image type” (also known as binary), and “local type” (for PDP-10's and PDP-20's mostly). <code>tnftp</code> only implements <code>type</code> <code>ascii</code>, <code>type</code> <code>binary</code>, <code>type</code> <code>image</code>, and <code>type</code> <code>tenex</code> with local byte size 8.</p>
<p><code>tnftp</code> supports only the default values for the remaining file transfer parameters via commands: <code>mode</code>, <code>form</code>, and <code>struct</code>.</p> <h2>THE .netrc FILE</h2>
<p>The .netrc file contains login and initialization information used by the auto-login process. It resides in the user's home directory, unless overridden with the <code>-N</code> <var>netrc</var> option, or specified in the <code>NETRC</code> environment variable. The following tokens are recognized; they may be separated by spaces, tabs, or new-lines:</p>
<dl> 
<dt><code>machine</code> <var>name</var></dt> 
<dd>Identify a remote machine <var>name</var>. The auto-login process searches the .netrc file for a <code>machine</code> token that matches the remote machine specified on the <code>tnftp</code> command line or as an <code>open</code> command argument. Once a match is made, the subsequent .netrc tokens are processed, stopping when the end of file is reached or another <code>machine</code> or a <code>default</code> token is encountered.</dd> 
<dt><code>default</code></dt> 
<dd>This is the same as <code>machine</code> <var>name</var> except that <code>default</code> matches any name. There can be only one <code>default</code> token, and it must be after all <code>machine</code> tokens. This is normally used as:  <p><code>default login anonymous password user@site</code></p> <p>thereby giving the user an automatic anonymous FTP login to machines not specified in .netrc. This can be overridden by using the <code>-n</code> flag to disable auto-login.</p> </dd> 
<dt><code>login</code> <var>name</var></dt> 
<dd>Identify a user on the remote machine. If this token is present, the auto-login process will initiate a login using the specified <var>name</var>.</dd> 
<dt><code>password</code> <var>string</var></dt> 
<dd>Supply a password. If this token is present, the auto-login process will supply the specified string if the remote server requires a password as part of the login process. Note that if this token is present in the .netrc file for any user other than <var>anonymous</var>, <code>tnftp</code> will abort the auto-login process if the .netrc is readable by anyone besides the user.</dd> 
<dt><code>account</code> <var>string</var></dt> 
<dd>Supply an additional account password. If this token is present, the auto-login process will supply the specified string if the remote server requires an additional account password, or the auto-login process will initiate an <code>ACCT</code> command if it does not.</dd> 
<dt><code>macdef</code> <var>name</var></dt> 
<dd>Define a macro. This token functions like the <code>tnftp</code> <code>macdef</code> command functions. A macro is defined with the specified name; its contents begin with the next .netrc line and continue until a blank line (consecutive new-line characters) is encountered. Like the other tokens in the .netrc file, a <code>macdef</code> is applicable only to the <code>machine</code> definition preceding it. A <code>macdef</code> entry cannot be used by multiple <code>machine</code> definitions; rather, it must be defined following each <code>machine</code> it is intended to be used with. If a macro named <code>init</code> is defined, it is automatically executed as the last step in the auto-login process. For example, <pre>default
macdef init
epsv4 off</pre> <p>followed by a blank line.</p> </dd>
</dl> <h2>COMMAND LINE EDITING</h2>
<p><code>tnftp</code> supports interactive command line editing, via the <a href="/docs/linux/man/3-editline/">editline</a>(3) library. It is enabled with the <code>edit</code> command, and is enabled by default if input is from a tty. Previous lines can be recalled and edited with the arrow keys, and other GNU Emacs-style editing keys may be used as well.</p>
<p>The <a href="/docs/linux/man/3-editline/">editline</a>(3) library is configured with a .editrc file — refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for more information.</p>
<p>An extra key binding is available to <code>tnftp</code> to provide context sensitive command and filename completion (including remote file completion). To use this, bind a key to the <a href="/docs/linux/man/3-editline/">editline</a>(3) command <code>ftp-complete</code>. By default, this is bound to the TAB key.</p> <h2>COMMAND LINE PROMPT</h2>
<p>By default, <code>tnftp</code> displays a command line prompt of ‘<code>ftp&gt; </code>’ to the user. This can be changed with the <code>set prompt</code> command.</p>
<p>A prompt can be displayed on the right side of the screen (after the command input) with the <code>set rprompt</code> command.</p>
<p>The following formatting sequences are replaced by the given information:</p> <dl> 
<dt><code>%/</code></dt> 
<dd>The current remote working directory.</dd> 
<dt><code>%c</code>[[<code>0</code>]<var>n</var>], <code>%.</code>[[<code>0</code>]<var>n</var>]</dt> 
<dd>The trailing component of the current remote working directory, or <var>n</var> trailing components if a digit <var>n</var> is given. If <var>n</var> begins with ‘<code>0</code>’, the number of skipped components precede the trailing component(s) in the format “<code>/</code><code>&lt;</code><var>number</var><code>&gt;</code><var>trailing</var>” (for ‘<code>%c</code>’) or “<code>...</code><var>trailing</var>” (for ‘<code>%.</code>’).</dd> 
<dt><code>%M</code></dt> 
<dd>The remote host name.</dd> 
<dt><code>%m</code></dt> 
<dd>The remote host name, up to the first dot ‘<code>.</code>’.</dd> 
<dt><code>%n</code></dt> 
<dd>The remote user name.</dd> 
<dt><code>%%</code></dt> 
<dd>A single percent character ‘<code>%</code>’.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>tnftp</code> uses the following environment variables.</p>
<dl> 
<dt><code>FTPANONPASS</code></dt> 
<dd>Password to send in an anonymous FTP transfer. Defaults to “<code>`whoami`@</code>”.</dd> 
<dt><code>FTPMODE</code></dt> 
<dd>Overrides the default operation mode. Supported values are: <dl> 
<dt><code>active</code></dt> 
<dd>active mode FTP only</dd> 
<dt><code>auto</code></dt> 
<dd>automatic determination of passive or active (this is the default)</dd> 
<dt><code>gate</code></dt> 
<dd>gate-ftp mode</dd> 
<dt><code>passive</code></dt> 
<dd>passive mode FTP only</dd> </dl> </dd> 
<dt><code>FTPPROMPT</code></dt> 
<dd>Command-line prompt to use. Defaults to ‘<code>ftp&gt; </code>’. Refer to COMMAND LINE PROMPT for more information.</dd> 
<dt><code>FTPRPROMPT</code></dt> 
<dd>Command-line right side prompt to use. Defaults to empty string. Refer to COMMAND LINE PROMPT for more information.</dd> 
<dt><code>FTPSERVER</code></dt> 
<dd>Host to use as gate-ftp server when <code>gate</code> is enabled.</dd> 
<dt><code>FTPSERVERPORT</code></dt> 
<dd>Port to use when connecting to gate-ftp server when <code>gate</code> is enabled. Default is port returned by a <a href="/docs/linux/man/3-getservbyname/">getservbyname</a>(3) lookup of “<code>ftpgate/tcp</code>”.</dd> 
<dt><code>FTPUSERAGENT</code></dt> 
<dd>The value to send for the HTTP User-Agent header.</dd> 
<dt><code>FTPSSLNOVERIFY</code></dt> 
<dd>Set to 1 to not verify SSL certificates.</dd> 
<dt><code>HOME</code></dt> 
<dd>For default location of a .netrc file, if one exists.</dd> 
<dt><code>NETRC</code></dt> 
<dd>An alternate location of the .netrc file.</dd> 
<dt><code>PAGER</code></dt> 
<dd>Used by various commands to display files. Defaults to <a href="/docs/linux/man/1-more/">more</a>(1) if empty or not set.</dd> 
<dt><code>SHELL</code></dt> 
<dd>For default shell.</dd> 
<dt><code>ftp_proxy</code></dt> 
<dd>URL of FTP proxy to use when making FTP URL requests (if not defined, use the standard FTP protocol). <p>See <code>http_proxy</code> for further notes about proxy use.</p> </dd> 
<dt><code>http_proxy</code></dt> 
<dd>URL of HTTP proxy to use when making HTTP URL requests. If proxy authentication is required and there is a username and password in this URL, they will automatically be used in the first attempt to authenticate to the proxy. <p>If “unsafe” URL characters are required in the username or password (for example ‘<code>@</code>’ or ‘<code>/</code>’), encode them with <code>RFC 3986</code> ‘<code>%<var>XX</var></code>’ encoding.</p> <p>Note that the use of a username and password in <code>ftp_proxy</code> and <code>http_proxy</code> may be incompatible with other programs that use it (such as <a href="/docs/linux/man/1-lynx/">lynx</a>(1)).</p> <p><i>NOTE</i>: this is not used for interactive sessions, only for command-line fetches.</p> </dd> 
<dt><code>https_proxy</code></dt> 
<dd>URL of HTTPS proxy to use when making HTTPS URL requests. <p>See <code>http_proxy</code> for further notes about proxy use.</p> </dd> 
<dt><code>no_proxy</code></dt> 
<dd>A space or comma separated list of hosts (or domains) for which proxying is not to be used. Each entry may have an optional trailing ‘<code>:<var>port</var></code>’, which restricts the matching to connections to that port.</dd>
</dl> <h2>EXTENDED PASSIVE MODE AND FIREWALLS</h2>
<p>Some firewall configurations do not allow <code>tnftp</code> to use extended passive mode. If you find that even a simple <code>ls</code> appears to hang after printing a message such as this:</p>

<p><code>229 Entering Extended Passive Mode (|||58551|)</code></p>
<p>then you will need to disable extended passive mode with <code>epsv4 off</code>. See the above section The .netrc File for an example of how to make this automatic.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-getservbyname/">getservbyname</a>(3), <a href="/docs/linux/man/5-editrc/">editrc</a>(5), <a href="/docs/linux/man/5-services/">services</a>(5), ftpd(8)</p> <h2>STANDARDS</h2>
<p><code>tnftp</code> attempts to be compliant with:</p> <dl> 
<dt><code>RFC 959</code></dt> 
<dd><i>File Transfer Protocol</i></dd> 
<dt><code>RFC 1123</code></dt> 
<dd><i>Requirements for Internet Hosts - Application and Support</i></dd> 
<dt><code>RFC 1635</code></dt> 
<dd><i>How to Use Anonymous FTP</i></dd> 
<dt><code>RFC 2389</code></dt> 
<dd><i>Feature negotiation mechanism for the File Transfer Protocol</i></dd> 
<dt><code>RFC 2428</code></dt> 
<dd><i>FTP Extensions for IPv6 and NATs</i></dd> 
<dt><code>RFC 2616</code></dt> 
<dd><i>Hypertext Transfer Protocol -- HTTP/1.1</i></dd> 
<dt><code>RFC 2822</code></dt> 
<dd><i>Internet Message Format</i></dd> 
<dt><code>RFC 3659</code></dt> 
<dd><i>Extensions to FTP</i></dd> 
<dt><code>RFC 3986</code></dt> 
<dd><i>Uniform Resource Identifier (URI)</i></dd>
</dl> <h2>HISTORY</h2>
<p>The <code>tnftp</code> command appeared in 4.2BSD.</p>
<p>Various features such as command line editing, context sensitive command and file completion, dynamic progress bar, automatic fetching of files and URLs, modification time preservation, transfer rate throttling, configurable command line prompt, and other enhancements over the standard BSD <code>tnftp</code> were implemented in NetBSD 1.3 and later releases by Luke Mewburn ⟨lukem@NetBSD.org⟩.</p>
<p>IPv6 support was added by the WIDE/KAME project (but may not be present in all non-NetBSD versions of this program, depending if the operating system supports IPv6 in a similar manner to KAME).</p> <h2>BUGS</h2>
<p>Correct execution of many commands depends upon proper behavior by the remote server.</p>
<p>An error in the treatment of carriage returns in the 4.2BSD <code>type</code> <code>ascii</code> transfer code has been corrected. This correction may result in incorrect transfers of binary files to and from 4.2BSD servers using <code>type</code> <code>ascii</code>. Avoid this problem by using <code>type</code> <code>binary</code>.</p>
<p><code>tnftp</code> assumes that all IPv4 mapped addresses (IPv6 addresses with a form like <code>::ffff:10.1.1.1</code>) indicate IPv4 destinations which can be handled by <code>AF_INET</code> sockets. However, in certain IPv6 network configurations, this assumption is not true. In such an environment, IPv4 mapped addresses must be passed to <code>AF_INET6</code> sockets directly. For example, if your site uses a SIIT translator for IPv6-to-IPv4 translation, <code>tnftp</code> is unable to support your configuration.</p>
