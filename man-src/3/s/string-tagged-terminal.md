---
title: "String::Tagged::Terminal(3)"
name: "string-tagged-terminal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-tagged-terminal/"
description: "\"String::Tagged::Terminal\" – format terminal output using \"String::Tagged\""
---

<p>&quot;String::Tagged::Terminal&quot; – format terminal output using &quot;String::Tagged&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use String::Tagged::Terminal;
   my $st = String::Tagged::Terminal-&gt;new
      -&gt;append( "Hello my name is " )
      -&gt;append_tagged( $name, bold =&gt; 1, fgindex =&gt; 4 );
   $st-&gt;say_to_terminal;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of String::Tagged provides a method, &quot;build_terminal&quot;, for outputting the formatting tags embedded in the string as terminal escape sequences, to render the the output in the appropriate style.</p> <h2>TAGS</h2>
<p>The following tag names are recognised:</p> <h3>bold, under, italic, strike, blink, reverse</h3>
<p>These tags take a boolean value. If the value is true then the corresponding terminal rendering attribute is enabled.</p> <h3>altfont</h3>
<p>This tag takes an integer value. If defined it uses the &quot;alternate font selection&quot; sequence.</p> <h3>fgindex, bgindex</h3>
<p>These tags take an integer value in the range 0 to 255. These select the foreground or background colour by using VGA, high-brightness extended 16 colour, or xterm 256 palette mode attributes, depending on the value.</p>
<p>The ECMA-48-corrected string encoding form of &quot;CSI 38:5:nnn m&quot; is used to set the 256 palette values.</p>
<p>Values will be rounded down to the nearest integer by calling int(). This convenience allows things like the &quot;rand&quot; function for generating random colours:</p>

<pre>   $st-&gt;append_tagged( &quot;text&quot;, fgindex =&gt; 1 + rand 6 );
</pre> <h3>sizepos</h3>
<p><i>Since version 0.06.</i></p>
<p>(experimental)</p>
<p>This tag takes a value indicating an adjustment to the vertical positioning, and possibly also size, in order to create subscript or superscript effects.</p>
<p>Recognised values are &quot;sub&quot; for subscript, and &quot;super&quot; for superscript. These are implemented using the <i>mintty</i>-style &quot;CSI 73/74/75 m&quot; codes.</p> <h3>link</h3>
<p><i>Since version 0.08.</i></p>
<p>(experimental)</p>
<p>This tag takes a HASH reference, whose &quot;uri&quot; key is emitted using the &quot;OSC 8&quot; hyperlink sequence.</p> <h2>CONSTRUCTORS</h2> <h3>new_from_formatting</h3>
<pre>   $st = String::Tagged::Terminal-&gt;new_from_formatting( $fmt )
</pre>
<p>Returns a new instance by converting String::Tagged::Formatting standard tags.</p>
<p>Foreground and background colours are converted to their nearest index in the xterm 256 colour palette. The &quot;monospace&quot; Formatting attribute is rendered by selecting the first alternate font using &quot;altfont&quot;.</p> <h3>parse_terminal</h3>
<pre>   $st = String::Tagged::Terminal-&gt;parse_terminal( $str );
</pre>
<p><i>Since version 0.07.</i></p>
<p>Returns a new instance by parsing a string containing SGR terminal escape sequences mixed with plain string content.</p>
<p>The parser will only accept 7- or 8-bit encodings of the SGR escape sequence (&quot;\e[ ... m&quot; or &quot;\x9b ... m&quot;). If any other escape sequences are present, an exception is thrown.</p>
<p>Conversely, unrecognised formatting codes in SGR sequences are simply ignored without warning.</p> <h2>METHODS</h2>
<p>The following methods are provided in addition to those provided by String::Tagged.</p> <h3>build_terminal</h3>
<pre>   $str = $st-&gt;build_terminal( %opts );
</pre>
<p>Returns a string containing terminal escape sequences mixed with string content to render the string to a terminal.</p>
<p>As this string will contain literal terminal control escape sequences, care should be taken when passing it around, printing it for debugging purposes, or similar.</p>
<p>Takes the following additional named options:</p>
<dl> 
<dt>no_color</dt> 
<dd>If true, the &quot;fgindex&quot; and &quot;bgindex&quot; attributes will be ignored. This has the result of performing some formatting using the other attributes, but not setting colours.</dd>
</dl> <h3>as_formatting</h3>
<pre>   $fmt = $st-&gt;as_formatting;
</pre>
<p>Returns a new &quot;String::Tagged&quot; instance tagged with String::Tagged::Formatting standard tags.</p> <h3>print_to_terminal</h3>
<pre>   $str-&gt;print_to_terminal( $fh );
</pre>
<p><i>Since version 0.03.</i></p>
<p>Prints the string to the terminal by building a terminal escape string then printing it to the given IO handle (or &quot;STDOUT&quot; if not supplied).</p>
<p>This method will pass the value of the &quot;NO_COLOR&quot; environment variable to the underlying &quot;build_terminal&quot; method call, meaning if that has a true value then colouring tags will be ignored, yielding a monochrome output. This follows the suggestion of &lt;http://no-color.org/&gt;.</p> <h3>say_to_terminal</h3>
<pre>   $str-&gt;say_to_terminal( $fh );
</pre>
<p><i>Since version 0.03.</i></p>
<p>Prints the string to the terminal as per &quot;print_to_terminal&quot;, followed by a linefeed.</p> <h2>COMPATIBILITY NOTES</h2>
<p>On Windows, the following notes apply:</p>
<ul> <li>On all versions of Windows, the attributes &quot;bold&quot;, &quot;fgindex&quot; and &quot;bgindex&quot; are supported. The &quot;bold&quot; attribute is implemented by using high-intensity colours, so will be indistinguishable from using high-intensity colour indexes without bold. The full 256-color palette is not supported by Windows, so it is down-converted to the 16 colours that are.</li> <li>Starting with Windows 10, also &quot;under&quot; and &quot;reverse&quot; are supported.</li> <li>The attributes &quot;italic&quot;, &quot;strike&quot;, &quot;altfont&quot;, &quot;blink&quot; are not supported on any Windows version.</li> <li>On Windows, only a single output console is supported.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
