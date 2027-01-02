---
title: "TFBS::DB::JASPAR2(3)"
name: "tfbs-db-jaspar2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-db-jaspar2/"
description: "TFBS::DB::JASPAR2 – interface to MySQL relational database of pattern matrices"
---

<p>TFBS::DB::JASPAR2 – interface to MySQL relational database of pattern matrices</p> <h2>SYNOPSIS</h2>
<ul> <li>creating a database object by connecting to the existing JASPAR2-type database  <pre>    my $db = TFBS::DB::JASPAR2-&gt;connect(&quot;dbi:mysql:JASPAR2:myhost&quot;,
                                        &quot;myusername&quot;,
                                        &quot;mypassword&quot;);
    </pre> </li> <li>retrieving a TFBS::Matrix::* object from the database  <pre>    # retrieving a PFM by ID
    my $pfm = $db-&gt;get_Matrix_by_ID('M0079','PFM');
 
    #retrieving a PWM by name
    my $pwm = $db-&gt;get_Matrix_by_name('NF-kappaB', 'PWM');
    </pre> </li> <li>retrieving a set of matrices as a TFBS::MatrixSet object according to various criteria  <pre>    # retrieving a set of PWMs from a list of IDs:
    my @IDlist = ('M0019', 'M0045', 'M0073', 'M0101');
    my $matrixset = $db-&gt;get_MatrixSet(-IDs =&gt; \@IDlist,
                                       -matrixtype =&gt; &quot;PWM&quot;);
 
    # retrieving a set of ICMs from a list of names:
    my @namelist = ('p50', 'p53', 'HNF-1'. 'GATA-1', 'GATA-2', 'GATA-3');
    my $matrixset = $db-&gt;get_MatrixSet(-names =&gt; \@namelist,
                                       -matrixtype =&gt; &quot;ICM&quot;);
 
    # retrieving a set of all PFMs in the database
    # derived from human genes:
    my $matrixset = $db-&gt;get_MatrixSet(-species =&gt; ['Homo sapiens'],
                                       -matrixtype =&gt; &quot;PFM&quot;);
    </pre> </li> <li>creating a new JASPAR2-type database named MYJASPAR2:  <pre>    my $db = TFBS::DB::JASPAR2-&gt;create(&quot;dbi:mysql:MYJASPAR2:myhost&quot;,
                                       &quot;myusername&quot;,
                                       &quot;mypassword&quot;);
    </pre> </li> <li>storing a matrix in the database (currently only PFMs):  <pre>    #let $pfm is a TFBS::Matrix::PFM object
    $db-&gt;store_Matrix($pfm);
    </pre> </li>
</ul><h2>DESCRIPTION</h2>
<p>TFBS::DB::JASPAR2 is a read/write database interface module that retrieves and stores TFBS::Matrix::* and TFBS::MatrixSet objects in a relational database.</p> <h2>JASPAR2 DATA MODEL</h2>
<p>JASPAR2 is working name for a relational database model used for storing transcriptional factor pattern matrices in a MySQL database. It was initially designed to store matrices for the JASPAR database of high quality eukaryotic transcription factor specificity profiles by Albin Sandelin and Wyeth W. Wasserman. Besides the profile matrix itself, this data model stores profile ID (unique), name, structural class, basic taxonomic and bibliographic information as well as some additional optional tags.</p>
<p>Due to its data model, which precedeed the design of the module, TFBS::DB::JASPAR2 cannot store arbitrary tags for a matrix.</p>
<p>The supported tags are <br/> 'acc' # (accession number; 	 # originally for transcription factor protein seq) <br/> 'seqdb' # sequence database where 'acc' comes from <br/> 'medline' # PubMed ID <br/> 'species' # Species name <br/> 'sysgroup' <br/> 'total_ic' # total information content - redundant, present <br/> # for historical &quot;medline&quot; =&gt; ($self-&gt;_get_medline($ID) or &quot;&quot;), 		 &quot;species&quot; =&gt; ($self-&gt;_get_species($ID) or &quot;&quot;), 		 &quot;sysgroup&quot;=&gt; ($self-&gt;_get_sysgroup($ID) or &quot;&quot;), 		 &quot;type&quot; =&gt; ($self-&gt;_get_type($ID) or &quot;&quot;), 		 &quot;seqdb&quot; =&gt; ($self-&gt;_get_seqdb($ID) or &quot;&quot;), 		 &quot;acc&quot; =&gt; ($self-&gt;_get_acc($ID) or &quot;&quot;), 		 &quot;total_ic&quot;=</p>
<p>----------------------- ADVANCED ---------------------------------</p>
<p>For the developers and the curious, here is the JASPAR2 data model:</p>

