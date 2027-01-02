---
title: "SGML::Parser::OpenSP::Tools(3)"
name: "sgml-parser-opensp-tools"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgml-parser-opensp-tools/"
description: "SGML::Parser::OpenSP::Tools – Tools to process OpenSP output"
---

<p>SGML::Parser::OpenSP::Tools – Tools to process OpenSP output</p> <h2>DESCRIPTION</h2>
<p>Routines to post-process OpenSP event data.</p> <h2>UTILITY FUNCTIONS</h2>
<dl> 
<dt>specified_attribute($attribute)</dt> 
<dd>specified_attribute returns a true value if the attribute is of type &quot;cdata&quot; or &quot;tokenized&quot; and has its &quot;Defaulted&quot; property set to &quot;specified&quot;. For example  <pre>  sub start_element
  {
    my $self = shift;
    my $elem = shift;
    my @spec = grep specified_attribute($_),
                    values %{$elem-&gt;{Attributes}};
    # @spec contains all explicitly specified attributes
  }
    </pre> </dd> 
<dt>defaulted_attribute($attribute)</dt> 
<dd>defaulted_attribute returns a true value if the attribute is of type &quot;cdata&quot; or &quot;tokenized&quot; and has its &quot;Defaulted&quot; property set to something but &quot;specified&quot;. For all attributes, the following always holds true,  <pre>  !defined(attribute_value($_)) or
  defaulted_attribute($_) or
  specified_attribute($_)
    </pre> <p>since only defaulted and specified attributes can have a value.</p> </dd> 
<dt>value_attribute($attribute)</dt> 
<dd>Returns true if the value can have a value, i.e., it is either specified or defaulted.</dd> 
<dt>attribute_value($attribute)</dt> 
<dd>attribute_value returns a textual representation of the value of an attribute as reported to a &quot;start_element&quot; handler or &quot;undef&quot; if no value is available.</dd> 
<dt>split_message($message, $filename, $open_ent, $error_num, $open_elem)</dt> 
<dd>split_message splits an OpenSP error message into its components, the error or warning message, an optional auxiliary message that provides additional information about the error, like the first occurence of an ID in case of duplicate IDs in a document, each accompanied by line and column numbers relevant to the message, and depending on the parser configuration the open entities for the message, the error number of the message and a list of the current open elements. <p>It returns a hash reference like</p>  <pre>  # this is always present
  primary_message =&gt;
  {
    Number       =&gt; 141,       # only if $p-&gt;show_error_numbers(1)
    Module       =&gt; 554521624, # only if $p-&gt;show_error_numbers(1)
    ColumnNumber =&gt; 9,
    LineNumber   =&gt; 12,
    Severity     =&gt; 'E',
    Text         =&gt; 'ID &quot;a&quot; already defined'
  },
  # only some messages have an aux_message 
  aux_message =&gt;
  {
    ColumnNumber =&gt; 9,
    LineNumber   =&gt; 11,
    Text         =&gt; 'ID &quot;a&quot; first defined here'
  },
  # iff $p-&gt;show_open_elements(1) and there are open elements
  open_elements =&gt; 'html body[1] (p[1])',
  # iff $p-&gt;show_open_entities(1) and there are open entities
  # other than the document, but the document will be reported
  # if the error is in some other entity
  open_entities =&gt; [
  {
    ColumnNumber =&gt; 55,
    FileName     =&gt; 'example.xhtml',
    EntityName   =&gt; 'html',
    LineNumber   =&gt; 2
  }, ... ],
    </pre> <p>This would typically be used like</p>  <pre>  sub error
  {
    my $self = shift;
    my $erro = shift;
    my $mess = $erro-&gt;{Message};
    # parser is the SGML::Parser::OpenSP
    # object stored in the handler object
    my $loca = $self-&gt;{parser}-&gt;get_location;
    my $name = $loca-&gt;{FileName};
    my $splt = split_message($mess, $name,
                             $self-&gt;{parser}-&gt;show_open_entities,
                             $self-&gt;{parser}-&gt;show_error_numbers,
                             $self-&gt;{parser}-&gt;show_open_elements);
    # ...
  }
    </pre> <p>A more convenient way to access this function is provided by the &quot;SGML::Parser::OpenSP&quot; module which you can use like</p>  <pre>  sub error
  {
    my $self = shift;
    my $erro = shift;
    my $mess = $self-&gt;{parser}-&gt;split_message($erro);
    # relevant data is now $mess and $erro-&gt;{Severity}
    # of which the latter provides more detailed information
    # than $mess-&gt;{primary_message}-&gt;{Severity}, see the
    # SGML::Parser::OpenSP documentation for details
  }
    </pre> </dd> 
<dt>split_pi($data)</dt> 
<dd>split_pi splits the data of a processing instructions at the first white space character into two components where white space character is defined in the $WHITESPACE package variable, qr/[\x20\x09\x0d\x0a]/ by default. It returns &quot;undef&quot; if there is no data to split.  <pre>  sub pi
  {
    my $self = shift;
    my $proc = shift;
    my ($target, $data) = split_pi($proc-&gt;{Data});
    # ...
  }
    </pre> </dd>
</dl> <h2>AUTHOR / COPYRIGHT / LICENSE</h2>
<pre>  Copyright (c) 2006-2008 Bjoern Hoehrmann &lt;bjoern@hoehrmann.de&gt;.
  This module is licensed under the same terms as Perl itself.
</pre>
