---
title: "Net::FTP(3)"
name: "net-ftp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ftp/"
description: "Net::FTP – FTP Client class"
---

<p>Net::FTP – FTP Client class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::FTP;
    $ftp = Net::FTP-&gt;new("some.host.name", Debug =&gt; 0)
      or die "Cannot connect to some.host.name: $@";
    $ftp-&gt;login("anonymous",'-anonymous@')
      or die "Cannot login ", $ftp-&gt;message;
    $ftp-&gt;cwd("/pub")
      or die "Cannot change working directory ", $ftp-&gt;message;
    $ftp-&gt;get("that.file")
      or die "get failed ", $ftp-&gt;message;
    $ftp-&gt;quit;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::FTP&quot; is a class implementing a simple FTP client in Perl as described in RFC959. It provides wrappers for the commonly used subset of the RFC959 commands. If IO::Socket::IP or IO::Socket::INET6 is installed it also provides support for IPv6 as defined in RFC2428. And with IO::Socket::SSL installed it provides support for implicit FTPS and explicit FTPS as defined in RFC4217.</p>
<p>The Net::FTP class is a subclass of Net::Cmd and (depending on avaibility) of IO::Socket::IP, IO::Socket::INET6 or IO::Socket::INET.</p> <h3>Overview</h3>
<p>FTP stands for File Transfer Protocol. It is a way of transferring files between networked machines. The protocol defines a client (whose commands are provided by this module) and a server (not implemented in this module). Communication is always initiated by the client, and the server responds with a message and a status code (and sometimes with data).</p>
<p>The FTP protocol allows files to be sent to or fetched from the server. Each transfer involves a <b>local file</b> (on the client) and a <b>remote file</b> (on the server). In this module, the same file name will be used for both local and remote if only one is specified. This means that transferring remote file &quot;/path/to/file&quot; will try to put that file in &quot;/path/to/file&quot; locally, unless you specify a local file name.</p>
<p>The protocol also defines several standard <b>translations</b> which the file can undergo during transfer. These are ASCII, EBCDIC, binary, and byte. ASCII is the default type, and indicates that the sender of files will translate the ends of lines to a standard representation which the receiver will then translate back into their local representation. EBCDIC indicates the file being transferred is in EBCDIC format. Binary (also known as image) format sends the data as a contiguous bit stream. Byte format transfers the data as bytes, the values of which remain the same regardless of differences in byte size between the two machines (in theory - in practice you should only use this if you really know what you're doing). This class does not support the EBCDIC or byte formats, and will default to binary instead if they are attempted.</p> <h3>Class Methods</h3>
<dl> 
<dt>&quot;new([$host][, %options])&quot;</dt> 
<dd>This is the constructor for a new Net::FTP object. $host is the name of the remote host to which an FTP connection is required. <p>$host is optional. If $host is not given then it may instead be passed as the &quot;Host&quot; option described below.</p> <p>%options are passed in a hash like fashion, using key and value pairs. Possible options are:</p> <p><b>Host</b> - FTP host to connect to. It may be a single scalar, as defined for the &quot;PeerAddr&quot; option in IO::Socket::INET, or a reference to an array with hosts to try in turn. The &quot;host&quot; method will return the value which was used to connect to the host.</p> <p><b>Firewall</b> - The name of a machine which acts as an FTP firewall. This can be overridden by an environment variable &quot;FTP_FIREWALL&quot;. If specified, and the given host cannot be directly connected to, then the connection is made to the firewall machine and the string @hostname is appended to the login identifier. This kind of setup is also referred to as an ftp proxy.</p> <p><b>FirewallType</b> - The type of firewall running on the machine indicated by <b>Firewall</b>. This can be overridden by an environment variable &quot;FTP_FIREWALL_TYPE&quot;. For a list of permissible types, see the description of ftp_firewall_type in Net::Config.</p> <p><b>BlockSize</b> - This is the block size that Net::FTP will use when doing transfers. (defaults to 10240)</p> <p><b>Port</b> - The port number to connect to on the remote machine for the FTP connection</p> <p><b>SSL</b> - If the connection should be done from start with SSL, contrary to later upgrade with &quot;starttls&quot;.</p> <p><b>SSL_*</b> - SSL arguments which will be applied when upgrading the control or data connection to SSL. You can use SSL arguments as documented in IO::Socket::SSL, but it will usually use the right arguments already.</p> <p><b>Timeout</b> - Set a timeout value in seconds (defaults to 120)</p> <p><b>Debug</b> - debug level (see the debug method in Net::Cmd)</p> <p><b>Passive</b> - If set to a non-zero value then all data transfers will be done using passive mode. If set to zero then data transfers will be done using active mode. If the machine is connected to the Internet directly, both passive and active mode should work equally well. Behind most firewall and NAT configurations passive mode has a better chance of working. However, in some rare firewall configurations, active mode actually works when passive mode doesn't. Some really old FTP servers might not implement passive transfers. If not specified, then the transfer mode is set by the environment variable &quot;FTP_PASSIVE&quot; or if that one is not set by the settings done by the <i>libnetcfg</i> utility. If none of these apply then passive mode is used.</p> <p><b>Hash</b> - If given a reference to a file handle (e.g., &quot;\*STDERR&quot;), print hash marks (#) on that filehandle every 1024 bytes. This simply invokes the hash() method for you, so that hash marks are displayed for all transfers. You can, of course, call hash() explicitly whenever you'd like.</p> <p><b>LocalAddr</b> - Local address to use for all socket connections. This argument will be passed to the super class, i.e. IO::Socket::INET or IO::Socket::IP.</p> <p><b>Domain</b> - Domain to use, i.e. AF_INET or AF_INET6. This argument will be passed to the IO::Socket super class. This can be used to enforce IPv4 even with IO::Socket::IP which would default to IPv6. <b>Family</b> is accepted as alternative name for <b>Domain</b>.</p> <p>If the constructor fails undef will be returned and an error message will be in $@</p> </dd>
</dl> <h3>Object Methods</h3>
<p>Unless otherwise stated all methods return either a <i>true</i> or <i>false</i> value, with <i>true</i> meaning that the operation was a success. When a method states that it returns a value, failure will be returned as <i>undef</i> or an empty list.</p>
<p>&quot;Net::FTP&quot; inherits from &quot;Net::Cmd&quot; so methods defined in &quot;Net::Cmd&quot; may be used to send commands to the remote FTP server in addition to the methods documented here.</p>
<dl> 
<dt>&quot;login([$login[, $password[, $account]]])&quot;</dt> 
<dd>Log into the remote FTP server with the given login information. If no arguments are given then the &quot;Net::FTP&quot; uses the &quot;Net::Netrc&quot; package to lookup the login information for the connected host. If no information is found then a login of <i>anonymous</i> is used. If no password is given and the login is <i>anonymous</i> then <i>anonymous@</i> will be used for password. <p>If the connection is via a firewall then the &quot;authorize&quot; method will be called with no arguments.</p> </dd> 
<dt>starttls()</dt> 
<dd>Upgrade existing plain connection to SSL. The SSL arguments have to be given in &quot;new&quot; already because they are needed for data connections too.</dd> 
<dt>stoptls()</dt> 
<dd>Downgrade existing SSL connection back to plain. This is needed to work with some FTP helpers at firewalls, which need to see the PORT and PASV commands and responses to dynamically open the necessary ports. In this case &quot;starttls&quot; is usually only done to protect the authorization.</dd> 
<dt>prot($level)</dt> 
<dd>Set what type of data channel protection the client and server will be using. Only $levels &quot;C&quot; (clear) and &quot;P&quot; (private) are supported.</dd> 
<dt>host()</dt> 
<dd>Returns the value used by the constructor, and passed to the IO::Socket super class to connect to the host.</dd> 
<dt>account($acct)</dt> 
<dd>Set a string identifying the user's account.</dd> 
<dt>&quot;authorize([$auth[, $resp]])&quot;</dt> 
<dd>This is a protocol used by some firewall ftp proxies. It is used to authorise the user to send data out. If both arguments are not specified then &quot;authorize&quot; uses &quot;Net::Netrc&quot; to do a lookup.</dd> 
<dt>site($args)</dt> 
<dd>Send a SITE command to the remote server and wait for a response. <p>Returns most significant digit of the response code.</p> </dd> 
<dt>ascii()</dt> 
<dd>Transfer file in ASCII. CRLF translation will be done if required</dd> 
<dt>binary()</dt> 
<dd>Transfer file in binary mode. No transformation will be done. <p><b>Hint</b>: If both server and client machines use the same line ending for text files, then it will be faster to transfer all files in binary mode.</p> </dd> 
<dt>type([$type])</dt> 
<dd>Set or get if files will be transferred in ASCII or binary mode.</dd> 
<dt>&quot;rename($oldname, $newname)&quot;</dt> 
<dd>Rename a file on the remote FTP server from $oldname to $newname. This is done by sending the RNFR and RNTO commands.</dd> 
<dt>delete($filename)</dt> 
<dd>Send a request to the server to delete $filename.</dd> 
<dt>cwd([$dir])</dt> 
<dd>Attempt to change directory to the directory given in $dir. If $dir is &quot;..&quot;, the FTP &quot;CDUP&quot; command is used to attempt to move up one directory. If no directory is given then an attempt is made to change the directory to the root directory.</dd> 
<dt>cdup()</dt> 
<dd>Change directory to the parent of the current directory.</dd> 
<dt>passive([$passive])</dt> 
<dd>Set or get if data connections will be initiated in passive mode.</dd> 
<dt>pwd()</dt> 
<dd>Returns the full pathname of the current directory.</dd> 
<dt>restart($where)</dt> 
<dd>Set the byte offset at which to begin the next data transfer. Net::FTP simply records this value and uses it when during the next data transfer. For this reason this method will not return an error, but setting it may cause a subsequent data transfer to fail.</dd> 
<dt>&quot;rmdir($dir[, $recurse])&quot;</dt> 
<dd>Remove the directory with the name $dir. If $recurse is <i>true</i> then &quot;rmdir&quot; will attempt to delete everything inside the directory.</dd> 
<dt>&quot;mkdir($dir[, $recurse])&quot;</dt> 
<dd>Create a new directory with the name $dir. If $recurse is <i>true</i> then &quot;mkdir&quot; will attempt to create all the directories in the given path. <p>Returns the full pathname to the new directory.</p> </dd> 
<dt>&quot;alloc($size[, $record_size])&quot;</dt> 
<dd>The alloc command allows you to give the ftp server a hint about the size of the file about to be transferred using the ALLO ftp command. Some storage systems use this to make intelligent decisions about how to store the file. The $size argument represents the size of the file in bytes. The $record_size argument indicates a maximum record or page size for files sent with a record or page structure. <p>The size of the file will be determined, and sent to the server automatically for normal files so that this method need only be called if you are transferring data from a socket, named pipe, or other stream not associated with a normal file.</p> </dd> 
<dt>ls([$dir])</dt> 
<dd>Get a directory listing of $dir, or the current directory. <p>In an array context, returns a list of lines returned from the server. In a scalar context, returns a reference to a list.</p> </dd> 
<dt>dir([$dir])</dt> 
<dd>Get a directory listing of $dir, or the current directory in long format. <p>In an array context, returns a list of lines returned from the server. In a scalar context, returns a reference to a list.</p> </dd> 
<dt>&quot;get($remote_file[, $local_file[, $where]])&quot;</dt> 
<dd>Get $remote_file from the server and store locally. $local_file may be a filename or a filehandle. If not specified, the file will be stored in the current directory with the same leafname as the remote file. <p>If $where is given then the first $where bytes of the file will not be transferred, and the remaining bytes will be appended to the local file if it already exists.</p> <p>Returns $local_file, or the generated local file name if $local_file is not given. If an error was encountered undef is returned.</p> </dd> 
<dt>&quot;put($local_file[, $remote_file])&quot;</dt> 
<dd>Put a file on the remote server. $local_file may be a name or a filehandle. If $local_file is a filehandle then $remote_file must be specified. If $remote_file is not specified then the file will be stored in the current directory with the same leafname as $local_file. <p>Returns $remote_file, or the generated remote filename if $remote_file is not given.</p> <p><b>NOTE</b>: If for some reason the transfer does not complete and an error is returned then the contents that had been transferred will not be remove automatically.</p> </dd> 
<dt>&quot;put_unique($local_file[, $remote_file])&quot;</dt> 
<dd>Same as put but uses the &quot;STOU&quot; command. <p>Returns the name of the file on the server.</p> </dd> 
<dt>&quot;append($local_file[, $remote_file])&quot;</dt> 
<dd>Same as put but appends to the file on the remote server. <p>Returns $remote_file, or the generated remote filename if $remote_file is not given.</p> </dd> 
<dt>unique_name()</dt> 
<dd>Returns the name of the last file stored on the server using the &quot;STOU&quot; command.</dd> 
<dt>mdtm($file)</dt> 
<dd>Returns the <i>modification time</i> of the given file</dd> 
<dt>size($file)</dt> 
<dd>Returns the size in bytes for the given file as stored on the remote server. <p><b>NOTE</b>: The size reported is the size of the stored file on the remote server. If the file is subsequently transferred from the server in ASCII mode and the remote server and local machine have different ideas about &quot;End Of Line&quot; then the size of file on the local machine after transfer may be different.</p> </dd> 
<dt>supported($cmd)</dt> 
<dd>Returns TRUE if the remote server supports the given command.</dd> 
<dt>&quot;hash([$filehandle_glob_ref[, $bytes_per_hash_mark]])&quot;</dt> 
<dd>Called without parameters, or with the first argument false, hash marks are suppressed. If the first argument is true but not a reference to a file handle glob, then \*STDERR is used. The second argument is the number of bytes per hash mark printed, and defaults to 1024. In all cases the return value is a reference to an array of two: the filehandle glob reference and the bytes per hash mark.</dd> 
<dt>feature($name)</dt> 
<dd>Determine if the server supports the specified feature. The return value is a list of lines the server responded with to describe the options that it supports for the given feature. If the feature is unsupported then the empty list is returned.  <pre>  if ($ftp-&gt;feature( 'MDTM' )) {
    # Do something
  }
  if (grep { /\bTLS\b/ } $ftp-&gt;feature('AUTH')) {
    # Server supports TLS
  }
    </pre> </dd>
</dl>
<p>The following methods can return different results depending on how they are called. If the user explicitly calls either of the &quot;pasv&quot; or &quot;port&quot; methods then these methods will return a <i>true</i> or <i>false</i> value. If the user does not call either of these methods then the result will be a reference to a &quot;Net::FTP::dataconn&quot; based object.</p>
<dl> 
<dt>nlst([$dir])</dt> 
<dd>Send an &quot;NLST&quot; command to the server, with an optional parameter.</dd> 
<dt>list([$dir])</dt> 
<dd>Same as &quot;nlst&quot; but using the &quot;LIST&quot; command</dd> 
<dt>retr($file)</dt> 
<dd>Begin the retrieval of a file called $file from the remote server.</dd> 
<dt>stor($file)</dt> 
<dd>Tell the server that you wish to store a file. $file is the name of the new file that should be created.</dd> 
<dt>stou($file)</dt> 
<dd>Same as &quot;stor&quot; but using the &quot;STOU&quot; command. The name of the unique file which was created on the server will be available via the &quot;unique_name&quot; method after the data connection has been closed.</dd> 
<dt>appe($file)</dt> 
<dd>Tell the server that we want to append some data to the end of a file called $file. If this file does not exist then create it.</dd>
</dl>
<p>If for some reason you want to have complete control over the data connection, this includes generating it and calling the &quot;response&quot; method when required, then the user can use these methods to do so.</p>
<p>However calling these methods only affects the use of the methods above that can return a data connection. They have no effect on methods &quot;get&quot;, &quot;put&quot;, &quot;put_unique&quot; and those that do not require data connections.</p>
<dl> 
<dt>port([$port])</dt> 
 
<dt>eprt([$port])</dt> 
<dd>Send a &quot;PORT&quot; (IPv4) or &quot;EPRT&quot; (IPv6) command to the server. If $port is specified then it is sent to the server. If not, then a listen socket is created and the correct information sent to the server.</dd> 
<dt>pasv()</dt> 
 
<dt>epsv()</dt> 
<dd>Tell the server to go into passive mode (&quot;pasv&quot; for IPv4, &quot;epsv&quot; for IPv6). Returns the text that represents the port on which the server is listening, this text is in a suitable form to send to another ftp server using the &quot;port&quot; or &quot;eprt&quot; method.</dd>
</dl>
<p>The following methods can be used to transfer files between two remote servers, providing that these two servers can connect directly to each other.</p>
<dl> 
<dt>&quot;pasv_xfer($src_file, $dest_server[, $dest_file ])&quot;</dt> 
<dd>This method will do a file transfer between two remote ftp servers. If $dest_file is omitted then the leaf name of $src_file will be used.</dd> 
<dt>&quot;pasv_xfer_unique($src_file, $dest_server[, $dest_file ])&quot;</dt> 
<dd>Like &quot;pasv_xfer&quot; but the file is stored on the remote server using the STOU command.</dd> 
<dt>pasv_wait($non_pasv_server)</dt> 
<dd>This method can be used to wait for a transfer to complete between a passive server and a non-passive server. The method should be called on the passive server with the &quot;Net::FTP&quot; object for the non-passive server passed as an argument.</dd> 
<dt>abort()</dt> 
<dd>Abort the current data transfer.</dd> 
<dt>quit()</dt> 
<dd>Send the QUIT command to the remote FTP server and close the socket connection.</dd>
</dl> <h3>Methods for the Adventurous</h3>
<dl> 
<dt>&quot;quot($cmd[, $args])&quot;</dt> 
<dd>Send a command, that Net::FTP does not directly support, to the remote server and wait for a response. <p>Returns most significant digit of the response code.</p> <p><b>WARNING</b> This call should only be used on commands that do not require data connections. Misuse of this method can hang the connection.</p> </dd> 
<dt>can_inet6()</dt> 
<dd>Returns whether we can use IPv6.</dd> 
<dt>can_ssl()</dt> 
<dd>Returns whether we can use SSL.</dd>
</dl> <h3>The dataconn Class</h3>
<p>Some of the methods defined in &quot;Net::FTP&quot; return an object which will be derived from the &quot;Net::FTP::dataconn&quot; class. See Net::FTP::dataconn for more details.</p> <h3>Unimplemented</h3>
<p>The following RFC959 commands have not been implemented:</p>
<dl> 
<dt>&quot;SMNT&quot;</dt> 
<dd>Mount a different file system structure without changing login or accounting information.</dd> 
<dt>&quot;HELP&quot;</dt> 
<dd>Ask the server for &quot;helpful information&quot; (that's what the RFC says) on the commands it accepts.</dd> 
<dt>&quot;MODE&quot;</dt> 
<dd>Specifies transfer mode (stream, block or compressed) for file to be transferred.</dd> 
<dt>&quot;SYST&quot;</dt> 
<dd>Request remote server system identification.</dd> 
<dt>&quot;STAT&quot;</dt> 
<dd>Request remote server status.</dd> 
<dt>&quot;STRU&quot;</dt> 
<dd>Specifies file structure for file to be transferred.</dd> 
<dt>&quot;REIN&quot;</dt> 
<dd>Reinitialize the connection, flushing all I/O and account information.</dd>
</dl> <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=libnet&gt;.</p> <h3>Reporting Bugs</h3>
<p>When reporting bugs/problems please include as much information as possible. It may be difficult for me to reproduce the problem as almost every setup is different.</p>
<p>A small script which yields the problem will probably be of help. It would also be useful if this script was run with the extra options &quot;Debug =&gt; 1&quot; passed to the constructor, and the output sent with the bug report. If you cannot include a small script then please include a Debug trace from a run of your program which does yield the problem.</p> <h2>SEE ALSO</h2>
<p>Net::Netrc, Net::Cmd, IO::Socket::SSL;</p>
<p><b><a href="/docs/linux/man/1-ftp/">ftp</a></b>(1), <b>ftpd</b>(8);</p>
<p>&lt;https://www.ietf.org/rfc/rfc959.txt&gt;, &lt;https://www.ietf.org/rfc/rfc2428.txt&gt;, &lt;https://www.ietf.org/rfc/rfc4217.txt&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Henry Gabryjelski &lt;henryg@WPI.EDU &lt;mailto:henryg@WPI.EDU&gt;&gt; - for the suggestion of creating directories recursively.</p>
<p>Nathan Torkington &lt;gnat@frii.com &lt;mailto:gnat@frii.com&gt;&gt; - for some input on the documentation.</p>
<p>Roderick Schertler &lt;roderick@gate.net &lt;mailto:roderick@gate.net&gt;&gt; - for various inputs</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-2004 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2017, 2020, 2022 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
