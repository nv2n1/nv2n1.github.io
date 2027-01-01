---
title: "Bio::Align::AlignI(3)"
name: "bio-align-aligni"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-align-aligni/"
description: "Bio::Align::AlignI – An interface for describing sequence alignments."
---

<p>Bio::Align::AlignI – An interface for describing sequence alignments.</p> <h2>SYNOPSIS</h2>
<pre><code>  # get a Bio::Align::AlignI somehow - typically using Bio::AlignIO system
  # some descriptors
  print $aln-&gt;length, "\n";
  print $aln-&gt;num_residues, "\n";
  print $aln-&gt;is_flush, "\n";
  print $aln-&gt;num_sequences, "\n";
  print $aln-&gt;percentage_identity, "\n";
  print $aln-&gt;consensus_string(50), "\n";
  # find the position in the alignment for a sequence location
  $pos = $aln-&gt;column_from_residue_number('1433_LYCES', 14); # = 6;
  # extract sequences and check values for the alignment column $pos
  foreach $seq ($aln-&gt;each_seq) {
      $res = $seq-&gt;subseq($pos, $pos);
      $count{$res}++;
  }
  foreach $res (keys %count) {
      printf "Res: %s  Count: %2d\n", $res, $count{$res};
  }</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes the basis for alignment objects.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Ewan Birney, birney@ebi.ac.uk Heikki Lehvaslaiho, heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>Modifier methods</h2>
<p>These methods modify the MSE by adding, removing or shuffling complete sequences.</p> <h3>add_seq</h3>
<pre> Title     : add_seq
 Usage     : $myalign-&gt;add_seq($newseq);
 Function  : Adds another sequence to the alignment. *Does not* align
             it - just adds it to the hashes.
 Returns   : None
 Argument  : a Bio::LocatableSeq object
             order (optional)
</pre>
<p>See Bio::LocatableSeq for more information.</p> <h3>remove_seq</h3>
<pre> Title     : remove_seq
 Usage     : $aln-&gt;remove_seq($seq);
 Function  : Removes a single sequence from an alignment
 Returns   :
 Argument  : a Bio::LocatableSeq object
</pre> <h3>purge</h3>
<pre> Title   : purge
 Usage   : $aln-&gt;purge(0.7);
 Function:
           Removes sequences above whatever %id.
           This function will grind on large alignments. Beware!
           (perhaps not ideally implemented)
 Example :
 Returns : An array of the removed sequences
 Argument:
</pre> <h3>sort_alphabetically</h3>
<pre> Title     : sort_alphabetically
 Usage     : $ali-&gt;sort_alphabetically
 Function  :
             Changes the order of the alignment to alphabetical on name
             followed by numerical by number.
 Returns   : an array
 Argument  :
</pre> <h2>Sequence selection methods</h2>
<p>Methods returning one or more sequences objects.</p> <h3>each_seq</h3>
<pre> Title     : each_seq
 Usage     : foreach $seq ( $align-&gt;each_seq() )
 Function  : Gets an array of Seq objects from the alignment
 Returns   : an array
 Argument  :
</pre> <h3>each_alphabetically</h3>
<pre> Title     : each_alphabetically
 Usage     : foreach $seq ( $ali-&gt;each_alphabetically() )
 Function  :
             Returns an array of sequence object sorted alphabetically
             by name and then by start point.
             Does not change the order of the alignment
 Returns   :
 Argument  :
</pre> <h3>each_seq_with_id</h3>
<pre> Title     : each_seq_with_id
 Usage     : foreach $seq ( $align-&gt;each_seq_with_id() )
 Function  :
             Gets an array of Seq objects from the
             alignment, the contents being those sequences
             with the given name (there may be more than one)
 Returns   : an array
 Argument  : a seq name
