---
title: "Template::Plugin::Gettext(3)"
name: "template-plugin-gettext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gettext/"
description: "Template::Plugin::Gettext – Gettext Support For the Template Toolkit Version 2"
---

<p>Template::Plugin::Gettext – Gettext Support For the Template Toolkit Version 2</p> <h2>SYNOPSIS</h2>
<p>Load the plug-in in templates:</p><pre><code>    [% USE Gettext('com.textdomain.my', 'fr', 'utf-8', 'DIRECTORIES'...) %]
    [% Gettext.gettext('Hello, world!') %]
    [% 'Hello, world!' | gettext %]</code></pre><p>Or alias "Gettext":</p><pre><code>    [% USE gtx = Gettext('com.textdomain.my', 'fr', 'utf-8', 'DIRECTORIES'...) %]
    [% gtx.gettext('Hello, world!') %]</code></pre><p>Use method invocations:</p><pre><code>    [% Gettext.gettext("Hello, world!") %]
    [% Gettext.xgettext("Hello, {name}!", name =&gt; 'John Doe') %]</code></pre><p>Or filters (without the prefix):</p><pre><code>    [% FILTER gettext %]
    Hello, world!
    [% END %]
    [% 'Hello, world!' | gettext %]
    [% FILTER xgettext(name =&gt; 'John Doe') %]
    Hello, {name}!
    [% END %]</code></pre><p>You have a multitude of methods available:</p><pre><code>    [% gtx.gettext("Hello, user!") %]
    [% gtx.xgettext("Hello, {user}!", user =&gt; 'John Doe') %]
    [% gtx.ngettext("One document deleted.",
                    "Multiple documents deleted."),
                    42) %]
    [% gtx.nxgettext("One document deleted.",
                     "{num} documents deleted."),
                     42,
                     num =&gt; 42) %]
    [% gtx.npgettext("context..."
                     "One document deleted.",
                     "Multiple documents deleted."),
                     42) %]
    [% gtx.npxgettext("context...",
                      "One document deleted.",
                      "{num} documents deleted."),
                      42,
                      num =&gt; 42) %]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Template::Plugin::Gettext</b> plug-in makes the GNU gettext API &lt;https://www.gnu.org/software/gettext/&gt; available for documents using the Template Toolkit version 2 &lt;http://template-toolkit.org/&gt;. See &lt;https://github.com/gflohr/Template-Plugin-Gettext&gt; for an overall picture and the recommended tool-chain.</p> <h2>FUNCTIONS</h2>
<p>The following methods produce translatable content:</p>
<dl> 
<dt><b>[% gtx.gettext(STRING) %]</b></dt> 
<dd>Retrieves the translation for <b>STRING</b>.</dd> 
<dt><b>[% gtx.xgettext(STRING, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2, ...) %]</b></dt> 
<dd>Gets the translation for a string with placeholders and interpolates values into it. Placeholders have the format &lt;{PLACEHOLDER}&gt;. For a literal left curly brace you can use this hack:  <pre>    [% gtx.xgettext(&quot;String with {LBRACE}PLACEHOLDERS{RBRACE}&quot;,
                    LBRACE =&gt; &quot;{&quot;, RBRACE =&gt; &quot;}&quot;) %]
    </pre> </dd> 
<dt><b>[% gtx.pgettext(CONTEXT, STRING) %]</b></dt> 
<dd>Retrieves the translation for <b>STRING</b> in context <b>CONTEXT</b>. You should use message context to disambiguate identical strings that require different translations depending on the context. See this example for an explanation:  <pre>    [% gtx.gettext(&quot;State: &quot;) %]
        [% gtx.gettext(&quot;Open&quot;)] | [% gtx.gettext(&quot;Close&quot;) %]
    
    [% gtx.gettext(&quot;Menu:&quot;) %]
        [% gtx.pgettext(&quot;menu&quot;, &quot;Open&quot;)]
        [% gtx.gettext(&quot;Save&quot;)]
        [% gtx.gettext(&quot;Save As&quot;)]
        [% gtx.pgettext(&quot;menu&quot;, &quot;Close&quot;)]
    </pre> <p>The strings &quot;Open&quot; and &quot;Close&quot; in line 2 are adjectives. As <br/> menu entries they are verb forms and will have a different <br/> translation in many languages.</p>  <pre> In doubt: Only use contexts if one of your translators complains
 about a message having multiple meanings.
    </pre> </dd> 
