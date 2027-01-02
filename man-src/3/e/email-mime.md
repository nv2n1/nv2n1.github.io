---
title: "Email::MIME(3)"
name: "email-mime"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime/"
description: "Email::MIME – easy MIME message handling"
---

<p>Email::MIME – easy MIME message handling</p> <h2>VERSION</h2>
<p>version 1.954</p> <h2>SYNOPSIS</h2>
<p>Wait! Before you read this, maybe you just need Email::Stuffer, which is a much easier-to-use tool for building simple email messages that might have attachments or both plain text and HTML. If that doesn't do it for you, then by all means keep reading.</p><pre><code>  use Email::MIME;
  my $parsed = Email::MIME-&gt;new($message);
  my @parts = $parsed-&gt;parts; # These will be Email::MIME objects, too.
  my $decoded = $parsed-&gt;body;
  my $non_decoded = $parsed-&gt;body_raw;
  my $content_type = $parsed-&gt;content_type;</code></pre><p>...or...</p><pre><code>  use Email::MIME;
  use IO::All;
  # multipart message
  my @parts = (
      Email::MIME-&gt;create(
          attributes =&gt; {
              filename     =&gt; "report.pdf",
              content_type =&gt; "application/pdf",
              encoding     =&gt; "quoted-printable",
              name         =&gt; "2004-financials.pdf",
          },
          body =&gt; io( "2004-financials.pdf" )-&gt;binary-&gt;all,
      ),
      Email::MIME-&gt;create(
          attributes =&gt; {
              content_type =&gt; "text/plain",
              disposition  =&gt; "attachment",
              charset      =&gt; "US-ASCII",
          },
          body_str =&gt; "Hello there!",
      ),
  );
  my $email = Email::MIME-&gt;create(
      header_str =&gt; [
          From =&gt; 'casey@geeknest.com',
          To =&gt; [ 'user1@host.com', 'Name &lt;user2@host.com&gt;' ],
          Cc =&gt; Email::Address::XS-&gt;new("Display Name \N{U+1F600}", 'user@example.com'),
      ],
      parts      =&gt; [ @parts ],
  );
  # nesting parts
  $email-&gt;parts_set(
      [
        $email-&gt;parts,
        Email::MIME-&gt;create( parts =&gt; [ @parts ] ),
      ],
  );
  # standard modifications
  $email-&gt;header_str_set( 'X-PoweredBy' =&gt; 'RT v3.0'      );
  $email-&gt;header_str_set( To            =&gt; rcpts()        );
  $email-&gt;header_str_set( Cc            =&gt; aux_rcpts()    );
  $email-&gt;header_str_set( Bcc           =&gt; sekrit_rcpts() );
  # more advanced
  $_-&gt;encoding_set( 'base64' ) for $email-&gt;parts;
  # Quick multipart creation
  my $email = Email::MIME-&gt;create(
      header_str =&gt; [
          From =&gt; 'my@address',
          To   =&gt; 'your@address',
      ],
      parts =&gt; [
          q[This is part one],
          q[This is part two],
          q[These could be binary too],
      ],
  );
  print $email-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This is an extension of the Email::Simple module, to handle MIME encoded messages. It takes a message as a string, splits it up into its constituent parts, and allows you access to various parts of the message. Headers are decoded from MIME encoding.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2>
<p>Please see Email::Simple for the base set of methods. It won't take very long. Added to that, you have:</p> <h3>create</h3>
<pre>  my $single = Email::MIME-&gt;create(
    header_str =&gt; [ ... ],
    body_str   =&gt; '...',
    attributes =&gt; { ... },
  );
  my $multi = Email::MIME-&gt;create(
    header_str =&gt; [ ... ],
    parts      =&gt; [ ... ],
    attributes =&gt; { ... },
  );
