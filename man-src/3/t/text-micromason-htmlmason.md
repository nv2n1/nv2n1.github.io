---
title: "Text::MicroMason::HTMLMason(3)"
name: "text-micromason-htmlmason"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-htmlmason/"
description: "Text::MicroMason::HTMLMason – Simple Compiler for Mason-style Templating"
---

<p>Text::MicroMason::HTMLMason – Simple Compiler for Mason-style Templating</p> <h2>SYNOPSIS</h2>
<p>Create a MicroMason object to interpret the templates:</p><pre><code>  use Text::MicroMason;
  my $mason = Text::MicroMason-&gt;new();</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Mason syntax provides several ways to mix Perl into a text template:</p><pre><code>  &lt;%args&gt;
    $name
  &lt;/%args&gt;
  % if ( $name eq 'Dave' ) {
    I'm sorry &lt;% $name %&gt;, I'm afraid I can't do that right now.
  % } else {
    &lt;%perl&gt;
      my $hour = (localtime)[2];
      my $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
    &lt;/%perl&gt;
    Good &lt;% $daypart %&gt;, &lt;% $name %&gt;!
  % }
  &lt;&amp; "includes/standard_footer.msn" &amp;&gt;
  &lt;%doc&gt;
    Here's a private developr comment describing this template. 
  &lt;/%doc&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Text::MicroMason::HTMLMason class provides lexer and assembler methods that allow Text::MicroMason to handle most elements of HTML::Mason's template syntax.</p> <h3>Compatibility with HTML::Mason</h3>
<p>HTML::Mason is a full-featured application server toolkit with many fatures, of which only the templating functionality is emulated.</p>
<p>The following sets of HTML::Mason features <b>are</b> supported by Text::MicroMason:</p>
<ul> <li>Template interpolation with &lt;% expr %&gt;</li> <li>Literal Perl lines with leading %</li> <li>Named %args, %perl, %once, %init, %cleanup, and %doc blocks</li> <li>The $m mason object, although with many fewer methods</li> <li>Expression filtering with |h and |u (via -Filter mixin)</li>
</ul>
<p>The following sets of HTML::Mason features are <b>not</b> supported by Text::MicroMason:</p>
<ul> <li>No %attr, %flag, %shared, %method, or %def blocks.</li> <li>No shared files like autohandler and dhandler.</li> <li>No $r request object. No mod_perl integration or configuration capability.</li>
</ul>
<p>Contributed patches to add these features of HTML::Mason would be welcomed by the author. Possible implementations are described in Text::MicroMason::ToDo.</p> <h3>Private Methods</h3>
<p>The following internal methods are used to implement the syntax described below.</p>
<dl> 
<dt>lex_token</dt> 
<dd> <pre>  ( $type, $value ) = $mason-&gt;lex_token();
    </pre> <p>Supports HTML::Mason's markup syntax.</p> <p>Attempts to parse a token from the template text stored in the global $_ and returns a token type and value. Returns an empty list if unable to parse further due to an error.</p> </dd> 
<dt><b>assembler_rules()</b></dt> 
<dd>Returns a hash of text elements used for Perl subroutine assembly. Used by <b>assemble()</b>. <p>Supports HTML::Mason's named blocks of Perl code and documentation: %once, %init, %cleanup, and %doc.</p> </dd> 
<dt>assemble_args</dt> 
<dd>Called by <b>assemble()</b>, this method provides support for Mason's &lt;%args&gt; blocks.</dd>
</dl> <h2>TEMPLATE SYNTAX</h2>
<p>Here's an example of Mason-style templating, taken from HTML::Mason:</p>

<pre>    % my $noun = 'World';
    Hello &lt;% $noun %&gt;!
    How are ya?
</pre>
<p>Interpreting this template with Text::MicroMason produces the same output as it would in HTML::Mason:</p>

<pre>    Hello World!
    How are ya?
