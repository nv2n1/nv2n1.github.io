---
title: "Text::MicroMason::Functions(3)"
name: "text-micromason-functions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-functions/"
description: "Text::MicroMason::Functions – Function Exporter for Simple Mason Templates"
---

<p>Text::MicroMason::Functions – Function Exporter for Simple Mason Templates</p> <h2>SYNOPSIS</h2>
<p>Use the execute function to parse and evaluate a template:</p><pre><code>    use Text::MicroMason::Functions qw( execute );
    print execute($template, 'name'=&gt;'Dave');</code></pre><p>Or compile it into a subroutine, and evaluate repeatedly:</p><pre><code>    use Text::MicroMason::Functions qw( compile );
    $coderef = compile($template);
    print $coderef-&gt;('name'=&gt;'Dave');
    print $coderef-&gt;('name'=&gt;'Bob');</code></pre><p>Templates stored in files can be run directly or included in others:</p><pre><code>    use Text::MicroMason::Functions qw( execute_file );
    print execute_file( "./greeting.msn", 'name'=&gt;'Charles');</code></pre><p>Safe usage restricts templates from accessing your files or data:</p><pre><code>    use Text::MicroMason::Functions qw( safe_execute );
    print safe_execute( $template, 'name'=&gt;'Bob');</code></pre><p>All above functions are available in an error-catching "try_*" form:</p><pre><code>    use Text::MicroMason::Functions qw( try_execute );
    ($result, $error) = try_execute( $template, 'name'=&gt;'Alice');</code></pre><h2>DESCRIPTION</h2>
<p>As an alternative to the object-oriented interface, text containing MicroMason markup code can be compiled and executed by calling the following functions.</p>
<p>Please note that this interface is maintained primarily for backward compatibility with version 1 of Text::MicroMason, and it does not provide access to some of the newer features.</p>
<p>Each function creates a new MicroMason object, including any necessary traits such as Safe compilation or CatchErrors for exceptions, and then passes its arguments to an appropriate method on that object.</p>
<p>You may import any of these functions by including their names in your &quot;use Text::MicroMason&quot; statement.</p> <h3>Basic Invocation</h3>
<p>To evaluate a Mason-like template, pass it to <b>execute()</b>:</p>

<pre>  $result = execute( $mason_text );
</pre>
<p>Alternately, you can call <b>compile()</b> to generate a subroutine for your template, and then run the subroutine:</p>

<pre>  $result = compile( $mason_text )-&gt;();
</pre>
<p>If you will be interpreting the same template repeatedly, you can save the compiled version for faster execution:</p>

<pre>  $sub_ref = compile( $mason_text );
  $result = $sub_ref-&gt;();
</pre>
<p>(Note that the $sub_ref-&gt;() syntax is unavailable in older versions of Perl; use the equivalent &amp;$<b>sub_ref()</b> syntax instead.)</p> <h3>Argument Passing</h3>
<p>You can also pass a list of key-value pairs as arguments to execute, or to the compiled subroutine:</p>

<pre>  $result = execute( $mason_text, %args );
  
  $result = $sub_ref-&gt;( %args );
</pre>
<p>Within the scope of your template, any arguments that were provided will be accessible in the global @_, the %ARGS hash, and any variables named in an %args block.</p>
<p>For example, the below calls will all return '&lt;b&gt;Foo&lt;/b&gt;':</p>

<pre>  execute('&lt;b&gt;&lt;% shift(@_) %&gt;&lt;/b&gt;', 'Foo');
  execute('&lt;b&gt;&lt;% $ARGS{label} %&gt;&lt;/b&gt;', label=&gt;'Foo');
  execute('&lt;%args&gt;$label&lt;/%args&gt;&lt;b&gt;&lt;% $label %&gt;&lt;/b&gt;', label=&gt;'Foo');
</pre> <h3>Template Files</h3>
<p>A parallel set of functions exist to handle templates which are stored in a file:</p>

<pre>  $template = compile_file( './report_tmpl.msn' );
  $result = $template-&gt;( %args );
  $result = execute_file( './report_tmpl.msn', %args );
</pre>
<p>Template documents are just plain text files that contains the string to be parsed. The files may have any name you wish, and the .msn extension shown above is not required.</p> <h3>Error Checking</h3>
<p>Both compilation and run-time errors in your template are handled as fatal exceptions. The provided <b>try_execute()</b> and <b>try_compile()</b> functions use a mixin class which wraps an eval { } block around the basic <b>execute()</b> or <b>compile()</b> methods. In a scalar context they return the result of the call, or undef if it failed; in a list context they return the results of the call (undef if it failed) followed by the error message (undef if it succeeded). For example:</p>

<pre>  ($result, $error) = try_execute( $mason_text );
  if ( ! $error ) {
    print $result;
  } else {
    print &quot;Unable to execute template: $error&quot;;
  }
</pre>
<p>A matching pair of try_*<b>_file()</b> wrappers are available to catch run-time errors in reading a file or parsing its contents:</p>

<pre>  ($template, $error) = try_compile_file( './report_tmpl.msn' );
  ($result, $error) = try_execute_file( './report_tmpl.msn', %args );
</pre>
<p>For more information, see Text::MicroMason::CatchErrors.</p> <h3>Safe Compartments</h3>
<p>If you wish to restrict the operations that a template can perform, use the <b>safe_compile()</b> and <b>safe_execute()</b> functions, or their try_*() wrappers.</p>
<p>For more information, see Text::MicroMason::Safe.</p> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
