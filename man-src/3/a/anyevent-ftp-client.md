---
title: "AnyEvent::FTP::Client(3)"
name: "anyevent-ftp-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-client/"
description: "AnyEvent::FTP::Client – Simple asynchronous ftp client"
---

<p>AnyEvent::FTP::Client – Simple asynchronous ftp client</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>Non blocking example:</p><pre><code> use strict;
 use warnings;
 use AnyEvent;
 use AnyEvent::FTP::Client;
 
 my $client = AnyEvent::FTP::Client-&gt;new( passive =&gt; 1);
 
 my $done = AnyEvent-&gt;condvar;
 
 # connect to CPAN ftp server
 $client-&gt;connect('ftp://ftp.cpan.org/pub/CPAN/src')-&gt;cb(sub {
 
   # use binary mode
   $client-&gt;type('I')-&gt;cb(sub {
 
     # download the file directly into a filehandle
     open my $fh, '&gt;', 'perl-5.16.3.tar.gz';
     $client-&gt;retr('perl-5.16.3.tar.gz', $fh)-&gt;cb(sub {
       # notify anyone listening to $done that
       # the transfer is complete
       $done-&gt;send;
     });
   });
 
 });
 
 # receive the done message once the transfer is
 # complete.  In real code you'd probably not
 # want to do this because your event loop may
 # not support blocking.
 $done-&gt;recv;</code></pre><p>Same, but using recv to wait for each command to complete (not supported in all event loops):</p><pre><code> use strict;
 use warnings;
 use AnyEvent;
 use AnyEvent::FTP::Client;
 
 my $client = AnyEvent::FTP::Client-&gt;new( passive =&gt; 1);
 
 my $done = AnyEvent-&gt;condvar;
 
 # connect to CPAN ftp server
 $client-&gt;connect('ftp://ftp.cpan.org/pub/CPAN/src')-&gt;recv;
 
 # use binary mode
 $client-&gt;type('I')-&gt;recv;
 
 # download the file directly into a filehandle
 open my $fh, '&gt;', 'perl-5.16.3.tar.gz';
 $client-&gt;retr('perl-5.16.3.tar.gz', $fh)-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an AnyEvent client interface to the File Transfer Protocol (FTP).</p> <h2>ROLES</h2>
<p>This class consumes these roles:</p>
<ul> <li>AnyEvent::FTP::Role::Event</li> <li>AnyEvent::FTP::Client::Role::ResponseBuffer</li> <li>AnyEvent::FTP::Client::Role::RequestBuffer</li>
</ul> <h2>EVENTS</h2>
<p>For details on the event interface see AnyEvent::FTP::Role::Event.</p> <h3>send</h3>
<p>This event gets fired on every command sent to the remote server. Keep in mind that some methods of AnyEvent::FTP may make multiple FTP commands in order to implement their functionality (for example, &quot;recv&quot;, &quot;stor&quot;, etc). One use of this event is to print out commands as they are sent for debugging:</p>

<pre> $client-&gt;on_send(sub {
   my($cmd, $arguments) = @_;
   $arguments //= '';
   # hide passwords
   $arguments = 'XXXX' if $cmd =~ /^pass$/i;
   say &quot;CLIENT: $cmd $arguments&quot;;
 });
</pre> <h3>error</h3>
<p>This event is emitted when there is a network error with the remote server. It passes in a string which describes in human readable description of what went wrong.</p>

<pre> $client-&gt;on_error(sub {
   my($message) = @_;
   warn &quot;network error: $message&quot;;
 });
</pre> <h3>close</h3>
<p>This event is emitted when the connection with the remote server is closed, either due to an error, or when you send the FTP &quot;QUIT&quot; command using the &quot;quid&quot; method.</p>

<pre> $client-&gt;on_close(sub {
   # called when connection closed
 });
</pre> <h3>greeting</h3>
<p>This event gets fired on the first response returned from the server. This is usually a 220 message which may or may not reveal the server software.</p>

<pre> $client-&gt;on_greeting(sub {
   # $res is a AnyEvent::FTP::Client::Response
   my($res) = @_;
   if($res-&gt;message-&gt;[0] =~ /ProFTPD/)
   {
     # detected a ProFTPD server
   }
 });
</pre> <h3>each_response</h3>
<p>This event gets fired for each response returned from the server. This can be useful for printing the responses for debugging.</p>

