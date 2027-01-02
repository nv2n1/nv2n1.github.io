---
title: "Data::Session(3)"
name: "data-session"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session/"
description: "Data::Session – Persistent session data management"
---

<p>Data::Session – Persistent session data management</p> <h2>Synopsis</h2>
<p>1: A self-contained CGI script (scripts/cgi.demo.cgi):</p><pre><code>        #!/usr/bin/perl
        use CGI;
        use Data::Session;
        use File::Spec;
        # ----------------------------------------------
        sub generate_html
        {
                my($name, $id, $count) = @_;
                $id        ||= '';
                my($title) = "CGI demo for Data::Session";
                return     &lt;&lt;EOS;
        &lt;html&gt;
        &lt;head&gt;&lt;title&gt;$title&lt;/title&gt;&lt;/head&gt;
        &lt;body&gt;
                Number of times this script has been run: $count.&lt;br/&gt;
                Current value of $name: $id.&lt;br/&gt;
                &lt;form id='sample' method='post' name='sample'&gt;
                &lt;button id='submit'&gt;Click to submit&lt;/button&gt;
                &lt;input type='hidden' name='$name' id='$name' value='$id' /&gt;
                &lt;/form&gt;
        &lt;/body&gt;
        &lt;/html&gt;
        EOS
        } # End of generate_html.
        # ----------------------------------------------
        my($q)        = CGI -&gt; new;
        my($name)     = 'sid'; # CGI form field name.
        my($sid)      = $q -&gt; param($name);
        my($dir_name) = '/tmp';
        my($type)     = 'driver:File;id:MD5;serialize:JSON';
        my($session)  = Data::Session -&gt; new
        (
                directory =&gt; $dir_name,
                name      =&gt; $name,
                query     =&gt; $q,
                type      =&gt; $type,
        );
        my($id) = $session -&gt; id;
        # First entry ever?
        my($count);
        if ($sid) # Not $id, which always has a value...
        {
                # No. The CGI form field called sid has a (true) value.
                # So, this is the code for the second and subsequent entries.
                # Count the # of times this CGI script has been run.
                $count = $session -&gt; param('count') + 1;
        }
        else
        {
                # Yes. There is no CGI form field called sid (with a true value).
                # So, this is the code for the first entry ever.
                # Count the # of times this CGI script has been run.
                $count = 0;
        }
        $session -&gt; param(count =&gt; $count);
        print $q -&gt; header, generate_html($name, $id, $count);
        # Calling flush() is good practice, rather than hoping 'things just work'.
        # In a persistent environment, this call is mandatory...
        # But you knew that, because you'd read the docs, right?
        $session -&gt; flush;</code></pre><p>2: A basic session. See scripts/sqlite.pl:</p><pre><code>        # The EXLOCK is for BSD-based systems.
        my($directory)   = File::Temp::newdir('temp.XXXX', CLEANUP =&gt; 1, EXLOCK =&gt; 0, TMPDIR =&gt; 1);
        my($data_source) = 'dbi:SQLite:dbname=' . File::Spec -&gt; catdir($directory, 'sessions.sqlite');
        my($type)        = 'driver:SQLite;id:SHA1;serialize:DataDumper'; # Case-sensitive.
        my($session)     = Data::Session -&gt; new
        (
                data_source =&gt; $data_source,
                type        =&gt; $type,
        ) || die $Data::Session::errstr;</code></pre><p>3: Using BerkeleyDB as a cache manager. See scripts/berkeleydb.pl:</p><pre><code>        # The EXLOCK is for BSD-based systems.
        my($file_name) = File::Temp -&gt; new(EXLOCK =&gt; 0, SUFFIX =&gt; '.bdb');
        my($env)       = BerkeleyDB::Env -&gt; new
        (
                Home =&gt; File::Spec -&gt; tmpdir,
                Flags =&gt; DB_CREATE | DB_INIT_CDB | DB_INIT_MPOOL,
        );
        if (! $env)
        {
                print "BerkeleyDB is not responding. \n";
                exit;
        }
        my($bdb) = BerkeleyDB::Hash -&gt; new(Env =&gt; $env, Filename =&gt; $file_name, Flags =&gt; DB_CREATE);
        if (! $bdb)
        {
                print "BerkeleyDB is not responding. \n";
                exit;
        }
        my($type)    = 'driver:BerkeleyDB;id:SHA1;serialize:DataDumper'; # Case-sensitive.
        my($session) = Data::Session -&gt; new
        (
                cache =&gt; $bdb,
                type  =&gt; $type,
        ) || die $Data::Session::errstr;</code></pre><p>4: Using memcached as a cache manager. See scripts/memcached.pl:</p><pre><code>        my($memd) = Cache::Memcached -&gt; new
        ({
                namespace =&gt; 'data.session.id',
                servers   =&gt; ['127.0.0.1:11211'],
        });
        my($test) = $memd -&gt; set(time =&gt; time);
        if (! $test || ($test != 1) )
        {
                print "memcached is not responding. \n";
                exit;
        }
        $memd -&gt; delete('time');
        my($type)    = 'driver:Memcached;id:SHA1;serialize:DataDumper'; # Case-sensitive.
        my($session) = Data::Session -&gt; new
        (
                cache =&gt; $memd,
                type  =&gt; $type,
        ) || die $Data::Session::errstr;</code></pre><p>5: Using a file to hold the ids. See scripts/file.autoincrement.pl:</p><pre><code>        # The EXLOCK is for BSD-based systems.
        my($directory) = File::Temp::newdir('temp.XXXX', CLEANUP =&gt; 1, EXLOCK =&gt; 0, TMPDIR =&gt; 1);
        my($file_name) = 'autoinc.session.dat';
        my($id_file)   = File::Spec -&gt; catfile($directory, $file_name);
        my($type)      = 'driver:File;id:AutoIncrement;serialize:DataDumper'; # Case-sensitive.
        my($session)   = Data::Session -&gt; new
        (
                id_base     =&gt; 99,
                id_file     =&gt; $id_file,
                id_step     =&gt; 2,
                type        =&gt; $type,
        ) || die $Data::Session::errstr;</code></pre><p>6: Using a file to hold the ids. See scripts/file.sha1.pl (non-CGI context):</p><pre><code>        my($directory) = '/tmp';
        my($file_name) = 'session.%s.dat';
        my($type)      = 'driver:File;id:SHA1;serialize:DataDumper'; # Case-sensitive.
        # Create the session:
        my($session)   = Data::Session -&gt; new
        (
                directory =&gt; $directory,
                file_name =&gt; $file_name,
                type      =&gt; $type,
        ) || die $Data::Session::errstr;
        # Time passes...
        # Retrieve the session:
        my($id)      = $session -&gt; id;
        my($session) = Data::Session -&gt; new
        (
                directory =&gt; $directory,
                file_name =&gt; $file_name,
                id        =&gt; $id, # &lt;== Look! You must supply the id for retrieval.
                type      =&gt; $type,
        ) || die $Data::Session::errstr;</code></pre><p>7: As a variation on the above, see scripts/cgi.sha1.pl (CGI context but command line program):</p><pre><code>        # As above (scripts/file.sha1.pl), for creating the session. Then...
        # Retrieve the session:
        my($q)       = CGI -&gt; new; # CGI form data provides the id.
        my($session) = Data::Session -&gt; new
        (
                directory =&gt; $directory,
                file_name =&gt; $file_name,
                query     =&gt; $q, # &lt;== Look! You must supply the id for retrieval.
                type      =&gt; $type,
        ) || die $Data::Session::errstr;</code></pre><p>Also, much can be gleaned from t/basic.t and t/Test.pm. See "Test Code".</p><h2>Description</h2>
