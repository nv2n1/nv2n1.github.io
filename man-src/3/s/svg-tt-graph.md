---
title: "SVG::TT::Graph(3)"
name: "svg-tt-graph"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-tt-graph/"
description: "SVG::TT::Graph – Base module for generating SVG graphics"
---

<p>SVG::TT::Graph – Base module for generating SVG graphics</p> <h2>SYNOPSIS</h2>
<pre><code>  package SVG::TT::Graph::GRAPH_TYPE;
  use SVG::TT::Graph;
  use base qw(SVG::TT::Graph);
  our $VERSION = $SVG::TT::Graph::VERSION;
  our $TEMPLATE_FH = \*DATA;
  sub _set_defaults {
    my $self = shift;
    my %default = (
        'keys'  =&gt; 'value',
    );
    while( my ($key,$value) = each %default ) {
      $self-&gt;{config}-&gt;{$key} = $value;
    }
  }
  # optional - called when object is created
  sub _init {
    my $self = shift;
  # any testing you want to do.
  }
  ...
  1;
  __DATA__
  &lt;!-- SVG Template goes here  --&gt;
  In your script:
  use SVG::TT::Graph::GRAPH_TYPE;
  my $width = '500',
  my $heigh = '300',
  my @fields = qw(field_1 field_2 field_3);
  my $graph = SVG::TT::Graph::GRAPH_TYPE-&gt;new({
    # Required for some graph types
    'fields'           =&gt; \@fields,
    # .. other config options
    'height' =&gt; '500',
  });
  my @data = qw(23 56 32);
  $graph-&gt;add_data({
    'data' =&gt; \@data,
    'title' =&gt; 'Sales 2002',
  });
  # find a config options value
  my $config_value = $graph-&gt;config_option();
  # set a config option value
  $graph-&gt;config_option($config_value);
  # All graphs support SVGZ (compressed SVG) if
  # Compress::Zlib is available. Use either the
  # 'compress' =&gt; 1 config option, or:
  $graph-&gt;compress(1);
  # All graph SVGs can be tidied if XML::Tidy
  # is installed. Use either the 'tidy' =&gt; 1
  # config option, or:
  $graph-&gt;tidy(1);
  print "Content-type: image/svg+xml\n\n";
  print $graph-&gt;burn();</code></pre><h2>DESCRIPTION</h2>
<p>This package is a base module for creating graphs in Scalable Vector Format (SVG). Do not use this module directly. Instead, use one of the following modules to create the plot of your choice:</p>
<dl> 
<dt>SVG::TT::Graph::Line</dt> 
 
<dt>SVG::TT::Graph::Bar</dt> 
 
<dt>SVG::TT::Graph::BarHorizontal</dt> 
 
<dt>SVG::TT::Graph::BarLine</dt> 
 
<dt>SVG::TT::Graph::Pie</dt> 
 
<dt>SVG::TT::Graph::TimeSeries</dt> 
 
<dt>SVG::TT::Graph::XY</dt> 

</dl>
<p>If XML::Tidy is installed, the SVG files generated can be tidied. If Compress::Zlib is available, the SVG files can also be compressed to SVGZ.</p> <h2>METHODS</h2> <h3><b>add_data()</b></h3>
<pre>  my @data_sales_02 = qw(12 45 21);
  $graph-&gt;add_data({
    'data' =&gt; \@data_sales_02,
    'title' =&gt; 'Sales 2002',
  });
</pre>
<p>This method allows you do add data to the graph object. It can be called several times to add more data sets in.</p> <h3><b>clear_data()</b></h3>
<pre>  my $graph-&gt;clear_data();
</pre>
<p>This method removes all data from the object so that you can reuse it to create a new graph but with the same config options.</p> <h3><b>get_template()</b></h3>
<pre>  print $graph-&gt;get_template();
</pre>
<p>This method returns the TT template used for making the graph.</p> <h3><b>burn()</b></h3>
<pre>  print $graph-&gt;burn();
</pre>
<p>This method processes the template with the data and config which has been set and returns the resulting SVG.</p>
<p>This method will croak unless at least one data set has been added to the graph object.</p> <h3><b>compress()</b></h3>
<pre>  $graph-&gt;compress(1);
</pre>
<p>If Compress::Zlib is installed, the content of the SVG file can be compressed. This get/set method controls whether or not to compress. The default is 0 (off).</p> <h3><b>tidy()</b></h3>
<pre>  $graph-&gt;tidy(1);
</pre>
<p>If XML::Tidy is installed, the content of the SVG file can be formatted in a prettier way. This get/set method controls whether or not to tidy. The default is 0 (off). The limitations of tidy are described at this URL: &lt;http://search.cpan.org/~pip/XML-Tidy-1.12.B55J2qn/Tidy.pm#tidy%28%29&gt;</p> <h3>config methods</h3>
<pre>  my $value = $graph-&gt;method();
  $graph-&gt;method($value);
</pre>
<p>This object provides autoload methods for all config options defined in the _set_default method within the inheriting object.</p>
<p>See the SVG::TT::Graph::GRAPH_TYPE documentation for a list.</p> <h2>EXAMPLES</h2>
<p>For examples look at the project home page http://leo.cuckoo.org/projects/SVG-TT-Graph/</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Foxtons for letting us put this on CPAN, Todd Caine for heads up on reparsing the template (but not using atm), David Meibusch for TimeSeries and a load of other ideas, Stephen Morgan for creating the TT template and SVG, and thanks for all the patches by Andrew Ruthven and others.</p> <h2>AUTHOR</h2>
<p>Leo Lapworth &lt;LLAP@cuckoo.org&gt;</p> <h2>MAINTAINER</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003, Leo Lapworth</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>SVG::TT::Graph::Line, SVG::TT::Graph::Bar, SVG::TT::Graph::BarHorizontal, SVG::TT::Graph::BarLine, SVG::TT::Graph::Pie, SVG::TT::Graph::TimeSeries, SVG::TT::Graph::XY, Compress::Zlib, XML::Tidy</p>
