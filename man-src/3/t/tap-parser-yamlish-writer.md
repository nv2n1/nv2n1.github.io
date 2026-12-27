---
title: "TAP::Parser::YAMLish::Writer(3)"
name: "tap-parser-yamlish-writer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-yamlish-writer/"
description: "TAP::Parser::YAMLish::Writer – Write YAMLish data"
---

<p>TAP::Parser::YAMLish::Writer – Write YAMLish data</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    use TAP::Parser::YAMLish::Writer;
    
    my $data = {
        one =&gt; 1,
        two =&gt; 2,
        three =&gt; [ 1, 2, 3 ],
    };
    
    my $yw = TAP::Parser::YAMLish::Writer-&gt;new;
    
    # Write to an array...
    $yw-&gt;write( $data, \@some_array );
    
    # ...an open file handle...
    $yw-&gt;write( $data, $some_file_handle );
    
    # ...a string ...
    $yw-&gt;write( $data, \$some_string );
    
    # ...or a closure
    $yw-&gt;write( $data, sub {
        my $line = shift;
        print "$line\n";
    } );</code></pre><h2>DESCRIPTION</h2>
<p>Encodes a scalar, hash reference or array reference as YAMLish.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre> my $writer = TAP::Parser::YAMLish::Writer-&gt;new;
</pre>
<p>The constructor &quot;new&quot; creates and returns an empty &quot;TAP::Parser::YAMLish::Writer&quot; object.</p> <h3>Instance Methods</h3>
<p><i>&quot;write&quot;</i><i></i></p>

<pre> $writer-&gt;write($obj, $output );
</pre>
<p>Encode a scalar, hash reference or array reference as YAML.</p>

<pre>    my $writer = sub {
        my $line = shift;
        print SOMEFILE &quot;$line\n&quot;;
    };
    
    my $data = {
        one =&gt; 1,
        two =&gt; 2,
        three =&gt; [ 1, 2, 3 ],
    };
    
    my $yw = TAP::Parser::YAMLish::Writer-&gt;new;
    $yw-&gt;write( $data, $writer );
</pre>
<p>The  $output  argument may be:</p>
<ul> <li>a reference to a scalar to append YAML to</li> <li>the handle of an open file</li> <li>a reference to an array into which YAML will be pushed</li> <li>a code reference</li>
</ul>
<p>If you supply a code reference the subroutine will be called once for each line of output with the line as its only argument. Passed lines will have no trailing newline.</p> <h2>AUTHOR</h2>
<p>Andy Armstrong, &lt;andy@hexten.net&gt;</p> <h2>SEE ALSO</h2>
<p>YAML::Tiny, YAML, YAML::Syck, Config::Tiny, CSS::Tiny, &lt;http://use.perl.org/~Alias/journal/29427&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2011 Andy Armstrong.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
