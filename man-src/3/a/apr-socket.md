---
title: "APR::Socket(3)"
name: "apr-socket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-socket/"
description: "APR::Socket – Perl API for APR sockets"
---

<p>APR::Socket – Perl API for APR sockets</p> <h2>Synopsis</h2>
<pre><code>  use APR::Socket ();
  
  ### set the socket to the blocking mode if it isn't already
  ### and read in the loop and echo it back
  use APR::Const -compile =&gt; qw(SO_NONBLOCK);
  if ($sock-&gt;opt_get(APR::Const::SO_NONBLOCK)) {
      $sock-&gt;opt_set(APR::Const::SO_NONBLOCK =&gt; 0);
  }
  # read from/write to the socket (w/o handling possible failures)
  my $wanted = 1024;
  while ($sock-&gt;recv(my $buff, $wanted)) {
      $sock-&gt;send($buff);
  }
  ### get/set IO timeout and try to read some data
  use APR::Const -compile =&gt; qw(TIMEUP);
  # timeout is in usecs!
  my $timeout = $sock-&gt;timeout_get();
  if ($timeout &lt; 10_000_000) {
      $sock-&gt;timeout_set(20_000_000); # 20 secs
  }
  # now read, while handling timeouts
  my $wanted = 1024;
  my $buff;
  my $rlen = eval { $sock-&gt;recv($buff, $wanted) };
  if ($@ &amp;&amp; ref $@ &amp;&amp; $@ == APR::Const::TIMEUP) {
      # timeout, do something, e.g.
      warn "timed out, will try again later";
  }
  else {
      warn "asked for $wanted bytes, read $rlen bytes\n";
      # do something with the data
  }
  # non-blocking io poll
  $sock-&gt;opt_set(APR::Const::SO_NONBLOCK =&gt; 1);
  my $rc = $sock-&gt;poll($c-&gt;pool, 1_000_000, APR::Const::POLLIN);
  if ($rc == APR::Const::SUCCESS) {
      # read the data
  }
  else {
      # handle the condition
  }
  # fetch the operating level socket
  my $fd=$sock-&gt;fileno;</code></pre><h2>Description</h2>
<p>&quot;APR::Socket&quot; provides the Perl interface to APR sockets.</p> <h2>API</h2>
<p>&quot;APR::Socket&quot; provides the following methods:</p> <h3>&quot;fileno&quot;</h3>
<p>Get the operating system socket, the file descriptor on UNIX.</p>

<pre>  $fd = $sock-&gt;fileno;
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket</dd> 
<dt>ret: $fd ( integer )</dt> 
<dd>The OS-level file descriptor.</dd> 
<dt>since: 2.0.5 (not implemented on Windows)</dt> 

</dl> <h3>&quot;opt_get&quot;</h3>
<p>Query socket options for the specified socket</p>

<pre>  $val = $sock-&gt;opt_get($opt);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>the socket object to query</dd> 
<dt>arg1: $opt ( &quot;APR::Const constant&quot; )</dt> 
<dd>the socket option we would like to configure. Here are the available socket options.</dd> 
<dt>ret: $val ( integer )</dt> 
<dd>the currently set value for the socket option you've queried for</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples can be found in the socket options constants section. For example setting the IO to the blocking mode.</p> <h3>&quot;opt_set&quot;</h3>
<p>Setup socket options for the specified socket</p>

<pre>  $sock-&gt;opt_set($opt, $val);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; object )</dt> 
<dd>the socket object to set up.</dd> 
<dt>arg1: $opt ( &quot;APR::Const&quot; constant )</dt> 
<dd>the socket option we would like to configure. Here are the available socket options.</dd> 
<dt>arg2: $val ( integer )</dt> 
<dd>value for the option. Refer to the socket options section to learn about the expected values.</dd> 
<dt>ret: no return value</dt> 
 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples can be found in the socket options constants section. For example setting the IO to the blocking mode.</p> <h3>&quot;poll&quot;</h3>
<p>Poll the socket for events:</p>

<pre>    $rc = $sock-&gt;poll($pool, $timeout, $events);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to poll</dd> 
<dt>arg1: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>usually &quot;$c-&gt;pool&quot;.</dd> 
<dt>arg2: $timeout ( integer )</dt> 
<dd>The amount of time to wait (in milliseconds) for the specified events to occur.</dd> 
<dt>arg3: $events ( &quot;APR::Const :poll constants&quot; )</dt> 
<dd>The events for which to wait. <p>For example use &quot;APR::Const::POLLIN&quot; to wait for incoming data to be available, &quot;APR::Const::POLLOUT&quot; to wait until it's possible to write data to the socket and &quot;APR::Const::POLLPRI&quot; to wait for priority data to become available.</p> </dd> 
<dt>ret: $rc ( &quot;APR::Const constant&quot; )</dt> 
<dd>If &quot;APR::Const::SUCCESS&quot; is received than the polling was successful. If not -- the error code is returned, which can be converted to the error string with help of &quot;APR::Error::strerror&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example poll a non-blocking socket up to 1 second when reading data from the client:</p>

