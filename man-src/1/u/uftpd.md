---
title: "uftpd(1)"
name: "uftpd"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftpd/"
description: "uftpd – Encrypted UDP based ftp with multicast - client daemon"
---

<p>uftpd – Encrypted UDP based ftp with multicast - client daemon</p> <h2>SYNOPSIS</h2>
<pre><code>uftpd [ -d ] [ -p port ] [ -B buf_size ]
[ -E ] [ -Q dscp ] [ -U UID ] [ -x log_level ] [ -t ]
[ -T temp_dir ] [ -D dest_dir[,dest_dir... ]]
[ -A backup_dir[,backup_dir... ]] [ -L logfile ]
[ -F status_file ] [ -q ] [ -P pidfile ] [ -o ]
[ -S serverlist_file ] [ -R proxylist_file ]
[ -r v4proxy[/fp] ] [ -c cache_size ]
[ -k keyfile ] [ -K rsa:key_len | ec:curve ]
[ -m ] [ -N priority ] [ -i ] [ -s postreceive_script ]
[ -g max_log_size ] [ -n max_log_count ]
[ -H hb_server[:port][,hb_server[:port]...] ]
[ -h hb_interval ] [ -I interface[,interface...] ]
[ -M pub_mcast_addr[,pub_mcast_addr...] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>uftpd</b> is the client daemon of the UFTP suite. It listens on one or more multicast addresses to receive files from servers.</p>
<p>This version of the client supports servers and proxies running UFTP 4.x and 5.x.</p>
 <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Enable debug mode. The process will run in the foreground and all output will go to stderr. If specified, the <b>-L</b> option is ignored.</dd> 
<dt><b>-p</b><i> port</i></dt> 
<dd>The UDP port number to listen on. Default is <b>1044</b>.</dd> 
<dt><b>-U</b><i> UID</i></dt> 
<dd>The unique ID for this client, specified as an 8 digit hexadecimal number (0xnnnnnnnn). The default value is based on the IP address of the first listed multicast capable interface on the system. If this address is IPv4, the UID is the address. If it is IPv6, the UID is the last 4 bytes of the address.</dd> 
<dt><b>-B</b><i> buf_size</i></dt> 
<dd>The size in bytes of the UDP receive buffer to use. Valid values are 65536-104857600 (64KB-100MB). Defaults to <b>262144</b>.</dd> 
<dt><b>-E</b></dt> 
<dd>Only allow incoming sessions if encryption is enabled. Default is to allow both encrypted and unencrypted sessions.</dd> 
<dt><b>-Q</b><i> dscp</i></dt> 
<dd>Specifies the Differentiated Services Code Point (DSCP), formerly Type of Service (TOS), in the IP header for all outgoing packets. Valid values are 0-63 and may be specified in either decimal or hexadecimal. Default is <b>0</b>. <p>Not currently supported on Windows.</p> </dd> 
<dt><b>-x</b><i> log_level</i></dt> 
<dd>Specifies current logging level. Valid values are 0-5, with <b>0</b> being the least verbose and <b>5</b> being the most verbose. Default is <b>2</b>, which is consistent with logging prior to version 3.5.</dd> 
<dt><b>-t</b></dt> 
<dd>Receive each file into a temp file in the same directory as the destination file. The temp file will have an extension of <i>.~uftp-{group-id}-{file-id}</i>, where {group-id} and {file-id} are the group ID of the current session and file ID of the current file. If <b>-A</b> is also specified, the existing destination file is not moved to backup directory until after the file is fully received.</dd> 
<dt><b>-T</b><i> temp_dir</i></dt> 
<dd>Temp directory in which files are received, then moved to dest_dir when the session is complete. If omitted, files are received directly into dest_dir. Must reside on the same filesystem as the destination directory. <p>The <b>-T</b> option MUST be specified to allow the client to save the state of failed file transfers that can be resumed later.</p> <p>Not compatible <b>-A</b> or <b>-t</b>. Not compatible with <b>-D</b> when multiple destination directories are specified. Also, if this option is specified, no incoming files with an absolute path will be accepted, and sync mode will not work properly since there is no existing file to check.</p> <p>IMPORTANT: When full directories are received, the entire directory is moved at once to the destination directory, removing any existing file/directory. This means that if an existing directory in dest_dir is the same name as a directory received into temp_dir, all files under the existing directory are deleted. The <b>-i</b> option prevents this by moving all files individually.</p> </dd> 
<dt><b>-D</b> <i>dest_dir</i>[<b>,</b><i>dest_dir</i>...]</dt> 
<dd>Destination directories for all received files. When an incoming file specifies an absolute path, it must match one of the destination directories, otherwise the file will be rejected. Incoming files that don't specify an absolute path will be received into the first destination directory in the list. Default is <i>/tmp</i> for UNIX-like systems, <i>C:\temp</i> for Windows.</dd> 
<dt><b>-A</b> <i>backup_dir</i>[<b>,</b><i>backup_dir</i>...]</dt> 
<dd>Specifies backup directories. Each backup directory corresponds to a destination directory, so the number of each MUST be the same. Existing files that would be overwritten by incoming files are moved to the corresponding backup directory for the selected destination directory, first under timestamped directories, then under the full path of the existing file. <p>For example, if <i>/full/path/to/file</i> would be overwritten, it is moved to <i>{backup_dir}/YYYYMMDD/HHMMSS/full/path/to/file</i>. Under Windows, drive letters for local files are not part of the name, but host/share names for network files are. So <i>C:\path\to\file</i> would be backed up to <i>{backup_dir}\YYYYMMDD\HHMMSS\path\to\file</i>, and <i>\\host\share\path\to\file</i> would be backed up to <i>{backup_dir}\YYYYMMDD\HHMMSS\host\share\path\to\file</i>.</p> <p>Not compatible with <b>-T</b>.</p> </dd> 
<dt><b>-L</b><i> logfile</i></dt> 
<dd>Specifies the log file. Default is <i>/tmp/uftpd.log</i> for UNIX-like systems systems, <i>C:\uftpd_log.txt</i> for Windows.</dd> 
<dt><b>-F</b><i> status_file</i></dt> 
<dd>Prints easily parsable status information to a file. Setting this option to @LOG results in status info being mixed with normal logging output. <p>The following is printed when the client registers with a server:</p>  <pre>CONNECT;timestamp;server_id;session_id;server_ip;server_name</pre> <p>Where &quot;timestamp&quot; is the time in yyyy/mm/dd-hh:mm:ss format, &quot;server_id&quot; is the ID of the server, &quot;session_id&quot; is the ID of the session with the server, &quot;server_ip&quot; is the IP address that the server message came from, and &quot;server_name&quot; is the name associated with server_ip.</p> <p>The following is printed after each file:</p>  <pre>RESULT;timestamp;server_id;session_id;filename;size;status</pre> <p>Where &quot;timestamp&quot; is the time in yyyy/mm/dd-hh:mm:ss format, &quot;server_id&quot; is the ID of the server, &quot;session_id&quot; is the ID of the session with the server, &quot;filename&quot; is the name of the current file, &quot;size&quot; is the size of the file in kilobytes (i.e. 1234KB), and status is:</p> <p>copy: The file was received.</p> <p>overwrite: The file was received, and overwrote an existing file. Only generated in sync mode.</p> <p>skipped: The file was declined because it is older that the existing file. Only generated in sync mode.</p> <p>rejected: The file was rejected, because the file was sent with an absolute pathname and either the client is using a temp directory or the filename doesn't match one of the client's destination directories.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>When the client receives an ANNOUNCE from the server, it normally print the hostname associated with the IP address where the ANNOUNCE came from. Specifying this option prevents a DNS lookup of the server IP, saving time.</dd> 
<dt><b>-P</b><i> pidfile</i></dt> 
<dd>The pidfile to write the daemon's pid to on startup. Default is no <i>pidfile</i>.  </dd> 
<dt><b>-o</b></dt> 
<dd>Enables source specific multicast (SSM) to join all multicast groups. Setting this option requires that the public multicast addresses specified by <b>-M</b> are valid SSM addresses, and requires the <b>-S</b> option to specify the IP addresses of server in order to join the relevant SSM group as well as the <b>-R</b> option if any servers communicate through a proxy. This also requires servers talking to this client to use a SSM address for the private multicast address, otherwise the message will be rejected. <p>Valid SSM addresses are in the <i>232.0.0.0/8</i> range for IPv4 and the <i>ff30::/96</i> range for IPv6.</p>  </dd> 
<dt><b>-S</b><i> serverlist_file</i></dt> 
<dd>A file containing a list of servers the client will allow to send files to it and the proxy the server communicates through, if any. The file should contain the ID of the server, the IP address the client expects the server's request to come from, the ID of the client or response proxy it goes through, and optionally the server's public key fingerprint, with one entry for a server on each line. If a proxy is not used by the server, a value of 0 must be specified. If a key fingerprint is given, the key specified by the server must match the fingerprint. <p>This option is required if the <b>-o</b> option is also specified, and is required if any server communicates through a proxy.</p>  <pre>Example contents:
0x11112222|192.168.1.101|0x22223333|66:1E:C9:1D:FC:99:DB:60:B0:1A:F0:8F:CA:F4:28:27:A6:BE:94:BC
0x11113333|fe80::213:72ff:fed6:69ca|0</pre> <p>If a particular server is running version 4.x, the file should list the IP and fingerprint of the client proxy instead of the server. In version 4.x mode, the proxy can authenticate the server.</p>  </dd> 
<dt><b>-R</b><i> proxylist_file</i></dt> 
<dd>A file containing a list of proxies the client will allow to send files to it. The file should contain the ID of the proxy, the IP address the client expects the proxy's request to come from, and optionally the proxy's public key fingerprint, with one entry for a server on each line. If a key fingerprint is given, the key specified by the proxy must match the fingerprint. <p>This option is required if the <b>-o</b> option is specified and any server uses a proxy. Not required otherwise unless proxies are to be authenticated.</p>  <pre>Example contents:
0x22223333|192.168.1.102|3E:5D:E7:2B:38:33:FE:1E:B6:DC:83:68:6C:04:D7:3E:03:90:F1:26
0x33334444|fe80::213:72ff:fed6:38f3|</pre>  </dd> 
<dt><b>-r</b> <i>v4proxy</i>[<b>/</b><i>fingerprint</i>]</dt> 
<dd>Specifies the name/IP of the response proxy that all responses from version 4.x servers are forwarded to. If fingerprint is given, it specifies the proxy's public key fingerprint. Upon startup, the client will query the proxy for its public key, retrying every 5 seconds until it gets a successful response. The client cannot accept an encrypted file transfer from a 4.x server until it gets the proxy's key.</dd> 
<dt><b>-c</b><i> cache_size</i></dt> 
<dd>Specifies the size in bytes of the cache used to hold received data packets before they are written to disk. Proper tuning of this value can greatly increase efficiency at speeds in the gigabit range. Valid values are 10240-20971520 (10KB-20MB). Default is <b>1048576</b> (1MB).</dd> 
<dt><b>-k</b> <i>keyfile</i></dt> 
 
<dt><b>-K</b> {<b>rsa:</b><i>key_len</i> | <b>ec:</b><i>curve</i>}</dt> 
<dd>These two options are used to read and/or write the client's RSA/ECDSA private key. <p>The <b>-K</b> option creates an RSA or ECDSA private key. New keys are specified as either <b>rsa:</b><i>key_length</i>, which creates an RSA private key <i>key_length</i> bits wide, or as <b>ec:</b><i>curve</i>, which creates an EC key using the curve &quot;<i>curve</i>&quot;.</p> <p>The supported EC curves are secp256r1 (prime256v1), secp384r1, and secp521r1.</p> <p>If only <b>-K</b> is specified, a key is created and not persisted.</p> <p>If only <b>-k</b> is specified, this option reads an RSA or ECDSA private key from the specified keyfile.</p> <p>If <b>-k</b> and <b>-K</b> are both specified, the key created by <b>-K</b> is written to the keyfile listed by <b>-k</b>.</p> <p>If neither <b>-k</b> nor <b>-K</b> are specified, an EC private key using curve secp256r1 is generated and not persisted.</p> <p>The definition of keyfile is dependent on the crypto library UFTP is compiled to use.</p> <p>On Windows systems, UFTP uses CNG (Cryptography API: Next Generation). Under CNG, all RSA and EC private keys must be stored in a key container (technically only keys used to sign data, but for UFTP's purposes this is the case). Key containers are internal to Windows, and each user (and the system) has its own set of key containers. In this case, key_file is actually the name of the key container.</p> <p>All other systems use OpenSSL for the crypto library (although under Windows UFTP can be also be built to use it). In this case, key_file specifies a file name where the RSA private key is stored unencrypted in PEM format (the OS is expected to protect this file). When both <b>-k</b> and <b>-K</b> are specified, the file is only written to if it does not currently exist. If the file does exist, an error message will be returned and the server will exit. When <b>-k</b> is not specified, the generated key is not persisted. These PEM files may also be manipulated via the <b>openssl</b>(1) command line tool.</p> <p>Keys can also be generated and viewed via the uftp <b>keymgt</b>(1) utility.</p> </dd> 
<dt><b>-m</b></dt> 
<dd>For Windows systems using CNG, private keys are normally stored in the key container of the running user. Specifying this option stores keys in the system key container. Useful when running as a service. On non-Windows systems, this option has no effect.</dd> 
<dt><b>-N</b><i> priority</i></dt> 
<dd>Sets the process priority. On Windows systems, valid values are from <b>-2</b> to <b>2</b>, with a default of <b>0</b>. These correspond to the following priorities:  <pre>-2 High
-1 Above Normal
 0 Normal
 1 Below Normal
 2 Low</pre> <p>On all other systems, this is the &quot;nice&quot; value. Valid values are from <b>-20</b> to <b>19</b>, where <b>-20</b> is the highest priority and <b>19</b> is the lowest priority. Default is <b>0</b>.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>When <b>-T</b> is specified, directories are normally moved from the temp directory to the destination directory at once, removing all existing files in the that subdirectory within the destination directory. This option causes directories to be traversed so that all received files are moved individually, preventing unwanted deletions. This also affects the operation of the <b>-s</b> option. If <b>-T</b> is not specified, this option has no effect.</dd> 
