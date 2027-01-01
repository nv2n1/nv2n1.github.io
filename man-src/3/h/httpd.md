---
title: "httpd(3)"
name: "httpd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-httpd/"
description: "httpd – A TclOO and coroutine based web server"
---

<p>httpd – A TclOO and coroutine based web server</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require uuid</p><p>package require clay</p><p>package require coroutine</p><p>package require fileutil</p><p>package require fileutil::magic::filetype</p><p>package require websocket</p><p>package require mime</p><p>package require cron</p><p>package require uri</p><p>package require Markdown</p><p>method ChannelCopy in out ?args?</p><p>method html_header ?title ? ?args?</p><p>method html_footer ?args?</p><p>method http_code_string code</p><p>method HttpHeaders sock ?debug ?</p><p>method HttpHeaders_Default</p><p>method HttpServerHeaders</p><p>method MimeParse mimetext</p><p>method Url_Decode data</p><p>method Url_PathCheck urlsuffix</p><p>method wait mode sock</p><p>variable ChannelRegister</p><p>variable reply</p><p>variable request</p><p>delegate &lt;server&gt;</p><p>method constructor ServerObj ?args?</p><p>method destructor ?dictargs?</p><p>method ChannelRegister ?args?</p><p>method close</p><p>method Log_Dispatched</p><p>method dispatch newsock datastate</p><p>method Dispatch</p><p>method html_header title ?args?</p><p>method html_footer ?args?</p><p>method error code ?msg ? ?errorInfo ?</p><p>method content</p><p>method EncodeStatus status</p><p>method log type ?info ?</p><p>method CoroName</p><p>method DoOutput</p><p>method FormData</p><p>method PostData length</p><p>method Session_Load</p><p>method puts line</p><p>method RequestFind field</p><p>method request subcommand ?args?</p><p>method reply subcommand ?args?</p><p>method reset</p><p>method timeOutCheck</p><p>method timestamp</p><p>variable template</p><p>variable url_patterns</p><p>method constructor args ?port auto? ?myaddr 127.0.0.1? ?string auto? ?name auto? ?doc_root ? ?reverse_dns 0? ?configuration_file ? ?protocol HTTP/1.1?</p><p>method destructor ?dictargs?</p><p>method connect sock ip port</p><p>method ServerHeaders ip http_request mimetxt</p><p>method Connect uuid sock ip</p><p>method counter which</p><p>method CheckTimeout</p><p>method debug ?args?</p><p>method dispatch data</p><p>method Dispatch_Default reply</p><p>method Dispatch_Local data</p><p>method Headers_Local varname</p><p>method Headers_Process varname</p><p>method HostName ipaddr</p><p>method log ?args?</p><p>method plugin slot ?class ?</p><p>method port_listening</p><p>method PrefixNormalize prefix</p><p>method source filename</p><p>method start</p><p>method stop</p><p>method SubObject {} db</p><p>method SubObject {} default</p><p>method template page</p><p>method TemplateSearch page</p><p>method Thread_start</p><p>method Uuid_Generate</p><p>method Validate_Connection sock ip</p><p>method reset</p><p>method content</p><p>method Dispatch</p><p>method content</p><p>method FileName</p><p>method DirectoryListing local_file</p><p>method content</p><p>method Dispatch</p><p>variable exename</p><p>method CgiExec execname script arglist</p><p>method Cgi_Executable script</p><p>method proxy_channel</p><p>method proxy_path</p><p>method ProxyRequest chana chanb</p><p>method ProxyReply chana chanb ?args?</p><p>method Dispatch</p><p>method FileName</p><p>method proxy_channel</p><p>method ProxyRequest chana chanb</p><p>method ProxyReply chana chanb ?args?</p><p>method DirectoryListing local_file</p><p>method EncodeStatus status</p><p>method scgi_info</p><p>method proxy_channel</p><p>method ProxyRequest chana chanb</p><p>method ProxyReply chana chanb ?args?</p><p>method debug ?args?</p><p>method Connect uuid sock ip</p><p>method Dispatch_Dict data</p><p>method uri {} add vhosts patterns info</p><p>method uri {} direct vhosts patterns info body</p><p>method output</p><p>method DoOutput</p><p>method close</p><p>method local_memchan command ?args?</p><p>method Connect_Local uuid sock ?args?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This module implements a web server, suitable for embedding in an application. The server is object oriented, and contains all of the fundamentals needed for a full service website.</p> <h2>MINIMAL EXAMPLE</h2>
<p>Starting a web service requires starting a class of type <b>httpd::server</b>, and providing that server with one or more URIs to service, and <b>httpd::reply</b> derived classes to generate them.</p> <pre>oo::class create ::reply.hello {
  method content {} {
    my puts &quot;&lt;HTML&gt;&lt;HEAD&gt;&lt;TITLE&gt;IRM Dispatch Server&lt;/TITLE&gt;&lt;/HEAD&gt;&lt;BODY&gt;&quot;
    my puts &quot;&lt;h1&gt;Hello World!&lt;/h1&gt;&quot;
    my puts &lt;/BODY&gt;&lt;/HTML&gt;
  }
}
::httpd::server create HTTPD port 8015 myaddr 127.0.0.1 doc_root ~/htdocs
HTTPD plugin dispatch httpd::server::dispatch
HTTPD uri add * /hello [list mixin reply.hello]
</pre><p>The bare module does have facilities to hose a files from a file system. Files that end in a .tml will be substituted in the style of Tclhttpd:</p><pre>&lt;!-- hello.tml --&gt;
[my html_header {Hello World!}]
Your Server is running.
&lt;p&gt;
The time is now [clock format [clock seconds]]
[my html_footer]
</pre><p>A complete example of an httpd server is in the /examples directory of Tcllib. It also show how to dispatch URIs to other processes via SCGI and HTTP proxies.</p><pre>cd ~/tcl/sandbox/tcllib
tclsh examples/httpd.tcl
</pre> <h2>CLASSES</h2> <h3>CLASS HTTPD::MIME</h3>
<p>A metaclass for MIME handling behavior across a live socket</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>ChannelCopy</b> <i>in</i> <i>out</i> ?<i>args</i>?</dt> 
 
