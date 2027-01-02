---
title: "Tenjin::Context(3)"
name: "tenjin-context"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tenjin-context/"
description: "Tenjin::Context – In charge of managing variables passed to Tenjin templates."
---

<p>Tenjin::Context – In charge of managing variables passed to Tenjin templates.</p> <h2>SYNOPSIS</h2>
<pre><code>        # this module is used internally, but if you insist, it is
        # in charge of the context object:
        # in your templates (unnecessary, for illustration purposes):
        &lt;title&gt;[== $_context-&gt;{title} =]&lt;/title&gt;
        # instead use:
        &lt;title&gt;[== $title =]&lt;/title&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module is in charge of managing Perl variables that are passed to templates upon rendering for direct usage. The context object is simply a hash-ref of key-value pairs, which are made available for templates as &quot;standalone variables&quot; named for each key in the hash-ref.</p>
<p>This module is also in charge of the actual rendering of the templates, or more correctly, for evaluating the Perl code created from the templates, first integrating the context variables to them, and returning the rendered output.</p>
<p>Finally, this module makes the Tenjin utility methods of Tenjin::Util available natively inside templates. See Tenjin::Util for more info.</p> <h2>INTERNAL METHODS</h2> <h3>new( [\%vars] )</h3>
<p>Constructs a new context object, which is basically a hash-ref of key-value pairs which are passed to templates as variables. If a $vars hash-ref is passed to the constructor, it will be augmented into the created object.</p>
<p>To illustrate the context object, suppose it looks like so:</p>

<pre>        {
                scalar          =&gt; 'I am a scalar',
                arrayref        =&gt; [qw/I am an array/],
                hashref =&gt;      { i =&gt; 'am', a =&gt; 'hash-ref' },
        }
</pre>
<p>Then the variables $scalar, $arrayref and $hashref will be available for direct usage inside your templates, and you can dereference the variables normally (i.e. @$arrayref and %$hashref).</p> <h3>evaluate( $script, $template_name )</h3>
<p>This method receives a compiled template and actually performes the evaluation the renders it, then returning the rendered output. If Tenjin is configured to &quot;use strict&quot;, the script will be &quot;eval&quot;ed under &quot;use strict&quot;.</p> <h3>to_func( $script, [$filename] )</h3>
<p>This method receives the script created when reading a template and wraps it in a subroutine, &quot;eval&quot;s it and returns the rendered output. This method is called when compiling the template.</p> <h3><b>_build_decl()</b></h3>
<p>This method is in charge of making all the key-value pairs of the context object available to templates directly by the key names. This is simply done by traversing the key-value pairs of the context object and adding an assignment line between a scalar variable named as the key and its appropriate value.</p> <h2>UTILITY METHODS</h2>
<p>These methods are defined in Tenjin::Util and used here so they are made available natively inside templates. See Tenjin::Util for more information.</p> <h3>_p( $expr )</h3> <h3>_P( $expr )</h3> <h3>escape( $expr )</h3> <h3>escape_xml( $expr )</h3> <h3>unescape_xml( $expr )</h3> <h3>encode_url( $url )</h3> <h3>decode_url( $url )</h3> <h3>checked( $expr )</h3> <h3>selected( $expr )</h3> <h3>disabled( $expr )</h3> <h3>nl2br( $text )</h3> <h3>text2html( $text )</h3> <h3>tagattr( $name, $expr, [$value] )</h3> <h3>tagattrs( %attrs )</h3> <h3>new_cycle( @items )</h3> <h2>SEE ALSO</h2>
<p>Tenjin, Tenjin::Util, Tenjin::Template.</p> <h2>AUTHOR, LICENSE AND COPYRIGHT</h2>
<p>See Tenjin.</p>
