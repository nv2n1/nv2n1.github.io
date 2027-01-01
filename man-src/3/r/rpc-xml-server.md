---
title: "RPC::XML::Server(3)"
name: "rpc-xml-server"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-xml-server/"
description: "RPC::XML::Server – A server base-class for XML-RPC"
---

<p>RPC::XML::Server – A server base-class for XML-RPC</p> <h2>SYNOPSIS</h2>
<pre><code>    use RPC::XML::Server;
    ...
    $srv = RPC::XML::Server-&gt;new(port =&gt; 9000);
    # Several of these, most likely:
    $srv-&gt;add_method(...);
    ...
    $srv-&gt;server_loop; # Never returns</code></pre><h2>DESCRIPTION</h2>
<p>This is both a base-class for developing XML-RPC servers, and a working server class in its own right. It is built upon the <b>RPC::XML</b> data classes, and defaults to using <b>HTTP::Daemon</b> for the communication layer.</p> <h2>SUBROUTINES/METHODS</h2>
<p>Use of the <b>RPC::XML::Server</b> is based on an object model. A server is instantiated from the class, methods (subroutines) are made public by adding them through the object interface, and then the server object is responsible for dispatching requests (and possibly for the HTTP listening, as well).</p> <h3>Static Methods</h3>
<p>These methods are static to the package, and are used to provide external access to internal settings:</p>
<dl> 
<dt>INSTALL_DIR</dt> 
<dd>Returns the directory that this module is installed into. This is used by methods such as <b>add_default_methods</b> to locate the XPL files that are shipped with the distribution.</dd> 
<dt>version</dt> 
<dd>Returns the version string associated with this package.</dd> 
<dt>product_tokens</dt> 
<dd>This returns the identifying string for the server, in the format &quot;NAME/VERSION&quot; consistent with other applications such as Apache and <b>LWP</b>. It is provided here as part of the compatibility with <b>HTTP::Daemon</b> that is required for effective integration with <b>Net::Server</b>.</dd>
</dl> <h3>Methods</h3>
<p>The following are object (non-static) methods. Unless otherwise explicitly noted, all methods return the invoking object reference upon success, and a non-reference error string upon failure.</p>
<p>See &quot;Content Compression&quot; below for details of how the server class manages gzip-based compression and expansion of messages.</p>
<dl> 
<dt>new(OPTIONS)</dt> 
<dd>Creates a new object of the class and returns the blessed reference. Depending on the options, the object will contain some combination of an HTTP listener, a pre-populated <b>HTTP::Response</b> object, a <b>RPC::XML::ParserFactory</b>-generated object, and a dispatch table with the set of default procedures pre-loaded. The options that <b>new</b> accepts are passed as a hash of key/value pairs (not a hash reference). The accepted options are:</dd>
</dl> <dl> 
<dt><b>no_http</b></dt> 
<dd>If passed with a &quot;true&quot; value, prevents the creation and storage of the <b>HTTP::Daemon</b> object. This allows for deployment of a server object in other environments. Note that if this is set, the <b>server_loop</b> method described below will silently attempt to use the <b>Net::Server</b> module.</dd> 
<dt><b>no_default</b></dt> 
<dd>If passed with a &quot;true&quot; value, prevents the loading of the default procedures provided with the <b>RPC::XML</b> distribution. These may be later loaded using the <b>add_default_methods</b> interface described later. The procedures themselves are described below (see &quot;The Default Procedures Provided&quot;).</dd> 
<dt><b>path</b></dt> 
 
<dt><b>host</b></dt> 
 
<dt><b>port</b></dt> 
 
