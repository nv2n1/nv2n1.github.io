---
title: "CGI::Session(3)"
name: "cgi-session"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session/"
description: "CGI::Session – persistent session data in CGI applications"
---

<p>CGI::Session – persistent session data in CGI applications</p> <h2>SYNOPSIS</h2>
<pre><code>    # Object initialization:
    use CGI::Session;
    $session = CGI::Session-&gt;new();
    $CGISESSID = $session-&gt;id();
    # Send proper HTTP header with cookies:
    print $session-&gt;header();
    # Storing data in the session:
    $session-&gt;param('f_name', 'Sherzod');
    # or
    $session-&gt;param(-name=&gt;'l_name', -value=&gt;'Ruzmetov');
    # Flush the data from memory to the storage driver at least before your
    # program finishes since auto-flushing can be unreliable.
    $session-&gt;flush();
    # Retrieving data:
    my $f_name = $session-&gt;param('f_name');
    # or
    my $l_name = $session-&gt;param(-name=&gt;'l_name');
    # Clearing a certain session parameter:
    $session-&gt;clear(["l_name", "f_name"]);
    # Expire '_is_logged_in' flag after 10 idle minutes:
    $session-&gt;expire('is_logged_in', '+10m')
    # Expire the session itself after 1 idle hour:
    $session-&gt;expire('+1h');
    # Delete the session for good:
    $session-&gt;delete();
    $session-&gt;flush(); # Recommended practice says use flush() after delete().</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Session provides an easy, reliable and modular session management system across HTTP requests.</p> <h2>METHODS</h2>
<p>Following is the overview of all the available methods accessible via CGI::Session object.</p> <h3><b>new()</b></h3> <h3>new( $sid )</h3> <h3>new( $query )</h3> <h3>new( $dsn, $query||$sid )</h3> <h3>new( $dsn, $query||$sid, \%dsn_args )</h3> <h3>new( $dsn, $query||$sid, \%dsn_args, \%session_params )</h3>
<p>Constructor. Returns new session object, or undef on failure. Error message is accessible through <b>errstr()</b> - class method. If called on an already initialized session will re-initialize the session based on already configured object. This is only useful after a call to <b>load()</b>.</p>
<p>Can accept up to three arguments, $dsn - Data Source Name, $query||$sid - query object OR a string representing session id, and finally, \%dsn_args, arguments used by $dsn components.</p>
<p>If called without any arguments, $dsn defaults to <i>driver:file;serializer:default;id:md5</i>, $query||$sid defaults to &quot;CGI-&gt;new()&quot;, and &quot;\%dsn_args&quot; defaults to <i>undef</i>.</p>
<p>If called with a single argument, it will be treated either as $query object, or $sid, depending on its type. If argument is a string , new() will treat it as session id and will attempt to retrieve the session from data store. If it fails, will create a new session id, which will be accessible through <b>id()</b> method. If argument is an object, <b>cookie()</b> and <b>param()</b> methods will be called on that object to recover a potential $sid and retrieve it from data store. If it fails, new() will create a new session id, which will be accessible through <b>id()</b> method. name() will define the name of the query parameter and/or cookie name to be requested, defaults to <i>CGISESSID</i>.</p>
<p>If called with two arguments first will be treated as $dsn, and second will be treated as $query or $sid or undef, depending on its type. Some examples of this syntax are:</p>

<pre>    $s = CGI::Session-&gt;new(&quot;driver:mysql&quot;, undef);
    $s = CGI::Session-&gt;new(&quot;driver:sqlite&quot;, $sid);
    $s = CGI::Session-&gt;new(&quot;driver:db_file&quot;, $query);
    $s = CGI::Session-&gt;new(&quot;serializer:storable;id:incr&quot;, $sid);
    # etc...
