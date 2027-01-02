---
title: "Email::Folder::Reader(3)"
name: "email-folder-reader"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-folder-reader/"
description: "Email::Folder::Reader – reads raw RFC822 mails from a box"
---

<p>Email::Folder::Reader – reads raw RFC822 mails from a box</p> <h2>VERSION</h2>
<p>version 0.860</p> <h2>SYNOPSIS</h2>
<pre><code> use Email::Folder::Reader;
 my $box = Email::Folder::Reader-&gt;new('somebox');
 print $box-&gt;messages;</code></pre><p>or, as an iterator</p><pre><code> use Email::Folder::Reader;
 my $box = Email::Folder::Reader-&gt;new('somebox');
 while ( my $mail = $box-&gt;next_message ) {
     print $mail;
 }</code></pre><h2>METHODS</h2> <h3>new($filename, %options)</h3>
<p>your standard class-method constructor</p> <h3>-&gt;next_message</h3>
<p>returns the next message from the box, or false if there are no more</p> <h3>-&gt;messages</h3>
<p>Returns all the messages in a box</p> <h2>AUTHORS</h2>
<ul> <li>Simon Wistow &lt;simon@thegestalt.org&gt;</li> <li>Richard Clamp &lt;richardc@unixbeard.net&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Simon Wistow.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
