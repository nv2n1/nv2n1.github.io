---
title: "SVN::Notify::Alternative(3)"
name: "svn-notify-alternative"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify-alternative/"
description: "SVN::Notify::Alternative – MIME multipart/alternative notification"
---

<p>SVN::Notify::Alternative - MIME multipart/alternative notification</p> <h2>Synopsis</h2>
<p>Use svnnotify in post-commit:</p><pre><code>  svnnotify --repos-path "$1" --revision "$2" \
    --to developers@example.com --handler Alternative [options]</code></pre><p>For example:</p><pre><code>  svnnotify --repos-path "$1" --revision "$2" \
    --to developers@example.com --handler Alternative \
    --alternative HTML::ColorDiff</code></pre><p>Use the class in a custom script:</p><pre><code>  use SVN::Notify::Alternative;
  my $notifier = SVN::Notify::Alternative-&gt;new(%params);
  $notifier-&gt;prepare;
  $notifier-&gt;execute;</code></pre><h2>Description</h2>
<p>This subclass of SVN::Notify sends MIME multipart/alternative email messages for Subversion activity. The messages contain both the standard SVN::Notify plain text change notification and one or more alternative formats of the message. The default alternative format is HTML.</p>
<p>Note that this means that many or all of the processing of a subversion commit will be executed multiple times, once for the plain text version and then again for each alternative version. This will therefore increase resource usage on your Subversion server (mainly processor time, but also possibly memory).</p>
<p>It also means that the size of the outgoing message will increase for each alternative. If you're using &quot;--with-diff&quot;, then those messages could be very large indeed for large commits. If, however, you use &quot;--attach-diff&quot;, the diff will only be attached to the last alternative.</p> <h2>Usage</h2>
<p>To use SVN::Notify::Alternative, simply follow the instructions in SVN::Notify, but when using <i>svnnotify</i>, use the &quot;--alternative&quot; option to add one or more alternative formats.</p> <h2>Class Interface</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $notifier = SVN::Notify::Alternative-&gt;new(%params);
</pre>
<p>Constructs and returns a new SVN::Notify object. All parameters supported by SVN::Notity are supported here, as are the options of all specified alternative formats, but SVN::Notify::Alternative supports an additional parameter:</p>
<dl> 
<dt>alternatives</dt> 
<dd> <pre>  svnnotify --alternative HTML
  svnnotify --alt HTML --alt HTML::ColorDiff
    </pre> <p>An array reference that specifies the SVN::Notify handlers (subclasses) to be used for formatting the alternative parts of the notification message. The command-line option may be called as either &quot;--alternative&quot; or &quot;--alt&quot;, and the value is the same as that of the SVN::Notify &quot;--handler&quot; parameter, i.e. the module name without the &quot;SVN::Notify::&quot; prefix. Specify the option multiple times to specify multiple alternative handlers. Defaults to &quot;['HTML']&quot; if not specified.</p> </dd>
</dl> <h2>Instance Interface</h2> <h3>Instance Methods</h3>
<p><i>output</i></p>

<pre>  $notifier-&gt;output($file_handle);
</pre>
<p>Overrides the &quot;output()&quot; method of SVN::Notify to replace the standard message output with a MIME &quot;multipart/alternative&quot; skeleton. It then creates new instances of the standard SVN::Notify plain text formatter and each of the configured alternative formatters, and uses those instances to fill in the alternative parts of the message. If &quot;attach_diff&quot; is true, it will be used only in the last alternative to be output, which should also be the richest format.</p> <h3>Accessors</h3>
<p>In addition to those supported by SVN::Notify, SVN::Notify::Alternative supports the following accessors:</p>
<p><i>alternatives</i></p>

<pre>  my $alts = $notify-&gt;alternatives;
  $notify-&gt;alternatives($alts);
</pre>
<p>Gets or sets the value of the &quot;alternatives&quot; attribute, which must always be set to an array reference.</p> <h2>See Also</h2>
<dl> 
<dt>SVN::Notify</dt> 

</dl> <h2>Authors</h2>
<p>Jukka Zitting &lt;jz@yukatan.fi&gt;</p>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2005 Jukka Zitting and 2005-2016 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