<p>Data::Session is typically used by a CGI script to preserve state data between runs of the script. This gives the end user the illusion that the script never exits.</p>
<p>It can also be used to communicate between 2 scripts, as long as they agree beforehand what session id to use.</p>
<p>See Data::Session::CGISession for an extended discussion of the design changes between Data::Session and CGI::Session.</p>
<p>Data::Session stores user data internally in a hashref, and the module reserves key names starting with '_'.</p>
<p>The current list of reserved keys is documented under &quot;<b>flush()</b>&quot;.</p>
<p>Of course, the module also has a whole set of methods to help manage state.</p> <h2>Methods</h2> <h3><b>new()</b></h3>
<p>Calling <b>new()</b> returns a object of type Data::Session, or - if <b>new()</b> fails - it returns undef. For details see &quot;Trouble with Errors&quot;.</p>
<p><b>new()</b> takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p>
<p>The keys are listed here in alphabetical order.</p>
<p>They are lower-case because they are (also) method names, meaning they can be called to set or get the value at any time.</p>
<p>But a warning: In some cases, setting them after this module has used the previous value, will have no effect. All such cases should be documented.</p>
<p>Beginners understandably confused by the quantity of options should consult the &quot;Synopsis&quot; for example code.</p>
<p>The questions of combinations of options, and which option has priority over other options, are addressed in the section, &quot;Combinations of Options&quot;.</p>
<dl> 
<dt>o cache =&gt; $cache</dt> 
<dd>Specifies an object of type BerkeleyDB or Cache::Memcached to use for storage. <p>Only needed if you use 'type' like 'driver:BerkeleyDB ...' or 'driver:Memcached ...'.</p> <p>See Data::Session::Driver::BerkeleyDB and Data::Session::Driver::Memcached.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o data_col_name =&gt; $string</dt> 
<dd>Specifies the name of the column holding the session data, in the session table. <p>This key is optional.</p> <p>Default: 'a_session'.</p> </dd> 
<dt>o data_source =&gt; $string</dt> 
<dd>Specifies a value to use as the 1st parameter in the call to DBI's <b>connect()</b> method. <p>A typical value would be 'dbi:Pg:dbname=project'.</p> <p>This key is optional. It is only used if you do not supply a value for the 'dbh' key.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o data_source_attrs =&gt; $hashref</dt> 
<dd>Specify a hashref of options to use as the last parameter in the call to DBI's <b>connect()</b> method. <p>This key is optional. It is only used if you do not supply a value for the 'dbh' key.</p> <p>Default: {AutoCommit =&gt; 1, PrintError =&gt; 0, RaiseError =&gt; 1}.</p> </dd> 
<dt>o dbh =&gt; $dbh</dt> 
<dd>Specifies a database handle to use to access the session table. <p>This key is optional.</p> <p>However, if not specified, you must specify a value for 'data_source', and perhaps also 'username' and 'password', so that this module can create a database handle.</p> <p>If this module does create a database handle, it will also destroy it, whereas if you supply a database handle, you are responsible for destroying it.</p> </dd> 
<dt>o debug =&gt; $Boolean</dt> 
<dd>Specifies that debugging should be turned on (1) or off (0) in Data::Session::File::Driver and Data::Session::ID::AutoIncrement. <p>When debug is 1, $! is included in error messages, but because this reveals directory names, it is 0 by default.</p> <p>This key is optional.</p> <p>Default: 0.</p> </dd> 
<dt>o directory =&gt; $string</dt> 
<dd>Specifies the directory in which session files are stored, when each session is stored in a separate file (by using 'driver:File ...' as the first component of the 'type'). <p>This key is optional.</p> <p>Default: Your temp directory as determined by File::Spec.</p> <p>See &quot;Specifying Session Options&quot; for details.</p> </dd> 
<dt>o file_name =&gt; $string_containing_%s</dt> 
<dd>Specifies the syntax for the names of session files, when each session is stored in a separate file (by using 'driver:File ...' as the first component of the 'type'). <p>This key is optional.</p> <p>Default: 'cgisess_%s', where the %s is replaced at run-time by the session id.</p> <p>The directory in which these files are stored is specified by the 'directory' option above.</p> <p>See &quot;Specifying Session Options&quot; for details.</p> </dd> 
<dt>o host =&gt; $string</dt> 
<dd>Specifies a host, typically for use with a data_source referring to MySQL. <p>This key is optional.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o id =&gt; $string</dt> 
<dd>Specifies an id to retrieve from storage. <p>This key is optional.</p> <p>Default: 0.</p> <p>Note: If you do not provide an id here, the module calls &quot;<b>user_id()</b>&quot; to determine whether or not an id is available from a cookie or a form field.</p> <p>This complex topic is discussed in the section &quot;Specifying an Id&quot;.</p> </dd> 
<dt>o id_col_name =&gt; $string</dt> 
<dd>Specifies the name of the column holding the session id, in the session table. <p>This key is optional.</p> <p>Default: 'id'.</p> </dd> 
<dt>o id_base =&gt; $integer</dt> 
<dd>Specifies the base from which to start ids when using the '... id:AutoIncrement ...' component in the 'type'. <p>Note: The first id returned by Data::Session::ID::AutoIncrement will be id_base + id_step. So, if id_base is 1000 and id_step is 10, then the lowest id will be 1010.</p> <p>This key is optional.</p> <p>Default: 0.</p> </dd> 
<dt>o id_file =&gt; $file_path_and_name</dt> 
<dd>Specifies the file path and name in which to store the last used id, as calculated from &quot;id_base + id_step&quot;, when using the '... id:AutoIncrement ...' component in the 'type'. <p>This value must contain a path because the 'directory' option above is only used for session files (when using Data::Session::Driver::File).</p> <p>This key is optional.</p> <p>Default: File::Spec -&gt; catdir(File::Spec -&gt; tmpdir, 'data.session.id').</p> </dd> 
<dt>o id_step =&gt; $integer</dt> 
<dd>Specifies the step size between ids when using the '... id:AutoIncrement ...' component of the 'type'. <p>This key is optional.</p> <p>Default: 1.</p> </dd> 
<dt>o name =&gt; $string</dt> 
<dd>Specifies the name of the cookie or form field which holds the session id. <p>This key is optional.</p> <p>Default: 'CGISESSID'.</p> <p>Usage of 'name' is discussed in the sections &quot;Specifying an Id&quot; and &quot;<b>user_id()</b>&quot;.</p> </dd> 
<dt>o no_flock =&gt; $boolean</dt> 
<dd>Specifies (no_flock =&gt; 1) to not use <b>flock()</b> to obtain a lock on a session file before processing it, or (no_flock =&gt; 0) to use <b>flock()</b>. <p>This key is optional.</p> <p>Default: 0.</p> <p>This value is used in these cases:</p> </dd>
</dl> <dl> 
<dt>o type =&gt; 'driver:File ...'</dt> 
 
