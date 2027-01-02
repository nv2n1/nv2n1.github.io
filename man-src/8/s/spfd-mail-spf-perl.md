---
title: "spfd.mail-spf-perl(8)"
name: "spfd-mail-spf-perl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-spfd-mail-spf-perl/"
description: "spfd – (Mail::SPF) – Simple forking daemon to provide SPF query services"
---

<p>spfd – (Mail::SPF) - Simple forking daemon to provide SPF query services</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<p>spfd --port|-p port [--set-user|-u uid|username] [--set-group|-g gid|groupname] [OPTIONS]</p><p>spfd --socket|-s filename [--socket-user uid|username] [--socket-group gid|groupname] [--socket-perms octal-perms] [--set-user|-u uid|username] [--set-group|-g gid|groupname] [OPTIONS]</p><p>spfd --version|-V</p><p>spfd --help</p><h2>DESCRIPTION</h2>
<p><b>spfd</b> is a simple forking Sender Policy Framework (SPF) query server. spfd receives and answers SPF requests on a TCP/IP or UNIX domain socket. For more information on SPF see &lt;https://tools.ietf.org/html/rfc7208&gt;.</p>
<p>The <b>--port</b> form listens on a TCP/IP socket on the specified <i>port</i>. The default port is <b>5970</b>.</p>
<p>The <b>--socket</b> form listens on a UNIX domain socket that is created with the specified <i>filename</i>. The socket can be assigned specific user and group ownership with the <b>--socket-user</b> and <b>--socket-group</b> options, and specific filesystem permissions with the <b>--socket-perms</b> option.</p>
<p>Generally, spfd can be instructed with the <b>--set-user</b> and <b>--set-group</b> options to drop root privileges and change to another user and group before it starts listening for requests.</p>
<p>The <b>--version</b> form prints version information of spfd. The <b>--help</b> form prints usage information for spfd.</p> <h2>OPTIONS</h2>
<p>spfd takes any of the following <i>OPTIONS</i>:</p>
<dl> 
<dt><b>--default-explanation</b> <i>string</i></dt> 
 
<dt><b>--def-exp</b> <i>string</i></dt> 
<dd>Use the specified <i>string</i> as the default explanation if the authority domain does not specify an explanation string of its own.</dd> 
<dt><b>--hostname</b> <i>hostname</i></dt> 
<dd>Use <i>hostname</i> as the host name of the local system instead of auto-detecting it.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print out debug information about spfd's operation, incoming requests, and the responses sent.</dd>
</dl> <h2>REQUEST</h2>
<p>A request consists of a series of lines delimited by \x0A (LF) characters (or whatever your system considers a newline). Each line must be of the form <i>option</i><b>=</b><i>value</i>, where the following options are supported:</p>
<dl> 
<dt><b>versions</b></dt> 
<dd>A comma-separated list of SPF version numbers of SPF records that may be used. <b>1</b> means that &quot;v=spf1&quot; records should be used. <b>2</b> means that &quot;spf2.0&quot; records should be used. Defaults to <b>1,2</b>, i.e., uses any SPF records that are available. Records of a higher version are preferred.</dd> 
<dt><b>scope</b></dt> 
<dd>The authorization scope of the identity that should be checked. Defaults to <b>'mfrom'</b>. The following scope values are supported: <b>'helo'</b>, <b>'mfrom'</b>, <b>'pra'</b>. See &quot;new&quot; in Mail::SPF::Request for more information.</dd> 
<dt><b>identity</b></dt> 
<dd><i>Required</i>. The sender identity whose authorization should be checked. This is a domain name for the &quot;helo&quot; scope, and an e-mail address for the &quot;mfrom&quot; and &quot;pra&quot; scopes.</dd> 
<dt><b>ip_address</b></dt> 
<dd><i>Required</i> for checks with the &quot;helo&quot;, &quot;mfrom&quot;, and &quot;pra&quot; scopes. The IP address of the host claiming the identity that is being checked. Can be either an IPv4 or an IPv6 address. An IPv4-mapped IPv6 address (e.g. '::ffff:192.168.0.1') is treated as an IPv4 address.</dd> 
<dt><b>helo_identity</b></dt> 
<dd>The &quot;HELO&quot; SMTP transaction parameter in the case that the main identity is of a scope other than &quot;helo&quot;. This identity is then used merely for the expansion of &quot;%{h}&quot; macros during the policy evaluation of the main identity. If unspecified with a scope other than &quot;helo&quot;, defaults to <b>&quot;unknown&quot;</b>. If the main identity is of the &quot;helo&quot; scope, this option is unused.</dd>
</dl> <h2>RESPONSE</h2>
<p>spfd responds to SPF requests with similar series of lines of the form <i>key</i><b>=</b><i>value</i>. The most important response keys are:</p>
<dl> 
<dt><b>result</b></dt> 
<dd>The result code of the SPF check:</dd>
</dl> <dl> 
<dt><b>pass</b></dt> 
<dd>The specified IP address is an authorized SMTP sender for the identity.</dd> 
<dt><b>fail</b></dt> 
<dd>The specified IP address is not an authorized SMTP sender for the identity.</dd> 
<dt><b>softfail</b></dt> 
<dd>The specified IP address is not an authorized SMTP sender for the identity, however the authority domain is still testing out its SPF policy.</dd> 
<dt><b>neutral</b></dt> 
<dd>The identity's authority domain makes no assertion about the status of the IP address.</dd> 
<dt><b>permerror</b></dt> 
<dd>A permanent error occurred while evaluating the authority domain's policy (e.g., a syntax error in the SPF record). Manual intervention is required from the authority domain.</dd> 
<dt><b>temperror</b></dt> 
<dd>A temporary error occurred while evaluating the authority domain's policy (e.g., a DNS error). Try again later.</dd> 
<dt><b>none</b></dt> 
<dd>There is no applicable SPF policy for the identity domain.</dd>
</dl> 
<dl> 
<dt><b>local_explanation</b></dt> 
<dd>A locally generated explanation of the SPF result.</dd> 
<dt><b>authority_explanation</b></dt> 
<dd>The authority domain's explanation for the SPF result. Be aware that the authority domain may be a malicious party and thus the authority explanation should not be trusted blindly. See RFC 4408, 10.5, for a detailed discussion of this issue.</dd> 
<dt><b>received_spf_header</b></dt> 
<dd>An appropriate &quot;Received-SPF&quot; header field for the SPF result.</dd> 
<dt><b>spf_record</b></dt> 
<dd>The authority domain's SPF record that was used for the policy evaluation.</dd>
</dl> <h2>EXAMPLE</h2>
<p>A running spfd could be tested using the &quot;netcat&quot; utility like this (line breaks added for clarity):</p>

