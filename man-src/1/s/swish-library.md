---
title: "SWISH-LIBRARY(1)"
name: "swish-library"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swish-library/"
description: "SWISH-LIBRARY – Interface to the Swish-e C library"
---

<p>SWISH-LIBRARY – Interface to the Swish-e C library</p> <h2>OVERVIEW</h2>
<p>The C library in an interface to the Swish-e search code. It provides a way to embed Swish-e into your applications. This API is based on Swish-e version 2.3.</p>
<p><b>Note:</b> This is a NEW API as of Swish-e version 2.3. The C language interface has changed as has the perl interface to Swish-e. The new Perl interface is the SWISH::API module and is included with the Swish-e distribution. The old SWISHE perl module has been rewritten to work with the new API. The SWISHE perl module is no longer included with the Swish-e distribution, but can be downloaded from the Swish-e web site.</p>
<p>The advantage of the library is that the index files or files can be opened one time and many queries made on the open index. This saves the startup time required to fork and run the swish-e binary, and the expensive time of opening up the index file. Some benchmarks have shown a three fold increase in speed.</p>
<p>The downside is that your program now has more code and data in it (the index tables can use quite a bit of memory), and if a fatal error happens in swish it will bring down your program. These are things to think about, especially if embedding swish into a web server such as Apache where there are many processes serving requests.</p>
<p>The best way to learn about the library is to look at two files included with the Swish-e distribution that make use of the library.</p>
<dl> 
<dt>src/libtest.c</dt> 
<dd>This file gives a basic overview of linking a C program with the Swish-e library. Not all available functions are used in that example, but it should give you a good overview of building a C program with swish-e. <p>To build and run libtest chdir to the src directory and run the commands:</p>  <pre>    $ make libtest
    $ ./libtest [optional name of index file]
    </pre> <p>You will be prompted for the search words. The default index used is <i>index.swish-e</i>. This can be overridden by placing a list of index files in a quote-protected string.</p>  <pre>    $ ./libtest 'index1 index2 index3'
    </pre> </dd> 
<dt>perl/API.xs</dt> 
<dd>The <i>API.xs</i> file is a Perl &quot;xsub&quot; interface to the C library and is part of the SWISH::API Perl module. This is an object-oriented interface to the Swish-e library and demonstrates how the various search &quot;objects&quot; are created by C calls and how they are destroyed when no longer needed.</dd>
</dl> <h2>Installing the Swish-e library</h2>
<p>The Swish-e library is installed when you run &quot;make install&quot; when building Swish-e. No extra installation steps are required.</p>
<p>The library consists of a header file &quot;swish-e.h&quot; and a library &quot;libswish-e.*&quot; that can either be a static or shared library depending on your platform.</p> <h2>Library Overview</h2>
<p>When you first attach to an index file (or index files) you are returned a &quot;swish handle&quot;. From the handle you create one or more &quot;search objects&quot; which holds the parameters to query the index, such as the query string, sort order, search phrase delimiter, limit parameters and HTML structure bits. The &quot;object&quot; is really just a pointer to a C structure, but it's helpful to think of it as an object that data and functionality associated with it.</p>
<p>The search object is used to query the index. A query returns a &quot;results object&quot;. The results object holds the number of hits, the parsed query per index, and the result set. The results object keeps track of the current position in the result set. You may &quot;seek&quot; to a specific record within the result set (useful for displaying a page of results).</p>
<p>Finally, a result object represents a single result from the result list. A result object provides access to the result's properties (such as file name, rank, etc.).</p>
<p>In addition to results, there are functions available to access the header values stored in the index file, functions to check and report errors, and a few utility functions.</p> <h2>Available Functions</h2>
<p>Below is the list of available function included in the Swish-e C language API.</p>
<p>These functions (and typedefs) are defined in the <i>swish-e.h</i> header file. The common objects (e.g. structures) used are:</p>