</pre>
<p>Briefly, new() will return an initialized session object with a valid id, whereas load() may return an empty session object with an undefined id.</p>
<p>Tests are provided (t/new_with_undef.t and t/load_with_undef.t) to clarify the result of calling new() and load() with undef, or with an initialized CGI object with an undefined or fake CGISESSID.</p>
<p>You are strongly advised to run the old-fashioned 'make test TEST_FILES=t/new_with_undef.t TEST_VERBOSE=1' or the new-fangled 'prove -v t/new_with_undef.t', for both new*.t and load*.t, and examine the output.</p>
<p>Following data source components are supported:</p>
<ul> <li><b>driver</b> - CGI::Session driver. Available drivers are file, db_file, mysql and sqlite. Third party drivers are welcome. For driver specs consider CGI::Session::Driver</li> <li><b>serializer</b> - serializer to be used to encode the data structure before saving in the disk. Available serializers are storable, freezethaw and default. Default serializer will use Data::Dumper.</li> <li><b>id</b> - ID generator to use when new session is to be created. Available ID generator is md5</li>
</ul>
<p>For example, to get CGI::Session store its data using DB_File and serialize data using FreezeThaw:</p>

<pre>    $s = CGI::Session-&gt;new(&quot;driver:DB_File;serializer:FreezeThaw&quot;, undef);
</pre>
<p>If called with three arguments, first two will be treated as in the previous example, and third argument will be &quot;\%dsn_args&quot;, which will be passed to $dsn components (namely, driver, serializer and id generators) for initialization purposes. Since all the $dsn components must initialize to some default value, this third argument should not be required for most drivers to operate properly.</p>
<p>If called with four arguments, the first three match previous examples. The fourth argument must be a hash reference with parameters to be used by the CGI::Session object. (see \%session_params above )</p>
<p>The following is a list of the current keys:</p>
<dl> 
<dt>•</dt> 
<dd><b>name</b> - Name to use for the cookie/query parameter name. This defaults to CGISESSID. This can be altered or accessed by the &quot;name&quot; accessor.</dd>
</dl>
<p>undef is acceptable as a valid placeholder to any of the above arguments, which will force default behavior.</p> <h3><b>load()</b></h3> <h3>load( $query||$sid )</h3> <h3>load( $dsn, $query||$sid )</h3> <h3>load( $dsn, $query, \%dsn_args )</h3> <h3>load( $dsn, $query, \%dsn_args, \%session_params )</h3>
<p>Accepts the same arguments as <b>new()</b>, and also returns a new session object, or undef on failure. The difference is, <b>new()</b> can create a new session if it detects expired and non-existing sessions, but load() does not.</p>
<p>load() is useful to detect expired or non-existing sessions without forcing the library to create new sessions. So now you can do something like this:</p>

<pre>    $s = CGI::Session-&gt;load() or die CGI::Session-&gt;errstr();
    if ( $s-&gt;is_expired ) {
        print $s-&gt;header(),
            $cgi-&gt;start_html(),
            $cgi-&gt;p(&quot;Your session timed out! Refresh the screen to start new session!&quot;)
            $cgi-&gt;end_html();
        exit(0);
    }
    if ( $s-&gt;is_empty ) {
        $s = $s-&gt;new() or die $s-&gt;errstr;
    }
</pre>
<p>Notice: All <i>expired</i> sessions are empty, but not all <i>empty</i> sessions are expired!</p>
<p>Briefly, new() will return an initialized session object with a valid id, whereas load() may return an empty session object with an undefined id.</p>
<p>Tests are provided (t/new_with_undef.t and t/load_with_undef.t) to clarify the result of calling new() and load() with undef, or with an initialized CGI object with an undefined or fake CGISESSID.</p>
<p>You are strongly advised to run the old-fashioned 'make test TEST_FILES=t/new_with_undef.t TEST_VERBOSE=1' or the new-fangled 'prove -v t/new_with_undef.t', for both new*.t and load*.t, and examine the output.</p> <h3><b>id()</b></h3>
<p>Returns effective ID for a session. Since effective ID and claimed ID can differ, valid session id should always be retrieved using this method.</p> <h3>param($name)</h3> <h3>param(-name=&gt;$name)</h3>
<p>Used in either of the above syntax returns a session parameter set to $name or undef if it doesn't exist. If it's called on a deleted method <b>param()</b> will issue a warning but return value is not defined.</p> <h3>param($name, $value)</h3> <h3>param(-name=&gt;$name, -value=&gt;$value)</h3>
<p>Used in either of the above syntax assigns a new value to $name parameter, which can later be retrieved with previously introduced <b>param()</b> syntax. $value may be a scalar, arrayref or hashref.</p>
<p>Attempts to set parameter names that start with <i>_SESSION_</i> will trigger a warning and undef will be returned.</p> <h3><b>param_hashref()</b></h3>
<p><b>Deprecated</b>. Use <b>dataref()</b> instead.</p> <h3><b>dataref()</b></h3>
<p>Returns reference to session's data table:</p>

