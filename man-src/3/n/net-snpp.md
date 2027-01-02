---
title: "Net::SNPP(3)"
name: "net-snpp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-snpp/"
description: "Net::SNPP – Simple Network Pager Protocol Client"
---

<p>Net::SNPP – Simple Network Pager Protocol Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SNPP;
    # Constructors
    $snpp = Net::SNPP-&gt;new('snpphost');
    $snpp = Net::SNPP-&gt;new('snpphost', Timeout =&gt; 60);</code></pre><h2>NOTE</h2>
<p>This module is in a maintenance mode, as I no longer have significant access to SNPP servers to test with. However, to the best of the present maintainer's knowledge, the module works just fine and has been used in many a production environment.</p> <h2>DESCRIPTION</h2>
<p>This module implements a client interface to the SNPP protocol, enabling a perl5 application to talk to SNPP servers. This documentation assumes that you are familiar with the SNPP protocol described in RFC1861.</p>
<p>A new Net::SNPP object must be created with the <i>new</i> method. Once this has been done, all SNPP commands are accessed through this object.</p> <h2>EXAMPLES</h2>
<p>This example will send a pager message in one hour saying &quot;Your lunch is ready&quot;</p>

<pre>    #!/usr/local/bin/perl -w
    use Net::SNPP;
    $snpp = Net::SNPP-&gt;new('snpphost');
    $snpp-&gt;send( Pager   =&gt; $some_pager_number,
                 Message =&gt; &quot;Your lunch is ready&quot;,
                 Alert   =&gt; 1,
                 Hold    =&gt; time + 3600, # lunch ready in 1 hour :-)
               ) || die $snpp-&gt;message;
    $snpp-&gt;quit;
</pre> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ HOST, ] [ OPTIONS ] )</dt> 
<dd>This is the constructor for a new Net::SNPP object. &quot;HOST&quot; is the name of the remote host to which a SNPP connection is required. <p>If &quot;HOST&quot; is not given, then the &quot;SNPP_Host&quot; specified in &quot;Net::Config&quot; will be used.</p> <p>&quot;OPTIONS&quot; are passed in a hash like fashion, using key and value pairs. Possible options are:</p> <p><b>Timeout</b> - Maximum time, in seconds, to wait for a response from the SNPP server (default: 120)</p> <p><b>Debug</b> - Enable debugging information</p> <p>Example:</p>  <pre>    $snpp = Net::SNPP-&gt;new('snpphost', 
                           Debug =&gt; 1,    
                           );
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>Unless otherwise stated all methods return either a <i>true</i> or <i>false</i> value, with <i>true</i> meaning that the operation was a success. When a method states that it returns a value, failure will be returned as <i>undef</i> or an empty list.</p>
<dl> 
<dt>reset ()</dt> 
 
<dt>help ()</dt> 
<dd>Request help text from the server. Returns the text or undef upon failure</dd> 
<dt>quit ()</dt> 
<dd>Send the QUIT command to the remote SNPP server and close the socket connection.</dd> 
<dt>site ( CMD )</dt> 
<dd>Send a SITE command to the remote SNPP server. <b>site()</b> take a single argument which is the command string to send to the SNPP server.</dd> 
<dt>ping ( PAGER_ID )</dt> 
<dd>Determine if the remote SNPP server is able to contact a given pager ID. (Level 3 command)</dd> 
<dt>noqueue ()</dt> 
<dd>Instruct the SNPP server not to queue the two-way request. (Level 3 command)</dd> 
<dt>expire_time ( HOURS )</dt> 
<dd>Cause the paging request to be canceled if it has not been sent in the specified number of hours. (Level 3 command)</dd> 
<dt>read_ack ( TRUEFALSE )</dt> 
<dd>Enable and disable the read acknowledgement notification sent by the pager. (Level 3 command)</dd> 
<dt>reply_type ( TYPE_CODE )</dt> 
<dd>Change the type of reply that the page will send back. Valid options are: NONE, YESNO, SIMREPLY, MULTICHOICE, and TEXT. (Level 3 command)</dd> 
<dt>message_response ( INT TEXT ) (Level 3)</dt> 
<dd>Create message responses to deliver with the message. INT is a 2-byte number. The total number of definable responses may be limited by your server. Some server may need you to call <b>reply_type()</b> before specifying responses.</dd> 
<dt>message_status ( MSGID MSGID ) (Level 3)</dt> 
<dd>Get the message status from the remote server. Use the Message_Tag and Pass_Code from <b>send_two_way()</b> as the arguments to this method, and if your server supports it, you should be able to retrieve the status of a 2-way message. An array/arraref is returned with the following 5 elements: <br/> [0] Sequence <br/> [1] Date&amp;Time <br/> [2] +/- GMT (if provided by server) <br/> [3] server-specific response text <br/> [4] numeric response code from server (i.e. 860 or 960)</dd> 
<dt>send_two_way () (Level 3)</dt> 
<dd>Use this method instead of <b>send()</b> when working in Level 3 of the SNPP protocol. Before using this method, you have to build up your page using the other methods in the module, then use this at the very end to &quot;submit&quot; your page. An array/arrayref will be returned with the following 4 elements: <br/> [0] Message_Tag <br/> [1] Pass_Code <br/> [2] server-specific response text <br/> [3] numeric response code from server (i.e. 860 or 960) <p>NOTE: This is only the SEND command - you have to build the page using various methods from this module before calling this method.</p> </dd>
</dl> <h2>2WAY EXAMPLES</h2>
<pre> use Net::SNPP;
 my $snpp = Net::SNPP-&gt;new( &quot;snpp.provider.com&quot; );
 $snpp-&gt;two_way();
 $snpp-&gt;pager_id( 5555555555 );
 $snpp-&gt;data( &quot;The sky is falling!\nThe sky is falling!&quot; );
 $snpp-&gt;message_response( 1, &quot;Don't Panic&quot; );
 $snpp-&gt;message_response( 2, &quot;Panic!&quot; );
 my @result = $snpp-&gt;send_two_way();
 $snpp-&gt;quit();
 printf &quot;Use these two numbers: \&quot;%s %s\&quot; to check message status.\n&quot;,
        $result[0], $result[1];
 __END__
 use Net::SNPP;
 my $snpp = Net::SNPP-&gt;new( &quot;snpp.provider.com&quot; );
 my @status = $snpp-&gt;message_status( $ARGV[0], $ARGV[1] );
 $snpp-&gt;quit;
 printf &quot;User responded with: %s\n&quot;, $status[3];
</pre> <h2>EXPORTS</h2>
<p>&quot;Net::SNPP&quot; exports all that &quot;Net::CMD&quot; exports, plus three more subroutines that can bu used to compare against the result of &quot;status&quot;. These are :- &quot;CMD_2WAYERROR&quot;, &quot;CMD_2WAYOK&quot;, and &quot;CMD_2WAYQUEUED&quot;.</p> <h2>SEE ALSO</h2>
<p>Net::Cmd RFC1861</p> <h2>AUTHOR</h2>
<p>Derek J. Balling &lt;dredd@megacity.org&gt; ( original version by Graham Barr ) Al Tobey &lt;tobeya@tobert.org&gt; (since Oct 2003)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-2001 Graham Barr. (c) 2001-2003 Derek J. Balling. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p><i></i><i>$Id:</i><i> SNPP.pm,v 1.9 2004/01/27 22:18:32 tobeya Exp $</i></p>
