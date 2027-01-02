---
title: "Bio::DB::GFF::Adaptor::dbi::mysqlcmap(3)"
name: "bio-db-gff-adaptor-dbi-mysqlcmap"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-dbi-mysqlcmap/"
description: "Bio::DB::GFF::Adaptor::dbi::mysqlcmap – Database adaptor for an integraded CMap/GBrowse mysql schema"
---

<p>Bio::DB::GFF::Adaptor::dbi::mysqlcmap -- Database adaptor for an integraded CMap/GBrowse mysql schema</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::DB::GFF</code></pre><h2>DESCRIPTION</h2>
<p>This adaptor implements a specific mysql database schema that is compatible with Bio::DB::GFF. It inherits from Bio::DB::GFF::Adaptor::dbi, which itself inherits from Bio::DB::GFF.</p>
<p>The schema uses several tables:</p>
<dl> 
<dt>fdata</dt> 
<dd>This is the feature data table. Its columns are: - <br/> fid	 feature ID (integer) <br/> fref reference sequence name (string) <br/> fstart start position relative to reference (integer) <br/> fstop stop position relative to reference (integer) <br/> ftypeid feature type ID (integer) <br/> fscore feature score (float); may be null <br/> fstrand strand; one of &quot;+&quot; or &quot;-&quot;; may be null <br/> fphase phase; one of 0, 1 or 2; may be null <br/> feature_id group ID used to be 'gid' (integer) <br/> ftarget_start for similarity features, the target start position (integer) <br/> ftarget_stop for similarity features, the target stop position (integer) <p>Note that it would be desirable to normalize the reference sequence name, since there are usually many features that share the same reference feature. However, in the current schema, query performance suffers dramatically when this additional join is added.</p> </dd> 
<dt>cmap_feature (replaces fgroup)</dt> 
<dd>This is the group table. There is one row for each group. This is the shared table between CMap and GBrowse. There are many CMap related columns but only a few that GBrowse uses. <p>GBrowse Columns:</p>  <pre>    feature_id     the group ID (integer)
    gclass         the class of the group (string)
    feature_name   the name of the group (string)
    </pre> <p>The group table serves multiple purposes. As you might expect, it is used to cluster features that logically belong together, such as the multiple exons of the same transcript. It is also used to assign a name and class to a singleton feature. Finally, the group table is used to identify the target of a similarity hit. This is consistent with the way in which the group field is used in the GFF version 2 format.</p> <p>The cmap_feature.feature_id field joins with the fdata.feature_id field.</p> <p>Examples:</p>  <pre>  mysql&gt; select * from cmap_feature where feature_name='sjj_2L52.1';
  +--------------+-------------+--------------+
  | feature_id   | gclass      | feature_name |
  +--------------+-------------+--------------+
  | 69736        | PCR_product | sjj_2L52.1   |
  +--------------+-------------+--------------+
  1 row in set (0.70 sec)
  mysql&gt; select fref,fstart,fstop from fdata,cmap_feature 
            where gclass='PCR_product' and feature_name = 'sjj_2L52.1' 
                  and fdata.feature_id=cmap_feature.feature_id;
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
    </pre> <p>The ftype.ftypeid field joins with the fdata.ftypeid field. Example:</p>  <pre>  mysql&gt; select fref,fstart,fstop,fmethod,fsource from fdata,cmap_feature,ftype 
         where gclass='PCR_product' 
               and feature_name = 'sjj_2L52.1'
               and fdata.feature_id=cmap_feature.feature_id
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
<p>The new constructor is identical to the &quot;dbi&quot; adaptor's <b>new()</b> method, except that the prefix &quot;dbi:mysql&quot; is added to the database DSN identifier automatically if it is not there already.</p>

<pre>  Argument       Description
  --------       -----------
  -dsn           the DBI data source, e.g. 'dbi:mysql:ens0040' or &quot;ens0040&quot;
  -user          username for authentication
  -pass          the password for authentication
</pre> <h3>get_dna</h3>
<pre> Title   : get_dna
 Usage   : $string = $db-&gt;get_dna($name,$start,$stop,$class)
 Function: get DNA string
 Returns : a string
 Args    : name, class, start and stop of desired segment
 Status  : Public