<pre> $client-&gt;on_each_response(sub {
   # $res isa AnyEvent::FTP::Client::Response
   my($res) = @_;
   print &quot;SERVER: $res\n&quot;;
 });
</pre> <h3>next_response</h3>
<p>Works just like &quot;each_response&quot; event, but only gets fired for the next response received.</p> <h2>ATTRIBUTES</h2> <h3>timeout</h3>
<p>Timeout for the initial connection to the FTP server. The default is 30.</p> <h3>passive</h3>
<p>If set to true (the default) then data will be transferred using the passive (PASV) command, meaning the server will open a port for the client to connect to. If set to false then data will be transferred using data port (PORT) command, meaning the client will open a port for the server to send to.</p> <h2>METHODS</h2>
<p>Unless otherwise specified, these methods will return an AnyEvent condition variable (AnyEvent-&gt;condvar) or an object that implements its interface (methods &quot;recv&quot;, &quot;cb&quot;). On success the &quot;send&quot; will be used on the condition variable, on failure &quot;croak&quot; will be used instead. Unless otherwise specified the object sent (for both success and failure) will be an instance of AnyEvent::FTP::Client::Response.</p>
<p>As an example, here is a fairly thorough handling of a response to the standard FTP &quot;HELP&quot; command:</p>

<pre> $client-&gt;help-&gt;cb(sub {
   my $res = eval { shift-&gt;recv };
   if(my $error = $@)
   {
     # $error isa AnyEvent::FTP::Client::Response with a 4xx or 5xx
     # code
     my $code = $error-&gt;code;
     # the message component is always a list ref, even if
     # the response had just one message line
     my @msg  = @{ $error-&gt;message };
     # $error is stringified into something human readable when
     # it is streated as a string
     warn &quot;error trying FTP HELP command: $error&quot;;
   }
   else
   {
     # $res isa AnyEvent::FTP::Client::Response with a 2xx or 3xx
     # code
     my $code = $res-&gt;code;
     # the message component is always a list ref, even if
     # the response had just one message line
     my @msg = @{ $res-&gt;message };
     # $res is stringified into something human readable when
     # it is streated as a string
     print &quot;help message: $res&quot;;
   }
 });
</pre> <h3>connect</h3>
<pre> $client-&gt;connect(@remote_host);
</pre>
<p>Connect to the FTP server. The remote host may be specified in one of these ways:</p>
<dl> 
<dt>$client-&gt;connect($host, [ $port ])</dt> 
<dd>The host and port of the remote server. If not specified, the default FTP port will be used (21).</dd> 
<dt>$client-&gt;connect($uri)</dt> 
<dd>The URI of the remote FTP server. $uri must be either an instance of URI with the &quot;ftp&quot; scheme, or a string with an FTP URL. <p>If you use this method to connect to the FTP server, connect will also attempt to login with the username and password specified in the URL (or anonymous FTP if no credentials are specified).</p> <p>If there is a path included in the URL, then connect will also do a &quot;CWD&quot; so that you start in that directory.</p> </dd>
</dl> <h3>login</h3>
<pre> $client-&gt;login($user, $pass);
</pre>
<p>Attempt to login to the FTP server which has already been connected to using the &quot;connect&quot; method. This is not necessary if you used &quot;connect&quot; with a URI.</p> <h3>retr</h3>
<pre> $client-&gt;retr($filename, $local, %options)
</pre>
<p>Retrieve the given file from the server and use $local to store the results.</p>
<p>Returns an instance of AnyEvent::FTP::Client::Transfer, which supports the AnyEvent condition variable interface (that is it has &quot;cb&quot; and &quot;recv&quot; methods). Its callback will be called when the transfer is complete.</p>
<p>$local may be one of</p>
<dl> 
<dt>scalar reference</dt> 
<dd>The contents of the file will be stored in the scalar referred to by the reference.  <pre> my $local;
 $client-&gt;retr('foo.txt', \$local);
    </pre> </dd> 
<dt>file handle</dt> 
<dd>The content of the remote file will be written into the local file handle as it is received  <pre> open my $fh, '&gt;', 'foo.txt';
 binmode $fh;
 $client-&gt;retr('foo.txt', $fh);
    </pre> </dd> 
