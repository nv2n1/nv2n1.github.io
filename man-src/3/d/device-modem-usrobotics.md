---
title: "Device::Modem::UsRobotics(3)"
name: "device-modem-usrobotics"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-modem-usrobotics/"
description: "Device::Modem::UsRobotics – USR modems extensions to control self-mode"
---

<p>Device::Modem::UsRobotics – USR modems extensions to control self-mode</p> <h2>SYNOPSIS</h2>
<pre><code>  use Device::Modem::UsRobotics;
  my $modem = Device::Modem::UsRobotics-&gt;new( port =&gt; '/dev/ttyS1' );
  $modem-&gt;connect( baudrate =&gt; 9600 );
  my %info = $modem-&gt;messages_info();
  print "There are $info{unreleased_voice_msg} unread voice messages on $info{stored_voice_msg} total\n";
  print "There are $info{unreleased_fax_msg} unread fax messages on $info{stored_fax_msg} total\n";
  # Get details about message n. X
  my %msg = $modem-&gt;message_info(1);
        index type information attributes status day hour minute
        callerid page addresshigh addresslow checksum
  print 'This is a ', ($msg{type} == 2 ? 'voice' : 'fax'), 'message', "\n";
  print 'It came from no. ', $msg{callerid}, "\n";
  # ...
  # Now clear all messages
  $modem-&gt;clear_memory();</code></pre><h2>WARNING</h2>
<p>This module is not documented yet, and it is a rough work in progress. Until now, it correctly reads voice/fax messages information, but when saving voice messages to disk, sometimes they are incorrectly decoded.</p>
<p>So, if you need a working program, check out the good old TkUsr by Ludovic Drolez, unless you want to help develop Device::Modem::UsRobotics.</p> <h2>DOCS TO BE COMPLETED FROM NOW.....</h2>
<p>Yes, I'm a bad boy :-)</p> <h2>DESCRIPTION</h2>
<p>Bla Bla Bla...</p> <h2>METHODS</h2> <h3><b>clear_memory()</b></h3>
<p>Used to permanently clear the memory space of the modem. There are separate memory spaces, one for voice/fax messages and one for user settings. Examples:</p>

<pre>        $modem-&gt;clear_memory('user');     # or $modem-&gt;clear_memory(1)
    $modem-&gt;clear_memory('messages'); # or $modem-&gt;clear_memory(2)
</pre>
<p>To clear both, you can use:</p>

<pre>    $modem-&gt;clear_memory('all');      # or $modem-&gt;clear_memory(0);
</pre>
<p>Parameters:</p>
<dl> 
<dt>$memtype</dt> 
<dd>String or integer that selects the type of memory to be cleared, where 0 is for &quot;all&quot;, 1 is for &quot;user&quot; memory, 2 is for &quot;messages&quot; memory.</dd>
</dl> <h2>SUPPORT</h2>
<p>Please feel free to contact me at my e-mail address cosimo@cpan.org for any information, to resolve problems you can encounter with this module or for any kind of commercial support you may need.</p> <h2>AUTHOR</h2>
<p>Cosimo Streppone, cosimo@cpan.org</p> <h2>COPYRIGHT</h2>
<p>(C) 2004-2005 Cosimo Streppone, cosimo@cpan.org</p>
<p>This library is free software; you can only redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Device::Modem, perl</p>
