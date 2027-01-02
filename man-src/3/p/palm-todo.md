---
title: "Palm::ToDo(3)"
name: "palm-todo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-todo/"
description: "Palm::ToDo – Handler for Palm ToDo databases"
---

<p>Palm::ToDo – Handler for Palm ToDo databases</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::ToDo, released March 14, 2015 as part of Palm version 1.400.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Palm::ToDo;</code></pre><h2>DESCRIPTION</h2>
<p>The ToDo PDB handler is a helper class for the Palm::PDB package. It parses ToDo databases.</p> <h3>AppInfo block</h3>
<p>The AppInfo block begins with standard category support. See Palm::StdAppInfo for details.</p>
<p>Other fields include:</p>

<pre>    $pdb-&gt;{appinfo}{dirty_appinfo}
    $pdb-&gt;{appinfo}{sortOrder}
</pre>
<p>I don't know what these are.</p> <h3>Sort block</h3>
<pre>    $pdb-&gt;{sort}
</pre>
<p>This is a scalar, the raw data of the sort block.</p> <h3>Records</h3>
<pre>    $record = $pdb-&gt;{records}[N]
    $record-&gt;{due_day}
    $record-&gt;{due_month}
    $record-&gt;{due_year}
</pre>
<p>The due date of the ToDo item. If the item has no due date, these are undefined.</p>

<pre>    $record-&gt;{completed}
</pre>
<p>This is defined and true iff the item has been completed.</p>

<pre>    $record-&gt;{priority}
</pre>
<p>An integer. The priority of the item.</p>

<pre>    $record-&gt;{description}
</pre>
<p>A text string. The description of the item.</p>

<pre>    $record-&gt;{note}
</pre>
<p>A text string. The note attached to the item. Undefined if the item has no note.</p> <h3>new</h3>
<pre>  $pdb = new Palm::ToDo;
</pre>
<p>Create a new PDB, initialized with the various Palm::ToDo fields and an empty record list.</p>
<p>Use this method if you're creating a ToDo PDB from scratch.</p> <h3>new_Record</h3>
<pre>  $record = $pdb-&gt;new_Record;
</pre>
<p>Creates a new ToDo record, with blank values for all of the fields.</p>
<p>&quot;new_Record&quot; does <b>not</b> add the new record to $pdb. For that, you want &quot;$pdb-&gt;append_Record&quot;.</p> <h2>SEE ALSO</h2>
<p>Palm::PDB</p>
<p>Palm::StdAppInfo</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::ToDo requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHORS</h2>
<p>Andrew Arensburger &quot;&lt;arensb AT ooblick.com&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm&gt;.</p>
<p>You can follow or contribute to p5-Palm's development at &lt;https://github.com/madsen/p5-Palm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Andrew Arensburger &amp; Alessandro Zummo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
