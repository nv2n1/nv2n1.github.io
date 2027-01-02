---
title: "Chemistry::OpenSMILES(3)"
name: "chemistry-opensmiles"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-opensmiles/"
description: "Chemistry::OpenSMILES – OpenSMILES format reader and writer"
---

<p>Chemistry::OpenSMILES – OpenSMILES format reader and writer</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::OpenSMILES::Parser;
    my $parser = Chemistry::OpenSMILES::Parser-&gt;new;
    my @moieties = $parser-&gt;parse( 'C#C.c1ccccc1' );
    $\ = "\n";
    for my $moiety (@moieties) {
        #  $moiety is a Graph::Undirected object
        print scalar $moiety-&gt;vertices;
        print scalar $moiety-&gt;edges;
    }
    use Chemistry::OpenSMILES::Writer qw(write_SMILES);
    print write_SMILES( \@moieties );</code></pre><h2>DESCRIPTION</h2>
<p>Chemistry::OpenSMILES provides support for SMILES chemical identifiers conforming to OpenSMILES v1.0 specification (&lt;http://opensmiles.org/opensmiles.html&gt;).</p>
<p>Chemistry::OpenSMILES::Parser reads in SMILES strings and returns them parsed to arrays of Graph::Undirected objects. Each atom is represented by a hash.</p>
<p>Chemistry::OpenSMILES::Writer performs the inverse operation. For SMILES writing conventions and options refer to its description.</p> <h3>Molecular graph</h3>
<p>Disconnected parts of a compound are represented as separate Graph::Undirected objects. Atoms are represented as vertices, and bonds are represented as edges.</p>
<p><i>Atoms</i></p>
<p>Atoms, or vertices of a molecular graph, are represented as hash references:</p>

<pre>    {
        &quot;symbol&quot;    =&gt; &quot;C&quot;,
        &quot;isotope&quot;   =&gt; 13,
        &quot;chirality&quot; =&gt; &quot;@@&quot;,
        &quot;hcount&quot;    =&gt; 3,
        &quot;charge&quot;    =&gt; 1,
        &quot;class&quot;     =&gt; 0,
        &quot;number&quot;    =&gt; 0,
    }
</pre>
<p>Except for &quot;symbol&quot;, &quot;class&quot; and &quot;number&quot;, all keys of hash are optional. Per OpenSMILES specification, default values for &quot;hcount&quot; and &quot;class&quot; are 0.</p>
<p>For chiral atoms, the order of their neighbours in input is preserved in an array added as value for &quot;chirality_neighbours&quot; key of the atom hash. The order of atoms there follow OpenSMILES convention.</p>
<p><i>Bonds</i></p>
<p>Bonds, or edges of a molecular graph, rely completely on Graph::Undirected internal representation. Bond orders other than single (&quot;-&quot;, which is also a default) are represented as values of edge attribute &quot;bond&quot;. They correspond to the symbols used in OpenSMILES specification.</p> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>