<dt><b>-s</b><i> postreceive_script</i></dt> 
<dd>The full path to an external command or script to be called when files are received. The command will be called as follows: <p>postreceive_script -I session_id file [ file... ]</p> <p>Where &quot;<i>session_id</i>&quot; is an 8 hexadecimal digit number identifying the current session, and &quot;<i>file</i>&quot; is the full pathname to one or more received files/directories in the destination directory specified by <b>-D</b>.</p> <p>The way this script is called depends on whether or not a temp directory is specified by <b>-T</b>, and if <b>-i</b> is specified. If a temp directory is not specified, or if both <b>-T</b> and <b>-i</b> are specified, the script gets called once for each file as soon as the file is received. If a temp directory is specified but <b>-i</b> is not, the script gets called once at the end of the session, and is passed all top level files/directories received. Here, &quot;top level files/directories&quot; refers to all entries in the temp directory for the session, but not subdirectories. So the script would be responsible for traversing any listed directories to find files contained within them.</p> </dd> 
<dt><b>-g</b><i> max_log_size</i></dt> 
<dd>Specifies the maximum log file size in MB. Once the log file reaches this size, the file is renamed with a <i>.1</i> extension and a new log file is opened. For example, if the log file is <i>/tmp/uftpd.log</i>, it will be renamed <i>/tmp/uftpd.log.1</i> and a new <i>/tmp/uftpd.log</i> will be created. Ignored if <b>-d</b> is specified. Valid values are 1-1024. Default is no log rolling.</dd> 
<dt><b>-n</b><i> max_log_count</i></dt> 
<dd>Specifies the maximum number of archive log files to keep when log rolling is active. When the log file rolls, archive logs are renamed with an incrementing numerical extension until the max is reached. Archive log files beyond the maximum are deleted. Ignored if <b>-g</b> is not specified. Valid values are 1-1000. Default is <b>5</b>.</dd> 
<dt><b>-H</b> <i>hb_server</i>[<b>:</b><i>port</i>][<b>,</b><i>hb_server</i>[<b>:</b><i>port</i>]...]]</dt> 
<dd>Lists one or more proxies to send heartbeat messages to. When sending a signed heartbeat message, the first key listed under <b>-k</b> is used to sign the message. If port is not specified for a given proxy, the default port of <b>1044</b> is assumed.</dd> 
<dt><b>-h</b><i> hb_interval</i></dt> 
<dd>The time in seconds between sending heartbeat messages. Ignored if <b>-H</b> is not specified.</dd> 
<dt><b>-I</b> <i>interface</i>[<b>,</b><i>interface</i>...]</dt> 
<dd>Lists one or more interfaces to listen to multicast traffic on. Interfaces can be specified either by interface name, by hostname, or by IP. When receiving a closed group membership request, the client will participate if any of these interfaces matches an IP in the announcement. When receiving an open group membership request, the first interface listed is the one the client will report back to the server. This may not necessarily be the interface that the ANNOUNCE was received on. The default is to listen on all active non-loopback interfaces. NOTE: Since Windows doesn't have named interfaces (not in the sense that UNIX-like systems do), only hostnames or IP addresses are accepted on Windows. If specifying by hostname or IP, may be a mixture of IPv4 and IPv6 addresses, except on systems that don't support dual mode sockets such as Windows XP.</dd> 
<dt><b>-M</b> <i>pub_mcast_addr</i>[<b>,</b><i>pub_mcast_addr</i>...]</dt> 
<dd>The list of public multicast addresses to listen on. May be a mixture of IPv4 and IPv6 addresses, except on systems that don't support dual mode sockets such as Windows XP. Default is <b>230.4.4.1</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Starting with the default options:</p>

