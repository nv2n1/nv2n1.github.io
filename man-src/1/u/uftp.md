---
title: "uftp(1)"
name: "uftp"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftp/"
description: "uftp – Encrypted UDP based ftp with multicast - server"
---

<p>uftp – Encrypted UDP based ftp with multicast - server</p> <h2>SYNOPSIS</h2>
<pre><code>uftp [ -R txrate ] [ -L logfile ] [ -B udp_buf_size ]
[ -g max_log_size ] [ -n max_log_count ]
[ -Y keytype ] [ -h hashtype ]
[ -k key_file ] [ -K key_length | curve ] [ -l ] [ -T ]
[ -b block_size ] [ -t ttl ] [ -Q dscp ] [ -z | -Z ]
[ -I interface ] [ -p port ] [ -u source_port ]
[ -j proxylist_file ] [ -q ] [ -f ] [ -y ] [ -U UID ]
[ -a max_passes ] [ -x log_level ] [ -W txweight ]
[ -H host[,host...] | -H @hostlist_file
| -F restart_file ] [ -X exclude_file ]
[ -M pub_multicast_addr ] [ -P priv_multicast_addr ]
[ -N max_nak_pct ] [ -C cc_type ] [ -o ][ -D dest_name ]
[ -E base_dir[,base_dir... ] ] [ -S status_file ]
[ -r init_grtt[:min_grtt:max_grtt] ] [ -s robust ]
{ -i list_file | file [ file... ] }</code></pre><h2>DESCRIPTION</h2>
<p><b>uftp</b> is the server process of the UFTP suite. It sends one or more files to one or more receivers via multicast with optional encryption.</p>
 <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-R</b><i> txrate</i></dt> 
<dd>The transmission speed in Kbps. Specifying <b>-1</b> for this value results in data being sent as fast as the network interface will allow. Using a value of <b>-1</b> is recommended only if the network path between the server and all clients is as fast as the server's local interface, and works best in a gigabit environment. Default is 1000 Kbps. Ignored if <b>-C</b> is given any value other than &quot;none&quot;.</dd> 
<dt><b>-L</b><i> logfile</i></dt> 
<dd>Specifies the log file. Default is to write to stderr.</dd> 
<dt><b>-B</b><i> buf_size</i></dt> 
<dd>The size in bytes of the UDP send buffer and receive buffer to use. Valid values are 65536-104857600 (64KB-100MB). Defaults to <b>262144</b>.</dd> 
<dt><b>-g</b><i> max_log_size</i></dt> 
<dd>Specifies the maximum log file size in MB. Once the log file reaches this size, the file is renamed with a <i>.1</i> extension and a new log file is opened. For example, if the log file is <i>/tmp/uftp.log</i>, it will be renamed <i>/tmp/uftp.log.1</i> and a new <i>/tmp/uftp.log</i> will be created. Ignored if <b>-L</b> is not specified. Valid values are 1-1024. Default is no log rolling.</dd> 
<dt><b>-n</b><i> max_log_count</i></dt> 
<dd>Specifies the maximum number of archive log files to keep when log rolling is active. When the log file rolls, archive logs are renamed with an incrementing numerical extension until the max is reached. Archive log files beyond the maximum are deleted. Ignored if <b>-L</b> and <b>-g</b> are not specified. Valid values are 1-1000. Default is <b>5</b>.</dd> 
<dt><b>-Y</b><i> keytype</i></dt> 
<dd>The symmetric encryption algorithm to use. Valid values are &quot;<b>aes128-gcm</b>&quot;, &quot;<b>aes256-gcm</b>&quot;, &quot;<b>aes128-ccm</b>&quot;, &quot;<b>aes256-ccm</b>&quot;, or &quot;<b>none</b>&quot; to not set up encryption at all. Default is &quot;<b>aes256-gcm</b>&quot;.</dd> 
<dt><b>-h</b><i> hashtype</i></dt> 
<dd>The hashing algorithm to use for key derivation. Valid values are &quot;<b>sha256</b>&quot; for SHA-256, &quot;<b>sha384</b>&quot; for SHA-384, and &quot;<b>sha512</b>&quot; for SHA-512. Defaults to &quot;<b>sha256</b>&quot;. Ignored if <b>-Y</b> is &quot;<b>none</b>&quot;.</dd> 
<dt><b>-e</b><i> curve</i></dt> 
<dd>Specifies the EC curve used to generate an ECDH key for key exchange. Defaults to <b>secp256r1</b> (see <b>-k</b> and <b>-K</b> for the list of available EC curves). Ignored if <b>-Y</b> is &quot;<b>none</b>&quot;.</dd> 
<dt><b>-c</b></dt> 
<dd>If specified, forces clients to authenticate by sending their RSA / ECDSA public key in a CLIENT_KEY message. Client key fingerprints and proxy key fingerprints specified by <b>-H</b> and <b>-j</b> respectively will NOT be checked unless <b>-c</b> is specified. Ignored if <b>-Y</b> is &quot;<b>none</b>&quot;.</dd> 
<dt><b>-m</b><i> max_nak_count</i></dt> 
<dd>Specifies the number of times a client reports naks beyond the maximum percentage before getting dropped. Valid values are 1-10. Default is <b>1</b>.</dd> 
<dt><b>-k</b><i> key_file</i></dt> 
 
