---
title: "Chemistry::OpenSMILES::Parser(3)"
name: "chemistry-opensmiles-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-opensmiles-parser/"
description: "Chemistry::OpenSMILES::Parser – OpenSMILES format reader"
---

<p>Chemistry::OpenSMILES::Parser – OpenSMILES format reader</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::OpenSMILES::Parser;
    my $parser = Chemistry::OpenSMILES::Parser-&gt;new;
    my @moieties = $parser-&gt;parse( 'C#C.c1ccccc1' );
    $\ = "\n";
    for my $moiety (@moieties) {
        #  $moiety is a Graph::Undirected object
        print scalar $moiety-&gt;vertices;
        print scalar $moiety-&gt;edges;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Chemistry::OpenSMILES::Parser&quot; is OpenSMILES format reader.</p> <h2>METHODS</h2> <h3>&quot;parse( $smiles, \%options )&quot;</h3>
<p>Parses a SMILES string and returns an array of disconnected molecular entities as separate instances of Graph::Undirected. Their interpretation is described in detail in Chemistry::OpenSMILES.</p>
<p><i>Options</i></p>
<p>parse() accepts the following options for key-value pairs in an anonymous hash for its second parameter:</p>
<dl> 
<dt>&quot;max_hydrogen_count_digits&quot;</dt> 
<dd>In OpenSMILES specification the number of attached hydrogen atoms for atoms in square brackets is limited to 9. IUPAC SMILES+ has increased this number to 99. With the value of &quot;max_hydrogen_count_digits&quot; the parser can be instructed to allow other than 1 digit for attached hydrogen count.</dd> 
<dt>&quot;raw&quot;</dt> 
<dd>With &quot;raw&quot; set to anything evaluating to true, the parser will not convert neither implicit nor explicit hydrogen atoms in square brackets to atom hashes of their own. Moreover, it will not attempt to unify the representations of chirality. It should be noted, though, that many of subroutines of Chemistry::OpenSMILES expect non-raw data structures, thus processing raw output may produce distorted results. In particular, write_SMILES() calls from Chemistry::OpenSMILES::Writer have to be instructed to expect raw data structure:  <pre>    write_SMILES( \@moieties, { raw =&gt; 1 } );
    </pre> <p>This option is now deprecated and may be removed in upcoming versions.</p> </dd> 
<dt>&quot;report_unnecessary_dot_usage&quot;</dt> 
<dd>With &quot;report_unnecessary_dot_usage&quot; set to anything evaluating to true, the parser will emit warnings about bot bonds used in parentheses. This could be used to detect the unnecessary use of dot bonds.</dd>
</dl> <h2>CAVEATS</h2>
<p>Deprecated charge notations (&quot;--&quot; and &quot;++&quot;) are supported.</p>
<p>OpenSMILES specification mandates a strict order of ring bonds and branches:</p>

<pre>    branched_atom ::= atom ringbond* branch*
</pre>
<p>Chemistry::OpenSMILES::Parser supports both the mandated, and inverted structure, where ring bonds follow branch descriptions.</p>
<p>Whitespace is not supported yet. SMILES descriptors must be cleaned of it before attempting reading with Chemistry::OpenSMILES::Parser.</p>
<p>The derivation of implicit hydrogen counts for aromatic atoms is not unambiguously defined in the OpenSMILES specification. Thus only aromatic carbon is accounted for as if having valence of 3.</p>
<p>Chiral atoms with three neighbours are interpreted as having a lone pair of electrons one of its chiral neighbours. The lone pair is always understood as being the second in the order of neighbour enumeration, except when the atom with the lone pair starts a chain. In that case lone pair is the first.</p> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>