<dt>the name of the local file</dt> 
<dd>If $local is just a regular non reference scalar, then it will be treated as the local filename, which will be created and written to as data is received from the server.  <pre> $client-&gt;retr('foo.txt', 'foo.txt');
    </pre> </dd> 
<dt>subroutine reference / callback reference</dt> 
<dd>The contents of the file will be passed to the callback as they are received.  <pre> $client-&gt;retr('foo.txt', sub {
     my ($data) = @_;
     # Do something with $data
   },
 );
    </pre> </dd>
</dl>
<p>In order to resume a transfer, you need to include the &quot;restart&quot; option after the $local argument. Here is an example:</p>

<pre> # assumes foo.txt (partial download) exists in the current
 # loacal directory and foo.txt (full file) exists in the
 # current remote directory.
 my $filename = 'foo.txt';
 open my $fh, '&gt;&gt;', $filename;
 binmode $fh;
 $client-&gt;retr($filename, $fh, restart =&gt; tell $fh);
</pre> <h3>stor</h3>
<pre> $client-&gt;stor($filename, $local);
</pre>
<p>Send a file to the server with the given remote filename ($filename) and using $local as a source.</p>
<p>Returns an instance of AnyEvent::FTP::Client::Transfer, which supports the AnyEvent condition variable interface (that is it has &quot;cb&quot; and &quot;recv&quot; methods). Its callback will be called when the transfer is complete.</p>
<p>$local may be one of</p>
<dl> 
<dt>scalar reference</dt> 
<dd>The contents of the file will be retrieved from the scalar referred to by the reference.  <pre> my $local = 'some data for foo.txt';
 $client-&gt;stor('foo.txt', \$local);
    </pre> </dd> 
<dt>file handle</dt> 
<dd>The contents of the file will be read from the file handle.  <pre> open my $fh, '&lt;', 'foo.txt';
 binmode $fh;
 $client-&gt;stor('foo.txt', $fh);
    </pre> </dd> 
<dt>the name of the local file</dt> 
<dd>If $local is just a regular non reference scalar, then it will be treated as the local filename, which will be opened and read from in order to create the file on the server.  <pre> $client-&gt;stor('foo.txt', 'foo.txt');
    </pre> </dd>
</dl> <h3>stou</h3>
<pre> $client-&gt;stou($filename, $local)
</pre>
<p>Works exactly like the &quot;stor&quot; method, except use the FTP &quot;STOU&quot; command instead of &quot;STOR&quot;. Since the remote filename is optional for &quot;STOU&quot; you may pass in &quot;undef&quot; as the remote filename. You can get the remote filename after the fact using the &quot;remote_name&quot; method.</p>

<pre> my $xfer;
 $xfer = $client-&gt;stou(undef, $local)-&gt;cb(sub {
   my $remote_filename = $xfer-&gt;remote_name;
 });
</pre> <h3>appe</h3>
<pre> $client-&gt;appe($filename, $local);
</pre>
<p>Works exactly like the &quot;stor&quot; method, except use the FTP &quot;APPE&quot; command instead of &quot;STOR&quot;. This method will append $local to the remote file. One way to resume an upload to the remote FTP server would be to open the local file, determine the remote file's size and seek to that position in the local file and use the &quot;appe&quot; method with $local as that file handle, as in this example:</p>

<pre> # assume that foo.txt is in the current local dir
 # and the remote local dir
 my $filename = &quot;foo.txt&quot;;
 $client-&gt;size($filename)-&gt;cb(sub {
   my $size = shift-&gt;recv;
   open my $fh, '&lt;', $filename;
   binmode $fh;
   seek $fh, $size, 0;
   $client-&gt;appe($filename, $fh);
 });
</pre>
<p>Note that the &quot;SIZE&quot; command is an extension to FTP, and may not be available on all servers.</p> <h3>list</h3>
<pre> $client-&gt;list($location)
</pre>
<p>Execute the FTP &quot;LIST&quot; command. The results will be sent as a list reference (instead of a AnyEvent::FTP::Client::Response object) to the returned condition variable.</p>

