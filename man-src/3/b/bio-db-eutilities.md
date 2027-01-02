---
title: "Bio::DB::EUtilities(3)"
name: "bio-db-eutilities"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-eutilities/"
description: "Bio::DB::EUtilities – Webagent which interacts with and retrieves data from NCBI's eUtils."
---

<p>Bio::DB::EUtilities – Webagent which interacts with and retrieves data from NCBI's eUtils.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  my $eutil = Bio::DB::EUtilities-&gt;new(
    -eutil      =&gt; 'esearch',
    -term       =&gt; 'BRCA1',
    -db         =&gt; 'pubmed',
    -retmax     =&gt; 10000,
    -email      =&gt; 'foo@bar.org'); # please use your real email
  # eutil =&gt; any of esearch, esummary, elink
  @ids = $eutil-&gt;get_ids(); # returns array or array ref of IDs
  # eutil =&gt; any of egquery, espell
  $term = $eutil-&gt;get_term(); # returns array or array ref of IDs
  # eutil =&gt; any of elink, einfo
  $db = $eutil-&gt;get_database(); # returns database
  # Query-related methods (esearch, egquery, espell data)
  # eutil data centered on use of search terms
  my $ct = $eutil-&gt;get_count; # uses optional database for egquery count
  my $translation = $eutil-&gt;get_count;
  my $corrected = $eutil-&gt;get_corrected_query; # espell
  while (my $gquery = $eutil-&gt;next_GlobalQuery) {
     # iterates through egquery data
  }
  # Info-related methods (einfo data)
  # database-related information
  my $desc = $eutil-&gt;get_description;
  my $update = $eutil-&gt;get_last_update;
  my $nm = $eutil-&gt;get_menu_name;
  my $ct = $eutil-&gt;get_record_count;
  while (my $field = $eutil-&gt;next_FieldInfo) {
      # ...
  }
  while (my $field = $eutil-&gt;next_LinkInfo) {
      # ...
  }
  # History methods (epost data, some data returned from elink)
  # data which enables one to retrieve and query against user-stored
  # information on the NCBI server
  while (my $cookie = $eutil-&gt;next_History) {
      # ...
  }
  my @hists = $eutil-&gt;get_Histories;
  # Bio::Tools::EUtilities::Summary (esummary data)
  # information on a specific database record
  # retrieve nested docsum data
  while (my $docsum = $eutil-&gt;next_DocSum) {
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
  while (my $docsum = $eutil-&gt;next_DocSum) {
     my @items = $docsum-&gt;get_all_DocSum_Items;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a general webagent which posts and retrieves data to NCBI's eUtils service using their CGI interface. A separate project, currently present in BioPerl-Run, utilizes the SOAP-based interface for eUtils.</p>
<p>A full explanation of the eUtils interfaces are not possible within this short module; please see the BioPerl wiki HOWTO for more details.</p> <h2>METHODS</h2> <h3></h3> <h2>TODO</h2>
<ul> <li>Finish documentation <p>HOWTOs (both standard and Cookbook).</p> </li> <li>Cookbook tests <p>Set up dev-only tests for Cookbook examples to make sure they are consistently updated.</p> </li> <li>API <p>Mark Jensen has written up the SOAP-based eUtil modules, maybe we should coalesce around a consistent API between the two (they are close).</p> </li> <li>Carryover of parameters <p>Maybe add a default but configurable list of parameters that can be carried over between calls.</p> </li> <li>Make setting certain parameters consistent <p>Setting history is a bit inconsistent, so maybe use a common alias for this?</p> </li> <li>Moosify? <p>Not necessary, but it might make things easier and more maintainable in the long run.</p> </li>
</ul>  <h2>GenericWebDBI methods</h2> <h3>parameter_base</h3>
<pre> Title   : parameter_base
 Usage   : $dbi-&gt;parameter_base($pobj);
 Function: Get/Set Bio::ParameterBaseI.
 Returns : Bio::ParameterBaseI object
 Args    : Bio::ParameterBaseI object
</pre> <h3>ua</h3>
<pre> Title   : ua
 Usage   : $dbi-&gt;ua;
 Function: Get/Set LWP::UserAgent.
 Returns : LWP::UserAgent
 Args    : LWP::UserAgent
</pre> <h3>get_Response</h3>
<pre> Title   : get_Response
 Usage   : $agent-&gt;get_Response;
 Function: Get the HTTP::Response object by passing it an HTTP::Request (generated from
           Bio::ParameterBaseI implementation).
 Returns : HTTP::Response object or data if callback is used
 Args    : (optional)
           -cache_response - flag to cache HTTP::Response object;
                             Default is 1 (TRUE, caching ON)
           These are passed on to LWP::UserAgent::request() if stipulated
           -cb     - use a LWP::UserAgent-compliant callback
           -file   - dumps the response to a file (handy for large responses)
                     Note: can't use file and callback at the same time
           -read_size_hint - bytes of content to read in at a time to pass to callback
 Note    : Caching and parameter checking are set
</pre> <h3>delay</h3>
<pre> Title   : delay
 Usage   : $secs = $self-&gt;delay([$secs])
 Function: get/set number of seconds to delay between fetches
 Returns : number of seconds to delay
 Args    : new value
</pre>
<p>NOTE: the default is to use the value specified by <b>delay_policy()</b>. This can be overridden by calling this method.</p> <h2>LWP::UserAgent related methods</h2> <h3>proxy</h3>
<pre> Title   : proxy
 Usage   : $httpproxy = $db-&gt;proxy('http')  or
           $db-&gt;proxy(['http','ftp'], 'http://myproxy' )
 Function: Get/Set a proxy for use of proxy
 Returns : a string indicating the proxy
 Args    : $protocol : an array ref of the protocol(s) to set/get
           $proxyurl : url of the proxy to use for the specified protocol
           $username : username (if proxy requires authentication)
           $password : password (if proxy requires authentication)
</pre> <h3>authentication</h3>
<pre> Title   : authentication
 Usage   : $db-&gt;authentication($user,$pass)
 Function: Get/Set authentication credentials
 Returns : Array of user/pass
 Args    : Array or user/pass
</pre> <h3>delay_policy</h3>
<pre>  Title   : delay_policy
  Usage   : $secs = $self-&gt;delay_policy
  Function: return number of seconds to delay between calls to remote db
  Returns : number of seconds to delay
  Args    : none
  NOTE: NCBI requests a delay of 3 requests per second. This method implements
  that policy. This will likely change to check time of day or number of
  requests for lengthening delays.
</pre> <h3>get_Parser</h3>
<pre> Title   : get_Parser
 Usage   : $agent-&gt;get_Parser;
 Function: Retrieve the parser used for last agent request
 Returns : The Bio::Tools::EUtilities parser used to parse the HTTP::Response
           content
 Args    : None
 Note    : Abstract method; defined by implementation
</pre> <h2>Bio::Tools::EUtilities::EUtilParameters-delegating methods</h2>
<p>This is only a subset of parameters available from Bio::Tools::EUtilities::EUtilParameters (the ones deemed absolutely necessary). All others are available by calling 'parameter_base-&gt;method' when needed.</p> <h3>set_parameters</h3>
<pre> Title   : set_parameters
 Usage   : $pobj-&gt;set_parameters(@params);
 Function: sets the NCBI parameters listed in the hash or array
 Returns : None
 Args    : [optional] hash or array of parameter/values.
 Note    : This sets any parameter (i.e. doesn't screen them).  In addition to
           regular eutil-specific parameters, you can set the following:
           -eutil    - the eUtil to be used (default 'efetch')
           -history  - pass a HistoryI-implementing object, which
                       sets the WebEnv, query_key, and possibly db and linkname
                       (the latter two only for LinkSets)
           -correspondence - Boolean flag, set to TRUE or FALSE; indicates how
                       IDs are to be added together for elink request where
                       ID correspondence might be needed
                       (default 0)
</pre> <h3>reset_parameters</h3>
<pre> Title   : reset_parameters
 Usage   : resets values
 Function: resets parameters to either undef or value in passed hash
 Returns : none
 Args    : [optional] hash of parameter-value pairs
 Note    : this also resets eutil(), correspondence(), and the history and request
           cache
</pre> <h3>available_parameters</h3>
<pre> Title   : available_parameters
 Usage   : @params = $pobj-&gt;available_parameters()
 Function: Returns a list of the available parameters
 Returns : Array of available parameters (no values)
 Args    : [optional] A string; either eutil name (for returning eutil-specific
           parameters) or 'history' (for those parameters allowed when retrieving
           data stored on the remote server using a 'History' object).
</pre> <h3>get_parameters</h3>
<pre> Title   : get_parameters
 Usage   : @params = $pobj-&gt;get_parameters;
           %params = $pobj-&gt;get_parameters;
 Function: Returns list of key/value pairs, parameter =&gt; value
 Returns : Flattened list of key-value pairs. All key-value pairs returned,
           though subsets can be returned based on the '-type' parameter.
           Data passed as an array ref are returned based on whether the
           '-join_id' flag is set (default is the same array ref).
 Args    : -type : the eutil name or 'history', for returning a subset of
                parameters (Default: returns all)
           -join_ids : Boolean; join IDs based on correspondence (Default: no join)
</pre> <h3>get_parameter_values</h3>
<pre> Title   : get_parameter_values
 Usage   : @vals = $factory-&gt;get_parameter_value('id'); # always get array
 Function: Returns the specific parameter values.
 Returns : For consistency returns a list of values for this parameter.  If only
           one is expected, use:
           ($val) = $factory-&gt;get_parameter_value('id');
 Args    : parameter expected
</pre>  <h2>Bio::Tools::EUtilities::EUtilDataI methods</h2> <h3>eutil</h3>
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
           -cb   : coderef to use in place of default print method.  This is passed
                   in a LinkSet object
           -wrap : number of columns to wrap default text output to (def = 80)
 Notes    : only applicable for einfo.  If -file or -fh are not defined,
            prints to STDOUT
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
 Function : returns single database name (eutil-compatible).  This is the queried
            database.  For most eutils this is straightforward.  For elinks
            (which have 'db' and 'dbfrom') this is dbto, for egquery, it is the first
            db in the list (you probably want get_databases instead)
 Returns  : string
 Args     : none
 Notes    : egquery    : first db in the query (you probably want get_databases)
            einfo      : the queried database
            espell     : the queried database
            elink      : from parameter_base-&gt;dbfrom or undef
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
            einfo      : the queried database
            espell     : the queried database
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
 Returns  : list of Bio::Tools::EUtilities::HistoryI (Cookie or LinkSet)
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
            $docsum-&gt;print_GlobalQueries(-fh =&gt; $fh, -cb =&gt; $coderef);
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
 Function : prints item data for all docsums.  The default printing method is
            each item per DocSum is printed with relevant values if present
            in a simple table using Text::Wrap.
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.  This is passed
                   in a DocSum object;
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
 Function : prints field data for each FieldInfo object. The default method
            prints data from each FieldInfo in a simple table using Text::Wrap.
 Returns  : none
 Args     : [optional]
           -file : file to print to
           -fh   : filehandle to print to (cannot be used concurrently with file)
           -cb   : coderef to use in place of default print method.
           -wrap : number of columns to wrap default text output to (def = 80)
 Note     : if -file or -fh are not defined, prints to STDOUT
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
                   in a LinkInfo object;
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
 Notes    : only applicable for elink.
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
            'globalqueries'
            'fieldinfo' or 'fieldinfos'
            'linkinfo' or 'linkinfos'
            'linksets'
            'docsums'
</pre> <h3>generate_iterator</h3>
<pre> Title    : generate_iterator
 Usage    : my $coderef = $esum-&gt;generate_iterator('linkinfo')
 Function : generates an iterator (code reference) which iterates through
            the relevant object indicated by the args
 Returns  : code reference
 Args     : [REQUIRED] Scalar; string describing the specific object to iterate.
            The following are currently recognized (case-insensitive):
            'globalqueries'
            'fieldinfo' or 'fieldinfos'
            'linkinfo' or 'linkinfos'
            'linksets'
            'docsums'
            A second argument can also be passed to generate a 'lazy' iterator,
            which loops through and returns objects as they are created (instead
            of creating all data instances up front, then iterating through,
            which is the default). Use of these iterators precludes use of
            rewind() for the time being as we can't guarantee you can rewind(),
            as this depends on whether the data source is seek()able and thus
            'rewindable'. We will add rewind() support at a later time which
            will work for 'seekable' data.
            A callback specified using callback() will be used to filter objects
            for any generated iterator. This behaviour is implemented for both
            normal and lazy iterator types and is the default. If you don't want
            this, make sure to reset any previously set callbacks via
            reset_callback() (which just deletes the code ref).
 TODO     : generate seekable iterators ala HOP for seekable fh data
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
