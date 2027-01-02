---
title: "HTML::Stream(3)"
name: "html-stream"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-stream/"
description: "HTML::Stream – HTML output stream class, and some markup utilities"
---

<p>HTML::Stream – HTML output stream class, and some markup utilities</p> <h2>SYNOPSIS</h2>
<p>Here's small sample of some of the non-OO ways you can use this module:</p><pre><code>      use HTML::Stream qw(:funcs);
      
      print html_tag('A', HREF=&gt;$link);     
      print html_escape("&lt;&lt;Hello &amp; welcome!&gt;&gt;");</code></pre><p>And some of the OO ways as well:</p><pre><code>      use HTML::Stream;
      $HTML = new HTML::Stream \*STDOUT;
      
      # The vanilla interface...
      $HTML-&gt;tag('A', HREF=&gt;"$href");
      $HTML-&gt;tag('IMG', SRC=&gt;"logo.gif", ALT=&gt;"LOGO");
      $HTML-&gt;text($copyright);
      $HTML-&gt;tag('_A');
      
      # The chocolate interface...
      $HTML -&gt; A(HREF=&gt;"$href");
      $HTML -&gt; IMG(SRC=&gt;"logo.gif", ALT=&gt;"LOGO");
      $HTML -&gt; t($caption);
      $HTML -&gt; _A;
       
      # The chocolate interface, with whipped cream...
      $HTML -&gt; A(HREF=&gt;"$href")
            -&gt; IMG(SRC=&gt;"logo.gif", ALT=&gt;"LOGO")
            -&gt; t($caption)
            -&gt; _A;
      # The strawberry interface...
      output $HTML [A, HREF=&gt;"$href"], 
                   [IMG, SRC=&gt;"logo.gif", ALT=&gt;"LOGO"],
                   $caption,
                   [_A];</code></pre><h2>DESCRIPTION</h2>
<p>The <b>HTML::Stream</b> module provides you with an object-oriented (and subclassable) way of outputting HTML. Basically, you open up an &quot;HTML stream&quot; on an existing filehandle, and then do all of your output to the HTML stream. You can intermix HTML-stream-output and ordinary-print-output, if you like.</p>
<p>There's even a small built-in subclass, <b>HTML::Stream::Latin1</b>, which can handle Latin-1 input right out of the box. But all in good time...</p> <h2>INTRODUCTION (the Neapolitan dessert special)</h2> <h3>Function interface</h3>
<p>Let's start out with the simple stuff. This module provides a collection of non-OO utility functions for escaping HTML text and producing HTML tags, like this:</p>

<pre>    use HTML::Stream qw(:funcs);        # imports functions from @EXPORT_OK
    
    print html_tag(A, HREF=&gt;$url);
    print '&amp;copy; 1996 by', html_escape($myname), '!';
    print html_tag('/A');
</pre>
<p>By the way: that last line could be rewritten as:</p>

<pre>    print html_tag(_A);
</pre>
<p>And if you need to get a parameter in your tag that doesn't have an associated value, supply the <i>undefined</i> value (<i>not</i> the empty string!):</p>

<pre>    print html_tag(TD, NOWRAP=&gt;undef, ALIGN=&gt;'LEFT');
    
         &lt;TD NOWRAP ALIGN=LEFT&gt;
    
    print html_tag(IMG, SRC=&gt;'logo.gif', ALT=&gt;'');
    
         &lt;IMG SRC=&quot;logo.gif&quot; ALT=&quot;&quot;&gt;
</pre>
<p>There are also some routines for reversing the process, like:</p>

<pre>    $text = &quot;This &lt;i&gt;isn't&lt;/i&gt; &amp;quot;fun&amp;quot;...&quot;;    
    print html_unmarkup($text);
       
         This isn't &amp;quot;fun&amp;quot;...
      
    print html_unescape($text);
       
         This isn't &quot;fun&quot;...
</pre>
<p><i>Yeah, yeah, yeah</i>, I hear you cry. <i>We've seen this stuff before.</i> But wait! There's more...</p> <h3>OO interface, vanilla</h3>
<p>Using the function interface can be tedious... so we also provide an <b>&quot;HTML output stream&quot;</b> class. Messages to an instance of that class generally tell that stream to output some HTML. Here's the above example, rewritten using HTML streams:</p>

<pre>    use HTML::Stream;
    $HTML = new HTML::Stream \*STDOUT;
    
    $HTML-&gt;tag(A, HREF=&gt;$url);
    $HTML-&gt;ent('copy');
    $HTML-&gt;text(&quot; 1996 by $myname!&quot;);
    $HTML-&gt;tag(_A);
</pre>
<p>As you've probably guessed:</p>

