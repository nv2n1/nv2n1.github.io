---
title: "HTML::Template::Dumper(3)"
name: "html-template-dumper"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-dumper/"
description: "HTML::Template::Dumper – This module helps you to test HTML::Template-based programs by printing only the information used to fill-in the template data."
---

<pre>  HTML::Template::Dumper - Output template data in a test-friendly format
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Switch the module used to the regular HTML::Template when you're 
  # finished testing
  #
  #use HTML::Template;
  use HTML::Template::Dumper;
  
  my $tmpl = 
        #HTML::Template
        HTML::Template::Dumper
        -&gt;new( . . . );
  $tmpl-&gt;set_output_format( 'YAML' ) if $tmpl-&gt;isa( 'HTML::Template::Dumper' );
  
  # Do processing for the template
  
  $tmpl-&gt;output();</code></pre><h2>DESCRIPTION</h2>
<p>This module helps you to test HTML::Template-based programs by printing only the information used to fill-in the template data. This makes it much easier to automatically parse the output of your program. Currently, data can be outputed by &quot;Data::Dumper&quot; (default) or &quot;YAML&quot;.</p>
<p>Note that the underlieing HTML::Template methods are still called, so options like &quot;strict&quot; and &quot;die_on_bad_params&quot; will still throw errors.</p> <h2>USAGE</h2> <h3>new</h3>
<p>Called just like the &quot;HTML::Template-&gt;new()&quot; method.</p> <h3>set_output_format</h3>
<pre>  $tmpl-&gt;set_output_format( 'YAML', @extra_params );
</pre>
<p>Set the output format. Currently known formats are:</p>

<pre>  Format Name         Module
  -------------       --------
  Data_Dumper         HTML::Template::Dumper::Data_Dumper
  YAML                HTML::Template::Dumper::YAML
</pre>
<p>The module is found by applying the following rules:</p>
<dl> 
<dt>1.</dt> 
<dd>If the name has a &quot;::&quot; anywhere, then it is taken as the full name of the module.</dd> 
<dt>2.</dt> 
<dd>Otherwise, the module is loaded from &quot;HTML::Template::Dumper::$NAME&quot;, where $NAME is what you passed to &quot;set_output_format&quot;.</dd> 
<dt>3.</dt> 
<dd>If the name didn't have a &quot;::&quot; in it, but it didn't pass rule #2, then take it as the full name of the module.</dd> 
<dt>4.</dt> 
<dd>If none of the above work, then call &quot;die&quot;.</dd>
</dl>
<p>In any of the cases, the module returned must inheirt from &quot;HTML::Template::Dumper::Format&quot;. Otherwise, &quot;die&quot; is called.</p>
<p>Any parameters you pass after the format will be put directly into the formatter's &quot;new()&quot; method.</p> <h3>output</h3>
<p>Called just like the regular &quot;HTML::Template-&gt;output()&quot;, but will return a simplified view of the template data instead of the full object.</p>
<p>The &quot;print_to&quot; parameter is respected as specified in the &quot;HTML::Template&quot; documentation.</p> <h3>set_output_filter</h3>
<p>Called with a reference to a subroutine. Before &quot;output&quot; returns, this subroutine will be called with a scalar reference to the data that would otherwise have been directly returned by &quot;output&quot;. Your filter subroutine can do any modification on the value it wants. For instance, if you want the output to be (almost) valid HTML, you could write:</p>

<pre>  $tmpl-&gt;set_output_filter( sub {
        my $ref = shift;
        $$ref = q{
                &lt;html&gt;
                &lt;head&gt;
                &lt;title&gt;Debugging Output&lt;/title&gt;
                &lt;/head&gt;
                &lt;body bgcolor=&quot;#FFFFFF&quot;&gt;
                &lt;pre&gt;
        } . $$ref . q{
                &lt;/pre&gt;
                &lt;/body&gt;
                &lt;/html&gt;
        }
  });
</pre>
<p>Note that the result may or may not work with &quot;parse&quot;, depending on your filter and the format used by your dumper.</p> <h3>parse</h3>
<p>Called with the data that was returned by &quot;output()&quot;. Returns a hashref of all the parameters.</p>
<p>This can also be called as a class method, in which case it can take a second parameter containing the data format that the first parameter is in. This second parameter has the same rules applied to it as &quot;set_output_format()&quot;.</p> <h2>WRITING NEW FORMATTERS</h2>
<p>Formaters must inheirt from &quot;HTML::Template::Dumper::Format&quot;. There are two methods that need to be overridden.</p> <h3>new</h3>
<p>Not called with anything. Returns a blessed reference. The default implementation blesses a scalar reference in order to save a little memory. This should be sufficient for most formatters, but you can always override this method if you need it.</p> <h3>dump</h3>
<p>All formatters must override this method.</p>
<p>It is called with a single reference which is formatted and returned.</p> <h3>parse</h3>
<p>All formaters must override this method.</p>
<p>It is called with a single scalar that holds the complete data returned by this formatter's &quot;dump&quot; method. It returns a hashref of all the parameters held in that dump.</p> <h2>BUGS</h2>
<p>Yes.</p> <h2>AUTHOR</h2>
<pre>  Timm Murray &lt;tmurray@agronomy.org&gt;
  http://www.agronomy.org
  CPAN ID: TMURRAY
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2003, American Society of Agronomy. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<p>a) the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version, or</p>
<p>b) the &quot;Artistic License&quot; which comes with Perl.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1). <b>HTML::Template</b>(3). <b>Data::Dumper</b>(3). <b><a href="/docs/linux/man/3-yaml/">YAML</a></b>(3).</p>
