---
title: "Petal(3)"
name: "petal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-petal/"
description: "Petal – Perl Template Attribute Language - TAL for Perl!"
---

<p>Petal – Perl Template Attribute Language - TAL for Perl!</p> <h2>SYNOPSIS</h2>
<p>in your Perl code:</p><pre><code>  use Petal;
  my $template = new Petal ('foo.xhtml');
  print $template-&gt;process (bar =&gt; 'BAZ');</code></pre><p>in foo.xhtml</p><pre><code>  &lt;html xmlns:tal="http://purl.org/petal/1.0/"&gt;
    &lt;body tal:content="bar"&gt;Dummy Content&lt;/body&gt;
  &lt;/html&gt;</code></pre><p>and you get something like:</p><pre><code>  &lt;html&gt;
    &lt;body&gt;BAZ&lt;/body&gt;
  &lt;/html&gt;</code></pre><h2>SUMMARY</h2>
<p>Petal is a XML based templating engine that is able to process any kind of XML, XHTML and HTML.</p>
<p>Petal borrows a lot of good ideas from the Zope Page Templates TAL specification, it is very well suited for the creation of WYSIWYG XHTML editable templates.</p>
<p>The idea is to further enforce the separation of logic from presentation. With Petal, graphic designers can use their favorite WYSIWYG editor to easily edit templates without having to worry about the loops and ifs which happen behind the scene.</p> <h2>NAMESPACE</h2>
<p>Although this is not mandatory, Petal templates should include use the namespace &lt;http://purl.org/petal/1.0/&gt;. Example:</p>

<pre>    &lt;html xml:lang=&quot;en&quot;
          lang=&quot;en&quot;
          xmlns=&quot;http://www.w3.org/1999/xhtml&quot;
          xmlns:tal=&quot;http://purl.org/petal/1.0/&quot;&gt;
      Blah blah blah...
      Content of the file
      More blah blah...
    &lt;/html&gt;
</pre>
<p>If you do not specify the namespace, Petal will by default try to use the &quot;petal:&quot; prefix. However, in all the examples of this POD we'll use the &quot;tal:&quot; prefix to avoid too much typing.</p> <h2>KICKSTART</h2>
<p>Let's say you have the following Perl code:</p>

<pre>    use Petal;
    local $Petal::OUTPUT = 'XHTML';
    my $template = new Petal ('foo.xhtml');
    $template-&gt;process ( my_var =&gt; some_object() );
</pre>
<p><b>some_object()</b> is a subroutine that returns some kind of object, may it be a scalar, object, array referebce or hash reference. Let's see what we can do...</p> <h3>Version 1: WYSIWYG friendly prototype.</h3>
<p>Using TAL you can do:</p>

<pre>    This is the variable 'my_var' :
    &lt;span tal:replace=&quot;my_var/hello_world&quot;&gt;Hola, Mundo!&lt;/span&gt;
</pre>
<p>Now you can open your template in any WYSIWYG tool (mozilla composer, frontpage, dreamweaver, adobe golive...) and work with less risk of damaging your petal commands.</p> <h3>Version 2: Object-oriented version</h3>
<p>Let's now say that &quot;my_var&quot; is actually an object with a method <b>hello_world()</b> that returns <i>Hello World</i>. To output the same result, your line, which was:</p>

<pre>    &lt;span tal:replace=&quot;my_var/hello_world&quot;&gt;Hola, Mundo!&lt;/span&gt;
</pre>
<p>Would need to be... EXACTLY the same. Petal lets you access hashes and objects in an entirely transparent way and tries to automagically do The Right Thing for you.</p>
<p>This high level of polymorphism means that in most cases you can maintain your code, swap hashes for objects, and not change a single line of your template code.</p> <h3>Version 3: Personalizable</h3>
<p>Now let's say that your method <b>hello_world()</b> can take an optional argument so that &quot;$some_object-&gt;hello_world ('Jack')&quot; returns <i>Hello Jack</i>.</p>
<p>You would write:</p>

<pre>    &lt;span tal:replace=&quot;my_var/hello_world 'Jack'&quot;&gt;Hola, Mundo!&lt;/span&gt;
</pre>
<p>Optionally, you can get rid of the quotes by using two dashes, a la GNU command-line option:</p>

<pre>    &lt;span tal:replace=&quot;my_var/hello_world --Jack&quot;&gt;Hola, Mundo!&lt;/span&gt;
</pre>
<p>So you can pass parameters to methods using double dashes or quotes. Now let us say that your &quot;my_var&quot; object also has a method <b>current_user()</b> that returns the current user real name. You can do:</p>

<pre>    &lt;span tal:replace=&quot;my_var/hello_world my_var/current_user&quot;&gt;Hola, Mundo!&lt;/span&gt;
</pre>
<p>TRAP:</p>
<p>You cannot write nested expressions such as:</p>