<pre>    text()   Outputs some text, which will be HTML-escaped.
    
    tag()    Outputs an ordinary tag, like &lt;A&gt;, possibly with parameters.
             The parameters will all be HTML-escaped automatically.
     
    ent()    Outputs an HTML entity, like the &amp;copy; or &amp;lt; .
             You mostly don't need to use it; you can often just put the 
             Latin-1 representation of the character in the text().
</pre>
<p>You might prefer to use &quot;t()&quot; and &quot;e()&quot; instead of &quot;text()&quot; and &quot;ent()&quot;: they're absolutely identical, and easier to type:</p>

<pre>    $HTML -&gt; tag(A, HREF=&gt;$url);
    $HTML -&gt; e('copy');
    $HTML -&gt; t(&quot; 1996 by $myname!&quot;);
    $HTML -&gt; tag(_A);
</pre>
<p>Now, it wouldn't be nice to give you those &quot;text()&quot; and &quot;ent()&quot; shortcuts without giving you one for &quot;tag()&quot;, would it? Of course not...</p> <h3>OO interface, chocolate</h3>
<p>The known HTML tags are even given their own <b>tag-methods,</b> compiled on demand. The above code could be written even more compactly as:</p>

<pre>    $HTML -&gt; A(HREF=&gt;$url);
    $HTML -&gt; e('copy');
    $HTML -&gt; t(&quot; 1996 by $myname!&quot;);
    $HTML -&gt; _A;
</pre>
<p>As you've probably guessed:</p>

<pre>    A(HREF=&gt;$url)   ==   tag(A, HREF=&gt;$url)   ==   &lt;A HREF=&quot;/the/url&quot;&gt;
    _A              ==   tag(_A)              ==   &lt;/A&gt;
</pre>
<p>All of the autoloaded &quot;tag-methods&quot; use the tagname in <i>all-uppercase</i>. A &quot;_&quot; prefix on any tag-method means that an end-tag is desired. The &quot;_&quot; was chosen for several reasons: (1) it's short and easy to type, (2) it doesn't produce much visual clutter to look at, (3) &quot;_TAG&quot; looks a little like &quot;/TAG&quot; because of the straight line.</p>
<dl> 
<dt>•</dt> 
<dd><i>I know, I know... it looks like a private method.</i> <i>You get used to it. Really.</i></dd>
</dl>
<p>I should stress that this module will only auto-create tag methods for <b>known</b> HTML tags. So you're protected from typos like this (which will cause a fatal exception at run-time):</p>

