---
title: "Web::MREST(3)"
name: "web-mrest"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest/"
description: "Web::MREST – Minimalistic REST server"
---

<p>Web::MREST – Minimalistic REST server</p> <h2>VERSION</h2>
<p>Version 0.290</p> <h3>Development status</h3>
<p>Web::MREST is currently in &quot;Alpha - feature freeze&quot;. There are almost certainly bugs lurking in the code, but all features have been implemented.</p> <h2>SYNOPSIS</h2>
<p>To take this module for a spin, execute this command:</p><pre><code>    $ mrest-standalone</code></pre><p>Leave this running, and from another console start the command-line client:</p><pre><code>    $ mrest-cli</code></pre><p>In the CLI client, type e.g.</p><pre><code>    Web::MREST::CLI::Parser&gt; get /</code></pre><p>A 'GET' request will be sent for the root resource and the CLI client will display a representation of the response.</p><p>A similar result can be obtained using "curl":</p><pre><code>     curl -v http://localhost:5000/ -X GET -H "Content-Type: application/json"</code></pre><p>For more information on using the CLI client, see Web::MREST::CLI.</p><h2>DESCRIPTION</h2>
<p>MREST stands for &quot;minimalistic&quot; or &quot;mechanical&quot; REST server. (Mechanical because it relies on Web::Machine.)</p>
<p>Web::MREST provides a fully functional REST server that can be started with a simple command. Without modification, the server provides a set of generalized resources that can be used to demonstrate how the REST server works, or for testing.</p>
<p>Developers can use Web::MREST as a platform for implementing their own REST servers, as described below. App::Dochazka::REST is a &quot;real-world&quot; example of such a server.</p>
<p>For an introduction to REST and Web Services, see Web::MREST::WebServicesIntro.</p> <h2>RFC2616 AS A STATE MACHINE</h2>
<p>RFC2616 is, of course, the HTTP 1.1 standard - not a state machine. But the authors of &quot;Web Machine&quot; (which was originally implemented in Erlang) had a neat idea to represent it as a state machine and use this to implement a server for providing web services.</p>
<p>Web::Machine is, of course, the Perl port of Web Machine.</p>
<p>Web::MREST relies on Web::Machine to implement RFC2616. Web::MREST can be thought of as an additional abstraction layer over Web::Machine.</p>
<p>By itself, Web::Machine is not a server. It does not listen on a port, for example. Instead, it is designed to work (via Plack) with a PSGI-compliant web server.</p>
<p>The web server hands incoming requests over to Web::Machine, which runs the requests through its state machine. (The Web::Machine authors refer to the state machine as &quot;the FSM.&quot;) The best way to grasp the state machine is to envision it as a flow-chart. At each &quot;decision node&quot; of the flow-chart - where flow can go in one of two directions - Web::Machine calls the method corresponding to that node. Each node is designated by a letter and a number: e.g. F7, O18, etc.</p>
<p>The flow-chart implemented by the FSM can be found here &lt;http://...&gt; - you are encouraged to have that open for reference while reading this documentation and implementing your REST server.</p> <h2>SERVER STARTUP AND INHERITANCE SCHEME</h2> <h3>Standalone mode</h3>
<p>As stated above, Web::MREST is capable of operating independently. To try it out, start up the server like this:</p>

<pre>    $ mrest-standalone
</pre>
<p>And then point your browser to</p>

<pre>    http://localhost:5000
</pre>
<p>If you look inside the &quot;mrest-standlone&quot; script, you will see that it is just a wrapper for the &quot;mrest&quot; script, which takes two mandatory options. The first, &quot;--distro&quot;, is the name of the distribution in whose sharedir it should look for configuration files. The second, &quot;--module&quot;, is the name of the application's resource module, i.e. the ultimate module in the chain of inheritance.</p>
<p>In standalone mode, the actual command that is run is:</p>

<pre>    mrest --distro=Web::MREST --module=Web::MREST::Dispatch
</pre>
<p>which causes the chain of inheritance to be built up as follows:</p>
<dl> 
<dt>&quot;bin/mrest&quot;</dt> 
<dd>calls &quot;Web::Machine-&gt;new&quot;; the Web::Machine object is blessed into Web::MREST::Dispatch</dd> 
<dt>Web::MREST::Dispatch</dt> 
<dd>inherits from Web::MREST::Entity</dd> 
<dt>Web::MREST::Entity</dt> 
<dd>inherits from Web::MREST::Resource</dd> 
<dt>Web::MREST::Resource</dt> 
<dd>inherits from Web::Machine::Resource</dd>
</dl>
<p>When you browse to &quot;http://0:5000&quot; in standalone mode, you get a list of the sample REST resources that are available. For more information on these, see &quot;config/dispatch_Config.pm&quot;.</p> <h3>With your application</h3>
<p>Starting the server with your application is the same as described in &quot;Standalone mode&quot;, above, except that you replace &quot;Web-MREST&quot; with the name of your distribution and &quot;Web::MREST::Dispatch&quot; with the name of your ultimate resource module.</p>

<pre>    $ mrest YourApp-MREST YourApp::MREST::Dispatch
</pre>
<p>For example, here we are starting the server with the distribution &quot;YourApp-MREST&quot;, which is presumed to implement a chain of inheritance similar to Web::MREST's, i.e.:</p>

<pre>    Web::MREST -&gt; YourApp::MREST::Resource -&gt; YourApp::MREST::Dispatch
</pre>
<p>Thanks to this arrangement, the application developer can customize Web::MREST - i.e., not only providing her own resources and handlers, but even altering how the state machine operates, if necessary - by providing her own chain of inheritance and overriding various methods within it.</p>
<p><i>Recapitulation</i></p>
<p>Since the above is quite important, let's go over it again:</p>
<p>The Web::MREST documentation will always refer to your application either as the &quot;application&quot; or as &quot;YourApp&quot;. The application should take the form of a Perl distribution, which should have:</p>
<ul> <li>a distribution sharedir</li> <li>a resource module, &quot;YourApp::Resource&quot;.</li> <li>a dispatch module, &quot;YourApp::Dispatch&quot;</li>
</ul>
<p>For now, just think of these three components as &quot;black boxes&quot;. We will cover their contents later.</p>
<p>The server (i.e. your application), is started by executing the &quot;mrest&quot; executable with the name of your application's distribution and the name of its dispatch module, which should be the ultimate module in the chain of inheritance.</p>

