---
title: "Bio::Seq::SimulatedRead(3)"
name: "bio-seq-simulatedread"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-simulatedread/"
description: "Bio::Seq::SimulatedRead – Read with sequencing errors taken from a reference sequence"
---

<p>Bio::Seq::SimulatedRead – Read with sequencing errors taken from a reference sequence</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Seq::SimulatedRead;
    use Bio::PrimarySeq;
  
    # Create a reference sequence
    my $genome = Bio::PrimarySeq-&gt;new( -id    =&gt; 'human_chr2',
                                       -seq   =&gt; 'TAAAAAAACCCCTG',
                                       -desc  =&gt; 'The human genome' );
    # A 10-bp error-free read taken from a genome
    my $read = Bio::Seq::SimulatedRead-&gt;new(
       -reference =&gt; $genome  , # sequence to generate the read from
       -id        =&gt; 'read001', # read ID
       -start     =&gt; 3        , # start of the read on the genome forward strand
       -end       =&gt; 12       , # end of the read on the genome forward strand
       -strand    =&gt; 1        , # genome strand that the read is on
    );
    # Display the sequence of the read
    print $read-&gt;seq."\n";
    # Add a tag or MID to the beginning of the read
    $read-&gt;mid('ACGT');
    # Add sequencing errors (error positions are 1-based and relative to the
    # error-free MID-containing read)
    my $errors = {};
    $errors-&gt;{'8'}-&gt;{'+'} = 'AAA'; # insertion of AAA after residue 8
    $errors-&gt;{'1'}-&gt;{'%'} = 'G';   # substitution of residue 1 by a G
    $errors-&gt;{'4'}-&gt;{'-'} = undef; # deletion of residue 4
    $read-&gt;errors($errors);
    # Display the sequence of the read with errors
    print $read-&gt;seq."\n";
    # String representation of where the read came from and its errors
    print $read-&gt;desc."\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object is a simulated read with sequencing errors. The user can provide a reference sequence to take a read from, the position and orientation of the read on the reference sequence, and the sequencing errors to generate.</p>
<p>The sequence of the read is automatically calculated based on this information. By default, the description of the reads contain tracking information and will look like this (Bioperl-style):</p>

<pre>  reference=human_chr2 start=3 end=12 strand=-1 mid=ACGT errors=1%G,4-,8+AAA description=&quot;The human genome&quot;
</pre>
<p>or Genbank-style:</p>

<pre>  reference=human_chr2 position=complement(3..12) mid=ACGT errors=1%G,4-,8+AAA description=&quot;The human genome&quot;
</pre>
<p>Creating a simulated read follows these steps: <br/> 1/ Define the read <b>start()</b>, <b>end()</b>, <b>strand()</b> and <b>qual_levels()</b> if you want <br/> quality scores to be generated. Do not change these values once set because <br/> the read will not be updated. <br/> 2/ Specify the reference sequence that the read should be taken from. Once <br/> this is done, you have a fully functional read. Do not use the <b>reference()</b> <br/> method again after you have gone to the next step. <br/> 3/ Use <b>mid()</b> to input a MID (or tag or barcode) to add to the beginning of the <br/> read. You can change the MID until you go to next step. <br/> 4/ Give sequencing error specifications using <b>errors()</b> as the last step. You <br/> can do that as many times as you like, and the read will be updated.</p> <h2>AUTHOR</h2>
<p>Florent E Angly &lt;florent . angly @ gmail-dot-com&gt;.</p>
<p>Copyright (c) 2011 Florent E Angly.</p>
<p>This library is free software; you can redistribute it under the GNU General Public License version 3.</p> <h3>new</h3>
<pre> Title    : new
 Function : Create a new simulated read object
 Usage    : my $read = Bio::Seq::SimulatedRead-&gt;new(
               -id        =&gt; 'read001',
               -reference =&gt; $seq_obj ,
               -errors    =&gt; $errors  ,
               -start     =&gt; 10       ,
               -end       =&gt; 135      ,
               -strand    =&gt; 1        ,
            );
 Arguments: -reference   =&gt; Bio::SeqI, Bio::PrimarySeqI object representing the
                            reference sequence to take the read from. See
                            reference().
            -errors      =&gt; Hashref representing the position of errors in the read
                            See errors().
            -mid         =&gt; String of a MID to prepend to the read. See mid().
            -track       =&gt; Track where the read came from in the read description?
                            See track().
            -coord_style =&gt; Define what coordinate system to use. See coord_style().
            All other methods from Bio::LocatableSeq are available.
 Returns  : new Bio::Seq::SimulatedRead object
