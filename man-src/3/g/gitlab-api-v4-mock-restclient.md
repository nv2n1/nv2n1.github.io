---
title: "GitLab::API::v4::Mock::RESTClient(3)"
name: "gitlab-api-v4-mock-restclient"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-mock-restclient/"
description: "GitLab::API::v4::Mock::RESTClient – Mocked REST client that doesn't actually make HTTP requests."
---

<p>GitLab::API::v4::Mock::RESTClient – Mocked REST client that doesn't actually make HTTP requests.</p> <h2>DESCRIPTION</h2>
<p>This module is a subclass of GitLab::API::v4::RESTClient. It modifies it to divert HTTP requests to GitLab::API::v4::Mock::Engine rather than making live requests.</p>
<p>This module is used by GitLab::API::v4::Mock.</p> <h2>ATTRIBUTES</h2> <h3>engine</h3>
<p>The GitLab::API::v4::Mock::Engine used behind the hood.</p> <h2>USER ENDPOINTS</h2> <h3>GET users</h3>
<p>Handles &quot;users&quot; in GitLab::API::v4.</p> <h3>GET user/:id</h3>
<p>Handles &quot;user&quot; in GitLab::API::v4.</p> <h3>POST users</h3>
<p>Handles &quot;create_user&quot; in GitLab::API::v4.</p> <h3>PUT user/:id</h3>
<p>Handles &quot;edit_user&quot; in GitLab::API::v4.</p> <h3>DELETE user/:id</h3>
<p>Handles &quot;delete_user&quot; in GitLab::API::v4.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>
