---
title: "HTML::PullParser(3)"
name: "html-pullparser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-pullparser/"
description: "HTML::PullParser – Alternative HTML::Parser interface"
---

<p>HTML::PullParser – Alternative HTML::Parser interface</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::PullParser;
 $p = HTML::PullParser-&gt;new(file =&gt; "index.html",
                            start =&gt; 'event, tagname, @attr',
                            end   =&gt; 'event, tagname',
                            ignore_elements =&gt; [qw(script style)],
                           ) || die "Can't open: $!";
 while (my $token = $p-&gt;get_token) {
     #...do something with $token
 }</code></pre><h2>DESCRIPTION</h2>
<p>The HTML::PullParser is an alternative interface to the HTML::Parser class. It basically turns the HTML::Parser inside out. You associate a file (or any IO::Handle object or string) with the parser at construction time and then repeatedly call $parser-&gt;get_token to obtain the tags and text found in the parsed document.</p>
<p>The following methods are provided:</p>
<dl> 
<dt>$p = HTML::PullParser-&gt;new( file =&gt; $file, %options )</dt> 
 
<dt>$p = HTML::PullParser-&gt;new( doc =&gt; \$doc, %options )</dt> 
<dd>A &quot;HTML::PullParser&quot; can be made to parse from either a file or a literal document based on whether the &quot;file&quot; or &quot;doc&quot; option is passed to the parser's constructor. <p>The &quot;file&quot; passed in can either be a file name or a file handle object. If a file name is passed, and it can't be opened for reading, then the constructor will return an undefined value and $! will tell you why it failed. Otherwise the argument is taken to be some object that the &quot;HTML::PullParser&quot; can <b>read()</b> from when it needs more data. The stream will be <b>read()</b> until EOF, but not closed.</p> <p>A &quot;doc&quot; can be passed plain or as a reference to a scalar. If a reference is passed then the value of this scalar should not be changed before all tokens have been extracted.</p> <p>Next the information to be returned for the different token types must be set up. This is done by simply associating an argspec (as defined in HTML::Parser) with the events you have an interest in. For instance, if you want &quot;start&quot; tokens to be reported as the string 'S' followed by the tagname and the attributes you might pass an &quot;start&quot;-option like this:</p>  <pre>   $p = HTML::PullParser-&gt;new(
          doc   =&gt; $document_to_parse,
          start =&gt; '&quot;S&quot;, tagname, @attr',
          end   =&gt; '&quot;E&quot;, tagname',
        );
    </pre> <p>At last other &quot;HTML::Parser&quot; options, like &quot;ignore_tags&quot;, and &quot;unbroken_text&quot;, can be passed in. Note that you should not use the <i>event</i>_h options to set up parser handlers. That would confuse the inner logic of &quot;HTML::PullParser&quot;.</p> </dd> 
<dt>$token = $p-&gt;get_token</dt> 
<dd>This method will return the next <i>token</i> found in the HTML document, or &quot;undef&quot; at the end of the document. The token is returned as an array reference. The content of this array match the argspec set up during &quot;HTML::PullParser&quot; construction.</dd> 
<dt>$p-&gt;unget_token( @tokens )</dt> 
<dd>If you find out you have read too many tokens you can push them back, so that they are returned again the next time $p-&gt;get_token is called.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The 'eg/hform' script shows how we might parse the form section of HTML::Documents using HTML::PullParser.</p> <h2>SEE ALSO</h2>
<p>HTML::Parser, HTML::TokeParser</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2001 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
