---
title: "CGI::Session::Driver(3)"
name: "cgi-session-driver"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-driver/"
description: "CGI::Session::Driver – CGI::Session driver specifications"
---

<p>CGI::Session::Driver – CGI::Session driver specifications</p> <h2>SYNOPSIS</h2>
<pre><code>    require CGI::Session::Driver;
    @ISA = qw( CGI::Session::Driver );</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Session::Driver is a base class for all CGI::Session's native drivers. It also documents driver specifications for those willing to write drivers for different databases not currently supported by CGI::Session.</p> <h2>WHAT IS A DRIVER</h2>
<p>Driver is a piece of code that helps CGI::Session library to talk to specific database engines, or storage mechanisms. To be more precise, driver is a <i>.pm</i> file that inherits from CGI::Session::Driver and defines <b>retrieve()</b>, <b>store()</b> and <b>remove()</b> methods.</p> <h3>BLUEPRINT</h3>
<p>The best way of learning the specs is to look at a blueprint of a driver:</p>

<pre>    package CGI::Session::Driver::your_driver_name;
    use strict;
    use base qw( CGI::Session::Driver CGI::Session::ErrorHandler );
    sub init {
        my ($self) = @_;
        # optional
    }
    sub DESTROY {
        my ($self) = @_;
        # optional
    }
    sub store {
        my ($self, $sid, $datastr) = @_;
        # Store $datastr, which is an already serialized string of data.
    }
    sub retrieve {
        my ($self, $sid) = @_;
        # Return $datastr, which was previously stored using above store() method.
        # Return $datastr if $sid was found. Return 0 or &quot;&quot; if $sid doesn't exist
        }
    sub remove {
        my ($self, $sid) = @_;
        # Remove storage associated with $sid. Return any true value indicating success,
        # or undef on failure.
    }
    sub traverse {
        my ($self, $coderef) = @_;
        # execute $coderef for each session id passing session id as the first and the only
        # argument
    }
    1;
</pre>
<p>All the attributes passed as the second argument to CGI::Session's <b>new()</b> or <b>load()</b> methods will automatically be made driver's object attributes. For example, if session object was initialized as following:</p>

<pre>    $s = CGI::Session-&gt;new(&quot;driver:your_driver_name&quot;, undef, {Directory=&gt;'/tmp/sessions'});
</pre>
<p>You can access value of 'Directory' from within your driver like so:</p>

<pre>    sub store {
        my ($self, $sid, $datastr) = @_;
        my $dir = $self-&gt;{Directory};   # &lt;-- in this example will be '/tmp/sessions'
    }
</pre>
<p>Optionally, you can define init() method within your driver to do driver specific global initialization. init() method will be invoked only once during the lifecycle of your driver, which is the same as the lifecycle of a session object.</p>
<p>For examples of init() look into the source code of native CGI::Session drivers.</p> <h2>METHODS</h2>
<p>This section lists and describes all driver methods. All the driver methods will receive driver object ($self) as the first argument. Methods that pertain to an individual session (such as retrieve(), store() and remove()) will also receive session id ($sid) as the second argument.</p>
<p>Following list describes every driver method, including its argument list and what step of session's life they will be invoked. Understanding this may help driver authors.</p>
<dl> 
<dt>retrieve($self, $sid)</dt> 
<dd>Called whenever a specific session is requested either via &quot;CGI::Session-&gt;new()&quot; or &quot;CGI::Session-&gt;load()&quot; syntax. Method should try to retrieve data associated with  $sid  and return it. In case no data could be retrieved for  $sid  0 (zero) or &quot;&quot; should be returned. undef must be returned only to signal error. Error message should be set via <b>set_error()</b>, which can be inherited from CGI::Session::ErrorHandler. <p>Tip: <b>set_error()</b> always returns undef. Use it for your advantage.</p> </dd> 
<dt>store($self, $sid, $datastr)</dt> 
<dd>Called whenever modified session data is to be stored back to disk. This happens whenever CGI::Session-&gt;<b>flush()</b> is called on modified session. Since CGI::Session-&gt;<b>DESTROY()</b> calls <b>flush()</b>, <b>store()</b> gets requested each time session object is to be terminated. <p> store()  is called both to store new sessions and to update already stored sessions. It's driver author's job to figure out which operation needs to be performed.</p> <p>$datastr, which is passed as the third argument to represents <b>already serialized</b> session data that needs to be saved.</p> <p><b>store()</b> can return any true value indicating success or undef on failure. Error message should be passed to <b>set_error()</b></p> </dd> 
<dt>remove($self, $sid)</dt> 
<dd>Called whenever session data is to be deleted, which is when CGI::Session-&gt;<b>delete()</b> is called. Should return any true value indicating success, undef on failure. Error message should be logged in <b>set_error()</b>.</dd> 
<dt>traverse($self, \&amp;coderef)</dt> 
<dd>Called only from within CGI::Session-&gt;<b>find()</b>. Job of <b>traverse()</b> is to call \&amp;coderef for every single session stored in disk passing session's id as the first and only argument: $coderef-&gt;( $sid )</dd> 
<dt>init($self)</dt> 
<dd>Optional. Called whenever driver object is to be initialized, which happens only once during the lifecycle of CGI::Session object. Here you can do driver-wide initialization, such as to open connection to a database server.</dd> 
<dt>DESTROY($self)</dt> 
<dd>Optional. Perl automatically calls this method on objects just before they are to be terminated. This gives your driver chance to close any database connections or close any open file handles.</dd>
</dl> <h3>NOTES</h3>
<ul> <li>All driver <i>.pm</i> files must be lowercase!</li> <li>DBI-related drivers are better off using CGI::Session::Driver::DBI as base, but don't have to.</li>
</ul> <h2>BACKWARDS COMPATIBILITY</h2>
<p>Version 4.0 of CGI::Session's driver specification is <b>NOT</b> backward compatible with the previous specification. If you already have a driver developed to work with the previous version you're highly encouraged to upgrade your driver code to make it compatible with the current version. Fortunately, current driver specs are a lot easier to adapt to.</p>
<p>For support information see CGI::Session</p> <h2>LICENSING</h2>
<p>For support and licensing see CGI::Session.</p>
