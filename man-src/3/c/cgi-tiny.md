---
title: "CGI::Tiny(3)"
name: "cgi-tiny"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-tiny/"
description: "CGI::Tiny – Common Gateway Interface, with no frills"
---

<p>CGI::Tiny – Common Gateway Interface, with no frills</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  cgi {
    my $cgi = $_;
    $cgi-&gt;set_error_handler(sub {
      my ($cgi, $error, $rendered) = @_;
      warn $error;
      unless ($rendered) {
        if ($cgi-&gt;response_status_code == 413) {
          $cgi-&gt;render(json =&gt; {error =&gt; 'Request body limit exceeded'});
        } elsif ($cgi-&gt;response_status_code == 400) {
          $cgi-&gt;render(json =&gt; {error =&gt; 'Bad request'});
        } else {
          $cgi-&gt;render(json =&gt; {error =&gt; 'Internal server error'});
        }
      }
    });
    my $method = $cgi-&gt;method;
    my $fribble;
    if ($method eq 'GET' or $method eq 'HEAD') {
      $fribble = $cgi-&gt;query_param('fribble');
    } elsif ($method eq 'POST') {
      $fribble = $cgi-&gt;body_param('fribble');
    } else {
      $cgi-&gt;set_response_status(405)-&gt;render;
      exit;
    }
    die "Invalid fribble parameter" unless length $fribble;
    if ($cgi-&gt;param('download')) {
      $cgi-&gt;set_response_disposition(attachment =&gt; 'fribble.json');
    }
    $cgi-&gt;render(json =&gt; {fribble =&gt; $fribble});
  };</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Tiny provides a modern interface to write CGI &lt;https://en.wikipedia.org/wiki/Common_Gateway_Interface&gt; scripts to dynamically respond to HTTP requests as defined in RFC 3875 &lt;https://tools.ietf.org/html/rfc3875&gt;. It is intended to be:</p>
<ul> <li>Minimal <p>CGI::Tiny contains a small amount of code and (on modern Perls) no non-core requirements. No framework needed.</p> </li> <li>Simple <p>CGI::Tiny is straightforward to use, avoids anything magical or surprising, and provides easy access to the most commonly needed features.</p> </li> <li>Robust <p>CGI::Tiny's interface is designed to help the developer follow best practices and avoid common pitfalls and vulnerabilities by default.</p> </li> <li>Lazy <p>CGI::Tiny only loads code or processes information once it is needed, so simple requests can be handled without unnecessary overhead.</p> </li> <li>Restrained <p>CGI::Tiny is designed for the CGI protocol which executes the program again for every request. It is not suitable for persistent protocols like FastCGI or PSGI.</p> </li> <li>Flexible <p>CGI::Tiny can be used with other modules to handle tasks like routing and templating, and doesn't impose unnecessary constraints to reading input or rendering output.</p> </li>
</ul>
<p>Most applications are better written in a PSGI-compatible framework (e.g. Dancer2 or Mojolicious) and deployed in a persistent application server so that the application does not have to start up again every time it receives a request. CGI::Tiny, and the CGI protocol in general, is only suited for restricted deployment environments that can only run CGI scripts, or applications that don't need to scale.</p>
<p>See &quot;COMPARISON TO CGI.PM&quot;.</p> <h2>USAGE</h2>
<p>CGI::Tiny's interface is the &quot;cgi&quot; block.</p>

<pre>  use CGI::Tiny;
  cgi {
    my $cgi = $_;
    # set up error handling on $cgi
    # inspect request data via $cgi
    # set response headers if needed via $cgi
    # render response with $cgi-&gt;render or $cgi-&gt;render_chunk
  };
</pre>
<p>The block is immediately run with $_ set to a CGI::Tiny object, which &quot;METHODS&quot; can be called on to read request information and render a response.</p>
<p>If an exception is thrown within the block, or the block does not render a response, it will run the handler set by &quot;set_error_handler&quot; if any, or by default emit the error as a warning and (if nothing has been rendered yet) render a 500 Internal Server Error.</p>
<p>The default server error will also be rendered if the process ends abnormally between importing from CGI::Tiny and the start of the &quot;cgi&quot; block. To load CGI::Tiny without triggering this cleanup mechanism or making the &quot;cgi&quot; block available (such as to use convenience &quot;FUNCTIONS&quot; in non-CGI code), load the module with &quot;use CGI::Tiny ();&quot; or &quot;require CGI::Tiny;&quot;.</p>
<p><b>NOTE:</b> The &quot;cgi&quot; block's current implementation as a regular exported subroutine is an implementation detail, and future implementations reserve the right to provide it as an XSUB or keyword for performance reasons. Don't call it as &quot;CGI::Tiny::cgi&quot;, don't rely on @_ being set, and don't use &quot;return&quot; to exit the block; use &quot;exit&quot; to end a CGI script early after rendering a response.</p>
<p>See CGI::Tiny::Cookbook for advanced usage examples.</p> <h2>DATA SAFETY</h2>
<p>CGI::Tiny does not provide any special affordances for taint mode as it is overeager, imprecise, and can significantly impact performance. Web developers should instead proactively take care not to use any request data (including request headers, form fields, or other request content) directly in an unsafe manner, as it can make the program vulnerable to injections that cause undesired or dangerous behavior. The most common risks to watch out for include:</p>
<ul> <li>System commands <p>Do not interpolate arbitrary data into a shell command, such as with &quot;system&quot; or backticks. Data can be safely passed as command arguments using methods that bypass the shell, such as the list form of &quot;system&quot;, or modules like IPC::System::Simple, IPC::ReadpipeX, and IPC::Run3. If shell features are needed, data can be escaped for bourne-style shells with String::ShellQuote.</p> </li> <li>Database queries <p>Do not interpolate arbitrary data into database queries. Data can be safely passed to database queries using placeholders &lt;https://metacpan.org/pod/DBI#Placeholders-and-Bind-Values&gt;.</p> </li> <li>Regex <p>Do not interpolate arbitrary data into regular expressions, such as the &quot;m//&quot; or &quot;s///&quot; operators, or the first argument to &quot;split&quot;. Data can be safely included in a regex to match it as an exact string by escaping it with the &quot;quotemeta&quot; function or equivalent &quot;\Q&quot; escape sequence.</p> </li> <li>HTML <p>Do not interpolate arbitrary data into HTML. Data can be safely included in HTML by escaping it with &quot;escape_html&quot;, or passing it to an HTML template engine with an auto-escape feature; see &quot;Templating&quot; in CGI::Tiny::Cookbook.</p> </li>
</ul> <h2>METHODS</h2>
<p>The following methods can be called on the CGI::Tiny object provided to the &quot;cgi&quot; block.</p> <h3>Setup</h3>
<p><i>set_error_handler</i></p>

