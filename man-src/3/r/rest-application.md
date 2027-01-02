---
title: "REST::Application(3)"
name: "rest-application"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rest-application/"
description: "REST::Application – A framework for building RESTful web-applications."
---

<p>REST::Application – A framework for building RESTful web-applications.</p> <h2>SYNOPSIS</h2>
<pre><code>    # MyRESTApp REST::Application instance / mod_perl handler
    package MyRESTApp;
    use Apache;
    use Apache::Constants qw(:common);
    sub handler {
        __PACKAGE__-&gt;new(request =&gt; $r)-&gt;run();
        return OK;
    }
    
    sub getMatchText { return Apache-&gt;uri }
    sub setup {
        my $self = shift;
        $self-&gt;resourceHooks(
            qr{/rest/parts/(\d+)} =&gt; 'get_part',
            # ... other handlers here ...
        );
    }
    sub get_part {
        my ($self, $part_num) = @_;
        # Business logic to retrieve part num
    }
    # Apache conf
    &lt;Location /rest&gt;
        perl-script .cgi
        PerlHandler MyRESTApp
    &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module acts as a base class for applications which implement a RESTful interface. When an HTTP request is received some dispatching logic in REST::Application is invoked, calling different handlers based on what the kind of HTTP request it was (i.e. GET, PUT, etc) and what resource it was trying to access. This module won't ensure that your API is RESTful but hopefully it will aid in developing a REST API.</p> <h2>OVERVIEW</h2>
<p>The following list describes the basic way this module is intended to be used. It does not capture everything the module can do.</p>
<dl> 
<dt>1. Subclass</dt> 
<dd>Subclass REST::Application, i.e. &quot;use base 'REST::Application'&quot;.</dd> 
<dt>2. Overload &quot;setup()&quot;</dt> 
<dd>Overload the &quot;setup()&quot; method and set up some resource hooks with the &quot;resourceHooks()&quot; method. Hooks are mappings of the form:  <pre>            REGEX =&gt; handler
    </pre> <p>where handler is either a method name, a code reference, an object which supports a method with the same name as the HTTP method (or &quot;getResource&quot; if no such method), or a reference to an array of the form: &quot;[$objectRef, &quot;methodName&quot;]&quot; ($objectRef can be a class name instead).</p> <p>The regular expressions are applied, by default, to the path info of the HTTP request. Anything captured by parens in the regex will be passed into the handler as arguments.</p> <p>For example:</p>  <pre>    qr{/parts/(\d+)$} =&gt; &quot;getPartByNumber&quot;,
    </pre> <p>The above hook will call a method named &quot;getPartByNumber&quot; on the current object (i.e. $self, an instance of REST::Application) if the path info of the requested URI matches the above regular expression. The first argument to the method will be the part number, since that's the first element captured in the regular expression.</p> </dd> 
<dt>3. Write code.</dt> 
<dd>Write the code for the handler specified above. So here we'd define the &quot;getPartByNumber&quot; method.</dd> 
<dt>4. Create a handler/loader.</dt> 
<dd>Create an Apache handler, for example:  <pre>    use MyRESTApp;
    sub handler {
        my $r = shift;
        my $app = MyRESTApp-&gt;new(request =&gt; $r);
        $app-&gt;run();
    }
    </pre> <p>or a small CGI script with the following code:</p>  <pre>    #!/usr/bin/perl
    use MyRESTApp;
    MyRESTApp-&gt;new()-&gt;run();
    </pre> <p>In the second case, for a CGI script, you'll probably need to do something special to get Apache to load up your script unless you give it a .cgi extension. It would be unRESTful to allow your script to have a .cgi extension, so you should go the extra mile and configure Apache to run your script without it. For example, it'd be bad to have your users go to:</p>  <pre>    http://www.foo.tld/parts.cgi/12345.html
    </pre> </dd> 