<pre>  use APR::Socket ();
  use APR::Connection ();
  use APR::Error ();
  
  use APR::Const -compile =&gt; qw(SO_NONBLOCK POLLIN SUCCESS TIMEUP);
  
  $sock-&gt;opt_set(APR::Const::SO_NONBLOCK =&gt; 1);
  
  my $rc = $sock-&gt;poll($c-&gt;pool, 1_000_000, APR::Const::POLLIN);
  if ($rc == APR::Const::SUCCESS) {
      # Data is waiting on the socket to be read.
      # $sock-&gt;recv(my $buf, BUFF_LEN)
  }
  elsif ($rc == APR::Const::TIMEUP) {
      # One second elapsed and still there is no data waiting to be
      # read. for example could try again.
  }
  else {
      die &quot;poll error: &quot; . APR::Error::strerror($rc);
  }
</pre> <h3>&quot;recv&quot;</h3>
<p>Read incoming data from the socket</p>

<pre>  $len = $sock-&gt;recv($buffer, $wanted);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::SockAddr object&quot; object )</dt> 
<dd>The socket to read from</dd> 
<dt>arg1: $buffer ( SCALAR )</dt> 
<dd>The buffer to fill. All previous data will be lost.</dd> 
<dt>arg2: $wanted ( int )</dt> 
<dd>How many bytes to attempt to read.</dd> 
<dt>ret: $len ( number )</dt> 
<dd>How many bytes were actually read. <p>$buffer gets populated with the string that is read. It will contain an empty string if there was nothing to read.</p> </dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
<dd>If you get the '(11) Resource temporarily unavailable' error (exception &quot;APR::Const::EAGAIN&quot;) (or another equivalent, which might be different on non-POSIX systems), then you didn't ensure that the socket is in a blocking IO mode before using it. Note that you should use &quot;APR::Status::is_EAGAIN&quot; to perform this check (since different error codes may be returned for the same event on different OSes). For example if the socket is set to the non-blocking mode and there is no data right away, you may get this exception thrown. So here is how to check for it and retry a few times after short delays:  <pre>  use APR::Status ();
  $sock-&gt;opt_set(APR::Const::SO_NONBLOCK, 1);
  # ....
  my $tries = 0;
  my $buffer;
  RETRY: my $rlen = eval { $socket-&gt;recv($buffer, SIZE) };
  if ($@)
      die $@ unless ref $@ &amp;&amp; APR::Status::is_EAGAIN($@);
      if ($tries++ &lt; 3) {
          # sleep 250msec
          select undef, undef, undef, 0.25;
          goto RETRY;
      }
      else {
          # do something else
      }
  }
  warn &quot;read $rlen bytes\n&quot;
    </pre> <p>If timeout was set via &quot;timeout_set|/C_timeout_set_&quot;, you may need to catch the &quot;APR::Const::TIMEUP&quot; exception. For example:</p>  <pre>  use APR::Const -compile =&gt; qw(TIMEUP);
  $sock-&gt;timeout_set(1_000_000); # 1 sec
  my $buffer;
  eval { $sock-&gt;recv($buffer, $wanted) };
  if ($@ &amp;&amp; $@ == APR::Const::TIMEUP) {
      # timeout, do something, e.g.
  }
    </pre> <p>If not handled -- you may get the error '70007: The timeout specified has expired'.</p> <p>Another error condition that may occur is the '(104) Connection reset by peer' error, which is up to your application logic to decide whether it's an error or not. This error usually happens when the client aborts the connection.</p>  <pre>  use APR::Const -compile =&gt; qw(ECONNABORTED);
  my $buffer;
  eval { $sock-&gt;recv($buffer, $wanted) };
  if ($@ == APR::Const::ECONNABORTED) {
      # ignore it or deal with it
  }
    </pre> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Here is the quick prototype example, which doesn't handle any errors (mod_perl will do that for you):</p>

<pre>  use APR::Socket ();
  
  # set the socket to the blocking mode if it isn't already
  use APR::Const -compile =&gt; qw(SO_NONBLOCK);
  if ($sock-&gt;opt_get(APR::Const::SO_NONBLOCK)) {
      $sock-&gt;opt_set(APR::Const::SO_NONBLOCK =&gt; 0);
  }
  # read from/write to the socket (w/o handling possible failures)
  my $wanted = 1024;
  while ($sock-&gt;recv(my $buffer, $wanted)) {
      $sock-&gt;send($buffer);
  }
</pre>
<p>If you want to handle errors by yourself, the loop may look like:</p>

<pre>  use APR::Const -compile =&gt; qw(ECONNABORTED);
  # ...
  while (1) {
      my $buf;
      my $len = eval { $sock-&gt;recv($buf, $wanted) };
      if ($@) {
          # handle the error, e.g. to ignore aborted connections but
          # rethrow any other errors:
          if ($@ == APR::Const::ECONNABORTED) {
              # ignore
              last;
          }
          else {
              die $@; # retrow
          }
      }
  
      if ($len) {
          $sock-&gt;send($buffer);
      }
      else {
          last;
      }
  }