<pre>  $cgi = $cgi-&gt;set_error_handler(sub {
    my ($cgi, $error, $rendered) = @_;
    ...
  });
</pre>
<p>Sets an error handler to run in the event of an exception or if the script ends without rendering a response. The handler will be called with the CGI::Tiny object, the error value, and a boolean indicating whether response headers have been rendered yet.</p>
<p>The error value can be any exception thrown by Perl or user code. It should generally not be included in any response rendered to the client, but instead warned or logged.</p>
<p>Exceptions may occur before or after response headers have been rendered. If response headers have not been rendered, error handlers may inspect &quot;response_status_code&quot; and/or render some error response. The response status code will be set to 500 when this handler is called if it has not been set to a specific 400- or 500-level error status.</p>
<p>If the error handler itself throws an exception, that error and the original error will be emitted as a warning. If no response has been rendered after the error handler completes or dies, a default error response will be rendered.</p>
<p><b>NOTE:</b> The error handler is only meant for logging and customization of the final error response in a failed request dispatch; to handle exceptions within standard application flow without causing an error response, use an exception handling mechanism such as Syntax::Keyword::Try or Feature::Compat::Try (which will use the new &quot;try&quot; feature if available).</p>
<p><i>set_request_body_buffer</i></p>

<pre>  $cgi = $cgi-&gt;set_request_body_buffer(256*1024);
</pre>
<p>Sets the buffer size (number of bytes to read at once) for reading the request body. Defaults to the value of the &quot;CGI_TINY_REQUEST_BODY_BUFFER&quot; environment variable or 262144 (256 KiB). A value of 0 will use the default value.</p>
<p><i>set_request_body_limit</i></p>

<pre>  $cgi = $cgi-&gt;set_request_body_limit(16*1024*1024);
</pre>
<p>Sets the limit in bytes for the request body. Defaults to the value of the &quot;CGI_TINY_REQUEST_BODY_LIMIT&quot; environment variable or 16777216 (16 MiB). A value of 0 will remove the limit (not recommended unless you have other safeguards on memory usage).</p>
<p>Since the request body is not parsed until needed, methods that parse the request body like &quot;body&quot; or &quot;upload&quot; will set the response status to &quot;413 Payload Too Large&quot; and throw an exception if the content length is over the limit. Files uploaded through a &quot;multipart/form-data&quot; request body also count toward this limit, though they are streamed to temporary files when parsed.</p>
<p><i>set_multipart_form_options</i></p>

<pre>  $cgi = $cgi-&gt;set_multipart_form_options({discard_files =&gt; 1, tempfile_args =&gt; [SUFFIX =&gt; '.dat']});
</pre>
<p>Set a hash reference of options to pass when parsing a &quot;multipart/form-data&quot; request body with &quot;parse_multipart_form_data&quot; in CGI::Tiny::Multipart. No effect after the form data has been parsed such as by calling &quot;body_params&quot; or &quot;uploads&quot; for the first time.</p>
<p><b>NOTE:</b> Options like &quot;parse_as_files&quot; and &quot;on_file_buffer&quot; can alter the &quot;content&quot; and &quot;file&quot; keys of the form field structure returned by &quot;body_parts&quot;. Thus &quot;uploads&quot; may not contain &quot;file&quot; and may instead contain &quot;content&quot;, and &quot;body_params&quot; text field values may be read from &quot;file&quot;, which will be expected to be a seekable filehandle if present.</p>
<p><i>set_multipart_form_charset</i></p>

<pre>  $cgi = $cgi-&gt;set_multipart_form_charset('UTF-8');
</pre>
<p>Sets the default charset for decoding &quot;multipart/form-data&quot; forms, defaults to &quot;UTF-8&quot;. Parameter and upload field names, upload filenames, and text parameter values that don't specify a charset will be decoded from this charset. Set to an empty string to disable this decoding, effectively interpreting such values in &quot;ISO-8859-1&quot;.</p>
<p><i>set_input_handle</i></p>

<pre>  $cgi = $cgi-&gt;set_input_handle($fh);
</pre>
<p>Sets the input handle to read the request body from. If not set, reads from &quot;STDIN&quot;. The handle will have &quot;binmode&quot; applied before reading to remove any translation layers.</p>
<p><i>set_output_handle</i></p>

<pre>  $cgi = $cgi-&gt;set_output_handle($fh);
</pre>
<p>Sets the output handle to print the response to. If not set, prints to &quot;STDOUT&quot;. The handle will have &quot;binmode&quot; applied before printing to remove any translation layers.</p> <h3>Request Environment</h3>
<p>CGI::Tiny provides direct access to CGI request meta-variables &lt;https://tools.ietf.org/html/rfc3875#section-4.1&gt; via methods that map to the equivalent uppercase names (and a few short aliases). Since CGI does not distinguish between missing and empty values, missing values will be normalized to an empty string.</p>
<p><i>auth_type</i></p>

<pre>  # AUTH_TYPE=&quot;Basic&quot;
  my $auth_type = $cgi-&gt;auth_type;
