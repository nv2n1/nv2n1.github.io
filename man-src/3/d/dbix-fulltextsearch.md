---
title: "DBIx::FullTextSearch(3)"
name: "dbix-fulltextsearch"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-fulltextsearch/"
description: "DBIx::FullTextSearch – Indexing documents with MySQL as storage"
---

<p>DBIx::FullTextSearch – Indexing documents with MySQL as storage</p> <h2>SYNOPSIS</h2>
<p>DBIx::FullTextSearch uses a MySQL database backend to index files, web documents and database fields. Supports must include, can include, and cannot include words and phrases. Support for boolean (AND/OR) queries, stop words and stemming.</p><pre><code>    use DBIx::FullTextSearch;
    use DBI;
    # connect to database (regular DBI)
    my $dbh = DBI-&gt;connect('dbi:mysql:database', 'user', 'passwd');
    # create a new stoplist
    my $sl = DBIx::FullTextSearch::StopList-&gt;create_default($dbh, 'sl_en', 'English');
    # create a new index with default english stoplist and english stemmer
    my $fts = DBIx::FullTextSearch-&gt;create($dbh, 'fts_web_1',
                frontend =&gt; 'string', backend =&gt; 'blob',
                stoplist =&gt; 'sl_en', stemmer =&gt; 'en-us');
    # or open existing one
    # my $fts = DBIx::FullTextSearch-&gt;open($dbh, 'fts_web_1');
    # index documents
    $fts-&gt;index_document('krtek', 'krtek leze pod zemi');
    $fts-&gt;index_document('jezek', 'Jezek ma ostre bodliny.');
    # search for matches
    my @docs = $fts-&gt;contains('foo');
    my @docs = $fts-&gt;econtains('+foo', '-Bar');
    my @docs = $fts-&gt;search('+foo -Bar');
    my @docs = $fts-&gt;search('foo AND (bar OR baz)');</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::FullTextSearch is a flexible solution for indexing contents of documents. It uses the MySQL database to store the information about words and documents and provides Perl interface for indexing new documents, making changes and searching for matches. For DBIx::FullTextSearch, a document is nearly anything -- Perl scalar, file, Web document, database field.</p>
