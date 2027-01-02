---
title: "Email::Folder::Mbox(3)"
name: "email-folder-mbox"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-folder-mbox/"
description: "Email::Folder::Mbox – reads raw RFC822 mails from an mbox file"
---

<p>Email::Folder::Mbox – reads raw RFC822 mails from an mbox file</p> <h2>VERSION</h2>
<p>version 0.860</p> <h2>SYNOPSIS</h2>
<pre><code>This isa Email::Folder::Reader - read about its API there.</code></pre><h2>DESCRIPTION</h2>
<p>Does exactly what it says on the tin - fetches raw RFC822 mails from an mbox.</p>
<p>The mbox format is described at http://www.qmail.org/man/man5/mbox.html</p>
<p>We attempt to read an mbox as through it's the mboxcl2 variant, falling back to regular mbox mode if there is no &quot;Content-Length&quot; header to be found.</p> <h3>OPTIONS</h3>
<p>The new constructor takes extra options.</p>
<dl> 
<dt>&quot;fh&quot;</dt> 
<dd>When filename is set to &quot;FH&quot; than Email::Folder::Mbox will read mbox archive from filehandle &quot;fh&quot; instead from disk file &quot;filename&quot;.</dd> 
<dt>&quot;eol&quot;</dt> 
<dd>This indicates what the line-ending style is to be. The default is &quot;\n&quot;, but for handling files with mac line-endings you would want to specify &quot;eol =&gt; &quot;\x0d&quot;&quot;</dd> 
<dt>&quot;jwz_From_&quot;</dt> 
<dd>The value is taken as a boolean that governs what is used match as a message separator. <p>If false we use the mutt style</p>  <pre> /^From \S+\s+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)/
 /^From (?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)/;
    </pre> <p>If true we use</p>  <pre> /^From /
    </pre> <p>In deference to this extract from &lt;http://www.jwz.org/doc/content-length.html&gt;</p>  <pre>  Essentially the only safe way to parse that file format is to
  consider all lines which begin with the characters ``From ''
  (From-space), which are preceded by a blank line or
  beginning-of-file, to be the division between messages.  That is, the
  delimiter is &quot;\n\nFrom .*\n&quot; except for the very first message in the
  file, where it is &quot;^From .*\n&quot;.
  Some people will tell you that you should do stricter parsing on
  those lines: check for user names and dates and so on.  They are
  wrong.  The random crap that has traditionally been dumped into that
  line is without bound; comparing the first five characters is the
  only safe and portable thing to do. Usually, but not always, the next
  token on the line after ``From '' will be a user-id, or email
  address, or UUCP path, and usually the next thing on the line will be
  a date specification, in some format, and usually there's nothing
  after that.  But you can't rely on any of this.
    </pre> <p>Defaults to false.</p> </dd> 
<dt>&quot;unescape&quot;</dt> 
<dd>This boolean value indicates whenever lines which starts with  <pre> /^&gt;+From /
    </pre> <p>should be unescaped (= removed leading '&gt;' char). This is needed for mboxrd and mboxcl variants. But there is no way to detect for used mbox variant, so default value is false.</p> </dd> 
<dt>&quot;seek_to&quot;</dt> 
<dd>Seek to an offset when opening the mbox. When used in combination with -&gt;tell you may be able to resume reading, with a trailing wind.</dd> 
<dt>&quot;next_message&quot;</dt> 
<dd>This returns next message as string</dd> 
<dt>&quot;next_messageref&quot;</dt> 
<dd>This returns next message as ref to string</dd> 
<dt>&quot;tell&quot;</dt> 
<dd>This returns the current filehandle position in the mbox.</dd> 
<dt>&quot;next_from&quot;</dt> 
<dd>This returns the From_ line for next message. Call it before -&gt;next_message.</dd> 
<dt>&quot;messageid&quot;</dt> 
<dd>This returns the messageid of last read message. Call if after -&gt;next_message.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Simon Wistow &lt;simon@thegestalt.org&gt;</li> <li>Richard Clamp &lt;richardc@unixbeard.net&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Simon Wistow.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