<pre>    $ echo -e &quot;identity=user@example.com\nip_address=1.2.3.4\n&quot; \
        | nc localhost 5970
    result=fail
    local_explanation=example.com: Sender is not authorized by default to use
        'user@example.com' in 'mfrom' identity (mechanism '-all' matched)
    authority_explanation=Rejected by SPF record.
    received_spf_header=Received-SPF: fail (example.com: Sender is not
        authorized by default to use 'user@example.com' in 'mfrom' identity
        (mechanism '-all' matched)) receiver=localhost; identity=mfrom;
        envelope-from=&quot;user@example.com&quot;; client-ip=1.2.3.4
    spf_record=v=spf1 mx -all
</pre> <h2>COMPATIBILITY</h2>
<p><b>spfd</b> has undergone the following interface changes compared to earlier versions:</p>
<dl> 
<dt><b>2.000</b></dt> 

</dl> <ul> <li>A new preferred <i>request</i> style has been introduced. Instead of the old &quot;sender&quot; request option, which is specific to the &quot;MAIL FROM&quot; SMTP identity, a generic &quot;identity&quot; option should now be specified. In addition, a &quot;scope&quot; option may be given to specify the identity's scope, otherwise a scope of &quot;mfrom&quot; is assumed. The old &quot;ip&quot; and &quot;helo&quot; options have been replaced by the &quot;ip_address&quot; and &quot;helo_identity&quot; options, respectively. <p>This is how legacy requests with the &quot;mfrom&quot; scope would translate to the new preferred request style:</p>  <pre>  Legacy request style       | New request style
 ----------------------------+---------------------------------------
                             | scope=mfrom
  sender=&lt;mfrom-identity&gt;    | identity=&lt;mfrom-identity&gt;
  ip=&lt;ip-address&gt;            | ip_address=&lt;ip-address&gt;
  helo=&lt;helo-identity&gt;       | helo_identity=&lt;helo-identity&gt;
    </pre> <p>A new <i>response</i> style featuring new response values has also been introduced:</p>  <pre>  Legacy response style      | New response style
 ----------------------------+---------------------------------------
  result=&lt;result-code&gt;       | result=&lt;result-code&gt;
  header_comment=&lt;local-exp&gt; | local_explanation=&lt;local-exp&gt;
  smtp_comment=&lt;local-exp    | authority_explanation=&lt;authority-exp&gt;
    or authority-exp&gt;        | 
  spf_record=&lt;spf-record&gt;    | spf_record=&lt;spf-record&gt;
                             | received_spf_header=&lt;header&gt;
    </pre> <p>The legacy request style is deprecated but still supported for backwards compatibility. The legacy response values are still returned for backwards compatibility in addition to the new response values, but may be removed in the future. Adjust your code to use the new request and response styles.</p> </li> <li>The former &quot;unknown&quot; and &quot;error&quot; result codes have been renamed to &quot;permerror&quot; and &quot;temperror&quot;, respectively, in order to comply with RFC 4408 terminology.</li> <li>In the case of an empty &quot;MAIL FROM&quot; SMTP transaction parameter (&quot;MAIL FROM:&lt;&gt;&quot;), the identity checked will be postmaster@helo name as specified in RFC 7208.</li>
</ul>  <h2>SEE ALSO</h2>
<p>Mail::SPF, <b>spfquery</b>(1)</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p> <h2>AUTHORS</h2>
<p>This version of <b>spfd</b> is a complete rewrite by Julian Mehnle &lt;julian@mehnle.net&gt;, based on an earlier version written by Meng Weng Wong &lt;mengwong+spf@pobox.com&gt;.</p>
