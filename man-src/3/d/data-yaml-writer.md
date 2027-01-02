---
title: "Data::YAML::Writer(3)"
name: "data-yaml-writer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-yaml-writer/"
description: "Data::YAML::Writer – Easy YAML serialisation"
---

<p>Data::YAML::Writer – Easy YAML serialisation</p> <h2>VERSION</h2>
<p>This document describes Data::YAML::Writer version 0.0.7</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::YAML::Writer;
    
    my $data = {
        one =&gt; 1,
        two =&gt; 2,
        three =&gt; [ 1, 2, 3 ],
    };
    
    my $yw = Data::YAML::Writer-&gt;new;
    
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
<p>Encodes a scalar, hash reference or array reference as YAML.</p>
<p>In the spirit of YAML::Tiny this is a lightweight, dependency-free YAML writer. While &quot;YAML::Tiny&quot; is designed principally for working with configuration files &quot;Data::YAML&quot; concentrates on the transparent round-tripping of YAML serialized Perl data structures.</p>
<p>The syntax produced by &quot;Data::YAML::Writer&quot; is a subset of YAML. Specifically it is the same subset of YAML that Data::YAML::Reader consumes. See Data::YAML for more information.</p> <h2>INTERFACE</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>The constructor &quot;new&quot; creates and returns an empty &quot;Data::YAML::Writer&quot; object.</dd> 
<dt>&quot;write( $obj, $output )&quot;</dt> 
<dd>Encode a scalar, hash reference or array reference as YAML.  <pre>    my $writer = sub {
        my $line = shift;
        print SOMEFILE &quot;$line\n&quot;;
    };
    
    my $data = {
        one =&gt; 1,
        two =&gt; 2,
        three =&gt; [ 1, 2, 3 ],
    };
    
    my $yw = Data::YAML::Writer-&gt;new;
    $yw-&gt;write( $data, $writer );
    </pre> <p>The  $output  argument may be</p> </dd>
</dl> <ul> <li>a reference to a scalar to append YAML to</li> <li>the handle of an open file</li> <li>a reference to an array into which YAML will be pushed</li> <li>a code reference</li>
</ul> <p>If you supply a code reference the subroutine will be called once for each line of output with the line as its only argument. Passed lines will have no trailing newline.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;data-yaml@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>YAML::Tiny, YAML, YAML::Syck, Config::Tiny, CSS::Tiny</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