</pre>
<p>The authentication scheme used in the &quot;Authorization&quot; HTTP request header if any.</p>
<p><i>content_length</i></p>

<pre>  # CONTENT_LENGTH=&quot;42&quot;
  my $content_length = $cgi-&gt;content_length;
</pre>
<p>The size in bytes of the request body content if any.</p>
<p><i>content_type</i></p>

<pre>  # CONTENT_TYPE=&quot;text/plain;charset=UTF-8&quot;
  my $content_type = $cgi-&gt;content_type;
</pre>
<p>The MIME type of the request body content if any.</p>
<p><i>gateway_interface</i></p>

<pre>  # GATEWAY_INTERFACE=&quot;CGI/1.1&quot;
  my $gateway_inteface = $cgi-&gt;gateway_interface;
</pre>
<p>The CGI version used for communication with the CGI server.</p>
<p><i>path_info</i></p>
<p><i>path</i></p>

<pre>  # PATH_INFO=&quot;/foo/42&quot;
  my $path = $cgi-&gt;path_info;
  my $path = $cgi-&gt;path;
</pre>
<p>The URL path following the &quot;SCRIPT_NAME&quot; in the request URL if any.</p>
<p><i>path_translated</i></p>

<pre>  # PATH_TRANSLATED=&quot;/var/www/html/foo/42&quot;
  my $path_translated = $cgi-&gt;path_translated;
</pre>
<p>A local file path derived from &quot;PATH_INFO&quot; by the CGI server, as if it were a request to the document root, if it chooses to provide it.</p>
<p><i>query_string</i></p>
<p><i>query</i></p>

<pre>  # QUERY_STRING=&quot;foo=bar&quot;
  my $query = $cgi-&gt;query_string;
  my $query = $cgi-&gt;query;
</pre>
<p>The query string component of the request URL.</p>
<p><i>remote_addr</i></p>

<pre>  # REMOTE_ADDR=&quot;8.8.8.8&quot;
  my $remote_addr = $cgi-&gt;remote_addr;
</pre>
<p>The IPv4 or IPv6 address of the requesting client.</p>
<p><i>remote_host</i></p>

<pre>  # REMOTE_HOST=&quot;example.com&quot;
  my $remote_host = $cgi-&gt;remote_host;
</pre>
<p>The domain name of the requesting client if available, or &quot;REMOTE_ADDR&quot;.</p>
<p><i>remote_ident</i></p>

<pre>  # REMOTE_IDENT=&quot;someuser&quot;
  my $remote_ident = $cgi-&gt;remote_ident;
</pre>
<p>The identity of the client reported by an RFC 1413 ident request if available.</p>
<p><i>remote_user</i></p>

<pre>  # REMOTE_USER=&quot;someuser&quot;
  my $remote_user = $cgi-&gt;remote_user;
</pre>
<p>The user identity provided as part of an &quot;AUTH_TYPE&quot; authenticated request.</p>
<p><i>request_method</i></p>
<p><i>method</i></p>

<pre>  # REQUEST_METHOD=&quot;GET&quot;
  my $method = $cgi-&gt;request_method;
  my $method = $cgi-&gt;method;
</pre>
<p>The HTTP request method verb.</p>
<p><i>script_name</i></p>

<pre>  # SCRIPT_NAME=&quot;/cgi-bin/script.cgi&quot;
  my $script_name = $cgi-&gt;script_name;
</pre>
<p>The host-relative URL path to the CGI script.</p>
<p><i>server_name</i></p>

<pre>  # SERVER_NAME=&quot;example.com&quot;
  my $server_name = $cgi-&gt;server_name;
</pre>
<p>The hostname of the server as the target of the request, such as from the &quot;Host&quot; HTTP request header.</p>
<p><i>server_port</i></p>

<pre>  # SERVER_PORT=&quot;443&quot;
  my $server_port = $cgi-&gt;server_port;
</pre>
<p>The TCP port on which the server received the request.</p>
<p><i>server_protocol</i></p>

<pre>  # SERVER_PROTOCOL=&quot;HTTP/1.1&quot;
  my $server_protocol = $cgi-&gt;server_protocol;
</pre>
<p>The HTTP protocol version of the request.</p>
<p><i>server_software</i></p>

<pre>  # SERVER_SOFTWARE=&quot;Apache\/2.4.37 (centos)&quot;
  my $server_software = $cgi-&gt;server_software;
</pre>
<p>The name and version of the CGI server.</p> <h3>Request Parsing</h3>
<p><i>headers</i></p>

<pre>  my $hashref = $cgi-&gt;headers;
</pre>
<p>Hash reference of available request header names and values. Header names are represented in lowercase.</p>
<p><i>header</i></p>

<pre>  my $value = $cgi-&gt;header('Accept-Language');
</pre>
<p>Retrieve the value of a request header by name (case insensitive). CGI request headers can only contain a single value, which may be combined from multiple values.</p>
<p><i>cookies</i></p>

<pre>  my $pairs = $cgi-&gt;cookies;
</pre>
<p>Retrieve request cookies as an ordered array reference of name/value pairs, represented as two-element array references.</p>
<p><i>cookie_names</i></p>

<pre>  my $arrayref = $cgi-&gt;cookie_names;
</pre>
<p>Retrieve request cookie names as an ordered array reference, without duplication.</p>
<p><i>cookie</i></p>

<pre>  my $value = $cgi-&gt;cookie('foo');
</pre>
<p>Retrieve the value of a request cookie by name. If multiple cookies were passed with the same name, returns the last value. Use &quot;cookie_array&quot; to get multiple values of a cookie name.</p>
<p><i>cookie_array</i></p>

<pre>  my $arrayref = $cgi-&gt;cookie_array('foo');
</pre>
<p>Retrieve values of a request cookie name as an ordered array reference.</p>
<p><i>params</i></p>