</pre>
<p>Text::MicroMason::HTMLMason supports a syntax that is mostly a subset of that used by HTML::Mason.</p> <h3>Template Markup</h3>
<p>The following types of markup are recognized in template pages:</p>
<ul> <li><i>literal_text</i> <p>Anything not specifically parsed by one of the below rules is interpreted as literal text.</p> </li> <li>&lt;% <i>perl_expr</i> %&gt; <p>A Perl expression to be interpolated into the result.</p> <p>For example, the following template text will return a scheduled greeting:</p>  <pre>    Good &lt;% (localtime)[2]&gt;11 ? 'afternoon' : 'morning' %&gt;.
    </pre> <p>The block may span multiple lines and is scoped inside a &quot;do&quot; block, so it may contain multiple Perl statements and it need not end with a semicolon.</p>  <pre>    Good &lt;% my $h = (localtime)[2]; $h &gt; 11 ? 'afternoon' 
                                            : 'morning'  %&gt;.
    </pre> </li> <li>% <i>perl_code</i> <p>Lines which begin with the % character, without any leading whitespace, may contain arbitrary Perl code to be executed when encountering this portion of the template. Their result is not interpolated into the result.</p> <p>For example, the following template text will return a scheduled greeting:</p>  <pre>    % my $daypart = (localtime)[2]&gt;11 ? 'afternoon' : 'morning';
    Good &lt;% $daypart %&gt;.
    </pre> <p>The line may contain one or more statements. This code is is not placed in its own block scope, so it should typically end with a semicolon; it can still open a spanning block scope closed by a later perl block.</p> <p>For example, the following template text will return one of two different messages each time it's interpreted:</p>  <pre>    % if ( int rand 2 ) {
      Hello World!
    % } else {
      Goodbye Cruel World!
    % }
    </pre> <p>This also allows you to quickly comment out sections of a template by prefacing each line with &quot;% #&quot;.</p> <p>This is equivalent to a &lt;%perl&gt;...&lt;/%perl&gt; block.</p> </li> <li>&lt;&amp; <i>template_filename</i>, <i>arguments</i> &amp;&gt; <p>Includes the results of a separate file containing MicroMason code, compiling it and executing it with any arguments passed after the filename.</p> <p>For example, we could place the following template text into an separate file:</p>  <pre>    Good &lt;% $ARGS{hour} &gt;11 ? 'afternoon' : 'morning' %&gt;.
    </pre> <p>Assuming this file was named &quot;greeting.msn&quot;, its results could be embedded within the output of another script as follows:</p>  <pre>  &lt;&amp; &quot;greeting.msn&quot;, hour =&gt; (localtime)[2] &amp;&gt;
    </pre> </li> <li>&lt;%<i>name</i>&gt; ... &lt;/%<i>name</i>&gt; <p>A named block contains a span of text. The name at the start and end must match, and must be one of the supported block names.</p> <p>Depending on the name, performs one of the behaviors described in &quot;Named Blocks&quot;.</p> </li>
</ul> <h3>Named Blocks</h3>
<p>The following types of named blocks are supported:</p>
<ul> <li>&lt;%perl&gt; <i>perl_code</i> &lt;/%perl&gt; <p>Blocks surrounded by %perl tags may contain arbitrary Perl code. Their result is not interpolated into the result.</p> <p>These blocks may span multiple lines in your template file. For example, the below template initializes a Perl variable inside a %perl block, and then interpolates the result into a message.</p>  <pre>    &lt;%perl&gt; 
      my $count = join '', map &quot;$_... &quot;, ( 1 .. 9 ); 
    &lt;/%perl&gt;
    Here are some numbers: &lt;% $count %&gt;
    </pre> <p>The code may contain one or more statements. This code is is not placed in its own block scope, so it should typically end with a semicolon; it can still open a spanning block scope closed by a later perl block.</p> <p>For example, when the below template text is evaluated it will return a sequence of digits:</p>  <pre>    Here are some numbers: 
    &lt;%perl&gt; 
      foreach my $digit ( 1 .. 9 ) { 
    &lt;/%perl&gt;
        &lt;% $digit %&gt;... 
    &lt;%perl&gt; 
      } 
    &lt;/%perl&gt;
    </pre> <p>If the block is immediately followed by a line break, that break is discarded. These blocks are not whitespace sensitive, so the template could be combined into a single line if desired.</p> </li> <li>&lt;%args&gt; <i>variable</i> =&gt; <i>default</i> &lt;/%args&gt; <p>Defines a collection of variables to be initialized from named arguments passed to the subroutine. Arguments are separated by one or more newlines, and may optionally be followed by a default value. If no default value is provided, the argument is required and the subroutine will croak if it is not provided.</p> <p>For example, adding the following block to a template will initialize the three named variables, and will fail if no &quot;a =&gt; '...'&quot; argument pair is passed:</p>  <pre>  &lt;%args&gt;
    $a
    @b =&gt; qw( foo bar baz )
    %c =&gt; ()
  &lt;/%args&gt;
    </pre> <p>All the arguments are available as lexically scoped (&quot;my&quot;) variables in the rest of the component. Default expressions are evaluated in top-to-bottom order, and one expression may reference an earlier one.</p> <p>Only valid Perl variable names may be used in &lt;%args&gt; sections. Parameters with non-valid variable names cannot be pre-declared and must be fetched manually out of the %ARGS hash.</p> </li> <li>&lt;%init&gt; <i>perl_code</i> &lt;/%init&gt; <p>Similar to a %perl block, except that the code is moved up to the start of the subroutine. This allows a template's initialization code to be moved to the end of the file rather than requiring it to be at the top.</p> <p>For example, the following template text will return a scheduled greeting:</p>  <pre>    Good &lt;% $daypart %&gt;.
    &lt;%init&gt; 
      my $daypart = (localtime)[2]&gt;11 ? 'afternoon' : 'morning';
    &lt;/%init&gt;
    </pre> </li> <li>&lt;%cleanup&gt; <i>perl_code</i> &lt;/%cleanup&gt; <p>Similar to a %perl block, except that the code is moved down to the end of the subroutine.</p> </li> <li>&lt;%once&gt; <i>perl_code</i> &lt;/%once&gt; <p>Similar to a %perl block, except that the code is executed once, when the template is first compiled. (If a caller is using execute, this code will be run repeatedly, but if they call compile and then invoke the resulting subroutine multiple times, the %once code will only execute during the compilation step.)</p> <p>This code does not have access to %ARGS and can not generate output. It can be used to define constants, create persistent variables, or otherwise prepare the environment.</p> <p>For example, the following template text will return a increasing number each time it is called:</p>  <pre>    &lt;%once&gt; 
      my $counter = 1000;
    &lt;/%once&gt;
    The count is &lt;% ++ $counter %&gt;.
    </pre> </li> <li>&lt;%doc&gt; ... &lt;/%doc&gt; <p>Provides space for template developer documentation or comments which are not included in the output.</p> </li> <li>&lt;%text&gt; ... &lt;/%text&gt; <p>Produces literal text in the template output. Can be used to surround text that contains other markup tags that should not be interpreted.</p> <p>Equivalent to un-marked-up text.</p> </li>