<dt>o type =&gt; '... id:AutoIncrement ...'</dt> 

</dl> 
<dl> 
<dt>o no_follow =&gt; $boolean</dt> 
<dd>Influences the mode to use when calling <b>sysopen()</b> on session files. <p>'Influences' means the value is bit-wise ored with O_RDWR for reading and with O_WRONLY for writing.</p> <p>This key is optional.</p> <p>Default: eval { O_NOFOLLOW } || 0.</p> <p>This value is used in this case:</p> </dd>
</dl> <dl> 
<dt>o type =&gt; 'driver:File ...'</dt> 

</dl> 
<dl> 
<dt>o password =&gt; $string</dt> 
<dd>Specifies a value to use as the 3rd parameter in the call to DBI's <b>connect()</b> method. <p>This key is optional. It is only used if you do not supply a value for the 'dbh' key.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o pg_bytea =&gt; $boolean</dt> 
<dd>Specifies that you're using a Postgres-specific column type of 'bytea' to hold the session data, in the session table. <p>This key is optional, but see the section, &quot;Combinations of Options&quot; for how it interacts with the pg_text key.</p> <p>Default: 0.</p> <p>Warning: Columns of type bytea can hold null characters (\x00), whereas columns of type text cannot.</p> </dd> 
<dt>o pg_text =&gt; $boolean</dt> 
<dd>Specifies that you're using a Postgres-specific column type of 'text' to hold the session data, in the session table. <p>This key is optional, but see the section, &quot;Combinations of Options&quot; for how it interacts with the pg_bytea key.</p> <p>Default: 0.</p> <p>Warning: Columns of type bytea can hold null characters (\x00), whereas columns of type text cannot.</p> </dd> 
<dt>o port =&gt; $string</dt> 
<dd>Specifies a port, typically for use with a data_source referring to MySQL. <p>This key is optional.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o query =&gt; $q</dt> 
<dd>Specifies the query object. <p>If not specified, the next option - 'query_class' - will be used to create a query object.</p> <p>Either way, the object will be accessible via the $session -&gt; <b>query()</b> method.</p> <p>This key is optional.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o query_class =&gt; $class_name</dt> 
<dd>Specifies the class of query object to create if a value is not provided for the 'query' option. <p>This key is optional.</p> <p>Default: 'CGI'.</p> </dd> 
<dt>o socket =&gt; $string</dt> 
<dd>Specifies a socket, typically for use with a data_source referring to MySQL. <p>The reason this key is called socket and not mysql_socket is in case other drivers permit a socket option.</p> <p>This key is optional.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o table_name =&gt; $string</dt> 
<dd>Specifies the name of the table holding the session data. <p>This key is optional.</p> <p>Default: 'sessions'.</p> </dd> 
<dt>o type =&gt; $string</dt> 
<dd>Specifies the type of Data::Session object you wish to create. <p>This key is optional.</p> <p>Default: 'driver:File;id:MD5;serialize:DataDumper'.</p> <p>This complex topic is discussed in the section &quot;Specifying Session Options&quot;.</p> </dd> 
<dt>o umask =&gt; $octal_number</dt> 
<dd>Specifies the mode to use when calling <b>sysopen()</b> on session files. <p>This value is used in these cases:</p> </dd>
</dl> <dl> 
<dt>o type =&gt; 'driver:File ...'</dt> 
 
<dt>o type =&gt; '... id:AutoIncrement ...'</dt> 