<pre>  my $pairs = $cgi-&gt;params;
</pre>
<p>Retrieve URL query string parameters and &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameters as an ordered array reference of name/value pairs, represented as two-element array references. Names and values are decoded to Unicode characters.</p>
<p>Query parameters are returned first, followed by body parameters. Use &quot;query_params&quot; or &quot;body_params&quot; to retrieve query or body parameters separately.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;body_params&quot;.</p>
<p><i>param_names</i></p>

<pre>  my $arrayref = $cgi-&gt;param_names;
</pre>
<p>Retrieve URL query string parameter names and &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameter names, decoded to Unicode characters, as an ordered array reference, without duplication.</p>
<p>Query parameter names are returned first, followed by body parameter names. Use &quot;query_param_names&quot; or &quot;body_param_names&quot; to retrieve query or body parameter names separately.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;body_params&quot;.</p>
<p><i>param</i></p>

<pre>  my $value = $cgi-&gt;param('foo');
</pre>
<p>Retrieve value of a named URL query string parameter or &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameter, decoded to Unicode characters.</p>
<p>If the parameter name was passed multiple times, returns the last body parameter value if any, otherwise the last query parameter value. Use &quot;param_array&quot; to get multiple values of a parameter, or &quot;query_param&quot; or &quot;body_param&quot; to retrieve the last query or body parameter value specifically.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;body_params&quot;.</p>
<p><i>param_array</i></p>

<pre>  my $arrayref = $cgi-&gt;param_array('foo');
</pre>
<p>Retrieve values of a named URL query string parameter or &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameter, decoded to Unicode characters, as an ordered array reference.</p>
<p>Query parameter values will be returned first, followed by body parameter values. Use &quot;query_param_array&quot; or &quot;body_param_array&quot; to retrieve query or body parameter values separately.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;body_params&quot;.</p>
<p><i>query_params</i></p>

<pre>  my $pairs = $cgi-&gt;query_params;
</pre>
<p>Retrieve URL query string parameters as an ordered array reference of name/value pairs, represented as two-element array references. Names and values are decoded to Unicode characters.</p>
<p><i>query_param_names</i></p>

<pre>  my $arrayref = $cgi-&gt;query_param_names;
</pre>
<p>Retrieve URL query string parameter names, decoded to Unicode characters, as an ordered array reference, without duplication.</p>
<p><i>query_param</i></p>

<pre>  my $value = $cgi-&gt;query_param('foo');
</pre>
<p>Retrieve value of a named URL query string parameter, decoded to Unicode characters.</p>
<p>If the parameter name was passed multiple times, returns the last value. Use &quot;query_param_array&quot; to get multiple values of a parameter.</p>
<p><i>query_param_array</i></p>

<pre>  my $arrayref = $cgi-&gt;query_param_array('foo');
</pre>
<p>Retrieve values of a named URL query string parameter, decoded to Unicode characters, as an ordered array reference.</p>
<p><i>body</i></p>

<pre>  my $bytes = $cgi-&gt;body;
</pre>
<p>Retrieve the request body as bytes.</p>
<p><b>NOTE:</b> This will read the whole request body into memory, so make sure the &quot;set_request_body_limit&quot; can fit well within the available memory.</p>
<p>Not available after calling &quot;body_parts&quot;, &quot;body_params&quot;, or &quot;uploads&quot; (or related accessors) on a &quot;multipart/form-data&quot; request, since this type of request body is not retained in memory after parsing.</p>
<p><i>body_json</i></p>

<pre>  my $data = $cgi-&gt;body_json;
</pre>
<p>Decode an &quot;application/json&quot; request body from UTF-8-encoded JSON.</p>
<p><b>NOTE:</b> This will read the whole request body into memory, so make sure the &quot;set_request_body_limit&quot; can fit well within the available memory.</p>
<p><i>body_params</i></p>

<pre>  my $pairs = $cgi-&gt;body_params;
</pre>
<p>Retrieve &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameters as an ordered array reference of name/value pairs, represented as two-element array references. Names and values are decoded to Unicode characters.</p>
<p><b>NOTE:</b> This will read the text form fields into memory, so make sure the &quot;set_request_body_limit&quot; can fit well within the available memory. &quot;multipart/form-data&quot; file uploads will be streamed to temporary files accessible via &quot;uploads&quot; and related methods.</p>
<p><i>body_param_names</i></p>

<pre>  my $arrayref = $cgi-&gt;body_param_names;
</pre>
<p>Retrieve &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameter names, decoded to Unicode characters, as an ordered array reference, without duplication.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;body_params&quot;.</p>
<p><i>body_param</i></p>

<pre>  my $value = $cgi-&gt;body_param('foo');
</pre>
<p>Retrieve value of a named &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameter, decoded to Unicode characters.</p>
<p>If the parameter name was passed multiple times, returns the last value. Use &quot;body_param_array&quot; to get multiple values of a parameter.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;body_params&quot;.</p>
<p><i>body_param_array</i></p>

<pre>  my $arrayref = $cgi-&gt;body_param_array('foo');
</pre>
<p>Retrieve values of a named &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; body parameter, decoded to Unicode characters, as an ordered array reference.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;body_params&quot;.</p>
<p><i>body_parts</i></p>

<pre>  my $parts = $cgi-&gt;body_parts;
</pre>
<p>Retrieve &quot;multipart/form-data&quot; request body parts as an ordered array reference using &quot;parse_multipart_form_data&quot; in CGI::Tiny::Multipart. Most applications should retrieve multipart form data through &quot;body_params&quot; and &quot;uploads&quot; (or related accessors) instead.</p>
<p><b>NOTE:</b> This will read the text form fields into memory, so make sure the &quot;set_request_body_limit&quot; can fit well within the available memory. File uploads will be streamed to temporary files.</p>
<p><i>uploads</i></p>

