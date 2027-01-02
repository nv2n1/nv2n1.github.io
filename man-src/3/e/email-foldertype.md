---
title: "Email::FolderType(3)"
name: "email-foldertype"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-foldertype/"
description: "Email::FolderType – Email::FolderType - determine the type of a mail folder"
---

<p>Email::FolderType – Email::FolderType - determine the type of a mail folder</p> <h2>VERSION</h2>
<p>version 0.814</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::FolderType qw(folder_type);
  print folder_type "~/mymbox";     # prints 'Mbox'
  print folder_type "~/a_maildir/"; # prints 'Maildir'
  print folder_type "some_mh/.";    # prints 'MH'
  print folder_type "an_archive//"; # prints 'Ezmlm'</code></pre><h2>DESCRIPTION</h2>
<p>Provides a utility subroutine for detecting the type of a given mail folder.</p> <h2>SUBROUTINES</h2> <h3>folder_type &lt;path&gt;</h3>
<p>Automatically detects what type of mail folder the path refers to and returns the name of that type.</p>
<p>It primarily bases the type on the suffix of the path given.</p>

<pre>  Suffix | Type
 --------+---------
  /      | Maildir
  /.     | MH
  //     | Ezmlm
</pre>
<p>In case of no known suffix it checks for a known file structure. If that doesn't work out it defaults to &quot;Mbox&quot; although, if the &quot;Mbox&quot; matcher has been overridden or the default changed (see <b>DEFAULT MATCHER</b> below) then it will return undef.</p> <h3>matchers</h3>
<p>Returns a list of all the matchers available to the system.</p> <h2>DEFAULT MATCHER</h2>
<p>Currently the default matcher is &quot;Mbox&quot; and therefore it is always checked last and always returns 1.</p>
<p>If you really want to change this then you should override &quot;Email::FolderType::Mbox::match&quot; and/or change the variable $Email::FolderType::DEFAULT to be something other than 'Mbox'.</p>

<pre>        use Email::FolderType;
        use Email::FolderType::Mbox;
        $Email::FolderType::DEFAULT = 'NewDefault';
    package Email::FolderType::Mbox;
    sub match { return (defined $_[0] &amp;&amp; -f $_[0]) }
        package Email::FolderType::NewDefault;
        sub match { return (defined $_[0] &amp;&amp; $_[0] =~ m!some crazy pattern!) }
        1;
</pre> <h2>REGISTERING NEW TYPES</h2>
<p>&quot;Email::FolderType&quot; briefly flirted with a rather clunky &quot;register_type&quot; method for registering new matchers but, in retrospect that wasn't a great idea.</p>
<p>Instead, in this version we've reverted to a &quot;Module::Pluggable&quot; based system - any classes in the &quot;Email::FolderType::&quot; namespace will be interrogated to see if they have a c&lt;match&gt; method.</p>
<p>If they do then it will be passed the folder name. If the folder matches then the match function should return 1. For example ...</p>

<pre>    package Email::FolderType::GzippedMbox;
    sub match {
        my $folder = shift;
        return (-f $folder &amp;&amp; $folder =~ /.gz$/);
    }
    1;
</pre>
<p>These can even be defined inline ...</p>

<pre>    #!perl -w
    use strict;
    use Email::Folder;
    use Email::LocalDelivery;
    # copy all mail from an IMAP folder
    my $folder = Email::Folder-&gt;new('imap://example.com'); # read INBOX
    for ($folder-&gt;messages) {
        Email::LocalDelivery-&gt;deliver($_-&gt;as_string, 'local_mbox');
    }
    package Email::FolderType::IMAP;
    sub match {
        my $folder = shift;
        return $folder =~ m!^imap://!;
    }
    1;
</pre>
<p>If there is demand for a compatability shim for the old &quot;register_type&quot; method then we can implement one. Really though, this is much better in the long run.</p> <h2>AUTHOR</h2>
<p>Simon Wistow &lt;simon@thegestalt.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Simon Wistow.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