<pre>    ${my_var/hello_world ${my_var/current_user}}
</pre>
<p>This will NOT work. At least, not yet.</p> <h3>Version 4: Internationalized</h3>
<p>Let's say that you have a directory called &quot;hello_world&quot; with the following files:</p>

<pre>    hello_world/en.xhtml
    hello_world/fr.xhtml
    hello_world/es.xhtml
</pre>
<p>You can use Petal as follows in your Perl code:</p>

<pre>    use Petal;
    local $Petal::OUTPUT = 'XHTML';
    my $template = new Petal ( file =&gt; 'hello_world', lang =&gt; 'fr-CA' );
    print $template-&gt;process ( my_var =&gt; some_object() );
</pre>
<p>What will happen is that the $template object will look in the &quot;hello_world&quot; directory and try to find a file named &quot;fr-CA.xhtml&quot;, then &quot;fr.xhtml&quot;, then will default to &quot;en.xhtml&quot;. It works fine for includes, too!</p>
<p>These internationalized templates can have whatever file-extension you like, Petal searches on the first part of the filename. So you can call them &quot;fr.html&quot;, &quot;fr.xml&quot;, &quot;fr.xhtml&quot; or use whatever convention suits you.</p>
<p>NOTE: There is now support for ZPT-like i18n attributes, which should provide a much nicer framework. See Petal::I18N for details.</p>
<p>TIP:</p>
<p>If you feel that 'en' should not be the default language, you can specify a different default:</p>

<pre>    my $template = new Petal (
        file             =&gt; 'hello_world',
        language         =&gt; 'zh',
        default_language =&gt; 'fr' # vive la France!
    );
</pre>
<p>TRAP:</p>
<p>If you do specify the &quot;lang&quot; option, you MUST use a path to a template directory, not a file directory.</p>
<p>Conversely, if you do not specify a &quot;lang&quot; option, you MUST use a path to a template file, not a directory.</p> <h2>OPTIONS</h2>
<p>When you create a Petal template object you can specify various options using name =&gt; value pairs as arguments to the constructor. For example:</p>

<pre>  my $template = Petal-&gt;new(
    file     =&gt; 'gerbils.html',
    base_dir =&gt; '/var/www/petshop',
    input    =&gt; 'HTML',
    output   =&gt; 'HTML',
  );
</pre>
<p>The recognized options are:</p> <h3>file =&gt; <i>filename</i></h3>
<p>The template filename. This option is mandatory and has no default.</p>
<p>Note: If you also use 'language' this option should point to a directory.</p> <h3>base_dir =&gt; <i>pathname</i> | [ <i>pathname list</i> ] (default: '.')</h3>
<p>The directories listed in this option will be searched in turn to locate the template file. A single directory can be specified as a scalar. For a directory list use an arrayref.</p> <h3>input =&gt; 'HTML' | 'XHTML' | 'XML' (default: 'XML')</h3>
<p>Defines the format of the template files. Recognised values are:</p>

<pre>  'HTML'  - Alias for 'XHTML'
  'XHTML' - Petal will use Petal::Parser to parse the template
  'XML'   - Petal will use Petal::Parser to parse the template
</pre> <h3>output =&gt; 'HTML' | 'XHTML' | 'XML' (default: 'XML')</h3>
<p>Defines the format of the data generated as a result of processing the template files. Recognised values are:</p>

<pre>  'HTML'  - Petal will output XHTML, self-closing certain tags
  'XHTML' - Alias for 'HTML'
  'XML'   - Petal will output generic XML