</dl> <p>Default: 0660 (octal).</p> <dl> 
<dt>o username =&gt; $string</dt> 
<dd>Specifies a value to use as the 2nd parameter in the call to DBI's <b>connect()</b> method. <p>This key is optional. It is only used if you do not supply a value for the 'dbh' key.</p> <p>Default: '' (the empty string).</p> </dd> 
<dt>o verbose =&gt; $integer</dt> 
<dd>Print to STDERR more or less information. <p>Typical values are 0, 1 and 2.</p> <p>This key is optional.</p> <p>Default: 0, meaings nothing is printed.</p> <p>See &quot;dump([$heading])&quot; for what happens when verbose is 2.</p> </dd>
</dl>
<p><i>Specifying Session Options</i></p>
<p>See also &quot;Case-sensitive Options&quot;.</p>
<p>The default 'type' string is 'driver:File;id:MD5;serialize:DataDumper'. It consists of 3 optional components separated by semi-colons.</p>
<p>Each of those 3 components consists of 2 fields (a key and a value) separated by a colon.</p>
<p>The keys:</p>
<dl> 
<dt>o driver</dt> 
<dd>This specifies what type of persistent storage you wish to use for session data. <p>Values for 'driver':</p> </dd>
</dl> <dl> 
<dt>o BerkeleyDB</dt> 
<dd>Use BerkeleyDB for storage. In this case, you must pass an object of type BerkeleyDB to <b>new()</b> as the value of the 'cache' option. <p>See Data::Session::Driver::BerkeleyDB.</p> </dd> 
<dt>o File</dt> 
<dd>The default, 'File', says sessions are each stored in a separate file. <p>The directory for these files is specified with the 'directory' option to <b>new()</b>.</p> <p>If a directory is not specified in that way, File::Spec is used to find your temp directory.</p> <p>The names of the session files are generated from the 'file_name' option to <b>new()</b>.</p> <p>The default file name (pattern) is 'cgisess_%s', where the %s is replaced by the session id.</p> <p>See Data::Session::Driver::File.</p> </dd> 
<dt>o Memcached</dt> 
<dd>Use &quot;memcached&quot; for storage. In this case, you must pass an object of type Cache::Memcached to <b>new()</b> as the value of the 'cache' option. <p>See Data::Session::Driver::Memcached.</p> </dd> 
<dt>o mysql</dt> 
<dd>This says each session is stored in a separate row of a database table using the DBD::mysql database server. <p>These rows have a unique primary id equal to the session id.</p> <p>See Data::Session::Driver::mysql.</p> </dd> 
<dt>o ODBC</dt> 
<dd>This says each session is stored in a separate row of a database table using the DBD::ODBC database connector. <p>These rows have a unique primary id equal to the session id.</p> <p>See Data::Session::Driver::ODBC.</p> </dd> 
<dt>o Oracle</dt> 
<dd>This says each session is stored in a separate row of a database table using the DBD::Oracle database server. <p>These rows have a unique primary id equal to the session id.</p> <p>See Data::Session::Driver::Oracle.</p> </dd> 
<dt>o Pg</dt> 
<dd>This says each session is stored in a separate row of a database table using the DBD::Pg database server. <p>These rows have a unique primary id equal to the session id.</p> <p>See Data::Session::Driver::Pg.</p> </dd> 
<dt>o SQLite</dt> 
<dd>This says each session is stored in a separate row of a database table using the SQLite database server. <p>These rows have a unique primary id equal to the session id.</p> <p>The advantage of SQLite is that a client <i>and server</i> are shipped with all recent versions of Perl.</p> <p>See Data::Session::Driver::SQLite.</p> </dd>
</dl> 
<dl> 
<dt>o id</dt> 
<dd>This specifies what type of id generator you wish to use. <p>Values for 'id':</p> </dd>
</dl> <dl> 
<dt>o AutoIncrement</dt> 
<dd>This says ids are generated starting from a value specified with the 'id_base' option to <b>new()</b>, and the last-used id is stored in the file name given by the 'id_file' option to <b>new()</b>. <p>This file name must include a path, since the 'directory' option to <b>new()</b> is <i>not</i> used here.</p> <p>When a new id is required, the value in the file is incremented by the value of the 'id_step' option to <b>new()</b>, with the new value both written back to the file and returned as the new session id.</p> <p>The default value of id_base is 0, and the default value of id_step is 1. Together, the first id available as a session id is id_base + id_step = 1.</p> <p>The sequence starts when the module cannot find the given file, or when its contents are not numeric.</p> <p>See Data::Session::ID::AutoIncrement.</p> </dd> 
<dt>o MD5</dt> 
<dd>The default, 'MD5', says ids are to be generated by Digest::MD5. <p>See Data::Session::ID::MD5.</p> </dd> 
<dt>o SHA1</dt> 
<dd>This says ids are to be generated by Digest::SHA, using a digest algorithm of 1. <p>See Data::Session::ID::SHA1.</p> </dd> 
<dt>o SHA256</dt> 
<dd>This says ids are to be generated by Digest::SHA, using a digest algorithm of 256. <p>See Data::Session::ID::SHA256.</p> </dd> 
<dt>o SHA512</dt> 
<dd>This says ids are to be generated by Digest::SHA, using a digest algorithm of 512. <p>See Data::Session::ID::SHA512.</p> </dd> 
<dt>o Static</dt> 
<dd>This says that the id passed in to <b>new()</b>, as the value of the 'id' option, will be used as the session id for every session. <p>Of course, this id must have a true value. Data::Session dies on all values Perl regards as false.</p> <p>See Data::Session::ID::Static.</p> </dd> 
<dt>o UUID16</dt> 
<dd>This says ids are to be generated by Data::UUID, to generate a 16 byte long binary UUID. <p>See Data::Session::ID::UUID16.</p> </dd> 
<dt>o UUID34</dt> 
<dd>This says ids are to be generated by Data::UUID, to generate a 34 byte long string UUID. <p>See Data::Session::ID::UUID34.</p> </dd> 
<dt>o UUID36</dt> 
<dd>This says ids are to be generated by Data::UUID, to generate a 36 byte long string UUID. <p>See Data::Session::ID::UUID36.</p> </dd> 
<dt>o UUID64</dt> 
<dd>This says ids are to be generated by Data::UUID, to generate a 24 (sic) byte long, base-64 encoded, UUID. <p>See Data::Session::ID::UUID64.</p> </dd>
</dl> <p>See scripts/digest.pl which prints the length of each type of digest.</p> <dl> 
<dt>o serialize</dt> 
<dd>The specifies what type of mechanism you wish to use to convert the in-memory session data into a form appropriate for your chosen storage type. <p>Values for 'serialize':</p> </dd>
</dl> <dl> 
<dt>o DataDumper</dt> 
<dd>Use Data::Dumper to freeze/thaw sessions. <p>See Data::Session::Serialize::DataDumper.</p> </dd> 
<dt>o FreezeThaw</dt> 
<dd>Use FreezeThaw to freeze/thaw sessions. <p>See Data::Session::Serialize::FreezeThaw.</p> </dd> 
<dt>o JSON</dt> 
<dd>Use JSON to freeze/thaw sessions. <p>See Data::Session::Serialize::JSON.</p> </dd> 
<dt>o Storable</dt> 
<dd>Use Storable to freeze/thaw sessions. <p>See Data::Session::Serialize::Storable.</p> <p>Warning: Storable should be avoided until this problem is fixed: &lt;http://rt.cpan.org/Public/Bug/Display.html?id=36087&gt;.</p> </dd> 
<dt>o YAML</dt> 
<dd>Use YAML::Tiny to freeze/thaw sessions. <p>See Data::Session::Serialize::YAML.</p> </dd>
</dl> 
<p><i>Case-sensitive Options</i></p>
<p>Just to emphasize: The names of drivers, etc follow the DBD::* (or similar) style of case-sensitivity.</p>
<p>The following classes for drivers, id generators and serializers, are shipped with this package.</p>
<p>Drivers:</p>
<dl> 
<dt>o Data::Session::Driver::BerkeleyDB</dt> 
<dd>This name comes from BerkeleyDB. <p>And yes, the module uses BerkeleyDB and not DB_File.</p> </dd> 
<dt>o Data::Session::Driver::File</dt> 
 
<dt>o Data::Session::Driver::Memcached</dt> 
<dd>This name comes from Cache::Memcached even though the external program you run is called memcached.</dd> 
<dt>o Data::Session::Driver::mysql</dt> 
 
<dt>o Data::Session::Driver::ODBC</dt> 
 
<dt>o Data::Session::Driver::Oracle</dt> 
 
<dt>o Data::Session::Driver::Pg</dt> 
 
<dt>o Data::Session::Driver::SQLite</dt> 

</dl>
<p>ID generators:</p>
<dl> 
<dt>o Data::Session::ID::AutoIncrement</dt> 
 
<dt>o Data::Session::ID::MD5</dt> 
 
<dt>o Data::Session::ID::SHA1</dt> 
 
<dt>o Data::Session::ID::SHA256</dt> 
 
<dt>o Data::Session::ID::SHA512</dt> 
 
<dt>o Data::Session::ID::Static</dt> 
 
<dt>o Data::Session::ID::UUID16</dt> 
 
<dt>o Data::Session::ID::UUID34</dt> 
 
<dt>o Data::Session::ID::UUID36</dt> 
 
<dt>o Data::Session::ID::UUID64</dt> 

</dl>
<p>Serializers:</p>
<dl> 
<dt>o Data::Session::Serialize::DataDumper</dt> 
 
<dt>o Data::Session::Serialize::FreezeThaw</dt> 
 
<dt>o Data::Session::Serialize::JSON</dt> 
 
<dt>o Data::Session::Serialize::Storable</dt> 
<dd>Warning: Storable should be avoided until this problem is fixed: &lt;http://rt.cpan.org/Public/Bug/Display.html?id=36087&gt;</dd> 
<dt>o Data::Session::Serialize::YAML</dt> 

</dl>
<p><i>Specifying an Id</i></p>
<p>&quot;<b>user_id()</b>&quot; is called to determine if an id is available from a cookie or a form field.</p>
<p>There are several cases to consider:</p>
<dl> 
<dt>o You specify an id which exists in storage</dt> 
<dd>You can check this with the call $session -&gt; is_new, which will return 0. <p>$session -&gt; id will return the old id.</p> </dd> 
<dt>o You do not specify an id</dt> 
<dd>The module generates a new session and a new id. <p>You can check this with the call $session -&gt; is_new, which will return 1.</p> <p>$session -&gt; id will return the new id.</p> </dd> 
<dt>o You specify an id which does not exist in storage</dt> 
<dd>You can check this with the call $session -&gt; is_new, which will return 1. <p>$session -&gt; id will return the old id.</p> </dd>
</dl>
<p>So, how to tell the difference between the last 2 cases? Like this:</p>

