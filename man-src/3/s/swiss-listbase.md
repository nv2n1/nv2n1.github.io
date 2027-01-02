---
title: "SWISS::ListBase(3)"
name: "swiss-listbase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-listbase/"
description: "SWISS::ListBase.pm"
---

<p>SWISS::ListBase.pm</p> <h2>Description</h2>
<p>Base class for list oriented classes in the SWISS:: hierarchy. It provides a set of quite general list manipulation methods to inheriting classes.</p> <h2>Attributes</h2>
<dl> 
<dt>list</dt> 
<dd>Holds an array, the essential content of the object. Array elements can be, and are in fact frequently, arrays themselves.</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>initialize</dt> 

</dl> <h3>Reading methods</h3>
<dl> 
<dt>head</dt> 
<dd>Return the first element of the list</dd> 
<dt>tail</dt> 
<dd>Return all but the first element of the list</dd> 
<dt>get pattern</dt> 
<dd>Return a list of all elements matched by $pattern. Only exact matches are returned, but you can use Perls regular expressions. Example:  <pre>  $listBaseObject-&gt;set('EMBL', 'TREMBL', 'SWISSPROT'); 
  $listBaseObject-&gt;get('.*EMBL');
    </pre> <p>returns ('EMBL', 'TREMBL')</p> </dd> 
<dt>get @patternList</dt> 
<dd>To be used if the ListBase elements are arrays. An array is returned if all its elements are matched exactly by the elements from @patternList with the same index. Empty elements in @patternList always match. Example:  <pre> $listBaseObject-&gt;set(['EMBL', 'M1', 'G1', '-'],
                      ['EMBL', 'M2', 'A2', '-'],
                      ['EMBL', 'M2', 'G3', 'ALT_TERM'],
                      ['PROSITE', 'P00001', '1433_2', '1']);
 $listBaseObject-&gt;get('EMBL');
 returns (['EMBL', 'M1', 'G1', '-'],
          ['EMBL', 'M2', 'A2', '-'],
          ['EMBL', 'M2', 'G3', 'ALT_TERM'])
 
 $listBaseObject-&gt;get('',M2);
 returns (['EMBL', 'M2', 'A2', '-'],
          ['EMBL', 'M2', 'G3', 'ALT_TERM']);
    </pre> <p>Offering get in the interface is not particularly nice because it exports implementation details into the interface, but it is a powerful method which may save a lot of programming time. As an alternative, the 'filter' concept is available.</p> </dd> 
<dt>getObject pattern</dt> 
 
<dt>getObject @patternList</dt> 
<dd>Same as get, but returns the results wrapped in a new ListBase object.</dd> 
<dt>filter</dt> 
<dd>Returns a new object containing all of the elements that match a search criteria. It takes a function as the only parameter. This function should expect a list element, and return true or false depending on whether the element matches the criteria. If the object is not a ListBase object but member of a subclass, a new object of that subclass will be returned. <p>Example:</p>  <pre> $tmp = $entry-&gt;CCs-&gt;filter(&amp;ccTopic('FUNCTION'));
    </pre> <p>returns a SWISS::CCs object containing all CC blocks from $entry which have the topic 'FUNCTION'.</p> <p>Functions can also be anonymous functions.</p> </dd> 
<dt>attributeEquals(string attributeName, string attributeValue)</dt> 
<dd>Filter function. If the elements of a ListBase object are objects, they will be returned by this function if they have the attribute and it equals the attributeValue.  <pre> Example:
    </pre> <p>$matchedKWs = $entry-&gt;KWs-&gt;filter(SWISS::ListBase::attributeEquals('text', $kw));</p> </dd> 
<dt>attributeMatchedBy(string attributeName, string pattern)</dt> 
<dd>Filter function. If the elements of a ListBase object are objects, they will be returned by this function if they have the attribute and the attribute is matched by the pattern.  <pre> Example:
    </pre> <p>$matchedKWs = $entry-&gt;KWs-&gt;filter(SWISS::ListBase::attributeMatchedBy('text', $kw));</p> </dd> 
<dt>isEmpty</dt> 
 