</pre> <h3>qual_levels</h3>
<pre> Title    : qual_levels
 Function : Get or set the quality scores to give to the read. By default, if your
            reference sequence does not have quality scores, no quality scores
            are generated for the simulated read. The generated quality scores
            are very basic. If a residue is error-free, it gets the quality score
            defined for good residues. If the residue has an error (is an
            addition or a mutation), the residue gets the quality score specified
            for bad residues. Call the qual_levels() method before using the
            reference() method.
 Usage    : my $qual_levels = $read-&gt;qual_levels( );
 Arguments: Array reference containing the quality scores to use for:
            1/ good residues (e.g. 30)
            2/ bad residues (e.g. 10)
 Returns  : Array reference containing the quality scores to use.
</pre> <h3>reference</h3>
<pre> Title    : reference
 Function : Get or set the reference sequence that the read comes from. Once the
            reference has been set, you have a functional simulated read which
            supports all the Bio::LocatableSeq methods. This method must be
            called after qual_levels() but before mid() or errors().
 Usage    : my $seq_obj = $read-&gt;reference();
 Arguments: Bio::SeqI or Bio::PrimarySeqI object
 Returns  : Bio::SeqI or Bio::PrimarySeqI object
</pre> <h3>mid</h3>
<pre> Title    : mid
 Function : Get or set a multiplex identifier (or MID, or tag, or barcode) to
            add to the read. By default, no MID is used. This method must be
            called after reference() but before errors().
 Usage    : my $mid = read-&gt;mid();
 Arguments: MID sequence string (e.g. 'ACGT')
 Returns  : MID sequence string
</pre> <h3>errors</h3>
<pre> Title    : errors
 Function : Get or set the sequencing errors and update the read. By default, no
            errors are made. This method must be called after the mid() method.
 Usage    : my $errors = $read-&gt;errors();
 Arguments: Reference to a hash of the position and nature of sequencing errors.
            The positions are 1-based relative to the error-free MID-containing
            read (not relative to the reference sequence). For example:
               $errors-&gt;{34}-&gt;{'%'} = 'T'  ; # substitution of residue 34 by a T
               $errors-&gt;{23}-&gt;{'+'} = 'GG' ; # insertion of GG after residue 23
               $errors-&gt;{45}-&gt;{'-'} = undef; # deletion of residue 45
            Substitutions and deletions are for a single residue, but additions
            can be additions of several residues.
            An alternative way to specify errors is by using array references
            instead of scalar for the hash values. This allows one to specify
            redundant mutations. For example, the case presented above would
            result in the same read sequence as the example below:
               $errors-&gt;{34}-&gt;{'%'} = ['C', 'T']    ; # substitution by a C and then a T
               $errors-&gt;{23}-&gt;{'+'} = ['G', 'G']    ; # insertion of G and then a G
               $errors-&gt;{45}-&gt;{'-'} = [undef, undef]; # deletion of residue, and again
 Returns  : Reference to a hash of the position and nature of sequencing errors.
</pre> <h3>track</h3>
<pre> Title    : track
 Function : Get or set the tracking status in the read description. By default,
            tracking is on. This method can be called at any time.
 Usage    : my $track = $read-&gt;track();
 Arguments: 1 for tracking, 0 otherwise
 Returns  : 1 for tracking, 0 otherwise
</pre> <h3>coord_style</h3>
<pre> Title    : coord_style
 Function : When tracking is on, define which 1-based coordinate system to use
            in the read description:
              * 'bioperl' uses the start, end and strand keywords (default),
                similarly to the GFF3 format. Example:
                  start=1 end=10 strand=+1
                  start=1 end=10 strand=-1
              * 'genbank' does only provide the position keyword. Example:
                  position=1..10
                  position=complement(1..10)
 Usage    : my $coord_style = $read-&gt;track();
 Arguments: 'bioperl' or 'genbank'
 Returns  : 'bioperl' or 'genbank'
</pre>