<pre>  my $pairs = $cgi-&gt;uploads;
</pre>
<p>Retrieve &quot;multipart/form-data&quot; file uploads as an ordered array reference of name/upload pairs, represented as two-element array references. Names are decoded to Unicode characters.</p>
<p><b>NOTE:</b> This will read the text form fields into memory, so make sure the &quot;set_request_body_limit&quot; can fit well within the available memory.</p>
<p>File uploads are represented as a hash reference containing the following keys:</p>
<dl> 
<dt>filename</dt> 
<dd>Original filename supplied to file input. An empty filename may indicate that no file was submitted.</dd> 
<dt>content_type</dt> 
<dd>&quot;Content-Type&quot; of uploaded file, undef if unspecified.</dd> 
<dt>size</dt> 
<dd>File size in bytes.</dd> 
<dt>file</dt> 
<dd>File::Temp object storing the file contents in a temporary file, which will be cleaned up when the CGI script ends by default. The filehandle will be open with the &quot;seek&quot; pointer at the start of the file for reading.</dd>
</dl>
<p><i>upload_names</i></p>

<pre>  my $arrayref = $cgi-&gt;upload_names;
</pre>
<p>Retrieve &quot;multipart/form-data&quot; file upload names, decoded to Unicode characters, as an ordered array reference, without duplication.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;uploads&quot;.</p>
<p><i>upload</i></p>

<pre>  my $upload = $cgi-&gt;upload('foo');
</pre>
<p>Retrieve a named &quot;multipart/form-data&quot; file upload. If the upload name was passed multiple times, returns the last value. Use &quot;upload_array&quot; to get multiple uploads with the same name.</p>
<p>See &quot;uploads&quot; for details on the representation of the upload.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;uploads&quot;.</p>
<p><i>upload_array</i></p>

<pre>  my $arrayref = $cgi-&gt;upload_array('foo');
</pre>
<p>Retrieve all &quot;multipart/form-data&quot; file uploads of the specified name as an ordered array reference.</p>
<p>See &quot;uploads&quot; for details on the representation of the uploads.</p>
<p><b>NOTE:</b> This will read the text form fields into memory as in &quot;uploads&quot;.</p> <h3>Response</h3>
<p><i>set_nph</i></p>

<pre>  $cgi = $cgi-&gt;set_nph;
  $cgi = $cgi-&gt;set_nph(1);
</pre>
<p>If set to a true value or called without a value before rendering response headers, CGI::Tiny will act as a NPH (Non-Parsed Header) &lt;https://tools.ietf.org/html/rfc3875#section-5&gt; script and render full HTTP response headers. This may be required for some CGI servers, or enable unbuffered responses or HTTP extensions not supported by the CGI server.</p>
<p>No effect after response headers have been rendered.</p>
<p><i>set_response_body_buffer</i></p>

<pre>  $cgi = $cgi-&gt;set_response_body_buffer(128*1024);
</pre>
<p>Sets the buffer size (number of bytes to read at once) for streaming a &quot;file&quot; or &quot;handle&quot; response body with &quot;render&quot; or &quot;render_chunk&quot;. Defaults to the value of the &quot;CGI_TINY_RESPONSE_BODY_BUFFER&quot; environment variable or 131072 (128 KiB). A value of 0 will use the default value.</p>
<p><i>set_response_status</i></p>

<pre>  $cgi = $cgi-&gt;set_response_status(404);
  $cgi = $cgi-&gt;set_response_status('500 Internal Server Error');
</pre>
<p>Sets the response HTTP status code. A full status string including a human-readable message will be used as-is. A bare status code must be a known HTTP status code &lt;https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml&gt; and will have the standard human-readable message appended.</p>
<p>No effect after response headers have been rendered.</p>
<p>The CGI protocol assumes a status of &quot;200 OK&quot; if no response status is set.</p>
<p><i>set_response_disposition</i></p>

<pre>  $cgi = $cgi-&gt;set_response_disposition('attachment');
  $cgi = $cgi-&gt;set_response_disposition(attachment =&gt; $filename);
  $cgi = $cgi-&gt;set_response_disposition('inline'); # default behavior
  $cgi = $cgi-&gt;set_response_disposition(inline =&gt; $filename);
</pre>
<p>Sets the response &quot;Content-Disposition&quot; header to indicate how the client should present the response, with an optional filename specified in Unicode characters. &quot;attachment&quot; suggests to download the content as a file, and &quot;inline&quot; suggests to display the content inline (the default behavior). No effect after response headers have been rendered.</p>
<p><i>set_response_type</i></p>

<pre>  $cgi = $cgi-&gt;set_response_type('application/xml');
</pre>
<p>Sets the response &quot;Content-Type&quot; header, to override autodetection in &quot;render&quot; or &quot;render_chunk&quot;. &quot;undef&quot; will remove the override. No effect after response headers have been rendered.</p>
<p><i>set_response_charset</i></p>

<pre>  $cgi = $cgi-&gt;set_response_charset('UTF-8');
</pre>
<p>Set charset to use when rendering &quot;text&quot;, &quot;html&quot;, or &quot;xml&quot; response content, defaults to &quot;UTF-8&quot;.</p>
<p><i>add_response_header</i></p>

<pre>  $cgi = $cgi-&gt;add_response_header('Content-Language' =&gt; 'en');
</pre>
<p>Adds a custom response header. No effect after response headers have been rendered.</p>
<p><b>NOTE:</b> Header names are case insensitive and CGI::Tiny does not attempt to deduplicate or munge headers that have been added manually. Headers are printed in the response in the same order added, and adding the same header multiple times will result in multiple instances of that response header.</p>
<p><i>add_response_cookie</i></p>

<pre>  $cgi = $cgi-&gt;add_response_cookie($name =&gt; $value,
    Expires   =&gt; 'Sun, 06 Nov 1994 08:49:37 GMT',
    HttpOnly  =&gt; 1,
    'Max-Age' =&gt; 3600,
    Path      =&gt; '/foo',
    SameSite  =&gt; 'Strict',
    Secure    =&gt; 1,
  );
