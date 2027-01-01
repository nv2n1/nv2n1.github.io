---
title: "Catmandu::Path::simple(3)"
name: "catmandu-path-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-path-simple/"
description: "Catmandu::Path::simple – The default Catmandu path syntax"
---

<p>Catmandu::Path::simple – The default Catmandu path syntax</p> <h2>SYNOPSIS</h2>
<pre><code>    my $data = {foo =&gt; {bar =&gt; ['first_bar', 'second_bar']}};
    my $path = Catmandu::Path::simple-&gt;new("foo.bar.0");
    my $getter = $path-&gt;getter;
    my $first_bar = $getter-&gt;($data);
    my $updater = $path-&gt;updater(sub { my $str = $_[0]; uc $str });
    $updater-&gt;($data);
    # =&gt; {foo =&gt; {bar =&gt; ['FIRST_BAR', 'second_bar']}}
    # safer version with a type check
    my $updater = $path-&gt;updater(if_string =&gt; sub { my $str = $_[0]; uc $str });</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>path</dt> 
<dd>The string version of the path. Required.</dd>
</dl> <h2>METHODS</h2> <h3>getter</h3>
<p>Returns a coderef that can get the values for the path. The coderef takes the data as argument and returns the matching values as an arrayref.</p>

<pre>    my $path = Catmandu::Path::Simple-&gt;new(path =&gt; '$.foo');
    my $data = {foo =&gt; 'foo', bar =&gt; 'bar'};
    $path-&gt;getter-&gt;($data);
    # =&gt; ['foo']
</pre> <h3>setter</h3>
<p>Returns a coderef that can create the final part of the path and set it's value. In contrast to &quot;creator&quot; this will only set the value if the intermediate path exists. The coderef takes the data as argument and also returns the data.</p>

<pre>    my $path = Catmandu::Path::Simple-&gt;new(path =&gt; '$.foo.$append');
    $path-&gt;creator(value =&gt; 'foo')-&gt;({});
    # =&gt; {foo =&gt; ['foo']}
    $path-&gt;creator(value =&gt; sub { my ($val, $data) = @_; $val // 'foo' })-&gt;({});
    # =&gt; {foo =&gt; ['foo']}
    # calling creator with no value creates a sub that takes the value as an
    # extra argument
    $path-&gt;creator-&gt;({}, 'foo');
    $path-&gt;creator-&gt;({}, sub { my ($val, $data) = @_; $val // 'foo' });
    # =&gt; {foo =&gt; ['foo']}
</pre> <h3>setter(\&amp;callback|$value)</h3>
<p>This is a shortcut for &quot;setter(value =&quot; \&amp;callback|$value)&gt;.</p> <h3>updater(value =&gt; \&amp;callback)</h3>
<p>Returns a coderef that can update the value of an existing path.</p> <h3>updater(if_* =&gt; [\&amp;callback])</h3>
<p>TODO</p> <h3>updater(if =&gt; [\&amp;callback])</h3>
<p>TODO</p> <h3>updater(if_* =&gt; \&amp;callback)</h3>
<p>TODO</p> <h3>updater(if =&gt; \&amp;callback)</h3>
<p>TODO</p> <h3>updater(\&amp;callback)</h3>
<p>This is a shortcut for &quot;updater(value =&quot; \&amp;callback|$value)&gt;.</p> <h3>creator(value =&gt; \&amp;callback|$value)</h3>
<p>Returns a coderef that can create the path and set it's value. In contrast to &quot;setter&quot; this also creates the intermediate path if necessary. The coderef takes the data as argument and also returns the data.</p>

<pre>    my $path = Catmandu::Path::Simple-&gt;new(path =&gt; '$.foo.$append');
    $path-&gt;creator(value =&gt; 'foo')-&gt;({});
    # =&gt; {foo =&gt; ['foo']}
    $path-&gt;creator(value =&gt; sub { my ($val, $data) = @_; $val // 'foo' })-&gt;({});
    # =&gt; {foo =&gt; ['foo']}
    # calling creator with no value creates a sub that takes the value as an
    # extra argument
    $path-&gt;creator-&gt;({}, 'foo');
    $path-&gt;creator-&gt;({}, sub { my ($val, $data) = @_; $val // 'foo' });
    # =&gt; {foo =&gt; ['foo']}
</pre> <h3>creator(\&amp;callback|$value)</h3>
<p>This is a shortcut for &quot;creator(value =&quot; \&amp;callback|$value)&gt;.</p> <h3>deleter</h3>
<p>Returns a coderef that can delete the path. The coderef takes the data as argument and also returns the data.</p>

<pre>    my $path = Catmandu::Path::Simple-&gt;new(path =&gt; '$.foo');
    $path-&gt;deleter-&gt;({foo =&gt; 'foo', bar =&gt; 'bar'});
    # =&gt; {bar =&gt; 'bar'}
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Path.</p>