</pre> <h3>get_seq_by_pos</h3>
<pre> Title     : get_seq_by_pos
 Usage     : $seq = $aln-&gt;get_seq_by_pos(3) # third sequence from the alignment
 Function  :
             Gets a sequence based on its position in the alignment.
             Numbering starts from 1.  Sequence positions larger than
             num_sequences() will throw an error.
 Returns   : a Bio::LocatableSeq object
 Argument  : positive integer for the sequence position
</pre> <h2>Create new alignments</h2>
<p>The result of these methods are horizontal or vertical subsets of the current MSE.</p> <h3>select</h3>
<pre> Title     : select
 Usage     : $aln2 = $aln-&gt;select(1, 3) # three first sequences
 Function  :
             Creates a new alignment from a continuous subset of
             sequences.  Numbering starts from 1.  Sequence positions
             larger than num_sequences() will throw an error.
 Returns   : a Bio::SimpleAlign object
 Argument  : positive integer for the first sequence
             positive integer for the last sequence to include (optional)
</pre> <h3>select_noncont</h3>
<pre> Title     : select_noncont
 Usage     : $aln2 = $aln-&gt;select_noncont(1, 3) # first and 3rd sequences
 Function  :
             Creates a new alignment from a subset of
             sequences.  Numbering starts from 1.  Sequence positions
             larger than num_sequences() will throw an error.
 Returns   : a Bio::SimpleAlign object
 Args      : array of integers for the sequences
</pre> <h3>slice</h3>
<pre> Title     : slice
 Usage     : $aln2 = $aln-&gt;slice(20, 30)
 Function  :
             Creates a slice from the alignment inclusive of start and
             end columns.  Sequences with no residues in the slice are
             excluded from the new alignment and a warning is printed.
             Slice beyond the length of the sequence does not do
             padding.
 Returns   : a Bio::SimpleAlign object
 Argument  : positive integer for start column
             positive integer for end column
