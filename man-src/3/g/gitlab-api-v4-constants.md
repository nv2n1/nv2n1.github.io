---
title: "GitLab::API::v4::Constants(3)"
name: "gitlab-api-v4-constants"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-constants/"
description: "GitLab::API::v4::Constants – GitLab API v4 constants."
---

<p>GitLab::API::v4::Constants – GitLab API v4 constants.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GitLab::API::v4::Constants qw( :all );
    
    print $GITLAB_ACCESS_LEVEL_GUEST; # 10</code></pre><h2>CONSTANTS</h2> <h3>$GITLAB_ACCESS_LEVEL_NO_ACCESS</h3>
<p>0</p> <h3>$GITLAB_ACCESS_LEVEL_GUEST</h3>
<p>10</p> <h3>$GITLAB_ACCESS_LEVEL_REPORTER</h3>
<p>20</p> <h3>$GITLAB_ACCESS_LEVEL_DEVELOPER</h3>
<p>30</p> <h3>$GITLAB_ACCESS_LEVEL_MASTER</h3>
<p>40</p> <h3>$GITLAB_ACCESS_LEVEL_OWNER</h3>
<p>50</p> <h3>@GITLAB_ACCESS_LEVELS</h3>
<p>An array containing the values for &quot;$GITLAB_ACCESS_LEVEL_NO_ACCESS&quot;, &quot;$GITLAB_ACCESS_LEVEL_GUEST&quot;, &quot;$GITLAB_ACCESS_LEVEL_REPORTER&quot;, &quot;$GITLAB_ACCESS_LEVEL_DEVELOPER&quot;, &quot;$GITLAB_ACCESS_LEVEL_MASTER&quot;, and &quot;$GITLAB_ACCESS_LEVEL_OWNER&quot;.</p> <h3>$GITLAB_SNIPPET_VISIBILITY_LEVEL_PRIVATE</h3>
<p>&quot;private&quot;</p> <h3>$GITLAB_SNIPPET_VISIBILITY_LEVEL_INTERNAL</h3>
<p>&quot;internal&quot;</p> <h3>$GITLAB_SNIPPET_VISIBILITY_LEVEL_PUBLIC</h3>
<p>&quot;public&quot;</p> <h3>@GITLAB_SNIPPET_VISIBILITY_LEVELS</h3>
<p>An array containing the values for &quot;$GITLAB_SNIPPET_VISIBILITY_LEVEL_PRIVATE&quot;, &quot;$GITLAB_SNIPPET_VISIBILITY_LEVEL_INTERNAL&quot;, and &quot;$GITLAB_SNIPPET_VISIBILITY_LEVEL_PUBLIC&quot;.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>
