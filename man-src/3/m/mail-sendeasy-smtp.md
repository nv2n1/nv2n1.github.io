---
title: "Mail::SendEasy::SMTP(3)"
name: "mail-sendeasy-smtp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-sendeasy-smtp/"
description: "Mail::SendEasy::SMTP – Handles the communication with the SMTP server without dependencies."
---

<p>Mail::SendEasy::SMTP – Handles the communication with the SMTP server without dependencies.</p> <h2>DESCRIPTION</h2>
<p>This module will handle the communication with the SMTP server. It hasn't dependencies and supports authentication.</p> <h2>USAGE</h2>
<pre>  use Mail::SendEasy ;
  $smtp = Mail::SendEasy::SMTP-&gt;new( 'domain.foo' , 25 , 120 ) ;
  
  if ( !$smtp-&gt;auth ) { warn($smtp-&gt;last_response_line) ;}
  
  if ( $smtp-&gt;MAIL(&quot;FROM:&lt;$mail{from}&gt;&quot;) !~ /^2/ ) { warn($smtp-&gt;last_response_line) ;}
  
  if ( $smtp-&gt;RCPT(&quot;TO:&lt;$to&gt;&quot;) !~ /^2/ ) { warn($smtp-&gt;last_response_line) ;}
   
  if ( $smtp-&gt;RCPT(&quot;TO:&lt;$to&gt;&quot;) !~ /^2/ ) { warn($smtp-&gt;last_response_line) ;}
    
  if ( $smtp-&gt;DATA =~ /^3/ ) {
    $smtp-&gt;print(&quot;To: foo@foo&quot;) ;
    $smtp-&gt;print(&quot;Subject: test&quot;) ;
    $smtp-&gt;print(&quot;\n&quot;) ;
    $smtp-&gt;print(&quot;This is a sample MSG!&quot;) ;
    if ( $smtp-&gt;DATAEND !~ /^2/ ) { warn($smtp-&gt;last_response_line) ;}
  }
  $smtp-&gt;close ;
</pre> <h2>METHODS</h2> <h3>new ($host , $port , $timeout , $user , $pass)</h3>
<p>Create the SMTP object and connects to the server.</p> <h3>connect</h3>
<p>Connect to the server.</p> <h3>auth_types</h3>
<p>The authentication types supported by the SMTP server.</p> <h3>auth($user , $pass)</h3>
<p>Does the authentication.</p> <h3>print (data)</h3>
<p>Send <i>data</i> to the socket connection.</p> <h3>cmd (CMD , @MORE)</h3>
<p>Send a command to the server.</p> <h3>response</h3>
<p>Returns the code response.</p>
<p>If <i>wantarray</i> returns an ARRAY with the response lines.</p> <h3>last_response</h3>
<p>Returns an ARRAY with the response lines.</p> <h3>last_response_msg</h3>
<p>The last response text.</p> <h3>last_response_line</h3>
<p>The last response line (code and text).</p> <h3>close</h3>
<p><b>QUIT</b> and close the connection.</p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
