---
title: "SQL::Dialects::Role(3)"
name: "sql-dialects-role"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-dialects-role/"
description: "SQL::Dialects::Role – The role of being a SQL::Dialect"
---

<p>SQL::Dialects::Role – The role of being a SQL::Dialect</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::SQL::Dialect;
    use SQL::Dialects::Role;
    sub get_config {
        return &lt;&lt;CONFIG;
    [SECTION]
    item1
    item2
    [ANOTHER SECTION]
    item1
    item2
    CONFIG
    }</code></pre><h2>DESCRIPTION</h2>
<p>This adds the role of being a SQL::Dialect to your class.</p> <h3>Requirements</h3>
<p>You must implement...</p>
<p><i>get_config</i></p>

<pre>    my $config = $class-&gt;get_config;
</pre>
<p>Returns information about the dialect in an INI-like format.</p> <h3>Implements</h3>
<p>The role implements...</p>
<p><i>get_config_as_hash</i></p>

<pre>    my $config = $class-&gt;get_config_as_hash;
</pre>
<p>Returns the data represented in <b>get_config()</b> as a hash ref.</p>
<p>Items will be upper-cased, sections will be lower-cased.</p>
<p>The example in the SYNOPSIS would come back as...</p>

<pre>    {
        section =&gt; {
            ITEM1       =&gt; 1,
            ITEM2       =&gt; 2,
        },
        another_section =&gt; {
            ITEM1       =&gt; 1,
            ITEM2       =&gt; 2,
        }
   }
</pre> <h2>AUTHOR &amp; COPYRIGHT</h2>
<pre> This module is
 copyright (c), 2009 by Michael G. Schwern
 copyright (c), 2009-2020 by Jens Rehsack.
 All rights reserved.
</pre>
<p>The module may be freely distributed under the same terms as Perl itself using either the &quot;GPL License&quot; or the &quot;Artistic License&quot; as specified in the Perl README file.</p>
<p>Jeff can be reached at: jzuckerATcpan.org Jens can be reached at: rehsackATcpan.org or via dbi-devATperl.org</p> <h2>SEE ALSO</h2>
<p>&quot;<b>dialect()</b>&quot; in SQL::Parser</p>
