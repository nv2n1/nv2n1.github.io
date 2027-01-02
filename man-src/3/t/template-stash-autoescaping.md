---
title: "Template::Stash::AutoEscaping(3)"
name: "template-stash-autoescaping"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-stash-autoescaping/"
description: "Template::Stash::AutoEscaping – escape automatically in Template-Toolkit."
---

<p>Template::Stash::AutoEscaping – escape automatically in Template-Toolkit.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Template;
  use Template::Stash::AutoEscaping;
  my $tt = Template-&gt;new({
    STASH =&gt; Template::Stash::AutoEscaping-&gt;new
  });</code></pre><h2>METHODS</h2> <h3>new</h3>
<dl> 
<dt>die_on_unescaped</dt> 
<dd>This value, if set to a true value, causes the process to throw an exception upon encountering a value that was not explicitly set to be escaped or was marked as a raw value.</dd> 
<dt>escape_type</dt> 
<dd>default is HTML</dd> 
<dt>method_for_escape</dt> 
<dd>The default method to escape a value explicitly (mostly useful with &quot;die_on_unescaped&quot; .</dd> 
<dt>method_for_raw</dt> 
<dd>default is raw, you can get not escaped value from [% value.raw %]</dd> 
<dt>escape_method</dt> 
<dd> <pre>  my $tt = Template-&gt;new({
    STASH =&gt; Template::Stash::AutoEscaping-&gt;new({
        escape_method =&gt; sub { my $text = shift; ... ; return $text }
    })
  });
    </pre> </dd> 
<dt>ignore_escape</dt> 
<dd> <pre>  my $stash = Template::Stash::AutoEscaping-&gt;new({ignore_escape =&gt; [qw(include_html include_raw my_escape_func)], ... );
  You can disable auto-escape for some value or TT-Macro.
  For example: include other component, for output safety html, using other escape method, etc.
    </pre> </dd>
</dl> <h3>class_for</h3>
<pre>    Template::Stash::AutoEscaping-&gt;class_for(&quot;HTML&quot;) # Template::Stash::AutoEscaping::Escaped::HTML
    Template::Stash::AutoEscaping-&gt;class_for(&quot;HTML&quot; =&gt; &quot;MyHTMLString&quot;);
</pre> <h3>escape</h3>
<p><b>For internal use</b>.</p> <h3>escape_count</h3>
<p><b>For internal use</b>.</p> <h3>get</h3>
<p><b>For internal use</b>.</p> <h3>get_raw_args</h3>
<p><b>For internal use</b>.</p> <h2>DESCRIPTION</h2>
<p>Template::Stash::AutoEscaping is a sub class of Template::Stash, automatically escape all HTML strings and avoid XSS vulnerability.</p> <h2>CONFIGURE</h2>
<dl> 
<dt>$Template::Stash::AutoEscaping::ESCAPE_ARGS</dt> 
<dd> <pre> default is 0. for example &quot;key of hash&quot; or &quot;args of vmethods&quot; are not escaped. I think this is good in most cases.
 [% hash.${key} %] [% hash.item(key) %] means [% hash.${key.raw} | html %] [% hash.item(key.raw) | html %] by default.
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>mala &lt;cpan@ma.la&gt; (original author of Template::Stash::AutoEscape)</p>
<p>Shlomi Fish (&lt;http://www.shlomifish.org/&gt;) added some enhancements and fixes, while disclaiming all rights, as part of his work for &lt;http://reask.com/&gt; and released the result as &quot;Template::Stash::AutoEscaping&quot; .</p> <h2>SEE ALSO</h2>
<p>Template, Template::Stash::EscapedHTML, Template::Stash::AutoEscape</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
