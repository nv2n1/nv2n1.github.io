---
title: "XML::Descent(3)"
name: "xml-descent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-descent/"
description: "XML::Descent – Recursive descent XML parsing"
---

<p>XML::Descent – Recursive descent XML parsing</p> <h2>VERSION</h2>
<p>This document describes XML::Descent version 1.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Descent;
  # Create parser
  my $p = XML::Descent-&gt;new( { Input =&gt; \$xml } );
  # Setup handlers
  $p-&gt;on(
    folder =&gt; sub {
      my ( $elem, $attr ) = @_;
      $p-&gt;on(
        url =&gt; sub {
          my ( $elem, $attr ) = @_;
          my $link = {
            name =&gt; $attr-&gt;{name},
            url  =&gt; $p-&gt;text
          };
        }
      );
      my $folder = $p-&gt;walk;
      $folder-&gt;{name} = $attr-&gt;{name};
    }
  );
  # Parse
  my $res = $p-&gt;walk;</code></pre><h2>DESCRIPTION</h2>
<p>The conventional models for parsing XML are either DOM (a data structure representing the entire document tree is created) or SAX (callbacks are issued for each element in the XML).</p>
<p>XML grammar is recursive - so it's nice to be able to write recursive parsers for it. XML::Descent allows such parsers to be created.</p>
<p>Typically a new XML::Descent is created and handlers are defined for elements we're interested in</p>

<pre>  my $p = XML::Descent-&gt;new( { Input =&gt; \$xml } );
  $p-&gt;on(
    link =&gt; sub {
      my ( $elem, $attr ) = @_;
      print &quot;Found link: &quot;, $attr-&gt;{url}, &quot;\n&quot;;
      $p-&gt;walk;    # recurse
    }
  );
  $p-&gt;walk;        # parse
</pre>
<p>A handler provides a convenient lexical scope that lasts until the closing tag of the element that triggered the handler is reached.</p>
<p>When called at the top level the parsing methods walk, text and xml parse the whole XML document. When called recursively within a handler they parse the portion of the document nested inside node that triggered the handler.</p>
<p>New handlers may be defined within a handler and their scope will be limited to the XML inside the node that triggered the handler.</p> <h2>INTERFACE</h2> <h3>&quot;new( { options } )&quot;</h3>
<p>Create a new XML::Descent. Options are supplied has a hash reference. The only option recognised directly by XML::Descent is &quot;Input&quot; which should be reference to the object that provides the XML source. Any value that can be passed as the first argument to &quot;XML::TokeParser-&gt;new&quot; is allowed.</p>
<p>The remaining options are passed directly to &quot;XML::TokeParser&quot;. Consult that module's documentation for more details.</p> <h3>&quot;walk&quot;</h3>
<p>Parse part of the XML document tree triggering any handlers that correspond with elements it contains. When called recursively within a handler &quot;walk&quot; visits all the elements below the element that triggered the handler and then returns.</p> <h3>&quot;on( [ element names ], handler )&quot;</h3>
<p>Register a handler to be called when the named element is encountered. Multiple element names may be supplied as an array reference. Multiple handlers may be registered with one call to &quot;on&quot; by supplying a number of element, handler pairs.</p>
<p>Calling &quot;on&quot; within a handler defines a nested local handler whose scope is limited to the containing element. Handlers are called with three arguments: the name of the element that triggered the handler, a hash of the element's attributes and a user defined context value - see &quot;context&quot; for more about that.</p>
<p>For example:</p>

<pre>  $p = XML::Descent-&gt;new( { Input =&gt; \$some_xml } );
  # Global handler - trigger anywhere an &lt;options&gt; tag is found
  $p-&gt;on(
    options =&gt; sub {
      my ( $elem, $attr, $ctx ) = @_;
      # Define a nested handler for &lt;name&gt; elements that only
      # applies within the &lt;options&gt; handler.
      $p-&gt;on(
        name =&gt; sub {
          my ( $elem, $attr, $ctx ) = @_;
          # Get the inner text of the name element
          my $name = $p-&gt;text;
          print &quot;Name: $name\n&quot;;
        }
      );
      # Recursively walk elements inside &lt;options&gt; triggering
      # any handlers
      $p-&gt;walk;
    }
  );
  # Start parsing
  $p-&gt;walk;
