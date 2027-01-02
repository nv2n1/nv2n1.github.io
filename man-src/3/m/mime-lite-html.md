---
title: "MIME::Lite::HTML(3)"
name: "mime-lite-html"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-lite-html/"
description: "MIME::Lite::HTML – Provide routine to transform a HTML page in a MIME-Lite mail"
---

<p>MIME::Lite::HTML – Provide routine to transform a HTML page in a MIME-Lite mail</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MMIME::Lite::HTML -e '
     new MIME::Lite::HTML
         From     =&gt; "MIME-Lite\@alianwebserver.com",
         To       =&gt; "alian\@cpan.org",
         Url      =&gt; "http://localhost/server-status";'</code></pre><h2>VERSION</h2>
<p>$Revision: 1.23 $</p> <h2>DESCRIPTION</h2>
<p>This module is a Perl mail client interface for sending message that support HTML format and build them for you.. This module provide routine to transform a HTML page in MIME::Lite mail. So you need this module to use MIME-Lite-HTML possibilities</p> <h3>What's happen ?</h3>
<p>The job done is:</p>
<ul> <li>Get the file (LWP) if needed</li> <li>Parse page to find include images (gif, jpg, flash)</li> <li>Attach them to mail with adequat header if asked (default)</li> <li>Include external CSS,Javascript file</li> <li>Replace relative url with absolute one</li> <li>Build the final MIME-Lite object with each part found</li>
</ul> <h3>Usage</h3>
<p>Did you alread see link like &quot;Send this page to a friend&quot; ?. With this module, you can do script that to this in 3 lines.</p>
<p>It can be used too in a HTML newsletter. You make a classic HTML page, and give just url to MIME::Lite::HTML.</p> <h3>Construction</h3>
<p>MIME-Lite-HTML use a MIME-Lite object, and RFC2557 construction:</p>
<p>If images and text are present, construction use is:</p>

<pre>  --&gt; multipart/alternative
  ------&gt; text/plain
  ------&gt; multipart/related
  -------------&gt; text/html
  -------------&gt; each images
</pre>
<p>If no images but text is present, this is that:</p>

<pre>  ---&gt; multipart/alternative
  -------&gt; text/plain if present
  -------&gt; text/html
</pre>
<p>If images but no text, this is:</p>

<pre>  ---&gt; multipart/related
  -------&gt; text/html
  -------&gt; each images
</pre>
<p>If no images and no text, this is:</p>

<pre>  ---&gt; text/html
</pre> <h3>Documentation</h3>
<p>Additional documentation can be found here:</p>
<ul> <li>MIME-lite module</li> <li>RFC 822, RFC 1521, RFC 1522 and specially RFC 2557 (MIME Encapsulation of Aggregate Documents, such as HTML)</li>
</ul> <h3>Clients tested</h3>
<p>HTML in mail is not full supported so this module can't work with all email clients. If some client recognize HTML, they didn't support images include in HTML. So in fact, they recognize multipart/relative but not multipart/related.</p>
<dl> 
<dt>Netscape Messager (Linux-Windows)</dt> 
<dd>100% ok</dd> 
<dt>Outlook Express (Windows-Mac)</dt> 
<dd>100% ok. Mac work only with Content-Location header. Thx to Steve Benbow for give mr this feedback and for his test.</dd> 
<dt>Eudora (Windows)</dt> 
<dd>If this module just send HTML and text, (without images), 100% ok. <p>With images, Eudora didn't recognize multipart/related part as describe in RFC 2557 even if he can read his own HTML mail. So if images are present in HTML part, text and HTML part will be displayed both, text part in first. Two additional headers will be displayed in HTML part too in this case. Version 1.0 of this module correct major problem of headers displayed with image include in HTML part.</p> </dd> 
<dt>KMail (Linux)</dt> 
<dd>If this module just send HTML and text, (without images), 100% ok. <p>In other case, Kmail didn't support image include in HTML. So if you set in KMail &quot;Prefer HTML to text&quot;, it display HTML with images broken. Otherwise, it display text part.</p> </dd> 
<dt>Pegasus (Windows)</dt> 
<dd>If this module just send HTML and text, (without images), 100% ok. <p>Pegasus didn't support images in HTML. When it find a multipart/related message, it ignore it, and display text part.</p> </dd>
</dl>
<p>If you find others mail client who support (or not support) MIME-Lite-HTML module, give me some feedback ! If you want be sure that your mail can be read by maximum of people, (so not only OE and Netscape), don't include images in your mail, and use a text buffer too. If multipart/related mail is not recognize, multipart/alternative can be read by the most of mail client.</p> <h3>Install on WinX with ActiveState / PPM</h3>
<p>Just do in DOS &quot;shell&quot;:</p>

<pre>  c:\ ppm
  &gt; set repository alian http://www.alianwebserver.com/perl/CPAN
  &gt; install MIME-Lite-HTML
  &gt; quit