<pre>       CREATE TABLE matrix_data (
         ID varchar(16) DEFAULT '' NOT NULL,
         pos_ID varchar(24) DEFAULT '' NOT NULL,
         base enum('A','C','G','T'),
         position tinyint(3) unsigned,
         raw int(3) unsigned,
         info float(7,5) unsigned, -- calculated
         pwm float(7,5) unsigned,  -- calculated
         normalized float(7,5) unsigned,
         PRIMARY KEY (pos_ID),
         KEY id_index (ID)
       );
       CREATE TABLE matrix_info (
         ID varchar(16) DEFAULT '' NOT NULL,
         name varchar(15) DEFAULT '' NOT NULL,
         type varchar(8) DEFAULT '' NOT NULL,
         class varchar(20),
         phylum varchar (32),          -- maps to 'sysgroup' tag
         litt varchar(40),             -- not used by this module
         medline int(12),
         information varchar(20),      -- not used by this module
         iterations varchar(6),
         width int(2),                 -- calculated
         consensus varchar(25),        -- calculated
         IC float(6,4),                -- maps to 'total_ic' tag
         sites int(3) unsigned,        -- not used by this module
         PRIMARY KEY (ID)
       )
       CREATE TABLE matrix_seqs (
         ID varchar(16) DEFAULT '' NOT NULL,
         internal varchar(8) DEFAULT '' NOT NULL,
         seq_db varchar(15) NOT NULL,
         seq varchar(10) NOT NULL,
         PRIMARY KEY (ID, seq_db, seq)
       )
       CREATE TABLE matrix_species (
         ID varchar(16) DEFAULT '' NOT NULL,
         internal varchar(8) DEFAULT '' NOT NULL,
         species varchar(24) NOT NULL,
         PRIMARY KEY (ID, species)
       )
</pre>
<p>It is our best intention to hide the details of this data model, which we are using on a daily basis in our work, from most TFBS users, simply because for historical reasons some table column names are confusing at best. Most users should only know the methods to store the data and which tags are supported.</p>
<p>-------------------------------------------------------------------------</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : DEPRECATED - for backward compatibility only
           Use connect() or create() instead
</pre> <h3>connect</h3>
<pre> Title   : connect
 Usage   : my $db =
            TFBS::DB::JASPAR2-&gt;connect(&quot;dbi:mysql:DATABASENAME:HOSTNAME&quot;,
                                        &quot;USERNAME&quot;,
                                        &quot;PASSWORD&quot;);
 Function: connects to the existing JASPAR2-type database and
           returns a database object that interfaces the database
 Returns : a TFBS::DB::JASPAR2 object
 Args    : a standard database connection triplet
           (&quot;dbi:mysql:DATABASENAME:HOSTNAME&quot;,  &quot;USERNAME&quot;, &quot;PASSWORD&quot;)
           In place of DATABASENAME, HOSTNAME, USERNAME and PASSWORD,
           use the actual values. PASSWORD and USERNAME might be
           optional, depending on the user access permissions for
           the database server.
</pre> <h3>create</h3>
<pre> Title   : create
 Usage   : my $newdb =
            TFBS::DB::JASPAR2-&gt;create(&quot;dbi:mysql:NEWDATABASENAME:HOSTNAME&quot;,
                                      &quot;USERNAME&quot;,
                                      &quot;PASSWORD&quot;);
 Function: connects to the database server, creates a new JASPAR2-type database and returns a database
           object that interfaces the database
 Returns : a TFBS::DB::JASPAR2 object
 Args    : a standard database connection triplet
            (&quot;dbi:mysql:NEWDATABASENAME:HOSTNAME&quot;,  &quot;USERNAME&quot;, &quot;PASSWORD&quot;)
           In place of NEWDATABASENAME, HOSTNAME, USERNAME and
           PASSWORD use the actual values. PASSWORD and USERNAME
           might be optional, depending on the users access permissions
           for the database server.
</pre> <h3>dbh</h3>
<pre> Title   : dbh
 Usage   : my $dbh = $db-&gt;dbh();
           $dbh-&gt;do(&quot;UPDATE matrix_data SET name='ADD1' WHERE NAME='SREBP2'&quot;);
 Function: returns the DBI database handle of the MySQL database
           interfaced by $db; THIS IS USED FOR WRITING NEW METHODS
           FOR DIRECT RELATIONAL DATABASE MANIPULATION - if you
           have write access AND do not know what you are doing,
           you can severely  corrupt the data
           For documentation about database handle methods, see L&lt;DBI&gt;
 Returns : the database (DBI) handle of the MySQL JASPAR2-type
           relational database associated with the TFBS::DB::JASPAR2
           object
 Args    : none