<dt>method <b>html_header</b> ?<i>title</i> <b></b>? ?<i>args</i>?</dt> 
<dd>Returns a block of HTML</dd> 
<dt>method <b>html_footer</b> ?<i>args</i>?</dt> 
 
<dt>method <b>http_code_string</b> <i>code</i></dt> 
 
<dt>method <b>HttpHeaders</b> <i>sock</i> ?<i>debug</i> <b></b>?</dt> 
 
<dt>method <b>HttpHeaders_Default</b></dt> 
 
<dt>method <b>HttpServerHeaders</b></dt> 
 
<dt>method <b>MimeParse</b> <i>mimetext</i></dt> 
<dd>Converts a block of mime encoded text to a key/value list. If an exception is encountered, the method will generate its own call to the <b>error</b> method, and immediately invoke the <b>output</b> method to produce an error code and close the connection.</dd> 
<dt>method <b>Url_Decode</b> <i>data</i></dt> 
<dd>De-httpizes a string.</dd> 
<dt>method <b>Url_PathCheck</b> <i>urlsuffix</i></dt> 
 
<dt>method <b>wait</b> <i>mode</i> <i>sock</i></dt> 

</dl> <h3>CLASS HTTPD::REPLY</h3>
<p><i>ancestors</i>: <b>httpd::mime</b></p>
<p>A class which shephards a request through the process of generating a reply. The socket associated with the reply is available at all times as the <i>chan</i> variable. The process of generating a reply begins with an <b>httpd::server</b> generating a <b>http::class</b> object, mixing in a set of behaviors and then invoking the reply object's <b>dispatch</b> method. In normal operations the <b>dispatch</b> method:</p>
<dl> 
<dt>[1]</dt> 
<dd>Invokes the <b>reset</b> method for the object to populate default headers.</dd> 
<dt>[2]</dt> 
<dd>Invokes the <b>HttpHeaders</b> method to stream the MIME headers out of the socket</dd> 
<dt>[3]</dt> 
<dd>Invokes the <b>request parse</b> method to convert the stream of MIME headers into a dict that can be read via the <b>request</b> method.</dd> 
<dt>[4]</dt> 
<dd>Stores the raw stream of MIME headers in the <i>rawrequest</i> variable of the object.</dd> 
<dt>[5]</dt> 
<dd>Invokes the <b>content</b> method for the object, generating an call to the <b>error</b> method if an exception is raised.</dd> 
<dt>[6]</dt> 
<dd>Invokes the <b>output</b> method for the object</dd>
</dl>
<p>Developers have the option of streaming output to a buffer via the <b>puts</b> method of the reply, or simply populating the <i>reply_body</i> variable of the object. The information returned by the <b>content</b> method is not interpreted in any way. If an exception is thrown (via the <b>error</b> command in Tcl, for example) the caller will auto-generate a 500 {Internal Error} message. A typical implementation of <b>content</b> look like:</p> <pre> clay::define ::test::content.file {
 	superclass ::httpd::content.file
 	# Return a file
 	# Note: this is using the content.file mixin which looks for the reply_file variable
 	# and will auto-compute the Content-Type
 	method content {} {
 	  my reset
     set doc_root [my request get DOCUMENT_ROOT]
     my variable reply_file
     set reply_file [file join $doc_root index.html]
 	}
 }
 clay::define ::test::content.time {
   # return the current system time
 	method content {} {
 		my variable reply_body
     my reply set Content-Type text/plain
 		set reply_body [clock seconds]
 	}
 }
 clay::define ::test::content.echo {
 	method content {} {
 		my variable reply_body
     my reply set Content-Type [my request get CONTENT_TYPE]
 		set reply_body [my PostData [my request get CONTENT_LENGTH]]
 	}
 }
 clay::define ::test::content.form_handler {
 	method content {} {
 	  set form [my FormData]
 	  my reply set Content-Type {text/html; charset=UTF-8}
     my puts [my html_header {My Dynamic Page}]
     my puts &quot;&lt;BODY&gt;&quot;
     my puts &quot;You Sent&lt;p&gt;&quot;
     my puts &quot;&lt;TABLE&gt;&quot;
     foreach {f v} $form {
       my puts &quot;&lt;TR&gt;&lt;TH&gt;$f&lt;/TH&gt;&lt;TD&gt;&lt;verbatim&gt;$v&lt;/verbatim&gt;&lt;/TD&gt;&quot;
     }
     my puts &quot;&lt;/TABLE&gt;&lt;p&gt;&quot;
     my puts &quot;Send some info:&lt;p&gt;&quot;
     my puts &quot;&lt;FORM action=/[my request get REQUEST_PATH] method POST&gt;&quot;
     my puts &quot;&lt;TABLE&gt;&quot;
     foreach field {name rank serial_number} {
       set line &quot;&lt;TR&gt;&lt;TH&gt;$field&lt;/TH&gt;&lt;TD&gt;&lt;input name=\&quot;$field\&quot; &quot;
       if {[dict exists $form $field]} {
         append line &quot; value=\&quot;[dict get $form $field]\&quot;&quot;&quot;
       }
       append line &quot; /&gt;&lt;/TD&gt;&lt;/TR&gt;&quot;
       my puts $line
     }
     my puts &quot;&lt;/TABLE&gt;&quot;
     my puts [my html footer]
 	}
 }