<pre>    $params = $s-&gt;dataref();
    $sid = $params-&gt;{_SESSION_ID};
    $name= $params-&gt;{name};
    # etc...
</pre>
<p>Useful for having all session data in a hashref, but too risky to update.</p> <h3><b>save_param()</b></h3> <h3>save_param($query)</h3> <h3>save_param($query, \@list)</h3>
<p>Saves query parameters to session object. In other words, it's the same as calling param($name, $value) for every single query parameter returned by &quot;$query-&gt;param()&quot;. The first argument, if present, should be either CGI object or any object which can provide <b>param()</b> method. If it's undef, defaults to the return value of <b>query()</b>, which returns &quot;CGI-&gt;new&quot;. If second argument is present and is a reference to an array, only those query parameters found in the array will be stored in the session. undef is a valid placeholder for any argument to force default behavior.</p> <h3><b>load_param()</b></h3> <h3>load_param($query)</h3> <h3>load_param($query, \@list)</h3>
<p>Loads session parameters into a query object. The first argument, if present, should be query object, or any other object which can provide <b>param()</b> method. If second argument is present and is a reference to an array, only parameters found in that array will be loaded to the query object.</p> <h3><b>clear()</b></h3> <h3>clear('field')</h3> <h3>clear(\@list)</h3>
<p>Clears parameters from the session object.</p>
<p>With no parameters, all fields are cleared. If passed a single parameter or a reference to an array, only the named parameters are cleared.</p> <h3><b>flush()</b></h3>
<p>Synchronizes data in memory with the copy serialized by the driver. Call <b>flush()</b> if you need to access the session from outside the current session object. You should call <b>flush()</b> sometime before your program exits.</p>
<p>As a last resort, CGI::Session will automatically call flush for you just before the program terminates or session object goes out of scope. Automatic flushing has proven to be unreliable, and in some cases is now required in places that worked with CGI::Session 3.x.</p>
<p>Always explicitly calling flush() on the session before the program exits is recommended. For extra safety, call it immediately after every important session update.</p>
<p>Also see &quot;A Warning about Auto-flushing&quot;</p> <h3><b>atime()</b></h3>
<p>Read-only method. Returns the last access time of the session in seconds from epoch. This time is used internally while auto-expiring sessions and/or session parameters.</p> <h3><b>ctime()</b></h3>
<p>Read-only method. Returns the time when the session was first created in seconds from epoch.</p> <h3><b>expire()</b></h3> <h3>expire($time)</h3> <h3>expire($param, $time)</h3>
<p>Sets expiration interval relative to <b>atime()</b>.</p>
<p>If used with no arguments, returns the expiration interval if it was ever set. If no expiration was ever set, returns undef. For backwards compatibility, a method named etime() does the same thing.</p>
<p>Second form sets an expiration time. This value is checked when previously stored session is asked to be retrieved, and if its expiration interval has passed, it will be expunged from the disk immediately. Passing 0 cancels expiration.</p>
<p>By using the third syntax you can set the expiration interval for a particular session parameter, say <i>~logged-in</i>. This would cause the library call <b>clear()</b> on the parameter when its time is up. Note it only makes sense to set this value to something <i>earlier</i> than when the whole session expires. Passing 0 cancels expiration.</p>
<p>All the time values should be given in the form of seconds. Following keywords are also supported for your convenience:</p>

<pre>    +-----------+---------------+
    |   alias   |   meaning     |
    +-----------+---------------+
    |     s     |   Second      |
    |     m     |   Minute      |
    |     h     |   Hour        |
    |     d     |   Day         |
    |     w     |   Week        |
    |     M     |   Month       |
    |     y     |   Year        |
    +-----------+---------------+
</pre>
<p>Examples:</p>

<pre>    $session-&gt;expire(&quot;2h&quot;);                # expires in two hours
    $session-&gt;expire(0);                   # cancel expiration
    $session-&gt;expire(&quot;~logged-in&quot;, &quot;10m&quot;); # expires '~logged-in' parameter after 10 idle minutes
