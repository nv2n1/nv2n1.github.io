---
title: "Data::YAML(3)"
name: "data-yaml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-yaml/"
description: "Data::YAML – Easy YAML serialisation of Perl data structures"
---

<p>Data::YAML – Easy YAML serialisation of Perl data structures</p> <h2>VERSION</h2>
<p>This document describes Data::YAML version 0.0.7</p> <h2>DESCRIPTION</h2>
<p>In the spirit of YAML::Tiny, Data::YAML::Reader and Data::YAML::Writer provide lightweight, dependency-free YAML handling. While &quot;YAML::Tiny&quot; is designed principally for working with configuration files &quot;Data::YAML&quot; concentrates on the transparent round- tripping of YAML serialized Perl data structures.</p>
<p>As an example of why this distinction matters consider that &quot;YAML::Tiny&quot; doesn't handle hashes with keys containing non-printable characters. This is fine for configuration files but likely to cause problems when handling arbitrary Perl data structures. &quot;Data::YAML&quot; handles exotic hash keys correctly.</p>
<p>The syntax accepted by &quot;Data::YAML&quot; is a subset of YAML. Specifically it is the same subset of YAML that Data::YAML::Writer produces. See Data::YAML for more information.</p> <h3>YAML syntax</h3>
<p>Although YAML appears to be a simple language the entire YAML specification is huge. &quot;Data::YAML&quot; implements a small subset of the complete syntax trading completeness for compactness and simplicity. This restricted syntax is known (to me at least) as 'YAMLish'.</p>
<p>These examples demonstrates the full range of supported syntax.</p>
<p>All YAML documents must begin with '---' and end with a line containing '...'.</p>

<pre>    --- Simple scalar
    ...
</pre>
<p>Unprintable characters are represented using standard escapes in double quoted strings.</p>

<pre>    --- &quot;\t\x01\x02\n&quot;
    ...
</pre>
<p>Array and hashes are represented thusly</p>

<pre>    ---
      - &quot;This&quot;
      - &quot;is&quot;
      - &quot;an&quot;
      - &quot;array&quot;
    ...
    ---
      This: is
      a: hash
    ...
</pre>
<p>Structures may nest arbitrarily</p>

<pre>    ---
      -
        name: 'Hash one'
        value: 1
      -
        name: 'Hash two'
        value: 2
    ...
</pre>
<p>Undef is a tilde</p>

<pre>    --- ~
    ...
</pre> <h3>Uses</h3>
<p>Use &quot;Data::YAML&quot; may be used any time you need to freeze and thaw Perl data structures into a human readable format. The output from &quot;Data::YAML::Writer&quot; should be readable by any YAML parser.</p>
<p>&quot;Data::YAML&quot; was originally written to allow machine-readable diagnostic information to be passed from test scripts to TAP::Harness. That means that if you're writing a testing system that needs to output TAP version 13 or later syntax you might find &quot;Data::YAML&quot; useful.</p>
<p>Read more about TAP and YAMLish here: &lt;http://testanything.org/wiki&gt;</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;data-yaml@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
