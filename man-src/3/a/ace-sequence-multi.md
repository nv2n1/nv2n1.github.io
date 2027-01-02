---
title: "Ace::Sequence::Multi(3)"
name: "ace-sequence-multi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-sequence-multi/"
description: "Ace::Sequence::Multi – Combine Feature Tables from Multiple Databases"
---

<p>Ace::Sequence::Multi – Combine Feature Tables from Multiple Databases</p> <h2>SYNOPSIS</h2>
<pre><code>    use Ace::Sequence::Multi;
    # open reference database
    $ref = Ace-&gt;connect(-host=&gt;'stein.cshl.org',-port=&gt;200009);
    # open some secondary databases
    $db1 = Ace-&gt;connect(-host=&gt;'stein.cshl.org',-port=&gt;200010);
    $db2 = Ace-&gt;connect(-path=&gt;'/usr/local/acedb/mydata');
    # Make an Ace::Sequence::Multi object
    $seq = Ace::Sequence::Multi-&gt;new(-name   =&gt; 'CHROMOSOME_I,
                                     -db     =&gt; $ref,
                                     -offset =&gt; 3_000_000,
                                     -length =&gt; 1_000_000);
    # add the secondary databases
    $seq-&gt;add_secondary($db1,$db2);
    # get all the homologies (a list of Ace::Sequence::Feature objs)
    @homol = $seq-&gt;features('Similarity');
    # Get information about the first one -- goes to the correct db
    $feature = $homol[0];
    $type    = $feature-&gt;type;
    $subtype = $feature-&gt;subtype;
    $start   = $feature-&gt;start;
    $end     = $feature-&gt;end;
    $score   = $feature-&gt;score;
    # Follow the target
    $target  = $feature-&gt;info;
    # print the target's start and end positions
    print $target-&gt;start,'-',$target-&gt;end, "\n";</code></pre><h2>DESCRIPTION</h2>
<p><i>Ace::Sequence::Multi</i> transparently combines information stored about a sequence in a reference database with features tables from any number of annotation databases. The resulting object can be used just like an Ace::Sequence object, except that the features remember their database of origin and go back to that database for information.</p>
<p>This class will only work properly if the reference database and all annotation databases share the same cosmid map.</p> <h2>OBJECT CREATION</h2>
<p>You will use the <b>new()</b> method to create new Ace::Sequence::Multi objects. The arguments are identical to the those in the Ace::Sequence parent class, with the addition of an option <b>-secondary</b> argument, which points to one or more secondary databases from which to fetch annotation information.</p>
<dl> 
<dt>-source</dt> 
<dd>The sequence source. This must be an <i>Ace::Object</i> of the &quot;Sequence&quot; class, or be a sequence-like object containing the SMap tag (see below).</dd> 
<dt>-offset</dt> 
<dd>An offset from the beginning of the source sequence. The retrieved <i>Ace::Sequence</i> will begin at this position. The offset can be any positive or negative integer. Offsets are <b>0-based</b>.</dd> 
<dt>-length</dt> 
<dd>The length of the sequence to return. Either a positive or negative integer can be specified. If a negative length is given, the returned sequence will be complemented relative to the source sequence.</dd> 
<dt>-refseq</dt> 
<dd>The sequence to use to establish the coordinate system for the returned sequence. Normally the source sequence is used to establish the coordinate system, but this can be used to override that choice. You can provide either an <i>Ace::Object</i> or just a sequence name for this argument. The source and reference sequences must share a common ancestor, but do not have to be directly related. An attempt to use a disjunct reference sequence, such as one on a different chromosome, will fail.</dd> 
<dt>-name</dt> 
<dd>As an alternative to using an <i>Ace::Object</i> with the <b>-source</b> argument, you may specify a source sequence using <b>-name</b> and <b>-db</b>. The <i>Ace::Sequence</i> module will use the provided database accessor to fetch a Sequence object with the specified name. <b>new()</b> will return undef is no Sequence by this name is known.</dd> 
<dt>-db</dt> 
<dd>This argument is required if the source sequence is specified by name rather than by object reference. It must be a previously opened handle to the reference database.</dd> 
<dt>-secondary</dt> 
<dd>This argument points to one or more previously-opened annotation databases. You may use a scalar if there is only one annotation database. Otherwise, use an array reference. You may add and delete annotation databases after the object is created by using the <b>add_secondary()</b> and <b>delete_secondary()</b> methods.</dd>
</dl>
<p>If <b>new()</b> is successful, it will create an <i>Ace::Sequence::Multi</i> object and return it. Otherwise it will return undef and return a descriptive message in Ace-&gt;<b>error()</b>. Certain programming errors, such as a failure to provide required arguments, cause a fatal error.</p> <h2>OBJECT METHODS</h2>
<p>Most methods are inherited from <i>Ace::Sequence</i>. The following additional methods are supported:</p>
<dl> 
<dt><b>secondary()</b></dt> 
<dd> <pre>  @databases = $seq-&gt;secondary;
    </pre> <p>Return a list of the secondary databases currently in use, or an empty list if none.</p> </dd> 
<dt><b>add_secondary()</b></dt> 
<dd> <pre>  $seq-&gt;add_secondary($db1,$db2,...)
    </pre> <p>Add one or more secondary databases to the list of annotation databases. Duplicate databases will be silently ignored.</p> </dd> 
<dt><b>delete_secondary()</b></dt> 
<dd> <pre>  $seq-&gt;delete_secondary($db1,$db2,...)
    </pre> <p>Delete one or more secondary databases from the list of annotation databases. Databases not already in use will be silently ignored.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Sequence,Ace::Sequence::Homol, Ace::Sequence::FeatureList, Ace::Sequence::Feature, GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@w3.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1999, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