<p>The basic style of interface is shown above. What you need is a MySQL database and a DBI with DBD::mysql. Then you create a DBIx::FullTextSearch index -- a set of tables that maintain all necessary information. Once created it can be accessed many times, either for updating the index (adding documents) or searching.</p>
<p>DBIx::FullTextSearch uses one basic table to store parameters of the index. Second table is used to store the actual information about documents and words, and depending on the type of the index (specified during index creation) there may be more tables to store additional information (like conversion from external string names (eg. URL's) to internal numeric form). For a user, these internal thingies and internal behaviour of the index are not important. The important part is the API, the methods to index document and ask questions about words in documents. However, certain understanding of how it all works may be usefull when you are deciding if this module is for you and what type of index will best suit your needs.</p> <h3>Frontends</h3>
<p>From the user, application point of view, the DBIx::FullTextSearch index stores documents that are named in a certain way, allows adding new documents, and provides methods to ask: &quot;give me list of names of documents that contain this list of words&quot;. The DBIx::FullTextSearch index doesn't store the documents itself. Instead, it stores information about words in the documents in such a structured way that it makes easy and fast to look up what documents contain certain words and return names of the documents.</p>
<p>DBIx::FullTextSearch provides a couple of predefined frontend classes that specify various types of documents (and the way they relate to their names).</p>
<dl> 
<dt>default</dt> 
<dd>By default, user specifies the integer number of the document and the content (body) of the document. The code would for example read  <pre>        $fts-&gt;index_document(53, 'zastavujeme vyplaty vkladu');
    </pre> <p>and DBIx::FullTextSearch will remember that the document 53 contains three words. When looking for all documents containing word (string) vklad, a call</p>  <pre>        my @docs = $fts-&gt;contains('vklad*');
    </pre> <p>would return numbers of all documents containing words starting with 'vklad', 53 among them.</p> <p>So here it's user's responsibility to maintain a relation between the document numbers and their content, to know that a document 53 is about vklady. Perhaps the documents are already stored somewhere and have unique numeric id.</p> <p>Note that the numeric id must be no larger than 2^&quot;doc_id_bits&quot;.</p> </dd> 
<dt>string</dt> 
<dd>Frontend <b>string</b> allows the user to specify the names of the documents as strings, instead of numbers. Still the user has to specify both the name of the document and the content:  <pre>        $fts-&gt;index_document('foobar',
                        'the quick brown fox jumped over lazy dog!');
    </pre> <p>After that,</p>  <pre>        $fts-&gt;contains('dog')
    </pre> <p>will return 'foobar' as one of the names of documents with word 'dog' in it.</p> </dd> 
<dt>file</dt> 
<dd>To index files, use the frontend <b>file</b>. Here the content of the document is clearly the content of the file specified by the filename, so in a call to index_document, only the name is needed -- the content of the file is read by the DBIx::FullTextSearch transparently:  <pre>        $fts-&gt;index_document('/usr/doc/FAQ/Linux-FAQ');
        my @files = $fts-&gt;contains('penguin');
    </pre> </dd> 
<dt>url</dt> 
<dd>Web document can be indexed by the frontend <b>url</b>. DBIx::FullTextSearch uses LWP to get the document and then parses it normally:  <pre>        $fts-&gt;index_document('http://www.perl.com/');
    </pre> <p>Note that the HTML tags themselves are indexed along with the text.</p> </dd> 
<dt>table</dt> 
<dd>You can have a DBIx::FullTextSearch index that indexes char or blob fields in MySQL table. Since MySQL doesn't support triggers, you have to call the &quot;index_document&quot; method of DBIx::FullTextSearch any time something changes in the table. So the sequence probably will be  <pre>        $dbh-&gt;do('insert into the_table (id, data, other_fields)
                values (?, ?, ?)', {}, $name, $data, $date_or_something);
        $fts-&gt;index_document($name);
    </pre> <p>When calling &quot;contains&quot;, the id (name) of the record will be returned. If the id in the_table is numeric, it's directly used as the internal numeric id, otherwise a string's way of converting the id to numeric form is used.</p> <p>When creating this index, you'll have to pass it three additionial options, &quot;table_name&quot;, &quot;column_name&quot;, and &quot;column_id_name&quot;. You may use the optional column_process option to pre-process data in the specified columns.</p> </dd>
</dl>
<p>The structure of DBIx::FullTextSearch is very flexible and adding new frontend (what will be indexed) is very easy.</p> <h3>Backends</h3>
<p>While frontend specifies what is indexed and how the user sees the collection of documents, backend is about low level database way of actually storing the information in the tables. Three types are available:</p>
<dl> 
<dt>blob</dt> 
<dd>For each word, a blob holding list of all documents containing that word is stored in the table, with the count (number of occurencies) associated with each document number. That makes it for very compact storage. Since the document names (for example URL) are internally converted to numbers, storing and fetching the data is fast. However, updating the information is very slow, since information concerning one document is spread across all table, without any direct database access. Updating a document (or merely reindexing it) requires update of all blobs, which is slow. <p>The list of documents is stored sorted by document name so that fetching an information about a document for one word is relatively easy, still a need to update (or at least scan) all records in the table makes this storage unsuitable for collections of documents that often change.</p> </dd> 
<dt>column</dt> 
<dd>The <b>column</b> backend stores a word/document pair in database fields, indexing both, thus allowing both fast retrieval and updates -- it's easy to delete all records describing one document and insert new ones. However, the database indexes that have to be maintained are large. <p>Both <b>blob</b> and <b>column</b> backends only store a count -- number of occurencies of the word in the document (and even this can be switched off, yielding just a yes/no information about the word's presence). This allows questions like</p>  <pre>        all documents containing words 'voda' or 'Mattoni'
                but not a word 'kyselka'
    </pre> <p>but you cannot ask whether a document contains a phrase 'kyselka Mattoni' because such information is not maintained by these types of backends.</p> </dd> 
<dt>phrase</dt> 
<dd>To allow phrase matching, a <b>phrase</b> backend is available. For each word and document number it stores a blob of lists of positions of the word in the document. A query  <pre>        $fts-&gt;contains('kyselk* Mattoni');
    </pre> <p>then only returns those documents (document names/numbers) where word kyselka (or kyselky, or so) is just before word Mattoni.</p> </dd>
</dl> <h3>Mixing frontends and backends</h3>
<p>Any frontend can be used with any backend in one DBIx::FullTextSearch index. You can index Web documents with &quot;url&quot; frontend and &quot;phrase&quot; backend to be able to find phrases in the documents. And you can use the default, number based document scheme with &quot;blob&quot; backend to use the disk space as efficiently as possible -- this is usefull for example for mailing-list archives, where we need to index huge number of documents that do not change at all.</p>
<p>Finding optimal combination is very important and may require some analysis of the document collection and manipulation, as well as the speed and storage requirements. Benchmarking on actual target platform is very useful during the design phase.</p> <h2>METHODS</h2>
<p>The following methods are available on the user side as DBIx::FullTextSearch API.</p>
<dl> 
<dt>create</dt> 
<dd> <pre>        my $fts = DBIx::FullTextSearch-&gt;create($dbh, $index_name, %opts);
    </pre> <p>The class method &quot;create&quot; creates index of given name (the name of the index is the name of its basic parameter table) and all necessary tables, returns an object -- newly created index. The options that may be specified after the index name define the frontend and backend types, storage parameters (how many bits for what values), etc. See below for list of create options and discussion of their use.</p> </dd> 
<dt>open</dt> 
<dd> <pre>        my $fts = DBIx::FullTextSearch-&gt;open($dbh, $index_name);
    </pre> <p>Opens and returns object, accessing specifies DBIx::FullTextSearch index. Since all the index parameters and information are stored in the $index_name table (including names of all other needed tables), the database handler and the name of the parameter table are the only needed arguments.</p> </dd> 
<dt>index_document</dt> 
<dd> <pre>        $fts-&gt;index_document(45, 'Sleva pri nakupu stribra.');
        $fts-&gt;index_document('http://www.mozilla.org/');
        $fts-&gt;index_document('http://www.mozilla.org/','This is the mozilla web site');
    </pre> <p>For the &quot;default&quot; and &quot;string&quot; frontends, two arguments are expected -- the name (number or string) of the document and its content. For &quot;file&quot;, &quot;url&quot;, and &quot;table&quot; frontends the content is optional. Any content that you pass will be appended to the content from the file, URL, or database table.</p> </dd> 
<dt>delete_document</dt> 
<dd> <pre>        $fts-&gt;delete_document('http://www.mozilla.org/');
    </pre> <p>Removes information about document from the index. Note that for &quot;blob&quot; backend this is very time consuming process.</p> </dd> 
<dt>contains</dt> 
<dd> <pre>        my @docs = $fts-&gt;contains('sleva', 'strib*');
    </pre> <p>Returns list of names (numbers or strings, depending on the frontend) of documents that contain some of specified words.</p> </dd> 
<dt>econtains</dt> 
<dd> <pre>        my @docs = $fts-&gt;contains('foo', '+bar*', '-koo');
    </pre> <p>Econtains stands for extended contains and allows words to be prefixed by plus or minus signs to specify that the word must or mustn't be present in the document for it to match.</p> </dd> 
<dt>search</dt> 
<dd> <pre> my @docs = $fts-&gt;search(qq{+&quot;this is a phrase&quot; -koo +bar foo});
 my @docs = $fts-&gt;search(&quot;(foo OR baz) AND (bar OR caz)&quot;);
    </pre> <p>This is a wrapper to econtains which takes a user input string and parses it into can-include, must-include, and must-not-include words and phrases. It also can handle boolean (AND/OR) queries.</p> </dd> 
<dt>contains_hashref, econtains_hashref, search_hashref</dt> 
<dd>Similar to &quot;contains&quot;, &quot;econtains&quot; and &quot;search&quot;, only instead of list of document names, these methods return a hash reference to a hash where keys are the document names and values are the number of occurencies of the words.</dd> 
<dt>drop</dt> 
<dd>Removes all tables associated with the index, including the base parameter table. Effectivelly destroying the index form the database.  <pre> $fts-&gt;drop;
    </pre> </dd> 
<dt>empty</dt> 
<dd>Emptys the index so you can reindex the data.  <pre> $fts-&gt;empty;
    </pre> </dd>
</dl> <h2>INDEX OPTIONS</h2>
<p>Here we list the options that may be passed to &quot;create&quot; method. These allow to specify the style and storage parameters in great detail.</p>
<dl> 
<dt>backend</dt> 
<dd>The backend type, default &quot;blob&quot;, possible values &quot;blob&quot;, &quot;column&quot; and &quot;phrase&quot; (see above for explanation).</dd> 
<dt>frontend</dt> 
<dd>The frontend type. The &quot;default&quot; frontend requires the user to specify numeric id of the document together with the content of the document, other possible values are &quot;string&quot;, &quot;file&quot; and &quot;url&quot; (see above for more info).</dd> 
<dt>word_length</dt> 
<dd>Maximum length of words that may be indexed, default 30.</dd> 
<dt>data_table</dt> 
<dd>Name of the table where the actual data about word/document relation is stored. By default, the name of the index (of the base table) with _data suffix is used.</dd> 
<dt>name_length</dt> 
<dd>Any frontend that uses strings as names of documents needs to maintain a conversion table from these names to internal integer ids. This value specifies maximum length of these string names (URLs, file names, ...).</dd> 
<dt>blob_direct_fetch</dt> 
<dd>Only for &quot;blob&quot; backend. When looking for information about specific document in the list stored in the blob, the blob backend uses division of interval to find the correct place in the blob. When the interval gets equal or shorter that this value, all values are fetched from the database and the final search is done in Perl code sequentially.</dd> 
<dt>word_id_bits</dt> 
<dd>With &quot;column&quot; or &quot;phase&quot; backends, DBIx::FullTextSearch maintains a numeric id for each word to optimize the space requirements. The word_id_bits parameter specifies the number of bits to reserve for this conversion and thus effectively limits number of distinct words that may be indexed. The default is 16 bits and possible values are 8, 16, 24 or 32 bits.</dd> 
<dt>word_id_table</dt> 
<dd>Name of the table that holds conversion from words to their numeric id (for &quot;column&quot; and &quot;phrase&quot; backends). By default is the name of the index with _words suffix.</dd> 
<dt>doc_id_bits</dt> 
<dd>A number of bits to hold a numeric id of the document (that is either provided by the user (with &quot;default&quot; frontend) or generated by the module to accomplish the conversion from the string name of the document). This value limits the maximum number of documents to hold. The default is 16 bits and possible values are 8, 16 and 32 bits for &quot;blob&quot; backend and 8, 16, 24 and 32 bits for &quot;column&quot; and &quot;phrase&quot; backends.</dd> 
<dt>doc_id_table</dt> 
<dd>Name of the table that holds conversion from string names of documents to their numeric id, by default the name of the index with _docid suffix.</dd> 
<dt>count_bits</dt> 
<dd>Number of bits reserved for storing number of occurencies of each word in the document. The default is 8 and possible values are the same as with doc_id_bits.</dd> 
<dt>position_bits</dt> 
<dd>With &quot;phrase backend&quot;, DBIx::FullTextSearch stores positions of each word of the documents. This value specifies how much space should be reserved for this purpose. The default is 32 bits and possible values are 8, 16 or 32 bits. This value limits the maximum number of words of each document that can be stored.</dd> 
<dt>index_splitter</dt> 
<dd>DBIx::FullTextSearch allows the user to provide any Perl code that will be used to split the content of the document to words when indexing documents. The code will be evalled inside of the DBIx::FullTextSearch code. The default is  <pre>        /(\w{2,$word_length})/g
    </pre> <p>and shows that the input is stored in the variable $data and the code may access any other variable available in the perl_and_index_data_* methods (see source), especially $word_length to get the maximum length of words and $backend to get the backend object.</p> <p>The default value also shows that by default, the minimum length of words indexed is 2.</p> </dd> 
<dt>search_splitter</dt> 
<dd>This is similar to the &quot;index_splitter&quot; method, except that it is used in the &quot;contains_hashref&quot; method when searching for documents instead of when indexing documents. The default is  <pre>       /(\w{2,$word_length}\*?)/g
    </pre> <p>Which, unlike the default &quot;index_splitter&quot;, allows for the wild card character (*).</p> </dd> 
<dt>filter</dt> 
<dd>The output words of splitter (and also any parameter of (e)contains* methods) are send to filter that may do further processing. Filter is again a Perl code, the default is  <pre>        map { lc $_ }
    </pre> <p>showing that the filter operates on input list and by default does conversion to lowercase (yielding case insensitive index).</p> </dd> 
<dt>init_env</dt> 
<dd>Because user defined splitter or filter may depend on other things that it is reasonable to set before the actual procession of words, you can use yet another Perl hook to set things up. The default is no initialization hook.</dd> 
<dt>stoplist</dt> 
<dd>This is the name of a DBIx::FullTextSearch::StopList object that is used for stop words.</dd> 
<dt>stemmer</dt> 
<dd>If this option is set, then word stemming will be enabled in the indexing and searching. <p>The value is the name of a Lingua::Stem recognized locale. Currently, 'en', 'en-us' and 'en-uk' are the only recognized locales. All locale identifiers are converted to lowercase.</p> </dd> 
<dt>table_name</dt> 
<dd>For &quot;table&quot; frontend; this is the name of the table that will be indexed.</dd> 
<dt>column_name</dt> 
<dd>For &quot;table&quot; frontend; this is a reference to an array of columns in the &quot;table_name&quot; that contains the documents -- data to be indexed. It can also have a form table.column that will be used if the &quot;table_name&quot; option is not specified.</dd> 
<dt>column_id_name</dt> 
<dd>For &quot;table&quot; frontend; this is the name of the field in &quot;table_name&quot; that holds names (ids) of the records. If not specified, a field that has primary key on it is used. If this field is numeric, it's values are directly used as identifiers, otherwise a conversion to numeric values is made.</dd>
</dl> <h2>NOTES</h2>
<p>To handle internationalization, it may help to use the following in your code (for example Spanish in Chile):</p>

<pre>  use POSIX;
  my $loc = POSIX::setlocale( &amp;POSIX::LC_ALL, &quot;es_CL&quot; );
</pre>
<p>I haven't tested this, so I would be interested in hearing whether this works.</p> <h2>ERROR HANDLING</h2>
<p>The create and open methods return the DBIx::FullTextSearch object on success, upon failure they return undef and set error message in $DBIx::FullTextSearch::errstr variable.</p>
<p>All other methods return reasonable (documented above) value on success, failure is signalized by unreasonable (typically undef or null) return value; the error message may then be retrieved by &quot;$fts-&gt;errstr&quot; method call.</p> <h2>VERSION</h2>
<p>This documentation describes DBIx::FullTextSearch module version 0.73.</p> <h2>BUGS</h2>
<p>Error handling needs more polishing.</p>
<p>We do not check if the stored values are larger that specified by the *_bits parameters.</p>
<p>No CGI administration tool at the moment.</p>
<p>No scoring algorithm implemented.</p> <h2>DEVELOPMENT</h2>
<p>These modules are under active development. If you would like to contribute, please e-mail tjmather@maxmind.com</p>
<p>There are two mailing lists for this module, one for users, and another for developers. To subscribe, visit http://sourceforge.net/mail/?group_id=8645</p> <h2>AUTHOR</h2>
<p>(Original) Jan Pazdziora, adelton@fi.muni.cz, http://www.fi.muni.cz/~adelton/ at Faculty of Informatics, Masaryk University in Brno, Czech Republic</p>
<p>(Current Maintainer) T.J. Mather, tjmather@maxmind.com, http://www.maxmind.com/app/opensourceservices Princeton, NJ USA</p>
<p>Paid support is available from directly from the maintainers of this package. Please see &lt;http://www.maxmind.com/app/opensourceservices&gt; for more details.</p> <h2>CREDITS</h2>
<p>Fixes, Bug Reports, Docs have been generously provided by:</p>

<pre>  Vladimir Bogdanov
  Ade Olonoh
  Kate Pugh
  Sven Paulus
  Andrew Turner
  Tom Bille
  Joern Reder
  Tarik Alkasab
  Dan Collis Puro
  Tony Bowden
  Mario Minati
  Miroslav Suchý
  Stephen Patterson
  Joern Reder
  Hans Poo
</pre>
<p>Of course, big thanks to Jan Pazdziora, the original author of this module. Especially for providing a clean, modular code base!</p> <h2>COPYRIGHT</h2>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DBIx::FullTextSearch::StopWord, Class::DBI::mysql::FullTextSearch</p> <h2>OTHER PRODUCTS and why I've written this module</h2>
<p>I'm aware of DBIx::TextIndex and DBIx::KwIndex modules and about UdmSearch utility, and about htdig and glimpse on the non-database side of the world.</p>
<p>To me, using a database gives reasonable maintenance benefits. With products that use their own files to store the information (even if the storage algorithms are efficient and well thought of), you always struggle with permissions on files and directories for various users, with files that somebody accidently deleted or mungled, and making the index available remotely is not trivial.</p>
<p>That's why I've wanted a module that will use a database as a storage backend. With MySQL, you get remote access and access control for free, and on many web servers MySQL is part of the standard equipment. So using it for text indexes seemed natural.</p>
<p>However, existing DBIx::TextIndex and UdmSearch are too narrow-aimed to me. The first only supports indexing of data that is stored in the database, but you may not always want or need to store the documents in the database as well. The UdmSearch on the other hand is only for web documents, making it unsuitable for indexing mailing-list archives or local data.</p>
<p>I believe that DBIx::FullTextSearch is reasonably flexible and still very efficient. It doesn't enforce its own idea of what is good for you -- the number of options is big and you can always extend the module with your own backend of frontend if you feel that those provided are not sufficient. Or you can extend existing by adding one or two parameters that will add new features. Of course, patches are always welcome. DBIx::FullTextSearch is a tool that can be deployed in many projects. It's not a complete environment since different people have different needs. On the other hand, the methods that it provides make it easy to build a complete solution on top of this in very short course of time.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 1188:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Suchý'. Assuming CP1252</dd>
</dl>
