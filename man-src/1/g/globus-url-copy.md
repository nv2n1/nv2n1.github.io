---

title: "globus-url-copy(1)"
name: "globus-url-copy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-url-copy/"
description: "globus-url-copy – globus-url-copy"
---

<p>globus-url-copy – globus-url-copy</p> <h2>SYNOPSIS</h2>
<pre><code>globus-url-copy [options] SOURCE-URL DESTINATION-URL</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-url-copy</b> program is a command line tool for multi-protocol data movement. It supports gsiftp:// (GridFTP), ftp://, http://, https://, sshftp:// and file:/// protocol specifiers in the URL.</p> <h2>OPTIONS</h2>
<p><b>-help, -usage</b></p>
<p>Print help.</p>
<p><b>-versions</b></p>
<p>Print the versions of all modules that this program uses</p>
<p><b>-c, -continue-on-error</b></p>
<p>Do not die after any errors. By default, program will exit after most errors.</p>
<p><b>-a, -ascii</b></p>
<p>Convert the file to/from ASCII format to/from local file format</p>
<p><b>-b, -binary</b></p>
<p>Do not apply any conversion to the files. <b>default</b></p>
<p><b>-f FILENAME</b></p>
<p>Read a list of URL pairs from filename. Each line should contain sourceURL destURL. Enclose URLs with spaces in double quotes (&quot;). Blank lines and lines beginning with # will be ignored.</p>
<p><b>-cd, -create-dest</b></p>
<p>Create destination directory if needed.</p>
<p><b>-r</b></p>
<p>Copy files in subdirectories</p>
<p><b>-fast</b></p>
<p>Recommended when using GridFTP servers. Use MODE E for all data transfers, including reusing data channels between list and transfer operations.</p>
<p><b>-t SECONDS</b></p>
<p>Run the transfer for this number of seconds and then end. Useful for performance testing or forced restart loops.</p>
<p><b>-q, -quiet</b></p>
<p>Suppress all output for successful operation.</p>
<p><b>-v, -verbose</b></p>
<p>Display URLs being transferred</p>
<p><b>-vb, -verbose-perf</b></p>
<p>During the transfer, display the number of bytes transferred and the transfer rate per second. Show URLs being transferred</p>
<p><b>-dbg, -debugftp</b></p>
<p>Debug ftp connections. Prints control channel communication to stderr</p>
<p><b>-rst, -restart</b></p>
<p>Restart failed ftp operations.</p>
<p><b>-rst-retries RETRIES</b></p>
<p>The maximum number of times to retry the operation before giving up on the transfer. Use 0 for infinite. Default is 5.</p>
<p><b>-rst-interval SECONDS</b></p>
<p>The interval in seconds to wait after a failure before retrying the transfer. Use 0 for an exponential backoff. Default is 0.</p>
<p><b>-rst-timeout SECONDS</b></p>
<p>Maximum time after a failure to keep retrying. Use 0 for no timeout. Default is 0.</p>
<p><b>-stall-timeout SECONDS, -st SECONDS</b></p>
<p>How long before cancelling/restarting a transfer with no data movement. Set to 0 to disable. Default is 600 seconds.</p>
<p><b>-df FILENAME, -dumpfile FILENAME</b></p>
<p>Path to a file where untransferred URLs will be saved for later restarting. Resulting file is the same format as the -f input file. If file exists, it will be read and all other URL input will be ignored.</p>
<p><b>-do FILENAME, -dump-only FILENAME</b></p>
<p>Perform no write operations on the destination. Instead, all files that would be transferred are enumerated and dumped to the specified file. Resulting file is the same format as the -f input file. Note: if you intend to use this file as input for a future transfer, the -create-dest option will be required if any destination directories do not already exist.</p>
<p><b>-rp, -relative-paths</b></p>
<p>The path portion of ftp URLs will be interpreted as relative to the user’s starting directory on the server. By default, all paths are root-relative. When this flag is set, the path portion of the ftp URL must start with %2F if it designates a root-relative path.</p>
<p><b>-s SUBJECT, -subject SUBJECT</b></p>
<p>Use this subject to match with both the source and dest servers.</p>
<p><b>-ss SUBJECT, -source-subject SUBJECT</b></p>
<p>Use this subject to match with the source server</p>
<p><b>-ds SUBJECT, -dest-subject SUBJECT</b></p>
<p>Use this subject to match with the destination server.</p>
<p><b>-tcp-bs SIZE, -tcp-buffer-size SIZE</b></p>
<p>Specify the size (in bytes) of the buffer to be used by the underlying ftp data channels.</p>
<p><b>-bs block SIZE, -block-size block SIZE</b></p>
<p>Specify the size (in bytes) of the buffer to be used by the underlying transfer methods.</p>
<p><b>-p PARALLELISM, -parallel PARALLELISM</b></p>
<p>Specify the number of parallel data connections should be used.</p>
<p><b>-notpt, -no-third-party-transfers</b></p>
<p>Turn third-party transfers off (on by default).</p>
<p><b>-nodcau, -no-data-channel-authentication</b></p>
<p>Turn off data channel authentication for ftp transfers.</p>
<p><b>-dcsafe, -data-channel-safe</b></p>
<p>Set data channel protection mode to SAFE</p>
<p><b>-dcpriv, -data-channel-private</b></p>
<p>Set data channel protection mode to PRIVATE</p>

