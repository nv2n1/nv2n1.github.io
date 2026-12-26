---

title: "git-http-backend(1)"
name: "git-http-backend"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-http-backend/"
description: "git-http-backend – Server side implementation of Git over HTTP"
---

<p>git-http-backend – Server side implementation of Git over HTTP</p> <h2>SYNOPSIS</h2>
<pre><code>git http-backend</code></pre><h2>DESCRIPTION</h2>
<p>A simple CGI program to serve the contents of a Git repository to Git clients accessing the repository over http:// and https:// protocols. The program supports clients fetching using both the smart HTTP protocol and the backwards-compatible dumb HTTP protocol, as well as clients pushing using the smart HTTP protocol. It also supports Git’s more-efficient &quot;v2&quot; protocol if properly configured; see the discussion of <b>GIT_PROTOCOL</b> in the ENVIRONMENT section below.</p>
<p>It verifies that the directory has the magic file &quot;git-daemon-export-ok&quot;, and it will refuse to export any Git directory that hasn’t explicitly been marked for export this way (unless the <b>GIT_HTTP_EXPORT_ALL</b> environment variable is set).</p>
<p>By default, only the <b>upload-pack</b> service is enabled, which serves <i>git fetch-pack</i> and <i>git ls-remote</i> clients, which are invoked from <i>git fetch</i>, <i>git pull</i>, and <i>git clone</i>. If the client is authenticated, the <b>receive-pack</b> service is enabled, which serves <i>git send-pack</i> clients, which is invoked from <i>git push</i>.</p> <h2>SERVICES</h2>
<p>These services can be enabled/disabled using the per-repository configuration file:</p>
<p>http.getanyfile</p>
<p>This serves Git clients older than version 1.6.6 that are unable to use the upload pack service. When enabled, clients are able to read any file within the repository, including objects that are no longer reachable from a branch but are still present. It is enabled by default, but a repository can disable it by setting this configuration value to <b>false</b>.</p>
<p>http.uploadpack</p>
<p>This serves <i>git fetch-pack</i> and <i>git ls-remote</i> clients. It is enabled by default, but a repository can disable it by setting this configuration value to <b>false</b>.</p>
<p>http.receivepack</p>
<p>This serves <i>git send-pack</i> clients, allowing push. It is disabled by default for anonymous users, and enabled by default for users authenticated by the web server. It can be disabled by setting this item to <b>false</b>, or enabled for all users, including anonymous users, by setting it to <b>true</b>.</p>
<p>http.uploadarchive</p>
<p>This serves <i>git archive</i> clients for remote archive over HTTP/HTTPS protocols. It is disabled by default. It only works in protocol v2.</p> <h2>URL TRANSLATION</h2>
<p>To determine the location of the repository on disk, <i>git http-backend</i> concatenates the environment variables PATH_INFO, which is set automatically by the web server, and GIT_PROJECT_ROOT, which must be set manually in the web server configuration. If GIT_PROJECT_ROOT is not set, <i>git http-backend</i> reads PATH_TRANSLATED, which is also set automatically by the web server.</p> <h2>EXAMPLES</h2>
<p>All of the following examples map <b>http://$hostname/git/foo/bar.git</b> to <b>/var/www/git/foo/bar.git</b>.</p>
<p>Apache 2.x</p>
<p>Ensure mod_cgi, mod_alias, and mod_env are enabled, set GIT_PROJECT_ROOT (or DocumentRoot) appropriately, and create a ScriptAlias to the CGI:</p> <pre>SetEnv GIT_PROJECT_ROOT /var/www/git
SetEnv GIT_HTTP_EXPORT_ALL
ScriptAlias /git/ /usr/libexec/git-core/git-http-backend/
# This is not strictly necessary using Apache and a modern version of
# git-http-backend, as the webserver will pass along the header in the
# environment as HTTP_GIT_PROTOCOL, and http-backend will copy that into
# GIT_PROTOCOL. But you may need this line (or something similar if you
# are using a different webserver), or if you want to support older Git
# versions that did not do that copying.
#
# Having the webserver set up GIT_PROTOCOL is perfectly fine even with
# modern versions (and will take precedence over HTTP_GIT_PROTOCOL,
# which means it can be used to override the client's request).
SetEnvIf Git-Protocol &quot;.*&quot; GIT_PROTOCOL=$0</pre> <p>To enable anonymous read access but authenticated write access, require authorization for both the initial ref advertisement (which we detect as a push via the service parameter in the query string), and the receive-pack invocation itself:</p>
 <pre>RewriteCond %{QUERY_STRING} service=git-receive-pack [OR]