</pre> <p><b>Variable</b></p>
<dl> 
<dt>variable <b>ChannelRegister</b></dt> 
 
<dt>variable <b>reply</b></dt> 
<dd>A dictionary which will converted into the MIME headers of the reply</dd> 
<dt>variable <b>request</b></dt> 
<dd>A dictionary containing the SCGI transformed HTTP headers for the request</dd>
</dl>
<p><b>Delegate</b></p>
<dl> 
<dt>delegate <b>&lt;server&gt;</b></dt> 
<dd>The server object which spawned this reply</dd>
</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>constructor</b> <i>ServerObj</i> ?<i>args</i>?</dt> 
 
<dt>method <b>destructor</b> ?<i>dictargs</i>?</dt> 
<dd>clean up on exit</dd> 
<dt>method <b>ChannelRegister</b> ?<i>args</i>?</dt> 
<dd>Registers a channel to be closed by the close method</dd> 
<dt>method <b>close</b></dt> 
<dd>Close channels opened by this object</dd> 
<dt>method <b>Log_Dispatched</b></dt> 
<dd>Record a dispatch event</dd> 
<dt>method <b>dispatch</b> <i>newsock</i> <i>datastate</i></dt> 
<dd>Accept the handoff from the server object of the socket <i>newsock</i> and feed it the state <i>datastate</i>. Fields the <i>datastate</i> are looking for in particular are: <p>* <b>mixin</b> - A key/value list of slots and classes to be mixed into the object prior to invoking <b>Dispatch</b>.</p> <p>* <b>http</b> - A key/value list of values to populate the object's <i>request</i> ensemble</p> <p>All other fields are passed along to the <b>clay</b> structure of the object.</p> </dd> 
<dt>method <b>Dispatch</b></dt> 
 