<pre>        if ($session -&gt; id == $session -&gt; user_id)
        {
                # New session using user-supplied id.
        }
        else
        {
                # New session with new id.
        }
</pre>
<p><i>Combinations of Options</i></p>
<p>See also &quot;Specifying Session Options&quot;, for options-related combinations.</p>
<dl> 
<dt>o dbh</dt> 
<dd>If you don't specify a value for the 'dbh' key, this module must create a database handle in those cases when you specify a database driver of some sort in the value for 'type'. <p>To create that handle, we needs a value for 'data_source', and that in turn may require values for 'username' and 'password'.</p> <p>When using SQLite, just specify a value for 'data_source'. The default values for 'username' and 'password' - empty strings - will work.</p> </dd> 
<dt>o file_name and id_file</dt> 
<dd>When using new(type =&gt; 'driver:File;id:AutoIncrement;...'), then file_name is ignored and id_file is used. <p>If id_file is not supplied, it defaults to File::Spec -&gt; catdir(File::Spec -&gt; tmpdir, 'data.session.id').</p> <p>When using new(type =&gt; 'driver:File;id:&lt;Not AutoIncrement&gt;;...'), then id_file is ignored and file_name is used.</p> <p>If file_name is not supplied, it defaults to 'cgisess_%s'. Note the mandatory %s.</p> </dd> 
<dt>o pg_bytea and pg_text</dt> 
<dd>If you set 'pg_bytea' to 1, then 'pg_text' will be set to 0. <p>If you set 'pg_text' to 1, then 'pg_bytea' will be set to 0.</p> <p>If you set them both to 0 (i.e. the default), then 'pg_bytea' will be set to 1.</p> <p>If you set them both to 1, 'pg_bytea' will be left as 1 and 'pg_text' will be set to 0.</p> <p>This choice was made because you really should be using a column type of 'bytea' for a_session in the sessions table, since the type 'text' does not handle null (\x00) characters.</p> </dd>
</dl> <h3>atime([$atime])</h3>
<p>The [] indicates an optional parameter.</p>
<p>Returns the last access time of the session.</p>
<p>By default, the value comes from calling Perl's <b>time()</b> function, or you may pass in a time, which is then used to set the last access time of the session.</p>
<p>This latter alternative is used by &quot;<b>load_session()</b>&quot;.</p>
<p>See also &quot;<b>ctime()</b>&quot;, &quot;<b>etime()</b>&quot; and &quot;<b>ptime()</b>&quot;.</p> <h3><b>check_expiry()</b></h3>
<p>Checks that there is an expiry time set for the session, and, if (atime + etime) &lt; <b>time()</b>:</p>
<dl> 
<dt>o Deletes the session</dt> 
<dd>See &quot;<b>delete()</b>&quot; for precisely what this means.</dd> 
<dt>o Sets the expired flag</dt> 
<dd>See &quot;<b>expired()</b>&quot;.</dd>
</dl>
<p>This is used when the session is loaded, when you call &quot;http_header([@arg])&quot;, and by scripts/expire.pl.</p> <h3>clear([$name])</h3>
<p>The [] indicates an optional parameter.</p>
<p>Returns 1.</p>
<p>Specifies that you wish to delete parameters stored in the session, i.e. stored by previous calls to <b>param()</b>.</p>
<p>$name is a parameter name or an arrayref of parameter names.</p>
<p>If $name is not specified, it is set to the list of all unreserved keys (parameter names) in the session.</p>
<p>See &quot;param([@arg])&quot; for details.</p> <h3>cookie([@arg])</h3>
<p>The [] indicates an optional parameter.</p>
<p>Returns a cookie, or '' (the empty string) if the query object does not have a <b>cookie()</b> method.</p>
<p>Use the @arg parameter to pass any extra parameters to the query object's <b>cookie()</b> method.</p>
<p>Warning: Parameters which are handled by Data::Session, and hence should <i>not</i> be passed in, are:</p>
<dl> 
<dt>o -expires</dt> 
 
<dt>o -name</dt> 
 
<dt>o -value</dt> 

</dl>
<p>See &quot;http_header([@arg])&quot; and scripts/cookie.pl.</p> <h3><b>ctime()</b></h3>
<p>Returns the creation time of the session.</p>
<p>The value comes from calling Perl's <b>time()</b> function when the session was created.</p>
<p>This is not the creation time of the session <i>object</i>, except for new sessions.</p>
<p>See also &quot;<b>atime()</b>&quot;, &quot;<b>etime()</b>&quot; and &quot;<b>ptime()</b>&quot;.</p> <h3><b>delete()</b></h3>
<p>Returns the result of calling the driver's <b>remove()</b> method.</p>
<p>Specifies that you want to delete the session. Here's what it does:</p>
<dl> 
<dt>o Immediately deletes the session from storage</dt> 
 
<dt>o Calls <b>clear()</b></dt> 
<dd>This deletes all non-reserved parameters from the session object, and marks it as modified.</dd> 
<dt>o Marks the session object as deleted</dt> 

</dl>
<p>The latter step means that when (or if) the session object goes out of scope, it will not be flushed to storage.</p>
<p>Likewise, if you call <b>flush()</b>, the call will be ignored.</p>
<p>Nevertheless, the session object is still fully functional - it just can't be saved or retrieved.</p>
<p>See also &quot;<b>deleted()</b>&quot; and &quot;expire([@arg])&quot;.</p> <h3><b>deleted()</b></h3>
<p>Returns a Boolean (0/1) indicating whether or not the session has been deleted.</p>
<p>See also &quot;<b>delete()</b>&quot; and &quot;expire([@arg])&quot;.</p> <h3>dump([$heading])</h3>
<p>The [] indicates an optional parameter.</p>
<p>Dumps the session's contents to STDERR, with a prefix of '# '.</p>
<p>The $heading, if any, is written first, on a line by itself, with the same prefix.</p>
<p>This is especially useful for testing, since it fits in with the Test::More method <b>diag()</b>.</p>
<p>When verbose is 2, dump is called at these times:</p>
<dl> 
<dt>o When a session is flushed</dt> 
 
<dt>o As soon as a session is loaded</dt> 
 
<dt>o As soon as expiry is checked on a just-loaded session</dt> 
 
<dt>o As soon as parameter expiry is checked on a just-loaded session</dt> 

