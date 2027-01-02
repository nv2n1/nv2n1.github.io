---
title: "Bio::Tools::EUtilities(3)"
name: "bio-tools-eutilities"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities/"
description: "Bio::Tools::EUtilities – NCBI eutil XML parsers."
---

<p>Bio::Tools::EUtilities – NCBI eutil XML parsers.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  # from file or fh
  my $parser = Bio::Tools::EUtilities-&gt;new(
                                       -eutil    =&gt; 'einfo',
                                       -file     =&gt; 'output.xml'
                                        );
  # or HTTP::Response object...
  my $parser = Bio::Tools::EUtilities-&gt;new(
                                       -eutil =&gt; 'esearch',
                                       -response =&gt; $response
                                        );
  # esearch, esummary, elink
  @ids = $parser-&gt;get_ids(); # returns array or array ref of IDs
  # egquery, espell
  $term = $parser-&gt;get_term(); # returns array or array ref of IDs
  # elink, einfo
  $db = $parser-&gt;get_database(); # returns database
  # Query-related methods (esearch, egquery, espell data)
  # eutil data centered on use of search terms
  my $ct = $parser-&gt;get_count; # uses optional database for egquery count
  my $translation = $parser-&gt;get_count;
  my $corrected = $parser-&gt;get_corrected_query; # espell
  while (my $gquery = $parser-&gt;next_GlobalQuery) {
     # iterates through egquery data
  }
  # Info-related methods (einfo data)
  # database-related information
  my $desc = $parser-&gt;get_description;
  my $update = $parser-&gt;get_last_update;
  my $nm = $parser-&gt;get_menu_name;
  my $ct = $parser-&gt;get_record_count;
  while (my $field = $parser-&gt;next_FieldInfo) {
      # ...
  }
  while (my $field = $parser-&gt;next_LinkInfo) {
      # ...
  }
  # History methods (epost data, some data returned from elink)
  # data which enables one to retrieve and query against user-stored
  # information on the NCBI server
  while (my $cookie = $parser-&gt;next_History) {
      # ...
  }
  my @hists = $parser-&gt;get_Histories;
  # Bio::Tools::EUtilities::Summary (esummary data)
  # information on a specific database record
  # retrieve nested docsum data
  while (my $docsum = $parser-&gt;next_DocSum) {
      print "ID:",$docsum-&gt;get_ids,"\n";
      while (my $item = $docsum-&gt;next_Item) {
          # do stuff here...
          while (my $listitem = $docsum-&gt;next_ListItem) {
              # do stuff here...
              while (my $listitem = $docsum-&gt;next_Structure) {
                  # do stuff here...
              }
          }
      }
  }
  # retrieve flattened item list per DocSum
  while (my $docsum = $parser-&gt;next_DocSum) {
     my @items = $docsum-&gt;get_all_DocSum_Items;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Parses NCBI eutils XML output for retrieving IDs and other information. Part of the BioPerl EUtilities system.</p>
<p>This is a general parser for eutils XML; data from efetch is NOT parsed (this requires separate format-dependent parsers). All other XML for eutils is parsed. These modules can be used independently of Bio::DB::EUtilities and Bio::Tools::EUtilities::EUtilParameters; if used in this way, only data present in the XML will be parsed out (other bits are retrieved from a passed-in Bio::Tools::EUtilities::EUtilParameters instance used while querying the database)</p> <h2>TODO</h2>
<p>This module is largely complete. However there are a few holes which will eventually be filled in. TranslationSets from esearch are not currently parsed, for instance.</p> <h3>Constructor methods</h3> <h3>new</h3>
<pre> Title    : new
 Usage    : my $parser = Bio::Tools::EUtilities-&gt;new(-file =&gt; 'my.xml',
                                                    -eutil =&gt; 'esearch');
 Function : create Bio::Tools::EUtilities instance
 Returns  : new Bio::Tools::EUtilities instance
 Args     : -file/-fh - File or filehandle
            -eutil    - eutil parser to use (supports all but efetch)
            -response - HTTP::Response object (optional)
</pre> <h2>Bio::Tools::EUtilities methods</h2> <h3>cache_response</h3>
<pre> Title    : cache_response
 Usage    : $parser-&gt;cache_response(1)
 Function : sets flag to cache response object (off by default)
 Returns  : value eval'ing to TRUE or FALSE
 Args     : value eval'ing to TRUE or FALSE
 Note     : must be set prior to any parsing run
</pre> <h3>response</h3>
<pre> Title    : response
 Usage    : my $response = $parser-&gt;response;
 Function : Get/Set HTTP::Response object
 Returns  : HTTP::Response
 Args     : HTTP::Response
 Note     : to prevent object from destruction set cache_response() to TRUE
</pre> <h3>parameter_base</h3>
<pre> Title    : parameter_base
 Usage    : my $response = $parser-&gt;parameter_base;
 Function : Get/Set Bio::ParameterBaseI object (should be Bio::Tools::EUtilities::EUtilParameters)
 Returns  : Bio::Tools::EUtilities::EUtilParameters || undef
 Args     : (optional) Bio::Tools::EUtilities::EUtilParameters
 Note     : If this object is present, it may be used as a last resort for
            some data values if parsed XML does not contain said values (for
            instance, database, term, IDs, etc).
</pre> <h3>data_parsed</h3>
<pre> Title    : data_parsed
 Usage    : if ($parser-&gt;data_parsed) {...}
 Function : returns TRUE if data has been parsed
 Returns  : value eval'ing to TRUE or FALSE
 Args     : none (set within parser)
 Note     : mainly internal method (set in case user wants to check
            whether parser is exhausted).
</pre> <h3>is_lazy</h3>
<pre> Title    : is_lazy
 Usage    : if ($parser-&gt;is_lazy) {...}
 Function : returns TRUE if parser is set to lazy parsing mode
            (only affects elink/esummary)
 Returns  : Boolean
 Args     : none
 Note     : Permanently set in constructor.  Still highly experimental.
            Don't stare directly at happy fun ball...
</pre> <h3>parse_data</h3>
<pre> Title    : parse_data
 Usage    : $parser-&gt;parse_data
 Function : direct call to parse data; normally implicitly called
 Returns  : none
 Args     : none
</pre> <h3>to_string</h3>
<pre> Title    : to_string
 Usage    : $foo-&gt;to_string()
 Function : converts current object to string
 Returns  : none
 Args     : (optional) simple data for text formatting
 Note     : Implemented in plugins
</pre> <h3>print_all</h3>
<pre> Title    : print_all
 Usage    : $info-&gt;print_all();
            $info-&gt;print_all(-fh =&gt; $fh, -cb =&gt; $coderef);
 Function : prints (dumps) all data in parser.  Unless a coderef is supplied,
            this just dumps the parser-specific to_string method to either a
            file/fh or STDOUT
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.  This is
                   passed in the parser object
           -wrap : number of columns to wrap default text output to (def = 80)
 Notes    : only applicable for einfo.  If -file or -fh are not defined,
            prints to STDOUT
</pre> <h2>Bio::Tools::EUtilities::EUtilDataI methods</h2> <h3>eutil</h3>
<pre> Title    : eutil
 Usage    : $eutil-&gt;$foo-&gt;eutil
 Function : Get/Set eutil
 Returns  : string
 Args     : string (eutil)
 Throws   : on invalid eutil
</pre> <h3>datatype</h3>
<pre> Title    : datatype
 Usage    : $type = $foo-&gt;datatype;
 Function : Get/Set data object type
 Returns  : string
 Args     : string
</pre> <h2>Methods useful for multiple eutils</h2> <h3>get_ids</h3>
<pre> Title    : get_ids
 Usage    : my @ids = $parser-&gt;get_ids
 Function : returns array of requested IDs (see Notes for more specifics)
 Returns  : array
 Args     : [conditional] not required except when running elink queries against
            multiple databases. In case of the latter, the database name is
            optional but recommended when retrieving IDs as the ID list will
            be globbed together. In such cases, if a db name isn't provided a
            warning is issued as a reminder.
 Notes    : esearch    : returned ID list
            elink      : returned ID list (see Args above for caveats)
            all others : from parameter_base-&gt;id or undef
</pre> <h3>get_database</h3>
<pre> Title    : get_database
 Usage    : my $db = $info-&gt;get_database;
 Function : returns single database name (eutil-compatible).  This is the
            queried database. For most eutils this is straightforward. For
            elinks (which have 'db' and 'dbfrom') this is db/dbto, for egquery,
            it is the first db in the list (you probably want get_databases
            instead)
 Returns  : string
 Args     : none
 Notes    : egquery    : first db in the query (you probably want get_databases)
            einfo      : the queried database
            espell     : the queried database
            all others : from parameter_base-&gt;db or undef
</pre> <h3>get_db (alias for get_database)</h3> <h3>get_databases</h3>
<pre> Title    : get_databases
 Usage    : my @dbs = $parser-&gt;get_databases
 Function : returns list of databases
 Returns  : array of strings
 Args     : none
 Notes    : This is guaranteed to return a list of databases. For a single
            database use the convenience method get_db/get_database
            egquery    : list of all databases in the query
            einfo      : the queried database, or the available databases
            espell     : the queried database
            elink      : collected from each LinkSet
            all others : from parameter_base-&gt;db or undef
</pre> <h3>get_dbs (alias for get_databases)</h3> <h3>next_History</h3>
<pre> Title    : next_History
 Usage    : while (my $hist=$parser-&gt;next_History) {...}
 Function : returns next HistoryI (if present).
 Returns  : Bio::Tools::EUtilities::HistoryI (Cookie or LinkSet)
 Args     : none
 Note     : esearch, epost, and elink are all capable of returning data which
            indicates search results (in the form of UIDs) is stored on the
            remote server. Access to this data is wrapped up in simple interface
            (HistoryI), which is implemented in two classes:
            Bio::DB::EUtilities::History (the simplest) and
            Bio::DB::EUtilities::LinkSet. In general, calls to epost and esearch
            will only return a single HistoryI object (formerly known as a
            Cookie), but calls to elink can generate many depending on the
            number of IDs, the correspondence, etc. Hence this iterator, which
            allows one to retrieve said data one piece at a time.
</pre> <h3>next_cookie (alias for next_History)</h3> <h3>get_Histories</h3>
<pre> Title    : get_Histories
 Usage    : my @hists = $parser-&gt;get_Histories
 Function : returns list of HistoryI objects.
 Returns  : list of Bio::Tools::EUtilities::HistoryI (History or LinkSet)
 Args     : none
</pre> <h2>Query-related methods</h2> <h3>get_count</h3>
<pre> Title    : get_count
 Usage    : my $ct = $parser-&gt;get_count
 Function : returns the count (hits for a search)
 Returns  : integer
 Args     : [CONDITIONAL] string with database name - used to retrieve
            count from specific database when using egquery
 Notes    : egquery    : count for specified database (specified above)
            esearch    : count for last search
            all others : undef
</pre> <h3>get_term</h3>
<pre> Title    : get_term
 Usage    : $st = $qd-&gt;get_term;
 Function : retrieve the term for the global search
 Returns  : string
 Args     : none
 Notes    : egquery    : search term
            espell     : search term
            esearch    : from parameter_base-&gt;term or undef
            all others : undef
</pre> <h3>get_translation_from</h3>
<pre> Title   : get_translation_from
 Usage   : $string = $qd-&gt;get_translation_from();
 Function: portion of the original query replaced with translated_to()
 Returns : string
 Args    : none
 Note    : only applicable for esearch
</pre> <h3>get_translation_to</h3>
<pre> Title   : get_translation_to
 Usage   : $string = $qd-&gt;get_translation_to();
 Function: replaced string used in place of the original query term in translation_from()
 Returns : string
 Args    : none
 Note    : only applicable for esearch
</pre> <h3>get_retstart</h3>
<pre> Title    : get_retstart
 Usage    : $start = $qd-&gt;get_retstart();
 Function : retstart setting for the query (either set or NCBI default)
 Returns  : Integer
 Args     : none
 Notes    : esearch    : retstart
            esummary   : retstart
            all others : from parameter_base-&gt;retstart or undef
</pre> <h3>get_retmax</h3>
<pre> Title    : get_retmax
 Usage    : $max = $qd-&gt;get_retmax();
 Function : retmax setting for the query (either set or NCBI default)
 Returns  : Integer
 Args     : none
 Notes    : esearch    : retmax
            esummary   : retmax
            all others : from parameter_base-&gt;retmax or undef
</pre> <h3>get_query_translation</h3>
<pre> Title   : get_query_translation
 Usage   : $string = $qd-&gt;get_query_translation();
 Function: returns the translated query used for the search (if any)
 Returns : string
 Args    : none
 Notes   : only applicable for esearch.  This is the actual term used for
           esearch.
</pre> <h3>get_corrected_query</h3>
<pre> Title    : get_corrected_query
 Usage    : my $cor = $eutil-&gt;get_corrected_query;
 Function : retrieves the corrected query when using espell
 Returns  : string
 Args     : none
 Notes    : only applicable for espell.
</pre> <h3>get_replaced_terms</h3>
<pre> Title    : get_replaced_terms
 Usage    : my $term = $eutil-&gt;get_replaced_terms
 Function : returns array of strings replaced in the query
 Returns  : string
 Args     : none
 Notes    : only applicable for espell
</pre> <h3>next_GlobalQuery</h3>
<pre> Title    : next_GlobalQuery
 Usage    : while (my $query = $eutil-&gt;next_GlobalQuery) {...}
 Function : iterates through the queries returned from an egquery search
 Returns  : GlobalQuery object
 Args     : none
 Notes    : only applicable for egquery
</pre> <h3>get_GlobalQueries</h3>
<pre> Title    : get_GlobalQueries
 Usage    : @queries = $eutil-&gt;get_GlobalQueries
 Function : returns list of GlobalQuery objects
 Returns  : array of GlobalQuery objects
 Args     : none
 Notes    : only applicable for egquery
</pre> <h3>print_GlobalQueries</h3>
<pre> Title    : print_GlobalQueries
 Usage    : $docsum-&gt;print_GlobalQueries();
            $docsum-&gt;print_GlobalQueries(-fh =&gt; $fh, -callback =&gt; $coderef);
 Function : prints item data for all global queries.  The default printing
            method is each item per DocSum is printed with relevant values if
            present in a simple table using Text::Wrap.
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.  This is passed
                   in a GlobalQuery object;
           -wrap : number of columns to wrap default text output to (def = 80)
 Notes    : only applicable for esummary.  If -file or -fh are not defined,
            prints to STDOUT
</pre> <h2>Summary-related methods</h2> <h3>next_DocSum</h3>
<pre> Title    : next_DocSum
 Usage    : while (my $ds = $esum-&gt;next_DocSum) {...}
 Function : iterate through DocSum instances
 Returns  : single Bio::Tools::EUtilities::Summary::DocSum
 Args     : none yet
 Notes    : only applicable for esummary
</pre> <h3>get_DocSums</h3>
<pre> Title    : get_DocSums
 Usage    : my @docsums = $esum-&gt;get_DocSums
 Function : retrieve a list of DocSum instances
 Returns  : array of Bio::Tools::EUtilities::Summary::DocSum
 Args     : none
 Notes    : only applicable for esummary
</pre> <h3>print_DocSums</h3>
<pre> Title    : print_DocSums
 Usage    : $docsum-&gt;print_DocSums();
            $docsum-&gt;print_DocSums(-fh =&gt; $fh, -cb =&gt; $coderef);
 Function : prints item data for all docsums.  The default data is generated
            via DocSum::to_string
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.  This is passed
                   in a DocSum object
           -wrap : number of columns to wrap default text output to (def = 80)
 Notes    : only applicable for esummary.  If -file or -fh are not defined,
            prints to STDOUT
</pre> <h2>Info-related methods</h2> <h3>get_available_databases</h3>
<pre> Title    : get_available_databases
 Usage    : my @dbs = $info-&gt;get_available_databases
 Function : returns list of available eutil-compatible database names
 Returns  : Array of strings
 Args     : none
 Notes    : only applicable for einfo.
</pre> <h3>get_record_count</h3>
<pre> Title    : get_record_count
 Usage    : my $ct = $eutil-&gt;get_record_count;
 Function : returns database record count
 Returns  : integer
 Args     : none
 Notes    : only applicable for einfo.
</pre> <h3>get_last_update</h3>
<pre> Title    : get_last_update
 Usage    : my $time = $info-&gt;get_last_update;
 Function : returns string containing time/date stamp for last database update
 Returns  : integer
 Args     : none
 Notes    : only applicable for einfo.
</pre> <h3>get_menu_name</h3>
<pre> Title    : get_menu_name
 Usage    : my $nm = $info-&gt;get_menu_name;
 Function : returns string of database menu name
 Returns  : string
 Args     : none
 Notes    : only applicable for einfo.
</pre> <h3>get_description</h3>
<pre> Title    : get_description
 Usage    : my $desc = $info-&gt;get_description;
 Function : returns database description
 Returns  : string
 Args     : none
 Notes    : only applicable for einfo.
</pre> <h3>next_FieldInfo</h3>
<pre> Title    : next_FieldInfo
 Usage    : while (my $field = $info-&gt;next_FieldInfo) {...}
 Function : iterate through FieldInfo objects
 Returns  : Field object
 Args     : none
 Notes    : only applicable for einfo. Uses callback() for filtering if defined
            for 'fields'
</pre> <h3>get_FieldInfo</h3>
<pre> Title    : get_FieldInfo
 Usage    : my @fields = $info-&gt;get_FieldInfo;
 Function : returns list of FieldInfo objects
 Returns  : array (FieldInfo objects)
 Args     : none
 Notes    : only applicable for einfo.
</pre> <h3>next_LinkInfo</h3>
<pre> Title    : next_LinkInfo
 Usage    : while (my $link = $info-&gt;next_LinkInfo) {...}
 Function : iterate through LinkInfo objects
 Returns  : LinkInfo object
 Args     : none
 Notes    : only applicable for einfo.  Uses callback() for filtering if defined
            for 'linkinfo'
</pre> <h3>get_LinkInfo</h3>
<pre> Title    : get_LinkInfo
 Usage    : my @links = $info-&gt;get_LinkInfo;
 Function : returns list of LinkInfo objects
 Returns  : array (LinkInfo objects)
 Args     : none
 Notes    : only applicable for einfo.
</pre> <h3>print_FieldInfo</h3>
<pre> Title    : print_FieldInfo
 Usage    : $info-&gt;print_FieldInfo();
            $info-&gt;print_FieldInfo(-fh =&gt; $fh, -cb =&gt; $coderef);
 Function : prints link data for each FieldInfo object. The default is generated
            via FieldInfo::to_string
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.  This is
                   passed in a FieldInfo object
           -wrap : number of columns to wrap default text output to (def = 80)
 Notes    : only applicable for einfo.  If -file or -fh are not defined,
            prints to STDOUT
</pre> <h3>print_LinkInfo</h3>
<pre> Title    : print_LinkInfo
 Usage    : $info-&gt;print_LinkInfo();
            $info-&gt;print_LinkInfo(-fh =&gt; $fh, -cb =&gt; $coderef);
 Function : prints link data for each LinkInfo object. The default is generated
            via LinkInfo::to_string
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.  This is passed
                   in a LinkInfo object
           -wrap : number of columns to wrap default text output to (def = 80)
 Notes    : only applicable for einfo.  If -file or -fh are not defined,
            prints to STDOUT
</pre> <h2>Bio::Tools::EUtilities::Link-related methods</h2> <h3>next_LinkSet</h3>
<pre> Title    : next_LinkSet
 Usage    : while (my $ls = $eutil-&gt;next_LinkSet {...}
 Function : iterate through LinkSet objects
 Returns  : LinkSet object
 Args     : none
 Notes    : only applicable for elink.  Uses callback() for filtering if defined
            for 'linksets'
</pre> <h3>get_LinkSets</h3>
<pre> Title    : get_LinkSets
 Usage    : my @links = $info-&gt;get_LinkSets;
 Function : returns list of LinkSets objects
 Returns  : array (LinkSet objects)
 Args     : none
 Notes    : only applicable for elink.
</pre> <h3>print_LinkSets</h3>
<pre> Title    : print_LinkSets
 Usage    : $info-&gt;print_LinkSets();
            $info-&gt;print_LinkSets(-fh =&gt; $fh, -cb =&gt; $coderef);
 Function : prints link data for each LinkSet object. The default is generated
            via LinkSet::to_string
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.  This is passed
                   in a LinkSet object
           -wrap : number of columns to wrap default text output to (def = 80)
 Notes    : only applicable for einfo.  If -file or -fh are not defined,
            prints to STDOUT
</pre> <h3>get_linked_databases</h3>
<pre> Title    : get_linked_databases
 Usage    : my @dbs = $eutil-&gt;get_linked_databases
 Function : returns list of databases linked to in linksets
 Returns  : array of databases
 Args     : none
 Notes    : only applicable for elink.  Now defers to get_databases.
</pre> <h2>Iterator- and callback-related methods</h2> <h3>rewind</h3>
<pre> Title    : rewind
 Usage    : $esum-&gt;rewind()
            $esum-&gt;rewind('recursive')
 Function : retrieve a list of DocSum instances
 Returns  : array of Bio::Tools::EUtilities::Summary::DocSum
 Args     : [optional] Scalar; string ('all') to reset all iterators, or string
            describing the specific main object iterator to reset. The following
            are recognized (case-insensitive):
            'all' - rewind all objects and also recursively resets nested object
                    iterators (such as LinkSets and DocSums).
            'globalqueries' - GlobalQuery objects
            'fieldinfo' or 'fieldinfos' - FieldInfo objects
            'linkinfo' or 'linkinfos' - LinkInfo objects in this layer
            'linksets' - LinkSet objects
            'docsums' - DocSum objects
            'histories' - HistoryI objects (Cookies, LinkSets)
</pre> <h3>generate_iterator</h3>
<pre> Title    : generate_iterator
 Usage    : my $coderef = $esum-&gt;generate_iterator('linkinfo')
 Function : generates an iterator (code reference) which iterates through
            the relevant object indicated by the args
 Returns  : code reference
 Args     : [REQUIRED] Scalar; string describing the specific object to iterate.
            The following are currently recognized (case-insensitive):
            'globalqueries'
            'fieldinfo' or 'fieldinfos' (the latter sounds clumsy, but I alias it JIC)
            'linkinfo' or 'linkinfos' (the latter sounds clumsy, but I alias it JIC)
            'linksets'
            'docsums'
            'histories'
 Note     : This function generates a simple coderef that one can use
            independently of the various next_* functions (in fact, the next_*
            functions use lazily created iterators generated via this method,
            while rewind() merely deletes them so they can be regenerated on the
            next call).
            A callback specified using callback() will be used to filter objects
            for any generated iterator. This behaviour is implemented for both
            normal and lazy iterator types and is the default. If you don't want
            this, make sure to reset any previously set callbacks via
            reset_callback() (which just deletes the code ref).  Note that setting
            callback() also changes the behavior of the next_* functions as the
            iterators are generated here (as described above); this is a feature
            and not a bug.
            'Lazy' iterators are considered an experimental feature and may be
            modified in the future. A 'lazy' iterator, which loops through and
            returns objects as they are created (instead of creating all data
            instances up front, then iterating through) is returned if the
            parser is set to 'lazy' mode. This mode is only present for elink
            and esummary output as they are the two formats parsed which can
            generate potentially thousands of individual objects (note efetch
            isn't parsed, so isn't counted). Use of rewind() with these
            iterators is not supported for the time being as we can't guarantee
            you can rewind(), as this depends on whether the data source is
            seek()able and thus 'rewindable'. We will add rewind() support at a
            later time which will work for 'seekable' data or possibly cached
            objects via Storable or BDB.
</pre> <h3>callback</h3>
<pre> Title    : callback
 Usage    : $parser-&gt;callback(sub {$_[0]-&gt;get_database eq 'protein'});
 Function : Get/set callback code ref used to filter returned data objects
 Returns  : code ref if previously set
 Args     : single argument:
            code ref - evaluates a passed object and returns true or false value
                       (used in iterators)
            'reset' - string, resets the iterator.
            returns upon any other args
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org               - General discussion
  https://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i> rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-eutilities/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Fields &lt;cjfields@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2006-2013 by Chris Fields.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