</pre>
<p>Adds a &quot;Set-Cookie&quot; response header. No effect after response headers have been rendered.</p>
<p>Cookie values should consist only of simple ASCII text; see &quot;Cookies&quot; in CGI::Tiny::Cookbook for methods of storing more complex strings and data structures.</p>
<p>Optional cookie attributes are specified in key-value pairs after the cookie name and value. Cookie attribute names are case-insensitive.</p>
<dl> 
<dt>Domain</dt> 
<dd>Domain for which cookie is valid. Defaults to the host of the current document URL, not including subdomains.</dd> 
<dt>Expires</dt> 
<dd>Expiration date string for cookie. Defaults to persisting for the current browser session. &quot;epoch_to_date&quot; can be used to generate the appropriate date string format.</dd> 
<dt>HttpOnly</dt> 
<dd>If set to a true value, the cookie will be restricted from client-side scripts.</dd> 
<dt>Max-Age</dt> 
<dd>Max age of cookie before it expires, in seconds, as an alternative to specifying &quot;Expires&quot;.</dd> 
<dt>Path</dt> 
<dd>URL path for which cookie is valid.</dd> 
<dt>SameSite</dt> 
<dd>&quot;Strict&quot; to restrict the cookie to requests from the same site, &quot;Lax&quot; to allow it additionally in certain cross-site requests. This attribute is currently part of a draft specification so its handling may change, but it is supported by most browsers.</dd> 
<dt>Secure</dt> 
<dd>If set to a true value, the cookie will be restricted to HTTPS requests.</dd>
</dl>
<p><i>reset_response_headers</i></p>

<pre>  $cgi = $cgi-&gt;reset_response_headers;
</pre>
<p>Remove any pending response headers set by &quot;add_response_header&quot; or &quot;add_response_cookie&quot;. No effect after response headers have been rendered.</p>
<p><i>response_status_code</i></p>

<pre>  my $code = $cgi-&gt;response_status_code;
</pre>
<p>Numerical response HTTP status code that will be sent when headers are rendered, as set by &quot;set_response_status&quot; or an error occurring. Defaults to 200.</p>
<p><i>render</i></p>

<pre>  $cgi = $cgi-&gt;render;                        # default Content-Type:
  $cgi = $cgi-&gt;render(text     =&gt; $text);     # text/plain;charset=$charset
  $cgi = $cgi-&gt;render(html     =&gt; $html);     # text/html;charset=$charset
  $cgi = $cgi-&gt;render(xml      =&gt; $xml);      # application/xml;charset=$charset
  $cgi = $cgi-&gt;render(json     =&gt; $ref);      # application/json;charset=UTF-8
  $cgi = $cgi-&gt;render(data     =&gt; $bytes);    # application/octet-stream
  $cgi = $cgi-&gt;render(file     =&gt; $filepath); # application/octet-stream
  $cgi = $cgi-&gt;render(redirect =&gt; $url);
</pre>
<p>Renders response headers and then fixed-length response content of a type indicated by the first parameter, if any. A &quot;Content-Length&quot; header will be set to the length of the encoded response content, and further calls to &quot;render&quot; or &quot;render_chunk&quot; will throw an exception. Use &quot;render_chunk&quot; instead to render without a &quot;Content-Length&quot; header.</p>
<p>The &quot;Content-Type&quot; response header will be set according to &quot;set_response_type&quot;, or autodetected depending on the data type of any non-empty response content passed.</p>
<p>The &quot;Date&quot; response header will be set to the current time as an HTTP date string if not set manually.</p>
<p>If the &quot;request_method&quot; is &quot;HEAD&quot;, any provided response content will be ignored (other than redirect URLs) and &quot;Content-Length&quot; will be set to 0.</p>
<p>&quot;text&quot;, &quot;html&quot;, or &quot;xml&quot; data is expected to be decoded Unicode characters, and will be encoded according to &quot;set_response_charset&quot; (UTF-8 by default). Unicode::UTF8 will be used for efficient UTF-8 encoding if available.</p>
<p>&quot;json&quot; data structures will be encoded to JSON and UTF-8.</p>
<p>&quot;data&quot; or &quot;file&quot; will render bytes from a string or local file path respectively. A &quot;handle&quot;, or a &quot;file&quot; whose size cannot be determined accurately from the filesystem, must be rendered using &quot;render_chunk&quot; since its &quot;Content-Length&quot; cannot be determined beforehand.</p>
<p>&quot;redirect&quot; will set a &quot;Location&quot; header to redirect the client to another URL. The response status will be set to 302 Found unless a different 300-level status has been set with &quot;set_response_status&quot;. It will set a &quot;Content-Length&quot; of 0, and it will not set a &quot;Content-Type&quot; response header.</p>
<p><i>render_chunk</i></p>

<pre>  $cgi = $cgi-&gt;render_chunk;                        # default Content-Type:
  $cgi = $cgi-&gt;render_chunk(text   =&gt; $text);       # text/plain;charset=$charset
  $cgi = $cgi-&gt;render_chunk(html   =&gt; $html);       # text/html;charset=$charset
  $cgi = $cgi-&gt;render_chunk(xml    =&gt; $xml);        # application/xml;charset=$charset
  $cgi = $cgi-&gt;render_chunk(json   =&gt; $ref);        # application/json;charset=UTF-8
  $cgi = $cgi-&gt;render_chunk(data   =&gt; $bytes);      # application/octet-stream
  $cgi = $cgi-&gt;render_chunk(file   =&gt; $filepath);   # application/octet-stream
  $cgi = $cgi-&gt;render_chunk(handle =&gt; $filehandle); # application/octet-stream
