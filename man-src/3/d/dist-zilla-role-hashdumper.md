---
title: "Dist::Zilla::Role::HashDumper(3)"
name: "dist-zilla-role-hashdumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-hashdumper/"
description: "Dist::Zilla::Role::HashDumper – Dump selected hash keys as a string"
---

<p>Dist::Zilla::Role::HashDumper – Dump selected hash keys as a string</p> <h2>VERSION</h2>
<p>This document describes version 4.13 of Dist::Zilla::Role::HashDumper, released December 17, 2017 as part of Dist-Zilla-Plugins-CJM version 6.000.</p> <h2>DESCRIPTION</h2>
<p>Plugins implementing HashDumper may call their own &quot;extract_keys&quot; method to extract selected keys from a hash and return a string suitable for injecting into Perl code. They may also call the &quot;hash_as_string&quot; method to do the same for an entire hash.</p> <h2>METHODS</h2> <h3>extract_keys</h3>
<pre>  my $string = $plugin-&gt;extract_keys($name, \%hash, @keys);
  eval &quot;%new_hash = ($string);&quot;;
</pre>
<p>This combines &quot;extract_keys_as_hash&quot; and &quot;hash_as_string&quot;. It constructs a string of properly quoted keys and values from selected keys in a hash. (Note that &quot;\%hash&quot; is a reference, but @keys is not.) The $name is used only in a log_debug message.</p>
<p>If any key has no value (or its value is an empty hash or array ref) it will be omitted from the list. If all keys are omitted, the empty string is returned. Otherwise, the result always ends with a comma.</p> <h3>extract_keys_as_hash</h3>
<pre>  my $hashref = $plugin-&gt;extract_keys_as_hash($name, \%hash, @keys);
</pre>
<p>This constructs a hashref from from selected keys in a hash. (Note that &quot;\%hash&quot; is a reference, but @keys is not.) The $name is used only in a log_debug message.</p>
<p>If any key has no value (or its value is an empty hash or array ref) it will be omitted from the new hashref. If all keys are omitted, an empty hashref is returned.</p> <h3>hash_as_string</h3>
<pre>  my $string = $plugin-&gt;hash_as_string(\%hash);
  eval &quot;%new_hash = ($string);&quot;;
</pre>
<p>This constructs a string of properly quoted keys and values from a hash. If the hash is empty, the empty string will be returned. Otherwise, the result always ends with a comma.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Dist::Zilla::Role::HashDumper requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Data::Dumper.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Dist-Zilla-Plugins-CJM AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Dist-Zilla-Plugins-CJM&gt;.</p>
<p>You can follow or contribute to Dist-Zilla-Plugins-CJM's development at &lt;https://github.com/madsen/dist-zilla-plugins-cjm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