<dt>method <b>html_header</b> <i>title</i> ?<i>args</i>?</dt> 
 
<dt>method <b>html_footer</b> ?<i>args</i>?</dt> 
 
<dt>method <b>error</b> <i>code</i> ?<i>msg</i> <b></b>? ?<i>errorInfo</i> <b></b>?</dt> 
 
<dt>method <b>content</b></dt> 
<dd>REPLACE ME: This method is the &quot;meat&quot; of your application. It writes to the result buffer via the &quot;puts&quot; method and can tweak the headers via &quot;clay put header_reply&quot;</dd> 
<dt>method <b>EncodeStatus</b> <i>status</i></dt> 
<dd>Formulate a standard HTTP status header from he string provided.</dd> 
<dt>method <b>log</b> <i>type</i> ?<i>info</i> <b></b>?</dt> 
 
<dt>method <b>CoroName</b></dt> 
 
<dt>method <b>DoOutput</b></dt> 
<dd>Generates the the HTTP reply, streams that reply back across <i>chan</i>, and destroys the object.</dd> 
<dt>method <b>FormData</b></dt> 
<dd>For GET requests, converts the QUERY_DATA header into a key/value list. For POST requests, reads the Post data and converts that information to a key/value list for application/x-www-form-urlencoded posts. For multipart posts, it composites all of the MIME headers of the post to a singular key/value list, and provides MIME_* information as computed by the <b>mime</b> package, including the MIME_TOKEN, which can be fed back into the mime package to read out the contents.</dd> 
<dt>method <b>PostData</b> <i>length</i></dt> 
<dd>Stream <i>length</i> bytes from the <i>chan</i> socket, but only of the request is a POST or PUSH. Returns an empty string otherwise.</dd> 
<dt>method <b>Session_Load</b></dt> 
<dd>Manage session data</dd> 
<dt>method <b>puts</b> <i>line</i></dt> 
<dd>Appends the value of <i>string</i> to the end of <i>reply_body</i>, as well as a trailing newline character.</dd> 
<dt>method <b>RequestFind</b> <i>field</i></dt> 
 
<dt>method <b>request</b> <i>subcommand</i> ?<i>args</i>?</dt> 
 
<dt>method <b>reply</b> <i>subcommand</i> ?<i>args</i>?</dt> 
 