<dt><b>queue</b></dt> 
<dd>These four are specific to the HTTP-based nature of the server. The <b>path</b> argument sets the additional URI path information that clients would use to contact the server. Internally, it is not used except in outgoing status and introspection reports. The <b>host</b>, <b>port</b> and <b>queue</b> arguments are passed to the <b>HTTP::Daemon</b> constructor if they are passed. They set the hostname, TCP/IP port, and socket listening queue, respectively. They may also be used if the server object tries to use <b>Net::Server</b> as an alternative server core.</dd> 
<dt><b>xpl_path</b></dt> 
<dd>If you plan to add procedures/methods/functions to the server object by passing filenames to the <b>add_method</b>/<b>add_procedure</b>/<b>add_function</b> calls, this argument may be used to specify one or more additional directories to be searched when the passed-in filename is a relative path. The value for this must be an array reference. See also the <b>add_*</b> and <b>xpl_path</b> methods, below.</dd> 
<dt><b>timeout</b></dt> 
<dd>Specify a value (in seconds) for the <b>HTTP::Daemon</b> server to use as a timeout value when reading request data from an inbound connection. The default value is 10 seconds. This value is not used except by <b>HTTP::Daemon</b>.</dd> 
<dt><b>auto_methods</b></dt> 
<dd>If specified and set to a true value, enables the automatic searching for a requested remote method/procedure/function that is unknown to the server object handling the request. If set to &quot;no&quot; (or not set at all), then a request for an unknown function causes the object instance to report an error. If the routine is still not found, the error is reported. Enabling this is a security risk, and should only be permitted by a server administrator with fully informed acknowledgement and consent.</dd> 
<dt><b>auto_updates</b></dt> 
<dd>If specified and set to a &quot;true&quot; value, enables the checking of the modification time of the file from which a method/procedure/function was originally loaded. If the file has changed, the method is re-loaded before execution is handed off. As with the auto-loading of methods, this represents a security risk, and should only be permitted by a server administrator with fully informed acknowledgement and consent.</dd> 
<dt><b>parser</b></dt> 
<dd>If this parameter is passed, its value is expected to be an array reference. The contents of that array are passed to the <b>new</b> method of the <b>RPC::XML::ParserFactory</b> class, which creates the parser object that the server object caches for its use. See the <b>RPC::XML::ParserFactory</b> manual page for a list of recognized parameters to the constructor.</dd> 
<dt><b>message_file_thresh</b></dt> 
<dd>If this key is passed, the value associated with it is assumed to be a numerical limit to the size of in-memory messages. Any out-bound request that would be larger than this when stringified is instead written to an anonynous temporary file, and spooled from there instead. This is useful for cases in which the request includes <b>RPC::XML::base64</b> objects that are themselves spooled from file-handles. This test is independent of compression, so even if compression of a request would drop it below this threshold, it will be spooled anyway. The file itself is created via File::Temp with &quot;UNLINK&quot; set, so once it is freed the disk space is immediately freed.</dd> 
<dt><b>message_temp_dir</b></dt> 
<dd>If a message is to be spooled to a temporary file, this key can define a specific directory in which to open those files. If this is not given, then the &quot;tmpdir&quot; method from the <b>File::Spec</b> package is used, instead.</dd> 
<dt><b>fault_code_base</b></dt> 
<dd>Specify a base integer value that is added to the numerical codes for all faults the server can return. See &quot;Server Faults&quot; for the list of faults that are built-in to the server class. This allows an application to &quot;move&quot; the <b>RPC::XML::Server</b> pre-defined fault codes out of the way of codes that the application itself may generate. <p>Note that this value is <b>not</b> applied to any faults specified via the next option, &quot;fault_table&quot;. It is assumed that the developer has already applied any offset to those codes.</p> </dd> 
<dt><b>fault_table</b></dt> 
<dd>Specify one or more fault types to either add to or override the built-in set of faults for the server object. The value of this parameter is a hash reference whose keys are the fault type and whose values are either a scalar (which is taken to be the numerical code) or a list reference with two elements (the code followed by the string). See &quot;Server Faults&quot; for the list of faults that are built-in to the server class, and for more information on defining your own.</dd>
</dl> <p>Any other keys in the options hash not explicitly used by the constructor are copied over verbatim onto the object, for the benefit of sub-classing this class. All internal keys are prefixed with &quot;__&quot; to avoid confusion. Feel free to use this prefix only if you wish to re-introduce confusion.</p> <dl> 
<dt>url</dt> 
<dd>This returns the HTTP URL that the server will be responding to, when it is in the connection-accept loop. If the server object was created without a built-in HTTP listener, then this method returns &quot;undef&quot;.</dd> 
<dt>requests</dt> 
<dd>Returns the number of requests this server object has marshalled. Note that in multi-process environments (such as Apache or Net::Server::PreFork) the value returned will only reflect the messages dispatched by the specific process itself.</dd> 
<dt>response</dt> 
<dd>Each instance of this class (and any subclasses that do not completely override the &quot;new&quot; method) creates and stores an instance of <b>HTTP::Response</b>, which is then used by the <b>HTTP::Daemon</b> or <b>Net::Server</b> processing loops in constructing the response to clients. The response object has all common headers pre-set for efficiency. This method returns a reference to that object.</dd> 
<dt>started([BOOL])</dt> 
<dd>Gets and possibly sets the clock-time when the server starts accepting connections. If a value is passed that evaluates to true, then the current clock time is marked as the starting time. In either case, the current value is returned. The clock-time is based on the internal <b>time</b> command of Perl, and thus is represented as an integer number of seconds since the system epoch. Generally, it is suitable for passing to either <b>localtime</b> or to the &quot;time2iso8601&quot; routine exported by the <b>RPC::XML</b> package.</dd> 
<dt>timeout(INT)</dt> 
<dd>You can call this method to set the timeout of new connections after they are received. This function returns the old timeout value. If you pass in no value then it will return the old value without modifying the current value. The default value is 10 seconds.</dd> 
<dt>server_fault(STRING, STRING)</dt> 
<dd>Create a <b>RPC::XML::fault</b> object of the specified type, optionally including the second (string) parameter. See &quot;Server Faults&quot; for the list of faults defined by <b>RPC::XML::Server</b> (as well as documentation on creating your own).</dd> 
<dt>add_method(FILE | HASHREF | OBJECT)</dt> 
 