</pre> <h2>Change sequences within the MSE</h2>
<p>These methods affect characters in all sequences without changing the alignment.</p> <h3>map_chars</h3>
<pre> Title     : map_chars
 Usage     : $ali-&gt;map_chars('\.','-')
 Function  :
             Does a s/$arg1/$arg2/ on the sequences. Useful for gap
             characters
             Notice that the &quot;from&quot; (arg1) is interpreted as a regex,
             so be careful about quoting meta characters (e.g.
             $ali-&gt;map_chars('.', '-') won't do what you want)
 Returns   : None
 Argument  : 'from' rexexp
             'to' string
</pre> <h3>uppercase</h3>
<pre> Title     : uppercase()
 Usage     : $ali-&gt;uppercase()
 Function  : Sets all the sequences to uppercase
 Returns   :
 Argument  :
</pre> <h3>match_line</h3>
<pre> Title    : match_line()
 Usage    : $align-&gt;match_line()
 Function : Generates a match line - much like consensus string
            except that a line indicating the '*' for a match.
 Argument : (optional) Match line characters ('*' by default)
            (optional) Strong match char (':' by default)
            (optional) Weak match char ('.' by default)
</pre> <h3>match</h3>
<pre> Title     : match()
 Usage     : $ali-&gt;match()
 Function  :
             Goes through all columns and changes residues that are
             identical to residue in first sequence to match '.'
             character. Sets match_char.
             USE WITH CARE: Most MSE formats do not support match
             characters in sequences, so this is mostly for output
             only. NEXUS format (Bio::AlignIO::nexus) can handle
             it.
 Returns   : 1
 Argument  : a match character, optional, defaults to '.'
</pre> <h3>unmatch</h3>
<pre> Title     : unmatch()
 Usage     : $ali-&gt;unmatch()
 Function  :
             Undoes the effect of method match. Unsets match_char.
 Returns   : 1
 Argument  : a match character, optional, defaults to '.'
</pre> <h2>MSE attibutes</h2>
<p>Methods for setting and reading the MSE attributes.</p>
<p>Note that the methods defining character semantics depend on the user to set them sensibly. They are needed only by certain input/output methods. Unset them by setting to an empty string ('').</p> <h3>id</h3>
<pre> Title     : id
 Usage     : $myalign-&gt;id(&quot;Ig&quot;)
 Function  : Gets/sets the id field of the alignment
 Returns   : An id string
 Argument  : An id string (optional)
</pre> <h3>missing_char</h3>
<pre> Title     : missing_char
 Usage     : $myalign-&gt;missing_char(&quot;?&quot;)
 Function  : Gets/sets the missing_char attribute of the alignment
             It is generally recommended to set it to 'n' or 'N'
             for nucleotides and to 'X' for protein.
 Returns   : An missing_char string,
 Argument  : An missing_char string (optional)
</pre> <h3>match_char</h3>
<pre> Title     : match_char
 Usage     : $myalign-&gt;match_char('.')
 Function  : Gets/sets the match_char attribute of the alignment
 Returns   : An match_char string,
 Argument  : An match_char string (optional)
</pre> <h3>gap_char</h3>
<pre> Title     : gap_char
 Usage     : $myalign-&gt;gap_char('-')
 Function  : Gets/sets the gap_char attribute of the alignment
 Returns   : An gap_char string, defaults to '-'
 Argument  : An gap_char string (optional)
</pre> <h3>symbol_chars</h3>
<pre> Title   : symbol_chars
 Usage   : my @symbolchars = $aln-&gt;symbol_chars;
 Function: Returns all the seen symbols (other than gaps)
 Returns : array of characters that are the seen symbols
 Argument: boolean to include the gap/missing/match characters
</pre> <h2>Alignment descriptors</h2>
<p>These read only methods describe the MSE in various ways.</p> <h3>consensus_string</h3>
<pre> Title     : consensus_string
 Usage     : $str = $ali-&gt;consensus_string($threshold_percent)
 Function  : Makes a strict consensus
 Returns   : consensus string
 Argument  : Optional threshold ranging from 0 to 100.
             The consensus residue has to appear at least threshold %
             of the sequences at a given location, otherwise a '?'
             character will be placed at that location.
             (Default value = 0%)
</pre> <h3>consensus_iupac</h3>
<pre> Title     : consensus_iupac
 Usage     : $str = $ali-&gt;consensus_iupac()
 Function  :
             Makes a consensus using IUPAC ambiguity codes from DNA
             and RNA. The output is in upper case except when gaps in
             a column force output to be in lower case.
             Note that if your alignment sequences contain a lot of
             IUPAC ambiquity codes you often have to manually set
             alphabet.  Bio::PrimarySeq::_guess_type thinks they
             indicate a protein sequence.
 Returns   : consensus string
 Argument  : none
 Throws    : on protein sequences
</pre> <h3>is_flush</h3>
<pre> Title     : is_flush
 Usage     : if( $ali-&gt;is_flush() )
           :
           :
 Function  : Tells you whether the alignment
           : is flush, ie all of the same length
           :
           :
 Returns   : 1 or 0
 Argument  :
</pre> <h3>length</h3>
<pre> Title     : length()
 Usage     : $len = $ali-&gt;length()
 Function  : Returns the maximum length of the alignment.
             To be sure the alignment is a block, use is_flush
 Returns   : integer
 Argument  :
</pre> <h3>maxname_length</h3>
<pre> Title     : maxname_length
 Usage     : $ali-&gt;maxname_length()
 Function  :
             Gets the maximum length of the displayname in the
             alignment. Used in writing out various MSE formats.
 Returns   : integer
 Argument  :
</pre> <h3>num_residues</h3>
<pre> Title     : num_residues
 Usage     : $no = $ali-&gt;num_residues
 Function  : number of residues in total in the alignment
 Returns   : integer
 Argument  :
 Note      : replaces no_residues
</pre> <h3>num_sequences</h3>
<pre> Title     : num_sequences
 Usage     : $depth = $ali-&gt;num_sequences
 Function  : number of sequence in the sequence alignment
 Returns   : integer
 Argument  : None
 Note      : replaces no_sequences
</pre> <h3>percentage_identity</h3>
<pre> Title   : percentage_identity
 Usage   : $id = $align-&gt;percentage_identity
 Function: The function calculates the percentage identity of the alignment
 Returns : The percentage identity of the alignment (as defined by the
           implementation)
 Argument: None
</pre> <h3>overall_percentage_identity</h3>
<pre> Title   : overall_percentage_identity
 Usage   : $id = $align-&gt;overall_percentage_identity
 Function: The function calculates the percentage identity of
           the conserved columns
 Returns : The percentage identity of the conserved columns
 Args    : None
</pre> <h3>average_percentage_identity</h3>
<pre> Title   : average_percentage_identity
 Usage   : $id = $align-&gt;average_percentage_identity
 Function: The function uses a fast method to calculate the average
           percentage identity of the alignment
 Returns : The average percentage identity of the alignment
 Args    : None
</pre> <h2>Alignment positions</h2>
<p>Methods to map a sequence position into an alignment column and back. <b>column_from_residue_number()</b> does the former. The latter is really a property of the sequence object and can done using Bio::LocatableSeq::location_from_column:</p>

<pre>    # select somehow a sequence from the alignment, e.g.
    my $seq = $aln-&gt;get_seq_by_pos(1);
    #$loc is undef or Bio::LocationI object
    my $loc = $seq-&gt;location_from_column(5);
</pre> <h3>column_from_residue_number</h3>
<pre> Title   : column_from_residue_number
 Usage   : $col = $ali-&gt;column_from_residue_number( $seqname, $resnumber)
 Function:
           This function gives the position in the alignment
           (i.e. column number) of the given residue number in the
           sequence with the given name. For example, for the
           alignment
             Seq1/91-97 AC..DEF.GH
             Seq2/24-30 ACGG.RTY..
             Seq3/43-51 AC.DDEFGHI
           column_from_residue_number( &quot;Seq1&quot;, 94 ) returns 6.
           column_from_residue_number( &quot;Seq2&quot;, 25 ) returns 2.
           column_from_residue_number( &quot;Seq3&quot;, 50 ) returns 9.
           An exception is thrown if the residue number would lie
           outside the length of the alignment
           (e.g. column_from_residue_number( &quot;Seq2&quot;, 22 )
          Note: If the parent sequence is represented by more than one
          alignment sequence and the residue number is present in
          them, this method finds only the first one.
 Returns : A column number for the position in the alignment of the
           given residue in the given sequence (1 = first column)
 Args    : A sequence id/name (not a name/start-end)
           A residue number in the whole sequence (not just that
           segment of it in the alignment)
</pre> <h2>Sequence names</h2>
<p>Methods to manipulate the display name. The default name based on the sequence id and subsequence positions can be overridden in various ways.</p> <h3>displayname</h3>
<pre> Title     : displayname
 Usage     : $myalign-&gt;displayname(&quot;Ig&quot;, &quot;IgA&quot;)
 Function  : Gets/sets the display name of a sequence in the alignment
           :
 Returns   : A display name string
 Argument  : name of the sequence
             displayname of the sequence (optional)
</pre> <h3>set_displayname_count</h3>
<pre> Title     : set_displayname_count
 Usage     : $ali-&gt;set_displayname_count
 Function  :
             Sets the names to be name_# where # is the number of
             times this name has been used.
 Returns   : None
 Argument  : None
</pre> <h3>set_displayname_flat</h3>
<pre> Title     : set_displayname_flat
 Usage     : $ali-&gt;set_displayname_flat()
 Function  : Makes all the sequences be displayed as just their name,
             not name/start-end
 Returns   : 1
 Argument  : None
</pre> <h3>set_displayname_normal</h3>
<pre> Title     : set_displayname_normal
 Usage     : $ali-&gt;set_displayname_normal()
 Function  : Makes all the sequences be displayed as name/start-end
 Returns   : None
 Argument  : None
</pre>