<dt><b>-K</b> {<b>rsa:</b><i>key_len</i> | <b>ec:</b><i>curve</i>}</dt> 
<dd>These two options are used to read and/or write the server's RSA/ECDSA private key. Both are ignored if <b>-Y</b> is &quot;<b>none</b>&quot;. <p>The <b>-K</b> option creates an RSA or ECDSA private key. New keys are specified as either <b>rsa:</b><i>key_length</i>, which creates an RSA private key <i>key_length</i> bits wide, or as <b>ec:</b><i>curve</i>, which creates an EC key using the curve &quot;<i>curve</i>&quot;.</p> <p>The supported EC curves are secp256r1 (prime256v1), secp384r1, and secp521r1.</p> <p>If neither <b>-k</b> nor <b>-K</b> are specified, an EC private key using curve secp256r1 is generated and not persisted.</p> <p>If <b>-k</b> is specified but not <b>-K</b>, the RSA or ECDSA private key is read from key_file.</p> <p>If <b>-k</b> is not specified but <b>-K</b> is, an RSA or ECDSA private key is generated but not persisted.</p> <p>If both <b>-k</b> and <b>-K</b> are specified, an RSA or ECDSA private key is generated and stored in key_file.</p> <p>The definition of <i>key_file</i> is dependent on the crypto library UFTP is compiled to use.</p> <p>On Windows systems, UFTP uses CNG (Cryptography API: Next Generation). Under CNG, all RSA and EC private keys must be stored in a key container (technically only keys used to sign data, but for UFTP's purposes this is the case). Key containers are internal to Windows, and each user (and the system) has its own set of key containers. In this case, key_file is actually the name of the key container.</p> <p>All other systems use OpenSSL for the crypto library (although under Windows UFTP can be also be built to use it). In this case, key_file specifies a file name where the RSA private key is stored unencrypted in PEM format (the OS is expected to protect this file). When both <b>-k</b> and <b>-K</b> are specified, the file is only written to if it does not currently exist. If the file does exist, an error message will be returned and the server will exit. When <b>-k</b> is not specified, the generated key is not persisted. These PEM files may also be manipulated via the <b>openssl</b>(1) command line tool.</p> <p>Keys can also be generated and viewed via the <b>uftp_keymgt</b>(1) utility.</p> </dd> 
<dt><b>-l</b></dt> 
<dd>Follow symbolic links. By default, if the server encounters a symbolic link, it will send the link itself instead of the file it points to. Specifying this flag causes the server to send the file the link points to.</dd> 
<dt><b>-T</b></dt> 
<dd>Print the timestamp on each line of output. If <b>-L</b> is specified, this option is implied.</dd> 
<dt><b>-b</b><i> block_size</i></dt> 
<dd>Specifies the size of a data block. This value should be around 100-200 bytes less that the path MTU to provide ample room for all headers and extensions, up to and including the IP and UDP headers. Prior to version 4.0, this option specified the MTU and calculated the block size based on that. Default is <b>1300</b>.</dd> 
<dt><b>-t</b><i> ttl</i></dt> 
<dd>Specifies the time-to-live for multicast packets. Default is <b>1</b>.</dd> 
<dt><b>-Q</b><i> dscp</i></dt> 
<dd>Specifies the Differentiated Services Code Point (DSCP), formerly Type of Service (TOS), in the IP header for all outgoing packets. Valid values are 0-63 and may be specified in either decimal or hexadecimal. Default is <b>0</b>. <p>Not currently supported on Windows.</p> </dd> 
<dt><b>-z</b></dt> 
<dd>Enables sync mode. Clients will check if an incoming file exists. If so, the client will decline the incoming file if it either older than the existing file or the same age and the same size as the existing file. <p>As of version 4.1, parsable output that was previously generated by this option is now enabled separately via the <b>-S</b> option.</p> </dd> 
<dt><b>-Z</b></dt> 
<dd>Sync preview mode. Works like sync mode, except no files are actually transmitted, and the RESULT and STATS lines reflect the status of each file had they actually been sent. The &quot;time&quot; and &quot;speed&quot; datapoints are approximated based on the transmission speed.</dd> 
<dt><b>-I</b><i> interface</i></dt> 
<dd>The interface to send the data from. Can be specified either by interface name, by hostname, or by IP. If not specified, the default system interface is used.</dd> 
<dt><b>-p</b><i> port</i></dt> 
<dd>The UDP port number to send to. Default is <b>1044</b>.</dd> 
<dt><b>-u</b><i> source_port</i></dt> 
<dd>The UDP port number to send from. Default is <b>0</b>, which uses a random port number.</dd> 
<dt><b>-j</b><i> proxylist_file</i></dt> 
<dd>A file containing a list of proxies the server is expecting to hear from. The file should contain the ID of a proxy optionally followed by the proxy's public key fingerprint, with one on each line. If a key fingerprint is given, the key specified by the proxy must match the fingerprint. This option should not be used without <b>-H</b>. If <b>-H</b> is specified, <b>-j</b> must also be specified if proxies are expected to respond, otherwise the server will reject the proxies.  <pre>Example contents:
0x00001111|66:1E:C9:1D:FC:99:DB:60:B0:1A:F0:8F:CA:F4:28:27:A6:BE:94:BC
0x00002222</pre> </dd> 
<dt><b>-q</b></dt> 
<dd>Quit-on-error flag. Normally, the server will continue with a session as long as at least one client is still active. With this flag, the server will quit if any client aborts, drops out, or never responds. Most useful in conjunction with clients using the temp directory option (<b>-T</b>) so that clients that successfully receive at least one file before being told to abort don't have files from an aborted session in the destination directory.</dd> 
<dt><b>-f</b></dt> 
<dd>Restartable flag. If specified, and at least one client fails to receive all files, the server will write a restart file named &quot;<i>_group_{groupID}_restart</i>&quot; in the current directory to save the current state, which includes the group ID, list of files, and list of failed clients. This file can then be passed to <b>-F</b> to restart the failed transfer.</dd> 
<dt><b>-y</b></dt> 
<dd>For Windows systems using CNG, private keys are normally stored in the key container of the running user. Specifying this option stores keys in the system key container. On non-Windows systems, this option has no effect.</dd> 
<dt><b>-U</b><i> UID</i></dt> 
<dd>The unique ID for this server, specified as an 8 digit hexadecimal number (0xnnnnnnnn). The default value is based on the IP address of the outgoing multicast address as specified by <b>-I</b>. If this address is IPv4, the UID is the address. If it is IPv6, the UID is the last 4 bytes of the address.</dd> 
<dt><b>-a</b><i> max_passes</i></dt> 
<dd>The maximum number of passes that are made through the file for transmission before any clients that have not yet fully received the current file are aborted. Valid values are 0-65535. Default is <b>65535</b>.</dd> 
<dt><b>-x</b><i> log_level</i></dt> 
<dd>Specifies current logging level. Valid values are 0-5, with 0 being the least verbose and 5 being the most verbose. Default is <b>2</b>, which is consistent with logging prior to version 3.5.</dd> 
<dt><b>-W</b><i> txweight</i></dt> 
<dd>Sets the maximum file transfer time, expressed as a percentage of the optimal time. Valid values are 110-10000. Ignored if congestion control is enabled. Default is no maximum time.</dd> 
<dt><b>-H</b> { <i>host</i>[,<i>host</i>...] | <b>@</b><i>hostlist_file</i> }</dt> 
<dd>Specifies the clients for closed group membership. Can be specified as either a comma separated list of client IDs, or can be read from hostlist_file. This file is in the same format as proxylist_file. Note that key fingerprints cannot be specified using the comma separated syntax. Clients that are behind a proxy do not need key fingerprints specified, since the proxy's key fingerprint will be checked instead. If unspecified, open group membership is used, and any client may register.</dd> 
<dt><b>-F</b><i> restart_file</i></dt> 
<dd>Specifies the name of a restart file to use to resume a failed transfer. If specified, <b>-H</b> may not be specified and all files listed to send will be ignored, since the restart file contains both of these. All other command line options specified on the first attempt are not automatically applied, so you can alter then for the next attempt if need be.</dd> 
<dt><b>-X</b><i> exclude_file</i></dt> 
<dd>A file containing the names of files/paths to be excluded from the session, one per line. For example, if you send a directory called <i>d1</i> containing subdirectories <i>d2</i>, <i>d3</i>, and <i>d4</i>, and you don't want to send the contents of <i>d4</i>, the exclude_file should contain a line reading &quot;<i>d1/d4</i>&quot;.</dd> 
<dt><b>-M</b><i> pub_multicast_addr</i></dt> 
<dd>The public address to announce on. May be either a multicast address or a unicast address, and either IPv4 or IPv6. If a unicast address is specified, the <b>-P</b> option is ignored and all data moves over the specified unicast address. If a multicast IPv6 address is specified, <b>-P</b> must also be specified. Default is <b>230.4.4.1</b>.</dd> 
<dt><b>-P</b><i> priv_multicast_addr</i></dt> 
<dd>The private multicast address that the data is transferred to. One or more parts of the IP address (other that the first) may be replaced with the letter 'x', resulting in a random number being chosen for that part, either 0-255 for IPv4 or 0-0xFFFF for IPv6. Default value is <b>230.5.5.x</b>. If clients are using source specific multicast (SSM), this and <b>-M</b> must specify valid SSM addresses, which fall in the range <i>232.0.0.0/8</i> for IPv4 and <i>ff3x::/32</i> for IPv6 (here x specifies the multicast scope). The values for <b>-M</b> and <b>-P</b> must both be the same IP version.</dd> 
<dt><b>-N</b><i> max_nak_pct</i></dt> 
<dd>Specifies the maximum percentage of NAKs that a client can report for a particular section. This option works with the <b>-m</b> option, which specifies the number of times a client may exceed this limit before getting dropped. This allows the server to keep a very slow client from stalling the session for others. Valid values are 0-100. Default is <b>100</b>.</dd> 
<dt><b>-C</b><i> cc_type</i></dt> 
<dd>Specifies the congestion control mode to use. Currently supported values are &quot;<b>none</b>&quot; and &quot;<b>tfmcc</b>&quot;. Specifying &quot;<b>none</b>&quot; means data will be sent at a fixed rate as specified by the <b>-R</b> option. Specifying &quot;<b>tfmcc</b>&quot; will use the TCP Friendly Multicast Congestion Control scheme as specified in RFC 4654. Normally TFMCC will limit the rate based strictly on loss, however a minimum, maximum, and initial rate in Kbps may each be optionally specified for TFMCC mode as &quot;tfmcc:min=min_rate:init=init_rate:max=max_rate&quot;, and any or all of these may be applied and in any order. Default value is &quot;<b>none</b>&quot;. <p>TFMCC will make use of the Explicit Congestion Notification (ECN) bits in the IP header on systems that support it natively. Known supported systems are Linux, FreeBSD, Windows XP (sender only), Windows Vista and later (receiver only), and Solaris (sender only).</p> </dd> 
<dt><b>-o</b></dt> 
 
