---
title: "Text::MicroMason::PostProcess(3)"
name: "text-micromason-postprocess"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-postprocess/"
description: "Text::MicroMason::PostProcess – Apply Filters to All Template Output"
---

<p>Text::MicroMason::PostProcess – Apply Filters to All Template Output</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason-&gt;new( -PostProcess );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>You can define output filters at creation or subsequently:</p><pre><code>    $mason = Text::MicroMason-&gt;new( -PostProcess, post_process =&gt; $func );
    $mason-&gt;post_processors( $func );
    $mason-&gt;compile( text =&gt; $template, post_process =&gt; $func );
    $mason-&gt;execute( text =&gt; $template, { post_process =&gt; $func }, @args );</code></pre><h2>DESCRIPTION</h2>
<p>This mixin class adds filtering of all template output to any MicroMason class.</p>
<p>Filter functions can accept the string to be output and return a filtered version:</p>

<pre>  $mason-&gt;post_process( sub {
    my $foo = shift;
    $foo =~ s/a-Z/A-Z/;
    return $foo;
  } );
</pre>
<p>If a filter function has an empty prototype, it's assumed to work on $_:</p>

<pre>  $mason-&gt;post_process( sub () {
    s/a-Z/A-Z/
  } );
</pre> <h3>Public Methods</h3>
<dl> 
<dt><b>post_processors()</b></dt> 
<dd>Gets and sets the functions to be used for output filtering. <p>Called with no arguments, returns the list of filter functions:</p>  <pre>  my @functions = $mason-&gt;post_processors();
    </pre> <p>Called with one array-ref argument, sets the list of filter functions:</p>  <pre>  $mason-&gt;post_processors( \@functions );
    </pre> <p>Called with one or more function-ref arguments, appends to the list:</p>  <pre>  $mason-&gt;post_processors( $filter1, $filter2 );
    </pre> </dd>
</dl> <h3>Supported Attributes</h3>
<dl> 
<dt>post_process</dt> 
<dd>Stores a reference to a function or an array of functions to be used:  <pre>  $mason-&gt;{post_process} = $function;
  $mason-&gt;{post_process} = [ $function1, $function2 ];
    </pre> <p>You can set this attribute when you create your mason object, or in calls to the compile and execute methods.</p> </dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>post_process()</b></dt> 
<dd> <pre>  $mason-&gt;post_process( $output ) : $filtered_output
    </pre> <p>Applies the post-processing filter.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
