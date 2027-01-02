---
title: "Text::MicroMason::HTMLTemplate(3)"
name: "text-micromason-htmltemplate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-htmltemplate/"
description: "Text::MicroMason::HTMLTemplate – Alternate Syntax like HTML::Template"
---

<p>Text::MicroMason::HTMLTemplate – Alternate Syntax like HTML::Template</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>  use Text::MicroMason;
  my $mason = Text::MicroMason::Base-&gt;new( -HTMLTemplate );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Or use HTML::Template's calling conventions:</p><pre><code>    $template = Text::MicroMason-&gt;new( -HTMLTemplate, filename=&gt;'simple.tmpl' );
    $template-&gt;param( %arguments );
    print $template-&gt;output();</code></pre><p>HTML::Template provides a syntax to embed values into a text template:</p><pre><code>    &lt;TMPL_IF NAME="user_is_dave"&gt;
      I'm sorry &lt;TMPLVAR NAME="name"&gt;, I'm afraid I can't do that right now.
    &lt;TMPL_ELSE&gt;
      &lt;TMPL_IF NAME="daytime_is_morning"&gt;
        Good morning, &lt;TMPLVAR NAME="name"&gt;!
      &lt;TMPL_ELSE&gt;
        Good afternoon, &lt;TMPLVAR NAME="name"&gt;!
      &lt;/TMPL_IF&gt;
    &lt;/TMPL_IF&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This mixin class overrides several methods to allow MicroMason to emulate the template syntax and some of the other features of HTML::Template.</p>
<p>This class automatically includes the following other mixins: TemplateDir, HasParams, and StoreOne.</p> <h3>Compatibility with HTML::Template</h3>
<p>This is not a drop-in replacement for HTML::Template, as the implementation is quite different, but it should be able to process most existing templates without major changes.</p>
<p>This should allow current HTML::Template users to take advantage of MicroMason's one-time compilation feature, which in theory could be faster than HTML::Template's run-time interpretation. (No benchmarking yet.)</p>
<p>The following features of HTML::Template are not supported yet:</p>
<ul> <li>Search path for files. (Candidate for separate mixin class or addition to TemplateDir.)</li> <li>Many HTML::Template options are either unsupported or have different names and need to be mapped to equivalent sets of attributes. (Transform these in the <b>new()</b> method or croak if they're unsupported.)</li>
</ul>
<p>The following features of HTML::Template will likely never be supported due to fundamental differences in implementation:</p>
<dl> 
<dt>•</dt> 
<dd><b>query()</b> method</dd>
</dl>
<p>Contributed patches to more closely support the behavior of HTML::Template would be welcomed by the author.</p> <h3>Template Syntax</h3>
<p>The following elements are recognized by the HTMLTemplate lexer:</p>
<ul> <li><i>literal_text</i> <p>Anything not specifically parsed by the below rule is interpreted as literal text.</p> </li> <li>&lt;TMPL_<i>tagname</i>&gt; <p>A template tag with no attributes.</p> </li> <li>&lt;TMPL_<i>tagname</i> <i>varname</i>&gt; <p>A template tag with a name attribute.</p> </li> <li>&lt;TMPL_<i>tagname</i> NAME=<i>varname</i> <i>option</i>=<i>value</i> ...&gt; <p>A template tag with one or more attributes.</p> </li> <li>&lt;/TMPL_<i>tagname</i>&gt; <p>A closing template tag.</p> </li>
</ul>
<p>The following tags are supported by the HTMLTemplate assembler:</p>
<dl> 
<dt>tmpl_var</dt> 
<dd>&lt;tmpl_var name=... ( default=... ) ( escape=... ) &gt;</dd> 
<dt>tmpl_include</dt> 
<dd>&lt;tmpl_include name=... &gt;</dd> 
<dt>tmpl_if</dt> 
<dd>&lt;tmpl_if name=... &gt; ... &lt;/tmpl_if&gt;</dd> 
<dt>tmpl_unless</dt> 
<dd>&lt;tmpl_unless name=...&gt; ... &lt;/tmpl_unless&gt;</dd> 
<dt>tmpl_else</dt> 
<dd>&lt;tmpl_else&gt;</dd> 
<dt>tmpl_loop</dt> 
<dd>&lt;tmpl_loop name=...&gt; ... &lt;/tmpl_loop&gt;</dd>
</dl> <h3>Supported Attributes</h3>
<dl> 
<dt>associate</dt> 
<dd>Optional reference to a CGI parameter object or other object with a similar <b>param()</b> method.</dd> 
<dt>loop_global_vars (HTML::Template's &quot;global_vars&quot;)</dt> 
<dd>If set to true, don't hide external parameters inside a loop scope.</dd> 
<dt>loop_context_vars</dt> 
<dd>If set to true, defines additional variables within each &lt;TMPL_LOOP&gt;: __counter__, which specifies the row index, and four boolean flags, __odd__, __first__, __inner__, and __last__.</dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new Mason object. If a filename parameter is supplied, the corresponding file is compiled.</dd> 
<dt><b>param()</b></dt> 
<dd>Gets and sets parameter arguments. Similar to the <b>param()</b> method provied by HTML::Template and the CGI module.</dd> 
<dt><b>output()</b></dt> 
<dd>Executes the most-recently compiled template and returns the results. <p>Optionally accepts a filehandle to print the results to.</p>  <pre>  $template-&gt;output( print_to =&gt; *STDOUT );
    </pre> </dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt>lex_token</dt> 
<dd> <pre>  ( $type, $value ) = $mason-&gt;lex_token();
    </pre> <p>Lexer for &lt;TMPL_x&gt; tags.</p> <p>Attempts to parse a token from the template text stored in the global $_ and returns a token type and value. Returns an empty list if unable to parse further due to an error.</p> </dd> 
<dt><b>parse_args()</b></dt> 
<dd>Lexer for arguments within a tag.</dd> 
<dt>assemble_tmpl_*()</dt> 
<dd>These methods define the mapping from the template tags to the equivalent Perl code.</dd> 
<dt><b>filter()</b></dt> 
<dd>Used to implement the escape option for tmpl_var.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The interface being emulated is described in HTML::Template.</p>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
