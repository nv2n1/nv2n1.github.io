---
title: "Bio::SeqIO::mbsout(3)"
name: "bio-seqio-mbsout"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-mbsout/"
description: "Bio::SeqIO::mbsout – input stream for output by Teshima et al.'s mbs."
---

<p>Bio::SeqIO::mbsout – input stream for output by Teshima et al.'s mbs.</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::SeqIO class.</p><h2>DESCRIPTION</h2>
<p>mbs (Teshima KM, Innan H (2009) mbs: modifying Hudson's ms software to generate samples of DNA sequences with a biallelic site under selection. BMC Bioinformatics 10: 166 ) can be found at http://www.biomedcentral.com/1471-2105/10/166/additional/.</p>
<p>Currently this object can be used to read output from mbs into seq objects. However, because bioperl has no support for haplotypes created using an infinite sites model (where '1' identifies a derived allele and '0' identifies an ancestral allele), the sequences returned by mbsout are coded using A, T, C and G. To decode the bases, use the sequence conversion table (a hash) returned by <b>get_base_conversion_table()</b>. In the table, 4 and 5 are used when the ancestry is unclear. This should not ever happen when creating files with mbs, but it will be used when creating mbsOUT files from a collection of seq objects ( To be added later ). Alternatively, use <b>get_next_hap()</b> to get a string with 1's and 0's instead of a seq object.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Although all reasonable efforts have been taken to ensure the accuracy and reliability of the software and data, the National Human Genome Research Institute (NHGRI) and the U.S. Government does not and cannot warrant the performance or results that may be obtained by using this software or data. NHGRI and the U.S. Government disclaims all warranties as to performance, merchantability or fitness for any particular purpose.</p> <h2>METHODS</h2> <h3>INTERNAL METHODS</h3>
<p><i>_initialize</i></p>
<p>Title : _initialize Usage : $stream = Bio::SeqIO::mbsout-&gt;new($infile) Function: extracts basic information about the file. Returns : Bio::SeqIO object Args : no_og Details	: include 'no_og' flag = 0 if the last population of an mbsout file <br/> contains only one haplotype and you want the last haplotype to be <br/> treated as the outgroup.</p>
<p><i>_read_start</i></p>
<p>Title : _read_start Usage : $stream-&gt;<b>_read_start()</b> Function: reads from the filehandle $stream-&gt;{_filehandle} all information up to the first haplotype (sequence). Returns : void Args : none</p> <h3>Methods to retrieve mbsout data</h3>
<p><i>get_segsites</i></p>
<p>Title : get_segsites Usage : $segsites = $stream-&gt;<b>get_segsites()</b> Function: returns the number segsites in the mbsout file (according to the mbsout header line). Returns : scalar Args : NONE</p>
<p><i>get_current_run_segsites</i></p>
<p>Title : get_current_run_segsites Usage : $segsites = $stream-&gt;<b>get_current_run_segsites()</b> Function: returns the number of segsites in the run of the last read haplotype (sequence). Returns : scalar Args : NONE</p>
<p><i>get_pop_mut_param_per_site</i></p>
<p>Title : get_pop_mut_param_per_site Usage : $pop_mut_param_per_site = $stream-&gt;<b>get_pop_mut_param_per_site()</b> Function: returns 4*N0*mu or the &quot;population mutation parameter per site&quot; Returns : scalar Args : NONE</p>
<p><i>get_pop_recomb_param_per_site</i></p>
<p>Title : get_pop_recomb_param_per_site Usage : $pop_recomb_param_per_site = $stream-&gt;<b>get_pop_recomb_param_per_site()</b> Function: returns 4*N0*r or the &quot;population recombination parameter per site&quot; Returns : scalar Args : NONE</p>
<p><i>get_nsites</i></p>
<p>Title : get_nsites Usage : $nsites = $stream-&gt;<b>get_nsites()</b> Function: returns the number of sites simulated by mbs. Returns : scalar Args : NONE</p>
<p><i>get_selpos</i></p>
<p>Title : get_selpos Usage : $selpos = $stream-&gt;<b>get_selpos()</b> Function: returns the location on the chromosome where the allele is located that was selected for by mbs. Returns : scalar Args : NONE</p>
<p><i>get_nreps</i></p>
<p>Title : get_nreps Usage : $nreps = $stream-&gt;<b>get_nreps()</b> Function: returns the number replications done by mbs on each trajectory file to create the mbsout file. Returns : scalar Args : NONE</p>
<p><i>get_nfiles</i></p>
<p>Title : get_nfiles Usage : $nfiles = $stream-&gt;<b>get_nfiles()</b> Function: returns the number of trajectory files used by mbs to create the mbsout file Returns : scalar Args : NONE</p>
<p><i>get_traj_filename</i></p>
<p>Title : get_traj_filename Usage : $traj_filename = $stream-&gt;<b>get_traj_filename()</b> Function: returns the prefix of the trajectory files used by mbs to create the mbsout file Returns : scalar Args : NONE</p>
<p><i>get_runs</i></p>
<p>Title : get_runs Usage : $runs = $stream-&gt;<b>get_runs()</b> Function: returns the number of runs in the mbsout file Returns : scalar Args : NONE</p>
<p><i>get_Positions</i></p>
<p>Title : get_Positions Usage : @positions = $stream-&gt;<b>get_Positions()</b> Function: returns an array of the names of each segsite of the run of the last read hap. Returns : array Args : NONE</p>
<p><i>get_tot_run_haps</i></p>
<p>Title : get_tot_run_haps Usage : $number_of_haps_per_run = $stream-&gt;<b>get_tot_run_haps()</b> Function: returns the number of haplotypes (sequences) in each run of the mbsout file. Returns : scalar &gt;= 0 Args : NONE</p>
<p><i>get_mbs_info_line</i></p>
<p>Title : get_mbs_info_line Usage : $mbs_info_line = $stream-&gt;<b>get_mbs_info_line()</b> Function: returns the header line of the mbsout file. Returns : scalar Args : NONE</p>
<p><i>tot_haps</i></p>
<p>Title : tot_haps Usage : $number_of_haplotypes_in_file = $stream-&gt;<b>tot_haps()</b> Function: returns the number of haplotypes (sequences) in the mbsout file. Information gathered from mbsout header line. Returns : scalar Args : NONE</p>
<p><i>next_run_num</i></p>
<p>Title : next_run_num Usage : $next_run_number = $stream-&gt;<b>next_run_num()</b> Function: returns the number of the mbs run that the next haplotype (sequence) <br/> will be taken from (starting at 1). Returns undef if the complete <br/> file has been read. Returns : scalar &gt; 0 or undef Args : NONE</p>
<p><i>get_last_haps_run_num</i></p>
<p>Title : get_last_haps_run_num Usage : $last_haps_run_number = $stream-&gt;<b>get_last_haps_run_num()</b> Function: returns the number of the ms run that the last haplotype (sequence) <br/> was taken from (starting at 1). Returns undef if no hap has been <br/> read yet. Returns : scalar &gt; 0 or undef Args : NONE</p>
<p><i>get_last_read_hap_num</i></p>
<p>Title : get_last_read_hap_num Usage : $last_read_hap_num = $stream-&gt;<b>get_last_read_hap_num()</b> <br/> Function: returns the number (starting with 1) of the last haplotype <br/> read from the mbs file Returns : scalar &gt;= 0 Args : NONE Details	: 0 means that no haplotype has been read yet.</p>
<p><i>outgroup</i></p>
<p>Title : outgroup Usage : $outgroup = $stream-&gt;<b>outgroup()</b> Function: returns '1' if the mbsout object has an outgroup. Returns '0' <br/> otherwise. Returns : 1 or 0, currently always 0 Args : NONE Details	: This method will return '1' only if the last population in the mbsout <br/> file contains only one haplotype. If the last population is not an <br/> outgroup then create the mbsout object using 'no_outgroup' as input <br/> parameter for <b>new()</b> (see mbsout-&gt;<b>new()</b>).</p>

<pre>          Currently there exists no way of introducing an outgroup into an mbs 
          file, so this function will always return '0'.
</pre>
<p><i>get_next_seq</i></p>
<p>Title : get_next_seq Usage : $seq = $stream-&gt;<b>get_next_seq()</b> Function: reads and returns the next sequence (haplotype) in the stream Returns : Bio::Seq object Args : NONE Note	: This function is included only to conform to convention. It only <br/> calls <b>next_hap()</b> and passes on that method's return value. Use <br/> <b>next_hap()</b> instead for better performance.</p>
<p><i>get_next_hap</i></p>
<p>Title : get_next_hap Usage : $seq = $stream-&gt;<b>get_next_hap()</b> Function: reads and returns the next sequence (haplotype) in the stream. Returns <br/> void if all sequences in stream have been read. Returns : Bio::Seq object Args : NONE Note	: Use this instead of <b>get_next_seq()</b>.</p>
<p><i>get_next_run</i></p>
<p>Title : get_next_run Usage : @seqs = $stream-&gt;<b>get_next_run()</b> Function: reads and returns all the remaining sequences (haplotypes) in the mbs <br/> run of the next sequence. Returns : array of Bio::Seq objects Args : NONE</p> <h3>METHODS TO RETRIEVE CONSTANTS</h3>
<p><i>base_conversion_table</i></p>
<p>Title : get_base_conversion_table Usage : $table_hash_ref = $stream-&gt;<b>get_base_conversion_table()</b> Function: returns a reference to a hash. The keys of the hash are the letters <br/> 'A','T','G','C'. The values associated with each key are the value <br/> that each letter in the sequence of a seq object returned by a <br/> Bio::SeqIO::mbsout stream should be translated to. Returns : reference to a hash Args : NONE Synopsis:</p>

<pre>        # retrieve the Bio::Seq object's sequence
        my $haplotype = $seq-&gt;seq;
        my $rh_base_conversion_table = $stream-&gt;get_base_conversion_table();
        
        # need to convert all letters to their corresponding numbers.
        foreach my $base (keys %{$rh_base_conversion_table}){
                $haplotype =~ s/($base)/$rh_base_conversion_table-&gt;{$base}/g;
        }
        
        # $haplotype is now an ms style haplotype. (e.g. '100101101455')
</pre>
