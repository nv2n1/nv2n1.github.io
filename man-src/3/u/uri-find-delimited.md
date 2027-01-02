---
title: "URI::Find::Delimited(3)"
name: "uri-find-delimited"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-find-delimited/"
description: "URI::Find::Delimited – Find URIs which may be wrapped in enclosing delimiters."
---

<p>URI::Find::Delimited – Find URIs which may be wrapped in enclosing delimiters.</p> <h2>DESCRIPTION</h2>
<p>Works like URI::Find, but is prepared for URIs in your text to be wrapped in a pair of delimiters and optionally have a title. This will be useful for processing text that already has some minimal markup in it, like bulletin board posts or wiki text.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $finder = URI::Find::Delimited-&gt;new;
  my $text = "This is a [http://the.earth.li/ titled link].";
  $finder-&gt;find(\$text);
  print $text;</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $finder = URI::Find::Delimited-&gt;new(
      callback      =&gt; \&amp;callback,
      delimiter_re  =&gt; [ '\[', '\]' ],
      ignore_quoted =&gt; 1               # defaults to 0
  );
    </pre> <p>All arguments are optional; defaults are provided (see below).</p> <p>Creates a new URI::Find::Delimited object. This object works similarly to a URI::Find object, but as well as just looking for URIs it is also aware of the concept of a wrapped, titled URI. These look something like</p>  <pre>  [http://foo.com/ the foo website]
    </pre> <p>where:</p> </dd>
</dl> <ul> <li>&quot;[&quot; is the opening delimiter</li> <li>&quot;]&quot; is the closing delimiter</li> <li>&quot;http://foo.com/&quot; is the URI</li> <li>&quot;the foo website&quot; is the title</li> <li>the URI and title are separated by spaces and/or tabs</li>
</ul> <p>The URI::Find::Delimited object will extract each of these parts separately and pass them to your callback.</p>
<dl> 
<dt><b>callback</b></dt> 
<dd>&quot;callback&quot; is a function which is called on each URI found. It is passed five arguments: the opening delimiter (if found), the closing delimiter (if found), the URI, the title (if found), and any whitespace found between the URI and title. <p>The return value of the callback will replace the original URI in the text.</p> <p>If you do not supply your own callback, the object will create a default one which will put your URIs in 'a href' tags using the URI for the target and the title for the link text. If no title is provided for a URI then the URI itself will be used as the title. If the delimiters aren't balanced (eg if the opening one is present but no closing one is found) then the URI is treated as not being wrapped.</p> <p>Note: the default callback will not remove the delimiters from the text. It should be simple enough to write your own callback to remove them, based on the one in the source, if that's what you want. In fact there's an example in this distribution, in &quot;t/delimited.t&quot;.</p> </dd> 
<dt><b>delimiter_re</b></dt> 
<dd>The &quot;delimiter_re&quot; parameter is optional. If you do supply it then it should be a ref to an array containing two regexes. It defaults to using single square brackets as the delimiters. <p>Don't use capturing groupings &quot;( )&quot; in your delimiters or things will break. Use non-capturing &quot;(?: )&quot; instead.</p> </dd> 
<dt><b>ignore_quoted</b></dt> 
<dd>If the &quot;ignore_quoted&quot; parameter is supplied and set to a true value, then any URIs immediately preceded with a double-quote character will not be matched, ie your callback will not be executed for them and they'll be treated just as normal text. <p>This is a bit of a hack but it's in here because I need to be able to ignore things like</p>  <pre>  &lt;img src=&quot;http://foo.com/bar.gif&quot;&gt;
    </pre> <p>A better implementation may happen at some point.</p> </dd>
</dl>  <h2>SEE ALSO</h2>
<p>URI::Find.</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003 Kake Pugh.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>Tim Bagot helped me stop faffing over the name, by pointing out that RFC 2396 Appendix E uses &quot;delimited&quot;. Dave Hinton helped me fix the regex to make it work for delimited URIs with no title. Nick Cleaton helped me make &quot;ignore_quoted&quot; work. Some of the code was taken from URI::Find.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 194:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
