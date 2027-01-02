---
title: "Text::MicroMason(3)"
name: "text-micromason"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason/"
description: "Text::MicroMason – Simple and Extensible Templating"
---

<p>Text::MicroMason – Simple and Extensible Templating</p> <h2>SYNOPSIS</h2>
<p>Mason syntax provides several ways to mix Perl into a text template:</p><pre><code>    &lt;%args&gt;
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
    % }</code></pre><p>Create a MicroMason object to interpret the templates:</p><pre><code>    use Text::MicroMason;
    $mason = Text::MicroMason-&gt;new();</code></pre><p>Use the compile method to convert templates into a subroutines:</p><pre><code>    $coderef = $mason-&gt;compile( text=&gt;$template );
    print $coderef-&gt;('name'=&gt;'Alice');</code></pre><p>Or use the execute method to parse and evaluate in one call:</p><pre><code>    print $mason-&gt;execute( text=&gt;$template, 'name'=&gt;'Bob' );</code></pre><p>Templates stored in files can be run directly or included in others:</p><pre><code>    print $mason-&gt;execute( file=&gt;"./greeting.msn", 'name'=&gt;'Charles');</code></pre><p>For additional features, select mixin classes to add to your MicroMason object:</p><pre><code>    $mason = Text::MicroMason-&gt;new( qw( -CatchErrors -Safe -Filters ) );</code></pre><p>You can import various functions if you prefer to avoid method calls:</p><pre><code>    use Text::MicroMason::Functions qw( compile execute );
    print execute($template, 'name'=&gt;'Dave');
    $coderef = compile($template);
    print $coderef-&gt;('name'=&gt;'Bob');</code></pre><h2>DESCRIPTION</h2>
<p>Text::MicroMason interpolates blocks of Perl code embedded into text strings.</p>
<p>Each MicroMason object acts as a &quot;template compiler,&quot; which converts templates from text-with-embedded-code formats into ready-to-execute Perl subroutines.</p> <h3>MicroMason Initialization</h3>
<p>Use the <b>new()</b> method to create a Text::MicroMason object with the appropriate mixins and attributes.</p>

<pre>  $mason = Text::MicroMason-&gt;new( %attribs );
</pre>
<p>You may pass attributes as key-value pairs to the <b>new()</b> method to save various options for later use by the <b>compile()</b> method.</p> <h3>Template Compilation</h3>
<p>To compile a text template, pass it to the <b>compile()</b> method to produce a new Perl subroutine to be returned as a code reference:</p>

<pre>  $code_ref = $mason-&gt;compile( $type =&gt; $source, %attribs );
</pre>
<p>Any attributes provided to <b>compile()</b> will temporarily override the persistent options defined by <b>new()</b>, for that template only.</p>
<p>You can provide the template as a text string, a file name, or an open file handle:</p>

<pre>  $code_ref = $mason-&gt;compile( text =&gt; $template );
  $code_ref = $mason-&gt;compile( text =&gt; \$template );
  $code_ref = $mason-&gt;compile( file =&gt; $filename );
  $code_ref = $mason-&gt;compile( handle =&gt; $fh );
  $code_ref = $mason-&gt;compile( handle =&gt; \*FILE );
</pre>
<p>Template files are just plain text files that contains the string to be parsed. The files may have any name and extension you wish. The filename specified can either be absolute or relative to the program's current directory.</p> <h3>Template Execution</h3>
<p>To execute the template and obtain the output, call a compiled function:</p>

<pre>  $result = $code_ref-&gt;( @arguments );
</pre>
<p>(Note that the $code_ref-&gt;() syntax is unavailable in older versions of Perl; use the equivalent &amp;$<b>code_ref()</b> syntax instead.)</p>
<p>As a shortcut, the execute method compiles and runs the template one time:</p>

<pre>  $result = $mason-&gt;execute( $type =&gt; $source, @arguments );
  $result = $mason-&gt;execute( $type =&gt; $source, \%attribs, @arguments );
</pre> <h3>Argument Passing</h3>
<p>You can pass arguments to a template subroutine using positional or named arguments.</p>
<p>For positional arguments, pass the argument list and read from @_ as usual:</p>

<pre>  $mason-&gt;compile( text=&gt;'Hello &lt;% shift(@_) %&gt;.' )-&gt;( 'Dave' );
</pre>
<p>For named arguments, pass in a hash of key-value pairs to be made accessible in an %ARGS hash within the template subroutine:</p>

