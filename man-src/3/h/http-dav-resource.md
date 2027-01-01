---
title: "HTTP::DAV::Resource(3)"
name: "http-dav-resource"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-dav-resource/"
description: "HTTP::DAV::Resource – Represents and interfaces with WebDAV Resources"
---

<p>HTTP::DAV::Resource – Represents and interfaces with WebDAV Resources</p> <h2>SYNOPSIS</h2>
<pre><code>Sample</code></pre><h2>DESCRIPTION</h2>
<p>Description here</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>Returns a new resource represented by the URI. <p>$r = HTTP::DAV::Resource-&gt;new( <br/> -uri =&gt; $uri, <br/> -LockedResourceList =&gt; $locks, <br/> -Comms =&gt; $comms <br/> -Client =&gt; $dav_client <br/> );</p> <p>On creation a Resource object needs 2 other objects passed in:</p> <p>1. a &quot;ResourceList&quot; Object. This list will be added to if you lock this Resource.</p> <p>2. a &quot;Comms&quot; Object. This object will be used for HTTP communication.</p> <p>2. a &quot;HTTP::DAV&quot; Object. This object is where all locks are stored</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>get/GET</b></dt> 
<dd>Performs an HTTP GET and returns a DAV::Response object.  <pre> $response = $resource-&gt;get;
 print $resource-&gt;get_content if ($response-&gt;is_success);
    </pre> </dd> 
<dt><b>put/PUT</b></dt> 
<dd>Performs an HTTP PUT and returns a DAV::Response object. <p>$response = $resource-&gt;put( $string );</p> <p>$string is be passed as the body.</p>  <pre> e.g.
 $response = $resource-&gt;put($string);
 print $resource-&gt;get_content if ($response-&gt;is_success);
    </pre> <p>Will use a Lock header if this resource was previously locked.</p> </dd> 
<dt><b>copy</b></dt> 
<dd>Not implemented</dd> 
<dt><b>move</b></dt> 
<dd>Not implemented</dd> 
<dt><b>delete</b></dt> 
<dd>Performs an HTTP DELETE and returns a DAV::Response object.  <pre> $response = $resource-&gt;delete;
 print &quot;Delete successful&quot; if ($response-&gt;is_success);
    </pre> <p>Will use a Lock header if this resource was previously locked.</p> </dd> 
<dt><b>options</b></dt> 
<dd>Performs an HTTP OPTIONS and returns a DAV::Response object.  <pre> $response = $resource-&gt;options;
 print &quot;Yay for PUT!&quot; if $resource-&gt;is_option(&quot;PUT&quot;);
    </pre> </dd> 
<dt><b>mkcol</b></dt> 
<dd>Performs a WebDAV MKCOL request and returns a DAV::Response object.  <pre> $response = $resource-&gt;mkcol;
 print &quot;MKCOL successful&quot; if ($response-&gt;is_success);
    </pre> <p>Will use a Lock header if this resource was previously locked.</p> </dd> 
<dt><b>proppatch</b></dt> 
<dd>xxx</dd> 
<dt><b>propfind</b></dt> 
<dd>Performs a WebDAV PROPFIND request and returns a DAV::Response object.  <pre> $response = $resource-&gt;propfind;
 if ($response-&gt;is_success) {
    print &quot;PROPFIND successful\n&quot;;
    print $resource-&gt;get_property(&quot;displayname&quot;) . &quot;\n&quot;;
 }
    </pre> <p>A successful PROPFIND fills the object with much data about the Resource. Including: <br/> displayname <br/> ... <br/> TODO</p> </dd> 
