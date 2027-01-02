---
title: "Template::Multilingual(3)"
name: "template-multilingual"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-multilingual/"
description: "Template::Multilingual – Multilingual templates for Template Toolkit"
---

<p>Template::Multilingual – Multilingual templates for Template Toolkit</p> <h2>SYNOPSIS</h2>
<p>This subclass of Template Toolkit's "Template" class supports multilingual templates: templates that contain text in several languages.</p><pre><code>    &lt;t&gt;
      &lt;en&gt;Hello!&lt;/en&gt;
      &lt;fr&gt;Bonjour !&lt;/fr&gt;
    &lt;/t&gt;</code></pre><p>Specify the language to use when processing a template:</p><pre><code>    use Template::Multilingual;
    my $template = Template::Multilingual-&gt;new();
    $template-&gt;language('en');
    $template-&gt;process('example.ttml');</code></pre><p>You can also provide the name of the template variable that will hold the language:</p><pre><code>    my $template = Template::Multilingual-&gt;new(LANGUAGE_VAR =&gt; 'foo');
    $template-&gt;process('example.ttml', { foo =&gt; 'en' });</code></pre><h2>METHODS</h2> <h3>new(\%params)</h3>
<p>The <b>new()</b> constructor creates and returns a reference to a new template object. A reference to a hash may be supplied as a parameter to provide configuration values.</p>
<p>Configuration values are all valid &quot;Template&quot; superclass options, and one specific to this class:</p>
<dl> 
<dt>LANGUAGE_VAR</dt> 
<dd>The LANGUAGE_VAR option can be used to set the name of the template variable which contains the current language.  <pre>  my $parser = Template::Multilingual-&gt;new({
     LANGUAGE_VAR =&gt; 'global.language',
  });
    </pre> <p>If this option is set, your code is responsible for setting the variable's value to the current language when processing the template. Calling &quot;language()&quot; will have no effect.</p> <p>If this option is not set, it defaults to <i>language</i>.</p> </dd>
</dl> <h3>language($lcode)</h3>
<p>Specify the language to be used when processing the template. Any string that matches &quot;\w+&quot; is fine, but we suggest sticking to ISO-639 which provides 2-letter codes for common languages and 3-letter codes for many others.</p> <h3>process</h3>
<p>Used exactly as the original Template Toolkit &quot;process&quot; method. Be sure to call &quot;language&quot; before calling &quot;process&quot;.</p> <h2>LANGUAGE SUBTAG HANDLING</h2>
<p>This module supports language subtags to express variants, e.g. &quot;en_US&quot; or &quot;en-US&quot;. Here are the rules used for language matching:</p>
<ul> <li>Exact match: the current language is found in the template  <pre>  language    template                              output
  fr          &lt;fr&gt;foo&lt;/fr&gt;&lt;fr_CA&gt;bar&lt;/fr_CA&gt;        foo
  fr_CA       &lt;fr&gt;foo&lt;/fr&gt;&lt;fr_CA&gt;bar&lt;/fr_CA&gt;        bar
    </pre> </li> <li>Fallback to the primary language  <pre>  language    template                              output
  fr_CA       &lt;fr&gt;foo&lt;/fr&gt;&lt;fr_BE&gt;bar&lt;/fr_BE&gt;        foo
    </pre> </li> <li>Fallback to first (in alphabetical order) other variant of the primary language  <pre>  language    template                              output
  fr          &lt;fr_FR&gt;foo&lt;/fr_FR&gt;&lt;fr_BE&gt;bar&lt;/fr_BE&gt;  bar
  fr_CA       &lt;fr_FR&gt;foo&lt;/fr_FR&gt;&lt;fr_BE&gt;bar&lt;/fr_BE&gt;  bar
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Eric Cholet, &quot;&lt;cholet@logilune.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Multilingual text sections cannot be used inside TT directives. The following is illegal and will trigger a TT syntax error:</p>

<pre>    [% title = &quot;&lt;t&gt;&lt;fr&gt;Bonjour&lt;/fr&gt;&lt;en&gt;Hello&lt;/en&gt;&lt;/t&gt;&quot; %]
</pre>
<p>Use this instead:</p>

<pre>    [% title = BLOCK %]&lt;t&gt;&lt;fr&gt;Bonjour&lt;/fr&gt;&lt;en&gt;Hello&lt;/en&gt;&lt;/t&gt;[% END %]
</pre>
<p>The TAG_STYLE, START_TAG and END_TAG directives are supported, but the TAGS directive is not.</p>
<p>Please report any bugs or feature requests to &quot;bug-template-multilingual@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Template-Multilingual&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SEE ALSO</h2>
<p>If you are already using your own &quot;Template&quot; subclass, you may find it easier to use Template::Multilingual::Parser instead.</p>
<p>ISO 639-2 Codes for the Representation of Names of Languages: http://www.loc.gov/standards/iso639-2/langcodes.html</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Eric Cholet, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
