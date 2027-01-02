---
title: "Web::MREST::Test(3)"
name: "web-mrest-test"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-test/"
description: "Web::MREST::Test – Test helper functions"
---

<p>Web::MREST::Test – Test helper functions</p> <h2>DESCRIPTION</h2>
<p>This module provides helper code for unit tests.</p>   <h2>FUNCTIONS</h2> <h3>initialize_unit</h3>
<p>Perform the boilerplate tasks that have to be done at the beginning of every unit. Takes a PARAMHASH with two optional parameters:</p>

<pre>    'class' =&gt; class into which Web::Machine object is to be blessed
    'sitedir' =&gt; sitedir parameter to be passed to Web::MREST::init
</pre> <h3>status_from_json</h3>
<p>Web::MREST is designed to return status objects in the HTTP response entity. Before inclusion in the response, the status object is converted to JSON. This routine goes the opposite direction, taking a JSON string and converting it back into a status object.</p>
<p>FIXME: There may be some encoding issues here!</p> <h3>req</h3>
<p>Assemble and process a HTTP request. Takes the following positional arguments:</p>

<pre>    * Plack::Test object
    * expected HTTP result code
    * user to authenticate with (can be 'root', 'demo', or 'active')
    * HTTP method
    * resource string
    * optional JSON string
</pre>
<p>If the HTTP result code is 200, the return value will be a status object, undef otherwise.</p> <h3>llreq</h3>
<p>Low-level request generator</p> <h3>docu_check</h3>
<p>Check that the resource has on-line documentation (takes Plack::Test object and resource name without quotes)</p>
