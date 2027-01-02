---
title: "Chemistry::OpenSMILES::Writer(3)"
name: "chemistry-opensmiles-writer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-opensmiles-writer/"
description: "Chemistry::OpenSMILES::Writer – OpenSMILES format writer"
---

<p>Chemistry::OpenSMILES::Writer – OpenSMILES format writer</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::Undirected;
    use Chemistry::OpenSMILES::Writer qw( write_SMILES );
    my $g = Graph::Undirected-&gt;new;
    $g-&gt;add_edge( { symbol =&gt; 'C' }, { symbol =&gt; 'O' } );
    print write_SMILES( [ $g ] );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Chemistry::OpenSMILES::Writer&quot; is writer for molecular graph objects created by Chemistry::OpenSMILES::Parser or other means. It exports a single subroutine, write_SMILES(), which is given an array of molecular graph objects and outputs a SMILES representation of them.</p> <h2>METHODS</h2> <h3>&quot;write_SMILES( \@molecules, \%options )&quot;</h3>
<p>@molecules is an array of molecular graph objects.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;explicit_aromatic_bonds&quot;</dt> 
<dd>Boolean flag instructing the writer to output all aromatic bonds as ':'. Off by default.</dd> 
<dt>&quot;explicit_parentheses&quot;</dt> 
<dd>Boolean flag instructing the writer to always enclose &quot;children&quot; atoms in parentheses. Off by default.</dd> 
<dt>&quot;immediately_reuse_ring_numbers&quot;</dt> 
<dd>Boolean flag instructing the writer to immediately reuse ring closure numbers. On by default. Immediately reused ring numbers might cause some confusion for human readers, but the benefit of reuse is the ability to have more open rings at once.</dd> 
<dt>&quot;remove_implicit_hydrogens&quot;</dt> 
<dd>Boolean flag instructing the writer to remove hydrogens, expressed as atom properties, when their number can be unambiguously derived from normal valency. On by default.</dd> 
<dt>&quot;unsprout_hydrogens&quot;</dt> 
<dd>Boolean flag instructing the writer to demote explicit hydrogens (&quot;atoms on their own&quot;, &quot;sprouted&quot;) to atom properties of their parent heavy atom. On by default. Not all hydrogens can be demoted.</dd> 
<dt>&quot;order_sub&quot;</dt> 
<dd>Subroutine reference used to determine the next atom in order upon ambiguity. If none is provided, input order is retained whenever possible. It should be noted, however, that write_SMILES() does not necessary respect the order subroutine: if performs DFS merely guided by the requested order. Thus before calling write_SMILES() the exact postorder is not known. Only preorder is known, thus relative properties, such as cis/trans markers, have to be adjusted to preorder. Other order-dependent markers have to be adjusted to preorder as well.</dd> 
<dt>&quot;write_atom_sub&quot;</dt> 
<dd>Subroutine reference used to depict an atom in the output SMILES. Takes three parameters: atom hash, molecular graph and option hash. Must return string. Caveat: interface might change.</dd>
</dl> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>
