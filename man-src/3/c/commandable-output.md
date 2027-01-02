---
title: "Commandable::Output(3)"
name: "commandable-output"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable-output/"
description: "\"Commandable::Output\" – abstractions for printing output from commands"
---

<p>&quot;Commandable::Output&quot; – abstractions for printing output from commands</p> <h2>DESCRIPTION</h2>
<p>This package contains default implementations of methods for providing printed output from commands implemented using Commandable. These methods are provided for the convenience of user code, and are also used by built-in commands provided by the &quot;Commandable&quot; system itself.</p>
<p>Implementations are permitted (encouraged, even) to replace any of these methods in order to customise their behaviour.</p> <h3>WITH &quot;String::Tagged&quot;</h3>
<p>If String::Tagged and Convert::Color are available, this module applies formatting to strings by using the String::Tagged::Formatting conventions. The &quot;format_heading&quot; and &quot;format_note&quot; methods will return results as instances of &quot;String::Tagged&quot;, suitable to pass into the main &quot;printf&quot; method.</p> <h2>METHODS</h2> <h3>printf</h3>
<pre>   Commandable::Output-&gt;printf( $format, @args );
</pre>
<p>The main output method, used to send messages for display to the user. The arguments are formatted into a single string by Perl's &quot;printf&quot; function. This method does not append a linefeed. To output a complete line of text, remember to include the &quot;\n&quot; at the end of the format string.</p>
<p>The default implementation writes output on the terminal via STDOUT.</p>
<p>In cases where the output should be sent to some other place (perhaps a GUI display widget of some kind), the application should replace this method with something that writes the display to somewhere more appropriate. Don't forget to use &quot;sprintf&quot; to format the arguments into a string.</p>

<pre>   no warnings 'redefine';
   sub Commandable::Output::printf
   {
      shift; # the package name
      my ( $format, @args ) = @_;
      my $str = sprintf $format, @args;
      $gui_display_widget-&gt;append_text( $str );
   }
</pre>
<p>If String::Tagged::Terminal is available, the output will be printed using this module, by first converting the format string and arguments using &quot;from_sprintf&quot; in String::Tagged and then constructing a terminal string using &quot;new_from_formatting&quot; in String::Tagged::Terminal. This means the default implementation will be able to output formatted strings using the String::Tagged::Formatting conventions.</p> <h3>print_heading</h3>
<pre>   Commandable::Output-&gt;print_heading( $text, $level );
</pre>
<p>Used to send output that should be considered like a section heading. <i>$level</i><i></i> may be an integer used to express sub-levels; increasing values from 1 upwards indicate increasing sub-levels.</p>
<p>The default implementation formats the text string using &quot;format_heading&quot; then prints it using &quot;printf&quot; with a trailing linefeed.</p> <h3>format_heading</h3>
<pre>   $str = Commandable::Output-&gt;format_heading( $text, $level );
</pre>
<p>Returns a value for printing, to represent a section heading for the given text and level.</p>
<p>The default implementation applies the following formatting if &quot;String::Tagged&quot; is available:</p>
<dl> 
<dt>Level 1</dt> 
<dd>Underlined</dd> 
<dt>Level 2</dt> 
<dd>Underlined, cyan colour</dd> 
<dt>Level 3</dt> 
<dd>Bold</dd>
</dl> <h3>format_note</h3>
<pre>   $str = Commandable::Output-&gt;format_note( $text, $level );
</pre>
<p>Returns a value for printing, to somehow highlight the given text (which should be a short word or string) at the given level.</p>
<p>The default implementation applies the following formatting if &quot;String::Tagged&quot; is available:</p>
<dl> 
<dt>Level 0</dt> 
<dd>Bold, yellow colour</dd> 
<dt>Level 1</dt> 
<dd>Bold, cyan colour</dd> 
<dt>Level 2</dt> 
<dd>Bold, magenta colour</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
