---
title: "Bio::DB::GFF::Adaptor::dbi::pg(3)"
name: "bio-db-gff-adaptor-dbi-pg"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-dbi-pg/"
description: "Bio::DB::GFF::Adaptor::dbi::pg – Database adaptor for a specific postgres schema"
---

<p>Bio::DB::GFF::Adaptor::dbi::pg -- Database adaptor for a specific postgres schema</p> <h2>NOTES</h2>
<p>SQL commands that need to be executed before this adaptor will work:</p>

<pre>  CREATE DATABASE &lt;dbname&gt;;
</pre>
<p>Also, select permission needs to be granted for each table in the database to the owner of the httpd process (usually 'nobody', but for some RedHat systems it is 'apache') if this adaptor is to be used with the Generic Genome Browser (gbrowse):</p>

<pre>  CREATE USER nobody;
  GRANT SELECT ON TABLE fmeta                 TO nobody;
  GRANT SELECT ON TABLE fgroup                TO nobody;
  GRANT SELECT ON TABLE fdata                 TO nobody;
  GRANT SELECT ON TABLE fattribute_to_feature TO nobody;
  GRANT SELECT ON TABLE fdna                  TO nobody;
  GRANT SELECT ON TABLE fattribute            TO nobody;
  GRANT SELECT ON TABLE ftype                 TO nobody;
</pre> <h3>Optimizing the database</h3>
<p>PostgreSQL generally requires some tuning before you get very good performance for large databases. For general information on tuning a PostgreSQL server, see http://www.varlena.com/GeneralBits/Tidbits/perf.html Of particular importance is executing VACUUM FULL ANALYZE whenever you change the database.</p>
<p>Additionally, for a GFF database, there are a few items you can tune. For each automatic class in your GBrowse conf file, there will be one or two searches done when searching for a feature. If there are lots of features, these search can take several seconds. To speed these searches, do two things:</p>
<dl> 
<dt>1.</dt> 
<dd>Set 'enable_seqscan = false' in your postgresql.conf file (and restart your server).</dd> 
<dt>2.</dt> 
<dd>Create 'partial' indexes for each automatic class, doing this for the example class 'Allele':  <pre>  CREATE INDEX partial_allele_gclass ON 
    fgroup (lower('gname')) WHERE gclass='Allele';
    </pre> <p>And be sure to run VACUUM FULL ANALYZE after creating the indexes.</p> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>This adaptor implements a specific postgres database schema that is compatible with Bio::DB::GFF. It inherits from Bio::DB::GFF::Adaptor::dbi, which itself inherits from Bio::DB::GFF.</p>
<p>The schema uses several tables:</p>
<dl> 
<dt>fdata</dt> 
<dd>This is the feature data table. Its columns are:  <pre>    fid            feature ID (integer)
    fref           reference sequence name (string)
    fstart         start position relative to reference (integer)
    fstop          stop position relative to reference (integer)
    ftypeid        feature type ID (integer)
    fscore         feature score (float); may be null
    fstrand        strand; one of &quot;+&quot; or &quot;-&quot;; may be null
    fphase         phase; one of 0, 1 or 2; may be null
    gid            group ID (integer)
    ftarget_start  for similarity features, the target start position (integer)
    ftarget_stop   for similarity features, the target stop position (integer)
    </pre> <p>Note that it would be desirable to normalize the reference sequence name, since there are usually many features that share the same reference feature. However, in the current schema, query performance suffers dramatically when this additional join is added.</p> </dd> 
<dt>fgroup</dt> 
<dd>This is the group table. There is one row for each group. Columns:  <pre>    gid       the group ID (integer)
    gclass    the class of the group (string)
    gname     the name of the group (string)
    </pre> <p>The group table serves multiple purposes. As you might expect, it is used to cluster features that logically belong together, such as the multiple exons of the same transcript. It is also used to assign a name and class to a singleton feature. Finally, the group table is used to identify the target of a similarity hit. This is consistent with the way in which the group field is used in the GFF version 2 format.</p> <p>The fgroup.gid field joins with the fdata.gid field.</p> <p>Examples:</p>  <pre>  sql&gt; select * from fgroup where gname='sjj_2L52.1';
  +-------+-------------+------------+
  | gid   | gclass      | gname      |
  +-------+-------------+------------+
  | 69736 | PCR_product | sjj_2L52.1 |
  +-------+-------------+------------+
  1 row in set (0.70 sec)
  sql&gt; select fref,fstart,fstop from fdata,fgroup 
            where gclass='PCR_product' and gname = 'sjj_2L52.1' 
                  and fdata.gid=fgroup.gid;
  +---------------+--------+-------+
  | fref          | fstart | fstop |
  +---------------+--------+-------+
  | CHROMOSOME_II |   1586 |  2355 |
  +---------------+--------+-------+
  1 row in set (0.03 sec)
    </pre> </dd> 
