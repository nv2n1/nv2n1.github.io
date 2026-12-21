---
title: "Mail::Cap(3)"
name: "mail-cap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-cap/"
description: "Mail::Cap – understand mailcap files"
---

<p>Mail::Cap – understand mailcap files</p> <h2>SYNOPSIS</h2>
<pre><code> my $mc   = Mail::Cap-&gt;new;
 my $desc = $mc-&gt;description('image/gif');
 print "GIF desc: $desc\n";
 my $cmd  = $mc-&gt;viewCmd('text/plain; charset=iso-8859-1', 'file.txt');</code></pre><h2>DESCRIPTION</h2>
<p>Parse mailcap files as specified in &quot;RFC 1524 --A User Agent Configuration Mechanism For Multimedia Mail Format Information&gt;. In the description below $type refers to the MIME type as specified in the &quot;Content-Type&quot; header of mail or HTTP messages. Examples of types are:</p>

<pre>  image/gif
  text/html
  text/plain; charset=iso-8859-1
</pre>
<p>You could also take a look at the File::MimeInfo distribution, which are accessing tables which are used by many applications on a system, and therefore have succeeded the mail-cap specifications on modern (UNIX) systems.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Mail::Cap-&gt;<b>new</b>(%options)</dt> 
<dd>Create and initialize a new Mail::Cap object. If you give it an argument it will try to parse the specified file. Without any arguments it will search for the mailcap file using the standard mailcap path, or the MAILCAPS environment variable if it is defined.  <pre> -Option  --Default
  filename  undef
  take      'FIRST'
    </pre> </dd>
</dl> <dl> 
<dt>filename =&gt; FILENAME</dt> 
<dd>Add the specified file to the list to standard locations. This file is tried first.</dd> 
<dt>take =&gt; 'ALL'|'FIRST'</dt> 
<dd>Include all mailcap files you can find. By default, only the first file is parsed, however the RFC tells us to include ALL. To maintain backwards compatibility, the default only takes the FIRST.</dd>
</dl> <p>example:</p>

<pre>  $mcap = new Mail::Cap;
  $mcap = new Mail::Cap &quot;/mydir/mailcap&quot;;
  $mcap = new Mail::Cap filename =&gt; &quot;/mydir/mailcap&quot;;
  $mcap = new Mail::Cap take =&gt; 'ALL';
  $mcap = Mail::Cap-&gt;new(take =&gt; 'ALL');
</pre> <h3>Run commands</h3>
<p>These methods invoke a suitable program presenting or manipulating the media object in the specified file. They all return 1 if a command was found, and 0 otherwise. You might test $? for the outcome of the command.</p>
<dl> 
<dt>$obj-&gt;<b>compose</b>($type, $file)</dt> 
 
<dt>$obj-&gt;<b>edit</b>($type, $file)</dt> 
 
<dt>$obj-&gt;<b>print</b>($type, $file)</dt> 
 
<dt>$obj-&gt;<b>view</b>($type, $file)</dt> 

</dl> <h3>Command creator</h3>
<p>These methods return a string that is suitable for feeding to <b>system()</b> in order to invoke a suitable program presenting or manipulating the media object in the specified file. It will return &quot;undef&quot; if no suitable specification exists.</p>
<dl> 
<dt>$obj-&gt;<b>composeCmd</b>($type, $file)</dt> 
 
<dt>$obj-&gt;<b>editCmd</b>($type, $file)</dt> 
 
<dt>$obj-&gt;<b>printCmd</b>($type, $file)</dt> 
 
<dt>$obj-&gt;<b>viewCmd</b>($type, $file)</dt> 

</dl> <h3>Look-up definitions</h3>
<p>Methods return the corresponding mailcap field for the type.</p>
<dl> 
<dt>$obj-&gt;<b>description</b>($type)</dt> 
 
<dt>$obj-&gt;<b>field</b>($type, $field)</dt> 
<dd>Returns the specified field for the type. Returns undef if no specification exists.</dd> 
<dt>$obj-&gt;<b>nametemplate</b>($type)</dt> 
 
<dt>$obj-&gt;<b>textualnewlines</b>($type)</dt> 
 
<dt>$obj-&gt;<b>x11_bitmap</b>($type)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