<pre>  $mason-&gt;compile( text=&gt;'Hello &lt;% $ARGS{name} %&gt;.' )-&gt;( name=&gt;'Dave' );
</pre>
<p>Additionally, you can use named arguments with the %args block syntax:</p>

<pre>  $mason-&gt;compile( text=&gt;'&lt;%args&gt;$name&lt;/%args&gt;Hello &lt;% $name %&gt;.' )-&gt;( name=&gt;'Dave' );
</pre> <h3>Mixin Selection</h3>
<p>Arguments passed to <b>new()</b> that begin with a dash will be added as mixin classes.</p>

<pre>  $mason = Text::MicroMason-&gt;new( -Mixin1, %attribs, -Mixin2 );
</pre>
<p>Every MicroMason object inherits from an abstract Base class and some set of mixin classes. By combining mixins you can create subclasses with the desired combination of features. See Text::MicroMason::Base for documentation of the base class, including private methods and extension mechanisms.</p>
<p>If you call the new method on Text::MicroMason, it automatically includes the HTMLMason mixin, which provides the standard template syntax. If you want to create an object without the default HTMLMason functionality, call Text::MicroMason::Base-&gt;<b>new()</b> instead.</p>
<p>Some mixins define the syntax for a particular template format. You will generally need to select one, and only one, of the mixins listed in &quot;TEMPLATE SYNTAXES&quot;.</p>
<p>Other mixins provide optional functionality. Those mixins may define additional public methods, and may support or require values for various additional attributes. For a list of such mixin classes, see &quot;MIXIN FEATURES&quot;.</p> <h2>TEMPLATE SYNTAXES</h2>
<p>Templates contain a mix of literal text to be output with some type of markup syntax which specifies more complex behaviors.</p>
<p>The Text::MicroMason::HTMLMason mixin is selected by default. To enable an alternative, pass its name to Text::MicroMason::Base-&gt;new( - MixinName ).</p> <h3>HTMLMason</h3>
<p>The HTMLMason mixin provides lexer and assembler methods that handle most elements of HTML::Mason's template syntax.</p>

<pre>  my $mason = Text::MicroMason::Base-&gt;new( -HTMLMason );
  my $output = $mason-&gt;execute( text =&gt; $template, name =&gt; 'Bob' );
    &lt;%args&gt;
      $name =&gt; 'Guest' 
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
    &lt;&amp; &quot;includes/standard_footer.msn&quot; &amp;&gt;
    &lt;%doc&gt;
      Here's a private developr comment describing this template. 
    &lt;/%doc&gt;
</pre>
<p>For a definition of the template syntax, see Text::MicroMason::HTMLMason.</p> <h3>DoubleQuote</h3>
<p>The DoubleQuote mixin uses Perl's double-quoting interpolation as a minimalist syntax for templating.</p>

<pre>  my $mason = Text::MicroMason::Base-&gt;new( -DoubleQuote );
  my $output = $mason-&gt;execute( text =&gt; $template, name =&gt; 'Bob' );
    ${ $::hour = (localtime)[2];
      $::daypart = ( $::hour &gt; 11 ) ? 'afternoon' : 'morning'; 
    \'' }
    Good $::daypart, $ARGS{name}!
</pre>
<p>For more information see Text::MicroMason::DoubleQuote.</p> <h3>Embperl</h3>
<p>The Embperl mixin support a template syntax similar to that used by the HTML::Embperl module.</p>

<pre>  my $mason = Text::MicroMason::Base-&gt;new( -Embperl );
  my $output = $mason-&gt;execute( text =&gt; $template, name =&gt; 'Bob' );
    [- my $name = $ARGS{name}; -]
    [$ if $name eq 'Dave' $]
      I'm sorry [+ $name +], I'm afraid I can't do that right now.
    [$ else $]
      [- 
        my $hour = (localtime)[2];
        my $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
      -]
      Good [+ $daypart +], [+ $name +]!
    [$ endif $]
</pre>
<p>For more information see Text::MicroMason::Embperl.</p> <h3>HTMLTemplate</h3>
<p>The HTMLTemplate mixin supports a syntax similar to that used by the HTML::Template module.</p>