<pre>    SW_HANDLE  - swish handle that associates with an index file
    SW_SEARCH  - search &quot;object&quot; that holds search parameters
    SW_RESULTS - results &quot;object&quot; that holds a result set
    SW_RESULT  - a single result used for accessing the result's properties
    SW_FUZZYWORD - used for fuzzy (stemming) word conversion
</pre><p><b>Searching</b></p>
<dl> 
<dt>SW_HANDLE SwishInit(char *IndexFiles);</dt> 
<dd>This functions opens and reads the header info of the index files included in IndexFiles string. The string should contain a space-separated list of index files.  <pre>    SW_HANDLE myhandle;
    myhandle = SwishInit(&quot;file1.idx&quot;);
    </pre> <p>Typically you will open a handle at the beginning of your program and use it to make multiple queries on an index.</p> <p>This function will always return a swish handle. You must check for errors, and on error free the memory used by the handle, or abort.</p> <p>Here's an example of aborting:</p>  <pre>    SW_HANDLE swish_handle;
    swish_handle = SwishInit(&quot;file1.idx file2.idx&quot;);
    if ( SwishError( swish_handle ) )
        SwishAbortLastError( swish_handle );
    </pre> <p>And here's an example of catching the error:</p>  <pre>    SW_HANDLE swish_handle;
    swish_handle = SwishInit(&quot;file1.idx file2.idx&quot;);
    if ( SwishError( swish_handle ) )
    {
        printf(&quot;Failed to connect to swish. %s\n&quot;, SwishErrorString( swish_handle ) );
        SwishClose( swish_handle );  /* free the memory used */
        return 0;
    }
    </pre> <p>You may have more than one handle active at a time.</p> <p>Swish-e will not tell you if the index file changes on disk (such as after reindexing). In a persistent environment (e.g. mod_perl) the calling program should check to see if the index file has changed on disk. A common way to do this is to store the inode number before opening the index file(s), and then stat the file name every so often and reopen the index files if the inode number changes.</p> </dd> 