</dl> <h3><b>etime()</b></h3>
<p>Returns the expiry time of the session.</p>
<p>This is the same as calling $session -&gt; <b>expiry()</b>. In fact, this just calls $session -&gt; etime.</p>
<p>See also &quot;<b>atime()</b>&quot;, &quot;<b>ctime()</b>&quot; and &quot;<b>ptime()</b>&quot;.</p> <h3>expire([@arg])</h3>
<p>The [] indicates an optional parameter.</p>
<p>Specifies that you wish to set or retrieve the session's expiry time, or set the expiry times of session parameters.</p>
<p>Integer time values ($time below) are assumed to be seconds. The value may be positive or 0 or negative.</p>
<p>These expiry times are relative to the session's last access time, not the session's creation time.</p>
<p>In all cases, a time of 0 disables expiry.</p>
<p>This affects users of Cache::Memcached. See below and Data::Session::Driver::Memcached.</p>
<p>When a session expires, it is deleted from storage. See &quot;<b>delete()</b>&quot; for details.</p>
<p>The test for whether or not a session has expired only takes place when a session is loaded from storage.</p>
<p>When a session parameter expires, it is deleted from the session object. See &quot;clear([$name])&quot; for details.</p>
<p>The test for whether or not a session parameter has expired only takes place when a session is loaded from storage.</p>
<dl> 
<dt>o $session -&gt; <b>expire()</b></dt> 
<dd>Use $session -&gt; <b>expire()</b> to return the session's expiry time. This just calls $session -&gt; etime. <p>The default expiry time is 0, meaning the session will never expire. Likewise, by default, session parameters never expire.</p> </dd> 
<dt>o $session -&gt; expire($time)</dt> 
<dd>Use $session -&gt; expire($time) to set the session's expiry time. <p>Use these suffixes to change the interpretation of the integer you specify:</p>  <pre>        +-----------+---------------+
        |   Suffix  |   Meaning     |
        +-----------+---------------+
        |     s     |   Second      |
        |     m     |   Minute      |
        |     h     |   Hour        |
        |     d     |   Day         |
        |     w     |   Week        |
        |     M     |   Month       |
        |     y     |   Year        |
        +-----------+---------------+
    </pre> <p>Hence $session -&gt; expire('2h') means expire the session in 2 hours.</p> <p>expire($time) calls validate_time($time) to perform the conversion from '2h' to seconds, so &quot;validate_time($time)&quot; is available to you too.</p> <p>If setting a time like this, expire($time) returns 1.</p> <p>Note: The time set here is passed as the 3rd parameter to the storage driver's <b>store()</b> method (for all types of storage), and from there as the 3rd parameter to the <b>set()</b> method of Cache::Memcached. Of course, this doesn't happen immediately - it only happens when the session is saved.</p> </dd> 
<dt>o $session -&gt; expire($key_1 =&gt; $time_1[, $key_2 =&gt; $time_2...])</dt> 
<dd>Use $session -&gt; expire($key_1 =&gt; $time_1[, $key_2 =&gt; $time_2...]) to set the expiry times of session parameters.</dd>
</dl>
<p>Special cases:</p>
<dl> 
<dt>o To expire the session immediately, call <b>delete()</b></dt> 
 
<dt>o To expire a session parameter immediately, call clear($key)</dt> 

</dl>
<p>See also &quot;<b>atime()</b>&quot;, &quot;<b>ctime()</b>&quot;, &quot;<b>etime()</b>&quot;, &quot;<b>delete()</b>&quot; and &quot;<b>deleted()</b>&quot;.</p> <h3><b>expired()</b></h3>
<p>Returns a Boolean (0/1) indicating whether or not the session has expired.</p>
<p>See &quot;<b>delete()</b>&quot;.</p> <h3><b>flush()</b></h3>
<p>Returns 1.</p>
<p>Specifies that you want the session object immediately written to storage.</p>
<p>If you have previously called <b>delete()</b>, the call to <b>flush()</b> is ignored.</p>
<p>If the object has not been modified, the call to <b>flush()</b> is ignored.</p>
<p>Warning: With persistent environments, you object may never go out of scope that way you think it does.See &quot;Trouble with Exiting&quot; for details.</p>
<p>These reserved session parameters are included in what's written to storage:</p>
<dl> 
<dt>o _SESSION_ATIME</dt> 
<dd>The session's last access time.</dd> 
<dt>o _SESSION_CTIME</dt> 
<dd>The session's creation time.</dd> 
<dt>o _SESSION_ETIME</dt> 
<dd>The session's expiry time. <p>A time of 0 means there is no expiry time.</p> <p>This affect users of Cache::Memcached. See &quot;expire([@arg])&quot; and Data::Session::Driver::Memcached.</p> </dd> 
<dt>o _SESSION_ID</dt> 
<dd>The session's id.</dd> 
<dt>o _SESSION_PTIME</dt> 
<dd>A hashref of session parameter expiry times.</dd>
</dl> <h3>http_header([@arg])</h3>
<p>The [] indicate an optional parameter.</p>
<p>Returns a HTTP header. This means it does <i>not</i> print the header. You have to do that, when appropriate.</p>
<p>Unlike CGI::Session, Data::Session does <i>not</i> force the document type to be 'text/html'.</p>
<p>You must pass in a document type to <b>http_header()</b>, as &quot;$session -&gt; http_header('-type' =&gt; 'text/html')&quot;, or use the query object's default.</p>
<p>Both CGI and CGI::Simple default to 'text/html'.</p>
<p>Data::Session handles the case where the query object does not have a <b>cookie()</b> method, by calling $session -&gt; <b>cookie()</b> to generate either a cookie, or '' (the empty string).</p>
<p>The @arg parameter, if any, is passed to the query object's <b>header()</b> method, after the cookie parameter, if any.</p> <h3><b>id()</b></h3>
<p>Returns the id of the session.</p> <h3><b>is_new()</b></h3>
<p>Returns a Boolean (0/1).</p>
<p>Specifies you want to know if the session object was created from scratch (1) or was retrieved from storage (0).</p> <h3>load_param([$q][, $name])</h3>
<p>The [] indicate optional parameters.</p>
<p>Returns $q.</p>
<p>Loads (copies) all non-reserved parameters from the session object into the query object.</p>
<p>&quot;save_param([$q][, $name])&quot; performs the opposite operation.</p>
<p>$q is a query object, and $name is a parameter name or an arrayref of names.</p>
<p>If the query object is not specified, generates one by calling $session -&gt; load_query_class, and stores it in the internal 'query' attribute.</p>
<p>If you don't provide $q, use undef, don't just omit the parameter.</p>
<p>If $name is specified, only the session parameters named in the arrayref are processed.</p>
<p>If $name is not specified, copies all parameters belonging to the query object.</p> <h3><b>load_query_class()</b></h3>
<p>Returns the query object.</p>
<p>This calls $session -&gt; query_class -&gt; new if the session object's query object is not defined.</p> <h3><b>load_session()</b></h3>
<p>Returns a session.</p>
<p>Note: This method does not take any parameters, and hence does not function in the same way as load(...) in CGI::Session.</p>
<p>Algorithm:</p>
<dl> 
<dt>o If <b>user_id()</b> returns a session id, try to load that session</dt> 
<dd>If that succeeds, return the session. <p>If it fails, generate a new session, and return it.</p> <p>You can call <b>is_new()</b> to tell the difference between these 2 cases.</p> </dd> 
<dt>o If <b>user_id()</b> returns 0, generate a new session, and return it</dt> 