<dt>add_procedure(FILE | HASHREF | OBJECT)</dt> 
 
<dt>add_function(FILE | HASHREF | OBJECT)</dt> 
<dd>This adds a new published method/procedure/function to the server object that invokes it. The new method may be specified in one of three ways: as a filename, a hash reference or an existing object (generally of either <b>RPC::XML::Procedure</b>, <b>RPC::XML::Method</b> or <b>RPC::XML::Function</b> classes). <p>If passed as a hash reference, the following keys are expected:</p> </dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>The published (externally-visible) name for the method.</dd> 
<dt><b>version</b></dt> 
<dd>An optional version stamp. Not used internally, kept mainly for informative purposes.</dd> 
<dt><b>hidden</b></dt> 
<dd>If passed and evaluates to a &quot;true&quot; value, then the method should be hidden from any introspection API implementations. This parameter is optional, the default behavior being to make the method publically-visible.</dd> 
<dt><b>code</b></dt> 
<dd>A code reference to the actual Perl subroutine that handles this method. A symbolic reference is not accepted. The value can be passed either as a reference to an existing routine, or possibly as a closure. See &quot;How Procedures are Called&quot; for the semantics the referenced subroutine must follow.</dd> 
<dt><b>signature</b></dt> 
<dd>A list reference of the signatures by which this routine may be invoked. Every method has at least one signature. Though less efficient for cases of exactly one signature, a list reference is always used for sake of consistency.</dd> 
<dt><b>help</b></dt> 
<dd>Optional documentation text for the method. This is the text that would be returned, for example, by a <b>system.methodHelp</b> call (providing the server has such an externally-visible method).</dd>
</dl> <p>If a file is passed, then it is expected to be in the XML-based format, described in the <b>RPC::XML::Procedure</b> page (see RPC::XML::Procedure). If the name passed is not an absolute pathname, then the file will be searched for in any directories specified when the object was instantiated, then in the directory into which this module was installed, and finally in the current working directory. If the operation fails, the return value will be a non-reference, an error message. Otherwise, the return value is the object reference.</p>
<p>The <b>add_method</b>, <b>add_function</b> and <b>add_procedure</b> calls are essentialy identical unless called with hash references. Both files and objects contain the information that defines the type (method vs. procedure) of the functionality to be added to the server. If <b>add_method</b> is called with a file that describes a procedure, the resulting addition to the server object will be a <b>RPC::XML::Procedure</b> object, not a method object.</p>
<p>For more on the creation and manipulation of procedures and methods as objects, see RPC::XML::Procedure.</p> <dl> 
<dt>delete_method(NAME)</dt> 
 
<dt>delete_procedure(NAME)</dt> 
 
<dt>delete_function(NAME)</dt> 
<dd>Delete the named method/procedure/function from the calling object. Removes the entry from the internal table that the object maintains. If the method is shared across more than one server object (see &quot;share_methods&quot;), then the underlying object for it will only be destroyed when the last server object releases it. On error (such as no method by that name known), an error string is returned. <p>The <b>delete_procedure</b> and <b>delete_function</b> calls are identical, supplied for the sake of symmetry. All calls return the matched object regardless of its underlying type.</p> </dd> 
<dt>list_methods</dt> 
 
<dt>list_procedures</dt> 
 
<dt>list_functions</dt> 
<dd>This returns a list of the names of methods and procedures the server current has published. Note that the returned values are not the method objects, but rather the names by which they are externally known. The &quot;hidden&quot; status of a method is not consulted when this list is created; all methods and procedures known are listed. The list is not sorted in any specific order. <p>The <b>list_procedures</b> and <b>list_functions</b> calls are provided for symmetry. All calls list all published routines on the calling server object, regardless of underlying type.</p> </dd> 
<dt>xpl_path([LISTREF])</dt> 
<dd>Get and/or set the object-specific search path for &quot;*.xpl&quot; files (files that specify methods) that are specified in calls to <b>add_method</b>, above. If a list reference is passed, it is installed as the new path (each element of the list being one directory name to search). Regardless of argument, the current path is returned as a list reference. When a file is passed to <b>add_method</b>, the elements of this path are searched first, in order, before the installation directory or the current working directory are searched.</dd> 
<dt>get_method(NAME)</dt> 
 
<dt>get_procedure(NAME)</dt> 
 