<dt>void SwishClose(SW_HANDLE handle);</dt> 
<dd>This function closes and frees the memory of a Swish handle. Every swish handle should be freed when done searching the index. Failing to close the handle will result in a memory leak.</dd> 
<dt>SW_SEARCH New_Search_Object(SW_HANDLE handle, const char *query);</dt> 
<dd>Returns a new search &quot;object&quot;. The search object holds the parameters used for searching an index. A single search object can be used to query the index multiple times. The available settings listed below are &quot;sticky&quot; in that they remain set on the search object until change.</dd> 
<dt>int SwishGetStructure( SW_SEARCH srch );</dt> 
<dd>Returns the &quot;structure&quot; flag of the search object passed or 0 if the search object is NULL.</dd> 
<dt>void SwishPhraseDelimiter( SW_SEARCH srch, char delimiter );</dt> 
<dd>Sets the phrase delimiter character. The default is double-quotes.</dd> 
<dt>char SwishGetPhraseDelimiter( SW_SEARCH srch );</dt> 
<dd>Returns the phrase delimiter character used in the search object or 0 if the search object is NULL.</dd> 
<dt>void SwishSetStructure( SW_SEARCH srch, int structure );</dt> 
<dd>Sets the &quot;structure&quot; flag in the search object. The structure flag is used to limit searches to parts of HTML files (such as to the title or headers). The default is to not limit. This provides the functionality of the -H command line switch.</dd> 
<dt>void SwishPhraseDelimiter( SW_SEARCH srch, char delimiter );</dt> 
<dd>Sets the phrase delimiter character. The default is double-quotes.</dd> 
<dt>void SwishSetSort( SW_SEARCH srch, char *sort );</dt> 
<dd>Sets the sort order of the results. This is the same as the -s switch used with the swish-e binary.</dd> 
<dt>void SwishSetQuery( SW_SEARCH srch, char *query );</dt> 
<dd>Sets the query string in the search object. This typically is not needed since it can be set when creating the search object or when executing a query.</dd> 
<dt>void SwishSetSearchLimit( SW_SEARCH srch, char *propertyname, char *low, char *hi);</dt> 
<dd>Sets the limit parameters for a search. Provides the same functionality as the -L command line switch. You may specify a range of property values that search results must be within. You may call <i>SwishSetSearchLimit()</i> only one time for each property (but can set limits on more than one property at a time). <p>Unlike the other settings on the search object, once you run a query on the search object you must call <i>SwishResetSearchLimit()</i> to change or clear the limit parameters.</p> </dd> 
<dt>void SwishResetSearchLimit( SW_SEARCH srch );</dt> 
<dd>Resets the limits set on a search object set by <i>SwishSetSearchLimit()</i>.</dd> 
<dt>void Free_Search_Object( SW_SEARCH srch );</dt> 
<dd>Frees the search object. This must be called when done with the search object. Generally, you can reuse a search object for multiple queries so typically you would call this right before calling <i>SwishClose()</i>. <p>You may free the search object before freeing and generated results objects.</p> </dd> 
<dt>SW_RESULTS SwishExecute( SW_SEARCH search, const char *query);</dt> 
<dd>Searches the index or indexes based on the parameters in the search object. Returns a results object. See below for functions to access the data stored in the results object. <p>You should always check for errors after calling <i>SwishExecute()</i>.</p> </dd> 
<dt>SW_RESULTS SwishQuery(SW_HANDLE, const char *words );</dt> 
<dd>This is a short-cut function that bypasses the creation of a search object (actually, bypasses the need to create and free a search object). This only allows passing in a query string; other search parameters cannot be set. The results are sorted by rank. <p>You should always check for errors after calling <i>SwishQuery()</i>.</p> </dd>
</dl>
<p><b>Reading Results</b></p>
<dl> 
<dt>int SwishHits( SW_RESULTS results );</dt> 
<dd>Returns the number of results in the results object.</dd> 
<dt>SWISH_HEADER_VALUE SwishParsedWords( SW_RESULTS, const char *index_name );</dt> 
<dd>Returns the tokenized query. Words are split by WordCharacters and stopwords are removed. The parsed words are useful for highlighting search terms in your program. <p>The &quot;index_name&quot; is the name of the index supplied in the <i>SwishInit()</i> function call.</p> <p>Returns a SWISH_HEADER_VALUE union of type SWISH_LIST which is a char **. See src/libtest.c for an example of accessing the strings in this list, but in general you may cast this to a (char **).</p> </dd> 
<dt>SWISH_HEADER_VALUE SwishRemovedStopwords( SW_RESULTS, const char *index_name );</dt> 
<dd>Returns a list of stopwords removed from the input query. <p>Returns a SWISH_HEADER_VALUE union of type SWISH_LIST which is a char **. See src/libtest.c for an example of accessing the strings in this list, but in general you may cast this to a (char **).</p> </dd> 
<dt>int SwishSeekResult( SW_RESULTS, int position );</dt> 
<dd>Sets the current seek position in the list of results, with position zero being the first record (unlike -b where one is the first result). <p>Returns the position or a negative number on error.</p> </dd> 
<dt>SW_RESULT SwishNextResult( SW_RESULTS );</dt> 
<dd>Returns the next result, or NULL if not more results are available. <p>The result object returned does not need to be freed after use (unlike the swish handle, search object, and results object).</p> </dd> 
<dt>const char *SwishResultPropertyStr(SW_RESULT, char *propertyname);</dt> 
<dd>This function is mostly useful for testing as it returns odd results on errors. <p>Aborts if called with a NULL SW_RESULT object</p> <p>Returns a string value of the specified property.</p> <p>Returns the empty string &quot;&quot; if the current result does not have the specified property assigned.</p> <p>Returns the string &quot;(null)&quot; on invalid property name (i.e. property name is not defined in the index) and sets an error (see below) indicating the invalid property name.</p> <p>The string returned does not need to be freed, but is only valid for the current result. If you wish to save the string you must copy it locally.</p> <p>Dates are formatted using the hard-coded format string: &quot;%Y-%m-%d %H:%M:%S&quot; in localtime.</p> </dd> 
<dt>unsigned long SwishResultPropertyULong(SW_RESULT r, char *propertyname);</dt> 
<dd>Returns a numeric property as an unsigned long. Numeric properties are used for both PropertyNamesNumeric and PropertyNamesDate type of properties. Dates are returned as a unix timestamp as reported by the system when the index was created. <p>Swish-e will abort if called with a NULL SW_RESULT object. Without the SW_RESULT object swish-e cannot set any error codes.</p> <p>On error returns UMAX_LONG. This is commonly defined in limits.h. Check <i>SwishError()</i> (see below) for the type of error.</p> <p>If <i>SwishError()</i> returns false (zero) then it simply means that this result does not have any data for the specified property.</p> <p>If <i>SwishError()</i> returns true (non-zero) then either the propertyname specified is invalid, or the property requested is not a numeric (or date) property (e.g. it's a string property).</p> <p>See below on how to fetch the specific error message when <i>SwishError()</i> is true.</p> </dd> 
<dt>PropValue *getResultPropValue (SW_RESULT r, char *propertyname, int ID );</dt> 
<dd>This is a low-level function to fetch a property regardless of type. This is likely the best function for accessing properties. <p>Swish-e will abort if called with a NULL SW_RESULT object. Propertyname is the name of the property. ID is the id number of the property, if known. ID is not normally used in the API, but it's purpose is to avoid looking up the property ID for every result displayed.</p> <p>The return PropValue is a structure that contains a flag to indicate the type, and a union that holds the property value. They flags and structure are defined in swish-e.h.</p> <p>The property must be copied locally and the returned &quot;PropValue&quot; value must be freed by calling <i>freeResultPropValue()</i> to avoid a memory leak.</p> <p>On error returns NULL. Check <i>SwishError()</i> (see below) for the type of error.</p> <p>If returns NULL but <i>SwishError()</i> returns false (zero) then it simply means that this result does not have any data for the specified property.</p> <p>If <i>SwishError()</i> returns true (non-zero) then the property name specified is invalid (i.e. not defined for the index).</p> <p>See below on how to fetch the specific error message when <i>SwishError()</i> is true.</p> <p>See perl/API.xs for an example on using this function.</p> </dd> 
<dt>void freeResultPropValue(void)</dt> 
<dd>Frees the &quot;PropValue&quot; returned after calling <i>getResultPropValue()</i>.</dd> 
<dt>void Free_Results_Object( SW_RESULTS results );</dt> 
<dd>Frees the results object (frees the result set). This must be called when done reading the results and before calling <i>SwishClose()</i>.</dd>
</dl>
<p><b>Accessing the Index Header Values</b></p>
<p>Each index file has associated header values that describe the index. These functions provide access to this data. The header data is returned as a union SWISH_HEADER_VALUE, and a pointer to a SWISH_HEADER_TYPE is passed in and the returned value indicates the type of data that is returned. See src/libtest.c and perl/API.xs for examples.</p>
<dl> 
<dt>const char **SwishHeaderNames( SW_HANDLE );</dt> 
<dd>Returns the list of possible header names. This list is the same for all index files of a given version of Swish-e. It provides a way to gain access to all headers without having to list them in your program.</dd> 
<dt>const char **SwishIndexNames( SW_HANDLE );</dt> 
<dd>Returns a list of index files opened. This is just the list of index files specified in the <i>SwishInit()</i> call. You need the name of the index file to access a specific index's header values.</dd> 
<dt>SWISH_HEADER_VALUE SwishHeaderValue( SW_HANDLE, const char *index_name, const char *cur_header, SWISH_HEADER_TYPE *type );</dt> 
<dd>Fetches the header value for the given index file, and the header name. The call sets the &quot;type&quot; passed in to the type of value returned. <p>See src/libtest.c and perl/API.xs for examples.</p> </dd> 
<dt>SWISH_HEADER_VALUE SwishResultIndexValue( SW_RESULT, const char *name, SWISH_HEADER_TYPE *type );</dt> 
<dd>This is like <i>SwishHeaderValue()</i> above, but instead of supplying an index file name and a swish handle, supply a result object and the header value is fetched from the result's related index file.</dd>
</dl>
<p><b>Accessing Property Meta Data</b></p>
<p>In addition to the pre-defined standard properties, you have the option of adding additional &quot;meta&quot; properties to be indexed and/or added to the list of properties returned with each result. Consult the sections on the MetaNames and PropteryNames directives in the CONFIGURATION FILE for an explanation of how to do this.</p>
<p>These functions provide access to the meta data stored in an index. You can use them to determine what meta/property information is available for an index including all the pre-defined standard properties. See libtest.c for an example.</p>
<dl> 
<dt>SWISH_META_LIST SwishMetaList( SW_HANDLE, const char *index_name );</dt> 
<dd>Returns the list of meta entries for the given index file as a null-terminated array of SW_META objects. Use the functions below to extract specific fields from the SW_META structure. Meta's are distinct from properties.</dd> 
<dt>SWISH_META_LIST SwishPropertyList( SW_HANDLE, const char *index_name );</dt> 
<dd>This function is the same as <i>SwishMetaList()</i> but it returns an array of properties as opposed to meta objects. Property attributes can be extracted in the same was as meta objects using the functions below.</dd> 
<dt>SWISH_META_LIST SwishResultMetaList( SW_RESULT );</dt> 
<dd>This is like <i>SwishMetaList()</i> above but determines the index to use from a result object.</dd> 
<dt>SWISH_META_LIST SwishResultPropertyList( SW_RESULT );</dt> 
<dd>This is like <i>SwishPropertyList()</i> above but like <i>SwishResultMetaList()</i> uses a result object instead of an index name.</dd> 
<dt>const char *SwishMetaName( SW_META );</dt> 
<dd>Given a SW_META object returned by one of the above, this function will return the meta/property's name. You can use this name to access a property's value for a given as described above.</dd> 
<dt>int SwishMetaType( SW_META );</dt> 
<dd>Get the data type for the given meta/property. Known types are listed in swish-e.h</dd> 
<dt>SwishMetaID( SW_META );</dt> 
<dd>Get the internal ID number for the given meta/property. These id's are unique per index file but are not unique per results.</dd>
</dl>
<p><b>Checking for Errors</b></p>
<p>You should check for errors after all calls. The last error is stored in the swish handle object, and is only valid until the next operation (which resets the error flags).</p>
<p>Currently, some errors are flagged as &quot;critical&quot; errors. In these cases you should destroy (by calling the <i>SwishClose()</i> function ) the current swish handle. If you have other objects in scope (e.g. a search object or results object) destroy those first.</p>
<p>The types of errors that are critical can be seen in src/error.c. Currently the list includes:</p>

<pre>    Could not open index file
    Unknown index file format
    Index file(s) is empty
    Index file error
    Invalid swish handle
    Invalid results object
</pre>
<dl> 
<dt>int SwishError( SW_HANDLE );</dt> 
<dd>This returns true if an error condition exists. It returns the error number, which is a integer less than zero on error. This should be checked before calling any of the other error functions below.</dd> 
<dt>const char *SwishErrorString( SW_HANDLE );</dt> 
<dd>This returns a general text description of the current error.</dd> 
<dt>const char *SwishLastErrorMsg( SW_HANDLE );</dt> 
<dd>In some cases this will return a string with specifics about the current error. For example, <i>SwishErrorString()</i> may return &quot;Unknown metaname&quot;, but <i>SwishLastErrorMsg()</i> will return a string with the name of the unknown metaname.</dd> 
<dt>int SwishCriticalError( SW_HANDLE );</dt> 
<dd>Returns true if the current error condition is a critical error. On critical errors you should free up any current objects and call <i>SwishClose()</i> as swish may be in an unstable state.</dd> 
<dt>void SwishAbortLastError( SW_HANDLE );</dt> 
<dd>This is a convenience function that will format and print the last error message, and then abort the program.</dd> 
<dt>void set_error_handle( FILE *where );</dt> 
<dd>Sets where errors and warnings are printed (when printed by swish). For historical reasons, when swish-e first starts up errors and warnings are sent to stdout.</dd> 
<dt>void SwishErrorsToStderr( void );</dt> 
<dd>A convenience method to send errors to stderr instead of stdout.</dd>
</dl>
<p><b>Utility Functions</b></p>
<dl> 
<dt>const char *SwishWordsByLetter(SWISH * sw, char *indexname, char c);</dt> 
<dd>Returns all the words in the index &quot;indexname&quot; that begin with the letter passed in. Returns NULL if the name of the index file is invalid. <p>This fuction may change in the future since only 8-bit chars can currently be used.</p> </dd> 
<dt>char * SwsishStemWord( SW_HANDLE sw, char *in_word );</dt> 
<dd>Deprecated <p>This can be used to convert a word to its stem. It uses only the original Porter Stemmer.</p> </dd> 
<dt>SW_FUZZYWORD SwishFuzzyWord( SW_RESULT r, char *word );</dt> 
<dd>Stems &quot;word&quot; based on the fuzzy mode selected during indexing. <p>The fuzzy mode used during indexing is stored in the index file. Since each result is linked to a given index file this method allows stemming a word based on it's index file.</p> <p>One possible use for this is to highlight search terms in a document summary, which would be based on a given result.</p> <p>The methods below can be used to access the data returned. The SW_FUZZYWORD object must be freed when done to avoid a memory leak.</p> </dd> 
<dt>const char **SwishFuzzyWordList( SW_FUZZYWORD fw );</dt> 
<dd>Returns a null terminated list of strings returned by the stemmer. In most cases this will be a single string. <p>Here's an example:</p>  <pre>    SW_FYZZYWORD fuzzy_word = SwishFuzzyWord( result );
    const char **word_list = SwishFuzzyWordList( fuzzy_word );
    while ( *word_list )
    {
        printf(&quot;%s\n&quot;, *word_list );
        word_list++;
    }
    SwishFuzzyWordFree( fuzzy_word );
    </pre> <p>If the stemmer does not convert the string (for example attempting to stem numeric data) the word_list will contain the original word. To tell if the stemmer actually stemmed the word check the return value with <i>SwishFuzzyWordError()</i>.</p> </dd> 
<dt>int SwishFuzzyWordError( SW_FUZZYWORD fw );</dt> 
<dd>This returns zero if the stemming operation was sucessfull, otherwise it returns a value indicating the reason the word was not stemmed. The return values are defined in the swish-e src/stemmer.h file. <p>Not all stemmers set this value correctly. But since <i>SwishFuzzyWordList()</i> will return a valid string regardless of the return value, you can often just ignore this setting. That's what I do.</p> </dd> 
<dt>int SwishFuzzyWordCount( SW_FUZZYWORD fw );</dt> 
<dd>Returns the count of string in the word list available by calling <i>SwishFuzzyWordList()</i>. <p>This is normally just one, but in the case of DoubleMetaphone it can be one or two (i.e. DoubleMetaphone can return one or two strings).</p> </dd> 
<dt>const char *SwishFuzzyMode( SW_RESULT r );</dt> 
<dd>Returns the name of the stemmer used for the given result (which is related to an index).</dd> 
<dt>void SwishFuzzyWordFree( SW_FUZZYWORD fw );</dt> 
<dd>Frees the memory used by the SW_FUZZYWORD.</dd>
</dl> <h2>Bug-Reports</h2>
<p>Please report bug reports to the Swish-e discussion group. Feel also free to improve or enhance this feature.</p> <h2>Author</h2>
<p>Original interface: Aug 2000 Jose Ruiz jmruiz@boe.es</p>
<p>Updated: Aug 22, 2002 - Bill Moseley</p>
<p>Interface redesigned for Swish-e version 2.3 Oct 17, 2002 - Bill Moseley</p> <h2>Document Info</h2>
<p>$Id: SWISH-LIBRARY.pod 1906 2007-02-07 19:25:16Z moseley $</p>
<p>.</p>