<pre>    $ mrest --distro YourApp --module YourApp::Dispatch
</pre>
<p>Under the hood the startup script, which can be reviewed at &quot;bin/mrest&quot;, does essentially this:</p>

<pre>    use Web::Machine;
    Web::Machine-&gt;new(
        resource =&gt; 'YourApp::Dispatch',
    )-&gt;to_app;
</pre>
<p>There are two key points concerning the Web::Machine object constructed by call to &quot;Web::Machine-&gt;new&quot;:</p>
<dl> 
<dt>1. the object is blessed into &quot;YourApp::Dispatch&quot;</dt> 
 
<dt>2. the object is a Plack application</dt> 

</dl> <h2>INHERITANCE SCHEME</h2>
<p>As seen in the previous section, &quot;YourApp&quot; inherits from Web::MREST via a chain of inheritance. Here is the chain implemented by Web::MREST:</p>

<pre>    -&gt; Web::MREST::Dispatch
        -&gt; Web::MREST::Entity
            -&gt; Web::MREST::Resource 
                -&gt; Web::Machine::Resource
                    -&gt; Plack::Component
</pre>
<p>Assuming YourApp has its authentication and authorization routines in YourApp::Resource and its resource definitions and handlers in YourApp::Dispatch, the chain for YourApp would look like this:</p>

<pre>    -&gt; YourApp::Dispatch
        -&gt; YourApp::Resource
            -&gt; Web::MREST::Entity
                -&gt; Web::MREST::Resource 
                    -&gt; Web::Machine::Resource
                        -&gt; Plack::Component
