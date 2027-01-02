---
title: "Debbugs::Mail(3)"
name: "debbugs-mail"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-mail/"
description: "Debbugs::Mail – Outgoing Mail Handling"
---

<p>Debbugs::Mail -- Outgoing Mail Handling</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Mail qw(send_mail_message get_addresses);</code></pre><p>my @addresses = get_addresses('blah blah blah foo@bar.com') send_mail_message(message =&gt; &lt;&lt;END, recipients=&gt;[@addresses]); To: $addresses[0] Subject: Testing</p><p>Testing 1 2 3 END</p><h2>EXPORT TAGS</h2>
<dl> 
<dt>:all -- all functions that can be exported</dt> 

</dl> <h2>FUNCTIONS</h2> <h3>get_addresses</h3>
<pre>     my @addresses = get_addresses('don@debian.org blars@debian.org
                                    kamion@debian.org ajt@debian.org');
</pre>
<p>Given a string containing some e-mail addresses, parses the string using Mail::Address-&gt;parse and returns a list of the addresses.</p> <h3>default_headers</h3>
<pre>      my @head = default_headers(queue_file =&gt; 'foo',
                                 data       =&gt; $data,
                                 msgid      =&gt; $header{'message-id'},
                                 msgtype    =&gt; 'error',
                                 headers    =&gt; [...],
                                );
      create_mime_message(\@headers,
                         ...
                         );
</pre>
<p>This function is generally called to generate the headers for create_mime_message (and anything else that needs a set of default headers.)</p>
<p>In list context, returns an array of headers. In scalar context, returns headers for shoving in a mail message after encoding using encode_headers.</p>
<p><i>options</i></p>
<dl> 
<dt>queue_file -- the queue file which will generate this set of headers (refered to as $nn in lots of the code)</dt> 
 
<dt>data -- the data of the bug which this message involves; can be undefined if there is no bug involved.</dt> 
 
<dt>msgid -- the Message-ID: of the message which will generate this set of headers</dt> 
 
<dt>msgtype -- the type of message that this is.</dt> 
 
<dt>pr_msg -- the pr message field</dt> 
 
<dt>headers -- a set of headers which will override the default headers; these headers will be passed through (and may be reordered.) If a particular header is undef, it overrides the default, but isn't passed through.</dt> 

</dl>
<p><i>default headers</i></p>
<dl> 
<dt>X-Loop -- set to the maintainer e-mail</dt> 
 
<dt>From -- set to the maintainer e-mail</dt> 
 
<dt>To -- set to Unknown recipients</dt> 
 
<dt>Subject -- set to Unknown subject</dt> 
 
<dt>Message-ID -- set appropriately (see code)</dt> 
 
<dt>Precedence -- set to bulk</dt> 
 
<dt>References -- set to the full set of message ids that are known (from data and the msgid option)</dt> 
 
<dt>In-Reply-To -- set to msg id or the msgid from data</dt> 
 
<dt>X-Project-PR-Message -- set to pr_msg with the bug number appended</dt> 
 
<dt>X-Project-PR-Package -- set to the package of the bug</dt> 
 
<dt>X-Project-PR-Keywords -- set to the keywords of the bug</dt> 
 
<dt>X-Project-PR-Source -- set to the source of the bug</dt> 

</dl> <h3>send_mail_message</h3>
<pre>     send_mail_message(message    =&gt; $message,
                       recipients =&gt; [@recipients],
                       envelope_from =&gt; 'don@debian.org',
                      );
</pre>
<dl> 
<dt>message -- message to send out</dt> 
 
<dt>recipients -- recipients to send the message to. If undefed or an empty arrayref, will use '-t' to parse the message for recipients.</dt> 
 
<dt>envelope_from -- envelope_from for outgoing messages</dt> 
 
<dt>encode_headers -- encode headers using RFC1522 (default)</dt> 
 
<dt>parse_for_recipients -- use -t to parse the message for recipients in addition to those specified. [Can be used to set Bcc recipients, for example.]</dt> 

</dl>
<p>Returns true on success, false on failures. All errors are indicated using warn.</p> <h3>encode_headers</h3>
<pre>     $message = encode_heeaders($message);
</pre>
<p>RFC 1522 encodes the headers of a message</p> <h3>rfc822_date</h3>
<pre>     rfc822_date
</pre>
<p>Return the current date in RFC822 format in the UTC timezone</p> <h3>reply_headers</h3>
<pre>     reply_headers(MIME::Parser-&gt;new()-&gt;parse_data(\$data));
</pre>
<p>Generates suggested headers and a body for replies. Primarily useful for use in RFC2368 mailto: entries.</p> <h2>PRIVATE FUNCTIONS</h2> <h3>_send_message</h3>
<pre>     _send_message($message,@sendmail_args);
</pre>
<p>Private function that actually calls sendmail with @sendmail_args and sends message $message.</p>
<p>dies with errors, so calls to this function in send_mail_message should be wrapped in eval.</p>
