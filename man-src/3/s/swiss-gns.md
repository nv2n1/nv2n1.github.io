---
title: "SWISS::GNs(3)"
name: "swiss-gns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-gns/"
description: "SWISS::GNs.pm"
---

<p>SWISS::GNs.pm</p> <h2>Description</h2>
<p><b>SWISS::GNs</b> represents the GN lines within an SWISS-PROT + TrEMBL entry as specified in the user manual <br/> http://www.expasy.org/sprot/userman.html . The GNs object is a container object which holds a list of SWISS::GeneGroup objects.</p> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;list&quot;</dt> 
<dd> <pre>  Each list element is a SWISS::GeneGroup object.
    </pre> </dd> 
<dt>&quot;and&quot; <i>(deprecated, for old format only)</i></dt> 
<dd> <pre>  Delimiter used between genes. Defaults to &quot; AND &quot;.
    </pre> </dd> 
<dt>&quot;or&quot; <i>(deprecated, for old format only)</i></dt> 
<dd> <pre>  Delimiter used between gene names. Defaults to &quot; OR &quot;.
    </pre> </dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl> <h3>Reading/Writing methods</h3>
<dl> 
<dt>text [($newText)]</dt> 
<dd>Sets the text of the GN line to the parameter if it is present, and returns the (unwrapped) text of the line. Also sets 'and' and 'or' delimiters to the first occurrences of the words &quot;OR&quot; and &quot;AND&quot; in the line, conserving the case.</dd> 
<dt>lowercase <i>(deprecated, for old format only)</i></dt> 
<dd>Sets the GNs::and and GNs::or delimiters to their lower case values.</dd> 
<dt>uppercase <i>(deprecated, for old format only)</i></dt> 
<dd>Sets the GNs::and and GNs::or delimiters to their upper case values.</dd> 
<dt><b>getFirst()</b></dt> 
<dd>Returns first gene name in gene line</dd> 
<dt>getTags($target)</dt> 
<dd>Returns evidence tags associated with $target <p>$target is a string</p> </dd> 
<dt>isPresent($target)</dt> 
<dd>Returns 1 if $target is present in the GN line <p>$target is a string</p> </dd> 
<dt>needsReCasing($target)</dt> 
<dd>If $target is present in the GN line, but wrongly cased, method returns the matching name in its current case <p>$target is a string</p> </dd> 
<dt>replace($newName, $target, $evidenceTag)</dt> 
<dd>Replaces the first GN object in the GN line whose text attribute is $target with a new GN object whose text attribute is set to $newName and whose evidenceTags attribute is is set using values set by splitting $evidenceTag on /, / (as name is not being changed, programs should keep old tag and add new tag). Does nothing if $target is not found.</dd> 
<dt>delete($target)</dt> 
<dd>Removes synonym/single-member gene group matching $target. Note that if a &quot;Name&quot; is deleted, the first &quot;Synonym&quot; will be promoted to &quot;Name&quot;</dd> 
<dt>addAsNewSynonym($newName, $target, $evidenceTag, $location)</dt> 
<dd>Adds a new GN object (with text attribute set to new $newName, and evidenceTags attribute set to ($evidenceTag)), as a synonym to the first gene group in which $target is a gene name. Does nothing if $target is not found. Will not add a duplicate gene name. $location determines where in gene group new object is added: if $location == 1, 2, 3, ..., new object added in the 1st, 2nd, 3rd, ... position; if $location == 0, new object added before $target; if $location == -1, new object added after $target (default); if $location == -2, new object added at end of gene group. Note that if the new synonym is inserted in the first postion, it will become the &quot;Name&quot; and the previous &quot;Name&quot; will be downgraded to first &quot;Synonym&quot;</dd> 
<dt>addAsNewGeneGroup($newName, $target, $evidenceTag, $location)</dt> 
<dd>Adds a new GeneGroup object, comprising 1 GN object (with text attribute set to new $newName, and evidenceTags attribute set to ($evidenceTag)). Will not add a duplicate gene name. $location and $target determine where in GNs line new group is added: if $location == 1, 2, 3, ..., new object added in the 1st, 2nd, 3rd, ... position; if $location == 0, new object added before $target; if $location == -1, new object added after $target (default); if $location == -2, new object added at end of GNs line. Does nothing if $target is not found, and $location == 0 or -1; otherwise $target does not need to be set.</dd> 
<dt>replaceGeneGroup($newGeneGroup, $target)</dt> 
<dd>Replaces the first gene group containing $target with $newGeneGroup. Creating the $newGeneGroup correctly is the user's responsibility</dd> 
<dt>getGeneGroup($target)</dt> 
<dd>Returns the first gene group that contains $target</dd> 
<dt><b>setToOr()</b></dt> 
<dd>Retruns a new GNs object, but with all GNs objects in a single gene group. Needed when adding 'C' to 'A and B', when the relationship of 'C' to 'A' and 'B' is unknown: the universal use of ' or ' is the default delimeter for TrEMBL entries</dd>
</dl> <h2>TRANSITION</h2>
<p>The format of the GN line will change in 2004 from:</p>

<pre> GN   (CYSA1 OR CYSA OR RV3117 OR MT3199 OR MTCY164.27) AND (CYSA2 OR
 GN   RV0815C OR MT0837 OR MTV043.07C).
</pre>
<p>to:</p>

<pre> GN   Name=CysA1; Synonyms=CysA; OrderedLocusNames=Rv3117, MT3199;
 GN   ORFNames=MtCY164.27;
 GN   and
 GN   Name=CysA2; OrderedLocusNames=Rv0815c, MT0837; ORFNames=MTV043.07c;
</pre>
<p>This module supports both formats. To convert an entry from the old to the new format, do:</p>

<pre> $entry-&gt;GNs-&gt;is_old_format(0);
</pre>
