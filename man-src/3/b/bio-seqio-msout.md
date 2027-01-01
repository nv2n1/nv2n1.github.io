---
title: "Bio::SeqIO::msout(3)"
name: "bio-seqio-msout"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-msout/"
description: "Bio::SeqIO::msout – input stream for output by Hudson's ms"
---

<p>Bio::SeqIO::msout – input stream for output by Hudson's ms</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::SeqIO class.</p><h2>DESCRIPTION</h2>
<p>ms ( Hudson, R. R. (2002) Generating samples under a Wright-Fisher neutral model. Bioinformatics 18:337-8 ) can be found at http://home.uchicago.edu/~rhudson1/source/mksamples.html.</p>
<p>Currently, this object can be used to read output from ms into seq objects. However, because bioperl has no support for haplotypes created using an infinite sites model (where '1' identifies a derived allele and '0' identifies an ancestral allele), the sequences returned by msout are coded using A, T, C and G. To decode the bases, use the sequence conversion table (a hash) returned by <b>get_base_conversion_table()</b>. In the table, 4 and 5 are used when the ancestry is unclear. This should not ever happen when creating files with ms, but it will be used when creating msOUT files from a collection of seq objects ( To be added later ). Alternatively, use <b>get_next_hap()</b> to get a string with 1's and 0's instead of a seq object.</p> <h3>Mapping to Finite Sites</h3>
<p>This object can now also be used to map haplotypes created using an infinite sites model to sequences of arbitrary finite length. See <b>set_n_sites()</b> for more detail. Thanks to Filipe G. Vieira &lt;fgvieira@berkeley.edu&gt; for the idea and code.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Warren Kretzschmar</h2>
<p>This module was written by Warren Kretzschmar</p>
<p>email: wkretzsch@gmail.com</p>
<p>This module grew out of a parser written by Aida Andres.</p> <h2>COPYRIGHT</h2> <h3>Public Domain Notice</h3>
<p>This software/database is ``United States Government Work'' under the terms of the United States Copyright Act. It was written as part of the authors' official duties for the United States Government and thus cannot be copyrighted. This software/database is freely available to the public for use without a copyright notice. Restrictions cannot be placed on its present or future use.</p>
<p>Although all reasonable efforts have been taken to ensure the accuracy and reliability of the software and data, the National Human Genome Research Institute (NHGRI) and the U.S. Government does not and cannot warrant the performance or results that may be obtained by using this software or data. NHGRI and the U.S. Government disclaims all warranties as to performance, merchantability or fitness for any particular purpose.</p> <h2>METHODS</h2> <h3>Methods for Internal Use</h3>
<p><i>_initialize</i></p>
<p>Title : _initialize Usage : $stream = Bio::SeqIO::msOUT-&gt;new($infile) Function: extracts basic information about the file. Returns : Bio::SeqIO object Args : no_og, gunzip, gzip, n_sites Details	: <br/> - include 'no_og' flag if the last population of an msout file contains <br/> only one haplotype and you don't want the last haplotype to be <br/> treated as the outgroup ( suggested when reading data created by ms ). <br/> - including 'n_sites' (positive integer) causes all output haplotypes to be <br/> mapped to a sequence of length 'n_sites'. See <b>set_n_sites()</b> for more details.</p>
<p><i>_read_start</i></p>
<p>Title : _read_start Usage : $stream-&gt;<b>_read_start()</b> Function: reads from the filehandle $stream-&gt;{_filehandle} all information up to the first haplotype (sequence). Closes the filehandle if all lines have been read. Returns : void Args : none</p> <h3>Methods to Access Data</h3>
<p><i>get_segsites</i></p>
<p>Title : get_segsites Usage : $segsites = $stream-&gt;<b>get_segsites()</b> Function: returns the number of segsites in the msOUT file (according to the msOUT header line's -s option), or the current run's segsites if -s was not specified in the command line (in this case the number of segsites varies from run to run). Returns : scalar Args : NONE</p>
<p><i>get_current_run_segsites</i></p>
<p>Title : get_current_run_segsites Usage : $segsites = $stream-&gt;<b>get_current_run_segsites()</b> Function: returns the number of segsites in the run of the last read <br/> haplotype (sequence). Returns : scalar Args : NONE</p>
<p><i>get_n_sites</i></p>
<p>Title : get_n_sites Usage : $n_sites = $stream-&gt;<b>get_n_sites()</b> Function: Gets the number of total sites (variable or not) to be output. Returns : scalar if n_sites option is defined at call time of <b>new()</b> Args : NONE Note : <br/> WARNING: Final sequence length might not be equal to n_sites if n_sites is <br/> too close to number of segregating sites in the msout file.</p>
<p><i>set_n_sites</i></p>
<p>Title : set_n_sites Usage : $n_sites = $stream-&gt;set_n_sites($value) Function: Sets the number of total sites (variable or not) to be output. Returns : 1 on success; throws an error if $value is not a positive integer or undef Args : positive integer Note : <br/> WARNING: Final sequence length might not be equal to n_sites if it is <br/> too close to number of segregating sites. <br/> - n_sites needs to be at least as large as the number of segsites of <br/> the next haplotype returned <br/> - n_sites may also be set to undef, in which case haplotypes are returned <br/> under the infinite sites model assumptions.</p>
<p><i>get_runs</i></p>
<p>Title : get_runs Usage : $runs = $stream-&gt;<b>get_runs()</b> Function: returns the number of runs in the msOUT file (according to the <br/> msinfo line) Returns : scalar Args : NONE</p>
<p><i>get_Seeds</i></p>
<p>Title : get_Seeds Usage : @seeds = $stream-&gt;<b>get_Seeds()</b> Function: returns an array of the seeds used in the creation of the msOUT file. Returns : array Args : NONE Details : In older versions, ms used three seeds. Newer versions of ms seem to <br/> use only one (longer) seed. This function will return all the seeds <br/> found.</p>
<p><i>get_Positions</i></p>
<p>Title : get_Positions Usage : @positions = $stream-&gt;<b>get_Positions()</b> Function: returns an array of the names of each segsite of the run of the last <br/> read hap. Returns : array Args : NONE Details : The Positions may or may not vary from run to run depending on the <br/> options used with ms.</p>
<p><i>get_tot_run_haps</i></p>
<p>Title : get_tot_run_haps Usage : $number_of_haps_per_run = $stream-&gt;<b>get_tot_run_haps()</b> Function: returns the number of haplotypes (sequences) in each run of the msOUT <br/> file ( according to the msinfo line ). Returns : scalar &gt;= 0 Args : NONE Details : This number should not vary from run to run.</p>
<p><i>get_ms_info_line</i></p>
<p>Title : get_ms_info_line Usage : $ms_info_line = $stream-&gt;<b>get_ms_info_line()</b> Function: returns the header line of the msOUT file. Returns : scalar Args : NONE</p>
<p><i>tot_haps</i></p>
<p>Title : tot_haps Usage : $number_of_haplotypes_in_file = $stream-&gt;<b>tot_haps()</b> Function: returns the number of haplotypes (sequences) in the msOUT file. <br/> Information gathered from msOUT header line. Returns : scalar Args : NONE</p>
<p><i>get_Pops</i></p>
<p>Title : get_Pops Usage : @pops = $stream-&gt;<b>pops()</b> Function: returns an array of population sizes (order taken from the -I flag in <br/> the msOUT header line). This array will include the last hap even if <br/> it looks like an outgroup. Returns : array of scalars &gt; 0 Args : NONE</p>
<p><i>get_next_run_num</i></p>
<p>Title : get_next_run_num Usage : $next_run_number = $stream-&gt;<b>next_run_num()</b> Function: returns the number of the ms run that the next haplotype (sequence) <br/> will be taken from (starting at 1). Returns undef if the complete <br/> file has been read. Returns : scalar &gt; 0 or undef Args : NONE</p>
<p><i>get_last_haps_run_num</i></p>
<p>Title : get_last_haps_run_num Usage : $last_haps_run_number = $stream-&gt;<b>get_last_haps_run_num()</b> Function: returns the number of the ms run that the last haplotype (sequence) <br/> was taken from (starting at 1). Returns undef if no hap has been <br/> read yet. Returns : scalar &gt; 0 or undef Args : NONE</p>
<p><i>get_last_read_hap_num</i></p>
<p>Title : get_last_read_hap_num Usage : $last_read_hap_num = $stream-&gt;<b>get_last_read_hap_num()</b> Function: returns the number (starting with 1) of the last haplotype read from <br/> the ms file Returns : scalar &gt;= 0 Args : NONE Details	: 0 means that no haplotype has been read yet. Is reset to 0 every run.</p>
<p><i>outgroup</i></p>
<p>Title : outgroup Usage : $outgroup = $stream-&gt;<b>outgroup()</b> Function: returns '1' if the msOUT stream has an outgroup. Returns '0' <br/> otherwise. Returns : '1' or '0' Args : NONE Details	: This method will return '1' only if the last population in the msOUT <br/> file contains only one haplotype. If the last population is not an <br/> outgroup then create the msOUT object using 'no_og' as input flag. <br/> Also, return 0, if the run has only one population.</p>
<p><i>get_next_haps_pop_num</i></p>
<p>Title : get_next_haps_pop_num Usage : ($next_haps_pop_num, $num_haps_left_in_pop) = $stream-&gt;<b>get_next_haps_pop_num()</b> Function: First return value is the population number (starting with 1) the <br/> next hap will come from. The second return value is the number of haps <br/> left to read in the population from which the next hap will come. Returns : (scalar &gt; 0, scalar &gt; 0) Args : NONE</p>
<p><i>get_next_seq</i></p>
<p>Title : get_next_seq Usage : $seq = $stream-&gt;<b>get_next_seq()</b> Function: reads and returns the next sequence (haplotype) in the stream Returns : Bio::Seq object or void if end of file Args : NONE Note	: This function is included only to conform to convention. The <br/> returned Bio::Seq object holds a halpotype in coded form. Use the hash <br/> returned by <b>get_base_conversion_table()</b> to convert 'A', 'T', 'C', 'G' <br/> back into 1,2,4 and 5. Use <b>get_next_hap()</b> to retrieve the halptoype as <br/> a string of 1,2,4 and 5s instead.</p>
<p><i>next_seq</i></p>
<p>Title : next_seq Usage : $seq = $stream-&gt;<b>next_seq()</b> Function: Alias to <b>get_next_seq()</b> Returns : Bio::Seq object or void if end of file Args : NONE Note : This function is only included for convention. It calls <b>get_next_seq()</b>. <br/> See <b>get_next_seq()</b> for details.</p>
<p><i>get_next_hap</i></p>
<p>Title : get_next_hap Usage : $hap = $stream-&gt;<b>next_hap()</b> Function: reads and returns the next sequence (haplotype) in the stream. <br/> Returns undef if all sequences in stream have been read. Returns : Haplotype string (e.g. '110110000101101045454000101' Args : NONE Note	: Use <b>get_next_seq()</b> if you want the halpotype returned as a <br/> Bio::Seq object.</p>
<p><i>get_next_pop</i></p>
<p>Title : get_next_pop Usage : @seqs = $stream-&gt;<b>next_pop()</b> Function: reads and returns all the remaining sequences (haplotypes) in the <br/> population of the next sequence. Returns an empty list if no more <br/> haps remain to be read in the stream Returns : array of Bio::Seq objects Args : NONE</p>
<p><i>next_run</i></p>
<p>Title : next_run Usage : @seqs = $stream-&gt;<b>next_run()</b> Function: reads and returns all the remaining sequences (haplotypes) in the ms <br/> run of the next sequence. Returns an empty list if all haps have been <br/> read from the stream. Returns : array of Bio::Seq objects Args : NONE</p> <h3>Methods to Retrieve Constants</h3>
<p><i>base_conversion_table</i></p>
<p>Title : get_base_conversion_table Usage : $table_hash_ref = $stream-&gt;<b>get_base_conversion_table()</b> Function: returns a reference to a hash. The keys of the hash are the letters ' <br/> A','T','G','C'. The values associated with each key are the value that <br/> each letter in the sequence of a seq object returned by a <br/> Bio::SeqIO::msout stream should be translated to. Returns : reference to a hash Args : NONE Synopsis:</p>

<pre>        # retrieve the Bio::Seq object's sequence
        my $haplotype = $seq-&gt;seq;
        # need to convert all letters to their corresponding numbers.
        foreach my $base (keys %{$rh_base_conversion_table}){
                $haplotype =~ s/($base)/$rh_base_conversion_table-&gt;{$base}/g;
        }
        # $haplotype is now an ms style haplotype. (e.g. '100101101455')
</pre>
