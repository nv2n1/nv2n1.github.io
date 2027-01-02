---
title: "Apache::Session::Wrapper(3)"
name: "apache-session-wrapper"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-wrapper/"
description: "Apache::Session::Wrapper – A simple wrapper around Apache::Session"
---

<p>Apache::Session::Wrapper – A simple wrapper around Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> my $wrapper =
     Apache::Session::Wrapper-&gt;new( class  =&gt; 'MySQL',
                                    handle =&gt; $dbh,
                                    cookie_name =&gt; 'example-dot-com-cookie',
                                  );
 # will get an existing session from a cookie, or create a new session
 # and cookie if needed
 $wrapper-&gt;session-&gt;{foo} = 1;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple wrapper around Apache::Session which provides some methods to simplify getting and setting the session id.</p>
<p>It can uses cookies to store the session id, or it can look in a provided object for a specific parameter. Alternately, you can simply provide the session id yourself in the call to the &quot;session()&quot; method.</p>
<p>If you're using Mason, you should probably take a look at &quot;MasonX::Request::WithApacheSession&quot; first, which integrates this module directly into Mason.</p> <h2>METHODS</h2>
<p>This class provides the following public methods:</p>
<ul> <li>new <p>This method creates a new &quot;Apache::Session::Wrapper&quot; object.</p> <p>If the parameters you provide are not correct (wrong type, missing parameters, etc.), this method throws an &quot;Apache::Session::Wrapper::Exception::Params&quot; exception. You can treat this exception as a string if you want.</p> </li> <li>session <p>This method returns a hash tied to the &quot;Apache::Session&quot; class.</p> <p>This method accepts an optional &quot;session_id&quot; parameter.</p> </li> <li>delete_session <p>This method deletes the existing session from persistent storage. If you are using the built-in cookie handling, it also deletes the cookie in the browser.</p> </li>
</ul> <h2>CONFIGURATION</h2>
<p>This module accepts quite a number of parameters, most of which are simply passed through to &quot;Apache::Session&quot;. For this reason, you are advised to familiarize yourself with the &quot;Apache::Session&quot; documentation before attempting to configure this module.</p>
<p>You can also register &quot;Apache::Session&quot; classes, or the classes used for doing the work in &quot;Apache::Session::Flex&quot;. See REGISTERING CLASSES for details.</p> <h3>Supported Classes</h3>
<p>The following classes are already supported and do not require registration:</p>
<ul> <li>Apache::Session::MySQL</li> <li>Apache::Session::Postgres</li> <li>Apache::Session::Oracle</li> <li>Apache::Session::Informix</li> <li>Apache::Session::Sybase</li> <li>Apache::Session::File</li> <li>Apache::Session::DB_File</li> <li>Apache::Session::PHP</li> <li>Apache::Session::Flex</li>
</ul>
<p>The following classes can be used with &quot;Apache::Session::Flex&quot;:</p>
<ul> <li>Apache::Session::Store::MySQL</li> <li>Apache::Session::Store::Postgres</li> <li>Apache::Session::Store::Informix</li> <li>Apache::Session::Store::Oracle</li> <li>Apache::Session::Store::Sybase</li> <li>Apache::Session::Store::File</li> <li>Apache::Session::Store::DB_File</li> <li>Apache::Session::Store::PHP</li> <li>Apache::Session::Lock::MySQL</li> <li>Apache::Session::Lock::File</li> <li>Apache::Session::Lock::Null</li> <li>Apache::Session::Lock::Semaphore</li> <li>Apache::Session::Generate::MD5</li> <li>Apache::Session::Generate::ModUsertrack</li> <li>Apache::Session::Serialize::Storable</li> <li>Apache::Session::Serialize::Base64</li> <li>Apache::Session::Serialize::Sybase</li> <li>Apache::Session::Serialize::UUEncode</li> <li>Apache::Session::Serialize::PHP</li>
</ul> <h3>Generic Parameters</h3>
<ul> <li>class =&gt; class name <p>The name of the &quot;Apache::Session&quot; subclass you would like to use.</p> <p>This module will load this class for you if necessary.</p> <p>This parameter is required.</p> </li> <li>always_write =&gt; boolean <p>If this is true, then this module will ensure that &quot;Apache::Session&quot; writes the session. If it is false, the default &quot;Apache::Session&quot; behavior is used instead.</p> <p>This defaults to true.</p> </li> <li>allow_invalid_id =&gt; boolean <p>If this is true, an attempt to create a session with a session id that does not exist in the session storage will be ignored, and a new session will be created instead. If it is false, a &quot;Apache::Session::Wrapper::Exception::NonExistentSessionID&quot; exception will be thrown instead.</p> <p>This defaults to true.</p> </li> <li>session_id =&gt; string <p>Try this session id first and use it if it exist. If the session does not exist, it will ignore this parameter and make a new session.</p> </li>
</ul> <h3>Cookie-Related Parameters</h3>
<ul> <li>use_cookie =&gt; boolean <p>If true, then this module will use one of &quot;Apache::Cookie&quot;, &quot;Apache2::Cookie&quot; or &quot;CGI::Cookie&quot; (as appropriate) to set and read cookies that contain the session id.</p> </li> <li>cookie_name =&gt; name <p>This is the name of the cookie that this module will set. This defaults to &quot;Apache-Session-Wrapper-cookie&quot;. Corresponds to the &quot;Apache::Cookie&quot; &quot;-name&quot; constructor parameter.</p> </li> <li>cookie_expires =&gt; expiration <p>How long before the cookie expires. This defaults to 1 day, &quot;+1d&quot;. Corresponds to the &quot;-expires&quot; parameter.</p> <p>As a special case, you can set this value to &quot;session&quot; to have the &quot;-expires&quot; parameter set to undef, which gives you a cookie that expires at the end of the session.</p> </li> <li>cookie_domain =&gt; domain <p>This corresponds to the &quot;-domain&quot; parameter. If not given this will not be set as part of the cookie.</p> <p>If it is undefined, then no &quot;-domain&quot; parameter will be given.</p> </li> <li>cookie_path =&gt; path <p>Corresponds to the &quot;-path&quot; parameter. It defaults to &quot;/&quot;.</p> </li> <li>cookie_secure =&gt; boolean <p>Corresponds to the &quot;-secure&quot; parameter. It defaults to false.</p> </li> <li>cookie_resend =&gt; boolean <p>By default, this parameter is true, and the cookie will be sent for <i>every request</i>. If it is false, then the cookie will only be sent when the session is <i>created</i>. This is important as resending the cookie has the effect of updating the expiration time.</p> </li> <li>header_object =&gt; object <p>When running outside of mod_perl, you must provide an object to which the cookie header can be added. This object must provide an &quot;err_headers_out()&quot; or &quot;headers_out()&quot; method.</p> <p>Under mod_perl 1, this will default to the object returned by &quot;Apache-&gt;request()&quot;. Under mod_perl 2 we call &quot;Apache2::RequestUtil-&gt;request()&quot;</p> </li>
</ul> <h3>Query/POST-Related Parameters</h3>
<ul> <li>param_name =&gt; name <p>If set, then this module will first look for the session id in the object specified via &quot;param_object&quot;. This parameter determines the name of the parameter that is checked.</p> <p>If you are also using cookies, then the module checks the param object <i>first</i>, and then it checks for a cookie.</p> </li> <li>param_object =&gt; object <p>This should be an object that provides a &quot;param()&quot; method. This object will be checked to see if it contains the parameter named in &quot;params_name&quot;. This object will probably be a &quot;CGI.pm&quot; or &quot;Apache::Request&quot; object, but it doesn't have to be.</p> </li>
</ul> <h3>Apache::Session-related Parameters</h3>
<p>These parameters are simply passed through to &quot;Apache::Session&quot;.</p>
<ul> <li>data_source =&gt; DSN <p>Corresponds to the &quot;DataSource&quot; parameter passed to the DBI-related session modules.</p> </li> <li>user_name =&gt; user name <p>Corresponds to the &quot;UserName&quot; parameter passed to the DBI-related session modules.</p> </li> <li>password =&gt; password <p>Corresponds to the &quot;Password&quot; parameter passed to the DBI-related session modules. Defaults to undef.</p> </li> <li>handle =&gt; DBI handle <p>Corresponds to the &quot;Handle&quot; parameter passed to the DBI-related session modules. This cannot be set via the <i>httpd.conf</i> file, because it needs to be an <i>actual Perl variable</i>, not the <i>name</i> of that variable.</p> </li> <li>table_name =&gt; table name <p>Corresponds to the &quot;TableName&quot; paramaeter passed to DBI-related modules.</p> </li> <li>lock_data_source =&gt; DSN <p>Corresponds to the &quot;LockDataSource&quot; parameter passed to &quot;Apache::Session::MySQL&quot;.</p> </li> <li>lock_user_name =&gt; user name <p>Corresponds to the &quot;LockUserName&quot; parameter passed to &quot;Apache::Session::MySQL&quot;.</p> </li> <li>lock_password =&gt; password <p>Corresponds to the &quot;LockPassword&quot; parameter passed to &quot;Apache::Session::MySQL&quot;. Defaults to undef.</p> </li> <li>lock_handle =&gt; DBI handle <p>Corresponds to the &quot;LockHandle&quot; parameter passed to the DBI-related session modules. As with the &quot;handle&quot; parameter, this cannot be set via the <i>httpd.conf</i> file.</p> </li> <li>commit =&gt; boolean <p>Corresponds to the &quot;Commit&quot; parameter passed to the DBI-related session modules.</p> </li> <li>transaction =&gt; boolean <p>Corresponds to the &quot;Transaction&quot; parameter.</p> </li> <li>directory =&gt; directory <p>Corresponds to the &quot;Directory&quot; parameter passed to &quot;Apache::Session::File&quot;.</p> </li> <li>lock_directory =&gt; directory <p>Corresponds to the &quot;LockDirectory&quot; parameter passed to &quot;Apache::Session::File&quot;.</p> </li> <li>file_name =&gt; file name <p>Corresponds to the &quot;FileName&quot; parameter passed to &quot;Apache::Session::DB_File&quot;.</p> </li> <li>store =&gt; class <p>Corresponds to the &quot;Store&quot; parameter passed to &quot;Apache::Session::Flex&quot;.</p> </li> <li>lock =&gt; class <p>Corresponds to the &quot;Lock&quot; parameter passed to &quot;Apache::Session::Flex&quot;.</p> </li> <li>generate =&gt; class <p>Corresponds to the &quot;Generate&quot; parameter passed to &quot;Apache::Session::Flex&quot;.</p> </li> <li>serialize =&gt; class <p>Corresponds to the &quot;Serialize&quot; parameter passed to &quot;Apache::Session::Flex&quot;.</p> </li> <li>textsize =&gt; size <p>Corresponds to the &quot;textsize&quot; parameter passed to &quot;Apache::Session::Sybase&quot;.</p> </li> <li>long_read_len =&gt; size <p>Corresponds to the &quot;LongReadLen&quot; parameter passed to &quot;Apache::Session::MySQL&quot;.</p> </li> <li>n_sems =&gt; number <p>Corresponds to the &quot;NSems&quot; parameter passed to &quot;Apache::Session::Lock::Semaphore&quot;.</p> </li> <li>semaphore_key =&gt; key <p>Corresponds to the &quot;SemaphoreKey&quot; parameter passed to &quot;Apache::Session::Lock::Semaphore&quot;.</p> </li> <li>mod_usertrack_cookie_name =&gt; name <p>Corresponds to the &quot;ModUsertrackCookieName&quot; parameter passed to &quot;Apache::Session::Generate::ModUsertrack&quot;.</p> </li> <li>save_path =&gt; path <p>Corresponds to the &quot;SavePath&quot; parameter passed to &quot;Apache::Session::PHP&quot;.</p> </li>
</ul> <h2>HOW COOKIES ARE HANDLED</h2>
<p>When run under mod_perl, this module attempts to first use &quot;Apache::Cookie&quot; for cookie-handling. Otherwise it uses &quot;CGI::Cookie&quot; as a fallback.</p>
<p>If it ends up using &quot;CGI::Cookie&quot; then you must provide a &quot;header_object&quot; parameter. This object must have an &quot;err_headers_out()&quot; or &quot;headers_out()&quot; method. It looks for these methods in that order. The method is expected to return an object with an API like &quot;Apache::Table&quot;. It calls &quot;add()&quot; on the returned method to add a &quot;Set-Cookie&quot; header.</p> <h2>REGISTERING CLASSES</h2>
<p>In order to support any &quot;Apache::Session&quot; subclasses, this module provides a simple registration mechanism.</p>
<p>You can register an &quot;Apache::Session&quot; subclass, or a class intended to provide a class that implements something required by &quot;Apache::Session::Flex&quot;.</p> <h3>Registering a Complete Subclass</h3>
<p>This is done by calling &quot;Apache::Session::Wrapper-&gt;RegisterClass()&quot;:</p>

