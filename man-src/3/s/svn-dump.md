---
title: "SVN::Dump(3)"
name: "svn-dump"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-dump/"
description: "SVN::Dump – A Perl interface to Subversion dumps"
---

<p>SVN::Dump – A Perl interface to Subversion dumps</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use SVN::Dump;
    
    my $file = shift;
    my $dump = SVN::Dump-&gt;new( { file =&gt; $file } );
    
    # compute some stats
    my %type;
    my %kind;
    while ( my $record = $dump-&gt;next_record() ) {
        $type{ $record-&gt;type() }++;
        $kind{ $record-&gt;get_header('Node-action') }++
            if $record-&gt;type() eq 'node';
    }
    
    # print the results
    print "Statistics for dump $file:\n",
          "  version:   ", $dump-&gt;version(), "\n",
          "  uuid:      ", $dump-&gt;uuid(), "\n",
          "  revisions: ", $type{revision}, "\n",
          "  nodes:     ", $type{node}, "\n";
    print map { sprintf "  - %-7s: %d\n", $_, $kind{$_} } sort keys %kind;</code></pre><h2>DESCRIPTION</h2>
<p>An SVN::Dump object represents a Subversion dump.</p>
<p>This module follow the semantics used in the reference document (the file <i>notes/fs_dumprestore.txt</i> in the Subversion source tree):</p>
<ul> <li>A dump is a collection of records (SVN::Dump::Record objects).</li> <li>A record is composed of a set of headers (a SVN::Dump::Headers object), a set of properties (a SVN::Dump::Property object) and an optional bloc of text (a SVN::Dump::Text object).</li> <li>Some special records (&quot;delete&quot; records with a &quot;Node-kind&quot; header) recursively contain included records.</li>
</ul>
<p>Each class has a &quot;as_string()&quot; method that prints its content in the dump format.</p>
<p>The most basic thing you can do with SVN::Dump is simply copy a dump:</p>

<pre>    use SVN::Dump;
    my $dump = SVN::Dump-&gt;new( { file =&gt; 'mydump.svn' } );
    $dump-&gt;next_record;          # read the format header
    $dump-&gt;next_record;          # read the uuid header
    print $dump-&gt;as_string();    # only print the dump header
    while( $rec = $dump-&gt;next_record() ) {
        print $rec-&gt;as_string();
    }
</pre>
<p>After the operation, the resulting dump should be identical to the original dump.</p> <h2>METHODS</h2>
<p>SVN::Dump provides the following methods:</p>
<dl> 
<dt>new( \%args )</dt> 
<dd>Return a new SVN::Dump object. <p>The argument list is a hash reference.</p> <p>If the SVN::Dump object will read information from a file, the arguments &quot;file&quot; is used (as usal, &quot;-&quot; means &quot;STDIN&quot;); if the dump is read from a filehandle, &quot;fh&quot; is used.</p> <p>Extra options will be passed to the SVN::Dump::Reader object that is created.</p> <p>If the SVN::Dump isn't used to read information, the parameters &quot;version&quot; and &quot;uuid&quot; can be used to initialise the values of the &quot;SVN-fs-dump-format-version&quot; and &quot;UUID&quot; headers.</p> </dd> 
<dt><b>next_record()</b></dt> 
<dd>Return the next record read from the dump. This is a SVN::Dump::Record object.</dd> 
<dt><b>version()</b></dt> 
 
<dt><b>format()</b></dt> 
<dd>Return the dump format version, if the version record has already been read, or if it was given in the constructor.</dd> 
<dt><b>uuid()</b></dt> 
<dd>Return the dump UUID, if there is an UUID record and it has been read, or if it was given in the constructor.</dd> 
<dt><b>as_string()</b></dt> 
<dd>Return a string representation of the dump specific blocks (the &quot;format&quot; and &quot;uuid&quot; blocks only).</dd>
</dl> <h2>SEE ALSO</h2>
<p>SVN::Dump::Reader, SVN::Dump::Record.</p>
<p>The reference document for Subversion dumpfiles is at: &lt;http://svn.apache.org/repos/asf/subversion/trunk/notes/dump-load-format.txt&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2020 Philippe Bruhat (BooK), All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