<dt><b>lock</b></dt> 
<dd>Performs a WebDAV LOCK request and returns a DAV::Response object.  <pre> $resource-&gt;lock(
        -owner   =&gt; &quot;Patrick Collins&quot;,
        -depth   =&gt; &quot;infinity&quot;
        -scope   =&gt; &quot;exclusive&quot;,
        -type    =&gt; &quot;write&quot; 
        -timeout =&gt; TIMEOUT',
     )
    </pre> <p>lock takes the following arguments.</p> <p><b>owner</b> - Indicates who locked this resource</p> <p>The default value is: <br/> DAV.pm/v$DAV::VERSION ($$)</p>  <pre> e.g. DAV.pm/v0.1 (123)
    </pre> <p>If you use a URL as the owner, the module will automatically indicate to the server that is is a URL (&lt;D:href&gt;http://...&lt;/D:href&gt;)</p> <p><b>depth</b> - Indicates the depth of the lock.</p> <p>Legal values are 0 or infinity. (1 is not allowed).</p> <p>The default value is infinity.</p> <p>A lock value of 0 on a collection will lock just the collection but not it's members, whereas a lock value of infinity will lock the collection and all of it's members.</p> <p><b>scope</b> - Indicates the scope of the lock.</p> <p>Legal DAV values are &quot;exclusive&quot; or &quot;shared&quot;.</p> <p>The default value is exclusive.</p> <p>See section 6.1 of RFC2518 for a description of shared vs. exclusive locks.</p> <p><b>type</b> - Indicates the type of lock (read, write, etc)</p> <p>The only legal DAV value currently is &quot;write&quot;.</p> <p>The default value is write.</p> <p><b>timeout</b> - Indicates when the lock will timeout</p> <p>The timeout value may be one of, an Absolute Date, a Time Offset from now, or the word &quot;infinity&quot;.</p> <p>The default value is &quot;infinity&quot;.</p> <p>The following are all valid timeout values:</p> <p>Time Offset: <br/> 30s 30 seconds from now <br/> 10m ten minutes from now <br/> 1h one hour from now <br/> 1d tomorrow <br/> 3M in three months <br/> 10y in ten years time</p> <p>Absolute Date:</p>  <pre>    timeout at the indicated time &amp; date (UTC/GMT)
       2000-02-31 00:40:33   
    timeout at the indicated date (UTC/GMT)
       2000-02-31
    </pre> <p>You can use any of the Absolute Date formats specified in HTTP::Date (see perldoc HTTP::Date)</p> <p>Note: the DAV server may choose to ignore your specified timeout.</p> </dd> 
<dt><b>unlock</b></dt> 
<dd>Performs a WebDAV UNLOCK request and returns a DAV::Response object.  <pre> $response = $resource-&gt;unlock()
 $response = $resource-&gt;unlock( -force =&gt; 1 )
 $response = $resource-&gt;unlock( 
    -token =&gt; &quot;opaquelocktoken:1342-21423-2323&quot; )
    </pre> <p>This method will automatically use the correct locktoken If: header if this resource was previously locked.</p> <p><b>force</b> - Synonymous to calling $resource-&gt;forcefully_unlock_all.</p> </dd> 
<dt><b>forcefully_unlock_all</b></dt> 
<dd>Remove all locks from a resource and return the last DAV::Response object. This method take no arguments. <p>$response = $resource-&gt;forcefully_unlock_all;</p> <p>This method will perform a lockdiscovery against the resource to determine all of the current locks. Then it will UNLOCK them one by one. unlock( -token =&gt; locktoken ).</p> <p>This unlock process is achievable because DAV does not enforce any security over locks.</p> <p>Note: this method returns the LAST unlock response (this is sufficient to indicate the success of the sequence of unlocks). If an unlock fails, it will bail and return that response. For instance, In the event that there are 3 shared locks and the second unlock method fails, then you will get returned the unsuccessful second response. The 3rd unlock will not be attempted.</p> <p>Don't run with this knife, you could hurt someone (or yourself).</p> </dd> 
<dt><b>steal_lock</b></dt> 
<dd>Removes all locks from a resource, relocks it in your name and returns the DAV::Response object for the lock command. This method takes no arguments. <p>$response = $resource-&gt;steal_lock;</p> <p>Synonymous to <b>forcefully_unlock_all()</b> and then <b>lock()</b>.</p> </dd> 
<dt><b>lockdiscovery</b></dt> 
<dd>Discover the locks held against this resource and return a DAV::Response object. This method take no arguments.  <pre> $response = $resource-&gt;lockdiscovery;
 @locks = $resource-&gt;get_locks if $response-&gt;is_success;
    </pre> <p>This method is in fact a simplified version of <b>propfind()</b>.</p> </dd> 
<dt><b>as_string</b></dt> 
<dd>Returns a string representation of the object. Mainly useful for debugging purposes. It takes no arguments. <p>print $resource-&gt;as_string</p> </dd>
</dl> <h2>ACCESSOR METHODS (get, set and is)</h2>
<dl> 
<dt><b>is_option</b></dt> 
<dd>Returns a boolean indicating whether this resource supports the option passed in as a string. The option match is case insensitive so, PUT and Put are should both work.  <pre> if ($resource-&gt;is_option( &quot;PUT&quot; ) ) {
    $resource-&gt;put( ... ) 
 }
    </pre> <p>Note: this routine automatically calls the <b>options()</b> routine which makes the request to the server. Subsequent calls to is_option will use the cached option list. To force a rerequest to the server call <b>options()</b></p> </dd> 
<dt><b>is_locked</b></dt> 
<dd>Returns a boolean indicating whether this resource is locked.  <pre>  @lock = $resource-&gt;is_locked( -owned=&gt;[1|0] );
    </pre> <p><b>owned</b> - this parameter is used to ask, is this resource locked by me?</p> <p>Note: You must have already called <b>propfind()</b> or <b>lockdiscovery()</b></p> <p>e.g. Is the resource locked at all? <br/> print &quot;yes&quot; if $resource-&gt;<b>is_locked()</b>;</p> <p>Is the resource locked by me? <br/> print &quot;yes&quot; if $resource-&gt;is_locked( -owned=&gt;1 );</p> <p>Is the resource locked by someone other than me? <br/> print &quot;yes&quot; if $resource-&gt;is_locked( -owned=&gt;0 );</p> </dd> 
<dt><b>is_collection</b></dt> 
<dd>Returns a boolean indicating whether this resource is a collection.  <pre> print &quot;Directory&quot; if ( $resource-&gt;is_collection );
    </pre> <p>You must first have performed a propfind.</p> </dd> 
<dt><b>get_uri</b></dt> 
<dd>Returns the URI object for this resource.  <pre> print &quot;URL is: &quot; . $resource-&gt;get_uri()-&gt;as_string . &quot;\n&quot;;
    </pre> <p>See the URI manpage from the LWP libraries (perldoc URI)</p> </dd> 
<dt><b>get_property</b></dt> 
<dd>Returns a property value. Takes a string as an argument.  <pre> print $resource-&gt;get_property( &quot;displayname&quot; );
    </pre> <p>You must first have performed a propfind.</p> </dd> 
<dt><b>get_options</b></dt> 
<dd>Returns an array of options allowed on this resource. Note: If $resource-&gt;options has not been called then it will return an empty array. <p>@options = $resource-&gt;get_options</p> </dd> 
<dt><b>get_content</b></dt> 
<dd>Returns the resource's content/body as a string. The content is typically the result of a GET. <p>$content = $resource-&gt;get_content</p> </dd> 
<dt><b>get_content_ref</b></dt> 
<dd>Returns the resource's content/body as a reference to a string. This is useful and more efficient if the content is large. <p>${$resource-&gt;get_content_ref} =~ s/\bfoo\b/bar/g;</p> <p>Note: You must have already called <b>get()</b></p> </dd> 
<dt><b>get_lock</b></dt> 
<dd>Returns the DAV::Lock object if it exists. Requires opaquelocktoken passed as a parameter.  <pre> $lock = $resource-&gt;get_lock( &quot;opaquelocktoken:234214--342-3444&quot; );
    </pre> </dd> 
<dt><b>get_locks</b></dt> 
<dd>Returns a list of any DAV::Lock objects held against the resource.  <pre>  @lock = $resource-&gt;get_locks( -owned=&gt;[1|0] );
    </pre> <p><b>owned</b> - this parameter indicates which locks you want. <br/> - '1', requests any of my locks. (Locked by this DAV instance). <br/> - '0' ,requests any locks not owned by us. <br/> - any other value or no value, requests ALL locks.</p> <p>Note: You must have already called <b>propfind()</b> or <b>lockdiscovery()</b></p> <p>e.g. <br/> Give me my locks <br/> @lock = $resource-&gt;get_locks( -owned=&gt;1 );</p>  <pre> Give me all locks
  @lock = $resource-&gt;get_locks();
    </pre> </dd> 
<dt><b>get_lockedresourcelist</b></dt> 
 
<dt><b>get_parentresourcelist</b></dt> 
 
<dt><b>get_comms</b></dt> 
 
<dt><b>set_parent_resourcelist</b></dt> 
<dd>$resource-&gt;set_parent_resourcelist( $resourcelist ) <p>Sets the parent resource list (ask the question, which collection am I a member of?). See HTTP::DAV::ResourceList.</p> </dd>
</dl>
