---
title: "XML::SAX::ParserFactory(3)"
name: "xml-sax-parserfactory"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-parserfactory/"
description: "XML::SAX::ParserFactory – Obtain a SAX parser"
---

<p>XML::SAX::ParserFactory – Obtain a SAX parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::SAX::ParserFactory;
  use XML::SAX::XYZHandler;
  my $handler = XML::SAX::XYZHandler-&gt;new();
  my $p = XML::SAX::ParserFactory-&gt;parser(Handler =&gt; $handler);
  $p-&gt;parse_uri("foo.xml");
  # or $p-&gt;parse_string("&lt;foo/&gt;") or $p-&gt;parse_file($fh);</code></pre><h2>DESCRIPTION</h2>
<p>XML::SAX::ParserFactory is a factory class for providing an application with a Perl SAX2 XML parser. It is akin to DBI - a front end for other parser classes. Each new SAX2 parser installed will register itself with XML::SAX, and then it will become available to all applications that use XML::SAX::ParserFactory to obtain a SAX parser.</p>
<p>Unlike DBI however, XML/SAX parsers almost all work alike (especially if they subclass XML::SAX::Base, as they should), so rather than specifying the parser you want in the call to parser(), XML::SAX has several ways to automatically choose which parser to use:</p>
<ul> <li>$XML::SAX::ParserPackage <p>If this package variable is set, then this package is require()d and an instance of this package is returned by calling the new() class method in that package. If it cannot be loaded or there is an error, an exception will be thrown. The variable can also contain a version number:</p>  <pre>  $XML::SAX::ParserPackage = &quot;XML::SAX::Expat (0.72)&quot;;
    </pre> <p>And the number will be treated as a minimum version number.</p> </li> <li>Required features <p>It is possible to require features from the parsers. For example, you may wish for a parser that supports validation via a DTD. To do that, use the following code:</p>  <pre>  use XML::SAX::ParserFactory;
  my $factory = XML::SAX::ParserFactory-&gt;new();
  $factory-&gt;require_feature('http://xml.org/sax/features/validation');
  my $parser = $factory-&gt;parser(...);
    </pre> <p>Alternatively, specify the required features in the call to the ParserFactory constructor:</p>  <pre>  my $factory = XML::SAX::ParserFactory-&gt;new(
          RequiredFeatures =&gt; {
               'http://xml.org/sax/features/validation' =&gt; 1,
               }
          );
    </pre> <p>If the features you have asked for are unavailable (for example the user might not have a validating parser installed), then an exception will be thrown.</p> <p>The list of known parsers is searched in reverse order, so it will always return the last installed parser that supports all of your requested features (Note: this is subject to change if someone comes up with a better way of making this work).</p> </li> <li>SAX.ini <p>ParserFactory will search @INC for a file called SAX.ini, which is in a simple format:</p>  <pre>  # a comment looks like this,
  ; or like this, and are stripped anywhere in the file
  key = value # SAX.in contains key/value pairs.
    </pre> <p>All whitespace is non-significant.</p> <p>This file can contain either a line:</p>  <pre>  ParserPackage = MyParserModule (1.02)
    </pre> <p>Where MyParserModule is the module to load and use for the parser, and the number in brackets is a minimum version to load.</p> <p>Or you can list required features:</p>  <pre>  http://xml.org/sax/features/validation = 1
    </pre> <p>And each feature with a true value will be required.</p> </li> <li>Fallback <p>If none of the above works, the last parser installed on the user's system will be used. The XML::SAX package ships with a pure perl XML parser, XML::SAX::PurePerl, so that there will always be a fallback parser.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Matt Sergeant, matt@sergeant.org</p> <h2>LICENSE</h2>
<p>This is free software, you may use it and distribute it under the same terms as Perl itself.</p>