</pre>
<p>A handler may call one of the parsing methods (&quot;walk&quot;, &quot;text&quot;, &quot;xml&quot; or &quot;get_token&quot;) to consume any nested XML before returning. If none of the parsing methods are called nested XML is automatically discarded so that the parser can properly move past the current element.</p>
<p>Nested handlers temporarily override another handler with the same name. A handler named '*' will trigger for all elements for which there is no explicit handler. A nested '*' handler hides all handlers defined in containing scopes.</p>
<p>As a shorthand you may specify a path to a nested element:</p>

<pre>  $p-&gt;on( 'a/b/c' =&gt; sub {
    print &quot;Woo!\n&quot;;
  })-&gt;walk;
</pre>
<p>That's equivalent to:</p>

<pre>  $p-&gt;on( a =&gt; sub {
    $p-&gt;on( b =&gt; sub {
      $p-&gt;on( c =&gt; sub {
        print &quot;Woo!\n&quot;;
      })-&gt;walk;
    })-&gt;walk;
  })-&gt;walk;
</pre>
<p>Note that this shorthand only applies to &quot;on&quot; - not to other methods that accept element names.</p> <h3>&quot;inherit( [ element names ] )&quot;</h3>
<p>Inherit handlers from the containing scope. Typically used to import handlers that would otherwise be masked by a catch all '*' handler.</p>

<pre>  $p-&gt;on(
    'a' =&gt; sub {
      my ( $elem, $attr, $ctx ) = @_;
      my $link = $attr-&gt;{href} || '';
      my $text = $p-&gt;text;
      print &quot;Link: $text ($link)\n&quot;;
    }
  );
  $p-&gt;on(
    'special' =&gt; sub {
      my ( $elem, $attr, $ctx ) = @_;
      # Within &lt;special&gt; we want to handle all
      # tags apart from &lt;a&gt; by printing them out
      $p-&gt;on(
        '*' =&gt; sub {
          my ( $elem, $attr, $ctx ) = @_;
          print &quot;Found: $elem\n&quot;;
        }
      );
      # Get the handler for &lt;a&gt; from our containing
      # scope.
      $p-&gt;inherit( 'a' );
      $p-&gt;walk;
    }
  );
</pre>
<p>The inherited handler is the handler that would have applied in the containing scope for an element with the given name. For example:</p>

<pre>  $p-&gt;on( '*' =&gt; sub { print &quot;Whatever\n&quot;; $p-&gt;walk; } );
  $p-&gt;on(
    'interesting' =&gt; sub {
      # Inherits the default 'Whatever' handler because that's the
      # handler that would have been called for &lt;frob&gt; in the
      # containing scope
      $p-&gt;inherit( 'frob' );
      # Handle everything else ourselves
      #p-&gt;on('*', sub { $p-&gt;walk; });
    }
  );
</pre> <h3>&quot;before&quot;</h3>
<p>Register a handler to be called before the existing handler for an element. As with &quot;on&quot; multiple elements may be targeted by providing an array ref.</p> <h3>&quot;after&quot;</h3>
<p>Register a handler to be called after the existing handler for an element. As with &quot;on&quot; multiple elements may be targeted by providing an array ref.</p> <h3>&quot;context&quot;</h3>
<p>Every time a handler is called a new scope is created for it. This allows nested handlers to be defined. The current scope contains a user context variable which can be used, for example, to keep track of an object that is being filled with values parsed from the XML. The context value is inherited from the parent scope but may be overridden locally.</p>
<p>For example:</p>

