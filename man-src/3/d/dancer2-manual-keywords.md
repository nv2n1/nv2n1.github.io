---
title: "Dancer2::Manual::Keywords(3)"
name: "dancer2-manual-keywords"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-keywords/"
description: "Dancer2::Manual::Keywords – Dancer2 DSL Keyword Reference"
---

<p>Dancer2::Manual::Keywords – Dancer2 DSL Keyword Reference</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Dancer2 Keyword Guide</h2>
<p>This guide categorizes all Dancer2 keywords with descriptions, usage guidance, and relationships with other keywords. Each entry links to the relevant section in the Dancer2 Manual.</p> <h2>Routing Keywords</h2> <h3>any</h3>
<p>Defines a route that responds to any HTTP method.</p>
<p><b>When to use</b>: Handle routes that accept multiple methods (e.g., &quot;GET&quot; and &quot;POST&quot;).</p>
<p><b>Related Keywords</b>: All HTTP methods.</p> <h3>del</h3>
<p>Defines a route that responds to HTTP &quot;DELETE&quot; requests.</p>
<p><b>When to use</b>: Delete resources.</p>
<p><b>Related Keywords</b>: &quot;get&quot;, &quot;post&quot;, &quot;put&quot;, &quot;patch&quot;, &quot;options&quot;, &quot;any&quot;</p> <h3>get</h3>
<p>Defines a route that responds to HTTP &quot;GET&quot; requests. Automatically creates a &quot;HEAD&quot; route.</p>
<p><b>When to use</b>: Fetch static resources or perform read-only actions.</p>
<p><b>Related Keywords</b>: &quot;post&quot;, &quot;put&quot;, &quot;del&quot;, &quot;patch&quot;, &quot;options&quot;, &quot;any&quot;</p> <h3>options</h3>
<p>Defines a route that responds to HTTP &quot;OPTIONS&quot; requests.</p>
<p><b>When to use</b>: Check available HTTP methods for a resource.</p>
<p><b>Related Keywords</b>: All HTTP methods.</p> <h3>patch</h3>
<p>Defines a route that responds to HTTP &quot;PATCH&quot; requests, often for partial updates.</p>
<p><b>When to use</b>: Partially update existing resources.</p>
<p><b>Related Keywords</b>: &quot;get&quot;, &quot;post&quot;, &quot;put&quot;, &quot;del&quot;, &quot;options&quot;, &quot;any&quot;</p> <h3>post</h3>
<p>Defines a route that responds to HTTP &quot;POST&quot; requests, typically for form submissions or resource creation.</p>
<p><b>When to use</b>: Submit forms, upload files, or create resources.</p>
<p><b>Related Keywords</b>: &quot;get&quot;, &quot;put&quot;, &quot;del&quot;, &quot;patch&quot;, &quot;options&quot;, &quot;any&quot;</p> <h3>prefix</h3>
<p>Defines a common path prefix for grouped routes.</p>
<p><b>When to use</b>: Organize routes logically under a shared prefix.</p>
<p><b>Related Keywords</b>: All HTTP methods.</p> <h3>put</h3>
<p>Defines a route that responds to HTTP &quot;PUT&quot; requests, often for updating resources.</p>
<p><b>When to use</b>: Update existing resources in an idempotent way.</p>
<p><b>Related Keywords</b>: &quot;get&quot;, &quot;post&quot;, &quot;del&quot;, &quot;patch&quot;, &quot;options&quot;, &quot;any&quot;</p> <h3>splat</h3>
<p>Retrieves a list value captured by a wildcard parameter in routes.</p>
<p><b>When to use</b>: Use with wildcard routes to capture arbitrary path segments.</p>
<p><b>Related Keywords</b>: &quot;captures&quot;</p> <h2>URL and Route Helper Keywords</h2> <h3>uri_for</h3>
<p>Constructs a URI for a given path and query parameters.</p>
<p><b>When to use</b>: Generate URLs for links and redirects.</p>
<p><b>Related Keywords</b>: &quot;uri_for_route&quot;</p> <h3>uri_for_route</h3>
<p>Constructs a URI for a named route.</p>
<p><b>When to use</b>: Generate URLs based on route names and parameters.</p>
<p><b>Best Practice</b>: Use &quot;uri_for_route&quot; with named routes to ensure consistency even if route paths change.</p>
<p><b>Related Keywords</b>: &quot;uri_for&quot;</p> <h2>Request Handling Keywords</h2> <h3>body_parameters</h3>
<p>Retrieves parameters specifically from the request body.</p>
<p><b>When to use</b>: Handle &quot;POST&quot; or &quot;PUT&quot; data.</p>
<p><b>Related Keywords</b>: &quot;query_parameters&quot;, &quot;route_parameters&quot;, &quot;params&quot;.</p> <h3>captures</h3>
<p>Accesses all regex capture groups from a route pattern.</p>
<p><b>When to use</b>: Extract parts of a URL matched by a regex route.</p>
<p><b>Related Keywords</b>: &quot;splat&quot;</p> <h3>context</h3>
<p>Deprecated. Use &quot;app&quot; instead.</p>
<p><b>See also</b>: &quot;app&quot;</p> <h3>param</h3>
<p>Retrieves a parameter from the request (query, body, or route parameters).</p>
<p><b>When to use</b>: Not recommended. Use &quot;query_parameters&quot;, &quot;body_parameters&quot;, or &quot;route_parameters&quot; for clarity.</p>
<p><b>Best Practice</b>: Avoid using &quot;param&quot; in new code to prevent confusion between parameter sources. Instead, use more specific keywords.</p>
<p><b>Related Keywords</b>: &quot;params&quot;, &quot;query_parameters&quot;, &quot;body_parameters&quot;, &quot;route_parameters&quot;</p> <h3>params</h3>
<p>Returns all parameters from the request as a hash reference.</p>
<p><b>When to use</b>: Retrieve all request parameters at once.</p>
<p><b>Best Practice</b>: Prefer specific keywords like &quot;query_parameters&quot; for clarity in code.</p>
<p><b>Related Keywords</b>: &quot;param&quot;, &quot;query_parameters&quot;, &quot;body_parameters&quot;, &quot;route_parameters&quot;</p> <h3>query_parameters</h3>
<p>Retrieves parameters specifically from the query string.</p>
<p><b>When to use</b>: Handle parameters in the query string (e.g., for searches).</p>
<p><b>Related Keywords</b>: &quot;body_parameters&quot;, &quot;route_parameters&quot;, &quot;params&quot;</p> <h3>request</h3>
<p>Provides access to the current HTTP request object.</p>
<p><b>When to use</b>: Get details about the incoming request (headers, method, path).</p>
<p><b>Related Keywords</b>: &quot;response&quot;, &quot;params&quot;, &quot;header&quot;</p> <h3>request_data</h3>
<p>Retrieves the raw data from the request body. If a serializer is set, data will be automatically deserialized.</p>
<p><b>When to use</b>: Access the unprocessed body content of the request, especially when dealing with custom or non-standard payloads.</p>
<p><b>Related Keywords</b>: &quot;request&quot;, &quot;body_parameters&quot;, &quot;params&quot;</p> <h3>request_header</h3>
<p>Fetches the value of a specific header from the incoming request.</p>
<p><b>When to use</b>: Obtain information from request headers, such as 'User-Agent' or 'Authorization'.</p>
<p><b>Related Keywords</b>: &quot;headers&quot;, &quot;response_header&quot;</p> <h3>route_parameters</h3>
<p>Retrieves parameters from the route pattern.</p>
<p><b>When to use</b>: Handle named or wildcard route parameters.</p>
<p><b>Related Keywords</b>: &quot;query_parameters&quot;, &quot;body_parameters&quot;, &quot;params&quot;</p> <h3>upload</h3>
<p>Uploads a file and makes it accessible as a Dancer2::Core::Request::Upload object.</p>
<p>If you named multiple files with the same name, &quot;upload&quot; keyword returns an array of Dancer2::Core::Request::Upload objects:</p>

