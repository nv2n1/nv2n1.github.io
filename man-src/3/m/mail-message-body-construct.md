---
title: "Mail::Message::Body::Construct(3)"
name: "mail-message-body-construct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-body-construct/"
description: "Mail::Message::Body::Construct – adds functionality to Mail::Message::Body"
---

<p>Mail::Message::Body::Construct – adds functionality to Mail::Message::Body</p>  <h2>DESCRIPTION</h2>
<p>This package adds complex functionality to the Mail::Message::Body class. This functions less often used, so many programs will not compile this package.</p> <h2>METHODS</h2> <h3>Constructing a body</h3>
<dl> 
<dt>$obj-&gt;<b>attach</b>(@messages, %options)</dt> 
<dd>Make a multipart containing this body and the specified @messages. The options are passed to the constructor of the multi-part body. If you need more control, create the multi-part body yourself. At least take a look at Mail::Message::Body::Multipart. <p>The message-parts will be coerced into a Mail::Message::Part, so you may attach Mail::Internet or MIME::Entity objects if you want --see <b>Mail::Message::coerce()</b>. A new body with attached messages is returned.</p> <p>» example:</p>  <pre>  my $pgpkey = Mail::Message::Body::File-&gt;new(file =&gt; 'a.pgp');
  my $msg    = Mail::Message-&gt;buildFromBody($message-&gt;decoded-&gt;attach($pgpkey));
  # The last message of the $multi multiparted body becomes a coerced $entity.
  my $entity  = MIME::Entity-&gt;new;
  my $multi   = $msg-&gt;body-&gt;attach($entity);
  # Now create a new message
  my $msg     = Mail::Message-&gt;new(head =&gt; ..., body =&gt; $multi);
    </pre> </dd> 
<dt>$obj-&gt;<b>concatenate</b>(@components)</dt> 
<dd>Concatenate the textual content of a LIST of elements into one new body. The resulting body object is based on the callee, which may itself not be included in the result. <p>Specify a list of text @components. Each component can be</p> </dd>
</dl> <ul> <li>a message (Mail::Message, the body of the message is used),</li> <li>a plain body (Mail::Message::Body),</li> <li>&quot;undef&quot; (which will be skipped),</li> <li>a scalar (which is split into lines), or</li> <li>an array of scalars (each providing one line).</li>
</ul> <p>» example:</p>

<pre>  # all arguments are Mail::Message::Body's.
  my $sum = $body-&gt;concatenate($preamble, $body, $epilogue, &quot;-- \n&quot; , $sig);
</pre> <dl> 
<dt>$obj-&gt;<b>foreachLine</b>(CODE)</dt> 
<dd>Create a new body by performing an action on each of its lines. If none of the lines change, the current body will be returned, otherwise a new body is created of the same type as the current. <p>The &quot;CODE&quot; refers to a subroutine which is called, where $_ contains body's original line. DO NOT CHANGE $_!!! The result of the routine is taken as new line. When the routine returns &quot;undef&quot;, the line will be skipped.</p> <p>» example:</p>  <pre>  my $content  = $msg-&gt;decoded;
  my $reply    = $content-&gt;foreachLine( sub { '&gt; '.$_ } );
  my $rev      = $content-&gt;foreachLine( sub { reverse } );
  sub filled() { length $_ &gt; 1 ? $_ : undef }
  my $nonempty = $content-&gt;foreachLine( \&amp;filled );
  my $WRONG    = $content-&gt;foreachLine( sub { s/a/A/ } );
  my $right    = $content-&gt;foreachLine( sub { s/a/A/r });
    </pre> </dd> 
<dt>$obj-&gt;<b>stripSignature</b>(%options)</dt> 
<dd>Strip the signature from the body. The body must already be decoded otherwise the wrong lines may get stripped. Returned is the stripped version body, and in list context also the signature, encapsulated in its own body object. The signature separator is the first line of the returned signature body. <p>The signature is added by the sender to tell about him- or herself. It is superfluous in some situations, for instance if you want to create a reply to the person's message you do not need to include that signature.</p> <p>If the body had no signature, the original body object is returned, and &quot;undef&quot; for the signature body.</p>  <pre> -Option     --Default
  max_lines    10
  pattern      qr/^--\s?$/
  result_type  &lt;same as current&gt;
    </pre> </dd>
</dl> <dl> 
<dt>max_lines =&gt; INTEGER|undef</dt> 
<dd>The maximum number of lines which can be the length of a signature. Specify &quot;undef&quot; to remove the limit.</dd> 
<dt>pattern =&gt; REGEX|STRING|CODE</dt> 
<dd>Which pattern defines the line which indicates the separator between the message and the signature. In case of a STRING, this is matched to the beginning of the line, and REGEX is a full regular expression. <p>In case of CODE, each line (from last to front) is passed to the specified subroutine as first argument. The subroutine must return TRUE when the separator is found.</p> </dd> 
<dt>result_type =&gt; CLASS</dt> 
<dd>The type of body to be created for the stripped body (and maybe also to contain the stripped signature)</dd>
</dl> <p>» example:</p>

<pre>  my $start = $message-&gt;decoded;
  my $start = $body-&gt;decoded;
  my $stripped = $start-&gt;stripSignature;
  my ($stripped, $sign) = $start-&gt;stripSignature
      (max_lines =&gt; 5, pattern =&gt; '-*-*-');
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot concatenate element $which</dt> 
<dd>Cast by concatenate()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