</pre>
<p>Renders response headers the first time it is called, and then chunked response content of a type indicated by the first parameter, if any. No &quot;Content-Length&quot; header will be set, and &quot;render_chunk&quot; may be called additional times with more response content.</p>
<p>&quot;render_chunk&quot; does not impose a chunked response, it simply does not generate a &quot;Content-Length&quot; header. For content where the total encoded content length is known in advance but the content can't be passed to a single &quot;render&quot; call, a &quot;Content-Length&quot; header can be set manually with &quot;add_response_header&quot;, and then &quot;render_chunk&quot; may be used to render each part.</p>
<p>The &quot;Content-Type&quot; response header will be set according to &quot;set_response_type&quot;, or autodetected depending on the data type passed in the first call to &quot;render_chunk&quot;, or to &quot;application/octet-stream&quot; if there is no more appropriate value. It will be set even if no content is passed to the first &quot;render_chunk&quot; call, in case content is rendered in subsequent calls.</p>
<p>The &quot;Date&quot; response header will be set to the current time as an HTTP date string if not set manually.</p>
<p>If the &quot;request_method&quot; is &quot;HEAD&quot;, any provided response content will be ignored.</p>
<p>&quot;text&quot;, &quot;html&quot;, or &quot;xml&quot; data is expected to be decoded Unicode characters, and will be encoded according to &quot;set_response_charset&quot; (UTF-8 by default). Unicode::UTF8 will be used for efficient UTF-8 encoding if available.</p>
<p>&quot;json&quot; data structures will be encoded to JSON and UTF-8.</p>
<p>&quot;data&quot;, &quot;file&quot;, or &quot;handle&quot; will render bytes from a string, local file path, or open filehandle respectively. A &quot;handle&quot; will have &quot;binmode&quot; applied to remove any translation layers, and its contents will be streamed until EOF.</p>
<p>&quot;redirect&quot; responses must be rendered with &quot;render&quot;.</p> <h2>FUNCTIONS</h2>
<p>The following convenience functions are provided but not exported.</p> <h3>epoch_to_date</h3>
<pre>  my $date = CGI::Tiny::epoch_to_date $epoch;
</pre>
<p>Convert a Unix epoch timestamp, such as returned by &quot;time&quot;, to a RFC 1123 HTTP date string suitable for use in HTTP headers such as &quot;Date&quot; and &quot;Expires&quot;.</p> <h3>date_to_epoch</h3>
<pre>  my $epoch = CGI::Tiny::date_to_epoch $date;
</pre>
<p>Parse a RFC 1123 HTTP date string to a Unix epoch timestamp. For compatibility as required by RFC 7231 &lt;https://tools.ietf.org/html/rfc7231#section-7.1.1.1&gt;, legacy RFC 850 and ANSI C asctime date formats are also recognized. Returns &quot;undef&quot; if the string does not parse as any of these formats.</p>

<pre>  # RFC 1123
  my $epoch = CGI::Tiny::date_to_epoch 'Sun, 06 Nov 1994 08:49:37 GMT';
  # RFC 850
  my $epoch = CGI::Tiny::date_to_epoch 'Sunday, 06-Nov-94 08:49:37 GMT';
  # asctime
  my $epoch = CGI::Tiny::date_to_epoch 'Sun Nov  6 08:49:37 1994';
</pre> <h3>escape_html</h3>
<pre>  my $escaped = CGI::Tiny::escape_html $text;
</pre>
<p>Escapes characters that are unsafe for embedding in HTML text. The characters &quot;&amp;&lt;&gt;&quot;'&quot; will each be replaced with the corresponding HTML character reference (HTML entity).</p>
<p>This functionality is built into most HTML template engines; see &quot;Templating&quot; in CGI::Tiny::Cookbook. For more general HTML entity escaping and unescaping use HTML::Entities.</p> <h2>ENVIRONMENT</h2>
<p>CGI::Tiny recognizes the following environment variables, in addition to the standard CGI environment variables.</p>
<dl> 
<dt>CGI_TINY_REQUEST_BODY_BUFFER</dt> 
<dd>Default value for &quot;set_request_body_buffer&quot;.</dd> 
<dt>CGI_TINY_REQUEST_BODY_LIMIT</dt> 
<dd>Default value for &quot;set_request_body_limit&quot;.</dd> 
<dt>CGI_TINY_RESPONSE_BODY_BUFFER</dt> 
<dd>Default value for &quot;set_response_body_buffer&quot;.</dd>
</dl> <h2>DEBUGGING COMMANDS</h2>
<p>CGI::Tiny scripts can be executed from the commandline for debugging purposes. A command can be passed as the first argument to help set up the CGI environment.</p>
<p>These commands are considered a development interface and come with no stability guarantee.</p>

<pre>  $ ./script.cgi get '/?foo=bar'
  $ ./script.cgi head
  $ ./script.cgi post '/form' -C 'one=value' -C 'two=value' --content='foo=bar+baz'
      -H 'Content-Type: application/x-www-form-urlencoded'
  $ ./script.cgi put -H &quot;Content-Length: $(stat --printf='%s' foo.dat)&quot;
      -H &quot;Content-Type: $(file -bi foo.dat)&quot; &lt;foo.dat
  $ ./script.cgi delete -v '/item/42'
