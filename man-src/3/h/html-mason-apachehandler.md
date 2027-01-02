---
title: "HTML::Mason::ApacheHandler(3)"
name: "html-mason-apachehandler"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-apachehandler/"
description: "HTML::Mason::ApacheHandler – Mason/mod_perl interface"
---

<p>HTML::Mason::ApacheHandler – Mason/mod_perl interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Mason::ApacheHandler;
    my $ah = HTML::Mason::ApacheHandler-&gt;new (..name/value params..);
    ...
    sub handler {
        my $r = shift;
        $ah-&gt;handle_request($r);
    }</code></pre><h2>DESCRIPTION</h2>
<p>The ApacheHandler object links Mason to mod_perl (version 1 or 2), running components in response to HTTP requests. It is controlled primarily through parameters to the <b>new()</b> constructor.</p> <h2>PARAMETERS TO THE <b>new()</b> CONSTRUCTOR</h2>
<dl> 
<dt>apache_status_title</dt> 
<dd>Title that you want this ApacheHandler to appear as under Apache::Status. Default is &quot;HTML::Mason status&quot;. This is useful if you create more than one ApacheHandler object and want them all visible via Apache::Status.</dd> 
<dt>args_method</dt> 
<dd>Method to use for unpacking GET and POST arguments. The valid options are 'CGI' and 'mod_perl'; these indicate that a &quot;CGI.pm&quot; or &quot;Apache::Request&quot; object (respectively) will be created for the purposes of argument handling. <p>'mod_perl' is the default under mod_perl-1 and requires that you have installed the &quot;Apache::Request&quot; package. Under mod_perl-2, the default is 'CGI' because &quot;Apache2::Request&quot; is still in development.</p> <p>If args_method is 'mod_perl', the $r global is upgraded to an Apache::Request object. This object inherits all Apache methods and adds a few of its own, dealing with parameters and file uploads. See &quot;Apache::Request&quot; for more information.</p> <p>If the args_method is 'CGI', the Mason request object ($m) will have a method called &quot;cgi_object&quot; available. This method returns the CGI object used for argument processing.</p> <p>While Mason will load &quot;Apache::Request&quot; or &quot;CGI&quot; as needed at runtime, it is recommended that you preload the relevant module either in your <i>httpd.conf</i> or <i>handler.pl</i> file, as this will save some memory.</p> </dd> 
<dt>decline_dirs</dt> 
<dd>True or false, default is true. Indicates whether Mason should decline directory requests, leaving Apache to serve up a directory index or a &quot;FORBIDDEN&quot; error as appropriate. See the allowing directory requests section of the administrator's manual for more information about handling directories with Mason.</dd> 
<dt>interp</dt> 
<dd>The interpreter object to associate with this compiler. By default a new object of the specified interp_class will be created.</dd> 
<dt>interp_class</dt> 
<dd>The class to use when creating a interpreter. Defaults to HTML::Mason::Interp.</dd>
</dl> <h2>ACCESSOR METHODS</h2>
<p>All of the above properties, except interp_class, have standard accessor methods of the same name: no arguments retrieves the value, and one argument sets it, except for args_method, which is not settable. For example:</p>

<pre>    my $ah = HTML::Mason::ApacheHandler-&gt;new;
    my $decline_dirs = $ah-&gt;decline_dirs;
    $ah-&gt;decline_dirs(1);
</pre> <h2>OTHER METHODS</h2>
<p>The ApacheHandler object has a few other publicly accessible methods that may be of interest to end users.</p>
<dl> 
<dt>handle_request ($r)</dt> 
<dd>This method takes an Apache or Apache::Request object representing a request and translates that request into a form Mason can understand. Its return value is an Apache status code. <p>Passing an Apache::Request object is useful if you want to set Apache::Request parameters, such as POST_MAX or DISABLE_UPLOADS.</p> </dd> 
<dt>prepare_request ($r)</dt> 
<dd>This method takes an Apache object representing a request and returns a new Mason request object or an Apache status code. If it is a request object you can manipulate that object as you like, and then call the request object's &quot;exec&quot; method to have it generate output. <p>If this method returns an Apache status code, that means that it could not create a Mason request object.</p> <p>This method is useful if you would like to have a chance to decline a request based on properties of the Mason request object or a component object. For example:</p>  <pre>    my $req = $ah-&gt;prepare_request($r);
    # $req must be an Apache status code if it's not an object
    return $req unless ref($req);
    return DECLINED
        unless $req-&gt;request_comp-&gt;source_file =~ /\.html$/;
    $req-&gt;exec;
    </pre> </dd> 
<dt>request_args ($r)</dt> 
<dd>Given an Apache request object, this method returns a three item list. The first item is a hash reference containing the arguments passed by the client's request. <p>The second is an Apache request object. This is returned for backwards compatibility from when this method was responsible for turning a plain Apache object into an Apache::Request object.</p> <p>The third item may be a CGI.pm object or &quot;undef&quot;, depending on the value of the args_method parameter.</p> </dd>
</dl>