</pre>
<p>Note: all the expiration times are relative to session's last access time, not to its creation time. To expire a session immediately, call <b>delete()</b>. To expire a specific session parameter immediately, call clear([$name]).</p> <h3><b>is_new()</b></h3>
<p>Returns true only for a brand new session.</p> <h3><b>is_expired()</b></h3>
<p>Tests whether session initialized using <b>load()</b> is to be expired. This method works only on sessions initialized with <b>load()</b>:</p>

<pre>    $s = CGI::Session-&gt;load() or die CGI::Session-&gt;errstr;
    if ( $s-&gt;is_expired ) {
        die &quot;Your session expired. Please refresh&quot;;
    }
    if ( $s-&gt;is_empty ) {
        $s = $s-&gt;new() or die $s-&gt;errstr;
    }
</pre> <h3><b>is_empty()</b></h3>
<p>Returns true for sessions that are empty. It's preferred way of testing whether requested session was loaded successfully or not:</p>

<pre>    $s = CGI::Session-&gt;load($sid);
    if ( $s-&gt;is_empty ) {
        $s = $s-&gt;new();
    }
</pre>
<p>Actually, the above code is nothing but waste. The same effect could've been achieved by saying:</p>

<pre>    $s = CGI::Session-&gt;new( $sid );
</pre>
<p><b>is_empty()</b> is useful only if you wanted to catch requests for expired sessions, and create new session afterwards. See <b>is_expired()</b> for an example.</p> <h3><b>ip_match()</b></h3>
<p>Returns true if $ENV{REMOTE_ADDR} matches the remote address stored in the session.</p>
<p>If you have an application where you are sure your users' IPs are constant during a session, you can consider enabling an option to make this check:</p>

<pre>    use CGI::Session '-ip_match';
</pre>
<p>Usually you don't call <b>ip_match()</b> directly, but by using the above method. It is useful only if you want to call it inside of coderef passed to the <b>find()</b> method.</p> <h3><b>delete()</b></h3>
<p>Sets the objects status to be &quot;deleted&quot;. Subsequent read/write requests on the same object will fail. To physically delete it from the data store you need to call <b>flush()</b>. CGI::Session attempts to do this automatically when the object is being destroyed (usually as the script exits), but see &quot;A Warning about Auto-flushing&quot;.</p> <h3>find( \&amp;code )</h3> <h3>find( $dsn, \&amp;code )</h3> <h3>find( $dsn, \&amp;code, \%dsn_args )</h3>
<p>Experimental feature. Executes \&amp;code for every session object stored in disk, passing initialized CGI::Session object as the first argument of \&amp;code. Useful for housekeeping purposes, such as for removing expired sessions. Following line, for instance, will remove sessions already expired, but are still in disk:</p>
<p>The following line, for instance, will remove sessions already expired, but which are still on disk:</p>

<pre>    CGI::Session-&gt;find( sub {} );
</pre>
<p>Notice, above \&amp;code didn't have to do anything, because <b>load()</b>, which is called to initialize sessions inside <b>find()</b>, will automatically remove expired sessions. Following example will remove all the objects that are 10+ days old:</p>

<pre>    CGI::Session-&gt;find( \&amp;purge );
    sub purge {
        my ($session) = @_;
        next if $session-&gt;is_empty;    # &lt;-- already expired?!
        if ( ($session-&gt;ctime + 3600*240) &lt;= time() ) {
            $session-&gt;delete();
            $session-&gt;flush(); # Recommended practice says use flush() after delete().
        }
    }
</pre>
<p><b>Note</b>: find will not change the modification or access times on the sessions it returns.</p>
<p>Explanation of the 3 parameters to find():</p>
<dl> 
<dt>$dsn</dt> 
<dd>This is the DSN (Data Source Name) used by CGI::Session to control what type of sessions you previously created and what type of sessions you now wish method find() to pass to your callback. <p>The default value is defined above, in the docs for method new(), and is 'driver:file;serializer:default;id:md5'.</p> <p>Do not confuse this DSN with the DSN arguments mentioned just below, under \%dsn_args.</p> </dd> 
<dt>\&amp;code</dt> 
<dd>This is the callback provided by you (i.e. the caller of method find()) which is called by CGI::Session once for each session found by method find() which matches the given $dsn. <p>There is no default value for this coderef.</p> <p>When your callback is actually called, the only parameter is a session. If you want to call a subroutine you already have with more parameters, you can achieve this by creating an anonymous subroutine that calls your subroutine with the parameters you want. For example:</p>  <pre>    CGI::Session-&gt;find($dsn, sub { my_subroutine( @_, 'param 1', 'param 2' ) } );
    CGI::Session-&gt;find($dsn, sub { $coderef-&gt;( @_, $extra_arg ) } );
    </pre> <p>Or if you wish, you can define a sub generator as such:</p>  <pre>    sub coderef_with_args {
        my ( $coderef, @params ) = @_;
        return sub { $coderef-&gt;( @_, @params ) };
    }
    
    CGI::Session-&gt;find($dsn, coderef_with_args( $coderef, 'param 1', 'param 2' ) );
    </pre> </dd> 
