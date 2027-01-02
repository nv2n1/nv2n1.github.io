---
title: "XML::Parser::LiteCopy(3)"
name: "xml-parser-litecopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-litecopy/"
description: "XML::Parser::LiteCopy – Lightweight regexp-based XML parser"
---

<p>XML::Parser::LiteCopy – Lightweight regexp-based XML parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Parser::LiteCopy;
  $p1 = new XML::Parser::LiteCopy;
  $p1-&gt;setHandlers(
    Start =&gt; sub { shift; print "start: @_\n" },
    Char =&gt; sub { shift; print "char: @_\n" },
    End =&gt; sub { shift; print "end: @_\n" },
  );
  $p1-&gt;parse('&lt;foo id="me"&gt;Hello World!&lt;/foo&gt;');
  $p2 = new XML::Parser::LiteCopy
    Handlers =&gt; {
      Start =&gt; sub { shift; print "start: @_\n" },
      Char =&gt; sub { shift; print "char: @_\n" },
      End =&gt; sub { shift; print "end: @_\n" },
    }
  ;
  $p2-&gt;parse('&lt;foo id="me"&gt;Hello &lt;bar&gt;cruel&lt;/bar&gt; World!&lt;/foo&gt;');</code></pre><h2>DESCRIPTION</h2>
<p>This Perl implements an XML parser with a interface similar to XML::Parser. Though not all callbacks are supported, you should be able to use it in the same way you use XML::Parser. Due to using experimantal regexp features it'll work only on Perl 5.6 and above and may behave differently on different platforms.</p>
<p>Note that you cannot use regular expressions or split in callbacks. This is due to a limitation of perl's regular expression implementation (which is not re-entrant).</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>Constructor.</p>
<p>As (almost) all SOAP::Lite constructors, <b>new()</b> returns the object called on when called as object method. This means that the following effectifely is a no-op if $obj is a object:</p>

<pre> $obj = $obj-&gt;new();
</pre>
<p>New accepts a single named parameter, &quot;Handlers&quot; with a hash ref as value:</p>

<pre> my $parser = XML::Parser::Lite-&gt;new(
    Handlers =&gt; {
        Start =&gt; sub { shift; print &quot;start: @_\n&quot; },
        Char =&gt; sub { shift; print &quot;char: @_\n&quot; },
        End =&gt; sub { shift; print &quot;end: @_\n&quot; },
    }
 );
</pre>
<p>The handlers given will be passed to setHandlers.</p> <h3>setHandlers</h3>
<p>Sets (or resets) the parsing handlers. Accepts a hash with the handler names and handler code references as parameters. Passing &quot;undef&quot; instead of a code reference replaces the handler by a no-op.</p>
<p>The following handlers can be set:</p>

<pre> Init
 Start
 Char
 End
 Final
 CData
 Doctype
 Comment
 PI
</pre>
<p>All other handlers are ignored.</p>
<p>Calling setHandlers without parameters resets all handlers to no-ops.</p> <h3>parse</h3>
<p>Parses the XML given. In contrast to XML::Parser's parse method, <b>parse()</b> only parses strings.</p> <h2>Handler methods</h2> <h3>Init</h3>
<p>Called before parsing starts. You should perform any necessary initializations in Init.</p> <h3>Start</h3>
<p>Called at the start of each XML node. See XML::Parser for details.</p> <h3>Char</h3>
<p>Called for each character sequence. May be called multiple times for the characters contained in an XML node (even for every single character). Your implementation has to make sure that it captures all characters.</p> <h3>End</h3>
<p>Called at the end of each XML node. See XML::Parser for details</p> <h3>Comment</h3>
<p>See XML::Parser for details</p> <h3>PI</h3>
<p>See XMLDecl in XML::Parser for details, but also includes other processing instructions</p> <h3>Doctype</h3>
<p>See XML::Parser for details</p> <h3>Final</h3>
<p>Called at the end of the parsing process. You should perform any necessary cleanup here.</p> <h2>SEE ALSO</h2>
<pre> XML::Parser
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2007 Paul Kulchenko. All rights reserved.</p>
<p>Copyright (C) 2008 Martin Kutter. All rights reserved.</p>
<p>Copyright (C) 2009 Cal Henderson. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This parser is based on &quot;shallow parser&quot; http://www.cs.sfu.ca/~cameron/REX.html Copyright (c) 1998, Robert D. Cameron.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Martin Kutter (martin.kutter@fen-net.de)</p>
<p>Additional handlers supplied by Adam Leggett.</p>
<p>Further modifications by Cal Henderson.</p>
