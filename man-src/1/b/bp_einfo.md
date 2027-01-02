---
title: "bp_einfo(1)"
name: "bp_einfo"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_einfo/"
description: "bp_einfo – Query einfo to find all available databases or information about a specific database (field information or links to other NCBI databases)."
---

<p>bp_einfo – Query einfo to find all available databases or information about a specific database (field information or links to other NCBI databases).</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code> bp_einfo [-d database] [-f Field Code] [-l Link Name] [-o outfile]</code></pre><h2>DESCRIPTION</h2>
<p>Command line options:</p>

<pre>  -e/--email
        Valid email (required by NCBI policy)
  -d/--db/--database
        NCBI database to query
        (default = none, which shows available databases)
  -f/--field
        print out information about a specific field code
        (default = none)
  -l/--link
        print out information about a specific link name
        (default = none)
  -o/--out
        outfile
        (default = STDOUT)
  -h/--help
        show this documentation
  -a/api_key
        NCBI API key (recommended)
</pre>
<p>As per NCBI's policy regarding eutils access, a valid email is required. This is not enforced here (if one is provided you will get a standard warning), but don't be surprised if this doesn't work after June 1, 2010 unless one is supplied.</p>
<p>If -d is not specified, field and link arguments are ignored and all available databases are printed instead.</p>
<p>If either link names or field codes (or both) are specified, nothing else is printed out (only the info requested). You can specify as many fields and/or links as you want by using multiple -f/-l &lt;ARG&gt; on the command line.</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org               - General discussion
  https://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i> rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-eutilities/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Fields &lt;cjfields@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2009-2012 by Chris Fields.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
