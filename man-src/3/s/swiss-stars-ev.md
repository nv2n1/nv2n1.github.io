---
title: "SWISS::Stars::EV(3)"
name: "swiss-stars-ev"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-stars-ev/"
description: "SWISS::Stars::EV.pm"
---

<h3>new</h3> <h3>fromText</h3> <h3>toText</h3> <h3>sort</h3> <h3>addEvidence( $evcode, $src, $author [, $date] )</h3>
<pre> Title:    addEvidence
 Usage:    $evidenceTag = $entry-&gt;Stars-&gt;EV-&gt;addEvidence($evcode, 
                                                         $src, 
                                                         $author 
                                                         [, $date])
 Function: adds the evidence to the EV block if it does not yet exist 
           or returns the correct evidence tag if the evidence already exists, 
           possibly with a different date.
 Args:    $evcode: the evidence code. e.g. ECO:0000269
          $src:    the source. e.g. PubMed:11433298 
          $author: the author (initials). e.g. XXX p.s. For programs this could be '-'.
          $date: optional. If present, it must be in standard SWISS-PROT 
                 date format. If not present the current date will be used.
 Returns: The correct evidence tag.
</pre> <h3>updateEvidence( $evcode, $src, $author [, $date] )</h3>
<pre> Title:    updateEvidence
 Usage:    $evidenceTag = $entry-&gt;Stars-&gt;EV-&gt;updateEvidence($evcode, 
                                                            $src, 
                                                            $author 
                                                            [, $date])
 Function: updates the evidence to the EV block to $date or inserts it 
           if it does not yet exist.
 Args:    $evcode: the evidence code. e.g. ECO:0000269
          $src:    the source. e.g. PubMed:11433298 
          $author: the author (initials). e.g. XXX p.s. For programs this could be '-'.
          $date: optional. If present, it must be in standard SWISS-PROT 
                 date format. If not present the current date will be used.
 Returns: The correct evidence tag.
</pre> <h2>Name</h2>
<p>SWISS::Stars::EV.pm</p> <h2>Description</h2>
<p><b>SWISS/Stars/EV.pm</b> represents the evidence section within an SWISS-PROT + TrEMBL entry. See http://www3.ebi.ac.uk/~sp/intern/projects/evidenceTags/index.html</p>
<p>For a usage example, see evTest.pl in the Swissknife package.</p>  <h2>Attributes</h2>
<dl> 
<dt>&quot;list&quot; Each element of the list describes one evidence, itself represented as an array.</dt> 

</dl>