</pre> <h3>language =&gt; <i>language code</i></h3>
<p>For internationalized applications, you can use the 'file' option to point to a <i>directory</i> and select a language-specific template within that directory using the 'language' option. Languages are selected using a two letter code (eg: 'fr') optionally followed by a hyphen and a two letter country code (eg: 'fr-CA').</p> <h3>default_language =&gt; <i>language code</i> (default: 'en')</h3>
<p>This language code will be used if no template matches the selected language-country or language.</p> <h3>taint =&gt; <i>true</i> | <i>false</i> (default: <i>false</i>)</h3>
<p>If set to &quot;true&quot;, makes perl taint mode happy.</p> <h3>error_on_undef_var =&gt; <i>true</i> | <i>false</i> (default: <i>true</i>)</h3>
<p>If set to &quot;true&quot;, Petal will <b>confess()</b> errors when trying to access undefined template variables, otherwise an empty string will be returned.</p> <h3>error_on_include_error =&gt; <i>true</i> | <i>false</i> (default: <i>false</i>)</h3>
<p>If set to &quot;true&quot;, Petal will <b>confess()</b> errors when trying render includes.</p> <h3>disk_cache =&gt; <i>true</i> | <i>false</i> (default: <i>true</i>)</h3>
<p>If set to &quot;false&quot;, Petal will not use the &quot;Petal::Cache::Disk&quot; module.</p> <h3>memory_cache =&gt; <i>true</i> | <i>false</i> (default: <i>true</i>)</h3>
<p>If set to &quot;false&quot;, Petal will not use the &quot;Petal::Cache::Memory&quot; module.</p> <h3>cache_only =&gt; <i>true</i> | <i>false</i> (default: <i>false</i>)</h3>
<p>If set to &quot;true&quot;, Petal will return true after having compiled a template into perl code and a subroutine , and optionally using disk_cache or memory_cache if either is set.</p> <h3>max_includes =&gt; <i>number</i> (default: 30)</h3>
<p>The maximum number of recursive includes before Petal stops processing. This is to guard against accidental infinite recursions.</p> <h3>debug_dump =&gt; <i>true</i> | <i>false</i> (default: <i>true</i>)</h3>
<p>If this option is true, when Petal cannot process a template it will output lots of debugging information in a temporary file which you can inspect. The location for this file is wherever File::Spec-&gt;<b>tmpdir()</b> specifies as a temp directory (usually /tmp on a unix system).</p> <h3>encode_charset =&gt; <i>charset</i> (default: undef)</h3>
<p>This option is _DEPRECATED_ as of Petal 2.01. Petal will now always return results in Perl's internal form.</p>
<p>It doesn't guarantee that the result will be in UTF-8 or in your local encoding, but at least the UTF-8 flag should be set properly.</p>
<p>If you want to encode the results for a specific charset, you should look at the module Encode.</p> <h3>decode_charset =&gt; <i>charset</i> (default: undef)</h3>
<p>This option will work only if you use Perl 5.8 or greater.</p>
<p>If specified, Petal will assume that the template to be processed (and its sub-templates) are in the character set <i>charset</i>.</p>
<p><i>charset</i> can be any character set that can be used with the module Encode.</p> <h2>TAL SYNTAX</h2>
<p>This functionality is directly and shamelessly stolen from the excellent TAL specification: &lt;http://wiki.zope.org/ZPT/TAL&gt;.</p> <h3>define</h3>
<p>Abstract</p>

<pre>  &lt;tag tal:define=&quot;variable_name EXPRESSION&quot;&gt;
</pre>
<p>Evaluates &quot;EXPRESSION&quot; and assigns the returned value to &quot;variable_name&quot;.</p>
<p>Example</p>

<pre>  &lt;!--? sets document/title to 'title' --&gt;
  &lt;span tal:define=&quot;title document/title&quot;&gt;
</pre>
<p>Why?</p>
<p>This can be useful if you have a &quot;very/very/long/expression&quot;. You can set it to let's say &quot;vvle&quot; and then use &quot;vvle&quot; instead of using &quot;very/very/long/expression&quot;.</p> <h3>condition (ifs)</h3>
<p>Abstract</p>

<pre>  &lt;tag tal:condition=&quot;true:EXPRESSION&quot;&gt;
     blah blah blah
  &lt;/tag&gt;
</pre>
<p>Example</p>

<pre>  &lt;span tal:condition=&quot;true:user/is_authenticated&quot;&gt;
    Yo, authenticated!
  &lt;/span&gt;
</pre>
<p>Why?</p>
<p>Conditions can be used to display something if an expression is true. They can also be used to check that a list exists before attempting to loop through it.</p> <h3>repeat (loops)</h3>
<p>Abstract</p>

<pre>  &lt;tag tal:repeat=&quot;element_name EXPRESSION&quot;&gt;
     blah blah blah
  &lt;/tag&gt;
</pre>
<p>Why?</p>
<p>Repeat statements are used to loop through a list of values, typically to display the resulting records of a database query.</p>
<p>Example:</p>

<pre>  &lt;li tal:repeat=&quot;user system/user_list&quot;&gt;$user/real_name&lt;/li&gt;
</pre>
<p>A select list with one item selected:</p>

<pre>  &lt;select&gt;
    &lt;option
      selected=&quot;selected&quot;
      tal:attributes=&quot;value self/selected_lang/value&quot;
      tal:content=&quot;self/selected_lang/label&quot;
    &gt;English&lt;/option&gt;
    &lt;option
      value=&quot;i-klingon&quot;
      tal:repeat=&quot;lang self/unselected_langs;&quot;
      tal:attributes=&quot;value lang/value&quot;
      tal:content=&quot;lang/label&quot;
    &gt;Klingon&lt;/option&gt;
  &lt;/select&gt;
</pre>
<p>A table with rows of alternating colours set via CSS:</p>

