---
title: "Bio::SeqIO::embldriver(3)"
name: "bio-seqio-embldriver"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-embldriver/"
description: "Bio::SeqIO::embldriver – EMBL sequence input/output stream"
---

<p>Bio::SeqIO::embldriver – EMBL sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>It is probably best not to use this object directly, but rather go through the SeqIO handler system. Go:</p><pre><code>    $stream = Bio::SeqIO-&gt;new(-file =&gt; $filename, -format =&gt; 'embldriver');
    while ( (my $seq = $stream-&gt;next_seq()) ) {
        # do something with $seq
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from EMBL flat file databases.</p>
<p>There is a lot of flexibility here about how to dump things which should be documented more fully.</p>
<p>There should be a common object that this and Genbank share (probably with Swissprot). Too much of the magic is identical.</p> <h3>Optional functions</h3>
<dl> 
<dt><b>_show_dna()</b></dt> 
<dd>(output only) shows the dna or not</dd> 
<dt><b>_post_sort()</b></dt> 
<dd>(output only) provides a sorting func which is applied to the FTHelpers before printing</dd> 
<dt><b>_id_generation_func()</b></dt> 
<dd>This is function which is called as  <pre>   print &quot;ID   &quot;, $func($annseq), &quot;\n&quot;;
    </pre> <p>To generate the ID line. If it is not there, it generates a sensible ID line using a number of tools.</p> <p>If you want to output annotations in EMBL format they need to be stored in a Bio::Annotation::Collection object which is accessible through the Bio::SeqI interface method <b>annotation()</b>.</p> <p>The following are the names of the keys which are polled from a Bio::Annotation::Collection object.</p>  <pre> reference  - Should contain Bio::Annotation::Reference objects
 comment    - Should contain Bio::Annotation::Comment objects
 dblink     - Should contain Bio::Annotation::DBLink objects
    </pre> </dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    :
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object (must be seq) to the stream
 Returns : 1 for success and 0 for error
 Args    : array of 1 to n Bio::SeqI objects
</pre> <h3>seqhandler</h3>
<pre> Title   : seqhandler
 Usage   : $stream-&gt;seqhandler($handler)
 Function: Get/Set the Bio::Seq::HandlerBaseI object
 Returns : Bio::Seq::HandlerBaseI 
 Args    : Bio::Seq::HandlerBaseI
</pre>
