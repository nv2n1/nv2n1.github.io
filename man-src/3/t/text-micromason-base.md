---
title: "Text::MicroMason::Base(3)"
name: "text-micromason-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-base/"
description: "Text::MicroMason::Base – Abstract Template Compiler"
---

<p>Text::MicroMason::Base – Abstract Template Compiler</p> <h2>SYNOPSIS</h2>
<p>Create a MicroMason object to interpret the templates:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason-&gt;new();</code></pre><p>Use the execute method to parse and evaluate a template:</p><pre><code>    print $mason-&gt;execute( text=&gt;$template, 'name'=&gt;'Dave' );</code></pre><p>Or compile it into a subroutine, and evaluate repeatedly:</p><pre><code>    $coderef = $mason-&gt;compile( text=&gt;$template );
    print $coderef-&gt;('name'=&gt;'Dave');
    print $coderef-&gt;('name'=&gt;'Bob');</code></pre><p>Templates stored in files can be run directly or included in others:</p><pre><code>    print $mason-&gt;execute( file=&gt;"./greeting.msn", 'name'=&gt;'Charles');</code></pre><h2>DESCRIPTION</h2>
<p>Text::MicroMason::Base is an abstract superclass that provides a parser and execution environment for an extensible templating system.</p> <h3>Public Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $mason = Text::MicroMason::Base-&gt;new( -Mixin1, -Mixin2, %attribs );
    </pre> <p>Creates a new Text::MicroMason object with mixins and attributes.</p> <p>Arguments beginning with a dash will be added as mixin classes. Other arguments are added to the hash of attributes.</p> </dd> 
<dt><b>compile()</b></dt> 
<dd> <pre>  $code_ref = $mason-&gt;compile( text =&gt; $template, %options );
  $code_ref = $mason-&gt;compile( file =&gt; $filename, %options );
    </pre> <p>Parses the provided template and converts it into a new Perl subroutine.</p> </dd> 
<dt><b>execute()</b></dt> 
<dd> <pre>  $result = $mason-&gt;execute( text =&gt; $template, @arguments );
  $result = $mason-&gt;execute( file =&gt; $filename, @arguments );
  $result = $mason-&gt;execute( code =&gt; $code_ref, @arguments );
  $result = $mason-&gt;execute( $type =&gt; $source, \%options, @arguments );
    </pre> <p>Returns the results produced by the template, given the provided arguments.</p> </dd>
</dl> <h3>Attributes</h3>
<p>Attributes can be set in a call to <b>new()</b> and locally overridden in a call to <b>compile()</b>.</p>
<dl> 
<dt>output_sub</dt> 
<dd>Optional reference to a subroutine to call with each piece of template output. If this is enabled, template subroutines will return an empty string.</dd>
</dl> <h3>Private Methods</h3>
<p>The following internal methods are used to implement the public interface described above, and may be overridden by subclasses and mixins.</p>
<dl> 
<dt><b>class()</b></dt> 
<dd> <pre>  $class = Text::MicroMason::Base-&gt;class( @Mixins );
    </pre> <p>Creates a subclass of this package that also inherits from the other classes named. Provided by Class::MixinFactory::HasAFactory.</p> </dd> 
<dt><b>create()</b></dt> 
<dd> <pre>  $mason = $class-&gt;create( %options );
  $clone = $mason-&gt;create( %options );
    </pre> <p>Creates a new instance with the provided key value pairs.</p> <p>To obtain the functionality of one of the supported mixin classes, use the class method to generate the mixed class before calling <b>create()</b>, as is done by <b>new()</b>.</p> </dd> 
<dt><b>defaults()</b></dt> 
<dd>This class method is called by <b>new()</b> to provide key-value pairs to be included in the new instance.</dd> 
<dt><b>prepare()</b></dt> 
<dd> <pre>  ($self, $src_type, $src_data) = $self-&gt;prepare($src_type, $src_data, %options)
    </pre> <p>Called by <b>compile()</b>, the prepare method allows for single-use attributes and provides a hook for mixin functionality.</p> <p>The prepare method provides a hook for mixins to normalize or resolve the template source type and value arguments in various ways before the template is read using one of the <b>read_type()</b> methods.</p> <p>It returns an object reference that may be a clone of the original mason object with various compile-time attributes applied. The cloning is a shallow copy performed by the <b>create()</b> method. This means that the $m object visible to a template may not be the same as the MicroMason object on which <b>compile()</b> was originally called.</p> <p>Please note that this clone-on-prepare behavior is subject to change in future releases.</p> </dd> 
<dt>interpret</dt> 
<dd> <pre>   $perl_code = $mason-&gt;interpret( $src_type, $src_data );
    </pre> <p>Called by <b>compile()</b>, the interpret method then calls the <b>read()</b>, <b>lex()</b>, and <b>assemble()</b> methods.</p> </dd> 
<dt>read</dt> 
<dd> <pre>  $template = $mason-&gt;read( $src_type, $src_data );
    </pre> <p>Called by <b>interpret()</b>. Calls one of the below read_* methods.</p> </dd> 