<pre>    post '/some/route' =&gt; sub {
        my ($file1, $file2) = upload('files_input');
        # $file1 and $file2 are Dancer2::Core::Request::Upload objects
    };
</pre>
<p>You can also access the raw hashref of parsed uploads via the current request object:</p>

<pre>    post '/some/route' =&gt; sub {
        my $all_uploads = request-&gt;uploads;
        # $all_uploads-&gt;{'file_input_foo'} is a Dancer2::Core::Request::Upload object
        # $all_uploads-&gt;{'files_input'} is an arrayref of Dancer2::Core::Request::Upload objects
    };
</pre>
<p><b>When to use</b>: To handle file uploads from client requests.</p>
<p><b>Related Keywords</b>: &quot;uploads&quot;, &quot;request&quot;</p> <h2>Response Handling Keywords</h2> <h3>content</h3>
<p>Sets the content of the response. This <b>only</b> works within a delayed response.</p>
<p>This will crash:</p>

<pre>    get '/' =&gt; sub {
        content 'Hello, world!';
    };
</pre>
<p>But this will work just fine:</p>

<pre>    get '/' =&gt; sub {
        delayed {
            content 'Hello, world!';
        };
    };
</pre>
<p><b>When to use</b>: Directly set content of an asynchronous response.</p>
<p><b>Related Keywords</b>: &quot;response&quot;</p> <h3>content_type</h3>
<p>Sets the &quot;Content-Type&quot; header of the response.</p>
<p><b>When to use</b>: Specify the MIME type of the response.</p>
<p><b>Related Keywords</b>: &quot;header&quot;</p> <h3>decode_json</h3>
<p>Deserializes a JSON string to a Perl data structure. Does not trigger serialization hooks.</p>
<p><b>When to use</b>: When you need to translate incoming JSON to a Perl hashref.</p>
<p><b>Related Keywords</b>: &quot;encode_json&quot;, &quot;from_json&quot;</p> <h3>delayed</h3>
<p>Initiates an asynchronous response. Requires a Plack/PSGI server capable of serving requests asynchronously.</p>
<p><b>When to use</b>: When starting an asynchronous reponse.</p>
<p><b>Related Keywords</b>: &quot;done&quot;, &quot;flush&quot;</p> <h3>done</h3>
<p>Finalizes an asynchronous repsonse and closes the connection. Can only be run within the streaming response callback.</p>
<p><b>When to use</b>: When finishing delivery of data asynchronously.</p>
<p><b>See also</b>: &quot;delayed&quot;, &quot;flush&quot;</p> <h3>encode_json</h3>
<p>Serializes a data structure to a UTF-8 encoded binary JSON string. Calling this keyword will not trigger the application's serializer hooks.</p>
<p><b>When to use</b>: When needing to translate a Perl data structure to JSON.</p>
<p><b>See also</b>: &quot;decode_json&quot;, &quot;to_json&quot;</p> <h3>flush</h3>
<p>Flushes content headers when streaming a response. This is necessary when &quot;content&quot; is called multiple times.</p>
<p><b>When to use</b>: When streaming large amounts of data (such as video) asynchronously.</p>
<p><b>See also</b>: &quot;delayed&quot;, &quot;done&quot;</p> <h3>forward</h3>
<p>Forwards the request to another route handler.</p>
<p><b>When to use</b>: Internally redirect to another route within the app.</p>
<p><b>Related Keywords</b>: &quot;pass&quot;</p> <h3>from_dumper</h3>
<p>Deserializes a Data::Dumper structure.</p>
<p><b>When to use</b>: When you need to turn a Data::Dumper structure into a Perl hashref.</p>
<p><b>See also</b>: &quot;to_dumper&quot;, &quot;from_json&quot;</p> <h3>from_json</h3>
<p>Deserializes a JSON string into a Perl data structure. The input is expected to be UTF-8 encoded bytes.</p>
<p><b>When to use</b>: Decode JSON data from the client. &quot;decode_json&quot; is likely what you want.</p>
<p><b>Related Keywords</b>: &quot;to_json&quot;</p> <h3>from_yaml</h3>
<p>Deserializes a YAML structure.</p>
<p><b>When to use</b>: When you need to turn YAML into a Perl hashref.</p>
<p><b>See also</b>: &quot;to_yaml&quot;, &quot;from_json&quot;</p> <h3>halt</h3>
<p>Halts request processing and sends a response immediately.</p>
<p><b>When to use</b>: Stop processing and return a response early.</p>
<p><b>Best Practice</b>: Combine &quot;halt&quot; with &quot;status&quot; to ensure appropriate HTTP response codes are sent.</p>
<p><b>Related Keywords</b>: &quot;status&quot;, &quot;send_error&quot;</p> <h3>&quot;header&quot;</h3>
<p>Deprecated. Use &quot;response_header&quot; instead.</p>
<p><b>Related Keywords</b>: &quot;response_header&quot;.</p> <h3>&quot;headers&quot;</h3>
<p>Deprecated. Use &quot;response_headers&quot; instead.</p>
<p><b>Related Keywords</b>: &quot;response_headers&quot;.</p> <h3>pass</h3>
<p>Passes control to the next matching route.</p>
<p><b>When to use</b>: Skip the current route and try the next one.</p>
<p><b>Related Keywords</b>: &quot;forward&quot;</p> <h3>&quot;push_header&quot;</h3>
<p>Deprecated. Use &quot;push_response_header&quot; instead.</p>
<p><b>When to use</b>: Don't. Use &quot;push_response_header&quot;.</p>
<p><b>Related Keywords</b>: &quot;push_response_header&quot;.</p> <h3>push_response_header</h3>
<p>Adds a new value to an existing response header without replacing its current value.</p>
<p><b>When to use</b>: Append additional values to headers like 'Set-Cookie' or 'X-Forwarded-For'.</p>
<p><b>See also</b>: &quot;response_header&quot;, &quot;response_headers&quot;</p> <h3>redirect</h3>
<p>Redirects the client to a different location.</p>
<p><b>When to use</b>: Redirect users to another route or external URL.</p>
<p><b>Related Keywords</b>: &quot;status&quot;</p> <h3>response</h3>
<p>Provides access to the current response object.</p>
<p><b>When to use</b>: Manipulate the outgoing response (headers, status, content).</p>
<p><b>Related Keywords</b>: &quot;request&quot;, &quot;header&quot;, &quot;content&quot;</p> <h3>response_header</h3>
<p>Sets or retrieves a specific header in the outgoing response.</p>
<p><b>When to use</b>: Modify or access response headers before sending them to the client.</p>
<p><b>Related Keywords</b>: &quot;header&quot;, &quot;response_headers&quot;</p> <h3>response_headers</h3>
<p>Returns a hash reference of all headers set in the response.</p>
<p><b>When to use</b>: Inspect or manipulate multiple response headers simultaneously.</p>
<p><b>Related Keywords</b>: &quot;response_header&quot;, &quot;header&quot;</p> <h3>send_as</h3>
<p>Manually serializes and sends the response in a specific format.</p>
<p><b>When to use</b>: Control response serialization explicitly.</p>
<p><b>Related Keywords</b>: &quot;encode_json&quot;, &quot;decode_json&quot;.</p> <h3>send_error</h3>
<p>Immediately halts processing and sends an error response with a specific status code.</p>
<p><b>When to use</b>: To send a custom error response.</p>
<p><b>Related Keywords</b>: &quot;halt&quot;, &quot;status&quot;</p> <h3>send_file</h3>
<p>Sends a file to the client.</p>
<p><b>When to use</b>: Send files from disk or in-memory data as a file.</p>
<p><b>Related Keywords</b>: &quot;send_as&quot;</p> <h3>status</h3>
<p>Sets the HTTP status code for the response.</p>
<p><b>When to use</b>: Specify response codes (e.g., 200, 404).</p>
<p><b>Best Practice</b>: Combine &quot;status&quot; with &quot;halt&quot; for clearer error handling when sending error responses.</p>
<p><b>Related Keywords</b>: &quot;halt&quot;, &quot;send_error&quot;</p> <h3>to_dumper</h3>
<p>Serializes a Perl data structure into a string using Data::Dumper.</p>
<p><b>When to use</b>: Convert complex data structures into a readable string format for debugging.</p>
<p><b>Related Keywords</b>: &quot;from_dumper&quot;, &quot;to_yaml&quot;, &quot;to_json&quot;</p> <h3>to_json</h3>
<p>Serializes a Perl data structure to JSON. The input should be character strings. The output is UTF-8 encoded bytes.</p>
<p><b>When to use</b>: Encode data to JSON format.</p>
<p><b>Related Keywords</b>: &quot;from_json&quot;, &quot;send_as&quot;</p> <h3>to_yaml</h3>
<p>Serializes a Perl data structure into a YAML string.</p>
<p><b>When to use</b>: Convert data structures into YAML format.</p>
<p><b>Related Keywords</b>: &quot;from_yaml&quot;, &quot;to_json&quot;, &quot;to_dumper&quot;</p> <h2>Session and Cookie Keywords</h2> <h3>cookie</h3>
<p>Retrieves the value of a specific cookie from the request.</p>
<p><b>When to use</b>: Access individual cookies.</p>
<p><b>Related Keywords</b>: &quot;cookies&quot;, &quot;session&quot;</p> <h3>cookies</h3>
<p>Retrieves all cookies from the request as a hash reference.</p>
<p><b>When to use</b>: Inspect or manage multiple cookies.</p>
<p><b>Related Keywords</b>: &quot;cookie&quot;</p> <h3>session</h3>
<p>Stores, retrieves, or removes data from the session.</p>
<p><b>When to use</b>: Persist user-specific data between requests.</p>
<p><b>Related Keywords</b>: &quot;cookie&quot;, &quot;cookies&quot;</p> <h2>Application Configuration Keywords</h2> <h3>app</h3>
<p>Returns an instance of the app. App is a Dancer2::Core::App.</p>
<p><b>When to use</b>: When calling methods only available via the application object.</p>
<p><b>See also</b>: &quot;dancer_app&quot;</p> <h3>config</h3>
<p>Retrieves the entire application configuration as a hash reference.</p>
<p><b>When to use</b>: Access or inspect all configuration settings.</p>
<p><b>Related Keywords</b>: &quot;set&quot;, &quot;setting&quot;</p> <h3>&quot;dancer_app&quot;</h3>
<p>Alias for &quot;app&quot;.</p>
<p><b>Best Practice</b>: Use &quot;app&quot; instead.</p>
<p><b>Related Keywords</b>: &quot;app&quot;</p> <h3>dancer_version</h3>
<p>Retrieve full version number of installed Dancer2.</p>
<p><b>When to use</b>: To help manage compatability and feature usage in your applications.</p>
<p><b>See also</b>: &quot;dancer_major_version&quot;</p> <h3>dancer_major_version</h3>
<p>Retrieves major version number of Dancer2.</p>
<p><b>When to use</b>: To help manage compatability and feature usage in your applications.</p>
<p><b>See also</b>: &quot;dancer_version&quot;</p> <h3>prepare_app</h3>
<p>Function to help initialize and configure your Dancer2 app.</p>
<p><b>When to use</b>: When you need to run initialization or setup code once at the start of your application.</p>
<p><b>See also</b>: &quot;to_app&quot;</p> <h3>&quot;runner&quot;</h3>
<p>Provides access to the Dancer2 runner object, which manages the application's execution.</p>
<p><b>When to use</b>: Control or inspect the application's runtime environment.</p>
<p><b>Related Keywords</b>: &quot;app&quot;, &quot;config&quot;</p> <h3>set</h3>
<p>Sets a configuration value for the application.</p>
<p><b>When to use</b>: Change configuration dynamically at runtime.</p>
<p><b>Related Keywords</b>: &quot;setting&quot;, &quot;config&quot;</p> <h3>setting</h3>
<p>Retrieves a configuration value.</p>
<p><b>When to use</b>: Access app configuration values.</p>
<p><b>Related Keywords</b>: &quot;set&quot;, &quot;config&quot;</p> <h3>&quot;start&quot;</h3>
<p>Initiates the Dancer2 application; typically called internally.</p>
<p><b>When to use</b>: Rarely used directly; see &quot;to_app&quot; instead.</p>
<p><b>Related Keywords</b>: &quot;dance&quot;, &quot;psgi_app&quot;</p> <h3>var</h3>
<p>Sets a variable in the application context.</p>
<p><b>When to use</b>: Store temporary data accessible in routes and templates.</p>
<p><b>Related Keywords</b>: &quot;vars&quot;</p> <h3>vars</h3>
<p>Retrieves the application context variables.</p>
<p><b>When to use</b>: Access data stored with &quot;var&quot;.</p>
<p><b>Related Keywords</b>: &quot;var&quot;</p> <h2>Hooks</h2> <h3>hook</h3>
<p>Declares a hook to run custom code at specific stages in the request/response lifecycle.</p>
<p><b>When to use</b>: Modify requests or responses, or perform actions at predefined lifecycle points.</p>
<p><b>Related Keywords</b>: &quot;var&quot;, &quot;vars&quot;</p> <h2>Template Keywords</h2> <h3>template</h3>
<p>Renders a view with the provided data.</p>
<p><b>When to use</b>: Generate HTML or other formats dynamically.</p>
<p><b>Related Keywords</b>: &quot;vars&quot;</p> <h2>Logging Keywords</h2> <h3>debug</h3>
<p>Logs a message at the debug level.</p>
<p><b>When to use</b>: Detailed debugging and diagnostic messages.</p>
<p><b>Best Practice</b>: Use appropriate logging levels to maintain clear and actionable logs.</p>
<p><b>Related Keywords</b>: &quot;info&quot;, &quot;warning&quot;, &quot;error&quot;, &quot;log&quot;</p> <h3>error</h3>
<p>Logs a message at the error level.</p>
<p><b>When to use</b>: Log errors that need immediate attention.</p>
<p><b>Best Practice</b>: Use appropriate logging levels to maintain clear and actionable logs.</p>
<p><b>Related Keywords</b>: &quot;debug&quot;, &quot;info&quot;, &quot;warning&quot;, &quot;log&quot;</p> <h3>info</h3>
<p>Logs a message at the info level.</p>
<p><b>When to use</b>: General informational messages.</p>
<p><b>Best Practice</b>: Use appropriate logging levels to maintain clear and actionable logs.</p>
<p><b>Related Keywords</b>: &quot;debug&quot;, &quot;warning&quot;, &quot;error&quot;, &quot;log&quot;</p> <h3>log</h3>
<p>Logs a message at a specified level.</p>
<p><b>When to use</b>: Log messages with custom or dynamic levels.</p>
<p><b>Related Keywords</b>: &quot;debug&quot;, &quot;info&quot;, &quot;warning&quot;, &quot;error&quot;</p> <h3>warning</h3>
<p>Logs a message at the warning level.</p>
<p><b>When to use</b>: Logging non-critical issues that may need attention.</p>
<p><b>Best Practice</b>: Use appropriate logging levels to maintain clear and actionable logs.</p>
<p><b>Related Keywords</b>: &quot;debug&quot;, &quot;info&quot;, &quot;error&quot;, &quot;log&quot;</p> <h2>Miscellaneous Keywords</h2> <h3>dance</h3>
<p>Alias to the start keyword.</p>
<p><b>Note</b>: This keyword has been superseded by &quot;to_app&quot;.</p>
<p><b>Best Practice</b>: Use &quot;to_app&quot; instead.</p>
<p><b>Related Keywords</b>: &quot;to_app&quot;</p> <h3>dirname</h3>
<p>Given a path, return the directory name.</p>
<p><b>When to use</b>: When you need to extract the directory name given a path.</p>
<p><b>See also</b>: &quot;path&quot;</p> <h3>dsl</h3>
<p>Provides access to the DSL (Domain Specific Language) object.</p>
<p><b>When to use</b>: When writing plugins or extending Dancer2's capabilities.</p>
<p><b>Related Keywords</b>: None.</p> <h3>engine</h3>
<p>Given a namespace, return the current engine object. For example:</p>

