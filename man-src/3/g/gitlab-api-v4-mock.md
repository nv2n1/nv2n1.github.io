---
title: "GitLab::API::v4::Mock(3)"
name: "gitlab-api-v4-mock"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-mock/"
description: "GitLab::API::v4::Mock – Mock API object for testing."
---

<p>GitLab::API::v4::Mock – Mock API object for testing.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GitLab::API::v4::Mock;
    
    my $api = GitLab::API::v4::Mock-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of GitLab::API::v4. It modifies it to mock the REST client via GitLab::API::v4::Mock::RESTClient.</p>
<p>This module is meant to be used for writing unit tests.</p> <h2>ATTRIBUTES</h2> <h3>url</h3>
<p>This attribute is altered from &quot;url&quot; in GitLab::API::v4 to default to &quot;https://example.com/api/v4&quot; and to not be required.</p> <h3>rest_client_class</h3>
<p>This attribute is altered from &quot;rest_client_class&quot; in GitLab::API::v4 to default to GitLab::API::v4::Mock::RESTClient.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>
