---
title: "Email::Folder(3)"
name: "email-folder"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-folder/"
description: "Email::Folder – read all the messages from a folder as Email::Simple objects"
---

<p>Email::Folder – read all the messages from a folder as Email::Simple objects</p> <h2>VERSION</h2>
<p>version 0.860</p> <h2>SYNOPSIS</h2>
<pre><code> use Email::Folder;
 my $folder = Email::Folder-&gt;new("some_file");
 print join "\n", map { $_-&gt;header("Subject") } $folder-&gt;messages;</code></pre><h2>METHODS</h2> <h3>new($folder, %options)</h3>
<p>Takes the name of a folder, and a hash of options</p>
<p>If a 'reader' option is passed in then that is used as the class to read in messages with.</p> <h3>messages</h3>
<p>Returns a list containing all of the messages in the folder. Can only be called once as it drains the iterator.</p> <h3>next_message</h3>
<p>acts as an iterator. reads the next message from a folder. returns false at the end of the folder</p> <h3>bless_message($message)</h3>
<p>Takes a raw RFC822 message and blesses it into a class.</p>
<p>By default this is an Email::Simple object but can easily be overridden in a subclass.</p>
<p>For example, this simple subclass just returns the raw rfc822 messages, and exposes the speed of the parser.</p>

<pre> package Email::RawFolder;
 use base 'Email::Folder';
 sub bless_message { $_[1] };
 1;
</pre> <h3>reader</h3>
<p>read-only accessor to the underlying Email::Reader subclass instance</p> <h2>SEE ALSO</h2>
<p>Email::LocalDelivery, Email::FolderType, Email::Simple</p> <h2>AUTHORS</h2>
<ul> <li>Simon Wistow &lt;simon@thegestalt.org&gt;</li> <li>Richard Clamp &lt;richardc@unixbeard.net&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Simon Wistow.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
