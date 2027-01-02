---
title: "HTML::Mason::Compiler(3)"
name: "html-mason-compiler"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-compiler/"
description: "HTML::Mason::Compiler – Compile Mason component source"
---

<p>HTML::Mason::Compiler – Compile Mason component source</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Funky::Compiler;
  use base qw(HTML::Mason::Compiler);</code></pre><h2>DESCRIPTION</h2>
<p>The compiler starts the compilation process by calling its lexer's &quot;lex&quot; method and passing itself as the &quot;compiler&quot; parameter. The lexer then calls various methods in the compiler as it parses the component source.</p> <h2>PARAMETERS TO THE <b>new()</b> CONSTRUCTOR</h2>
<dl> 
<dt>allow_globals</dt> 
<dd>List of variable names, complete with prefix (&quot;$@%&quot;), that you intend to use as globals in components. Normally global variables are forbidden by &quot;strict&quot;, but any variable mentioned in this list is granted a reprieve via a &quot;use vars&quot; statement. For example:  <pre>    allow_globals =&gt; [qw($DBH %session)]
    </pre> <p>In a mod_perl environment, $r (the request object) is automatically added to this list.</p> </dd> 
<dt>default_escape_flags</dt> 
<dd>Escape flags to apply to all &lt;% %&gt; expressions by default. The current valid flags are  <pre>    h - escape for HTML ('&lt;' =&gt; '&amp;lt;', etc.)
    u - escape for URL (':' =&gt; '%3A', etc.)
    </pre> <p>The developer can override default escape flags on a per-expression basis; see the escaping expressions section of the developer's manual.</p> <p>If you want to set <i>multiple</i> flags as the default, this should be given as a reference to an array of flags.</p> </dd> 