<pre>  &lt;table&gt;
    &lt;div
      tal:omit-tag=&quot;&quot;
      tal:repeat=&quot;audience self/audiences&quot;
    &gt;
      &lt;tr
        class=&quot;odd&quot;
        tal:condition=&quot;repeat/odd&quot;
      &gt;
        &lt;td&gt;
          This a odd row, it comes before the even row.
        &lt;/td&gt;
      &lt;/tr&gt;
      &lt;tr
        class=&quot;even&quot;
        tal:condition=&quot;repeat/even&quot;
      &gt;
        &lt;td&gt;
          This a even row.
        &lt;/td&gt;
      &lt;/tr&gt;
    &lt;/div&gt;
  &lt;/table&gt;
</pre>
<p><i>repeat</i> is a local temporary object that only exists within a petal:repeat loop. It has a bunch of methods useful for selecting different positions in the loop:</p>
<p><i>repeat/index</i></p>
<p><i>index</i> returns the numeric position of this item within the loop, starts with one not zero.</p>
<p><i>repeat/number</i></p>
<p><i>number</i> is an alias for <i>index</i>.</p>
<p><i>repeat/even</i></p>
<p><i>even</i> is true if the position is even (0, 2, 4 ...)</p>
<p><i>repeat/odd</i></p>
<p><i>odd</i> is true is the position is odd (1, 3, 5 ...)</p>
<p><i>repeat/start</i></p>
<p><i>start</i> is true if this is the first item.</p>
<p><i>repeat/end</i></p>
<p><i>end</i> is true if this is the last item.</p>
<p><i>repeat/inner</i></p>
<p><i>inner</i> is true if this is not the <i>start</i> or <i>end</i>.</p> <h3>attributes</h3>
<p>Abstract</p>

<pre>  &lt;tag tal:attributes=&quot;attr1 EXPRESSION_1; attr2 EXPRESSION_2&quot;; ...&quot;&gt;
     blah blah blah
  &lt;/tag&gt;
</pre>
<p>Example</p>

<pre>  &lt;a href=&quot;http://www.gianthard.com&quot;
     lang=&quot;en-gb&quot;
     tal:attributes=&quot;href document/href_relative; lang document/lang&quot;&gt;
</pre>
<p>Why?</p>
<p>Attributes statements can be used to template a tag's attributes.</p> <h3>content</h3>
<p>Abstract</p>

<pre>  &lt;tag tal:content=&quot;EXPRESSION&quot;&gt;Dummy Data To Replace With EXPRESSION&lt;/tag&gt;
</pre>
<p>By default, the characters greater than, lesser than, double quote and ampersand are encoded to the entities <i>&amp;lt;</i>, <i>&amp;gt;</i>, <i>&amp;quot;</i> and <i>&amp;amp;</i> respectively. If you don't want them to (because the result of your expression is already encoded) you have to use the &quot;structure&quot; keyword.</p>
<p>Example</p>

<pre>  &lt;span tal:content=&quot;title&quot;&gt;Dummy Title&lt;/span&gt;
  &lt;span tal:content=&quot;structure some/variable&quot;&gt;
     blah blah blah
  &lt;/span&gt;
</pre>
<p>Why?</p>
<p>It lets you replace the contents of a tag with whatever value the evaluation of EXPRESSION returned. This is handy because you can fill your templates with dummy content which will make them usable in a WYSIWYG tool.</p> <h3>replace</h3>
<p>Abstract</p>

<pre>  &lt;tag tal:replace=&quot;EXPRESSION&quot;&gt;
    This time the entire tag is replaced
    rather than just the content!
  &lt;/tag&gt;
</pre>
<p>Example</p>

<pre>  &lt;span tal:replace=&quot;title&quot;&gt;Dummy Title&lt;/span&gt;
</pre>
<p>Why?</p>
<p>Similar reasons to &quot;content&quot;. Note however that &quot;tal:content&quot; and &quot;tal:replace&quot; are *NOT* aliases. The former will replace the contents of the tag, while the latter will replace the whole tag.</p>
<p>Indeed you cannot use &quot;tal:content&quot; and &quot;tal:replace&quot; in the same tag.</p> <h3>omit-tag</h3>
<p>Abstract</p>

<pre>  &lt;tag tal:omit-tag=&quot;EXPRESSION&quot;&gt;Some contents&lt;/tag&gt;
</pre>
<p>Example</p>

<pre>  &lt;b tal:omit-tag=&quot;not:bold&quot;&gt;I may not be bold.&lt;/b&gt;
</pre>
<p>If &quot;not:bold&quot; is evaluated as <i>TRUE</i>, then the &lt;b&gt; tag will be omited. If &quot;not:bold&quot; is evaluated as <i>FALSE</i>, then the &lt;b&gt; tag will stay in place.</p>
<p>Why?</p>
<p>omit-tag statements can be used to leave the contents of a tag in place while omitting the surrounding start and end tags if the expression which is evaluated is TRUE.</p>
<p>TIP:</p>
<p>If you want to ALWAYS remove a tag, you can use &quot;omit-tag=&quot;string:1&quot;&quot;</p> <h3>on-error</h3>
<p>Warning: this is currently only partially implemented. &quot;on-error&quot; may be used in Petal templates, but the expression isn't evaluated - Petal simply prints the expression as a string.</p>
<p>Abstract</p>