<dt>read_text</dt> 
<dd> <pre>  $template = $mason-&gt;read_text( $template );
    </pre> <p>Called by <b>read()</b> when the template source type is &quot;text&quot;, this method simply returns the value of the text string passed to it.</p> </dd> 
<dt>read_file</dt> 
<dd> <pre>  ( $contents, %path_info ) = $mason-&gt;read_file( $filename );
    </pre> <p>Called by <b>read()</b> when the template source type is &quot;file&quot;, this method reads and returns the contents of the named file.</p> </dd> 
<dt>read_handle</dt> 
<dd> <pre>  $template = $mason-&gt;read_handle( $filehandle );
    </pre> <p>Called by <b>read()</b> when the template source type is &quot;handle&quot;, this method reads and returns the contents of the filehandle passed to it.</p> </dd> 
<dt>lex</dt> 
<dd> <pre>  @token_pairs = $mason-&gt;lex( $template );
    </pre> <p>Called by <b>interpret()</b>. Parses the source text and returns a list of pairs of token types and values. Loops through repeated calls to <b>lex_token()</b>.</p> </dd> 
<dt>lex_token</dt> 
<dd> <pre>  ( $type, $value ) = $mason-&gt;lex_token();
    </pre> <p>Attempts to parse a token from the template text stored in the global $_ and returns a token type and value. Returns an empty list if unable to parse further due to an error.</p> <p>Abstract method; must be implemented by subclasses.</p> </dd> 
<dt>assemble</dt> 
<dd> <pre>  $perl_code = $mason-&gt;assemble( @tokens );
    </pre> <p>Called by <b>interpret()</b>. Assembles the parsed token series into the source code for the equivalent Perl subroutine.</p> </dd> 
<dt><b>assembler_rules()</b></dt> 
<dd>Returns a hash of text elements used for Perl subroutine assembly. Used by <b>assemble()</b>. <p>The assembly template defines the types of blocks supported and the order they appear in, as well as where other standard elements should go. Those other elements also appear in the assembler hash.</p> </dd> 
<dt>eval_sub</dt> 
<dd> <pre>  $code_ref = $mason-&gt;eval_sub( $perl_code );
    </pre> <p>Called by <b>compile()</b>. Compiles the Perl source code for a template using <b>eval()</b>, and returns a code reference.</p> </dd> 
<dt>croak_msg</dt> 
<dd>Called when a fatal exception has occurred.</dd> 
<dt>NEXT</dt> 
<dd>Enhanced superclass method dispatch for use inside mixin class methods. Allows mixin classes to redispatch to other classes in the inheritance tree without themselves inheriting from anything. Provided by Class::MixinFactory::NEXT.</dd>
</dl> <h3>Private Functions</h3>
<dl> 
<dt>_printable</dt> 
<dd> <pre>  $special_characters_escaped = _printable( $source_string );
    </pre> <p>Converts non-printable characters to readable form using the standard backslash notation, such as &quot;\n&quot; for newline.</p> </dd>
</dl> <h2>EXTENDING</h2>
<p>You can add functionality to this module by creating subclasses or mixin classes.</p>
<p>To create a subclass, just inherit from the base class or some dynamically-assembled class. To create your own mixin classes which can be combined with other mixin features, examine the operation of the <b>class()</b> and <b>NEXT()</b> methods.</p>
<p>Key areas for subclass writers are:</p>
<dl> 
<dt>prepare</dt> 
<dd>You can intercept and re-write template source arguments by overriding this method.</dd> 
<dt>read_*</dt> 
<dd>You can support a new template source type by creating a method with a corresponding name prefixed by &quot;read_&quot;. It is passed the template source value and should return the raw text to be lexed. <p>For example, if a subclass defined a method named read_from_db, callers could compile templates by calling &quot;-&gt;compile( from_db =&gt; 'welcome-page' )&quot;.</p> </dd> 
<dt>lex_token</dt> 
<dd>Replace this to parse a new template syntax. Is receives the text to be parsed in $_ and should match from the current position to return the next token type and its contents.</dd> 
<dt>assembler_rules</dt> 
<dd>The assembler data structure is used to construct the Perl subroutine for a parsed template.</dd> 
<dt>assemble_*</dt> 
<dd>You can support a new token type be creating a method with a corresponding name prefixed by &quot;assemble_&quot;. It is passed the token value or contents, and should return a new token pair that is supported by the assembler template. <p>For example, if a subclass defined a method named assemble_sqlquery, callers could compile templates that contained a &quot;&lt;%sqlquery&gt; ... &lt;/%sqlquery&gt;&quot; block. The assemble_sqlquery method could return a &quot;perl =&gt; $statements&quot; pair with Perl code that performed some appropriate action.</p> </dd> 
<dt>compile</dt> 
<dd>You can wrap or cache the results of this method, which is the primary public interface.</dd> 
<dt>execute</dt> 
<dd>You typically should not depend on overriding this method because callers can invoke the compiled subroutines directly without calling execute.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
