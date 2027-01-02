---
title: "String::Tagged::Formatting(3)"
name: "string-tagged-formatting"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-tagged-formatting/"
description: "\"String::Tagged::Formatting\" – an API specification for simple formatted strings"
---

<p>&quot;String::Tagged::Formatting&quot; – an API specification for simple formatted strings</p> <h2>DESCRIPTION</h2>
<p>A primary use case of String::Tagged is to allow storage of a text string with associated formatting data. As there are a growing number of subclasses on CPAN that attempt to do this, a common specification is emerging to allow interoperability between them. This will allow interchange between formats from different sources, display or rendering, and so on.</p>
<p>Primarily this specification consists of the names and meanings of a set of tags that a conforming string should supply, though it also suggests a pair of methods useful for converting between different types of object and the standard formatting. Specific implementations may not be able to represent all of the tags of course; this specification only gives the suggested way to represent those formatting styles that the implementation actually understands.</p> <h2>TAGS</h2> <h3>bold, under, italic, strike, blink, monospace</h3>
<p>Tags with boolean values indicating bold, underline, italic, strikethrough, blinking and monospaced font.</p> <h3>reverse</h3>
<p>Tag with boolean value indicating reverse video; i.e. the effect of swapping foreground and background colours. This effect is common on terminal-based string systems, but is unlikely to be found elsewhere.</p> <h3>sizepos</h3>
<p>Tag with a string value inidicating sub- or super-script effects. The value &quot;sub&quot; indicates subscript, and &quot;super&quot; indicates superscript.</p>
<p>One single tag is used for both rather than using two separate booleans in order to avoid confusion over what would happen if both are set at once.</p> <h3>fg, bg</h3>
<p>Tags with Convert::Color instances giving foreground and background colours. The use of a &quot;Convert::Color&quot; instance allows specific implementations to be able to represent their own colour space, while still supporting an easy conversion to the colour spaces used by others.</p> <h2>METHODS</h2>
<p>The following methods should be provided on conforming implementations, to indicate their support of this specification and to allow easy conversion from and to it.</p> <h3>as_formatting</h3>
<pre>  $fmt = $st-&gt;as_formatting
</pre>
<p>Called on an existing instance of the class, returns a &quot;String::Tagged&quot; instance (or some subclass thereof) containing only the tags and values defined by this specification. This method may simply return the original instance if the tags natively used by it already fit this specification, or it may return a newly-constructed instance by converting its own tag formats.</p>
<p>Use of the &quot;clone&quot; method with &quot;only_tags&quot; and possibly a &quot;convert_tags&quot; map should be able to implement this in most cases.</p> <h3>new_from_formatting</h3>
<pre>  $st = String::Tagged::Subclass-&gt;new_from_formatting( $fmt )
</pre>
<p>Called as a class method on the target class type, returns a new instance of that class constructed to represent the formatting contained in the $fmt instance, which should contain only the tags given in this specification. If the class natively uses tags as per this specification, this can be a trivial clone, otherwise some conversion will need to be performed.</p>
<p>Use of the &quot;clone&quot; method with &quot;only_tags&quot; and possibly a &quot;convert_tags&quot; map should be able to implement this in most cases.</p> <h2>KNOWN IMPLEMENTATIONS</h2>
<ul> <li>Net::Async::Matrix::Utils - Contains a pair of functions to convert a formatted <i>Matrix</i> message body to and from this format.</li> <li>String::Tagged::HTML - build HTML fragments by converting from this format</li> <li>String::Tagged::IRC - parse or build IRC formatted messages and convert bidirectionally to this format.</li> <li>String::Tagged::Markdown - parse and emit text with Markdown inline formatting and convert bidirectionally to this format.</li> <li>String::Tagged::Terminal - build terminal control sequences for message formatting and convert bidirectionally to this format.</li> <li>Tickit::Widget::Scroller::Item::RichText - has a constructor method that takes an instance of a tagged string in this format.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
