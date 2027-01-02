---
title: "TFBS::DB::JASPAR7(3)"
name: "tfbs-db-jaspar7"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-db-jaspar7/"
description: "TFBS::DB::JASPAR – interface to MySQL relational database of pattern matrices. Currently status: experimental."
---

<p>TFBS::DB::JASPAR – interface to MySQL relational database of pattern matrices. Currently status: experimental.</p> <h2>SYNOPSIS</h2>
<ul> <li>creating a database object by connecting to the existing JASPAR6-type database  <pre>    my $db = TFBS::DB::JASPAR6-&gt;connect(&quot;dbi:mysql:JASPAR6:myhost&quot;,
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
     @namelist = ('p50', 'p53', 'HNF-1'. 'GATA-1', 'GATA-2', 'GATA-3');
    my $matrixset = $db-&gt;get_MatrixSet(-names =&gt; \@namelist,
                       -matrixtype =&gt; &quot;ICM&quot;);
    </pre> </li> <li>creating a new JASPAR6-type database named MYJASPAR6:  <pre>    my $db = TFBS::DB::JASPAR4-&gt;create(&quot;dbi:mysql:MYJASPAR6:myhost&quot;,
                       &quot;myusername&quot;,
                       &quot;mypassword&quot;);
    </pre> </li> <li>storing a matrix in the database (currently only PFMs):  <pre>    #let $pfm is a TFBS::Matrix::PFM object
    $db-&gt;store_Matrix($pfm);
    </pre> </li>
</ul><h2>DESCRIPTION</h2>
<p>TFBS::DB::JASPAR is a read/write database interface module that retrieves and stores TFBS::Matrix::* and TFBS::MatrixSet objects in a relational database. The interface is nearly identical to the JASPAR2 and JASPAR4 interface, while the underlying data model is different</p> <h2>JASPAR6 DATA MODEL</h2>
<p>JASPAR6 is working name for a relational database model used for storing transcriptional factor pattern matrices in a MySQL database. It was initially designed (JASPAR2) to store matrices for the JASPAR database of high quality eukaryotic transcription factor specificity profiles by Albin Sandelin and Wyeth W. Wasserman. Besides the profile matrix itself, this data model stores profile ID (unique), name, structural class, basic taxonomic and bibliographic information as well as some additional, and custom, tags.</p>
<p>Here goes a moore thorough description on tables and IDs</p>
<p>----------------------- ADVANCED ---------------------------------</p>
<p>For the developers and the curious, here is the JASPAR6 data model:</p>
<p>MISSING TEXT HEER ON HOW IT WORKS</p>
<p>It is our best intention to hide the details of this data model, which we are using on a daily basis in our work, from most TFBS users. Most users should only know the methods to store the data and which tags are supported.</p>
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
        TFBS::DB::JASPAR6-&gt;connect(&quot;dbi:mysql:DATABASENAME:HOSTNAME&quot;,
                    &quot;USERNAME&quot;,
                    &quot;PASSWORD&quot;);
 Function: connects to the existing JASPAR6-type database and
       returns a database object that interfaces the database
 Returns : a TFBS::DB::JASPAR6 object
 Args    : a standard database connection triplet
       (&quot;dbi:mysql:DATABASENAME:HOSTNAME&quot;,  &quot;USERNAME&quot;, &quot;PASSWORD&quot;)
       In place of DATABASENAME, HOSTNAME, USERNAME and PASSWORD,
       use the actual values. PASSWORD and USERNAME might be
       optional, depending on the user's access permissions for
       the database server.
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
</pre> <h3>store_Matrix</h3>
<pre> Title   : store_Matrix
 Usage   : $db-&gt;store_Matrix($matrixobject);
 Function: Stores the contents of a TFBS::Matrix::DB object in the database
 Returns : 0 on success; $@ contents on failure
       (this is too C-like and may change in future versions)
 Args    : (PFM_object)
       A TFBS::Matrix::PFM, FBS::Matrix::PWM or FBS::Matrix::ICM object.
       PFM object are recommended to use, as they are eaily converted to
       other formats
    # might have to give version and collection here
 Comment : this is an experimental method that is not 100% bulletproof;
       use at your own risk
</pre> <h3>get_Matrix_by_ID</h3>
<pre> Title   : get_Matrix_by_ID
 Usage   : my $pfm = $db-&gt;get_Matrix_by_ID('M00034', 'PFM');
 Function: fetches matrix data under the given ID from the
           database and returns a TFBS::Matrix::* object
 Returns : a TFBS::Matrix::* object; the exact type of the
       object depending on what form the matrix is stored
       in the database (PFM is default)
 Args    : (Matrix_ID)
       Matrix_ID id is a string which refers to the stable 
           JASPAR ID (usually something like &quot;MA0001&quot;) with 
           or without version numbers. &quot;MA0001&quot; will give the 
           latest version on MA0001, while &quot;MA0001.2&quot; will give
           the second version, if existing. Warnings will be 
           given for non-existing matrices.
</pre> <h3>get_Matrix_by_name</h3>
<pre> Title   : get_Matrix_by_name
 Usage   : my $pfm = $db-&gt;get_Matrix_by_name('HNF-1');
 Function: fetches matrix data under the given name from the
       database and returns a TFBS::Matrix::* object
 Returns : a TFBS::Matrix::* object; the exact type of the object
       depending on what form the matrix object was stored in
       the database (default PFM))
 Args    : (Matrix_name)
       
 Warning : According to the current JASPAR6 data model, name is
       not necessarily a unique identifier. Also, names change 
           over time. 
           In the case where
       there are several matrices with the same name in the
       database, the function fetches the first one and prints
       a warning on STDERR. You've been warned.
           Some matrices have multiple versions. The function will 
           return the latest version. For specific versions, use 
           get_Matrix_by_ID($ID.$version)
