---
title: "mongoc_client_set_appname(3)"
name: "mongoc_client_set_appname"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_appname/"
description: "mongoc_client_set_appname – Sets the application name for this client."
---

<pre><code>bool
mongoc_client_set_appname (mongoc_client_t *client, const char *appname)</code></pre><p>Sets the application name for this client. This string, along with other internal driver details, is sent to the server as part of the initial connection handshake ("hello" &lt;https://www.mongodb.com/docs/manual/reference/command/hello/&gt;).</p><p>appname is copied, and doesn't have to remain valid after the call to mongoc_client_set_appname().</p><p>This function will log an error and return false in the following cases:</p><ul> <li><b>appname</b> is longer than <b>MONGOC_HANDSHAKE_APPNAME_MAX</b></li> <li><b>client</b> has already initiated a handshake</li> <li><b>client</b> is from a mongoc_client_pool_t</li>
</ul><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>appname</b>: The application name, of length at most <b>MONGOC_HANDSHAKE_APPNAME_MAX</b>.</li>
</ul><h2>RETURNS</h2>
<p>true if the appname is set successfully. Otherwise, false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