</pre>
<p>This method performs the low-level fetch of a DNA substring given its name, class and the desired range. This should probably be moved to the parent class.</p> <h3>schema</h3>
<pre> Title   : schema
 Usage   : $schema = $db-&gt;schema
 Function: return the CREATE script for the schema
 Returns : a list of CREATE statemetns
 Args    : none
 Status  : protected
</pre>
<p>This method returns a list containing the various CREATE statements needed to initialize the database tables.</p> <h3>make_classes_query</h3>
<pre> Title   : make_classes_query
 Usage   : ($query,@args) = $db-&gt;make_classes_query
 Function: return query fragment for generating list of reference classes
 Returns : a query and args
 Args    : none
 Status  : public
</pre> <h3>setup_load</h3>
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
</pre> <h3>get_feature_id</h3>
<pre> Title   : get_feature_id
 Usage   : $integer = $db-&gt;get_feature_id($ref,$start,$stop,$typeid,$groupid)
 Function: get the ID of a feature
 Returns : an integer ID or undef
 Args    : none
 Status  : private
</pre>
<p>This internal method is called by load_gff_line to look up the integer ID of an existing feature. It is ony needed when replacing a feature with new information.</p> <h3>get_table_id</h3>
<pre> Title   : get_table_id
 Usage   : $integer = $db-&gt;get_table_id($table,@ids)
 Function: get the ID of a group or type
 Returns : an integer ID or undef
 Args    : none
 Status  : private
</pre>
<p>This internal method is called by load_gff_line to look up the integer ID of an existing feature type or group. The arguments are the name of the table, and two string identifiers. For feature types, the identifiers are the method and source. For groups, the identifiers are group name and class.</p>
<p>This method requires that a statement handler named <i>lookup_$table</i>, have been created previously by <b>setup_load()</b>. It is here to overcome deficiencies in mysql's INSERT syntax.</p> <h3>make_features_by_name_where_part</h3>
<pre> Title   : make_features_by_name_where_part
 Usage   : $db-&gt;make_features_by_name_where_part
 Function: create the SQL fragment needed to select a feature by its group name &amp; class
 Returns : a SQL fragment and bind arguments
 Args    : see below
 Status  : Protected
</pre> <h3>make_features_join_part</h3>
<pre> Title   : make_features_join_part
 Usage   : $string = $db-&gt;make_features_join_part()
 Function: make join part of the features query
 Returns : a string
 Args    : none
 Status  : protected
</pre>
<p>This method creates the part of the features query that immediately follows the WHERE keyword.</p> <h3>search_notes</h3>
<pre> Title   : search_notes
 Usage   : @search_results = $db-&gt;search_notes(&quot;full text search string&quot;,$limit)
 Function: Search the notes for a text string, using mysql full-text search
 Returns : array of results
 Args    : full text search string, and an optional row limit
 Status  : public
</pre>
<p>This is a mysql-specific method. Given a search string, it performs a full-text search of the notes table and returns an array of results. Each row of the returned array is a arrayref containing the following fields:</p>

<pre>  column 1     A Bio::DB::GFF::Featname object, suitable for passing to segment()
  column 2     The text of the note
  column 3     A relevance score.
</pre> <h3>make_features_order_by_part</h3>
<pre> Title   : make_features_order_by_part
 Usage   : ($query,@args) = $db-&gt;make_features_order_by_part()
 Function: make the ORDER BY part of the features() query
 Returns : a SQL fragment and bind arguments, if any
 Args    : none
 Status  : protected
</pre>
<p>This method creates the part of the features query that immediately follows the ORDER BY part of the query issued by <b>features()</b> and related methods.</p> <h3>create_cmap_viewer_link</h3>
<pre> Title   : create_cmap_viewer_link
 Usage   : $link_str = $db-&gt;create_cmap_viewer_link(data_source=&gt;$ds,group_id=&gt;$gid)
 Function: 
 Returns : 
 Args    : 
 Status  :
</pre> <h2>BUGS</h2>
<p>none ;-)</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, bioperl</p> <h2>AUTHOR</h2>
<p>Ben Faga &lt;faga@cshl.org&gt;.</p>
<p>Modified from mysql.pm by:</p>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2002 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