<p><br/>
<b>Warning</b></p><p>Despite having -dcpriv in its command line globus-url-copy will silently fall back to an unencryted data channel when connected to a server that does not support data channel encryption (e.g. dCache)!</p>
 <p><b>-off, -partial-offset</b></p>
<p>Offset for partial ftp file transfers, defaults to 0.</p>
<p><b>-len, -partial-length</b></p>
<p>Length for partial ftp file transfers, used only for the source url, defaults the full file.</p>
<p><b>-list URL</b></p>
<p>List the files located at URL.</p>
<p><b>-stripe</b></p>
<p>Enable striped transfers on supported servers.</p>
<p><b>-striped-block-size, -sbs</b></p>
<p>Set layout mode and block size for striped transfers. If not set, server defaults will be used. If set to 0, Partitioned mode will be used. If set to &gt; 0, Blocked mode will be used, with this as the block size.</p>
<p><b>-ipv6</b></p>
<p>Use ipv6 when available (EXPERIMENTAL)</p>
<p><b>-udt</b></p>
<p>Use UDT, a reliable udp based transport protocol, for data transfers</p>
<p><b>-g2, -gridftp2</b></p>
<p>Use GridFTP v2 protocol enhancements when possible.</p>
<p><b>-dp, -delayed-pasv</b></p>
<p>Enable delayed passive.</p>
<p><b>-mn NAME, -module-name NAME</b></p>
<p>Set the back-end storage module to use for both the source and destination in a GridFTP transfer.</p>
<p><b>-mp PARAMETERS, -module-parameters PARAMETERS</b></p>
<p>Set the back-end storage module arguments to use for both the source and destination in a GridFTP transfer.</p>
<p><b>-smn NAME, -src-module-name NAME</b></p>
<p>Set the back-end storage module to use for the source in a GridFTP transfer.</p>
<p><b>-smp PARAMETERS, -src-module-parameters PARAMETERS</b></p>
<p>Set the back-end storage module arguments to use for the source in a GridFTP transfer.</p>
<p><b>-dmn NAME, -dst-module-name NAME</b></p>
<p>Set the back-end storage module to use for the destination in a GridFTP transfer.</p>
<p><b>-dmp PARAMETERS, -dst-module-parameters PARAMETERS</b></p>
<p>Set the back-end storage module arguments to use for the destination in a GridFTP transfer.</p>
<p><b>-aa FILE, -authz-assert FILE</b></p>
<p>Use the assertions in FILE to authorize the access with both source and destination servers.</p>
<p><b>-saa FILE, -src-authz-assert FILE</b></p>
<p>Use the assertions in this file to authorize the access with source server.</p>
<p><b>-daa FILE, -dst-authz-assert FILE</b></p>
<p>Use the assertions in this file to authorize the access with dest server.</p>
<p><b>-cache-aa, -cache-authz-assert</b></p>
<p>Cache the authz assertion for subsequent transfers.</p>
<p><b>-cache-saa, -cache-src-authz-assert</b></p>
<p>Cache the src authz assertion for subsequent transfers.</p>
<p><b>-cache-daa, -cache-dst-authz-assert</b></p>
<p>Cache the dst authz assertion for subsequent transfers.</p>
<p><b>-pipeline, -pp</b></p>
<p>Enable pipelining support for multi-file ftp transfers. Currently third-party transfers benefit from this. <b>EXPERIMENTAL</b></p>
<p><b>-concurrency, -cc</b></p>
<p>Number of concurrent ftp connections to use for multiple transfers.</p>
<p><b>-nl-bottleneck, -nlb</b></p>
<p>Use NetLogger to estimate speeds of disk and network read/write system calls, and attempt to determine the bottleneck component.</p>
<p><b>-sp COMMANDS, -src-pipe COMMANDS</b></p>
<p>Set the source end of a remote transfer to use piped in input with the given command line. Do not use with -fsstack.</p>
<p><b>-DP COMMANDS, -dst-pipe COMMANDS</b></p>
<p>Set the destination end of a remote transfer to write data to then standard input of the program run via the given command line. Do not use with -fsstack.</p>
<p><b>-pipe COMMANDS</b></p>
<p>Sets both -src-pipe and -dst-pipe to the same thing.</p>
<p><b>-dcstack STACK, -data-channel-stack STACK</b></p>
<p>Set the XIO driver stack for the network on both the source and the destination. Both must be GridFTP servers. The stack should contain all network drivers to use, in the order specified from bottom to top (e.g. -dcstack tcp,gsi). If the gsi driver is not included in the stack and data channel authentication is enabled, it will be inserted above the transport driver in the stack.</p>
<p><b>-fsstack STACK, -file-system-stack STACK</b></p>
<p>Set the XIO driver stack for the disk on both the source and the destination. Both must be GridFTP servers. The stack should contain all file system drivers to use, in the order specified from bottom to top.</p>
<p><b>-src-dcstack STACK, -source-data-channel-stack STACK</b></p>
<p>Set the XIO driver stack for the network on the source GridFTP server. See -dcstack above for description of the STACK string.</p>
<p><b>-src-fsstack STACK, -source-file-system-stack STACK</b></p>
<p>Set the XIO driver stack for the disk on the source GridFTP server. See -fsstack above for description of the STACK string.</p>
<p><b>-dst-dcstack STACK, -dest-data-channel-stack STACK</b></p>
<p>Set the XIO driver stack for the network on the destination GridFTP server. See -dcstack above for description of the STACK string.</p>
<p><b>-dst-fsstack STACK, -dest-file-system-stack STACK</b></p>
<p>Set the XIO driver stack for the disk on the destination GridFTP server. See -fsstack above for description of the STACK string.</p>
<p><b>-cred PATH</b></p>
<p>Set the credentials to use for both ftp connections.</p>
<p><b>-src-cred CRED-FILE, -sc CRED-FILE</b></p>
<p>Set the credentials to use for source ftp connections.</p>
<p><b>-dst-cred CRED-FILE, -dc CRED-FILE</b></p>
<p>Set the credentials to use for destination ftp connections.</p>
<p><b>-af FILENAME, -alias-file FILENAME</b></p>
<p>File with mapping of logical host aliases to lists of physical hosts. When used with multiple concurrent connections, each connection uses the next host in the list. Each line should either be an alias, noted with the @ symbol, or a hostname[:port]. Currently, only the aliases @source and @destination are valid, and they are used for every source or destination URL.</p>
<p><b>-sync</b></p>
<p>Only transfer files where the destination does not exist or differs from the source. -sync-level controls how to determine if files differ.</p>
<p><b>-sync-level number</b></p>
<p>Criteria for determining if files differ when performing a sync transfer. The default sync level is 2. The available levels are:</p>
<p>•Level 0 will only transfer if the destination does not exist.</p>

