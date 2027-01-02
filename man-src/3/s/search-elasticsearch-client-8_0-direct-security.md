---
title: "Search::Elasticsearch::Client::8_0::Direct::Security(3)"
name: "search-elasticsearch-client-8_0-direct-security"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-security/"
description: "Search::Elasticsearch::Client::8_0::Direct::Security – Plugin providing Security API for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Security – Plugin providing Security API for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;security-&gt;authenticate();</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "security" namespace, to support the Security APIs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api.html&gt;.</p><p>The full documentation for the Security feature is available here: &lt;https://www.elastic.co/guide/en/x-pack/current/xpack-security.html&gt;</p><h2>GENERAL METHODS</h2> <h3>authenticate()</h3>
<pre>    $response = $es-&gt;security-&gt;authenticate()
</pre>
<p>The authenticate() method checks that the &quot;userinfo&quot; is correct and returns a list of which roles are assigned to the user.</p>
<p>See the authenticate docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-authenticate.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>clear_cached_realms()</h3>
<pre>    $response = $es-&gt;security-&gt;clear_cached_realms(
        realms =&gt; $realms       # required  (comma-separated string)
    );
</pre>
<p>The clear_cached_realms() method clears the caches for the specified realms</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;usernames&quot;</p>
<p>See the clear_cached_realms docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-clear-cache.html&gt; for more information.</p> <h2>USER METHODS</h2> <h3>put_user()</h3>
<pre>    $response = $es-&gt;security-&gt;put_user(
        username =&gt; $username,     # required
        body     =&gt; {...}          # required
    );
</pre>
<p>The put_user() method creates a new user or updates an existing user.</p>
<p>See the User Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-users.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_user()</h3>
<pre>    $response = $es-&gt;security-&gt;get_user(
        username =&gt; $username | \@usernames     # optional
    );
</pre>
<p>The get_user() method retrieves info for the specified users (or all users).</p>
<p>See the User Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-users.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>delete_user()</h3>
<pre>    $response = $es-&gt;security-&gt;delete_user(
        username =&gt; $username       # required
    );
</pre>
<p>The delete_user() method deletes the specified user.</p>
<p>See the User Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-users.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>change_password()</h3>
<pre>    $response = $es-&gt;security-&gt;change_password(
        username =&gt; $username       # optional
        body =&gt; {
            password =&gt; $password   # required
        }
    )
</pre>
<p>The change_password() method changes the password for the specified user.</p>
<p>See the User Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-users.html&gt; for more information.</p> <h3>disable_user()</h3>
<pre>    $response = $es-&gt;security-&gt;disable_user(
        username =&gt; $username       # required
    );
</pre>
<p>The disable_user() method disables the specified user.</p>
<p>See the User Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-users.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>enable_user()</h3>
<pre>    $response = $es-&gt;security-&gt;enable_user(
        username =&gt; $username       # required
    );
</pre>
<p>The enable_user() method enables the specified user.</p>
<p>See the User Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-users.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>ROLE METHODS</h2> <h3>put_role()</h3>
<pre>    $response = $es-&gt;security-&gt;put_role(
        name =&gt; $name,             # required
        body     =&gt; {...}          # required
    );
</pre>
<p>The put_role() method creates a new role or updates an existing role.</p>
<p>See the Role Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-roles.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_role()</h3>
<pre>    $response = $es-&gt;security-&gt;get_role(
        name =&gt; $name | \@names     # optional
    );
</pre>
<p>The get_role() method retrieves info for the specified roles (or all roles).</p>
<p>See the Role Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-roles.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>delete_role()</h3>
<pre>    $response = $es-&gt;security-&gt;delete_role(
        name =&gt; $name       # required
    );
</pre>
<p>The delete_role() method deletes the specified role.</p>
<p>See the Role Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-roles.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>clear_cached_roles()</h3>
<pre>    $response = $es-&gt;security-&gt;clear_cached_roles(
        names =&gt; $names       # required  (comma-separated string)
    );
</pre>
<p>The clear_cached_roles() method clears the caches for the specified roles.</p>
<p>See the Role Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-roles.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>ROLE MAPPING METHODS</h2> <h3>put_role_mapping()</h3>
<pre>    $response = $es-&gt;security-&gt;put_role_mapping(
        name =&gt; $name,             # required
        body     =&gt; {...}          # required
    );
</pre>
<p>The put_role_mapping() method creates a new role mapping or updates an existing role mapping.</p>
<p>See the Role Mapping docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-role-mapping.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_role_mapping()</h3>
<pre>    $response = $es-&gt;security-&gt;get_role_mapping(
        name =&gt; $name,             # optional
    );
</pre>
<p>The get_role_mapping() method retrieves one or more role mappings.</p>
<p>See the Role Mapping docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-role-mapping.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>delete_role_mapping()</h3>
<pre>    $response = $es-&gt;security-&gt;delete_role_mapping(
        name =&gt; $name,             # required
    );