</pre>
<p>This method creates a new MIME part. The &quot;header_str&quot; parameter is a list of headers pairs to include in the message. The value for each pair is expected to be a text string that will be MIME-encoded as needed. Alternatively it can be an object with &quot;as_mime_string&quot; method which implements conversion of that object to MIME-encoded string. That object method is called with two named input parameters: &quot;charset&quot; and &quot;header_name_length&quot;. It should return MIME-encoded representation of the object. As of 2017-07-25, the header-value-as-object code is very young, and may yet change.</p>
<p>In case header name is registered in %Email::MIME::Header::header_to_class_map hash then registered class is used for conversion from Unicode string to 8bit MIME encoding. Value can be either string or array reference to strings. Object is constructed via method &quot;from_string&quot; with string value (or values in case of array reference) and converted to MIME-encoded string via &quot;as_mime_string&quot; method.</p>
<p>A similar &quot;header&quot; parameter can be provided in addition to or instead of &quot;header_str&quot;. Its values will be used verbatim.</p>
<p>&quot;attributes&quot; is a hash of MIME attributes to assign to the part, and may override portions of the header set in the &quot;header&quot; parameter. The hash keys correspond directly to methods for modifying a message. The allowed keys are: content_type, charset, name, format, boundary, encoding, disposition, and filename. They will be mapped to &quot;$attr\_set&quot; for message modification.</p>
<p>The &quot;parts&quot; parameter is a list reference containing &quot;Email::MIME&quot; objects. Elements of the &quot;parts&quot; list can also be a non-reference string of data. In that case, an &quot;Email::MIME&quot; object will be created for you. Simple checks will determine if the part is binary or not, and all parts created in this fashion are encoded with &quot;base64&quot;, just in case.</p>
<p>If &quot;body&quot; is given instead of &quot;parts&quot;, it specifies the body to be used for a flat (subpart-less) MIME message. It is assumed to be a sequence of octets.</p>
<p>If &quot;body_str&quot; is given instead of &quot;body&quot; or &quot;parts&quot;, it is assumed to be a character string to be used as the body. If you provide a &quot;body_str&quot; parameter, you <b>must</b> provide &quot;charset&quot; and &quot;encoding&quot; attributes.</p> <h3>content_type_set</h3>
<pre>  $email-&gt;content_type_set( 'text/html' );
</pre>
<p>Change the content type. All &quot;Content-Type&quot; header attributes will remain intact.</p> <h3>charset_set</h3> <h3>name_set</h3> <h3>format_set</h3> <h3>boundary_set</h3>
<pre>  $email-&gt;charset_set( 'UTF-8' );
  $email-&gt;name_set( 'some_filename.txt' );
  $email-&gt;format_set( 'flowed' );
  $email-&gt;boundary_set( undef ); # remove the boundary
</pre>
<p>These four methods modify common &quot;Content-Type&quot; attributes. If set to &quot;undef&quot;, the attribute is removed. All other &quot;Content-Type&quot; header information is preserved when modifying an attribute.</p> <h3>encode_check</h3> <h3>encode_check_set</h3>
<pre>  $email-&gt;encode_check;
  $email-&gt;encode_check_set(0);
  $email-&gt;encode_check_set(Encode::FB_DEFAULT);
</pre>
<p>Gets/sets the current &quot;encode_check&quot; setting (default: <i>FB_CROAK</i>). This is the parameter passed to &quot;decode&quot; in Encode and &quot;encode&quot; in Encode when body_str(), body_str_set(), and create() are called.</p>
<p>With the default setting, Email::MIME may crash if the claimed charset of a body does not match its contents (for example - utf8 data in a text/plain; charset=us-ascii message).</p>
<p>With an &quot;encode_check&quot; of 0, the unrecognized bytes will instead be replaced with the &quot;REPLACEMENT CHARACTER&quot; (U+0FFFD), and may end up as either that or question marks (?).</p>
<p>See &quot;Handling Malformed Data&quot; in Encode for more information.</p> <h3>encoding_set</h3>
<pre>  $email-&gt;encoding_set( 'base64' );
  $email-&gt;encoding_set( 'quoted-printable' );
  $email-&gt;encoding_set( '8bit' );
