---
title: "Net::FastCGI::Constant(3)"
name: "net-fastcgi-constant"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-fastcgi-constant/"
description: "Net::FastCGI::Constant – FastCGI protocol constants."
---

<p>Net::FastCGI::Constant – FastCGI protocol constants.</p> <h2>DESCRIPTION</h2>
<p>FastCGI protocol constants.</p> <h2>CONSTANTS</h2>
<p>Constants can either be imported individually or in sets grouped by tag names. The tag names are:</p> <h3>&quot;:common&quot;</h3>
<dl> 
<dt>&quot;FCGI_MAX_CONTENT_LEN&quot;</dt> 
<dd>Maximum number of octets that the content component of the record can hold. (65535)</dd> 
<dt>&quot;FCGI_HEADER_LEN&quot;</dt> 
<dd>Number of octets in &quot;FCGI_Header&quot;. (8)</dd> 
<dt>&quot;FCGI_VERSION_1&quot;</dt> 
<dd>Value for &quot;version&quot; component of &quot;FCGI_Header&quot;. (1)</dd> 
<dt>&quot;FCGI_NULL_REQUEST_ID&quot;</dt> 
<dd>Value for &quot;request_id&quot; component of &quot;FCGI_Header&quot;. (0)</dd>
</dl> <h3>&quot;:type&quot;</h3>
<p>Values for &quot;type&quot; component of &quot;FCGI_Header&quot;.</p>
<dl> 
<dt>&quot;FCGI_BEGIN_REQUEST&quot;</dt> 
 
<dt>&quot;FCGI_ABORT_REQUEST&quot;</dt> 
 
<dt>&quot;FCGI_END_REQUEST&quot;</dt> 
 
<dt>&quot;FCGI_PARAMS&quot;</dt> 
 
<dt>&quot;FCGI_STDIN&quot;</dt> 
 
<dt>&quot;FCGI_STDOUT&quot;</dt> 
 
<dt>&quot;FCGI_STDERR&quot;</dt> 
 
<dt>&quot;FCGI_DATA&quot;</dt> 
 
<dt>&quot;FCGI_GET_VALUES&quot;</dt> 
 
<dt>&quot;FCGI_GET_VALUES_RESULT&quot;</dt> 
 
<dt>&quot;FCGI_UNKNOWN_TYPE&quot;</dt> 
 
<dt>&quot;FCGI_MAXTYPE&quot;</dt> 

</dl> <h3>&quot;:flag&quot;</h3>
<p>Mask for &quot;flags&quot; component of &quot;FCGI_BeginRequestBody&quot;.</p>
<dl> 
<dt>&quot;FCGI_KEEP_CONN&quot;</dt> 

</dl> <h3>&quot;:role&quot;</h3>
<p>Values for &quot;role&quot; component of &quot;FCGI_BeginRequestBody&quot;.</p>
<dl> 
<dt>&quot;FCGI_RESPONDER&quot;</dt> 
 
<dt>&quot;FCGI_AUTHORIZER&quot;</dt> 
 
<dt>&quot;FCGI_FILTER&quot;</dt> 

</dl> <h3>&quot;:protocol_status&quot;</h3>
<p>Values for &quot;protocol_status&quot; component of &quot;FCGI_EndRequestBody&quot;.</p>
<dl> 
<dt>&quot;FCGI_REQUEST_COMPLETE&quot;</dt> 
 
<dt>&quot;FCGI_CANT_MPX_CONN&quot;</dt> 
 
<dt>&quot;FCGI_OVERLOADED&quot;</dt> 
 
<dt>&quot;FCGI_UNKNOWN_ROLE&quot;</dt> 

</dl> <h3>&quot;:value&quot;</h3>
<p>Variable names for &quot;FCGI_GET_VALUES&quot; / &quot;FCGI_GET_VALUES_RESULT&quot; records.</p>
<dl> 
<dt>&quot;FCGI_MAX_CONNS&quot;</dt> 
 
<dt>&quot;FCGI_MAX_REQS&quot;</dt> 
 
<dt>&quot;FCGI_MPXS_CONNS&quot;</dt> 

