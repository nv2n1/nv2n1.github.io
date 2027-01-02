---
title: "oidc-token(1)"
name: "oidc-token"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oidc-token/"
description: "oidc-token – gets OIDC access token from oidc-agent"
---

<p>oidc-token – gets OIDC access token from oidc-agent</p> <h2>SYNOPSIS</h2>
<pre><code>oidc-token [OPTION...] ACCOUNT_SHORTNAME | ISSUER_URL</code></pre><h2>DESCRIPTION</h2>
<p>oidc-token <b>--</b> A client for oidc-agent for getting OIDC access tokens.</p>
<dl> 
 
<dd>General:</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Return all available information (token, issuer, expiration time). Each value is printed in one line.</dd> 
<dt><b>-c</b>, <b>--env</b></dt> 
<dd>This will get all available information (same as <b>-a</b>), but will print shell commands that export environment variables (default names). The result for this option is the same as for using 'oidc-token <b>-oie</b>'. With the <b>-o</b> <b>-i</b> and <b>-e</b> options the name of each environment variable can be changed.</dd> 
<dt><b>-e</b>, <b>--expires-at</b>[=<i>OIDC_EXP</i>]</dt> 
<dd>Return the expiration time for the requested access token. If neither <b>-i</b> nor <b>-o</b> is set and OIDC_EXP is not passed, the expiration time is printed to stdout. Otherwise shell commands are printed that will export the value into an environment variable. The name of this variable can be set with OIDC_EXP.</dd> 
<dt><b>-f</b>, <b>--force-new</b></dt> 
<dd>Forces that a new access token is issued and returned.</dd> 
<dt><b>-i</b>, <b>--issuer</b>[=<i>OIDC_ISS</i>]</dt> 
<dd>Return the issuer associated with the requested access token. If neither <b>-e</b> nor <b>-o</b> is set and OIDC_ISS is not passed, the issuer is printed to stdout. Otherwise shell commands are printed that will export the value into an environment variable. The name of this variable can be set with OIDC_ISS.</dd> 
<dt><b>-o</b>, <b>--token</b>[=<i>OIDC_AT</i>]</dt> 
<dd>Return the requested access token. If neither <b>-i</b> nor <b>-e</b> is set and OIDC_AT is not passed, the token is printed to stdout (Same behaviour as without this option). Otherwise shell commands are printed that will export the value into an environment variable. The name of this variable can be set with OIDC_AT.</dd> 
<dt><b>-t</b>, <b>--time</b>=<i>SECONDS</i></dt> 
<dd>Minimum number of seconds the access token should be valid</dd>
<dd>Advanced:</dd></dl>
<dl> 
<dt><b>--aud</b>=<i>AUDIENCE</i></dt> 
<dd>Audience for the requested access token. Multiple audiences can be provided as a space separated list</dd> 
<dt><b>--id-token</b></dt> 
<dd>Returns an id-token instead of an access token. This option is meant as a development tool. ID-tokens should not be passed as authorization to resources.</dd> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>This option is intended for other applications / scripts that call oidc-token to obtain an access token. NAME is the name of this application and might be displayed to the user.</dd> 
<dt><b>--seccomp</b></dt> 
<dd>Enables seccomp system call filtering; allowing only predefined system calls.</dd> 
<dt><b>-s</b>, <b>--scope</b>=<i>SCOPE</i></dt> 
<dd>Scope to be requested for the requested access token. Multiple scopes can be provided as a space separated list or by using the option multiple times.</dd>
<dd>Help:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>FILES</h2>
<p>oidc-token does not read or write any files.</p> <h2>EXAMPLES</h2>
<pre>oidc-token example</pre>
<p>Gets an access token for the 'example' account configuration.</p>

<pre>oidc-token example -t 60</pre>
<p>Gets an access token for the 'example' account configuration which will be valid for at least 60 seconds.</p>

<pre>oidc-token example -i</pre>
<p>Gets the issuer url associated to the requested access token.</p>

<pre>oidc-token example -a</pre>
<p>Gets an access token, the associated issuer url, and the expiration date of the token. One information per line.</p>

<pre>eval `oidc-token example -c`</pre>
<p>Sets environment variables with the access token, the associated issuer url, and the expiration date of the token.</p>

<pre>oidc-token example --scope=openid --scope=profile</pre>
<p>Gets an access token for the 'example' account configuration which will be only valid for the 'openid' and 'profile' scope.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/indigo-dc/oidc-agent/issues&gt; <br/> Subscribe to our mailing list to receive important updates about oidc-agent: &lt;https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user&gt;.</p> <h2>SEE ALSO</h2>
<p>oidc-agent(1), oidc-add(1), oidc-gen(1)</p>
<p>Low-traffic mailing list with updates such as critical security incidents and new releases: https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user</p>
<p>Full documentation can be found at https://indigo-dc.gitbooks.io/oidc-agent/user/oidc-token</p>