</ul>
<p>The following types of named blocks are not supported by HTML::Mason, but are supported here as a side-effect of the way the lexer and assembler are implemented.</p>
<ul> <li>&lt;%expr&gt; ... &lt;/%expr&gt; <p>A Perl expression to be interpolated into the result. The block may span multiple lines and is scoped inside a &quot;do&quot; block, so it may contain multiple Perl statements and it need not end with a semicolon.</p> <p>Equivalent to the &quot;&lt;% ... %&gt;&quot; markup syntax.</p> </li> <li>&lt;%file&gt; <i>template_filename</i>, <i>arguments</i> &lt;/%file&gt; <p>Includes the results of a separate file containing MicroMason code, compiling it and executing it with any arguments passed after the filename.</p>  <pre>  &lt;%file&gt; &quot;greeting.msn&quot;, hour =&gt; (localtime)[2] &lt;/%file&gt;
    </pre> <p>Equivalent to the &quot;&lt;&amp; ... &amp;&gt;&quot; markup syntax.</p> </li>
</ul> <h2>TEMPLATE CODING TECHNIQUES</h2> <h3>Assembling Perl Source Code</h3>
<p>When Text::MicroMason::Base assembles your lexed template into the equivalent Perl subroutine, all of the literal (non-Perl) pieces are converted to &quot;$_out-&gt;('text');&quot; statements, and the interpolated expressions are converted to &quot;$_out-&gt;( do { expr } );&quot; statements. Code from %perl blocks and % lines are included exactly as-is.</p>
<p>Your code is eval'd in the &quot;Text::MicroMason::Commands&quot; package. The &quot;use strict;&quot; pragma is enabled by default to simplify debugging.</p> <h3>Internal Sub-templates</h3>
<p>You can create sub-templates within your template text by defining them as anonymous subroutines and then calling them repeatedly. For example, the following template will concatenate the results of the draw_item sub-template for each of three items:</p>

<pre>    &lt;h1&gt;We've Got Items!&lt;/h1&gt;
    
    % my $draw_item = sub {
      &lt;p&gt;&lt;b&gt;&lt;% $_[0] %&gt;&lt;/b&gt;:&lt;br&gt;
        &lt;a href=&quot;/more?item=&lt;% $_[0] %&gt;&quot;&gt;See more about &lt;% $_[0] %&gt;.&lt;/p&gt;
    % };
    
    &lt;%perl&gt;
      foreach my $item ( qw( Foo Bar Baz ) ) {
        $draw_item-&gt;( $item );
      }
    &lt;/%perl&gt;
</pre> <h3>Returning Text from Perl Blocks</h3>
<p>To append to the result from within Perl code, call $_out-&gt;(<i>text</i>). (The $_out-&gt;() syntax is unavailable in older versions of Perl; use the equivalent &amp;$<b>_out()</b> syntax instead.)</p>
<p>For example, the below template text will return '123456789' when it is evaluated:</p>

<pre>    &lt;%perl&gt;
      foreach my $digit ( 1 .. 9 ) {
        $_out-&gt;( $digit )
      }
    &lt;/%perl&gt;
</pre>
<p>You can also directly manipulate the value @OUT, which contains the accumulating result.</p>
<p>For example, the below template text will return an altered version of its message if a true value for 'minor' is passed as an argument when the template is executed:</p>

<pre>    This is a funny joke.
    % if ( $ARGS{minor} ) { foreach ( @OUT ) { tr[a-z][n-za-m] } }
</pre> <h2>SEE ALSO</h2>
<p>For a full-featured web application system using this template syntax, see HTML::Mason.</p>
<p>For an overview of this distribution, see Text::MicroMason.</p>
<p>This is a subclass intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
