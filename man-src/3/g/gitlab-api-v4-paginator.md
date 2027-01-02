---
title: "GitLab::API::v4::Paginator(3)"
name: "gitlab-api-v4-paginator"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-paginator/"
description: "GitLab::API::v4::Paginator – Iterate through paginated GitLab v4 API records."
---

<p>GitLab::API::v4::Paginator – Iterate through paginated GitLab v4 API records.</p> <h2>DESCRIPTION</h2>
<p>There should be no need to create objects of this type directly, instead use &quot;paginator&quot; in GitLab::API::v4 which simplifies things a bit.</p> <h2>REQUIRED ARGUMENTS</h2> <h3>method</h3>
<p>The name of the method subroutine to call on the &quot;api&quot; object to get records from.</p>
<p>This method must accept a hash ref of parameters as the last argument, adhere to the &quot;page&quot; and &quot;per_page&quot; parameters, and return an array ref.</p> <h3>api</h3>
<p>The GitLab::API::v4 object.</p> <h2>OPTIONAL ARGUMENTS</h2> <h3>args</h3>
<p>The arguments to use when calling the &quot;method&quot;, the same arguments you would use when you call the method yourself on the &quot;api&quot; object, minus the &quot;\%params&quot; hash ref.</p> <h3>params</h3>
<p>The &quot;\%params&quot; hash ref argument.</p> <h2>METHODS</h2> <h3>next_page</h3>
<pre>    while (my $records = $paginator-&gt;next_page()) { ... }
</pre>
<p>Returns an array ref of records for the next page.</p> <h3>next</h3>
<pre>    while (my $record = $paginator-&gt;next()) { ... }
</pre>
<p>Returns the next record in the current page. If all records have been exhausted then &quot;next_page&quot; will automatically be called. This way if you want to ignore pagination you can just call &quot;next&quot; over and over again to walk through all the records.</p> <h3>all</h3>
<pre>    my $records = $paginator-&gt;all();
</pre>
<p>This is just an alias for calling &quot;next_page&quot; over and over again to build an array ref of all records.</p> <h3>reset</h3>
<pre>    $paginator-&gt;reset();
</pre>
<p>Reset the paginator back to its original state on the first page with no records retrieved yet.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>
