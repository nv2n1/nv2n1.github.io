---
title: "TakTuk(3)"
name: "taktuk"
section: "3"
letter: "t"
url: "/docs/linux/man/3-taktuk/"
description: "TakTuk – Perl module that provides an interface to \"taktuk(1)\" communication facilities"
---

<p>TakTuk – Perl module that provides an interface to &quot;taktuk(1)&quot; communication facilities</p> <h2>SYNOPSIS</h2>
<pre><code>  use TakTuk;
  
  my $rank = TakTuk::get('rank');
  my $count = TakTuk::get('count');
  
  print "I'm process $rank among $count\n";
  
  if ($rank &gt; 1) {
      my ($from, $message) = TakTuk::recv();
      if (not defined($message)) {
          print "Trying to recv: ",
                TakTuk::error_msg($TakTuk::error), "\n";
      } else {
          print "$rank received $message from $from\n";
      }
  }
  
  sleep 1;
  my $next = $rank+1;
  $next = 1 if ($next &gt; $count);
  if (not TakTuk::send(to=&gt;$next, body=&gt;"[Salut numero $rank]")) {
      print "Trying to send to $next: ",
            TakTuk::error_msg($TakTuk::error), "\n";
  }
  
  if ($rank == 1) {
      my ($from, $message) = TakTuk::recv(timeout=&gt;5);
      if (not defined($message)) {
          print "Trying to recv :",
                TakTuk::error_msg($TakTuk::error), "\n";
      } else {
          print "$rank received $message from $from\n";
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TakTuk</b> communication layer Perl interface provides a way for programs executed using the taktuk(1) command to exchange data. It is based on a simple send/receive model using multicast-like sends and optionally timeouted receives. This is only designed to be a control facility, in particular this is not a high performance communication library.</p>
<p>The Perl communication interface for <b>TakTuk</b> is made of functions that can be called by scripts executed using the &quot;taktuk_perl&quot; command of the <b>TakTuk</b> engine (preferred way, less installation requirements on remote machines) or using the <b>TakTuk</b> Perl module provided with the <b>TakTuk</b> distribution. These functions are:</p>
<dl> 
<dt><b>TakTuk::get($)</b></dt> 
<dd>gets some information from <b>TakTuk</b>. Currently available information includes 'target', 'rank', 'count', 'father', 'child_min' and 'child_max'. This is a better way to get this information than environment variables as its takes into account renumbering that might occur after process spawn.</dd> 
<dt><b>TakTuk::send(%)</b></dt> 
<dd>sends a scalar to a single peer or a set specification (see taktuk(1) for information about set specifications). The two mandatory fields in the arguments are &quot;to&quot; (with a set specification) and &quot;body&quot;. Optionally, a field &quot;target&quot; might be given. Returns an undefined value upon error.</dd> 
<dt><b>TakTuk::recv(%)</b></dt> 
<dd>blocks until the reception of a message. Returns a list of two elements: the logical number of the source of the message and the message itself. Accepts an optional &quot;timeout&quot; argument with a numeric value. Returns an empty list upon error.</dd>
</dl>
<p>When an error occur, all these functions set the variable $TakTuk::error to the numeric code of the error that occurred. A textual description of the error is provided by the function TakTuk::error_msg($) that takes the error code as an argument.</p>
<p>Error codes are the following :</p>
<dl> 
<dt>TakTuk::ESWRIT</dt> 
<dd>a call to &quot;TakTuk::syswrite&quot; failed. This is due to a &quot;syswrite&quot; error different than &quot;EAGAIN&quot;. The code should be accessible using $!.</dd> 
<dt>TakTuk::EFCLSD</dt> 
<dd>the communication channel to the <b>TakTuk</b> engine has been closed. This typically occur when shutting down the logical network (using Ctrl-C on root node for instance).</dd> 
<dt>TakTuk::ESREAD (&quot;TakTuk::recv&quot; only)</dt> 
<dd>a call to &quot;sysread&quot; failed (the code should be accessible using $!).</dd> 
<dt>TakTuk::EARGTO (&quot;TakTuk::send&quot; only)</dt> 
<dd>&quot;to&quot; field missing in the arguments.</dd> 
<dt>TakTuk::EARGBD (&quot;TakTuk::send&quot; only)</dt> 
<dd>&quot;body&quot; field missing in the arguments.</dd> 
<dt>TakTuk::ETMOUT (&quot;TakTuk::recv&quot; only)</dt> 
<dd>The call to &quot;TakTuk::recv&quot; timeouted. This only occur when giving a &quot;timeout&quot; field as &quot;TakTuk::recv&quot; argument.</dd>
</dl>
<p>Finally, the <b>TakTuk</b> Perl module defines some constants which value match the different states reported by the stream &quot;state&quot; (see taktuk(1) for details about this stream). These constant are the following:</p>

<pre>  TakTuk::TAKTUK_READY
  TakTuk::TAKTUK_NUMBERED
  TakTuk::TAKTUK_TERMINATED
  TakTuk::CONNECTION_FAILED
  TakTuk::CONNECTION_INITIALIZED
  TakTuk::CONNECTION_LOST
  TakTuk::COMMAND_STARTED
  TakTuk::COMMAND_FAILED
  TakTuk::COMMAND_TERMINATED
  TakTuk::UPDATE_FAILED
  TakTuk::PIPE_STARTED
  TakTuk::PIPE_FAILED
  TakTuk::PIPE_TERMINATED
  TakTuk::FILE_RECEPTION_STARTED
  TakTuk::FILE_RECEPTION_FAILED
  TakTuk::FILE_RECEPTION_TERMINATED
  TakTuk::FILE_SEND_FAILED
  TakTuk::INVALID_TARGET
  TakTuk::NO_TARGET
  TakTuk::MESSAGE_DELIVERED
  TakTuk::INVALID_DESTINATION
  TakTuk::UNAVAILABLE_DESTINATION
</pre> <h2>SEE ALSO</h2>
<p>tatkuk(1), taktukcomm(3), TakTuk::Pilot(3)</p> <h2>AUTHOR</h2>
<p>The original concept of <b>TakTuk</b> has been proposed by Cyrille Martin in his PhD thesis. People involved in this work include Jacques Briat, Olivier Richard, Thierry Gautier and Guillaume Huard.</p>
<p>The author of the version 3 (perl version) and current maintainer of the package is Guillaume Huard.</p> <h2>COPYRIGHT</h2>
<p>The &quot;TakTuk&quot; communication interface library is provided under the terms of the GNU General Public License version 2 or later.</p>
