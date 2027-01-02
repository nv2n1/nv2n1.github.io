---
title: "glab-api(1)"
name: "glab-api"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-api/"
description: "glab-api – Make an authenticated request to the GitLab API."
---

<p>glab-api – Make an authenticated request to the GitLab API.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab api [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Makes an authenticated HTTP request to the GitLab API, and prints the response. The endpoint argument should either be a path of a GitLab API v4 endpoint, or &quot;graphql&quot; to access the GitLab GraphQL API.</p>
<ul> <li>GitLab REST API documentation ⟨https://docs.gitlab.com/ee/api/index.html⟩</li> <li>GitLab GraphQL documentation ⟨https://docs.gitlab.com/ee/api/graphql/⟩  </li>
</ul>
<p>If the current directory is a Git directory, uses the GitLab authenticated host in the current directory. Otherwise, <b>gitlab.com</b> will be used. To override the GitLab hostname, use '--hostname'.</p>

<p>These placeholder values, when used in the endpoint argument, are replaced with values from the repository of the current directory:</p>
<ul> <li><b>:branch</b></li> <li><b>:fullpath</b></li> <li><b>:group</b></li> <li><b>:id</b></li> <li><b>:namespace</b></li> <li><b>:repo</b></li> <li><b>:user</b></li> <li><b>:username</b>  </li>
</ul>
<p>Methods: the default HTTP request method is &quot;GET&quot;, if no parameters are added, and &quot;POST&quot; otherwise. Override the method with '--method'.</p>

<p>Pass one or more '--raw-field' values in &quot;key=value&quot; format to add JSON-encoded string parameters to the POST body.</p>

<p>The '--field' flag behaves like '--raw-field' with magic type conversion based on the format of the value:</p>
<ul> <li>Literal values &quot;true&quot;, &quot;false&quot;, &quot;null&quot;, and integer numbers are converted to appropriate JSON types.</li> <li>Placeholder values &quot;:namespace&quot;, &quot;:repo&quot;, and &quot;:branch&quot; are populated with values from the repository of the current directory.</li> <li>If the value starts with &quot;@&quot;, the rest of the value is interpreted as a filename to read the value from. Pass &quot;-&quot; to read from standard input.  </li>
</ul>
<p>For GraphQL requests, all fields other than &quot;query&quot; and &quot;operationName&quot; are interpreted as GraphQL variables.</p>

<p>Raw request body can be passed from the outside via a file specified by '--input'. Pass &quot;-&quot; to read from standard input. In this mode, parameters specified with <b>--field</b> flags are serialized into URL query parameters.</p>

<p>In '--paginate' mode, all pages of results are requested sequentially until no more pages of results remain. For GraphQL requests:</p>
<ul> <li>The original query must accept an '$endCursor: String' variable.</li> <li>The query must fetch the 'pageInfo{ hasNextPage, endCursor }' set of fields from a collection.   </li>
</ul> <h2>OPTIONS</h2>
<p><b>-F</b>, <b>--field</b>=[] 	Add a parameter of inferred type. Changes the default HTTP method to &quot;POST&quot;.</p>

<p><b>-H</b>, <b>--header</b>=[] 	Add an additional HTTP request header.</p>

<p><b>--hostname</b>=&quot;&quot; 	The GitLab hostname for the request. Defaults to &quot;gitlab.com&quot;, or the authenticated host in the current Git directory.</p>

<p><b>-i</b>, <b>--include</b>[=false] 	Include HTTP response headers in the output.</p>

<p><b>--input</b>=&quot;&quot; 	The file to use as the body for the HTTP request.</p>

<p><b>-X</b>, <b>--method</b>=&quot;GET&quot; 	The HTTP method for the request.</p>

<p><b>--paginate</b>[=false] 	Make additional HTTP requests to fetch all pages of results.</p>

<p><b>-f</b>, <b>--raw-field</b>=[] 	Add a string parameter.</p>

<p><b>--silent</b>[=false] 	Do not print the response body.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab api projects/:fullpath/releases
$ glab api projects/gitlab-com%2Fwww-gitlab-com/issues
$ glab api issues --paginate
$ glab api graphql -f query='
  query {
    project(fullPath: &quot;gitlab-org/gitlab-docs&quot;) {
      name
      forksCount
      statistics {
        wikiSize
      }
      issuesEnabled
      boards {
        nodes {
          id
          name
        }
      }
    }
  }
'
$ glab api graphql --paginate -f query='
  query($endCursor: String) {
    project(fullPath: &quot;gitlab-org/graphql-sandbox&quot;) {
      name
      issues(first: 2, after: $endCursor) {
        edges {
          node {
            title
          }
        }
        pageInfo {
          endCursor
          hasNextPage
        }
      }
    }
  }'
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab(1)</b></p>