<pre> use strict;
 use warnings;
 use AnyEvent;
 use AnyEvent::FTP::Client;
 
 my $client = AnyEvent::FTP::Client-&gt;new;
 
 my $cv = AnyEvent-&gt;condvar;
 
 # connect to CPAN ftp server
 $client-&gt;connect('ftp://ftp.cpan.org/pub/CPAN/src')-&gt;cb(sub {
 
   # execute LIST command and print results to stdout
   $client-&gt;list-&gt;cb(sub {
     my $list = shift-&gt;recv;
     print &quot;$_\n&quot; for @$list;
     $cv-&gt;send;
   });
 
 });
 
 $cv-&gt;recv;
</pre> <h3>nlst</h3>
<pre> $client-&gt;nlst($location);
</pre>
<p>Works exactly like the &quot;list&quot; method, except the FTP &quot;NLST&quot; command is used. The main difference is that this method returns filenames only.</p> <h3>rename</h3>
<pre> $client-&gt;rename($from, $to);
</pre>
<p>This method renames the remote file from $from to $to. It uses the FTP &quot;RNFR&quot; and &quot;RNTO&quot; commands and thus this:</p>

<pre> my $cv = $client-&gt;rename($from, $to);
</pre>
<p>is a short cut for:</p>

<pre> my $cv;
 $client-&gt;rnfr($from)-&gt;cb(sub {
   $cv = $client-&gt;rnto($to);
 });
</pre>
<p>Although $cv may not be defined right away, so use the second with care.</p> <h3>cwd</h3>
<pre> $client-&gt;cwd( $dir );
</pre>
<p>Change to the given directory on the remote server.</p> <h3>pwd</h3>
<pre> $client-&gt;pwd;
</pre>
<p>Gets the current working directory on the remote server. This gets just the string representing the directory path instead of a AnyEvent::FTP::Client::Response object.</p> <h3>cdup</h3>
<pre> $client-&gt;cdup
</pre>
<p>Change to the parent directory on the remote server. This is usually the same as</p>

<pre> $client-&gt;cwd('..');
</pre> <h3>type</h3>
<pre> $client-&gt;type
</pre>
<p>Set the transfer type. You almost always want to set to binary mode immediately after logging on:</p>

<pre> $client-&gt;type('I');
</pre> <h3>rest</h3>
<pre> $client-&gt;rest
</pre>
<p>This command is used to resume a download transfer. Typically you would not use this method directly, but instead add a &quot;restart&quot; option on the &quot;retr&quot; method instead.</p> <h3>mkd</h3>
<pre> $client-&gt;mkd( $path );
</pre>
<p>Create a directory on the remote server.</p> <h3>rmd</h3>
<pre> $client-&gt;rmd( $path );
</pre>
<p>Remove a directory on the remote server.</p> <h3>help</h3>
<pre> $client-&gt;help;
</pre>
<p>Gets a list of commands understood by the server. The actual format depends on the server.</p> <h3>dele</h3>
<pre> $client-&gt;dele( $path );
</pre>
<p>Delete the file on the remote server.</p> <h3>rnfr</h3>
<pre> $client-&gt;rnfr;
</pre>
<p>Specify the old name for renaming a file. See &quot;rename&quot; method for a shortcut.</p> <h3>rnto</h3>
<pre> $client-&gt;rnto;
</pre>
<p>Specify the new name for renaming a file. See &quot;rename&quot; method for a shortcut.</p> <h3>noop</h3>
<pre> $client-&gt;noop;
</pre>
<p>Don't do anything. The server will send an OK reply.</p> <h3>allo</h3>
<pre> $client-&gt;allo( $size );
</pre>
<p>Send the FTP &quot;ALLO&quot; command. Is not used by modern FTP servers. See RFC959 for details.</p> <h3>syst</h3>
<pre> $client-&gt;syst;
</pre>
<p>Returns the type of operating system used by the server.</p> <h3>stru</h3>
<pre> $client-&gt;stru;
</pre>
<p>Specify the file structure mode. This is not used by modern FTP servers. See RFC959 for details.</p> <h3>mode</h3>
<pre> $client-&gt;mode
</pre>
<p>Specify the transfer mode. This is not used by modern FTP servers. See RFC959 for details.</p> <h3>stat</h3>
<pre> $client-&gt;stat;
 $client-&gt;stat($path);