<dt>\%dsn_args</dt> 
<dd>If your $dsn uses file-based storage, then this hashref might contain keys such as:  <pre>    {
        Directory =&gt; Value 1,
        NoFlock   =&gt; Value 2,
        UMask     =&gt; Value 3
    }
    </pre> <p>If your $dsn uses db-based storage, then this hashref contains (up to) 3 keys, and looks like:</p>  <pre>    {
        DataSource =&gt; Value 1,
        User       =&gt; Value 2,
        Password   =&gt; Value 3
    }
    </pre> <p>These 3 form the DSN, username and password used by DBI to control access to your database server, and hence are only relevant when using db-based sessions.</p> <p>The default value of this hashref is undef.</p> </dd>
</dl>
<p><b>Note:</b> <b>find()</b> is meant to be convenient, not necessarily efficient. It's best suited in cron scripts.</p> <h3>name($new_name)</h3>
<p>The $new_name parameter is optional. If supplied it sets the query or cookie parameter name to be used.</p>
<p>It defaults to <i>$CGI::Session::NAME</i><i></i>, which defaults to <i>CGISESSID</i>.</p>
<p>You are strongly discouraged from using the global variable <i>$CGI::Session::NAME</i><i></i>, since it is deprecated (as are all global variables) and will be removed in a future version of this module.</p>
<p>Return value: The current query or cookie parameter name.</p> <h2>MISCELLANEOUS METHODS</h2> <h3><b>remote_addr()</b></h3>
<p>Returns the remote address of the user who created the session for the first time. Returns undef if variable REMOTE_ADDR wasn't present in the environment when the session was created.</p> <h3><b>errstr()</b></h3>
<p>Class method. Returns last error message from the library.</p> <h3><b>dump()</b></h3>
<p>Returns a dump of the session object. Useful for debugging purposes only.</p> <h3><b>header()</b></h3>
<p>A wrapper for &quot;CGI&quot;'s <b>header()</b> method. Calling this method is equivalent to something like this:</p>

<pre>    $cookie = CGI::Cookie-&gt;new(-name=&gt;$session-&gt;name, -value=&gt;$session-&gt;id);
    print $cgi-&gt;header(-cookie=&gt;$cookie, @_);
</pre>
<p>You can minimize the above into:</p>

<pre>    print $session-&gt;header();
</pre>
<p>It will retrieve the name of the session cookie from &quot;$session-&quot;<b>name()</b>&gt; which defaults to $CGI::Session::NAME. If you want to use a different name for your session cookie, do something like this before creating session object:</p>

<pre>    CGI::Session-&gt;name(&quot;MY_SID&quot;);
    $session = CGI::Session-&gt;new(undef, $cgi, \%attrs);
