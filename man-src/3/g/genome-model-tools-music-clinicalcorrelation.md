---
title: "Genome::Model::Tools::Music::ClinicalCorrelation(3)"
name: "genome-model-tools-music-clinicalcorrelation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-clinicalcorrelation/"
description: "Genome::Model::Tools::Music::ClinicalCorrelation – sub create_sample_gene_matrix_gene {"
---

<ul> <li>Headers are required</li> <li>Each file must include at least 1 sample_id column and 1 attribute column, with the format being [sample_id clinical_data_attribute_1 clinical_data_attribute_2 ...]</li> <li>The sample ID must match the sample ID listed in the MAF under &quot;Tumor_Sample_Barcode&quot; for relating the mutations of this sample.</li>
</ul>
<p>Note the importance of the headers: the header for each clinical_data_attribute will appear in the output file to denote relationships with the mutation data from the MAF.</p>
<p>Internally, the input data is fed into an R script which calculates a P-value representing the probability that the correlation seen between the mutations in each gene (or variant) and each phenotype trait are random. Lower P-values indicate lower randomness, or likely true correlations.</p>
<p>The results are saved to the output filename given with a suffix appended; &quot;.numeric.csv&quot; will be appended for results derived from numeric clinical data, and &quot;.categorical.csv&quot; will be appended for results derived from categorical clinical data. Also, &quot;.glm.csv&quot; will be appended to the output filename for GLM results.</p>
<p>The GLM analysis accepts a mixed numeric and categoric clinical data file, input using the parameter --glm-clinical-data-file. GLM clinical data must adhere to the formats described above for the correlation clinical data files. GLM also requires the user to input a --glm-model-file. This file requires specific headers and defines the analysis to be performed rather exactly. Here are the conventions required for this file:</p>
<ul> <li>Columns must be ordered as such:</li> <li>[ analysis_type clinical_data_trait_name variant/gene_name covariates memo ]</li> <li>The 'analysis_type' column must contain either &quot;Q&quot;, indicating a quantative trait, or &quot;B&quot;, indicating a binary trait will be examined.</li> <li>The 'clinical_data_trait_name' is the name of a clinical data trait defined by being a header in the --glm-clinical-data-file.</li> <li>The 'variant/gene_name' can either be the name of one or more columns from the --glm-clinical-data-file, or the name of one or more mutated gene names from the MAF, separated by &quot;|&quot;. If this column is left blank, or instead contains &quot;NA&quot;, then each column from either the variant mutation matrix (--use-maf-in-glm) or alternatively the --glm-clinical-data-file is used consecutively as the variant column in independent analyses.</li> <li>'covariates' are the names of one or more columns from the --glm-clinical-data-file, separated by &quot;+&quot;.</li> <li>'memo' is any note deemed useful to the user. It will be printed in the output data file for reference.</li>
</ul>
<p>GLM analysis may be performed using solely the data input into --glm-clinical-data-file, as described above, or alternatively, mutational data from the MAF may be included as variants in the GLM analysis, as also described above. Use the --use-maf-in-glm flag to include the mutation matrix derived from the maf as variant data.</p>
<p>Note that all input files for both correlation and GLM analysis must be tab-separated.</p>
<p>HELP }</p>
<p>sub _additional_help_sections { <br/> return ( <br/> &quot;ARGUMENTS&quot;, &lt;&lt;EOS</p>
<dl> 
<dt>--bam-list</dt> 

</dl> <dl> 
<dt>Provide a file containing sample names and normal/tumor BAM locations for each. Use the tab- delimited format [sample_name normal_bam tumor_bam] per line. This tool only needs sample_name, so all other columns can be skipped. The sample_name must be the same as the tumor sample names used in the MAF file (16th column, with the header Tumor_Sample_Barcode).</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &lt;&lt;EOS <br/> Nathan D. Dees, Ph.D. <br/> Qunyuan Zhang, Ph.D. <br/> William Schierding, M.S. EOS }</p>
<p>sub execute {</p>

<pre>    # parse input arguments
    my $self = shift;
    my $bam_list = $self-&gt;bam_list;
    my $output_file = $self-&gt;output_file;
    my $genetic_data_type = $self-&gt;genetic_data_type;
    # check genetic data type
    unless( $genetic_data_type =~ /^gene|variant$/i ) {
        $self-&gt;error_message(&quot;Please enter either \&quot;gene\&quot; or \&quot;variant\&quot; for the --genetic-data-type parameter.&quot;);
        return;
    }
    # load clinical data and analysis types
    my %clinical_data;
    if( $self-&gt;numeric_clinical_data_file ) {
        $clinical_data{'numeric'} = $self-&gt;numeric_clinical_data_file;
    }
    if( $self-&gt;categorical_clinical_data_file ) {
        $clinical_data{'categ'} = $self-&gt;categorical_clinical_data_file;
    }
    if( $self-&gt;glm_clinical_data_file ) {
        $clinical_data{'glm'} = $self-&gt;glm_clinical_data_file;
    }
    my $glm_model = $self-&gt;glm_model_file;
    # declarations
    my @all_sample_names; # names of all the samples, no matter if it's mutated or not
    # parse out the sample names from the bam-list which should match the names in the MAF file
    my $sampleFh = IO::File-&gt;new( $bam_list ) or die &quot;Couldn't open $bam_list. $!\n&quot;;
    while( my $line = $sampleFh-&gt;getline ) {
        next if ( $line =~ m/^#/ );
        chomp( $line );
        my ( $sample ) = split( /\t/, $line );
        push( @all_sample_names, $sample );
    }
    $sampleFh-&gt;close;
    # loop through clinical data files
    for my $datatype ( keys %clinical_data ) {
        my $test_method;
        my $full_output_filename;
        if( $datatype =~ /numeric/i ) {
            $full_output_filename = $output_file . &quot;.numeric.csv&quot;;
            $test_method = $self-&gt;numerical_data_test_method;
        }
        if( $datatype =~ /categ/i ) {
            $full_output_filename = $output_file . &quot;.categorical.csv&quot;;
            $test_method = &quot;fisher&quot;;
        }
        if( $datatype =~ /glm/i ) {
            $full_output_filename = $output_file . &quot;.glm.csv&quot;;
            $test_method = &quot;glm&quot;;
        }
        #read through clinical data file to see which samples are represented and create input matrix for R
        my %samples;
        my $matrix_file;
        my $samples = \%samples;
        my $clin_fh = new IO::File $clinical_data{$datatype},&quot;r&quot;;
        unless( $clin_fh ) {
            die &quot;failed to open $clinical_data{$datatype} for reading: $!&quot;;
        }
        my $header = $clin_fh-&gt;getline;
        while( my $line = $clin_fh-&gt;getline ) {
            chomp $line;
            my ( $sample ) = split( /\t/, $line );
            $samples{$sample}++;
        }
        #create correlation matrix unless it's glm analysis without using a maf file
        unless(( $datatype =~ /glm/i &amp;&amp; !$self-&gt;use_maf_in_glm ) || $self-&gt;input_clinical_correlation_matrix_file ) {
            if( $genetic_data_type =~ /^gene$/i ) {
                $matrix_file = $self-&gt;create_sample_gene_matrix_gene( $samples, $clinical_data{$datatype}, @all_sample_names );
            }
            elsif( $genetic_data_type =~ /^variant$/i ) {
                $matrix_file = $self-&gt;create_sample_gene_matrix_variant( $samples, $clinical_data{$datatype}, @all_sample_names );
            }
            else {
                $self-&gt;error_message( &quot;Please enter either \&quot;gene\&quot; or \&quot;variant\&quot; for the --genetic-data-type parameter.&quot; );
                return;
            }
        }
        if( $self-&gt;input_clinical_correlation_matrix_file ) {
            $matrix_file = $self-&gt;input_clinical_correlation_matrix_file;
        }
        unless( defined $matrix_file ) { $matrix_file = &quot;'*'&quot;; }
        #set up R command
        my $R_cmd = &quot;R --slave --args &lt; &quot; . __FILE__ . &quot;.R $test_method &quot;;
        if( $datatype =~ /glm/i ) {
            $R_cmd .= &quot;$glm_model $clinical_data{$datatype} $matrix_file $full_output_filename&quot;;
        }
        else {
            $R_cmd .= &quot;$clinical_data{$datatype} $matrix_file $full_output_filename&quot;;
        }
        #run R command
        print &quot;R_cmd:\n$R_cmd\n&quot;;
        WIFEXITED( system $R_cmd ) or croak &quot;Couldn't run: $R_cmd ($?)&quot;;
    }
    return( 1 );
}
</pre>
<p>sub create_sample_gene_matrix_gene {</p>

<pre>    my ( $self, $samples, $clinical_data_file, @all_sample_names ) = @_;
    my $output_matrix = $self-&gt;clinical_correlation_matrix_file;
    #create a hash of mutations from the MAF file
    my ( %mutations, %all_genes, @all_genes );
    #parse the MAF file and fill up the mutation status hashes
    my $maf_fh = IO::File-&gt;new( $self-&gt;maf_file ) or die &quot;Couldn't open MAF file!\n&quot;;
    while( my $line = $maf_fh-&gt;getline ) {
        next if( $line =~ m/^(#|Hugo_Symbol)/ );
        chomp $line;
        my @cols = split( /\t/, $line );
        my ( $gene, $mutation_class, $sample ) = @cols[0,8,15];
        #check that the mutation class is valid
        if( $mutation_class !~ m/^(Missense_Mutation|Nonsense_Mutation|Nonstop_Mutation|Splice_Site|Translation_Start_Site|Frame_Shift_Del|Frame_Shift_Ins|In_Frame_Del|In_Frame_Ins|Silent|Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region|De_novo_Start_InFrame|De_novo_Start_OutOfFrame)$/ ) {
            $self-&gt;error_message( &quot;Unrecognized Variant_Classification \&quot;$mutation_class\&quot; in MAF file for gene $gene\nPlease use TCGA MAF v2.3.\n&quot; );
            return;
        }
        #check if sample exists in clinical data
        unless( defined $samples-&gt;{$sample} ) {
            warn &quot;Sample Name: $sample from MAF file does not exist in Clinical Data File&quot;;
            next;
        }
        # If user wants, skip Silent mutations, or those in Introns, RNA, UTRs, Flanks, IGRs, or the ubiquitous Targeted_Region
        if(( $self-&gt;skip_non_coding &amp;&amp; $mutation_class =~ m/^(Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region)$/ ) ||
           ( $self-&gt;skip_silent &amp;&amp; $mutation_class =~ m/^Silent$/ )) {
            print &quot;Skipping $mutation_class mutation in gene $gene.\n&quot;;
            next;
        }
        $all_genes{$gene}++;
        $mutations{$sample}{$gene}++;
    }
    $maf_fh-&gt;close;
    #sort @all_genes for consistency
    @all_genes = sort keys %all_genes;
    #write the input matrix for R code to a file
    my $matrix_fh;
    unless (defined $output_matrix) {
        $output_matrix = Genome::Sys-&gt;create_temp_file_path();
    }
    $matrix_fh = new IO::File $output_matrix,&quot;w&quot;;
    unless ($matrix_fh) {
        die &quot;Failed to create matrix file $output_matrix!: $!&quot;;
    }
    #print input matrix file header
    my $header = join(&quot;\t&quot;,&quot;Sample&quot;,@all_genes);
    $matrix_fh-&gt;print(&quot;$header\n&quot;);
    #print mutation relation input matrix
    for my $sample (sort @all_sample_names) {
        $matrix_fh-&gt;print($sample);
        for my $gene (@all_genes) {
            if (exists $mutations{$sample}{$gene}) {
                $matrix_fh-&gt;print(&quot;\t$mutations{$sample}{$gene}&quot;);
            }
            else {
                $matrix_fh-&gt;print(&quot;\t0&quot;);
            }
        }
        $matrix_fh-&gt;print(&quot;\n&quot;);
    }
    return $output_matrix;
}
</pre>
<p>sub create_sample_gene_matrix_variant {</p>

<pre>    my ( $self, $samples, $clinical_data_file, @all_sample_names ) = @_;
    my $output_matrix = $self-&gt;clinical_correlation_matrix_file;
    #create hash of mutations from the MAF file
    my ( %variants_hash, %all_variants );
    #parse the MAF file and fill up the mutation status hashes
    my $maf_fh = IO::File-&gt;new( $self-&gt;maf_file ) or die &quot;Couldn't open MAF file!\n&quot;;
    while( my $line = $maf_fh-&gt;getline ) {
        next if( $line =~ m/^(#|Hugo_Symbol)/ );
        chomp $line;
        my @cols = split( /\t/, $line );
        my ( $gene, $chr, $start, $stop, $mutation_class, $mutation_type, $ref, $var1, $var2, $sample ) = @cols[0,4..6,8..12,15];
        #check that the mutation class is valid
        if( $mutation_class !~ m/^(Missense_Mutation|Nonsense_Mutation|Nonstop_Mutation|Splice_Site|Translation_Start_Site|Frame_Shift_Del|Frame_Shift_Ins|In_Frame_Del|In_Frame_Ins|Silent|Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region|De_novo_Start_InFrame|De_novo_Start_OutOfFrame)$/ ) {
            $self-&gt;error_message( &quot;Unrecognized Variant_Classification \&quot;$mutation_class\&quot; in MAF file for gene $gene\nPlease use TCGA MAF v2.3.\n&quot; );
            return;
        }
        unless( exists $samples-&gt;{$sample} ) {
            warn &quot;Sample Name: $sample from MAF file does not exist in Clinical Data File&quot;;
            next;
        }
        # If user wants, skip Silent mutations, or those in Introns, RNA, UTRs, Flanks, IGRs, or the ubiquitous Targeted_Region
        if(( $self-&gt;skip_non_coding &amp;&amp; $mutation_class =~ m/^(Intron|RNA|3'Flank|3'UTR|5'Flank|5'UTR|IGR|Targeted_Region)$/ ) ||
           ( $self-&gt;skip_silent &amp;&amp; $mutation_class =~ m/^Silent$/ )) {
            print &quot;Skipping $mutation_class mutation in gene $gene.\n&quot;;
            next;
        }
        my $var;
        my $variant_name;
        if( $ref eq $var1 ) {
            $var = $var2;
            $variant_name = $gene.&quot;_&quot;.$chr.&quot;_&quot;.$start.&quot;_&quot;.$stop.&quot;_&quot;.$ref.&quot;_&quot;.$var;
            $variants_hash{$sample}{$variant_name}++;
            $all_variants{$variant_name}++;
        }
        elsif( $ref eq $var2 ) {
            $var = $var1;
            $variant_name = $gene.&quot;_&quot;.$chr.&quot;_&quot;.$start.&quot;_&quot;.$stop.&quot;_&quot;.$ref.&quot;_&quot;.$var;
            $variants_hash{$sample}{$variant_name}++;
            $all_variants{$variant_name}++;
        }
        elsif( $ref ne $var1 &amp;&amp; $ref ne $var2 ) {
            $var = $var1;
            $variant_name = $gene.&quot;_&quot;.$chr.&quot;_&quot;.$start.&quot;_&quot;.$stop.&quot;_&quot;.$ref.&quot;_&quot;.$var;
            $variants_hash{$sample}{$variant_name}++;
            $all_variants{$variant_name}++;
            $var = $var2;
            $variant_name = $gene.&quot;_&quot;.$chr.&quot;_&quot;.$start.&quot;_&quot;.$stop.&quot;_&quot;.$ref.&quot;_&quot;.$var;
            $variants_hash{$sample}{$variant_name}++;
            $all_variants{$variant_name}++;
        }
    }
    $maf_fh-&gt;close;
    #sort variants for consistency
    my @variant_names = sort keys %all_variants;
    #write the input matrix for R code to a file
    my $matrix_fh;
    unless( defined $output_matrix ) {
        $output_matrix = Genome::Sys-&gt;create_temp_file_path();
    }
    $matrix_fh = new IO::File $output_matrix,&quot;w&quot;;
    unless( $matrix_fh ) {
        die &quot;Failed to create matrix file $output_matrix!: $!&quot;;
    }
    #print input matrix file header
    my $header = join( &quot;\t&quot;, &quot;Sample&quot;, @variant_names );
    $matrix_fh-&gt;print(&quot;$header\n&quot;);
    #print mutation relation input matrix
    for my $sample ( sort @all_sample_names ) {
        $matrix_fh-&gt;print( $sample );
        for my $variant ( @variant_names ) {
            if( exists $variants_hash{$sample}{$variant} ) {
                $matrix_fh-&gt;print(&quot;\t$variants_hash{$sample}{$variant}&quot;);
            }
            else {
                $matrix_fh-&gt;print(&quot;\t0&quot;);
            }
        }
        $matrix_fh-&gt;print(&quot;\n&quot;);
    }
    return $output_matrix;
}
</pre>
<p>1;</p>