</dl> <h3>&quot;:pack&quot;</h3>
<p>&quot;pack()&quot; / &quot;unpack()&quot; templates</p>
<dl> 
<dt>&quot;FCGI_Header&quot;</dt> 
<dd> <pre>    Octet/      0        |        1        |
        /                |                 |
       | 0 1 2 3 4 5 6 7 | 0 1 2 3 4 5 6 7 |
       +-----------------+-----------------+
     0 |     Version     |      Type       |
       +-----------------+-----------------+
     2 |             Request ID            |
       +-----------------+-----------------+
     4 |          Content Length           |
       +-----------------+-----------------+
     6 | Padding Length  |    Reserved     |
       +-----------------+-----------------+
       Total 8 octets
    Template: CCnnCx
    my ($version, $type, $request_id, $content_length, $padding_length)
      = unpack(FCGI_Header, $octets);
    </pre> </dd> 
<dt>&quot;FCGI_BeginRequestBody&quot;</dt> 
<dd> <pre>    Octet/      0        |        1        |
        /                |                 |
       | 0 1 2 3 4 5 6 7 | 0 1 2 3 4 5 6 7 |
       +-----------------+-----------------+
     0 |                Role               |
       +-----------------+-----------------+
     2 |      Flags      |                 |
       +-----------------+                 +
     4 |                                   |
       +              Reserved             +
     6 |                                   |
       +-----------------+-----------------+
       Total 8 octets
    Template: nCx5
    my ($role, $flags) = unpack(FCGI_BeginRequestBody, $octets);
    </pre> </dd> 
<dt>&quot;FCGI_EndRequestBody&quot;</dt> 
<dd> <pre>    Octet/      0        |        1        |
        /                |                 |
       | 0 1 2 3 4 5 6 7 | 0 1 2 3 4 5 6 7 |
       +-----------------+-----------------+
     0 |                                   |
       +        Application Status         +
     2 |                                   |
       +-----------------+-----------------+
     4 | Protocol Status |                 |
       +-----------------+    Reserved     +
     6 |                                   |
       +-----------------+-----------------+
       Total 8 octets
    Template: NCx3
    my ($app_status, $protocol_status) 
      = unpack(FCGI_EndRequestBody, $octets);
    </pre> </dd> 
<dt>&quot;FCGI_UnknownTypeBody&quot;</dt> 
<dd> <pre>    Octet/      0        |        1        |
        /                |                 |
       | 0 1 2 3 4 5 6 7 | 0 1 2 3 4 5 6 7 |
       +-----------------+-----------------+
     0 |  Unknown Type   |                 |
       +-----------------+                 +
     2 |                                   |
       +                                   +
     4 |              Reserved             |
       +                                   +
     6 |                                   |
       +-----------------+-----------------+
       Total 8 octets
    Template: Cx7
    my $unknown_type = unpack(FCGI_UnknownTypeBody, $octets);
    </pre> </dd>
</dl> <h3>&quot;:name&quot;</h3>
<p>Arrays containing names of value components. These are read-only.</p>
<dl> 
<dt>@FCGI_TYPE_NAME</dt> 
<dd> <pre>    print $FCGI_TYPE_NAME[FCGI_BEGIN_REQUEST]; # FCGI_BEGIN_REQUEST
    </pre> </dd> 
<dt>@FCGI_ROLE_NAME</dt> 
<dd> <pre>    print $FCGI_ROLE_NAME[FCGI_RESPONDER]; # FCGI_RESPONDER
    </pre> </dd> 
<dt>@FCGI_PROTOCOL_STATUS_NAME</dt> 
<dd> <pre>    print $FCGI_PROTOCOL_STATUS_NAME[FCGI_OVERLOADED]; # FCGI_OVERLOADED
    </pre> </dd>
</dl>
<p><i>Note</i></p>
<p>It's not safe to assume that &quot;exists&quot; works for validation purposes, index 0 might be &quot;undef&quot;.</p>
<p>Use boolean context instead:</p>

<pre>    ($FCGI_TYPE_NAME[$type])
      || die;
</pre> <h2>EXPORTS</h2>
<p>None by default. All functions can be exported using the &quot;:all&quot; tag or individually.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://www.fastcgi.com/devkit/doc/fcgi-spec.html&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 by Christian Hansen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
