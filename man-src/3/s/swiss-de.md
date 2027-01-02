---
title: "SWISS::DE(3)"
name: "swiss-de"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-de/"
description: "SWISS::DE.pm"
---

<p>SWISS::DE.pm</p> <h2>Description</h2>
<p>Each DE object represents one protein name. The container object for all names of an entry is SWISS::DEs</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>The raw text of the protein name. Note: as SwissKnife works with both new and old DE line formats, for backward rcompatibility, with both formats everything is parsed and stored the same way as it was with the old format. Therefore the raw text for a name of type 'EC' e.g. 6.3.5.5 will be &quot;EC 6.3.5.5&quot; (instead of &quot;6.3.5.5&quot;). Other strings only present in old DE line text format ('precursor' flag and 'Allergen', 'antigen' strings) are also added in the stored raw text. The safe method to get the DE text is &quot;toText&quot; (with both the new and old DE line format), which for &quot;EC=6.3.5.5&quot; (new DE line format), will return &quot;6.3.5.5&quot; (DE object of 'EC' type). For &quot;(EC 6.3.5.5)&quot; (old DE line format), will return &quot;EC 6.3.5.5&quot;</dd> 
<dt>&quot;category&quot;</dt> 
<dd>The category of the protein name: 'RecName', 'AltName', 'SubName' (TrEMBL only)  <pre> DE   RecName: Full=CAD protein;
 DE            Short=CAD;
 
 Here both names (DE objects), are of category 'RecName'
    </pre> <p>Category can be set/modified using category(string)</p> <p>Note: with the old DE line format, this field is undef</p> </dd> 
<dt>&quot;type&quot;</dt> 
<dd>The type of the protein name: 'Full', 'Short', 'EC' 'Allergen', 'CD_antigen', 'Biotech','INN'  <pre> DE   RecName: Full=CAD protein;
 DE            Short=CAD;
 
 Here the first name (DE object), is of type 'Full', the second one 
 is of type 'Short'
    </pre> <p>Type can be set/modified using type(string)</p> <p>Note: with the old DE line format, this field is undef</p> </dd>
</dl> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText ($addParen)</dt> 
<dd> <pre> addParen : (meaningful only with old DE line format) if set to true, 
 the name will be surrounded by parentheses, but not the evidence 
 tags, e.g. : '(UMP SYNTHASE){E1}'.
    </pre> </dd>
</dl> <h2>Evidence Tags</h2>
<p>Each protein name (DE object) can have independent evidence tags.</p>

<pre> DE   SubName: Full=Histone H3{EI1};
 DE            EC=3.4.21.9{EC3};
 DE   AltName: Full=Enterokinase{EC5};
</pre>
<p>The following methods have their prototype defined in SWISS::BaseClass instead of the direct parent of SWISS::DEs, SWISS::ListBase :</p>

<pre> addEvidenceTag
 deleteEvidenceTags
 getEvidenceTags
 getEvidenceTagsString
 hasEvidenceTag
 setEvidenceTags
</pre>
<p>example :</p>

<pre> $evidenceTag = $entry-&gt;Stars-&gt;EV-&gt;addEvidence('P', 'DEfix', '-', 'v1.3');
 $entry-&gt;DEs-&gt;head-&gt;addEvidenceTag($evidenceTag);
</pre>
<p>The easiest way to read the evidence tags of a protein name is to use c&lt;getEvidenceTagsString&gt; that will return the evidence tags as a string with the enclosing {} brackets. If there are no evidence tags, will return an empty string.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 165:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd>
</dl>
