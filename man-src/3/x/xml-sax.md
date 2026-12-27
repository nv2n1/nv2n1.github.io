---
title: "XML::SAX(3)"
name: "xml-sax"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax/"
description: "XML::SAX – Simple API for XML"
---

<p>XML::SAX – Simple API for XML</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::SAX;
  
  # get a list of known parsers
  my $parsers = XML::SAX-&gt;parsers();
  
  # add/update a parser
  XML::SAX-&gt;add_parser(q(XML::SAX::PurePerl));
  # remove parser
  XML::SAX-&gt;remove_parser(q(XML::SAX::Foodelberry));
  # save parsers
  XML::SAX-&gt;save_parsers();</code></pre><h2>DESCRIPTION</h2>
<p>XML::SAX is a SAX parser access API for Perl. It includes classes and APIs required for implementing SAX drivers, along with a factory class for returning any SAX parser installed on the user's system.</p> <h2>USING A SAX2 PARSER</h2>
<p>The factory class is XML::SAX::ParserFactory. Please see the documentation of that module for how to instantiate a SAX parser: XML::SAX::ParserFactory. However if you don't want to load up another manual page, here's a short synopsis:</p>

<pre>  use XML::SAX::ParserFactory;
  use XML::SAX::XYZHandler;
  my $handler = XML::SAX::XYZHandler-&gt;new();
  my $p = XML::SAX::ParserFactory-&gt;parser(Handler =&gt; $handler);
  $p-&gt;parse_uri(&quot;foo.xml&quot;);
  # or $p-&gt;parse_string(&quot;&lt;foo/&gt;&quot;) or $p-&gt;parse_file($fh);
</pre>
<p>This will automatically load a SAX2 parser (defaulting to XML::SAX::PurePerl if no others are found) and return it to you.</p>
<p>In order to learn how to use SAX to parse XML, you will need to read XML::SAX::Intro and for reference, XML::SAX::Specification.</p> <h2>WRITING A SAX2 PARSER</h2>
<p>The first thing to remember in writing a SAX2 parser is to subclass XML::SAX::Base. This will make your life infinitely easier, by providing a number of methods automagically for you. See XML::SAX::Base for more details.</p>
<p>When writing a SAX2 parser that is compatible with XML::SAX, you need to inform XML::SAX of the presence of that driver when you install it. In order to do that, XML::SAX contains methods for saving the fact that the parser exists on your system to a &quot;INI&quot; file, which is then loaded to determine which parsers are installed.</p>
<p>The best way to do this is to follow these rules:</p>
<ul> <li>Add XML::SAX as a prerequisite in Makefile.PL:  <pre>  WriteMakefile(
      ...
      PREREQ_PM =&gt; { 'XML::SAX' =&gt; 0 },
      ...
  );
    </pre> <p>Alternatively you may wish to check for it in other ways that will cause more than just a warning.</p> </li> <li>Add the following code snippet to your Makefile.PL:  <pre>  sub MY::install {
    package MY;
    my $script = shift-&gt;SUPER::install(@_);
    if (ExtUtils::MakeMaker::prompt(
      &quot;Do you want to modify ParserDetails.ini?&quot;, 'Y')
      =~ /^y/i) {
      $script =~ s/install :: (.*)$/install :: $1 install_sax_driver/m;
      $script .= &lt;&lt;&quot;INSTALL&quot;;
  
  install_sax_driver :
  \t\@\$(PERL) -MXML::SAX -e &quot;XML::SAX-&gt;add_parser(q(\$(NAME)))-&gt;save_parsers()&quot;
  
  INSTALL
    }
    return $script;
  }
    </pre> <p>Note that you should check the output of this - \$(NAME) will use the name of your distribution, which may not be exactly what you want. For example XML::LibXML has a driver called XML::LibXML::SAX::Generator, which is used in place of \$(NAME) in the above.</p> </li> <li>Add an XML::SAX test: <p>A test file should be added to your t/ directory containing something like the following:</p>  <pre>  use Test;
  BEGIN { plan tests =&gt; 3 }
  use XML::SAX;
  use XML::SAX::PurePerl::DebugHandler;
  XML::SAX-&gt;add_parser(q(XML::SAX::MyDriver));
  local $XML::SAX::ParserPackage = 'XML::SAX::MyDriver';
  eval {
    my $handler = XML::SAX::PurePerl::DebugHandler-&gt;new();
    ok($handler);
    my $parser = XML::SAX::ParserFactory-&gt;parser(Handler =&gt; $handler);
    ok($parser);
    ok($parser-&gt;isa('XML::SAX::MyDriver');
    $parser-&gt;parse_string(&quot;&lt;tag/&gt;&quot;);
    ok($handler-&gt;{seen}{start_element});
  };
    </pre> </li>
</ul> <h2>EXPORTS</h2>
<p>By default, XML::SAX exports nothing into the caller's namespace. However you can request the symbols &quot;Namespaces&quot; and &quot;Validation&quot; which are the URIs for those features, allowing an easier way to request those features via ParserFactory:</p>

<pre>  use XML::SAX qw(Namespaces Validation);
  my $factory = XML::SAX::ParserFactory-&gt;new();
  $factory-&gt;require_feature(Namespaces);
  $factory-&gt;require_feature(Validation);
  my $parser = $factory-&gt;parser();
</pre> <h2>AUTHOR</h2>
<p>Current maintainer: Grant McLean, grantm@cpan.org</p>
<p>Originally written by:</p>
<p>Matt Sergeant, matt@sergeant.org</p>
<p>Kip Hampton, khampton@totalcinema.com</p>
<p>Robin Berjon, robin@knowscape.com</p> <h2>LICENSE</h2>
<p>This is free software, you may use it and distribute it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::SAX::Base for writing SAX Filters and Parsers</p>
<p>XML::SAX::PurePerl for an XML parser written in 100% pure perl.</p>
<p>XML::SAX::Exception for details on exception handling</p>
