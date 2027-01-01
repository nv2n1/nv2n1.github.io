---
title: "CGI::Expand(3)"
name: "cgi-expand"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-expand/"
description: "CGI::Expand – convert flat hash to nested data using TT2's dot convention"
---

<p>CGI::Expand – convert flat hash to nested data using TT2's dot convention</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Expand ();
    use CGI; # or Apache::Request, etc.
    $args = CGI::Expand-&gt;expand_cgi( CGI-&gt;new('a.0=3&amp;a.2=4&amp;b.c.0=x') );</code></pre><p>Or, as an imported function for convenience:</p><pre><code>    use CGI::Expand;
    use CGI; # or Apache::Request, etc.
    $args = expand_cgi( CGI-&gt;new('a.0=3&amp;a.2=4&amp;b.c.0=x') );
    # $args = { a =&gt; [3,undef,4], b =&gt; { c =&gt; ['x'] }, }
    # Or to catch exceptions:
    eval {
        $args = expand_cgi( CGI-&gt;new('a.0=3&amp;a.2=4&amp;b.c.0=x') );
    } or log_and_exit( $@ );
    #-----
    use CGI::Expand qw(expand_hash);
    $args = expand_hash({'a.0'=&gt;77}); # $args = { a =&gt; [ 77 ] }</code></pre><h2>DESCRIPTION</h2>
<p>Converts a CGI query into structured data using a dotted name convention similar to TT2.</p>
<p>&quot;expand_cgi&quot; works with CGI.pm, Apache::Request or anything with an appropriate &quot;param&quot; method. Or you can use &quot;expand_hash&quot; directly.</p>
<p>If you prefer to use a different flattening convention then CGI::Expand can be subclassed.</p> <h2>MOTIVATION</h2>
<p>The Common Gateway Interface restricts parameters to name=value pairs, but often we'd like to use more structured data. This module uses a name encoding convention to rebuild a hash of hashes, arrays and values. Arrays can either be indexed explicitly or from CGI's multi-valued parameter handling.</p>
<p>The generic nature of this process means that the core components of your system can remain CGI ignorant and operate on structured data. Better for modularity, better for testing.</p> <h2>DOT CONVENTION</h2>
<p>The key-value pair &quot;a.b.1=hi&quot; expands to the perl structure:</p>

