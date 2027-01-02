---
title: "Genome::Model::Tools::Music::Bmr::CalcWigCovg(3)"
name: "genome-model-tools-music-bmr-calcwigcovg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-bmr-calcwigcovg/"
description: "Genome::Model::Tools::Music::Bmr::CalcWigCovg – 1;"
---

<dl> 
<dt>--roi-file</dt> 

</dl> <dl> 
<dt>The regions of interest (ROIs) of each gene are typically regions targeted for sequencing or are merged exon loci (from multiple transcripts) of genes with 2-bp flanks (splice junctions). For per-gene base counts, an overlapping base will be counted each time it appears in an ROI of the same gene. To avoid this, be sure to merge together overlapping ROIs of the same gene. BEDtools' mergeBed can help if used per gene.</dt> 

</dl> 
<dl> 
<dt>--reference-sequence</dt> 

</dl> <dl> 
<dt>The reference sequence in FASTA format. If a reference sequence index is not found next to this file (a .fai file), it will be created.</dt> 

</dl> 
<dl> 
<dt>--wig-list</dt> 

</dl> <dl> 
<dt>Provide a file containing sample names and the wiggle track format file locations for each. Use the tab-delimited format [sample_name wig_file] per line. Additional columns like clinical data are allowed, but ignored. The sample_name must be the same as the tumor sample names used in the MAF file (16th column, with the header Tumor_Sample_Barcode).</dt> 

</dl> 
<dl> 
<dt>--output-dir</dt> 

