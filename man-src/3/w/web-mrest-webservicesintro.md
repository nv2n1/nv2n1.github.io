---
title: "Web::MREST::WebServicesIntro(3)"
name: "web-mrest-webservicesintro"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-webservicesintro/"
description: "Web::MREST::WebServicesIntro – General discussion of REST and Web Services"
---

<p>Web::MREST::WebServicesIntro – General discussion of REST and Web Services</p> <h2>GENERAL DISCUSSION OF REST AND WEB SERVICES</h2>
<p>Before you try to implement a REST server using Web::MREST, you might want to take a look at our &quot;prerequisites&quot;. The heading of each subsection below describes the prerequisite. However, the text under each subsection heading should <b>not</b> be taken as an authoritative discourse on the subject.</p> <h3>Know what Web Services are</h3>
<p>A &quot;Web Service&quot; is a client-server application that uses the HTTP protocol for communications between client and server. More specifically, the client attempts to open a TCP connection to a pre-defined host and port where the server is listening. Once a connection is open, the client and server communicate in HTTP.</p>
<p>Web Services can run on any TCP/IP network - the public Internet is one example, but many Web Services run on corporate intranets, for example. A developer will typically have an isolated testing network on his own machine, etc.</p> <h3>Know what a RESTful Web Service is</h3>
<p>Before you write a REST server, you should probably learn what a REST server is. Here is a crash course.</p>
<p>Even if you _think_ you know what a REST server is, it might be useful to either skim this crash course or, even better, just read Leonard Richardson's paper &lt;http://www.crummy.com/writing/speaking/2008-QCon/act3.html&gt; which this &quot;crash course&quot; attempts to paraphrase.</p>
<p><i>Introduction</i></p>
<p>REST is an approach to implementing client-server software architecture, in which communications between client and server use the HTTP protocol. It turns out that HTTP is &quot;good enough&quot; for many applications, and using it can save a lot of work.</p>
<p>I urge all prospective REST server developers to study and &quot;grok&quot; the Richardson REST Maturity Model &lt;http://www.crummy.com/writing/speaking/2008-QCon/act3.html&gt;, since it is the conceptual basis for this discourse.</p>
<p><i>More than a web server</i></p>
<p>Providing a Web Service implies having a web server. Web::MREST does this for you, with help from Web::Machine and Plack.</p>
<p>But the mere presence of a web server does not make a Web Service &quot;RESTful&quot;.</p>
<p><i>Level 0: tunnelling mechanism</i></p>
<p>Some notorious Web Services - such as those based on the XML-RPC and SOAP technologies - use HTTP as a tunnelling mechanism. In this paradigm, each client message is serialized and sent to the server in the body of a &quot;POST&quot; request. The server always responds with a 200 status code, which in this case signifies no more than that the message was received and processed, and the server's serialized response is placed in the response body.</p>
<p>Richardson calls this &quot;One URI, one HTTP method&quot;.</p>
<p>Example HTTP request:</p>

<pre>    Method:       POST 
    URI:          http://myapp.example.com/
    Header:       Accept: application/json
    Body:         { 
                      &quot;command&quot; : &quot;employee.insert&quot;,
                      &quot;arguments&quot; : { ... }
                  }
</pre>
<p>Example HTTP response:</p>

<pre>    Status code:  200 OK
    Content-Type: application/json
    Body:         {
                      &quot;status&quot; : {
                          &quot;level&quot; : &quot;ERROR&quot;,
                          &quot;code&quot; : &quot;MYAPP_INSUFFICIENT_PRIVS&quot;,
                          &quot;text&quot; : &quot;Insufficient privileges&quot;
                      }
                  }
</pre>
<p>To quote Richardson:</p>

<pre>    If you look at an XML-RPC service, or a typical SOAP service . . ., you'll
    see something that looks a lot like a C library. There are a bunch of functions,
    sometimes namespaced with periods. All of these functions are accessed by
    sending a POST request to one single URI.
</pre>
<p><i>Level 1: resources</i></p>
<p>The next step, which Richardson calls &quot;Many URIs, one HTTP method&quot;, involves moving some part of the XML/JSON body into the URI. Though this step might seem insignificant, calling it &quot;revolutionary&quot; would be closer to the truth.</p>
<p>Let's apply this to our example. If employees can be uniquely identified by their nick, a request for employee &quot;simona&quot; might look like this:</p>

<pre>    Method:        POST
    URI:           http://myapp.example.com/employee/nick/simona
    Header:        Accept: application/json
    Body:          {
                        &quot;command&quot; : &quot;GET&quot;
                   }
</pre>
<p>By moving the object specification to the URI, <i>the object becomes a web</i> <i>resource</i>, and this is what makes it &quot;revolutionary&quot;.</p>
<p>The very purpose of the HTTP standard is to facilitate the publishing and manipulation of web resources, and the URI is the &quot;Uniform Resource Identifier&quot;. Moving from level 0 to level 1 involves the same paradigm shift as embracing OO principles in your code.</p>
<p>But even if you already were using OO principles in the underlying code, what benefit is there in bundling the object identifier in the HTTP request body? The Uniform Resource Identifier (URI) is the right tool for that.</p>
<p><i>Level 2: HTTP verbs</i></p>
<p>If you know about HTTP methods, the previous example should cry out to you (or, rather, you might cry out to it): &quot;why are they using &quot;POST&quot; for a GET request?!&quot; And, while it may seem astonishing, that is exactly what many Web Services do (or used to do before Richardson published his influential paper).</p>
<p>The next &quot;level&quot; in Richardson's structure involves leveraging HTTP methods to distinguish read requests, which should be idempotent, from write requests, which modify the underlying data. When this distinction is hidden in the API, there is no way for client code to optimize read-only requests.</p>
<p>Illustrating with our example:</p>