<dt>ftype</dt> 
<dd>This table contains the feature types, one per row. Columns are:  <pre>    ftypeid      the feature type ID (integer)
    fmethod      the feature type method name (string)
    fsource      the feature type source name (string)
    </pre> <p>The ftype.ftypeid field joins with the fdata.ftypeid field. Example:</p>  <pre>  sql&gt; select fref,fstart,fstop,fmethod,fsource from fdata,fgroup,ftype 
         where gclass='PCR_product' 
               and gname = 'sjj_2L52.1'
               and fdata.gid=fgroup.gid
               and fdata.ftypeid=ftype.ftypeid;
  +---------------+--------+-------+-------------+-----------+
  | fref          | fstart | fstop | fmethod     | fsource   |
  +---------------+--------+-------+-------------+-----------+
  | CHROMOSOME_II |   1586 |  2355 | PCR_product | GenePairs |
  +---------------+--------+-------+-------------+-----------+
  1 row in set (0.08 sec)
    </pre> </dd> 
<dt>fdna</dt> 
<dd>This table holds the raw DNA of the reference sequences. It has three columns:  <pre>    fref          reference sequence name (string)
    foffset       offset of this sequence
    fdna          the DNA sequence (longblob)
    </pre> <p>To overcome problems loading large blobs, DNA is automatically fragmented into multiple segments when loading, and the position of each segment is stored in foffset. The fragment size is controlled by the -clump_size argument during initialization.</p> </dd> 
<dt>fattribute_to_feature</dt> 
<dd>This table holds &quot;attributes&quot;, which are tag/value pairs stuffed into the GFF line. The first tag/value pair is treated as the group, and anything else is treated as an attribute (weird, huh?).  <pre> CHR_I assembly_tag Finished     2032 2036 . + . Note &quot;Right: cTel33B&quot;
 CHR_I assembly_tag Polymorphism 668  668  . + . Note &quot;A-&gt;C in cTel33B&quot;
    </pre> <p>The columns of this table are:</p>  <pre>    fid                 feature ID (integer)
    fattribute_id       ID of the attribute (integer)
    fattribute_value    text of the attribute (text)
    </pre> <p>The fdata.fid column joins with fattribute_to_feature.fid.</p> </dd> 
<dt>fattribute</dt> 
<dd>This table holds the normalized names of the attributes. Fields are:  <pre>  fattribute_id      ID of the attribute (integer)
  fattribute_name    Name of the attribute (varchar)
    </pre> </dd>
</dl> <h3>Data Loading Methods</h3>
<p>In addition to implementing the abstract SQL-generating methods of Bio::DB::GFF::Adaptor::dbi, this module also implements the data loading functionality of Bio::DB::GFF.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $db = Bio::DB::GFF-&gt;new(@args)
 Function: create a new adaptor
 Returns : a Bio::DB::GFF object
 Args    : see below
 Status  : Public
</pre>
<p>The new constructor is identical to the &quot;dbi&quot; adaptor's <b>new()</b> method, except that the prefix &quot;dbi:pg&quot; is added to the database DSN identifier automatically if it is not there already.</p>

<pre>  Argument       Description
  --------       -----------
  -dsn           the DBI data source, e.g. 'dbi:Pg:dbname=:ens0040' or &quot;ens0040&quot;
  -user          username for authentication
  -pass          the password for authentication
</pre> <h3>schema</h3>
<pre> Title   : schema
 Usage   : $schema = $db-&gt;schema
 Function: return the CREATE script for the schema
 Returns : a list of CREATE statemetns
 Args    : none
 Status  : protected
</pre>
<p>This method returns a list containing the various CREATE statements needed to initialize the database tables.</p> <h3>setup_load</h3>
<pre> Title   : setup_load
 Usage   : $db-&gt;setup_load
 Function: called before load_gff_line()
 Returns : void
 Args    : none
 Status  : protected
</pre>
<p>This method performs schema-specific initialization prior to loading a set of GFF records. It prepares a set of DBI statement handlers to be used in loading the data.</p> <h3>load_gff_line</h3>
<pre> Title   : load_gff_line
 Usage   : $db-&gt;load_gff_line($fields)
 Function: called to load one parsed line of GFF
 Returns : true if successfully inserted
 Args    : hashref containing GFF fields
 Status  : protected
</pre>
<p>This method is called once per line of the GFF and passed a series of parsed data items that are stored into the hashref $fields. The keys are:</p>

