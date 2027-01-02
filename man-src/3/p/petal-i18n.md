---
title: "Petal::I18N(3)"
name: "petal-i18n"
section: "3"
letter: "p"
url: "/docs/linux/man/3-petal-i18n/"
description: "Petal::I18N – Attempt at implementing ZPT I18N for Petal"
---

<p>Petal::I18N – Attempt at implementing ZPT I18N for Petal</p> <h2>SYNOPSIS</h2>
<p>in your Perl code:</p><pre><code>  use Petal;
  use Petal::TranslationService::Gettext;
  my $translation_service = new Petal::TranslationService::Gettext (
      locale_dir  =&gt; '/path/to/my/app/locale',
      target_lang =&gt; gimme_target_lang(),
  );
  my $template = new Petal (
      file =&gt; 'example.html',
      translation_service =&gt; $translation_service
  );
  # we want to internationalize to the h4x0rz 31337 l4nGu4g3z. w00t!
  my $translation_service = Petal::TranslationService::h4x0r-&gt;new();
  my $template = new Petal (
      file =&gt; 'silly_example.xhtml',
      translation_service =&gt; $ts,
  );
  print $template-&gt;process ();</code></pre><h2>I18N Howto</h2> <h3>Preparing your templates:</h3>
<p>Say your un-internationalized template looks like this:</p>

<pre>  &lt;html xmlns:tal=&quot;http://purl.org/petal/1.0/&quot;&gt;
    &lt;body&gt;
      &lt;img src=&quot;/images/my_logo.png&quot;
           alt=&quot;the logo of our organisation&quot; /&gt;
      &lt;p&gt;Hello,
         &lt;span petal:content=&quot;user_name&quot;&gt;Joe&lt;/span&gt;.&lt;/p&gt;
      &lt;p&gt;How are you today?&lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>You need to markup your template according to the ZPT I18N specification, which can be found at http://dev.zope.org/Wikis/DevSite/Projects/ComponentArchitecture/ZPTInternationalizationSupport</p>

<pre>  &lt;html xmlns:tal=&quot;http://purl.org/petal/1.0/&quot;
        xmlns:i18n=&quot;http://xml.zope.org/namespaces/i18n&quot;
        i18n:domain=&quot;my_app&quot;&gt;
    &lt;body&gt;
      &lt;img src=&quot;/images/my_logo.png&quot;
           alt=&quot;the logo of our organisation&quot;
           i18n:attributes=&quot;alt&quot; /&gt;
      &lt;p i18n:translate=&quot;&quot;&gt;Hello, &lt;span petal:content=&quot;user_name&quot;&gt;Joe&lt;/span&gt;.&lt;/p&gt;
      &lt;p i18n:translate=&quot;&quot;&gt;How are you today?&lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>Extracting I18N strings:</h3>
<p>Once your templates are marked up properly, you will need to use a tool to extract the I18N strings into .pot (po template) files. To my knowledge you can use i18ndude (standalone python executable), i18nextract.py (part of Zope 3), or I18NFool.</p>
<p>I use i18ndude to find strings which are not marked up properly with i18n:translate attributes and I18NFool for extracting strings and managing .po files.</p>
<p>Assuming you're using i18nfool:</p>

<pre>  mkdir -p /path/to/my/app/locale
  cd /path/to/my/app/locale
  i18nfool-extract /path/to/my/template/example.html
  mkdir en
  mkdir fr
  mkdir es
  i18nfool-update
</pre>
<p>Then you translate the .po files into their respective target languages. When that's done, you type:</p>

<pre>  cd /path/to/my/app/locale
  i18nfool-build
</pre>
<p>And it builds all the .mo files.</p> <h3>Making your application use a Gettext translation service:</h3>
<p>Previously you might have had:</p>

<pre>  use Petal;
  # lotsa code here
  my $template = Petal-&gt;new ('example.html');
</pre>
<p>This needs to become:</p>

<pre>  use Petal;
  use Petal::TranslationService::Gettext;
  # lotsa code here
  my $template = Petal-&gt;new ('example.html');
  $template-&gt;{translation_service} = Petal::TranslationService::Gettext-&gt;new (
      locale_dir  =&gt; '/path/to/my/app/locale',
      target_lang =&gt; gimme_language_code(),
  );
</pre>
<p>Where <b>gimme_language_code()</b> returns a language code depending on LC_LANG, content-negotiation, config-file, or whatever mechanism you are using to decide which language is desired.</p> <h3>And then?</h3>
<p>And then that's it! Your application should be easily internationalizable. There are a few traps / gotchas thought, which are described below.</p> <h2>BUGS, TRAPS, GOTCHAS and other niceties</h2> <h3>Translation Phase</h3>
<p>The translation step takes place ONLY ONCE THE TEMPLATE HAS BEEN PROCESSED.</p>
<p>So if you have:</p>

<pre>  &lt;p i18n:translate=&quot;&quot;&gt;Hello,
    &lt;span i18n:name=&quot;user_login&quot; tal:replace=&quot;self/user_login&quot;&gt;Joe&lt;/span&gt;
  &lt;/p&gt;
</pre>
<p>It most likely will not work because the tal:replace would remove the &lt;span&gt; tag and also the i18n:name in the process.</p>
<p>This means that instead of receiving something such as:</p>

<pre>  Hello, ${user_login}
</pre>
<p>The translation service would receive:</p>

<pre>  Hello, Fred Flintstone
</pre>
<p>Or</p>

<pre>  Hello, Joe SixPack
</pre>
<p>etc.</p>
<p>To fix this issue, use tal:content instead of tal:replace and leave the span and its i18n:name attribute.</p> <h3>Character sets</h3>
<p>I haven't worried too much about them (yet) so if you run into trouble join the Petal mailing list and we'll try to fix any issues together.</p> <h3>Limitations</h3>
<p>At the moment, Petal::I18N supports the following constructs:</p>
<dl> 
<dt>xmlns:i18n=&quot;http://xml.zope.org/namespaces/i18n&quot;</dt> 
 
<dt>i18n:translate</dt> 
 
<dt>i18n:domain</dt> 
 
<dt>i18n:name</dt> 
 
<dt>i18n:attribute</dt> 

</dl>
<p>It does *NOT* (well, not yet) support i18n:source, i18n:target or i18n:data.</p>
