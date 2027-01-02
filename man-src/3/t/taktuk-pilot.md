---
title: "TakTuk::Pilot(3)"
name: "taktuk-pilot"
section: "3"
letter: "t"
url: "/docs/linux/man/3-taktuk-pilot/"
description: "TakTuk::Pilot – Perl module that ease \"taktuk(1)\" execution and related I/O management"
---

<p>TakTuk::Pilot – Perl module that ease &quot;taktuk(1)&quot; execution and related I/O management</p> <h2>SYNOPSIS</h2>
<pre><code>  use TakTuk::Pilot;
  
  our @line_counter;
  
  sub output_callback(%) {
      my %parameters = @_;
      my $field = $parameters{fields};
      my $rank = $field-&gt;{rank};
      my $argument = $parameters{argument};
  
      $argument-&gt;[$rank] = 1 unless defined($argument-&gt;[$rank]);
      print "$field-&gt;{host}-$rank : ".
            "$argument-&gt;[$rank] &gt; $field-&gt;{line}\n";
      $argument-&gt;[$rank]++;
  }
  
  sub user_input_callback(%) {
      my %parameters = @_;
      my $taktuk = $parameters{taktuk};
      my $descriptor = $parameters{filehandle};
      my $buffer;
  
      my $result = sysread($descriptor, $buffer, 1024);
      warn "Read error $!" if not defined($result);
      # basic parsing, we assume input is buffered on a line basis
      chomp($buffer);
  
      if (length($buffer)) {
          print "Executing $buffer\n";
          $taktuk-&gt;send_command("broadcast exec [ $buffer ]");
      }
      if (not $result) {
          print "Terminating\n";
          $taktuk-&gt;remove_descriptor(type=&gt;'read',
                                     filehandle=&gt;$descriptor);
          $taktuk-&gt;send_termination();
      }
  }
  
  die "This script requires as arguments hostnames to contact\n"
      unless scalar(@ARGV);
  
  my $taktuk = TakTuk::Pilot-&gt;new();
  $taktuk-&gt;add_callback(callback=&gt;\&amp;output_callback, stream=&gt;'output',
                        argument=&gt;\@line_counter,
                        fields=&gt;['host', 'rank', 'line']);
  $taktuk-&gt;add_descriptor(type=&gt;'read', filehandle=&gt;\*STDIN,
                          callback=&gt;\&amp;user_input_callback);
  $taktuk-&gt;run(command=&gt;"taktuk -s -m ".join(" -m ", @ARGV));</code></pre><h2>DESCRIPTION</h2>
<p>The TakTuk::Pilot Perl module ease the use of <b>TakTuk</b> from within a Perl program (see taktuk(1) for a detailed description of <b>TakTuk</b>). It transparently manages I/O exchanges as well as <b>TakTuk</b> data demultiplexing and decoding.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new</b><b>()</b></dt> 
<dd>Creates a new <b>TakTuk</b> object on which the following method can be called.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>add_callback(%)</b></dt> 
<dd>Adds a callback function associated to some <b>TakTuk</b> output stream to the calling <b>TakTuk</b> object. This callback function will be called by <b>TakTuk::Pilot</b> for each batch of output data incoming from the related stream. The hash passed as argument to this function call may contain the following fields:  <pre>  callback =&gt; reference to the callback fonction (mandatory)
  stream   =&gt; stream related to this callback, might be
              'default' (mandatory)
  fields   =&gt; reference to an array of fields names relevant
              to the user
  argument =&gt; scalar that should be passed to each callback
              function call
    </pre> <p>The callback function should accept a hash as argument. This hash will be populated with the following fields :</p>  <pre>  taktuk   =&gt; reference to the taktuk object calling this
              callback
  argument =&gt; scalar given at callback addition or undef
  stream   =&gt; stream on which output data came
  fields   =&gt; reference to a hash containing a
              fieldname/value pair for each field requested
              upon callback addition
    </pre> </dd> 
<dt><b>send_command($)</b></dt> 
<dd>Sends to the calling <b>TakTuk</b> object the command passed as argument. Note that if the <b>TakTuk</b> object is not running, this command will be buffered and executed upon run.</dd> 
<dt><b>send_termination</b><b>()</b></dt> 
<dd>Sends to the calling <b>TakTuk</b> object a termination command. As for &quot;send_command&quot;, if the <b>TakTuk</b> object is not running, this command will be issued upon run.</dd> 
<dt><b>run(%)</b></dt> 
<dd>Runs <b>TakTuk</b>, executing pending commands and waiting for <b>TakTuk</b> output. Note that this function is blocking: it waits for <b>TakTuk</b> outputs, possibly calls related callback functions and returns when <b>TakTuk</b> terminates. Thus, all <b>TakTuk</b> commands should be given either before calling &quot;run&quot; or within a callback function. <p>This commands takes a hash as argument that may contain the following fields:</p>  <pre>  command =&gt; TakTuk command line to be executed
  timeout =&gt; optional timeout on the wait for TakTuk output
    </pre> <p>Upon occurrence of the timeout (if one has been given), &quot;run&quot; will returns an &quot;ETMOUT&quot; error code. Note the in this case <b>TakTuk</b> execution will not be terminated and should be resumed at some point by calling &quot;continue&quot;.</p> </dd> 