<pre>  &lt;tag on-error=&quot;EXPRESSION&quot;&gt;...&lt;/tag&gt;
</pre>
<p>Example</p>

<pre>  &lt;p on-error=&quot;string:Cannot access object/method!!&quot;&gt;
    $object/method
  &lt;/p&gt;
</pre>
<p>Why?</p>
<p>When Petal encounters an error, it usually dies with some obscure error message. The &quot;on-error&quot; statement lets you trap the error and replace it with a proper error message.</p> <h3>using multiple statements</h3>
<p>You can do things like:</p>

<pre>  &lt;p tal:define=&quot;children document/children&quot;
     tal:condition=&quot;children&quot;
     tal:repeat=&quot;child children&quot;
     tal:attributes=&quot;lang child/lang; xml:lang child/lang&quot;
     tal:content=&quot;child/data&quot;
     tal:on-error=&quot;string:Ouch!&quot;&gt;Some Dummy Content&lt;/p&gt;
</pre>
<p>Given the fact that XML attributes are not ordered, within the same tag statements will be executed in the following order:</p>

<pre>    define
    condition
    repeat
        attributes
        content
    OR
        replace
    OR
        omit-tag
        content
</pre>
<p>TRAP:</p>
<p>Don't forget that the default prefix is &quot;petal:&quot; NOT &quot;tal:&quot;, until you set the petal namespace in your HTML or XML document as follows:</p>

<pre>    &lt;html xmlns:tal=&quot;http://purl.org/petal/1.0/&quot;&gt;
</pre> <h2>METAL MACROS</h2>
<p>Petal supports an implementation of the METAL specification, which is a very WYSIWYG compatible way of doing template includes.</p> <h3>define-macro</h3>
<p>In order to define a macro inside a file (i.e. a fragment to be included), you use the metal:define-macro directive. For example:</p>

<pre>  File foo.xml
  ============
  &lt;html xmlns:metal=&quot;http://xml.zope.org/namespaces/metal&quot;&gt;
    &lt;body&gt;
      &lt;p metal:define-macro=&quot;footer&quot;&gt;
        (c) Me (r)(tm) (pouet pouet)
      &lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>use-macro</h3>
<p>In order to use a previously defined macro, you use the metal:use-macro directive. For example:</p>

<pre>  File bar.xml
  ============
  &lt;html xmlns:metal=&quot;http://xml.zope.org/namespaces/metal&quot;&gt;
    &lt;body&gt;
      ... plenty of content ...
      &lt;p metal:use-macro=&quot;foo.xml#footer&quot;&gt;
        Page Footer.
      &lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>define-slot</h3>
<p>In any given macro you can define slots, which are bits of macros that can be overridden by something else using the fill-macro directive. To re-use the example above, imagine that we want to be able to optionally override the (pouet pouet) bit with something else:</p>

<pre>  File foo.xml
  ============
  &lt;html xmlns:metal=&quot;http://xml.zope.org/namespaces/metal&quot;&gt;
    &lt;body&gt;
      &lt;p metal:define-macro=&quot;footer&quot;&gt;
        (c) Me (r)(tm) &lt;span metal:define-slot=&quot;pouet&quot;&gt;(pouet pouet)&lt;/span&gt;
      &lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>fill-slot</h3>
<p>Your including file can override any slot using the fill-slot instruction, i.e.</p>

<pre>  File bar.xml
  ============
  &lt;html xmlns:metal=&quot;http://xml.zope.org/namespaces/metal&quot;&gt;
    &lt;body&gt;
      ... plenty of content ...
      &lt;p metal:use-macro=&quot;foo.xml#footer&quot;&gt;
        Page Footer. &lt;span metal:fill-slot=&quot;pouet&quot; petal:omit-tag=&quot;&quot;&gt;(bar baz)&lt;/span&gt;
      &lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>This would result in the macro 'foo.xml#footer' to produce:</p>

<pre>  &lt;html&gt;
    &lt;body&gt;
      &lt;p&gt;
        (c) Me (r)(tm) (bar baz)
      &lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>self includes</h3>
<p>In Zope, METAL macros are expanded first, and then the TAL instructions are processed. However with Petal, METAL macros are expanded at run-time just like regular includes, which allows for recursive macros.</p>
<p>This example templates a sitemap, which on a hierarchically organized site would be recursive by nature:</p>

