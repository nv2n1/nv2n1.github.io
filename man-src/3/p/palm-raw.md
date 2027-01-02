---
title: "Palm::Raw(3)"
name: "palm-raw"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-raw/"
description: "Palm::Raw – Handler for \"raw\" Palm databases"
---

<p>Palm::Raw – Handler for &quot;raw&quot; Palm databases</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::Raw, released March 7, 2015 as part of Palm-PDB version 1.400.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Palm::Raw;</code></pre><p>For standalone programs.</p><pre><code>    use Palm::Raw();
    @ISA = qw( Palm::Raw );</code></pre><p>For Palm::PDB helper modules.</p><h2>DESCRIPTION</h2>
<p>The Raw PDB handler is a helper class for the Palm::PDB package. It is intended as a generic handler for any database, or as a fallback default handler.</p>
<p>If you have a standalone program and want it to be able to parse any type of database, use</p>

<pre>    use Palm::Raw;
</pre>
<p>If you are using Palm::Raw as a parent class for your own database handler, use</p>

<pre>    use Palm::Raw();
</pre>
<p>If you omit the parentheses, Palm::Raw will register itself as the default handler for all databases, which is probably not what you want.</p>
<p>The Raw handler does no processing on the database whatsoever. The AppInfo block, sort block, records and resources are simply strings, raw data from the database.</p>
<p>By default, the Raw handler only handles record databases (.pdb files). If you want it to handle resource databases (.prc files) as well, you need to call</p>

<pre>    &amp;Palm::PDB::RegisterPRCHandlers(&quot;Palm::Raw&quot;, &quot;&quot;);
</pre>
<p>in your script.</p> <h3>AppInfo block</h3>
<pre>    $pdb-&gt;{appinfo}
</pre>
<p>This is a scalar, the raw data of the AppInfo block.</p> <h3>Sort block</h3>
<pre>    $pdb-&gt;{sort}
</pre>
<p>This is a scalar, the raw data of the sort block.</p> <h3>Records</h3>
<pre>    @{$pdb-&gt;{records}Z&lt;&gt;};
</pre>
<p>Each element in the &quot;records&quot; array is a reference-to-hash. In addition to the standard keys (&quot;attributes&quot;, &quot;category&quot;, and &quot;id&quot;), this hash contains the key &quot;data&quot;; its value is a string with the raw record data.</p> <h3>Resources</h3>
<pre>    @{$pdb-&gt;{resources}Z&lt;&gt;};
</pre>
<p>Each element in the &quot;resources&quot; array is a reference-to-hash. In addition to the standard keys (&quot;type&quot; and &quot;id&quot;), it contains the key &quot;data&quot;; its value is a string with the raw resource data.</p> <h2>SEE ALSO</h2>
<p>Palm::PDB</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::Raw requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHORS</h2>
<p>Andrew Arensburger &quot;&lt;arensb AT ooblick.com&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm-PDB AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm-PDB&gt;.</p>
<p>You can follow or contribute to Palm-PDB's development at &lt;https://github.com/madsen/Palm-PDB&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Andrew Arensburger.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