</pre>
<p>The delete_role_mapping() method deletes a role mapping.</p>
<p>See the Role Mapping docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-role-mapping.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>TOKEN METHODS</h2> <h3>get_token()</h3>
<pre>    $response = $es-&gt;security-&gt;get_token(
        body     =&gt; {...}          # required
    );
</pre>
<p>The get_token() method enables you to create bearer tokens for access without requiring basic authentication.</p>
<p>See the Token Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-tokens.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>invalidate_token()</h3>
<pre>    $response = $es-&gt;security-&gt;invalidate_token(
        body     =&gt; {...}          # required
    );
</pre>
<p>The invalidate_token() method enables you to invalidate bearer tokens for access without requiring basic authentication.</p>
<p>See the Token Management docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-tokens.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>API KEY METHODS</h2> <h3>create_api_key()</h3>
<pre>    $response = $es-&gt;security-&gt;create_api_key(
        body    =&gt; {...}            # required
    )
</pre>
<p>The create_api_key() API is used to create API keys which can be used for access instead of basic authentication.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;refresh&quot;</p>
<p>See the Create API Key docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-create-api-key.html&gt; for more.</p> <h3>get_api_key()</h3>
<pre>    $response = $es-&gt;security-&gt;get_api_key(
        id          =&gt; $id,         # optional
        name        =&gt; $name,       # optional
        realm_name  =&gt; $realm,      # optional
        username    =&gt; $username    # optional
    )
</pre>
<p>The get_api_key() API is used to get information about an API key.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;id&quot;, <br/> &quot;name&quot;, <br/> &quot;realm_name&quot;, <br/> &quot;username&quot;</p>
<p>See the Get API Key docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-get-api-key.html&gt; for more.</p> <h3>invalidate_api_key()</h3>
<pre>    $response = $es-&gt;security-&gt;invalidate_api_key(
        id          =&gt; $id,         # optional
        name        =&gt; $name,       # optional
        realm_name  =&gt; $realm,      # optional
        username    =&gt; $username    # optional
    )
</pre>
<p>The invalidate_api_key() API is used to invalidate an API key.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;id&quot;, <br/> &quot;name&quot;, <br/> &quot;realm_name&quot;, <br/> &quot;username&quot;</p>
<p>See the Invalidate API Key docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-invalidate-api-key.html&gt; for more.</p> <h2>USER PRIVILEGE METHODS</h2> <h3>get_user_privileges()</h3>
<pre>    $response = $es-&gt;get_user_privileges();
 The C&lt;get_user_privileges()&gt; method retrieves the privileges granted to the current user.
 Query string parameters:
    C&lt;error_trace&gt;,
    C&lt;filter_path&gt;,
    C&lt;human&gt;
</pre> <h3>has_privileges() $response = $es-&gt;has_privileges( user =&gt; $user, # optional body =&gt; {...} # required );</h3>
<pre> The C&lt;has_privileges()&gt; method checks whether the current or specified user has the listed privileges.
 Query string parameters:
    C&lt;error_trace&gt;,
    C&lt;filter_path&gt;,
    C&lt;human&gt;
</pre>
<p>See the Has Privileges docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-has-privileges.html&gt; for more.</p> <h2>APPLICATION PRIVILEGE METHODS</h2> <h3>put_privileges()</h3>
<pre>    $response = $es-&gt;put_privileges(
        application     =&gt; $application,    # required
        name            =&gt; $name,           # required
        body            =&gt; {...}            # required
    );
 The C&lt;put_privileges()&gt; method creates or updates the named privilege for a particular application.
 Query string parameters:
    C&lt;error_trace&gt;,
    C&lt;filter_path&gt;,
    C&lt;human&gt;,
    C&lt;refresh&gt;
</pre>
<p>See the Create or Update Application Privileges docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-put-privileges.html&gt; for more.</p> <h3>get_privileges()</h3>
<pre>    $response = $es-&gt;get_privileges(
        application     =&gt; $application,    # required
        name            =&gt; $name,           # required
    );
 The C&lt;get_privileges()&gt; method retrieves the named privilege for a particular application.
 Query string parameters:
    C&lt;error_trace&gt;,
    C&lt;filter_path&gt;,
    C&lt;human&gt;
</pre>
<p>See the Get Application Privileges docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-get-privileges.html&gt; for more.</p> <h3>delete_privileges()</h3>
<pre>    $response = $es-&gt;delete_privileges(
        application     =&gt; $application,    # required
        name            =&gt; $name,           # required
    );
 The C&lt;delete_privileges()&gt; method deletes the named privilege for a particular application.
 Query string parameters:
    C&lt;error_trace&gt;,
    C&lt;filter_path&gt;,
    C&lt;human&gt;,
    C&lt;refresh&gt;
</pre>
<p>See the Delete Application Privileges docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-delete-privilege.html&gt; for more.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
