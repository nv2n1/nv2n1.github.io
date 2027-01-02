---
title: "Lemonldap::NG::Common::PSGI::Router(3)"
name: "lemonldap-ng-common-psgi-router"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-psgi-router/"
description: "Lemonldap::NG::Common::PSGI::Router – Base library for REST APIs of Lemonldap::NG."
---

<p>Lemonldap::NG::Common::PSGI::Router – Base library for REST APIs of Lemonldap::NG.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::PSGI;
  
  use base Lemonldap::NG::Common::PSGI::Router;
  
  sub init {
    my ($self,$args) = @_;
    # Will be called 1 time during startup
    
    # Declare REST routes (could be HTML templates or methods)
    $self-&gt;addRoute ( 'index.html', undef, ['GET'] )
         -&gt;addRoute ( books =&gt; { ':book' =&gt; 'booksMethod' }, ['GET', 'POST'] )
         -&gt;addRoute ( properties =&gt; { '*' =&gt; 'propertiesMethod' }, ['GET', 'POST', 'PUT', 'DELETE']);
  
    # Default route (ie: PATH_INFO == '/')
    $self-&gt;defaultRoute('index.html');
  
    # See Lemonldap::NG::Common::PSGI for other options
  
    # Return a boolean. If false, then error message has to be stored in
    # $self-&gt;error
    return 1;
  }
  
  sub booksMethod {
    my ( $self, $req, @otherPathInfo ) = @_;
    my $book = $req-&gt;params('book');
    my $method = $req-&gt;method;
    ...
    $self-&gt;sendJSONresponse(...);
  }
  
  sub propertiesMethod {
    my ( $self, $property, @otherPathInfo ) = @_;
    my $method = $req-&gt;method;
    ...
    $self-&gt;sendJSONresponse(...);
  }</code></pre><p>This package could then be called as a CGI, using FastCGI,...</p><pre><code>  #!/usr/bin/env perl
  
  use My::PSGI;
  use Plack::Handler::FCGI; # or Plack::Handler::CGI
  Plack::Handler::FCGI-&gt;new-&gt;run( My::PSGI-&gt;run() );</code></pre><h2>DESCRIPTION</h2>
<p>This package provides base class for Lemonldap::NG REST API but could be used regardless.</p> <h2>METHODS</h2>
<p>See Lemonldap::NG::Common::PSGI for logging methods, content sending,...</p> <h3>Initialization methods</h3>
<p><i>addRoute ( </i><i>$word</i><i>, </i><i>$dest</i><i>, </i><i>$methods</i><i> )</i></p>
<p>Declare a REST route. Arguments:</p>
<dl> 
<dt>$word:</dt> 
<dd>the first word of /path/info.</dd> 
<dt>$dest:</dt> 
<dd>string, sub ref or hash ref (see &quot;Route types&quot; below)</dd> 
<dt>$methods:</dt> 
<dd>array ref containing the methods concerned by this route.</dd>
</dl>
<p>Route types</p>
<p>As seen in &quot;SYNOPSIS&quot;, you can declare routes with variable component. $dest can be:</p>
<dl> 
<dt>a word:</dt> 
<dd>the name of the method to call</dd> 
<dt>undef:</dt> 
<dd>$word is used as $dest</dd> 
<dt>a ref to code:</dt> 
<dd>an anonymous subroutin to call</dd> 
<dt>a hash ref:</dt> 
<dd>it's a recursive call to `{ $word =&gt; $dest }`</dd> 
<dt>an array ref:</dt> 
<dd>in this case each element of the array will be considered as `{ $element =&gt; $element }`. So each element must be a word that makes a correspondence between a path_info word and a subroutine</dd>
</dl>
<p>Some special $word:</p>
<dl> 
<dt>':name':</dt> 
<dd>the word in path_info will be stored in GET parameters</dd> 
<dt>'*':</dt> 
<dd>the subroutine will be called with the word of path_info as second argument (after $req)</dd> 
<dt>'something.html':</dt> 
<dd>if $word finishes with '.html', and $dest is undef, then <b>sendHtml()</b> will be called with 'something.tpl' as template name.</dd>
</dl>
<p>Examples:</p>
<dl> 
<dt>to manage http://.../books/127 with <b>book()</b> where 127 is the book number, use:</dt> 
<dd> <pre>  $self-&gt;addRoute( books =&gt; { ':bookId' =&gt; 'book' }, ['GET'] );
    </pre> <p>bookId parameter will be stored in $req-&gt;params('bookId');</p> </dd> 
<dt>to manage http://.../books/127/pages/5 with <b>page()</b>, use:</dt> 
<dd> <pre>  $self-&gt;addRoute( books =&gt; { ':bookId' =&gt; { pages =&gt; { ':pageId' =&gt; 'page' } } }, ['GET'] );
    </pre> </dd> 
<dt>to manage simultaneously the 2 previous examples</dt> 
<dd> <pre>  $self-&gt;addRoute( books =&gt; { ':bookId' =&gt; { pages =&gt; { ':pageId' =&gt; 'page' } } }, ['GET'] )
       -&gt;addRoute( books =&gt; { ':bookId' =&gt; { '*' =&gt; 'book' } }, ['GET'] );
    </pre> <p>Note that <b>book()</b> will be called for any path_info containing /books/&lt;$bookid&gt;/&lt;$other&gt; except if $other == 'pages'.</p> </dd> 
<dt>to manage /properties/p1, /properties/p2 with <b>p1()</b> and <b>p2()</b>, use:</dt> 
<dd> <pre>  $self-&gt;addRoute( properties =&gt; [ 'p1', 'p2' ] );
    </pre> </dd>
</dl>
<p><i>defaultRoute($path)</i></p>
<p>This method defined which path_info to use if path_info is '/' or empty.</p> <h3>Accessors</h3>
<p>See Lemonldap::NG::Common::PSGI for inherited accessors (error, languages, logLevel, staticPrefix, templateDir, links, syslog).</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;, Lemonldap::NG::Portal, Lemonldap::NG::Handler, Plack, PSGI, Lemonldap::NG::Common::PSGI, Lemonldap::NG::Common::PSGI::Request, HTML::Template,</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