<pre>  Apache::Session::Wrapper-&gt;RegisterClass
      ( name     =&gt; 'MyClass',
        required =&gt; [ [ qw( param1 param2 ) ],
                      [ qw( param3 param4 ) ] ],
        optional =&gt; [ 'optional_p' ],
      );
  Apache::Session::Wrapper-&gt;RegisterClass
      ( name     =&gt; 'Apache::Session::MyFile',
        required =&gt; 'File',
        optional =&gt; 'File',
      );
</pre>
<p>The &quot;RegisterClass()&quot; method takes the following options:</p>
<ul> <li>name <p>This should be the name of the class you are registering. The actual class must start with &quot;Apache::Session::&quot;, but this part does not need to be included when registering the class (it's optional).</p> </li> <li>required <p>These are the required parameters for this class.</p> <p>The value of this parameter can either be a string or a reference to an array of array references.</p> <p>If it is a string, then it identifies an existing &quot;Apache::Session&quot; subclass which is already registered or built-in, like &quot;File&quot; or &quot;Postgres&quot;.</p> <p>If it an array reference, then <i>that reference</i> should in turn contain one or more array references. Each of those contained references represents one set of required parameters. When an &quot;Apache::Session::Wrapper&quot; object is constructed, only one of these sets must be passed in. For example:</p>  <pre>  required =&gt; [ [ qw( p1 p2 ) ],
                [ qw( p2 p3 p4 ) ] ]
    </pre> <p>This says that either &quot;p1&quot; and &quot;p2&quot; must be provided, <i>or</i> &quot;p2&quot;, &quot;p3&quot;, and &quot;p4&quot;.</p> <p>If there are no required parameters for this class, then the &quot;required&quot; parameter can be omitted.</p> </li> <li>optional <p>This specifies optional parameters, and should just be a simple array reference.</p> </li>