</pre> <h3>&quot;send&quot;</h3>
<p>Write data to the socket</p>

<pre>  $wlen = $sock-&gt;send($buf, $opt_len);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to write to</dd> 
<dt>arg1: $buf ( scalar )</dt> 
<dd>The data to send</dd> 
<dt>opt arg2: $opt_len ( int )</dt> 
<dd>There is no need to pass this argument, unless you want to send less data than contained in $buf.</dd> 
<dt>ret: $wlen ( integer )</dt> 
<dd>How many bytes were sent</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For examples see the &quot;recv&quot; item.</p> <h3>&quot;timeout_get&quot;</h3>
<p>Get socket timeout settings</p>

<pre>  $usecs = $sock-&gt;timeout_get();
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to set up.</dd> 
<dt>ret: $usecs ( number)</dt> 
<dd>Currently set timeout in microseconds (and also the blocking IO behavior). See (&quot;APR::timeout_set&quot;) for possible values and their meaning.</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;timeout_set&quot;</h3>
<p>Setup socket timeout.</p>

<pre>  $sock-&gt;timeout_set($usecs);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to set up.</dd> 
<dt>arg1: $usecs ( number )</dt> 
<dd>Value for the timeout in microseconds and also the blocking IO behavior. <p>The possible values are:</p> </dd>
</dl> <dl> 
<dt>t &gt; 0</dt> 
<dd>send() and recv() throw (&quot;APR::Const::TIMEUP&quot; exception) if specified time elapses with no data sent or received. <p>Notice that the positive value is in micro seconds. So if you want to set the timeout for 5 seconds, the value should be: 5_000_000.</p> <p>This mode sets the socket into a non-blocking IO mode.</p> </dd> 
<dt>t == 0</dt> 
<dd>send() and recv() calls never block.</dd> 
<dt>t &lt; 0</dt> 
<dd>send() and recv() calls block. <p>Usually just -1 is used for this case, but any negative value will do.</p> <p>This mode sets the socket into a blocking IO mode.</p> </dd> 
<dt>ret: no return value</dt> 

</dl> 
<dl> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h2>Unsupported API</h2>
<p>&quot;APR::Socket&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;bind&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Bind the socket to its associated port</p>

<pre>  $ret = $sock-&gt;bind($sa);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to bind</dd> 
<dt>arg1: $sa ( &quot;APR::SockAddr object&quot; )</dt> 
<dd>The socket address to bind to</dd> 
<dt>ret: $ret ( integer )</dt> 
 
<dt>since: subject to change</dt> 

</dl>
<p>This may be where we will find out if there is any other process using the selected port.</p> <h3>&quot;close&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Close a socket.</p>

<pre>  $ret = $sock-&gt;close();
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to close</dd> 
<dt>ret: $ret ( integer )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;connect&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Issue a connection request to a socket either on the same machine or a different one.</p>

<pre>  $ret = $sock-&gt;connect($sa);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket we wish to use for our side of the connection</dd> 
<dt>arg1: $sa ( &quot;APR::SockAddr object&quot; )</dt> 
<dd>The address of the machine we wish to connect to. If NULL, APR assumes that the sockaddr_in in the apr_socket is completely filled out.</dd> 
<dt>ret: $ret ( integer )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;listen&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Listen to a bound socket for connections.</p>

<pre>  $ret = $sock-&gt;listen($backlog);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to listen on</dd> 
<dt>arg1: $backlog ( integer )</dt> 
<dd>The number of outstanding connections allowed in the sockets listen queue. If this value is less than zero, the listen queue size is set to zero.</dd> 
<dt>ret: $ret ( integer )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;recvfrom&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>

<pre>  $ret = $from-&gt;recvfrom($sock, $flags, $buf, $len);
</pre>
<dl> 
<dt>obj: $from ( &quot;APR::SockAddr object&quot; )</dt> 
<dd>The apr_sockaddr_t to fill in the recipient info</dd> 
<dt>arg1: $sock ( &quot;APR::SockAddr object&quot; )</dt> 
<dd>The socket to use</dd> 
<dt>arg2: $flags ( integer )</dt> 
<dd>The flags to use</dd> 
<dt>arg3: $buf ( integer )</dt> 
<dd>The buffer to use</dd> 
<dt>arg4: $len ( string )</dt> 
<dd>The length of the available buffer</dd> 
<dt>ret: $ret ( integer )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;sendto&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>

<pre>  $ret = $sock-&gt;sendto($where, $flags, $buf, $len);
</pre>
<dl> 
<dt>obj: $sock ( &quot;APR::Socket object&quot; )</dt> 
<dd>The socket to send from</dd> 
<dt>arg1: $where ( &quot;APR::Socket object&quot; )</dt> 
<dd>The apr_sockaddr_t describing where to send the data</dd> 
<dt>arg2: $flags ( integer )</dt> 
<dd>The flags to use</dd> 
<dt>arg3: $buf ( scalar )</dt> 
<dd>The data to send</dd> 
<dt>arg4: $len ( string )</dt> 
<dd>The length of the data to send</dd> 
<dt>ret: $ret ( integer )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