</dl> <h3><b>modified()</b></h3>
<p>Returns a Boolean (0/1) indicating whether or not the session's parameters have been modified.</p>
<p>However, changing a value from one form of not-defined, e.g. undef, to another form of not-defined, e.g. 0, is ignored, meaning the modified flag is not set. In such cases, you could set the flag yourself.</p>
<p>Note: Loading a session from storage changes the session's last access time, which means the session has been modified.</p>
<p>If you wish to stop the session being written to storage, without deleting it, you can reset the modified flag with $session -&gt; <b>modified</b>(0).</p> <h3>param([@arg])</h3>
<p>The [] indicates an optional parameter.</p>
<p>Specifies that you wish to retrieve data stored in the session, or you wish to store data in the session.</p>
<p>Data is stored in the session object as in a hash, via a set of $key =&gt; $value relationships.</p>
<p>Use $session -&gt; param($key_1 =&gt; $value_1[, $key_2 =&gt; $value_2...]) to store data in the session.</p>
<p>If storing data, <b>param()</b> returns 1.</p>
<p>The values stored in the session may be undef.</p>
<p>Note: If the value being stored is the same as the pre-existing value, the value in the session is not updated, which means the last access time does not change.</p>
<p>Use $session -&gt; <b>param()</b> to return a sorted list of all keys.</p>
<p>That call returns a list of the keys you have previously stored in the session.</p>
<p>Use $session -&gt; param('key') to return the value associated with the given key.</p>
<p>See also &quot;clear([$name])&quot;.</p> <h3><b>ptime()</b></h3>
<p>Returns the hashref of session parameter expiry times.</p>
<p>Keys are parameter names and values are expiry times in seconds.</p>
<p>These expiry times are set by calling &quot;expire([@arg])&quot;.</p>
<p>See also &quot;<b>atime()</b>&quot;, &quot;<b>ctime()</b>&quot; and &quot;<b>etime()</b>&quot;.</p> <h3>save_param([$q][, $name])</h3>
<p>The [] indicate optional parameters.</p>
<p>Returns 1.</p>
<p>Loads (copies) all non-reserved parameters from the query object into the session object.</p>
<p>&quot;load_param([$q][, $name])&quot; performs the opposite operation.</p>
<p>$q is a query object, and $name is a parameter name or an arrayref of names.</p>
<p>If the query object is not specified, generates one by calling $session -&gt; load_query_class, and stores it in the internal 'query' attribute. This means you can retrieve it with $session -&gt; query.</p>
<p>If you don't provide $q, use undef, don't just omit the parameter.</p>
<p>If $name is specified, only the session parameters named in the arrayref are processed.</p>
<p>If $name is not specified, copies all parameters.</p> <h3>traverse($sub)</h3>
<p>Returns 1.</p>
<p>Specifies that you want the $sub called for each session id found in storage, with one (1) id as the only parameter in each call.</p>
<p>Note: traverse($sub) does not load the sessions, and hence has no effect on the session's last access time.</p>
<p>See scripts/expire.pl.</p> <h3><b>user_id()</b></h3>
<p>Returns either a session id, or 0.</p>
<p>Algorithm:</p>
<dl> 
<dt>o If $session -&gt; <b>id()</b> returns a true value, return that</dt> 
<dd>E.g. The user supplied one in $session -&gt; new(id =&gt; $id). <p>Return this id.</p> </dd> 
<dt>o Try to recover an id from the cookie object or the query object.</dt> 
<dd>If the query object supports the cookie method, call $self -&gt; query -&gt; cookie and (if that doesn't find an id), $self -&gt; query -&gt; param. <p>If the query object does not support the cookie method, just call $self -&gt; query -&gt; param.</p> <p>Return any id found, or 0.</p> <p>Note: The name of the cookie, and the name of the CGI form field, is passed to <b>new()</b> by the 'name' option.</p> </dd>
</dl> <h3><b>validate_options()</b></h3>
<p>Cross-check a few things.</p>
<p>E.g. When using type =&gt; '... id:Static ...', you must supply a (true) id to new(id =&gt; ...').</p> <h3>validate_time($time)</h3>
<p>Dies for an invalid time string, or returns the number of seconds corresponding to $time, which may be positive or negative.</p>
<p>See &quot;expire([@arg])&quot; for details on the time string format.</p> <h2>Test Code</h2>
<p>t/basic.ini and t/bulk.ini contain DSNs for BerkeleyDB, File, Memcache, MySQL, Pg and SQLite. Actually, they're the same file, just with different DSNs activated.</p>
<p>So, you can use t/basic.t to run minimal tests (with only File and SQLite activated) like this:</p>

<pre>        perl -Ilib t/basic.t
</pre>
<p>or you can edit t/bulk.ini as desired, and pass it in like this:</p>

<pre>        perl -Ilib t/basic.t t/bulk.ini
</pre>
<p>Simple instructions for installing BerkeleyDB (Oracle and Perl) are in Data::Session::Driver::Berkeley.</p>
<p>Simple instructions for installing Cache::Memcached and memcached are in Data::Session::Driver::Memcached.</p> <h2>FAQ</h2> <h3>Guidelines re Sources of Confusion</h3>
<p>This section discusses various issues which confront beginners:</p>
<dl> 
<dt>o 1: Both Data::Session and CGI::Snapp have a <i></i><b><i>param()</i></b><i></i> method</dt> 
<dd>Let's say your CGI script sub-classes CGI::Application or it's successor CGI::Snapp. <p>Then inside your sub-class's methods, this works:</p>  <pre>        $self -&gt; param(a_key =&gt; 'a_value');
        Time passes...
        my($value) = $self -&gt; param('a_key');
    </pre> <p>because those 2 modules each implement a method called <i></i><b><i>param()</i></b><i></i>. Basically, you're storing a value (via 'param') inside $self.</p> <p>But when you store an object of type Data::Session using <i></i><b><i>param()</i></b><i></i>, it looks like this:</p>  <pre>        $self -&gt; param(session =&gt; Data::Session -&gt; new(...) );
    </pre> <p>Now, Data::Session itself <i>also</i> implements a method called <i></i><b><i>param()</i></b><i></i>. So, to store something in the session (but not in $self), you must do:</p>  <pre>        $self -&gt; param('session') -&gt; param(a_key =&gt; 'a_value');
        Time passes...
        my($value) = $self -&gt; param('session') -&gt; param('a_key');
    </pre> <p>It should be obvious that confusion can arise here because the 2 objects represented by $self and $self -&gt; param('session') both have <i></i><b><i>param()</i></b><i></i> methods.</p> </dd> 
<dt>o 2: How exactly should a CGI script save a session?</dt> 
<dd>The first example in the Synopsis shows a very simple CGI script doing the right thing by calling <i></i><b><i>flush()</i></b><i></i> just before it exits. <p>Alternately, if you sub-class CGI::Snapp, the call to <i></i><b><i>flush()</i></b><i></i> is best placed in your <i></i><b><i>teardown()</i></b><i></i> method, which is where you override &quot;<b>teardown()</b>&quot; in CGI::Snapp. The point here is that your <i></i><b><i>teardown()</i></b><i></i> is called automatically at the end of each run mode.</p> <p>This important matter is also discussed in &quot;General Questions&quot; below.</p> </dd> 
<dt>o 3: Storing array and hashes</dt> 
<dd>Put simply: Don't do that! <p>This will fail:</p>  <pre>        $self -&gt; param('session') -&gt; param(my_hash =&gt; %my_hash);
        Time passes...
        my(%my_hash) = $self -&gt; param('session') -&gt; param('my_hash');
    </pre> <p>Likewise for an array instead of a hash.</p> <p>But why? Because the part 'param(my_hash =&gt; %my_hash)' is basically assigning a list (%my_hash) to a scalar (my_hash). Hence, only 1 element of the list (the 'first' key in some unknown order) will be assigned.</p> <p>So, when you try to restore the hash with 'my(%my_hash) ...', all you'll get back is a scalar, which will generate the classic error message 'Odd number of elements in hash assignment...'.</p> <p>The solution is to use arrayrefs and hashrefs:</p>  <pre>        $self -&gt; param('session') -&gt; param(my_hash =&gt; {%my_hash});
        Time passes...
        my(%my_hash) = %{$self -&gt; param('session') -&gt; param('my_hash')};
    </pre> <p>Likewise for an array:</p>  <pre>        $self -&gt; param('session') -&gt; param(my_ara =&gt; [@my_ara]);
        Time passes...
        my(@my_ara) = @{$self -&gt; param('session') -&gt; param('my_ara')};
    </pre> </dd>
</dl> <h3>General Questions</h3>
<dl> 
<dt>o My sessions are not getting written to disk!</dt> 
<dd>This is because you haven't stored anything in them. You're probably thinking sessions are saved just because they exist. <p>Actually, sessions are only saved if they have at least 1 parameter set. The session id and access/etc times are not enough to trigger saving.</p> <p>Just do something like $session -&gt; param(ok =&gt; 1); if you want a session saved just to indicate it exists. Code like this sets the modified flag on the session, so that <b>flush()</b> actually does the save.</p> <p>Also, see &quot;Trouble with Exiting&quot;, below, to understand why <b>flush()</b> must be called explicitly in persistent environments.</p> </dd> 
<dt>o Why don't the test scripts use Test::Database?</dt> 
<dd>I decided to circumvent it by using DBIx::Admin::DSNManager and adopting the wonders of nested testing. But, since V 1.11, I've replaced that module with Config::Tiny, to reduce dependencies, and hence to make it easier to get Data::Session into Debian. <p>See t/basic.t, and in particular this line: subtest $driver =&gt; sub.</p> </dd> 
<dt>o Why didn't you use OSSP::uuid as did CGI::Session::ID::uuid?</dt> 
<dd>Because when I tried to build that module (under Debian), ./configure died, saying I had set 2 incompatible options, even though I hadn't set either of them.</dd> 
<dt>o What happens when 2 processes write sessions with the same id?</dt> 
<dd>The last-to-write wins, by overwriting what the first wrote.</dd> 
<dt>o Params::Validate be adopted to validate parameters?</dt> 
<dd>Not yet.</dd>
</dl> <h2>Troubleshooting</h2> <h3>Trouble with Errors</h3>
<p>When object construction fails, <b>new()</b> sets $Data::Session::errstr and returns undef. This means you can use this idiom:</p>

<pre>        my($session) = Data::Session -&gt; new(...) || process_error($Data::Session::errstr);
</pre>
<p>However, when methods detect errors they die, so after successful object construction, you can do:</p>

<pre>        use Try::Tiny;
        try
        {
                $session -&gt; some_method_which_may_die;
        }
        catch
        {
                process_error($_); # Because $_ holds the error message.
        };
</pre> <h3>Trouble with Exiting</h3>
<p>If the session object's clean-up code is called, in <b>DESTROY()</b>, the session data is automatically flushed to storage (except when it's been deleted, or has not been modified).</p>
<p>However, as explained below, there can be problems with your code (i.e. not with Data::Session) such that this clean-up code is not called, or, if called, it cannot perform as expected.</p>
<p>The general guideline, then, is that you should explicitly call &quot;flush()&quot; on the session object before your program exits.</p>
<p>Common traps for beginners:</p>
<dl> 
<dt>o Creating 2 CGI-like objects</dt> 
<dd>If your code creates an object of type CGI or similar, but you don't pass that object into Data::Session via the 'query' parameter to <b>new()</b>, this module will create one for you, which can be very confusing. <p>The solution is to always create such a object yourself, and to always pass that into Data::Session.</p> <p>In the case that the user of a CGI script runs your code for the first time, there will be no session id, either from a cookie or from a form field.</p> <p>In such a case, Data::Session will do what you expect, which is to generate a session id.</p> </dd> 
<dt>o Letting your database handle go out of scope too early</dt> 
<dd>When your script is exiting, and you're trying to save session data to storage via a database handle, the save will fail if the handle goes out of scope before the session data is flushed to storage. <p>So, don't do that.</p> </dd> 
<dt>o Assuming your session object goes out of scope when it doesn't</dt> 
<dd>In persistent environments such as Plack, FastCGI and mod_perl, your code exits as expected, but the session object does not go out of scope in the normal way. <p>In cases like this, it is mandatory for you to call <b>flush()</b> on the session object before your code exits, since persistent environments operate in such a way that the session object's clean-up code does not get called. This means that <b>flush()</b> is not called automatically by <b>DESTROY()</b> as you would expect, because <b>DESTROY()</b> is not being called.</p> </dd> 
<dt>o Creating circular references anywhere in your code</dt> 
<dd>In these cases, Perl's clean-up code may not run to completion, which means the session object may not have its clean-up code called at all. As above, <b>flush()</b> may not get called. <p>If you must create circular references, it's vital you debug the exit logic using a module such as Devel::Cycle before assuming the fault is with Data::Session.</p> </dd> 
<dt>o Using signal handlers</dt> 
<dd>Write your code defensively, if you wish to call the session object's <b>flush()</b> method when a signal might affect program exit logic.</dd>
</dl> <h3>Trouble with IDs</h3>
<p>The module uses code like if (! $self -&gt; id), which means ids must be (Perl) true values, so undef, 0 and '' will not work.</p> <h3>Trouble with UUID16</h3>
<p>While testing with UUID16 as the id generator, I got this message: ... invalid byte sequence for encoding &quot;UTF8&quot; ...</p>
<p>That's because when I create a database (in Postgres) I use &quot;create database d_name owner d_owner encoding 'UTF8';&quot; and UUID16 simply produces a 16 byte binary value, which is not guaranteed to be or contain a valid UTF8 character.</p>
<p>This also means you should never try to use 'driver:File;id:UUID16 ...', since the ids generated by this module would rarely if ever be valid as a part of a file name.</p> <h3>Trouble with UUID64</h3>
<p>While testing with UUID64 as the id generator, I got this message: ... Session ids cannot contain \ or / ...</p>
<p>That's because I was using a File driver, and UUID's encoded in base 64 can contain /.</p>
<p>So, don't do that.</p> <h2>Version Numbers</h2>
<p>Version numbers &lt; 1.00 represent development versions. From 1.00 up, they are production versions.</p> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Data-Session.git&gt;</p> <h2>Support</h2>
<p>LBugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Data-Session/issues&gt;</p> <h2>Thanks</h2>
<p>Many thanks are due to all the people who contributed to both Apache::Session and CGI::Session.</p>
<p>Likewise, many thanks to the implementors of nesting testing. See Test::Simple.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
