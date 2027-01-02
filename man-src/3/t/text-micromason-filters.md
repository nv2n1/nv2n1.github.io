---
title: "Text::MicroMason::Filters(3)"
name: "text-micromason-filters"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-filters/"
description: "Text::MicroMason::Filters – Add Output Filters like \"|h\" and \"|u\""
---

<p>Text::MicroMason::Filters – Add Output Filters like &quot;|h&quot; and &quot;|u&quot;</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason-&gt;new( -Filters );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Enables filtering of template expressions using syntax similar to that available in HTML::Mason v1:</p><pre><code>    &lt;%args&gt; $name &lt;/%args&gt;
    Welcome, &lt;% $name |h %&gt;! 
    &lt;a href="more.masn?name=&lt;% $name |u %&gt;"&gt;Click for More&lt;/a&gt;</code></pre><p>You can set default filters, and shut them off using the "n" flag:</p><pre><code>    my $mason = Text::MicroMason-&gt;new( -Filters, default_filters =&gt; 'h' );
    &lt;%args&gt; $name &lt;/%args&gt;
    Welcome, &lt;% $name %&gt;!
    &lt;a href="more.masn?name=&lt;% $name |nu %&gt;"&gt;Click for More&lt;/a&gt;</code></pre><p>You can tell MicroMason to always override default filters instead of combining them:</p><pre><code>    my $mason = Text::MicroMason-&gt;new( -Filters, default_filters =&gt; 'h', default_policy =&gt; 'override' );
    &lt;%args&gt; $name &lt;/%args&gt;
    Welcome, &lt;% $name %&gt;!
    &lt;a href="more.masn?name=&lt;% $name |u %&gt;"&gt;Click for More&lt;/a&gt;</code></pre><p>You can define additional filters and stack them:</p><pre><code>    my $mason = Text::MicroMason-&gt;new( -Filters );
    $mason-&gt;filter_functions( myfilter =&gt; \&amp;function );
    $mason-&gt;filter_functions( uc =&gt; sub { return uc( shift ) } );
    &lt;%args&gt; $name &lt;/%args&gt;
    Welcome, &lt;% $name |uc,myfilter %&gt;!</code></pre><h2>DESCRIPTION</h2>
<p>This module enables the filtering of expressions before they are output, using syntax similar to that available in HTML::Mason v1.</p>
<p>Several filter functions come standard with Text::MicroMason. If HTML::Entities available, the &quot;h&quot; filter is set up to do HTML encoding. If URI::Escape is available, the &quot;u&quot; filter is set up to provide URI escaping. If those modules can not be loaded, no error message is produced but the corresponding filter will be unavailable.</p>
<p>The &quot;p&quot; filter is set up to escape non-ascii characters using Perl backslash notation to make them printable. This filter is retained for backwards compatibility, but it is not recommended because it may destroy Unicode or other non-ascii byte streams.</p>
<p>Use &quot;filter_functions()&quot; to define custom filter functions and associate them with filter names.</p>
<p>Attempting to use an unknown filter name will croak with a message stating &quot;No definition for a filter named 'h'&quot;.</p>
<p>When specifying &quot;default_filters()&quot; or using filters in a MicroMason interpolation, there are two ways to specify multiple filters. You can only use one of these techinques in a filter specification, but default filters and inline filters can be specified differently.</p>
<p>Up to 5 single character filters can be combined without delimiters:</p>

<pre>  &lt;% $name |hu %&gt; Apply the &quot;h&quot; and &quot;u&quot; filters in that order.
</pre>
<p>Any number of filter names of any length can be combined with commas and/or spaces:</p>

<pre>  &lt;% $name |u,js uc , h %&gt; Apply the &quot;u&quot;, &quot;js&quot;, &quot;uc&quot;, and &quot;h&quot; filters in that order.
</pre>
<p>If the &quot;n&quot; filter is specified, all previously specified filters (including default filters) are skipped.</p>

<pre>  &lt;% $name |u,h,uc,n,js %&gt; Apply the &quot;js&quot; filter only.
  &lt;% $name |nu %&gt; Skip default filters and apply the &quot;u&quot; filter.
</pre> <h3>Public Methods</h3>
<dl> 
<dt>filter_functions</dt> 
<dd>Gets and sets values from the hash mapping filter flags to functions. <p>If called with no arguments, returns a hash of all available filter flags and functions:</p>  <pre>  %functions = $mason-&gt;filter_functions();
    </pre> <p>If called with a filter flag returns the associated function, or if provided with a reference to an array of flag names returns a list of the functions:</p>  <pre>  $function  = $mason-&gt;filter_functions( $flag );
  @functions = $mason-&gt;filter_functions( \@flags );
    </pre> <p>If called with one or more pairs of filter flags and associated functions, adds them to the hash. (Any filter that might have existed with the same flag name is overwritten.)</p>  <pre>  $mason-&gt;filter_functions( $flag =&gt; $function, ... );
    </pre> </dd>
</dl> <h3>Supported Attributes</h3>
<dl> 
<dt>default_filters</dt> 
<dd>Optional comma-separated string of filter flags to be applied to all output expressions unless overridden by the &quot;n&quot; flag.</dd> 
<dt>default_policy</dt> 
<dd>Optional. Valid values are &quot;combine&quot; and &quot;override&quot;; default is &quot;combine&quot;. This attribute specifies what happens when both default_filters and inline filters are provided. <p>If &quot;default_policy&quot; is &quot;combine&quot; (the default), then both default filters and inline filters are applied (in that order). If &quot;default_policy&quot; is &quot;override&quot;, default filters are only applied when no inline filters are specified.</p> <p>&quot;combine&quot; is the default for backwards compatibility purposes, but new uses of the module probably want to use &quot;override&quot; instead.</p> </dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>assemble()</b></dt> 
<dd>This method goes through the lexed template tokens looking for uses of filter flags, which it then rewrites as appropriate method calls before passing the tokens on to the superclass.</dd> 
<dt>parse_filters</dt> 
<dd>Parses one or more strings containing any number of filter flags and returns a list of flags to be used.  <pre>  @flags = $mason-&gt;parse_filters( @filter_strings );
    </pre> <p>Flags should be separated by commas, except that the commas may be omitted when using a combination of single-letter flags. Flags are applied from left to right. Any use of the &quot;n&quot; flag wipes out all flags defined to the left of it.</p> </dd> 
<dt>get_filter_functions</dt> 
<dd>Accepts filter flags or function references and returns a list of the corresponding functions. Dies if an unknown filter flag is used.  <pre>  @functions = $mason-&gt;get_filter_functions( @flags_or_functions );
    </pre> </dd> 
<dt>filter</dt> 
<dd>Applies one or more filters to the provided content string.  <pre>  $result = $mason-&gt;filter( @flags_or_functions, $content );
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::HTMLMason.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