</pre>
<p>Now, $session-&gt;<b>header()</b> uses &quot;MY_SID&quot; as the name for the session cookie. For all additional options that can be passed, see the header() docs in &quot;CGI&quot;.</p> <h3><b>query()</b></h3>
<p>Returns query object associated with current session object. Default query object class is &quot;CGI&quot;.</p> <h3>DEPRECATED METHODS</h3>
<p>These methods exist solely for for compatibility with CGI::Session 3.x.</p>
<p><b><i>close()</i></b><i></i></p>
<p>Closes the session. Using <b>flush()</b> is recommended instead, since that's exactly what a call to <b>close()</b> does now.</p> <h2>DISTRIBUTION</h2>
<p>CGI::Session consists of several components such as drivers, serializers and id generators. This section lists what is available.</p> <h3>DRIVERS</h3>
<p>The following drivers are included in the standard distribution:</p>
<ul> <li>file - default driver for storing session data in plain files. Full name: <b>CGI::Session::Driver::file</b></li> <li>db_file - for storing session data in BerkelyDB. Requires: DB_File. Full name: <b>CGI::Session::Driver::db_file</b></li> <li>mysql - for storing session data in MySQL tables. Requires DBI and DBD::mysql. Full name: <b>CGI::Session::Driver::mysql</b></li> <li>sqlite - for storing session data in SQLite. Requires DBI and DBD::SQLite. Full name: <b>CGI::Session::Driver::sqlite</b></li>
</ul>
<p>Other drivers are available from CPAN.</p> <h3>SERIALIZERS</h3>
<ul> <li>default - default data serializer. Uses standard Data::Dumper. Full name: <b>CGI::Session::Serialize::default</b>.</li> <li>storable - serializes data using Storable. Requires Storable. Full name: <b>CGI::Session::Serialize::storable</b>.</li> <li>freezethaw - serializes data using FreezeThaw. Requires FreezeThaw. Full name: <b>CGI::Session::Serialize::freezethaw</b></li> <li>yaml - serializes data using YAML. Requires YAML or YAML::Syck. Full name: <b>CGI::Session::Serialize::yaml</b></li>
</ul> <h3>ID GENERATORS</h3>
<p>The following ID generators are included in the standard distribution.</p>
<ul> <li>md5 - generates 32 character long hexadecimal string. Requires Crypto::SysRandom. Full name: <b>CGI::Session::ID::md5</b>.</li> <li>incr - generates incremental session ids.</li> <li>static - generates static session ids. <b>CGI::Session::ID::static</b></li>
</ul> <h2>A Warning about Auto-flushing</h2>
<p>Auto-flushing can be unreliable for the following reasons. Explicit flushing after key session updates is recommended.</p>
<dl> 
<dt>If the &quot;DBI&quot; handle goes out of scope before the session variable</dt> 
<dd>For database-stored sessions, if the &quot;DBI&quot; handle has gone out of scope before the auto-flushing happens, auto-flushing will fail.</dd> 
<dt>Circular references</dt> 
<dd>If the calling code contains a circular reference, it's possible that your &quot;CGI::Session&quot; object will not be destroyed until it is too late for auto-flushing to work. You can find circular references with a tool like Devel::Cycle. <p>In particular, these modules are known to contain circular references which lead to this problem:</p> </dd>
</dl> <dl> 
<dt>CGI::Application::Plugin::DebugScreen V 0.06</dt> 
 
<dt>CGI::Application::Plugin::ErrorPage before version 1.20</dt> 

</dl> 
<dl> 
<dt>Signal handlers</dt> 
<dd>If your application may receive signals, there is an increased chance that the signal will arrive after the session was updated but before it is auto-flushed at object destruction time.</dd>
</dl> <h2>A Warning about UTF8</h2>
<p>You are strongly encouraged to refer to, at least, the first of these articles, for help with UTF8.</p>
<p>&lt;http://en.wikibooks.org/wiki/Perl_Programming/Unicode_UTF-8&gt;</p>
<p>&lt;http://perl.bristolbath.org/blog/lyle/2008/12/giving-cgiapplication-internationalization-i18n.html&gt;</p>
<p>&lt;http://metsankulma.homelinux.net/cgi-bin/l10n_example_4/main.cgi&gt;</p>
<p>&lt;http://rassie.org/archives/247&gt;</p>
<p>&lt;http://www.di-mgt.com.au/cryptoInternational2.html&gt;</p>
<p>Briefly, these are the issues:</p>
<dl> 
<dt>The file containing the source code of your program</dt> 
<dd>Consider &quot;use utf8;&quot; or &quot;use encoding 'utf8';&quot;.</dd> 
<dt>Influencing the encoding of the program's input</dt> 
<dd>Use:  <pre>    binmode STDIN, &quot;:encoding(utf8)&quot;;.
    Of course, the program can get input from other sources, e.g. HTML template files, not just STDIN.
    </pre> </dd> 
<dt>Influencing the encoding of the program's output</dt> 
<dd>Use:  <pre>    binmode STDOUT, &quot;:encoding(utf8)&quot;;
    When using CGI.pm, you can use $q-&gt;charset('UTF-8'). This is the same as passing 'UTF-8' to CGI's C&lt;header()&gt; method.
    Alternately, when using CGI::Session, you can use $session-&gt;header(charset =&gt; 'utf-8'), which will be
    passed to the query object's C&lt;header()&gt; method. Clearly this is preferable when the query object might not be
    of type CGI.
    See L&lt;/header()&gt; for a fuller discussion of the use of the C&lt;header()&gt; method in conjunction with cookies.
    </pre> </dd>