</pre>
<p>Convert the message body and alter the &quot;Content-Transfer-Encoding&quot; header using this method. Your message body, the output of the body() method, will remain the same. The raw body, output with the body_raw() method, will be changed to reflect the new encoding.</p> <h3>body_set</h3>
<pre>  $email-&gt;body_set( $unencoded_body_string );
</pre>
<p>This method will encode the new body you send using the encoding specified in the &quot;Content-Transfer-Encoding&quot; header, then set the body to the new encoded body.</p> <h3>body_str_set</h3>
<pre>  $email-&gt;body_str_set($unicode_str);
</pre>
<p>This method behaves like &quot;body_set&quot;, but assumes that the given value is a Unicode string that should be encoded into the message's charset before being set.</p>
<p>The charset must already be set, either manually (via the &quot;attributes&quot; argument to &quot;create&quot; or &quot;charset_set&quot;) or through the &quot;Content-Type&quot; of a parsed message. If the charset can't be determined, an exception is thrown.</p> <h3>disposition_set</h3>
<pre>  $email-&gt;disposition_set( 'attachment' );
</pre>
<p>Alter the &quot;Content-Disposition&quot; of a message. All header attributes will remain intact.</p> <h3>filename_set</h3>
<pre>  $email-&gt;filename_set( 'boo.pdf' );
</pre>
<p>Sets the filename attribute in the &quot;Content-Disposition&quot; header. All other header information is preserved when setting this attribute.</p> <h3>parts_set</h3>
<pre>  $email-&gt;parts_set( \@new_parts );
</pre>
<p>Replaces the parts for an object. Accepts a reference to a list of &quot;Email::MIME&quot; objects, representing the new parts. If this message was originally a single part, the &quot;Content-Type&quot; header will be changed to &quot;multipart/mixed&quot;, and given a new boundary attribute.</p> <h3>parts_add</h3>
<pre>  $email-&gt;parts_add( \@more_parts );
</pre>
<p>Adds MIME parts onto the current MIME part. This is a simple extension of &quot;parts_set&quot; to make our lives easier. It accepts an array reference of additional parts.</p> <h3>walk_parts</h3>
<pre>  $email-&gt;walk_parts(sub {
      my ($part) = @_;
      return if $part-&gt;subparts; # multipart
      if ( $part-&gt;content_type =~ m[text/html]i ) {
          my $body = $part-&gt;body;
          $body =~ s/&lt;link [^&gt;]+&gt;//; # simple filter example
          $part-&gt;body_set( $body );
      }
  });
</pre>
<p>Walks through all the MIME parts in a message and applies a callback to each. Accepts a code reference as its only argument. The code reference will be passed a single argument, the current MIME part within the top-level MIME object. All changes will be applied in place.</p> <h3>header</h3>
<p><b>Achtung!</b> Beware this method! In Email::MIME, it means the same as &quot;header_str&quot;, but on an Email::Simple object, it means &quot;header_raw&quot;. Unless you always know what kind of object you have, you could get one of two significantly different behaviors.</p>
<p>Try to use either &quot;header_str&quot; or &quot;header_raw&quot; as appropriate.</p> <h3>header_str_set</h3>
<pre>  $email-&gt;header_str_set($header_name =&gt; @value_strings);
</pre>
<p>This behaves like &quot;header_raw_set&quot;, but expects Unicode (character) strings as the values to set, rather than pre-encoded byte strings. It will encode them as MIME encoded-words if they contain any control or 8-bit characters.</p>
<p>Alternatively, values can be objects with &quot;as_mime_string&quot; method. Same as in method &quot;create&quot;.</p> <h3>header_str_pairs</h3>
<pre>  my @pairs = $email-&gt;header_str_pairs;
</pre>
<p>This method behaves like &quot;header_raw_pairs&quot;, returning a list of field name/value pairs, but the values have been decoded to character strings, when possible.</p> <h3>header_as_obj</h3>
<pre>  my $first_obj = $email-&gt;header_as_obj($field);
  my $nth_obj   = $email-&gt;header_as_obj($field, $index);
  my @all_objs  = $email-&gt;header_as_obj($field);
  my $nth_obj_of_class  = $email-&gt;header_as_obj($field, $index, $class);
  my @all_objs_of_class = $email-&gt;header_as_obj($field, undef, $class);
