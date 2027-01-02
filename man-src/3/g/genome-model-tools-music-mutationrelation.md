---
title: "Genome::Model::Tools::Music::MutationRelation(3)"
name: "genome-model-tools-music-mutationrelation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-mutationrelation/"
description: "Genome::Model::Tools::Music::MutationRelation – sub create_sample_gene_matrix { my $self = shift; my ( $maf_file, $all_sample_names_ref, $genes_to_test_ref, $skip_non_coding, $skip_silent ) = @_; my @all_sample_names..."
---

<dl> 
<dt>--bam-list</dt> 

</dl> <dl> 
<dt>Provide a file containing sample names and normal/tumor BAM locations for each. Use the tab- delimited format [sample_name normal_bam tumor_bam] per line. This tool only needs sample_name, so all other columns can be skipped. The sample_name must be the same as the tumor sample names used in the MAF file (16th column, with the header Tumor_Sample_Barcode).</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &lt;&lt;EOS <br/> Nathan D. Dees, Ph.D. <br/> Qunyuan Zhang, Ph.D. EOS }</p>
<p>sub execute { <br/> # Parse input arguments <br/> my $self = shift; <br/> my $bam_list = $self-&gt;bam_list; <br/> my $maf_file = $self-&gt;maf_file; <br/> my $output_file = $self-&gt;output_file; <br/> my $gene_list = $self-&gt;gene_list; <br/> my $permutations = $self-&gt;permutations; <br/> my @all_sample_names; # names of all the samples, no matter if it's mutated or not <br/> my @genes_to_test; # the genes which will be tested for relationships <br/> my $skip_non_coding = $self-&gt;skip_non_coding; <br/> my $skip_silent = $self-&gt;skip_silent;</p>

<pre>  # Parse out the names of the samples which should match the names in the MAF file
  my $sampleFh = IO::File-&gt;new( $bam_list ) or die &quot;Couldn't open $bam_list. $!\n&quot;;
  my $line_count = 0;
  while( my $line = $sampleFh-&gt;getline )
  {
      $line_count++;
      next if ( $line =~ m/^#/ );
      chomp( $line );
      my ( $sample ) = split( /\t/, $line );
      if ($sample) {
          push( @all_sample_names, $sample );
      } else {
          warn(&quot;could not parse sample name from line $line_count of --bam_list&quot;);
      }
  }
  $sampleFh-&gt;close;
  # If user-specified, parse out the names of the genes that we are limiting our tests to
  if( defined $gene_list )
  {
      my $geneFh = IO::File-&gt;new( $gene_list ) or die &quot;Couldn't open $gene_list. $!\n&quot;;
      while( my $line = $geneFh-&gt;getline )
      {
          next if ( $line =~ m/^#/ );
          chomp( $line );
          my ( $gene ) = split( /\t/, $line );
          push( @genes_to_test, $gene );
      }
      $geneFh-&gt;close;
  }
  # Create sample-gene matrix
  my $matrix_file = $self-&gt;create_sample_gene_matrix($maf_file, \@all_sample_names, \@genes_to_test, $skip_non_coding, $skip_silent);
  # Perform mutation-relation test using R
  my $R_cmd = &quot;R --slave --args &lt; &quot; . __FILE__ . &quot;.R $matrix_file $permutations $output_file&quot;;
  print &quot;$R_cmd\n&quot;;
  WIFEXITED(system $R_cmd) or croak &quot;Couldn't run: $R_cmd ($?)&quot;;
  return(1);
}
</pre>
<p>sub create_sample_gene_matrix { <br/> my $self = shift; <br/> my ( $maf_file, $all_sample_names_ref, $genes_to_test_ref, $skip_non_coding, $skip_silent ) = @_; <br/> my @all_sample_names = @{$all_sample_names_ref}; <br/> my @genes_to_test = @{$genes_to_test_ref};</p>

<pre>    # Create hash of mutations from the MAF file
    my %mutations;
    my %all_genes;
    # Parse the MAF file
    my $mafFh = IO::File-&gt;new( $maf_file ) or die &quot;Couldn't open $maf_file. $!\n&quot;;
    while( my $line = $mafFh-&gt;getline )
    {
        next if( $line =~ m/^(#|Hugo_Symbol)/ );
        chomp $line;
        my @cols = split( /\t/, $line );
        my ( $gene, $mutation_class, $sample ) = ( $cols[0], $cols[8], $cols[15] );
        # If the mutation classification is odd, quit with error
        if( $mutation_class !~ m/^(Missense_Mutation|Nonsense_Mutation|Nonstop_Mutation|Splice_Site|Translation_Start_Site|Frame_Shift_Del|Frame_Shift_Ins|In_Frame_Del|In_Frame_Ins|Silent|Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region|De_novo_Start_InFrame|De_novo_Start_OutOfFrame)$/ )
        {
            print STDERR &quot;Unrecognized Variant_Classification \&quot;$mutation_class\&quot; in MAF file for gene $gene\n&quot;;
            print STDERR &quot;Please use TCGA MAF Specification v2.3.\n&quot;;
            return undef;
        }
        # If user wants, skip Silent mutations, or those in Introns, RNA, UTRs, Flanks, IGRs, or the ubiquitous Targeted_Region
        if(( $skip_non_coding &amp;&amp; $mutation_class =~ m/^(Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region)$/ ) ||
            ( $skip_silent &amp;&amp; $mutation_class =~ m/^Silent$/ ))
        {
            print &quot;Skipping $mutation_class mutation in gene $gene.\n&quot;;
            next;
        }
        $all_genes{$gene}++;
        $mutations{$sample}{$gene}++;
    }
    $mafFh-&gt;close;
    # If the user specified a gene list, then check for genes that are not in the MAF
    if( scalar( @genes_to_test ) &gt; 0 )
    {
        for( my $i = 0; $i &lt; scalar( @genes_to_test ); ++$i )
        {
            unless( defined $all_genes{$genes_to_test[$i]} )
            {
                print &quot;Skipping &quot;, $genes_to_test[$i], &quot; from specified gene-list since it was not found in the MAF file\n&quot;;
                splice( @genes_to_test, $i, 1 );
            }
        }
    }
    else
    {
        @genes_to_test = sort keys %all_genes;
    }
    # Write the input matrix to a file for use by the R code
    my $matrix_file;
    unless( $matrix_file = $self-&gt;mutation_matrix_file ) {
        $matrix_file = Genome::Sys-&gt;create_temp_file_path();
    }
    my $matrix_fh = new IO::File $matrix_file,&quot;w&quot;;
    # Print input matrix file header
    my $header = join(&quot;\t&quot;,&quot;Sample&quot;,@genes_to_test);
    $matrix_fh-&gt;print(&quot;$header\n&quot;);
    # Print mutation relation input matrix
    for my $sample (sort @all_sample_names) {
        $matrix_fh-&gt;print($sample);
        for my $gene (@genes_to_test) {
            if (exists $mutations{$sample}{$gene}) {
                $matrix_fh-&gt;print(&quot;\t1&quot;);
            }
            else {
                $matrix_fh-&gt;print(&quot;\t0&quot;);
            }
        }
        $matrix_fh-&gt;print(&quot;\n&quot;);
    }
    return $matrix_file;
}
</pre>
<p>1;</p>
