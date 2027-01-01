---
title: "Bio::Tools::PrositeScan(3)"
name: "bio-tools-prositescan"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-prositescan/"
description: "Bio::Tools::PrositeScan – Parser for ps_scan result"
---

<p>Bio::Tools::PrositeScan – Parser for ps_scan result</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::PrositeScan;
  my $factory = Bio::Tools::PrositeScan-&gt;new(
      -file   =&gt; 'out.PrositeScan',
      -format =&gt; 'fasta'
  );
  while(my $match = $factory-&gt;next_prediction){
      #  $match is a Bio::SeqFeature::FeaturePair
      # Sequence ID
      my $seq_id = $match-&gt;seq_id;
      # PROSITE accession number
      my $psac = $match-&gt;hseq_id;
      # Coordinates
      my @coords = ( $match-&gt;start, $match-&gt;end );
      # Subsequence
      my $seq = $match-&gt;feature1-&gt;seq;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser of the output of the ps_scan program. It takes either a file handle or a file name, and returns a Bio::SeqFeature::FeaturePair object.</p>
<p>Note that the current implementation parses the entire file at once.</p> <h2>AUTHOR</h2>
<p>Juguang Xiao, juguang@tll.org.sg</p> <h2>SEE ALSO</h2>
<ul> <li>ps_scan software &lt;ftp://ftp.expasy.org/databases/prosite/ps_scan&gt;</li> <li>PROSITE User Manual &lt;http://prosite.expasy.org/prosuser.html&gt;</li>
</ul> <h3>new</h3>
<pre>  Title   : new
  Usage   : Bio::Tools::PrositeScan-&gt;new(-file =&gt; 'out.PrositeScan');
            Bio::Tools::PrositeScan-&gt;new(-fh =&gt; \*FH);
  Returns : L&lt;Bio::Tools::PrositeScan&gt;
  Args    : -format =&gt; string representing the format type for the
                       ps_scan output, REQUIRED
</pre>
<p>The &quot;-format&quot; argument must currently be set to &quot;fasta&quot; since this is the only parser implemented. This corresponds with using the ps_scan arguments &quot;-o fasta&quot;.</p> <h3>next_prediction</h3>
<pre>  Title   : new
  Usage   :
      while($result = $factory-&gt;next_prediction){
          ;
      }
  Returns : a Bio::SeqFeature::FeaturePair object where
            feature1 is the matched subsequence and
            feature2 is the PROSITE accession number.
            See &lt;http://prosite.expasy.org/prosuser.html#conv_ac&gt;.
</pre>
