---
title: "Net::FastCGI::Protocol(3)"
name: "net-fastcgi-protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-fastcgi-protocol/"
description: "Net::FastCGI::Protocol – Provides functions to build and parse FastCGI messages."
---

<p>Net::FastCGI::Protocol – Provides functions to build and parse FastCGI messages.</p> <h2>SYNOPSIS</h2>
<pre><code>    # FCGI_Header
    $octets = build_header($type, $request_id, $content_length, $padding_length);
    @values = parse_header($octets);
    $header = parse_header($octets);
    
    # FCGI_BeginRequestBody
    $octets = build_begin_request_body($role, $flags);
    @values = parse_begin_request_body($octets);
    
    # FCGI_EndRequestBody
    $octets = build_end_request_body($app_status, $protocol_status);
    @values = parse_end_request_body($octets);
    
    # FCGI_UnknownTypeBody
    $octets = build_unknown_type_body($type);
    @values = parse_unknown_type_body($octets);
    
    # FCGI_BeginRequestRecord
    $octets = build_begin_request_record($request_id, $role, $flags);
    
    # FCGI_EndRequestRecord
    $octets = build_end_request_record($request_id, $app_status, $protocol_status);
    
    # FCGI_UnknownTypeRecord
    $octets = build_unknown_type_record($type);
    
    # FCGI_NameValuePair's
    $octets = build_params($params);
    $params = parse_params($octets);
    $bool   = check_params($octets);
    
    # FCGI_Record
    $octets = build_record($type, $request_id);
    $octets = build_record($type, $request_id, $content);
    @values = parse_record($octets);
    $record = parse_record($octets);
    $record = parse_record_body($type, $request_id, $content);
    
    # FCGI_Record Debugging / Tracing
    $string = dump_record($octets);
    $string = dump_record_body($type, $request_id, $content);
    
    # FCGI_Record Stream
    $octets = build_stream($type, $request_id, $content);
    $octets = build_stream($type, $request_id, $content, $terminate);
    
    # Begin Request
    $octets = build_begin_request($request_id, $role, $flags, $params);
    $octets = build_begin_request($request_id, $role, $flags, $params, $stdin);
    $octets = build_begin_request($request_id, $role, $flags, $params, $stdin, $data);
    
    # End Request
    $octets = build_end_request($request_id, $app_status, $protocol_status);
    $octets = build_end_request($request_id, $app_status, $protocol_status, $stdout);
    $octets = build_end_request($request_id, $app_status, $protocol_status, $stdout, $stderr);</code></pre><h2>DESCRIPTION</h2>
<p>Provides functions to build and parse FastCGI messages.</p> <h2>FUNCTIONS</h2>
<p>Please note that all functions in this package expects octets, not unicode strings. It's the callers responsibility to ensure this. If any of theese functions is called with unicode strings containing code points above 255, they will most likely produce malformed messages.</p> <h3>build_begin_request</h3>
<p>Builds a Begin Request message.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_begin_request($request_id, $role, $flags, $params);
    $octets = build_begin_request($request_id, $role, $flags, $params, $stdin);
    $octets = build_begin_request($request_id, $role, $flags, $params, $stdin, $data);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer. Identifier of the request.</dd> 
<dt>$role</dt> 
<dd>An unsigned 16-bit integer. This should be set to either &quot;FCGI_RESPONDER&quot;, &quot;FCGI_AUTHORIZER&quot; or &quot;FCGI_FILTER&quot;.</dd> 
<dt>$flags</dt> 
<dd>An unsigned 8-bit integer. This should be set to either 0 or contain the mask &quot;FCGI_KEEP_CONN&quot; if a persistent connection is desired.</dd> 
<dt>$params</dt> 
<dd>A hash reference containing name-value pairs. This is the CGI environ that the application expects.</dd> 
<dt>$stdin (optional)</dt> 
<dd>A string of octets containing the &quot;FCGI_STDIN&quot; content. This should only be provided if $role is set to either &quot;FCGI_RESPONDER&quot; or &quot;FCGI_FILTER&quot;. The &quot;FCGI_STDIN&quot; stream is terminated if provided.</dd> 
<dt>$data (optional)</dt> 
<dd>A string of octets containing the &quot;FCGI_DATA&quot; content. This should only be provided if $role is set to &quot;FCGI_FILTER&quot;. The &quot;FCGI_DATA&quot; stream is terminated if provided.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the message.</dd>
</dl> <h3>build_begin_request_body</h3>
<p>Builds a &quot;FCGI_BeginRequestBody&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_begin_request_body($role, $flags);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$role</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$flags</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the body. String is 8 octets in length.</dd>
</dl> <h3>build_begin_request_record</h3>
<p>Builds a &quot;FCGI_BeginRequestRecord&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_begin_request_record($request_id, $role, $flags);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$role</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$flags</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the record. String is 16 octets in length.</dd>
</dl> <h3>build_end_request</h3>
<p>Builds a End Request message</p>
<p><i>Usage</i></p>

