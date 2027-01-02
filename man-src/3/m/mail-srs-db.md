---
title: "Mail::SRS::DB(3)"
name: "mail-srs-db"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-srs-db/"
description: "Mail::SRS::DB – A MLDBM based Sender Rewriting Scheme"
---

<p>Mail::SRS::DB – A MLDBM based Sender Rewriting Scheme</p> <h2>SYNOPSIS</h2>
<pre><code>        use Mail::SRS::DB;
        my $srs = new Mail::SRS::DB(
                Database =&gt; '/var/run/srs.db',
                ...
                        );</code></pre><h2>DESCRIPTION</h2>
<p>See Mail::SRS for details of the standard SRS subclass interface. This module provides the methods <b>compile()</b> and <b>parse()</b>.</p>
<p>This module requires one extra parameter to the constructor, a filename for a Berkeley DB_File database.</p> <h2>BUGS</h2>
<p>This code relies on not getting collisions in the cryptographic hash. This can and should be fixed.</p>
<p>The database is not garbage collected.</p> <h2>SEE ALSO</h2>
<p>Mail::SRS</p>