<pre>  my $mason = Text::MicroMason::Base-&gt;new( -HTMLTemplate );
  my $output = $mason-&gt;execute( text =&gt; $template, name =&gt; 'Bob' );
    &lt;TMPL_IF NAME=&quot;user_is_dave&quot;&gt;
      I'm sorry &lt;TMPLVAR NAME=&quot;name&quot;&gt;, I'm afraid I can't do that right now.
    &lt;TMPL_ELSE&gt;
      &lt;TMPL_IF NAME=&quot;daytime_is_morning&quot;&gt;
        Good morning, &lt;TMPLVAR NAME=&quot;name&quot;&gt;!
      &lt;TMPL_ELSE&gt;
        Good afternoon, &lt;TMPLVAR NAME=&quot;name&quot;&gt;!
      &lt;/TMPL_IF&gt;
    &lt;/TMPL_IF&gt;
</pre>
<p>For more information see Text::MicroMason::HTMLTemplate.</p> <h3>ServerPages</h3>
<p>The ServerPages mixin supports a syntax similar to that used by the Apache::ASP module.</p>

<pre>  my $mason = Text::MicroMason::Base-&gt;new( -ServerPages );
  my $output = $mason-&gt;execute( text =&gt; $template, name =&gt; 'Bob' );
    &lt;% my $name = $ARGS{name};
      if ( $name eq 'Dave' ) {  %&gt;
      I'm sorry &lt;%= $name %&gt;, I'm afraid I can't do that right now.
    &lt;% } else { 
        my $hour = (localtime)[2];
        my $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
      %&gt;
      Good &lt;%= $daypart %&gt;, &lt;%= $name %&gt;!
    &lt;% } %&gt;
</pre>
<p>For more information see Text::MicroMason::ServerPages.</p> <h3>Sprintf</h3>
<p>The Sprintf mixin uses Perl's sprintf formatting syntax for templating.</p>

<pre>  my $mason = Text::MicroMason::Base-&gt;new( -Sprintf );
  my $output = $mason-&gt;execute( text =&gt; $template, 'morning', 'Bob' );
    Good %s, %s!
</pre>
<p>For more information see Text::MicroMason::Sprintf.</p> <h3>TextTemplate</h3>
<p>The TextTemplate mixin supports a syntax similar to that used by the Text::Template module.</p>

<pre>  my $mason = Text::MicroMason::Base-&gt;new( -TextTemplate );
  my $output = $mason-&gt;execute( text =&gt; $template, name =&gt; 'Bob' );
    { $hour = (localtime)[2];
      $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
    '' }
    Good { $daypart }, { $name }!
</pre>
<p>For more information see Text::MicroMason::TextTemplate.</p> <h2>MIXIN FEATURES</h2>
<p>The following mixin classes can be layered on to your MicroMason object to provide additional functionality.</p>
<p>To add a mixin's functionality, pass it's name with a dash to the <b>new()</b> method:</p>

<pre>  $mason = Text::MicroMason-&gt;new( -CatchErrors, -PostProcess );
</pre> <h3>AllowGlobals</h3>
<p>Enables access to a set of package variables to be shared with templates.</p>
<p>For details see Text::MicroMason::AllowGlobals.</p> <h3>CatchErrors</h3>
<p>Both compilation and run-time errors in your template are handled as fatal exceptions. To prevent a template error from ending your program, enclose it in an eval block:</p>

<pre>  my $result = eval { $mason-&gt;execute( text =&gt; $template ) };
  if ( $@ ) {
    print &quot;Unable to execute template: $@&quot;;
  } else {
    print $result;
  }
</pre>
<p>To transparently add this functionality to your MicroMason object, see Text::MicroMason::CatchErrors.</p> <h3>CompileCache</h3>
<p>Calling execute repeatedly will be slower than compiling once and calling the template function repeatedly, unless you enable compilation caching.</p>
<p>For details see Text::MicroMason::CompileCache.</p> <h3>Debug</h3>
<p>When trying to debug a template problem, it can be helpful to watch the internal processes of template compilation. This mixin adds controllable warning messages that show the intermediate parse information.</p>
<p>For details see Text::MicroMason::Debug.</p> <h3>LineNumbers</h3>
<p>Provide better line numbers when compilation fails, at the cost of potentially slower compilation and execution.</p>
<p>For details see Text::MicroMason::LineNumbers.</p> <h3>ExecuteCache</h3>
<p>Each time you execute the template all of the logic will be re- evaluated, unless you enable execution caching, which stores the output of each template for each given set of arguments.</p>
<p>For details see Text::MicroMason::ExecuteCache.</p> <h3>Filters</h3>
<p>HTML::Mason provides an expression filtering mechanism which is typically used for applying HTML and URL escaping functions to output.</p>

<pre>  Text::MicroMason-&gt;new(-Filters)-&gt;compile( text =&gt; $template );
  &lt;p&gt; Hello &lt;% $name |h %&gt;!