RewriteCond %{REQUEST_URI} /git-receive-pack$
RewriteRule ^/git/ - [E=AUTHREQUIRED:yes]
&lt;LocationMatch &quot;^/git/&quot;&gt;
        Order Deny,Allow
        Deny from env=AUTHREQUIRED
        AuthType Basic
        AuthName &quot;Git Access&quot;
        Require group committers
        Satisfy Any
        ...
&lt;/LocationMatch&gt;</pre> <p>If you do not have <b>mod_rewrite</b> available to match against the query string, it is sufficient to just protect <b>git-receive-pack</b> itself, like:</p>
 <pre>&lt;LocationMatch &quot;^/git/.*/git-receive-pack$&quot;&gt;
        AuthType Basic
        AuthName &quot;Git Access&quot;
        Require group committers
        ...
&lt;/LocationMatch&gt;</pre> <p>In this mode, the server will not request authentication until the client actually starts the object negotiation phase of the push, rather than during the initial contact. For this reason, you must also enable the <b>http.receivepack</b> config option in any repositories that should accept a push. The default behavior, if <b>http.receivepack</b> is not set, is to reject any pushes by unauthenticated users; the initial request will therefore report <b>403</b> <b>Forbidden</b> to the client, without even giving an opportunity for authentication.</p>
<p>To require authentication for both reads and writes, use a Location directive around the repository, or one of its parent directories:</p>
 <pre>&lt;Location /git/private&gt;
        AuthType Basic
        AuthName &quot;Private Git Access&quot;
        Require group committers
        ...
&lt;/Location&gt;</pre> <p>To serve gitweb at the same url, use a ScriptAliasMatch to only those URLs that <i>git http-backend</i> can handle, and forward the rest to gitweb:</p>
 <pre>ScriptAliasMatch \
        &quot;(?x)^/git/(.*/(HEAD | \
                        info/refs | \
                        objects/(info/[^/]+ | \
                                 [0-9a-f]{2}/[0-9a-f]{38} | \
                                 pack/pack-[0-9a-f]{40}\.(pack|idx)) | \
                        git-(upload|receive)-pack))$&quot; \
        /usr/libexec/git-core/git-http-backend/$1
ScriptAlias /git/ /var/www/cgi-bin/gitweb.cgi/</pre> <p>To serve multiple repositories from different <b><a href="/docs/linux/man/7-gitnamespaces/">gitnamespaces</a></b>(7) in a single repository:</p>
 <pre>SetEnvIf Request_URI &quot;^/git/([^/]*)&quot; GIT_NAMESPACE=$1
ScriptAliasMatch ^/git/[^/]*(.*) /usr/libexec/git-core/git-http-backend/storage.git$1</pre>  <p>Accelerated static Apache 2.x</p>
<p>Similar to the above, but Apache can be used to return static files that are stored on disk. On many systems this may be more efficient as Apache can ask the kernel to copy the file contents from the file system directly to the network:</p> <pre>SetEnv GIT_PROJECT_ROOT /var/www/git
AliasMatch ^/git/(.*/objects/[0-9a-f]{2}/[0-9a-f]{38})$          /var/www/git/$1
AliasMatch ^/git/(.*/objects/pack/pack-[0-9a-f]{40}.(pack|idx))$ /var/www/git/$1
ScriptAlias /git/ /usr/libexec/git-core/git-http-backend/</pre> <p>This can be combined with the gitweb configuration:</p>
 <pre>SetEnv GIT_PROJECT_ROOT /var/www/git
AliasMatch ^/git/(.*/objects/[0-9a-f]{2}/[0-9a-f]{38})$          /var/www/git/$1
AliasMatch ^/git/(.*/objects/pack/pack-[0-9a-f]{40}.(pack|idx))$ /var/www/git/$1
ScriptAliasMatch \
        &quot;(?x)^/git/(.*/(HEAD | \
                        info/refs | \
                        objects/info/[^/]+ | \
                        git-(upload|receive)-pack))$&quot; \
        /usr/libexec/git-core/git-http-backend/$1
