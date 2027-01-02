---
title: "Mail::SendEasy(3)"
name: "mail-sendeasy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-sendeasy/"
description: "Mail::SendEasy – Send plain/html e-mails through SMTP servers (platform independent). Supports SMTP authentication and attachments."
---

<p>Mail::SendEasy – Send plain/html e-mails through SMTP servers (platform independent). Supports SMTP authentication and attachments.</p> <h2>DESCRIPTION</h2>
<p>This modules will send in a easy way e-mails, and doesn't have dependencies. Soo, you don't need to install <i>libnet</i>.</p>
<p>It supports SMTP authentication and attachments.</p> <h2>USAGE</h2> <h3>OO</h3>
<pre>  use Mail::SendEasy ;
  my $mail = new Mail::SendEasy(
  smtp =&gt; 'localhost' ,
  user =&gt; 'foo' ,
  pass =&gt; 123 ,
  ) ;
  
  my $status = $mail-&gt;send(
  from    =&gt; 'sender@foo.com' ,
  from_title =&gt; 'Foo Name' ,
  reply   =&gt; 're@foo.com' ,
  error   =&gt; 'error@foo.com' ,
  to      =&gt; 'recp@domain.foo' ,
  cc      =&gt; 'recpcopy@domain.foo' ,
  subject =&gt; &quot;MAIL Test&quot; ,
  msg     =&gt; &quot;The Plain Msg...&quot; ,
  html    =&gt; &quot;&lt;b&gt;The HTML Msg...&lt;/b&gt;&quot; ,
  msgid   =&gt; &quot;0101&quot; ,
  ) ;
  
  if (!$status) { print $mail-&gt;error ;}
</pre> <h3>STRUCTURED</h3>
<pre>  use Mail::SendEasy ;
  my $status = Mail::SendEasy::send(
  smtp =&gt; 'localhost' ,
  user =&gt; 'foo' ,
  pass =&gt; 123 ,
  from    =&gt; 'sender@foo.com' ,
  from_title =&gt; 'Foo Name' ,
  reply   =&gt; 're@foo.com' ,
  error   =&gt; 'error@foo.com' ,
  to      =&gt; 'recp@domain.foo' ,
  cc      =&gt; 'recpcopy@domain.foo' ,
  subject =&gt; &quot;MAIL Test&quot; ,
  msg     =&gt; &quot;The Plain Msg...&quot; ,
  html    =&gt; &quot;&lt;b&gt;The HTML Msg...&lt;/b&gt;&quot; ,
  msgid   =&gt; &quot;0101&quot; ,
  ) ;
  
  if (!$status) { Mail::SendEasy::error ;}
</pre> <h2>METHODS</h2> <h3>new (%OPTIONS)</h3>
<p><b>%OPTIONS:</b><b></b></p>
<dl> 
<dt>smtp</dt> 
<dd>The SMTP server. (Default: <i>localhost</i>)</dd> 
<dt>port</dt> 
<dd>The SMTP port. (Default: <i>25</i>)</dd> 
<dt>timeout</dt> 
<dd>The time to wait for the connection and data. (Default: <i>120</i>)</dd> 
<dt>user</dt> 
<dd>The username for authentication.</dd> 
<dt>pass</dt> 
<dd>The password for authentication.</dd>
</dl> <h3>send (%OPTIONS)</h3>
<p><b>%OPTIONS:</b><b></b></p>
<dl> 
<dt>from</dt> 
<dd>The e-mail adress of the sender. (Only accept one adress).</dd> 
<dt>from_title</dt> 
<dd>The name or title of the sender.</dd> 
<dt>reply</dt> 
<dd>E-mail used to reply to your e-mail.</dd> 
<dt>error</dt> 
<dd>E-mail to send error messages.</dd> 
<dt>to</dt> 
<dd>Recipient e-mail adresses.</dd> 
<dt>cc</dt> 
<dd>Adresses to receive a copy.</dd> 
<dt>subject</dt> 
<dd>The subject of your e-mail.</dd> 
<dt>msg</dt> 
<dd>The plain message.</dd> 
<dt>html</dt> 
<dd>The HTML message. If used with MSG (plain), the format &quot;multipart/alternative&quot; will be used. Readers that can read HTML messages will use the HTML argument, and readers with only plain messages will use MSG.</dd> 
<dt>msgid</dt> 
<dd>An ID to insert in the e-mail Headers. The header will be: Msg-ID: xxxxx</dd> 
<dt>anex</dt> 
<dd>Send file(s) attached. Just put the right path in the machine for the file. For more than one file use ARRAY ref: ['file1','file2'] <p>** Will load all the files in the memory.</p> </dd> 
<dt>zipanex</dt> 
<dd>Compress with zip the ANEX (attached) file(s). All the files will be inside the same zip file. <p>If the argument has the extension .zip, will be used for the name of the zip file. If not, the file will be &quot;anex.zip&quot;, and if exist only one ANEX, the name will be the same of the ANEX, but with the extension .zip.</p> <p>** Need the module Archive::Zip installed or the argument will be skipped.</p> <p>** This will generate the zip file in the memory.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SendEasy::SMTP, Mail::SendEasy::AUTH, HPL.</p>
<p><b>This module was created to handle the e-mail system of HPL.</b></p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt;</p>
<p>I will appreciate any type of feedback (include your opinions and/or suggestions). ;-P</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