<p>•Level 1 will transfer if the size of the destination does not match the size of the source.</p>

<p>•Level 2 will transfer if the time stamp of the destination is older than the time stamp of the source.</p>

<p>•Level 3 will perform a checksum of the source and destination and transfer if the checksums do not match. The default algorithm used for this checksum is MD5, but other algorithms can be specified with the <b>-algo</b> parameter.</p> <p><b>-checksum-alg CHECKSUM-ALGORITHM</b></p>
<p>Set the algorithm type to use for all checksum operations during the transfer.</p>
<p><b>-verify-checksum</b></p>
<p>Perform a checksum on the source and destination after each file transfer and compare the two. If they do not match, fail the transfer. The default algorithm used for this checksum is MD5, but other algorithms can be specified with the <b>-checksum-alg</b> parameter.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables are recognized:</p>
<p><b>GLOBUS_HOSTNAME</b></p>
<p>Overrides client hostname communicated to the server</p>
<p><b>GLOBUS_DOMAIN_NAME</b></p>
<p>Overrides client domainname communicated to the server</p>
<p><b>GLOBUS_FTP_CLIENT_DATA_IP</b></p>
<p>Overwrites client IP address communicated to the server for the data connection. Used when the receiver is behind a NAT and should be configured to the external address of its gateway.</p>
<p><b>GLOBUS_FTP_CLIENT_SOURCE_PASV</b></p>
<p>Configures sender side (source) instead of receiver side (destination) to open a data port and establishes the data connection from the receiver to the sender. By default the data connection is established from sender to receiver, but if the receiver is behind a NAT this doesn’t work, because the receiver will communicate its own address instead of the external address of its gateway to the sender and its own address can’t be reached directly from the sender.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
