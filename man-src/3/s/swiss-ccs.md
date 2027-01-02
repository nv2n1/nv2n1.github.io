---
title: "SWISS::CCs(3)"
name: "swiss-ccs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccs/"
description: "SWISS::CCs"
---

<p>SWISS::CCs</p> <h2>Description</h2>
<p><b>SWISS::CCs</b> represents the CC lines within a Swiss-Prot or TrEMBL entry as specified in the user manual <br/> http://www.expasy.org/sprot/userman.html . The CCs object is a container object which holds a list comprised of object of the type SWISS::CC or derived classes (see below).</p>
<p><b>Code example</b></p>
<p>local $/=&quot;\n//\n&quot;;</p>
<p>while (&lt;&gt;) {</p>

<pre>  my $entry = SWISS::Entry-&gt; fromText($_);
  my @CCs = $entry -&gt; CCs -&gt; elements();
 
  for my $CC (@CCs) {
     
    if ($CC -&gt; topic eq 'ALTERNATIVE PRODUCTS') {
    
      # now can call methods of CCalt_prod 
    
    } elsif ($CC -&gt; topic eq 'Copyright') {
    
      # now can call methods of CCcopyright
    
    } else {
    
      # now can call methods of CC
    }
  }
}
</pre> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;list&quot;</dt> 
<dd>Each list element is an object of one of the following classes, depending of the type of comment:  <pre> topic                           object
 --------------------            --------------------
 ALTERNATIVE PRODUCTS            SWISS::CCalt_prod
 RNA EDITING                     SWISS::CCrna_editing
 BIOPHYSICOCHEMICAL PROPERTIES   SWISS::CCbpc_properties
 INTERACTION                     SWISS::CCinteraction
 COFACTOR                        SWISS::CCcofactor
 DISEASE                         SWISS::CCdisease
 SEQUENCE CAUTION                SWISS::CCseq_caution
 SUBCELLULAR LOCATION            SWISS::CCsubcell_location
 Copyright                       SWISS::CCcopyright
 (all other topics)              SWISS::CC
    </pre> </dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>sort</dt> 
<dd>Sort the CC block according to the order given in Swiss-Prot annotation note ANN017.</dd> 
<dt>toText</dt> 
 
<dt>update</dt> 

</dl> <h3>Reading/Writing methods</h3>
<dl> 
<dt>ccTopic ($topic)</dt> 
<dd>Returns true if entry contains a comment block with the specified topic.</dd> 
<dt>copyright</dt> 
<dd>Returns a string representation of the copyright text.</dd> 
<dt>del (@patternList)</dt> 
<dd>Deletes all comment elements whose topic matches the first element of the pattern list. The second element is the used to specify a requirement for the comment to match as well.</dd> 
<dt>get (@patternList)</dt> 
<dd>An array is returned consisting of all comment elements elements whose topic matches any elements of the pattern list.</dd> 
<dt>getObject (@patternList)</dt> 
<dd>Same as get, but returns the results wrapped in a new ListBase object.</dd> 
<dt>toString</dt> 
<dd>Returns a string representation of the CCs object.</dd>
</dl>
