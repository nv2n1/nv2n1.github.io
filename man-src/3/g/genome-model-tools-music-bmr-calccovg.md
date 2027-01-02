---
title: "Genome::Model::Tools::Music::Bmr::CalcCovg(3)"
name: "genome-model-tools-music-bmr-calccovg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-bmr-calccovg/"
description: "Genome::Model::Tools::Music::Bmr::CalcCovg – 1;"
---

<ul> <li>Define cmd-list-file and cmd-prefix to generate a file with commands that can be submitted to a cluster or run manually. These jobs will write per-ROI base counts in a subdirectory roi_covgs.</li> <li>After all the parallelized calcRoiCovg jobs are completed, run this script again to add them up and generate the final per-gene base counts in a subdirectory gene_covgs. Remember to remove the cmd-list-file and cmd-prefix arguments or you will just be re-creating a list of commands.</li>
</ul>
<p>HELP }</p>
<p>sub _additional_help_sections { <br/> return ( <br/> &quot;ARGUMENTS&quot;, &lt;&lt;EOS</p>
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
<dt>--bam-list</dt> 

</dl> <dl> 
<dt>Provide a file containing sample names and normal/tumor BAM locations for each. Use the tab- delimited format [sample_name normal_bam tumor_bam] per line. Additional columns like clinical data are allowed, but ignored. The sample_name must be the same as the tumor sample names used in the MAF file (16th column, with the header Tumor_Sample_Barcode).</dt> 

</dl> 
<dl> 
<dt>--output-dir</dt> 

</dl> <dl> 
<dt>Specify an output directory where the following will be created/written: roi_covgs: Subdirectory containing per-ROI covered base counts for each sample. gene_covgs: Subdirectory containing per-gene covered base counts for each sample. total_covgs: File containing the overall non-overlapping coverages per sample.</dt> 

</dl> 
<dl> 
<dt>--cmd-list-file</dt> 

</dl> <dl> 
<dt>Specify a file into which a list of calcRoiCovg jobs will be written to. These can be scheduled in parallel, and will write per-ROI covered base-counts into the output subdirectory roi_covgs. If cmd-list-file is left unspecified, this script runs calcRoiCovg per sample one after another, taking ~30 mins per sample, but it skips samples whose output is already in roi_covgs.</dt> 

</dl> 
<dl> 
<dt>--cmd-prefix</dt> 

</dl> <dl> 
<dt>Specify a job submission command that will be prefixed to each command in cmd-list-file. This makes batch submission easier. Just run the cmd-list-file file as a shell script to submit jobs. cmd-prefix is &quot;bsub&quot; if your cluster uses the LSF job scheduler, or &quot;qsub&quot; in Torque. Add arguments as necessary. For example, &quot;bsub -M 4GB&quot; sets a soft memory limit of 4GB.</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &quot; Cyriac Kandoth, Ph.D.&quot;; }</p>
<p>sub _doc_see_also { <br/> return &lt;&lt;EOS <b>genome-music-bmr</b>(1), <b>genome-music</b>(1), <b>genome</b>(1) EOS }</p>
<p>sub execute { <br/> my $self = shift; <br/> my $roi_file = $self-&gt;roi_file; <br/> my $ref_seq = $self-&gt;reference_sequence; <br/> my $bam_list = $self-&gt;bam_list; <br/> my $output_dir = $self-&gt;output_dir; <br/> my $cmd_list_file = $self-&gt;cmd_list_file; <br/> my $cmd_prefix = $self-&gt;cmd_prefix; <br/> my $normal_min_depth = $self-&gt;normal_min_depth; <br/> my $tumor_min_depth = $self-&gt;tumor_min_depth; <br/> my $min_mapq = $self-&gt;min_mapq;</p>

<pre>  my $optional_params = &quot;&quot;;
  if ($normal_min_depth) {
    $optional_params .= &quot; --normal-min-depth $normal_min_depth&quot;;
  }
  if ($tumor_min_depth) {
    $optional_params .= &quot; --tumor-min-depth $tumor_min_depth&quot;;
  }
  if ($min_mapq) {
    $optional_params .= &quot; --min-mapq $min_mapq&quot;;
  }
  # Check on all the input data before starting work
  print STDERR &quot;ROI file not found or is empty: $roi_file\n&quot; unless( -s $roi_file );
  print STDERR &quot;Reference sequence file not found: $ref_seq\n&quot; unless( -e $ref_seq );
  print STDERR &quot;List of BAMs not found or is empty: $bam_list\n&quot; unless( -s $bam_list );
  print STDERR &quot;Output directory not found: $output_dir\n&quot; unless( -e $output_dir );
  return undef unless( -s $roi_file &amp;&amp; -e $ref_seq &amp;&amp; -s $bam_list &amp;&amp; -e $output_dir );
  # Outputs of this script will be written to these locations in the output directory
  $output_dir =~ s/(\/)+$//; # Remove trailing forward slashes if any
  my $roi_covg_dir = &quot;$output_dir/roi_covgs&quot;; # Stores output from calcRoiCovg per sample
  my $gene_covg_dir = &quot;$output_dir/gene_covgs&quot;; # Stores per-gene coverages per sample
  my $tot_covg_file = &quot;$output_dir/total_covgs&quot;; # Stores total coverages per sample
  $self-&gt;gene_covg_dir($gene_covg_dir);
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
  # Create the output directories unless they already exist
  mkdir $roi_covg_dir unless( -e $roi_covg_dir );
  mkdir $gene_covg_dir unless( -e $gene_covg_dir );
  my ( $cmdFh, $totCovgFh );
  if( defined $cmd_list_file )
  {
    $cmdFh = IO::File-&gt;new( $cmd_list_file, &quot;&gt;&quot; );
    print &quot;Creating a list of parallelizable jobs at $cmd_list_file.\n&quot;;
    print &quot;After successfully running all the jobs in $cmd_list_file,\n&quot;,
          &quot;be sure to run this script a second time (without defining the cmd-list-file argument) to merge results in roi_covgs.\n&quot;;
  }
  else
  {
    $totCovgFh = IO::File-&gt;new( $tot_covg_file, &quot;&gt;&quot; );
    $totCovgFh-&gt;print( &quot;#Sample\tCovered_Bases\tAT_Bases_Covered\tCG_Bases_Covered\tCpG_Bases_Covered\n&quot; );
  }
  # Parse through each pair of BAM files provided and run calcRoiCovg as necessary
  my $bamFh = IO::File-&gt;new( $bam_list );
  while( my $line = $bamFh-&gt;getline )
  {
    next if( $line =~ m/^#/ );
    chomp( $line );
    my ( $sample, $normal_bam, $tumor_bam ) = split( /\t/, $line );
    $normal_bam = '' unless( defined $normal_bam );
    $tumor_bam = '' unless( defined $tumor_bam );
    print STDERR &quot;Normal BAM for $sample not found: \&quot;$normal_bam\&quot;\n&quot; unless( -e $normal_bam );
    print STDERR &quot;Tumor BAM for $sample not found: \&quot;$tumor_bam\&quot;\n&quot; unless( -e $tumor_bam );
    next unless( -e $normal_bam &amp;&amp; -e $tumor_bam );
    # Construct the command that calculates coverage per ROI
    my $calcRoiCovg_cmd = &quot;\'gmt music bmr calc-covg-helper --normal-tumor-bam-pair \&quot;$line\&quot; --roi-file \&quot;$roi_file\&quot; &quot;.
    &quot;--reference-sequence \&quot;$ref_seq\&quot; --output-file \&quot;$roi_covg_dir/$sample.covg\&quot;$optional_params\'&quot;;
    # If user only wants the calcRoiCovg commands, write them to file and skip running calcRoiCovg
    if( defined $cmd_list_file )
    {
      $calcRoiCovg_cmd = $cmd_prefix . &quot; $calcRoiCovg_cmd&quot; if( defined $cmd_prefix );
      $cmdFh-&gt;print( &quot;$calcRoiCovg_cmd\n&quot; );
      next;
    }
    # If the calcRoiCovg output was already generated, then don't rerun it
    if( -s &quot;$roi_covg_dir/$sample.covg&quot; )
    {
      print &quot;$sample.covg found in $roi_covg_dir. Skipping re-calculation.\n&quot;;
    }
    # Run the calcRoiCovg command on this tumor-normal pair. This could take a while
    else {
      my %params = (
        normal_tumor_bam_pair =&gt; $line,
        roi_file =&gt; $roi_file,
        reference_sequence =&gt; $ref_seq, 
        output_file =&gt; $roi_covg_dir.&quot;/&quot;.$sample.&quot;.covg&quot;,
      );
      if ($normal_min_depth) {
        $params{&quot;normal_min_depth&quot;} = $normal_min_depth;
      }
      if ($tumor_min_depth) {
        $params{&quot;tumor_min_depth&quot;} = $tumor_min_depth;
      }
      if ($min_mapq) {
        $params{&quot;min_mapq&quot;} = $min_mapq;
      }
      my $cmd = Genome::Model::Tools::Music::Bmr::CalcCovgHelper-&gt;create(%params);
      my $rv = $cmd-&gt;execute;
      if(!$rv)
      {
        print STDERR &quot;Failed to execute: $calcRoiCovg_cmd\n&quot;;
        next;
      }
      else
      {
        print &quot;$sample.covg generated and stored to $roi_covg_dir.\n&quot;;
      }
    }
    # Read the calcRoiCovg output and count covered bases per gene
    my %geneCovg = ();
    my ( $tot_covd, $tot_at_covd, $tot_cg_covg, $tot_cpg_covd );
    my $roiCovgFh = IO::File-&gt;new( &quot;$roi_covg_dir/$sample.covg&quot; );
    while( my $line = $roiCovgFh-&gt;getline )
    {
      chomp( $line );
      if( $line =~ m/^#NonOverlappingTotals/ )
      {
        ( undef, undef, undef, $tot_covd, $tot_at_covd, $tot_cg_covg, $tot_cpg_covd ) = split( /\t/, $line );
      }
      elsif( $line !~ m/^#/ )
      {
        my ( $gene, undef, $length, $covd, $at_covd, $cg_covd, $cpg_covd ) = split( /\t/, $line );
        $geneCovg{$gene}{len} += $length;
        $geneCovg{$gene}{covd_len} += $covd;
        $geneCovg{$gene}{at} += $at_covd;
        $geneCovg{$gene}{cg} += $cg_covd;
        $geneCovg{$gene}{cpg} += $cpg_covd;
      }
    }
    $roiCovgFh-&gt;close;
    # Write the per-gene coverages to a file named after this sample_name
    my $geneCovgFh = IO::File-&gt;new( &quot;$gene_covg_dir/$sample.covg&quot;, &quot;&gt;&quot; );
    $geneCovgFh-&gt;print( &quot;#Gene\tLength\tCovered\tAT_covd\tCG_covd\tCpG_covd\n&quot; );
    foreach my $gene ( sort keys %geneCovg )
    {
      $geneCovgFh-&gt;print( join( &quot;\t&quot;, $gene, $geneCovg{$gene}{len}, $geneCovg{$gene}{covd_len},
         $geneCovg{$gene}{at}, $geneCovg{$gene}{cg}, $geneCovg{$gene}{cpg} ), &quot;\n&quot; );
    }
    $geneCovgFh-&gt;close;
    # Write total coverages for this sample to a file
    $totCovgFh-&gt;print( &quot;$sample\t$tot_covd\t$tot_at_covd\t$tot_cg_covg\t$tot_cpg_covd\n&quot; );
  }
  $bamFh-&gt;close;
  $cmdFh-&gt;close if( defined $cmd_list_file );
  $totCovgFh-&gt;close unless( defined $cmd_list_file );
  return 1;
}
</pre>
<p>1;</p>
