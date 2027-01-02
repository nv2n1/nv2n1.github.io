---
title: "DIME::Payload(3)"
name: "dime-payload"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dime-payload/"
description: "DIME::Payload – implementation of a payload of a DIME message"
---

<p>DIME::Payload – implementation of a payload of a DIME message</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a standard DIME message from an existing file
  # and a string
  use DIME::Payload;
  $payload1 = DIME::Payload-&gt;new();
  $payload1-&gt;attach(Path =&gt; 'existingfile.jpg',
                    MIMEType =&gt; 'image/jpeg',
                    Dynamic =&gt; 1);
  $payload2 = DIME::Payload-&gt;new();
  my $data = 'Hello World!!!';
  $payload2-&gt;attach(Data =&gt; \$data,     
                    MIMEType =&gt; 'text/plain');
  my $message = DIME::Message-&gt;new();
  $message-&gt;add_payload($payload1);
  $message-&gt;add_payload($payload2);</code></pre><h2>DESCRIPTION</h2>
<p>DIME::Payload represents the content of DIME message. A message is composed of one or many Payload objects.</p>
<p>There are two types of DIME payloads: chunked and not chunked. A DIME message that isn't chunked has only one record with all the Payload content. A chunked message is splited in several records, allowing to sender and receiver process the content without know the total size of this.</p> <h2>CHUNKED AND DYNAMIC CONTENT</h2>
<p>To create a chunked message you have to specify the Chunked key:</p>

<pre>        # This create a dynamic payload with records of 16384 bytes
        my $payload = DIME::Payload-&gt;new();
        $payload-&gt;attach(Path =&gt; 'bigfile.avi',
                         Chunked =&gt; 16384,
                         Dynamic =&gt; 1);
        # You can encode all the payload at once:
        my $dime_encoded_message = ${$payload-&gt;print_data()};
        # Or, if you prefer, you can generate each chunk
        my $ret;
        do
        {
                $chunk = ${$payload-&gt;print_chunk_data()};
        } while ($chunk ne '');
</pre>
<p>The Dynamic key is used to avoid load all the file in memory. What DIME::Payload does is to open the file and, when it need more content, read from the file. If you don't set the Dynamic key, all the data is loaded in memory.</p> <h2>CONTENT TYPE</h2>
<p>To specify the type of content of a Payload, you should use the MIMEType and URIType keys:</p>

<pre>        # MIME media-type
        my $payload = DIME::Payload-&gt;new();
        $payload-&gt;attach(Path =&gt; 'image.jpg',
                         MIMEType =&gt; 'image/jpeg');
        # absolute URI 
        my $payload = DIME::Payload-&gt;new();
        $payload-&gt;attach(Path =&gt; 'message.xml',
                         URIType =&gt; 'http://schemas.xmlsoap.org/soap/envelope/');
</pre> <h2>PAYLOAD IDENTIFIER</h2>
<p>When you create a new Payload, a unique identifier is generated automatically. You can get/set it with the <b>id()</b> method:</p>

<pre>        my $payload = DIME::Payload-&gt;new();
        print $payload-&gt;id();
</pre> <h2>AUTHOR</h2>
<p>Domingo Alcazar Larrea, &lt;dalcazar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 Domingo Alcázar Larrea</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307</p>