ScriptAlias /git/ /var/www/cgi-bin/gitweb.cgi/</pre>  <p>Lighttpd</p>
<p>Ensure that <b>mod_cgi</b>, <b>mod_alias</b>, <b>mod_auth</b>, <b>mod_setenv</b> are loaded, then set <b>GIT_PROJECT_ROOT</b> appropriately and redirect all requests to the CGI:</p> <pre>alias.url += ( &quot;/git&quot; =&gt; &quot;/usr/lib/git-core/git-http-backend&quot; )
$HTTP[&quot;url&quot;] =~ &quot;^/git&quot; {
        cgi.assign = (&quot;&quot; =&gt; &quot;&quot;)
        setenv.add-environment = (
                &quot;GIT_PROJECT_ROOT&quot; =&gt; &quot;/var/www/git&quot;,
                &quot;GIT_HTTP_EXPORT_ALL&quot; =&gt; &quot;&quot;
        )
}</pre> <p>To enable anonymous read access but authenticated write access:</p>
 <pre>$HTTP[&quot;querystring&quot;] =~ &quot;service=git-receive-pack&quot; {
        include &quot;git-auth.conf&quot;
}
$HTTP[&quot;url&quot;] =~ &quot;^/git/.*/git-receive-pack$&quot; {
        include &quot;git-auth.conf&quot;
}</pre> <p>where <b>git-auth.conf</b> looks something like:</p>
 <pre>auth.require = (
        &quot;/&quot; =&gt; (
                &quot;method&quot; =&gt; &quot;basic&quot;,
                &quot;realm&quot; =&gt; &quot;Git Access&quot;,
                &quot;require&quot; =&gt; &quot;valid-user&quot;
               )
)
# ...and set up auth.backend here</pre> <p>To require authentication for both reads and writes:</p>
 <pre>$HTTP[&quot;url&quot;] =~ &quot;^/git/private&quot; {
        include &quot;git-auth.conf&quot;
}</pre>  <h2>ENVIRONMENT</h2>
<p><i>git http-backend</i> relies upon the <b>CGI</b> environment variables set by the invoking web server, including:</p>

<p>•PATH_INFO (if GIT_PROJECT_ROOT is set, otherwise PATH_TRANSLATED)</p>

<p>•REMOTE_USER</p>

<p>•REMOTE_ADDR</p>

<p>•CONTENT_TYPE</p>

<p>•QUERY_STRING</p>

<p>•REQUEST_METHOD</p>
<p>The <b>GIT_HTTP_EXPORT_ALL</b> environment variable may be passed to <i>git-http-backend</i> to bypass the check for the &quot;git-daemon-export-ok&quot; file in each repository before allowing export of that repository.</p>
<p>The <b>GIT_HTTP_MAX_REQUEST_BUFFER</b> environment variable (or the <b>http.maxRequestBuffer</b> config option) may be set to change the largest ref negotiation request that git will handle during a fetch; any fetch requiring a larger buffer will not succeed. This value should not normally need to be changed, but may be helpful if you are fetching from a repository with an extremely large number of refs. The value can be specified with a unit (e.g., <b>100M</b> for 100 megabytes). The default is 10 megabytes.</p>
<p>Clients may probe for optional protocol capabilities (like the v2 protocol) using the <b>Git-Protocol</b> HTTP header. In order to support these, the contents of that header must appear in the <b>GIT_PROTOCOL</b> environment variable. Most webservers will pass this header to the CGI via the <b>HTTP_GIT_PROTOCOL</b> variable, and <b>git-http-backend</b> will automatically copy that to <b>GIT_PROTOCOL</b>. However, some webservers may be more selective about which headers they’ll pass, in which case they need to be configured explicitly (see the mention of <b>Git-Protocol</b> in the Apache config from the earlier EXAMPLES section).</p>
<p>The backend process sets GIT_COMMITTER_NAME to <i>$REMOTE_USER</i> and GIT_COMMITTER_EMAIL to <i>${REMOTE_USER}@http.${REMOTE_ADDR}</i>, ensuring that any reflogs created by <i>git-receive-pack</i> contain some identifying information of the remote user who performed the push.</p>
<p>All <b>CGI</b> environment variables are available to each of the hooks invoked by the <i>git-receive-pack</i>.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
