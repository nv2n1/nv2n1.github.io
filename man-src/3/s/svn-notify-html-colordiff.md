---
title: "SVN::Notify::HTML::ColorDiff(3)"
name: "svn-notify-html-colordiff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify-html-colordiff/"
description: "SVN::Notify::HTML::ColorDiff – Subversion activity HTML notification with colorized diff"
---

<p>SVN::Notify::HTML::ColorDiff - Subversion activity HTML notification with colorized diff</p> <h2>Synopsis</h2>
<p>Use svnnotify in post-commit:</p><pre><code>  svnnotify --repos-path "$1" --revision "$2" \
    --to developers@example.com --handler HTML::ColorDiff [options]</code></pre><p>Use the class in a custom script:</p><pre><code>  use SVN::Notify::HTML::ColorDiff;
  my $notifier = SVN::Notify::HTML::ColorDiff-&gt;new(%params);
  $notifier-&gt;prepare;
  $notifier-&gt;execute;</code></pre><h2>Description</h2>
<p>This subclass of SVN::Notify::HTML sends HTML formatted email messages for Subversion activity, and if the &quot;with_diff&quot; parameter is specified (but not &quot;attach_diff&quot;), then a pretty colorized version of the diff will be included, rather than the plain text diff output by SVN::Notify::HTML.</p> <h2>Usage</h2>
<p>To use SVN::Notify::HTML::ColorDiff, simply follow the instructions in SVN::Notify, but when using <i>svnnotify</i>, specify &quot;--handler HTML::ColorDiff&quot;.</p> <h2>Instance Interface</h2> <h3>Instance Methods</h3>
<p><i>output_css</i></p>

<pre>  $notifier-&gt;output_css($file_handle);
</pre>
<p>This method starts outputs the CSS for the HTML message. SVN::Notify::HTML::ColorDiff adds extra CSS to its output so that it can nicely style the diff.</p>
<p><i>output_diff</i></p>

<pre>  $notifier-&gt;output_diff($out_file_handle, $diff_file_handle);
</pre>
<p>Reads the diff data from $diff_file_handle and prints it to $out_file_handle for inclusion in the notification message. The diff is output with nice colorized HTML markup. Each line of the diff file is escaped by &quot;HTML::Entities::encode_entities()&quot;.</p>
<p>If there are any &quot;diff&quot; filters, this method will do no HTML formatting, but redispatch to SVN::Notify::output_diff. See Writing Output Filters for details on filters.</p> <h2>See Also</h2>
<dl> 
<dt>SVN::Notify</dt> 
 
<dt>SVN::Notify::HTML</dt> 
 
<dt>CVSspam &lt;http://www.badgers-in-foil.co.uk/projects/cvsspam/&gt;</dt> 

</dl> <h2>To Do</h2>
<ul> <li>Add inline emphasis just on the text that changed between two lines, like this: &lt;http://www.badgers-in-foil.co.uk/projects/cvsspam/example.html&gt;.</li> <li>Add links to To Do stuff to the top of the email, as pulled in from the diff. This might be tricky, since the diff is currently output <i>after</i> the message body. Maybe use absolute positioning CSS?</li>
</ul> <h2></h2> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2004-2018 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
