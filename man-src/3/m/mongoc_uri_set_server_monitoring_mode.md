---
title: "mongoc_uri_set_server_monitoring_mode(3)"
name: "mongoc_uri_set_server_monitoring_mode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_server_monitoring_mode/"
description: "mongoc_uri_set_server_monitoring_mode – Sets the serverMonitoringMode URI option to value after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_server_monitoring_mode (mongoc_uri_t *uri, const char *value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>value</b>: The new <b>serverMonitoringMode</b> value.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the <b>serverMonitoringMode</b> URI option to <b>value</b> after the URI has been parsed from a string.</p>
<p>Updates the option in-place if already set, otherwise appends it to the URI's <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; of options.</p> <h2>RETURNS</h2>
<p>Returns false if the <b>value</b> is not &quot;auto&quot;, &quot;poll&quot;, or &quot;stream&quot;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
