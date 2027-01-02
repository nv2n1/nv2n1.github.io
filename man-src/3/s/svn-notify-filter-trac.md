---
title: "SVN::Notify::Filter::Trac(3)"
name: "svn-notify-filter-trac"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify-filter-trac/"
description: "SVN::Notify::Filter::Trac – Filter SVN::Notify output in Trac format"
---

<p>SVN::Notify::Filter::Trac - Filter SVN::Notify output in Trac format</p> <h2>Synopsis</h2>
<p>Use svnnotify in post-commit:</p><pre><code>  svnnotify --p "$1" --r "$2" --to you@example.com --handler HTML \
  --filter Trac --trac-url http://trac.example.com</code></pre><p>Use the class in a custom script:</p><pre><code>  use SVN::Notify;
  my $notifier = SVN::Notify-&gt;new(
      repos_path =&gt; $path,
      revision   =&gt; $rev,
      to         =&gt; 'you@example.com',
      handler    =&gt; 'HTML::ColorDiff',
      filters    =&gt; [ 'Trac' ],
      trac_url   =&gt; 'http://trac.example.com/',
  );
  $notifier-&gt;prepare;
  $notifier-&gt;execute;</code></pre><h2>Description</h2>
<p>This module filters SVN::Notify log message output from Trac markup into HTML. Essentially, this means that if you write your commit log messages using Trac wiki markup and like to use SVN::Notify::HTML or SVN::Notify::HTML::ColorDiff to format your commit notifications, you can use this filter to convert the Trac formatting in the log message to HTML.</p>
<p>If you specify an extra argument, &quot;trac_url&quot; (or the &quot;--trac-url&quot; parameter to &quot;svnnotify&quot;), it will be used to generate Trac links for revision numbers and the like in your log messages.</p> <h2>See Also</h2>
<dl> 
<dt>SVN::Notify</dt> 
 
<dt>svnnotify</dt> 

</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2008-2016 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