<dt><b>[% gtx.pxgettext(CONTEXT, STRING, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]</b></dt> 
<dd>Get the translation for <b>STRING</b> with placeholders in context <b>CONTEXT</b>. This is a mixture of &quot;xgettext()&quot; and &quot;pgettext()&quot; above.</dd> 
<dt><b>[% gtx.nxgettext(SINGULAR, PLURAL, COUNT, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]</b></dt> 
<dd>Retrieves the translation for the string with the singular form <b>SINGULAR</b> and the plural from <b>PLURAL</b>, both possibly containing placeholders. The correct form is picked based upon the third argument <b>COUNT</b>. <p>Example:</p>  <pre>    [% gtx.nxgettext(&quot;One document deleted&quot;,
                     &quot;{num} documents deleted&quot;),
                     count,
                     num =&gt; count) %]
    </pre> <p>In English this will produce &quot;42 documents deleted&quot; if the variable count has the value 42. It will produce &quot;One document deleted&quot; if the variable count has the value 1.</p> <p>In other languages, the rules for plural forms may be a lot simpler (for example Chinese, which has no plural) or a lot more complicated (for example Russian with two or Slovenian with even 3 plural forms). Using <b>ngettext()</b> gives your translators the chance to provide syntactically correct translations for these cases.</p> </dd> 
<dt><b>[% gtx.npxgettext(CONTEXT, SINGULAR, PLURAL, COUNT, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]</b></dt> 
<dd>Putting it all together: For message context <b>CONTEXT</b> the translation for a message in <b>SINGULAR</b> and <b>PLURAL</b> is retrieved based on the argument <b>COUNT</b>. Possible placeholders are expanded. <p>The function is a mixture of <b>xgettext()</b>, <b>ngettext()</b>, and <b>pgettext()</b>, see above!</p> </dd> 
<dt><b>[% gtx.ngettext(SINGULAR, PLURAL, COUNT) %]</b></dt> 
<dd>Useless function, provided for completeness. Use <b>nxgettext()</b> instead, so that you can interpolate the value of <b>COUNT</b>!</dd> 
<dt><b>[% gtx.npgettext(CONTEXT, SINGULAR, PLURAL, COUNT) %]</b></dt> 
<dd>Useless function, provided for completeness. Use <b>npxgettext()</b> instead, so that you can interpolate the value of <b>COUNT</b>!</dd>
</dl>
<p>In fact, you have also all the keywords used for &quot;FILTERS&quot; available but those not listed here have such an odd ordering of arguments that they are not listed here.</p> <h3>FILTERS</h3>
<p>The entire gettext API is also exposed as a filter. There are two things to note here:</p>
<ul> <li>When used as filters, you don't prefix the method names. It' s &quot;gettext&quot; not &quot;Gettext.gettext&quot; or &quot;gtx.<b>gettext()</b>&quot;.</li> <li>The filters with message contexts have rather strange names, for example:  <pre>    [% FILTER gettextp(&quot;greeting&quot;) %]
    Hello, world!
    [% END %]
    or 100 % equivalent:
    [% 'Hello, world!' | gettextp(&quot;greeting&quot;) %]
    </pre> <p>Why? The text between <b>FILTER</b> and <b>END</b> resp. the text in front of the pipe symbol <b>|</b> is always the first argument. This plug-in therefore tries to make the first argument the most significant one. Nobody stops you from writing the following:</p>  <pre>    [% FILTER pgettext(&quot;Hello, world!&quot;) %]
    greeting
    [% END %]
    or again 100 % equivalent:
    [% 'greeting' | pgettext(&quot;Hello, world!&quot;) %]
    </pre> <p>It produces exactly the same results as above but it looks a little bit odd, doesn't it?</p> <p>It would have been arguably better understandable to silently reorder the arguments, when using the plug-in as a filter. But it would break extraction of your strings with xgettext-tt2 (Locale::XGettext::TT2) because the string extractor would then confuse the arguments.</p> <p>But stay relaxed! Message contexts are rarely needed, and when you need them, you have to live with this little weirdness.</p> <p>In order to avoid confusion, those filters that would not have the translatable string (in the singular form) where one would expect it, are not documented here.</p> </li>
</ul>
<p>You can use the following filters:</p>
<dl> 
<dt><b>[% STRING | gettext %]</b></dt> 
 
<dt><b>[% FILTER gettext %]STRING[% FILTER %]</b></dt> 
<dd>Retrieves the translation for <b>STRING</b>.</dd> 
<dt><b>[% STRING | xgettext(PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2, ...) %]</b></dt> 
 
<dt><b>[% FILTER xgettext(PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2, ...) %]STRING[% END %]</b></dt> 
<dd>Gets the translation for a string with placeholders and interpolates values into it. Placeholders have the format &lt;{PLACEHOLDER}&gt;. For a literal left curly brace you can use this hack:  <pre>    [% &quot;String with {LBRACE}PLACEHOLDERS{RBRACE}&quot; | xgettext(LBRACE =&gt; &quot;{&quot;, RBRACE =&gt; &quot;}&quot;) %]
    </pre> </dd> 
<dt><b>[% STRING | gettextp(CONTEXT) %]</b></dt> 
 
<dt><b>[% FILTER gettextp(CONTEXT) %]STRING[% END %]</b></dt> 
<dd>Retrieves the translation for <b>STRING</b> in context <b>CONTEXT</b>. You should use message context to disambiguate identical strings that require different translations depending on the context. See the docuemntation for <b>pgettext()</b> in &quot;FUNCTIONS&quot; above for more details!</dd> 
<dt><b>[% STRING | xgettextp(CONTEXT, STRING, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]</b></dt> 
 
<dt><b>[% FILTER xgettextp(CONTEXT, STRING, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]STRING[% END %]</b></dt> 
<dd>Get the translation for <b>STRING</b> with placeholders in context <b>CONTEXT</b>. This is a mixture of &quot;xgettext()&quot; and &quot;pgettext()&quot; above.</dd> 
<dt><b>[% SINGULAR | nxgettext(PLURAL, COUNT, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]</b></dt> 
 
<dt><b>[% FILTER nxgettext(PLURAL, COUNT, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]SINGULAR[% END %]</b></dt> 
<dd>Retrieves the translation for the string with the singular form <b>SINGULAR</b> and the plural from <b>PLURAL</b>, both possibly containing placeholders. The correct form is picked based upon the third argument <b>COUNT</b>. <p>Example:</p>  <pre>    [% &quot;One document deleted&quot; | nxgettext(&quot;{num} documents deleted&quot;),
                                          count,
                                          num =&gt; count) %]
    </pre> <p>In English this will produce &quot;42 documents deleted&quot; if the variable count has the value 42. It will produce &quot;One document deleted&quot; if the variable count has the value 1.</p> <p>In other languages, the rules for plural forms may be a lot simpler (for example Chinese, which has no plural) or a lot more complicated (for example Russian with two or Slovenian with even 3 plural forms). Using <b>ngettext()</b> gives your translators the chance to provide syntactically correct translations for these cases.</p> </dd> 
<dt><b>[% SINGULAR | nxgettextp(PLURAL, COUNT, CONTEXT, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]</b></dt> 
 
<dt><b>[% FILTER nxgettextp(PLURAL, COUNT, CONTEXT, PLACEHOLDER1 =&gt; VALUE1, PLACEHOLDER2 =&gt; VALUE2) %]SINGULAR[% END %]</b></dt> 
<dd>Putting it all together: For message context <b>CONTEXT</b> the translation for a message in <b>SINGULAR</b> and <b>PLURAL</b> is retrieved based on the argument <b>COUNT</b>. Possible placeholders are expanded. <p>The filter is a mixture of <b>xgettext()</b>, <b>ngettext()</b>, and <b>pgettext()</b>, see above!</p> </dd> 
<dt><b>[% SINGULAR | ngettext(PLURAL, COUNT) %]</b></dt> 
 
<dt><b>[% FILTER ngettext(PLURAL, COUNT) %]SINGULAR[% END %]</b></dt> 
<dd>Useless filter, provided for completeness. Use <b>nxgettext()</b> instead, so that you can interpolate the value of <b>COUNT</b>!</dd> 
<dt><b>[% SINGULAR | ngettextp[(PLURAL, COUNT, CONTEXT) %]</b></dt> 
 
<dt><b>[% FILTER | ngettextp[(PLURAL, COUNT, CONTEXT) %]SINGULAR[% END %]</b></dt> 
<dd>Useless filter, provided for completeness. Use <b>nxgettextp()</b> instead, so that you can interpolate the value of <b>COUNT</b>!</dd> 
<dt><b>[% debug_locale %]</b></dt> 
<dd>The plug-in implicitly calls <b></b><b>web_set_locale()</b><b></b> (see Locale::Util) if a language was specified in the <b>USE</b> statement. The function <b></b><b>debug_locale()</b><b></b> gives you the return value of the call for debugging purposes. Example:  <pre>    [% USE gtx = Gettext('com.mydomain.www', de') %]
    
    Using locale [% debug_locale() %].
    </pre> <p>This way, you can determine whether setting the specified locale actually worked.</p> </dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>textdomains</b></dt> 
<dd>Returns a hash where the keys are the textdomains found in templates that invoked the plug-in, and the values are the corresponding template file names. <p>The purpose of this method is to allow harvesting files that should be processed by xgettext-tt2.</p> <p>If the template is either &quot;input text&quot; or &quot;input file handle&quot;, the template variable &quot;gettext_filename&quot; - if existing - is assumed as the template name. Rationale: &quot;input text&quot; and &quot;input file handle&quot; are used by the Template Toolkit as aliases, when reading from a scalar or a file handle.</p> </dd> 
<dt><b>resetTextdomains</b></dt> 
<dd>Resets the hash described above for <b></b><b>textdomain()</b><b></b> to its initial, empty state.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2018 Guido Flohr (http://www.guido-flohr.net/). License LGPLv3+: GNU General Public License version 3 or later &lt;http://gnu.org/licenses/lgpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. Copyright (C) 2016-2018 Guido Flohr &lt;guido.flohr@cantanea.com&gt;, all rights reserved.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Manual::Filters, xgettext-tt2, perl</p>
