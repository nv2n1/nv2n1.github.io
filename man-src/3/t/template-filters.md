---
title: "Template::Filters(3)"
name: "template-filters"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-filters/"
description: "Template::Filters – Post-processing filters for template blocks"
---

<p>Template::Filters – Post-processing filters for template blocks</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Filters;
    $filters = Template::Filters-&gt;new(\%config);
    ($filter, $error) = $filters-&gt;fetch($name, \@args, $context);
    if ($filter) {
        print &amp;$filter("some text");
    }
    else {
        print "Could not fetch $name filter: $error\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Filters&quot; module implements a provider for creating subroutines that implement the standard filters. Additional custom filters may be provided via the FILTERS configuration option.</p> <h2>METHODS</h2> <h3>new(\%params)</h3>
<p>Constructor method which instantiates and returns a reference to a &quot;Template::Filters&quot; object. A reference to a hash array of configuration items may be passed as a parameter. These are described below.</p>

<pre>    my $filters = Template::Filters-&gt;new({
        FILTERS =&gt; { ... },
    });
    my $template = Template-&gt;new({
        LOAD_FILTERS =&gt; [ $filters ],
    });
</pre>
<p>A default &quot;Template::Filters&quot; module is created by the Template module if the LOAD_FILTERS option isn't specified. All configuration parameters are forwarded to the constructor.</p>

<pre>    $template = Template-&gt;new({
        FILTERS =&gt; { ... },
    });
</pre> <h3>fetch($name, \@args, $context)</h3>
<p>Called to request that a filter of a given name be provided. The name of the filter should be specified as the first parameter. This should be one of the standard filters or one specified in the FILTERS configuration hash. The second argument should be a reference to an array containing configuration parameters for the filter. This may be specified as 0, or undef where no parameters are provided. The third argument should be a reference to the current Template::Context object.</p>
<p>The method returns a reference to a filter sub-routine on success. It may also return &quot;(undef, STATUS_DECLINE)&quot; to decline the request, to allow delegation onto other filter providers in the LOAD_FILTERS chain of responsibility. On error, &quot;($error, STATUS_ERROR)&quot; is returned where $error is an error message or Template::Exception object indicating the error that occurred.</p>
<p>When the &quot;TOLERANT&quot; option is set, errors are automatically downgraded to a &quot;STATUS_DECLINE&quot; response.</p> <h3><b>use_html_entities()</b></h3>
<p>This class method can be called to configure the &quot;html_entity&quot; filter to use the HTML::Entities module. An error will be raised if it is not installed on your system.</p>

<pre>    use Template::Filters;
    Template::Filters-&gt;use_html_entities();
</pre> <h3><b>use_apache_util()</b></h3>
<p>This class method can be called to configure the &quot;html_entity&quot; filter to use the Apache::Util module. An error will be raised if it is not installed on your system.</p>

<pre>    use Template::Filters;
    Template::Filters-&gt;use_apache_util();
</pre> <h3><b>use_rfc2732()</b></h3>
<p>This class method can be called to configure the &quot;uri&quot; and &quot;url&quot; filters to use the older RFC2732 standard for matching unsafe characters.</p> <h3><b>use_rfc3986()</b></h3>
<p>This class method can be called to configure the &quot;uri&quot; and &quot;url&quot; filters to use the newer RFC3986 standard for matching unsafe characters.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>The following list summarises the configuration options that can be provided to the &quot;Template::Filters&quot; <b>new()</b> constructor. Please see Template::Manual::Config for further information about each option.</p> <h3>FILTERS</h3>
<p>The FILTERS option can be used to specify custom filters which can then be used with the FILTER directive like any other. These are added to the standard filters which are available by default.</p>

<pre>    $filters = Template::Filters-&gt;new({
        FILTERS =&gt; {
            'sfilt1' =&gt;   \&amp;static_filter,
            'dfilt1' =&gt; [ \&amp;dynamic_filter_factory, 1 ],
        },
    });
</pre> <h3>TOLERANT</h3>
<p>The TOLERANT flag can be set to indicate that the &quot;Template::Filters&quot; module should ignore any errors and instead return &quot;STATUS_DECLINED&quot;.</p> <h3>DEBUG</h3>
<p>The DEBUG option can be used to enable debugging messages for the Template::Filters module by setting it to include the &quot;DEBUG_FILTERS&quot; value.</p>

<pre>    use Template::Constants qw( :debug );
    my $template = Template-&gt;new({
        DEBUG =&gt; DEBUG_FILTERS | DEBUG_PLUGINS,
    });
</pre> <h2>STANDARD FILTERS</h2>
<p>Please see Template::Manual::Filters for a list of the filters provided with the Template Toolkit, complete with examples of use.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-20202Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Manual::Filters, Template, Template::Context</p>