<dt>method <b>reset</b></dt> 
<dd>Clear the contents of the <i>reply_body</i> variable, and reset all headers in the <b>reply</b> structure back to the defaults for this object.</dd> 
<dt>method <b>timeOutCheck</b></dt> 
<dd>Called from the <b>http::server</b> object which spawned this reply. Checks to see if too much time has elapsed while waiting for data or generating a reply, and issues a timeout error to the request if it has, as well as destroy the object and close the <i>chan</i> socket.</dd> 
<dt>method <b>timestamp</b></dt> 
<dd>Return the current system time in the format:</dd>
</dl> <pre>%a, %d %b %Y %T %Z</pre> <h3>CLASS HTTPD::SERVER</h3>
<p><i>ancestors</i>: <b>httpd::mime</b></p>
<p><b>Variable</b></p>
<dl> 
<dt>variable <b>template</b></dt> 
 
<dt>variable <b>url_patterns</b></dt> 

</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>constructor</b> <i>args</i> ?<i>port</i> <b>auto</b>? ?<i>myaddr</i> <b>127.0.0.1</b>? ?<i>string</i> <b>auto</b>? ?<i>name</i> <b>auto</b>? ?<i>doc_root</i> <b></b>? ?<i>reverse_dns</i> <b>0</b>? ?<i>configuration_file</i> <b></b>? ?<i>protocol</i> <b>HTTP/1.1</b>?</dt> 
 
<dt>method <b>destructor</b> ?<i>dictargs</i>?</dt> 
 
<dt>method <b>connect</b> <i>sock</i> <i>ip</i> <i>port</i></dt> 
<dd>Reply to an open socket. This method builds a coroutine to manage the remainder of the connection. The coroutine's operations are driven by the <b>Connect</b> method.</dd> 
<dt>method <b>ServerHeaders</b> <i>ip</i> <i>http_request</i> <i>mimetxt</i></dt> 
 
<dt>method <b>Connect</b> <i>uuid</i> <i>sock</i> <i>ip</i></dt> 
<dd>This method reads HTTP headers, and then consults the <b>dispatch</b> method to determine if the request is valid, and/or what kind of reply to generate. Under normal cases, an object of class <b>::http::reply</b> is created, and that class's <b>dispatch</b> method. This action passes control of the socket to the reply object. The reply object manages the rest of the transaction, including closing the socket.</dd> 
<dt>method <b>counter</b> <i>which</i></dt> 
<dd>Increment an internal counter.</dd> 
<dt>method <b>CheckTimeout</b></dt> 
<dd>Check open connections for a time out event.</dd> 
<dt>method <b>debug</b> ?<i>args</i>?</dt> 
 