<pre>  &lt;html xmlns:metal=&quot;http://xml.zope.org/namespaces/metal&quot;
        xmlns:petal=&quot;http://purl.org/petal/1.0/&quot;&gt;
    &lt;body&gt;
      &lt;p&gt;Sitemap:&lt;/p&gt;
      &lt;li metal:define-macro=&quot;recurse&quot;&gt;
        &lt;a href=&quot;#&quot;
           petal:attributes=&quot;href child/Full_Path&quot;
           petal:content=&quot;child/Title&quot;
        &gt;Child Document Title&lt;/a&gt;
        &lt;ul
          petal:define=&quot;children child/Children&quot;
          petal:condition=&quot;children&quot;
          petal:repeat=&quot;child children&quot;
        &gt;
          &lt;li metal:use-macro=&quot;#recurse&quot;&gt;Dummy Child 1&lt;/li&gt;
          &lt;li petal:replace=&quot;nothing&quot;&gt;Dummy Child 2&lt;/li&gt;
          &lt;li petal:replace=&quot;nothing&quot;&gt;Dummy Child 3&lt;/li&gt;
        &lt;/ul&gt;
      &lt;/li&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h2>EXPRESSIONS AND MODIFIERS</h2>
<p>Petal has the ability to bind template variables to the following Perl datatypes: scalars, lists, hash, arrays and objects. The article describes the syntax which is used to access these from Petal templates.</p>
<p>In the following examples, we'll assume that the template is used as follows:</p>

<pre>  my $hashref = some_complex_data_structure();
  my $template = new Petal ('foo.xml');
  print $template-&gt;process ( $hashref );
</pre>
<p>Then we will show how the Petal Expression Syntax maps to the Perl way of accessing these values.</p> <h3>accessing scalar values</h3>
<p>Perl expression</p>

<pre>  $hashref-&gt;{'some_value'};
</pre>
<p>Petal expression</p>

<pre>  some_value
</pre>
<p>Example</p>

<pre>  &lt;!--? Replaces Hello, World with the contents of
        $hashref-&gt;{'some_value'}
  --&gt;
  &lt;span tal:replace=&quot;some_value&quot;&gt;Hello, World&lt;/span&gt;
</pre> <h3>accessing hashes &amp; arrays</h3>
<p>Perl expression</p>

<pre>  $hashref-&gt;{'some_hash'}-&gt;{'a_key'};
</pre>
<p>Petal expression</p>

<pre>  some_hash/a_key
</pre>
<p>Example</p>

<pre>  &lt;!--? Replaces Hello, World with the contents
        of $hashref-&gt;{'some_hash'}-&gt;{'a_key'}
  --&gt;
  &lt;span tal:replace=&quot;some_hash/a_key&quot;&gt;Hello, World&lt;/span&gt;
</pre>
<p>Perl expression</p>

<pre>  $hashref-&gt;{'some_array'}-&gt;[12]
</pre>
<p>Petal expression</p>

<pre>  some_array/12
</pre>
<p>Example</p>

<pre>  &lt;!--? Replaces Hello, World with the contents
       of $hashref-&gt;{'some_array'}-&gt;[12]
  --&gt;
  &lt;span tal:replace=&quot;some_array/12&quot;&gt;Hello, World&lt;/span&gt;
</pre>
<p>Note: You're more likely to want to loop through arrays:</p>

<pre>  &lt;!--? Loops trough the array and displays each values --&gt;
  &lt;ul tal:condition=&quot;some_array&quot;&gt;
    &lt;li tal:repeat=&quot;value some_array&quot;
        tal:content=&quot;value&quot;&gt;Hello, World&lt;/li&gt;
  &lt;/ul&gt;
</pre> <h3>accessing object methods</h3>
<p>Perl expressions</p>

<pre>  1. $hashref-&gt;{'some_object'}-&gt;some_method();
  2. $hashref-&gt;{'some_object'}-&gt;some_method ('foo', 'bar');
  3. $hashref-&gt;{'some_object'}-&gt;some_method ($hashref-&gt;{'some_variable'})
</pre>
<p>Petal expressions</p>

<pre>  1. some_object/some_method
  2a. some_object/some_method 'foo' 'bar'
  2b. some_object/some_method &quot;foo&quot; &quot;bar&quot;
  2c. some_object/some_method --foo --bar
  3. some_object/some_method some_variable
</pre>
<p>Note that the syntax as described in 2c works only if you use strings which do not contain spaces.</p>
<p>Example</p>

<pre>  &lt;p&gt;
    &lt;span tal:replace=&quot;value1&quot;&gt;2&lt;/span&gt; times
    &lt;span tal:replace=&quot;value2&quot;&gt;2&lt;/span&gt; equals
    &lt;span tal:replace=&quot;math_object/multiply value1 value2&quot;&gt;4&lt;/span&gt;
  &lt;/p&gt;
</pre> <h3>composing</h3>
<p>Petal lets you traverse any data structure, i.e.</p>
<p>Perl expression</p>