<dt>enable_autoflush</dt> 
<dd>True or false, default is true. Indicates whether components are compiled with support for autoflush. The component can be compiled to a more efficient form if it does not have to check for autoflush mode, so you should set this to 0 if you can.</dd> 
<dt>lexer</dt> 
<dd>The Lexer object to associate with this Compiler. By default a new object of class lexer_class will be created.</dd> 
<dt>lexer_class</dt> 
<dd>The class to use when creating a lexer. Defaults to HTML::Mason::Lexer.</dd> 
<dt>preprocess</dt> 
<dd>Sub reference that is called to preprocess each component before the compiler does it's magic. The sub is called with a single parameter, a scalar reference to the script. The sub is expected to process the script in-place. This is one way to extend the HTML::Mason syntax with new tags, etc., although a much more flexible way is to subclass the Lexer or Compiler class. See also postprocess_text and postprocess_perl.</dd> 
<dt>postprocess_text</dt> 
<dd>Sub reference that is called to postprocess the text portion of a compiled component, just before it is assembled into its final subroutine form. The sub is called with a single parameter, a scalar reference to the text portion of the component. The sub is expected to process the string in-place. See also preprocess and postprocess_perl.</dd> 
<dt>postprocess_perl</dt> 
<dd>Sub reference that is called to postprocess the Perl portion of a compiled component, just before it is assembled into its final subroutine form. The sub is called with a single parameter, a scalar reference to the Perl portion of the component. The sub is expected to process the string in-place. See also preprocess and postprocess_text.</dd> 
<dt>use_source_line_numbers</dt> 
<dd>True or false, default is true. Indicates whether component line numbers that appear in error messages, stack traces, etc. are in terms of the source file instead of the object file. Mason does this by inserting '#line' directives into compiled components. While source line numbers are more immediately helpful, object file line numbers may be more appropriate for in-depth debugging sessions.</dd>
</dl> <h2>ACCESSOR METHODS</h2>
<p>All of the above properties have read-only accessor methods of the same name.</p>
<p>You cannot change any property of a compiler after it has been created - among other things, this would potentially invalidate any existing cached component objects or object files. Your best bet is to create different compiler objects and load them into different interpreters.</p> <h2>METHODS</h2>
<p>There are several methods besides the compilation callbacks below that a Compiler subclass needs to implement.</p>
<dl> 
<dt>compile(...)</dt> 
<dd>This method has several parameters:</dd>
</dl> <ul> <li>comp_source (required) <p>Either a scalar or reference to a scalar containing the component source.</p> </li> <li>name (required) <p>The name of the component. This should be the filename of the component if it is file-based, or some other clear identifier of the component source.</p> </li> <li>comp_path (required) <p>This should be the component's path.</p> </li> <li>fh (optional) <p>If this is given then the output of the compiler will be sent directly to this handle, rather than being buffered in memory. This is an optimization to avoid memory usage.</p> </li>
</ul> 
<dl> 
<dt>object_id</dt> 
<dd>This method should return a unique id for the given compiler object. This is used by the interpreter when determining the object directory, for example.</dd>
</dl> <h3>Compilation Callbacks</h3>
<p>These are methods called by the Lexer while processing a component source. You may wish to override some of these methods if you're implementing your own custom Compiler class.</p>
<dl> 
<dt><b>start_component()</b></dt> 
<dd>This method is called by the Lexer when it starts processing a component.</dd> 
<dt><b>end_component()</b></dt> 
<dd>This method is called by the Lexer when it finishes processing a component.</dd> 
<dt>start_block(block_type =&gt; &lt;string&gt;)</dt> 
<dd>This method is called by the Lexer when it encounters an opening Mason block tag like &quot;&lt;%perl&gt;&quot; or &quot;&lt;%args&gt;&quot;. Its main purpose is to keep track of the nesting of different kinds of blocks within each other. The type of block (&quot;init&quot;, &quot;once&quot;, etc.) is passed via the &quot;block_type&quot; parameter.</dd> 
<dt>end_block(block_type =&gt; &lt;string&gt;)</dt> 
<dd>This method is called by the Lexer when it encounters a closing Mason block tag like &quot;&lt;/%perl&gt;&quot; or &quot;&lt;/%args&gt;&quot;. Like start_block(), its main purpose is to help maintain syntactic integrity.</dd> 
<dt>*_block(block =&gt; &lt;string&gt;, [ block_type =&gt; &lt;string&gt; ])</dt> 
<dd>Several compiler methods like doc_block(), text_block(), and raw_block() are called by the Lexer after start_block() when it encounters blocks of certain types. These methods actually do the work of putting the body of a block into the compiled data structure. <p>The methods that follow this pattern are init_block(), perl_block(), doc_block(), text_block(), and raw_block(). The last method is called for all &quot;&lt;%once&gt;&quot;, &quot;&lt;%cleanup&gt;&quot;, &quot;&lt;%filter&gt;&quot;, &quot;&lt;%init&gt;&quot;, &quot;&lt;%perl&gt;&quot;, and &quot;&lt;%shared&gt;&quot; blocks.</p> </dd> 
<dt>text(text =&gt; &lt;string&gt;)</dt> 
<dd>Inserts the text contained in a &quot;text&quot; parameter into the component for verbatim output. <p>This is called when the lexer finds plain text in a component.</p> </dd> 
<dt>variable_declaration( type =&gt; &lt;string&gt;, name =&gt; &lt;string&gt;, default =&gt; &lt;string&gt; )</dt> 
<dd>Inserts a variable declaration from the &quot;&lt;%args&gt;&quot; section into the component. <p>The type will be either &quot;$&quot;, &quot;@&quot;, or &quot;%&quot;, indicating a scalar, array, or hash. The name is the variable name without the leading sigil. The default is everything found after the first &quot;=&gt;&quot; on an &quot;&lt;%args&gt;&quot; block line, and may include a comment.</p> </dd> 
<dt>key_value_pair(block_type =&gt; &lt;string&gt;, key =&gt; &lt;string&gt;, value =&gt; &lt;string&gt;)</dt> 
<dd>Inserts a key-value pair from a &quot;&lt;%flags&gt;&quot; or &quot;&lt;%attr&gt;&quot; section into the component. <p>The &quot;block_type&quot; parameter will be either &quot;flags&quot; or &quot;attr&quot;.</p> </dd> 
<dt>start_named_block(block_type =&gt; &lt;string&gt;, name =&gt; &lt;name&gt;)</dt> 
<dd>Analogous to item_start_block, but starts a &quot;named&quot; block (&quot;&lt;%method&gt;&quot; or &quot;&lt;%def&gt;&quot;).</dd> 
<dt><b>end_named_block()</b></dt> 
<dd>Called by the Lexer to end a &quot;named&quot; block.</dd> 
<dt>substitution(substitution =&gt; &lt;string&gt;, escape =&gt; &lt;string&gt;)</dt> 
<dd>Called by the Lexer when it encounters a substitution tag (&quot;&lt;% ... %&gt;&quot;). <p>The value of the &quot;escape&quot; parameter will be everything found after the pipe (|) in the substitution tag, and may be more than one character such as &quot;nh&quot;.</p> </dd> 
<dt>component_call(call =&gt; &lt;string&gt;)</dt> 
<dd>Called by the Lexer when it encounters a component call tag without embedded content (&quot;&lt;&amp; ... &amp;&gt;&quot;). <p>The &quot;call&quot; parameter contains the entire contents of the tag.</p> </dd> 
<dt>component_content_call(call =&gt; &lt;string&gt;)</dt> 
<dd>Called by the Lexer when it encounters a component call tag with embedded content (&quot;&lt;&amp;| ... &amp;&gt;&quot;).</dd> 
<dt><b>component_content_call_end()</b></dt> 
<dd>Called by the Lexer when it encounters an ending tag for a component call with content (&quot;&lt;/&amp;&gt;&quot;). Note that there is no corresponding component_call_end() method for component calls without content, because these calls don't have ending tags.</dd> 
<dt>perl_line(line =&gt; &lt;string&gt;)</dt> 
<dd>Called by the Lexer when it encounters a &quot;%&quot;-line.</dd>
</dl> <h2>SUBCLASSING</h2>
<p>We recommend that any parameters you add to Compiler be read-only, because the compiler object_id is only computed once on creation and would not reflect any changes to Lexer parameters.</p>
