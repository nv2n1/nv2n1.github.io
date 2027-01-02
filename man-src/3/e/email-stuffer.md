---
title: "Email::Stuffer(3)"
name: "email-stuffer"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-stuffer/"
description: "Email::Stuffer – A more casual approach to creating and sending Email:: emails"
---

<p>Email::Stuffer – A more casual approach to creating and sending Email:: emails</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code>  # Prepare the message
  my $body = &lt;&lt;'AMBUSH_READY';
  Dear Santa
  I have killed Bun Bun.
  Yes, I know what you are thinking... but it was actually a total accident.
  I was in a crowded line at a BayWatch signing, and I tripped, and stood on
  his head.
  I know. Oops! :/
  So anyways, I am willing to sell you the body for $1 million dollars.
  Be near the pinhole to the Dimension of Pain at midnight.
  Alias
  AMBUSH_READY
  # Create and send the email in one shot
  Email::Stuffer-&gt;from     ('cpan@ali.as'             )
                -&gt;to       ('santa@northpole.org'     )
                -&gt;bcc      ('bunbun@sluggy.com'       )
                -&gt;text_body($body                     )
                -&gt;attach_file('dead_bunbun_faked.gif' )
                -&gt;send;</code></pre><h2>DESCRIPTION</h2>
<p><b>The basics should all work, but this module is still subject to</b> <b>name and/or API changes</b></p>
<p>Email::Stuffer, as its name suggests, is a fairly casual module used to stuff things into an email and send them. It is a high-level module designed for ease of use when doing a very specific common task, but implemented on top of the light and tolerable Email:: modules.</p>
<p>Email::Stuffer is typically used to build emails and send them in a single statement, as seen in the synopsis. And it is certain only for use when creating and sending emails. As such, it contains no email parsing capability, and little to no modification support.</p>
<p>To re-iterate, this is very much a module for those &quot;slap it together and fire it off&quot; situations, but that still has enough grunt behind the scenes to do things properly.</p> <h3>Default Transport</h3>
<p>Although it cannot be relied upon to work, the default behaviour is to use &quot;sendmail&quot; to send mail, if you don't provide the mail send channel with either the &quot;transport&quot; method, or as an argument to &quot;send&quot;.</p>
<p>(Actually, the choice of default is delegated to Email::Sender::Simple, which makes its own choices. But usually, it uses &quot;sendmail&quot;.)</p> <h3>Why use this?</h3>
<p>Why not just use Email::Simple or Email::MIME? After all, this just adds another layer of stuff around those. Wouldn't using them directly be better?</p>
<p>Certainly, if you know EXACTLY what you are doing. The docs are clear enough, but you really do need to have an understanding of the structure of MIME emails. This structure is going to be different depending on whether you have text body, HTML, both, with or without an attachment etc.</p>
<p>Then there's brevity... compare the following roughly equivalent code.</p>
<p>First, the Email::Stuffer way.</p>