<pre>  $hashref-&gt;{'some_object'}
          -&gt;some_method()
          -&gt;{'key2'}
          -&gt;some_other_method ( 'foo', $hash-&gt;{bar} );
</pre>
<p>Petal expression</p>

<pre>  some_object/some_method/key2/some_other_method --foo bar
</pre> <h3>true:EXPRESSION</h3>
<pre>  If EXPRESSION returns an array reference
    If this array reference has at least one element
      Returns TRUE
    Else
      Returns FALSE
  Else
    If EXPRESSION returns a TRUE value (according to Perl 'trueness')
      Returns TRUE
    Else
      Returns FALSE
</pre>
<p>the &quot;true:&quot; modifiers should always be used when doing Petal conditions.</p> <h3>false:EXPRESSION</h3>
<p>I'm pretty sure you can work this one out by yourself :-)</p> <h3>set:variable_name EXPRESSION</h3>
<p>Sets the value returned by the evaluation of EXPRESSION in &quot;$hash-&gt;{variable_name}&quot;. For instance:</p>
<p>Perl expression:</p>

<pre>  $hash-&gt;{variable_name} = $hash-&gt;{object}-&gt;method();
</pre>
<p>Petal expression:</p>

<pre>  set:variable_name object/method
</pre> <h3>string:STRING_EXPRESSION</h3>
<p>The &quot;string:&quot; modifier lets you interpolate petal expressions within a string and returns the value.</p>

<pre>  string:Welcome $user/real_name, it is $date!
</pre>
<p>Alternatively, you could write:</p>

<pre>  string:Welcome ${user/real_name}, it is ${date}!
</pre>
<p>The advantage of using curly brackets is that it lets you interpolate expressions which invoke methods with parameters, i.e.</p>

<pre>  string:The current CGI 'action' param is: ${cgi/param --action}
</pre> <h2>ADVANCED PETAL</h2> <h3>writing your own modifiers</h3>
<p>Petal lets you write your own modifiers, either using coderefs or modules.</p>
<p><i>Coderefs</i></p>
<p>Let's say that you want to write an uppercase: modifier, which would uppercase the result of an expression evaluation, as in:</p>

<pre>  uppercase:string:Hello, World
</pre>
<p>Would return</p>

<pre>  HELLO, WORLD
</pre>
<p>Here is what you can do:</p>

<pre>  # don't forget the trailing colon in C&lt;uppercase:&gt; !!
  $Petal::Hash::MODIFIERS-&gt;{'uppercase:'} = sub {
      my $hash = shift;
      my $args = shift;
      my $result = $hash-&gt;fetch ($args);
      return uc ($result);
  };
</pre>
<p><i>Modules.</i></p>
<p>You might want to use a module rather than a coderef. Here is the example above reimplemented as a module:</p>

<pre>    package Petal::Hash::UpperCase;
    use strict;
    use warnings;
    sub process {
      my $class = shift;
      my $hash  = shift;
      my $args  = shift;
      my $result = $hash-&gt;fetch ($args);
      return uc ($result);
    }
    1;
</pre>
<p>As long as your module is in the namespace Petal::Hash::&lt;YourModifierName&gt;, Petal will automatically pick it up and assign it to its lowercased name, i.e. in our example &quot;uppercase:&quot;.</p>
<p>If your modifier is OUTSIDE Petal::Hash::&lt;YourModifierName&gt;, you need to make Petal aware of its existence as follows:</p>

<pre>  use MyPetalModifier::UpperCase;
  $Petal::Hash::MODIFIERS-&gt;{'uppercase:'} = 'MyPetalModifier::UpperCase';
</pre> <h2>Expression keywords</h2>
<p><i>XML encoding / structure keyword</i></p>
<p>By default Petal will encode &quot;&amp;&quot;, &quot;&lt;&quot;, &quot;&quot;&gt; and &quot;&quot;&quot; to &quot;&amp;amp;&quot;, &quot;&amp;lt;&quot;, &amp;gt and &quot;&amp;quot;&quot; respectively. However sometimes you might want to display an expression which is already encoded, in which case you can use the &quot;structure&quot; keyword.</p>

<pre>  structure my/encoded/variable
</pre>
<p>Note that this is a language <i>keyword</i>, not a modifier. It does not use a trailing colon.</p>
<p><i>Petal::Hash caching and fresh keyword</i></p>
<p>Petal caches the expressions which it resolves, i.e. if you write the expression:</p>

<pre>  string:$foo/bar, ${baz/buz/blah}
</pre>
<p>Petal::Hash will compute it once, and then for subsequent accesses to that expression always return the same value. This is almost never a problem, even for loops because a new Petal::Hash object is used for each iteration in order to support proper scoping.</p>
<p>However, in some rare cases you might not want to have that behavior, in which case you need to prefix your expression with the &quot;fresh&quot; keyword, i.e.</p>

