---
title: "URI::Find(3)"
name: "uri-find"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-find/"
description: "URI::Find – Find URIs in arbitrary text"
---

<p>URI::Find – Find URIs in arbitrary text</p> <h2>SYNOPSIS</h2>
<pre><code>  require URI::Find;
  my $finder = URI::Find-&gt;new(\&amp;callback);
  $how_many_found = $finder-&gt;find(\$text);</code></pre><h2>DESCRIPTION</h2>
<p>This module does one thing: Finds URIs and URLs in plain text. It finds them quickly and it finds them <b>all</b> (or what URI.pm considers a URI to be.) It only finds URIs which include a scheme (http:// or the like), for something a bit less strict have a look at URI::Find::Schemeless.</p>
<p>For a command-line interface, urifind is provided.</p> <h3>Public Methods</h3>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $finder = URI::Find-&gt;new(\&amp;callback);
    </pre> <p>Creates a new URI::Find object.</p> <p>&amp;callback is a function which is called on each URI found. It is passed two arguments, the first is a URI object representing the URI found. The second is the original text of the URI found. The return value of the callback will replace the original URI in the text.</p> </dd> 
<dt><b>find</b></dt> 
<dd> <pre>  my $how_many_found = $finder-&gt;find(\$text);
    </pre> <p>$text is a string to search and possibly modify with your callback.</p> <p>Alternatively, &quot;find&quot; can be called with a replacement function for the rest of the text:</p>  <pre>  use CGI qw(escapeHTML);
  # ...
  my $how_many_found = $finder-&gt;find(\$text, \&amp;escapeHTML);
    </pre> <p>will not only call the callback function for every URL found (and perform the replacement instructions therein), but also run the rest of the text through escapeHTML(). This makes it easier to turn plain text which contains URLs into HTML (see example below).</p> </dd>
</dl> <h3>Protected Methods</h3>
<p>I got a bunch of mail from people asking if I'd add certain features to URI::Find. Most wanted the search to be less restrictive, do more heuristics, etc... Since many of the requests were contradictory, I'm letting people create their own custom subclasses to do what they want.</p>
<p>The following are methods internal to URI::Find which a subclass can override to change the way URI::Find acts. They are only to be called <b>inside</b> a URI::Find subclass. Users of this module are NOT to use these methods.</p>
<dl> 
<dt><b>uri_re</b></dt> 
<dd> <pre>  my $uri_re = $self-&gt;uri_re;
    </pre> <p>Returns the regex for finding absolute, schemed URIs (http://www.foo.com and such). This, combined with <b>schemeless_uri_re()</b> is what finds candidate URIs.</p> <p>Usually this method does not have to be overridden.</p> </dd> 
<dt><b>schemeless_uri_re</b></dt> 
<dd> <pre>  my $schemeless_re = $self-&gt;schemeless_uri_re;
    </pre> <p>Returns the regex for finding schemeless URIs (www.foo.com and such) and other things which might be URIs. By default this will match nothing (though it used to try to find schemeless URIs which started with &quot;www&quot; and &quot;ftp&quot;).</p> <p>Many people will want to override this method. See URI::Find::Schemeless for a subclass does a reasonable job of finding URIs which might be missing the scheme.</p> </dd> 
<dt><b>uric_set</b></dt> 
<dd> <pre>  my $uric_set = $self-&gt;uric_set;
    </pre> <p>Returns a set matching the 'uric' set defined in RFC 2396 suitable for putting into a character set ([]) in a regex.</p> <p>You almost never have to override this.</p> </dd> 
<dt><b>cruft_set</b></dt> 
<dd> <pre>  my $cruft_set = $self-&gt;cruft_set;
    </pre> <p>Returns a set of characters which are considered garbage. Used by <b>decruft()</b>.</p> </dd> 
<dt><b>decruft</b></dt> 
<dd> <pre>  my $uri = $self-&gt;decruft($uri);
    </pre> <p>Sometimes garbage characters like periods and parenthesis get accidentally matched along with the URI. In order for the URI to be properly identified, it must sometimes be &quot;decrufted&quot;, the garbage characters stripped.</p> <p>This method takes a candidate URI and strips off any cruft it finds.</p> </dd> 
<dt><b>recruft</b></dt> 
<dd> <pre>  my $uri = $self-&gt;recruft($uri);
    </pre> <p>This method puts back the cruft taken off with <b>decruft()</b>. This is necessary because the cruft is destructively removed from the string before invoking the user's callback, so it has to be put back afterwards.</p> </dd> 
<dt><b>schemeless_to_schemed</b></dt> 
<dd> <pre>  my $schemed_uri = $self-&gt;schemeless_to_schemed($schemeless_uri);
    </pre> <p>This takes a schemeless URI and returns an absolute, schemed URI. The standard implementation supplies ftp:// for URIs which start with ftp., and http:// otherwise.</p> </dd> 
<dt><b>is_schemed</b></dt> 
<dd> <pre>  $obj-&gt;is_schemed($uri);
    </pre> <p>Returns whether or not the given URI is schemed or schemeless. True for schemed, false for schemeless.</p> </dd> 
<dt><i>badinvo</i></dt> 
<dd> <pre>  __PACKAGE__-&gt;badinvo($extra_levels, $msg)
    </pre> <p>This is used to complain about bogus subroutine/method invocations. The args are optional.</p> </dd>
</dl> <h3>Old Functions</h3>
<p>The old <b>find_uri()</b> function is still around and it works, but its deprecated.</p> <h2>EXAMPLES</h2>
<p>Store a list of all URIs (normalized) in the document.</p>

<pre>  my @uris;
  my $finder = URI::Find-&gt;new(sub {
      my($uri) = shift;
      push @uris, $uri;
  });
  $finder-&gt;find(\$text);
</pre>
<p>Print the original URI text found and the normalized representation.</p>

<pre>  my $finder = URI::Find-&gt;new(sub {
      my($uri, $orig_uri) = @_;
      print &quot;The text '$orig_uri' represents '$uri'\n&quot;;
      return $orig_uri;
  });
  $finder-&gt;find(\$text);
</pre>
<p>Check each URI in document to see if it exists.</p>

<pre>  use LWP::Simple;
  my $finder = URI::Find-&gt;new(sub {
      my($uri, $orig_uri) = @_;
      if( head $uri ) {
          print &quot;$orig_uri is okay\n&quot;;
      }
      else {
          print &quot;$orig_uri cannot be found\n&quot;;
      }
      return $orig_uri;
  });
  $finder-&gt;find(\$text);
</pre>
<p>Turn plain text into HTML, with each URI found wrapped in an HTML anchor.</p>

<pre>  use CGI qw(escapeHTML);
  use URI::Find;
  my $finder = URI::Find-&gt;new(sub {
      my($uri, $orig_uri) = @_;
      return qq|&lt;a href=&quot;$uri&quot;&gt;$orig_uri&lt;/a&gt;|;
  });
  $finder-&gt;find(\$text, \&amp;escapeHTML);
  print &quot;&lt;pre&gt;$text&lt;/pre&gt;&quot;;
</pre> <h2>NOTES</h2>
<p>Will not find URLs with Internationalized Domain Names or pretty much any non-ascii stuff in them. See &lt;http://rt.cpan.org/Ticket/Display.html?id=44226&gt;</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with insight from Uri Gutman, Greg Bacon, Jeff Pinyan, Roderick Schertler and others.</p>
<p>Roderick Schertler &lt;roderick@argon.org&gt; maintained versions 0.11 to 0.16.</p>
<p>Darren Chamberlain wrote urifind.</p> <h2>LICENSE</h2>
<p>Copyright 2000, 2009-2010, 2014, 2016 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://www.perlfoundation.org/artistic_license_1_0</i></p> <h2>SEE ALSO</h2>
<p>urifind, URI::Find::Schemeless, URI, RFC 3986 Appendix C</p>