<dt>get_function(NAME)</dt> 
<dd>Returns a reference to an object of the class <b>RPC::XML::Method</b>, <b>RPC::XML::Function</b> or <b>RPC::XML::Procedure</b>, which is the current binding for the published method NAME. If there is no such method known to the server, then &quot;undef&quot; is returned. Note that this is a referent to the object as stored on the server object itself, and thus changes to it could affect the behavior of the server. <p>The <b>get_procedure</b> and <b>get_function</b> calls are provided for symmetry. All will return the same object for NAME, regardless of the underlying type.</p> </dd> 
<dt>server_loop(HASH)</dt> 
<dd>Enters the connection-accept loop, which generally does not return. This is the &quot;accept()&quot;-based loop of <b>HTTP::Daemon</b> if the object was created with an instance of that class as a part. Otherwise, this enters the run-loop of the <b>Net::Server</b> class. It listens for requests, and marshalls them out via the &quot;dispatch&quot; method described below. It answers HTTP-HEAD requests immediately (without counting them on the server statistics) and efficiently by using a cached <b>HTTP::Response</b> object. <p>Because infinite loops requiring a &quot;HUP&quot; or &quot;KILL&quot; signal to terminate are generally in poor taste, the <b>HTTP::Daemon</b> side of this sets up a localized signal handler which causes an exit when triggered. By default, this is attached to the &quot;INT&quot; signal. If the <b>Net::Server</b> module is being used instead, it provides its own signal management.</p> <p>The arguments, if passed, are interpreted as a hash of key/value options (not a hash reference, please note). For <b>HTTP::Daemon</b>, only one is recognized:</p> </dd>
</dl> <dl> 
<dt><b>signal</b></dt> 
<dd>If passed, should be the traditional name for the signal that should be bound to the exit function. If desired, a reference to an array of signal names may be passed, in which case all signals will be given the same handler. The user is responsible for not passing the name of a non-existent signal, or one that cannot be caught. If the value of this argument is 0 (a &quot;false&quot; value) or the string &quot;NONE&quot;, then the signal handler will <i>not</i> be installed, and the loop may only be broken out of by killing the running process (unless other arrangements are made within the application).</dd>
</dl> <p>The options that <b>Net::Server</b> responds to are detailed in the manual pages for that package. All options passed to &quot;server_loop&quot; in this situation are passed unaltered to the &quot;run()&quot; method in <b>Net::Server</b>.</p> <dl> 
<dt>dispatch(REQUEST)</dt> 
<dd>This is the server method that actually manages the marshalling of an incoming request into an invocation of a Perl subroutine. The parameter passed in may be one of: a scalar containing the full XML text of the request, a scalar reference to such a string, or a pre-constructed <b>RPC::XML::request</b> object. Unless an object is passed, the text is parsed with any errors triggering an early exit. Once the object representation of the request is on hand, the parameter data is extracted, as is the method name itself. The call is sent along to the appropriate subroutine, and the results are collated into an object of the <b>RPC::XML::response</b> class, which is returned. Any non-reference return value should be presumed to be an error string. <p>The dispatched method may communicate error in several ways. First, any non-reference return value is presumed to be an error string, and is encoded and returned as an <b>RPC::XML::fault</b> response. The method is run under an &quot;eval()&quot;, so errors conveyed by $@ are similarly encoded and returned. As a special case, a method may explicitly &quot;die()&quot; with a fault response, which is passed on unmodified.</p> </dd> 
<dt>add_default_methods([DETAILS])</dt> 
<dd>This method adds all the default methods (those that are shipped with this extension) to the calling server object. The files are denoted by their &quot;*.xpl&quot; extension, and are installed into the same directory as this <b>Server.pm</b> file. The set of default methods are described below (see &quot;The Default Methods Provided&quot;). <p>If any names are passed as a list of arguments to this call, then only those methods specified are actually loaded. If the &quot;*.xpl&quot; extension is absent on any of these names, then it is silently added for testing purposes. Note that the methods shipped with this package have file names without the leading &quot;status.&quot; part of the method name. If the very first element of the list of arguments is &quot;except&quot; (or &quot;-except&quot;), then the rest of the list is treated as a set of names to <i>not</i> load, while all others do get read. The <b>Apache::RPC::Server</b> module uses this to prevent the loading of the default &quot;system.status&quot; method while still loading all the rest of the defaults. (It then provides a more Apache-centric status method.)</p> <p>Note that there are no symmetric calls in this case. The provided API is implemented as methods, and thus only this interface is provided.</p> </dd> 
<dt>add_methods_in_dir(DIR [, DETAILS])</dt> 
 
<dt>add_procedures_in_dir(DIR [, DETAILS])</dt> 
 
<dt>add_functions_in_dir(DIR [, DETAILS])</dt> 
<dd>This is exactly like <b>add_default_methods</b> above, save that the caller specifies which directory to scan for &quot;*.xpl&quot; files. In fact, the <b>add_default_methods</b> routine simply calls this routine with the installation directory as the first argument. The definition of the additional arguments is the same as above. <p><b>add_procedures_in_dir</b> and <b>add_functions_in_dir</b> are provided for symmetry.</p> </dd> 
<dt>share_methods(SERVER, NAMES)</dt> 
 