</pre>
<p>This method returns an object representation of the header value. It instances new object via method &quot;from_mime_string&quot; of specified class. Input argument for that class method is list of the raw MIME-encoded values. If class argument is not specified then class name is taken from the hash %Email::MIME::Header::header_to_class_map via key field. Use class method &quot;Email::MIME::Header-&gt;set_class_for_header($class, $field)&quot; for adding new mapping.</p> <h3>parts</h3>
<p>This returns a list of &quot;Email::MIME&quot; objects reflecting the parts of the message. If it's a single-part message, you get the original object back.</p>
<p>In scalar context, this method returns the number of parts.</p>
<p>This is a stupid method. Don't use it.</p> <h3>subparts</h3>
<p>This returns a list of &quot;Email::MIME&quot; objects reflecting the parts of the message. If it's a single-part message, this method returns an empty list.</p>
<p>In scalar context, this method returns the number of subparts.</p> <h3>body</h3>
<p>This decodes and returns the body of the object <i>as a byte string</i>. For top-level objects in multi-part messages, this is highly likely to be something like &quot;This is a multi-part message in MIME format.&quot;</p> <h3>body_str</h3>
<p>This decodes both the Content-Transfer-Encoding layer of the body (like the &quot;body&quot; method) as well as the charset encoding of the body (unlike the &quot;body&quot; method), returning a Unicode string.</p>
<p>If the charset is known, it is used. If there is no charset but the content type is either &quot;text/plain&quot; or &quot;text/html&quot;, us-ascii is assumed. Otherwise, an exception is thrown.</p> <h3>body_raw</h3>
<p>This returns the body of the object, but doesn't decode the transfer encoding.</p> <h3>decode_hook</h3>
<p>This method is called before the Email::MIME::Encodings &quot;decode&quot; method, to decode the body of non-binary messages (or binary messages, if the &quot;force_decode_hook&quot; method returns true). By default, this method does nothing, but subclasses may define behavior.</p>
<p>This method could be used to implement the decryption of content in secure email, for example.</p> <h3>content_type</h3>
<p>This is a shortcut for access to the content type header.</p> <h3>filename</h3>
<p>This provides the suggested filename for the attachment part. Normally it will return the filename from the headers, but if &quot;filename&quot; is passed a true parameter, it will generate an appropriate &quot;stable&quot; filename if one is not found in the MIME headers.</p> <h3>invent_filename</h3>
<pre>  my $filename = Email::MIME-&gt;invent_filename($content_type);
</pre>
<p>This routine is used by &quot;filename&quot; to generate filenames for attached files. It will attempt to choose a reasonable extension, falling back to <i>dat</i>.</p> <h3>debug_structure</h3>
<pre>  my $description = $email-&gt;debug_structure;
</pre>
<p>This method returns a string that describes the structure of the MIME entity. For example:</p>

<pre>  + multipart/alternative; boundary=&quot;=_NextPart_2&quot;; charset=&quot;BIG-5&quot;
    + text/plain
    + text/html
</pre> <h2>CONFIGURATION</h2>
<p>The variable $Email::MIME::MAX_DEPTH is the maximum depth of parts that will be processed. It defaults to 10, already higher than legitimate mail is ever likely to be. This value may go up over time as the parser is improved.</p>
<p>The variable $Email::MIME::MAX_PARTS is the maximum number of parts that will be processed. It defaults to 100, already higher than legitimate mail is ever likely to be. This value may go up over time as the parser is improved or as research suggests that our starting position was wrong.</p>
<p>Increasing either of these variables risks significant consumption of memory. Test before changing things.</p> <h2>SEE ALSO</h2>
<p>Email::Simple</p> <h2>THANKS</h2>
<p>This module was generously sponsored by Best Practical (http://www.bestpractical.com/), Pete Sergeant, and Pobox.com.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Casey West &lt;casey@geeknest.com&gt;</li> <li>Simon Cozens &lt;simon@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex Vandiver &lt;alexmv@mit.edu&gt;</li> <li>Anirvan Chatterjee &lt;anirvan@users.noreply.github.com&gt;</li> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li> <li>Damian Lukowski &lt;damian.lukowski@credativ.de&gt;</li> <li>Dan Book &lt;grinnz@gmail.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Dotan Dimet &lt;dotan@corky.net&gt;</li> <li>dxdc &lt;dan@element26.net&gt;</li> <li>Eric Wong &lt;e@80x24.org&gt;</li> <li>Geraint Edwards &lt;gedge-oss@yadn.org&gt;</li> <li>ivulfson &lt;9122139+ivulfson@users.noreply.github.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Kurt Anderson &lt;kboth@drkurt.com&gt;</li> <li>Lance A. Brown &lt;lance@bearcircle.net&gt;</li> <li>Matthew Horsfall &lt;wolfsage@gmail.com&gt;</li> <li>memememomo &lt;memememomo@gmail.com&gt;</li> <li>Michael McClimon &lt;michael@mcclimon.org&gt;</li> <li>Mishrakk &lt;48946018+Mishrakk@users.noreply.github.com&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ricardo Signes &lt;rjbs@users.noreply.github.com&gt;</li> <li>Shawn Sorichetti &lt;ssoriche@coloredblocks.com&gt;</li> <li>Tomohiro Hosaka &lt;bokutin@bokut.in&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Simon Cozens and Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
