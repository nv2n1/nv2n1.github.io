---
title: "Bio::DB::GFF::Adaptor::memory(3)"
name: "bio-db-gff-adaptor-memory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-memory/"
description: "Bio::DB::GFF::Adaptor::memory – Bio::DB::GFF database adaptor for in-memory databases"
---

<p>Bio::DB::GFF::Adaptor::memory -- Bio::DB::GFF database adaptor for in-memory databases</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  my $db = Bio::DB::GFF-&gt;new(-adaptor=&gt; 'memory',
                             -gff    =&gt; 'my_features.gff',
                             -fasta  =&gt; 'my_dna.fa'
                            );</code></pre><p>or</p><pre><code>  my $db = Bio::DB::GFF-&gt;new(-adaptor=&gt;'memory');
  $db-&gt;load_gff_file('my_features.gff');
  $db-&gt;load_fasta_file('my_dna.fa');</code></pre><p>See Bio::DB::GFF for other methods.</p><h2>DESCRIPTION</h2>
<p>This adaptor implements an in-memory version of Bio::DB::GFF. It can be used to store and retrieve SHORT GFF files. It inherits from Bio::DB::GFF.</p> <h2>CONSTRUCTOR</h2>
<p>Use Bio::DB::GFF-&gt;<b>new()</b> to construct new instances of this class. Three named arguments are recommended:</p>

<pre>   Argument         Description
   -adaptor         Set to &quot;memory&quot; to create an instance of this class.
   -gff             Read the indicated file or directory of .gff file.
   -fasta           Read the indicated file or directory of fasta files.
   -dir             Indicates a directory containing .gff and .fa files
</pre>
<p>If you use the -dir option and the indicated directory is writable by the current process, then this library will create a FASTA file index that greatly diminishes the memory usage of this module.</p>
<p>Alternatively you may create an empty in-memory object using just the -adaptor=&gt;'memory' argument and then call the <b>load_gff_file()</b> and <b>load_fasta_file()</b> methods to load GFF and/or sequence information. This is recommended in CGI/mod_perl/fastCGI environments because these methods do not modify STDIN, unlike the constructor.</p> <h2>METHODS</h2>
<p>See Bio::DB::GFF for inherited methods.</p> <h2>BUGS</h2>
<p>none ;-)</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, bioperl</p> <h2>AUTHOR</h2>
<p>Shuly Avraham &lt;avraham@cshl.org&gt;.</p>
<p>Copyright (c) 2002 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>_feature_by_name</h3>
<pre> Title   : _feature_by_name
 Usage   : $db-&gt;get_features_by_name($name,$class,$callback)
 Function: get a list of features by name and class
 Returns : count of number of features retrieved
 Args    : name of feature, class of feature, and a callback
 Status  : protected
</pre>
<p>This method is used internally. The callback arguments are those used by <b>make_feature()</b>.</p>
