---
title: "App::KGB::Client::ServerRef(3)"
name: "app-kgb-client-serverref"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-client-serverref/"
description: "App::KGB::Client::ServerRef – server instance in KGB client"
---

<p>App::KGB::Client::ServerRef – server instance in KGB client</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::KGB::Client::ServerRef;
    my $s = App::KGB::Client::ServerRef-&gt;new(
        {   uri      =&gt; "http://some.server:port/",
            password =&gt; 's3cr1t',
            timeout  =&gt; 5
        }
    );
    $s-&gt;send_changes( $client, $protocol_ver, $commit, $branch, $module, { extra =&gt; stuff } );
    $s-&gt;relay_message( $client, $message, [ { opts } ] );</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Client::ServerRef</b> is used in App::KGB::Client to refer to remote KGB server instances. It encapsulates sending requests to the remote server, maintaining protocol encapsulation and authentication.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>The usual constructor. Accepts a hashref of initialiers.</dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt><b>uri</b> (<b>mandatory</b>)</dt> 
<dd>The URI of the remote KGB server. Something like &quot;http://some.host:port/&quot;.</dd> 
<dt><b>proxy</b></dt> 
<dd>This is the SOAP proxy used to communicate with the server. If omitted, defaults to the value of <b>uri</b> field, with &quot;?session=KGB&quot; appended.</dd> 
<dt><b>password</b> (<b>mandatory</b>)</dt> 
<dd>Password, to be used for authentication to the remote KGB server.</dd> 
<dt><b>timeout</b></dt> 
<dd>Specifies the timeout for the SOAP transaction in seconds. Defaults to 15 seconds.</dd> 
<dt><b>verbose</b></dt> 
<dd>Be verbose about communicating with KGB server.</dd> 
<dt><b>dry_run</b></dt> 
<dd>Perform all processing, but do not communicate with the server.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>send_changes</b> (<i>message parameters</i>)</dt> 
<dd>Transmits the change set and all data about it along with the necessary authentication hash. If an error occurs, an exception is thrown. <p>Message parameters are passed as arguments in the following order:</p> </dd>
</dl> <dl> 
<dt>Client instance (App::KGB::Client)</dt> 
 
<dt>Protocol version (or 'auto')</dt> 
 
<dt>Commit (an instance of App::KGB::Commit)</dt> 
 
<dt>Branch</dt> 
 
<dt>Module</dt> 
 
<dt>Extra</dt> 
<dd>This is a hash reference with additional parameters.</dd>
</dl> 
<dl> 
<dt><b>relay_message</b>(<i>client</i>, <i>message</i> [, <i>options hash</i> ])</dt> 
<dd>Sends a message to the server for relaying.</dd> 
<dt>send_changes_v2($info)</dt>
<dt>send_changes_v3($info)</dt>
<dt>send_changes_v4($info)</dt> 
<dd>Methods implementing different protocol versions</dd> 
<dt>send_changes_soap($message)</dt> 
<dd>Helper method sending commit information via SOAP. Dies on any error or SOAP FAULT.</dd> 
<dt>send_changes_json($message)</dt> 
<dd>Helper method sending commit information via JSON-RPC. Dies on errors.</dd>
</dl>
