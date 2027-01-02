---
title: "Bio::DB::GFF::Adaptor::dbi::pg_fts(3)"
name: "bio-db-gff-adaptor-dbi-pg_fts"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-dbi-pg_fts/"
description: "Bio::DB::GFF::Adaptor::dbi::pg_fts – Database adaptor for a specific postgres schema with a TSearch2 implementation"
---

<p>Bio::DB::GFF::Adaptor::dbi::pg_fts -- Database adaptor for a specific postgres schema with a TSearch2 implementation</p> <h2>SYNOPSIS</h2>
<pre><code>    #create new GFF database connection
    my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi::pg_fts',
                                     -dsn     =&gt; 'dbi:Pg:dbname=worm');
    #add full text indexing 'stuff'
    #assumes that TSearch2 is available to PostgreSQL
    #this will take a VERY long time for a reasonably large database
    $db-&gt;install_TSearch2();
    ...some time later...
    #we don't like full text searching...
    $db-&gt;remove_TSearch2();</code></pre><h2>DESCRIPTION</h2>
<p>This adaptor is based on Bio::DB::GFF::Adaptor::dbi::pg but it implements the TSearch2 PostgreSQL contrib module for fast full text searching. To use this module with your PostgreSQL GFF database, you need to make TSearch2 available in the database.</p>
<p>To use this adaptor, follow these steps:</p>
<dl> 
<dt>Install TSearch2 contrib module for Pg</dt> 
<dd>Can be as easy as `sudo yum install postgresql-contrib`, or you may need to recompile PostgreSQL to include it. See &lt;http://www.sai.msu.su/~megera/postgres/gist/tsearch/V2/docs/tsearch-V2-intro.html&gt; for more details</dd> 
<dt>Load the TSearch2 functions to you database</dt> 
<dd> <pre>  % cat tsearch2.sql | psql &lt;your database&gt;
    </pre> </dd> 
<dt>Load your data using the pg adaptor:</dt> 
<dd> <pre> % bp_pg_bulk_load_gff.pl -c -d yeast saccharomyces_cerevisiae.gff
    </pre> <p>or</p>  <pre> % bp_load_gff.pl -c -d yeast -a dbi::pg saccharomyces_cerevisiae.gff
    </pre> </dd> 
<dt>Add GFF/TSearch2 specific modifications</dt> 
<dd>Execute a perl script like this one:  <pre>  #!/usr/bin/perl -w
  use strict;
  use Bio::DB::GFF;
  my $db = Bio::DB::GFF-&gt;new(
      -adaptor   =&gt; 'dbi::pg_fts',
      -dsn       =&gt; 'dbi:Pg:dbname=yeast',
      -user      =&gt; 'scott',
    );
  print &quot;Installing TSearch2 columns...\n&quot;;
  $db-&gt;install_TSearch2();
  print &quot;Done\n&quot;;
    </pre> </dd>
</dl>
<p>Note that this last step will take a long time. For a S. cerevisiae database with 15K rows, it took over an hour on my laptop, and with a C. elegans database (~10 million rows) it took well over a day.</p>
<p>If at some point you add more data you your database, you need to run a similar script to the one above, only executing the <b>update_TSearch2()</b> method. Finally, if you want to remove the TSearch2 columns from your database and go back to using the pg adaptor, you can execute a script like the one above, only executing the <b>remove_TSearch2()</b> method.</p> <h2>NOTES ABOUT TSearch2 SEARCHING</h2>
<p>You should know a few things about how searching with TSearch2 works in the GBrowse environment:</p>
<dl> 
<dt>1.</dt> 
<dd>TSearch2 does not do wild cards, so you should encourage your users not to use them. If wild cards are used, the adaptor will fall back on an ILIKE search, which will be much slower.</dd> 
<dt>2.</dt> 
<dd>However, TSearch2 does do 'word stemming'. That is, if you search for 'copy', it will find 'copy', 'copies', and 'copied'.</dd> 
<dt>3.</dt> 
<dd>TSearch2 does not do phrase searching; all of the terms in the search string are ANDed together.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to Russell Smithies and Paul Smale at AgResearch in New Zealand for giving me their recipe for doing full text indexing in a GFF database.</p> <h2>BUGS</h2>
<p>Please report bugs to the BioPerl and/or GBrowse mailing lists (&lt;mailto:bioperl-l@lists.open-bio.org&gt; and &lt;mailto:gmod-gbrowse@lists.sourceforge.net&gt; respectively).</p> <h2>SEE ALSO</h2>
<p>Please see Bio::DB::GFF::Adaptor::dbi::pg for more information about tuning your PostgreSQL server for GFF data, and for general information about GFF database access, see Bio::DB::GFF.</p> <h2>AUTHOR</h2>
<p>Scott Cain, cain@cshl.edu</p> <h2>APPENDIX</h2> <h3>search_notes</h3>
<pre> Title   : search_notes
 Usage   : @search_results = $db-&gt;search_notes(&quot;full text string&quot;,$limit)
 Function: Search the notes for a text string, using PostgreSQL TSearch2
 Returns : array of results
 Args    : full text search string, and an optional row limit
 Status  : public
</pre>
<p>This is based on the mysql-specific method that makes use of the TSearch2 functionality in PosgreSQL's contrib directory. Given a search string, it performs a full-text search of the notes table and returns an array of results. Each row of the returned array is a arrayref containing the following fields:</p>

<pre>  column 1   A Bio::DB::GFF::Featname object, for passing to segment()
  column 2   The text of the note
  column 3   A relevance score.
</pre> <h3>make_features_by_name_where_part</h3>
<pre> Title   : make_features_by_name_where_part
 Function: constructs a TSearch2-compliant WHERE clause for a name search
 Status  : protected
</pre> <h3>install_TSearch2</h3>
<pre> Title   : install_TSearch2
 Function: installs schema modifications for use with TSearch2
 Usage   : $db-&gt;install_TSearch2
 Status  : public
</pre> <h3>update_TSearch2</h3>
<pre> Title   : update_TSearch2
 Function: Updates TSearch2 columns
 Usage   : $db-&gt;update_TSearch2
 Status  : public
</pre> <h3>remove_TSearch2</h3>
<pre> Title   : remove_TSearch2
 Function: Removes TSearch2 columns
 Usage   : $db-&gt;remove_TSearch2
 Status  : public
</pre>