</pre> <h3>get_MatrixSet</h3>
<pre> Title   : get_MatrixSet
 Usage   : my $matrixset = $db-&gt;get_MatrixSet(%args);
 Function: fetches matrix data under for all matrices in the database
       matching criteria defined by the named arguments
       and returns a TFBS::MatrixSet object
 Returns : a TFBS::MatrixSet object
 Args    : This method accepts named arguments, corresponding to arbitrary tags, and also some utility functions
           Note that this is different from JASPAR2 and to some extent JASPAR4. As any tag is supported for
           database storage, any tag can be used for information retrieval.
           Additionally, arguments as 'name','class','collection' can be used (even though
           they are not tags.
           Per default, only the last version of the matrix is given. The only way to get older matrices out of this 
           to use an array of IDs with actual versions like MA0001.1, or set the argyment -all_versions=&gt;1, in which  case you get all versions for each stable ID
                                           
                                           
           
      Examples include:
 Fundamental matrix features
    -all # gives absolutely all matrix entry, regardless of versin and collection. Only useful for backup situations and sanity checks. Takes precedence over everything else
        
        -ID        # a reference to an array of stable IDs (strings), with or without version, as above. tyically something like &quot;MA0001.2&quot; . Takes precedence over everything salve -all       
 -name      # a reference to an array of
               #  transcription factor names (string). Will only take latest version. NOT a preferred way to access since names change over time
       -collection # a string corresponding to a JASPAR collection. Per default CORE      
       -all_versions # gives all matrix versions that fit with rest of criteria, including obsolete ones.Is off per default. 
             # Typical usage is in combiation with a stable IDs withou versions to get all versinos of a particular matrix      
          Typical tag queries:
    These can be either a string or a reference to an array of strings. If it is an arrau it will be interpreted as as an &quot;or&quot;s statement                                      
       -class    # a reference to an array of
               #  structural class names (strings)
       -species    # a reference to an array of
               #   NCBI Taxonomy IDs (integers)
       -taxgroup  # a reference to an array of
               #  higher taxonomic categories (string)
</pre>
<p>Computed features of the matrices <br/> -min_ic # float, minimum total information content <br/> # of the matrix. <br/> -matrixtype #string describing type of matrix to retrieve. If left out, the format <br/> will revert to the database format, which is PFM.</p>
<p>The arguments that expect list references are used in database query formulation: elements within lists are combined with 'OR' operators, and the lists of different types with 'AND'. For example,</p>

<pre>    my $matrixset = $db-&gt;(-class =&gt; ['TRP_CLUSTER', 'FORKHEAD'],
              -species =&gt; ['Homo sapiens', 'Mus musculus'],
              );
</pre>
<p>gives a set of TFBS::Matrix::PFM objects (given that the matrix models are stored as such) <br/> whose (structural clas is 'TRP_CLUSTER' OR'FORKHEAD') AND (the species they are derived <br/> from is 'Homo sapiens'OR 'Mus musculus').</p>
<p>As above, unless IDs with version numbers are used, only one matrix per stable ID wil be returned: the matrix with the highest version number</p>
<p>The -min_ic filter is applied after the query in the sense that the matrices profiles with total information content less than specified are not included in the set.</p> <h3>delete_Matrix_having_ID</h3>
<pre> Title   : delete_Matrix_having_ID
 Usage   : $db-&gt;delete_Matrix_with_ID('M00045.1');
 Function: Deletes the matrix having the given ID from the database
 Returns : 0 on success; $@ contents on failure
       (this is too C-ike and may change in future versions)
 Args    : (ID)
       A string. Has to be a matrix ID with version suffix in JASPAR6.
 Comment : Yeah, yeah, 'delete_Matrix_having_ID' is a stupid name
       for a method, but at least it should be obviuos what it does.
</pre> <h3>get_TFFM_by_ID</h3>
<pre> Title   : get_TFFM_by_ID
 Usage   : my $tffm = $db-&gt;get_TFFM_by_ID('TFFM0001');
 Function: fetches TFFM data under the given ID from the
           database and returns a TFBS::TFFM object.
 Returns : a TFBS::TFFM object
 Args    : TFFM ID
           TFFM_ID id is a string which refers to the stable 
           JASPAR TFFM ID (usually something like &quot;TFFM0001&quot;) with 
           or without version numbers. &quot;TFFM0001&quot; will give the 
           latest version on TFFM0001, while &quot;TFFM0001.2&quot; will give
           the second version, if existing. Warnings will be 
           given for non-existing TFFMs.
</pre> <h3>get_TFFM_by_matrix_ID</h3>
<pre> Title   : get_TFFM_by_matrix_ID
 Usage   : my $tffm = $db-&gt;get_TFFM_by_matrix_ID('MA0001.1');
 Function: fetches TFFM data under related to the given matrix ID from the
           database and returns a TFBS::TFFM object.
 Returns : a TFBS::TFFM object
 Args    : Matrix ID
           Matrix ID id is a string which refers to the stable 
           JASPAR matrix ID (usually something like &quot;MA0148.3&quot;).
           Note that this *should* be a fully qualified matrix ID (with
           version) as the TFFM is related to a specific version of a
           matrix. If no matrix version is given, the latest version of
           the matrix is retrieved and the corresponding TFFM for that
           matrix version is retrieved (could be no TFFM).
           In general only a few matrices have associated TFFMs so in many
           cases no TFFM will be retrieved. In these cases we return undef.
</pre> <h3>get_TFFM_by_name</h3>
<pre> Title   : get_TFFM_by_name
 Usage   : my $tffm = $db-&gt;get_TFFM_by_name('HNF-1');
 Function: fetches TFFM data under the given name from the
           database and returns a TFBS::TFFM object
 Returns : a TFBS::TFFM object
 Args    : A TFFM name - the name of the transcription factor for which
           this TFFM was modelled. This is the same as the name of the
           matrix used to train the TFFM.
       
 Warning : According to the current JASPAR data model, name is
           not necessarily a unique identifier. Also, names change 
           over time. 
           In the case where there are several TFFMs with the same name in
           the database, the function fetches the first one and prints
           a warning on STDERR. You've been warned.
           Some matrices have multiple versions. The function will 
           return the latest version. For specific versions, use 
           get_TFFM_by_ID($ID.$version)
</pre>