<dt>5. Call the &quot;run()&quot; method.</dt> 
<dd>When the &quot;run()&quot; method is called the path info is extracted from the HTTP request. The regexes specified in step 2 are processed, in order, and if one matches then the handler is called. If the regex had paren. matching then the matched elements are passed into the handler. A handler is also passed a copy of the REST::Application object instance (except for the case when the handler is a method on the REST::Application object, in that case it'd be redundant). So, when writing a subroutine handler you'd do:  <pre>            sub rest_handler {
                my ($rest, @capturedArgs) = @_;
                ...
            }
    </pre> </dd> 
<dt>6. Return a representation of the resource.</dt> 
<dd>The handler is processed and should return a string or a scalar reference to a string. Optionally the handler should set any header information via the &quot;header()&quot; method on instance object passed in.</dd>
</dl> <h2>CALLING ORDER</h2>
<p>The REST::Application base class provides a good number of methods, each of which can be overloaded. By default you only need to overload the &quot;setup()&quot; method but you may wish to overload others. To help with this the following outline is the calling order of the various methods in the base class. You can find detailed descriptions of each method in the METHODS section of this document.</p>
<p>If a method is followed by the string NOOP then that means it does nothing by default and it exists only to be overloaded.</p>

<pre>    new()
        setup() - NOOP
    run()
        preRun() - NOOP
        loadResource()
            getMatchText()
                getPathInfo()
                    query()
                        defaultQueryObject()
            defaultResourceHandler() - NOOP
            resourceHooks()
            checkMatch()
                _setLastRegexMatches()
            _getHandlerFromHook()
                resourceHooks()
                defaultResourceHandler() - NOOP
                getRequestMethod()
                    query()
                        defaultQueryObject()
                bestContentType()
                    simpleContentNegotiation
                        getContentPrefs
                            getAcceptHeader
                        scoreType()
            callHandler()
                getHandlerArgs
                    _getLastRegexMatches()
                    extraHandlerArgs()
                preHandler() - NOOP
                ... your handler called here ...
                postHandler() - NOOP
        postRun() - NOOP
        getHeaders()
            headerType()
            query()
                defaultQueryObject()
            header()
        addRepresentation()
</pre>
<p>The only methods not called as part of the <b>new()</b> or <b>run()</b> methods are the helper methods &quot;resetHeader()&quot; and &quot;setRedirect()&quot;, both of which call the &quot;header()&quot; and &quot;headerType()&quot; methods.</p>
<p>For example, if you wanted to have your code branch on the entire URI of the HTTP request rather than just the path info you'd merely overload &quot;getMatchText()&quot; to return the URI rather than the path info.</p> <h2>METHODS</h2> <h3>new(%args)</h3>
<p>This method creates a new REST::Application object and returns it. The arguments passed in via %args, if any, are passed untouched to the &quot;setup()&quot; method.</p> <h3>query([$newCGI])</h3>
<p>This accessor/mutator retrieves the current CGI query object or sets it if one is passed in.</p> <h3>defaultQueryObject([$newCGI])</h3>
<p>This method retrieves/sets the default query object. This method is called if &quot;query()&quot; is called for the first time and no query object has been set yet.</p> <h3>resourceHooks([%hash])</h3>
<p>This method is used to set the resource hooks. A REST::Application hook is a regex to handler mapping. The hooks are passed in as a hash (or a reference to one) and the keys are treated as regular expressions while the values are treated as handlers should <b>PATH_INFO</b> match the regex that maps to that handler.</p>
<p>Handlers can be code references, methods on the current object, methods on other objects, or class methods. Also, handlers can be differ based on what the <b>REQUEST_METHOD</b> was (e.g. GET, PUT, POST, DELETE, etc).</p>
<p>The handler's types are as follows:</p>
<dl> 
<dt>string</dt> 
<dd>The handler is considered to be a method on the current REST::Application instance.</dd> 
<dt>code ref</dt> 
<dd>The code ref is considered to be the handler.</dd> 
<dt>object ref</dt> 
<dd>The object is considered to have a method the same name as the HTTP method. That is, if the object is being called because of GET then &quot;GET()&quot; is called, if it is called because of a &quot;DELETE&quot; then &quot;DELETE()&quot; is called. &quot;getResource()&quot; method will be used if &quot;getRequestMethod()&quot; returns false.</dd> 
<dt>array ref</dt> 
<dd>The array is expected to be two elements long, the first element is a class name or object instance. The 2nd element is a method name on that class/instance. IF the 2nd element is omitted then the method name is assumed to be the same as the <b>REQUEST_METHOD</b>, e.g. &quot;GET()&quot;, &quot;PUT()&quot;, whatever.</dd> 
<dt>hash ref</dt> 
<dd>The current <b>REQUEST_METHOD</b> is used as a key to the hash, the value should be one the four above handler types. In this way you can specify different handlers for each of the request types. The request method can also be specified as '*', in which case that is used if a more specific match is not found. <p>It is possible for the value of the handler to be another hash ref, rather than one of the four above types. In this case it is assumed content-negotiation is wanted. The keys of this second hash are MIME types and the values are one of the four above types. For example:</p>  <pre>    $self-&gt;resourceHooks(
        qr{/parts/(\d+)} =&gt; {
            GET =&gt; {
                'text/json' =&gt; 'get_json',
                'text/xml', =&gt; 'get_xml',
                'text/xml' =&gt; 'get_html',
                '*/*' =&gt; 'get_html',
            },
            '*' =&gt; sub { die &quot;Bad Method!&quot; },
        }
    );
    </pre> </dd>
</dl>
<p>The return value of the handler is expected to be a string, which REST::Application will then send to the browser with the &quot;sendRepresentation()&quot; method.</p>
<p>If no argument is supplied to &quot;resourceHooks()&quot; then the current set of hooks is returned. The returned hash referces is a tied IxHash, so the keys are kept sorted.</p> <h3>loadResource([$path])</h3>
<p>This method will take the value of <b>PATH_INFO</b>, iterate through the path regex's set in &quot;resourceHooks()&quot; and if it finds a match call the associated handler and return the handler's value, which should be a scalar. If $path is passed in then that is used instead of <b>PATH_INFO</b>.</p> <h3><b>run()</b></h3>
<p>This method calls &quot;loadResource()&quot; with no arguments and then takes that output and sends it to the remote client. Headers are sent with &quot;sendHeaders()&quot; and the representation is sent with &quot;sendRepresentation()&quot;.</p>
<p>If the environment variable <b>REST_APP_RETURN_ONLY</b> is set then output isn't sent to the client. The return value of this method is the text output it sends (or would've sent).</p> <h3><b>sendHeaders()</b></h3>
<p>This method returns the headers as a string.</p> <h3>sendRepresentation($representation)</h3>
<p>This method just returns $representation. It is provided solely for overloading purposes.</p> <h3>headerType([$type])</h3>
<p>This accessor/mutator controls the type of header to be returned. This method returns one of &quot;header, redirect, or none.&quot; If $type is passed in then that is used to set the header type.</p> <h3>header([%args])</h3>
<p>This accessor/mutator controls the header values sent. If called without arguments then it simply returns the current header values as a hash, where the keys are the header fields and the values are the header field values.</p>
<p>If this method is called multiple times then the values of %args are additive. So calling &quot;$self-&gt;header(-type =&gt; 'text/html')&quot; and &quot;$self-&gt;header(-foo =&gt; 'bar')&quot; results in both the content-type header being set and the &quot;foo&quot; header being set.</p> <h3><b>resetHeader()</b></h3>
<p>This header causes the current header values to be reset. The previous values are returned.</p> <h3><b>defaultResourceHandler()</b></h3>
<p>This method is called by &quot;loadResource()&quot; if no regex in &quot;resourceHooks()&quot; matches the current <b>PATH_INFO</b>. It returns undef by default, it exists for overloading.</p> <h3>bestContentType(@types)</h3>
<p>Given a list of MIME types this function returns the best matching type considering the Accept header of the current request (as returned by &quot;getAcceptHeader()&quot;).</p> <h3>simpleContentNegotiation(@types)</h3>
<p>Given a list of MIME types this function returns the same list sorted from best match to least considering the Accept header as returned by &quot;getAcceptHeader()&quot;.</p> <h3><b>getContentPrefs()</b></h3>
<p>Returns the list of MIME types in the Accept header form most preferred to least preferred. Quality weights are taken into account.</p> <h3><b>getAcceptHeader()</b></h3>
<p>Returns the value of the Accept header as a single string.</p> <h3>scoreType($type, @accept_types)</h3>
<p>Returns an integer, only good for sorting, for where $type fits among the @accept_types. This method takes wildcards into account. So &quot;text/plain&quot; matches &quot;text/*&quot;. The integer returned is the position in @accept_types of the matching MIME type. It assumped @accept_types is already sorted from best to worst.</p> <h3><b>getLastMatchPath()</b></h3>
<p>Returns the last path passed to &quot;checkMatch()&quot; which successfully matched against. Unless you're overloading things in funny ways the value returned will be the path that caused the current handler to be invoked.</p> <h3><b>getLastMatchPattern()</b></h3>
<p>Similar to &quot;getLastMatchPath()&quot; except this is the pattern that was applied to the path.</p> <h3><b>getRequestMethod()</b></h3>
<p>This method tries to be smart and allow tunneling of the other HTTP methods over GET or PUT. You can tunnel three ways with the higher up taking precedence:</p>
<p>1) Pass an X-HTTP-Method header 2) Pass the 'http_method' query parameter 3) Pass a parameter via POST</p>
<p>Only POST and GET, being the most common, can be used to tunnel. In an attempt to prevent people from being bad, GET can only be used to tunnel GET or HEAD. POST can be used to tunnel anything.</p> <h2>AUTHORS</h2>
<p>Matthew O'Connor &lt;matthew@canonical.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software. It is subject to the same license as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CGI, CGI::Application, Tie::IxHash, CGI::Application::Dispatch</p>