</dl> <dl> 
<dt>Specify an output directory where the following will be created/written: roi_covgs: Subdirectory containing per-ROI covered base counts for each sample. gene_covgs: Subdirectory containing per-gene covered base counts for each sample. total_covgs: File containing the overall non-overlapping coverages per sample.</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &quot; Cyriac Kandoth, Ph.D.&quot;; }</p>
<p>sub _doc_see_also { <br/> return &lt;&lt;EOS <b>genome-music-bmr</b>(1), <b>genome-music</b>(1), <b>genome</b>(1) EOS }</p>
<p>sub execute { <br/> my $self = shift; <br/> my $roi_file = $self-&gt;roi_file; <br/> my $ref_seq = $self-&gt;reference_sequence; <br/> my $wig_list = $self-&gt;wig_list; <br/> my $output_dir = $self-&gt;output_dir;</p>

<pre>    # Check on all the input data before starting work
    print STDERR &quot;ROI file not found or is empty: $roi_file\n&quot; unless( -s $roi_file );
    print STDERR &quot;Reference sequence file not found: $ref_seq\n&quot; unless( -e $ref_seq );
    print STDERR &quot;List of WIGs not found or is empty: $wig_list\n&quot; unless( -s $wig_list );
    print STDERR &quot;Output directory not found: $output_dir\n&quot; unless( -e $output_dir );
    return undef unless( -s $roi_file &amp;&amp; -e $ref_seq &amp;&amp; -s $wig_list &amp;&amp; -e $output_dir );
    # Outputs of this script will be written to these locations in the output directory
    $output_dir =~ s/(\/)+$//; # Remove trailing forward slashes if any
    my $roi_covg_dir = &quot;$output_dir/roi_covgs&quot;; # Stores output from calcRoiCovg per sample
    my $gene_covg_dir = &quot;$output_dir/gene_covgs&quot;; # Stores per-gene coverages per sample
    my $tot_covg_file = &quot;$output_dir/total_covgs&quot;; # Stores total coverages per sample
    # If the reference sequence FASTA file hasn't been indexed, do it
    my $ref_seq_idx = &quot;$ref_seq.fai&quot;;
    unless( -e $ref_seq_idx ) {
        print &quot;Reference fasta index not found. Creating one at: $ref_seq.fai\n&quot;;
        system( &quot;samtools faidx $ref_seq&quot; ) or die &quot;Failed to run samtools! $!\n&quot;;
    }
    # Create a temporary 0-based ROI BED-file that we can use with joinx, and also measure gene lengths
    my %geneLen = ();
    my $roi_bed = Genome::Sys-&gt;create_temp_file_path();
    my $roiBedFh = IO::File-&gt;new( $roi_bed, &quot;&gt;&quot; ) or die &quot;Temporary ROI BED file could not be created. $!\n&quot;;
    my $roiFh = IO::File-&gt;new( $roi_file ) or die &quot;ROI file could not be opened. $!\n&quot;;
    while( my $line = $roiFh-&gt;getline ) {
        chomp( $line );
        my ( $chr, $start, $stop, $gene ) = split( /\t/, $line );
        --$start;
        unless( $start &gt;= 0 &amp;&amp; $start &lt; $stop ) {
            print STDERR &quot;Invalid ROI: $line\nPlease use 1-based loci and ensure that start &lt;= stop\n&quot;;
            return undef;
        }
        $geneLen{$gene} += ( $stop - $start );
        $roiBedFh-&gt;print( &quot;$chr\t$start\t$stop\t$gene\n&quot; );
    }
    $roiFh-&gt;close;
    $roiBedFh-&gt;close;
    # Also create a merged BED file where overlapping ROIs are joined together into contiguous regions
    # ::TODO:: Use joinx instead of mergeBed, because we'd rather add an in-house dependency
    my $merged_roi_bed = Genome::Sys-&gt;create_temp_file_path();
    system( &quot;mergeBed -i $roi_bed | joinx sort -s - -o $merged_roi_bed&quot; );# or die &quot;Failed to run mergeBed or joinx!\n$roi_bed\n$merged_roi_bed\n $!\n&quot;;
    # Create the output directories unless they already exist
    mkdir $roi_covg_dir unless( -e $roi_covg_dir );
    mkdir $gene_covg_dir unless( -e $gene_covg_dir );
    # This is a file that will report the overall non-overlapping coverages per WIG
    my $totCovgFh = IO::File-&gt;new( $tot_covg_file, &quot;&gt;&quot; );
    $totCovgFh-&gt;print( &quot;#Sample\tCovered_Bases\tAT_Bases_Covered\tCG_Bases_Covered\tCpG_Bases_Covered\n&quot; );
    # Parse through each pair of WIG files provided and run calcRoiCovg as necessary
    my $wigFh = IO::File-&gt;new( $wig_list );
    while( my $line = $wigFh-&gt;getline ) {
        next if( $line =~ m/^#/ );
        chomp( $line );
        my ( $sample, $wig_file ) = split( /\t/, $line );
        $wig_file = '' unless( defined $wig_file );
        print STDERR &quot;Wiggle track format file for $sample not found: \&quot;$wig_file\&quot;\n&quot; unless( -e $wig_file );
        next unless( -e $wig_file );
        # Use joinx to parse the WIG file and return per-ROI coverages of AT, CG (non-CpG), and CpG
        system( &quot;joinx wig2bed -Zc $wig_file | joinx sort -s | joinx intersect -F \&quot;I A3\&quot; $roi_bed - | joinx ref-stats - $ref_seq | cut -f 1-7 &gt; $roi_covg_dir/$sample.covg&quot; );# or die &quot;Failed to run joinx to calculate per-gene coverages in $sample! $!\n&quot;;
        # Read the joinx formatted coverage file and count covered bases per gene
        my %geneCovg = ();
        my $roiCovgFh = IO::File-&gt;new( &quot;$roi_covg_dir/$sample.covg&quot; );
        while( my $line = $roiCovgFh-&gt;getline ) {
            chomp( $line );
            if( $line !~ m/^#/ ) {
                my ( undef, undef, undef, $gene, $at_covd, $cg_covd, $cpg_covd ) = split( /\t/, $line );
                $geneCovg{$gene}{covd} += ( $at_covd + $cg_covd + $cpg_covd );
                $geneCovg{$gene}{at} += $at_covd;
                $geneCovg{$gene}{cg} += $cg_covd;
                $geneCovg{$gene}{cpg} += $cpg_covd;
            }
        }
        $roiCovgFh-&gt;close;
        # Write the per-gene coverages to a file named after this sample_name
        my $geneCovgFh = IO::File-&gt;new( &quot;$gene_covg_dir/$sample.covg&quot;, &quot;&gt;&quot; );
        $geneCovgFh-&gt;print( &quot;#Gene\tLength\tCovered\tAT_covd\tCG_covd\tCpG_covd\n&quot; );
        foreach my $gene ( sort keys %geneLen ) {
            if( defined $geneCovg{$gene} ) {
                $geneCovgFh-&gt;print( join( &quot;\t&quot;, $gene, $geneLen{$gene}, $geneCovg{$gene}{covd},
                                    $geneCovg{$gene}{at}, $geneCovg{$gene}{cg}, $geneCovg{$gene}{cpg} ), &quot;\n&quot; );
            }
            else {
                $geneCovgFh-&gt;print( &quot;$gene\t&quot; . $geneLen{$gene} . &quot;\t0\t0\t0\t0\n&quot; );
            }
        }
        $geneCovgFh-&gt;close;
        # Measure coverage stats on the merged ROI file, so that bps across the genome are not counted twice
        my $merged_roi_bed_covg = Genome::Sys-&gt;create_temp_file_path();
        system( &quot;joinx wig2bed -Zc $wig_file | joinx sort -s | joinx intersect $merged_roi_bed - | joinx ref-stats - $ref_seq | cut -f 1-6 &gt; $merged_roi_bed_covg&quot; );# or die &quot;Failed to run joinx to calculate overall coverages in $sample! $!\n&quot;;
        # Read the joinx formatted coverage file and sum up the coverage stats per region
        my ( $tot_covd, $tot_at_covd, $tot_cg_covg, $tot_cpg_covd );
        my $totRoiCovgFh = IO::File-&gt;new( $merged_roi_bed_covg );
        while( my $line = $totRoiCovgFh-&gt;getline ) {
            chomp( $line );
            if( $line !~ m/^#/ ) {
                my ( $chr, $start, $stop, $at_covd, $cg_covd, $cpg_covd ) = split( /\t/, $line );
                $tot_covd += ( $at_covd + $cg_covd + $cpg_covd );
                $tot_at_covd += $at_covd;
                $tot_cg_covg += $cg_covd;
                $tot_cpg_covd += $cpg_covd;
            }
        }
        $totRoiCovgFh-&gt;close;
        $totCovgFh-&gt;print( &quot;$sample\t$tot_covd\t$tot_at_covd\t$tot_cg_covg\t$tot_cpg_covd\n&quot; );
    }
    $wigFh-&gt;close;
    $totCovgFh-&gt;close;
    return 1;
}
</pre>
<p>1;</p>
