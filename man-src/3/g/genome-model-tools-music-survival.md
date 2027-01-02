---
title: "Genome::Model::Tools::Music::Survival(3)"
name: "genome-model-tools-music-survival"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-model-tools-music-survival/"
description: "Genome::Model::Tools::Music::Survival – sub create_sample_gene_matrix_gene {"
---

<ul> <li>Headers are required.</li> <li>The first column of each clinical data file must contain sample IDs which match those in both the --bam-list and the MAF variant list (in the MAF, this is the Tumor_Sample_Barcode column, specifically).</li> <li>In at least one of the clinical data files input, columns with headers &quot;vital_status&quot; and &quot;days_to_last_followup&quot; (case insensitive) must exist. &quot;vital_status&quot; must be delineated by 1's and 0's, where 0 denotes 'living', and 1 denotes 'deceased'.</li>
</ul>
<p>Note that all input files must be tab-separated.</p>
<p>HELP }</p>
<p>sub _additional_help_sections { <br/> return ( <br/> &quot;ARGUMENTS&quot;, <br/> &lt;&lt;EOS</p>
<dl> 
<dt>--bam-list</dt> 

</dl> <dl> 
<dt>Provide a file containing sample names and normal/tumor BAM locations for each. Use the tab- delimited format [sample_name normal_bam tumor_bam] per line. This tool only needs sample_name, so all other columns can be skipped. The sample_name must be the same as the tumor sample names used in the MAF file (16th column, with the header Tumor_Sample_Barcode).</dt> 

</dl> 
<p>EOS <br/> ); }</p>
<p>sub _doc_authors { <br/> return &lt;&lt;EOS <br/> Nathan D. Dees, Ph.D. <br/> Qunyuan Zhang, Ph.D. EOS }</p>
<p>sub execute {</p>

<pre>    # parse input arguments
    my $self = shift;
    my $bam_list = $self-&gt;bam_list;
    my $genetic_data_type = $self-&gt;genetic_data_type;
    my $legend_placement = $self-&gt;legend_placement;
    # handle phenotype inclusions
    my @phenotypes_to_include;
    my @clinical_phenotypes_to_include;
    my @mutated_genes_to_include;
    if ($self-&gt;phenotypes_to_include) { @phenotypes_to_include = split /,/,$self-&gt;phenotypes_to_include; }
    # check genetic data type
    unless ($genetic_data_type =~ /^gene|variant$/i) {
        $self-&gt;error_message(&quot;Please enter either \&quot;gene\&quot; or \&quot;variant\&quot; for the --genetic-data-type parameter.&quot;);
        return;
    }
    # load clinical data and analysis types
    my %clinical_data;
    if ($self-&gt;numeric_clinical_data_file) {
        $clinical_data{'numeric'} = $self-&gt;numeric_clinical_data_file;
    }
    if ($self-&gt;categorical_clinical_data_file) {
        $clinical_data{'categ'} = $self-&gt;categorical_clinical_data_file;
    }
    if ($self-&gt;glm_clinical_data_file) {
        $clinical_data{'glm'} = $self-&gt;glm_clinical_data_file;
    }
    # create array of all sample names possibly included from clinical data and MAF
    my @all_sample_names; # names of all the samples, no matter if they are mutated or not
    my $sampleFh = IO::File-&gt;new( $bam_list ) or die &quot;Couldn't open $bam_list. $!\n&quot;;
    while( my $line = $sampleFh-&gt;getline )
    {
        next if ( $line =~ m/^#/ );
        chomp( $line );
        my ( $sample ) = split( /\t/, $line );
        push( @all_sample_names, $sample );
    }
    $sampleFh-&gt;close;
    # loop through clinical data files and assemble survival data hash (vital_status and days_to_last_followup required);
    my %survival_data;
    my $vital_status_flag = 0;
    my $days_to_last_follow_flag = 0;
    for my $clin_file (keys %clinical_data) {
        #check filehandle
        my $clin_fh = new IO::File $clinical_data{$clin_file},&quot;r&quot;;
        unless ($clin_fh) {
            $self-&gt;error_message(&quot;Failed to open $clinical_data{$clin_file} for reading: $!&quot;);
            return;
        }
        #initiate variables to hold column info
        my %phenotypes_to_print;
        my $vital_status_col = 0;
        my $days_to_last_follow_col = 0;
        #parse header and record column locations for needed data
        my $header = $clin_fh-&gt;getline;
        my @header_fields = split /\t/,$header;
        for (my $i = 1; $i &lt;= $#header_fields; $i++) { #sample ID should be in first column of file
            my $field = $header_fields[$i];
            if ($field =~ /vital_status|vitalstatus/i) { $vital_status_col = $i; $vital_status_flag++; }
            if ($field =~ /days_to_last_(follow_up|followup)|daystolastfollowup/i) { $days_to_last_follow_col = $i; $days_to_last_follow_flag++; }
            if (scalar grep { /^$field$/i } @phenotypes_to_include) { $phenotypes_to_print{$field} = $i; }
        }
        #read through clinical data file and store needed data in a hash
        while (my $line = $clin_fh-&gt;getline) {
            chomp $line;
            my @fields = split /\t/,$line;
            my $sample = $fields[0];
            unless (scalar grep { m/^$sample$/ } @all_sample_names) {
                $self-&gt;status_message(&quot;Skipping sample $sample. (Sample is not in --bam-list).&quot;);
                next;
            }
            if ($vital_status_col) {
                my $vital_status;
                if ($fields[$vital_status_col] =~ /^(0|living)$/i) { $vital_status = 0; }
                elsif ($fields[$vital_status_col] =~ /^(1|deceased)$/i) { $vital_status = 1; }
                else { $vital_status = &quot;NA&quot;; }
                $survival_data{$sample}{'vital_status'} = $vital_status;
            }
            if ($days_to_last_follow_col) { $survival_data{$sample}{'days'} = $fields[$days_to_last_follow_col]; }
            for my $pheno (keys %phenotypes_to_print) { $survival_data{$sample}{$pheno} = $fields[$phenotypes_to_print{$pheno}]; }
        }
        $clin_fh-&gt;close;
        # record phenotypes included from clinical data
        push @clinical_phenotypes_to_include, keys %phenotypes_to_print;
    }
    # check for necessary header fields
    unless ($vital_status_flag) {
        $self-&gt;error_message('Clinical data does not seem to contain a column labeled &quot;vital_status&quot;.');
        return;
    }
    unless ($days_to_last_follow_flag) {
        $self-&gt;error_message('Clnical data does not seem to contain a column labeled &quot;days_to_last_followup&quot;.');
        return;
    }
    # create temporary files for R command
    my $survival_data_file = Genome::Sys-&gt;create_temp_file_path();
    my $mutation_matrix = Genome::Sys-&gt;create_temp_file_path();
    # print survival data (temp file)
    my $surv_fh = new IO::File $survival_data_file,&quot;w&quot; or die &quot;Couldn't open survival data filehandle.&quot;;
    print $surv_fh join(&quot;\t&quot;,&quot;Sample&quot;,&quot;Days_To_Last_Followup&quot;,&quot;Vital_Status&quot;);
    if (@clinical_phenotypes_to_include) { print $surv_fh &quot;\t&quot; . join(&quot;\t&quot;,@clinical_phenotypes_to_include); }
    print $surv_fh &quot;\n&quot;;
    for my $sample (keys %survival_data) {
        unless (exists $survival_data{$sample}{'days'}) { $survival_data{$sample}{'days'} = &quot;NA&quot;; }
        unless (exists $survival_data{$sample}{'vital_status'}) { $survival_data{$sample}{'vital_status'} = &quot;NA&quot;; }
        print $surv_fh join(&quot;\t&quot;,$sample,$survival_data{$sample}{'days'},$survival_data{$sample}{'vital_status'});
        for my $pheno (@clinical_phenotypes_to_include) {
            unless (exists $survival_data{$sample}{$pheno}) { $survival_data{$sample}{$pheno} = &quot;NA&quot;; }
            print $surv_fh &quot;\t&quot; . $survival_data{$sample}{$pheno};
        }
        print $surv_fh &quot;\n&quot;;
    }
    $surv_fh-&gt;close;
    # find if any of the &quot;phenotypes_to_include&quot; are genes, and if so, limit the MAF mutation matrix to those genes
    my %clinical_pheno_to_include;
    @clinical_pheno_to_include{@clinical_phenotypes_to_include} = ();
    for my $item (@phenotypes_to_include) {
        push @mutated_genes_to_include,$item unless exists $clinical_pheno_to_include{$item};
    }
    my $mutated_genes_to_include = \@mutated_genes_to_include;
    # create mutation matrix file
    if( $genetic_data_type =~ /^gene$/i ) {
        $self-&gt;create_sample_gene_matrix_gene( $mutation_matrix, $mutated_genes_to_include, @all_sample_names );
    }
    elsif( $genetic_data_type =~ /^variant$/i ) {
        $self-&gt;create_sample_gene_matrix_variant( $mutation_matrix, $mutated_genes_to_include, @all_sample_names );
    }
    else {
        $self-&gt;error_message( &quot;Please enter either \&quot;gene\&quot; or \&quot;variant\&quot; for the --genetic-data-type parameter.&quot; );
        return;
    }
    # check and prepare output directory
    my $output_dir = $self-&gt;output_dir . &quot;/&quot;;
    unless (-e $output_dir) {
        $self-&gt;status_message(&quot;Creating output directory: $output_dir...&quot;);
        unless(mkdir $output_dir) {
            $self-&gt;error_message(&quot;Failed to create output directory: $!&quot;);
            return;
        }
    }
    # set up R command
    my $R_cmd = &quot;R --slave --args &lt; &quot; . __FILE__ . &quot;.R &quot; . join( &quot; &quot;, $survival_data_file, $mutation_matrix, $legend_placement, $output_dir );
    print &quot;R_cmd:\n$R_cmd\n&quot;;
    #run R command
    WIFEXITED( system $R_cmd ) or croak &quot;Couldn't run: $R_cmd ($?)&quot;;
    return(1);
}
</pre>
<p>sub create_sample_gene_matrix_gene {</p>

<pre>    my ( $self, $mutation_matrix, $mutated_genes_to_include, @all_sample_names ) = @_;
    #create hash of mutations from the MAF file
    my ( %mutations, %all_genes );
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
        #check to see if this gene is on the list (if there is a list at all)
        if( @{$mutated_genes_to_include} ) {
            next unless( scalar grep { m/^$gene$/ } @{$mutated_genes_to_include} );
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
    #sort @all_genes for consistency in header and loops
    my @all_genes = sort keys %all_genes;
    #write the input matrix for R code to a temp file
    my $matrix_fh = new IO::File $mutation_matrix,&quot;w&quot; or die &quot;Failed to create matrix file $mutation_matrix!: $!&quot;;
    #print input matrix file header
    my $header = join( &quot;\t&quot;, &quot;Sample&quot;, @all_genes );
    $matrix_fh-&gt;print( &quot;$header\n&quot; );
    #print mutation relation input matrix
    for my $sample ( sort @all_sample_names ) {
        $matrix_fh-&gt;print( $sample );
        for my $gene ( @all_genes ) {
            if( exists $mutations{$sample}{$gene} ) {
                $matrix_fh-&gt;print( &quot;\t$mutations{$sample}{$gene}&quot; );
            }
            else {
                $matrix_fh-&gt;print( &quot;\t0&quot; );
            }
        }
        $matrix_fh-&gt;print( &quot;\n&quot; );
    }
}
</pre>
<p>sub create_sample_gene_matrix_variant {</p>

<pre>    my ( $self, $mutation_matrix, $mutated_genes_to_include, @all_sample_names ) = @_;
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
        #check to see if this gene is on the list (if there is a list at all)
        if( @{$mutated_genes_to_include} ) {
            next unless (scalar grep { m/^$gene$/ } @{$mutated_genes_to_include});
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
    my $matrix_fh = new IO::File $mutation_matrix,&quot;w&quot; or die &quot;Failed to create matrix file $mutation_matrix!: $!&quot;;
    #print input matrix file header
    my $header = join(&quot;\t&quot;,&quot;Sample&quot;,@variant_names);
    $matrix_fh-&gt;print(&quot;$header\n&quot;);
    #print mutation relation input matrix
    for my $sample (sort @all_sample_names) {
        $matrix_fh-&gt;print($sample);
        for my $variant (@variant_names) {
            if (exists $variants_hash{$sample}{$variant}) {
                $matrix_fh-&gt;print(&quot;\t$variants_hash{$sample}{$variant}&quot;);
            }
            else {
                $matrix_fh-&gt;print(&quot;\t0&quot;);
            }
        }
        $matrix_fh-&gt;print(&quot;\n&quot;);
    }
}
</pre>
<p>1;</p>