<dt>method <b>dispatch</b> <i>data</i></dt> 
<dd>Given a key/value list of information, return a data structure describing how the server should reply.</dd> 
<dt>method <b>Dispatch_Default</b> <i>reply</i></dt> 
<dd>Method dispatch method of last resort before returning a 404 NOT FOUND error. The default behavior is to look for a file in <i>DOCUMENT_ROOT</i> which matches the query.</dd> 
<dt>method <b>Dispatch_Local</b> <i>data</i></dt> 
<dd>Method dispatch method invoked prior to invoking methods implemented by plugins. If this method returns a non-empty dictionary, that structure will be passed to the reply. The default is an empty implementation.</dd> 
<dt>method <b>Headers_Local</b> <i>varname</i></dt> 
<dd>Introspect and possibly modify a data structure destined for a reply. This method is invoked before invoking Header methods implemented by plugins. The default implementation is empty.</dd> 
<dt>method <b>Headers_Process</b> <i>varname</i></dt> 
<dd>Introspect and possibly modify a data structure destined for a reply. This method is built dynamically by the <b>plugin</b> method.</dd> 
<dt>method <b>HostName</b> <i>ipaddr</i></dt> 
<dd>Convert an ip address to a host name. If the server/ reverse_dns flag is false, this method simply returns the IP address back. Internally, this method uses the <i>dns</i> module from tcllib.</dd> 
<dt>method <b>log</b> ?<i>args</i>?</dt> 
<dd>Log an event. The input for args is free form. This method is intended to be replaced by the user, and is a noop for a stock http::server object.</dd> 
<dt>method <b>plugin</b> <i>slot</i> ?<i>class</i> <b></b>?</dt> 
<dd>Incorporate behaviors from a plugin. This method dynamically rebuilds the <b>Dispatch</b> and <b>Headers</b> method. For every plugin, the server looks for the following entries in <i>clay plugin/</i>: <p><i>load</i> - A script to invoke in the server's namespace during the <b>plugin</b> method invokation.</p> <p><i>dispatch</i> - A script to stitch into the server's <b>Dispatch</b> method.</p> <p><i>headers</i> - A script to stitch into the server's <b>Headers</b> method.</p> <p><i>thread</i> - A script to stitch into the server's <b>Thread_start</b> method.</p> </dd> 
<dt>method <b>port_listening</b></dt> 
<dd>Return the actual port that httpd is listening on.</dd> 
<dt>method <b>PrefixNormalize</b> <i>prefix</i></dt> 
<dd>For the stock version, trim trailing /'s and *'s from a prefix. This method can be replaced by the end user to perform any other transformations needed for the application.</dd> 
<dt>method <b>source</b> <i>filename</i></dt> 
 
<dt>method <b>start</b></dt> 
<dd>Open the socket listener.</dd> 
<dt>method <b>stop</b></dt> 
<dd>Shut off the socket listener, and destroy any pending replies.</dd> 
<dt>method <b>SubObject {} db</b></dt> 
 
<dt>method <b>SubObject {} default</b></dt> 
 
<dt>method <b>template</b> <i>page</i></dt> 
<dd>Return a template for the string <i>page</i></dd> 
<dt>method <b>TemplateSearch</b> <i>page</i></dt> 
<dd>Perform a search for the template that best matches <i>page</i>. This can include local file searches, in-memory structures, or even database lookups. The stock implementation simply looks for files with a .tml or .html extension in the ?doc_root? directory.</dd> 
<dt>method <b>Thread_start</b></dt> 
<dd>Built by the <b>plugin</b> method. Called by the <b>start</b> method. Intended to allow plugins to spawn worker threads.</dd> 
<dt>method <b>Uuid_Generate</b></dt> 
<dd>Generate a GUUID. Used to ensure every request has a unique ID. The default implementation is:</dd>
</dl> <pre>   return [::clay::uuid generate]
</pre> <dl> 
<dt>method <b>Validate_Connection</b> <i>sock</i> <i>ip</i></dt> 
<dd>Given a socket and an ip address, return true if this connection should be terminated, or false if it should be allowed to continue. The stock implementation always returns 0. This is intended for applications to be able to implement black lists and/or provide security based on IP address.</dd>
</dl> <h3>CLASS HTTPD::SERVER::DISPATCH</h3>
<p><i>ancestors</i>: <b>httpd::server</b></p>
<p>Provide a backward compadible alias</p> <h3>CLASS HTTPD::CONTENT.REDIRECT</h3>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>reset</b></dt> 
 
<dt>method <b>content</b></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.CACHE</h3>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>Dispatch</b></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.TEMPLATE</h3>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>content</b></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.FILE</h3>
<p>Class to deliver Static content When utilized, this class is fed a local filename by the dispatcher</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>FileName</b></dt> 
 
<dt>method <b>DirectoryListing</b> <i>local_file</i></dt> 
 
<dt>method <b>content</b></dt> 
 
<dt>method <b>Dispatch</b></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.EXEC</h3>
<p><b>Variable</b></p>
<dl> 
<dt>variable <b>exename</b></dt> 

</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>CgiExec</b> <i>execname</i> <i>script</i> <i>arglist</i></dt> 
 