<dt><b>-D</b><i> dest_name</i></dt> 
<dd>These options specify the name given to the sent file(s) on the client side. If only one file/directory is specified to send and <b>-o</b> is not specified, the name specified by <b>-D</b> is given to that file/directory, and the effects of <b>-E</b> are ignored. If more than one file/directory is specified to send, or if <b>-o</b> is specified, they are placed in a subdirectory with the name specified by <b>-D</b>. <p>This option may also specify an absolute path name. If so, clients must be either all Windows or all UNIX-like, since they have differing filesystem structures, otherwise the behavior is undefined. The server, however, need not be the same OS as the clients. When specifying an absolute path name, the path must be contained in one of a client's destination directories, otherwise the client will reject the file. When sending to Windows clients, an absolute path may be either local (<i>drive:\path\to\file</i>) or remote (<i>\\host\share\path\to\file</i>).</p> </dd> 
<dt><b>-E</b> <i>base_dir</i>[<b>,</b><i>base_dir</i>...]</dt> 
<dd>Specifies one or more &quot;base&quot; directories for files. Normally, for any file/directory specified, any leading path elements are stripped from the name before sending. If the specified file/directory name matches one of the base directories, only the path elements of the base directory are stripped, and the remainder is sent as the file name. Any specified file/directory that does not match a base directory is skipped. <p>For example, without <b>-E</b>, if you pass <i>/path/to/file</i> to send, the transmitted filename is file. If you pass in <b>-E</b> <i>/path</i>, the transmitted file name is <i>to/file</i>.</p> </dd> 
<dt><b>-S</b><i> status_file</i></dt> 
<dd>Prints easily parsable status information to a file. This information was previously only available in sync mode (<b>-z</b>) and was mixed with the normal logging output. Setting this option to <b>@LOG</b> results in status info being mixed with normal logging output. <p>The following is printed for each client after all have registered:</p>  <pre>CONNECT;status;target</pre> <p>Where &quot;status&quot; is either &quot;success&quot; or &quot;failed&quot;, and &quot;target&quot; is the name of the client.</p> <p>The following is printed after each file:</p>  <pre>RESULT;target;filename;size;status;speed</pre> <p>Where &quot;target&quot; is the name of the client, &quot;filename&quot; is the name of the current file, &quot;size&quot; is the size of the file in kilobytes (i.e. 1234KB), &quot;speed&quot; is the transmission speed for that file in KB/s, and status is:</p> <p>copy: The file was sent.</p> <p>overwrite: The file was sent, and overwrote an existing file. Only generated in sync mode.</p> <p>skipped: The file was declined by the client because it is older that the existing file. Only generated in sync mode.</p> <p>rejected: The file was rejected, because the file was sent with an absolute pathname and either the client is using a temp directory or the filename doesn't match one of the client's destination directories.</p> <p>The following is printed at the end of the session:</p>  <pre>STATS;target;num_copy;num_overwrite;num_skip;total_size;time;speed</pre> <p>Where &quot;target&quot; is the name of the client, &quot;num_copy&quot; is the number of files sent with &quot;copy&quot; status, &quot;num_overwrite&quot; is the number of files sent with &quot;overwrite&quot; status, &quot;num_skip&quot; is the number of files sent with &quot;skipped&quot; status, &quot;total_size&quot; is the total size of all files sent in kilobytes, &quot;time&quot; is the total transmission time for all files, and &quot;speed&quot; is the overall transmission speed for all files.</p> <p>Also, the following line is printed verbatim prior to the STATS lines for ease of reading:</p>  <pre>HSTATS;target;copy;overwrite;skip;totalKB;time;speedKB/s</pre>  </dd> 
<dt><b>-r</b> <i>init_grtt</i>[<b>:</b><i>min_grtt</i><b>:</b><i>max_grtt</i>]</dt> 
<dd>Specifies the initial value, and optionally the min and max values, of the Group Round Trip Time (GRTT) used in timing calculations. The GRTT changes dynamically based on the network conditions. This option is useful if the initial connection period is too short or long, if receivers are getting bogged down and cannot respond to the server quick enough before timing out, or if receivers are getting flagged with too high of an RTT and take too long to recover to a reasonable value. Valid values are 0.001 to 1000. Defaults are <b>0.5</b> for init_grtt, <b>0.01</b> for min_grtt, and <b>15.0</b> for max_grtt.</dd> 
<dt><b>-s</b><i> robust</i></dt> 
<dd>Specifies the robustness factor for message retransmission. The server will resend particular messages up to robust times while waiting for client responses. Valid values are 10-50. Default is <b>20</b>.</dd> 
<dt><b>-i</b><i> list_file</i></dt> 
<dd>Name of a file containing a list of files to send, one per line. Empty lines are ignored. Passing in '-' for list_file reads files from stdin. Other files specified on the command line are ignored if -i is given.</dd> 
<dt><i>file</i> [<i>file</i>...]</dt> 
<dd>The file(s) or directory(ies) to send. Any special files (block/character devices, pipes, sockets, etc.) are skipped. By default, any symbolic links are sent as links (see <b>-l</b>). Any Windows client will silently refuse to create them. If <b>-F</b> or <b>-i</b> is specified, any files listed will be ignored. <p>There are also special metafile names that can send commands to the clients. The <b>@DELETE:</b>{filename} metafile instructs the client to delete the given filename. nhe usual rules regarding which of the client's destination directories to use also applies here. The <b>@FREESPACE</b> metafile will cause the client to report back the amount of free disk space in the primary destination directory.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Starting with the default options:</p>

