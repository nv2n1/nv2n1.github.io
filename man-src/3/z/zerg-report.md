---
title: "Zerg::Report(3)"
name: "zerg-report"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zerg-report/"
description: "Zerg::Report – get attributes from a BLAST file in a data structure"
---

<p>Zerg::Report – get attributes from a BLAST file in a data structure</p> <h2>SYNOPSIS</h2>
<pre><code>  use Zerg::Report;
  
  my $zerg_report = new Zerg::Report("output.blastn");
  
  while($r=$zerg_report-&gt;getReport())
  { 
    foreach my $hit (@{$r-&gt;{hits}})
    {
      foreach my $hsp (@{$hit-&gt;{hsps}})
      {
        print "$r-&gt;{query_name} $hit-&gt;{subject_name} $hsp-&gt;{score_bits}\n";
      }
    }
  }
  $zerg_report-&gt;closeFile();</code></pre><h2>DESCRIPTION</h2>
<pre>  Zerg::Report uses Zerg to parse a file - or STDIN if file is not given -
  containing one or multiple BLAST reports and, for each report, stores
  the obtained fields in a data structure made of arrays and hashes.
  Please consult the Zerg man page to see which fields are extracted.
  The method getReport() reads a BLAST report from the input file and
  returns a reference to a data structure like the one in the example
  below. When no report is found, it returns undef. It dies from
  syntax errors in BLAST reports with a stack backtrace.
  Example of a data structure returned by getReport():
  
  $r = {
          'query_name' =&gt; 'ME1-0081T-R227-B12-U.G',
          'blast_version' =&gt; 'BLASTX 1.3.6 [2002-03-05]',
          'byte_offset' =&gt; 4981,
          'query_length' =&gt; '444',
          'query_annotation' =&gt; ''
          'round_begins' =&gt; [ 0, 129, 201 ], # indicates the first hit in each round of iterated blast
          'hits' =&gt; [
                      {
                        'subject_annotation' =&gt; '(NC_003210) similar to cation (calcium) transporting ATPase [Listeria monocytogenes EGD-e]',
                        'hsps' =&gt; [
                                    {
                                      'query_end' =&gt; '82',
                                      'subject_ali' =&gt; 'ASELEIFAALIECEA-GSTDYDGMLAVASVVMNRVNHRYYPDTITGVIYQSGQFSPVASGKLDKVLKRGIKSSCLEVAKDA',
                                      'query_ali' =&gt; 'DAQTRKLAAIAYGEASGANDANEIGGIAWAVANRARAWGGK-TVDGLLAADPNYTYAVKDG-NQRYAKLMKATEAAIAADP',
                                      'subject_end' =&gt; '328',
                                      'identities' =&gt; '15',
                                      'score' =&gt; '87',
                                      'percent_positives' =&gt; '41',
                                      'gaps' =&gt; '3',
                                      'score_bits' =&gt; '37.9',
                                      'alignment_length' =&gt; '81',
                                      'evalue' =&gt; '0.40',
                                      'percent_identities' =&gt; '18',
                                      'positives' =&gt; '34',
                                      'query_start' =&gt; '4',
                                      'subject_start' =&gt; '249'
                                    }
                                  ],
                        'subject_length' =&gt; '880',
                        'subject_name' =&gt; 'gi|16802882|ref|NP_464367.1|'
                      },
                    ],
        };
</pre> <h2>AUTHORS</h2>
<p>Apu� Paquola &lt;apua@iq.usp.br&gt;, Abimael Machado &lt;abimael@iq.usp.br&gt; IQ-USP Bioinformatics Lab</p>
<p>Laszlo Kajan &lt;lkajan@rostlab.org&gt;, Technical University of Munich, Germany</p> <h2>SEE ALSO</h2>
<p>Zerg</p>
