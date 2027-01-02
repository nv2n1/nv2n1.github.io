---
title: "Email::MIME::ContentType(3)"
name: "email-mime-contenttype"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-contenttype/"
description: "Email::MIME::ContentType – Parse and build a MIME Content-Type or Content-Disposition Header"
---

<p>Email::MIME::ContentType – Parse and build a MIME Content-Type or Content-Disposition Header</p> <h2>VERSION</h2>
<p>version 1.028</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::MIME::ContentType;
  # Content-Type: text/plain; charset="us-ascii"; format=flowed
  my $ct = 'text/plain; charset="us-ascii"; format=flowed';
  my $data = parse_content_type($ct);
  $data = {
    type       =&gt; "text",
    subtype    =&gt; "plain",
    attributes =&gt; {
      charset =&gt; "us-ascii",
      format  =&gt; "flowed"
    }
  };
  my $ct_new = build_content_type($data);
  # text/plain; charset=us-ascii; format=flowed
  # Content-Type: application/x-stuff;
  #  title*0*=us-ascii'en'This%20is%20even%20more%20;
  #  title*1*=%2A%2A%2Afun%2A%2A%2A%20;
  #  title*2="isn't it!"
  my $ct = q(application/x-stuff;
   title*0*=us-ascii'en'This%20is%20even%20more%20;
   title*1*=%2A%2A%2Afun%2A%2A%2A%20;
   title*2="isn't it!");
  my $data = parse_content_type($ct);
  $data = {
    type       =&gt; "application",
    subtype    =&gt; "x-stuff",
    attributes =&gt; {
      title =&gt; "This is even more ***fun*** isn't it!"
    }
  };
  # Content-Disposition: attachment; filename=genome.jpeg;
  #   modification-date="Wed, 12 Feb 1997 16:29:51 -0500"
  my $cd = q(attachment; filename=genome.jpeg;
    modification-date="Wed, 12 Feb 1997 16:29:51 -0500");
  my $data = parse_content_disposition($cd);
  $data = {
    type       =&gt; "attachment",
    attributes =&gt; {
      filename            =&gt; "genome.jpeg",
      "modification-date" =&gt; "Wed, 12 Feb 1997 16:29:51 -0500"
    }
  };
  my $cd_new = build_content_disposition($data);
  # attachment; filename=genome.jpeg; modification-date="Wed, 12 Feb 1997 16:29:51 -0500"</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>parse_content_type</h3>
<p>This routine is exported by default.</p>
<p>This routine parses email content type headers according to section 5.1 of RFC 2045 and also RFC 2231 (Character Set and Parameter Continuations). It returns a hash as above, with entries for the &quot;type&quot;, the &quot;subtype&quot;, and a hash of &quot;attributes&quot;.</p>
<p>For backward compatibility with a really unfortunate misunderstanding of RFC 2045 by the early implementors of this module, &quot;discrete&quot; and &quot;composite&quot; are also present in the returned hashref, with the values of &quot;type&quot; and &quot;subtype&quot; respectively.</p> <h3>parse_content_disposition</h3>
<p>This routine is exported by default.</p>
<p>This routine parses email Content-Disposition headers according to RFC 2183 and RFC 2231. It returns a hash as above, with entries for the &quot;type&quot;, and a hash of &quot;attributes&quot;.</p> <h3>build_content_type</h3>
<p>This routine is exported by default.</p>
<p>This routine builds email Content-Type header according to RFC 2045 and RFC 2231. It takes a hash as above, with entries for the &quot;type&quot;, the &quot;subtype&quot;, and optionally also a hash of &quot;attributes&quot;. It returns a string representing Content-Type header. Non-ASCII attributes are encoded to UTF-8 according to Character Set section of RFC 2231. Attribute which has more then 78 ASCII characters is split into more attributes accorrding to Parameter Continuations of RFC 2231.</p>
<p>For compatibility reasons with clients which do not support RFC 2231, output string contains also truncated ASCII version of any too long or non-ASCII attribute. Encoding to ASCII is done via Text::Unidecode module. This behavior can cause confusion by 2231-compatible MIME implementations, and can be disabled by setting $Email::MIME::ContentType::STRICT to true.</p> <h3>build_content_disposition</h3>
<p>This routine is exported by default.</p>
<p>This routine builds email Content-Disposition header according to RFC 2182 and RFC 2231. It takes a hash as above, with entries for the &quot;type&quot;, and optionally also a hash of &quot;attributes&quot;. It returns a string representing Content-Disposition header. Non-ASCII or too long attributes are handled in the same way like in build_content_type function.</p> <h2>WARNINGS</h2>
<p>This is not a valid content-type header, according to both RFC 1521 and RFC 2045:</p>

<pre>  Content-Type: type/subtype;
</pre>
<p>If a semicolon appears, a parameter must. &quot;parse_content_type&quot; will carp if it encounters a header of this type, but you can suppress this by setting $Email::MIME::ContentType::STRICT_PARAMS to a false value. Please consider localizing this assignment!</p>
<p>Same applies for &quot;parse_content_disposition&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>Simon Cozens &lt;simon@cpan.org&gt;</li> <li>Casey West &lt;casey@geeknest.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Matthew Green &lt;mrg@eterna.com.au&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Thomas Szukala &lt;ts@abusix.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Simon Cozens.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
