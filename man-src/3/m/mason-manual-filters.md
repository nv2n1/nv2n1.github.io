---
title: "Mason::Manual::Filters(3)"
name: "mason-manual-filters"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-filters/"
description: "Mason::Manual::Filters – Content filters in Mason"
---

<p>Mason::Manual::Filters – Content filters in Mason</p> <h2>DESCRIPTION</h2>
<p>Filters can be used to process portions of content in a component.</p>
<p>A set of filters comes built-in with Mason - see Mason::Filters::Standard. Others will be available on CPAN, and it is easy to create your own.</p> <h2>INVOKING</h2> <h3>Block invocation</h3>
<p>Here's the standard way of invoking a filter:</p>

<pre>   % $.Trim {{
     This string will be trimmed
   % }}  # end Trim
</pre>
<p>A double open brace (&quot;{{&quot;) at the end of a &quot;%-line&quot; denotes a filter call. The filtered content begins just afterwards and ends at the &quot;}}&quot;. Both &quot;{{&quot; and &quot;}}&quot; may be followed by a comment.</p>
<p>The expression &quot;$.Trim&quot;, aka &quot;$self-&gt;Trim&quot;, is a method call on the component object which returns a filter. In general everything before the &quot;{{&quot; is evaluated and is expected to return a filter or list of filters.</p>
<p>By convention, and to avoid name clashes with other component methods, filters use CamelCase rather than traditional underscore names.</p>
<p>Filters can take arguments:</p>

<pre>   % $.Repeat(3) {{
     There's no place like home.
   % }}
     ==&gt;  There's no place like home.
          There's no place like home.
          There's no place like home.
</pre>
<p>Since the expression &quot;$.Repeat(3)&quot; returns a filter, it can be curried:</p>

<pre>   % my $repeat_three = $.Repeat(3);
   % $repeat_three {{
     There's no place like home.
   % }}
</pre>
<p>You can create one-off filters with anonymous subroutines. The subroutine receives the content in both $_[0] and $_, and should return the filtered content.</p>

<pre>   % sub { reverse($_[0]) } {{
     Hello
   % }}
     ==&gt; olleH
   % sub { s/ //g; $_[0] } {{
     A bunch of words
   % }}
     ==&gt; Abunchofwords
</pre>
<p>Filters can be nested, with separate lines:</p>

<pre>   % $.Trim {{
   %   sub { uc($_[0]) } {{
     This string will be trimmed and uppercased
   %   }}
   % }}
</pre>
<p>or on a single line:</p>

<pre>   % $.Trim, sub { uc($_[0]) } {{
     This will be trimmed and uppercased
   % }}
</pre>
<p>Multiple filters within the same tag are applied, intuitively, in reverse order with the last one being innermost. e.g. in this block</p>

<pre>   % my $i = 1;
   % $.Repeat(3), $.Cache($key, '1 hour') {{
     &lt;% $i++ %&gt;
   % }}
      =&gt; 1 1 1
</pre>
<p>the output of &quot;&lt;% $i++ %&gt;&quot; is cached, and then repeated three times, whereas in this block</p>

<pre>   % my $i = 1;
   % $.Cache($key, '1 hour'), $.Repeat(3) {{
     &lt;% $i++ %&gt;
   % }}
      =&gt; 1 2 3
</pre>
<p>&quot;&lt;% $i++ %&gt;&quot; is executed and output three times, and then the whole thing cached.</p> <h3>Pipe invocation</h3>
<p>Filters can also appear in a limited way inside a regular &quot;&lt;% %&gt;&quot; tag:</p>

<pre>    &lt;% $content | NoBlankLines,Trim %&gt;
</pre>
<p>The filter list appears after a &lt;&lt; | &gt;&gt; character and must contain one or more comma-separated names. The names are treated as methods on the current component class. With this syntax you cannot use anonymous subroutines or variables as filters, or pass arguments to filters. However in a pinch you can define local filter methods to get around this, e.g.</p>

<pre>    &lt;%class&gt;
    method Repeat3 { $.Repeat(3); }
    &lt;/%class&gt;
    ...
    &lt;% $message_body | Repeat3 %&gt;
</pre>
<p>For consistency with other syntax, multiple names are applied in reverse order with the rightmost applied first.</p>
<p>One common use of this form is to escape HTML strings in web content, using the &quot;H&quot; filter in Mason::Plugin::HTMLFilters:</p>

<pre>    &lt;% $message_body | H %&gt;
</pre> <h3>Default filters</h3>
<p>Mason::Plugin::DefaultFilter allows you to define default filters that will automatically apply to all substitution tags. It is analagous to HTML::Mason's default_escape_flags setting.</p> <h3>Manual invocation</h3>
<p>$m-&gt;filter can be used to manually apply filter(s) to a string. It returns the filtered output. e.g.</p>

<pre>    &lt;%init&gt;
    ...
    my $filtered_string = $m-&gt;filter($.Trim, $.NoBlankLines, $string);
    &lt;/%init&gt;
</pre> <h2>CREATING A FILTER</h2> <h3>Package and naming</h3>
<p>By convention, filters are placed in roles so that they can be composed into Mason::Component or a subclass thereof. Take a look at Mason::Filters::Standard for an example.</p>
<p>Also by convention, filters use CamelCase rather than traditional underscore_separated naming. Filter methods have to coexist with other methods in the Mason::Component namespace, so have to be distinguishable somehow, and we thought this was preferable to a &quot;filter_&quot; prefix or suffix. Of course, you are free to choose your own convention, but you should expect this naming in the standard filters at least.</p>
<p>Here's a filter package that implements two filters, &quot;Upper&quot; and &quot;Lower&quot;:</p>

<pre>    package MyApp::Filters;
    use Mason::PluginRole;
    
    method Upper () {
        return sub { uc($_[0]) }
    }
    
    method Lower () {
        return sub { lc($_[0]) }
    }
    
    1;
</pre>
<p>To use these in a component:</p>

<pre>    &lt;%class&gt;
    with 'MyApp::Filters';
    &lt;/%class&gt; 
    % $.Upper {{
    ...
    % }}
</pre>
<p>Or if you want them available to all components, put them in &quot;Base.mp&quot; at the top of your component hierarchy, or in your application's &quot;Mason::Component&quot; subclass.</p> <h3>Simple vs. dynamic filters</h3>
<p>A <i>simple filter</i> is a code ref which takes a string (via either $_[0] and $_) and returns the output. Your filter method should return this code ref. e.g.</p>

<pre>    # Uses $_[0]
    method Upper () {
        return sub { uc($_[0]) };
    }
    # Uses $_
    method Rot13 () {
        return sub { tr/a-zA-Z/n-za-mN-ZA-M/; $_ };
    }
</pre>
<p>A <i>dynamic filter</i> is an object of class &quot;Mason::DynamicFilter&quot;. It contains a code ref which takes a <i>yield block</i> and returns the output. A yield block is a zero-argument code ref that returns a content string. e.g. this is functionally identical to the above:</p>

<pre>    method Rot13 () {
        return Mason::DynamicFilter-&gt;new(
            filter =&gt; sub {
                my $yield = $_[0];
                my $text = $yield-&gt;();
                $text =~ tr/a-zA-Z/n-za-mN-ZA-M/;
                return $text;
            }
        );
    }
</pre>
<p>The dynamic filter obviously doesn't buy you anything in this case, and for the majority of filters they are unneeded. The real power of dynamic filters is that they can choose if and when to execute the yield block. For example, here is an implementation (slightly expanded for explanatory purposes) of the &quot;Cache&quot; filter in Mason::Plugin::Cache:</p>

<pre>    method Cache ( $key, $set_options ) {
        return Mason::DynamicFilter-&gt;new(
            filter =&gt; sub {
                my $yield = $_[0];
                my $cache = $self-&gt;cache;
                my $output = $cache-&gt;get( $key );
                if (!$output) {
                    $output = $yield-&gt;();
                    $cache-&gt;set( $key, $output, $set_options );
                }
                return $output;
            }
        );
    }
</pre>
<p>Notice that we call &quot;$cache-&gt;get&quot; first, and return the output immediately if it is in the cache. Only on a cache miss do we actually execute the (presumably expensive) yield block.</p>
<p>&quot;Defer&quot; and &quot;Repeat&quot; are two other examples of dynamic filters. See Mason::Filters::Standard for their implementations.</p> <h3>&lt;%filter&gt; block</h3>
<p>You can use the &quot;&lt;%filter&gt;&quot; block to define filters that output content. It works just like a &quot;&lt;%method&gt;&quot; block, except that you can call &quot;$yield-&gt;()&quot; to generate the original content. e.g.</p>

<pre>    &lt;%filter Item ($class)&gt;
    &lt;li class=&quot;&lt;% $class %&gt;&quot;&gt;&lt;% $yield-&gt;() %&gt;&lt;/li&gt;
    &lt;/%filter&gt;
    % $.Item('std') {{
      First
    % }}
    % $.Item('std') {{
      Second
    % }}
</pre>
<p>generates</p>

<pre>    &lt;li class=&quot;std&quot;&gt;
      First
    &lt;/li&gt;
    &lt;li class=&quot;std&quot;&gt;
      Second
    &lt;/li&gt;
</pre> <h2>SEE ALSO</h2>
<p>Mason::Filters::Standard, Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