<pre>    $HTML -&gt; IMGG(SRC=&gt;$src);
</pre>
<p>(You're not yet protected from illegal tag parameters, but it's a start, ain't it?)</p>
<p>If you need to make a tag known (sorry, but this is currently a <i>global</i> operation, and not stream-specific), do this:</p>

<pre>    accept_tag HTML::Stream 'MARQUEE';       # for you MSIE fans...
</pre>
<p><b>Note: there is no corresponding &quot;reject_tag&quot;.</b> I thought and thought about it, and could not convince myself that such a method would do anything more useful than cause other people's modules to suddenly stop working because some bozo function decided to reject the &quot;FONT&quot; tag.</p> <h3>OO interface, with whipped cream</h3>
<p>In the grand tradition of C++, output method chaining is supported in both the Vanilla Interface and the Chocolate Interface. So you can (and probably should) write the above code as:</p>

<pre>    $HTML -&gt; A(HREF=&gt;$url) 
          -&gt; e('copy') -&gt; t(&quot; 1996 by $myname!&quot;) 
          -&gt; _A;
</pre>
<p><i>But wait! Neapolitan ice cream has one more flavor...</i></p> <h3>OO interface, strawberry</h3>
<p>I was jealous of the compact syntax of HTML::AsSubs, but I didn't want to worry about clogging the namespace with a lot of functions like p(), a(), etc. (especially when markup-functions like <b>tr()</b> conflict with existing Perl functions). So I came up with this:</p>

<pre>    output $HTML [A, HREF=&gt;$url], &quot;Here's my $caption&quot;, [_A];
</pre>
<p>Conceptually, arrayrefs are sent to &quot;html_tag()&quot;, and strings to &quot;html_escape()&quot;.</p> <h2>ADVANCED TOPICS</h2> <h3>Auto-formatting and inserting newlines</h3>
<p><i>Auto-formatting</i> is the name I give to the Chocolate Interface feature whereby newlines (and maybe, in the future, other things) are inserted before or after the tags you output in order to make your HTML more readable. So, by default, this:</p>

<pre>    $HTML -&gt; HTML 
          -&gt; HEAD  
          -&gt; TITLE -&gt; t(&quot;Hello!&quot;) -&gt; _TITLE 
          -&gt; _HEAD
          -&gt; BODY(BGCOLOR=&gt;'#808080');
</pre>
<p>Actually produces this:</p>

<pre>    &lt;HTML&gt;&lt;HTML&gt;
    &lt;HEAD&gt;
    &lt;TITLE&gt;Hello!&lt;/TITLE&gt;
    &lt;/HEAD&gt;
    &lt;BODY BGCOLOR=&quot;#808080&quot;&gt;
</pre>
<p><b>To turn off autoformatting altogether</b> on a given HTML::Stream object, use the &quot;auto_format()&quot; method:</p>

<pre>    $HTML-&gt;auto_format(0);        # stop autoformatting!
</pre>
<p><b>To change whether a newline is automatically output</b> before/after the begin/end form of a tag at a <b>global</b> level, use &quot;set_tag()&quot;:</p>

<pre>    HTML::Stream-&gt;set_tag('B', Newlines=&gt;15);   # 15 means &quot;\n&lt;B&gt;\n \n&lt;/B&gt;\n&quot;
    HTML::Stream-&gt;set_tag('I', Newlines=&gt;7);    # 7 means  &quot;\n&lt;I&gt;\n \n&lt;/I&gt;  &quot;
</pre>
<p><b>To change whether a newline is automatically output</b> before/after the begin/end form of a tag <b>for a given stream</b> level, give the stream its own private &quot;tag info&quot; table, and then use &quot;set_tag()&quot;:</p>

<pre>    $HTML-&gt;private_tags;
    $HTML-&gt;set_tag('B', Newlines=&gt;0);     # won't affect anyone else!
</pre>
<p><b>To output newlines explicitly</b>, just use the special &quot;nl&quot; method in the Chocolate Interface:</p>

<pre>    $HTML-&gt;nl;     # one newline
    $HTML-&gt;nl(6);  # six newlines
</pre>
<p>I am sometimes asked, &quot;why don't you put more newlines in automatically?&quot; Well, mostly because...</p>
<ul> <li>Sometimes you'll be outputting stuff inside a &quot;PRE&quot; environment.</li> <li>Sometimes you really do want to jam things (like images, or table cell delimiters and the things they contain) right up against each other.</li>
</ul>
<p>So I've stuck to outputting newlines in places where it's most likely to be harmless.</p> <h3>Entities</h3>
<p>As shown above, You can use the &quot;ent()&quot; (or &quot;e()&quot;) method to output an entity:</p>

<pre>    $HTML-&gt;t('Copyright ')-&gt;e('copy')-&gt;t(' 1996 by Me!');
</pre>
<p>But this can be a pain, particularly for generating output with non-ASCII characters:</p>

<pre>    $HTML -&gt; t('Copyright ') 
          -&gt; e('copy') 
          -&gt; t(' 1996 by Fran') -&gt; e('ccedil') -&gt; t('ois, Inc.!');
</pre>
<p>Granted, Europeans can always type the 8-bit characters directly in their Perl code, and just have this:</p>

<pre>    $HTML -&gt; t(&quot;Copyright \251 1996 by Fran\347ois, Inc.!');
</pre>
<p>But folks without 8-bit text editors can find this kind of output cumbersome to generate. Sooooooooo...</p> <h3>Auto-escaping: changing the way text is escaped</h3>
<p><i>Auto-escaping</i> is the name I give to the act of taking an &quot;unsafe&quot; string (one with &quot;&gt;&quot;, &quot;&amp;&quot;, etc.), and magically outputting &quot;safe&quot; HTML.</p>
<p>The default &quot;auto-escape&quot; behavior of an HTML stream can be a drag if you've got a lot character entities that you want to output, or if you're using the Latin-1 character set, or some other input encoding. Fortunately, you can use the &quot;auto_escape()&quot; method to change the way a particular HTML::Stream works at any time.</p>
<p>First, here's a couple of special invocations:</p>

<pre>    $HTML-&gt;auto_escape('ALL');      # Default; escapes [&lt;&gt;&quot;&amp;] and 8-bit chars.
    $HTML-&gt;auto_escape('LATIN_1');  # Like ALL, but uses Latin-1 entities
                                    #   instead of decimal equivalents.
    $HTML-&gt;auto_escape('NON_ENT');  # Like ALL, but leaves &quot;&amp;&quot; alone.
</pre>
<p>You can also install your own auto-escape function (note that you might very well want to install it for just a little bit only, and then de-install it):</p>

<pre>    sub my_auto_escape {
        my $text = shift;
        HTML::Entities::encode($text);     # start with default
        $text =~ s/\(c\)/&amp;copy;/ig;        # (C) becomes copyright
        $text =~ s/\\,(c)/\&amp;$1cedil;/ig;   # \,c becomes a cedilla
        $text;
    }
    
    # Start using my auto-escape:
    my $old_esc = $HTML-&gt;auto_escape(\&amp;my_auto_escape);  
    
    # Output some stuff:
    $HTML-&gt; IMG(SRC=&gt;'logo.gif', ALT=&gt;'Fran\,cois, Inc');
    output $HTML 'Copyright (C) 1996 by Fran\,cois, Inc.!';
    
    # Stop using my auto-escape:
    $HTML-&gt;auto_escape($old_esc);
</pre>
<p>If you find yourself in a situation where you're doing this a lot, a better way is to create a <b>subclass</b> of HTML::Stream which installs your custom function when constructed. For an example, see the <b>HTML::Stream::Latin1</b> subclass in this module.</p> <h3>Outputting HTML to things besides filehandles</h3>
<p>As of Revision 1.21, you no longer need to supply &quot;new()&quot; with a filehandle: <i>any object that responds to a </i><b><i>print()</i></b><i> method will do</i>. Of course, this includes <b>blessed</b> FileHandles, and IO::Handles.</p>
<p>If you supply a GLOB reference (like &quot;\*STDOUT&quot;) or a string (like &quot;Module::FH&quot;), HTML::Stream will automatically create an invisible object for talking to that filehandle (I don't dare bless it into a FileHandle, since the underlying descriptor would get closed when the HTML::Stream is destroyed, and you might not want that).</p>
<p>You say you want to print to a string? For kicks and giggles, try this:</p>

<pre>    package StringHandle;
    sub new {
        my $self = '';
        bless \$self, shift;
    }
    sub print {
        my $self = shift;
        $$self .= join('', @_);
    }
    
  
    package main;
    use HTML::Stream;
    
    my $SH = new StringHandle;
    my $HTML = new HTML::Stream $SH;
    $HTML -&gt; H1 -&gt; t(&quot;Hello &amp; &lt;&lt;welcome&gt;&gt;!&quot;) -&gt; _H1;
    print &quot;PRINTED STRING: &quot;, $$SH, &quot;\n&quot;;
</pre> <h3>Subclassing</h3>
<p>This is where you can make your application-specific HTML-generating code <i>much</i> easier to look at. Consider this:</p>

<pre>    package MY::HTML;
    @ISA = qw(HTML::Stream);
     
    sub Aside {
        $_[0] -&gt; FONT(SIZE=&gt;-1) -&gt; I;
    }
    sub _Aside {
        $_[0] -&gt; _I -&gt; _FONT;
    }
</pre>
<p>Now, you can do this:</p>

<pre>    my $HTML = new MY::HTML \*STDOUT;
    
    $HTML -&gt; Aside
          -&gt; t(&quot;Don't drink the milk, it's spoiled... pass it on...&quot;)
          -&gt; _Aside;
</pre>
<p>If you're defining these markup-like, chocolate-interface-style functions, I recommend using mixed case with a leading capital. You probably shouldn't use all-uppercase, since that's what this module uses for real HTML tags.</p> <h2>PUBLIC INTERFACE</h2> <h3>Functions</h3>
<dl> 
<dt>html_escape TEXT</dt> 
<dd>Given a TEXT string, turn the text into valid HTML by escaping &quot;unsafe&quot; characters. Currently, the &quot;unsafe&quot; characters are 8-bit characters plus:  <pre>    &lt;  &gt;  =  &amp;
    </pre> <p><b>Note:</b> provided for convenience and backwards-compatibility only. You may want to use the more-powerful <b>HTML::Entities::encode</b> function instead.</p> </dd> 
<dt>html_tag TAG [, PARAM=&gt;VALUE, ...]</dt> 
<dd>Return the text for a given TAG, possibly with parameters. As an efficiency hack, only the values are HTML-escaped currently: it is assumed that the tag and parameters will already be safe. <p>For convenience and readability, you can say &quot;_A&quot; instead of &quot;/A&quot; for the first tag, if you're into barewords.</p> </dd> 
<dt>html_unescape TEXT</dt> 
<dd>Remove angle-tag markup, and convert the standard ampersand-escapes (&quot;lt&quot;, &quot;gt&quot;, &quot;amp&quot;, &quot;quot&quot;, and &quot;#ddd&quot;) into ASCII characters. <p><b>Note:</b> provided for convenience and backwards-compatibility only. You may want to use the more-powerful <b>HTML::Entities::decode</b> function instead: unlike this function, it can collapse entities like &quot;copy&quot; and &quot;ccedil&quot; into their Latin-1 byte values.</p> </dd> 
<dt>html_unmarkup TEXT</dt> 
<dd>Remove angle-tag markup from TEXT, but do not convert ampersand-escapes. Cheesy, but theoretically useful if you want to, say, incorporate externally-provided HTML into a page you're generating, and are worried that the HTML might contain undesirable markup.</dd>
</dl> <h3>Vanilla</h3>
<dl> 
<dt>new [PRINTABLE]</dt> 
<dd><i>Class method.</i> Create a new HTML output stream. <p>The PRINTABLE may be a FileHandle, a glob reference, or any object that responds to a &quot;print()&quot; message. If no PRINTABLE is given, does a <b>select()</b> and uses that.</p> </dd> 
<dt>auto_escape [NAME|SUBREF]</dt> 
<dd><i>Instance method.</i> Set the auto-escape function for this HTML stream. <p>If the argument is a subroutine reference SUBREF, then that subroutine will be used. Declare such subroutines like this:</p>  <pre>    sub my_escape {
        my $text = shift;     # it's passed in the first argument
        ...
        $text;
    }
    </pre> <p>If a textual NAME is given, then one of the appropriate built-in functions is used. Possible values are:</p> </dd>
</dl> <dl> 
<dt>ALL</dt> 
<dd>Default for HTML::Stream objects. This escapes angle brackets, ampersands, double-quotes, and 8-bit characters. 8-bit characters are escaped using decimal entity codes (like &quot;#123&quot;).</dd> 
<dt>LATIN_1</dt> 
<dd>Like &quot;ALL&quot;, but uses Latin-1 entity names (like &quot;ccedil&quot;) instead of decimal entity codes to escape characters. This makes the HTML more readable but it is currently not advised, as &quot;older&quot; browsers (like Netscape 2.0) do not recognize many of the ISO-8859-1 entity names (like &quot;deg&quot;). <p><b>Warning:</b> If you specify this option, you'll find that it attempts to &quot;require&quot; <b>HTML::Entities</b> at run time. That's because I didn't want to <i>force</i> you to have that module just to use the rest of HTML::Stream. To pick up problems at compile time, you are advised to say:</p>  <pre>    use HTML::Stream;
    use HTML::Entities;
    </pre> <p>in your source code.</p> </dd> 
<dt>NON_ENT</dt> 
<dd>Like &quot;ALL&quot;, except that ampersands (&amp;) are <i>not</i> escaped. This allows you to use &amp;-entities in your text strings, while having everything else safely escaped:  <pre>    output $HTML &quot;If A is an acute angle, then A &gt; 90&amp;deg;&quot;;
    </pre> </dd>
</dl> <p>Returns the previously-installed function, in the manner of &quot;select()&quot;. No arguments just returns the currently-installed function.</p> <dl> 
<dt>auto_format ONOFF</dt> 
<dd><i>Instance method.</i> Set the auto-formatting characteristics for this HTML stream. Currently, all you can do is supply a single defined boolean argument, which turns auto-formatting ON (1) or OFF (0). The self object is returned. <p>Please use no other values; they are reserved for future use.</p> </dd> 
<dt>comment COMMENT</dt> 
<dd><i>Instance method.</i> Output an HTML comment. As of 1.29, a newline is automatically appended.</dd> 
<dt>ent ENTITY</dt> 
<dd><i>Instance method.</i> Output an HTML entity. For example, here's how you'd output a non-breaking space:  <pre>      $html-&gt;ent('nbsp');
    </pre> <p>You may abbreviate this method name as &quot;e&quot;:</p>  <pre>      $html-&gt;e('nbsp');
    </pre> <p><b>Warning:</b> this function assumes that the entity argument is legal.</p> </dd> 
<dt>io</dt> 
<dd>Return the underlying output handle for this HTML stream. All you can depend upon is that it is some kind of object which responds to a <b>print()</b> message:  <pre>    $HTML-&gt;io-&gt;print(&quot;This is not auto-escaped or nuthin!&quot;);
    </pre> </dd> 
<dt>nl [COUNT]</dt> 
<dd><i>Instance method.</i> Output COUNT newlines. If undefined, COUNT defaults to 1.</dd> 
<dt>tag TAGNAME [, PARAM=&gt;VALUE, ...]</dt> 
<dd><i>Instance method.</i> Output a tag. Returns the self object, to allow method chaining. You can say &quot;_A&quot; instead of &quot;/A&quot;, if you're into barewords.</dd> 
<dt>text TEXT...</dt> 
<dd><i>Instance method.</i> Output some text. You may abbreviate this method name as &quot;t&quot;:  <pre>      $html-&gt;t('Hi there, ', $yournamehere, '!');
    </pre> <p>Returns the self object, to allow method chaining.</p> </dd> 
<dt>text_nbsp TEXT...</dt> 
<dd><i>Instance method.</i> Output some text, but with all spaces output as non-breaking-space characters:  <pre>      $html-&gt;t(&quot;To list your home directory, type: &quot;)
           -&gt;text_nbsp(&quot;ls -l ~yourname.&quot;)
    </pre> <p>Returns the self object, to allow method chaining.</p> </dd>
</dl> <h3>Strawberry</h3>
<dl> 
<dt>output ITEM,...,ITEM</dt> 
<dd><i>Instance method.</i> Go through the items. If an item is an arrayref, treat it like the array argument to <b>html_tag()</b> and output the result. If an item is a text string, escape the text and output the result. Like this:  <pre>     output $HTML [A, HREF=&gt;$url], &quot;Here's my $caption!&quot;, [_A];
    </pre> </dd>
</dl> <h3>Chocolate</h3>
<dl> 
<dt>accept_tag TAG</dt> 
<dd><i>Class method.</i> Declares that the tag is to be accepted as valid HTML (if it isn't already). For example, this...  <pre>     # Make sure methods MARQUEE and _MARQUEE are compiled on demand:
     HTML::Stream-&gt;accept_tag('MARQUEE');
    </pre> <p>...gives the Chocolate Interface permission to create (via AUTOLOAD) definitions for the MARQUEE and _MARQUEE methods, so you can then say:</p>  <pre>     $HTML -&gt; MARQUEE -&gt; t(&quot;Hi!&quot;) -&gt; _MARQUEE;
    </pre> <p>If you want to set the default attribute of the tag as well, you can do so via the <b>set_tag()</b> method instead; it will effectively do an <b>accept_tag()</b> as well.</p>  <pre>     # Make sure methods MARQUEE and _MARQUEE are compiled on demand,
     #   *and*, set the characteristics of that tag.
     HTML::Stream-&gt;set_tag('MARQUEE', Newlines=&gt;9);
    </pre> </dd> 
<dt>private_tags</dt> 
<dd><i>Instance method.</i> Normally, HTML streams use a reference to a global table of tag information to determine how to do such things as auto-formatting, and modifications made to that table by &quot;set_tag&quot; will affect everyone. <p>However, if you want an HTML stream to have a private copy of that table to munge with, just send it this message after creating it. Like this:</p>  <pre>    my $HTML = new HTML::Stream \*STDOUT;
    $HTML-&gt;private_tags;
    </pre> <p>Then, you can say stuff like:</p>  <pre>    $HTML-&gt;set_tag('PRE',   Newlines=&gt;0);
    $HTML-&gt;set_tag('BLINK', Newlines=&gt;9);
    </pre> <p>And it won't affect anyone else's <i>auto-formatting</i> (although they will possibly be able to use the BLINK tag method without a fatal exception &quot;:-(&quot; ).</p> <p>Returns the self object.</p> </dd> 
<dt>set_tag TAG, [TAGINFO...]</dt> 
<dd><i>Class/instance method.</i> Accept the given TAG in the Chocolate Interface, and (if TAGINFO is given) alter its characteristics when being output.</dd>
</dl> <ul> <li><b>If invoked as a class method,</b> this alters the &quot;master tag table&quot;, and allows a new tag to be supported via an autoloaded method:  <pre>     HTML::Stream-&gt;set_tag('MARQUEE', Newlines=&gt;9);
    </pre> <p>Once you do this, <i>all</i> HTML streams you open from then on will allow that tag to be output in the chocolate interface.</p> </li> <li><b>If invoked as an instance method,</b> this alters the &quot;tag table&quot; referenced by that HTML stream, usually for the purpose of affecting things like the auto-formatting on that HTML stream. <p><b>Warning:</b> by default, an HTML stream just references the &quot;master tag table&quot; (this makes &quot;new()&quot; more efficient), so <i>by default, the</i> <i>instance method will behave exactly like the class method.</i></p>  <pre>     my $HTML = new HTML::Stream \*STDOUT;
     $HTML-&gt;set_tag('BLINK', Newlines=&gt;0);  # changes it for others!
    </pre> <p>If you want to diddle with <i>one</i> stream's auto-formatting <i>only,</i> you'll need to give that stream its own <i>private</i> tag table. Like this:</p>  <pre>     my $HTML = new HTML::Stream \*STDOUT;
     $HTML-&gt;private_tags;
     $HTML-&gt;set_tag('BLINK', Newlines=&gt;0);  # doesn't affect other streams
    </pre> <p><b>Note:</b> this will still force an default entry for BLINK in the <i>master</i> tag table: otherwise, we'd never know that it was legal to AUTOLOAD a BLINK method. However, it will only alter the <i>characteristics</i> of the BLINK tag (like auto-formatting) in the <i>object's</i> tag table.</p> </li>
</ul> <p>The TAGINFO, if given, is a set of key=&gt;value pairs with the following possible keys:</p>
<dl> 
<dt>Newlines</dt> 
<dd>Assumed to be a number which encodes how newlines are to be output before/after a tag. The value is the logical OR (or sum) of a set of flags:  <pre>     0x01    newline before &lt;TAG&gt;         .&lt;TAG&gt;.     .&lt;/TAG&gt;.    
     0x02    newline after &lt;TAG&gt;          |     |     |      |
     0x04    newline before &lt;/TAG&gt;        1     2     4      8
     0x08    newline after &lt;/TAG&gt;
    </pre> <p>Hence, to output BLINK environments which are preceded/followed by newlines:</p>  <pre>     set_tag HTML::Stream 'BLINK', Newlines=&gt;9;
    </pre> </dd>
</dl> <p>Returns the self object on success.</p> <dl> 
<dt>tags</dt> 
<dd><i>Class/instance method.</i> Returns an unsorted list of all tags in the class/instance tag table (see &quot;set_tag&quot; for class/instance method differences).</dd>
</dl> <h2>SUBCLASSES</h2> <h3>HTML::Stream::Latin1</h3>
<p>A small, public package for outputting Latin-1 markup. Its default auto-escape function is &quot;LATIN_1&quot;, which tries to output the mnemonic entity markup (e.g., &quot;&amp;ccedil;&quot;) for ISO-8859-1 characters.</p>
<p>So using HTML::Stream::Latin1 like this:</p>

<pre>    use HTML::Stream;
    
    $HTML = new HTML::Stream::Latin1 \*STDOUT;
    output $HTML &quot;\253A right angle is 90\260, \277No?\273\n&quot;;
</pre>
<p>Prints this:</p>

<pre>    &amp;laquo;A right angle is 90&amp;deg;, &amp;iquest;No?&amp;raquo;
</pre>
<p>Instead of what HTML::Stream would print, which is this:</p>

<pre>    &amp;#171;A right angle is 90&amp;#176;, &amp;#191;No?&amp;#187;
</pre>
<p><b>Warning:</b> a lot of Latin-1 HTML markup is not recognized by older browsers (e.g., Netscape 2.0). Consider using HTML::Stream; it will output the decimal entities which currently seem to be more &quot;portable&quot;.</p>
<p><b>Note:</b> using this class &quot;requires&quot; that you have HTML::Entities.</p> <h2>PERFORMANCE</h2>
<p>Slower than I'd like. Both the <b>output()</b> method and the various &quot;tag&quot; methods seem to run about 5 times slower than the old just-hardcode-the-darn stuff approach. That is, in general, this:</p>

<pre>    ### Approach #1...
    tag  $HTML 'A', HREF=&gt;&quot;$href&quot;;
    tag  $HTML 'IMG', SRC=&gt;&quot;logo.gif&quot;, ALT=&gt;&quot;LOGO&quot;;
    text $HTML $caption;
    tag  $HTML '_A';
    text $HTML $a_lot_of_text;
</pre>
<p>And this:</p>

<pre>    ### Approach #2...
    output $HTML [A, HREF=&gt;&quot;$href&quot;], 
                 [IMG, SRC=&gt;&quot;logo.gif&quot;, ALT=&gt;&quot;LOGO&quot;],
                 $caption,
                 [_A];
    output $HTML $a_lot_of_text;
</pre>
<p>And this:</p>

<pre>    ### Approach #3...
    $HTML -&gt; A(HREF=&gt;&quot;$href&quot;)
          -&gt; IMG(SRC=&gt;&quot;logo.gif&quot;, ALT=&gt;&quot;LOGO&quot;)
          -&gt; t($caption)
          -&gt; _A
          -&gt; t($a_lot_of_text);
</pre>
<p>Each run about 5x slower than this:</p>

<pre>    ### Approach #4...
    print '&lt;A HREF=&quot;', html_escape($href), '&gt;',
          '&lt;IMG SRC=&quot;logo.gif&quot; ALT=&quot;LOGO&quot;&gt;',
          html_escape($caption),
          '&lt;/A&gt;';
    print html_escape($a_lot_of_text);
</pre>
<p>Of course, I'd much rather use any of first three <i>(especially #3)</i> if I had to get something done right in a hurry. Or did you not notice the typo in approach #4? &quot;;-)&quot;</p>
<p>(BTW, thanks to Benchmark:: for allowing me to... er... benchmark stuff.)</p> <h2>VERSION</h2>
<p>$Id: Stream.pm,v 1.60 2008/08/06 dstaal Exp $</p> <h2>CHANGE LOG</h2>
<dl> 
<dt>Version 1.60 (2008/08/06)</dt> 
<dd>Fixed up the tests some more, updated changelog. (Which I'd forgotten about...)</dd> 
<dt>Version 1.59 (2008/06/01)</dt> 
<dd>Better tests, better Meta.yml.</dd> 
<dt>Version 1.58 (2008/05/28)</dt> 
<dd>Another attempt at cleanup, as well expanding the Meta.yml file.</dd> 
<dt>Version 1.57 (2008/05/28)</dt> 
<dd>Cleaned up the Mac-specific files that were getting created in the archive.</dd> 
<dt>Version 1.56 (2008/05/27)</dt> 
<dd>Added the start of a testing suite. In the process, I found an error: HTML defines the tag 'NOFRAMES', not 'NOFRAME'. Both are currently in the tag list, but consider 'NOFRAME' depriciated. <p>The test suite requires Test::More and Test::Output.</p> </dd> 
<dt>Version 1.55 (2003/10/28)</dt> 
<dd>New maintainer: Daniel T. Staal. No major changes in the code, except to complete the tag list to HTML 4.01 specifications. (With the exception of the 'S' tag, which I want to test, and is depreciated anyway. Note that the DOCTYPE is not actually a HTML tag, and is not currently included.)</dd> 
<dt>Version 1.54 (2001/08/20)</dt> 
<dd>The terms-of-use have been placed in the distribution file &quot;COPYING&quot;. Also, small documentation tweaks were made.</dd> 
<dt>Version 1.51 (2001/08/16)</dt> 
<dd>No real changes to code; just improved documentation, and removed HTML::Entities and HTML::Parser from ./etc at CPAN's request.</dd> 
<dt>Version 1.47 (2000/06/10)</dt> 
<dd>No real changes to code; just improved documentation.</dd> 
<dt>Version 1.45 (1999/02/09)</dt> 
<dd>Cleanup for Perl 5.005: removed duplicate typeglob assignments.</dd> 
<dt>Version 1.44 (1998/01/14)</dt> 
<dd>Win95 install (5.004) now works. Added SYNOPSIS to POD.</dd> 
<dt>Version 1.41 (1998/01/02)</dt> 
<dd>Removed $&amp; for efficiency. <i>Thanks, Andreas!</i> <p>Added support for OPTION, and default now puts newlines after SELECT and /SELECT. Also altered &quot;TELEM&quot; syntax to put newline after end-tags of list element tags (like /OPTION, /LI, etc.). In theory, this change could produce undesirable results for folks who embed lists inside of PRE environments... however, that kind of stuff was done in the days before TABLEs; also, you can always turn it off if you really need to. <i>Thanks to John D Groenveld for these patches.</i></p> <p>Added <b>text_nbsp()</b>. <i>Thanks to John D Groenveld for the patch.</i> This method may also be invoked as <b>nbsp_text()</b> as in the original patch, but that's sort of a private tip-of-the-hat to the patch author, and the synonym may go away in the future.</p> </dd> 
<dt>Version 1.37 (1997/02/09)</dt> 
<dd>No real change; just trying to make CPAN.pm happier.</dd> 
<dt>Version 1.32 (1997/01/12)</dt> 
<dd><b>NEW TOOL for generating Perl code which uses HTML::Stream!</b> Check your toolkit for <b>html2perlstream</b>. <p>Added built-in support for escaping 8-bit characters.</p> <p>Added &quot;LATIN_1&quot; auto-escape, which uses HTML::Entities to generate mnemonic entities. This is now the default method for HTML::Stream::Latin1.</p> <p>Added &quot;auto_format(),&quot; so you can now turn auto-formatting off/on.</p> <p>Added &quot;private_tags()&quot;, so it is now possible for HTML streams to each have their own &quot;private&quot; copy of the %Tags table, for use by &quot;set_tag()&quot;.</p> <p>Added &quot;set_tag()&quot;. The tags tables may now be modified dynamically so as to change how formatting is done on-the-fly. This will hopefully not compromise the efficiency of the chocolate interface (until now, the formatting was compiled into the method itself), and <i>will</i> add greater flexibility for more-complex programs.</p> <p>Added POD documentation for all subroutines in the public interface.</p> </dd> 
<dt>Version 1.29 (1996/12/10)</dt> 
<dd>Added terminating newline to <b>comment()</b>. <i>Thanks to John D Groenveld for the suggestion and the patch.</i></dd> 
<dt>Version 1.27 (1996/12/10)</dt> 
<dd>Added built-in HTML::Stream::Latin1, which does a very simple encoding of all characters above ASCII 127. <p>Fixed bug in <b>accept_tag()</b>, where 'my' variable was shadowing argument. <i>Thanks to John D Groenveld for the bug report and the patch.</i></p> </dd> 
<dt>Version 1.26 (1996/09/27)</dt> 
<dd>Start of history.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>This program is free software. You may copy or redistribute it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Warmest thanks to...</p>

<pre>    Eryq                   For writing the original version of this module.
    John Buckman           For suggesting that I write an &quot;html2perlstream&quot;,
                           and inspiring me to look at supporting Latin-1.
    Tony Cebzanov          For suggesting that I write an &quot;html2perlstream&quot;
    John D Groenveld       Bug reports, patches, and suggestions
    B. K. Oxley (binkley)  For suggesting the support of &quot;writing to strings&quot;
                           which became the &quot;printable&quot; interface.
</pre> <h2>AUTHOR</h2>
<p>Daniel T. Staal (<i>DStaal@usa.net</i>).</p>
<p>Enjoy. Yell if it breaks.</p>
