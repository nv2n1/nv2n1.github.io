---
title: "Genome::Model::Tools::Music::Smg(3)"
name: "genome-model-tools-music-smg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-smg/"
description: "Genome::Model::Tools::Music::Smg – 1;"
---

<dl> 
<dt>--bmr-modifier-file</dt> 

</dl> <dl> 
<dt>The user can provide a BMR modifier for each gene in the ROI file, which is a multiplier for the categorized background mutation rates, before testing them against the gene's categorized mutation rates. Such a file can be used to correct for regional or systematic bias in mutation rates across the genome that may be correlated to CpG deamination or DNA repair processes like transcription-coupled repair or mismatch repair. Mutation rates have also been associated with DNA replication timing, where higher mutation rates are seen in late replicating regions. Note that the same per-gene multiplier is used on each mutation category of BMR. Any genes from the ROI file that are not in the BMR modifier file will be tested against unmodified overall BMRs per mutation category. BMR modifiers of &lt;=0 are not permitted, because that's just silly.</dt> 

</dl> 
<dl> 
<dt>--skip-low-mr-genes</dt> 

</dl> <dl> 
<dt>Genes with consistently lower MRs than the BMRs across mutation categories, may show up in the results as an SMG (by CT or LRT). If such genes are not of interest, they may be assigned a p-value of 1. This should also speed things up. Genes with higher Indel or Truncation rates than the background will not be skipped even if the gene's overall MR is lower than the BMR. If bmr-modifiers are applied, this step uses the modified BMRs instead.</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &lt;&lt;EOS <br/> Qunyuan Zhang, Ph.D. <br/> Cyriac Kandoth, Ph.D. <br/> Nathan D. Dees, Ph.D. EOS }</p>
<p>sub execute { <br/> my $self = shift; <br/> my $gene_mr_file = $self-&gt;gene_mr_file; <br/> my $output_file = $self-&gt;output_file; <br/> my $output_file_detailed = $output_file . &quot;_detailed&quot;; <br/> my $max_fdr = $self-&gt;max_fdr; <br/> my $skip_low_mr_genes = $self-&gt;skip_low_mr_genes; <br/> my $bmr_modifier_file = $self-&gt;bmr_modifier_file; <br/> my $processors = $self-&gt;processors;</p>

<pre>    # Check on all the input data before starting work
    print STDERR &quot;Gene mutation rate file not found or is empty: $gene_mr_file\n&quot; unless( -s $gene_mr_file );
    print STDERR &quot;BMR modifier file not found or is empty: $bmr_modifier_file\n&quot; unless( !defined $bmr_modifier_file || -s $bmr_modifier_file );
    return undef unless( -s $gene_mr_file &amp;&amp; ( !defined $bmr_modifier_file || -s $bmr_modifier_file ));
    # If BMR modifiers were provided, then load them, and create another gene_mr_file with modified BMRs
    if( defined $bmr_modifier_file ) {
        my $inBmrModFh = IO::File-&gt;new( $bmr_modifier_file ) or die &quot;Couldn't open $bmr_modifier_file. $!\n&quot;;
        my %bmr_modifier = ();
        while( my $line = $inBmrModFh-&gt;getline ) {
            next if( $line =~ m/^#/ );
            chomp( $line );
            my ( $gene, $modifier ) = split( /\t/, $line );
            ( $modifier &gt; 0 ) or die &quot;$modifier is an invalid bmr-modifier. Please fix values in $bmr_modifier_file.\n&quot;;
            $bmr_modifier{$gene} = $modifier;
        }
        $inBmrModFh-&gt;close;
        my $new_gene_mr_file = Genome::Sys-&gt;create_temp_file_path;
        ( $new_gene_mr_file ) or die &quot;Couldn't create a temp file. $!&quot;;
        my $inMrFh = IO::File-&gt;new( $gene_mr_file ) or die &quot;Couldn't open $gene_mr_file. $!\n&quot;;
        my $outMrFh = IO::File-&gt;new( $new_gene_mr_file, &quot;&gt;&quot; ) or die &quot;Couldn't open $new_gene_mr_file. $!\n&quot;;
        while( my $line = $inMrFh-&gt;getline ) {
            if( $line =~ m/^#/ ) {
                $outMrFh-&gt;print( $line );
                next;
            }
            chomp( $line );
            my ( $gene, $type, $covd_bps, $mut_cnt, $bmr ) = split( /\t/, $line );
            $bmr = $bmr * $bmr_modifier{$gene} if( defined $bmr_modifier{$gene} );
            $outMrFh-&gt;print( &quot;$gene\t$type\t$covd_bps\t$mut_cnt\t$bmr\n&quot; );
        }
        $outMrFh-&gt;close;
        $inMrFh-&gt;close;
        $gene_mr_file = $new_gene_mr_file;
    }
    # Collect per-gene mutation rates for reporting in results later
    my ( %gene_muts, %gene_bps, %mut_classes_hash );
    my $inMrFh = IO::File-&gt;new( $gene_mr_file ) or die &quot;Couldn't open $gene_mr_file. $!\n&quot;;
    while( my $line = $inMrFh-&gt;getline ) {
        next if( $line =~ m/^#/ );
        my ( $gene, $type, $covd_bps, $mut_cnt, undef ) = split( /\t/, $line );
        # Warn user about cases where there could be fewer covered bps than mutations detected
        ( $mut_cnt &lt;= $covd_bps ) or warn &quot;More $type seen in $gene than there are bps with sufficient coverage!\n&quot;;
        if( $type eq &quot;Overall&quot; or $type eq &quot;Indels&quot; or $type eq &quot;Truncations&quot; ) {
            $gene_muts{$gene}{$type} = $mut_cnt;
            $gene_bps{$gene} = $covd_bps;
            $mut_classes_hash{$type} = 1 unless( $type eq &quot;Overall&quot; );
        }
        elsif( $type =~ m/(Transitions|Transversions)$/ ) {
            $gene_muts{$gene}{SNVs} += $mut_cnt;
            $mut_classes_hash{SNVs} = 1;
        }
        else {
            die &quot;Unrecognized mutation class in gene-mr-file. $!\n&quot;;
        }
    }
    $inMrFh-&gt;close;
    my @mut_classes = sort keys %mut_classes_hash;
    # Create a temporary intermediate file to hold the p-values
    my $pval_file = Genome::Sys-&gt;create_temp_file_path;
    ( $pval_file ) or die &quot;Couldn't create a temp file. $!&quot;;
    # Call R for Fisher combined test, Likelihood ratio test, and convolution test on each gene
    my $smg_cmd = &quot;R --slave --args &lt; &quot; . __FILE__ . &quot;.R $gene_mr_file $pval_file smg_test $processors $skip_low_mr_genes&quot;;
    WIFEXITED( system $smg_cmd ) or croak &quot;Couldn't run: $smg_cmd ($?)&quot;;
    # Call R for calculating FDR on the p-values calculated in the SMG test
    my $fdr_cmd = &quot;R --slave --args &lt; &quot; . __FILE__ . &quot;.R $pval_file $output_file_detailed calc_fdr $processors $skip_low_mr_genes&quot;;
    WIFEXITED( system $fdr_cmd ) or croak &quot;Couldn't run: $fdr_cmd ($?)&quot;;
    # Parse the R output to identify the SMGs (significant by at least 2 of 3 tests)
    my $smgFh = IO::File-&gt;new( $output_file_detailed ) or die &quot;Couldn't open $output_file_detailed. $!\n&quot;;
    my ( @newLines, @smgLines );
    my $header = &quot;#Gene\t&quot; . join( &quot;\t&quot;, @mut_classes );
    $header .= &quot;\tTot Muts\tCovd Bps\tMuts pMbp\tP-value FCPT\tP-value LRT\tP-value CT\tFDR FCPT\tFDR LRT\tFDR CT\n&quot;;
    while( my $line = $smgFh-&gt;getline ) {
        chomp( $line );
        if( $line =~ m/^Gene\tp.fisher\tp.lr\tp.convol\tfdr.fisher\tfdr.lr\tfdr.convol$/ ) {
            push( @newLines, $header );
            push( @smgLines, $header );
        }
        else {
            my ( $gene, @pq_vals ) = split( /\t/, $line );
            my ( $p_fcpt, $p_lrt, $p_ct, $q_fcpt, $q_lrt, $q_ct ) = @pq_vals;
            my @mut_cnts;
            foreach( @mut_classes ) {
                # If a mutation count is a fraction, round down the digits after the decimal point
                push( @mut_cnts, (( $gene_muts{$gene}{$_} =~ m/\./ ) ? sprintf( &quot;%.2f&quot;, $gene_muts{$gene}{$_} ) : $gene_muts{$gene}{$_} ));
            }
            my $mut_per_mbp = ( $gene_bps{$gene} ? sprintf( &quot;%.2f&quot;, ( $gene_muts{$gene}{Overall} / $gene_bps{$gene} * 1000000 )) : 0 );
            push( @newLines, join( &quot;\t&quot;, $gene, @mut_cnts, $gene_muts{$gene}{Overall}, $gene_bps{$gene}, $mut_per_mbp, @pq_vals ) . &quot;\n&quot; );
            # If the FDR of at least two of these tests is less than the maximum allowed, we consider it an SMG
            if(( $q_fcpt &lt;= $max_fdr &amp;&amp; $q_lrt &lt;= $max_fdr ) || ( $q_fcpt &lt;= $max_fdr &amp;&amp; $q_ct &lt;= $max_fdr ) ||
               ( $q_lrt &lt;= $max_fdr &amp;&amp; $q_ct &lt;= $max_fdr )) {
                push( @smgLines, join( &quot;\t&quot;, $gene, @mut_cnts, $gene_muts{$gene}{Overall}, $gene_bps{$gene}, $mut_per_mbp, @pq_vals ) . &quot;\n&quot; );
            }
        }
    }
    $smgFh-&gt;close;
    # Add per-gene SNV and Indel counts to the detailed R output, and make the header friendlier
    my $outDetFh = IO::File-&gt;new( $output_file_detailed, &quot;&gt;&quot; ) or die &quot;Couldn't open $output_file_detailed. $!\n&quot;;
    $outDetFh-&gt;print( @newLines );
    $outDetFh-&gt;close;
    # Do the same for only the genes that we consider SMGs
    my $outFh = IO::File-&gt;new( $output_file, &quot;&gt;&quot; ) or die &quot;Couldn't open $output_file. $!\n&quot;;
    $outFh-&gt;print( @smgLines );
    $outFh-&gt;close;
    return 1;
}
</pre>
<p>1;</p>
