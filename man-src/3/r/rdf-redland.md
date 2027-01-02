---
title: "RDF::Redland(3)"
name: "rdf-redland"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland/"
description: "RDF::Redland – Redland RDF Class"
---

<p>RDF::Redland – Redland RDF Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $storage=new RDF::Redland::Storage("hashes", "test", "new='yes',hash-type='memory'");
  my $model=new RDF::Redland::Model($storage, "");
  ...</code></pre><h2>DESCRIPTION</h2>
<p>This class initialises the Redland RDF classes.</p>
<p>See the main classes for full detail: RDF::Redland::Node, RDF::Redland::BlankNode, RDF::Redland::URINode, RDF::Redland::LiteralNode, RDF::Redland::XMLLiteralNode, RDF::Redland::URI, RDF::Redland::Statement, RDF::Redland::Model, RDF::Redland::Storage, RDF::Redland::Parser, RDF::Redland::Query, RDF::Redland::QueryResults, RDF::Redland::Iterator, RDF::Redland::Stream and RDF::Redland::RSS.</p> <h2>STATIC METHODS</h2>
<dl> 
<dt>set_log_handler SUB</dt> 
<dd>Set <i>SUB</i> as the subroutine to be called on any Redland error, warning or log message. The subroutine must have the followign signature:  <pre>  sub handler ($$$$$$$$$) {
    my($code, $level, $facility, $message, $line, $column, $byte, $file, $uri)=@_;
    # int error code
    # int log level
    # int facility causing the error (parsing, serializing, ...)
    # string error message
    # int line number (&lt;0 if not relevant)
    # int column number (&lt;0 if not relevant)
    # int byte number (&lt;0 if not relevant)
    # string file name or undef
    # string URI or undef
    
    # ...do something with the information ...
  };
  RDF::Redland::set_log_handler(\&amp;handler);
    </pre> </dd> 
<dt>reset_log_handler</dt> 
<dd>Reset redland to use the default logging handler, typically printing the message to stdout or stderr and exiting on a fatal error.</dd> 
<dt>set_error_handler SUB</dt> 
<dd>The method set_log_handler is much more flexible than this and includes this functionality. <p>Set <i>SUB</i> as the subroutine to be called on a Redland error with the error message as the single argument. For example:</p>  <pre>  RDF::Redland::set_error_handler(sub {
    my $msg=shift;
    # Do something with $msg
  });
    </pre> <p>The default if this is not set, is to run die $msg</p> </dd> 
<dt>set_warning_handler SUB</dt> 
<dd>The method set_log_handler is much more flexible than this and includes this functionality. <p>Set <i>SUB</i> as the subroutine to be called on a Redland warning with the warning message as the single argument. For example:</p>  <pre>  RDF::Redland::set_warning_handler(sub {
    my $msg=shift;
    # Do something with $msg
  });
    </pre> <p>The default if this is not set, is to run warn $msg</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Node, RDF::Redland::BlankNode, RDF::Redland::URINode, RDF::Redland::LiteralNode, RDF::Redland::XMLLiteralNode, RDF::Redland::URI, RDF::Redland::Statement, RDF::Redland::Model, RDF::Redland::Storage, RDF::Redland::Parser, RDF::Redland::Query, RDF::Redland::QueryResults, RDF::Redland::Iterator, RDF::Redland::Stream and RDF::Redland::RSS.</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