<dt>method <b>Cgi_Executable</b> <i>script</i></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.PROXY</h3>
<p><i>ancestors</i>: <b>httpd::content.exec</b></p>
<p>Return data from an proxy process</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>proxy_channel</b></dt> 
 
<dt>method <b>proxy_path</b></dt> 
 
<dt>method <b>ProxyRequest</b> <i>chana</i> <i>chanb</i></dt> 
 
<dt>method <b>ProxyReply</b> <i>chana</i> <i>chanb</i> ?<i>args</i>?</dt> 
 
<dt>method <b>Dispatch</b></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.CGI</h3>
<p><i>ancestors</i>: <b>httpd::content.proxy</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>FileName</b></dt> 
 
<dt>method <b>proxy_channel</b></dt> 
 
<dt>method <b>ProxyRequest</b> <i>chana</i> <i>chanb</i></dt> 
 
<dt>method <b>ProxyReply</b> <i>chana</i> <i>chanb</i> ?<i>args</i>?</dt> 
 
<dt>method <b>DirectoryListing</b> <i>local_file</i></dt> 
<dd>For most CGI applications a directory list is vorboten</dd>
</dl> <h3>CLASS HTTPD::PROTOCOL.SCGI</h3>
<p>Return data from an SCGI process</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>EncodeStatus</b> <i>status</i></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.SCGI</h3>
<p><i>ancestors</i>: <b>httpd::content.proxy</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>scgi_info</b></dt> 
 
<dt>method <b>proxy_channel</b></dt> 
 
<dt>method <b>ProxyRequest</b> <i>chana</i> <i>chanb</i></dt> 
 
<dt>method <b>ProxyReply</b> <i>chana</i> <i>chanb</i> ?<i>args</i>?</dt> 

</dl> <h3>CLASS HTTPD::SERVER.SCGI</h3>
<p><i>ancestors</i>: <b>httpd::server</b></p>
<p>Act as an SCGI Server</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>debug</b> ?<i>args</i>?</dt> 
 
<dt>method <b>Connect</b> <i>uuid</i> <i>sock</i> <i>ip</i></dt> 

</dl> <h3>CLASS HTTPD::CONTENT.WEBSOCKET</h3>
<p>Upgrade a connection to a websocket</p> <h3>CLASS HTTPD::PLUGIN</h3>
<p>httpd plugin template</p> <h3>CLASS HTTPD::PLUGIN.DICT_DISPATCH</h3>
<p>A rudimentary plugin that dispatches URLs from a dict data structure</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>Dispatch_Dict</b> <i>data</i></dt> 
<dd>Implementation of the dispatcher</dd> 
<dt>method <b>uri {} add</b> <i>vhosts</i> <i>patterns</i> <i>info</i></dt> 
 
<dt>method <b>uri {} direct</b> <i>vhosts</i> <i>patterns</i> <i>info</i> <i>body</i></dt> 

</dl> <h3>CLASS HTTPD::REPLY.MEMCHAN</h3>
<p><i>ancestors</i>: <b>httpd::reply</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>output</b></dt> 
 
<dt>method <b>DoOutput</b></dt> 
 
<dt>method <b>close</b></dt> 

</dl> <h3>CLASS HTTPD::PLUGIN.LOCAL_MEMCHAN</h3>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>local_memchan</b> <i>command</i> ?<i>args</i>?</dt> 
 
<dt>method <b>Connect_Local</b> <i>uuid</i> <i>sock</i> ?<i>args</i>?</dt> 
<dd>A modified connection method that passes simple GET request to an object and pulls data directly from the reply_body data variable in the object Needed because memchan is bidirectional, and we can't seem to communicate that the server is one side of the link and the reply is another</dd>
</dl> <h2>AUTHORS</h2>
<p>Sean Woods</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>network</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>TclOO, WWW, http, httpd, httpserver, services</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2018 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