<pre>  fresh string:$foo/bar, ${baz/buz/blah}
</pre>
<p>You can use &quot;fresh&quot; with &quot;structure&quot; if you need to:</p>

<pre>  fresh structure string:$foo/bar, ${baz/buz/blah}
</pre>
<p>However the reverse does not work:</p>

<pre>  &lt;!--? VERY BAD, WON'T WORK !!! --&gt;
  structure fresh string:$foo/bar, ${baz/buz/blah}
</pre> <h3>TOY FUNCTIONS (For debugging or if you're curious)</h3>
<p><i>perl -MPetal -e canonical template.xml</i></p>
<p>Displays the canonical template for template.xml. You can set $Petal::INPUT using by setting the PETAL_INPUT environment variable. You can set $Petal::OUTPUT using by setting the PETAL_OUTPUT environment variable.</p>
<p><i>perl -MPetal -e code template.xml</i></p>
<p>Displays the perl code for template.xml. You can set $Petal::INPUT using by setting the PETAL_INPUT environment variable. You can set $Petal::OUTPUT using by setting the PETAL_OUTPUT environment variable.</p>
<p><i>perl -MPetal -e lcode template.xml</i></p>
<p>Displays the perl code for template.xml, with line numbers. You can set $Petal::INPUT using by setting the PETAL_INPUT environment variable. You can set $Petal::OUTPUT using by setting the PETAL_OUTPUT environment variable.</p> <h3>What does Petal do internally?</h3>
<p>The cycle of a Petal template is the following:</p>

<pre>    1. Read the source XML template
    2. $INPUT (XML or HTML) throws XML events from the source file
    3. $OUTPUT (XML or HTML) uses these XML events to canonicalize the template
    4. Petal::CodeGenerator turns the canonical template into Perl code
    5. Petal::Cache::Disk caches the Perl code on disk
    6. Petal turns the perl code into a subroutine
    7. Petal::Cache::Memory caches the subroutine in memory
    8. Petal executes the subroutine
    9. (optional) Petal internationalizes the resulting output.
</pre>
<p>If you are under a persistent environment a la mod_perl, subsequent calls to the same template will be reduced to step 8 until the source template changes.</p>
<p>Otherwise, subsequent calls will resume at step 6, until the source template changes.</p>
<p>If you are using the mod_perl prefork MPM, you can precompile Petal templates into Apache's shared memory at startup by using the cache_only option. This will allow you to run through steps 1-7 without passing any data to Petal.</p> <h2>DECRYPTING WARNINGS AND ERRORS</h2> <h3>&quot;Cannot import module $module. Reason: $@&quot; (nonfatal)</h3>
<p>Petal was not able to import one of the modules. This error warning will be issued when Petal is unable to load a plugin because it has been badly install or is just broken.</p> <h3>&quot;Petal modifier encode: is deprecated&quot; (nonfatal)</h3>
<p>You don't need to use encode:EXPRESSION to XML-encode expression anymore, Petal does it for you. encode: has been turned into a no-op.</p> <h3>Cannot find value for ... (FATAL)</h3>
<p>You tried to invoke an/expression/like/this/one but Petal could not resolve it. This could be because an/expression/like evaluated to undef and hence the remaining this/one could not be resolved.</p>
<p>Usually Petal gives you a line number and a dump of your template as Perl code. You can look at the perl code to try to determine the faulty bit in your template.</p> <h3>not well-formed (invalid token) at ... (FATAL)</h3>
<p>Petal was trying to parse a file that is not well-formed XML or that has strange entities in it. Try to run xmllint on your file to see if it's well formed or try to use the $Petal::INPUT = 'XHTML' option.</p> <h3>other errors</h3>
<p>Either I've forgot to document it, or it's a bug. Send an email to the Petal mailing list.</p> <h2>EXPORTS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Ltd.</p>
<p>Authors: Jean-Michel Hiver, <br/> Fergal Daly &lt;fergal@esatclear.ie&gt;, <br/> and others.</p>
<p>This module free software and is distributed under the same license as Perl itself. Use it at your own risk.</p>
<p>Thanks to everybody on the list who contributed to Petal in the form of patches, bug reports and suggestions. See README for a list of contributors.</p> <h2>SEE ALSO</h2>
<p>Join the Petal mailing list:</p>

<pre>  http://lists.webarch.co.uk/mailman/listinfo/petal
</pre>
<p>Mailing list archives:</p>

<pre>  http://lists.webarch.co.uk/pipermail/petal
</pre>
<p>Have a peek at the TAL / TALES / METAL specs:</p>

<pre>  http://wiki.zope.org/ZPT/TAL
  http://wiki.zope.org/ZPT/TALES
  http://wiki.zope.org/ZPT/METAL
</pre>