<pre>    my $template_engine = engine 'template';
</pre>
<p><b>When to use</b>: When you need to manually interact with one of the underlying engines in Dancer2.</p>
<p><b>See also</b>: &quot;template&quot;, &quot;session&quot;, &quot;logger&quot;</p> <h3>&quot;false&quot;</h3>
<p>Returns a false value.</p>
<p><b>When to use</b>: Explicitly return a false value in your application.</p>
<p><b>Related Keywords</b>: &quot;true&quot;</p> <h3>mime</h3>
<p>Provide access to your application's instance of Dancer2::Core::MIME.</p>
<p><b>When to use</b>: When querying or changing your application's MIME settings.</p>
<p><b>See also</b>: &quot;send_file&quot;</p> <h3>path</h3>
<p>Concatenates multiple paths together without worrying about the underlying operating system. It cleans the path aesthetically, but does not verify its existence.</p>
<p><b>When to use</b>: When you need to generate a filesystem path within your application.</p>
<p><b>See also</b>: &quot;dirname&quot;</p> <h3>psgi_app</h3>
<p>Provides the same functionality as &quot;to_app&quot;, but uses the deprecated Dispatcher engine.</p>
<p><b>Note</b>: This keyword has been superseded by &quot;to_app&quot;.</p>
<p><b>Best Practice</b>: Use &quot;to_app&quot; instead.</p>
<p><b>See also</b>: to_app.</p> <h3>to_app</h3>
<p>Returns the PSGI application code reference for the current Dancer2 app.</p>
<p><b>When to use</b>: Integrate the Dancer2 application with other PSGI-compatible frameworks or servers.</p>
<p><b>Related Keywords</b>: &quot;psgi_app&quot;, &quot;dance&quot;</p> <h3>&quot;true&quot;</h3>
<p>Returns a true value.</p>
<p><b>When to use</b>: Explicitly return a true value in your application.</p>
<p><b>Related Keywords</b>: &quot;false&quot;</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