<dt>size</dt> 
<dd>The number of list elements in the object</dd> 
<dt>elements</dt> 
<dd>Returns the array of elements</dd> 
<dt>hasEvidenceTag $arrayPointer $tag</dt> 
<dd>Returns true if the array pointed to by $arrayPointer has the evidence tag $tag</dd> 
<dt>getEvidenceTags $arrayPointer</dt> 
<dd>returns the array of evidence tags of $arrayPointer</dd> 
<dt>getEvidenceTagsString $arrayPointer</dt> 
<dd>returns a string containing the evidence tags of $arrayPointer</dd>
</dl> <h3>Writing methods</h3>
<dl> 
<dt>item offset[, newValue]</dt> 
<dd>returns the list element at a specific offset, and optionally sets it to a new value. Negative offsets are relative to the end of the list.</dd> 
<dt>push list</dt> 
 
<dt>pop</dt> 
 
<dt>shift</dt> 
 
<dt>unshift list</dt> 
 
<dt>splice [offset[, length[, list]]]</dt> 
 
<dt>set list</dt> 
<dd>Sets the list attribute to @list</dd> 
<dt>add list</dt> 
<dd>Synonym for push</dd> 
<dt>merge (ListBase)</dt> 
<dd>Appends the elements of ListBase to the object</dd> 
<dt>sort [function]</dt> 
<dd>Applies a sort function to the list attribute, or by default, alphabetical sorting. Should be overwritten in derived classes with an adapted sort function.</dd> 
<dt>del pattern</dt> 
<dd>Deletes all items fully matching $pattern. Example:  <pre>  $listBaseObject-&gt;set('EMBL','TREMBL', 'SWISSPROT');
  $listBaseObject-&gt;del('EMBL');
  $listBaseObject-&gt;list();
  returns ('TREMBL','SWISSPROT').
    </pre> <p>If you want to delete more, use something like</p>  <pre>  $listBaseObject-&gt;del('.*EMBL')
    </pre> <p>which deletes 'EMBL' and 'TREMBL'.</p> </dd> 
<dt>del @patternList</dt> 
<dd>To be used if the ListBase objects are arrays. An array is deleted if all its elements are matched by the elements from @patternList with the same index. <p><b>Warning: Empty elements in </b><b>@patternList</b><b> always match!</b></p> <p>Using the data from the get example above,</p>  <pre>  $listBaseObject-&gt;del('','', 'A2')
    </pre> <p>results in</p>  <pre>  (['EMBL', 'M1', 'G1', '-'],
   ['EMBL', 'M2', 'G3', 'ALT_TERM'],
   ['PROSITE', 'P00001', '1433_2', '1'])
    </pre> </dd> 
<dt>update</dt> 
 
<dt>unique</dt> 
<dd>Makes sure each element is contained only once in a ListBase object. The second and subsequent occurrences of the same object are deleted. Example:  <pre>  $listBaseObject-&gt;set(EMBL, TREMBL, SWISSPROT);
  $listBaseObject-&gt;add(EMBL, MGD, EMBL);
  $listBaseObject-&gt;unique();
    </pre> <p>results in (EMBL, TREMBL, SWISSPROT, MGD)</p> </dd> 
<dt>setEvidenceTags $arrayPointer @array</dt> 
<dd>sets the evidence Tags of the array pointed to by $arrayPointer to the contents of @array <p>To be used if the ListBase elements are themselves arrays. A typical construct would be</p>  <pre>  foreach $dr ($entry-&gt;DRs-&gt;elements()) {
    $entry-&gt;DRs-&gt;setEvidenceTags($dr, 'E2', 'E3');
  }
    </pre> <p>Returns $arrayPointer.</p> </dd> 
<dt>addEvidenceTag $arrayPointer $tag</dt> 
<dd>adds $tag to the evidence tags of $arrayPointer <p>To be used if the ListBase elements are themselves arrays. See documentation of setEvidenceTags.</p> <p>Returns $arrayPointer.</p> </dd> 
<dt>deleteEvidenceTags $arrayPointer $evidenceTag</dt> 
<dd>deletes $evidenceTag from the array pointed to by $arrayPointer <p>To be used if the ListBase elements are themselves arrays. A typical construct would be</p>  <pre>  foreach $dr ($entry-&gt;DRs-&gt;elements()) {
    $entry-&gt;DRs-&gt;deleteEvidenceTags($dr, 'EC2');
  }
    </pre> <p>Returns $arrayPointer.</p> </dd>
</dl>