<pre>    $octets = build_end_request($request_id, $app_status, $protocol_status);
    $octets = build_end_request($request_id, $app_status, $protocol_status, $stdout);
    $octets = build_end_request($request_id, $app_status, $protocol_status, $stdout, $stderr);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer. Identifier of the request.</dd> 
<dt>$app_status</dt> 
<dd>An unsigned 32-bit integer. Application status code of the request.</dd> 
<dt>$protocol_status</dt> 
<dd>An unsigned 8-bit integer. This should be set to either &quot;FCGI_REQUEST_COMPLETE&quot;, &quot;FCGI_CANT_MPX_CONN&quot;, &quot;FCGI_OVERLOADED&quot; or &quot;FCGI_UNKNOWN_ROLE&quot;.</dd> 
<dt>$stdout (optional)</dt> 
<dd>A string of octets containing the &quot;FCGI_STDOUT&quot; content. The &quot;FCGI_STDOUT&quot; stream is terminated if provided.</dd> 
<dt>$stderr (optional)</dt> 
<dd>A string of octets containing the &quot;FCGI_STDERR&quot; content. The &quot;FCGI_STDERR&quot; stream is terminated if provided.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the message.</dd>
</dl>
<p><i>Note</i></p>
<p>This function is equivalent to &quot;build_end_request_record()&quot; if called without $stdout and $stderr.</p> <h3>build_end_request_body</h3>
<p>Builds a &quot;FCGI_EndRequestBody&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_end_request_body($app_status, $protocol_status);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$app_status</dt> 
<dd>An unsigned 32-bit integer.</dd> 
<dt>$protocol_status</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the body. String is 8 octets in length.</dd>
</dl> <h3>build_end_request_record</h3>
<p>Builds a &quot;FCGI_EndRequestRecord&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_end_request_record($request_id, $app_status, $protocol_status);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$app_status</dt> 
<dd>An unsigned 32-bit integer.</dd> 
<dt>$protocol_status</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the record. String is 16 octets in length.</dd>
</dl> <h3>build_header</h3>
<p>Builds a &quot;FCGI_Header&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_header($type, $request_id, $content_length, $padding_length);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content_length</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$padding_length</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the header. String is 8 octets in length.</dd>
</dl> <h3>build_params</h3>
<p>Builds &quot;FCGI_NameValuePair&quot;'s.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_params($params);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$params</dt> 
<dd>A hash reference containing name-value pairs.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 

</dl> <h3>build_record</h3>
<p>Builds a &quot;FCGI_Record&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_record($type, $request_id);
    $octets = build_record($type, $request_id, $content);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content (optional)</dt> 
<dd>A string of octets containing the content, cannot exceed 65535 octets in length.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the record.</dd>
</dl>
<p><i>Note</i></p>
<p>Follows the recommendation in specification and pads the record by 8-(content_length mod 8) zero-octets.</p> <h3>build_stream</h3>
<p>Builds a series of stream records.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_stream($type, $request_id, $content);
    $octets = build_stream($type, $request_id, $content, $terminate);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content</dt> 
<dd>A string of octets containing the stream content.</dd> 
<dt>$terminate (optional)</dt> 
<dd>A boolean indicating whether or not the stream should be terminated. Defaults to false.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the stream.</dd>
</dl>
<p><i>Note</i></p>
<p>Stream is not terminated if $content is empty unless $terminate is set.</p>
<p>$content is split in segment sizes of 32760 octets (32768 - FCGI_HEADER_LEN).</p> <h3>build_unknown_type_body</h3>
<p>Builds a &quot;FCGI_UnknownTypeBody&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_unknown_type_body($type);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the body. String is 8 octets in length.</dd>
</dl> <h3>build_unknown_type_record</h3>
<p>Builds a &quot;FCGI_UnknownTypRecord&quot;.</p>
<p><i>Usage</i></p>

<pre>    $octets = build_unknown_type_record($type);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the record. String is 16 octets in length.</dd>
</dl> <h3>check_params</h3>
<p>Determine whether or not params is well-formed.</p>
<p><i>Usage</i></p>

<pre>    $boolean = check_params($octets);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing &quot;FCGI_NameValuePair&quot;'s.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$boolean</dt> 
<dd>A boolean indicating whether or not $octets consist of well-formed &quot;FCGI_NameValuePair&quot;'s.</dd>
</dl> <h3>dump_record</h3>
<p>Dump a &quot;FCGI_Record&quot;.</p>
<p><i>Usage</i></p>