<pre>  Email::Stuffer-&gt;to('Simon Cozens&lt;simon@somewhere.jp&gt;')
                -&gt;from('Santa@northpole.org')
                -&gt;text_body(&quot;You've been good this year. No coal for you.&quot;)
                -&gt;attach_file('choochoo.gif')
                -&gt;send;
</pre>
<p>And now doing it directly with a knowledge of what your attachment is, and what the correct MIME structure is.</p>

<pre>  use Email::MIME;
  use Email::Sender::Simple;
  use IO::All;
  Email::Sender::Simple-&gt;try_to_send(
    Email::MIME-&gt;create(
      header =&gt; [
          To =&gt; 'simon@somewhere.jp',
          From =&gt; 'santa@northpole.org',
      ],
      parts =&gt; [
          Email::MIME-&gt;create(
            body =&gt; &quot;You've been a good boy this year. No coal for you.&quot;
          ),
          Email::MIME-&gt;create(
            body =&gt; io('choochoo.gif'),
            attributes =&gt; {
                filename =&gt; 'choochoo.gif',
                content_type =&gt; 'image/gif',
            },
         ),
      ],
    );
  );
</pre>
<p>Again, if you know MIME well, and have the patience to manually code up the Email::MIME structure, go do that, if you really want to.</p>
<p>Email::Stuffer as the name suggests, solves one case and one case only: generate some stuff, and email it to somewhere, as conveniently as possible. DWIM, but do it as thinly as possible and use the solid Email:: modules underneath.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2>
<p>As you can see from the synopsis, all methods that <b>modify</b> the Email::Stuffer object returns the object, and thus most normal calls are chainable.</p>
<p>However, please note that &quot;send&quot;, and the group of methods that do not change the Email::Stuffer object <b>do not</b> return the object, and thus <b>are not</b> chainable.</p> <h3>new</h3>
<p>Creates a new, empty, Email::Stuffer object.</p>
<p>You can pass a hashref of properties to set, including:</p>
<ul> <li>to</li> <li>from</li> <li>cc</li> <li>bcc</li> <li>reply_to</li> <li>subject</li> <li>text_body</li> <li>html_body</li> <li>transport</li>
</ul>
<p>The to, cc, bcc, and reply_to headers properties may be provided as array references. The array's contents will be used as the list of arguments to the setter.</p> <h3>header_names</h3>
<p>Returns, as a list, all of the headers currently set for the Email For backwards compatibility, this method can also be called as B[headers].</p> <h3>parts</h3>
<p>Returns, as a list, the Email::MIME parts for the Email</p> <h3>header</h3>
<pre>  $stuffer-&gt;header($header_name = $value)
</pre>
<p>This method sets a named header in the email. Multiple calls with the same $header_name will overwrite previous calls $value.</p> <h3>to</h3>
<pre>  $stuffer-&gt;to(@addresses)
</pre>
<p>This method sets the To header in the email.</p> <h3>from</h3>
<pre>  $stuffer-&gt;from($address)
</pre>
<p>This method sets the From header in the email.</p> <h3>reply_to</h3>
<pre>  $stuffer-&gt;reply_to($address)
</pre>
<p>This method sets the Reply-To header in the email.</p> <h3>cc</h3>
<pre>  $stuffer-&gt;cc(@addresses)
</pre>
<p>This method sets the Cc header in the email.</p> <h3>bcc</h3>
<pre>  $stuffer-&gt;bcc(@addresses)
</pre>
<p>This method sets the Bcc header in the email.</p> <h3>subject</h3>
<pre>  $stuffer-&gt;subject($text)
</pre>
<p>This method sets the Subject header in the email.</p> <h3>text_body</h3>
<pre>  $stuffer-&gt;text_body($body, %attributes);
</pre>
<p>Sets the text body of the email. Appropriate headers are set for you. You may override MIME attributes as needed. See the &quot;attributes&quot; parameter to &quot;create&quot; in Email::MIME for the headers you can set.</p>
<p>If $body is undefined, this method will do nothing.</p>
<p>Prior to Email::Stuffer version 0.015 text body was marked as flowed, which broke all pre-formated body text. Empty space at the beggining of the line was dropped and every new line character could be changed to one space (and vice versa). Version 0.015 (and later) does not set flowed format automatically anymore and so text body is really plain text. If you want to use old behavior of &quot;advanced&quot; flowed formatting, set flowed format manually by: &quot;text_body($body, format =&gt; 'flowed')&quot;.</p> <h3>html_body</h3>
<pre>  $stuffer-&gt;html_body($body, %attributes);
</pre>
<p>Sets the HTML body of the email. Appropriate headers are set for you. You may override MIME attributes as needed. See the &quot;attributes&quot; parameter to &quot;create&quot; in Email::MIME for the headers you can set.</p>
<p>If $body is undefined, this method will do nothing.</p> <h3>attach</h3>
<pre>  $stuffer-&gt;attach($contents, %attributes)
</pre>
<p>Adds an attachment to the email. The first argument is the file contents followed by (as for text_body and html_body) the list of headers to use. Email::Stuffer will <i>try</i> to guess the headers correctly, but you may wish to provide them anyway to be sure. Encoding is Base64 by default. See the &quot;attributes&quot; parameter to &quot;create&quot; in Email::MIME for the headers you can set.</p> <h3>attach_file</h3>
<pre>  $stuffer-&gt;attach_file($file, %attributes)
</pre>
<p>Attachs a file that already exists on the filesystem to the email. &quot;attach_file&quot; will attempt to auto-detect the MIME type, and use the file's current name when attaching. See the &quot;attributes&quot; parameter to &quot;create&quot; in Email::MIME for the headers you can set.</p>
<p>$file can be a filename or an IO::All::File object.</p> <h3>transport</h3>
<pre>  $stuffer-&gt;transport( $moniker, @options )
</pre>
<p>or</p>

<pre>  $stuffer-&gt;transport( $transport_obj )
</pre>
<p>The &quot;transport&quot; method specifies the Email::Sender transport that you want to use to send the email, and any options that need to be used to instantiate the transport. $moniker is used as the transport name; if it starts with an equals sign (&quot;=&quot;) then the text after the sign is used as the class. Otherwise, the text is prepended by &quot;Email::Sender::Transport::&quot;.</p>
<p>Alternatively, you can pass a complete transport object (which must be an Email::Sender::Transport object) and it will be used as is.</p> <h3>email</h3>
<pre>  my $email_mime = $stuffer-&gt;email;
</pre>
<p>This method creates and returns the full Email::MIME object for the email.</p> <h3>as_string</h3>
<pre>  my $email_document = $stuffer-&gt;as_string;
</pre>
<p>Returns the string form of the email. Identical to (and uses behind the scenes) &quot;Email::MIME-&gt;as_string&quot;.</p> <h3>send</h3>
<pre>  $stuffer-&gt;send;
</pre>
<p>or</p>

<pre>  $stuffer-&gt;send({ to =&gt; [ $to_1, $to_2 ], from =&gt; $sender });
</pre>
<p>Sends the email via Email::Sender::Simple. Envelope information can be specified in a hash reference.</p>
<p>On failure, returns false.</p> <h3>send_or_die</h3>
<pre>  $stuffer-&gt;send_or_die;
</pre>
<p>or</p>

<pre>  $stuffer-&gt;send_or_die({ to =&gt; [ $to_1, $to_2 ], from =&gt; $sender });
</pre>
<p>Sends the email via Email::Sender::Simple. Envelope information can be specified in a hash reference.</p>
<p>On failure, throws an exception.</p> <h2>COOKBOOK</h2>
<p>Here is another example (maybe plural later) of how you can use Email::Stuffer's brevity to your advantage.</p> <h3>Custom Alerts</h3>
<pre>  package SMS::Alert;
  use base 'Email::Stuffer';
  sub new {
    shift()-&gt;SUPER::new(@_)
           -&gt;from('monitor@my.website')
           # Of course, we could have pulled these from
           # $MyConfig-&gt;{support_tech} or something similar.
           -&gt;to('0416181595@sms.gateway')
           -&gt;transport('SMTP', { host =&gt; '123.123.123.123' });
  }
</pre>

<pre>  package My::Code;
  unless ( $Server-&gt;restart ) {
          # Notify the admin on call that a server went down and failed
          # to restart.
          SMS::Alert-&gt;subject(&quot;Server $Server failed to restart cleanly&quot;)
                    -&gt;send;
  }
</pre> <h2>TO DO</h2>
<ul> <li>Fix a number of bugs still likely to exist</li> <li>Write more tests.</li> <li>Add any additional small bit of automation that isn't too expensive</li>
</ul> <h2>SEE ALSO</h2>
<p>Email::MIME, Email::Sender, &lt;http://ali.as/&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Aaron W. Swenson &lt;aaron.w.swenson@gmail.com&gt;</li> <li>adam &lt;adam@88f4d9cd-8a04-0410-9d60-8f63309c3137&gt;</li> <li>adamk@cpan.org &lt;adamk@cpan.org@88f4d9cd-8a04-0410-9d60-8f63309c3137&gt;</li> <li>adam@phase-n.com &lt;adam@phase-n.com@88f4d9cd-8a04-0410-9d60-8f63309c3137&gt;</li> <li>Alastair Douglas &lt;altreus@altre.us&gt;</li> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li> <li>Chase Whitener &lt;chase.whitener@infotechfl.com&gt;</li> <li>CosmicNet &lt;webmaster@cosmicperl.com&gt;</li> <li>Dan Book &lt;grinnz@gmail.com&gt;</li> <li>fREW Schmidt &lt;frioux@gmail.com&gt;</li> <li>John Napiorkowski &lt;jjn1056@yahoo.com&gt;</li> <li>Josh Stompro &lt;github@stompro.org&gt;</li> <li>Kevin Tew &lt;tewk@tan.tewk.com&gt;</li> <li>Kieren Diment &lt;kd@fenchurch.local&gt;</li> <li>Kris Matthews &lt;kris@tigerlms.com&gt;</li> <li>Lee Johnson &lt;lee@givengain.ch&gt;</li> <li>Manni Heumann &lt;github@lxxi.org&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ross Attrill &lt;ross.attrill@gmail.com&gt;</li> <li>Russell Jenkins &lt;russell.jenkins@strategicdata.com.au&gt;</li> <li>Shawn Sorichetti &lt;shawn@coloredblocks.com&gt;</li> <li>Steve Dondley &lt;s@dondley.com&gt;</li> <li>tokuhirom &lt;tokuhirom@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Adam Kennedy and Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