</pre>
<p>The Filters mixin provides this capability for Text::MicroMason templates. To select it, add its name to your Mason initialization call:</p>

<pre>  my $mason = Text::MicroMason-&gt;new( -Filters );
</pre>
<p>Output expressions may then be followed by &quot;|h&quot; or &quot;|u&quot; escapes; for example this line would convert any ampersands in the output to the equivalent HTML entity:</p>

<pre>  Welcome to &lt;% $company_name |h %&gt;
</pre>
<p>For more information see Text::MicroMason::Filters.</p> <h3>PassVariables</h3>
<p>Allows you to pass arguments to templates as variables instead of the basic argument list.</p>
<p>For details see Text::MicroMason::PostProcess.</p> <h3>PostProcess</h3>
<p>Allows you to specify one or more functions through which all template output should be passed before it is returned.</p>
<p>For details see Text::MicroMason::PostProcess.</p> <h3>Safe</h3>
<p>By default, the code embedded in a template has accss to all of the capabilities of your Perl process, and could potentially perform dangerous activities such as accessing or modifying files and starting other programs.</p>
<p>If you need to execute untrusted templates, use the Safe module, which can restrict the operations and data structures that template code can access.</p>
<p>To add this functionality to your MicroMason object, see Text::MicroMason::Safe.</p> <h3>TemplateDir</h3>
<p>The filenames passed to the <b>compile()</b> or <b>execute()</b> methods can be looked up relative to a base directory path or the current template file.</p>
<p>To add this functionality to your MicroMason object, see Text::MicroMason::TemplateDir.</p> <h3>TemplatePath</h3>
<p>The filenames passed to the <b>compile()</b> or <b>execute()</b> methods are looked up relative to a list of multiple base directory paths, in order. It tries as hard as possible to maintain compatibility with caching and &lt;&amp; &amp;&gt; template includes.</p>
<p>To add this functionality to your MicroMason object, see Text::MicroMason::TemplatePath.</p> <h2>OTHER INTERFACES</h2> <h3>Function Exporter</h3>
<p>Importable functions are provided for users who prefer a procedural interface.</p>
<p>The supported functions are listed in Text::MicroMason::Functions. (For backwards compatibility, those functions can also be imported from the main Text::MicroMason package.)</p> <h3>Template Frameworks</h3>
<p>Adaptor modules are available to use MicroMason from within other frameworks. For more information, see Any::Template::Backend::Text::MicroMason and Catalyst::View::MicroMason.</p> <h3>Inline</h3>
<p>MicroMason templates can be embbeded within your source code using Inline. For more information, see Inline::Mason.</p> <h2>EXCEPTIONS</h2>
<p>Text::MicroMason croaks on error, with an appropriate error string. Some commonly occurring error messages are described below (where %s indicates variable message text). See also the pod for each mixin class, for additional exception strings that may be thrown.</p>
<ul> <li>MicroMason parsing halted at %s <p>Indicates that the parser was unable to finish tokenising the source text. Generally this means that there is a bug somewhere in the regular expressions used by <b>lex()</b>.</p> <p>(If you encounter this error, please feel free to file a bug report or send an example of the error to the author using the addresses below, and I'll attempt to correct it in a future release.)</p> </li> <li>MicroMason compilation failed: %s <p>The template was parsed successfully, but the Perl subroutine declaration it was converted to failed to compile. This is generally a result of a syntax error in one of the Perl expressions used within the template.</p> </li> <li>Error in template subroutine: %s <p>Additional diagnostic for compilation errors, showing the text of the subroutine which failed to compile.</p> </li> <li>Error in template file %s, interpreted as: %s <p>Additional diagnostic for compilation errors in external files, showing the filename and the text of the subroutine which failed to compile.</p> </li> <li>MicroMason execution failed: %s <p>After parsing and compiling the template successfully, the subroutine was run and caused a fatal exception, generally because that some Perl code used within the template caused <b>die()</b> to be called (or an equivalent function like croak or confess).</p> </li> <li>MicroMason: filename is missing or empty <p>One of the compile or execute methods was called with an empty or undefined filename, or one of the compile_file or execute_file methods was called with no arguments.</p> </li> <li>MicroMason can't read from %s: %s <p>One of the compile_file or execute_file functions was called but we were unable to read the requested file, because the file path is incorrect or we have insufficient privileges to read that file.</p> </li> <li>[Reference / Object] <p>If the code inside the template throws a reference or object while calling <b>die()</b>, MicroMason will re-throw the reference to the calling code.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
