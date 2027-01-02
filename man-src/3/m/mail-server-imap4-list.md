---
title: "Mail::Server::IMAP4::List(3)"
name: "mail-server-imap4-list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-server-imap4-list/"
description: "Mail::Server::IMAP4::List – folder related IMAP4 answers"
---

<p>Mail::Server::IMAP4::List – folder related IMAP4 answers</p> <h2>SYNOPSIS</h2>
<pre><code>  my $imap = Mail::Server::IMAP4::List-&gt;new(
    folders   =&gt; $folders,   # Mail::Box::Identity
    inbox     =&gt; $inbox,     # Mail::Box
    delimiter =&gt; '#'
  );
  my $imap = Mail::Server::IMAP4::List-&gt;new(user =&gt; $user);
  print $imap-&gt;list(...);        # for LIST command</code></pre> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a (temporary) object to handle the LIST requests for a certain user, based upon a set of folders. The data is kept by Mail::Box::Identity and Mail::Box::Collection objects, which mean that the folders will not be opened to answer these questions.  <pre> -Option   --Default
  delimiter  '/'
  folders    &lt;from user&gt;
  inbox      &lt;from user&gt;
  user       undef
    </pre> </dd>
</dl> <dl> 
<dt>delimiter =&gt; STRING|CODE</dt> 
<dd>Either the constant delimiter, or a code reference which will get passed a folder name and should return the delimiter string used in that name. If that folder name is empty, the default delimiter must be reported. See <b>delimiter()</b> for an example.</dd> 
<dt>folders =&gt; OBJECT</dt> 
<dd>You need to specify either a set of folders explicitly or via the user. Some Mail::Box::Identity OBJECT is needed.</dd> 
<dt>inbox =&gt; BOOLEAN</dt> 
<dd>For now, only used to see whether there is an inbox, so a truth value will do. This may change in the future. By default, the flag is set if &quot;user&quot; inbox is defined.</dd> 
<dt>user =&gt; OBJECT</dt> 
<dd>A Mail::Box::Manage::User OBJECT, representing the user who's folders must get reported.</dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>delimiter</b>( [$foldername] )</dt> 
<dd>Returns the delimiter string. The foldername is only required when a CODE reference was specified at initiation. <p>» example: setting-up an IMAP4 delimiter</p>  <pre>  sub delim($)
  {   my $path = shift;
      my ($delim, $root)
        = $path =~ m/^(#news\.)/ ? ('.', $1)
        : $path =~ m!^/!         ? ('/', '/')
        :                          ('/', '');
      wantarray ? ($delim, $root) : $delim;
  }
  my $list = Mail::Server::IMAP4::List-&gt;new(delimiter =&gt; \&amp;delim, ...);
  print $list-&gt;delimiter('abc/xyz');      # returns a / (slash) and ''
  print $list-&gt;delimiter('#news.feed');   # returns a . (dot)   and $news.
  print $list-&gt;delimiter('');             # returns default delimiter
    </pre> </dd> 
<dt>$obj-&gt;<b>folders</b>()</dt> 
<dd>Returns the Mail::Box::Identity of the toplevel folder.</dd> 
<dt>$obj-&gt;<b>inbox</b>()</dt> 
<dd>Returns the Mail::Box or filename of the INBOX.</dd> 
<dt>$obj-&gt;<b>user</b>()</dt> 
<dd>Returns the Mail::Box::Manage::User object, if defined.</dd>
</dl> <h3>IMAP Commands</h3>
<dl> 
<dt>$obj-&gt;<b>list</b>($base, $pattern)</dt> 
<dd>IMAP's LIST command. The request must be partially decoded, the answer will need to be encoded. <p>» example: using IMAP list</p>  <pre>  my $imap  = Mail::Server::IMAP4::List-&gt;new(delimiter =&gt; \&amp;delim, ...);
  local $&quot;  = ';';
  my @lines = $imap-&gt;list('', '');  # returns the default delimiter
  print &quot;&gt;@{$lines[0]}&lt;&quot;;           #  &gt;(\Noselect);/;&lt;
  my @lines = $imap-&gt;list('#news',''); # specific delimiter
  print &quot;&gt;@{$lines[0]}&lt;&quot;;           #  &gt;(\Noselect);.;&lt;
  my @lines = $imap-&gt;list('top/x/', '%');
  print &quot;&gt;@$_&lt;,&quot; foreach @lines;    #  &gt;();/;/tmp/x/y&lt;,&gt;(\Marked);/;/tmp/x/z&lt;
    </pre> </dd>
</dl> <h2>DETAILS</h2>
<p>See</p>
<dl> 
<dt>RFC2060: &quot;Internet Message Access Protocol IMAP4v1&quot;</dt> 
<dd>sections 6.3.8 (LIST question) and 7.2.2 (LIST answer)</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