</pre> <h3>How know when next release will be ?</h3>
<p>Subscribe on http://www.alianwebserver.com/cgi-bin/news_mlh.cgi</p> <h2>Public Interface</h2>
<dl> 
<dt>new(%hash)</dt> 
<dd>Create a new instance of MIME::Lite::HTML. <p>The hash can have this key : [Url], [Proxy], [Debug], [IncludeType], <br/> [HashTemplate], [LoginDetails], [TextCharset], [HTMLCharset], <br/> [TextEncoding], [HTMLEncoding], [remove_jscript]</p> </dd>
</dl> <dl> 
<dt>Url</dt> 
<dd>... is url to parse and send. If this param is found, call of parse routine and send of mail is done. Else you must use parse routine of MIME::Lite::HTML and send of MIME::Lite.</dd> 
<dt>Proxy</dt> 
<dd>... is url of proxy to use.  <pre>  Eg: Proxy =&gt; 'http://192.168.100.166:8080'
    </pre> </dd> 
<dt>remove_jscript</dt> 
<dd>if set, remove all script code from html source  <pre>  Eg: remove_jscript =&gt; 1
    </pre> </dd> 
<dt>Debug</dt> 
<dd>... is trace to stdout during parsing.  <pre>  Eg: Debug =&gt; 1
    </pre> </dd> 
<dt>IncludeType</dt> 
<dd>... is method to use when finding images:</dd>
</dl> <dl> 
<dt>location</dt> 
<dd>Default method is embed them in mail with 'Content-Location' header.</dd> 
<dt>cid</dt> 
<dd>You use a 'Content-CID' header.</dd> 
<dt>extern</dt> 
<dd>Images are not embed, relative url are just replace with absolute, so images are fetch when user read mail. (Server must be reachable !)</dd>
</dl> 
<dl> 
<dt>ExternImages</dt> 
<dd>This is a listref of regular expressions. If an image matches any of the regular expressions, it will be rendered as an &lt;img&gt; link, without being attached to the mail, regardless of the IncludeType setting above. For example:  <pre>  ExternImages =&gt; [ '.*cat\.jpg.*', 'external/.*' ]
    </pre> <p>...would mean that &quot;images/cat.jpg&quot; and &quot;external/foo.jpg&quot; would be sent as external &lt;img&gt; links, but &quot;images/dog.jpg&quot; would be sent using whatever the default IncludeType (above) is.</p> </dd> 
<dt>$hash{'HashTemplate'}</dt> 
<dd>... is a reference to a hash. If present, MIME::Lite::HTML will substitute &lt;? $name ?&gt; with $hash{'HashTemplate'}{'name'} when parse url to send. $hash{'HashTemplate'} can be used too for include data for subelement. Eg:  <pre>  $hash{'HashTemplate'}{'http://www.al.com/images/sommaire.gif'}=\@data;
    </pre> <p>or</p>  <pre>  $hash{'HashTemplate'}{'http://www.al.com/script.js'}=&quot;alert(&quot;Hello world&quot;);;
    </pre> <p>When module find the image http://www.alianwebserver.com/images/sommaire.gif in buffer, it don't get image with LWP but use data found in $hash{'HashTemplate'}. (See eg/example2.pl)</p> </dd> 
<dt>LoginDetails</dt> 
<dd>... is the couple user:password for use with restricted url.  <pre>  Eg: LoginDetails =&gt; 'my_user:my_password'
    </pre> </dd> 
<dt>TextCharset</dt> 
<dd>... is the character set to use for the text part.  <pre>  Eg: TextCharset =&gt; 'iso-8859-7'
    </pre> <p>for Greek. If none specified, the default is used (iso-8859-1).</p> </dd> 
<dt>HTMLCharset</dt> 
<dd>... is the character set to use for the html part.  <pre>  Eg:  HTMLCharset =&gt; 'iso-8859-7'
    </pre> <p>for Greek. If none specified, the default is used (iso-8859-1). Take care, as that option does NOT change the character set of the HTML page, it only changes the character set of the mime part.</p> </dd> 
<dt>TextEncoding</dt> 
<dd>... is the Encoding to be used for the text part (if such a part exists). If none specified, the default is used (7bit).  <pre>  Eg: TextEncoding =&gt; 'base64'
    </pre> </dd> 
<dt>HTMLEncoding</dt> 
<dd>... is the Encoding to be used for the html part. If none specified, the default is used (quoted-printable).  <pre>  Eg: HTMLEncoding =&gt; 'base64'.
    </pre> </dd>