</dl> <h2>TRANSLATIONS</h2>
<p>This document is also available in Japanese.</p>
<dl> 
<dt>o</dt> 
<dd>Translation based on 4.14: http://digit.que.ne.jp/work/index.cgi?Perldoc/ja</dd> 
<dt>o</dt> 
<dd>Translation based on 3.11, including Cookbook and Tutorial: http://perldoc.jp/docs/modules/CGI-Session-3.11/</dd>
</dl> <h2>CREDITS</h2>
<p>CGI::Session evolved to what it is today with the help of following developers. The list doesn't follow any strict order, but somewhat chronological. Specifics can be found in <i>Changes</i> file</p>
<dl> 
<dt>Andy Lester</dt> 
 
<dt>Brian King &lt;mrbbking@mac.com&gt;</dt> 
 
<dt>Olivier Dragon &lt;dragon@shadnet.shad.ca&gt;</dt> 
 
<dt>Adam Jacob &lt;adam@sysadminsith.org&gt;</dt> 
 
<dt>Igor Plisco &lt;igor@plisco.ru&gt;</dt> 
 
<dt>Mark Stosberg</dt> 
 
<dt>Matt LeBlanc &lt;mleblanc@cpan.org&gt;</dt> 
 
<dt>Shawn Sorichetti</dt> 
 
<dt>Ron Savage</dt> 
 
<dt>Rhesa Rozendaal</dt> 
<dd>He suggested Devel::Cycle to help debugging.</dd>
</dl>
<p>Also, many people on the CGI::Application and CGI::Session mailing lists have contributed ideas and suggestions, and battled publicly with bugs, all of which has helped.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2005 Sherzod Ruzmetov &lt;sherzodr@cpan.org&gt;. All rights reserved. This library is free software. You can modify and or distribute it under the same terms as Perl itself.</p> <h2>PUBLIC CODE REPOSITORY</h2>
<p>You can see what the developers have been up to since the last release by checking out the code repository. You can browse the git repository from here:</p>

<pre> http://github.com/cromedome/cgi-session/tree/master
</pre>
<p>Or check out the code with:</p>

<pre> git clone git://github.com/cromedome/cgi-session.git
</pre> <h2>SUPPORT</h2>
<p>If you need help using CGI::Session, ask on the mailing list. You can ask the list by sending your questions to cgi-session-user@lists.sourceforge.net .</p>
<p>You can subscribe to the mailing list at https://lists.sourceforge.net/lists/listinfo/cgi-session-user .</p>
<p>Bug reports can be submitted at http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Session</p> <h2>AUTHOR</h2>
<p>Sherzod Ruzmetov &quot;sherzodr@cpan.org&quot;</p>
<p>Mark Stosberg became a co-maintainer during the development of 4.0. &quot;markstos@cpan.org&quot;.</p>
<p>Ron Savage became a co-maintainer during the development of 4.30. &quot;rsavage@cpan.org&quot;.</p>
<p>If you would like support, ask on the mailing list as describe above. The maintainers and other users are subscribed to it.</p> <h2>SEE ALSO</h2>
<p>To learn more both about the philosophy and CGI::Session programming style, consider the following:</p>
<ul> <li>CGI::Session::Tutorial - extended CGI::Session manual. Also includes library architecture and driver specifications.</li> <li>We also provide mailing lists for CGI::Session users. To subscribe to the list or browse the archives visit https://lists.sourceforge.net/lists/listinfo/cgi-session-user</li> <li><b>RFC 2109</b> - The primary spec for cookie handing in use, defining the &quot;Cookie:&quot; and &quot;Set-Cookie:&quot; HTTP headers. Available at &lt;http://www.ietf.org/rfc/rfc2109.txt&gt;. A newer spec, RFC 2965 is meant to obsolete it with &quot;Set-Cookie2&quot; and &quot;Cookie2&quot; headers, but even of 2008, the newer spec is not widely supported. See &lt;http://www.ietf.org/rfc/rfc2965.txt&gt;</li> <li>Apache::Session - an alternative to CGI::Session.</li>
</ul>
