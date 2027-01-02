---
title: "Debbugs::MIME(3)"
name: "debbugs-mime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-mime/"
description: "Debbugs::MIME – Mime handling routines for debbugs"
---

<p>Debbugs::MIME -- Mime handling routines for debbugs</p> <h2>SYNOPSIS</h2>
<pre><code> use Debbugs::MIME qw(parse decode_rfc1522);</code></pre> <h2>BUGS</h2>
<p>None known.</p> <h3>create_mime_message</h3>
<pre>     create_mime_message([To=&gt;'don@debian.org'],$body,[$attach1, $attach2],$include_date);
</pre>
<p>Creates a MIME encoded message with headers given by the first argument, and a message given by the second.</p>
<p>Optional attachments can be specified in the third arrayref argument.</p>
<p>Whether to include the date in the header is the final argument; it defaults to true, setting the Date header if one is not already present.</p>
<p>Headers are passed directly to MIME::Entity::build, the message is the first attachment.</p>
<p>Each of the elements of the attachment arrayref is attached as an rfc822 message if it is a scalar or an arrayref; otherwise if it is a hashref, the contents are passed as an argument to MIME::Entity::attach</p> <h3>decode_rfc1522</h3>
<pre>    decode_rfc1522('=?iso-8859-1?Q?D=F6n_Armstr=F3ng?= &lt;don@donarmstrong.com&gt;')
</pre>
<p>Turn RFC-1522 names into the UTF-8 equivalent.</p> <h3>encode_rfc1522</h3>
<pre>     encode_rfc1522('Dön Armströng &lt;don@donarmstrong.com&gt;')
</pre>
<p>Encodes headers according to the RFC1522 standard by calling MIME::Words::encode_mimeword on distinct words as appropriate.</p> <h3></h3>
<pre>    $header = handle_escaped_commas('','From: ')
</pre>
<p>Handle commas in addresses which have been RFC1522 escaped and now need to be quoted to avoid parsing as a record separator.</p>
