---
title: "Template::Tiny(3)"
name: "template-tiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-tiny/"
description: "Template::Tiny – Template Toolkit reimplemented in as little code as possible"
---

<p>Template::Tiny – Template Toolkit reimplemented in as little code as possible</p> <h2>VERSION</h2>
<p>version 1.16</p> <h2>SYNOPSIS</h2>
<pre><code>  my $template = Template::Tiny-&gt;new(
      TRIM =&gt; 1,
  );
  # Print the template results to STDOUT
  $template-&gt;process( &lt;&lt;'END_TEMPLATE', { foo =&gt; 'World' } );
  Hello [% foo %]!
  END_TEMPLATE</code></pre><h2>DESCRIPTION</h2>
<p><b>Template::Tiny</b> is a reimplementation of a subset of the functionality from Template Toolkit in as few lines of code as possible.</p>
<p>It is intended for use in light-usage, low-memory, or low-cpu templating situations, where you may need to upgrade to the full feature set in the future, or if you want the retain the familiarity of TT-style templates.</p>
<p>For the subset of functionality it implements, it has fully-compatible template and stash API. All templates used with <b>Template::Tiny</b> should be able to be transparently upgraded to full Template Toolkit.</p>
<p>Unlike Template Toolkit, <b>Template::Tiny</b> will process templates without a compile phase (but despite this is still quicker, owing to heavy use of the Perl regular expression engine.</p> <h3>SUPPORTED USAGE</h3>
<p>Unless otherwise specified, the default Template Toolkit &quot;[% %]&quot; tag style is used. If you want to use different opening and closing tags, specify these when creating your <b>Template::Tiny</b> object:</p>

<pre>    my $template = Template::Tiny-&gt;new( start_tag =&gt; '&lt;%', end_tag =&gt; '%&gt;' );
</pre>
<p>(for the remainder of the documentation, &quot;[% %]&quot; tags are assumed)</p>
<p>Both the &quot;[%+ +%]&quot; style explicit whitespace and the &quot;[%- -%]&quot; style explicit chomp <b>are</b> support, although the &quot;[%+ +%]&quot; version is unneeded in practice as <b>Template::Tiny</b> does not support default-enabled &quot;PRE_CHOMP&quot; or &quot;POST_CHOMP&quot;.</p>
<p>Variable expressions in the form &quot;[% foo.bar.baz %]&quot; <b>are</b> supported.</p>
<p>Appropriate simple behaviours for &quot;ARRAY&quot; references, &quot;HASH&quot; references and objects are supported. &quot;VMethods&quot; such as [% array.length %] are <b>not</b> supported at this time.</p>
<p>&quot;IF&quot;, &quot;ELSE&quot; and &quot;UNLESS&quot; conditional blocks <b>are</b> supported, but only with simple &quot;[% foo.bar.baz %]&quot; conditions.</p>
<p>Support for looping (or rather iteration) is available in simple &quot;[% FOREACH item IN list %]&quot; form <b>is</b> supported. Other loop structures are <b>not</b> supported. Because support for arbitrary or infinite looping is not available, <b>Template::Tiny</b> templates are not turing complete. This is intentional.</p>
<p>All of the four supported control structures &quot;IF&quot;/&quot;ELSE&quot;/&quot;UNLESS&quot;/&quot;FOREACH&quot; can be nested to arbitrary depth.</p>
<p>The treatment of &quot;_private&quot; hash and method keys is compatible with Template Toolkit, returning null or false rather than the actual content of the hash key or method.</p>
<p>Anything beyond the above is currently out of scope.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $template = Template::Tiny-&gt;new(
      TRIM      =&gt; 1,
      start_tag =&gt; '&lt;%',
      end_tag   =&gt; '%&gt;',
  );
</pre>
<p>The &quot;new&quot; constructor is provided for compatibility with Template Toolkit.</p>
<p>The only parameters currently supported are:</p>
<dl> 
<dt>TRIM</dt> 
<dd>Removes leading and trailing whitespace from processed templates)</dd> 
<dt>start_tag</dt> 
<dd>Changes the starting tag identifier from &quot;[%&quot;</dd> 
<dt>end_tag</dt> 
<dd>Changes the ending tag identifier from &quot;%]&quot;</dd>
</dl>
<p>Additional parameters can be provided without error, but will be ignored.</p> <h3>process</h3>
<pre>  # DEPRECATED: Return template results (emits a warning)
  my $text = $template-&gt;process( \$input, $vars );
  # Print template results to STDOUT
  $template-&gt;process( \$input, $vars );
  # Generate template results into a variable
  my $output = '';
  $template-&gt;process( \$input, $vars, \$output );
</pre>
<p>The &quot;process&quot; method is called to process a template.</p>
<p>The first parameter is a reference to a text string containing the template text. A reference to a hash may be passed as the second parameter containing definitions of template variables.</p>
<p>If a third parameter is provided, it must be a scalar reference to be populated with the output of the template.</p>
<p>For a limited amount of time, the old deprecated interface will continue to be supported. If &quot;process&quot; is called without a third parameter, and in scalar or list contest, the template results will be returned to the caller.</p>
<p>If &quot;process&quot; is called without a third parameter, and in void context, the template results will be print()ed to the currently selected file handle (probably &quot;STDOUT&quot;) for compatibility with Template.</p> <h2>SEE ALSO</h2>
<p>Template::Tiny::Strict, Config::Tiny, CSS::Tiny, YAML::Tiny</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Template-Tiny&gt; (or bug-Template-Tiny@rt.cpan.org &lt;mailto:bug-Template-Tiny@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Kennedy &lt;adam@ali.as&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Jason A. Crome &lt;jason@crome-plated.com&gt;</li> <li>Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