<p>uftp the_file</p>
<p>The server sends the_file with no encryption at 1000 Kbps, sending announcements over 230.4.4.1 and later messages over 230.5.5.x (x is randomly selected). Any client that responds to the announcement will be accepted. The payload portion of the packets will be 1300 bytes.</p>
<p>To send at 50 Mbps:</p>

<p>uftp -R 50000 the_file</p>
<p>Or to allow the transmission rate to be determined dynamically:</p>

<p>uftp -C tfmcc the_file</p>
<p>To send multiple files:</p>

<p>uftp file_1 file_2 file_3</p>
<p>or:</p>

<p>uftp dir_1 dir_2 file_3</p>
<p>To send multiple files that all land in a certain subdirectory on each client:</p>

<p>uftp -D dest_dir file_1 file_2</p>
<p>To send announcements over multicast address 224.1.2.3 and later messages over 224.4.5.6:</p>

<p>uftp -M 224.1.2.3 -P 224.4.5.6 file</p>
<p>Or for IPv6:</p>

<p>uftp -M ff02::1:2:3 -P ff02::4:5:6 file</p>
<p>Or in unicast mode:</p>

<p>uftp -M host_or_ip file</p>
<p>Where host_or_ip is the hostname or unicast IP address of the host to send to.</p>
<p>To send only to certain hosts:</p>

