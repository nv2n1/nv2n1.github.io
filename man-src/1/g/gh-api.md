---
title: "gh-api(1)"
name: "gh-api"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-api/"
description: "gh-api – Make an authenticated GitHub API request"
---

<p>gh-api – Make an authenticated GitHub API request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh api &lt;endpoint&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Makes an authenticated HTTP request to the GitHub API and prints the response.</p>

<p>The endpoint argument should either be a path of a GitHub API v3 endpoint, or <b>graphql</b> to access the GitHub API v4.</p>

<p>Placeholder values <b>{owner}</b>, <b>{repo}</b>, and <b>{branch}</b> in the endpoint argument will get replaced with values from the repository of the current directory or the repository specified in the <b>GH_REPO</b> environment variable. Note that in some shells, for example PowerShell, you may need to enclose any value that contains <b>{...}</b> in quotes to prevent the shell from applying special meaning to curly braces.</p>

<p>The default HTTP request method is <b>GET</b> normally and <b>POST</b> if any parameters were added. Override the method with <b>--method</b>.</p>

<p>Pass one or more <b>-f/--raw-field</b> values in <b>key=value</b> format to add static string parameters to the request payload. To add non-string or placeholder-determined values, see <b>-F/--field</b> below. Note that adding request parameters will automatically switch the request method to <b>POST</b>. To send the parameters as a <b>GET</b> query string instead, use <b>--method GET</b>.</p>

<p>The <b>-F/--field</b> flag has magic type conversion based on the format of the value:</p>
<ul> <li>literal values <b>true</b>, <b>false</b>, <b>null</b>, and integer numbers get converted to appropriate JSON types;</li> <li>placeholder values <b>{owner}</b>, <b>{repo}</b>, and <b>{branch}</b> get populated with values from the repository of the current directory;</li> <li>if the value starts with <b>@</b>, the rest of the value is interpreted as a filename to read the value from. Pass <b>-</b> to read from standard input.  </li>
</ul>
<p>For GraphQL requests, all fields other than <b>query</b> and <b>operationName</b> are interpreted as GraphQL variables.</p>

<p>To pass nested parameters in the request payload, use <b>key[subkey]=value</b> syntax when declaring fields. To pass nested values as arrays, declare multiple fields with the syntax <b>key[]=value1</b>, <b>key[]=value2</b>. To pass an empty array, use <b>key[]</b> without a value.</p>

<p>To pass pre-constructed JSON or payloads in other formats, a request body may be read from file specified by <b>--input</b>. Use <b>-</b> to read from standard input. When passing the request body this way, any parameters specified via field flags are added to the query string of the endpoint URL.</p>

<p>In <b>--paginate</b> mode, all pages of results will sequentially be requested until there are no more pages of results. For GraphQL requests, this requires that the original query accepts an <b>$endCursor: String</b> variable and that it fetches the <b>pageInfo{ hasNextPage, endCursor }</b> set of fields from a collection.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--cache</b> <b>&lt;duration&gt;</b></dt> 
<dd>Cache the response, e.g. &quot;3600s&quot;, &quot;60m&quot;, &quot;1h&quot;  </dd> 
<dt><b>-F</b>, <b>--field</b> <b>&lt;key=value&gt;</b></dt> 
<dd>Add a typed parameter in key=value format  </dd> 
<dt><b>-H</b>, <b>--header</b> <b>&lt;key:value&gt;</b></dt> 
<dd>Add a HTTP request header in key:value format  </dd> 
<dt><b>--hostname</b> <b>&lt;string&gt;</b></dt> 
<dd>The GitHub hostname for the request (default &quot;github.com&quot;)  </dd> 
<dt><b>-i</b>, <b>--include</b></dt> 
<dd>Include HTTP response status line and headers in the output  </dd> 
<dt><b>--input</b> <b>&lt;file&gt;</b></dt> 
<dd>The file to use as body for the HTTP request (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;string&gt;</b></dt> 
<dd>Query to select values from the response using jq syntax  </dd> 
<dt><b>-X</b>, <b>--method</b> <b>&lt;string&gt; (default &quot;GET&quot;)</b></dt> 
<dd>The HTTP method for the request  </dd> 
<dt><b>--paginate</b></dt> 
<dd>Make additional HTTP requests to fetch all pages of results  </dd> 
<dt><b>-p</b>, <b>--preview</b> <b>&lt;names&gt;</b></dt> 
<dd>GitHub API preview names to request (without the &quot;-preview&quot; suffix)  </dd> 
<dt><b>-f</b>, <b>--raw-field</b> <b>&lt;key=value&gt;</b></dt> 
<dd>Add a string parameter in key=value format  </dd> 
<dt><b>--silent</b></dt> 
<dd>Do not print the response body  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--verbose</b></dt> 
<dd>Include full HTTP request and response in the output   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># list releases in the current repository
$ gh api repos/{owner}/{repo}/releases
# post an issue comment
$ gh api repos/{owner}/{repo}/issues/123/comments -f body='Hi from CLI'
# post nested parameter read from a file
$ gh api gists -F 'files[myfile.txt][content]=@myfile.txt'
# add parameters to a GET request
$ gh api -X GET search/issues -f q='repo:cli/cli is:open remote'
# set a custom HTTP header
$ gh api -H 'Accept: application/vnd.github.v3.raw+json' ...
# opt into GitHub API previews
$ gh api --preview baptiste,nebula ...
# print only specific fields from the response
$ gh api repos/{owner}/{repo}/issues --jq '.[].title'
# use a template for the output
$ gh api repos/{owner}/{repo}/issues --template \
  '{{range .}}{{.title}} ({{.labels | pluck &quot;name&quot; | join &quot;, &quot; | color &quot;yellow&quot;}}){{&quot;\n&quot;}}{{end}}'
# list releases with GraphQL
$ gh api graphql -F owner='{owner}' -F name='{repo}' -f query='
  query($name: String!, $owner: String!) {
    repository(owner: $owner, name: $name) {
      releases(last: 3) {
        nodes { tagName }
      }
    }
  }
'
# list all repositories for a user
$ gh api graphql --paginate -f query='
  query($endCursor: String) {
    viewer {
      repositories(first: 100, after: $endCursor) {
        nodes { nameWithOwner }
        pageInfo {
          hasNextPage
          endCursor
        }
      }
    }
  }
'
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
