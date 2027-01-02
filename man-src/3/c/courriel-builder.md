---
title: "Courriel::Builder(3)"
name: "courriel-builder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-builder/"
description: "Courriel::Builder – Build emails with sugar"
---

<p>Courriel::Builder – Build emails with sugar</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>    use Courriel::Builder;
    my $email = build_email(
        subject('An email for you'),
        from('joe@example.com'),
        to( 'jane@example.com', 'alice@example.com' ),
        header( 'X-Generator' =&gt; 'MyApp' ),
        plain_body($plain_text),
        html_body(
            $html,
            attach('path/to/image.jpg'),
            attach('path/to/other-image.jpg'),
        ),
        attach('path/to/spreadsheet.xls'),
        attach( content =&gt; $file_content ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some sugar syntax for emails of all shapes sizes, from simple emails with a plain text body to emails with both plain and html bodies, html with attached images, etc.</p> <h2>API</h2>
<p>This module exports all of the following functions by default. It uses Sub::Exporter under the hood, which means you can easily import the functions with different names. See Sub::Exporter for details.</p> <h3>build_email( ... )</h3>
<p>This function returns a new Courriel object. It takes the results of all the other functions you call as input.</p>
<p>It expects you to pass in a body of some sort, whether text, html, or both, and will throw an error if you don't.</p>
<p>It will add Date and Message-ID headers to your email if you don't provide them, ensuring that the email is RFC-compliant.</p> <h3>subject($subject)</h3>
<p>This sets the subject of the email. It expects a single string. You can pass an empty string, but not &quot;undef&quot;.</p> <h3>from($from)</h3>
<p>This sets the From header of the email. It expects a single string or an object with a &quot;format()&quot; method like &quot;Email::Address::XS&quot;.</p> <h3>to($from)</h3>
<p>This sets the To header of the email. It expects a list of strings and/or objects with a &quot;format()&quot; method like &quot;Email::Address::XS&quot;.</p> <h3>cc($from)</h3>
<p>This sets the Cc header of the email. It expects a list of strings and/or objects with a &quot;format()&quot; method like &quot;Email::Address::XS&quot;.</p> <h3>header( $name =&gt; $value )</h3>
<p>This sets a header's value. You can call it as many times as you want, and you can call it more than once with the same header name to set multiple values for that header.</p> <h3>plain_body( ... )</h3>
<p>This defines a plain text body for the email. You can call it with a single argument, a scalar or reference to a scalar. This creates a text/plain part based on the content you provide in that argument. By default, the charset for the body is UTF-8 and the encoding is base64.</p>
<p>You can also call this function with a hash of options. It accepts the following options:</p>
<ul> <li>content <p>The content of the body. This can be a string or scalar reference.</p> </li> <li>charset <p>The charset for the body. This defaults to UTF-8.</p> </li> <li>encoding <p>The encoding for the body. This defaults to base64. Other valid values are quoted-printable, 7bit, and 8bit.</p> <p>It is strongly recommended that you let Courriel handle the transfer encoding for you.</p> </li>
</ul> <h3>html_body( ... )</h3>
<p>This accepts the same arguments as the &quot;plain_body()&quot; function.</p>
<p>You can <i>also</i> pass in the results of one or more calls to the &quot;attach()&quot; function. If you pass in attachments, it creates a multipart/related email part, which lets you refer to images by the Content-ID using the &quot;cid:&quot; URL scheme.</p> <h3>attach( ... )</h3>
<p>This function creates an attachment for the email. In the simplest form, you can pass it a single argument, which should be a path to a file on disk. This file will be attached to the email.</p>
<p>You can also pass a hash of options. The valid keys are:</p>
<ul> <li>file <p>The file to attach to the email. You can also pass the content explicitly.</p> </li> <li>content <p>The content of the attachment. This can be a string or scalar reference.</p> </li> <li>filename <p>You can set the filename that will be used in the attachment's Content-Disposition header. If you pass a &quot;file&quot; parameter, that will be used when this isn't provided. If you pass as &quot;content&quot; parameter, then there will be no filename set for the attachment unless you pass a &quot;filename&quot; parameter as well.</p> </li> <li>mime_type <p>You can explicitly set the mime type for the attachment. If you don't, this function will use File::LibMagic to try to figure out the mime type for the attachment.</p> </li> <li>content_id <p>This will set the Content-ID header for the attachment. If you're creating a HTML body with &quot;cid:&quot; scheme URLs, you'll need to set this for each attachment that the HTML body refers to.</p> <p>The id will be wrapped in angle brackets (&quot;&lt;id-goes-here&gt;&quot;) when set as a header.</p> </li>
</ul> <h2>COOKBOOK</h2>
<p>Some examples of how to build different types of emails.</p> <h3>Simple Email With Plain Text Body</h3>
<pre>    my $email = build_email(
        subject('An email for you'),
        from('joe@example.com'),
        to( 'jane@example.com', 'alice@example.com' ),
        plain_body($plain_text),
    );
</pre>
<p>This creates an email with a single text/plain part.</p> <h3>Simple Email With HTML Body</h3>
<pre>    my $email = build_email(
        subject('An email for you'),
        from('joe@example.com'),
        to( 'jane@example.com', 'alice@example.com' ),
        html_body($html_text),
    );
</pre>
<p>This creates an email with a single text/html part.</p> <h3>Email With Both Plain and HTML Bodies</h3>
<pre>    my $email = build_email(
        subject('An email for you'),
        from('joe@example.com'),
        to( 'jane@example.com', 'alice@example.com' ),
        plain_body($plain_text),
        html_body($html_text),
    );
</pre>
<p>This creates an email with this structure:</p>

<pre>    multipart/alternative
      |
      |-- text/plain (disposition = inline)
      |-- text/html  (disposition = inline)
</pre> <h3>Email With Both Plain and HTML Bodies and Inline Images</h3>
<pre>    my $email = build_email(
        subject('An email for you'),
        from('joe@example.com'),
        to( 'jane@example.com', 'alice@example.com' ),
        plain_body($plain_text),
        html_body(
            $html_text,
            attach(
                file       =&gt; 'path/to/image1.jpg',
                content_id =&gt; 'image1',
            ),
            attach(
                file       =&gt; 'path/to/image2.jpg',
                content_id =&gt; 'image2',
            ),
        ),
    );
</pre>
<p>This creates an email with this structure:</p>

<pre>    multipart/alternative
      |
      |-- text/plain (disposition = inline)
      |-- multipart/related
            |
            |-- text/html  (disposition = inline)
            |-- image/jpeg (disposition = attachment, Content-ID = image1)
            |-- image/jpeg (disposition = attachment, Content-ID = image2)
</pre> <h3>Email With Both Plain and HTML Bodies and Attachments</h3>
<pre>    my $email = build_email(
        subject('An email for you'),
        from('joe@example.com'),
        to( 'jane@example.com', 'alice@example.com' ),
        plain_body($plain_text),
        html_body(
            $html_text,
        ),
        attach('path/to/spreadsheet.xls'),
        attach( content =&gt; \$png_image_content ),
    );
</pre>
<p>This creates an email with this structure:</p>

<pre>    multipart/mixed
      |
      |-- multipart/alternative
      |     |
      |     |-- text/plain (disposition = inline)
      |     |-- text/html  (disposition = inline)
      |
      |-- application/vnd.ms-excel (disposition = attachment)
      |-- image/png                (disposition = attachment)
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Courriel/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Courriel can be found at &lt;https://github.com/houseabsolute/Courriel&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