<p>uftp -H client_id_1,client_id_2,client_id_3 file_to_send</p>
<p>or:</p>

<p>uftp -H @file_containing_list_of_clients file_to_send</p>
<p>If you want to use jumbo ethernet frames of 9000 bytes (leaving 200 bytes of space for headers):</p>

<p>uftp -b 8800 file_to_send</p>
<p>To send <i>/path/to/file1</i> and <i>/path/to/file2</i>, and have them appear on clients as <i>/remote/dir/to/file1</i> and <i>/remote/dir/to/file2</i>:</p>

<p>uftp -E /path -D /remote/dir /path/to/file1 /path/to/file2</p>
<p>To send a file encrypted with AES-256-CBC and SHA-1 hashing, using an autogenerated 512-bit RSA key to negotiate the session:</p>

<p>uftp -Y aes256-cbc -h sha1 file_to_send</p>
<p>To do the above with a previously generated RSA key stored in key_file_or_container (under Windows, the name of an internal key container, otherwise the name of a file containing the key in PEM format):</p>

<p>uftp -Y aes256-cbc -h sha1 -k key_file_or_container file_to_send</p> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt>0</dt> 
<dd>The file transfer session finished with at least one client receiving at least one file.</dd> 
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
<dd>The server was interrupted by the user.</dd> 
<dt>7</dt> 
<dd>No client responded to the ANNOUNCE message.</dd> 
<dt>8</dt> 
<dd>No client responded to a FILEINFO message.</dd> 
<dt>9</dt> 
<dd>All client either dropped out of the session or aborted. Also returned if one client drops out or aborts when <b>-q</b> is specified.</dd> 
<dt>10</dt> 
<dd>The session completed, but none of the specified files were received by any client.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uftpd</b>(1), <b>uftpproxyd</b>(1), <b>uftp_keymgt</b>(1).</p> <h2>NOTES</h2>
<p>The latest version of UFTP can be found at http://uftp-multicast.sourceforge.net. UFTP is covered by the GNU General Public License. Commercial licenses and support are available from Dennis Bush (bush@tcnj.edu).</p>
