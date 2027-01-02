---
title: "Net::GitHub::V4(3)"
name: "net-github-v4"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v4/"
description: "Net::GitHub::V4 – GitHub GraphQL API"
---

<p>Net::GitHub::V4 – GitHub GraphQL API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V4;
    my $gh = Net::GitHub::V4-&gt;new(
        access_token =&gt; $oauth_token
    );
    my $data = $gh-&gt;query(&lt;&lt;'IQL');
query {
  repository(owner: "octocat", name: "Hello-World") {
    pullRequests(last: 10) {
      edges {
        node {
          number
          mergeable
        }
      }
    }
  }
}
IQL
    # mutation
    $data = $gh-&gt;query(&lt;&lt;'IQL');
mutation AddCommentToIssue {
  addComment(input:{subjectId:"MDU6SXNzdWUyMzA0ODQ2Mjg=", body:"A shiny new comment! :tada:"}) {
    commentEdge {
      cursor
    }
    subject {
      id
    }
    timelineEdge {
      cursor
    }
  }
}
IQL
    # variables
    $data = $gh-&gt;query(&lt;&lt;'IQL', { number_of_repos =&gt; 3 });
query($number_of_repos:Int!) {
  viewer {
    name
     repositories(last: $number_of_repos) {
       nodes {
         name
       }
     }
   }
}
IQL</code></pre><h2>DESCRIPTION</h2>
<p>&lt;https://developer.github.com/v4/&gt;</p> <h3>ATTRIBUTES</h3>
<p><i>Authentication</i></p>
<dl> 
<dt>access_token</dt> 
<dd> <pre>    my $gh = Net::GitHub::V4-&gt;new( access_token =&gt; $ENV{GITHUB_ACCESS_TOKEN} );
    </pre> </dd>
</dl>
<p><i>raw_response</i></p>

<pre>    my $gh = Net::GitHub::V4-&gt;new(
        # login/pass or access_token
        raw_response =&gt; 1
    );
</pre>
<p>return raw HTTP::Response object</p>
<p><i>raw_string</i></p>

<pre>    my $gh = Net::GitHub::V4-&gt;new(
        # login/pass or access_token
        raw_string =&gt; 1
    );
</pre>
<p>return HTTP::Response response content as string</p>
<p><i>api_throttle</i></p>

<pre>    my $gh = Net::GitHub::V4-&gt;new(
        # login/pass or access_token
        api_throttle =&gt; 0
    );
</pre>
<p>To disable call rate limiting (e.g. if your account is whitelisted), set <b>api_throttle</b> to 0.</p>
<p><i>ua</i></p>
<p>To set the proxy for ua, you can do something like following</p>

<pre>    $gh-&gt;ua-&gt;proxy('https', 'socks://127.0.0.1:9050');
</pre>
<p>$gh-&gt;ua is an instance of LWP::UserAgent</p> <h3>METHODS</h3>
<p><i>query($method, </i><i>$url</i><i>, </i><i>$data</i><i>)</i></p>

<pre>    my $data = $gh-&gt;query(&lt;&lt;IQL);
{
  repository(owner: &quot;octocat&quot;, name: &quot;Hello-World&quot;) {
    pullRequests(last: 10) {
      edges {
        node {
          number
          mergeable
        }
      }
    }
  }
}
IQL
</pre>
<p>GitHub GraphQL API</p> <h2>SEE ALSO</h2>
<p>Pithub</p> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