<pre>  { a =&gt; { b =&gt; [ undef, &quot;hi&quot; ] }
</pre>
<p>The key (&quot;a.b.1&quot;) specifies the location at which the value (&quot;hi&quot;) is stored. The key is split on '.' characters, the first segment (&quot;a&quot;) is a key in the top level hash, subsequent segments may be keys in sub-hashes or indices in sub-arrays. Integer segments are treated as array indices, others as hash keys.</p>
<p>Array size is limited to 100 by default. The limit can be altered by subclassing or using the deprecated $Max_Array package variable. See below.</p>
<p>The backslash '\' escapes the next character in cgi parameter names allowing '.' , '\' and digits in hash keys. The escaping '\' is removed. Values are not altered.</p> <h3>Key-Value Examples</h3>
<pre>  # HoHoL
  a.b.1=hi ---&gt; { a =&gt; { b =&gt; [ undef, &quot;hi&quot; ] }
  # HoLoH
  a.1.b=hi ---&gt; { a =&gt; [ undef, { b =&gt; &quot;hi&quot; } ] }
  # top level always a hash
  9.0=hi   ---&gt; { &quot;9&quot; =&gt; [ &quot;hi&quot; ] }
  # can backslash escape to treat digits hash as keys
  a.\0=hi     ---&gt; { &quot;a&quot; =&gt; { 0 =&gt; &quot;hi&quot;} }
  # or to put . and \ literals in keys
  a\\b\.c=hi  ---  { 'a\\b\.c' =&gt; &quot;hi&quot; }
</pre> <h2>METHODS / FUNCTIONS</h2>
<p>The routines listed below are all methods, but can be imported to be called as functions. In other words, you can call &quot;CGI::Expand-&gt;expand_hash(...)&quot; or you can import &quot;expand_hash&quot; and then call expand_hash(...) without using method invocation syntax.</p>
<p>&quot;expand_cgi&quot; is exported by default. &quot;expand_hash&quot; and &quot;collapse_hash&quot; are exported upon request.</p>
<dl> 
<dt>expand_cgi</dt> 
<dd> <pre>    my $deep_hash = expand_cgi ( $CGI_object_or_similar );
    </pre> <p>Takes a CGI object and returns a hashref for the expanded data structure (or dies, see &quot;EXCEPTIONS&quot;).</p> <p>Wrapper around expand_hash that uses the &quot;param&quot; method of the CGI object to collect the names and values.</p> <p>Handles multivalued parameters as array refs (although they can't be mixed with indexed arrays and will have an undefined ordering).</p>  <pre>    $query = 'a.0=3&amp;a.2=4&amp;b.c.0=x&amp;c.0=2&amp;c.1=3&amp;d=&amp;e=1&amp;e=2';
    $args = expand_cgi( CGI-&gt;new($query) );
    # result:
    # $args = {
    #   a =&gt; [3,undef,4],
    #   b =&gt; { c =&gt; ['x'] },
    #   c =&gt; ['2','3'],
    #   d =&gt; '',
    #   e =&gt; ['1','2'], # order depends on CGI/etc
    # };
    </pre> </dd> 
<dt>expand_hash</dt> 
<dd> <pre>    my $deep_hash = expand_hash( $flat_hash );
    </pre> <p>Expands the keys of the parameter hash according to the dot convention (or dies, see &quot;EXCEPTIONS&quot;).</p>  <pre>    $args = expand_hash({ 'a.b.1' =&gt; [1,2] });
    # $args = { a =&gt; { b =&gt; [undef, [1,2] ] } }
    </pre> </dd> 
<dt>collapse_hash</dt> 
<dd> <pre>    my $flat_hash = collapse_hash( $deep_hash );
    </pre> <p>The inverse of expand_hash. Converts the $deep_hash data structure back into a flat hash.</p>  <pre>    $flat = collapse_hash({ a =&gt; { b =&gt; [undef, [1,2] ] } });
    # $flat = { 'a.b.1.0' =&gt; 1, 'a.b.1.1' =&gt; 2 }
    </pre> </dd>
</dl> <h2>EXCEPTIONS</h2>
<p><b>WARNING</b>: The <i>users</i> of your site can cause these exceptions so you must decide how they are handled (possibly by letting the process die).</p>
<dl> 
<dt>&quot;CGI param array limit exceeded...&quot;</dt> 
<dd>If an array index exceeds the array limit (default: 100) then an exception is thrown.</dd> 
<dt>&quot;CGI param clash for...&quot;</dt> 
<dd>A cgi query like &quot;a=1&amp;a.b=1&quot; would require the value of $args-&gt;{a} to be both 1 and { b =&gt; 1 }. Such type inconsistencies are reported as exceptions. (See test.pl for for examples)</dd>
</dl> <h2>SUBCLASSING</h2>
<p>Subclassing in now the preferred way to change the behaviour and defaults. (Previously package variables were used, see test.pl).</p>
<p>The methods which may be overridden by subclasses are separator, max_array, split_name and join_name.</p>
<dl> 
<dt>max_array</dt> 
<dd> <pre>    $subclass-&gt;max_Array;
    </pre> <p>The limit for the array size, defaults to 100. The value 0 can be used to disable the use of arrays, everthing is a hash key.</p> </dd> 
<dt>separator</dt> 
<dd> <pre>    $subclass-&gt;separator;
    </pre> <p>Returns the separator characters used to split the keys of the flat hash. The default is '.' but multiple characters are allowed. The default join will use the first character.</p> <p>If there is no separator then '\' escaping does not occur. This is for use with split_name and join_name below.</p> </dd> 
<dt>split_name</dt> 
<dd> <pre>    my @segments = $subclass-&gt;split_name($name);
    </pre> <p>The split_name method must break $name in to key segments for the nested data structure. The default version just splits on the separator characters with a bit of fiddling to handle escaping.</p> </dd> 
<dt>join_name</dt> 
<dd> <pre>    my $name = $subclass-&gt;join_name(@segments);
    </pre> <p>The inverse of split_name, joins the segments back to the key for the flat hash. The default version uses the first character of the string returned by the separator method.</p> </dd>
</dl> <h2>DEPRECATIONS</h2>
<p>$CGI::Expand::Separator and $CGI::Expand::Max_Array are deprecated. They still work for now but emit a warning (supressed with $CGI::Expand::BackCompat = 1)</p>
<p>Using the functions by their fully qualified names ceased to work at around version 1.04. They're now class methods so just replace the last :: with -&gt;.</p> <h2>LIMITATIONS</h2>
<p>The top level is always a hash. Consequently, any digit only names will be keys in this hash rather than array indices.</p>
<p>Image inputs with name.x, name.y coordinates are ignored as they will class with the value for name.</p> <h2>TODO</h2>
<p>Thing about ways to keep $cgi and the expanded version in sync</p>
<p>Glob style parameters (with SCALAR, ARRAY and HASH slots) would resolve the type clashes, probably no fun to use. Look at using Template::Plugin::StringTree to avoid path clashes</p> <h2>SEE ALSO</h2>
<ul> <li>HTTP::Rollup - Replaces CGI.pm completely, no list ordering.</li> <li>CGI::State - Tied to CGI.pm, unclear error checking</li> <li>Template::Plugin::StringTree</li> <li>Hash::Flatten - Pick your delimiters</li> <li>http://template-toolkit.org/pipermail/templates/2002-January/002368.html</li> <li>There's a tiny and beautiful reduce solution somewhere on perlmonks.</li>
</ul> <h2>AUTHOR</h2>
<p>Brad Bowman &lt;cgi-expand@bereft.net&gt;</p>
<p>Pod corrections: Ricardo Signes</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2013, Brad Bowman.</p> <h2>LICENSE</h2>
<p>CGI::Expand is free software; you can redistribute it and/or modify it under the terms of either:</p>
<p>a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or</p>
<p>b) the &quot;Artistic License&quot; which comes with Perl.</p>
<p>For more details, see the full text of the licenses at &lt;http://www.perlfoundation.org/artistic_license_1_0&gt;, and &lt;http://www.gnu.org/licenses/gpl-1.0.html&gt;.</p>
