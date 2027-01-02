---
title: "Genome::Model::Tools::Music::Bmr::CalcBmr(3)"
name: "genome-model-tools-music-bmr-calcbmr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-bmr-calcbmr/"
description: "Genome::Model::Tools::Music::Bmr::CalcBmr – # Creates an empty whole genome bitmask based on the given reference sequence index sub create_empty_genome_bitmask { my ( $self, $ref_seq_idx_file ) = @_; my %genome; my..."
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
<dt>--bam-list</dt> 

</dl> <dl> 
<dt>Provide a file containing sample names and normal/tumor BAM locations for each. Use the tab- delimited format [sample_name normal_bam tumor_bam] per line. Additional columns like clinical data are allowed, but ignored. The sample_name must be the same as the tumor sample names used in the MAF file (16th column, with the header Tumor_Sample_Barcode).</dt> 

</dl> 
<dl> 
<dt>--bmr-groups</dt> 

</dl> <dl> 
<dt>Ideally, we want to test the mutation rate (MR) of a gene in a sample against the background mutation rate (BMR) across that sample. But if the BMRs of some samples are comparable, we can instead test the MR of a gene across a group of samples with comparable BMR, against the overall BMR of that group. This argument specifies how many such groups you want to cluster samples into. By default, it is assumed that all samples have comparable BMRs (bmr-groups = 1).</dt> 

</dl> 
<dl> 
<dt>--output-dir</dt> 

</dl> <dl> 
<dt>This should be the same output directory used when running &quot;music bmr calc-covg&quot;. The following outputs of this script will also be created/written: overall_bmrs: File containing categorized overall background mutation rates. gene_mrs: File containing categorized per-gene mutation rates.</dt> 

</dl> 
<dl> 
<dt>--genes-to-ignore</dt> 