<pre>  my $root = {};
  # Set the outermost context
  $p-&gt;context( $root );
  # Handle HTML &lt;a href...&gt; links /anywhere/
  $p-&gt;on(
    'a' =&gt; sub {
      my ( $elem, $attr, $ctx ) = @_;
      my $link = {
        href =&gt; $attr-&gt;{href},
        text =&gt; $p-&gt;text
      };
      push @{ $ctx-&gt;{links} }, $link;
    }
  );
  # Links in the body are stored in a nested
  # object.
  $p-&gt;on(
    'body' =&gt; sub {
      my ( $elem, $attr, $ctx ) = @_;
      my $body = {};
      # Set the context
      $p-&gt;context( $body );
      $p-&gt;walk;
      $ctx-&gt;{body} = $body;
    }
  );
  $p-&gt;walk;
</pre>
<p>Note that the handler for &lt;a href...&gt; tags stores its results in the current context object - whatever that happens to be. That means that outside of any &lt;body&gt; tag links will be stored in $root but within a &lt;body&gt; they will be stored in a nested object (&quot;$root-&gt;{body}&quot;). The &lt;a&gt; handler itself need know nothing of this.</p>
<p>With no parameter &quot;context&quot; returns the current context. The current context is also passed as the third argument to handlers.</p> <h3>&quot;text&quot;</h3>
<p>Return any text contained within the current element. XML markup is discarded.</p> <h3>&quot;xml&quot;</h3>
<p>Return the unparsed inner XML of the current element. For example:</p>

<pre>  $p-&gt;on(
    'item' =&gt; sub {
      my ( $elem, $attr, $ctx ) = @_;
      my $item_source = $p-&gt;xml;
      print &quot;Item: $item_source\n&quot;;
    }
  );
</pre>
<p>If &lt;item&gt; contains XHTML (for example) the above handler would correctly capture it without recursively parsing any elements it contains. Parsing</p>

<pre>  &lt;feed&gt;
    &lt;item&gt;This is the &lt;i&gt;first story&lt;/i&gt;.&lt;/item&gt;
    &lt;item&gt;This is &lt;b&gt;another story&lt;/b&gt;.&lt;/item&gt;
  &lt;/feed&gt;
</pre>
<p>would print</p>

<pre>  Item: This is the &lt;i&gt;first story&lt;/i&gt;.
  Item: This is &lt;b&gt;another story&lt;/b&gt;.
</pre> <h3>&quot;get_path&quot;</h3>
<p>Called within a handler returns the path that leads to the current element. For example:</p>

<pre>  $p-&gt;on(
    'here' =&gt; sub {
      my ( $elem, $attr, $ctx ) = @_;
      print &quot;I am here: &quot;, $p-&gt;get_path, &quot;\n&quot;;
      $p-&gt;walk;
    }
  );
</pre>
<p>would, if applied to this XML</p>

<pre>  &lt;outer&gt;
    &lt;inner&gt;
      &lt;here /&gt;
    &lt;/inner&gt;
    &lt;here /&gt;
  &lt;/outer&gt;
</pre>
<p>print</p>

<pre>  I am here: /outer/inner/here
  I am here: /outer/here
</pre> <h3>&quot;get_token&quot;</h3>
<p>XML::Descent is built on &quot;XML::TokeParser&quot; which splits an XML document into a stream of tokens representing start tags, end tags, literal text, comment and processing instructions. Within an element &quot;get_token&quot; returns the same stream of tokens that &quot;XML::TokeParser&quot; would produce. Returns &quot;undef&quot; once all the tokens contained within the current element have been read (i.e. it's impossible to read past the end of the enclosed XML).</p> <h3>&quot;scope_handlers&quot;</h3>
<p>Get a list of all handlers that are registered locally to the current scope. The returned list won't include '*' if a wildcard handler has been registered.</p> <h3>&quot;all_handlers&quot;</h3>
<p>Get a list of all registered handlers in all scopes. The returned list won't include the '*' wildcard handler.</p> <h2>SEE ALSO</h2>
<p>&lt;http://en.wikipedia.org/wiki/Recursive_descent_parser&gt;, XML::TokeParser, XML::Twig.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>XML::Descent uses &quot;XML::TokeParser&quot; to do the actual parsing. XML::TokeParser can only return start tags, end tags, raw text and processing instructions. As a result &quot;xml&quot; called at the root of an XML document will exclude any &lt;?xml?&gt; declaration.</p>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-xml-descent@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2009, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