</pre>
<p>Get information about a file or directory on the remote server. The actual format is totally server dependent.</p> <h3>user</h3>
<pre> $client-&gt;user( $username );
</pre>
<p>Specify the user to login as. See &quot;connect&quot; or &quot;login&quot; methods for a shortcut.</p> <h3>pass</h3>
<pre> $client-&gt;pass( $pass );
</pre>
<p>Specify the password to use for login. See &quot;connect&quot; or &quot;login&quot; methods for a shortcut.</p> <h3>acct</h3>
<pre> $client-&gt;acct( $acct );
</pre>
<p>Specify user's account. This is sometimes used for authentication and authorization when you login to some servers, but is seldom used today in practice. See RFC959 for details.</p> <h3>size</h3>
<pre> $client-&gt;size( $path );
</pre>
<p>Get the size of the remote file specified by $path. This is an extension to the FTP standard specified in RFC3659, and may not be implemented by older (or even newer) servers.</p>
<p>Send the size of the file on success, instead of the response object.</p> <h3>mdtm</h3>
<pre> $client-&gt;mdtm( $path );
</pre>
<p>Get the modification time of the remote file specified by $path. This is an extension to the FTP standard specified in RFC3659, and may not be implemented by older (or even newer) servers.</p> <h3>quit</h3>
<pre> $client-&gt;quit;
</pre>
<p>Send the FTP &quot;QUIT&quot; command and close the connection to the remote server.</p> <h3>site</h3>
<pre> $client-&gt;site;
</pre>
<p>The &quot;site&quot; method provides an interface to site specific FTP commands. Many FTP servers will support an extended set of commands using the standard FTP &quot;SITE&quot; command. This command will not check to see if the site commands are supported by the remote server, so it is up to you to determine if you can really use these interfaces yourself.</p>
<dl> 
<dt>$client-&gt;site-&gt;microsoft</dt> 
<dd>For commands specific to Microsoft's IIS FTP server. See AnyEvent::FTP::Client::Site::Microsoft.</dd> 
<dt>$client-&gt;site-&gt;net_ftp_server</dt> 
<dd>For commands specific to Net::FTPServer. See AnyEvent::FTP::Client::Site::NetFtpServer.</dd> 
<dt>$client-&gt;site-&gt;proftpd</dt> 
<dd>For commands specific to proftpd. See AnyEvent::FTP::Client::Site::Proftpd.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some longer examples. They are also included with the AnyEvent::FTP distribution in its &quot;example&quot; directory.</p> <h3>fget.pl</h3>
<p>Given a URL to a file, this script will fetch the file and store it on your local machine. If you use the &quot;-d&quot; option you can see the FTP commands and their responses as they happen.</p>