</dl> <p>Others keys are use with MIME::Lite constructor.</p>
<p>This MIME-Lite keys are: Bcc, Encrypted, Received, Sender, Cc, From, References, Subject, Comments, Keywords, Reply-To To, Content-*, Message-ID,Resent-*, X-*,Date, MIME-Version, Return-Path, Organization</p> <dl> 
<dt>parse($html, [$url_txt], [$url_base])</dt> 
<dd>Subroutine used for created HTML mail with MIME-Lite <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>$html</dt> 
<dd>Url of HTML file to send, can be a local file. If $url is not an url (http or https or ftp or file or nntp), $url is used as a buffer. Example :  <pre>  http://www.alianwebserver.com
  file://c|/tmp/index.html
  &lt;img src=toto.gif&gt;
    </pre> </dd> 
<dt>$url_txt</dt> 
<dd>Url of text part to send for person who doesn't support HTML mail. As $html, $url_txt can be a simple buffer.</dd> 
<dt>$url_base</dt> 
<dd>$url_base is used if $html is a buffer, for get element found in HTML buffer.</dd>
</dl> <p>Return the MIME::Lite part to send</p> <dl> 
<dt><b>size()</b></dt> 
<dd>Display size of mail in characters (so octets) that will be send. (So use it *after* parse method). Use this method for control size of mail send, I personnaly hate receive 500k by mail. I pay for a 33k modem :-(</dd>
</dl> <h2>Private methods</h2>
<dl> 
<dt>build_mime_object($html,[$txt],[@mail])</dt> 
<dd>(private) <p>Build the final MIME-Lite object to send with each part read before</p> </dd>
</dl> <dl> 
<dt>$html</dt> 
<dd>Buffer of HTML part</dd> 
<dt>$txt</dt> 
<dd>Buffer of text part</dd> 
<dt>@mail</dt> 
<dd>List of images attached to HTML part. Each item is a MIME-Lite object.</dd>
</dl> <p>See &quot;Construction&quot; in &quot;Description&quot; for know how MIME-Lite object is build.</p> <dl> 
<dt>create_image_part($url)</dt> 
<dd>(private) <p>Fetch if needed $url, and create a MIME part for it.</p> </dd> 
<dt>include_css($gabarit,$root)</dt> 
<dd>(private) <p>Search in HTML buffer ($gabarit) to remplace call to extern CSS file with his content. $root is original absolute url where css file will be found.</p> </dd> 
<dt>include_javascript($gabarit,$root)</dt> 
<dd>(private) <p>Search in HTML buffer ($gabarit) to remplace call to extern javascript file with his content. $root is original absolute url where javascript file will be found.</p> </dd> 
<dt>input_image($gabarit,$root)</dt> 
<dd>(private) <p>Search in HTML buffer ($gabarit) to remplace input form image with his cid</p> <p>Return final buffer and list of MIME::Lite part</p> </dd> 
<dt>link_form($gabarit,$root)</dt> 
<dd>(private) <p>Replace link to formulaire with absolute link</p> </dd> 
<dt>fill_template($masque,$vars)</dt> 

</dl> <dl> 
<dt>$masque</dt> 
<dd>Path of template</dd> 
<dt>$vars</dt> 
<dd>hash ref with keys/val to substitue</dd>
</dl> <p>Give template with remplaced variables Ex: if $$vars{age}=12, and $masque have</p>

<pre>  J'ai &lt;? $age ?&gt; ans,
</pre>
<p>this function give:</p>

<pre>  J'ai 12 ans,
</pre> <h2>Error Handling</h2>
<p>The set_err routine is used privately. You can ask for an array of all the errors which occurred inside the parse routine by calling:</p>
<p>@errors = $mailHTML-&gt;errstr;</p>
<p>If no errors where found, it'll return undef.</p> <h2>CGI Example</h2>
<pre>  #!/usr/bin/perl -w 
  # A cgi program that do &quot;Mail this page to a friend&quot;;
  # Call this script like this :
  # script.cgi?email=myfriend@isp.com&amp;url=http://www.go.com
  use strict;
  use CGI qw/:standard/;
  use CGI::Carp qw/fatalsToBrowser/;
  use MIME::Lite::HTML;
  
  my $mailHTML = new MIME::Lite::HTML
     From     =&gt; 'MIME-Lite@alianwebserver.com',
     To       =&gt; param('email'),
     Subject =&gt; 'Your url: '.param('url');
  
  my $MIMEmail = $mailHTML-&gt;parse(param('url'));
  $MIMEmail-&gt;send; # or for win user : $mail-&gt;send_by_smtp('smtp.fai.com');
  print header,&quot;Mail envoye (&quot;, param('url'), &quot; to &quot;, param('email'),&quot;)&lt;br&gt;\n&quot;;
</pre> <h2>TERMS AND CONDITIONS</h2>
<pre>  Copyright (c) 2000 by Alain BARBET alian (at) cpan.org
</pre>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This software comes with <b>NO WARRANTY</b> of any kind. See the COPYING file in the distribution for details.</p> <h2>AUTHOR</h2>
<p>Alain BARBET alian@cpan.org , see file Changes for helpers.</p>
