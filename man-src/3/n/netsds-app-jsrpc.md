---
title: "NetSDS::App::JSRPC(3)"
name: "netsds-app-jsrpc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-app-jsrpc/"
description: "NetSDS::App::JSRPC – JSON-RPC server framework"
---

<p>NetSDS::App::JSRPC – JSON-RPC server framework</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/env perl
        # JSON-RPC server
        
        use 5.8.0;
        use warnings;
        use strict;
        JServer-&gt;run();
        1;
        # Server application logic
        package JServer;
        use base 'NetSDS::App::JSRPC';
        # This method is available via JSON-RPC
        sub sum {
                my ($self, $param) = @_;
                return $$param[0] + $$param[1];
        }
        1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::App::JSRPC&quot; module implements framework for common JSON-RPC based server application. JSON-RPC is a HTTP based protocol providing remote procudure call (RPC) functionality using JSON for requests and responses incapsulation.</p>
<p>This implementation is based on NetSDS::App::FCGI module and expected to be executed as FastCGI or CGI application.</p>
<p>Diagram of class inheritance:</p>

<pre>          [NetSDS::App::JSRPC] - JSON-RPC server
                   |
          [NetSDS::App::FCGI] - CGI/FCGI application
                   |
             [NetSDS::App] - common application
                   |
        [NetSDS::Class::Abstract] - abstract class
</pre>
<p>Both request and response are JSON-encoded strings represented in HTTP protocol as data of 'application/json' MIME type.</p> <h2>APPLICATION DEVELOPMENT</h2>
<p>To develop new JSON-RPC server application you need to create application class inherited from &quot;NetSDS::App::JSRPC&quot;:</p>
<p>It's just empty application:</p>

<pre>        #!/usr/bin/env perl
        
        JSApp-&gt;run(
                conf_file =&gt; '/etc/NetSDS/jsonapp.conf'
        );
        package JSApp;
        use base 'NetSDS::App::JSRPC';
        1;
</pre>
<p>Alsoe you may want to add some specific code for application startup:</p>

<pre>        sub start {
                my ($self) = @_;
                connect_to_dbms();
                query_for_external_startup_config();
                do_other_initialization();
        }
</pre>
<p>And of course you need to add methods providing necessary functions:</p>

<pre>        sub send_sms {
                my ($self, $params) = @_;
                return $self-&gt;{kannel}-&gt;send(
                        from =&gt; $params{'from'},
                        to =&gt; $params{'to'},
                        text =&gt; $params{'text'},
                );
        }
        sub kill_smsc {
                my ($self, $params) = @_;
                # 1M of MT SM should be enough to kill SMSC!
                # Otherwise we call it unbreakable :-)
                for (my $i=1; $&lt;100000000; $i++) {
                        $self-&gt;{kannel}-&gt;send(
                                %mt_sm_parameters,
                        );
                }
                if (smsc_still_alive()) {
                        return $self-&gt;error(&quot;Can't kill SMSC! Need more power!&quot;);
                }
        }
</pre> <h2>ADVANCED FUNCTIONALITY</h2>
<p>&quot;NetSDS::App::JSRPC&quot; module provides two methods that may be used to implement more complex logic than average RPC to one class.</p>
<dl> 
<dt><b>can_method()</b> - method availability checking</dt> 
<dd>By default it is just wrapper around &quot;UNIVERSAL::can&quot; function. However it may be rewritten to check for methods in other classes or even construct necessary methods on the fly.</dd> 
<dt><b>process_call()</b> - method dispatching</dt> 
<dd>By default it just call local class method with the same name as in JSON-RPC call. Of course it can be overwritten and process query in some other way.</dd>
</dl>
<p>This code describes logic of call processing:</p>

<pre>        # It's not real code
        if (can_method($json_method)) {
                process_call($json_method, $json_params);
        }
</pre>
<p>For more details read documentation below.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%params)</b> - class constructor</dt> 
<dd>It's internally used constructor that shouldn't be used from application directly.</dd> 
<dt><b>process()</b> - main JSON-RPC iteration</dt> 
<dd>This is internal method that implements JSON-RPC call processing.</dd> 
<dt><b>can_method($method_name)</b> - check method availability</dt> 
<dd>This method allows to check if some method is available for execution. By default it use &quot;UNIVERSAL::can&quot; but may be rewritten to implement more complex calls dispatcher. <p>Paramters: method name (string)</p> <p>Return true if method execution allowed, false otherwise.</p> <p>Example:</p>  <pre>        # Rewrite can_method() to search in other class
        sub can_method {
                my ($self, $method) = @_;
                return Other::Class-&gt;can($method);
        }
    </pre> </dd> 
<dt><b>process_call($method, </b><b>$params</b><b>)</b> - execute method call</dt> 
<dd>Paramters: method name, parameters. <p>Returns parameters from executed method as is.</p> <p>Example:</p>  <pre>        # Rewrite process_call() to use other class
        sub process_call {
                my ( $self, $method, $params ) = @_;
                return Other::Class-&gt;$method($params);
        }
    </pre> </dd> 
<dt><b>_request_parse($post_data)</b> - parse HTTP POST</dt> 
<dd>Paramters: HTTP POST data as string <p>Returns: request method, parameters, id</p> </dd> 
<dt><b>_make_result(%params)</b> - prepare positive response</dt> 
<dd>This is internal method for encoding JSON-RPC response string. <p>Paramters:</p> </dd>
</dl> <dl> 
<dt><b>id</b> - the same as request Id (see specification)</dt> 
 
<dt><b>result</b> - method result</dt> 

</dl> <p>Returns JSON encoded response message.</p> <dl> 
<dt><b>_make_error(%params)</b> - prepare error response</dt> 
<dd>Internal method implementing JSON-RPC error response. <p>Paramters:</p> </dd>
</dl> <dl> 
<dt><b>id</b> - the same as request Id (see specification)</dt> 
 
<dt><b>code</b> - error code (default is -32603, internal error)</dt> 
 
<dt><b>message</b> - error message</dt> 

</dl> <p>Returns JSON encoded error message</p> <h2>EXAMPLES</h2>
<p>See &quot;samples/app_jsrpc.fcgi&quot; appliction.</p> <h2>SEE ALSO</h2>
<p>JSON</p>
<p>JSON::RPC2</p>
<p>&lt;http://json-rpc.org/wiki/specification&gt; - JSON-RPC 1.0</p>
<p>&lt;http://groups.google.com/group/json-rpc/web/json-rpc-1-2-proposal&gt; - JSON-RPC 2.0</p> <h2>TODO</h2>
<p>1. Move error codes to constants to provide more clear code.</p>
<p>2. Implement objects/classes support.</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