<dt>share_procedures(SERVER, NAMES)</dt> 
 
<dt>share_functions(SERVER, NAMES)</dt> 
<dd>The calling server object shares the methods/procedures/functions listed in <b>NAMES</b> with the source-server passed as the first object. The source must derive from this package in order for this operation to be permitted. At least one method must be specified, and all are specified by name (not by object reference). Both objects will reference the same exact <b>RPC::XML::Procedure</b> (or derivative thereof) object in this case, meaning that call-statistics and the like will reflect the combined data. If one or more of the passed names are not present on the source server, an error message is returned and none are copied to the calling object. <p>Alternately, one or more of the name parameters passed to this call may be regular-expression objects (the result of the <b>qr</b> operator). Any of these detected are applied against the list of all available methods known to the source server. All matching ones are inserted into the list (the list is pared for redundancies in any case). This allows for easier addition of whole classes such as those in the &quot;system.*&quot; name space (via &quot;qr/^system[.]/&quot;), for example. There is no substring matching provided. Names listed in the parameters to this routine must be either complete strings or regular expressions.</p> <p>The <b>share_procedures</b> and <b>share_functions</b> calls are provided for symmetry.</p> </dd> 
<dt>copy_methods(SERVER, NAMES)</dt> 
 
<dt>copy_procedures(SERVER, NAMES)</dt> 
 
