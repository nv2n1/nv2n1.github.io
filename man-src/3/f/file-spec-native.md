---
title: "File::Spec::Native(3)"
name: "file-spec-native"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-native/"
description: "File::Spec::Native – Use native OS implementation of File::Spec from a subclass"
---

<p>File::Spec::Native – Use native OS implementation of File::Spec from a subclass</p> <h2>VERSION</h2>
<p>version 1.004</p> <h2>SYNOPSIS</h2>
<pre><code>  # This serves little purpose on its own but can be useful in some situations
  # For example:
  use Path::Class 0.24;
  # convert foreign file type into native type
  # without having to know what the current OS is
  foreign_file(Win32 =&gt; $win32_path)-&gt;as_foreign("Native");
  # or to build a file-spec dynamically (possibly taking the type from input):
  my $type = get_requested_file_spec(); # can return "Native"
  foreign_file($type =&gt; $file_path);
  # having $type be "Native" is an alternative to having to do:
  my $file = $type ? foreign_file($type, $file_path) : file($file_path);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a stupid hack to make the default File::Spec behavior available from a subclass. This can be useful when using another module that expects a subclass of File::Spec but you want to use the current, native OS format (automatically detected by File::Spec).</p>
<p>For example: &quot;as_foreign&quot; in Path::Class (as of version 0.24) allows you to translate a Path::Class object from one OS format to another. However, there is no way to specify that you want to translate the path into the current, native OS format without guessing at what that format is (which may include peeking into @File::Spec::ISA).</p>
<p>This module @ISA File::Spec.</p> <h2>SEE ALSO</h2>
<ul> <li>File::Spec</li> <li>Path::Class</li> <li>&lt;https://rt.cpan.org/Ticket/Display.html?id=49721&gt;</li>
</ul> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc File::Spec::Native
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<dl> 
<dt>•</dt> 
<dd>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://metacpan.org/release/File-Spec-Native&gt;</p> </dd>
</dl> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-file-spec-native at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=File-Spec-Native&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>&lt;https://github.com/rwstauner/File-Spec-Native&gt;</p>

<pre>  git clone https://github.com/rwstauner/File-Spec-Native.git
</pre> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
