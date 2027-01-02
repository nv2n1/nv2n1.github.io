---
title: "Bio::DB::Ace(3)"
name: "bio-db-ace"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-ace/"
description: "Bio::DB::Ace – Database object interface to ACeDB servers"
---

<p>Bio::DB::Ace – Database object interface to ACeDB servers</p> <h2>SYNOPSIS</h2>
<pre><code>    $db = Bio::DB::Ace-&gt;new( -server =&gt; 'myace.server.com', port =&gt; '120000');
    $seq = $db-&gt;get_Seq_by_id('J00522'); # Unique ID
    # or ...
    $seq = $db-&gt;get_Seq_by_acc('J00522'); # Accession Number</code></pre><h2>DESCRIPTION</h2>
<p>This provides a standard BioPerl database access to Ace, using Lincoln Steins excellent AcePerl module. You need to download and install the aceperl module from</p>

<pre>  http://stein.cshl.org/AcePerl/
</pre>
<p>before this interface will work.</p>
<p>This interface is designed at the moment to work through a aceclient/aceserver type mechanism</p> <h2>INSTALLING ACEPERL</h2>
<p>Download the latest aceperl tar file, gunzip/untar and cd into the directory. This is a standard CPAN-style directory, so if you go</p>

<pre>  Perl Makefile.PL
  make
  &lt;become root&gt;
  make install
</pre>
<p>Then you will have installed Aceperl. Use the PREFIX mechanism to install elsewhere.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id($uid);
 Function: Gets a Bio::Seq object by its unique identifier/name
 Returns : a Bio::Seq object
 Args    : $id : the id (as a string) of the desired sequence entry
</pre> <h3>get_Seq_by_acc</h3>
<pre>  Title   : get_Seq_by_acc
  Usage   : $seq = $db-&gt;get_Seq_by_acc($acc);
  Function: Gets a Bio::Seq object by its accession number
  Returns : a Bio::Seq object
  Args    : $acc : the accession number of the desired sequence entry
</pre> <h3>_aceobj</h3>
<pre>  Title   : _aceobj
  Usage   : $ace = $db-&gt;_aceobj();
  Function: Get/Set on the acedb object
  Returns : Ace object
  Args    : New value of the ace object
</pre>