<pre> #!/usr/bin/perl
 
 use strict;
 use warnings;
 use autodie;
 use 5.010;
 use AnyEvent::FTP::Client;
 use URI;
 use URI::file;
 use Term::ProgressBar;
 use Term::Prompt qw( prompt );
 use Getopt::Long qw( GetOptions );
 use Path::Class qw( file );
 
 my $debug = 0;
 my $progress = 0;
 my $active = 0;
 
 GetOptions(
   'd' =&gt; \$debug,
   'p' =&gt; \$progress,
   'a' =&gt; \$active,
 );
 
 my $remote = shift;
 
 unless(defined $remote)
 {
   say STDERR &quot;usage: perl fget.pl [ -d | -p ] [ -a ] remote&quot;;
   say STDERR &quot;  where remote is a URL for a file on an FTP server&quot;;
   say STDERR &quot;  and local is a local filename (optional) where to transfer it to&quot;;
   say STDERR &quot;  -d (optional) prints FTP commands and responses&quot;;
   say STDERR &quot;  -p (optional) displays a progress bar as the file uploads&quot;;
   say STDERR &quot;  -a (optional) use active mode transfer&quot;;
   exit 2;
 }
 
 $remote = URI-&gt;new($remote);
 
 unless($remote-&gt;scheme eq 'ftp')
 {
   say STDERR &quot;only FTP URLs are supported&quot;;
   exit 2;
 }
 
 unless(defined $remote-&gt;password)
 {
   $remote-&gt;password(prompt('p', 'Password: ', '', ''));
   say '';
 }
 
 do {
   my $from = $remote-&gt;clone;
   $from-&gt;password(undef);
 
   say &quot;SRC: &quot;, $from;
 };
 
 my @path = split /\//, $remote-&gt;path;
 my $fn = pop @path;
 if(-e $fn)
 {
   say STDERR &quot;local file already exists&quot;;
   exit 2;
 }
 
 my $ftp = AnyEvent::FTP::Client-&gt;new( passive =&gt; $active ? 0 : 1 );
 
 $ftp-&gt;on_send(sub {
   my($cmd, $arguments) = @_;
   $arguments //= '';
   $arguments = 'XXXX' if $cmd eq 'PASS';
   say &quot;CLIENT: $cmd $arguments&quot;
     if $debug;
 });
 
 $ftp-&gt;on_each_response(sub {
   my $res = shift;
   if($debug)
   {
     say sprintf &quot;SERVER: [ %d ] %s&quot;, $res-&gt;code, $_ for @{ $res-&gt;message };
   }
 });
 
 $ftp-&gt;connect($remote-&gt;host, $remote-&gt;port)-&gt;recv;
 $ftp-&gt;login($remote-&gt;user, $remote-&gt;password)-&gt;recv;
 $ftp-&gt;type('I')-&gt;recv;
 
 $ftp-&gt;cwd(join '/', '', @path)-&gt;recv;
 
 my $remote_size;
 
 if($progress)
 {
   my $listing = $ftp-&gt;list($fn)-&gt;recv;
   foreach my $class (qw( File::Listing File::Listing::Ftpcopy ))
   {
     my $parsed_listing = eval qq{ use $class; ${class}::parse_dir(\$listing-&gt;[0]) };
     next if $@;
     my ($name, $type, $size, $mtime, $mode) = @{ $parsed_listing-&gt;[0] };
     $remote_size = $size;
     last;
   }
 
   if(defined $remote_size)
   {
   }
   else
   {
     say STDERR &quot;could not determine size of remote file, cannot provide progress bar&quot;;
     $progress = 0;
   }
 }
 
 open my $fh, '&gt;', $fn;
 
 my $xfer = $ftp-&gt;retr($fn);
 my $pb;
 my $count = 0;
 
 $xfer-&gt;on_open(sub {
   my $handle = shift;
   $pb = Term::ProgressBar-&gt;new({ count =&gt; $remote_size })
     if $progress;
   $handle-&gt;on_read(sub {
     $handle-&gt;push_read(sub {
       print $fh $_[0]{rbuf};
       $pb-&gt;update($count += length($_[0]{rbuf})) if $pb;
       $_[0]{rbuf} = '';
     });
   });
 });
 
 $xfer-&gt;recv;
 
 close $fh;
 
 $ftp-&gt;quit-&gt;recv;
</pre> <h3>fls.pl</h3>
<p>Here is a similar example, which does a directory listing on a FTP directory URL. If you use the &quot;-d&quot; option to see the FTP commands and their responses as they happen. You can use the &quot;-l&quot; option to see the long form of the file listing.</p>

<pre> use strict;
 use warnings;
 use 5.010;
 use URI;
 use AnyEvent::FTP::Client;
 use Term::Prompt qw( prompt );
 use Getopt::Long qw( GetOptions );
 
 my $debug = 0;
 my $method = 'nlst';
 
 GetOptions(
   'd' =&gt; \$debug,
   'l' =&gt; sub { $method = 'list' },
 );
 
 my $ftp = AnyEvent::FTP::Client-&gt;new;
 
 if($debug)
 {
   $ftp-&gt;on_send(sub {
     my($cmd, $arguments) = @_;
     $arguments //= '';
     $arguments = 'XXXX' if $cmd eq 'PASS';
     say &quot;CLIENT: $cmd $arguments&quot;;
   });
 
   $ftp-&gt;on_each_response(sub {
     my $res = shift;
     say sprintf &quot;SERVER: [ %d ] %s&quot;, $res-&gt;code, $_ for @{ $res-&gt;message };
   });
 
 }
 
 my $uri = shift;
 
 unless(defined $uri)
 {
   say STDERR &quot;usage: perl fls.pl URL\n&quot;;
   exit 2;
 }
 
 $uri = URI-&gt;new($uri);
 
 unless($uri-&gt;scheme eq 'ftp')
 {
   say STDERR &quot;only FTP URL accpeted&quot;;
   exit 2;
 }
 
 unless(defined $uri-&gt;password)
 {
   $uri-&gt;password(prompt('p', 'Password: ', '', ''));
   say '';
 }
 
 my $path = $uri-&gt;path;
 $uri-&gt;path('');
 
 $ftp-&gt;connect($uri);
 
 say $_ for @{ $ftp-&gt;$method($path)-&gt;recv };