<pre> ref          reference sequence
 source       annotation source
 method       annotation method
 start        annotation start
 stop         annotation stop
 score        annotation score (may be undef)
 strand       annotation strand (may be undef)
 phase        annotation phase (may be undef)
 group_class  class of annotation's group (may be undef)
 group_name   ID of annotation's group (may be undef)
 target_start start of target of a similarity hit
 target_stop  stop of target of a similarity hit
 attributes   array reference of attributes, each of which is a [tag=&gt;value] array ref
</pre> <h3>get_table_id</h3>
<pre> Title   : get_table_id
 Usage   : $integer = $db-&gt;get_table_id($table,@ids)
 Function: get the ID of a group or type
 Returns : an integer ID or undef
 Args    : none
 Status  : private
</pre>
<p>This internal method is called by load_gff_line to look up the integer ID of an existing feature type or group. The arguments are the name of the table, and two string identifiers. For feature types, the identifiers are the method and source. For groups, the identifiers are group name and class.</p>
<p>This method requires that a statement handler named <i>lookup_$table</i>, have been created previously by <b>setup_load()</b>. It is here to overcome deficiencies in mysql's INSERT syntax.</p> <h3>range_query</h3>
<pre> Title   : range_query
 Usage   : $db-&gt;range_query($range_type,$refseq,$refclass,$start,$stop,$types,$order_by_group,$attributes,$binsize)
 Function: create statement handle for range/overlap queries
 Returns : a DBI statement handle
 Args    : see below
 Status  : Protected
</pre>
<p>This method constructs the statement handle for this module's central query: given a range and/or a list of feature types, fetch their GFF records. It overrides a method in dbi.pm so that the overlaps query can write SQL optimized for Postgres. Specifically, instead of writing the bin related section as a set of ORs, each bin piece is place in a separate select and then they are UNIONed together. This subroutine requires several replacements for other subroutines in dbi.pm. In this module, they are named the same as those in dbi.pm but prefixed with &quot;pg_&quot;.</p>
<p>The positional arguments are as follows:</p>

<pre>  Argument               Description
  $isrange               A flag indicating that this is a range.
                         query.  Otherwise an overlap query is
                         assumed.
  $refseq                The reference sequence name (undef if no range).
  $refclass              The reference sequence class (undef if no range).
  $start                 The start of the range (undef if none).
  $stop                  The stop of the range (undef if none).
  $types                 Array ref containing zero or feature types in the
                         format [method,source].
  $order_by_group        A flag indicating that statement handler should group
                         the features by group id (handy for iterative fetches)
  $attributes            A hash containing select attributes.
  $binsize               A bin size for generating tables of feature density.
</pre> <h3>search_notes</h3>
<p>This PostgreSQL adaptor does not implement the search notes method because it can be very slow (although the code for the method is contained in this method but commented out). There is, however, a PostgreSQL adaptor that does implement it in a more efficient way: Bio::DB::GFF::Adaptor::dbi::pg_fts, which inherits from this adaptor and uses the optional PostgreSQL module TSearch2 for full text indexing. See that adaptor's documentation for more information.</p>
<p>See also Bio::DB::GFF</p>

<pre> Title   : search_notes
 Usage   : @search_results = $db-&gt;search_notes(&quot;full text search string&quot;,$limit)
 Function: Search the notes for a text string, using mysql full-text search
 Returns : array of results
 Args    : full text search string, and an optional row limit
 Status  : public
</pre>
<p>This is a replacement for the mysql-specific method. Given a search string, it performs a ILIKE search of the notes table and returns an array of results. Each row of the returned array is a arrayref containing the following fields:</p>

<pre>  column 1     A Bio::DB::GFF::Featname object, suitable for passing to segment()
  column 2     The text of the note
  column 3     A relevance score.
</pre>
<p>Note that for large databases this can be very slow and may result in time out or 500-cgi errors. If this is happening on a regular basis, you should look into using Bio::DB::GFF::Adaptor::dbi::pg_fts which implements the TSearch2 full text indexing scheme.</p> <h3>make_meta_set_query</h3>
<pre> Title   : make_meta_set_query
 Usage   : $sql = $db-&gt;make_meta_set_query
 Function: return SQL fragment for setting a meta parameter
 Returns : SQL fragment
 Args    : none
 Status  : public
</pre>
<p>By default this does nothing; meta parameters are not stored or retrieved.</p> <h3>make_features_by_name_where_part</h3>
<pre> Title   : make_features_by_name_where_part
 Usage   : $db-&gt;make_features_by_name_where_part
 Function: Overrides a function in Bio::DB::GFF::Adaptor::dbi to insure
           that searches will be case insensitive. It creates the SQL
           fragment needed to select a feature by its group name &amp; class
 Returns : a SQL fragment and bind arguments
 Args    : see below
 Status  : Protected
</pre>