<pre>    Method:        GET
    URI:           http://myapp.example.com/employee/nick/simona
</pre>
<p>The barest glace is enough to make it obvious that this request is far simpler than its level 1 equivalent. At level 2, the server guarantees that GET requests will never change the data, and that means your client code can dispense with whatever special precautions it needs to take to prevent unwanted modifications.</p>
<p>Richardson's designation for this level is: &quot;Many URIs, each supporting multiple HTTP methods&quot;. Quoting Richardson again to drive the point home:</p>

<pre>    The web is powerful because it gives you tools for splitting the inherent
    complexity of a task into small chunks. The URI lets you give a name to
    every object in the system. With URIs, every object can be a little bit 
    complex. That's the URI level. On the HTTP level, the major advance of the
    web is that although it can handle any kind of operation, it splits out
    read operations, operations that want to fetch data, and treats them specially.
</pre>
<p>Taking our example a little bit further, let's say we want to create a new employee at this level. Here's what the request might look like:</p>

<pre>    Method:        PUT
    URI:           http://myapp.example.com/employee/nick/george
    Header:        Accept: application/json
    Body:          {
                       &quot;name&quot; : &quot;George III&quot;,
                       &quot;occupation&quot; : &quot;King of England&quot;
                       ...
                   }
</pre>
<p>The important point here is that the request body now contains content only - no command or function name. The role of the function name is taken over by the combination of HTTP method and URI.</p>
<p>Now we are really using HTTP to its fullest potential. Or are we?</p>
<p><i>Level 3: hypermedia controls</i></p>
<p>Until this point, the discourse has been easy to follow. Yet, Richardson describes a third level, &quot;hypermedia&quot;, which he defines as:</p>

<pre>    Resources describe their own capabilities and interconnections
</pre>
<p>This is also sometimes referred to as &quot;Hypermedia As The Engine Of Application State&quot;, or HATEOAS. As Richardson himself acknowledges, this is where the enthusiasm starts to fade.</p>
<p>According to Richardson, whereas level 1 is &quot;the lesson of URIs&quot; and level 2 is &quot;the lesson of HTTP&quot;, the lesson we learn at this level is &quot;the lesson of HTML&quot;. That is because HTML is an example of hypermedia controls that we are all familiar with. Generalizing this, we can say that a HATEOAS client &quot;navigates&quot; its server very much like a human surfs the web, that is: by parsing and following links. Just like on the WWW, in a HATEOAS application, resources link to other resources and, crucially, <i>those links are expressed</i> <i>as URIs</i>.</p>
<p>Returning to our example, let us say that our employee objects link to occupation objects. Inside the database, each occupation is identified by its &quot;occupation_id&quot;, an integer value, and linked tables use this as a foreign key. Without hypermedia controls, our request for employee &quot;george&quot; and the server's response (the part following the '*') might look like this:</p>

<pre>    Method:        GET
    URI:           http://myapp.example.com/employee/nick/george
    *
    Status code:   200 OK
    Content-Type:  application/json
    Body:          {
                       &quot;name&quot; : &quot;George III&quot;,
                       &quot;occupation_id&quot; : 553,
                       ...
                   }
</pre>
<p>In HATEOAS, the same request/response might look like this:</p>

<pre>    Method:        GET
    URI:           http://myapp.example.com/employee/nick/george
    *
    Status code:   200 OK
    Content-Type:  application/json
    Body:          {
                       &quot;name&quot; : &quot;George III&quot;,
                       &quot;occupation&quot; : {
                           &quot;link&quot; : {
                               &quot;href&quot; : &quot;http://myapp.example.com/occupation/catalog/553,
                               &quot;rel&quot; : &quot;http://myapp.example.com/occupation&quot;,
                               &quot;name&quot; : &quot;King of England&quot;
                            },
                       ...
                   }
</pre>
<p>While at first glance it seems more complicated, this approach (which we will call the HATEOAS approach) is superior to the non-HATEOAS approach illustrated by the first example.</p>
<p>In the non-HATEOAS version, the client code needs to know that occupation objects are identified by their 'occupation_id' property. Further, to gain access to the object it needs to know how to transform the occupation ID into the appropriate resource so it can issue a GET request for it.</p>
<p>By putting the full URI of the occupation resource into the response, the client no longer needs to know any of that. To get the resource, it directly issues a GET request to the URI provided in 'href'.</p>
<p>But the &quot;link&quot; property gives us more than this. From the additional properties the client can, for example, derive that the resource can be modified by issuing a &quot;POST&quot; request to &quot;http://myapp.example.com/occupation&quot; and including the &quot;name&quot; property (with the value &quot;King of England&quot;) in the request body.</p>
<p>The non-HATEOAS variant, by contrast, provides nothing more than a number. The &quot;knowledge&quot; of what can be done with it must be embedded in the client code. As Richardson notes, this makes client code more brittle. He cites examples of RESTful Web Service projects where clients were abandoned after being broken repeatedly by server-side changes to the REST API.</p>
<p><i>Conclusion</i></p>
<p>There is more that can be done with the HATEOAS approach, of course, than provide URI links in the HTTP response. The idea is for clients to get information on their state from the server via HTTP. This should make the clients less prone to breakage when changes are made on the server side.</p>