</ul> <h3>Registering a Subclass for Flex</h3>
<p>Registering a subclass that can be used with &quot;Apache::Session::Flex&quot; is very similar to registering a complete class:</p>

<pre>  Apache::Session::Wrapper-&gt;RegisterFlexClass
      ( name     =&gt; 'MyClass',
        type     =&gt; 'Store',
        required =&gt; [ [ qw( param1 param2 ) ],
                      [ qw( param3 param4 ) ] ],
        optional =&gt; [ 'optional_p' ],
      );
  Apache::Session::Wrapper-&gt;RegisterFlexClass
      ( name     =&gt; 'Apache::Session::Store::MyFile',
        type     =&gt; 'store',
        required =&gt; 'File',
        optional =&gt; 'File',
      );
</pre>
<p>The &quot;RegisterFlexClass()&quot; method has the same parameters as &quot;RegisterClass()&quot;, but it also requires a &quot;type&quot; parameter. This must be one of &quot;store&quot;, &quot;lock&quot;, &quot;generate&quot;, or &quot;serialize&quot;.</p> <h2>SUBCLASSING</h2>
<p>This class provides a simple hook for subclasses. Before trying to get a session id from the URL or cookie, it calls a method named &quot;_get_session_id()&quot;. In this class, that method is a no-op, but you can override this in a subclass.</p>
<p>This class is a &quot;Class::Container&quot; subclass, so if you accept additional constructor parameters, you should declare them via the &quot;valid_params()&quot; method.</p> <h2>SUPPORT</h2>
<p>As can be seen by the number of parameters above, &quot;Apache::Session&quot; has <b>way</b> too many possibilities for me to test all of them. This means there are almost certainly bugs.</p>
<p>Please submit bugs to the CPAN RT system at http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Apache%3A%3ASession%3A%3AWrapper or via email at bug-apache-session-wrapper@rt.cpan.org.</p>
<p>Support questions can be sent to me at my email address, shown below.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2006 David Rolsky. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
