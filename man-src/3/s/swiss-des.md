---
title: "SWISS::DEs(3)"
name: "swiss-des"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-des/"
description: "SWISS::DEs.pm"
---

<p>SWISS::DEs.pm</p> <h2>Description</h2>
<p><b>SWISS::DEs</b> represents the DE lines of a UniProt Knowledgebase (Swiss-Prot + TrEMBL) entry as specified in the user manual http://www.expasy.org/sprot/userman.html.</p>
<p>The DEs object basically holds lists of DE objects, each of them representing a protein name element. The &quot;elements&quot;, &quot;hasFragment&quot;, &quot;Includes&quot; and &quot;Contains&quot; attributes/methods work as follows :</p>

<pre> DE   RecName: Full=CAD protein;
 DE            Short=CAD;
 DE   AltName: Full=Protein rudimentary;
 DE   Includes:
 DE     RecName: Full=Glutamine-dependent carbamoyl-phosphate synthase;
 DE              EC=6.3.5.5;
 DE   Includes:
 DE     RecName: Full=Aspartate carbamoyltransferase;
 DE              EC=2.1.3.2;
 DE   Flags: Fragment;
 -= Entry::DEs =-
 elements (for each DE object, see SWISS::DE.pm documentation) :
    toText:    &quot;CAD protein&quot;,  &quot;CAD&quot;,       &quot;Protein rudimentary&quot;
    category:  &quot;RecName&quot;,      &quot;RecName&quot;,   &quot;AltName&quot;
    type:      &quot;Full&quot;,         &quot;Short&quot;      &quot;Full&quot;    
 hasFragment : &quot;Fragment&quot;
 Includes : ListBase of DEs (child1, child2)
 Contains : empty ListBase
 -= child1 =-    
 elements (for each DE object) :
    toText:    &quot;Glutamine-dependent carbamoyl-
                phosphate synthase&quot;,            &quot;6.3.5.5&quot;
    category:  &quot;RecName&quot;,                       &quot;RecName&quot;,
    type:      &quot;Full&quot;,                          &quot;EC&quot;   
 hasFragment : undef
 -= child2 =-    
 elements (for each DE object) :
    toText:    &quot;Aspartate carbamoyltransferase&quot;,  &quot;2.1.3.2&quot;
    category:  &quot;RecName&quot;,                         &quot;RecName&quot;,
    type:      &quot;Full&quot;,                            &quot;EC&quot;  
 hasFragment : undef
</pre>
<p>Note: the old unstructured DE format can still be used, and will be parsed the same way into DE objects (but without setting their attributes 'category' and 'type'.</p>

<pre> DE   CAD protein (Protein rudimentary) [Includes: Glutamine-dependent
 DE   carbamoyl-phosphate synthase (EC 6.3.5.5); Aspartate
 DE   carbamoyltransferase (EC 2.1.3.2)] (Fragment).
</pre> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>The (raw) text of the DE line (without the 'DE ' line type prefixes)</dd> 
<dt>&quot;list&quot;</dt> 
<dd>Array reference to the SWISS::DE objects containing the different names for the entry. The first element of the list is the recommended name. Note: use &quot;elements&quot; method (inherited from ListBase) to get (and loop through) the array of DE objetcs.</dd> 
<dt>&quot;Includes&quot;</dt> 
 
<dt>&quot;Contains&quot;</dt> 
<dd>Each of these is a SWISS::ListBase object whose list contains a SWISS::DEs object for each 'child' of the protein (i.e. peptide or functional domain). See the UniProtKB user manual for an explanation. It is possible to have both Includes and Contains in a single entry:  <pre> DE   RecName: Full=Arginine biosynthesis bifunctional protein argJ;
 DE   Includes:
 DE     RecName: Full=Glutamate N-acetyltransferase;
 DE              EC=2.3.1.35;
 DE     AltName: Full=Ornithine acetyltransferase;
 DE              Short=OATase;
 DE     AltName: Full=Ornithine transacetylase;
 DE   Includes:
 DE     RecName: Full=Amino-acid acetyltransferase;
 DE              EC=2.3.1.1;
 DE     AltName: Full=N-acetylglutamate synthase;
 DE              Short=AGS;
 DE     RecName: Full=Arginine biosynthesis bifunctional protein argJ alpha chain;
 DE   Contains:
 DE     RecName: Full=Arginine biosynthesis bifunctional protein argJ beta chain;
    </pre> </dd> 
<dt>&quot;hasFragment&quot;</dt> 
<dd>Contains 'Fragment' or 'Fragments' (evaluates to true) if the DE lines contain the 'Fragment(s)' indication (in 'Flags:' line with the new DE line format), otherwise evaluates to false. Compare to the more robust Entry::isFragment which also checks the FT lines for a NON_CONS or NON_TER.</dd> 
<dt>&quot;isPrecursor&quot;</dt> 
<dd>Returns 1 if the flag 'Precursor' is present (undef if not). Note: only with new DE line format.</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl> <h2>Evidence Tags</h2>
<p>With the new DE line format, each DE element can have distinct evidence tags, which are stored in the DE object themself (see SWISS::DE.pm documentation). The evidence tags for the 'Flags' line are stored in the parent DEs object itself. With the old DE line format, since the DE line did not have a fixed syntax in TrEMBL, it is impossible to reliably assign evidence tags separately to the different elements of the DE lines. Therefore, the DE line can only be evidence tagged as a whole, and the following methods have their prototype defined in SWISS::BaseClass instead of the direct parent of SWISS::DEs, SWISS::ListBase :</p>

<pre> addEvidenceTag
 deleteEvidenceTags
 getEvidenceTags
 getEvidenceTagsString
 hasEvidenceTag
 setEvidenceTags
</pre>
<p>example :</p>

<pre> $evidenceTag = $entry-&gt;Stars-&gt;EV-&gt;addEvidence('P', 'DEfix', '-', 'v1.3');
 # add global DE evtag if old DE line format, 'Flags' evtag if new format
 $entry -&gt; DEs -&gt; addEvidenceTag($evidenceTag);
</pre>
