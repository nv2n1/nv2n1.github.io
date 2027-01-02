---
title: "Genome::Model::Tools::Music::Bmr::CalcCovgHelper(3)"
name: "genome-model-tools-music-bmr-calccovghelper"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-bmr-calccovghelper/"
description: "Genome::Model::Tools::Music::Bmr::CalcCovgHelper – }"
---

<dl> 
<dt>--roi-file</dt> 

</dl> <dl> 
<dt>The regions of interest (ROIs) of each gene are typically regions targeted for sequencing or are merged exon loci (from multiple transcripts) of genes with 2-bp flanks (splice junctions). ROIs from the same chromosome must be listed adjacent to each other in this file. This allows the underlying C-based code to run much more efficiently and avoid re-counting bases seen in overlapping ROIs (for overall covered base counts). For per-gene base counts, an overlapping base will be counted each time it appears in an ROI of the same gene. To avoid this, be sure to merge together overlapping ROIs of the same gene. BEDtools' mergeBed can help if used per gene.</dt> 

</dl> 
<dl> 
<dt>--reference-sequence</dt> 

</dl> <dl> 
<dt>The reference sequence in FASTA format. If a reference sequence index is not found next to this file (a .fai file), it will be created.</dt> 

</dl> 
<dl> 
<dt>--normal-tumor-bam-pair</dt> 

</dl> <dl> 
<dt>&quot;sample-name path/to/normal_bam path/to/tumor_bam&quot;</dt> 

</dl> 
<dl> 
<dt>--output-file</dt> 

</dl> <dl> 
<dt>Specify an output file where the per-ROI covered base counts will be written</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &quot; Cyriac Kandoth, Ph.D.&quot;; }</p>
<p>sub _doc_see_also { <br/> return &lt;&lt;EOS <b>genome-music-bmr</b>(1), <b>genome-music</b>(1), <b>genome</b>(1) EOS }</p>
<p>sub execute { <br/> my $self = shift; <br/> my $roi_file = $self-&gt;roi_file; <br/> my $ref_seq = $self-&gt;reference_sequence; <br/> my $tumor_bam = $self-&gt;tumor_bam; <br/> my $normal_bam = $self-&gt;normal_bam; <br/> my $output_file = $self-&gt;final_output_file; <br/> my $normal_min_depth = $self-&gt;normal_min_depth; <br/> my $tumor_min_depth = $self-&gt;tumor_min_depth; <br/> my $min_mapq = $self-&gt;min_mapq;</p>

<pre>  # Check on all the input data before starting work
  print STDERR &quot;ROI file not found or is empty: $roi_file\n&quot; unless( -s $roi_file );
  print STDERR &quot;Reference sequence file not found: $ref_seq\n&quot; unless( -e $ref_seq );
  print STDERR &quot;Normal BAM file not found or is empty: $normal_bam\n&quot; unless( -s $normal_bam );
  print STDERR &quot;Tumor BAM file not found or is empty: $tumor_bam\n&quot; unless( -s $tumor_bam );
  return undef unless( -s $roi_file &amp;&amp; -e $ref_seq &amp;&amp; -s $normal_bam &amp;&amp; -s $tumor_bam );
  # Check whether the annotated regions of interest are clumped together by chromosome
  my $roiFh = IO::File-&gt;new( $roi_file ) or die &quot;ROI file could not be opened. $!\n&quot;;
  my @chroms = ( &quot;&quot; );
  while( my $line = $roiFh-&gt;getline ) # Emulate Unix's uniq command on the chromosome column
  {
    my ( $chrom ) = ( $line =~ m/^(\S+)/ );
    push( @chroms, $chrom ) if( $chrom ne $chroms[-1] );
  }
  $roiFh-&gt;close;
  my %chroms = map { $_ =&gt; 1 } @chroms; # Get the actual number of unique chromosomes
  if( scalar( @chroms ) != scalar( keys %chroms ))
  {
    print STDERR &quot;ROIs from the same chromosome must be listed adjacent to each other in file. &quot;;
    print STDERR &quot;If in UNIX, try:\nsort -k 1,1 $roi_file\n&quot;;
    return undef;
  }
  # If the reference sequence FASTA file hasn't been indexed, do it
  my $ref_seq_idx = &quot;$ref_seq.fai&quot;;
  system( &quot;samtools faidx $ref_seq&quot; ) unless( -e $ref_seq_idx );
  $normal_bam = '' unless( defined $normal_bam );
  $tumor_bam = '' unless( defined $tumor_bam );
  print STDERR &quot;Normal BAM not found: \&quot;$normal_bam\&quot;\n&quot; unless( -e $normal_bam );
  print STDERR &quot;Tumor BAM not found: \&quot;$tumor_bam\&quot;\n&quot; unless( -e $tumor_bam );
  next unless( -e $normal_bam &amp;&amp; -e $tumor_bam );
  # Construct the command that calculates coverage per ROI
  my $calcRoiCovg_cmd = &quot;calcRoiCovg $normal_bam $tumor_bam $roi_file $ref_seq $output_file $normal_min_depth $tumor_min_depth $min_mapq&quot;;
  # If the calcRoiCovg output was already generated, then don't rerun it
  if( -s $output_file )
  {
    print &quot;Output file $output_file found. Skipping re-calculation.\n&quot;;
  }
  # Run the calcRoiCovg command on this tumor-normal pair. This could take a while
  elsif( system( &quot;$calcRoiCovg_cmd&quot; ) != 0 )
  {
    print STDERR &quot;Failed to execute: $calcRoiCovg_cmd\n&quot;;
    return;
  }
  else
  {
    print &quot;$output_file generated and stored.\n&quot;;
    return 1;
  }
</pre>
<p>}</p>
<p>1;</p>