</pre>
<p>(In other words, YourApp::Dispatch and YourApp::Resource replace Web::MREST::Dispatch, which is just a demo.)</p>
<p>When Web::Machine reaches a given node in the FSM, it calls the corresponding method on that Web::Machine object. Since the object is blessed into &quot;YourApp::Dispatch&quot;, that module is where Perl will start to look for the method.</p>
<p>If the method is not found at the lowest level, Perl follows the chain of inheritance &quot;upward&quot;. The highest level, Plack::Component, is shown only for completeness - Web::MREST::Resource and Web::MREST::Entity implement all the methods that your resource module might (or should) want to override.</p>
<p>Readers who are not well-versed in writing Perl applications that use inheritance are referred to the fine Perl manuals such as &quot;perlootut&quot;.</p> <h2>STATE MACHINE INTRODUCTION</h2>
<p>At this point we have enough background information to begin to grasp the state machine. (Instead of writing &quot;state machine&quot; we will follow the Web::Machine convention of referring to it as the &quot;FSM&quot;.) This section presents selected features and nodes of the FSM, how Web::MREST implements them, and how to use them. The discourse proceeds in the order in which the methods are called when an HTTP request enters the FSM. We can envision these method calls as decision nodes of a flow-chart, or &quot;cogs&quot; of the FSM.</p>
<p>And we needn't just imagine the flow-chart - it actually exists and can be downloaded from .... If you want to understand how Web::Machine and Web::MREST work, this document is of fundamental importance. Hereinafter it will be referred to as &quot;the FSM diagram&quot;.</p>
<p>As you can see in the FSM diagram, each FSM cog has a code like &quot;B6&quot;, for ease of reference.</p> <h2>POLICIES AND FEATURES</h2>
<p>Web::Machine implements the FSM, and that's all it does. In particular, it imposes no policies on distributions that use it. By taking this approach, Web::Machine maximizes its range of potential uses.</p>
<p>Powerful as it is, Web::Machine can be confusing to use. When I started writing my first application based on it, I found myself wanting an intermediate module between my application and Web::Machine - something that would make Web::Machine a little more friendly.</p>
<p>Web::MREST is that module. It builds on Web::Machine in an effort to provide certain additional features. Inevitably, this means imposing some policies (i.e., limitations) on users. To me that seems like an acceptable trade-off.</p> <h3>Path dispatch</h3>
<p>A key part of any web application is &quot;path dispatch&quot; (i.e. URI translation), which answers the question: &quot;how are URIs mapped to resources?&quot;</p>
<p>Although Web::Machine provides a way to specify handlers for various media types that may appear in request and response entities, it provides no way of getting from the URI to the handler. Web::MREST bridges this gap by providing a system of resource definitions (see &quot;Resource definitions&quot;, below).</p>
<p>The definition of each resource specifies the URI-to-resource mapping and provides the name of the resource's handler method. Internally, Web::MREST uses a single Path::Router object to parse URIs.</p>
<p>Before any URIs can be parsed, this Path::Router object must be initialized. This is done in Web::MREST::Resource, in the &quot;service_available&quot; method. That method checks the scalar variable that is supposed to contain the Path::Router object and, if needed, calls the &quot;init_router&quot; method to initialize it.</p>
<p>In the Web::MREST demo application, &quot;init_router&quot; is implemented in Web::MREST::Dispatch.</p> <h3>Resource handlers</h3>
<p>The Web::Machine documentation mentions &quot;handlers&quot; but doesn't go into any detail on how to write them. Web::MREST not only provides some working resource handlers, but also implements a paradigm for writing them.</p>
<p>In this paradigm, the handler is called as a method, just like any of the other methods in the chain of inheritance. (To avoid namespace issues, it is recommended that handler method names start with &quot;handler_&quot;.) The name of the method is specified in the resource definition.</p>
<p>The handler method is called twice - in other words, there are two passes. In the first pass, the handler is called with the argument 1 (scalar value) and is expected to return a boolean value indicating whether the resource exists.</p>
<p>In the second pass, indicated by the argument 2 (scalar value), the handler is expected to return a &quot;App::CELL::Status&quot; object. This object (rendered in JSON) becomes the response entity unless overrided by a declared status (see &quot;mrest_declare_status&quot; in Web::MREST::Resource.</p>
<p><b>N.B.:</b> The request entity is not available to the handler (via &quot;$self-&quot;context-&gt;{request_entity}&gt; until the second pass!</p> <h3>Status objects</h3>
<p>As mentioned in the previous section, App::CELL::Status objects are returned by resource handlers. Not only that - Web::MREST tries its best to <i>always</i> return an App::CELL::Status object in the response entity.</p>
<p>Actually, it is not the object itself that is returned, but a JSON representation of its underlying data structure. From this, the object can easily be reconstituted on the client side by doing</p>

<pre>    my $status = $JSON-&gt;decode( $response_entity );
    bless $status, 'App::CELL::Status';
</pre>
<p>For more on what status objects can do, see App::CELL::Status, App::CELL, and App::CELL::Guide.</p> <h3>Error statuses</h3>
<p>Web::Machine always tries to return the proper HTTP status code in the response. The application developer will likely need to &quot;force&quot; a code in certain cases. For example, the request may be &quot;malformed&quot; in a way that is not discoverable until the handler runs. Or, caught exceptions may need to be exposed to the client with &quot;500 - Internal Error&quot;.</p>
<p>Also, the RFC says</p>

<pre>    . . . the server SHOULD include an entity containing an explanation of the
    error situation, and whether it is a temporary or permanent condition.
</pre>
<p>Clearly, then, a mechanism is needed for providing such explanations and indicating whether the error is temporary or permanent. And that mechanism should enable an arbitrary status code to be declared.</p>
<p>By itself, Web::Machine does not really provide such a mechanism. What it does provide is a mechanism for &quot;forcing&quot; an arbitrary status code (e.g. &quot;404 - Not Found&quot;) by returning a scalar reference. This mechanism has two disadvantages:</p>
<dl> 
<dt>it is only available at certain junctions of the FSM</dt> 
<dd>I wanted a way to &quot;declare&quot; a status code at any point and be certain that Web::Machine won't change it later on.</dd> 
<dt>there is no obvious way to provide an explanation of the error</dt> 
<dd>Web::Machine considers this an implementation detail.</dd>
</dl>
<p>Hence, Web::MREST provides the &quot;mrest_declare_status&quot; method. To learn how to call it and how it works, see Web::MREST::Resource.</p> <h2>THE FINE STATE MACHINE</h2>
<p>In this section we take a detailed look at the FSM by considering some common scenarios. For our purposes these are &quot;GET&quot;, &quot;POST&quot;, &quot;PUT&quot;, and &quot;DELETE&quot; requests. Handling can differ according to whether or not a &quot;POST&quot; creates a new resource and whether or not the resource is determined to exist.</p> <h3>Part One (sanity checks and information gathering)</h3>
<p>The first few cogs are executed, in the same order, on all requests regardless of method. They can be thought of both as a set of sanity checks and as an information-gathering process.</p>
<p><i>&quot;service_available&quot;</i><i> (B13)</i></p>
<p>The first method call is &quot;service_available&quot;, which is implemented by Web::MREST::Resource and should <i>not</i> be implemented by your application, because it calls &quot;init_router&quot; to ensure that all the resource definitions are loaded and the Path::Router singleton is properly initialized.</p>
<p>This is not really a limitation, however. Whatever code you need to run here can be placed in a method called &quot;mrest_service_available&quot;, which should return a boolean value (i.e. 1 or 0), which determines the return value from the method.</p>
<p>If the service really isn't available, you can return false, which will trigger a &quot;503 Service Not Available&quot; response. Before returning you should do:</p>

<pre>    $self-&gt;mrest_declare_status( explanation =&gt; '...', permanent =&gt; 0 );
</pre>
<p>to provide an explanation of what is going on.</p>
<p>For details, see the &quot;t/503-Service-Unavailable.t&quot; unit test.</p>
<p><i>&quot;known_methods&quot;</i><i> (B12)</i></p>
<p>Returns the list of supported (&quot;known&quot;) methods in &quot;$site-&gt;MREST_SUPPORTED_HTTP_METHODS&quot;. If the request method is not in that list, a &quot;501 Not Implemented&quot; response is returned along with an explanation that the method requested is not supported.</p>
<p>If this behavior is not appropriate, the method can be implemented by the application.</p>
<p><i>&quot;uri_too_long&quot;</i><i> (B11)</i></p>
<p>If the request URI is longer than the value set in the &quot;MREST_MAX_LENGTH_URI&quot; site parameter, the client will receive a &quot;414 Request URI Too Long&quot; response.</p>
<p>To override this behavior, provide your own &quot;uri_too_long&quot; routine in your resource module.</p>
<p>This functionality is demonstrated by the &quot;t/414-Request-URI-Too-Long.t&quot; unit.</p>
<p><i>&quot;allowed_methods&quot;</i><i> (B10)</i></p>
<p>&quot;Is the method allowed on this resource?&quot;</p>
<p>This next routine is where things start to get complicated. According to the Web::Machine::Resource documentation &lt;https://metacpan.org/pod/Web::Machine::Resource#allowed_methods&gt;, we are expected to respond with a list of methods allowed on the resource. To assemble such a list, we must first answer two questions:</p>
<dl> 
<dt>1. Have the resource definitions been loaded?</dt> 
 
<dt>2. Does the URI match a known resource?</dt> 

</dl>
<p>After the server starts, the first time this method is called triggers a call to the &quot;init_router&quot; method, which populates the $resources package variable in &quot;Web::MREST::InitRouter&quot; with all the resource definitions. This is explained in detail in &quot;Resource definitions&quot;. This takes care of the first question.</p>
<p>The second question is answered by &quot;Path::Router&quot;. Once the request has been associated with a known resource, completing our task becomes a matter of getting and returning the set of methods for which the resource is defined.</p>
<p><i>&quot;malformed_request&quot;</i><i> (B9)</i></p>
<p>A true return value from this method triggers a &quot;400 Bad Request&quot; response status. RFC2616 does not stipulate exactly what constitutes a bad request. We already (in allowed_methods) took care of the case when the URI fails to match a known resource, and that includes applying any &quot;validations&quot; properties from the resource definition.</p>
<p>So, in this method (or your overlay) we take the &quot;next step&quot; (whatever that is) in vetting the request. Keep in mind that this method is called before the resource handler. If you have any sanity checks you wish to apply _after_ the URI is matched to a resource but _before_ the resource handler fires, this is the place to put them.</p>
<p>If you would like to keep Web::MREST's implementation of this method (which, for example, pushes the Content-Length and Content-Type information onto the context) and add your own logic, you can put it in &quot;mrest_malformed_request&quot; instead of overriding &quot;malformed_request&quot; itself.</p>
<p>If you intend to return false from this method you should first do this:</p>

<pre>    $self-&gt;mrest_declare_status( explanation =&gt; '...' );
</pre>
<p>to ensure that an explanation is included with the 400 response.</p>
<p><i>&quot;is_authorized&quot;</i><i> (B8)</i></p>
<p>In my mind, &quot;authentication&quot; is the process of determining who the user is, and &quot;authorization&quot; determines if the user is allowed to do what she is asking to do. However, RFC2616 does not make such a clear distinction.</p>
<p>For that reason, it is left to the application to implement this method if needed.</p>
<p><i>&quot;forbidden&quot;</i><i> (B7)</i></p>
<p>The same thoughts as expressed under &quot;is_authorized&quot;, above, apply to this method as well.</p>
<p><i>&quot;valid_content_headers&quot;</i><i> (B6)</i></p>
<p>This is where you vet the &quot;Content-*&quot; headers in the request. If the request contains any invalid &quot;Content-*&quot; headers (i.e., if the '*' part does not appear in &lt;&lt; $site-&gt;MREST_VALID_CONTENT_HEADERS &gt;&gt;), a 501 will be generated.</p>
<p>The content headers are passed to the method in a Hash::MultiValue object.</p>
<p><i>&quot;known_content_type&quot;</i><i> (B5)</i></p>
<p>If the &quot;Content-Type&quot; header is relevant - i.e., if this is a PUT or POST request and if there is a request entity - check it against &lt;&lt; $site-&gt;MREST_SUPPORTED_CONTENT_TYPES &gt;&gt;.</p>
<p><i>&quot;valid_entity_length&quot;</i><i> (B4)</i></p>
<p>A simple routine that compares the entity length (in bytes) with the maximum set in &quot;$site-&gt;MREST_MAX_LENGTH_REQUEST_BODY&quot;.</p>
<p><i>&quot;options&quot;</i><i> (B3)</i></p>
<p>If your application needs to support the &quot;OPTIONS&quot; method, you should implement this yourself - otherwise, ignore it.</p> <h3>Part Two (content negotioation)</h3>
<p>The HTTP standard provides some complicated logic to enable clients and servers to &quot;negotiate&quot; the format (media type), language, encoding, etc. in which content will be passed back and forth. Here in the Web::MREST documentation we gloss over this complexity and focus only on the media type. However, Web::Machine includes methods for handling all the content negotiation decision nodes and the application developer is free to take advantage of them.</p>
<p>That said, Web::MREST itself provides JSON handlers for both the request and the response entities, and should be fully UTF-8 clean. Hopefully, this will save application developers some work. (For more information, see &quot;STATUS OBJECTS AND ERROR HANDLING&quot;.)</p>
<p>The following subsections detail the principal content negotiation methods.</p>
<p><i>&quot;content_types_provided&quot;</i><i></i></p>
<p>As the Web::Machine::Resource documentation states, this method must be implemented (i.e., by the application) - otherwise, &quot;your resource will not be able to return any useful content&quot;.</p>
<p>Quoting further: &quot;This should return an ARRAY of HASH ref pairs where the key is the name of the media type and the value is a CODE ref (or name of a method) which can provide a resource representation in that media type.&quot;</p>
<p>The implementation provided by Web::MREST allows clients to specify (via an &quot;Accept&quot; header) one of two media types:</p>
<dl> 
<dt>&quot;text/html&quot;</dt> 
<dd>Since it is the first hashref pair of the two, it is the default. That means if the incoming request does not have an &quot;Accept&quot; header, the handler specified for &quot;text/html&quot; will be called to generate the response entity.</dd> 
<dt>&quot;application/json&quot;</dt> 
<dd>This is the media type that Web::MREST was written to support, both in request entities and in response entities. However, there is nothing preventing you as the application developer from specifying handlers for other media types.</dd>
</dl>
<p>If the request includes an &quot;Accept&quot; header, but none of the media types specified in it are found in &quot;content_types_provided&quot;, Web::Machine will generate a &quot;406 Not Acceptable&quot; response. (Unfortunately, there is no easy way for Web::MREST or the application to know in advance that this error will be triggered, so it will be returned &quot;bare&quot; - i.e., without any explanatory response entity.)</p>
<p>In the normal case when an acceptable handler exists, it will be called to generate the response - in other words, whatever is returned by the chosen handler becomes the response entity, unless an error occurs inside the handler. In that case, the handler should return a reference to a scalar value (e.g., \400), which Web::Machine will interpret as an HTTP response code. See &quot;STATUS OBJECTS AND ERROR HANDLING&quot;.</p>
<p>For more on response entity generation, see the sections dedicated to the various HTTP methods (&quot;GET&quot;, &quot;PUT&quot;, &quot;POST&quot;, &quot;DELETE&quot;), below.</p>
<p><i>&quot;content_types_accepted&quot;</i><i></i></p>
<p>When the client sends &quot;PUT&quot; or &quot;POST&quot; requests, it will typically provide a 'Content-Type' header specifying the media type of the bytes it is sending in the request body. This content type is compared with the media types returned by this method. If there is no match, Web::Machine returns a &quot;415 Unsupported Media Type&quot; error response. (Unfortunately, there is no easy way for Web::MREST or the application to know in advance that this error will be triggered, so it will be returned &quot;bare&quot; - i.e., without any explanatory response entity.)</p>
<p><i>Other methods</i></p>
<p>For handling character sets, encodings, and languages, Web::Machine provides a number of other content negotiation methods:</p>
<dl> 
<dt>&quot;charsets_provided&quot;</dt> 
 
<dt>&quot;default_charset&quot;</dt> 
 
<dt>&quot;languages_provided&quot;</dt> 
 
<dt>&quot;encodings_provided&quot;</dt> 
 
<dt>&quot;variances&quot;</dt> 

</dl>
<p>However, they are only needed if the application does complex content negotiation.</p> <h3>Part Three (resource existence)</h3>
<p>When we have made it past content negotiation, we know more than just which routines will be used to process the request entity (if any) and generate the response. We have gathered quite a bit of information about the request. All this information has been pushed onto the context, so it is available to all our resource methods, including the resource handler which we will get to presently. This information includes:</p>
<p>(FIXME: verify this list as it is outdated)</p>
<dl> 
<dt>&quot;method&quot;</dt> 
<dd>The request method</dd> 
<dt>&quot;resource_name&quot;</dt> 
<dd>The resource name, which can be used as a key to look up the full resource definition in the $Web::MREST::InitRouter::resources</dd> 
<dt>&quot;handler_name&quot;</dt> 
<dd>The name of the resource handler, e.g. &quot;handler_bugreport&quot;. In Web::MREST, the resource handlers reside in the Web::MREST::Dispatch module.</dd> 
<dt>&quot;uri&quot;</dt> 
<dd>The full URI provided with the request</dd> 
<dt>&quot;uri_base&quot;</dt> 
<dd>The base part of the URI (e.g. &quot;http://localhost:5000/&quot; )</dd> 
<dt>&quot;uri_path&quot;</dt> 
<dd>The relative path to the resource (e.g. &quot;/bugreport&quot;)</dd> 
<dt>&quot;components&quot;</dt> 
<dd>Reference to an array the elements of which are the individual 'components' (i.e., everything between the '/' characters) of the &quot;uri_path&quot;</dd> 
<dt>&quot;mapping&quot;</dt> 
<dd>A hashref mapping resource parameter names (if any) to their values</dd> 
<dt>&quot;content-length&quot;</dt> 
<dd>The content-length header.</dd> 
<dt>&quot;content-type&quot;</dt> 
<dd>The content-type header.</dd>
</dl>
<p>One major piece of information is missing, however: whether the resource exists or not. For that, we have to actually call the resource handler.</p>
<p><i>&quot;resource_exists&quot;</i><i> (G7)</i></p>
<p>The term &quot;resource&quot; is not precisely defined. It can refer to the resource definition (a data structure), the resource handler (a Perl subroutine called as an object method), or an object (set of records) in an underlying database. Or it can refer to all of the above, or to something else. The following paragraphs describe Web::MREST's approach.</p>
<p>By the time control reaches this method, the request URI has already been matched to a resource definition. So the resource handler is known. Since we have no other way of knowing, we ask the resource itself, by calling the handler with the scalar value 1 (i.e. the numeral 1) as the sole argument. This handler call is referred to as the &quot;first pass&quot;.</p>
<p>How the handler is implemented does not concern us. We only ask that it return a boolean value (true or false) when called with this argument. If the return value from the handler is true, we can assume that the handler will be called again (second pass) in the response generation phase - read on.</p> <h3>Part Four (generation of response entity)</h3>
<p>At this point we have</p>
<dl> 
<dt>gathered information about the request and placed it on the context</dt> 
 
<dt>run the resource handler (first pass) to determine resource existence</dt> 

</dl>
<p>Up until now (i.e., through determination of resource existence), the FSM has been a series of steps applied, in the same order, regardless of the HTTP method.</p>
<p>In the sections below, we examine how responses are generated for each of four HTTP methods (&quot;GET&quot;, &quot;PUT&quot;, &quot;POST&quot;, and &quot;DELETE&quot;) when the resource exists and when it doesn't exist.</p>
<p><i>Resource exists</i></p>
<p>&quot;GET&quot;</p>
<dl> 
<dt>1. &quot;content_types_provided&quot; method call</dt> 
<dd>First, &quot;content_types_provided&quot; is called to determine the name of the method that is capable of generating the response in the required format. This method is the one we mean when we refer to the &quot;response generator&quot;.</dd> 
<dt>2. Response generator method call</dt> 
<dd>Second, the response generator is called (from &quot;o18&quot; in Web::Machine::FSM::States). It is expected to always return an App::CELL::Status object. If an error condition is detected, the handler should declare it using &quot;$self-&gt;mrest_declare_status&quot; and then return a &quot;non_ok&quot; status.</dd>
</dl>
<p>&quot;GET&quot; is the only request method that demands a response entity in the format specified by the &quot;Accept&quot; header. For the other methods, response entities are optional, but recommended. In practice, this means that we have to create them ourselves.</p>
<p>&quot;POST&quot;</p>
<p>Here we have two possible paths, depending on the value returned by &quot;post_is_create&quot;:</p>
<dl> 
<dt>&quot;post_is_create&quot; true</dt> 

</dl> <dl> 
<dt>&quot;create_path&quot; and &quot;create_path_after_handler&quot;</dt> 
<dd>If, and only if, &quot;post_is_create&quot; is true, processing continues via &quot;create_path&quot; and &quot;create_path_after_handler&quot;. Depending on the value of the latter, the request handler (determined by consulting &quot;content_types_accepted&quot;) is called either before or after &quot;create_path&quot;. <p>The request handler should stage the response entity in preparation for finalization. The content type can be inferred from &quot;$request-&gt;env-&gt;{'web.machine.context'}&quot;.</p> </dd> 
<dt>Finalization</dt> 
<dd>Request is finalized by a call to &quot;finish_request&quot;.</dd>
</dl> 
<dl> 
<dt>&quot;post_is_create&quot; false</dt> 
<dd>If &quot;post_is_create&quot; returns false, all bets are off. For reasons I do not understand, Web::Machine does not consult &quot;content_types_provided&quot; or &quot;content_types_accepted&quot; on this type of request. The only thing it does is call &quot;process_post&quot;, and so it is up to this method to do whatever needs to be done to generate an entity and get it into the response. <p>Web::MREST helps by making sure that the content type is stored in the context (in the 'content_type' property), so &quot;process_post&quot; can look there for it and generate the response entity accordingly.</p> </dd>
</dl>
<p>&quot;PUT&quot;</p>
<p>On all &quot;PUT&quot; requests, and those &quot;POST&quot; requests that are handled as &quot;PUT&quot; requests (see above), Web::Machine uses the following process:</p>
<dl> 
<dt>&quot;content_types_accepted&quot;</dt> 
<dd>This method is called to determine the name of the method that can process the request body. This method is expected not only to process the request body, but also to generate the response. Therefore, we refer to this method as the &quot;response generator&quot; for &quot;PUT&quot; requests.</dd> 
<dt>Response generator method call</dt> 
<dd>Next, the response generator is called. For &quot;PUT&quot; requests, the response generator is determined from &quot;content_types_accepted&quot; based on the Here again, the method referred to by &quot;content_types_provided&quot; is not called by Web::Machine, but the response generator is free to call &quot;content_types_provided&quot; and find out the method itself, and call it. Or do something else. <p>When &quot;resource_exists&quot; is true, the response generator is called from &quot;o14&quot; in Web::Machine::FSM::States.</p> </dd>
</dl>
<p>Whenever a new resource is created, a &quot;Location&quot; header is added to the response with the URI path of the new resource.</p>
<p>In general, we understand &quot;PUT&quot; to be a request to write to a resource. Typically, this will involve either creating (INSERT) or modifying (UPDATE) one or more database records/objects.</p>
<p>Therefore, it has to be possible for a URI to resolve to a resource that does not yet exist. For example:</p>

<pre>    PUT employee/nick/Bubba
</pre>
<p>There may or may not be an employee by the name of Bubba in the database, but if we have a resource called 'employee/nick/:nick', Path::Router will match it in &quot;allowed_methods&quot; and the resource handler will be called in &quot;resource_exists&quot; - up until this point, the same sequence of method calls is used for &quot;GET&quot;, &quot;POST&quot;, &quot;PUT&quot;, and &quot;DELETE&quot;.</p>
<p>Web::MREST has no way of knowing whether there is an employee named Bubba. It is up to the handler to determine this, and then do an INSERT or UPDATE operation as appropriate. This operation is not expected to fail, but if it does fail the handler should force a 4xx or 5xx status code (and provide an explanation) by calling &quot;$self-&gt;mrest_declare_status&quot;.</p>
<p>If the request causes a new object - and, hence, a new resource - to be created, the handler should cause a &quot;Location&quot; header with the URI of the new resource to be added to the response. This tells Web::Machine to set the response status to &quot;201 Created&quot;.</p>
<p>If the request only modifies an existing object/resource, simply do not add a &quot;Location&quot; header to the response. This will cause Web::Machine to return a &quot;200 OK&quot; status in the response.</p>
<p>&quot;DELETE&quot;</p>
<p>For &quot;DELETE&quot;, two methods are called: &quot;delete_resource&quot; and &quot;delete_completed&quot;. The &quot;delete_resource&quot; method should enact the delete operation and generate the response entity. The second method, &quot;delete_completed&quot;, is for cases when the delete operation cannot be guaranteed to have completed - this method defaults to false, but if it returns true Web::Machine will trigger a &quot;...&quot; response.</p>
<p><i>Resource does not exist</i></p>
<p>&quot;GET&quot;</p>
<p>Request goes to finalization with 404 status.</p>
<p>&quot;POST&quot;</p>
<p>Request goes to &quot;allow_missing_post&quot;, which always returns false in Web::MREST's implementation.</p>
<p>After that, the request goes to finalization with 404 status.</p>
<p>If the</p>
<p>&quot;PUT&quot;</p> <h3>&quot;finish_request&quot;</h3>
<p>The previous sections should suffice for the reader to gain a degree of understanding of how the state machine works for various types of requests, and how Web::MREST interfaces with the response handlers.</p>
<p>The last cog of the FSM is &quot;finish_request&quot;.</p> <h2>IN-DEPTH DISCUSSIONS OF VARIOUS TOPICS</h2> <h3>Resource definitions</h3>
<p>As we read in the &quot;crash course&quot; above, resources are central to what a REST server is and does: the server processes incoming requests. Each request has a URI which resolves (or does not resolve) to a resource. Resources are defined as module variables: each module that contains resource handlers should also define a module variable (via &quot;our $resource_defs = { ... };&quot;) containing the definitions of the resources covered by that module.</p>
<p>The top-level dispatch module, Web::MREST::Dispatch, should implement a method called &quot;init_router&quot; which calls the function</p>

<pre>    Web::MREST::InitRouter::load_resource_defs
</pre>
<p>for all the resource-defining modules. When the first HTTP request comes in, Web::MREST::Resource calls the &quot;init_router&quot; method. This only happens once, ensuring that the resource definitions are fully loaded for the first - and all subsequent - requests.</p>
<p>Each resource definition is a hashref consisting of a number of properties. This definition hashref is itself included in the $resources package hashref, which essentially looks like this:</p>

<pre>    {
        RESOURCE_NAME =&gt; RESOURCE_DEFINTION,
        RESOURCE_NAME =&gt; RESOURCE_DEFINTION,
        RESOURCE_NAME =&gt; RESOURCE_DEFINTION,
    }
</pre>
<p>where &quot;RESOURCE_NAME&quot; is a resource name (a string like '/' or 'docu/text') and &quot;RESOURCE_DEFINITION&quot; is that resource's definition hashref.</p>
<p>The root resource should be defined under the name '/' and top-level resources should have a &quot;parent&quot; property set to this string.</p>
<p>In the resource definition, properties can be specified either as a scalar value, in which case the definition applies to all the methods specified in &quot;$site-&gt;MREST_SUPPORTED_HTTP_METHODS&quot;, or as a hashref in case the given resource is only defined for certain methods.</p>
<p>In the latter case, it is not necessary to define all properties as hashrefs. The set of permitted methods will always be taken from the 'handler' property. For example in this snippet whizzo_resource is only defined for the GET method, and that will be applied to 'foo' (and the rest of this resource's properties) as well.</p>

<pre>    'whizzo_resource' =&gt; {
        'handler' =&gt; {
            'GET' =&gt; 'some_method',
        },
        'foo' =&gt; 'barbazbat',
        ...
    }
</pre>
<p>So 'foo' will only be defined for the GET method.</p>
<p>Examples:</p>

<pre>    'foo_prop' =&gt; 'value applied to all available methods',
    'bar_prop' =&gt; { 
        'GET' =&gt; 'value applied to GET requests', 
        'POST' =&gt; 'value applied to POST requests', 
    },
</pre>
<p>There is one required property, 'handler', which is used to specify the handler(s) for the resource (see the examples below). The value of this property is taken to be the name of a method. This method call looks like this:</p>

<pre>    $self-&gt;$handler
</pre>
<p>and is located in Web::MREST::Resource-&gt;resource_exists</p>
<p>(The inheritance chain is set up in &quot;bin/mrest&quot; - the server startup script - and via &quot;use parent&quot; statements in the various modules that make up the inheritance chain.)</p>
<p>In addition, each resource may have any properties you, the application developer, wish to invest in it. For our 'docu' methods we use the properties 'description' and 'documentation', for example.</p>
<p>Two properties - 'parent' and 'validations' - are exceptions to the above and should never be defined on a per-method basis:</p>

<pre>    - 'validations' contains validation checks to be applied when matching
      URI to resource (for more information, see the Path::Router
      documentation). 
   
    - 'parent' contains the name of the resource's parent resource
      (defaults to '' - the root resource)
    - 'documentation' is reserved for the self-documentation feature
</pre>
<p><i>&quot;Path::Router&quot;</i><i> object initialization</i></p>
<p>When the server starts, the &quot;MREST_RESOURCE_DEFINITIONS&quot; and &quot;MREST_ROOT_RESOURCE&quot; meta parameters are initialized from the configuration file &quot;config/dispatch_MetaConfig.pm&quot; in the Web::MREST distribution.</p>
<p>The application developer will of course want to define her own set of resources. This should be done by manipulating the meta parameters &quot;MREST_RESOURCE_DEFINITIONS&quot; and &quot;MREST_ROOT_RESOURCE&quot;. A good place to do this is in the application's &quot;mrest_init_router&quot; routine.</p>
<p>Here are two approaches to defining the application's resources, depending on whether the application wishes to retain the Web::MREST resources.</p>
<dl> 
<dt>1. retain</dt> 
<dd> <pre>    package MyApp::Resource;
    use Clone 'clone';
    use parent 'Web::MREST::Resource';
    # We assume that the application somehow loads its resource definitions
    # (including the root resource) into a package variable $r_defs -- for
    # example by hard-coding them like this
    my $r_defs = { ... };
    # ----------------------------------------
    # mrest_init_router - called by Web::MREST
    # ----------------------------------------
    sub mrest_init_router {
        my $self = shift;
        # set up the root resource
        $meta-&gt;set( 'MREST_ROOT_RESOURCE', $r_defs-&gt;{''} );
        delete $r_defs-&gt;{''};
        # set up the remaining resources, retaining (but possibly
        # overwriting) the Web::MREST default resources
        my $mrest_defs = clone( $meta-&gt;MREST_RESOURCE_DEFINITIONS );
        foreach my $r_name ( keys %$r_defs ) {
            $mrest_defs-&gt;{$r_name} = $r_defs-&gt;{$r_name};
        }
        $meta-&gt;set( 'MREST_RESOURCE_DEFINITIONS', $mrest_defs );
    }
    </pre> </dd> 
<dt>2. do not retain</dt> 
<dd>This approach is more simple because no &quot;mrest_init_router&quot; need be written. The application should have its own distro sharedir &quot;config/&quot; and therein a file &quot;dispatch_MetaConfig.pm&quot;. Inside that file, the application puts its own resource definitions in the &quot;MREST_RESOURCE_DEFINITIONS&quot; and &quot;MREST_ROOT_RESOURCE&quot; parameters (refer to &quot;config/dispatch_MetaConfig.pm&quot; in the Web::MREST distribution for syntax and semantics). <p>The application's definitions will overlay (i.e. replace) those of Web::MREST. Even in this scenario, some or all of Web::MREST's resources could be used in the application, but only by copy-pasting the definitions and their respective handlers into the application's source code.</p> </dd>
</dl>
<p><i>Tree structure</i></p>
<p>Web::MFILE allows resources to be defined in a tree structure. It is designed to allow a tree structure to be described in a flat configuration file. The &quot;MREST_RESOURCE_DEFINITIONS&quot; hash is keyed on the resource name. Child resources are indicated by including a &quot;parent&quot; property with the name of the parent resource. Care should be exercised not to introduce any circular references.</p>
<p>If a flat structure is desired, simply do not include any &quot;parent&quot; properties in your resource definitions.</p>
<p>The format of &quot;MREST_RESOURCE_DEFINITIONS&quot; hash is documented in &quot;config/dispatch_MetaConfig.pm&quot;.</p>
<p><i>$Web::MREST::InitRouter::resources</i><i></i></p>
<p>The resource definition hashrefs in the dispatch modules are designed to be written and maintained by humans. When the &quot;init_router&quot; method runs, it loops over all the resource definitions and builds up a second hash, $Web::MREST::InitRouter::resources, which contains the same information in a format that is more convenient for automated processing.</p>
<p>Since the resource definitions are a potential source of typographical and semantic errors, you should dump this package variable to the log and examine it to make sure your resource definitions are being processed correctly.</p> <h3>Errors</h3>
<p>As we move through the state machine (i.e. the chain of method calls driven by Web::Machine), we build up a &quot;context&quot; from which we generate the HTTP response. Stated very simply, the response code can either be 'OK' (200) or &quot;something else&quot; - i.e., an error of some kind.</p>
<p>And, indeed, checking for errors accounts for a large portion of what our resource modules do. As RFC2616 explains, errors can be divided into two brought classes: client errors and server errors.</p>
<dl> 
<dt>Client errors (4xx)</dt> 
<dd>Client errors have status codes that start with 4 (e.g. 400, 401, 404). <p>RFC2616 has this to say about them:</p>  <pre>    The 4xx class of status code is intended for cases in which the client
    seems to have erred. Except when responding to a HEAD request, the server
    SHOULD include an entity containing an explanation of the error situation, and
    whether it is a temporary or permanent condition. These status codes are
    applicable to any request method. User agents SHOULD display any included
    entity to the user.
    </pre> </dd> 
<dt>Server errors (5xx)</dt> 
<dd>Server errors have codes beginning with th digit &quot;5&quot;. According to RFC2616, they  <pre>    indicate cases in which the server is aware that it has erred or is
    incapable of performing the request. Except when responding to a HEAD
    request, the server SHOULD include an entity containing an explanation of
    the error situation, and whether it is a temporary or permanent condition.
    User agents SHOULD display any included entity to the user. These response
    codes are applicable to any request method.
    </pre> </dd>
</dl>
<p>The key point here is that it is not sufficient to return a bare 4xx or 5xx response status code. The response should include an entity body with an explanation of the error condition.</p>
<p><i>How to provide explanation in response entity</i></p>
<p>Web::MREST provides a mechanism for adding the explanation to the entity body as called for by RFC2616. At the exact place in your resource module where you discover the error, do something like this:</p>

<pre>    $self-&gt;mrest_declare_status( code =&gt; '400', explanation =&gt; 'You messed up' );
</pre>
<p>This will be converted into the respective App::CELL::Status object and returned in the response entity. The object will have properties like this:</p>

<pre>    { 
        level =&gt; 'ERR',
        code =&gt; 'You messed up',
        payload =&gt; {
            http_code =&gt; '500',
            uri_path =&gt; ... (taken from the context),
            resource_name =&gt; ... (taken from the context),
            found_in =&gt; ... (taken from 'caller'),
            permanent =&gt; JSON::true (the default),
        },
    }
</pre>
<p>Alternatively, you can pass in your own arbitary App::CELL::Status object.</p>
<p>To see how the App::CELL::Status object becomes the response entity, see the &quot;finish_request&quot; method in Web::MREST::Resource.</p> <h3>Context</h3>
<p>Typically referred to as $context, the &quot;MREST context&quot; is a hashref that is built up during the course of request processing. In addition to being used within Web::MREST::Resource, it is always sent as an argument whenever Web::MREST::Resource calls a hook, so the developer can modify it in her implementations of the various hook routines.</p> <h3>Authentication</h3>
<p>Ever since the Big Bad Wolf ate Granny, authentication mechanisms have been prone to abuse by individuals who are willing to lie about their identity.</p>
<p>Humans are good at distinguishing one human from another, provided they can apply all their senses to the task. Computers lack proper senses and are downright awful at this task. Computerized authentication schemes typically operate by presenting the user with one or more hoops to jump through. Whoever succeeds at this task is deemed to be the user. What could go wrong?</p>
<p>Passwords (or passphrases) are the &quot;hoop&quot; most frequently used to authenticate users and keep would-be intruders out. Therefore, a system's security is often gauged by how well it protects user credentials from disclosure. Since usernames are public, the only thing keeping a determined intruder at bay are the passwords, and various measures are taken to protect them.</p>
<p>From the perspective of Web::Machine, authentication is a matter of calling the is_authorized method. If the return value is false, the response will be &quot;401 Unauthorized&quot;. If it is true, request processing continues. Whatever authentication measures the application developer decides to implement should be triggered by this method call.</p>
<p>For more about is_authorized, see the Web::Machine::Resource documentation &lt;https://metacpan.org/pod/Web::Machine::Resource#is_authorized-authorization_header&gt;</p> <h3>Authorization</h3>
<p>Once authentication has determined the user's identity, a related task, authorization, begins. As the name would imply (and the RFC's vague use of the term &quot;authorization&quot; notwithstanding), authorization answers the question:</p>

<pre>    Is this specific user authorized to make this request?
</pre>
<p>Compare this with authentication, which answers a different question:</p>

<pre>    Is this user really who they are purporting to be?
</pre>
<p>Or, even more pithily:</p>

<pre>    Who is this user?
</pre>
<p>Authorization implies a boolean &quot;function&quot; (in both the mathematical and computer science sense) that takes three arguments: the username, the HTTP method, and the resource. Implementation of this function is left to the application developer.</p>
<p>It is worth noting here that Web::Machine provides a &quot;forbidden&quot; method. Since &quot;is_authorized&quot; is already taken for authentication, we can use &quot;forbidden&quot; for authorization. Just be sure to understand thoroughly that a true return value from &quot;forbidden&quot; means &quot;not authorized&quot;.</p> <h3>Customized URI parsing</h3>
<p>While Web::MREST provides for URI parsing using Path::Router, if this is not desired the application developer can parse URIs herself by simply substituting her own &quot;init_router&quot; and &quot;match&quot; methods for the ones provided by Path::Router and Path::Router::Route::Match, respectively.</p>
<p>When request processing enters &quot;resource_exists&quot;, Alternatively, the application developer can overlay the &quot;init_router&quot; routine with one that returns an arbitrary object (stored in $router) that has a &quot;match&quot; method. After that, Web::MREST does</p>

<pre>    my $match = $router-&gt;match( $path );
</pre>
<p>where $path is the relative portion of the URI (i.e. everything left after the &quot;http://myapp.example.com/&quot; part is cut off).</p>
<p>The $match object should provide a &quot;route&quot; method, which should return the definition of the matched resource. See &quot;RESOURCE DEFINITIONS&quot;.</p> <h2>FUNCTIONS IN THIS MODULE</h2> <h3>init</h3>
<p>Do initialization-like things, such as loading configuration parameters. Takes a PARAMHASH which can contain one of the following:</p>
<dl> 
<dt>&quot;distro&quot;</dt> 
<dd>The name of the application distribution from which the distro sharedir will be loaded.</dd> 
<dt>&quot;path&quot;</dt> 
<dd>The name (full path) of a directory containing the application's configuration files.</dd> 
<dt>&quot;hashref&quot;</dt> 
<dd>A reference to a hash containing meta parameters to be loaded.</dd>
</dl> <h3>version</h3>
<p>Accessor method (to be called like a constructor) providing access to $VERSION variable</p>