</pre>
<p>The &quot;get&quot;, &quot;head&quot;, &quot;post&quot;, &quot;put&quot;, and &quot;delete&quot; commands will emulate a request of the specified &quot;request_method&quot;. A following URL parameter will be passed as the &quot;path_info&quot; and &quot;query_string&quot; if present.</p>
<p>Request content may be provided through STDIN but the &quot;Content-Length&quot; request header must be set to the size of the input as required by the CGI spec.</p>
<p>The response will be printed to STDOUT as normal. You may wish to redirect the output of the command to a file or hexdump program if the response is expected not to be printable text in the character encoding of your terminal.</p>
<p>Options may follow the command:</p>
<dl> 
<dt>--content=&lt;string&gt;, -c &lt;string&gt;</dt> 
<dd>Passes the string value as request body content and sets the &quot;Content-Length&quot; request header to its size.</dd> 
<dt>--cookie=&lt;string&gt;, -C &lt;string&gt;</dt> 
<dd>String values of the form &quot;name=value&quot; will be passed as request cookies. Can appear multiple times.</dd> 
<dt>--header=&lt;string&gt;, -H &lt;string&gt;</dt> 
<dd>String values of the form &quot;Name: value&quot; will be passed as request headers. Can appear multiple times. If the same header name is provided multiple times, the values will be joined with commas, which is only valid for certain headers.</dd> 
<dt>--verbose, -v</dt> 
<dd>Includes response CGI headers (or HTTP headers in NPH mode) in the output before response content. Enabled automatically for &quot;head&quot;.</dd>
</dl> <h2>COMPARISON TO CGI.PM</h2>
<p>Traditionally, the CGI module (referred to as CGI.pm to differentiate it from the CGI protocol) has been used to write Perl CGI scripts. This module fills a similar need but has a number of interface differences to be aware of.</p>
<ul> <li>There is no CGI::Tiny object constructor; the object is accessible within the &quot;cgi&quot; block, only reads request data from the environment once it is accessed, and ensures that a valid response is rendered to avoid gateway errors even in the event of an exception or premature exit.</li> <li>Instead of global variables like $CGI::POST_MAX, global behavior settings are applied to the CGI::Tiny object inside the &quot;cgi&quot; block.</li> <li>Exceptions within the &quot;cgi&quot; block are handled by default by rendering a server error response and emitting the error as a warning. This can be customized with &quot;set_error_handler&quot;.</li> <li>Request parameter accessors in CGI::Tiny are not context sensitive, as context sensitivity can lead to surprising behavior and vulnerabilities &lt;https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-1572&gt;. &quot;param&quot;, &quot;query_param&quot;, &quot;body_param&quot;, and &quot;upload&quot; always return a single value; &quot;param_array&quot;, &quot;query_param_array&quot;, &quot;body_param_array&quot;, and &quot;upload_array&quot; must be used to retrieve multi-value parameters.</li> <li>CGI::Tiny's &quot;param&quot; accessor is also not method-sensitive; it accesses either query or body request parameters with the same behavior regardless of request method, and query and body request parameters can be accessed separately with &quot;query_param&quot; and &quot;body_param&quot; respectively.</li> <li>CGI::Tiny's &quot;param&quot; accessor only retrieves text parameters; uploaded files and their metadata are accessed with &quot;upload&quot; and related methods.</li> <li>CGI::Tiny decodes request parameters to Unicode characters automatically, and &quot;render&quot;/&quot;render_chunk&quot; provide methods to encode response content from Unicode characters to UTF-8 by default.</li> <li>In CGI.pm, response headers must be printed manually before any response content is printed to avoid malformed responses. In CGI::Tiny, the &quot;render&quot; or &quot;render_chunk&quot; methods are used to print response content, and automatically print response headers when first called. &quot;redirect&quot; responses are also handled by &quot;render&quot;.</li> <li>In CGI::Tiny, a custom response status is set by calling &quot;set_response_status&quot; before the first &quot;render&quot; or &quot;render_chunk&quot;, which only requires the status code and will add the appropriate human-readable status message itself.</li> <li>Response setters are distinct methods from request accessors in CGI::Tiny. &quot;content_type&quot;, &quot;header&quot;, and &quot;cookie&quot; are used to access request data, and &quot;set_response_type&quot;, &quot;add_response_header&quot;, and &quot;add_response_cookie&quot; are used to set response headers for the pending response before the first call to &quot;render&quot; or &quot;render_chunk&quot;.</li> <li>CGI::Tiny does not provide any HTML generation helpers, as this functionality is much better implemented by other robust implementations on CPAN; see &quot;Templating&quot; in CGI::Tiny::Cookbook.</li> <li>CGI::Tiny does not do any implicit encoding of cookie values or the &quot;Expires&quot; header or cookie attribute. See &quot;Cookies&quot; in CGI::Tiny::Cookbook for examples of encoding and decoding cookie values. The &quot;epoch_to_date&quot; convenience function is provided to render appropriate &quot;Expires&quot; date values.</li>
</ul>
<p>There are a number of alternatives to CGI.pm but they do not sufficiently address the design issues; primarily, none of them gracefully handle exceptions or failure to render a response, and several of them have no features for rendering responses.</p>
<ul> <li>CGI::Simple shares all of the interface design problems of CGI.pm, though it does not reimplement the HTML generation helpers.</li> <li>CGI::Thin is ancient and only implements parsing of request query or body parameters, without decoding them to Unicode characters.</li> <li>CGI::Minimal has context-sensitive parameter accessors, and only implements parsing of request query/body parameters (without decoding them to Unicode characters) and uploads.</li> <li>CGI::Lite has context-sensitive parameter accessors, and only implements parsing of request query/body parameters (without decoding them to Unicode characters), uploads, and cookies.</li> <li>CGI::Easy has a robust interface, but pre-parses all request information.</li>
</ul> <h2>CAVEATS</h2>
<p>CGI is an extremely simplistic protocol and relies particularly on the global state of environment variables and the &quot;STDIN&quot; and &quot;STDOUT&quot; standard filehandles. CGI::Tiny does not prevent you from messing with these interfaces directly, but it may result in confusion.</p>
<p>CGI::Tiny eschews certain sanity checking for performance reasons. For example, &quot;Content-Type&quot; and other header values set for the response should only contain ASCII text with no control characters, but CGI::Tiny does not verify this (though it does verify they do not contain newline characters to protect against HTTP response splitting).</p>
<p>Field names and filenames in &quot;multipart/form-data&quot; requests do not have a well-defined escape mechanism for special characters, so CGI::Tiny will not attempt to decode these names from however the client passes them aside from &quot;set_multipart_form_charset&quot;. For best compatibility, form field names should be ASCII without double quotes or semicolons.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>CGI::Alternatives, Mojolicious, Dancer2</p>