<dt><b>continue</b><b>()</b></dt> 
<dd>Resumes a <b>TakTuk</b> execution interrupted by timeout occurrence.</dd> 
<dt><b>add_descriptor(%)</b></dt> 
<dd>Because the call to &quot;run&quot; is blocking, waiting for <b>TakTuk</b> output, it might be interesting to let the &quot;TakTuk::Pilot&quot; module monitor I/O occurrence related to other file descriptors. This is the intent of &quot;add_descriptor&quot;. This function takes a hash as parameter in which the following fields might be defined:  <pre>  type       =&gt; 'read', 'write' or 'exception', this is the
                type of I/O possibilities that should be
                monitored on the descriptor, as in select
                system call (mandatory).
  filehandle =&gt; file descriptor to monitor (mandatory).
  callback   =&gt; reference to the callback function that
                should be called when I/O is possible on the
                file descriptor.
  argument   =&gt; optional scalar value that will be passed
                with each call to the callback function
    </pre> <p>The callback function should also accept a hash as an argument in which the following fields will be defined:</p>  <pre>  taktuk     =&gt; reference to the TakTuk object from which
                the function was called.
  type       =&gt; type of I/O occurring (as in add_callback)
  filehandle =&gt; the related file descriptor. Notice that the
                user is in charge of performing the I/O
                operation itself (sysread or syswrite).
                Notice also that, because of the use of a
                select in TakTuk::Pilot, the use of buffered
                I/O on this descriptor is strongly discouraged
  argument   =&gt; the argument that was given to add_descriptor
    </pre> </dd> 
<dt><b>remove_descriptor(%)</b></dt> 
<dd>Function that should be called to remove from the <b>TakTuk</b> object a descriptor previously added with &quot;add_descriptor&quot;. It takes a hash as argument in which the following fields may be defined:  <pre>  type       =&gt; type of I/O (see add_descriptor)
  filehandle =&gt; file descriptor to remove
    </pre> </dd> 
<dt><b>quiet</b><b>() / verbose</b><b>()</b></dt> 
<dd>Change verbosity of &quot;TakTuk::Pilot&quot; on STDOUT (default is quiet). Should not be called when <b>TakTuk</b> is running.</dd> 
<dt><b>create_session</b><b>()</b></dt> 
<dd>Call &quot;setsid&quot; in the <b>TakTuk</b> process created by &quot;run&quot;. The main purpose of this call is to prevent <b>TakTuk</b> from receiving signals sent to the process group to which the pilot belong. Should not be called when <b>TakTuk</b> is running.</dd> 
<dt><b>pid</b><b>()</b></dt> 
<dd>Returns the pid of the process spawned to run <b>TakTuk</b>. Should only be called when <b>TakTuk</b> is running.</dd> 
<dt><b>error_msg($)</b></dt> 
<dd>Static function. Returns a character string that corresponds to the error code given as argument. The error code should be one of the values returned by other &quot;TakTuk::Pilot&quot; functions (&quot;add_callback&quot;, &quot;send_command&quot;, &quot;send_termination&quot;, ...).</dd>
</dl> <h2>ERRORS</h2>
<p>When an error occur in one of these functions, it returns a non nul numeric error code. This code can take one of the following values:</p>
<dl> 
<dt><b>TakTuk::Pilot::EARGCM</b></dt> 
<dd>Field 'command' is missing in a call to &quot;run&quot;.</dd> 
<dt><b>TakTuk::Pilot::EARGCB</b></dt> 
<dd>Field 'callback' is missing in a call to &quot;add_callback&quot; or &quot;add_descriptor&quot;.</dd> 
<dt><b>TakTuk::Pilot::EARGFH</b></dt> 
<dd>Field 'filehandle' is missing in a call to &quot;add_descriptor&quot; or &quot;remove_descriptor&quot;.</dd> 
<dt><b>TakTuk::Pilot::EARGTP</b></dt> 
<dd>Field 'type' is missing in a call to &quot;add_descriptor&quot; or &quot;remove_descriptor&quot;.</dd> 
<dt><b>TakTuk::Pilot::ETMOUT</b></dt> 
<dd>A timeout occurred in a call to &quot;run&quot;.</dd> 
<dt><b>TakTuk::Pilot::ETKTRN</b></dt> 
<dd><b>TakTuk</b> is alredy running but &quot;run&quot;, &quot;verbose&quot; or &quot;quiet&quot; has been called.</dd> 
<dt><b>TakTuk::Pilot::ETKTNR</b></dt> 
<dd><b>TakTuk</b> is not running but &quot;continue&quot; has been called.</dd> 
<dt><b>TakTuk::Pilot::ESPIPE</b></dt> 
<dd>A call to &quot;pipe&quot; failed in &quot;TakTuk::Pilot&quot; (the error should be in $!).</dd> 
<dt><b>TakTuk::Pilot::ESFORK</b></dt> 
<dd>A call to &quot;fork&quot; failed in &quot;TakTuk::Pilot&quot; (the error should be in $!).</dd> 
<dt><b>TakTuk::Pilot::ESCLOS</b></dt> 
<dd>A call to &quot;close&quot; failed in &quot;TakTuk::Pilot&quot; (the error should be in $!).</dd> 
<dt><b>TakTuk::Pilot::ESELEC</b></dt> 
<dd>A call to &quot;select&quot; failed in &quot;TakTuk::Pilot&quot; (the error should be in $!).</dd> 
<dt><b>TakTuk::Pilot::ETPBUG</b></dt> 
<dd>Internal bug detected in &quot;TakTuk::Pilot&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tatkuk(1), taktukcomm(3), TakTuk(3)</p> <h2>AUTHOR</h2>
<p>The original concept of <b>TakTuk</b> has been proposed by Cyrille Martin in his PhD thesis. People involved in this work include Jacques Briat, Olivier Richard, Thierry Gautier and Guillaume Huard.</p>
<p>The author of the version 3 (perl version) and current maintainer of the package is Guillaume Huard.</p> <h2>COPYRIGHT</h2>
<p>The &quot;TakTuk&quot; communication interface library is provided under the terms of the GNU General Public License version 2 or later.</p>
