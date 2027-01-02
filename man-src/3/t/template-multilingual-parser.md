---
title: "Template::Multilingual::Parser(3)"
name: "template-multilingual-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-multilingual-parser/"
description: "Template::Multilingual::Parser – Multilingual template parser"
---

<p>Template::Multilingual::Parser – Multilingual template parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template;
    use Template::Multilingual::Parser;
    
    my $parser = Template::Multilingual::Parser-&gt;new();
    my $template = Template-&gt;new(PARSER =&gt; $parser);
    $template-&gt;process('example.ttml', { language =&gt; 'en'});</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Template Toolkit's &quot;Template::Parser&quot; parses multilingual templates: templates that contain text in several languages.</p>

<pre>    &lt;t&gt;
      &lt;en&gt;Hello!&lt;/en&gt;
      &lt;fr&gt;Bonjour !&lt;/fr&gt;
    &lt;/t&gt;
</pre>
<p>Use this module directly if you have subclassed &quot;Template&quot;, otherwise you may find it easier to use &quot;Template::Multilingual&quot;.</p>
<p>Language codes can be any string that matches &quot;\w+&quot;, but we suggest sticking to ISO-639 which provides 2-letter codes for common languages and 3-letter codes for many others.</p> <h2>METHODS</h2> <h3>new(\%params)</h3>
<p>The <b>new()</b> constructor creates and returns a reference to a new parser object. A reference to a hash may be supplied as a parameter to provide configuration values.</p>
<p>Parser objects are typically provided as the &quot;PARSER&quot; option to the &quot;Template&quot; constructor.</p>
<p>Configuration values are all valid &quot;Template::Parser&quot; superclass options, and one specific to this class:</p>
<dl> 
<dt>LANGUAGE_VAR</dt> 
<dd>The LANGUAGE_VAR option can be used to set the name of the template variable which contains the current language. Defaults to <i>language</i>.  <pre>  my $parser = Template::Multilingual::Parser-&gt;new({
     LANGUAGE_VAR =&gt; 'global.language',
  });
    </pre> <p>You will need to set this variable with the current language value at request time, usually in your &quot;Template&quot; subclass' &quot;process()&quot; method.</p> </dd>
</dl> <h3>parse($text)</h3>
<p><b>parse()</b> is called by the Template Toolkit. It parses multilingual sections from the input text and translates them to Template Toolkit directives. The result is then passed to the &quot;Template::Parser&quot; superclass.</p> <h3>sections</h3>
<p>Returns a reference to an array of tokenized sections. Each section is a reference to hash with either a &quot;nolang&quot; key or a &quot;lang&quot; key.</p>
<p>A &quot;nolang&quot; key denotes text outside of any multilingual sections. The value is the text itself.</p>
<p>A &quot;lang&quot; key denotes text inside a multilingual section. The value is a reference to a hash, whose keys are language codes and values the corresponding text. For example, the following multilingual template:</p>

<pre>  foo &lt;t&gt;&lt;fr&gt;bonjour&lt;/fr&gt;&lt;en&gt;Hello&lt;/en&gt;&lt;/t&gt; bar
</pre>
<p>will parse to the following sections:</p>

<pre>  [ { nolang =&gt; 'foo ' },
    {   lang =&gt; { fr =&gt; 'bonjour', en =&gt; 'hello' } },
    { nolang =&gt; ' bar' },
  ]
</pre> <h2>LANGUAGE SUBTAG HANDLING</h2>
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
<p>Template::Multilingual</p>
<p>ISO 639-2 Codes for the Representation of Names of Languages: http://www.loc.gov/standards/iso639-2/langcodes.html</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Eric Cholet, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