<dt>copy_functions(SERVER, NAMES)</dt> 
<dd>These behave like the methods <b>share_*</b> above, with the exception that the calling object is given a clone of each method, rather than referencing the same exact method as the source server. The code reference part of the method is shared between the two, but all other data are copied (including a fresh copy of any list references used) into a completely new <b>RPC::XML::Procedure</b> (or derivative) object, using the &quot;clone()&quot; method from that class. Thus, while the calling object has the same methods available, and is re-using existing code in the Perl runtime, the method objects (and hence the statistics and such) are kept separate. As with the above, an error is flagged if one or more are not found. <p>This routine also accepts regular-expression objects with the same behavior and limitations. Again, <b>copy_procedures</b> and <b>copy_functions</b> are provided for symmetry.</p> </dd>
</dl> <h3>Specifying Server-Side Remote Procedures</h3>
<p>Specifying the methods themselves can be a tricky undertaking. Some packages (in other languages) delegate a specific class to handling incoming requests. This works well, but it can lead to routines not intended for public availability to in fact be available. There are also issues around the access that the methods would then have to other resources within the same running system.</p>
<p>The approach taken by <b>RPC::XML::Server</b> (and the <b>Apache::RPC::Server</b> subclass of it) require that remote procedures be explicitly published in one of the several ways provided. Procedures may be added directly within code by using <b>add_procedure</b>/<b>add_method</b>/<b>add_function</b> as described above, with full data provided for the code reference, signature list, etc. The <b>add_*</b> technique can also be used with a file that conforms to a specific XML-based format (detailed in the manual page for the <b>RPC::XML::Procedure</b> class, see RPC::XML::Procedure). Entire directories of files may be added using <b>add_methods_in_dir</b>, which merely reads the given directory for files that appear to be method definitions.</p> <h3>The Three Types of Procedures</h3>
<p>There are three types of procedures that <b>RPC::XML::Server</b> marshalls calls to. All are provided by the <b>RPC::XML::Procedure</b> module. You should not need to load or reference this module directly, as loading <b>RPC::XML::Server</b> (or a derivative) makes it available. The three types are:</p>
<dl> 
<dt>Methods (<b>RPC::XML::Method</b>)</dt> 
<dd>Code that is considered a &quot;method&quot; by the server is called as though it were, in fact, a method in that class. The first argument in the list is the server object itself, with the arguments to the call making up the rest of the list. The server checks the signature of the method against the arguments list before the call is made. See below (&quot;How Procedures Are Called&quot;) for more on the invocation of code as methods.</dd> 
<dt>Procedures (<b>RPC::XML::Procedure</b>)</dt> 
<dd>Code that is considered a &quot;procedure&quot; by the server is called like a normal (non-method) subroutine call. The server object is not injected into the arguments list. The signature of the procedure is checked again the list of arguments before the call is made, as with methods.</dd> 
<dt>Functions (<b>RPC::XML::Function</b>)</dt> 
<dd>Lastly, code that is considered a &quot;function&quot; is the simplest of the three: it does not have the server object injected into the arguments list, and no check of signatures is done before the call is made. It is the responsibility of the function to properly understand the arguments list, and to return a value that the caller will understand.</dd>
</dl>
<p>There is (currently) no version that is called like a method but ignores signatures like a function.</p> <h3>How Procedures Are Called</h3>
<p>When a routine is called via the server dispatcher, it is called with the arguments that the client request passed. Depending on whether the routine is considered a &quot;function&quot;, a &quot;procedure&quot; or a &quot;method&quot;, there may be an extra argument at the head of the list. The extra argument is present when the routine being dispatched is part of a <b>RPC::XML::Method</b> object. The extra argument is a reference to a <b>RPC::XML::Server</b> object (or a subclass thereof). This is derived from a hash reference, and will include these special keys:</p>
<dl> 
<dt>method_name</dt> 
<dd>This is the name by which the method was called in the client. Most of the time, this will probably be consistent for all calls to the server-side method. But it does not have to be, hence the passing of the value.</dd> 
<dt>signature</dt> 
<dd>This is the signature that was used, when dispatching. Perl has a liberal view of lists and scalars, so it is not always clear what arguments the client specifically has in mind when calling the method. The signature is an array reference containing one or more datatypes, each a simple string. The first of the datatypes specifies the expected return type. The remainder (if any) refer to the arguments themselves.</dd> 
<dt>peerfamily</dt> 
<dd>This is the address family, &quot;AF_INET&quot; or &quot;AF_INET6&quot;, of a network address of the client that has connected and made the current request. It is required for unpacking &quot;peeraddr&quot; properly.</dd> 
<dt>peeraddr</dt> 
<dd>This is the address part of a packed <b>SOCKADDR_IN</b> or <b>SOCKADDR_IN6</b> structure, as returned by &quot;pack_sockaddr_in&quot; in Socket or &quot;pack_sockaddr_in6&quot; in Socket, which contains the address of the client that has connected and made the current request. This is provided &quot;raw&quot; in case you need it. While you could re-create it from &quot;peerhost&quot;, it is readily available in both this server environment and the <b>Apache::RPC::Server</b> environment and thus included for convenience. Apply &quot;inet_ntop&quot; in Socket to &quot;peerfamily&quot; and this value to obtain textual representation of the address.</dd> 
<dt>peerhost</dt> 
<dd>This is the address of the remote (client) end of the socket, in &quot;x.x.x.x&quot; (dotted-quad) format. If you wish to look up the clients host-name, you can use this to do so or utilize the encoded structure above directly.</dd> 
<dt>peerport</dt> 
<dd>This is the port of the remote (client) end of the socket, taken from the <b>SOCKADDR_IN</b> structure.</dd> 
<dt>request</dt> 
<dd>The HTTP::Request object for this request. Can be used to read HTTP headers sent by the client (&quot;X-Forwarded-For&quot; for your access checks, for example).</dd>
</dl>
<p>Those keys should only be referenced within method code itself, as they are not set on the server object outside of that context.</p>
<p>Note that by passing the server object reference first, method-classed routines are essentially expected to behave as actual methods of the server class, as opposed to ordinary functions. Of course, they can also discard the initial argument completely.</p>
<p>The routines should not make (excessive) use of global variables, for obvious reasons. When the routines are loaded from XPL files, the code is created as a closure that forces execution in the <b>RPC::XML::Procedure</b> package (unless the XPL specifies a namespace, see RPC::XML::Procedure). If the code element of a procedure/method is passed in as a direct code reference by one of the other syntaxes allowed by the constructor, the package may well be different. Thus, routines should strive to be as localized as possible, independent of specific namespaces. If a group of routines are expected to work in close concert, each should explicitly set the namespace with a &quot;package&quot; declaration as the first statement within the routines themselves.</p> <h3>The Default Methods Provided</h3>
<p>The following methods are provided with this package, and are the ones installed on newly-created server objects unless told not to. These are identified by their published names, as they are compiled internally as anonymous subroutines and thus cannot be called directly:</p>
<dl> 
<dt><b>system.identity</b></dt> 
<dd>Returns a <b>string</b> value identifying the server name, version, and possibly a capability level. Takes no arguments.</dd> 
<dt><b>system.introspection</b></dt> 
<dd>Returns a series of <b>struct</b> objects that give overview documentation of one or more of the published methods. It may be called with a <b>string</b> identifying a single routine, in which case the return value is a <b>struct</b>. It may be called with an <b>array</b> of <b>string</b> values, in which case an <b>array</b> of <b>struct</b> values, one per element in, is returned. Lastly, it may be called with no input parameters, in which case all published routines are documented. Note that routines may be configured to be hidden from such introspection queries.</dd> 
<dt><b>system.listMethods</b></dt> 
<dd>Returns a list of the published methods or a subset of them as an <b>array</b> of <b>string</b> values. If called with no parameters, returns all (non-hidden) method names. If called with a single <b>string</b> pattern, returns only those names that contain the string as a substring of their name (case-sensitive, and this is <i>not</i> a regular expression evaluation).</dd> 
<dt><b>system.methodHelp</b></dt> 
<dd>Takes either a single method name as a <b>string</b>, or a series of them as an <b>array</b> of <b>string</b>. The return value is the help text for the method, as either a <b>string</b> or <b>array</b> of <b>string</b> value. If the method(s) have no help text, the string will be null.</dd> 
<dt><b>system.methodSignature</b></dt> 
<dd>As above, but returns the signatures that the method accepts, as <b>array</b> of <b>string</b> representations. If only one method is requests via a <b>string</b> parameter, then the return value is the corresponding array. If the parameter in is an <b>array</b>, then the returned value will be an <b>array</b> of <b>array</b> of <b>string</b>.</dd> 
<dt><b>system.multicall</b></dt> 
<dd>This is a simple implementation of composite function calls in a single request. It takes an <b>array</b> of <b>struct</b> values. Each <b>struct</b> has at least a &quot;methodName&quot; member, which provides the name of the method to call. If there is also a &quot;params&quot; member, it refers to an <b>array</b> of the parameters that should be passed to the call.</dd> 
<dt><b>system.status</b></dt> 
<dd>Takes no arguments and returns a <b>struct</b> containing a number of system status values including (but not limited to) the current time on the server, the time the server was started (both of these are returned in both ISO 8601 and UNIX-style integer formats), number of requests dispatched, and some identifying information (hostname, port, etc.).</dd>
</dl>
<p>In addition, each of these has an accompanying help file in the &quot;methods&quot; sub-directory of the distribution.</p>
<p>These methods are installed as &quot;*.xpl&quot; files, which are generated from files in the &quot;methods&quot; directory of the distribution using the <b>make_method</b> tool (see make_method). The files there provide the Perl code that implements these, their help files and other information.</p> <h3>Content Compression</h3>
<p>The <b>RPC::XML::Server</b> class now supports compressed messages, both incoming and outgoing. If a client indicates that it can understand compressed content, the server will use the <b>Compress::Zlib</b> (available from CPAN) module, if available, to compress any outgoing messages above a certain threshold in size (the default threshold is set to 4096 bytes). The following methods are all related to the compression support within the server class:</p>
<dl> 
<dt>compress</dt> 
<dd>Returns a false value if compression is not available to the server object. This is based on the availability of the <b>Compress::Zlib</b> module at start-up time, and cannot be changed.</dd> 
<dt>compress_thresh([MIN_LIMIT])</dt> 
<dd>Return or set the compression threshold value. Messages smaller than this size in bytes will not be compressed, even when compression is available, to save on CPU resources. If a value is passed, it becomes the new limit and the old value is returned.</dd>
</dl> <h3>Spooling Large Messages</h3>
<p>If the server anticipates handling large out-bound messages (for example, if the hosted code returns large Base64 values pre-encoded from file handles), the &quot;message_file_thresh&quot; and &quot;message_temp_dir&quot; settings may be used in a manner similar to <b>RPC::XML::Client</b>. Specifically, the threshold is used to determine when a message should be spooled to a filehandle rather than made into an in-memory string (the <b>RPC::XML::base64</b> type can use a filehandle, thus eliminating the need for the data to ever be completely in memory). An anonymous temporary file is used for these operations.</p>
<p>Note that the message size is checked before compression is applied, since the size of the compressed output cannot be known until the full message is examined. It is possible that a message will be spooled even if its compressed size is below the threshold, if the uncompressed size exceeds the threshold.</p>
<dl> 
<dt>message_file_thresh</dt> 
 
