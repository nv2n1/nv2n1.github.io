---
title: "hub-api(1)"
name: "hub-api"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-api/"
description: "hub-api – Low-level GitHub API request interface."
---

<p>hub-api – Low-level GitHub API request interface.</p> <h2>SYNOPSIS</h2>
<pre><code>hub api [-it] [-X METHOD] [-H HEADER] [--cache TTL] ENDPOINT [-F FIELD|--input FILE]</code></pre><h2>OPTIONS</h2>
<p>-X, --method <i>METHOD</i></p>
<p>The HTTP method to use for the request (default: &quot;GET&quot;). The method is automatically set to &quot;POST&quot; if <b>--field</b>, <b>--raw-field</b>, or <b>--input</b> are used.</p><p>Use <b>-XGET</b> to force serializing fields into the query string for the GET request instead of JSON body of the POST request.</p> <p>-F, --field <i>KEY</i>=<i>VALUE</i></p>
<p>Data to serialize with the request. <i>VALUE</i> has some magic handling; use <b>--raw-field</b> for sending arbitrary string values.</p><p>If <i>VALUE</i> starts with &quot;@&quot;, the rest of the value is interpreted as a filename to read the value from. Use &quot;@-&quot; to read from standard input.</p>
<p>If <i>VALUE</i> is &quot;true&quot;, &quot;false&quot;, &quot;null&quot;, or looks like a number, an appropriate JSON type is used instead of a string.</p>
<p>It is not possible to serialize <i>VALUE</i> as a nested JSON array or hash. Instead, construct the request payload externally and pass it via <b>--input</b>.</p>
<p>Unless <b>-XGET</b> was used, all fields are sent serialized as JSON within the request body. When <i>ENDPOINT</i> is &quot;graphql&quot;, all fields other than &quot;query&quot; are grouped under &quot;variables&quot;. See ⟨https://graphql.org/learn/queries/#variables⟩</p> <p>-f, --raw-field <i>KEY</i>=<i>VALUE</i></p>
<p>Same as <b>--field</b>, except that it allows values starting with &quot;@&quot;, literal strings &quot;true&quot;, &quot;false&quot;, and &quot;null&quot;, as well as strings that look like numbers.</p>
<p>--input <i>FILE</i></p>
<p>The filename to read the raw request body from. Use &quot;-&quot; to read from standard input. Use this when you want to manually construct the request payload.</p>
<p>-H, --header <i>KEY</i>:<i>VALUE</i></p>
<p>Set an HTTP request header.</p>
<p>-i, --include</p>
<p>Include HTTP response headers in the output.</p>
<p>-t, --flat</p>
<p>Parse response JSON and output the data in a line-based key-value format suitable for use in shell scripts.</p>
<p>--paginate</p>
<p>Automatically request and output the next page of results until all resources have been listed. For GET requests, this follows the <b>&lt;next&gt;</b> resource as indicated in the &quot;Link&quot; response header. For GraphQL queries, this utilizes <b>pageInfo</b> that must be present in the query; see EXAMPLES.</p><p>Note that multiple JSON documents will be output as a result. If the API rate limit has been reached, the final document that is output will be the HTTP 403 notice, and the process will exit with a non-zero status. One way this can be avoided is by enabling <b>--obey-ratelimit</b>.</p> <p>--color[=<i>WHEN</i>]</p>
<p>Enable colored output even if stdout is not a terminal. <i>WHEN</i> can be one of &quot;always&quot; (default for <b>--color</b>), &quot;never&quot;, or &quot;auto&quot; (default).</p>
<p>--cache <i>TTL</i></p>
<p>Cache valid responses to GET requests for <i>TTL</i> seconds.</p><p>When using &quot;graphql&quot; as <i>ENDPOINT</i>, caching will apply to responses to POST requests as well. Just make sure to not use <b>--cache</b> for any GraphQL mutations.</p> <p>--obey-ratelimit</p>
<p>After exceeding the API rate limit, pause the process until the reset time of the current rate limit window and retry the request. Note that this may cause the process to hang for a long time (maximum of 1 hour).</p>
<p><i>ENDPOINT</i></p>
<p>The GitHub API endpoint to send the HTTP request to (default: &quot;/&quot;).</p><p>To learn about available endpoints, see ⟨https://developer.github.com/v3/⟩. To make GraphQL queries, use &quot;graphql&quot; as <i>ENDPOINT</i> and pass <b>-F query=QUERY</b>.</p>
<p>If the literal strings &quot;{owner}&quot; or &quot;{repo}&quot; appear in <i>ENDPOINT</i> or in the GraphQL &quot;query&quot; field, fill in those placeholders with values read from the git remote configuration of the current git repository.</p> <h2>EXAMPLES</h2> <pre># fetch information about the currently authenticated user as JSON
$ hub api user
# list user repositories as line-based output
$ hub api --flat users/octocat/repos
# post a comment to issue #23 of the current repository
$ hub api repos/{owner}/{repo}/issues/23/comments --raw-field ´body=Nice job!´
# perform a GraphQL query read from a file
$ hub api graphql -F query=@path/to/myquery.graphql
# perform pagination with GraphQL
$ hub api --paginate graphql -f query=´
  query($endCursor: String) {
    repositoryOwner(login: &quot;USER&quot;) {
      repositories(first: 100, after: $endCursor) {
        nodes {
          nameWithOwner
        }
        pageInfo {
          hasNextPage
          endCursor
        }
      }
    }
  }
´</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