</pre> <h3>fput.pl</h3>
<p>This script uploads a local file to the remote given a local filename and a remote FTP URL.</p>

<pre> #!/usr/bin/perl
 
 use strict;
 use warnings;
 use autodie;
 use 5.010;
 use AnyEvent::FTP::Client;
 use URI;
 use URI::file;
 use Term::ProgressBar;
 use Term::Prompt qw( prompt );
 use Getopt::Long qw( GetOptions );
 use Path::Class qw( file );
 
 my $debug = 0;
 my $progress = 0;
 my $active = 0;
 
 GetOptions(
   'd' =&gt; \$debug,
   'p' =&gt; \$progress,
   'a' =&gt; \$active,
 );
 
 my $local = shift;
 my $remote = shift;
 
 unless(defined $local &amp;&amp; defined $remote)
 {
   say STDERR &quot;usage: perl fput.pl [ -d | -p ] [ -a ] local remote&quot;;
   say STDERR &quot;  where local is a local file&quot;;
   say STDERR &quot;  and remote is a URL for a FTP server&quot;;
   say STDERR &quot;  -d (optional) prints FTP commands and responses&quot;;
   say STDERR &quot;  -p (optional) displays a progress bar as the file uploads&quot;;
   say STDERR &quot;  -a (optional) use an active transfer instead of passive&quot;;
   exit 2;
 }
 
 $local  = file($local);
 $remote = URI-&gt;new($remote);
 
 unless($remote-&gt;scheme eq 'ftp')
 {
   say STDERR &quot;only FTP URLs are supported&quot;;
   exit 2;
 }
 
 unless(defined $remote-&gt;password)
 {
   $remote-&gt;password(prompt('p', 'Password: ', '', ''));
   say '';
 }
 
 do {
   my $from = URI::file-&gt;new_abs($local);
   my $to = $remote-&gt;clone;
   $to-&gt;password(undef);
 
   say &quot;SRC: &quot;, $from;
   say &quot;DST: &quot;, $to;
 };
 
 my $ftp = AnyEvent::FTP::Client-&gt;new( passive =&gt; $active ? 0 : 1 );
 
 $ftp-&gt;on_send(sub {
   my($cmd, $arguments) = @_;
   $arguments //= '';
   $arguments = 'XXXX' if $cmd eq 'PASS';
   say &quot;CLIENT: $cmd $arguments&quot;
     if $debug;
 });
 
 $ftp-&gt;on_each_response(sub {
   my $res = shift;
   if($debug)
   {
     say sprintf &quot;SERVER: [ %d ] %s&quot;, $res-&gt;code, $_ for @{ $res-&gt;message };
   }
 });
 
 
 $ftp-&gt;connect($remote-&gt;host, $remote-&gt;port)-&gt;recv;
 $ftp-&gt;login($remote-&gt;user, $remote-&gt;password)-&gt;recv;
 $ftp-&gt;type('I')-&gt;recv;
 
 if(defined $remote-&gt;path)
 {
   $ftp-&gt;cwd($remote-&gt;path)-&gt;recv;
 }
 
 open my $fh, '&lt;', $local;
 binmode $fh;
 
 my $buffer;
 my $count;
 
 my $pb;
 
 my $xfer = $ftp-&gt;stor($local-&gt;basename);
 
 $xfer-&gt;on_open(sub {
   my $whandle = shift;
   $pb = Term::ProgressBar-&gt;new({ count =&gt; -s $fh })
     if $progress;
   $whandle-&gt;on_drain(sub {
     $pb-&gt;update($count) if $pb;
     my $ret = read $fh, $buffer, 1024 * 512;
     $count += $ret;
     if($ret &gt; 0)
     {
       $whandle-&gt;push_write($buffer);
     }
     else
     {
       $pb-&gt;update($count) if $pb;
       $whandle-&gt;push_shutdown;
       close $fh;
     }
   });
 });
 
 $xfer-&gt;recv;
 
 $ftp-&gt;quit-&gt;recv;
</pre> <h2>SEE ALSO</h2>
<ul> <li>AnyEvent::FTP</li> <li>AnyEvent::FTP::Server</li>
</ul> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