<dt>message_temp_dir</dt> 
<dd>These methods may be used to retrieve or alter the values of the given keys as defined earlier for the &quot;new&quot; method.</dd>
</dl> <h3>Server Faults</h3>
<p>Previous versions of this library had a very loosely-organized set of fault codes that a server might return in certain (non-fatal) error circumstances. This has been replaced by a more configurable, adjustable system to allow users to better integrate the server-defined faults with any that their application may produce. It also allows for the definition of additional fault types so that the same mechanism for formatting the pre-defined faults can be used within sub-classes and user applications.</p>
<p>The server method <b>server_fault</b> is used to generate <b>RPC::XML::fault</b> objects for these situations. It takes one or two arguments, the first being the name of the type of fault to create and the second being the specific message. If a fault is defined with a static message, the second argument may be skipped (and will be ignored if passed).</p>
<p>In addition to defining their own faults, a user may override the definition of any of the server's pre-defined faults.</p>
<p><i>Defining faults</i></p>
<p>The user may define their own faults using the &quot;fault_table&quot; argument to the constructor of the server class being instantiated. They may also override any of the pre-defined faults (detailed in the next section) by providing a new definition for the name.</p>
<p>The value of the &quot;fault_table&quot; argument is a hash reference whose keys are the names of the faults and whose values are one of two types:</p>
<dl> 
<dt>An integer</dt> 
<dd>If the value for the key is a scalar, it is assumed to be an integer and will be used as the fault code. When the fault is created, the message argument (the second parameter) will be used verbatim as the fault message.</dd> 
<dt>A 2-element list reference</dt> 
<dd>If the value is a list reference, it is assumed to have two elements: the first is the integer fault code to use, and the second is a message &quot;template&quot; string to use as the fault message. If the string contains the sequence %s, this will be replaced with the message argument (the second parameter) passed to <b>server_fault</b>. If that sequence is not in the string, then the fault message is considered static and the message argument is ignored.</dd>
</dl>
<p>An example of defining faults:</p>

