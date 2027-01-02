---
title: "SWISH::API(3)"
name: "swish-api"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swish-api/"
description: "SWISH::API – Perl interface to the Swish-e C Library"
---

<p>SWISH::API – Perl interface to the Swish-e C Library</p> <h2>SYNOPSIS</h2>
<pre><code>    use SWISH::API;
    my $swish = SWISH::API-&gt;new( 'index.swish-e' );
    $swish-&gt;abort_last_error
        if $swish-&gt;Error;
    # A short-cut way to search
    my $results = $swish-&gt;query( "foo OR bar" );
    # Or more typically
    my $search = $swish-&gt;new_search_object;
    # then in a loop
    my $results = $search-&gt;execute( $query );
    # always check for errors (but aborting is not always necessary)
    $swish-&gt;abort_last_error
        if $swish-&gt;Error;
    # Display a list of results
    my $hits = $results-&gt;hits;
    if ( !$hits ) {
        print "No Results\n";
        return;  /* for example *.
    }
    print "Found ", $results-&gt;hits, " hits\n";
    # Seek to a given page - should check for errors
    $results-&gt;seek_result( ($page-1) * $page_size );
    while ( my $result = $results-&gt;next_result ) {
        printf("Path: %s\n  Rank: %lu\n  Size: %lu\n  Title: %s\n  Index: %s\n  Modified: %s\n  Record #: %lu\n  File   #: %lu\n\n",
            $result-&gt;property( "swishdocpath" ),
            $result-&gt;property( "swishrank" ),
            $result-&gt;property( "swishdocsize" ),
            $result-&gt;property( "swishtitle" ),
            $result-&gt;property( "swishdbfile" ),
            $result-&gt;result_property_str( "swishlastmodified" ),
            $result-&gt;property( "swishreccount" ),
            $result-&gt;property( "swishfilenum" )
        );
    }
    # display properties and metanames
    for my $index_name ( $swish-&gt;index_names ) {
        my @metas = $swish-&gt;meta_list( $index_name );
        my @props = $swish-&gt;property_list( $index_name );
        for my $m ( @metas ) {
            my $name = $m-&gt;name;
            my $id = $m-&gt;id;
            my $type = $m-&gt;type;
        }
        # (repeat above for @props)
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface to the Swish-e search engine. This module allows embedding the swish-e search code into your application avoiding the need to fork to run the swish-e binary and to keep an index file open when running multiple queries. This results in increased search performance.</p> <h2>DEPENDENCIES</h2>
<p>You must have installed Swish-e version 2.4 before building this module. Download from:</p>

<pre>    http://swish-e.org
</pre> <h2>OVERVIEW</h2>
<p>This module includes a number of classes.</p>
<p>Searching consists of connecting to a swish-e index (or indexes), and then running queries against the open index. Connecting to the index creates a swish object blessed into the SWISH::API class.</p>
<p>A SWISH::API::Search object is created from the SWISH::API object. The SWISH::API::Search object can have associated parameters (e.g. result sort order).</p>
<p>The SWISH::API::Search object is used to query the associated index file or files. A query on a search object returns a results object of the class SWISH::API::Results. Then individual results of the SWISH::API::Result class can be fetched by calling a method of the results object.</p>
<p>Finally, a result's properties can be accessed by calling methods on the result object.</p> <h2>METHODS</h2> <h3>SWISH::API - Swish Handle Object</h3>
<p>To begin using Swish you must first create a Swish Handle object. This object makes the connection to one or more index files and is used to create objects used for searching the associated index files.</p>
<dl> 
<dt>$swish = SWISH::API-&gt;new( $index_files );</dt> 
<dd>This method returns a swish handle object blessed into the SWISH::API class. $index_files is a space separated list of index files to open. This always returns an object, even on errors. Caller must check for errors (see below).</dd> 
<dt>@indexes = $swish-&gt;index_names;</dt> 
<dd>Returns a list of index names associated with the swish handle. These were the indexes specified as a parameter on the SWISH::API-&gt;new call. This can be used in calls below that require specifying the index file name.</dd> 
<dt>@header_names = $swish-&gt;header_names;</dt> 
<dd>Returns a list of possible header names. These can be used to lookup header values. See &quot;Swishheader_value&quot; method below.</dd> 
<dt>@values = $swish-&gt;header_value( $index_file, $header_name );</dt> 
<dd>A swish-e index has data associated with it stored in the index header. This method provides access to that data. <p>Returns the header value for the header and index file specified. Most headers are a single item, but some headers (e.g. &quot;Stopwords&quot;) return a list.</p> <p>The list of possible header names can be obtained from the Swishheader_names method.</p> </dd> 
<dt>$swish-&gt;rank_scheme( 0|1 );</dt> 
<dd>Like the -R option with the swish-e command line tool. The default ranking scheme is 0. Set it to 1 to experiment with other ranking features. See the SWISH-CONFIG documentation for more on ranking schemes.</dd> 
<dt>$swish-&gt;return_raw_rank( 0|1 );</dt> 
<dd>Like the -a option with the swish-e command line tool. The default, 0, return ranks normalized to the range 0-1000. When enabled by setting to 1, ranks are returned 'raw' (as computed by Swish-e internally during the search) and are only guaranteed to be non-negative.</dd>
</dl>
<p><i>Error Handling</i></p>
<p>All errors are stored in and accessed via the SWISH::API object (the Swish Handle). That is, even an error that occurs when calling a method on a result (SWISH::API::Result) object will store the error in the parent SWISH:API object.</p>
<p>Check for errors after every method call. Some errors are critical errors and will require destruction of the SWISH::API object. Critical errors will typically only happen when attaching to the database and are errors such as an invalid index file name, permissions errors, or passing invalid objects to calls.</p>
<p>Typically, if you receive an error when attaching to an index file or files you should assume that the error is critical and let the swish object fall out of scope (and destroyed). Otherwise, if an error is detected you should check if it is a critical error. If the error is not critical you may continue using the objects that have been created (for example, an invalid meta name will generate a non-critical error, so you may continue searching using the same search object).</p>
<p>Error state is cleared upon a new query.</p>
<p>Again, all error methods need to be called on the parent swish object</p>
<dl> 
<dt>$swish-&gt;error</dt> 
<dd>Returns true if an error occurred on the last operation. On errors the value returned is the internal Swish-e error number (which is less than zero).</dd> 
<dt>$swish-&gt;critical_error</dt> 
<dd>Returns true if the last error was a critical error</dd> 
<dt>$swish-&gt;abort_last_error</dt> 
<dd>Aborts the running program and prints an error message to STDERR.</dd> 
<dt>$str = $swish-&gt;error_string</dt> 
<dd>Returns the string description of the current error (based on the value returned by $swish-&gt;error). This is a generic error string.</dd> 
<dt>$msg = $swish-&gt;last_error_msg</dt> 
<dd>Returns a string with specific information about the last error, if any. For example, if a query of:  <pre>    badmeta=foo
    </pre> <p>and &quot;badmeta&quot; is an invalid metaname $swish-&gt;error_string might return &quot;Unknown metaname&quot;, but $swish-&gt;last_error_msg might return &quot;badmeta&quot;.</p> </dd>
</dl>
<p><i>Generating Search and Result Objects</i></p>
<dl> 
<dt>$search = $swish-&gt;new_search_object( $query );</dt> 
<dd>This creates a new search object blessed into the SWISH::API::Search class. The optional $query parameter is a query string to store in the search object. <p>See the section on &quot;SWISH::API::Search&quot; for methods available on the returned object.</p> <p>The advantage of this method is that a search object can be used for multiple queries:</p>  <pre>    $search = $swish-&gt;New_Search_Objet;
    while ( $query = next_query() ) {
        $results = $search-&gt;execute( $query );
        ...
    }
    </pre> </dd> 
<dt>$results = $swish-&gt;query( $query );</dt> 
<dd>This is a short-cut which avoids the step of creating a separate search object. It returns a results object blessed into the SWISH::API::Results class described below. <p>This method basically is the equivalent of</p>  <pre>    $results = $swish-&gt;new_search_object-&gt;execute( $query );
    </pre> </dd>
</dl> <h3>SWISH::API::Search - Search Objects</h3>
<p>A search object holds the parameters used to generate a list of results. These methods are used to adjust these parameters and to create the list of results for the current set of search parameters.</p>
<dl> 
<dt>$search-&gt;set_query( $query );</dt> 
<dd>This will set (or replace) the query string associated with a search object. This method is typically not used as the query can be set when executing the actual query or when creating a search object.</dd> 
<dt>$search-&gt;set_structure( $structure_bits );</dt> 
<dd>This method may change in the future. <p>A &quot;structure&quot; is a bit-mapped flag used to limit search results to specific parts of an HTML document, such as the title or in H tags. The possible bits are:</p>  <pre>    IN_FILE         = 1      This is the default
    IN_TITLE        = 2      In &lt;title&gt; tag
    IN_HEAD         = 4      In &lt;head&gt; tag
    IN_BODY         = 8      In &lt;body&gt;
    IN_COMMENTS     = 16     In html comments
    IN_HEADER       = 32     In &lt;h*&gt;
    IN_EMPHASIZED   = 64     In &lt;em&gt;, &lt;b&gt;, &lt;strong&gt;, &lt;i&gt;
    IN_META         = 128    In a meta tag (e.g. not swishdefault)
    </pre> <p>So if you wish to limit your searches to words in heading tags (e.g. &lt;H1&gt;) or in the &lt;title&gt; tag use:</p>  <pre>    $search-&gt;set_structure( IN_HEAD | IN_TITLE );
    </pre> </dd> 
<dt>$search-&gt;phrase_delimiter( $char );</dt> 
<dd>Sets the character used as the phrase delimiter in searches. The default is double-quotes (&quot;).</dd> 
<dt>$search-&gt;set_search_limit( $property, $low, $high );</dt> 
<dd>Sets a range from $low to $high inclusive that the given $property must be in to be selected as a result. Call multiple times to set more than one limit on different properties. Limits are ANDed, that is, a result must be within the range of all limits specified to be included in a list of results. <p>For example to limit searches to documents modified in the last 48 hours:</p>  <pre>    my $start = time - 48 * 60 * 60;
    $search-&gt;set_search_limit( 'swishlastmodified', $start, time() );
    </pre> <p>An error will be set if the property has already been specified or if $high &lt; $low.</p> <p>Other errors may not be reported until running the query, such as the property name is invalid or if $low or $high are not numeric and the property specified is a numeric property.</p> <p>Once a query is run you cannot change the limit settings for the search object without calling the reset_search_limit method first.</p> </dd> 
<dt>$search-&gt;reset_search_limit;</dt> 
<dd>Clears the limit parameters for the given object. This must be called if the limit parameters need to be changed.</dd> 
<dt>$search-&gt;set_sort( $sort_string );</dt> 
<dd>Sets the sort order of search results. The string is a space separated list of valid document properties. Each property may contain a qualifier that sets the direction of the sort. <p>For example, to sort the results by path name in ascending order and by rank in descending order:</p>  <pre>    $search-&gt;set_sort( 'swishdocpath asc swishrank desc' );
    </pre> <p>The &quot;asc&quot; and &quot;desc&quot; qualifiers are optional, and if omitted ascending is assumed.</p> <p>Currently, errors (e.g invalid property name) are not detected on this call, but rather when executing a query. This may change in the future.</p> </dd>
</dl> <h3>SWISH::API::Results - Generating and accessing results</h3>
<p>Searching generates a results object blessed into the SWISH::API::Results class.</p>
<dl> 
<dt>$results = $search-&gt;execute( $query );</dt> 
<dd>Executes a query based on the parameters in the search object. $query is an optional query string to use for the search ($query replaces the set query string in the search object). <p>A typical use would be to create a search object once and then call this method for each query using the same search object changing only the passed in $query.</p> <p>The caller should check for errors after making this all.</p> </dd>
</dl> <h3>Results Methods</h3>
<p>A query creates a results object that contains information about the query (e.g. number of hits) and access to the individual results.</p>
<dl> 
<dt>$hits = $results-&gt;hits;</dt> 
<dd>Returns the number of results for the query. If zero and no errors were reported after calling $search-&gt;execute then the query returned zero results.</dd> 
<dt>@parsed_words = $results-&gt;parsed_words( $index_name );</dt> 
<dd>Returns an array of tokenized words and operators with stopwords removed. This is the array of tokens used by swish for the query. <p>$index_name must match one of the index files specified on the creation of the swish object (via the SWISH::API-&gt;new call).</p> <p>The parsed words are useful for highlighting search terms in associated documents.</p> </dd> 
<dt>@removed_stopwords = $results-&gt;removed_stopwords( $index_name) ;</dt> 
<dd>Returns an array of stopwords removed from a query, if any, for the index specified. <p>$index_name must match one of the index files specified on the creation of the swish object (via the SWISH::API-&gt;new call).</p> </dd> 
<dt>$results-&gt;seek_result( $position );</dt> 
<dd>Seeks to the position specified in the result list. Zero is the first position and $results-&gt;hits-1 is the last position. Seeking past the end of results sets a non-critical error condition. <p>Useful for seeking to a specific &quot;page&quot; of results.</p> </dd> 
<dt>$result = $results-&gt;next_result;</dt> 
<dd>Fetches the next result from the list of results. Returns undef if no more results are available. $result is an object blessed into the SWISH::API::Result class.</dd>
</dl> <h3>SWISH::API::Result - Result Methods</h3>
<p>The follow methods provide access to data related to an individual result.</p>
<dl> 
<dt>$prop = $result-&gt;property( $prop_name );</dt> 
<dd>Fetches the property specified for the current result. An invalid property name will cause an exception (which can be caught by wrapping the call in an eval block). <p>Can return undefined.</p> <p>Date properties are returned as a timestamp. Use something like Date::Format to format the strings (or just call scalar localtime( $prop ) ).</p> </dd> 
<dt>$prop = $result-&gt;result_property_str( $prop_name );</dt> 
<dd>Fetches and formats the property. Unlike above, invalid property names return the string &quot;(null)&quot; -- this will likely change to match the above (i.e. throw an exception). <p>Undefined values are returned at the null string (&quot;&quot;).</p> </dd> 
<dt>$value = $result-&gt;result_index_value( $header_name );</dt> 
<dd>Returns the header value specified. This is similar to $swish-&gt;<b>header_value()</b>, but the index file is not specified (it is determined by the result).</dd>
</dl> <h3>Utility Methods</h3>
<dl> 
<dt>@metas = $swish-&gt;meta_list( $index_name );</dt> 
<dd>Swish-e has &quot;MetaNames&quot; which allow searching by fields in the index. This method returns information about the Metanames. <p>Pass in the name of an open index file name and returns a list of SWISH::API::MetaName objects. Three methods are currently defined on these objects:</p>  <pre>    $meta-&gt;name;
    $meta-&gt;id;
    $meta-&gt;type;
    </pre> <p>Name returns the name of the meta as defined in the MetaNames config option when the index was created.</p> <p>The id is the internal ID number used to represent the meta name.</p> <p>type is the type of metaname. Currently only one type exists and its value is zero.</p> </dd> 
<dt>@props = $swish-&gt;property_list( $index_name );</dt> 
<dd>Swish-e can store content or &quot;properties&quot; in the index and return this data when running a query. A document's path, URL, title, size, date or summary are examples of properites. Each property is accessed via its PropertyName. This method returns information about the PropertNames stored in the index. <p>Pass in the name of an open index file name and returns a list of SWISH::API::MetaName objects. Three methods are currently defined on these objects:</p>  <pre>    $prop-&gt;name;
    $prop-&gt;id;
    $prop-&gt;type;
    </pre> <p>name returns the name of the meta as defined in the MetaNames config option when the index was created.</p> <p>The id is the internal ID number used to represent the meta name.</p> <p>type is the type of metaname. Currently only one type exists and its value is zero.</p> </dd> 
<dt>@propes = $result-&gt;property_list;</dt> 
 
<dt>@meta = $result-&gt;meta_list;</dt> 
<dd>These also return a list of Property or Metaname description objects, but are accessed via a result record. Since the result comes from a specific index file there's no need to specify the index file name.</dd> 
<dt>$stemmed_word = $swish-&gt;stem_word( $word );</dt> 
<dd>*Deprecated* <p>Returns the stemmed version of the passed in word.</p> <p>Deprecated because only stems using the original Porter Stemmer and uses a shared memory location in the SW_HANDLE object to store the stemmed word. See below for other stemming options.</p> </dd> 
<dt>$fuzzy_word = $swish-&gt;Fuzzify( $indexname, $word );</dt> 
<dd>Like <b>stem_word()</b> used to work, only it uses whatever stemmer is named in $indexname. Returns the same kind of fuzzy_word object as the <b>fuzzy_word()</b> method.</dd> 
<dt>$mode_string = $result-&gt;fuzzy_mode;</dt> 
<dd>Returns the string (e.g. &quot;Stemming_en&quot;, &quot;Soundex&quot;, &quot;None&quot; ) indicating the stemming method used while indexing the given document.</dd> 
<dt>$fuzzy_word = $result-&gt;fuzzy_word( $word );</dt> 
<dd>Converts $word using the same fuzzy mode used to index the $result. Returns a SWISH::API::fuzzy_word object. Methods on the object are used to access the converted words and other data as shown below.</dd> 
<dt>$count = $fuzzy_word-&gt;word_count;</dt> 
<dd>Returns the number of output words. Normally this is the value one, but may be more depending on the stemmer used. DoubleMetaphone can return two strings for a single input string.</dd> 
<dt>$status = $fuzzy_word-&gt;word_error;</dt> 
<dd>Returns any error code that the stemmer might set. Normally, this return value is zero, indicating that the stemming/fuzzy operation succedded. The values returned are defined in the swish-e source file /src/stemmer.h.</dd> 
<dt>@words = $fuzzy_word-&gt;word_list;</dt> 
<dd>Returns the converted words from the stemming/fuzzy operation. Normally, the array will contain a single element, although may contain more (i.e. if DoubleMetaphone is used and the input word returns two strings). <p>In the event that a word does not stem (e.g. trying to stem a number), this method will return the original input word specified when $result-&gt;fuzzy_word( $word ) was called.</p> </dd> 
<dt>@parsed_words = $swish-&gt;swish_words( $string, $index_file );</dt> 
<dd>* Not implemented * <p>Splits up the input string into tokens of swish words and operators.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Perl's garbage collection makes it easy to write code for searching with Swish-e, but care must be taken not to keep objects around too long which can use up memory.</p>
<p>Here's an example of a potential problem. Say you have a very large number of documents indexed and you want to find the first hit for a number of popular keywords (error checking omitted in this bad example):</p>

<pre>    sub first_hit {
      my $query = shift;
      my $handle = SWISH::API-&gt;new( 'index.swish-e');
      my $results = $handle-&gt;query( $query );
      my $first_hit = $results-&gt;next_result;
      return $first_hit;
    }
    my @first_hit_list;
    for ( @keywords )
        push @first_hit_list, $first_hit($_);
    }
</pre>
<p>The <b>first_hit()</b> subroutine is returning a SWISH::Result object. That makes it easy to access properties:</p>

<pre>   # print file names
   for my $result ( @first_hit_list ) {
      print $result-&gt;property('swishdocpath'),&quot;\n&quot;;
   }
</pre>
<p>But as long as a SWISH::API::Result object is around, so is the entire list of results generated by the $handle-&gt;<b>query()</b> call, and the index file is still open (because a SWISH::API::Result depends on a SWISH::API::Results object, which depends on a SWISH::API object).</p>
<p>In this case it would be better to return from <b>first_hit()</b> just the properties you need:</p>

<pre>      ...
      my $first_hit = $results-&gt;next_result;
      return $first_hit-&gt;property('swishdocpath');
   }
</pre>
<p>Then when <b>first_hit()</b> sub ends the result list will be freed, and the index file closed, thanks to Perl's reference count tracking.</p>
<p>Note: the other problem with the above code is that the same index file is opened for each call to the function. Don't do that, instead open the index file once.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Bill Moseley moseley@hank.org. 2002/2003/2004</p> <h2>SUPPORT</h2>
<p>Please contact the Swish-e discussion email list for support with this module or with Swish-e. Please do not contact the developers directly.</p>