</dl> <dl> 
<dt>A comma-delimited list of genes to ignore for overall BMR calculations. List genes that are known factors in this disease and whose mutations should not be classified as background.</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &quot; Cyriac Kandoth, Ph.D.&quot;; }</p>
<p>sub _doc_see_also { <br/> return &lt;&lt;EOS <b>genome-music-bmr</b>(1), <b>genome-music</b>(1), <b>genome</b>(1) EOS }</p>
<p>sub execute { <br/> my $self = shift; <br/> my $roi_file = $self-&gt;roi_file; <br/> my $ref_seq = $self-&gt;reference_sequence; <br/> my $bam_list = $self-&gt;bam_list; <br/> my $output_dir = $self-&gt;output_dir; <br/> my $maf_file = $self-&gt;maf_file; <br/> my $show_skipped = $self-&gt;show_skipped; <br/> my $bmr_groups = $self-&gt;bmr_groups; <br/> my $separate_truncations = $self-&gt;separate_truncations; <br/> my $merge_concurrent_muts = $self-&gt;merge_concurrent_muts; <br/> my $genes_to_ignore = $self-&gt;genes_to_ignore; <br/> my $skip_non_coding = $self-&gt;skip_non_coding; <br/> my $skip_silent = $self-&gt;skip_silent;</p>

<pre>    # Check on all the input data before starting work
    print STDERR &quot;ROI file not found or is empty: $roi_file\n&quot; unless( -s $roi_file );
    print STDERR &quot;Reference sequence file not found: $ref_seq\n&quot; unless( -e $ref_seq );
    print STDERR &quot;List of BAMs not found or is empty: $bam_list\n&quot; unless( -s $bam_list );
    print STDERR &quot;Output directory not found: $output_dir\n&quot; unless( -e $output_dir );
    print STDERR &quot;MAF file not found or is empty: $maf_file\n&quot; unless( -s $maf_file );
    return undef unless( -s $roi_file &amp;&amp; -e $ref_seq &amp;&amp; -s $bam_list &amp;&amp; -e $output_dir &amp;&amp; -s $maf_file );
    # Check on the files we expect to find within the provided output directory
    $output_dir =~ s/(\/)+$//; # Remove trailing forward slashes if any
    my $gene_covg_dir = &quot;$output_dir/gene_covgs&quot;; # Should contain per-gene coverage files per sample
    my $total_covgs_file = &quot;$output_dir/total_covgs&quot;; # Should contain overall coverages per sample
    print STDERR &quot;Directory with per-gene coverages not found: $gene_covg_dir\n&quot; unless( -e $gene_covg_dir );
    print STDERR &quot;Total coverages file not found or is empty: $total_covgs_file\n&quot; unless( -s $total_covgs_file );
    return undef unless( -e $gene_covg_dir &amp;&amp; -s $total_covgs_file );
    # Outputs of this script will be written to these locations in the output directory
    my $overall_bmr_file = &quot;$output_dir/overall_bmrs&quot;;
    my $gene_mr_file = &quot;$output_dir/gene_mrs&quot;;
    $self-&gt;gene_mr_file( $gene_mr_file );
    # Build a hash to quickly lookup the genes to be ignored for overall BMRs
    my %ignored_genes = ();
    if( defined $genes_to_ignore ) {
        %ignored_genes = map { $_ =&gt; 1 } split( /,/, $genes_to_ignore );
    }
    # Parse out the names of the samples which should match the names of the coverage files needed
    my ( @all_sample_names, %sample_idx );
    my $idx = 0;
    my $sampleFh = IO::File-&gt;new( $bam_list ) or die &quot;Couldn't open $bam_list. $!&quot;;
    while( my $line = $sampleFh-&gt;getline ) {
        next if ( $line =~ m/^#/ );
        chomp( $line );
        my ( $sample ) = split( /\t/, $line );
        push( @all_sample_names, $sample );
        $sample_idx{$sample} = $idx++;
    }
    $sampleFh-&gt;close;
    # If the reference sequence FASTA file hasn't been indexed, do it
    my $ref_seq_idx = &quot;$ref_seq.fai&quot;;
    Genome::Sys-&gt;shellcmd( cmd =&gt; &quot;samtools faidx $ref_seq&quot; ) unless( -e $ref_seq_idx );
    # Parse gene names and ROIs. Mutations outside these ROIs will be skipped
    my ( @all_gene_names, %gene_idx );
    $idx = 0;
    my $roi_bitmask = $self-&gt;create_empty_genome_bitmask( $ref_seq_idx );
    my $roiFh = IO::File-&gt;new( $roi_file ) or die &quot;Couldn't open $roi_file. $!&quot;;
    while( my $line = $roiFh-&gt;getline ) {
        next if( $line =~ m/^#/ );
        chomp $line;
        my ( $chr, $start, $stop, $gene ) = split( /\t/, $line );
        if( !$roi_bitmask-&gt;{$chr} or $start &gt; $roi_bitmask-&gt;{$chr}-&gt;Size ) {
            print STDERR &quot;Skipping invalid ROI bitmask $chr:$start-$stop\n&quot;;
            next;
        }
        $roi_bitmask-&gt;{$chr}-&gt;Interval_Fill( $start, $stop );
        unless( defined $gene_idx{$gene} ) {
            push( @all_gene_names, $gene );
            $gene_idx{$gene} = $idx++;
        }
    }
    $roiFh-&gt;close;
    # These are the various categories that each mutation will be classified into
    my @mut_classes = ( AT_Transitions, AT_Transversions, CG_Transitions, CG_Transversions, CpG_Transitions, CpG_Transversions, Indels );
    push( @mut_classes, Truncations ) if( $separate_truncations );
    # Save the actual class names for reporting purposes, because the elements above are really just numerical constants
    my @mut_class_names = qw( AT_Transitions AT_Transversions CG_Transitions CG_Transversions CpG_Transitions CpG_Transversions Indels );
    push( @mut_class_names, 'Truncations' ) if( $separate_truncations );
    my @sample_mr; # Stores per sample covg and mutation information
    foreach my $sample ( @all_sample_names ) {
        $sample_mr[$sample_idx{$sample}][$_][mutations] = 0 foreach( @mut_classes );
        $sample_mr[$sample_idx{$sample}][$_][covd_bases] = 0 foreach( @mut_classes );
    }
    # Load the covered base-counts per sample from the output of &quot;music bmr calc-covg&quot;
    print STDERR &quot;Loading per-sample coverages stored in $total_covgs_file\n&quot;;
    my $sample_cnt_in_total_covgs_file = 0;
    my $totCovgFh = IO::File-&gt;new( $total_covgs_file ) or die &quot;Couldn't open $total_covgs_file. $!&quot;;
    while( my $line = $totCovgFh-&gt;getline ) {
        next unless( $line =~ m/^\S+\t\d+\t\d+\t\d+\t\d+$/ and $line !~ m/^#/ );
        chomp( $line );
        ++$sample_cnt_in_total_covgs_file;
        my ( $sample, $covd_bases, $covd_at_bases, $covd_cg_bases, $covd_cpg_bases ) = split( /\t/, $line );
        $sample_mr[$sample_idx{$sample}][AT_Transitions][covd_bases] = $covd_at_bases;
        $sample_mr[$sample_idx{$sample}][AT_Transversions][covd_bases] = $covd_at_bases;
        $sample_mr[$sample_idx{$sample}][CG_Transitions][covd_bases] = $covd_cg_bases;
        $sample_mr[$sample_idx{$sample}][CG_Transversions][covd_bases] = $covd_cg_bases;
        $sample_mr[$sample_idx{$sample}][CpG_Transitions][covd_bases] = $covd_cpg_bases;
        $sample_mr[$sample_idx{$sample}][CpG_Transversions][covd_bases] = $covd_cpg_bases;
        $sample_mr[$sample_idx{$sample}][Indels][covd_bases] = $covd_bases;
        $sample_mr[$sample_idx{$sample}][Truncations][covd_bases] = $covd_bases if( $separate_truncations );
    }
    $totCovgFh-&gt;close;
    unless( $sample_cnt_in_total_covgs_file == scalar( @all_sample_names )) {
        print STDERR &quot;Mismatching number of samples in $total_covgs_file and $bam_list\n&quot;;
        return undef;
    }
    my @gene_mr; # Stores per gene covg and mutation information
    foreach my $gene ( @all_gene_names ) {
        foreach my $sample ( @all_sample_names ) {
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$_][mutations] = 0 foreach( @mut_classes );
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$_][covd_bases] = 0 foreach( @mut_classes );
        }
    }
    # Sum up the per-gene covered base-counts across samples from the output of &quot;music bmr calc-covg&quot;
    print STDERR &quot;Loading per-gene coverage files stored under $gene_covg_dir/\n&quot;;
    foreach my $sample ( @all_sample_names ) {
        my $sample_covg_file = &quot;$gene_covg_dir/$sample.covg&quot;;
        my $sampleCovgFh = IO::File-&gt;new( $sample_covg_file ) or die &quot;Couldn't open $sample_covg_file. $!&quot;;
        while( my $line = $sampleCovgFh-&gt;getline ) {
            next unless( $line =~ m/^\S+\t\d+\t\d+\t\d+\t\d+\t\d+$/ and $line !~ m/^#/ );
            chomp( $line );
            my ( $gene, undef, $covd_bases, $covd_at_bases, $covd_cg_bases, $covd_cpg_bases ) = split( /\t/, $line );
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][AT_Transitions][covd_bases] += $covd_at_bases;
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][AT_Transversions][covd_bases] += $covd_at_bases;
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][CG_Transitions][covd_bases] += $covd_cg_bases;
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][CG_Transversions][covd_bases] += $covd_cg_bases;
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][CpG_Transitions][covd_bases] += $covd_cpg_bases;
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][CpG_Transversions][covd_bases] += $covd_cpg_bases;
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][Indels][covd_bases] += $covd_bases;
            $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][Truncations][covd_bases] += $covd_bases if( $separate_truncations );
        }
        $sampleCovgFh-&gt;close;
    }
    # Run &quot;joinx ref-stats&quot; to classify SNVs as being at AT, CG, or CpG sites in the reference
    print STDERR &quot;Running 'joinx ref-stats' to read reference FASTA and identify SNVs at AT, CG, CpG sites\n&quot;;
    my $maf_bed = Genome::Sys-&gt;create_temp_file_path();
    my $mafBedFh = IO::File-&gt;new( $maf_bed, &quot;&gt;&quot; ) or die &quot;Temporary file could not be created. $!&quot;;
    my $mafFh = IO::File-&gt;new( $maf_file ) or die &quot;Couldn't open $maf_file. $!&quot;;
    while( my $line = $mafFh-&gt;getline ) {
        next if( $line =~ m/^(#|Hugo_Symbol)/ );
        chomp $line;
        my @cols = split( /\t/, $line );
        my ( $chr, $start, $stop, $mutation_type, $ref, $var1, $var2 ) = @cols[4..6,9..12];
        if( $mutation_type =~ m/^(SNP|DNP|ONP|TNP)$/ ) {
            $mafBedFh-&gt;print( &quot;$chr\t&quot; . ( $start - 2 ) . &quot;\t&quot; . ( $start + 1 ) . &quot;\n&quot; );
        }
    }
    $mafFh-&gt;close;
    $mafBedFh-&gt;close;
    my $refstats_file = Genome::Sys-&gt;create_temp_file_path();
    Genome::Sys-&gt;shellcmd( cmd =&gt; &quot;joinx ref-stats --ref-bases --bed $maf_bed --fasta $ref_seq --output $refstats_file&quot; );
    # Parse through the ref-stats output and load it into hashes for quick lookup later
    my ( %ref_base, %cpg_site );
    my $refStatsFh = IO::File-&gt;new( $refstats_file ) or die &quot;Couldn't open $refstats_file. $!&quot;;
    while( my $line = $refStatsFh-&gt;getline ) {
        next if( $line =~ m/^#/ );
        chomp $line;
        my ( $chr, undef, $pos, undef, undef, undef, $ref ) = split( /\t/, $line );
        my $locus = &quot;$chr\t&quot; . ( $pos - 1 );
        $ref_base{$locus} = substr( $ref, 1, 1 );
        $cpg_site{$locus} = 1 if( $ref =~ m/CG/ );
    }
    $refStatsFh-&gt;close;
    # Create a hash to help classify SNVs
    my %classify;
    $classify{$_} = AT_Transitions foreach( qw( AG TC ));
    $classify{$_} = AT_Transversions foreach( qw( AC AT TA TG ));
    $classify{$_} = CG_Transitions foreach( qw( CT GA ));
    $classify{$_} = CG_Transversions foreach( qw( CA CG GC GT ));
    # Parse through the MAF file and categorize each somatic mutation
    print STDERR &quot;Parsing MAF file to classify mutations\n&quot;;
    my %skip_cnts;
    $mafFh = IO::File-&gt;new( $maf_file ) or die &quot;Couldn't open $maf_file. $!&quot;;
    while( my $line = $mafFh-&gt;getline ) {
        next if( $line =~ m/^(#|Hugo_Symbol)/ );
        chomp $line;
        my @cols = split( /\t/, $line );
        my ( $gene, $chr, $start, $stop, $mutation_class, $mutation_type, $ref, $var1, $var2, $sample ) = @cols[0,4..6,8..12,15];
        # Skip mutations in samples that are not in the provided bam list
        unless( defined $sample_idx{$sample} ) {
            $skip_cnts{&quot;belong to unrecognized samples&quot;}++;
            print STDERR &quot;Skipping unrecognized sample ($sample not in BAM list): $gene, $chr:$start-$stop\n&quot; if( $show_skipped );
            next;
        }
        # If the mutation classification is odd, quit with error
        if( $mutation_class !~ m/^(Missense_Mutation|Nonsense_Mutation|Nonstop_Mutation|Splice_Site|Translation_Start_Site|Frame_Shift_Del|Frame_Shift_Ins|In_Frame_Del|In_Frame_Ins|Silent|Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region|De_novo_Start_InFrame|De_novo_Start_OutOfFrame)$/ ) {
            print STDERR &quot;Unrecognized Variant_Classification \&quot;$mutation_class\&quot; in MAF file: $gene, $chr:$start-$stop\n&quot;;
            print STDERR &quot;Please use TCGA MAF Specification v2.3.\n&quot;;
            return undef;
        }
        # If user wants, skip Silent mutations, or those in Introns, RNA, UTRs, Flanks, IGRs, or the ubiquitous Targeted_Region
        if(( $skip_non_coding &amp;&amp; $mutation_class =~ m/^(Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region)$/ ) ||
          ( $skip_silent &amp;&amp; $mutation_class =~ m/^Silent$/ )) {
            $skip_cnts{&quot;are classified as $mutation_class&quot;}++;
            print STDERR &quot;Skipping $mutation_class mutation: $gene, $chr:$start-$stop\n&quot; if( $show_skipped );
            next;
        }
        # If the mutation type is odd, quit with error
        if( $mutation_type !~ m/^(SNP|DNP|TNP|ONP|INS|DEL|Consolidated)$/ ) {
            print STDERR &quot;Unrecognized Variant_Type \&quot;$mutation_type\&quot; in MAF file: $gene, $chr:$start-$stop\n&quot;;
            print STDERR &quot;Please use TCGA MAF Specification v2.3.\n&quot;;
            return undef;
        }
        # Skip mutations that were consolidated into others (E.g. SNP consolidated into a TNP)
        if( $mutation_type =~ m/^Consolidated$/ ) {
            $skip_cnts{&quot;are consolidated into another&quot;}++;
            print STDERR &quot;Skipping consolidated mutation: $gene, $chr:$start-$stop\n&quot; if( $show_skipped );
            next;
        }
        # Skip mutations that fall completely outside any of the provided regions of interest
        if( $self-&gt;count_bits( $roi_bitmask-&gt;{$chr}, $start, $stop ) == 0 ) {
            $skip_cnts{&quot;are outside any ROIs&quot;}++;
            print STDERR &quot;Skipping mutation that falls outside ROIs: $gene, $chr:$start-$stop\n&quot; if( $show_skipped );
            next;
        }
        # Skip mutations whose gene names don't match any of those in the ROI list
        unless( defined $gene_idx{$gene} ) {
            $skip_cnts{&quot;have unrecognized gene names&quot;}++;
            print STDERR &quot;Skipping unrecognized gene name (not in ROI file): $gene, $chr:$start-$stop\n&quot; if( $show_skipped );
            next;
        }
        my $class = '';
        # Check if the mutation is the truncating type, if the user wanted a separate category of those
        if( $separate_truncations &amp;&amp; $mutation_class =~ m/^(Nonsense_Mutation|Splice_Site|Frame_Shift_Del|Frame_Shift_Ins)/ ) {
            $class = Truncations;
        }
        # Classify the mutation as AT/CG/CpG Transition, AT/CG/CpG Transversion
        elsif( $mutation_type =~ m/^(SNP|DNP|ONP|TNP)$/ ) {
            # ::TBD:: For DNPs and TNPs, we use only the first base for mutation classification
            $ref = substr( $ref, 0, 1 );
            $var1 = substr( $var1, 0, 1 );
            $var2 = substr( $var2, 0, 1 );
            # If the alleles are anything but A, C, G, or T then quit with error
            if( $ref !~ m/[ACGT]/ || $var1 !~ m/[ACGT]/ || $var2 !~ m/[ACGT]/ ) {
                print STDERR &quot;Unrecognized allele in column Reference_Allele, Tumor_Seq_Allele1, or Tumor_Seq_Allele2: $gene, $chr:$start-$stop\n&quot;;
                print STDERR &quot;Please use TCGA MAF Specification v2.3.\n&quot;;
                return undef;
            }
            # Use the classify hash to find whether this SNV is an AT/CG Transition/Transversion
            $class = $classify{ &quot;$ref$var1&quot; } if( defined $classify{ &quot;$ref$var1&quot; } );
            $class = $classify{ &quot;$ref$var2&quot; } if( defined $classify{ &quot;$ref$var2&quot; } );
            # Check if the ref base in the MAF matched what we fetched from the ref-seq
            my $locus = &quot;$chr\t$start&quot;;
            if( defined $ref_base{$locus} &amp;&amp; $ref_base{$locus} ne $ref ) {
                print STDERR &quot;Reference allele $ref for $gene variant at $chr:$start-$stop is &quot; . $ref_base{$locus} . &quot; in the FASTA. Using it anyway.\n&quot;;
            }
            # Check if a C or G reference allele belongs to a CpG pair in the refseq
            if(( $ref eq 'C' || $ref eq 'G' ) &amp;&amp; defined $cpg_site{$locus} ) {
                $class = (( $class == CG_Transitions ) ? CpG_Transitions : CpG_Transversions );
            }
        }
        # Classify it as an indel (excludes splice-site and frame-shift if user wanted truncations separately)
        elsif( $mutation_type =~ m/^(INS|DEL)$/ ) {
            $class = Indels;
        }
        # The user's gene exclusion list affects only the overall BMR calculations
        $sample_mr[$sample_idx{$sample}][$class][mutations]++ unless( defined $ignored_genes{$gene} );
        $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$class][mutations]++;
    }
    $mafFh-&gt;close;
    # Display statistics related to parsing the MAF
    print STDERR &quot;Finished Parsing the MAF file to classify mutations\n&quot;;
    foreach my $skip_type ( sort {$skip_cnts{$b} &lt;=&gt; $skip_cnts{$a}} keys %skip_cnts ) {
        print STDERR &quot;Skipped &quot; . $skip_cnts{$skip_type} . &quot; mutation(s) that $skip_type\n&quot; if( defined $skip_cnts{$skip_type} );
    }
    # If the user wants, merge together concurrent mutations of a gene in the same sample
    if( $merge_concurrent_muts ) {
        foreach my $sample ( @all_sample_names ) {
            foreach my $gene ( @all_gene_names ) {
                next unless( defined $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}] );
                my $num_muts = 0;
                $num_muts += $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$_][mutations] foreach( @mut_classes );
                if( $num_muts &gt; 1 ) {
                    foreach my $class ( @mut_classes ) {
                        my $muts_in_class = $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$class][mutations]; # Num of muts of gene in this class
                        $sample_mr[$sample_idx{$sample}][$class][mutations] -= $muts_in_class; # Take it out of the sample total
                        $muts_in_class /= $num_muts; # Turn it into a fraction of the total number of muts in this gene
                        $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$class][mutations] = $muts_in_class; # Use the fraction as the num muts of gene in this class
                        $sample_mr[$sample_idx{$sample}][$class][mutations] += $muts_in_class; # Add the same fraction to the sample total
                    }
                }
            }
        }
    }
    # Calculate per-sample BMRs, and also subtract out covered bases in genes the user wants ignored
    foreach my $sample ( @all_sample_names ) {
        my $tot_muts = 0;
        foreach my $class ( @mut_classes ) {
            # Subtract the covered bases in this class that belong to the genes to be ignored
            # ::TBD:: Some of these bases may also belong to another gene (on the other strand maybe?), and those should not be subtracted
            foreach my $ignored_gene ( keys %ignored_genes ) {
                $sample_mr[$sample_idx{$sample}][$class][covd_bases] -= $gene_mr[$sample_idx{$sample}][$gene_idx{$ignored_gene}][$class][covd_bases] if( defined $gene_mr[$sample_idx{$sample}][$gene_idx{$ignored_gene}] );
            }
            $tot_muts += $sample_mr[$sample_idx{$sample}][$class][mutations];
        }
        $sample_mr[$sample_idx{$sample}][Overall][bmr] = $tot_muts / $sample_mr[$sample_idx{$sample}][Indels][covd_bases];
    }
    # Cluster samples into bmr-groups using k-means clustering
    my @sample_bmrs = map { $sample_mr[$sample_idx{$_}][Overall][bmr] } @all_sample_names;
    my @bmr_clusters = k_means( $bmr_groups, \@sample_bmrs );
    # Calculate overall BMRs for each cluster of samples, and print them to file
    my %cluster_bmr; # Stores per cluster categorized BMR
    my $totBmrFh = IO::File-&gt;new( $overall_bmr_file, &quot;&gt;&quot; ) or die &quot;Couldn't open $overall_bmr_file. $!&quot;;
    $totBmrFh-&gt;print( &quot;#User-specified genes skipped in these calculations: $genes_to_ignore\n&quot; ) if( defined $genes_to_ignore );
    my ( $covered_bases_sum, $mutations_sum ) = ( 0, 0 );
    for( my $i = 0; $i &lt; scalar( @bmr_clusters ); ++$i ) {
        my @samples_in_cluster = map { $all_sample_names[$_] } @{$bmr_clusters[$i]};
        unless( $bmr_groups == 1 ) {
            $totBmrFh-&gt;print( &quot;#BMR sub-group &quot;, $i + 1, &quot; (&quot;, scalar( @{$bmr_clusters[$i]} ), &quot; samples)\n&quot; );
            $totBmrFh-&gt;print( &quot;#Samples: &quot;, join( &quot;,&quot;, @samples_in_cluster ), &quot;\n&quot; );
        }
        $totBmrFh-&gt;print( &quot;#Mutation_Class\tCovered_Bases\tMutations\tOverall_BMR\n&quot; );
        my ( $tot_covd_bases, $tot_muts ) = ( 0, 0 );
        foreach my $class ( @mut_classes ) {
            my ( $covd_bases, $mutations ) = ( 0, 0 );
            foreach my $sample ( @samples_in_cluster ) {
                $covd_bases += $sample_mr[$sample_idx{$sample}][$class][covd_bases];
                $mutations += $sample_mr[$sample_idx{$sample}][$class][mutations];
            }
            $tot_covd_bases = $covd_bases if( $class == Indels ); # Save this to calculate overall BMR below
            # Calculate overall BMR for this mutation class and print it to file
            $cluster_bmr{$i}[$class][bmr] = ( $covd_bases == 0 ? 0 : ( $mutations / $covd_bases ));
            $totBmrFh-&gt;print( join( &quot;\t&quot;, $mut_class_names[$class], $covd_bases, $mutations, $cluster_bmr{$i}[$class][bmr] ), &quot;\n&quot; );
            $tot_muts += $mutations;
        }
        $totBmrFh-&gt;print( join( &quot;\t&quot;, &quot;Overall_BMR&quot;, $tot_covd_bases, $tot_muts, $tot_muts / $tot_covd_bases ), &quot;\n\n&quot; );
        $covered_bases_sum += $tot_covd_bases;
        $mutations_sum += $tot_muts;
    }
    $totBmrFh-&gt;close;
    $self-&gt;bmr_output( $mutations_sum / $covered_bases_sum );
    # Print out a file containing per-gene mutation counts and covered bases for use by &quot;music smg&quot;
    my $geneBmrFh = IO::File-&gt;new( $gene_mr_file, &quot;&gt;&quot; ) or die &quot;Couldn't open $gene_mr_file. $!&quot;;
    $geneBmrFh-&gt;print( &quot;#Gene\tMutation_Class\tCovered_Bases\tMutations\tBMR\n&quot; );
    foreach my $gene ( sort @all_gene_names ) {
        my ( $tot_covd_bases, $tot_muts ) = ( 0, 0 );
        for( my $i = 0; $i &lt; scalar( @bmr_clusters ); ++$i ) {
            my @samples_in_cluster = map { $all_sample_names[$_] } @{$bmr_clusters[$i]};
            foreach my $class ( @mut_classes ) {
                my ( $covd_bases, $mutations ) = ( 0, 0 );
                foreach my $sample( @samples_in_cluster ) {
                    if( defined $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}] ) {
                        $covd_bases += $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$class][covd_bases];
                        $mutations += $gene_mr[$sample_idx{$sample}][$gene_idx{$gene}][$class][mutations];
                    }
                }
                my $rename_class = $mut_class_names[$class];
                $rename_class = ( $rename_class . &quot;_SubGroup&quot; . ( $i + 1 )) if( $bmr_groups &gt; 1 );
                $geneBmrFh-&gt;print( join( &quot;\t&quot;, $gene, $rename_class, $covd_bases, $mutations, $cluster_bmr{$i}[$class][bmr] ), &quot;\n&quot; );
                $tot_muts += $mutations;
                $tot_covd_bases += $covd_bases if( $class == Indels );
            }
        }
        $geneBmrFh-&gt;print( join( &quot;\t&quot;, $gene, &quot;Overall&quot;, $tot_covd_bases, $tot_muts, $self-&gt;bmr_output ), &quot;\n&quot; );
    }
    $geneBmrFh-&gt;close;
    return 1;
}
</pre>
<p># Creates an empty whole genome bitmask based on the given reference sequence index sub create_empty_genome_bitmask { <br/> my ( $self, $ref_seq_idx_file ) = @_; <br/> my %genome; <br/> my $refFh = IO::File-&gt;new( $ref_seq_idx_file ) or die &quot;Couldn't open $ref_seq_idx_file. $!&quot;; <br/> while( my $line = $refFh-&gt;getline ) { <br/> my ( $chr, $length ) = split( /\t/, $line ); <br/> $genome{$chr} = Bit::Vector-&gt;new( $length + 1 ); # Adding a base for 1-based coordinates <br/> } <br/> $refFh-&gt;close; <br/> return \%genome; }</p>
<p># Counts the number of bits that are set in the given region of a Bit:Vector sub count_bits { <br/> my ( $self, $vector, $start, $stop ) = @_; <br/> my $count = 0; <br/> for my $pos ( $start..$stop ) { <br/> ++$count if( $vector-&gt;bit_test( $pos )); <br/> } <br/> return $count; }</p>
<p># Given a list of numerical values, returns k clusters based on k-means clustering sub k_means { <br/> my ( $k, $list_ref ) = @_; <br/> my @vals = @{$list_ref}; <br/> my $num_vals = scalar( @vals );</p>

<pre>    # Start with the first k values as the centroids
    my @centroids = @vals[0..($k-1)];
    my @prev_centroids = map { 0 } @centroids;
    my @groups = ();
    my $diff_means = 1; # Arbitrary non-zero value
    # Repeat until the difference between these centroids and the previous ones, converges to zero
    while( $diff_means &gt; 0 ) {
        @groups = ();
        # Group values into clusters based on closest centroid
        for( my $i = 0; $i &lt; $num_vals; ++$i ) {
            my @distances = map { abs( $vals[$i] - $_ ) } @centroids;
            my $closest = min( @distances );
            for( my $j = 0; $j &lt; $k; ++$j ) {
                if( $distances[$j] == $closest ) { push( @{$groups[$j]}, $i ); last; }
            }
        }
        # Calculate means to be the new centroids, and the sum of differences
        $diff_means = 0;
        for( my $i = 0; $i &lt; $k; ++$i ) {
            $centroids[$i] = sum( map {$vals[$_]} @{$groups[$i]} );
            $centroids[$i] /= scalar( @{$groups[$i]} );
            $diff_means += abs( $centroids[$i] - $prev_centroids[$i] );
        }
        # Save the current centroids for comparisons with those in the next iteration
        @prev_centroids = @centroids;
    }
    return @groups;
}
</pre>
<p>1;</p>