<pre>    $string = dump_record($octets);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing at least one record.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$string</dt> 
<dd>A short (less than 100 characters) string representation of the record in printable US-ASCII.</dd>
</dl> <h3>dump_record_body</h3>
<p>Dump a &quot;FCGI_Record&quot;.</p>
<p><i>Usage</i></p>

<pre>    $string = dump_record_body($type, $request_id);
    $string = dump_record_body($type, $request_id, $content);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content (optional)</dt> 
<dd>A string of octets containing the content.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$string</dt> 
<dd>A short (less than 100 characters) string representation of the record in printable US-ASCII.</dd>
</dl> <h3>parse_begin_request_body</h3>
<p>Parses a &quot;FCGI_BeginRequestBody&quot;.</p>
<p><i>Usage</i></p>

<pre>    ($role, $flags) = parse_begin_request_body($octets);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the body, must be greater than or equal to 8 octets in length.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$role</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$flags</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl> <h3>parse_end_request_body</h3>
<p>Parses a &quot;FCGI_EndRequestBody&quot;.</p>
<p><i>Usage</i></p>

<pre>    ($app_status, $protocol_status) = parse_end_request_body($octets);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the body, must be greater than or equal to 8 octets in length.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$app_status</dt> 
<dd>An unsigned 32-bit integer.</dd> 
<dt>$flags</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl> <h3>parse_header</h3>
<p>Parses a &quot;FCGI_Header&quot;.</p>
<p><i>Usage</i></p>

<pre>    ($type, $request_id, $content_length, $padding_length)
      = parse_header($octets);
    
    $header = parse_header($octets);
    say $header-&gt;{type};
    say $header-&gt;{request_id};
    say $header-&gt;{content_length};
    say $header-&gt;{padding_length};
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing the header, must be greater than or equal to 8 octets in length.</dd>
</dl>
<p><i>Returns</i></p>
<p>In list context:</p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content_length</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$padding_length</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p>In scalar context a hash reference containing above variable names as keys.</p> <h3>parse_params</h3>
<p>Parses &quot;FCGI_NameValuePair&quot;'s.</p>
<p><i>Usage</i></p>

<pre>    $params = parse_params($octets);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing &quot;FCGI_NameValuePair&quot;'s.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$params</dt> 
<dd>A hash reference containing name-value pairs.</dd>
</dl> <h3>parse_record</h3>
<p>Parses a &quot;FCGI_Record&quot;.</p>
<p><i>Usage</i></p>

<pre>    ($type, $request_id, $content)
      = parse_record($octets);
    $record = parse_record($octets);
    say $record-&gt;{type};
    say $record-&gt;{request_id};
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing at least one record.</dd>
</dl>
<p><i>Returns</i></p>
<p>In list context:</p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content</dt> 
<dd>A string of octets containing the record content.</dd>
</dl>
<p>In scalar context a hash reference containing the &quot;FCGI_Record&quot; components. See &quot;parse_record_body&quot;.</p> <h3>parse_record_body</h3>
<p>Parses a &quot;FCGI_Record&quot;.</p>
<p><i>Usage</i></p>

<pre>    $record = parse_record_body($type, $request_id, $content);
    say $record-&gt;{type};
    say $record-&gt;{request_id};
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content</dt> 
<dd>A string of octets containing the record content.</dd>
</dl>
<p><i>Returns</i></p>
<p>A hash reference which represents the &quot;FCGI_Record&quot;. The content depends on the type of record. All record types have the keys: &quot;type&quot; and &quot;request_id&quot;.</p>
<dl> 
<dt>&quot;FCGI_BEGIN_REQUEST&quot;</dt> 

</dl> <dl> 
<dt>&quot;role&quot;</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>&quot;flags&quot;</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl> 
<dl> 
<dt>&quot;FCGI_END_REQUEST&quot;</dt> 

</dl> <dl> 
<dt>&quot;app_status&quot;</dt> 
<dd>An unsigned 32-bit integer.</dd> 
<dt>&quot;protocol_status&quot;</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl> 
<dl> 
<dt>&quot;FCGI_PARAMS&quot;</dt> 
 
<dt>&quot;FCGI_STDIN&quot;</dt> 
 
<dt>&quot;FCGI_DATA&quot;</dt> 
 
<dt>&quot;FCGI_STDOUT&quot;</dt> 
 
<dt>&quot;FCGI_STDERR&quot;</dt> 

</dl> <dl> 
<dt>&quot;content&quot;</dt> 
<dd>A string of octets containing the content of the stream.</dd>
</dl> 
<dl> 
<dt>&quot;FCGI_GET_VALUES&quot;</dt> 
 
<dt>&quot;FCGI_GET_VALUES_RESULT&quot;</dt> 