</pre> <h3>get_Matrix_by_ID</h3>
<pre> Title   : get_Matrix_by_ID
 Usage   : my $pfm = $db-&gt;get_Matrix_by_ID('M00034', 'PFM');
 Function: fetches matrix data under the given ID from the
           database and returns a TFBS::Matrix::* object
 Returns : a TFBS::Matrix::* object; the exact type of the
           object depending on the second argument (allowed
           values are 'PFM', 'ICM', and 'PWM'); returns undef if
           matrix with the given ID is not found
 Args    : (Matrix_ID, Matrix_type)
           Matrix_ID is a string; Matrix_type is one of the
           following: 'PFM' (raw position frequency matrix),
           'ICM' (information content matrix) or 'PWM' (position
           weight matrix)
           If Matrix_type is omitted, a PWM is retrieved by default.
</pre> <h3>get_Matrix_by_name</h3>
<pre> Title   : get_Matrix_by_name
 Usage   : my $pfm = $db-&gt;get_Matrix_by_name('HNF-1', 'PWM');
 Function: fetches matrix data under the given name from the
           database and returns a TFBS::Matrix::* object
 Returns : a TFBS::Matrix::* object; the exact type of the object
           depending on the second argument (allowed values are
           'PFM', 'ICM', and 'PWM')
 Args    : (Matrix_name, Matrix_type)
           Matrix_name is a string; Matrix_type is one of the
           following:
           'PFM' (raw position frequency matrix),
           'ICM' (information content matrix) or
           'PWM' (position weight matrix)
           If Matrix_type is omitted, a PWM is retrieved by default.
 Warning : According to the current JASPAR2 data model, name is
           not necessarily a unique identifier. In the case where
           there are several matrices with the same name in the
           database, the function fetches the first one and prints
           a warning on STDERR. You have been warned.
</pre> <h3>get_MatrixSet</h3>
<pre> Title   : get_MatrixSet
 Usage   : my $matrixset = $db-&gt;get_MatrixSet(%args);
 Function: fetches matrix data under for all matrices in the database
           matching criteria defined by the named arguments
           and returns a TFBS::MatrixSet object
 Returns : a TFBS::MatrixSet object
 Args    : This method accepts named arguments:
           -IDs        # a reference to an array of IDs (strings)
           -names      # a reference to an array of
                       #  transcription factor names (string)
           -classes    # a reference to an array of
                       #  structural class names (strings)
           -species    # a reference to an array of
                       #   Latin species names (strings)
           -sysgroups  # a reference to an array of
                       #  higher taxonomic categories (strings)
           -matrixtype # a string, 'PFM', 'ICM' or 'PWM'
           -min_ic     # float, minimum total information content
                       #   of the matrix
</pre>
<p>The five arguments that expect list references are used in database query formulation: elements within lists are combined with 'OR' operators, and the lists of different types with 'AND'. For example,</p>

<pre>    my $matrixset = $db-&gt;(-classes =&gt; ['TRP_CLUSTER', 'FORKHEAD'],
                          -species =&gt; ['Homo sapiens', 'Mus musculus'],
                          -matrixtype =&gt; 'PWM');
</pre>
<p>gives a set of PWMs whose (structural clas is 'TRP_CLUSTER' OR 'FORKHEAD') AND (the species they are derived from is 'Homo sapiens' OR 'Mus musculus').</p>
<p>The -min_ic filter is applied after the query in the sense that the matrices profiles with total information content less than specified are not included in the set.</p> <h3>store_Matrix</h3>
<pre> Title   : store_Matrix
 Usage   : $db-&gt;store_Matrix($pfm);
 Function: Stores the contents of a TFBS::Matrix::DB object in the database
 Returns : 0 on success; $@ contents on failure
           (this is too C-like and may change in future versions)
 Args    : (PFM_object)
           A TFBS::Matrix::PFM object
 Comment : this is an experimental method that is not 100% bulletproof;
           use at your own risk
</pre> <h3>store_MatrixSet</h3>
<pre> Title   : store_MatrixSet
 Usage   : $db-&gt;store_Matrix($matrixset);
 Function: Stores the TFBS::DB::PFM object that are part of a
           TFBS::MatrixSet object into the database
 Returns : 0 on success; $@ contents on failure
           (this is too C-like and may change in future versions)
 Args    : (MatrixSet_object)
           A TFBS::MatrixSet object
 Comment : THIS METHOD IS NOT YET IMPLEMENTED
</pre> <h3>delete_Matrix_having_ID</h3>
<pre> Title   : delete_Matrix_having_ID
 Usage   : $db-&gt;delete_Matrix_with_ID('M00045');
 Function: Deletes the matrix having the given ID from the database
 Returns : 0 on success; $@ contents on failure
           (this is too C-like and may change in future versions)
 Args    : (ID)
           A string
 Comment : Yeah, yeah, 'delete_Matrix_having_ID' is a stupid name
           for a method, but at least it should be obviuos what it does.
</pre>