<p>uftpd</p>
<p>The client runs as a daemon and listens for announcements on UDP port 1044 on multicast address 230.4.4.1 on all non-loopback network interfaces. Incoming files are received directly into <i>/tmp</i> (<i>C:\temp</i> on Windows). An EC key using curve secp256r1 is generated to handle encrypted sessions.</p>
<p>Suppose you want an external process to handle incoming files in <i>/tmp/dest</i>. Since you don't want to pick up incomplete files, you might want them to be received into <i>/tmp/receiving</i> then moved to <i>/tmp/dest</i> when done. Then call the client like this:</p>

<p>uftpd -D /tmp/dest -T /tmp/receiving</p>
<p>If the client expects to receive from different servers, one sending on 230.4.4.1 and one sending on ff02:4:4:2:</p>

<p>uftpd -M 230.4.4.1,ff02:4:4:2</p>
<p>If incoming packets aren't being read quickly enough, and you want to increase the UDP receive buffer size to 2 MB:</p>

<p>uftpd -B 2097152</p>
 <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt>0</dt> 
<dd>The client started successfully and is running in the background.</dd> 
<dt>1</dt> 
<dd>An invalid command line parameter was specified.</dd> 
<dt>2</dt> 
<dd>An error occurred while attempting to initialize network connections.</dd> 
<dt>3</dt> 
<dd>An error occurred while reading or generating cryptographic key data.</dd> 
<dt>4</dt> 
<dd>An error occurred while opening or rolling the log file.</dd> 
<dt>5</dt> 
<dd>A memory allocation error occurred.</dd> 
<dt>6</dt> 
<dd>The client was interrupted by the user.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uftp</b>(1), <b>uftpproxyd</b>(1), <b>uftp_keymgt</b>(1).</p> <h2>NOTES</h2>
<p>The latest version of UFTP can be found at http://uftp-multicast.sourceforge.net. UFTP is covered by the GNU General Public License. Commercial licenses and support are available from Dennis Bush (bush@tcnj.edu).</p>