</dl> <dl> 
<dt>&quot;values&quot;</dt> 
<dd>A hash reference containing name-value pairs.</dd>
</dl> 
<dl> 
<dt>&quot;FCGI_UNKNOWN_TYPE&quot;</dt> 

</dl> <dl> 
<dt>&quot;unknown_type&quot;</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>  <h3>parse_unknown_type_body</h3>
<p>Parses a &quot;FCGI_UnknownTypeBody&quot;.</p>
<p><i>Usage</i></p>

<pre>    $type = parse_unknown_type_body($octets);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>$octets must be greater than or equal to 8 octets in length.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl> <h3>get_record_length</h3>
<p><i>Usage</i></p>

<pre>    $length = get_record_length($octets);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$octets</dt> 
<dd>A string of octets containing at least one &quot;FCGI_Header&quot;.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$length</dt> 
<dd>An unsigned integer containing the length of record in octets. If $octets contains insufficient octets &quot;(&lt; FCGI_HEADER_LEN)&quot; 0 is returned.</dd>
</dl> <h3>get_type_name</h3>
<p><i>Usage</i></p>

<pre>    $name = get_type_name($type);
    $name = get_type_name(FCGI_BEGIN_REQUEST);  # 'FCGI_BEGIN_REQUEST'
    $name = get_type_name(255);                 # '0xFF'
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$name</dt> 
<dd>A string containing the name of the type. If $type is not a known v1.0 type, a hexadecimal value is returned.</dd>
</dl>
<p><i>Note</i></p>
<p>See also &quot;:name&quot; in Net::FastCGI::Constant.</p> <h3>get_role_name</h3>
<p><i>Usage</i></p>

<pre>    $name = get_role_name($type);
    $name = get_role_name(FCGI_RESPONDER);  # 'FCGI_RESPONDER'
    $name = get_role_name(65535);           # '0xFFFF'
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$role</dt> 
<dd>An unsigned 16-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$name</dt> 
<dd>A string containing the name of the role. If $role is not a known v1.0 role, a hexadecimal value is returned.</dd>
</dl>
<p><i>Note</i></p>
<p>See also &quot;:name&quot; in Net::FastCGI::Constant.</p> <h3>get_protocol_status_name</h3>
<p><i>Usage</i></p>

<pre>    $name = get_protocol_status_name($protocol_status);
    $name = get_protocol_status_name(FCGI_REQUEST_COMPLETE);    # 'FCGI_REQUEST_COMPLETE'
    $name = get_protocol_status_name(255);                      # '0xFF'
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$protocol_status</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$name</dt> 
<dd>A string containing the name of the protocol status. If $protocol_status is not a known v1.0 protocol status code, a hexadecimal value is returned.</dd>
</dl>
<p><i>Note</i></p>
<p>See also &quot;:name&quot; in Net::FastCGI::Constant.</p> <h3>is_known_type</h3>
<p><i>Usage</i></p>

<pre>    $boolean = is_known_type($type);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$boolean</dt> 
<dd>A boolean indicating whether or not $type is a known FastCGI v1.0 type.</dd>
</dl> <h3>is_management_type</h3>
<p><i>Usage</i></p>

<pre>    $boolean = is_management_type($type);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$boolean</dt> 
<dd>A boolean indicating whether or not $type is a management type.</dd>
</dl> <h3>is_discrete_type</h3>
<p><i>Usage</i></p>

<pre>    $boolean = is_discrete_type($type);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$boolean</dt> 
<dd>A boolean indicating whether or not $type is a discrete type.</dd>
</dl> <h3>is_stream_type</h3>
<p><i>Usage</i></p>

<pre>    $boolean = is_stream_type($type);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$boolean</dt> 
<dd>A boolean indicating whether or not $type is a stream type.</dd>
</dl> <h2>EXPORTS</h2>
<p>None by default. All functions can be exported using the &quot;:all&quot; tag or individually.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>(F)</b> Usage: %s</dt> 
<dd>Subroutine called with wrong number of arguments.</dd> 
<dt><b>(F)</b> Invalid Argument: %s</dt> 
 
<dt><b>(F)</b> FastCGI: Insufficient number of octets to parse %s</dt> 
 
<dt><b>(F)</b> FastCGI: Malformed record %s</dt> 
 
<dt><b>(F)</b> FastCGI: Protocol version mismatch (0x%.2X)</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>FastCGI Specification Version 1.0</dt> 
<dd>&lt;http://www.fastcgi.com/devkit/doc/fcgi-spec.html&gt;</dd> 
<dt>The Common Gateway Interface (CGI) Version 1.1</dt> 
<dd>&lt;http://tools.ietf.org/html/rfc3875&gt;</dd> 
<dt>Net::FastCGI::Constant</dt> 

</dl> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 by Christian Hansen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
