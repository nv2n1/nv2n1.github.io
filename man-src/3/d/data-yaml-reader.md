---
title: "Data::YAML::Reader(3)"
name: "data-yaml-reader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-yaml-reader/"
description: "Data::YAML::Reader – Parse YAML created by Data::YAML::Writer"
---

<p>Data::YAML::Reader – Parse YAML created by Data::YAML::Writer</p> <h2>VERSION</h2>
<p>This document describes Data::YAML::Reader version 0.0.7</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::YAML::Reader;
    my $yr = Data::YAML::Reader-&gt;new;
    
    # Read from an array...
    my $from_array = $yr-&gt;read( \@some_array );
    
    # ...an open file handle...
    my $from_handle = $yr-&gt;read( $some_file );
    
    # ...a string containing YAML...
    my $from_string = $yr-&gt;read( $some_string );
    
    # ...or a closure
    my $from_code = $yr-&gt;read( sub { return get_next_line() } );</code></pre><h2>DESCRIPTION</h2>
<p>In the spirit of YAML::Tiny this is a lightweight, dependency-free YAML reader. While &quot;YAML::Tiny&quot; is designed principally for working with configuration files &quot;Data::YAML&quot; concentrates on the transparent round-tripping of YAML serialized Perl data structures.</p>
<p>The syntax accepted by &quot;Data::YAML::Reader&quot; is a subset of YAML. Specifically it is the same subset of YAML that Data::YAML::Writer produces. See Data::YAML for more information.</p> <h2>INTERFACE</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates and returns an empty &quot;Data::YAML::Reader&quot; object. No options may be passed.</dd> 
<dt>&quot;read( $source )&quot;</dt> 
<dd>Read YAML and return the data structure it represents. The YAML data may be supplied by a</dd>
</dl> <ul> <li>scalar string containing YAML source</li> <li>the handle of an open file</li> <li>a reference to an array of lines</li> <li>a code reference</li>
</ul> <p>In the case of a code reference a subroutine (most likely a closure) that returns successive lines of YAML must be supplied. Lines should have no trailing newline. When the YAML is exhausted the subroutine must return undef.</p>
<p>Returns the data structure (specifically either a scalar, hash ref or array ref) that results from decoding the YAML.</p> <dl> 
<dt>&quot;get_raw&quot;</dt> 
<dd>Return the raw YAML source from the most recent &quot;read&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;data-yaml@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>YAML::Tiny, YAML, YAML::Syck, Config::Tiny, CSS::Tiny</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p>
<p>Adam Kennedy wrote YAML::Tiny which provided the template and many of the YAML matching regular expressions for this module.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