<pre>    my $server = RPC::XML::Server-&gt;new(
        ...
        fault_table =&gt; {
            limitexceeded =&gt; [ 500 =&gt; 'Call limit exceeded' ],
            accessdenied  =&gt; [ 600 =&gt; 'Access denied: %s' ],
            serviceclosed =&gt; 700
        },
        ...
    );
</pre>
<p>In this example, the fault-type &quot;limitexceeded&quot; is defined as having a fault code of 500 and a static message of &quot;Call limit exceeded&quot;. The next fault defined is &quot;accessdenied&quot;, which has a code of 600 and message that starts with &quot;Access denied:&quot; and incorporates whatever message was passed in to the fault creation. The last example defines a fault called &quot;serviceclosed&quot; that has a code of 700 and uses any passed-in message unaltered.</p>
<p><i>Server-defined faults</i></p>
<p>The <b>RPC::XML::Server</b> class defines the following faults and uses them internally. You can override the codes and messages for these by including them in the table passed as a &quot;fault_table&quot; argument. The faults fall into three groups:</p>
<dl> 
<dt>Request Initialization</dt> 
<dd>Faults in this group stem from the initialization of the request and the parsing of the XML. The codes for this group fall in the range 100-199.</dd> 
<dt>Method Resolution</dt> 
<dd>This group covers problems with mapping the request to a known method or function on the server. These codes will be in the range 200-299.</dd> 
<dt>Execution</dt> 
<dd>Lastly, these faults are for problems in actually executing the requested code. Their codes are in the range 300-399.</dd>
</dl>
<p>The faults, and the phases they apply to, are:</p>
<dl> 
<dt>badxml (Request Initialization)</dt> 
<dd>This fault is sent back to the client when the XML of the request did not parse as a valid XML-RPC request. <p>The code is 100, and the message is of the form, &quot;XML parse error: %s&quot;. The specific error from the XML parser is included in the message.</p> </dd> 
<dt>badmethod (Method Resolution)</dt> 
<dd>This fault is sent when the requested method is unknown to the server. No method has been configured on the server by that name. <p>The code is 200, and the message is of the form, &quot;Method lookup error: %s&quot;. The name of the method and other information is included in the message.</p> </dd> 
<dt>badsignature (Method Resolution)</dt> 
<dd>If a method is known on the server, but there is no signature that matches the sequence of arguments passed, this fault is returned. This fault cannot be triggered by server-side code configured via <b>RPC::XML::Function</b>, as no signature-checking is done for those. <p>The code is 201, and the message is of the form, &quot;Method signature error: %s&quot;. The name of the method and the signature of the arguments is included in the message.</p> </dd> 
<dt>execerror (Execution)</dt> 
<dd>This fault relates back to the client any exception thrown by the remote code during execution. If the invoked code returned their error in the form of a <b>RPC::XML::fault</b> object, that fault is returned instead. Otherwise, the value of $@ is used in the message of the fault that gets generated. <p>The code is 300, and the message is of the form, &quot;Code execution error: %s&quot;. The actual text of the exception thrown is included in the message.</p> </dd>
</dl>
<p>There is one special server-fault whose code and message cannot be overridden. If a call is made to <b>server_fault</b> for an unknown type of fault, the returned object will have a code of &quot;-1&quot; and a message stating that the fault-type is unknown. The message will include both the requested type-name and any message (if any) that was passed in.</p>
<p><i>Adjusting the server-defined codes</i></p>
<p>If you just want to &quot;move&quot; the range of codes that the server uses out of the way of your application's own faults, this can be done with the &quot;fault_code_base&quot; parameter when constructing the server object. The value of the parameter must be an integer, and it is added to the value of all existing fault codes. For example, a value of 10000 would make the code for the &quot;badxml&quot; fault be 10100, the code for &quot;badmethod&quot; be 10200, etc.</p>
<p>This is applied before any user-defined faults are merged in, so their code values will not be affected by this value.</p> <h2>DIAGNOSTICS</h2>
<p>Unless explicitly stated otherwise, all methods return some type of reference on success, or an error string on failure. Non-reference return values should always be interpreted as errors unless otherwise noted.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rpc-xml at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=RPC-XML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=RPC-XML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RPC-XML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RPC-XML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/RPC-XML&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/RPC-XML&gt;</p> </li> <li>Source code on GitHub <p>&lt;http://github.com/rjray/rpc-xml&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This file and the code within are copyright (c) 2011 by Randy J. Ray.</p>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>SEE ALSO</h2>
<p>RPC::XML, RPC::XML::Client, RPC::XML::ParserFactory</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &quot;&lt;rjray@blackperl.com&gt;&quot;</p>
